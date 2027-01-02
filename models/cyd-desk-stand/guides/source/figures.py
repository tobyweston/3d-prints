"""Draws the guide's pictures into img/.

First export the whole design from 3D Builds as one STL, in assembly order, then run:
  python3 figures.py whole-design.stl
Needs vtk, trimesh, numpy, pillow and matplotlib, and a display (or xvfb-run).
"""
import vtk, numpy as np, trimesh, math, sys
from vtk.util.numpy_support import numpy_to_vtk, vtk_to_numpy
m=trimesh.load(sys.argv[1],process=False)
# the STL lists the bodies in assembly order, so split it where each component begins
mm=m.copy();mm.merge_vertices()
import trimesh.graph as tg
lab=trimesh.graph.connected_component_labels(mm.face_adjacency,node_count=len(mm.faces))
T=mm.triangles; names=['stand','face','board','plug','bs0','bs1','ks0','ks1','f0','f1','f2','f3']
big=[l for l in range(lab.max()+1) if (lab==l).sum()>200]
big.sort(key=lambda l:np.where(lab==l)[0][0]); assert len(big)==12,len(big)
B={n:T[lab==l] for n,l in zip(names,big)}
small=np.isin(lab,big,invert=True); B['face']=np.vstack([B['face'],T[small]])
a=math.radians(38); N=np.array([0,-math.cos(a),math.sin(a)]); U=np.array([0,math.sin(a),math.cos(a)])
start=8*math.tan(math.radians(45)+a/2)+.3; PIV=np.array([0,start*math.sin(a),start*math.cos(a)])
def split_board():
    d=(B['board']-PIV)@N  # depth along panel; board top of pcb is at -6.2
    c=d.mean(1); lo=d.min(1)
    g=B['board']
    lit=(np.abs(c-(-2.15))<.02); glass=(lo>-6.25)&(c>-6.19)&~lit
    back=(d.max(1)<-7.65)&(c<-7.85); pcb=~(lit|glass|back)
    return {'lit':g[lit],'glass':g[glass],'back':g[back],'pcb':g[pcb]}
B.update(split_board())
def rot(tris,deg,axis,at):
    R=trimesh.transformations.rotation_matrix(math.radians(deg),axis,at);return trimesh.transform_points(tris.reshape(-1,3),R).reshape(-1,3,3)
