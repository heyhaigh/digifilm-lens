"""Sample the exported STL bores against a nominal 2.5 mm long reference stem.
Run in the output directory after make_m25.py. Requires NumPy.
"""
import numpy as np
from pathlib import Path
import sys

PITCH = 0.75
def sample(path):
    f=np.fromfile(path,offset=84,dtype=[("normal","<3f4"),("tri","<f4",(3,3)),("bits","<u2")])
    t=f['tri'].astype(float)
    wall=t[(np.hypot(t[:,:,0],t[:,:,1])<13.1).all(axis=1)]
    assert len(wall)==240*192*2
    x=np.vstack([wall.reshape(-1,3),wall.mean(axis=1),((wall+np.roll(wall,1,axis=1))/2).reshape(-1,3)])
    radii=np.hypot(x[:,0],x[:,1])
    theta=np.arctan2(x[:,1],x[:,0])
    # Check the height profile at a fixed azimuth with actual mesh vertices.
    v=np.unique(wall.reshape(-1,3),axis=0)
    v=v[(np.abs(v[:,1])<1e-6)&(v[:,0]>0)]
    v=v[np.argsort(v[:,2])]
    assert len(v)==193 and np.allclose(v[36:157,2]-v[:121,2],PITCH)
    assert np.max(abs(v[37:120,0]-v[73:156,0]))<1e-5
    # Capture progressively deeper z intervals as a 25 mm stem advances.
    def gap(height,turns):
        # turns and translation both measured from a seated shoulder.
        valid=(x[:,2]<=2.50+height+1e-6) & (x[:,2]>=height-1e-6)
        phase=np.abs(((x[valid,2]-height)/PITCH-theta[valid]/(2*np.pi)+turns+.5)%1-.5)
        external=12.5-np.clip((phase-1/16)*PITCH*np.sqrt(3),0,0.61343*PITCH)
        return (radii[valid]-external).min()
    smallest=min(gap(-d*PITCH/360,-d/360) for d in range(0,1201,30))
    blocked=gap(0,0.5)
    assert smallest>0 and blocked<0
    print(path.name, "correct lead min gap", round(smallest,4), "mm, half-turn control",round(blocked,4),"mm")
if __name__=='__main__':
    out=Path(sys.argv[1] if len(sys.argv)>1 else '.')
    for number in (1,2,3):
        sample(out/("DigiFilm_M25x075_"+"I"*number+".stl"))
