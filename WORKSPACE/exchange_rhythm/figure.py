"""Render matched error from pulse.txt. No plotting packages needed."""
import sys
from pathlib import Path
data = (Path(sys.argv[1])/'pulse.txt').read_text().splitlines()[1:]
out = {}
for line in data:
    seed,n,u,d,law,N,m,t,mean,*rest = map(float,line.split())
    if (n,u,d)!=(1,2,.4):
        continue
    total,count=out.get((law,t),(0,0))
    out[law,t]=total+m*mean,count+m
ink='#142e47'
teal='#006e63'
def txt(x,y,label,size=18,c=ink,weight=400,align='start'):
    print(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{weight}" text-anchor="{align}">{label}</text>')
def line(x,y,u,v):
    print(f'<path d="M{x} {y} L{u} {v}" stroke="#d7dfe6" fill="none"/>')
print(f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="496" viewBox="0 0 900 496" role="img" aria-labelledby="title desc">
<title id="title">What remains of a half-cycle setback?</title>
<desc id="desc">The average relative timing error falls from 0.5 cycles to 0.062 with supply-dependent speed and stays above 0.35 for both controls.</desc>
<rect width="900" height="496" fill="#fff"/>
<g font-family="DejaVu Sans,sans-serif">''')
txt(38,44,'How much of the setback remains?',29,ink,700)
txt(38,78,'Mean error in the timing between two clocks, measured in cycles',19)
for j in range(6):
    y=390-54*j
    line(84,y,638,y)
    txt(64,y+6,f'{j/10:.1f}',17,ink,400,'end')
for j in range(9):
    txt(86+69*j,417,j,16,ink,400,'middle')
for law,name,y,c,dash in [(0,'Empty speed',164,'#924523','7 4'),(2,'Full speed',222,'#7055a0','2 5'),(1,'Exchange',348,teal,'none')]:
    points=[]
    for j in range(9):
        total,m=out[law,6+j]
        assert m==2786
        value=total/m
        points.append((86+69*j,round(390-540*value,3)))
    xy=' '.join(f'{x},{v}' for x,v in points)
    print(f'<polyline points="{xy}" fill="none" stroke="{c}" stroke-width="3.5" stroke-dasharray="{dash}"/>')
    for x,v in points:
        print(f'<circle cx="{x}" cy="{v}" r="4" fill="{c}"/>')
    print(f'<path d="M{x} {v} L666 {y-5}" fill="none" stroke="{c}"/>')
    txt(676,y,name,18,c,700)
    txt(676,y+23,f'{value:.3f} cycles',17,c)
txt(360,454,'Time since the setback',18,ink,700,'middle')
txt(38,482,'2,786 matched trials   •   Two circulating units   •   Mean one-way travel time 0.40',15,'#486073')
print('</g></svg>')
