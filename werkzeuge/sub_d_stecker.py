# Zeichnet die Belegung des Sub-D-Steckers (Stifte) als s.svg
o=[];A=o.append
def t(x,y,s,z=22,a='start',c='#222',w=400): A(f'<text x="{x}" y="{y}" font-size="{z}" text-anchor="{a}" fill="{c}" font-weight="{w}" font-family="Liberation Sans,Arial">{s}</text>')
A('<svg xmlns="http://www.w3.org/2000/svg" width="1500" height="960"><rect width="1500" height="960" fill="#fff"/>')
t(50,62,'Pelletofen: Sub-D-Stecker, 9-polig, Stifte',36,w=700)
t(50,96,'Breite Reihe jeweils oben. Nummern nach Norm, sie stehen meist auch klein im Kunststoff neben den Kontakten.',20,c='#555')
C={1:'#d32f2f',7:'#333333',8:'#2e9e4f'}
def view(x0,title,sub,mir,fill):
    t(x0+295,170,title,26,'middle',w=700); t(x0+295,200,sub,18,'middle','#555')
    A(f'<path d="M{x0+20} 290H{x0+570}Q{x0+592} 290 {x0+590} 316L{x0+560} 520Q{x0+555} 550 {x0+525} 550H{x0+65}Q{x0+35} 550 {x0+30} 520L{x0} 316Q{x0-2} 290 {x0+20} 290Z" fill="{fill}" stroke="#666" stroke-width="4"/>')
    p={}
    for i in range(5): p[5-i if mir else i+1]=(x0+103+i*96,370)
    for i in range(4): p[9-i if mir else i+6]=(x0+151+i*96,470)
    if mir:
        x,y=p[1]; A(f'<path d="M{x} {y}V245" stroke="{C[1]}" stroke-width="8"/>'); t(x-14,262,'Rot, 5 V',20,'end',C[1],700)
        x,y=p[8]; A(f'<path d="M{x} {y}V600" stroke="{C[8]}" stroke-width="8"/>'); t(x+12,628,'Grün, Daten',20,'end',C[8],700)
        x,y=p[7]; A(f'<path d="M{x-7} {y}V600" stroke="{C[7]}" stroke-width="8"/><path d="M{x+7} {y}V600" stroke="#333" stroke-width="10"/><path d="M{x+7} {y}V598" stroke="#fff" stroke-width="6"/>'); t(x-12,628,'Schwarz + Weiß, Masse',20,'start',C[7],700)
    for n,(x,y) in p.items():
        A(f'<circle cx="{x}" cy="{y}" r="27" fill="{C.get(n,"#fff")}" stroke="{"#fff" if n in C else "#999"}" stroke-width="3"/>'); t(x,y+9,n,25,'middle','#fff' if n in C else '#888',700)
view(95,'Lötseite (hier wird gelötet)','Blick von hinten auf die Lötkelche',True,'#e9e3d6')
view(815,'Steckseite (zur Kontrolle)','Blick von vorn auf die Stifte',False,'#d5dadd')
X=[50,200,480,640]
for x,s in zip(X,('Sub-D','Ader im USB-Kabel','Signal','Platine')): t(x,700,s,20,w=700)
A('<path d="M50 714H800" stroke="#999"/>')
for i,r in enumerate([(1,'Rot','5 V','A3'),(7,'Schwarz','Masse','A11'),(7,'Weiß','Masse','A12'),(8,'Grün','Daten','A15')]):
    for x,s in zip(X,r): t(x,746+i*32,s,20,c=C[r[0]] if x==50 else '#222',w=700 if x==50 else 400)
t(880,700,'Hinweise',20,w=700)
for i,s in enumerate(['Schwarz und Weiß kommen beide an Pin 7','2, 3, 4, 5, 6 und 9 bleiben frei (3 führt 20 V)','Schirm auf beiden Seiten abschneiden und isolieren','Vor dem Einstecken messen: 1 und 8 je +5 V gegen 7']): t(880,746+i*32,s,20)
A('</svg>');open('s.svg','w').write('\n'.join(o))
