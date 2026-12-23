"""Membuat model 3D (STEP) semua modul. python3 models.py <folder 3d>
Koordinat: titik asal = anchor footprint, X kanan, Y ke atas (kebalikan KiCad), Z naik dari permukaan atas PCB."""
import cadquery as cq,sys,os
from design import u1,P
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
C=dict(hitam=(.1,.1,.11),emas=(.85,.68,.25),perak=(.78,.79,.8),pcbhitam=(.08,.09,.12),ungu=(.36,.12,.42),biru=(.08,.2,.5),
       hijau=(.1,.35,.18),merah=(.75,.08,.08),putih=(.93,.93,.9),abu=(.35,.35,.37),coklat=(.45,.3,.15),kuning=(.9,.75,.1))
def B(x0,y0,z0,x1,y1,z1): return cq.Workplane('XY').box(x1-x0,y1-y0,z1-z0,centered=False).translate((x0,y0,z0))
class M:
    def __init__(s): s.p=[]
    def add(s,shape,c): s.p.append((shape,c)); return s
    def boxes(s,l,c):
        s.add(cq.Workplane(obj=cq.Compound.makeCompound([B(*b).val() for b in l])),c); return s
    def save(s,n):
        a=cq.Assembly(name=n)
        for i,(sh,c) in enumerate(s.p): a.add(sh,name=f'{c}{i}',color=cq.Color(*C[c]))
        a.save(f'{out}/{n}.step'); print(n,os.path.getsize(f'{out}/{n}.step')//1024,'KB')
def text(m,t,x,y,z,s,c='putih',rot=0):
    m.add(cq.Workplane('XY').text(t,s,.06,font='DejaVu Sans').rotate((0,0,0),(0,0,1),rot).translate((x,y,z)),c)
def holes(shape,pts,d): return shape.faces('>Z').workplane(origin=(0,0,0)).pushPoints(pts).hole(d)
def pins(pts,z0,z1,w=.32): return [(x-w,y-w,z0,x+w,y+w,z1) for x,y in pts]
def male(m,pts,zb,zt):
    """header cowok: plastik 2.5 mm di z=0..2.5"""
    m.boxes([(x-1.24,y-1.24,0,x+1.24,y+1.24,2.5) for x,y in pts],'hitam').boxes(pins(pts,zb,zt),'emas')
# ---------- dev board + soket cewek
SOK=8.5; COW=2.5; ZD=SOK+COW; T=1.6
pt=[(x,-y) for _,_,x,y in u1]
s=M()
for x0 in (.1,28.04):
    q=[p for p in pt if x0<p[0]<x0+5.1]
    b=B(x0,-38.2,0,x0+5.08,-.1,SOK).cut(cq.Workplane(obj=cq.Compound.makeCompound([B(x-.4,y-.4,1.5,x+.4,y+.4,SOK+1).val() for x,y in q])))
    s.add(b,'hitam')
s.boxes(pins(pt,-2.8,1.5,.3),'perak'); s.save('Soket_Cewek_2x15_x2')
m=M()
pcb=B(0,-41.6,ZD,33.22,0,ZD+T).edges('|Z').fillet(1.0); m.add(holes(pcb,pt,1.0),'pcbhitam')
m.boxes([(x0,-38.2,SOK,x0+5.08,-.1,ZD) for x0 in(.1,28.04)],'hitam').boxes(pins(pt,2.6,ZD+T+1.0),'emas')
Z=ZD+T
m.boxes([(11.6,-22.0,Z+.1,21.6,-12.0,Z+1.6)],'hitam')                                     # STM32F405
leg=[]
for i in range(16):
    o=-3.75+.5*i; leg+=[(16.6+o-.12,-11.95,Z,16.6+o+.12,-11.0,Z+.8),(16.6+o-.12,-23.0,Z,16.6+o+.12,-22.05,Z+.8),(10.6,-17+o-.12,Z,11.55,-17+o+.12,Z+.8),(21.65,-17+o-.12,Z,22.6,-17+o+.12,Z+.8)]
m.boxes(leg,'perak'); text(m,'STM32F405',16.6,-17,Z+1.6,1.3)
m.add(B(17.47,-41.6,Z,26.41,-33.7,Z+3.25).edges('|Y').fillet(1.0).cut(B(18.1,-42,Z+.6,25.8,-35,Z+2.65)),'perak')  # USB-C
m.boxes([(18.9,-41.2,Z+1.4,25,-36,Z+1.85)],'hitam')
for x in(17.3,20.9,24.5):
    m.boxes([(x-1.6,-5.9,Z,x+1.6,-.7,Z+1.6)],'perak'); m.add(cq.Workplane('XY').circle(.8).extrude(.9).translate((x,-3.3,Z+1.6)),'hitam')
m.boxes([(17.9,-31.9,Z,20.5,-27.3,Z+1.6),(23.8,-31.7,Z,25.6,-27.8,Z+1.2),(12.3,-3.7,Z,15.2,-2.1,Z+1.2)],'abu')
m.boxes([(6.9,-25.8,Z,8.6,-24.1,Z+.6)],'kuning')
m.boxes([(9.4,-16.4,ZD-1.9,23.5,-1.2,ZD)],'perak').boxes([(10.9,-12,ZD-1.5,21.9,-.6,ZD-.7)],'hitam')  # microSD + kartu
m.save('WeAct_STM32F405RGT6')
# ---------- modul sensor di atas header cowok
def sensor(n,w,h,ypin,npin,color,chip,label,extra=(),second=None,mh=()):
    m=M(); q=[((i-(npin-1)/2)*P,-ypin) for i in range(npin)]; q2=[] if second is None else second
    male(m,q,-2.6,5.0); z=2.5
    m.add(holes(B(-w/2,-h/2,z,w/2,h/2,z+T).edges('|Z').fillet(.5),q+q2,1.0) if not mh else holes(B(-w/2,-h/2,z,w/2,h/2,z+T).edges('|Z').fillet(.5),q+q2,1.0).faces('>Z').workplane(origin=(0,0,0)).pushPoints(mh).hole(3.0),color)
    m.boxes([(x0,y0,z+T,x1,y1,z+T+t) for x0,y0,x1,y1,t in chip],'hitam')
    if extra: m.boxes([(x0,y0,z+T,x1,y1,z+T+t) for x0,y0,x1,y1,t in extra],'coklat')
    if n=='GY-BMP280': m.boxes([(-1.25,-.2,z+T,.75,2.3,z+T+.95)],'perak')
    if label: text(m,*label[:2],label[2],z+T,label[3])
    m.save(n)
# BMI160 dilihat dari atas, baris VIN..SAO di bawah
sensor('GY-BMI160',18,13,5.08,7,'ungu',[(-.6,-1.25,2.4,1.25,.85),(-7.6,-3.0,-4.6,-1.4,1.1)],('BMI160',5.4,-.6,1.4),
       extra=[(-4.2,-3.2,-3.4,-1.2,.6),(-3.1,-3.2,-2.3,-1.2,.6),(3.6,-3.2,4.4,-1.2,.5)],second=[((i-2)*P,5.08) for i in range(5)],mh=[(-7.3,4.3),(7.3,4.3)])
m=None
sensor('GY-BMP280',15.4,11.5,4.35,6,'ungu',[],('BMP280',4.4,.8,1.3),extra=[(-3,3,-2,3.6,.5),(-1,3,0,3.6,.5),(4.6,3.2,5.6,3.8,.5)],mh=[(-5.9,3.9),(5.9,3.9)])
sensor('GY-271',14,13.5,5.35,5,'biru',[(-1.5,.6,1.5,3.6,.9),(-5.4,-1.2,-2.6,.4,1.1)],('GY-271',0,-2.2,1.6),extra=[(3.4,-.6,4.2,1,.6),(4.8,-.6,5.6,1,.6)],mh=[(-5.2,5.0),(5.2,5.0)])
# ---------- header PWM 3x10 lurus
q=[(i*P,-j*P) for i in range(10) for j in range(3)]
m=M(); male(m,q,-3.0,8.5); m.save('PWM_Header_3x10')
# ---------- LINK
q=[(j*P,-i*P) for i in range(4) for j in range(2)]
m=M(); m.boxes([(x-1.24,y-1.24,-T-2.5,x+1.24,y+1.24,-T) for x,y in q],'hitam').boxes(pins(q,-T-2.5-6,1.2),'emas'); m.save('LINK_2x04_cowok_bawah')
m=M(); m.add(B(-1.27,-3*P-1.27,0,P+1.27,1.27,8.5).cut(cq.Workplane(obj=cq.Compound.makeCompound([B(x-.4,y-.4,1.5,x+.4,y+.4,9).val() for x,y in q]))),'hitam').boxes(pins(q,-2.8,1.5,.3),'perak'); m.save('LINK_2x04_cewek')
# ---------- MP1584EN, diganjal 1 mm, kaki kawat di tiap slot
m=M(); z=1.0
m.add(B(-11.1,-8.5,z,11.1,8.5,z+1.2),'hijau')
m.add(cq.Workplane('XY').box(6.6,6.6,3.0,centered=(True,True,False)).edges('|Z').fillet(1.2).translate((3.2,.5,z+1.2)),'abu')
m.boxes([(-4.6,-1.6,z+1.2,.4-1,2.4,z+2.8)],'hitam').boxes([(-7.4,-3,z+1.2,-5.2,1,z+2.6),(7.6,-3,z+1.2,9.4,1,z+2.6)],'coklat')
m.boxes([(-3.6,-6.8,z+1.2,.2,-3.4,z+3.2)],'perak'); m.boxes([(x-.4,y-1.2,-2.4,x+.4,y+1.2,z+1.6) for x in(-9.45,9.45) for y in(-5.35,5.35)],'perak')
text(m,'MP1584EN',0,6.4,z+1.2,1.5); m.save('MP1584EN_Module')
# ---------- elko 8x11.5 ditidurkan
m=M(); r=4.0; cy=1.75; zc=4.1
cyl=lambda d,l,x:cq.Workplane('YZ').circle(d/2).extrude(l).translate((x,cy,zc))
m.add(cyl(8,11.5,-13.6).edges().fillet(.5),'biru').add(cyl(6.6,.06,-13.63),'perak')
m.boxes([(-13.2,cy-1.1,zc+3.7,-2.6,cy+1.1,zc+4.02)],'putih')
for y in(0,3.5): m.boxes([(-2.2,y-.3,zc-.3,.3,y+.3,zc+.3),(-.3,y-.3,-2.4,.3,y+.3,zc+.3)],'perak')
m.save('CP_Radial_D8.0_P3.50_Tidur')
# ---------- kabel 12 AWG, d = +1 keluar ke depan (Y+), -1 ke belakang
for n,c in(('merah','merah'),('hitam','hitam')):
    for d,nm in((1,'depan'),(-1,'belakang')):
        m=M(); f=lambda dia,l,y0:cq.Workplane('XZ').circle(dia/2).extrude(-l*d).translate((0,y0*d,2.3))
        m.add(f(4.4,20,3.2),c).add(f(2.6,8,-4),'perak').boxes([(-2.6,min(-4*d,3*d),0,2.6,max(-4*d,3*d),1.6)],'perak'); m.save(f'Kabel_12AWG_{n}_{nm}')
# ---------- spacer
m=M(); m.add(cq.Workplane('XY').circle(3).circle(1.7).extrude(11),'putih'); m.save('Spacer_M3x11')
# ---------- jumper JP1
m=M(); m.boxes([(-1.2,-P-1.2,2.6,1.2,1.2,8.6)],'biru'); m.save('Jumper_2.54')
