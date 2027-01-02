"""Draws the guide's charts and diagrams into guides/source/img. Run after changing model.py or the box."""
import pathlib, sys
sys.dont_write_bytecode = True
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, FancyArrowPatch
from model import *
OUT = pathlib.Path(__file__).resolve().parents[2] / 'guides/source/img'
INK, SOFT, GRID = '#191919', '#666666', '#e4e6e9'
PORT, OLD, PLUG = '#257de0', '#f47230', '#00b894'      # one colour per box, in every chart
plt.rcParams.update({'font.family': ['Inter', 'Helvetica', 'DejaVu Sans'], 'font.size': 9, 'text.color': INK, 'axes.labelcolor': SOFT, 'svg.hashsalt': 'x',
    'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.edgecolor': '#b9bec4', 'axes.spines.top': False, 'axes.spines.right': False, 'lines.linewidth': 2, 'lines.solid_capstyle': 'round'})

def axes(ylabel, ylim, xlim=(30, 1000), size=(7, 3.1)):
    fig, ax = plt.subplots(figsize=size); ax.set_xscale('log'); ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    t = [x for x in (30, 40, 50, 60, 80, 100, 150, 200, 300, 500, 1000) if xlim[0] <= x <= xlim[1]]
    ax.set_xticks(t, [str(x) for x in t]); ax.minorticks_off(); ax.grid(color=GRID, lw=.7); ax.set_axisbelow(True); ax.tick_params(length=0)
    ax.set_xlabel('Frequency (Hz). Modelled, not measured'); ax.set_ylabel(ylabel); return fig, ax
def tag(ax, x, y, text, xy=None, ha='left'):
    ax.annotate(text, xy or (x, y), (x, y), ha=ha, va='center', fontsize=8.8, color=INK, bbox=dict(fc='white', ec='none', pad=1.2), arrowprops=dict(arrowstyle='-', color=SOFT, lw=.7) if xy else None)
def save(fig, name): fig.savefig(OUT / f'{name}.svg', bbox_inches='tight', pad_inches=.05, metadata={'Date': None}); plt.close(fig)
def key(ax, **k): ax.legend(frameon=False, fontsize=8.8, **k)
at = lambda y, x: float(np.interp(x, f, y))
new, plug, old = ported(), sealed(), old_build()

fig, ax = axes('Level (dB)', (-24, 15)); ax.axhline(0, color=SOFT, lw=1.2, ls=(0, (6, 4)))
for r, c, n in ((new, PORT, 'New box, port fitted'), (plug, PLUG, 'New box, plug fitted'), (old, OLD, 'Existing box, sizes read from photos')): ax.plot(f, level(r), color=c, label=n)
key(ax, loc='lower right'); tag(ax, 190, 12.2, 'Existing: boom near 140 Hz', (145, 11.7)); tag(ax, 32, 4.5, 'Port: level to about 50 Hz', (52, .3)); tag(ax, 33, -9, 'Plug', (57, -10.6)); save(fig, 'response')

fig, ax = axes('Level (dB)', (-24, 9), (30, 300), (7, 2.7)); ax.axhline(0, color=SOFT, lw=1.2, ls=(0, (6, 4)))
for hz, c, n in ((65, '#8fbdf0', 'Driver resonance 65 Hz'), (97, PORT, '97 Hz, as listed'), (115, '#123f73', '115 Hz')):
    d = dict(DRIVER, Cms=DRIVER['Cms'] * (97 / hz)**2); ax.plot(f, level(ported(d)), color=c, label=n)
key(ax, loc='lower right'); save(fig, 'spread')

fig, ax = axes('Loudest level at 1 m (dB)', (60, 102), (40, 300))
for fn, c, n in ((ported, PORT, 'Port'), (sealed, PLUG, 'Plug')): ax.plot(f, loudest(fn), color=c, label=n)
key(ax, loc='lower right'); save(fig, 'loudest')

fig, ax = axes('Cone movement each way (mm)', (0, 9), (20, 200), (7, 2.7)); ax.set_xticks([20, 30, 40, 50, 60, 80, 100, 150, 200], ['20', '30', '40', '50', '60', '80', '100', '150', '200'])
V = np.sqrt(10 * 4); hp = (f / 38)**2 / np.sqrt(1 + (f / 38)**4)
a, b, c_ = ported(volts=V)['x'], ported(volts=V)['x'] * hp, sealed(volts=V)['x']
ax.plot(f, a, color=PORT, label='Port'); ax.plot(f, b, color=PORT, ls=(0, (1.5, 1.8)), label='Port, with a 38 Hz bass cut-off in software'); ax.plot(f, c_, color=PLUG, label='Plug')
ax.axhline(4, color=SOFT, lw=1.5, ls=(0, (6, 4))); tag(ax, 198, 4.45, 'Limit used here: 4 mm, a guess', ha='right'); key(ax, loc='upper right'); save(fig, 'cone')
print('cone mm at 10 W: port', a.max().round(1), 'at', f[a.argmax()].round(), 'filtered', b.max().round(1), 'plug', c_.max().round(1))

fig, ax = axes('Impedance (ohms)', (0, 32), (30, 500), (7, 2.7))
ax.plot(f, new['Z'], color=PORT, label='Port'); ax.plot(f, plug['Z'], color=PLUG, label='Plug')
key(ax, loc='upper right'); tag(ax, 32, 20, 'The dip between the two humps\nshows the port tuning', (60, 5)); save(fig, 'impedance')

