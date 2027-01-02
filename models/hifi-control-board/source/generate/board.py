import sys; sys.argv=['board_parts.py','90']
exec(open('board_parts.py').read())
def tr(net,layer,pts,w=.4):
    for a,c in zip(pts,pts[1:]):
        t=P.PCB_TRACK(b); t.SetStart(V(*a)); t.SetEnd(V(*c)); t.SetWidth(mm(w)); t.SetLayer(layer); t.SetNet(nets[net]); b.Add(t)
tr('ENC_A_GPIO23',P.B_Cu,[(41.08,13.73),(41.08,10.5),(44.08,7.5),(59.5,7.5)])
tr('ENC_B_GPIO24',P.B_Cu,[(38.54,13.73),(38.54,8),(41.54,5),(62,5),(64.5,7.5)])
tr('KNOB_GPIO25',P.B_Cu,[(38.54,16.27),(38.54,20),(43,24.46),(62.04,24.46),(64.5,22)])
B,Fr=P.B_Cu,P.F_Cu
tr('3V3',Fr,[(36,16.27),(36,18.5),(31,23.5),(20.66,23.5),(19.16,25)])
tr('3V3',Fr,[(36,16.27),(34.73,15),(34.73,3.65),(34.08,3)],.3)
tr('3V3',Fr,[(34.73,6.2),(47.88,6.2),(51.08,3)],.3)
tr('SCL_GPIO3',Fr,[(33.46,13.73),(31.7,11.97),(22.76,11.97),(18,16.73)])
tr('SCL_GPIO3',B,[(33.46,13.73),(33.46,4.92),(31.54,3)])
tr('SDA_GPIO2',B,[(30.92,13.73),(30.92,4.92),(29,3)])
tr('IR_GPIO17',Fr,[(22,8),(23.5,8),(25,6.5),(25,3),(26.8,1.2),(44.2,1.2),(46,3)],.3)
tr('LED_A',B,[(9,25),(7.39,23.39),(7.39,15)])
# outline with 2 mm corners
R=2; W=72   # the right edge is 2 mm past the holes' symmetric position, for the knob's lug slot
def seg(a,c):
    s=P.PCB_SHAPE(b); s.SetShape(P.SHAPE_T_SEGMENT); s.SetStart(V(*a)); s.SetEnd(V(*c)); s.SetLayer(P.Edge_Cuts); s.SetWidth(mm(.1)); b.Add(s)
for a,c in [((R,0),(W-R,0)),((W,R),(W,30-R)),((W-R,30),(R,30)),((0,30-R),(0,R))]: seg(a,c)
import math
for cx,cy,a0 in [(W-R,R,270),(W-R,30-R,0),(R,30-R,90),(R,R,180)]:
    pt=lambda d:V(cx+R*math.cos(math.radians(d)),cy+R*math.sin(math.radians(d)))
    s=P.PCB_SHAPE(b); s.SetShape(P.SHAPE_T_ARC); s.SetArcGeometry(pt(a0),pt(a0+45),pt(a0+90)); s.SetLayer(P.Edge_Cuts); s.SetWidth(mm(.1)); b.Add(s)
def text(t,x,y,back=False,h=1.1):
    q=P.PCB_TEXT(b); q.SetText(t); q.SetPosition(V(x,y)); q.SetLayer(P.B_SilkS if back else P.F_SilkS); q.SetMirrored(back)
    q.SetTextSize(P.VECTOR2I(mm(h),mm(h))); q.SetTextThickness(mm(.16)); b.Add(q)
text('HIFI CONTROL v4.1  FRONT',43,27.6); text('LIGHT',5.8,18.6); text('-',2.2,15,h=1.5); text('330R',14.08,22.6); text('VOLUME / PRESS',46,21.5)
text('REAR',60,27.6,True); text('AMP P6',36,20.7,True); text('1',47.4,13.7,True)
text('ON BUTTON',18,22.2,True)
text('IR TO PI PIN 11',17.5,5.3,True,.9)
text('BUTTON = ON, HOLD KNOB = OFF',31,27.6,True)
text('DISPLAY',32.8,6.9,True,.9); text('GND 3V3 SCL SDA',32.8,5.3,True,.8)
text('IR',48.5,6.9,True,.9); text('3V3 GND OUT',48.5,5.3,True,.8)
text('(c) Toby Weston 2027',39,9.2); text('github.com/tobyweston/3d-prints',39,7,h=.9); text('+',10,15,h=1.5)
# rear: what each ribbon pin does, and the volume control's pins, for soldering and meter checks
text('1 KNOB A  3 KNOB B  4 PRESS',36,25.9,True,1); text('6 3V3  7 ON/SCL  9 SDA  8,10 GND',36,24.4,True,1); text('2,5 NOT USED',36,22.9,True,1)
text('A',59.5,9.5,True,1); text('GND',62,9.5,True,.8); text('B',64.5,9.5,True,1); text('GND',59.5,20,True,.8); text('PRESS',64.5,20,True,.8)
text('TIGHTEN NUT,',59,4.3,True,.9); text('THEN SOLDER',59,2.9,True,.9)
enc.Reference().SetVisible(False)
for f in b.GetFootprints():
    if f is not enc: f.Reference().SetVisible(False)
for layer in (P.F_Cu,P.B_Cu):
    z=P.ZONE(b); z.SetLayer(layer); z.SetNet(nets['GND']); o=z.Outline(); o.NewOutline()
    for p in [(.5,.5),(W-.5,.5),(W-.5,29.5),(.5,29.5)]: o.Append(V(*p))
    z.SetLocalClearance(mm(.3)); z.SetMinThickness(mm(.25)); z.SetPadConnection(P.ZONE_CONNECTION_THERMAL); z.SetThermalReliefGap(mm(.4)); z.SetThermalReliefSpokeWidth(mm(.5)); b.Add(z)
P.SaveBoard('hifi-control-board.kicad_pcb',b)
b=P.LoadBoard('hifi-control-board.kicad_pcb'); b.BuildConnectivity(); P.ZONE_FILLER(b).Fill(b.Zones()); P.SaveBoard('hifi-control-board.kicad_pcb',b)
b=P.LoadBoard('hifi-control-board.kicad_pcb'); b.BuildConnectivity()
print('unrouted',b.GetConnectivity().GetUnconnectedCount(False))
P.WriteDRCReport(b,'drc.txt',P.EDA_UNITS_MILLIMETRES,True); print(open('drc.txt').read())
