"""Draw directly from the scores for four successive deliveries."""
from pathlib import Path
def rows(name):
    return [r.split() for r in Path(__file__).with_name(name+'.txt').read_text().splitlines()[1:]]
def find(policy,delay,jitter):
    return next(r for r in rows('opening') if r[:3]==[policy,str(delay),str(jitter)])
data=[find('credit',8,0),find('credit',8,10),find('early',8,0)]
labels=['Count pending returns','Add a 10% chance of delay','Request refills immediately']
ink='#18354b'
teal='#007264'
rust='#aa461c'
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="940" height="405" viewBox="0 0 940 405" role="img">',
     '<title>Four local readings reveal more about starting supply than who went first</title>',
     '<rect width="940" height="405" fill="#f7f9fb"/>']
def label(x,y,s,size=16,color=ink,bold=400,anchor='start'):
    svg.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{size}" fill="{color}" font-weight="{bold}" text-anchor="{anchor}">{s}</text>')
label(26,38,'What could B learn from the first four deliveries?',25,bold=700)
label(26,67,'Each time, read only whether B is ready and where its carrier is. Both small pools start unknown.',16)
label(308,104,'Starting supply',17,teal,700)
label(535,104,'First neighbour',17,rust,700)
def X(u):return round(307+10*(u-50),2)
for v in range(50,101,10):
    x=X(v)
    svg.append(f'<path d="M{x} 119 v207" stroke="#cad5df" stroke-width="1.4"/>')
    label(x,349,'50% chance' if v==50 else str(v)+'%',14,anchor='middle')
for i,r in enumerate(data):
    y=149+72*i
    label(25,y+9,labels[i],16,bold=600)
    for j,color in enumerate([teal,rust]):
        score=100*float(r[9+4*j])
        x=X(score)
        yy=y-11+j*28
        svg.append(f'<rect x="307" y="{yy-8}" width="{x-307:.2f}" height="16" rx="3" fill="{color}"/>')
        label(x+9,yy+5,f'{score:.1f}%',15,color,700)
label(26,389,'Eight-beat refills. Each row uses 4,096 test runs, with separate runs to learn how to read the clues.',15)
Path('timing.svg').write_text('\n'.join(svg+['</svg>','']))
