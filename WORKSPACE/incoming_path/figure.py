"""Render the matched outlet experiment from its verified log."""
import csv,sys
from pathlib import Path
data=list(csv.DictReader((Path(sys.argv[1])/'mouth.txt').open(),delimiter=' '))
ink='#102d43'
green='#00695c'
gold='#a84221'
grey='#e4ebef'
def label(x,y,s,sz=17,color=ink,bold=False,anchor='start'):
    print(f'<text x="{x}" y="{y}" font-size="{sz}" fill="{color}" font-weight="{700 if bold else 400}" text-anchor="{anchor}">{s}</text>')
print('''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="548" viewBox="0 0 900 548" role="img" aria-labelledby="name desc">
<title id="name">Can the second departure respond to the first?</title>
<desc id="desc">The two departures are 0.020 time units apart. Extending the occupied stretch from 0.015 to 0.030 raises the fraction showing repeated visits from both neighbours from zero to 75.6 percent.</desc>
<rect width="900" height="548" fill="white"/><g font-family="DejaVu Sans,sans-serif">''')
label(38,47,'Can the second departure respond to the first?',28,ink,True)
label(38,82,'Two units leave 0.020 time units apart. The first takes the upper path.',18)
for j,radius in enumerate([.015,.03]):
    y=175+176*j
    color=[gold,green][j]
    label(40,y-46,'First unit has cleared the entrance' if not j else 'First unit still occupies the entrance',19,color,True)
    print(f'<path d="M83 {y+23} L151 {y} H395 M83 {y+23} L151 {y+46} H395" stroke="#94a9b4" fill="none" stroke-width="4"/>')
    for ypos in (y,y+46):
        print(f'<path d="M151 {ypos} h{radius*6400}" stroke="{color}" stroke-opacity=".23" stroke-width="23"/>')
    print(f'<circle cx="83" cy="{y+23}" r="19" fill="{ink}"/><circle cx="279" cy="{y}" r="12" fill="{color}"/>')
    label(83,y+29,'2',16,'white',True,'middle')
    label(279,y+5,'1',14,'white',True,'middle')
    label(40,y+93,f'Occupied for {radius:.3f} time units',17)
    rows=[r for r in data if r['placement']=='1' and float(r['d'])==.4 and float(r['separation'])==.02 and float(r['visible'])==radius]
    assert len(rows)==2
    for k,(column,name) in enumerate([('regular14','Repeated visits from both sides'),('recovered','Timing recovered after a shift')]):
        pct=100*sum(int(r[column]) for r in rows)/sum(int(r['N']) for r in rows)
        u=y-10+k*62
        label(460,u-9,name,16)
        print(f'<rect x="460" y="{u}" width="300" height="17" fill="{grey}"/><rect x="460" y="{u}" width="{3*pct}" height="17" fill="{color}"/>')
        label(775,u+15,f'{pct:.2f}%',17,color,True)
print('<path d="M40 470 H855" stroke="#bacbd0"/>')
label(40,502,'In the first case either path is equally likely. In the second the lower path wins.',18,ink,True)
label(40,530,'2,000 matched starts per condition   •   Five sites   •   Mean travel time 0.40',16)
print('</g></svg>')
