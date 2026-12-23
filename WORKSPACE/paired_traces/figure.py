from pathlib import Path
source=Path(__file__).resolve().parent
def rows(s):
    return [x.split() for x in (source/(s+'.txt')).read_text().splitlines()[1:]]
data=rows('choice')
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="820" height="490" viewBox="0 0 820 490" role="img" aria-labelledby="title desc">',
'<title id="title">Winning the first connection and getting a connection are different outcomes</title>',
'<desc id="desc">As more of the past is compared, the former partner is more likely to be first, while its chance of connecting at least once falls slightly.</desc>',
'<rect width="820" height="490" fill="#f6f5f0"/>','<g fill="#192e3b" font-family="system-ui, sans-serif">']
def label(x,y,s,size=16,w=450,col='#192e3b',anchor='start'):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{col}" text-anchor="{anchor}">{s}</text>')
label(34,40,'Who got through first?',26,680)
label(34,68,'Two-step detour   /   100,000 trials per row   /   64 beats to reconnect')
for x,col,name in [(34,'#116963','Former partner'),(255,'#aa5029','Stranger'),(411,'#ced5d5','Tie or neither')]:
    svg.append(f'<rect x="{x}" y="94" width="15" height="15" fill="{col}"/>')
    label(x+22,107,name,15,600)
label(34,150,'Past compared',14,600)
label(677,133,'Former partner',14,620)
label(677,151,'ever connected',14,620)
for i in range(5):
    r=list(map(int,data[i]))
    y=167+i*49
    label(34,y+22,'Ignored' if i==0 else str(r[1])+' beats')
    x=171
    for j,(v,c) in enumerate(zip([r[4],r[5],r[6]+r[7]],['#116963','#aa5029','#ced5d5'])):
        width=473*v/100000
        svg.append(f'<rect x="{x:.3f}" y="{y}" width="{width:.3f}" height="33" fill="{c}"/>')
        if j<2:label(round(x+width/2),y+22,f'{v/1000:.1f}%',15,650,'#ffffff','middle')
        x+=width
    label(727,y+22,f'{r[8]/1000:.1f}%',17,650,'#116963','middle')
label(34,442,'With 16 beats of history, strangers connected first about half as often.',17,620)
label(34,468,'The former partner’s chance of connecting at all fell from 95.1% to 91.6%.',16)
svg.append('</g></svg>')
Path('first.svg').write_text('\n'.join(svg)+'\n')
