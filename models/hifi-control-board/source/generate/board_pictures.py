"""Draws the guide's front and rear board pictures. Run beside hifi-control-board.kicad_pcb: python3 board_pictures.py OUT_DIR"""
import io, subprocess, sys, cairosvg, pcbnew as P
from PIL import Image, ImageChops, ImageDraw
W, H, K = 72, 30, 24
b = P.LoadBoard('hifi-control-board.kicad_pcb')
def layer(name, mirror):
    subprocess.run(['kicad-cli', 'pcb', 'export', 'svg', 'hifi-control-board.kicad_pcb', '-l', name, '--page-size-mode', '2', '--exclude-drawing-sheet', '--black-and-white', '-o', 'x.svg'], check=True, capture_output=True)
    i = Image.open(io.BytesIO(cairosvg.svg2png(url='x.svg', output_width=W * K, background_color='white'))).convert('L').resize((W * K, H * K))
    i = ImageChops.invert(i)
    return i.transpose(Image.FLIP_LEFT_RIGHT) if mirror else i
for side, out in (('F', 'front'), ('B', 'rear')):
    m = side == 'B'
    shape = Image.new('L', (W * K, H * K), 0); ImageDraw.Draw(shape).rounded_rectangle([0, 0, W * K - 1, H * K - 1], 2 * K, fill=255)
    d = ImageDraw.Draw(shape)
    for f in b.GetFootprints():
        for p in f.Pads():
            c, s = p.GetPosition(), p.GetDrillSize(); x, y = (c.x / 1e6 - 100) * K, (c.y / 1e6 - 100) * K; w, h = s.x / 1e6 * K, s.y / 1e6 * K
            if p.GetOrientation().AsDegrees() % 180 == 90: w, h = h, w
            if m: x = W * K - x
            d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], min(w, h) / 2, fill=0)
    i = Image.new('RGB', shape.size, '#236a41')
    i.paste('#deb95a', mask=layer(side + '.Mask', m)); i.paste('white', mask=layer(side + '.Silkscreen', m))
    Image.composite(i, Image.new('RGB', shape.size, 'white'), shape).save(f'{sys.argv[1]}/board-{out}.png')
