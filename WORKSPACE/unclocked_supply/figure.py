from pathlib import Path
folder=Path(__file__).resolve().parent
def rows(name):
    return [list(map(float,r.split())) for r in (folder/(name+'.txt')).read_text().splitlines()[1:]]
out=['<svg xmlns="http://www.w3.org/2000/svg" width="840" height="442" viewBox="0 0 840 442" role="img" aria-labelledby="title desc">',
'<title id="title">Which clues survived the delay?</title>',
'<desc id="desc">Comparing current amounts alone gave chance level recognition. Stored arrival times and 16 echo exchanges gave about 75 percent accuracy on balanced routes, falling near chance when one direction took longer.</desc>',
'<rect width="840" height="442" fill="#f7f6f0"/>','<g fill="#183443" font-family="system-ui,sans-serif">']
def label(x,y,msg,size=16,w=400,col='#183443',anchor='start'):
    out.append(f'<text x="{x}" y="{y}" font-weight="{w}" font-size="{size}" text-anchor="{anchor}" fill="{col}">{msg}</text>')
label(30,42,'Recognizing a former partner after the break',26,700)
label(30,72,'Independent clocks   /   Both candidates had a previous partner')
def pos(q):return 323+900*(q-.45)
for n in range(50,101,10):
    x=pos(n/100)
    out.append(f'<path d="M{x} 118V344" stroke="#abb8b7" stroke-width="{2 if n==50 else 1}" />')
    label(x,108,str(n)+'%',13,550,anchor='middle')
label(pos(.5),367,'chance',14,600,anchor='middle')
items=[('Current amounts only',rows('combined')[-2][7]),('Same test, fresh sample',rows('combined')[-1][7])]
lines=[r for r in rows('echo') if r[0]==.03 and r[3]==.125]
items.extend([('History, 16 balanced echoes',next(r[-1] for r in lines if r[1]==0 and r[2]==16)),('History, 16 uneven echoes',next(r[-1] for r in lines if r[1]==.5 and r[2]==16)),('History, perfect alignment',lines[0][-1])])
for i,(name,q) in enumerate(items):
    y=143+42*i+(12 if i>=2 else 0)
    c='#196459' if i<2 else '#994223'
    label(30,y+5,name,16,550)
    out.append(f'<path d="M{pos(.5)} {y} H{pos(q):.3f}" stroke="{c}" stroke-width="5"/><circle cx="{pos(q):.3f}" cy="{y}" r="6" fill="{c}"/>')
    label(pos(q)+13,y+5,f'{100*q:.1f}%',15,650,c)
label(30,402,'The history tests assume stored event times. Perfect alignment is a reference case.',15)
label(30,424,'The supply tests use one reply and no event log. These experiments use different inputs.',15)
out.append('</g></svg>')
Path('clues.svg').write_text('\n'.join(out)+'\n')
