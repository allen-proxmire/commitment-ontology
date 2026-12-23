from pathlib import Path
base=Path(__file__).resolve().parent
lines=(base/'links.txt').read_text().splitlines()
runs=[list(map(int,x.split())) for x in lines[1:]]
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 400" width="840" height="400" role="img" aria-labelledby="title desc">',
'<title id="title">A link can return and disappear again</title>',
'<desc id="desc">Four surviving steps. Timing variation makes returns more common. Many such connections disappear again by beat 64.</desc>',
'<rect width="840" height="400" fill="#f5f6f3"/>',
'<g font-family="system-ui,sans-serif" fill="#173041">']
def label(x,y,s,sz=16,bold=400,color='#173041'):
    svg.append(f'<text x="{x}" y="{y}" font-size="{sz}" font-weight="{bold}" fill="{color}">{s}</text>')
label(32,40,'How often did the same two places reconnect?',26,650)
label(32,70,'Four steps apart after removal   /   20,000 runs per setting   /   64 beats',16)
for i,(r,p,title) in enumerate([(64,0,'Fixed travel time'),(64,10,'Occasional delays'),(1,10,'Occasional delays')]):
    row,=[x for x in runs if x[:4]==[4,r,p,0]]
    y=113+i*91
    label(32,y+8,title,17,650)
    label(32,y+32,'One switch per place' if r==1 else 'Ample funds to switch',15)
    for j,(k,color) in enumerate([(7,'#196965'),(8,'#ac552a')]):
        a=row[k]/row[4]
        y0=y+26*j-9
        svg.append(f'<rect x="268" y="{y0}" width="452" height="18" fill="#e0e6e5"/><rect x="268" y="{y0}" width="{452*a:.3f}" height="18" fill="{color}"/>')
        label(735,y0+15,f'{100*a:.1f}%',16,650,color)
for x,c,msg in [(32,'#196965','Returned at least once'),(370,'#ac552a','Present at the end')]:
    svg.append(f'<rect x="{x}" y="361" width="16" height="16" fill="{c}"/>')
    label(x+25,375,msg,16,600,c)
svg.append('</g></svg>')
Path('returns.svg').write_text('\n'.join(svg)+'\n')
