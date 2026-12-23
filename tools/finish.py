"""Isi pour, jahit via GND, DRC."""
import pcbnew,sys
from pcbnew import FromMM as mm,VECTOR2I
pcb,rpt=sys.argv[1:3]
b=pcbnew.LoadBoard(pcb); gnd=b.FindNet('GND')
from design import W,H
OX,OY=100,60
fill=lambda:(pcbnew.ZONE_FILLER(b).Fill(b.Zones()))
b.BuildConnectivity(); fill()
if '--stitch' in sys.argv:
    obst=[]
    for t in b.GetTracks(): obst.append(t)
    pads=[p for f in b.GetFootprints() for p in f.Pads()]
    n=0; vs=[]
    z={l:[q for q in b.Zones() if q.GetNetname()=='GND' and q.IsOnLayer(l)] for l in (pcbnew.F_Cu,pcbnew.B_Cu)}
    y=2.0
    while y<H-1.5:
        x=2.0
        while x<W-1.5:
            p=VECTOR2I(mm(OX+x),mm(OY+y)); r=mm(.35+.35)
            ok=all(any(q.HitTestFilledArea(l,p,-mm(.45)) if False else q.HitTestFilledArea(l,p,0) for q in z[l]) for l in z)
            if ok:
                for l in z:
                    for dx,dy in((.6,0),(-.6,0),(0,.6),(0,-.6),(.42,.42),(-.42,.42),(.42,-.42),(-.42,-.42)):
                        if not any(q.HitTestFilledArea(l,VECTOR2I(p.x+mm(dx),p.y+mm(dy)),0) for q in z[l]): ok=False
            if ok and all((q-p).EuclideanNorm()>mm(3.0) for q in vs) and all((pd.GetPosition()-p).EuclideanNorm()>mm(1.6) for pd in pads):
                v=pcbnew.PCB_VIA(b); v.SetPosition(p); v.SetDrill(mm(.35)); v.SetWidth(mm(.7)); v.SetNet(gnd); b.Add(v); vs.append(p); n+=1
            x+=1.5
        y+=1.5
    print('via GND:',n); b.BuildConnectivity(); fill()
b.BuildConnectivity()
print('belum tersambung:',b.GetConnectivity().GetUnconnectedCount(False))
pcbnew.SaveBoard(pcb,b)
pcbnew.WriteDRCReport(b,rpt,pcbnew.EDA_UNITS_MILLIMETRES,False)
