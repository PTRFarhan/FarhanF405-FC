// Case FC F405 Modular - Muhamad Farhan Yusuf Almajid
// part = "bawah" | "atas" | "spacer" | "rakit" | "isi"
part="rakit";
colok=false;                  // true = tampilkan colokan servo
$fn=40; e=0.01;
W=49; H=59.2; T=1.6;            // PCB
gap=0.4; wall=1.8;            // jarak ke PCB, tebal dinding
floor_=2; under=3;            // lantai, ruang kaki solder
stack=11;                     // jarak antar PCB (female 8.5 + male 2.5)
sock=11;                      // jarak PCB utama ke dev board
roof_clear=4.4;               // ruang di atas dev board (naikkan ke 5.6 kalau header SWD disolder)
sh_clear=5.5; lid=1.8; roof=1.6;
zP=floor_+under; zPt=zP+T; zM=zPt+stack; zMt=zM+T; zD=zMt+sock; zDt=zD+T;
zs=zMt+sh_clear; zst=zs+lid; zr=zDt+roof_clear; zrt=zr+roof;
split=14.5;
holes=[[3.4,3.3],[45.6,3.3],[3.4,47.3],[45.6,47.3]];
dk=[7.89,8.0,33.22,41.6]; // USB-C di depan (y kecil), microSD di belakang
module fy(){ translate([0,H,0]) mirror([0,1,0]) children(); } // koordinat y KiCad (ke bawah)
module rr(x0,y0,x1,y1,r,z0,z1){ translate([0,0,z0]) linear_extrude(z1-z0) hull() for(x=[x0+r,x1-r],y=[y0+r,y1-r]) translate([x,y]) circle(r); }
module cu(x0,y0,z0,x1,y1,z1){ translate([x0,y0,z0]) cube([x1-x0,y1-y0,z1-z0]); }
o=gap+wall;
module bawah() fy() difference(){
  union(){
    difference(){ rr(-o,-o,W+o,H+o,3+o,0,split); rr(-gap,-gap,W+gap,H+gap,3+gap,floor_,split+1); }
    for(h=holes) translate([h[0],h[1],0]) cylinder(d=7,h=zP);
    for(x=[34,45]) translate([x,56.3,0]) cylinder(d=4,h=zP);   // penopang belakang
  }
  for(h=holes) translate([h[0],h[1],-e]){ cylinder(d=3.4,h=20); cylinder(d=6.5,h=2.6,$fn=6); }
  for(x=[6.9,17]) { cu(x,-9,zP+.6,x+9.2,1,split+1); cu(x,H-1,zP+.6,x+9.2,H+9,split+1); } // kabel baterai depan, ESC belakang
  for(y=[24:4:42]) cu(W-1,y,7.5,W+9,y+2.2,12.5);    // ventilasi BEC
  for(x=[29:4:43]) cu(x,14,-1,x+2.2,42,floor_+1);
}
module tulis(t,s,al="center") linear_extrude(1.2) text(t,size=s,halign=al,valign="center",font="DejaVu Sans:style=Bold");
// tiang dari atap: menahan dev board supaya tidak lepas dari soket, tanpa mengunci
module tiang() fy(){
  for(p=[[9.5,9.3],[39.5,9.3]]) translate([p[0],p[1],zDt+.4]) cylinder(d=2.4,h=zr-zDt);   // sudut depan, celah 0.4 mm
  for(p=[[10.5,47],[38.5,47]]) translate([p[0],p[1],zDt+1.9]) cylinder(d=2.8,h=zr-zDt-1.5); // sudut belakang, di atas kaki header
}
module atas(){ badan_atas(); tiang(); }
module badan_atas() fy() difference(){
  union(){
    difference(){ rr(-o,-o,W+o,H+o,3+o,split,zst); rr(-gap,-gap,W+gap,H+gap,3+gap,split-1,zs); }
    for(h=holes) translate([h[0],h[1],zMt]) cylinder(d=6,h=zs-zMt+.5);
    rr(6.4,6.5,42.6,50.9,1.5,zs,zrt);
  }
  rr(7.6,7.7,41.4,49.9,0.6,zs-1,zr);                 // rongga dev board
  for(h=holes) translate([h[0],h[1],0]){ cylinder(d=3.4,h=60); translate([0,0,zst-1]) cylinder(d=6.2,h=20); }
  cu(0,6.45,zs-1,6.2,44.2,zst+1);                    // JST kiri
  cu(42.85,6.45,zs-1,48.9,44.2,zst+1);               // JST kanan
  cu(27.9,-.1,zs-1,40.9,6.25,zst+1);                 // JST depan
  cu(.8,50.95,zs-1,46.4,59.35,zst+1);                // pin header lurus, colokan servo masuk dari atas
  cu(17,48,zD-2.6,32.4,53,zD+.4);                    // microSD
  cu(12.9,5,zD-.2,25.5,9,zr+.5);                     // USB-C
  translate([23.81,46.4,zr-1]) cylinder(d=2.8,h=9);  // RESET
  translate([20.21,46.4,zr-1]) cylinder(d=2.8,h=9);  // BOOT0
  translate([33.41,24.7,zr-1]) cylinder(d=2,h=9);    // LED
  for(y=[12:4:44]) cu(5,y,zst+5.4,8.5,y+1.8,zr-.8);  // ventilasi baro
  translate([24.5,29,zrt-.6]) mirror([0,1,0]){ tulis("Muhamad Farhan",2.4); translate([0,-4.6]) tulis("Yusuf Almajid",2.4); translate([0,9]) tulis("FC F405",4.6); }
  translate([24.5,13.4,zrt-.6]) linear_extrude(2) polygon([[-3.5,2],[3.5,2],[0,-3.2]]);
  translate([26.0,46.4,zrt-.5]) mirror([0,1,0]) tulis("RST",1.9,"left");
  translate([18.0,46.4,zrt-.5]) mirror([0,1,0]) tulis("BOOT",1.9,"right");
  for(l=[["UART6",12.7],["TELEM",25.3],["I2C",37.9]]) translate([7,l[1],zst+2.9]) rotate([90,0,-90]) mirror([1,0,0]) tulis(l[0],2.3);
  for(l=[["GPS",12.7],["RC",25.3],["UART4",37.9]]) translate([42,l[1],zst+2.9]) rotate([90,0,90]) mirror([1,0,0]) tulis(l[0],2.3);
  for(i=[0:9]) translate([6.5+2.54*i,60.4,zst-.5]) mirror([0,1,0]) tulis(str(i+1),1.15);
}
module spacer() difference(){ cylinder(d=6,h=stack); translate([0,0,-1]) cylinder(d=3.4,h=stack+2); }
module isi() fy(){
  color("darkgreen"){ rr(0,0,W,H,3,zP,zPt); rr(0,0,W,H,3,zM,zMt); }
  color("black") cu(dk[0],dk[1],zD,dk[0]+dk[2],dk[1]+dk[3],zDt);
  color("dimgray"){ for(x=[8,35.94]) cu(x,10,zMt,x+5.08,48.1,zD); cu(30.34,12.95,zPt,35.54,23.2,zM);}
  color("silver"){ cu(14.7,8,zDt,23.64,16,zDt+3.25); cu(17.6,33.2,zD-1.9,31.7,48.4,zD); }
  color("white"){ for(y=[6.5,19.1,31.7]){ cu(.3,y,zMt,6.05,y+12.4,zMt+7); cu(42.95,y,zMt,48.7,y+12.4,zMt+7);} cu(28.2,.3,zMt,40.6,6.05,zMt+7);}
  color("black"){ cu(5.17,51.17,zMt,30.7,58.9,zMt+2.5); cu(31.7,53.7,zMt,44.5,58.9,zMt+2.5); cu(1.1,53.7,zMt,3.7,58.9,zMt+8.5);}
  color("gold"){ for(i=[0:9],j=[0:2]) cu(6.2+2.54*i,52.2+2.54*j,zMt,6.8+2.54*i,52.8+2.54*j,zMt+8.5); for(i=[0:4],j=[0:1]) cu(32.7+2.54*i,54.74+2.54*j,zMt,33.3+2.54*i,55.34+2.54*j,zMt+8.5);}
  if(colok) color("#444",.9) for(i=[0:9]) cu(5.25+2.54*i,51.23,zMt+2.6,7.75+2.54*i,58.87,zMt+16.6);
  color("purple"){ cu(15.5,24.2,zMt+2.5,33.5,37.2,zMt+6.5); cu(16.8,37.7,zMt+2.5,32.2,49.2,zMt+6); } color("navy") cu(14.7,10.1,zMt+2.5,28.7,23.6,zMt+6.5);
  color("royalblue") cu(26.2,25.8,zPt,48.4,42.8,zPt+5.5);
  color("black"){ for(x=[38.7,44.6]) translate([x,11.2,zPt+2.7]) rotate([-90,0,0]) cylinder(d=5.3,h=9.5); translate([9.8,36.25,zPt+4.1]) rotate([0,90,0]) cylinder(d=8,h=11.5);}
  for(x=[11.5,21.5]) color(x<15?"red":"#222"){ translate([x,8,zPt+2.3]) rotate([90,0,0]) cylinder(d=4.4,h=20); translate([x,51,zPt+2.3]) rotate([-90,0,0]) cylinder(d=4.4,h=22);}
  for(h=holes) translate([h[0],h[1],zPt]) spacer();
}
if(part=="bawah") bawah();
if(part=="atas") atas();
if(part=="spacer") for(i=[0:3]) translate([i*9,0,0]) spacer();
if(part=="isi") isi();
if(part=="rakit"){ color("#3a6ea5") bawah(); color("#8fb4d9",.55) atas(); isi(); }
