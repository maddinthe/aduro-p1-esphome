import sys
# Aufruf: ... seite  = Platine seitlich gewendet, Antenne bleibt oben
#         ... oben   = Platine ueber die Oberkante gewendet, Antenne zeigt nach unten
OBEN=sys.argv[1:]==['oben']
P=44; o=[]; A=o.append
W,H=1720,1330; YT=222
NET={'3V3':'#d32f2f','GND':'#333333','RX':'#2e9e4f','TX':'#1f6fd6','LEDC':'#8e35b5','5VO':'#e67e00','LEDB':'#e0559a','DATA':'#0097a7','GNDO':'#7a4a21'}
# Zinnbahnen (Nachbarpads) und isolierte Bruecken auf der Loetseite
TR=[('3V3',['D1','E1','F1']),('RX',['D3','D4','E4','E5','E6','E7','E8','E9','F9']),('TX',['D10','E10','F10']),('LEDC',['D12','D13']),
    ('5VO',['A3','A4']),('LEDB',['A5','A6']),('GNDO',['A11','A12','A13']),('DATA',['A14','A15'])]
BR=[('3V3','D1','D14'),('GND','D5','F14'),('DATA','A10','A14')]
L=['3V3','EN','SVP','SVN','P34','P35','P32','P33','P25','P26','P27','P14','P12','GND','P13','SD2','SD3','CMD','5V']
Rr=['GND','P23','P22','TX','RX','P21','GND','P19','P18','P5','P17','P16','P4','P0','P2','P15','SD1','SD0','CLK']
PIN={}
for i in range(19): PIN['ESP.L.'+L[i]]='F%d'%(i+1); PIN['ESP.R%d.'%(i+1)+Rr[i]]='O%d'%(i+1)
PIN.update({'B1':'A4','B2':'A5','B3':'D5','B4':'D4','C1':'D14','C2':'D13','C3':'A13','C4':'A14','10k.a':'D1','10k.b':'D3','220.a':'D10','220.b':'D12','470.a':'A6','470.b':'A10',
 'K.5V':'A3','K.M1':'A11','K.M2':'A12','K.D':'A15'})
# Pruefung
par={}
def f(x):
    par.setdefault(x,x)
    while par[x]!=x:x=par[x]
    return x
def xy(p): return ord(p[0])-65,int(p[1:])
seen={}
for n,ps in TR:
    for a,b in zip(ps,ps[1:]):
        (x,y),(u,v)=xy(a),xy(b); assert abs(x-u)+abs(y-v)==1
        par[f(a)]=f(b)
    for p in ps: assert p not in seen; seen[p]=n
for n,a,b in BR: par[f(a)]=f(b)
pads=list(PIN.values()); assert len(pads)==len(set(pads)),'Loch doppelt belegt'
got={}
for k,p in PIN.items(): got.setdefault(f(p),set()).add(k)
got={frozenset(s) for s in got.values() if len(s)>1}
want={frozenset(s) for s in [{'ESP.L.3V3','10k.a','C1'},{'ESP.L.P25','10k.b','B4'},{'ESP.L.GND','B3'},{'ESP.L.P26','220.a'},{'220.b','C2'},{'K.5V','B1'},{'B2','470.a'},{'470.b','C4','K.D'},{'C3','K.M1','K.M2'}]}
assert got==want,(got^want); print('Netzliste stimmt, kein Loch doppelt')
def t(x,y,s,z=18,a='start',c='#222',w=400,h=0):
    hal='paint-order="stroke" stroke="#f0dfb8" stroke-width="9"' if h else ''
    A(f'<text x="{x}" y="{y}" font-size="{z}" text-anchor="{a}" fill="{c}" font-weight="{w}" {hal} font-family="Liberation Sans,Arial">{s}</text>')
