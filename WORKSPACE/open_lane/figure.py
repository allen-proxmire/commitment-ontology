"""Plot the main steady-traffic results from the replayed meetings."""
from pathlib import Path
rows=Path(__file__).with_name('meetings.txt').read_text().splitlines()
data={(int(r[0]),int(r[1])):list(map(float,r)) for s in rows[1:] if (r:=s.split()) and r[2:4]==['0','128']}
ink='#17364b';muted='#4d6271';teal='#006658';orange='#a33d14';slate='#566189'
g=['<svg xmlns="http://www.w3.org/2000/svg" width="968" height="494" viewBox="0 0 968 494" role="img">',
   '<title>More pairs compete, leaving B less time to clear old information</title>',
   '<rect width="968" height="494" fill="#f7f9fb"/>']
def text(x,y,s,size=15,color=ink,bold=400,anchor='start'):
    g.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{size}" fill="{color}" font-weight="{bold}" text-anchor="{anchor}">{s}</text>')
def line(x,y,X,Y,color,width=1):
    g.append(f'<path d="M{x} {y} L{X} {Y}" stroke="{color}" stroke-width="{width}"/>')
def dot(x,y,c):
    g.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{c}"/>')
text(26,39,'Crowded handovers leave less time to clear an old clue',25,ink,700)
text(26,70,'B keeps its fuel and clock as new pairs compete for access. Each setting covers 2,048 handovers.',16)
text(26,117,'Handovers with no break',18,ink,700)
text(26,142,'Share starting immediately',14,muted)
text(420,117,'Can B identify the new starting supply?',18,ink,700)
line(389,101,389,453,'#ccd8df')
for x,c,s in [(422,teal,'Spend unpaired fuel'),(632,orange,'Drain each beat'),(799,slate,'Keep all fuel')]:
    dot(x+6,144,c);text(x+18,149,s,14,c,600)
def yy(v):return round(394-499*(v-.5),1)
for v in [.5,.6,.7,.8,.9]:
    y=yy(v)
    line(482,y,926,y,'#ccd8df')
    text(469,y+5,str(round(v*100))+'%',14,muted,400,'end')
for i,n in enumerate([1,2,4,8]):
    r=data[n,1];y=193+i*61
    text(27,y+5,str(n)+(' pair' if i==0 else ' pairs'),15,ink,600)
    w=round(r[7]*217,2)
    g.append(f'<rect x="97" y="{y-11}" width="{w}" height="22" rx="3" fill="#366489"/>')
    text(106+w,y+6,f'{100*r[7]:.1f}%',15,ink,600)
    x=503+i*131
    text(x,419,n,15,ink,600,'middle')
    for code,c in [(-1,teal),(1,orange),(0,slate)]:
        u=data[n,code][12]
        if i:line(x-131,yy(data[n//2,code][12]),x,yy(u),c,3)
        dot(x,yy(u),c)
        if code==-1:text(x,yy(u)-12,f'{u*100:.1f}%',15,c,700,'middle')
text(691,446,'Competing pairs',15,ink,700,'middle')
text(26,476,'The spending rules here apply only between relationships. The observer knows when each relationship ends.',14,muted)
Path('handover.svg').write_text('\n'.join(g+['</svg>','']))
