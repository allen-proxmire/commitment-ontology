"""Read saved counts. Show choice by position and six-edge success separately."""
from pathlib import Path
from xml.etree.ElementTree import fromstring

def read(name):
    with Path(name+'.txt').open() as f:
        keys=f.readline().split()
        return [dict(zip(keys,line.split())) for line in f]

learning=[r for r in read('learn') if r['seed']=='219063' and r['physical']=='1']
ring=[r for r in read('neighbours') if r['d']=='0.30' and r['change']==r['shuffled']=='0']

svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 661" role="img">',
     '<title>Timing choices for C and collective timing in a ring</title>',
     '<rect width="820" height="661" fill="#f6f9fb"/>']
navy='#19354c'
teal='#007467'
blue='#3f679b'
muted='#516576'
def label(x,y,text,size=18,color=navy,bold=False):
    svg.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{size}" font-weight="{700 if bold else 400}" fill="{color}">{text}</text>')
def bar(x,y,w,color):
    svg.append(f'<rect x="{x}" y="{y}" width="{w:.2f}" height="22" fill="{color}"/>')
label(30,43,'What C learned from its own returns',26,bold=True)
label(30,77,'Share of particles choosing each timing after 16 practice offers',18,muted)
for i,(pos,txt) in enumerate([('0.125','Near B'),('0.500','Halfway'),('0.875','Near A')]):
    row,=[r for r in learning if r['position']==pos and r['rule']=='return']
    late=float(row['choose_late'])
    y=110+46*i
    label(30,y+17,txt)
    label(164,y+17,f'{1-late:.1%}',18,blue,True)
    bar(240,y,452*(1-late),blue)
    bar(240+452*(1-late),y,452*late,teal)
    label(712,y+17,f'{late:.1%}',18,teal,True)
label(166,263,'Send at renewal',17,blue,True)
label(518,263,'Wait one more cycle',17,teal,True)
label(30,300,'C chose the better timing most often near either end. Halfway, it split evenly.',17,muted)
svg.append('<path d="M30 326 H790" stroke="#aec1cc"/>')
label(30,369,'When all six neighbouring pairs stayed close',25,bold=True)
label(30,401,'Share of rings passing the late timing test at a mean trip time of 0.30',18,muted)
for i,(k,txt) in enumerate([('1','One shared space'),('4','Two spaces, send one¹'),('3','Two spaces, send both¹'),('2','Two spaces, send both')]):
    rows=[r for r in ring if r['slots']==k]
    pct=sum(int(r['late_rings']) for r in rows)/sum(int(r['N']) for r in rows)
    y=430+42*i
    label(30,y+17,txt)
    bar(270,y,420,'#dce5ec')
    bar(270,y,420*pct,teal if i==3 else blue)
    label(705,y+17,f'{pct:.2%}',18,navy,True)
label(30,620,'¹ Only the first visiting unit speeds up the receiving clock in these two tests.',17,muted)
svg.append('</svg>')
result='\n'.join(svg)
fromstring(result)
print(result)