fig, ax = axes('Delay (ms)', (0, 34), (30, 500), (7, 2.5))
for r, c, n in ((new, PORT, 'Port'), (plug, PLUG, 'Plug'), (old, OLD, 'Existing box')): ax.plot(f, r['delay'], color=c, label=n)
key(ax, loc='upper right'); save(fig, 'delay')

# The existing box, side view
WOOD, EDGE = '#e3c79c', '#8a6a3c'
fig, ax = plt.subplots(figsize=(6.6, 3.9)); ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-95, 305); ax.set_ylim(-12, 222)
R = lambda x, y, w_, h, c=WOOD, e=EDGE: ax.add_patch(Rectangle((x, y), w_, h, fc=c, ec=e, lw=.8))
R(0, 0, 183, 12); R(0, 198, 183, 12); R(171, 12, 12, 186); R(0, 12, 12, 148); R(0, 160, 140, 12); R(62, 84, 109, 12)
ax.add_patch(Polygon([(-5, 41), (-5, 149), (0, 149), (0, 136), (18, 130), (52, 125), (52, 65), (18, 60), (0, 54), (0, 41)], fc='#33373c', ec='#191919'))
for p in ([(57, 66), (57, 130)], [(68, 128), (150, 128)], [(155, 136), (155, 184)], [(148, 185), (-26, 185)]): ax.add_patch(FancyArrowPatch(*p, arrowstyle='-|>', mutation_scale=11, color=PORT, lw=2, shrinkA=0, shrinkB=0))
def lab(x, y, s_, xy, ha='left'): ax.annotate(s_, xy, (x, y), ha=ha, va='center', fontsize=8.6, arrowprops=dict(arrowstyle='-', color=SOFT, lw=.7))
lab(-30, 205, 'Slot, about 26 mm', (4, 192), 'right'); lab(-20, 95, 'Driver', (-5, 95), 'right'); lab(200, 166, 'Port shelf', (130, 166)); lab(200, 90, 'Middle shelf', (165, 90)); lab(200, 45, 'Dead-end space', (120, 45)); lab(200, 128, 'Air folds round both shelves', (152, 128))
save(fig, 'old-box')

# Cutting plan for the pair: one 1220 x 610 x 12 sheet and one 610 x 305 x 18 sheet, drawn to one scale
fig, ax = plt.subplots(figsize=(9.6, 7.6)); ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-8, 1228); ax.set_ylim(-395, 655)
def cut(x, y, w_, h, s_): R(x, y, w_, h); ax.text(x + w_ / 2, y + h / 2, s_, ha='center', va='center', fontsize=8.2)
ax.text(0, 622, '12 mm sheet, 1220 x 610', fontsize=10, weight='bold'); R(0, 0, 1220, 610, '#f6f1e7')
for row, box in ((390, 'A'), (172, 'B')):
    x = 8
    for n, l in (('Side', 234), ('Top', 164), ('Side', 234), ('Bottom', 164)): cut(x, row, l, 210, f'{box} {n}\n{l} x 210'); x += l + 6
cut(8, 22, 208, 138, 'A Back\n208 x 138'); cut(222, 22, 208, 138, 'B Back\n208 x 138')
ax.text(1030, 305, 'Spare', ha='center', va='center', fontsize=8.6, color=SOFT)
ax.annotate('', (822, 10), (8, 10), arrowprops=dict(arrowstyle='->', color=SOFT)); ax.text(445, 24, 'Face grain runs this way, so it wraps round the box', va='bottom', fontsize=8.6, color=SOFT)
Y = -380; ax.text(0, -62, '18 mm sheet, 610 x 305', fontsize=10, weight='bold'); R(0, Y, 610, 305, '#f6f1e7')
cut(8, Y + 8, 210, 140, 'A Baffle\n210 x 140'); cut(224, Y + 8, 210, 140, 'B Baffle\n210 x 140'); cut(440, Y + 8, 140, 60, 'A Brace\n140 x 60'); cut(440, Y + 74, 140, 60, 'B Brace\n140 x 60')
for i in range(4): R(8, Y + 158 + i * 21, 180, 15); R(194, Y + 158 + i * 21, 140, 15)
ax.text(8, Y + 250, 'Cleats, 15 wide: 4 at 180 and 4 at 140', va='bottom', fontsize=8.2); ax.text(475, Y + 220, 'Spare: use for the\ndriver recess test', ha='center', va='center', fontsize=8.6, color=SOFT)
save(fig, 'cutting-plan')

# The new box, cut down the middle. section.png is a picture from the 3D Builds design.
P = OUT / 'section.png'
if P.exists():
    im = plt.imread(P); fig, ax = plt.subplots(figsize=(7.2, 4.6)); ax.imshow(im); ax.axis('off'); ax.set_xlim(-190, 1480); ax.set_ylim(915, 30)
    for x, y, s_, xy, ha in ((215, 85, '45 degree edge', (272, 64), 'right'), (215, 365, 'Driver', (300, 365), 'right'), (215, 557, 'Brace', (430, 557), 'right'), (215, 700, 'Port, 34 mm bore,\n165 mm long', (600, 690), 'right'), (215, 820, 'Glued-in baffle', (285, 800), 'right'),
        (1075, 90, 'Cleat and foam seal', (940, 120), 'left'), (1075, 290, 'Speaker terminals', (1022, 290), 'left'), (1075, 480, 'Removable back,\n9 screws', (1000, 480), 'left'), (1075, 790, 'Port swaps with\nthe sealing plug', (1026, 800), 'left')): lab(x, y, s_, xy, ha)
    save(fig, 'new-box')
