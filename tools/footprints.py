"""Membuat pustaka footprint FarhanFC.pretty (KiCad 7+)."""
import os,sys
from design import u1,P,MODEL,MODEL_DIR
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
def fp(name,descr,body,items,refat,valat):
    s=f'(footprint "{name}" (version 20221018) (generator farhanfc)\n  (layer "F.Cu")\n  (descr "{descr}")\n  (attr through_hole)\n'
    s+=f'  (fp_text reference "REF**" (at {refat[0]} {refat[1]}) (layer "F.Fab") (effects (font (size 0.8 0.8) (thickness 0.12))))\n'
    s+=f'  (fp_text value "{name}" (at {valat[0]} {valat[1]}) (layer "F.Fab") (effects (font (size 0.8 0.8) (thickness 0.12))))\n'
    s+=''.join('  '+i+'\n' for i in items)
    for m in MODEL.get(name,[]): s+=f'  (model "{MODEL_DIR}{m}.step" (offset (xyz 0 0 0)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 0)))\n'
    s+=')\n'
    open(f'{out}/{name}.kicad_mod','w').write(s)
def pad(n,x,y,shape='circle',sx=1.7,sy=None,d=1.0):
    return f'(pad "{n}" thru_hole {shape} (at {x:.3f} {y:.3f}) (size {sx} {sy or sx}) (drill {d}) (layers "*.Cu" "*.Mask"))'
def rect(x0,y0,x1,y1,layer='F.SilkS',w=0.12):
    return f'(fp_rect (start {x0:.3f} {y0:.3f}) (end {x1:.3f} {y1:.3f}) (stroke (width {w}) (type solid)) (fill none) (layer "{layer}"))'
def txt(t,x,y,s=0.8,rot=0,layer='F.SilkS',w=None,just=''):
    j=f' (justify {just})' if just else ''
    return f'(fp_text user "{t}" (at {x:.3f} {y:.3f} {rot}) (layer "{layer}") (effects (font (size {s} {s}) (thickness {w or round(s*0.15,3)})){j}))'
# dev board
it=[pad(n,x,y,'rect' if n in('1','31') else 'circle',1.6) for n,_,x,y in u1]
it+=[rect(0,0,33.22,41.6,'F.Fab',0.1),rect(-.1,-.1,33.32,41.7,'Dwgs.User',0.05)]
for x0 in (0.1,28.04): it+=[rect(x0,0.1,x0+5.08,0.1+38.1)]
it+=[txt('USB-C',21.9,40.2,layer='F.Fab'),txt('microSD (sisi bawah)',16.6,1.5,layer='F.Fab')]
fp('WeAct_STM32F4_64Pin_CoreBoard','WeAct STM32F405RGT6 core board V1.0/V1.1, 33.22 x 41.60 mm, dipasang di dua soket cewek 2x15 tinggi 8.5 mm, bisa dicopot',None,it,(16,20),(16,22))
# modul sensor, dilihat dari atas, chip menghadap atas, baris pin di bawah
def sensor(name,descr,names,w,h,ypin,extra=None):
    n=len(names); it=[]
    for i,nm in enumerate(names):
        x=(i-(n-1)/2)*P
        it.append(pad(i+1,x,ypin,'rect' if i==0 else 'circle'))
        it.append(txt(nm,x,ypin-2.3,0.8,90))
    it+=(extra or [])
    it+=[rect(-w/2,-h/2,w/2,h/2),rect(-w/2-.2,-h/2-.2,w/2+.2,h/2+.2,'F.CrtYd',0.05)]
    fp(name,descr,None,it,(0,-1),(0,0))
