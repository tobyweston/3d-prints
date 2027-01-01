"""Copy each issue's state to the "3D prints" GitHub Projects board.

The issues are the source of truth: a card moved by hand goes back on the next
run. Creates the board if it is missing. Needs PROJECT_TOKEN, a classic personal
access token with the "project" scope.
"""

import json
import os
import sys
import urllib.request

BOARD = "3D prints"
# Column, colour, label. The first matching label wins. Closed issues are Done.
COLUMNS = [
    ("Inbox", "GRAY", "status: inbox"),
    ("Next", "GREEN", "status: next"),
    ("Doing", "BLUE", "status: doing"),
    ("Waiting on me", "RED", "status: waiting on me"),
    ("Done", "PURPLE", None),
]
PRIORITY = ["Waiting on me", "Doing", "Next", "Inbox"]

FIND = """query($owner: String!, $repo: String!, $title: String!) {
  viewer { id projectsV2(first: 100, query: $title) { nodes { id title closed url } } }
  repository(owner: $owner, name: $repo) { id }
}"""
CREATE = """mutation($owner: ID!, $title: String!) {
  createProjectV2(input: {ownerId: $owner, title: $title}) {
    projectV2 { id url views(first: 1) { nodes { id } } }
  }
}"""
SET_LAYOUT = """mutation($view: ID!) {
  updateProjectV2View(input: {viewId: $view, name: "Board", layout: BOARD_LAYOUT}) {
    clientMutationId
  }
}"""
LINK = """mutation($project: ID!, $repo: ID!) {
  linkProjectV2ToRepository(input: {projectId: $project, repositoryId: $repo}) {
    clientMutationId
  }
}"""
FIELD = """query($project: ID!) {
  node(id: $project) { ... on ProjectV2 { field(name: "Status") {
    ... on ProjectV2SingleSelectField { id options { id name } }
  } } }
}"""
SET_OPTIONS = """mutation($field: ID!, $options: [ProjectV2SingleSelectFieldOptionInput!]!) {
  updateProjectV2Field(input: {fieldId: $field, singleSelectOptions: $options}) {
    clientMutationId
  }
}"""
ISSUES = """query($owner: String!, $repo: String!, $after: String) {
  repository(owner: $owner, name: $repo) { issues(first: 100, after: $after) {
    pageInfo { hasNextPage endCursor }
    nodes { id number state labels(first: 50) { nodes { name } } }
  } }
}"""
ITEMS = """query($project: ID!, $after: String) {
  node(id: $project) { ... on ProjectV2 { items(first: 100, after: $after) {
    pageInfo { hasNextPage endCursor }
    nodes { id content { ... on Issue { id } }
      fieldValueByName(name: "Status") { ... on ProjectV2ItemFieldSingleSelectValue { name } } }
  } } }
}"""
ADD = """mutation($project: ID!, $issue: ID!) {
  addProjectV2ItemById(input: {projectId: $project, contentId: $issue}) { item { id } }
}"""
SET_STATUS = """mutation($project: ID!, $item: ID!, $field: ID!, $option: String!) {
  updateProjectV2ItemFieldValue(input: {projectId: $project, itemId: $item, fieldId: $field,
    value: {singleSelectOptionId: $option}}) { clientMutationId }
}"""


def api(query, **variables):
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": query, "variables": variables}).encode(),
        {"Authorization": "Bearer " + os.environ["PROJECT_TOKEN"]},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        result = json.load(response)
    if result.get("errors"):
        raise RuntimeError("; ".join(e["message"] for e in result["errors"]))
    return result["data"]


def pages(query, pick, **variables):
    after = None
    while True:
        page = pick(api(query, after=after, **variables))
        yield from page["nodes"]
        if not page["pageInfo"]["hasNextPage"]:
            return
        after = page["pageInfo"]["endCursor"]


def column(issue):
    if issue["state"] == "CLOSED":
        return "Done"
    labels = {label["name"] for label in issue["labels"]["nodes"]}
    wanted = {name for name, _, label in COLUMNS if label in labels}
    return next((name for name in PRIORITY if name in wanted), "Inbox")


def find_or_create_board(owner, repo):
    found = api(FIND, owner=owner, repo=repo, title=BOARD)
    for project in found["viewer"]["projectsV2"]["nodes"]:
        if project["title"] == BOARD and not project["closed"]:
            return project["id"]
    project = api(CREATE, owner=found["viewer"]["id"], title=BOARD)["createProjectV2"]["projectV2"]
    print("Created the board")
    # Nice to have, so a refusal here doesn't stop the sync.
    for what, query, variables in [
        ("show it as columns", SET_LAYOUT, {"view": project["views"]["nodes"][0]["id"]}),
        ("link it to the repo", LINK, {"project": project["id"], "repo": found["repository"]["id"]}),
    ]:
        try:
            api(query, **variables)
        except Exception as error:
            print(f"::warning::Could not {what}: {error}")
    return project["id"]


def status_field(project):
    field = api(FIELD, project=project)["node"]["field"]
    names = [name for name, _, _ in COLUMNS]
    if [option["name"] for option in field["options"]] != names:
        ids = {option["name"]: option["id"] for option in field["options"]}
        options = [
            {"name": name, "color": color, "description": "", **({"id": ids[name]} if name in ids else {})}
            for name, color, _ in COLUMNS
        ]
        api(SET_OPTIONS, field=field["id"], options=options)
        field = api(FIELD, project=project)["node"]["field"]
    return field["id"], {option["name"]: option["id"] for option in field["options"]}


def main():
    if not os.environ.get("PROJECT_TOKEN"):
        sys.exit("::error::The PROJECT_TOKEN secret is missing")
    owner, repo = os.environ["GITHUB_REPOSITORY"].split("/")
    project = find_or_create_board(owner, repo)
    field, options = status_field(project)
    cards = {
        item["content"]["id"]: item
        for item in pages(ITEMS, lambda data: data["node"]["items"], project=project)
        if item["content"]
    }
    for issue in pages(ISSUES, lambda data: data["repository"]["issues"], owner=owner, repo=repo):
        wanted = column(issue)
        card = cards.get(issue["id"])
        if card and (card["fieldValueByName"] or {}).get("name") == wanted:
            continue
        item = card["id"] if card else api(ADD, project=project, issue=issue["id"])["addProjectV2ItemById"]["item"]["id"]
        api(SET_STATUS, project=project, item=item, field=field, option=options[wanted])
        print(f"#{issue['number']}: {wanted}")
    print("The board matches the issues")


if __name__ == "__main__":
    main()
