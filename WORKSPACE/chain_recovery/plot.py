"""Chart the two matched controlled batches. No graphics packages required."""
import sys,csv
from pathlib import Path
rows=list(csv.DictReader((Path(sys.argv[1])/'prediction.txt').open(),delimiter=' '))
ink='#102e44'
muted='#415a6b'
color=['#ac3819','#00695d','#5946aa']
def text(x,y,s,size=18,c=ink,bold=False,anchor='start'):
    print(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{700 if bold else 400}" text-anchor="{anchor}">{s}</text>')
print('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 575" width="920" height="575" role="img" aria-labelledby="title desc">
<title id="title">A head start spreads along the chain</title>
<desc id="desc">The middle renews 0.10 time units early. After twelve rounds all five renew about 0.030 earlier than their undisturbed copies.</desc>
<rect width="920" height="575" fill="white"/>
<g font-family="DejaVu Sans, sans-serif">''')
text(42,47,"A head start spreads along the chain",31,ink,True)
text(42,82,"Mean time gained compared with the same five clocks left undisturbed",19,muted)
for j,label in enumerate(['Middle clock','Adjacent clocks','End clocks']):
    x=52+j*246
    print(f'<circle cx="{x}" cy="119" r="6" fill="{color[j]}"/>')
    text(x+14,125,label,18,color[j],True)
for k in range(6):
    y=460-58*k
    print(f'<path d="M105 {y} H850" stroke="#d9e3e8"/>')
    text(88,y+6,f'{k*.02:.2f}',17,muted,False,'end')
def dot(i,s):return 105+62*i,round(460-2900*s,3)
for i in range(13):text(dot(i,0)[0],488,str(i),16,muted,False,'middle')
for j,name in enumerate(['mean_center_shift','mean_near_shift','mean_end_shift']):
    points=[dot(0,.1 if not j else 0)]
    for k in range(1,13):
        take=[r for r in rows if float(r['d'])==.4 and r['mode']=='2' and int(r['layer'])==k]
        assert len(take)==2 and all(int(r['paired_valid'])==4000 for r in take)
        points.append(dot(k,sum(float(r[name]) for r in take)/2))
    xy=' '.join(f'{x},{y}' for x,y in points)
    print(f'<polyline points="{xy}" fill="none" stroke="{color[j]}" stroke-width="3.5"/>')
    for x,y in points:
        print(f'<circle cx="{x}" cy="{y}" r="{5-j}" fill="{color[j]}"/>')
text(464,231,"By round 12",19,ink,True)
text(464,260,"All five renew about 0.030 time units early.",17,muted)
text(464,287,"Their timing relative to one another recovers.",17,muted)
print('<path d="M761 306 L822 355" fill="none" stroke="#526d80" stroke-width="1.5"/>')
text(477,523,"Exchange round",19,ink,True,'middle')
text(42,557,"8,000 controlled comparisons    •    Two units per link    •    Mean one-way travel time 0.40",16,muted)
print('</g></svg>')
