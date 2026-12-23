"""Render the idle-cycle experiment from its replay log, without plotting packages."""
from pathlib import Path
rows=[r.split() for r in Path(__file__).with_name('idle.txt').read_text().splitlines()[1:]]
ink='#193851';muted='#526875';teal='#00695d';orange='#A24114'
g=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 930 450" width="930" height="450" role="img">',
   '<title>Accuracy recovers as the previous supply is spent</title>',
   '<rect width="930" height="450" fill="#f6f9fa"/>']
def label(x,y,t,size=16,col=ink,bold=400,anchor='start'):
    g.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{size}" fill="{col}" font-weight="{bold}" text-anchor="{anchor}">{t}</text>')
def line(x,y,X,Y,color,width=1):
    g.append(f'<path d="M{x} {y} L{X} {Y}" stroke="{color}" stroke-width="{width}"/>')
label(28,39,'Can B make a fresh start?',26,ink,700)
label(28,69,'B spends one leftover portion per idle cycle. The previous balance ranges from zero to seven.',16)
label(30,113,'Correct readings of the new starting supply',16,teal,700)
def x(i):return 104+65*i
def y(score):return round(337-(score-.5)*380,2)
for a in range(50,101,10):
    label(86,y(a/100)+5,f'{a}%',14,muted,400,'end')
    line(96,y(a/100),635,y(a/100),'#c6d2d7')
for i,r in enumerate(rows):
    v=float(r[4]);X=x(i);Y=y(v)
    if i:line(x(i-1),y(float(rows[i-1][4])),X,Y,teal,3)
    g.append(f'<circle cx="{X}" cy="{Y}" r="5" fill="{teal}"/>')
    label(X,366,i,15,ink,400,'middle')
    if i in [0,1,3,5,7]:label(X,Y-13,f'{100*v:.1f}%',15,teal,700,'middle')
label(362,398,'Idle cycles before the next relationship',15,ink,700,'middle')
line(661,103,661,389,'#cad6dc',1)
label(685,136,'After seven cycles',17,ink,700)
for j,t in enumerate(['Every store is empty.', 'B has spent an average', 'of 0.4375 units clearing', 'the old balance.']):
    label(685,171+j*23,t,15,muted)
label(685,288,'Why the flat steps?',16,orange,700)
for j,t in enumerate(['An extra cycle flips some', 'correct readings as well', 'as some incorrect ones.']):
    label(685,316+j*23,t,15,muted)
label(28,433,'Each point uses 4,096 simulated starts. Scores cover deliveries 33 through 80 with eight portions per refill.',14,muted)
Path('fuel.svg').write_text('\n'.join(g+['</svg>','']))
