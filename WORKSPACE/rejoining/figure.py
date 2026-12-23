"""Show a matched pair from the chronological search, using the actual event logs."""
from pathlib import Path
lines=Path(__file__).with_name('twins.txt').read_text().splitlines()
def events(i):
    r=lines[i*7+4].split()[1:]
    return [(int(t.split('-')[0]),t.split('-')[1]) for t in r]
a,b=events(0),events(1)
assert [t for t,n in a]==[t for t,n in b]==[43,44,46,79,87]
assert a[-2:]==[(79,'C'),(87,'D')] and b[-2:]==[(79,'D'),(87,'C')]
assert 'old C replacement C' in lines[6] and 'old C replacement D' in lines[13]
ink='#16384d';muted='#455e71';teal='#006b62';rust='#a93c19'
g=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 944 432" width="944" height="432" role="img">',
   '<title>The same five arrival times can leave C or D beside A</title>',
   '<rect width="944" height="432" fill="#f6f9fb"/>']
def label(x,y,s,size=16,c=ink,w=400,align='start'):
    g.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{size}" fill="{c}" font-weight="{w}" text-anchor="{align}">{s}</text>')
def box(x,y,w,h,c):
    g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" rx="7"/>')
label(30,41,'Same arrivals, different partners',27,ink,700)
label(30,73,'B receives five units on the same beats in both histories. The last two come from different sources.',16)
label(30,127,'Arrival beat',16,ink,700)
for j,(t,name) in enumerate(a):label(217+101*j,127,t,17,ink,700,'middle')
label(808,127,'After beat 110',16,ink,700,'middle')
for r,row in enumerate((a,b)):
    y=152+79*r
    label(30,y+36,'History '+str(r+1),17,ink,700)
    for j,(_,name) in enumerate(row):
        x=217+101*j
        box(x-39,y,78,55,'#e1eaf0' if j<3 else '#d2efe9' if name=='C' else '#fae3d8')
        label(x,y+36,name,23,ink if j<3 else teal if name=='C' else rust,700,'middle')
    box(706,y,203,55,teal if not r else rust)
    label(808,y+35,'A and C' if not r else 'A and D',19,'white',700,'middle')
label(30,324,'At beat 70',16,ink,700)
label(175,324,'A takes D’s place. B now holds one unit each from A and C.',16)
label(30,359,'At beat 110',16,ink,700)
label(175,359,'C’s place opens. The unit that arrived on beat 79 gets it.',16)
label(30,403,'The letters identify the sources for us. The timing reader at B does not see them. Columns show event order.',15,muted)
Path('handover.svg').write_text('\n'.join(g+['</svg>','']))
