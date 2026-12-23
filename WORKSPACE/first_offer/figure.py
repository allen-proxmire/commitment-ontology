"""Render the observed B holdings in one selected replay, starting at first contact."""
from pathlib import Path
import sys
rows=(Path(sys.argv[1])/'example.txt').read_text().splitlines()
events=[{} for _ in range(3)]
for line in rows[2:]:
    if line.startswith('variant'): k=int(line.split()[1])
    elif line.startswith('accepted'):assert int(line.split()[1])==int(k==0)
    else:
        row=line.split(maxsplit=5)
        events[k].setdefault(row[5],[]).append(float(row[1]))
first,second,rival,send=[events[0][name][0] for name in
    ('first reaches B','second reaches B','A arrives at B','refill at C')]
release=events[0]['B renews'][-1]
assert first<send<rival<release<second
for e in events:
    assert e['second reaches B'][0]==second and e['A arrives at B'][0]==rival
print('''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="506" viewBox="0 0 960 506" role="img">
<title>One exchange, replayed three ways</title>
<desc>Only in the ordinary run has B released the first offer before the follow-up arrives. With immediate reflection, A takes the place. Without faster progress the first offer is still there.</desc>
<rect width="960" height="506" fill="#fafbf8"/>
<g font-family="DejaVu Sans, sans-serif" fill="#152f3b">''')
def label(x,y,s,size=16,w=400,align='start',color='#152f3b'):
    print(f'<text x="{x:.2f}" y="{y}" font-weight="{w}" font-size="{size}" text-anchor="{align}" fill="{color}">{s}</text>')
def X(t):return 242+552*(t-first)/(second-first)
def line(x,y,xx,yy,c,w=1):
    print(f'<path d="M{x:.2f} {y} L{xx:.2f} {yy}" stroke="{c}" stroke-width="{w}"/>')
label(26,41,'Who is B holding when the second offer arrives?',26,700)
label(26,73,'One midpoint run, replayed with the same arrival times. Time starts when C sends its first offer.',16)
for i,(t,name) in enumerate([(first,'First arrives'),(rival,'A arrives'),(second,'Second arrives')]):
    label(X(t),119,name,16,600,'middle')
    label(X(t),142,f'{t:.3f}',15,400,'middle')
    line(X(t),152,X(t),412,'#9aaab1')
label(26,142,'B’s response',17,600)
for i,(name,outcome,a,b,desc) in enumerate([
    ('Hold as usual','Accepts',first,release,'C’s first offer'),
    ('Send straight back','Declines',rival,second,'A’s unit'),
    ('Hold, no speed gain','Declines',first,second,'C’s first offer')]):
    y=204+i*86
    label(26,y+5,name,17,600)
    line(X(first),y,X(second),y,'#d7e1de',40)
    line(X(a),y,X(b),y,'#116c68' if i!=1 else '#874327',40)
    label((X(a)+X(b))/2,y+6,desc,16,600,'middle','#fff')
    label(818,y+6,outcome,17,700,'start','#116c68' if not i else '#874327')
label(X(release)-4,174,f'Renews at {release:.3f}',15,600,'end','#116c68')
line(X(release),177,X(release),229,'#116c68',2)
line(26,428,934,428,'#b9c8c8')
label(26,458,'Pale sections show when B has room. C sends the follow-up at %.3f in every replay.'%send,16)
label(26,484,'In the first row, B opens just %.3f time units before that offer arrives.'%(second-release),16,600)
print('</g></svg>')