def scene(items,eye,up=(0,0,1),out='out.png',size=(1500,1100),zoom=1.0,bg=(1,1,1),focus=None):
    ren=vtk.vtkRenderer();ren.SetBackground(*bg)
    pts=[]
    for tris,col in items:
        pts.append(tris.reshape(-1,3));t=trimesh.Trimesh(**trimesh.triangles.to_kwargs(tris));t.merge_vertices()
        pd=vtk.vtkPolyData();p=vtk.vtkPoints();p.SetData(numpy_to_vtk(t.vertices.copy(),deep=1));pd.SetPoints(p)
        f=np.hstack([np.full((len(t.faces),1),3),t.faces]).astype(np.int64).ravel()
        ca=vtk.vtkCellArray();from vtk.util.numpy_support import numpy_to_vtkIdTypeArray as q;ca.SetCells(len(t.faces),q(f,deep=1));pd.SetPolys(ca)
        nn=vtk.vtkPolyDataNormals();nn.SetInputData(pd);nn.SetFeatureAngle(28);nn.ConsistencyOff();nn.SplittingOn()
        mp=vtk.vtkPolyDataMapper();mp.SetInputConnection(nn.GetOutputPort());ac=vtk.vtkActor();ac.SetMapper(mp)
        c=tuple(int(col[i:i+2],16)/255 for i in(1,3,5));pr=ac.GetProperty();pr.SetColor(*c);pr.SetAmbient(.32);pr.SetDiffuse(.72);pr.SetSpecular(.12);pr.SetSpecularPower(20);ren.AddActor(ac)
        fe=vtk.vtkFeatureEdges();fe.SetInputData(pd);fe.SetFeatureAngle(28);fe.ManifoldEdgesOff();fe.NonManifoldEdgesOff();fe.BoundaryEdgesOff();fe.ColoringOff()
        em=vtk.vtkPolyDataMapper();em.SetInputConnection(fe.GetOutputPort());em.ScalarVisibilityOff();em.SetResolveCoincidentTopologyToPolygonOffset();ea=vtk.vtkActor();ea.SetMapper(em);ea.GetProperty().SetColor(.1,.11,.13);ea.GetProperty().SetLineWidth(2);ea.GetProperty().SetLighting(False);ren.AddActor(ea)
    P=np.vstack(pts);c=(P.min(0)+P.max(0))/2 if focus is None else np.array(focus)
    cam=ren.GetActiveCamera();e=np.array(eye,float);e/=np.linalg.norm(e);cam.SetFocalPoint(*c);cam.SetPosition(*(c+e*600));cam.SetViewUp(*up);cam.ParallelProjectionOn()
    lk=vtk.vtkLightKit();lk.SetKeyLightIntensity(.95);lk.AddLightsToRenderer(ren)
    w=vtk.vtkRenderWindow();w.SetOffScreenRendering(1);w.SetSize(*size);w.SetMultiSamples(8);w.AddRenderer(ren);ren.ResetCamera()
    r=np.cross(-e,up);r/=np.linalg.norm(r);u=np.cross(r,-e);h=np.ptp(P@u);wd=np.ptp(P@r);cu=(P@u).max()/2+(P@u).min()/2;cr=(P@r).max()/2+(P@r).min()/2
    if focus is None:
        c=c+u*(cu-c@u)+r*(cr-c@r);cam.SetFocalPoint(*c);cam.SetPosition(*(c+e*600))
        cam.SetParallelScale(max(h,wd*size[1]/size[0])/2*1.06/zoom)
    else: cam.SetParallelScale(zoom)
    ren.ResetCameraClippingRange();w.Render()
    g=vtk.vtkWindowToImageFilter();g.SetInput(w);g.ReadFrontBufferOff();wr=vtk.vtkPNGWriter();wr.SetFileName(out);wr.SetInputConnection(g.GetOutputPort());wr.Write()
    ps=cam.GetParallelScale()
    def px(pt):
        q=np.array(pt)-c;k=size[1]/(2*ps);return size[0]/2+(q@r)*k,size[1]/2-(q@u)*k
    return px
ST,FC,PC,GL,LT,BK,CB,SC,FT='#a3a9b0','#6d747d','#e0b93a','#22252a','#3c6ea0','#c4c8cc','#ff8a1f','#dfe3e7','#4a4e54'
def board(off): return [(B[k]+off,c) for k,c in(('pcb',PC),('glass',GL),('lit',LT),('back',BK))]

from PIL import Image,ImageDraw,ImageFont
import os
o=os.path.join(os.path.dirname(os.path.abspath(__file__)),'img','');z=np.zeros(3);OR='#ff8a1f'
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
def mark(f,px,labs=(),arrows=()):
    im=Image.open(o+f).convert('RGB');d=ImageDraw.Draw(im)
    for p,q in arrows:
        (x0,y0),(x1,y1)=px(p),px(q);d.line((x0,y0,x1,y1),fill='#d2541b',width=9);t=math.atan2(y1-y0,x1-x0)
        d.polygon([(x1+14*math.cos(t),y1+14*math.sin(t))]+[(x1-34*math.cos(t+s),y1-34*math.sin(t+s)) for s in(.5,-.5)],fill='#d2541b')
    for txt,p,off in labs:
        x,y=px(p);X,Y=x+off[0],y+off[1];d.line((x,y,X,Y),fill='#20262d',width=4);d.ellipse((x-7,y-7,x+7,y+7),fill='#20262d')
        r=34;d.ellipse((X-r,Y-r,X+r,Y+r),fill='#20262d',outline='white',width=3);d.text((X,Y),txt,font=F(40),fill='white',anchor='mm')
    im.save(o+f,optimize=True)
