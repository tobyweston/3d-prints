# Writes hifi-control-board.kicad_sch (KiCad 7). Sheet units mm.
import math,uuid,re
L='/usr/share/kicad/symbols/'
U=lambda:str(uuid.uuid4()); ROOT=U()
def sym(lib,n):
    s=open(L+lib+'.kicad_sym').read(); i=s.index(f'(symbol "{n}"'); d=0
    for k in range(i,len(s)):
        d+=(s[k]=='(')-(s[k]==')')
        if d==0: return s[i:k+1]
libs={}; body=[]
def place(lib,n,ref,val,x,y,rot=0,fp='',board=True,rp=None,vp=None,hide_val=False):
    libs[f'{lib}:{n}']=s=sym(lib,n)
    pins={b:tuple(float(v) for v in a.split()[:2]) for a,b in re.findall(r'\(pin \w+ \w+ \(at ([^)]*)\)[\s\S]*?\(number "([^"]*)"',s)}
    c,q=round(math.cos(math.radians(rot))),round(math.sin(math.radians(rot)))
    P={k:(round(x+a*c-b*q,3),round(y-(a*q+b*c),3)) for k,(a,b) in pins.items()}
    rx,ry=rp or (x,y-10); vx,vy=vp or (x,y+10); yn='yes' if board else 'no'
    pw=ref.startswith('#'); rot2=rot if rot in(90,270) else 0
    eff=lambda h:'(effects (font (size 1.5 1.5)) (justify '+('right' if rot in(90,180) else 'left')+')'+(' hide' if h else '')+')'
    body.append(f'''(symbol (lib_id "{lib}:{n}") (at {x} {y} {rot}) (unit 1) (in_bom yes) (on_board {yn}) (dnp no) (uuid {U()})
 (property "Reference" "{ref}" (at {rx} {ry} {rot2}) {eff(pw)})
 (property "Value" "{val}" (at {vx} {vy} {rot2}) {eff(pw or hide_val)})
 (property "Footprint" "{fp}" (at {x} {y} 0) {eff(True)}) (property "Datasheet" "~" (at {x} {y} 0) {eff(True)})
 {" ".join(f'(pin "{k}" (uuid {U()}))' for k in pins)}
 (instances (project "hifi-control-board" (path "/{ROOT}" (reference "{ref}") (unit 1)))))''')
    return P
def wire(*p):
    for a,b in zip(p,p[1:]): body.append(f'(wire (pts (xy {a[0]} {a[1]}) (xy {b[0]} {b[1]})) (stroke (width 0) (type default)) (uuid {U()}))')
def lab(t,p,d='l'):   # d: side of the pin the label sits on
    dx=-5.08 if d=='l' else 5.08; e=(p[0]+dx,p[1]); wire(p,e)
    a,j=(180,'right') if d=='l' else (0,'left')
    body.append(f'(global_label "{t}" (shape passive) (at {e[0]} {e[1]} {a}) (effects (font (size 1.27 1.27)) (justify {j})) (uuid {U()}))')
G=[0]
def gnd(p,*via):
    wire(p,*via) if via else None; e=via[-1] if via else p; G[0]+=1
    place('power','GND',f'#PWR{G[0]:02}','GND',*e)
