"""Cocokkan netlist skematik (kicad-cli) dengan net pada pad PCB, dan fungsi pin STM32."""
import pcbnew,re,sys,subprocess
from design import *
bad=0
for n in('main','power'):
    d=f'{sys.argv[1]}/{n}/{n}'
    subprocess.run(['kicad-cli','sch','export','netlist','-o',f'/tmp/{n}.net',d+'.kicad_sch'],capture_output=True)
    t=open(f'/tmp/{n}.net').read(); sch={}
    for blk in re.split(r'\(net \(code',t)[1:]:
        name=re.search(r'\(name "([^"]*)"\)',blk).group(1)
        for r,p in re.findall(r'\(node \(ref "([^"]+)"\) \(pin "([^"]+)"\)',blk): sch[r,p]=name.lstrip('/')
    b=pcbnew.LoadBoard(d+'.kicad_pcb'); pc={(f.GetReference(),p.GetNumber()):p.GetNetname() for f in b.GetFootprints() for p in f.Pads() if p.GetNumber()}
    diff=[(k,sch.get(k),v) for k,v in pc.items() if v and sch.get(k)!=v]+[(k,v,pc.get(k)) for k,v in sch.items() if not v.startswith('unconnected') and pc.get(k)!=v]
    refs={f.GetReference() for f in b.GetFootprints()}
    print(n,'pin cocok:',sum(1 for k,v in pc.items() if v and sch.get(k)==v),'beda:',diff,'komponen',len(refs)); bad+=len(diff)
# PCB vs hwdef
hw=open(sys.argv[2]).read(); m={}
for l in hw.splitlines():
    g=re.match(r'(P[A-D]\d+)\s+(\S+)\s+(.*)',l)
    if g: m.setdefault(g.group(1),[]).append(l.strip())
exp={'TX1':'USART1_TX','RX1':'USART1_RX','TX2':'USART2_TX','RX2':'USART2_RX','TX3':'USART3_TX','RX3':'USART3_RX','TX4':'UART4_TX','RX4':'UART4_RX','TX6':'USART6_TX','RX6':'USART6_RX',
 'SPI2_SCK':'SPI2_SCK','I2C1_SCL':'I2C1_SCL','I2C1_SDA':'I2C1_SDA','IMU_CS':'BMI160_CS','BUZZER':'BUZZER','RSSI':'RSSI_ADC','AIRSPEED':'PRESSURE','VBAT_SENSE':'BATT_VOLTAGE'}
for pin,net in PINNET.items():
    if net in('GND','+5V','+3V3'): continue
    key=f'PWM({net[3:]})' if net.startswith('PWM') else exp.get(net,net)
    if not any(key in x for x in m.get(pin,[])): print('HWDEF BEDA',pin,net,m.get(pin)); bad+=1
used=set(PINNET); print('pin hwdef tidak ke PCB:',[k for k in m if k not in used])
print('HASIL:','OK' if not bad else f'{bad} masalah')
# PCB vs target INAV
if len(sys.argv)>3:
    d=open(sys.argv[3]+'/target.h').read(); c=open(sys.argv[3]+'/target.c').read(); b2=0
    ex={'IMU_CS':'BMI160_CS_PIN','SPI1_SCK':'SPI1_SCK_PIN','SPI1_MISO':'SPI1_MISO_PIN','SPI1_MOSI':'SPI1_MOSI_PIN','SPI2_SCK':'SPI2_SCK_PIN','SPI2_MISO':'SPI2_MISO_PIN','SPI2_MOSI':'SPI2_MOSI_PIN',
        'OSD_CS':'MAX7456_CS_PIN','I2C1_SCL':'I2C1_SCL','I2C1_SDA':'I2C1_SDA','BUZZER':'BEEPER','VBAT_SENSE':'ADC_CHANNEL_1_PIN','RSSI':'ADC_CHANNEL_2_PIN','AIRSPEED':'ADC_CHANNEL_3_PIN'}
    n=0
    for pin,net in PINNET.items():
        if net in('GND','+5V','+3V3'): continue
        n+=1
        if net.startswith('PWM'): ok=re.search(rf'{pin},.*// S{net[3:]}\b',c)
        else:
            nm=ex.get(net) or f'UART{net[2]}_{net[:2]}_PIN'; ok=re.search(rf'#define {nm}\s+{pin}\b',d)
        if not ok: print('INAV BEDA',pin,net); b2+=1
    print('INAV:',n,'pin diperiksa,','OK' if not b2 else f'{b2} masalah')
