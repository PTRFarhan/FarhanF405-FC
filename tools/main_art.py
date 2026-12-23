S=pcbnew
T('Muhamad Farhan',17,1.7,1.1,th=.18); T('Yusuf Almajid',17,3.5,1.1,th=.18)
T('^ DEPAN  FC F405 v2',17,5.3,.8)
lab={'J7':('5V','G','TX6','RX6'),'J6':('5V','G','TX1','RX1'),'J4':('5V','G','SCL','SDA'),
     'J3':('5V','G','TX3','RX3'),'J1':('5V','G','TX2','RX2'),'J2':('5V','G','TX4','RX4')}
ttl={'J2':'UART4','J1':'RC','J3':'GPS','J4':'I2C1','J5':'I2C1','J6':'TELEM','J7':'UART6'}
for j,names in lab.items():
    x,y=comps[j][4:6]; L_=x<24
    for i,n in enumerate(names):
        T(n,6.98 if L_ else 42.02,y+2.5*i,.8,90)
        T(n,x+(1.9 if L_ else -1.9),y+2.5*i,.8,layer=S.B_SilkS,just=1 if L_ else -1)
    T(ttl[j],1.3 if L_ else 43.95,y+3.75,.9,90)
    T(ttl[j],x+(5.0 if L_ else -5.0),y+3.75,1.0,90,layer=S.B_SilkS)
for i,n in enumerate(('5V','G','SCL','SDA')):
    T(n,30.65+2.5*i,6.75,.8); T(n,30.65+2.5*i,4.8,.8,layer=S.B_SilkS)
T('I2C1',34.4,5.35,.8); T('I2C1',34.4,6.4,1.0,layer=S.B_SilkS)
for i in range(10):
    T('S%d'%(i+1),6.5+2.54*i,50.5,.8); T('S%d'%(i+1),6.5+2.54*i,50.6,.8,layer=S.B_SilkS)
T('S',4.45,52.5,.8,just=0);T('V',4.45,54.2,.8);T('-',4.45,57.58,.8)
for i,(lo,hi) in enumerate([('5V','G'),('3V3','BZ'),('SCK','CS'),('MI','MO'),('RSS','ASP')]):
    x=33.0+2.54*i
    T(lo,x,51.1,.8); T(hi,x,52.6,.8)
    T(lo,x,51.1,.8,layer=S.B_SilkS); T(hi,x,52.6,.8,layer=S.B_SilkS)
for l in (S.F_SilkS,S.B_SilkS): T('TEPI',46.7,51.1,.8,layer=l); T('DALAM',46.4,52.6,.8,layer=l)
T('VX',2.4,51.8,.8);T('>5V',2.4,52.9,.8)
T('LINK',32.94,12.45,.8); T('PIN DARI BAWAH',36.1,18.1,.8,90)
T(NAME,24.5,9.75,1.1,layer=S.B_SilkS,th=.18); T('FC F405 MODULAR v2.0  FarhanF405',24.5,8.1,.9,layer=S.B_SilkS)
T('LINK: header cowok di sisi ini',22,23.5,.9,layer=S.B_SilkS)
T('BELAKANG',24.5,46.0,1.0,layer=S.B_SilkS)
# rel servo tebal dua sisi
track('VSERVO',2.0,[(2.4,55.04),(29.36,55.04)],FB)
for l in FB: zone('GND',box(.5,.5,W-.5,H-.5),l)