c=lambda t:(t.reshape(-1,3).min(0)+t.reshape(-1,3).max(0))/2
def feet(off=z):return [(B[f'f{i}']+off,FT) for i in range(4)]
K='#3a3d42'
scene([(B['stand'],K),(B['face'],K)]+board(z)+[(B[f'f{i}'],'#2a2c30') for i in range(4)],(-.62,-1,.42),out=o+'hero.png',size=(1500,1040))
# exploded
e=dict(face=N*80,board=N*40,plug=N*20,bs=N*17,ks=-N*34,ft=np.array([0,0,-16]))
its=[(B['stand'],ST),(B['face']+e['face'],FC)]+board(e['board'])+[(B['plug']+e['plug'],CB)]+[(B[k]+e['bs'],SC) for k in('bs0','bs1')]+[(B[k]+e['ks'],SC) for k in('ks0','ks1')]+feet(e['ft'])
px=scene(its,(-1,-.55,.42),out=o+'exploded.png',size=(1800,1300),zoom=.9)
at=lambda u,w,x:PIV+U*u-N*w+np.array([x,0,0])
mark('exploded.png',px,[('1',at(50,0,20)+e['face'],(40,-130)),('2',np.array([0.,80,3.6]),(-150,-110)),('3',at(46,6.2,-44)+e['board'],(-70,-130)),('4',c(B['plug'][B['plug'][:,:,0].max(1)<-46])+e['plug'],(-150,-60)),
 ('5',c(B['bs0'])+e['bs'],(-110,110)),('6',c(B['ks1'])+e['ks'],(-90,-90)),('7',c(B['f1'])+e['ft'],(-120,60))])
# board into shell, seen from behind with the shell face down
b=N*-14
px=scene([(B['face'],FC)]+board(z)+[(B[k]+b,OR) for k in('bs0','bs1')],-N+np.array([-.35,0,0])+U*-.75,up=U,out=o+'step-board.png',size=(1500,980),zoom=.92)
mark('step-board.png',px,[('A',at(40,11,-46),(150,-60)),('B',at(0,10.4,0),(0,120))])
# cable in the stand
px=scene([(B['stand'],ST),(B['plug'],CB)]+feet(),N+np.array([-.25,0,0])+np.array([0,0,.15]),out=o+'step-cable.png',size=(1500,900))
mark('step-cable.png',px,[('A',at(41,10,-46),(-10,-120)),('B',at(40,13,-31),(0,210)),('C',at(40,13,0),(190,-60))])
# close the case
pv=at(0,10.4,0);dg=-16
S=lambda t:rot(t,dg,[1,0,0],pv)-U*7
px=scene([(S(B['stand']),ST),(B['face'],FC)]+board(z)+[(S(B[f'f{i}']),FT) for i in range(4)]+[(S(B[k])+ -N*22,OR) for k in('ks0','ks1')],(-1,.28,.25),out=o+'step-close.png',size=(1500,1150))
mark('step-close.png',px)
px=scene([(B['stand'],ST),(B['face'],FC),(B['plug'],CB)]+board(z)+feet()+[(B[k],OR) for k in('ks0','ks1')],(-.45,1,.42),out=o+'back.png',size=(1500,1050));mark('back.png',px)
# print positions
px=scene([(B['face'],FC)],-N+np.array([-.5,0,0])+U*-.9,up=-N,out=o+'print-face.png',size=(1000,620));mark('print-face.png',px)
px=scene([(B['stand'],ST)],(-.75,.9,.5),up=(-1,0,0),out=o+'print-stand.png',size=(1000,900));mark('print-stand.png',px)

