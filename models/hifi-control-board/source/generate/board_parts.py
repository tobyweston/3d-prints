import pcbnew as P, sys
mm=P.FromMM
def V(x,y): return P.VECTOR2I(mm(100+x),mm(130-y))   # front view, origin bottom left, y up
b=P.BOARD(); L='/usr/share/kicad/footprints/'
ds=b.GetDesignSettings(); ds.SetBoardThickness(mm(1.6)); ds.m_TrackMinWidth=mm(.25); ds.m_CopperEdgeClearance=mm(.4)
nets={}
for n in 'GND 3V3 ENC_A_GPIO23 ENC_B_GPIO24 KNOB_GPIO25 SCL_GPIO3 SDA_GPIO2 IR_GPIO17 LED_A'.split():
    k=P.NETINFO_ITEM(b,n); b.Add(k); nets[n]=k
def put(lib,name,ref,val,rot,at,pin,mp,back=False):
    f=P.FootprintLoad(L+lib+'.pretty',name); f.SetFPID(P.LIB_ID(lib,name)); f.SetReference(ref); f.SetValue(val); b.Add(f)
    if back: f.Flip(f.GetPosition(),False)
    f.SetOrientationDegrees(rot)
    # centre on the mean of chosen pads
    ps=[p.GetPosition() for p in f.Pads() if p.GetNumber() in pin]
    c=V(*at); f.SetPosition(P.VECTOR2I(c.x-sum(q.x for q in ps)//len(ps),c.y-sum(q.y for q in ps)//len(ps)))
    for p in f.Pads():
        if p.GetNumber() in mp: p.SetNet(nets[mp[p.GetNumber()]])
    f.Value().SetVisible(False)
    return f
enc=put('Rotary_Encoder','RotaryEncoder_Alps_EC12E-Switch_Vertical_H20mm','SW1','Encoder',90,(62,15),['MP'],{'A':'ENC_A_GPIO23','B':'ENC_B_GPIO24','C':'GND','S2':'KNOB_GPIO25','S1':'GND','MP':'GND'})
# Measured control: PEC11-style, 12.5 x 13.2 mm body. Wider slots take lugs 11.2 to 12.5 mm apart; bigger pin holes take bent pins
enc.SetValue('PEC11-style, photo-measured')
for p in enc.Pads():
    if p.GetNumber()=='MP':
        q=p.GetPosition(); c=V(62,15); p.SetPosition(P.VECTOR2I(c.x+(1 if q.x>c.x else -1)*mm(5.8),c.y)); p.SetLocalCoord(); p.SetDrillSize(P.VECTOR2I(mm(3.0),mm(2.2))); p.SetSize(P.VECTOR2I(mm(3.8),mm(3.0)))
    else: p.SetDrillSize(P.VECTOR2I(mm(1.2),mm(1.2))); p.SetSize(P.VECTOR2I(mm(2.0),mm(2.0)))
led=put('LED_THT','LED_Rectangular_W5.0mm_H2.0mm','D1','Green',0,(6.12,15),['1','2'],{'1':'GND','2':'LED_A'})
r=put('Resistor_THT','R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal','R1','330R',0,(14.08,25),['1','2'],{'1':'LED_A','2':'3V3'})
j=put('Connector_IDC','IDC-Header_2x05_P2.54mm_Vertical','J1','TO AMP P6',90,(36,15),[str(i) for i in range(1,11)],{'1':'ENC_A_GPIO23','3':'ENC_B_GPIO24','4':'KNOB_GPIO25','6':'3V3','7':'SCL_GPIO3','8':'GND','9':'SDA_GPIO2','10':'GND'},True)
H='Connector_PinHeader_2.54mm'; PH='PinHeader_1x0%d_P2.54mm_Vertical'
k=put(H,PH%2,'J2','ON BUTTON',0,(18,18),['1','2'],{'1':'SCL_GPIO3','2':'GND'},True)
j3=put(H,PH%1,'J3','IR WIRE (option)',0,(22,8),['1'],{'1':'IR_GPIO17'},True)
j4=put(H,PH%4,'J4','DISPLAY (option)',90,(32.81,3),list('1234'),{'1':'GND','2':'3V3','3':'SCL_GPIO3','4':'SDA_GPIO2'},True)
j5=put(H,PH%3,'J5','IR (option)',270,(48.54,3),list('123'),{'1':'IR_GPIO17','2':'GND','3':'3V3'},True)
for i,(x,y) in enumerate([(3,3),(67,3),(3,27),(67,27)]):
    h=P.FootprintLoad(L+'MountingHole.pretty','MountingHole_2.7mm_M2.5'); h.SetReference(f'H{i+1}'); h.Reference().SetVisible(False); h.Value().SetVisible(False); h.SetPosition(V(x,y)); b.Add(h)
pos={}
for f in b.GetFootprints():
    for p in f.Pads():
        q=p.GetPosition(); pos.setdefault(f.GetReference()+'.'+p.GetNumber(),[]).append((round(q.x/1e6-100,3),round(130-q.y/1e6,3)))
if __name__=='__main__' and len(sys.argv)>2:
    for a,c in pos.items(): print(a,c)
