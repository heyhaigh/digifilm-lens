"""Generate Band 01 and check nominal CAD alignment with M25-B, in mm."""
import argparse
from zipfile import ZipFile
from io import BytesIO
from pathlib import Path
import numpy as np, trimesh as tm
import manifold3d as m
from math import pi, tau, sin, cos, hypot
N=240
RELAX=.985
OFF=.4
def smooth(t):
    t=min(1,max(0,t))
    return t*t*(3-2*t)
def rim(i):
    return 20.18+.32*cos(tau*i/10)
def elev(i):
    return 90-abs(1.5*(i%240)-90) if (i%240)<=180 else 1.5*(i%240)-360
def top(i):
    a=elev(i)
    if a>54:
        return 3.2-1.2*smooth((a-54)/22.5)
    return 3.2+4*smooth(a/16.5)*smooth((37.5-a)/16.5)
def profile(i,z,installed=False):
    a=pi*i/120
    relieved = smooth((elev(i)-54)/22.5)
    f=min(1,max(0,(z-3.6)/1.4))
    # straighten the free flap at the tip and ease it into a single-wall blade
    r=(1-f)*rim(i)+f*20.19
    w=(1-f)*(1.26-.48*relieved)+f*.78
    return r*(1 if installed else RELAX),w
def band(installed=False):
    pts=[];fs=[];lookup={}
    def vert(i,k,z):
        i=i%240;a=pi*i/120
        z=min(top(i),z)
        if (i,k,z) not in lookup:
            r,w=profile(i,z,installed);R=r+w*k
            lookup[(i,k,z)]=len(pts)
            pts.append([R*cos(a),R*sin(a),z+(OFF if installed else 0.)])
        return lookup[(i,k,z)]
    def quad(a,b,c,d):
        for face in ((a,b,c),(a,c,d)):
            if len(set(face))==3:fs.append(face)
    zz=[0,2,3.2,3.6,4.0,4.4,4.6,5,6,7,7.2]
    for i in range(N):
        for z,z1 in zip(zz,zz[1:]):
            quad(vert(i,1,z),vert(i+1,1,z),vert(i+1,1,z1),vert(i,1,z1))
            quad(vert(i,0,z1),vert(i+1,0,z1),vert(i+1,0,z),vert(i,0,z))
        quad(vert(i,0,0),vert(i+1,0,0),vert(i+1,1,0),vert(i,1,0))
        quad(vert(i,1,7.2),vert(i+1,1,7.2),vert(i+1,0,7.2),vert(i,0,7.2))
    return tm.Trimesh(pts,fs,process=False)
def solid(t):
    assert t.is_volume and t.euler_number==0 and t.body_count==1
    a=m.Manifold(m.Mesh(t.vertices.astype('float32'),t.faces.astype('uint32')))
    assert a.status()==m.Error.NoError and a.genus()==1
    return a
if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("carrier_zip", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(exist_ok=True, parents=True)
    name = args.output / "DigiFilm-M25-B-TPU-Band-01.stl"
    with ZipFile(args.carrier_zip) as archive:
        raw = archive.read("DigiFilm-M25-B-Carrier.stl")
    a=band()
    a.export(name)
    b=tm.load_mesh(name)
    print('faces',len(b.faces),'volume',b.volume,'bounds',b.bounds)
    c=tm.load_mesh(BytesIO(raw),file_type='stl')
    print('host',c.extents)
    base=solid(c)
    contact=solid(b).translate((0,0,OFF))
    fitted=solid(band(True))
    # reference rim vertices match the STL, from front to rear on its straight wall
    pts=c.vertices
    for z in [.2,3.75]:
        idx=np.isclose(pts[:,2],z)&(np.linalg.norm(pts[:,:2],axis=1)>19.8)
        rim_actual=pts[idx,:2]
        ref=np.array([[rim(i)*cos(tau*i/N),rim(i)*sin(tau*i/N)] for i in range(N)])
        assert len(rim_actual)==240 and np.linalg.norm(rim_actual[None,:,:]-ref[:,None,:],axis=2).min(1).max()<2e-6
    for layer in np.arange(.1,7.2,.2):
        a=solid(b).slice(float(layer));loops=a.to_polygons()
        assert len(loops)==(1 if 2<layer<3.2 else 2) and a.area()>1, (layer,len(loops),a.area())
    print('36 sections match the grip, finder relief and separate flaps')
    print('relaxed interference placed on grip', (contact^base).volume())
    print('nominal mounted overlap mm3',(fitted^base).volume())
    print('if one half scallop out of phase mm3',(fitted.rotate((0,0,7.5))^base).volume())
    assert (fitted^base).volume()<1e-4 and (fitted.rotate((0,0,7.5))^base).volume()>5
    upper=m.Manifold.cube((56,56,8)).translate((-28,-28,4.0005))
    print('relaxed above rear face overlap',(contact^base^upper).volume())
    assert (contact^base^upper).volume()<1e-7
    print('total height from face',max(top(i) for i in range(240))+OFF-4,'mm')
    print('fitted finder radius',band(True).bounds[1][1],'vs',c.bounds[1][1])
