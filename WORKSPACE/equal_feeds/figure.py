from pathlib import Path
root=Path(__file__).resolve().parent
rows=[l.split() for l in (root/'example.txt').read_text().splitlines()[1:]]
times=[float(x[2]) for x in rows if x[0]=='renewal']
a,b,c,d=times
assert a<.18<b<c<b+.30<d<1.8
segments=[(0,.18,2),(.18,b,1),(b,b+.30,2),(b+.30,d,1),(d,1.8,2)]
for v in rows:
    if v[0]!='renewal':
        t=float(v[0])
        assert int(v[1])==next(n for x,y,n in segments if x<=t<y or (t==y==1.8))
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 402" width="840" height="402" role="img" aria-labelledby="title desc">',
'<title id="title">Two units, one rule</title>',
'<desc id="desc">One or two whole units are always in flight. A holds one from time 0.18 to 0.79 and B holds one from 1.09 to 1.69. There is no gap in movement.</desc>',
'<rect width="840" height="402" fill="#f8f7f0"/>','<g fill="#183346" font-family="system-ui, sans-serif">']
def label(x,y,s,size=15,w=450,c='#183346',anchor='start'):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{c}" font-size="{size}" font-weight="{w}">{s}</text>')
def X(t):return 164+349*t
def rect(x,y,w,h,col):
    out.append(f'<rect x="{x:.3f}" y="{y}" width="{w:.3f}" height="{h}" fill="{col}"/>')
label(30,43,'Two units follow the same rule',27,700)
label(30,72,'Either place can keep a unit briefly while the other unit travels.',17)
for y,s in [(138,'In motion'),(211,'Stays at A'),(268,'Stays at B')]:
    label(30,y,s,17,600)
    rect(164,y-24,628.2,36,'#e3e8e6')
for t,u,n in segments:
    rect(X(t),114,X(u)-X(t),36,'#174967' if n==2 else '#417c80')
    label(X((u+t)/2),138,str(n),17,700,'white','middle')
for i,(x,y) in enumerate([(.18,b),(b+.30,d)]):
    z=187+57*i
    rect(X(x),z,X(y)-X(x),36,'#a4492b')
    label(X((x+y)/2),z+24,f'{x:.2f} to {y:.2f}',15,650,'white','middle')
for t in [0,.3,.6,.9,1.2,1.5,1.8]:
    label(X(t),315,f'{t:.1f}',14,450,'#193948','middle')
label(30,315,'Model time',15,550)
label(30,363,'At 0.18, A has just sent a unit. Even the fastest crossing takes 0.24.',16,600)
label(30,386,'A can keep the new arrival because the earlier unit is still on its way.',16)
out.append('</g></svg>')
Path('units.svg').write_text('\n'.join(out)+'\n')