bm=[pad(8+i,(i-2)*P,-5.08) for i in range(5)]
sensor('GY-BMI160','Modul GY-BMI160 18x13 mm, 7+5 pin 2.54',['VIN','3V3','GND','SCL','SDA','CS','SAO'],18,13,5.08,bm+[txt('BMI160 CHIP DI ATAS',0,-2.6,0.8)])
sensor('GY-BMP280','Modul GY-BMP280-3.3 15x11.5 mm',['VCC','GND','SCL','SDA','CSB','SDO'],15.4,11.5,4.35,[txt('BMP280',0,-3.0,1.0)])
sensor('GY-271','Modul GY-271 HMC5883L/QMC5883L 14x13.5 mm',['VCC','GND','SCL','SDA','DRDY'],14,13.5,5.35,[txt('GY-271',0,-3.0,1.0)])
# PWM 3x10: baris S di dalam, V tengah, G di tepi. Header lurus
it=[]
for i in range(10):
    it+=[pad(i+1,i*P,0,'rect' if i==0 else 'circle'),pad(i+11,i*P,P),pad(i+21,i*P,2*P)]
it+=[rect(-1.33,-1.33,9*P+1.33,2*P+1.33),rect(-1.4,-1.4,9*P+1.4,2*P+1.4,'F.CrtYd',0.05)]
fp('PWM_Header_3x10','Pin header cowok 3x10 2.54 lurus: S, V, G',None,it,(10,2.54),(14,2.54))
# LINK
it=[]
for i in range(4):
    it+=[pad(2*i+1,0,i*P,'rect' if i==0 else 'circle'),pad(2*i+2,P,i*P)]
it+=[rect(-1.33,-1.33,P+1.33,3*P+1.33),rect(-1.4,-1.4,P+1.4,3*P+1.4,'F.CrtYd',0.05)]
fp('LINK_2x04_Cowok_Bawah','Header cowok 2x4, dipasang dari sisi bawah',None,it,(1.27,3),(1.27,5))
fp('LINK_2x04_Cewek','Soket cewek 2x4 tinggi 8.5 mm',None,it,(1.27,3),(1.27,5))
# Pad daya 9x9: tembaga terbuka dua sisi + lubang tembus sebagai jangkar
it=[]
for side in 'FB':
    it.append(f'(pad "1" smd rect (at 0 0) (size 9 9) (layers "{side}.Cu" "{side}.Mask") (zone_connect 2))')
for ix in range(4):
    for iy in range(4):
        it.append(pad(1,(ix-1.5)*2.3,(iy-1.5)*2.3,'circle',1.6,None,0.9)[:-1]+' (zone_connect 2))')
it.append(rect(-4.6,-4.6,4.6,4.6,'F.CrtYd',0.05))
fp('PowerPad_9x9','Pelat solder kabel 12-14 AWG',None,it,(0,0),(0,1))
# MP1584EN: slot supaya toleran terhadap variasi modul
it=[]
for n,x,y in((1,-9.45,5.35),(2,-9.45,-5.35),(3,9.45,-5.35),(4,9.45,5.35)):
    it.append(f'(pad "{n}" thru_hole {"rect" if n==1 else "oval"} (at {x} {y}) (size 2.6 5.0) (drill oval 1.4 3.6) (layers "*.Cu" "*.Mask"))')
it+=[rect(-11.1,-8.5,11.1,8.5),rect(-11.2,-8.6,11.2,8.6,'F.CrtYd',0.05),txt('IN+',-6.8,5.4,1.0),txt('IN-',-6.8,-5.4,1.0),txt('OUT-',6.3,-5.4,1.0),txt('OUT+',6.2,5.4,1.0),
     txt('MP1584EN',0,-1.2,1.1),txt('SET 5.2V DULU!',0,1.2,1.0)]
fp('MP1584EN_Module','Modul buck MP1584EN 22x17 mm',None,it,(0,3),(0,-3))
# elko ditidurkan ke kiri
it=[pad(1,0,0,'rect',1.8,None,0.9),pad(2,0,-3.5,'circle',1.8,None,0.9),rect(-14.0,-5.9,-1.6,2.4),rect(-14.2,-6.1,1.1,2.6,'F.CrtYd',0.05),
    txt('+',1.6,0,1.0),txt('100uF 35V',-7.8,-2.6,1.0),txt('DITIDURKAN',-7.8,-0.8,0.8)]
fp('CP_Radial_D8.0_P3.50_Tidur','Elko radial 8x11.5 ditidurkan',None,it,(-7,1),(-7,-4))