def nc(p): body.append(f'(no_connect (at {p[0]} {p[1]}) (uuid {U()}))')
def dot(p): body.append(f'(junction (at {p[0]} {p[1]}) (diameter 0) (color 0 0 0 0) (uuid {U()}))')
def text(t,x,y,z=1.5,b=False): body.append(f'(text "{t}" (at {x} {y} 0) (effects (font (size {z} {z}){" bold" if b else ""}) (justify left bottom)) (uuid {U()}))')
def frame(x0,y0,x1,y1,t): body.append(f'(rectangle (start {x0} {y0}) (end {x1} {y1}) (stroke (width 0.15) (type dash)) (fill (type none)) (uuid {U()}))'); text(t,x0+2,y0+5,2.2,True)
g=1.27
H='Connector_PinHeader_2.54mm:PinHeader_1x0%d_P2.54mm_Vertical'
# 1 amp header
frame(12,14,98,80,'1  Ribbon to amp header P6')
X,Yy=g*41,g*36
j=place('Connector_Generic','Conn_02x05_Odd_Even','J1','To DigiAMP+ P6',X,Yy,fp='Connector_IDC:IDC-Header_2x05_P2.54mm_Vertical',rp=(X-2,Yy-10.5),vp=(X-10,Yy+10.5))
for p,n in {'1':'ENC_A_GPIO23','3':'ENC_B_GPIO24','7':'SCL_GPIO3','9':'SDA_GPIO2'}.items(): lab(n,j[p],'l')
nc(j['5']); nc(j['2']); lab('KNOB_GPIO25',j['4'],'r'); lab('3V3',j['6'],'r')
e=j['8'];f=j['10']; wire(e,(e[0]+5.08,e[1]),(f[0]+5.08,f[1])); wire(f,(f[0]+5.08,f[1])); dot((f[0]+5.08,f[1])); gnd((f[0]+5.08,f[1]),(f[0]+5.08,f[1]+5.08))
text('Pin 2 is the amp mute (GPIO22). Pin 5 is 5 V. Neither is used here.',15,76,1.4)
# 2 knob
frame(102,14,190,80,'2  Volume knob')
X=g*116
s=place('Device','RotaryEncoder_Switch','SW1','Bourns PEC11 style',X,Yy,fp='Rotary_Encoder:RotaryEncoder_Alps_EC12E-Switch_Vertical_H20mm',rp=(X-3,Yy-8),vp=(X-11,Yy+9))
lab('ENC_A_GPIO23',s['A']); lab('ENC_B_GPIO24',s['B']); c=s['C']; wire(c,(c[0]-2.54,c[1]),(c[0]-2.54,c[1]+10.16)); gnd((c[0]-2.54,c[1]+10.16))
q=s['S1']; wire(q,(q[0]+2.54,q[1])); gnd((q[0]+2.54,q[1]),(q[0]+2.54,q[1]-5.08),(q[0]+10.16,q[1]-5.08),(q[0]+10.16,q[1])); lab('KNOB_GPIO25',s['S2'],'r')
text('Pull-ups are inside the Pi, switched on by software.',105,76,1.4)
# 3 light
frame(194,14,285,106,'3  Power light')
X,Y3=g*188,g*28
r=place('Device','R','R1','330R',X,Y3+g*9,180,fp='Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal',rp=(X+3,Y3+g*8),vp=(X+3,Y3+g*10))
wire(r['2'],(X,Y3)); lab('3V3',(X,Y3),'l')
d=place('Device','LED','D1','Green 2x5',X,Y3+g*18,90,fp='LED_THT:LED_Rectangular_W5.0mm_H2.0mm',rp=(X+5,Y3+g*19),vp=(X+5,Y3+g*21)); wire(r['1'],d['2']); gnd(d['1'],(X,d['1'][1]+2.54))
text('Lit whenever the amp has power.',197,84,1.4); text('Stays lit after a shutdown, until the',197,89,1.4); text('supply is switched off at the wall.',197,94,1.4)
text('About 3.6 mA at 3.3 V.',197,100,1.4)
# 4 power
frame(12,84,190,136,'4  ON button')
Y4=g*82; X=g*50
M=(g*62,Y4); lab('SCL_GPIO3',M,'l')
B=place('Switch','SW_Push','SW2','Momentary button',g*62,Y4+g*8,90,board=False,rp=(g*62+5,Y4+g*6.5),vp=(g*62+5,Y4+g*8.5))
t,u=sorted((B['1'],B['2']),key=lambda p:p[1]); wire(M,t); gnd(u); text('on the front panel, plugs into J2',g*62+5,Y4+g*11.5,1.3); dot(M)
J2=place('Connector_Generic','Conn_01x02','J2','Button plug',g*116,Y4,fp=H%2,rp=(g*116+4,Y4),vp=(g*116+4,Y4+3)); wire(M,J2['1']); gnd(J2['2'],(J2['2'][0]-2.54,J2['2'][1]),(J2['2'][0]-2.54,J2['2'][1]+5.08))
text('A press pulls GPIO3 low, which starts a halted Pi. To shut down, hold the volume knob for 3 seconds.',15,128,1.4)
text('GPIO3 is also the amp control clock, so the button must spring back.',15,133,1.4)
# 5 IR wire
Y5=g*126
frame(12,140,98,190,'5  Optional wire for infrared')
a=place('Connector_Generic','Conn_01x01','J3','Pi pin 11',g*50,Y5,fp=H%1,rp=(g*50+4,Y5-1),vp=(g*50+4,Y5+2)); lab('IR_GPIO17',a['1'])
text('Only needed if J5 is fitted. Leave empty for now.',15,186,1.4)
# 6 options
frame(102,140,175,190,'6  Optional, leave empty for now')
a=place('Connector_Generic','Conn_01x04','J4','I2C display',g*101,Y5,fp=H%4,rp=(g*101-2,Y5-6),vp=(g*101-3,Y5+9))

for p,n in (('1','GND'),('2','3V3'),('3','SCL_GPIO3'),('4','SDA_GPIO2')): lab(n,a[p])
a=place('Connector_Generic','Conn_01x03','J5','IR receiver',g*128,Y5,fp=H%3,rp=(g*128-2,Y5-6),vp=(g*128-6,Y5+7))
for p,n in (('1','IR_GPIO17'),('2','GND'),('3','3V3')): lab(n,a[p])
text('J4: SSD1306 type screen. J5: TSOP38238 type receiver.',105,186,1.4)
out=f'''(kicad_sch (version 20230121) (generator eeschema) (uuid {ROOT}) (paper "A4")
(title_block (title "Hifi control board") (date "2027-01-02") (rev "4.1") (company "(c) Toby Weston 2027") (comment 1 "Checked in software only. Not built or powered.") (comment 2 "P6 pinout: IQaudIO User Guide v20, page 34"))
(lib_symbols {" ".join(v.replace(f'(symbol "{k.split(":")[1]}"',f'(symbol "{k}"',1) for k,v in libs.items())})
{chr(10).join(body)}
(sheet_instances (path "/" (page "1"))))'''
open('hifi-control-board.kicad_sch','w').write(out)
