S=pcbnew
F,B=S.F_Cu,S.B_Cu
# + di lapisan atas dan - di lapisan bawah, bertumpuk, supaya medan magnetnya saling meniadakan
plus=[(6.8,.8),(16.2,.8),(16.2,11.0),(26.2,11.0),(26.2,48.2),(16.2,48.2),(16.2,58.4),(6.8,58.4)]
zone('VBAT',plus,F,3,False,.5)
zone('VBAT',box(6.8,.8,16.2,10.1),B,3,False,.6); zone('VBAT',box(6.8,49.1,16.2,58.4),B,3,False,.6)
for l in FB: zone('GND',box(.5,.5,W-.5,H-.5),l)
# jahitan di pad minus
track('VBAT',2.5,[(24.5,39.65),(27.85,39.65)],(F,))
track('VBAT',.8,[(28.0,9.4),(26.6,10.8),(25.2,12.2)],(F,))
track('BEC_5V',2.2,[(46.75,39.65),(43.2,36.1),(43.2,24.94),(44.6,23.54)],(F,))
track('+5V',2.5,[(44.6,8.3),(38.7,8.3)],(F,))
track('+5V',2.0,[(38.7,8.3),(38.7,11.5),(35.92,14.28),(34.21,14.28)],(F,))
track('+5V',1.6,[(34.21,14.28),(34.21,16.82)],(F,))
track('VX_LINK',1.6,[(31.67,21.9),(37.06,21.9),(38.7,23.54)],(F,))
for y,a,c in((11.3,'BAT+','BAT-'),(47.6,'ESC+','ESC-')):
    T(a,11.5,y,1.4,th=.24); T(c,21.5,y,1.4,th=.24)
    T(a,11.5,y,1.4,layer=S.B_SilkS,th=.24); T(c,21.5,y,1.4,layer=S.B_SilkS,th=.24)
T('^ DEPAN  BATERAI',16.5,13.6,1.0); T('ESC  BELAKANG v',16.5,45.4,1.0)
T('Muhamad Farhan',16.5,17.6,1.3,th=.2); T('Yusuf Almajid',16.5,20.0,1.3,th=.2)
T('PCB DAYA 40A v2',16.5,23.4,1.1); T('2S-4S   2 oz',16.5,25.4,1.0)
T('BEC>FC',47.9,15.5,.8,90) if False else None
T('BEC > FC',44.6,16.0,.8,90); T('VX > FC',38.7,16.0,.8,90)
T('LINK',32.94,24.0,.8)
T('10k',31.8,9.4,.9); T('1k',31.8,6.0,.9); T('100nF',36.0,2.6,.8)
T(NAME,24.5,33.0,1.3,layer=S.B_SilkS,th=.2); T('FC F405 MODULAR  PCB DAYA v2',24.5,44.6,1.0,layer=S.B_SilkS)
