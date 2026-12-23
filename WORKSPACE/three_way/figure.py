"""One local history, computed directly from the three speeds."""
F=520/1024
u,v,w=[(7/3)*(F+j)/(1+F+j) for j in range(3)]
a,b,c=.10,.30,.72
one=a+(1-u*a)/v
two=b+(one-b)*v/w
later=two+(1-v/w)*(c-b)
assert two<c<later<one
ink='#152f44'
blue='#295480'
green='#026b61'
red='#b74823'
def text(x,y,label,size=18,col=ink,bold=0,anc='start'):
    print(f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" font-weight="{700 if bold else 400}" text-anchor="{anc}">{label}</text>')
def px(t):return round(68+940*t,2)
def bar(t0,t1,y,color):
    print(f'<rect x="{px(t0)}" y="{y}" width="{round(px(t1)-px(t0),2)}" height="29" rx="3" fill="{color}"/>')
def tick(t,y,z,color,dash="none"):
    print(f'<path d="M{px(t)} {y} V{z}" fill="none" stroke="{color}" stroke-width="2" stroke-dasharray="{dash}"/>')
print('''<svg viewBox="0 0 920 550" width="920" height="550" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="title desc">
<title id="title">What does leaving a place open buy?</title>
<desc id="desc">The second unit from the left speeds up the center. Holding a place for the right lets it arrive before renewal.</desc>
<rect width="920" height="550" fill="#fff"/><g font-family="DejaVu Sans, sans-serif">''')
text(40,49,"What does leaving a place open buy?",30,ink,1)
text(40,85,"The same three arrivals reach a particle with two places.",20)
for t,label,col in [(a,'Left arrives',blue),(b,'Left again',blue),(c,'Right arrives',green)]:
    text(px(t),135,label,17,col,1,'middle')
    text(px(t),158,f'{t:.2f}',16,col,0,'middle')
    for start,stop in [(207,292),(363,450)]:tick(t,start,stop,col,"4 5")
for y,tag,t,col in [(218,"Accept both from the left",two,red),(375,"Reserve one place for the right",later,green)]:
    text(47,y-24,tag,20,ink,1)
    text(869,y-24,'Renewal at '+f'{t:.4f}',18,col,1,'end')
    for j in (0,36):bar(0,.84,y+j,'#edf1f5')
    bar(a,t,y,blue)
    bar(b if t==two else c,t,y+36,blue if t==two else green)
    tick(t,y-9,y+74,col)
text(47,316,'The right side arrives after this renewal.',18,red)
text(47,474,'The right side arrives in time to take part in this renewal.',18,green)
text(47,523,f'The center renews {later-two:.4f} time units later. Each renewal still costs 32 parts.',17,ink,1)
print('</g></svg>')
