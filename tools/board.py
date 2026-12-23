"""Membuat PCB: python3 board.py main|power outdir  -> <name>_unrouted.kicad_pcb"""
import pcbnew,sys,os,uuid
from pcbnew import FromMM as mm,VECTOR2I,wxPoint
from design import *
from schematic import uid
OX,OY=100.0,60.0
which,proj=sys.argv[1:3]
comps={'main':MAIN,'power':POWER}[which]
LIB=proj+'/../pustaka/FarhanFC.pretty'
V=lambda x,y:VECTOR2I(mm(x+OX),mm(y+OY))
fn=f'{proj}/{which}.kicad_pcb'
if os.path.exists(fn): os.remove(fn)
b=pcbnew.NewBoard(fn)
nets={}
for c in comps.values():
    for n in c[3].values():
        if n and n not in nets:
            ni=pcbnew.NETINFO_ITEM(b,n); b.Add(ni); nets[n]=ni
root=uid(which,'root')
def load(fp):
    l,n=fp.split(':'); return pcbnew.FootprintLoad(LIB if l=='FarhanFC' else f'/usr/share/kicad/footprints/{l}.pretty',n)
for ref,(val,fp,pins,nn,x,y,rot) in comps.items():
    f=load(fp); f.SetFPID(pcbnew.LIB_ID(*fp.split(':')))
    f.SetReference(ref); f.SetValue(val)
    b.Add(f); f.SetPosition(V(x,y)); f.SetOrientationDegrees(rot)
    f.SetPath(pcbnew.KIID_PATH(f'/{uid(which,ref)}'))
    for p in f.Pads():
        n=nn.get(p.GetNumber())
        if n: p.SetNet(nets[n])
    f.Reference().SetLayer(pcbnew.F_Fab); f.Value().SetLayer(pcbnew.F_Fab)
    for t in (f.Reference(),f.Value()): t.SetTextSize(VECTOR2I(mm(.8),mm(.8))); t.SetTextThickness(mm(.12))
    names=MODEL_REF.get((which,ref)) or MODEL.get(fp.split(':')[1],[])
    ms=f.Models(); ms.clear()
    for n in names:
        md=pcbnew.FP_3DMODEL(); md.m_Filename=MODEL_DIR+n+'.step'; md.m_Show=True; ms.push_back(md)
    if ref[0]=='H' and which: f.Value().SetVisible(False)
# garis tepi, sudut radius 3
r=3.0
def seg(x0,y0,x1,y1,layer=pcbnew.Edge_Cuts,w=.1):
    s=pcbnew.PCB_SHAPE(b); s.SetShape(pcbnew.SHAPE_T_SEGMENT); s.SetStart(V(x0,y0)); s.SetEnd(V(x1,y1)); s.SetLayer(layer); s.SetWidth(mm(w)); b.Add(s)
def arc(cx,cy,sx,sy,ang):
    s=pcbnew.PCB_SHAPE(b); s.SetShape(pcbnew.SHAPE_T_ARC); s.SetCenter(V(cx,cy)); s.SetStart(V(sx,sy)); s.SetArcAngleAndEnd(pcbnew.EDA_ANGLE(ang,pcbnew.DEGREES_T)); s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(mm(.1)); b.Add(s)
seg(r,0,W-r,0);seg(W,r,W,H-r);seg(W-r,H,r,H);seg(0,H-r,0,r)
arc(r,r,0,r,90);arc(W-r,r,W-r,0,90);arc(W-r,H-r,W,H-r,90);arc(r,H-r,r,H,90)
def T(t,x,y,s=.8,rot=0,layer=pcbnew.F_SilkS,just=0,th=None):
    o=pcbnew.PCB_TEXT(b); o.SetText(t); o.SetPosition(V(x,y)); o.SetLayer(layer); o.SetTextSize(VECTOR2I(mm(s),mm(s))); o.SetTextThickness(mm(th or max(.12,s*.15)))
    o.SetTextAngle(pcbnew.EDA_ANGLE(rot,pcbnew.DEGREES_T)); o.SetHorizJustify({0:pcbnew.GR_TEXT_H_ALIGN_CENTER,-1:pcbnew.GR_TEXT_H_ALIGN_LEFT,1:pcbnew.GR_TEXT_H_ALIGN_RIGHT}[just])
    if layer==pcbnew.B_SilkS: o.SetMirrored(True)
    b.Add(o)
def track(net,w,pts,layers=(pcbnew.F_Cu,)):
    for l in layers:
        for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
            t=pcbnew.PCB_TRACK(b); t.SetStart(V(x0,y0)); t.SetEnd(V(x1,y1)); t.SetWidth(mm(w)); t.SetLayer(l); t.SetNet(nets[net]); t.SetLocked(True); b.Add(t)
def zone(net,pts,layer,prio=0,solid=False,clr=.25,minw=.25):
    z=pcbnew.ZONE(b); z.SetLayer(layer); z.SetNet(nets[net]); o=z.Outline(); o.NewOutline()
    for x,y in pts: o.Append(mm(x+OX),mm(y+OY))
    z.SetAssignedPriority(prio); z.SetLocalClearance(mm(clr)); z.SetMinThickness(mm(minw)); z.SetThermalReliefGap(mm(.25)); z.SetThermalReliefSpokeWidth(mm(.5))
    z.SetPadConnection(pcbnew.ZONE_CONNECTION_FULL if solid else pcbnew.ZONE_CONNECTION_THERMAL); z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS); b.Add(z); return z
def box(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
NAME='Muhamad Farhan Yusuf Almajid'
FB=(pcbnew.F_Cu,pcbnew.B_Cu)
exec(open(os.path.dirname(os.path.abspath(__file__))+f'/{which}_art.py').read())
tb=b.GetTitleBlock(); tb.SetTitle('FC F405 Modular - '+which); tb.SetCompany(NAME); tb.SetRevision('1.0'); tb.SetDate('2026-12-23')
pcbnew.SaveBoard(fn,b)
