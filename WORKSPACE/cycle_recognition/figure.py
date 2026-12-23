from pathlib import Path
here=Path(__file__).resolve().parent
rows=[list(map(float,x.split())) for x in (here/'meeting.txt').read_text().splitlines()[1:]]
rows=sorted([r for r in rows if r[0]==521314 and r[1]==150000 and r[5]==0 and r[7]==.3], key=lambda r:r[6])
assert len(rows)==6
out=['<svg xmlns="http://www.w3.org/2000/svg" width="820" height="470" viewBox="0 0 820 470" role="img" aria-labelledby="title desc">',
'<title id="title">The route can reverse the advantage</title>',
'<desc id="desc">On short routes the former partner supplies more first renewals. On longer routes the stranger does. In many trials both offers expire.</desc>',
'<rect width="820" height="470" fill="#f6f6f0"/>','<g font-family="system-ui,sans-serif" fill="#193442">']
def label(x,y,s,size=15,w=450,c='#193442',anchor='start'):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{w}" fill="{c}">{s}</text>')
label(30,40,'A familiar rhythm helps only if the delivery arrives in time',24,680)
label(30,70,'150,000 trials per route   /   Both offers last 0.30 of a typical cycle',16)
cols=['#13695f','#a04928','#dce1df']
for x,c,title in zip([154,370,546],cols,['Former partner','Stranger','Neither']):
    out.append(f'<rect x="{x}" y="98" width="16" height="16" fill="{c}"/>')
    label(x+23,112,title,16,600)
label(30,137,'Travel time',14,620)
for i,r in enumerate(rows):
    y=148+43*i
    label(30,y+21,'%.2f'%r[6],16,600)
    x=154
    for j,c in enumerate(cols):
        frac=r[8+j]/r[1]
        w=624*frac
        out.append(f'<rect x="{x:.3f}" y="{y}" width="{w:.3f}" height="31" fill="{c}"/>')
        label(round(x+w/2),y+21,'%.1f%%'%(100*frac),15,600,'#fff' if j<2 else '#193442','middle')
        x+=w
label(30,427,'Travel time is the mean journey as a fraction of a typical cycle.',15)
label(30,451,'Each row counts all trials. Either offer can expire before the receiver needs a unit.',15)
out.append('</g></svg>')
Path('timing.svg').write_text('\n'.join(out)+'\n')
