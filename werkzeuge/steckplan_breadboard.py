P=36; X0=430; Y0=120
cols={c:X0+i*P for i,c in enumerate('abcde')}
cols.update({c:X0+(7+i)*P for i,c in enumerate('fghij')})
LM,LP=X0-4*P,X0-3*P+0; LP=X0-2.6*P; LM=X0-3.8*P
RP,RM=cols['j']+2.6*P,cols['j']+3.8*P
Y=lambda r:Y0+r*P
o=[]
A=o.append
W,H=1360,1080
def t(x,y,s,z=17,a='middle',c='#222',w=400): A(f'<text x="{x}" y="{y}" font-size="{z}" text-anchor="{a}" fill="{c}" font-weight="{w}">{s}</text>')
A(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="Arial,Helvetica,sans-serif"><rect width="100%" height="100%" fill="#fff"/>')
t(40,48,'Pelletofen: Steckplan für das Breadboard',28,'start',w=700)
t(40,78,'Ansicht von oben, Reihen 1 bis 24. Jede Reihe a–e und f–j ist in sich verbunden.',17,'start','#555')
A(f'<rect x="{LM-28}" y="{Y(0)-12}" width="{RM-LM+56}" height="{24*P+48}" rx="12" fill="#f4f1ea" stroke="#bbb"/>')
A(f'<rect x="{cols["e"]+22}" y="{Y(1)-14}" width="{3*P-44}" height="{23*P+28}" fill="#ddd8cc"/>')
for x,c,s in((LM,'#333','−'),(LP,'#d32f2f','+'),(RP,'#e67e00','+'),(RM,'#7a4a21','−')):
  A(f'<line x1="{x}" x2="{x}" y1="{Y(1)-10}" y2="{Y(24)+10}" stroke="{c}" stroke-width="3" opacity=".45"/>'); t(x,Y(0)+10,s,24,c=c,w=700)
for r in range(1,25):
  for x in list(cols.values())+[LM,LP,RP,RM]: A(f'<rect x="{x-4}" y="{Y(r)-4}" width="8" height="8" rx="2" fill="#8d8a83"/>')
  t(cols['a']-24,Y(r)+5,r,14,c='#666'); t(cols['j']+24,Y(r)+5,r,14,c='#666')
for c,x in cols.items(): t(x,Y(0)+12,c,15,c='#666')
def wire(pts,c):
  d='M'+' L'.join(f'{x} {y}' for x,y in pts)
  A(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="10" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{c}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>')
  for x,y in(pts[0],pts[-1]): A(f'<circle cx="{x}" cy="{y}" r="6.5" fill="{c}" stroke="#fff" stroke-width="1.5"/>')
C=cols
R,K,G,B,V,O,M,D='#d32f2f','#333','#2e9e4f','#1f6fd6','#8e35b5','#e67e00','#7a4a21','#0097a7'
EX=190; SX=1130
wire([(EX,Y(2)),(LP,Y(2))],R); wire([(EX,Y(4)),(LM,Y(4))],K)
wire([(EX,Y(10)),(C['j'],Y(10)),(C['j'],Y(12))],G)
wire([(EX,Y(22)),(C['a'],Y(22))],B)
wire([(LP,Y(19)),(C['a'],Y(19))],R)
wire([(RP,Y(9)),(C['d'],Y(9)),(C['d'],Y(12))],O)
wire([(LM,Y(15)),(C['g'],Y(15)),(C['g'],Y(13))],K)
wire([(LP,Y(16)),(C['h'],Y(16)),(C['h'],Y(14))],R)
wire([(C['j'],Y(20)),(RM,Y(20))],M)
wire([(C['j'],Y(19)),(SX,Y(19))],D)
wire([(SX,Y(23)),(RP,Y(23))],O); wire([(SX,Y(16)),(RM,Y(16))],M)
import math
def res(a,b,s,lx,ly,anc='middle'):
  (x1,y1),(x2,y2)=a,b; an=math.degrees(math.atan2(y2-y1,x2-x1)); mx,my=(x1+x2)/2,(y1+y2)/2
  A(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#fff" stroke-width="8"/><line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#666" stroke-width="4"/>')
  A(f'<g transform="translate({mx} {my}) rotate({an})"><rect x="-37" y="-13" width="74" height="26" rx="9" fill="#ecd3a2" stroke="#8a6d3b" stroke-width="2"/><text y="6" text-anchor="middle" font-size="17" font-weight="700" fill="#222">{s}</text></g>')
  for x,y in(a,b): A(f'<circle cx="{x}" cy="{y}" r="6" fill="#666" stroke="#fff"/>')
res((C['a'],Y(20)),(C['e'],Y(22)),'220 Ω',0,0)
res((C['d'],Y(13)),(C['g'],Y(19)),'470 Ω',0,0)
res((C['g'],Y(12)),(C['j'],Y(14)),'10 kΩ',0,0)
for n,r in(('B',12),('C',19)):
  x=C['e']; w=3*P
  for xx in(C['e'],C['f']):
    for q in(r,r+1): A(f'<circle cx="{xx}" cy="{Y(q)}" r="6" fill="#999" stroke="#333"/>')
  A(f'<rect x="{x+9}" y="{Y(r)-17}" width="{w-18}" height="{P+34}" rx="5" fill="#2b2b2b"/><circle cx="{x+20}" cy="{Y(r)-7}" r="4.5" fill="#fff"/>')
  t(x+w/2,Y(r)+P/2+9,n,25,c='#fff',w=700)
  t(x+20,Y(r)+14,1,13,c='#fff');t(x+20,Y(r+1)+8,2,13,c='#fff');t(x+w-20,Y(r)+14,4,13,c='#fff');t(x+w-20,Y(r+1)+8,3,13,c='#fff')
for r in range(1,25):
  for x in(cols['a']-24,cols['j']+24):
    A(f'<rect x="{x-11}" y="{Y(r)-9}" width="22" height="18" rx="4" fill="#f4f1ea"/>'); t(x,Y(r)+5,r,14,c='#444',w=700)
A(f'<rect x="30" y="{Y(1)-10}" width="{EX-30}" height="{22.4*P}" rx="10" fill="#1d3b53"/>')
t(110,Y(13),'ESP32',26,c='#fff',w=700);t(110,Y(13)+26,'Reihenfolge der',14,c='#cde');t(110,Y(13)+44,'Pins schematisch',14,c='#cde')
for r,s in((2,'3V3'),(4,'GND'),(10,'GPIO25'),(22,'GPIO26')): t(EX-14,Y(r)+6,s,18,'end','#fff',700)
A(f'<rect x="{SX}" y="{Y(14)+14}" width="205" height="{9.2*P}" rx="10" fill="#5b4636"/>')
t(SX+102,Y(15)+6,'Ofen Sub-D',18,c='#fff',w=700)
for r_,q in((16,'7  Masse'),(19,'8  Daten')): t(SX+16,Y(r_)+7,q,18,'start','#fff',700)
t(SX+16,Y(17)+10,'3  20 V: frei',16,'start','#fff'); t(SX+16,Y(18)+8,'5  Signal: frei',16,'start','#fff')
t(SX+16,Y(23)+7,'1  5 V',18,'start','#fff',700); t(SX+16,Y(21)+7,'2, 4, 6, 9: frei',16,'start','#fff')
y=Y(1)+4
t(RM+50,y,'Optokoppler LTV 817C',18,'start',w=700)
for i,s in enumerate(('B  Empfangen','C  Senden','Punkt = Pin 1, oben links')): t(RM+50,y+28+i*25,s,17,'start')
y+=165
t(RM+50,y,'Schienen',18,'start',w=700)
for i,(s,c) in enumerate((('links +   ESP 3,3 V',R),('links −   ESP GND',K),('rechts +   5 V Ofenseite',O),('rechts −   Ofen Masse',M))): t(RM+50,y+28+i*25,s,17,'start',c,700)
y+=165
t(RM+50,y,'Linke und rechte Minus-',17,'start',w=700);t(RM+50,y+23,'schiene nicht verbinden.',17,'start',w=700)
t(40,H-22,'Der ESP32 läuft am eigenen USB-Netzteil.',17,'start','#555')
A('</svg>')
open('steckplan-breadboard.svg','w').write('\n'.join(o))
