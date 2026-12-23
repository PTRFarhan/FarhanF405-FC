#!/bin/bash
# Bangun ulang seluruh proyek KiCad. Butuh KiCad 7+, Java, freerouting 1.9, xvfb
set -e
SRC=$(cd "$(dirname "$0")";pwd); OUT=${1:-$SRC/../hardware/kicad}; FR=${FR:-$SRC/freerouting.jar}
mkdir -p $OUT/pustaka $OUT/main $OUT/power
cd $SRC
if [ ! -f $OUT/pustaka/3d/WeAct_STM32F405RGT6.step ]; then python3 models.py $OUT/pustaka/3d; fi   # butuh cadquery, model standar disalin dari kicad-packages3d
python3 footprints.py $OUT/pustaka/FarhanFC.pretty
/usr/bin/python3 - "$OUT" <<'P'
import sys
from design import MAIN,POWER
from schematic import build
import project
o=sys.argv[1]; s={}
s.update(build('main',MAIN,'FC F405 Modular - PCB utama',o+'/main'))
s.update(build('power',POWER,'FC F405 Modular - PCB daya 40A',o+'/power'))
open(o+'/pustaka/FarhanFC.kicad_sym','w').write('(kicad_symbol_lib (version 20220914) (generator farhanfc)\n'+''.join(s.values())+')\n')
for n,c,p in(('main',project.MAINC,project.MAINP),('power',project.POWC,project.POWP)):
    open(f'{o}/{n}/{n}.kicad_pro','w').write(project.pro(n,c,p))
    open(f'{o}/{n}/fp-lib-table','w').write(project.FPT); open(f'{o}/{n}/sym-lib-table','w').write(project.SYT)
P
for n in main power; do /usr/bin/python3 board.py $n $OUT/$n; cp $OUT/$n/$n.kicad_pcb /tmp/$n.unrouted.kicad_pcb; done
/usr/bin/python3 - "$OUT" <<'P'
import sys,project
o=sys.argv[1]
for n,c,p in(('main',project.MAINC,project.MAINP),('power',project.POWC,project.POWP)): open(f'{o}/{n}/{n}.kicad_pro','w').write(project.pro(n,c,p))
P
mkdir -p routes
for n in main power; do
  P=$OUT/$n/$n.kicad_pcb
  # REROUTE=1 kalau posisi komponen atau net berubah
  if [ -n "$REROUTE" ] || [ ! -f routes/$n.ses ]; then
    D=$(mktemp -d); /usr/bin/python3 route.py export $P $D/$n.dsn
    (cd $D && xvfb-run -a timeout ${FRT:-400} java -jar $FR -de $n.dsn -do $n.ses -da -mp ${MP:-40} > $D/log 2>&1) || true
    cp $D/$n.ses routes/$n.ses
  fi
  /usr/bin/python3 route.py import $P routes/$n.ses
  /usr/bin/python3 finish.py $P $OUT/$n/DRC_$n.txt --stitch
done
