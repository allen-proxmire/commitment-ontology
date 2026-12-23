"""Read logs and draw the two primary comparisons. Python 3, standard library."""
from pathlib import Path
from xml.etree import ElementTree

def one(name, **match):
    with Path(name+'.txt').open() as f:
        fields=f.readline().split()
        rows=[dict(zip(fields,map(float,line.split()))) for line in f]
    row,=[r for r in rows if all(r[k]==v for k,v in match.items())]
    return row

def pair(name='rhythm',swap=0):
    return one(name,seed=152361,rule=1,cost=32,d=.4,reset=0,swapped=swap,to=14)['tight_near']
def offer(f):
    r=one('offer',seed=338592,d=.8,position=f)
    return [r[k+'_use'] for k in ('cue','next','swapped')]

ink='#142f48'
muted='#50647a'
teal='#007568'
blue='#37669b'
grey='#64778a'
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 830 640" role="img">',
     '<title>Close timing in pairs and acceptance of offers from C</title>',
     '<rect width="830" height="640" fill="#f7fafc"/>']
def label(x,y,s,size=18,color=ink,weight=400):
    svg.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}">{s}</text>')
def bar(y,s,v,color):
    label(31,y+6,s)
    for w,c in [(450,'#e1e9ef'),(450*v,color)]:
        svg.append(f'<rect x="266" y="{y-10}" width="{w:.2f}" height="20" rx="3" fill="{c}"/>')
    label(731,y+6,f'{v:.1%}',18,ink,700)
label(30,40,'When do two particles renew close together?',25,ink,700)
label(30,71,'Share of pairs that stayed close throughout the late window',18,muted)
bar(110,'Fluctuating supply',pair(),teal)
bar(146,'Different partners¹',pair(swap=1),grey)
bar(182,'Steady speed boost²',pair('average'),blue)
label(31,222,'¹ We compared renewal times from separate runs.',16,muted)
label(31,246,'² The clock used a fixed half-unit boost in place of each visiting unit.',16,muted)
svg.append('<path d="M30 268H800" stroke="#b7cbd8"/>')
label(30,307,'When can B use an offer from C?',25,ink,700)
label(30,338,'Share of offers that found room at B',18,muted)
for i,(pos,s) in enumerate([(.125,'C is one eighth of the way from B to A'),(.5,'C is halfway from B to A')]):
    y=374+135*i
    label(31,y,s,18,ink,700)
    for j,(name,val,color) in enumerate(zip(['Send on passage','Wait for C to renew','Unrelated timing'],offer(pos),[teal,blue,grey])):
        bar(y+33+j*32,name,val,color)
svg.append('</svg>')
result='\n'.join(svg)+'\n'
ElementTree.fromstring(result)
print(result,end='')
