"""route.py export|import pcb file ; GND disambung lewat pour, jadi tidak ikut di-route."""
import pcbnew,sys,re
keep=[]
cmd,pcb,f=sys.argv[1:4]
b=pcbnew.LoadBoard(pcb)
if cmd=='export':
    for z in list(b.Zones()):
        keep.append(z); b.Remove(z)
    pcbnew.ExportSpecctraDSN(b,f)
    s=open(f).read()
    if '--nognd' in sys.argv: s=re.sub(r'\(net GND\s*\(pins[^)]*\)\s*\)','(net GND)',s)
    open(f,"w").write(s); sys.stdout.flush(); import os; os._exit(0)
else:
    # pembaca SES sederhana (ImportSpecctraSES hanya jalan di GUI)
    t=open(f).read(); t=t[t.index('(routes'):]
    res=int(re.search(r'\(resolution um (\d+)\)',t).group(1)); k=1000/res
    tok=re.findall(r'"[^"]*"|[()]|[^\s()"]+',t[t.index('(network_out'):])
    def parse(i):
        out=[]; i+=1
        while tok[i]!=')':
            if tok[i]=='(':
                e,i=parse(i); out.append(e)
            else: out.append(tok[i].strip('"')); i+=1
        return out,i+1
    tree,_=parse(0); nt=nv=0
    for net in tree[1:]:
        if net[0]!='net': continue
        ni=b.FindNet(net[1])
        for e in net[2:]:
            if e[0]=='wire' and e[1][0]=='path':
                _,lay,w,*c=e[1]; c=[float(v) for v in c]; pts=list(zip(c[::2],c[1::2]))
                if any(q[0]=='type' and q[1] in('protect','fix') for q in e[2:]): continue
                for p,q in zip(pts,pts[1:]):
                    a=pcbnew.PCB_TRACK(b); a.SetStart(pcbnew.VECTOR2I(int(p[0]*k),int(-p[1]*k))); a.SetEnd(pcbnew.VECTOR2I(int(q[0]*k),int(-q[1]*k)))
                    a.SetWidth(int(float(w)*k)); a.SetLayer(b.GetLayerID(lay)); a.SetNet(ni); b.Add(a); nt+=1
            elif e[0]=='via':
                m=re.search(r'_(\d+):(\d+)_um',e[1]); v=pcbnew.PCB_VIA(b); v.SetPosition(pcbnew.VECTOR2I(int(float(e[2])*k),int(-float(e[3])*k)))
                v.SetWidth(int(m.group(1))*1000); v.SetDrill(int(m.group(2))*1000); v.SetNet(ni); b.Add(v); nv+=1
    print('jalur',nt,'via',nv); pcbnew.SaveBoard(pcb,b)
