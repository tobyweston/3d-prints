
import pcbnew as P,re,subprocess
subprocess.run('kicad-cli sch export netlist hifi-control-board.kicad_sch -o n.net',shell=True,check=True,capture_output=True)
t=open('n.net').read(); t=t[t.index('(nets'):]
S={}
for b in re.split(r'\(net \(code',t)[1:]:
    nm=re.search(r'\(name "([^"]*)"',b).group(1)
    for r,p in re.findall(r'\(node \(ref "([^"]*)"\) \(pin "([^"]*)"',b): S[(r,p)]=nm
B={}
b=P.LoadBoard('hifi-control-board.kicad_pcb')
for f in b.GetFootprints():
    for p in f.Pads():
        if p.GetNumber() and p.GetNumber()!='MP': B[(f.GetReference(),p.GetNumber())]=p.GetNetname()
gr=lambda D:{frozenset(k for k in D if D[k]==n) for n in set(D.values()) if n and not n.startswith('unconnected')}
S={k:v for k,v in S.items() if k[0]!='SW2' and k[0][0]!='#'}
s=gr(S);c=gr(B); print('nets',len(s),len(c),'SAME' if s==c else 'DIFFERENT'); print([sorted(x) for x in s^c])
nm=lambda v:v.lstrip('/')
print('names',[(k,S[k],B[k]) for k in B if B[k] and nm(S.get(k,''))!=B[k]])
