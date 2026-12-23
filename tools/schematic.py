"""Membuat FarhanFC.kicad_sym dan skematik (.kicad_sch) untuk kedua papan."""
import uuid,sys,json,os
from design import *
NS=uuid.UUID('6ba7b811-9dad-11d1-80b4-00c04fd430c8')
uid=lambda *a:str(uuid.uuid5(NS,'/'.join(map(str,a))))
G=2.54
def pinsplit(ref,val,pins):
    ks=sorted(pins,key=int)
    if ref=='U1' and len(ks)==60: return ks[:30],ks[30:]
    if val=='PWM_S1-S10': return ks[:10],ks[10:]
    if len(ks)<=1 or ref.startswith(('J','JP')) and len(ks)<=5: return ks,[]
    h=(len(ks)+1)//2
    return ks[:h],ks[h:]
def symdef(val,fp,ref,pins,prefix=''):
    a,b=pinsplit(ref,val,pins); n=max(len(a),len(b),1)
    w=8 if len(pins)!=2 else 6
    if len(pins)==60 or len(pins)>8: w=10
    hw=w*G/2; top=0; pos={}
    y0=(n//2)*G
    s=f'(symbol "{prefix}{val}" (in_bom yes) (on_board yes)\n'
    s+=f' (property "Reference" "{ref.rstrip("0123456789")}" (at 0 {y0+2*G:.2f} 0) (effects (font (size 1.27 1.27))))\n'
    s+=f' (property "Value" "{val}" (at 0 {y0-n*G-G/2:.2f} 0) (effects (font (size 1.27 1.27))))\n'
    s+=f' (property "Footprint" "{fp}" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))\n (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))\n'
    s+=f' (symbol "{val}_0_1" (rectangle (start {-hw:.2f} {y0+G:.2f}) (end {hw:.2f} {y0-n*G:.2f}) (stroke (width 0.254) (type default)) (fill (type background))))\n (symbol "{val}_1_1"\n'
    for lst,side in((a,-1),(b,1)):
        for i,k in enumerate(lst):
            y=y0-i*G; x=side*(hw+G)
            pos[k]=(x,y,side)
            s+=f'  (pin passive line (at {x:.2f} {y:.2f} {0 if side<0 else 180}) (length 2.54) (name "{pins[k]}" (effects (font (size 1.1 1.1)))) (number "{k}" (effects (font (size 1.0 1.0)))))\n'
    return s+' ))\n',pos,n
def build(name,comps,title,outdir):
    libs={};pos={};syms='';body=''
    root=uid(name,'root')
    x=y=0; col_x=[60,150,240,330,380]
    order=[r for r in comps if not r.startswith('H')]+[r for r in comps if r.startswith('H')]
    order.sort(key=lambda r:(r!='U1' or name!='main',r.startswith('H'),))
    ci=0;cy=35.56
    for ref in order:
        val,fp,pins,nets,*_=comps[ref]
        sval=val
        if sval not in libs:
            d,p,n=symdef(sval,fp,ref,pins,''); libs[sval]=(d,p,n)
        d,p,n=libs[sval]
        h=(n+5)*G
        if cy+h>262: ci+=1; cy=35.56
        X=round(col_x[ci]/G)*G; Y=round((cy+(n//2)*G)/G)*G
        cy+=h
        u=uid(name,ref)
        body+=f'(symbol (lib_id "FarhanFC:{sval}") (at {X:.2f} {Y:.2f} 0) (unit 1) (in_bom yes) (on_board yes) (dnp no) (uuid {u})\n'
        body+=f' (property "Reference" "{ref}" (at {X:.2f} {Y-(n//2)*G-1.7*G:.2f} 0) (effects (font (size 1.27 1.27) bold)))\n'
        body+=f' (property "Value" "{val}" (at {X:.2f} {Y-(n//2)*G+n*G+G/2:.2f} 0) (effects (font (size 1.27 1.27))))\n'
        body+=f' (property "Footprint" "{fp}" (at {X:.2f} {Y:.2f} 0) (effects (font (size 1.27 1.27)) hide))\n (property "Datasheet" "~" (at {X:.2f} {Y:.2f} 0) (effects (font (size 1.27 1.27)) hide))\n'
        for k in pins: body+=f' (pin "{k}" (uuid {uid(name,ref,k)}))\n'
        body+=f' (instances (project "{name}" (path "/{root}" (reference "{ref}") (unit 1)))))\n'
        for k,(px,py,side) in p.items():
            ax,ay=X+px,Y-py; net=nets.get(k)
            if net is None:
                body+=f'(no_connect (at {ax:.2f} {ay:.2f}) (uuid {uid(name,ref,k,"nc")}))\n'
            else:
                bx=ax+side*G
                body+=f'(wire (pts (xy {ax:.2f} {ay:.2f}) (xy {bx:.2f} {ay:.2f})) (stroke (width 0) (type default)) (uuid {uid(name,ref,k,"w")}))\n'
                body+=f'(global_label "{net}" (shape passive) (at {bx:.2f} {ay:.2f} {180 if side<0 else 0}) (fields_autoplaced) (effects (font (size 1.1 1.1)) (justify {"right" if side<0 else "left"})) (uuid {uid(name,ref,k,"l")}))\n'
    lib=''.join(d.replace('(symbol "',f'(symbol "FarhanFC:',1) for d,_,_ in libs.values())
    s=f'(kicad_sch (version 20230121) (generator farhanfc)\n(uuid {root})\n(paper "A3")\n(title_block (title "{title}") (date "2026-12-23") (rev "1.0") (company "Muhamad Farhan Yusuf Almajid"))\n(lib_symbols\n{lib})\n{body}(sheet_instances (path "/" (page "1")))\n)\n'
    open(f'{outdir}/{name}.kicad_sch','w').write(s)
    return {k:v[0] for k,v in libs.items()}
