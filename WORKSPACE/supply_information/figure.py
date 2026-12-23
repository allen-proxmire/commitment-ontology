"""Generate a chart directly from the two diagnostic logs."""
import csv,statistics
from xml.etree.ElementTree import fromstring
def average(src,**criteria):
    with open(src+'.txt') as f:
        data=[float(row['balanced_accuracy']) for row in csv.DictReader(f,delimiter=' ')
              if all(row[k]==str(v) for k,v in criteria.items())]
    assert len(data)==2
    return statistics.mean(data)
def value(layout,field):
    if field=='refill_phase':
        return average('interval',layout=layout,policy=252,target='room',feature=field)
    return average('information',layout=layout,policy=252,vary=0,window='choice',
                   target='room',swap=0,feature=field)

svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 536" role="img">',
     '<title>Predicting an opening at B from C’s local state</title>',
     '<rect width="880" height="536" fill="#f6f8fc"/>']
navy='#192d45'
muted='#485f74'
teal='#007268'
blue='#345c99'
def text(x,y,s,size=18,c=navy,bold=False):
    svg.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{size}" fill="{c}" font-weight="{700 if bold else 400}">{s}</text>')
def rect(x,y,w,h,c):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{c}"/>')
text(28,43,'Can C’s condition tell us whether B has room?',26,navy,True)
text(28,76,'Balanced accuracy at the second decision. Guessing scores 50%.',18,muted)
for x,c,txt in [(30,teal,'Fixed midpoint'),(295,blue,'Changing distances')]:
    rect(x,103,18,18,c)
    text(x+30,118,txt,18,c,True)
for i in range(6):
    x=337+i*87
    text(x-16,163,str(50+i*5)+'%',15,muted)
    rect(x,173,1,281,'#c7d2de')
for j,(key,name) in enumerate([('stock','Current supply'),('phase','Cycle progress'),('joint','Supply and progress'),('refill_phase','Refill interval and progress')]):
    y=186+70*j
    text(28,y+24,name,18,navy,j==3)
    for k,(layout,c) in enumerate([(0,teal),(2,blue)]):
        v=value(layout,key)
        w=(v-.5)*1740
        rect(337,y+k*23,w,16,c)
        text(345+w,y+14+k*23,f'{v:.1%}',16,c,True)
text(28,487,'The last row adds a memory of how long C waited for its supply to refill.',16,muted)
text(28,514,'Each score averages two tests on new histories. An outside reader made the guesses.',16,muted)
svg.append('</svg>')
out='\n'.join(svg)
fromstring(out)
print(out)