# Board sizes drawing
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle as R, Circle as C, FancyBboxPatch as F
plt.rcParams['font.family']='DejaVu Sans'
fig,(a,b)=plt.subplots(2,1,figsize=(10,9.6),gridspec_kw={'height_ratios':[3.5,1]})
ink='#222';G='#c2571a';M='#1f5fa8'
def d(ax,x0,y0,x1,y1,t,c,off=(0,0),rot=0):
    ax.annotate('',(x0,y0),(x1,y1),arrowprops=dict(arrowstyle='<->',color=c,lw=1.3,shrinkA=0,shrinkB=0))
    ax.text((x0+x1)/2+off[0],(y0+y1)/2+off[1],t,color=c,ha='center',va='center',fontsize=11,rotation=rot,bbox=dict(fc='white',ec='none',pad=1.5))
# seen from the front, picture upright, USB left
a.add_patch(F((0,0),86,50,boxstyle='round,pad=0,rounding_size=3.5',fc='#e9c84a',ec=ink))
a.add_patch(R((8,0),69.2,50,fc='#2a2b2f',ec=ink))
a.add_patch(R((16.5,3.4),57.6,43.2,fc='#3c5f86',ec='none'));a.text(45.3,12,'lit picture\n57.6 × 43.2',color='white',ha='center',va='center',fontsize=11)
for x in(4,82):
    for y in(4,46):a.add_patch(C((x,y),1.6,fc='white',ec=ink))
a.add_patch(R((-.5,22.1),3,9,fc='#bbb',ec=M,lw=1.6));a.add_patch(R((-.5,32.2),3,7.6,fc='#bbb',ec=G,lw=1.6));
a.add_patch(R((30,50),15,1.5,fc='#bbb',ec=M))
a.text(-2.5,26.6,'USB-C',color=M,ha='right',va='center',fontsize=11);a.text(-2.5,36,'micro-USB\n(assumed)',color=G,ha='right',va='center',fontsize=11);
a.text(37.5,53.5,'microSD, sticks out 1.5',color=M,ha='center',fontsize=11)
d(a,0,-11.5,86,-11.5,'86 board',M);d(a,4,-6,82,-6,'78 between hole centres',M)
d(a,99,0,99,50,'50 board',M,rot=90);d(a,92.5,4,92.5,46,'42 between holes',M,rot=90)
a.set_xlim(-27,103);a.set_ylim(-15,60);a.set_title('Seen from the front (mm)',fontsize=14,loc='left')
# side
b.add_patch(R((0,0),86,1.6,fc='#e9c84a',ec=ink));b.add_patch(R((8,1.6),69.2,4.1,fc='#2a2b2f',ec=ink));b.add_patch(R((1.7,-5.6),7,5.6,fc='#efe9d8',ec=M));b.add_patch(R((-.5,-3.2),8,3.2,fc='#bbb',ec=ink));b.add_patch(R((60,-3.2),25,3.2,fc='#bbb',ec=ink))
b.text(42,3.6,'screen glass, 4.1 in front of the board',color='white',ha='center',va='center',fontsize=10)
d(b,92.5,-5.6,92.5,5.7,'11.3',M,off=(5,0));b.text(42,-3,'tallest part on the back: 5.6',color=M,ha='center',va='center',fontsize=11);b.text(-2.5,.8,'board 1.6',color=M,ha='right',va='center',fontsize=11)
b.set_xlim(-27,103);b.set_ylim(-9,9);b.set_title('From the edge, screen facing up',fontsize=12,loc='left')
for x in(a,b):x.set_aspect('equal');x.axis('off')
fig.text(.05,.02,'Blue: published, or measured by other people.   Orange: assumed from a photo. Check both on the real board.',fontsize=11,color=ink)
fig.tight_layout(rect=(0,.04,1,1));fig.savefig(o+'board-sizes.png',dpi=170,facecolor='white',bbox_inches='tight')
