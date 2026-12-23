"""Data rancangan: satu sumber untuk simbol, footprint, skematik, dan PCB."""
W,H=49.0,59.2        # memanjang: y=0 depan (baterai), y=H belakang (ESC, pin header)
HOLES=[(3.4,3.3),(45.6,3.3),(3.4,47.3),(45.6,47.3)]
P=2.54
LINK=(31.67,14.28)        # pin 1, sama di kedua papan
LINKNET={1:'VBAT_SENSE',2:'+5V',3:'GND',4:'+5V',5:'GND',6:'GND',7:'VX_LINK',8:'VX_LINK'}
DKX,DKY=7.89,8.0          # pojok kiri atas dev board 33.22 x 41.6, diputar 180: USB di depan, microSD di belakang
# ---- WeAct STM32F405: (kiri luar, kiri dalam) (kanan dalam, kanan luar)
L=[('VB','GND'),('PC14','PC13'),('PC0','PC15'),('PC2','PC1'),('PA0','PC3'),('PA2','PA1'),('PA4','PA3'),
   ('PA6','PA5'),('PC4','PA7'),('PB0','PC5'),('PB2','PB1'),('PB11','PB10'),('3V3','GND'),('3V3','GND'),('3V3','GND')]
R=[('PB9','GND'),('PB7','PB8'),('PB5','PB6'),('PB3','PB4'),('PC12','PD2'),('PC10','PC11'),('PA12','PA15'),
   ('PA10','PA11'),('PA8','PA9'),('PC8','PC9'),('PC6','PC7'),('PB14','PB15'),('PB12','PB13'),('5V','5V'),('GND','GND')]
PINNET={'GND':'GND','3V3':'+3V3','5V':'+5V','PA0':'TX4','PA1':'RX4','PA2':'TX2','PA3':'RX2','PA4':'IMU_CS',
 'PA5':'SPI1_SCK','PA6':'SPI1_MISO','PA7':'SPI1_MOSI','PA8':'PWM9','PA9':'TX1','PA10':'RX1','PA15':'PWM10',
 'PB0':'PWM3','PB1':'PWM4','PB3':'BUZZER','PB4':'PWM5','PB5':'PWM6','PB6':'PWM2','PB7':'PWM1','PB8':'I2C1_SCL',
 'PB9':'I2C1_SDA','PB10':'TX3','PB11':'RX3','PB12':'OSD_CS','PB13':'SPI2_SCK','PB14':'PWM7','PB15':'PWM8',
 'PC0':'VBAT_SENSE','PC2':'SPI2_MISO','PC3':'SPI2_MOSI','PC4':'AIRSPEED','PC5':'RSSI','PC6':'TX6','PC7':'RX6'}
u1=[]  # (no, nama, x, y, net)
for i,(a,b) in enumerate(L):
    u1.append((str(2*i+1),a,1.37,1.37+P*i)); u1.append((str(2*i+2),b,3.91,1.37+P*i))
for i,(a,b) in enumerate(R):
    u1.append((str(31+2*i),a,29.31,1.37+P*i)); u1.append((str(32+2*i),b,31.85,1.37+P*i))
U1NET={n:PINNET.get(nm) for n,nm,_,_ in u1}
U1NAME={n:nm for n,nm,_,_ in u1}
def jst(*n): return {str(i+1):x for i,x in enumerate(n)}
def uart(k): return jst('+5V','GND','TX%d'%k,'RX%d'%k)
i2c=jst('+5V','GND','I2C1_SCL','I2C1_SDA')
XH='Connector_JST:JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical'
pwm={}
for i in range(10):
    pwm[str(i+1)]='PWM%d'%(i+1); pwm[str(i+11)]='VSERVO'; pwm[str(i+21)]='GND'
