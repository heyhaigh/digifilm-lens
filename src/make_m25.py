"""DigiFilm, scalloped 35.0 mm sleeve with an experimental female M25 x 0.75.
Run with Python 3.10+ to generate three individual STLs and a combined plate.
Millimetres. Bed at z=0, step-up ring enters from below. No extra packages.
"""
from math import cos, sin, tau, sqrt, hypot
from pathlib import Path
import struct

N = 240
PITCH = 0.75
FACE = 4.0
RADIAL = [0.10, 0.16, 0.22]
STEPS_MM = 48
LABEL_DEPTH = 0.48
PITCH_BETWEEN_PARTS = 54.0
STEM = "DigiFilm_M25x075"
ORDER = ("I", "II", "III")

def point(i, r, z):
    a = tau * (i % N) / N
    return (r*cos(a), r*sin(a), z)

def thread(i, z, allowance):
    # Single-start, right-hand ISO basic female profile, relief at both ends.
    # Keep a full-diameter through bore at the runout for long, straight stems.
    u = abs((z / PITCH - i / N + 0.5) % 1 - 0.5)
    depth = sqrt(3)*PITCH * min(5/16, max(0, u - 1/16))
    return 12.5 + allowance + max(-depth, 0.32-z, z-FACE+0.20)

def section(i, arc, allowance):
    # V4.2 scallop, 153 degree tapered sleeve and flat seating plane.
    i %= N
    a = tau*i/N
    w = 20.18 + 0.32*cos(24*a)
    u = min(1.0, max(0.0, (abs(i-60)-30)/21))
    h = FACE + 5 - 4*u*u*(3-2*u)
    outer = [(w-.2,0),(w,.2),(w,FACE-.25),(w-.25,FACE)]
    sleeve = [(19.5,FACE),(19.5,h-.32),(19.18,h),
              (17.82,h),(17.5,h-.32),(17.5,FACE)]
    # Rear annulus between r=13.45 and 17.15 carries the recessed label.
    outside = outer + (sleeve if arc else sleeve[::5]) + [(17.15,FACE)]
    inside = [(13.45,FACE)] + [(thread(i,k/STEPS_MM,allowance),k/STEPS_MM)
             for k in range(round(FACE*STEPS_MM),-1,-1)] + [outer[0]]
    return [[point(i,*p) for p in path] for path in (outside,inside)]

def patterns(number):
    # Numerals and tally bars, recessed on the open side of the camera face.
    glyphs = [('111','001','111','100','111'),('111','100','111','001','111')]
    rows = [''] * 5
    for k in range(5):
        line = '0'.join(g[k] for g in glyphs) + '00' + '0'.join('1'*number)
        rows[k] = ''.join(2*c for c in line)
    start = 3*N//4-len(rows[0])//2
    return {(start+i,j) for j,row in enumerate(rows) for i,p in enumerate(row) if p=='1'}

def quad(a,b,c,d):
    return [(a,b,c),(a,c,d)]

def make(number):
    allowance = RADIAL[number-1]
    tris = []
    marks = patterns(number)
    edges = {}
    for i in range(N):
        arc = 9 <= i < 111
        left,right = [section(j,arc,allowance) for j in (i,i+1)]
        for a,b in zip(left,right):
            for k in range(len(a)-1):
                tris.extend(quad(a[k],b[k],b[k+1],a[k+1]))
        # Recessed text. Build the upper skin, then close each depth step.
        for k in range(5):
            z = FACE - (LABEL_DEPTH if (i,k) in marks else 0)
            r1,r2 = 13.45+0.74*k, 13.45+0.74*(k+1)
            a,b,c,d = (point(i,r2,z),point(i+1,r2,z),point(i+1,r1,z),point(i,r1,z))
            tris.extend(quad(a,b,c,d))
            if z < FACE:
                for aa,bb in [(a,b),(b,c),(c,d),(d,a)]:
                    if (bb,aa) in edges:
                        del edges[(bb,aa)]
                    else:
                        edges[(aa,bb)] = True
    for a,b in edges:
        tris.extend(quad(b,a,(*a[:2],FACE),(*b[:2],FACE)))
    for i in (9,111):
        end = section(i,True,allowance)[0][4:10]
        if i == 111:
            end.reverse()
        for k in range(1,5):
            tris.append((end[0],end[k],end[k+1]))
    return tris

def write_stl(filename, bodies):
    pack = struct.Struct('<12fH').pack
    with open(filename,'wb') as f:
        f.write(struct.pack('<80sI',b'DigiFilm M25 x 0.75 RH | experimental | mm',
                            sum(len(t) for t,_ in bodies)))
        for triangles,dx in bodies:
            for a,b,c in triangles:
                u = [q-p for p,q in zip(a,b)]
                v = [q-p for p,q in zip(a,c)]
                n = [u[i-2]*v[i-1]-u[i-1]*v[i-2] for i in range(3)]
                l = hypot(*n)
                f.write(pack(*(x/l for x in n),a[0]+dx,*a[1:],b[0]+dx,*b[1:],
                             c[0]+dx,*c[1:],0))

def build(directory):
    directory = Path(directory)
    directory.mkdir(exist_ok=True,parents=True)
    plate = []
    for index,key in enumerate(ORDER):
        tris = make(index+1)
        write_stl(directory/f'{STEM}_{key}.stl',[(tris,0)])
        plate.append((tris,(index-1)*PITCH_BETWEEN_PARTS))
    write_stl(directory/f'{STEM}_Plate.stl',plate)

if __name__=='__main__':
    import sys
    build(sys.argv[1] if len(sys.argv)>1 else '.')
