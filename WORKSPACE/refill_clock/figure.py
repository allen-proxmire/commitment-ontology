"""Render the two midpoint controls and the changing-route repeat."""
from pathlib import Path
from collections import defaultdict
from statistics import mean
import sys
scores=defaultdict(list)
for line in (Path(sys.argv[1])/'clocks.txt').read_text().splitlines():
    r=line.split()
    if r[0]=='layout': layout=int(r[1])
    if r[0]=='wait': wait=int(r[1])
    if r[0]=='shuffle': layout=int(r[1])
    if r[0] in ('now','shuffled') and r[1] in ('x','zero'):
        scores[layout,2 if r[0]=='shuffled' else wait,r[1]].append(float(r[2])*100)
print("""<svg xmlns="http://www.w3.org/2000/svg" width="920" height="466" viewBox="0 0 920 466" role="img">
<title>Reading B’s opening at C’s second decision</title>
<desc>With a fixed midpoint, shuffling delays across runs takes the real clock down to chance. A standardized clock started at dispatch still reaches 63 percent.</desc>
<rect width="920" height="466" fill="#f8faf9"/>
<g font-family="DejaVu Sans, sans-serif" fill="#153540">""")
def label(x,y,s,size=16,bold=400,color='#153540',anchor='start'):
    print(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{bold}" fill="{color}" text-anchor="{anchor}">{s}</text>')
def line(x,y,xx,yy,color,width=1):
    print(f'<path d="M{x} {y} L{xx} {yy}" stroke="{color}" stroke-width="{width}"/>')
label(28,40,'Can C’s clock tell whether B has room?',26,700)
label(28,69,'Balanced accuracy at the second decision. Guessing scores 50%.',17)
for j,(layout,title) in enumerate([(0,'Fixed midpoint'),(2,'Changing distances')]):
    x=279+j*326
    label(x,115,title,18,700)
    for k in range(50,66,5):
        xx=x+(k-50)*15
        label(xx,145,f'{k}%',14,400,'#476271','middle')
        line(xx,155,xx,385,'#93a5ad' if k==50 else '#dce5e6')
    for i,(act,name) in enumerate([(0,'Send immediately'),(2,'Swap waiting times'),(1,'Wait for renewal')]):
        y=178+i*82
        if j==0:label(28,y+16,name,18,600)
        for h,(k,c) in enumerate([('x','#086a64'),('zero','#a64317')]):
            v=scores[layout,act,k]
            assert len(v)==2
            value=mean(v)
            xx=x+15*(value-50)
            yy=y+25*h
            line(x,yy,xx,yy,c,10)
            print(f'<circle cx="{xx}" cy="{yy}" r="5" fill="{c}"/>')
            label(xx+11,yy+5,f'{value:.1f}%',15,600,c)
line(28,402,892,402,'#bccdce')
for x,c,s in [(32,'#086a64','C’s actual clock'),(305,'#a64317','Standardized test clock started at dispatch')]:
    line(x,433,x+23,433,c,10)
    label(x+36,439,s,17)
print('</g></svg>')
