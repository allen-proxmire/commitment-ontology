from pathlib import Path
base=Path(__file__).resolve().parent
rows=[x.split() for x in (base/'example.txt').read_text().splitlines()[1:]]
s=['<svg xmlns="http://www.w3.org/2000/svg" width="856" height="430" viewBox="0 0 856 430" role="img" aria-labelledby="t d">',
'<title id="t">Six renewals use up the free supply while one unit keeps moving</title>',
'<desc id="d">The first two rows show contacts at A and B. Each renewal reduces the free amount at one place by a quarter of a unit. Following the sixth renewal both clocks stop. The one moving unit continues to cross.</desc>',
'<rect width="856" height="430" fill="#f7f6f1"/>','<g font-family="system-ui, sans-serif" fill="#153449">']
def text(x,y,v,sz=15,w=450,c='#153449',anchor='start'):
    s.append(f'<text x="{x}" y="{y}" font-size="{sz}" font-weight="{w}" fill="{c}" text-anchor="{anchor}">{v}</text>')
text(26,37,'Both clocks stop while one unit keeps moving',26,690)
text(26,66,'Each filled circle is a renewal. Each hollow circle is a return without renewal.',16)
def xx(t):return 157+float(t)*98
def yy(f):return 333-120*float(f)
for y,word in [(115,'A'),(165,'B')]:
    text(30,y+5,'Contact at '+word,16,600)
    s.append(f'<line x1="157" y1="{y}" x2="804" y2="{y}" stroke="#a6b3b9"/>')
for row in rows:
    x=xx(row[0]);y=115 if row[1]=='A' else 165
    col='#116860' if row[1]=='A' else '#a44c26'
    if row[3]=='1':s.append(f'<line x1="{x}" x2="{x}" y1="{y+8}" y2="333" stroke="{col}" stroke-dasharray="3,5" opacity=".48"/>')
    s.append(f'<circle cx="{x}" cy="{y}" r="7" stroke="{col}" stroke-width="2.2" fill="{col if row[3]=="1" else "#f7f6f1"}"/>')
text(30,215,'Free supply',16,600)
for f in [0,.5,1,1.5]:
    y=yy(f/2)
    text(135,y+5,f'{f/2:g}',13,450,'#193948','end')
    s.append(f'<line x1="157" x2="804" y1="{y}" y2="{y}" stroke="#d3dbd8"/>')
for k,c in [(4,'#116860'),(5,'#a44c26')]:
    y=yy(.75)
    d=f'M157 {y}'
    for row in rows:
        d+=f' H{xx(row[0])} V{yy(row[k])}'
    if k==5:dash='stroke-dasharray="6,4"'
    else:dash=''
    s.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="3.5" {dash}/>')
text(30,363,'Model time',14)
for x in [0,1.2,2.4,3.6,4.8,5.4,6.6]:text(xx(x),363,str(x),14,450,'#193948','middle')
text(30,404,'A   solid',15,650,'#116860')
text(145,404,'B   dashed',15,650,'#a44c26')
text(270,404,'After 5.4, both places have zero free supply.',16,600)
s.append('</g></svg>')
Path('six.svg').write_text('\n'.join(s)+'\n')
