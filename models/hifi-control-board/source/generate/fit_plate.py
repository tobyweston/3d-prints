
import pcbnew as P, shapely.geometry as g, trimesh, sys
def plate(f,ex=0.0):
    b=P.LoadBoard(f); s=g.box(2,2,68,28).buffer(2,quad_segs=16)
    for fp in b.GetFootprints():
        for p in fp.Pads():
            d=p.GetDrillSize(); c=p.GetPosition(); x,y=c.x/1e6-100,130-c.y/1e6
            w,h=d.x/1e6,d.y/1e6
            if p.GetOrientation().AsDegrees()%180==90: w,h=h,w
            r=min(w,h)/2; o=g.LineString([(x-(w/2-r),y-(h/2-r)),(x+(w/2-r),y+(h/2-r))]) if w!=h else g.Point(x,y)
            s=s.difference(o.buffer(r+ex/2,quad_segs=10))
    return s
if __name__=='__main__':
    s=plate(sys.argv[1],float(sys.argv[3])); m=trimesh.creation.extrude_polygon(s,1.6); m.export(sys.argv[2]); print(m.is_watertight,m.extents,m.volume,len(s.interiors))