A(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="#fff"/>')
t(50,60,'Pelletofen: Lochrasterplatine, 15 × 19 Löcher',36,w=700)
t(50,95,'Zugeschnitten etwa 40 × 50 mm. ESP32 fest eingelötet, Antenne oben, USB unten.',20,c='#555')
def panel(x0,mir):
    X=lambda c:x0+((14-c) if mir and not OBEN else c)*P
    Y=lambda r:YT+((19-r) if mir and OBEN else r-1)*P
    q=lambda p:(X(xy(p)[0]),Y(xy(p)[1]))
    t(x0-32,138,('Lötseite, über die Oberkante gewendet' if OBEN else 'Lötseite, seitlich gewendet (wie eine Buchseite)') if mir else 'Bestückungsseite (von oben)',24,w=700)
    A(f'<rect x="{x0-P*.72}" y="{YT-P*.72}" width="{P*15.44}" height="{P*19.44}" rx="6" fill="#f0dfb8" stroke="#a98f55" stroke-width="2"/>')
    for c in range(15):
        t(X(c),YT-58,chr(65+c),16,'middle','#666')
        for r in range(1,20): A(f'<circle cx="{X(c)}" cy="{Y(r)}" r="9" fill="#cf9a5b"/><circle cx="{X(c)}" cy="{Y(r)}" r="4" fill="#fff"/>')
    for r in range(1,20): t(x0-P*.72-(26 if mir and not OBEN else 10),Y(r)+6,r,16,'end','#666')
    return X,Y,q
X,Y,q=panel(100,False)
# ESP
A(f'<rect x="{X(5)-1.02*P}" y="{Y(1)-1.1*P}" width="{P*11.04}" height="{P*20.4}" rx="8" fill="#1f3b54" fill-opacity=".93"/>')
A(f'<rect x="{X(7)}" y="{Y(1)-1.1*P}" width="{P*5}" height="{P*1.3}" fill="#0f2233"/>'); t(X(9.5),Y(1)-.35*P,'Antenne',16,'middle','#cfe0ee')
A(f'<rect x="{X(8.6)}" y="{Y(19)-.4*P}" width="{P*1.8}" height="{P*1.0}" rx="4" fill="#b9c0c6"/>'); t(X(9.5),Y(19)+.25*P,'USB',16,'middle')
t(X(9.5),Y(10),'ESP32',32,'middle','#fff',700)
used={0:'3V3',8:'RX',9:'TX',13:'GND'}
for i in range(19):
    c=NET[used[i]] if i in used else '#8fa3b3'
    A(f'<circle cx="{X(5)}" cy="{Y(i+1)}" r="11" fill="{c}" stroke="#fff" stroke-width="{3 if i in used else 1}"/>')
    t(X(5)+20,Y(i+1)+6,L[i],17,c='#fff' if i in used else '#a9bccb',w=700 if i in used else 400)
    A(f'<circle cx="{X(14)}" cy="{Y(i+1)}" r="11" fill="#8fa3b3" stroke="#fff"/>'); t(X(14)-20,Y(i+1)+6,Rr[i],17,'end','#a9bccb')
def opto(n,r,pins,dot):
    A(f'<rect x="{X(0)+13}" y="{Y(r)-.42*P}" width="{3*P-26}" height="{1.84*P}" rx="5" fill="#2a2a2a"/>')
    t(X(1.5),Y(r)+.5*P+10,n,28,'middle','#fff',700)
    for (c,rr),lab in pins.items():
        A(f'<circle cx="{X(c)}" cy="{Y(rr)}" r="10" fill="#999" stroke="#222"/>'); t(X(c)+(26 if c==0 else -26),Y(rr)+6,lab,16,'middle','#fff')
    A(f'<circle cx="{X(dot[0])+(19 if dot[0]==0 else -19)}" cy="{Y(dot[1])+(-9 if dot[0]==0 else 13)}" r="5" fill="#fff"/>')
opto('B',4,{(0,4):1,(0,5):2,(3,5):3,(3,4):4},(0,4))
opto('C',13,{(3,14):1,(3,13):2,(0,13):3,(0,14):4},(3,14))
def res(a,b,s,stand):
    (x,y),(u,v)=q(a),q(b)
    A(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="#666" stroke-width="5"/><circle cx="{u}" cy="{v}" r="8" fill="#666"/><circle cx="{x}" cy="{y}" r="8" fill="#666"/>')
    if stand: A(f'<circle cx="{x}" cy="{y}" r="19" fill="#ecd6a0" stroke="#8a6d3b" stroke-width="3"/>'); t(x-26,y+6,s,17,'end',w=700,h=1)
    else:
        A(f'<rect x="{x-19}" y="{(y+v)/2-54}" width="38" height="108" rx="12" fill="#ecd6a0" stroke="#8a6d3b" stroke-width="3"/>'); t(x+27,(y+v)/2+6,s,17,w=700,h=1)
res('D1','D3','10 kΩ',1); res('D10','D12','220 Ω',1); res('A6','A10','470 Ω',0)
for p,n,s in [('A3','5VO','5 V'),('A11','GNDO','Masse'),('A12','GNDO','Masse'),('A15','DATA','Daten')]:
    x,y=q(p); A(f'<circle cx="{x}" cy="{y}" r="13" fill="{NET[n]}" stroke="#fff" stroke-width="3"/>'); t(x+20,y+6,s,17,c=NET[n],w=700,h=1)
X,Y,q=panel(960,True)
sx,sy=(-1,-1) if OBEN else (1,1)
# Umriss des ESP auf der anderen Seite
xl=min(X(5),X(14))-1.02*P; yo=Y(19)-.9*P if OBEN else Y(1)-1.1*P
A(f'<rect x="{xl}" y="{yo}" width="{P*11.04}" height="{P*20.0}" rx="8" fill="#1f3b54" fill-opacity=".10" stroke="#1f3b54" stroke-width="2" stroke-dasharray="6 6"/>')
t(X(10),Y(10)+6,'ESP32 (andere Seite)',20,'middle','#1f3b54',700,1)
t(X(10),Y(1.5)+6,'Antenne unten' if OBEN else 'Antenne oben',17,'middle','#1f3b54',700,1)
t(X(10),Y(18.5)+6,'USB oben' if OBEN else 'USB unten',17,'middle','#1f3b54',700,1)
for n,ps in TR:
    A(f'<polyline points="{" ".join("%s,%s"%q(p) for p in ps)}" fill="none" stroke="{NET[n]}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round" opacity=".85"/>')
def br(n,pts):
    s=" ".join("%s,%s"%p for p in pts)
    A(f'<polyline points="{s}" fill="none" stroke="#fff" stroke-width="11" stroke-linejoin="round"/><polyline points="{s}" fill="none" stroke="{NET[n]}" stroke-width="6" stroke-dasharray="14 7" stroke-linejoin="round"/>')
    for x,y in (pts[0],pts[-1]): A(f'<circle cx="{x}" cy="{y}" r="11" fill="{NET[n]}" stroke="#fff" stroke-width="3"/>')
a,b=q('D1'),q('D14'); m=X(3)-sx*.36*P; br('3V3',[a,(m,a[1]+sy*.5*P),(m,b[1]-sy*.5*P),b])
a,b=q('D5'),q('F14'); m=X(3)-sx*.66*P
br('GND',[a,(m,a[1]+sy*.5*P),(m,Y(11)+sy*.5*P),(b[0]+sx*.5*P,Y(12)+sy*.5*P),(b[0]+sx*.5*P,b[1]-sy*.5*P),b])
a,b=q('A10'),q('A14'); m=X(0)+sx*.45*P; br('DATA',[a,(m,a[1]+sy*.5*P),(m,b[1]-sy*.5*P),b])
for k,p in PIN.items():
    x,y=q(p)
    if not any(p in b for b in BR): A(f'<circle cx="{x}" cy="{y}" r="7" fill="#dfe3e6" stroke="#555"/>')
for p,s in [('F1','3V3'),('F9','P25'),('F10','P26'),('F14','GND')]:
    x,y=q(p); t(x-sx*18,y+6,s,17,'start' if OBEN else 'end',w=700,h=1)
for s,c in (('ESP-Reihe mit 3V3','F'),('ESP-Reihe mit CLK','O')):
    x,_=q(c+'1'); t(x,YT+18*P+62,s,15,'middle','#666')
y=1130
t(68,y,'Kabel zum Sub-D',20,w=700)
for i,(s,n) in enumerate([('A3: 5 V, Sub-D Pin 1','5VO'),('A11 und A12: Masse, Sub-D Pin 7','GNDO'),('A15: Daten, Sub-D Pin 8','DATA')]): t(68,y+30+i*28,s,18,c=NET[n],w=700)
t(430,y,'Bauteile',20,w=700)
for i,s in enumerate(['B empfängt, Punkt (Pin 1) an A4','C sendet, um 180° gedreht, Punkt an D14','10 kΩ und 220 Ω stehend, 470 Ω liegend','Spalten B und C bleiben lötfrei (Trennung)']): t(430,y+30+i*28,s,18)
t(930,y,'Lötseite',20,w=700)
for i,s in enumerate(['Breite Linie: Zinnbahn oder blanker Draht von Pad zu Pad','Gestrichelt: 3 isolierte Brücken: D1 zu D14, D5 zu F14, A10 zu A14','Masse vom Ofen (braun) und GND vom ESP (schwarz) nicht verbinden','ESP-Reihe mit CLK (Spalte O) nur zum Halten, ohne Verbindung']): t(930,y+30+i*28,s,18)
A('</svg>'); open('s.svg','w').write('\n'.join(o))