YS=[6.5,19.1,31.7]
XLJ,XRJ=3.7,46.35
# ref: (value, footprint, pins{no:name}, nets{no:net}, x, y, rot)
MAIN={
 'U1':('WeAct_STM32F405RGT6','FarhanFC:WeAct_STM32F4_64Pin_CoreBoard',U1NAME,U1NET,DKX+33.22,DKY+41.6,180),
 'U2':('GY-BMI160','FarhanFC:GY-BMI160',dict(zip(map(str,range(1,13)),'VIN 3V3 GND SCL SDA CS SAO OCS INT2 INT1 SCX SDX'.split())),
       {'1':'+3V3','2':'+3V3','3':'GND','4':'SPI1_SCK','5':'SPI1_MOSI','6':'IMU_CS','7':'SPI1_MISO'},24.5,30.7,180),
 'U3':('GY-BMP280','FarhanFC:GY-BMP280',jst('VCC','GND','SCL','SDA','CSB','SDO'),
       jst('+3V3','GND','I2C1_SCL','I2C1_SDA','+3V3','GND'),24.5,43.45,180),
 'U4':('GY-271','FarhanFC:GY-271',jst('VCC','GND','SCL','SDA','DRDY'),jst('+3V3','GND','I2C1_SCL','I2C1_SDA'),21.71,16.85,180),
 'J1':('RC_UART2',XH,jst('5V','GND','TX2','RX2'),uart(2),XRJ,YS[1]+2.45,270),
 'J2':('UART4',XH,jst('5V','GND','TX4','RX4'),uart(4),XRJ,YS[2]+2.45,270),
 'J3':('GPS_UART3',XH,jst('5V','GND','TX3','RX3'),uart(3),XRJ,YS[0]+2.45,270),
 'J4':('I2C1_A',XH,jst('5V','GND','SCL','SDA'),i2c,XLJ,YS[2]+2.45,270),
 'J5':('I2C1_B',XH,jst('5V','GND','SCL','SDA'),i2c,30.65,2.65,0),
 'J6':('TELEM_UART1',XH,jst('5V','GND','TX1','RX1'),uart(1),XLJ,YS[1]+2.45,270),
 'J7':('UART6',XH,jst('5V','GND','TX6','RX6'),uart(6),XLJ,YS[0]+2.45,270),
 'J8':('PWM_S1-S10','FarhanFC:PWM_Header_3x10',{k:('S%s'%k if int(k)<=10 else 'V%d'%(int(k)-10) if int(k)<=20 else 'G%d'%(int(k)-20)) for k in pwm},pwm,6.5,52.5,0),
 'J9':('AUX','Connector_PinHeader_2.54mm:PinHeader_2x05_P2.54mm_Vertical',
       dict(zip(map(str,range(1,11)),['5V','GND','3V3','BUZ','SCK','CS_OSD','MISO','MOSI','RSSI','ASPD'])),
       dict(zip(map(str,range(1,11)),['+5V','GND','+3V3','BUZZER','SPI2_SCK','OSD_CS','SPI2_MISO','SPI2_MOSI','RSSI','AIRSPEED'])),33.0,57.58,90),
 'J10':('LINK_ke_PCB_DAYA','FarhanFC:LINK_2x04_Cowok_Bawah',{str(k):v for k,v in LINKNET.items()},{str(k):v for k,v in LINKNET.items()},LINK[0],LINK[1],0),
 'JP1':('VX_ke_5V','Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical',jst('VX','5V_IN'),jst('VSERVO','VX_LINK'),2.4,55.04,0),
}
PP='FarhanFC:PowerPad_9x9'
RR='Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal'
DD='Diode_THT:D_DO-201AD_P15.24mm_Horizontal'
POWER={
 'J1':('BAT+',PP,{'1':'BAT+'},{'1':'VBAT'},11.5,5.4,0),
 'J3':('BAT-',PP,{'1':'BAT-'},{'1':'GND'},21.5,5.4,0),
 'J2':('ESC+',PP,{'1':'ESC+'},{'1':'VBAT'},11.5,53.8,0),
 'J4':('ESC-',PP,{'1':'ESC-'},{'1':'GND'},21.5,53.8,0),
 'U1':('MP1584EN_5V','FarhanFC:MP1584EN_Module',jst('IN+','IN-','OUT-','OUT+'),jst('VBAT','GND','GND','BEC_5V'),37.3,34.3,0),
 'D1':('1N5822',DD,{'1':'K','2':'A'},{'1':'+5V','2':'BEC_5V'},44.6,8.3,270),
 'D2':('1N5822',DD,{'1':'K','2':'A'},{'1':'+5V','2':'VX_LINK'},38.7,8.3,270),
 'C1':('100uF_35V','FarhanFC:CP_Radial_D8.0_P3.50_Tidur',{'1':'+','2':'-'},{'1':'VBAT','2':'GND'},23.6,38.0,0),
 'C2':('100nF','Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P5.00mm',{'1':'1','2':'2'},{'1':'VBAT_SENSE','2':'GND'},33.0,2.6,180),
 'R1':('10k_1%',RR,{'1':'1','2':'2'},{'1':'VBAT','2':'VBAT_SENSE'},28.0,9.4,0),
 'R2':('1k_1%',RR,{'1':'1','2':'2'},{'1':'GND','2':'VBAT_SENSE'},28.0,6.0,0),
 'J5':('LINK_ke_FC','FarhanFC:LINK_2x04_Cewek',{str(k):v for k,v in LINKNET.items()},{str(k):v for k,v in LINKNET.items()},LINK[0],LINK[1],0),
}
for i,(x,y) in enumerate(HOLES):
    for d in (MAIN,POWER):
        d['H%d'%(i+1)]=('M3','MountingHole:MountingHole_3.2mm_M3',{}, {},x,y,0)

# model 3D: per footprint dan per komponen (file di pustaka/3d)
MODEL={
 'WeAct_STM32F4_64Pin_CoreBoard':['Soket_Cewek_2x15_x2','WeAct_STM32F405RGT6'],'GY-BMI160':['GY-BMI160'],'GY-BMP280':['GY-BMP280'],'GY-271':['GY-271'],
 'PWM_Header_3x10':['PWM_Header_3x10'],'LINK_2x04_Cowok_Bawah':['LINK_2x04_cowok_bawah'],'LINK_2x04_Cewek':['LINK_2x04_cewek'],
 'MP1584EN_Module':['MP1584EN_Module'],'CP_Radial_D8.0_P3.50_Tidur':['CP_Radial_D8.0_P3.50_Tidur'],
 'JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical':['JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical'],'PinHeader_2x05_P2.54mm_Vertical':['PinHeader_2x05_P2.54mm_Vertical'],
 'PinHeader_1x02_P2.54mm_Vertical':['PinHeader_1x02_P2.54mm_Vertical','Jumper_2.54'],'D_DO-201AD_P15.24mm_Horizontal':['D_DO-201AD_P15.24mm_Horizontal'],
 'R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal':['R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal'],'C_Disc_D5.0mm_W2.5mm_P5.00mm':['C_Disc_D5.0mm_W2.5mm_P5.00mm']}
MODEL_REF={('power','J1'):['Kabel_12AWG_merah_depan'],('power','J3'):['Kabel_12AWG_hitam_depan'],('power','J2'):['Kabel_12AWG_merah_belakang'],('power','J4'):['Kabel_12AWG_hitam_belakang']}
for _i in range(1,5): MODEL_REF['power','H%d'%_i]=['Spacer_M3x11']
MODEL_DIR='${KIPRJMOD}/../pustaka/3d/'
