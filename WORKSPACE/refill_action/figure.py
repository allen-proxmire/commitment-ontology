"""The fixed midpoint, first refill speed control. Denominator is every attempt."""
from pathlib import Path
import sys
import numpy as np
data=np.loadtxt(Path(sys.argv[1])/'speed.txt',skiprows=1)
a=data[data[:,0]==0].reshape(2,5,4,9)
values=a[:,:,:,4:].sum(axis=0)
assert (values[:,:,0]==values[0,:,0]).all()
assert (values[:,3,0]==values[:,3,1]).all()
print('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 535" width="920" height="535" role="img">
<title>When does B accept an offer sent at refill?</title>
<desc>At the fixed midpoint, last-quarter refills lead to 48.5 percent acceptance for the usual trip, versus 5.7 percent for half the time and 15.8 percent for double.</desc>
<rect width="920" height="535" fill="#fafbf9"/>
<g font-family="DejaVu Sans, sans-serif" fill="#102f3c">''')
def label(x,y,txt,size=17,weight=400,anchor='start',color='#123541'):
    print(f'<text x="{x}" y="{y}" font-weight="{weight}" text-anchor="{anchor}" font-size="{size}" fill="{color}">{txt}</text>')
label(30,44,'When does B accept an offer sent at refill?',27,700)
label(30,76,'Fixed midpoint  ·  First refill in 30,000 runs  ·  Share of attempts accepted',17)
label(30,130,'Travel time',18,700)
label(548,113,'C’s progress when the refill arrives',17,600,'middle')
for j,group in enumerate(['First quarter','Second quarter','Third quarter','Last quarter']):
    label(297+167*j,146,group,16,500,'middle')
for i,name in enumerate(['5% of usual','Half','Usual','One and a half','Double']):
    y=161+57*i
    label(30,y+34,name,18,700 if i==2 else 400)
    for j,v in enumerate(values[i]):
        x=217+167*j
        p=v[2]/v[0]
        lo=(234,243,243)
        hi=(3,86,86)
        rgb=tuple(round(l+(h-l)*min(1,p/.60)) for l,h in zip(lo,hi))
        print(f'<rect x="{x}" y="{y}" width="160" height="51" rx="5" fill="rgb{rgb}"/>')
        label(x+80,y+34,f'{100*p:.1f}%',21,700,'middle','#ffffff' if p>.338 else '#0b2931')
label(30,480,'The same 6,013 last-quarter refills were tested at all five travel times.',17,600)
label(30,508,'Only the follow-up flight changed. Every last-quarter offer reached B.',16)
print('</g></svg>')
