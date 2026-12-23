"""Availability diagram for the one-competitor replay. Ends before any second renewal."""
from pathlib import Path
import sys
rows=Path(sys.argv[1],'example.txt').read_text().splitlines()
t,a,r,h,b=[float(s) for s in rows[1].split()[1::2]]
assert t<a<r<h<b
print('''<svg xmlns="http://www.w3.org/2000/svg" width="980" height="510" viewBox="0 0 980 510" role="img">
<title>When does the first offer help?</title>
<desc>In the one-rival replay, the first offer blocks an earlier chance for 0.171 time units. It creates a later advantage lasting 0.075 units, just as the follow-up arrives.</desc>
<rect width="980" height="510" fill="#fbfcfa"/>
<g font-family="DejaVu Sans, sans-serif" fill="#162f3c">''')
def label(x,y,value,size=17,w=400,c='#162f3c',align='start'):
    print(f'<text x="{x:.2f}" y="{y}" font-size="{size}" font-weight="{w}" fill="{c}" text-anchor="{align}">{value}</text>')
def X(time):return 216+710*(time-t)/(1.16-t)
def line(x,y,u,v,color,width=1):
    print(f'<path d="M{x:.2f} {y}L{u:.2f} {v}" stroke="{color}" stroke-width="{width}"/>')
def bar(p,q,y,txt,c,ink):
    line(X(p),y,X(q),y,c,44)
    label((X(p)+X(q))/2,y+6,txt,16,600,ink,'middle')
label(28,42,'The first offer moves the opening',28,700)
label(28,75,'One rival, two replays. The follow-up lands at %.3f in both.'%h,18)
for tm,name,anchor in [(t,'First arrives','middle'),(a,'Rival arrives','middle'),(r,'B renews','end'),(b,'B renews','start')]:
    label(X(tm),121,name,16,600,align=anchor)
    label(X(tm),144,f'{tm:.3f}',15,400,align=anchor)
    line(X(tm),156,X(tm),339,'#b0bebe')
gray='#d9e2e4'
ink='#193948'
rust='#994522'
teal='#066c65'
label(28,201,'B holds the first',17,600)
label(28,270,'B sends it back',17,600)
bar(t,r,195,'Holding the first unit',gray,ink)
bar(r,1.16,195,'Open',teal,'white')
bar(t,a,264,'Open',rust,'white')
bar(a,b,264,'Holding the rival’s unit',gray,ink)
bar(b,1.16,264,'Open',teal,'white')
line(X(t),321,X(a),321,rust,9)
line(X(r),321,X(b),321,teal,9)
line(X(h),155,X(h),341,'#142939',2)
label(X(h),365,f'Follow-up at {h:.3f}',16,700,align='middle')
label(X(t),361,f'Earlier loss of {a-t:.3f}',17,700,rust)
label(X(r)-12,327,f'Later gain of {b-r:.3f}',17,700,teal,'end')
line(28,398,950,398,'#b8c8cc')
label(28,435,'The rival moves on immediately in the first replay. In the second, it gets the place.',17)
label(28,469,'Times use model units from C’s first dispatch. Each row shows B just before a possible follow-up.',16)
print('</g></svg>')
