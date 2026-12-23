"""Draw the central comparisons from the saved logs with Python's standard library."""
from pathlib import Path
import xml.etree.ElementTree as ET

def load(stem):
    lines = Path(stem+'.txt').read_text().splitlines()
    return [dict(zip(lines[0].split(), map(float, line.split()))) for line in lines[1:]]

tests = [r for r in load('check') if r['N']==12000]
cuts = load('cut')
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 870 700" role="img">',
     '<title>Timing an offer and restoring the supply at the ends of a chain</title>',
     '<rect width="870" height="700" fill="#f5f8fa"/>']
ink='#15314a'
muted='#445d70'
blue='#42698b'
green='#00776a'
def label(x,y,txt,size=18,c=ink,bold=False):
    svg.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{size}" font-weight="{700 if bold else 400}" fill="{c}">{txt}</text>')
def bar(y,txt,v,show,color):
    label(28,y+6,txt)
    for w,c in [(435,'#dbe6eb'),(435*v,color)]:
        svg.append(f'<rect x="290" y="{y-10}" width="{w:.3f}" height="20" fill="{c}"/>')
    label(745,y+6,show,18,ink,True)
label(28,42,'Can C time its offer using just its current cycle?',25,ink,True)
label(28,76,'Average number of offers B could use per run, across 24,000 starts at the midpoint',17,muted)
for j,(rule,text) in enumerate([(0,'Send immediately'),(258,'Copy another run'),(255,'Wait until renewal'),(252,'Use current progress')]):
    rows=[r for r in tests if r['policy']==rule]
    assert len(rows)==2
    value=sum(round(r['hits']*r['N']) for r in rows)/24000
    bar(117+45*j,text,value/2,f'{value:.2f}',green if rule==252 else blue)
label(28,294,'C used its first quarter to send immediately. Later in its cycle it waited for renewal.',17,muted)
svg.append('<path d="M28 320 H840" stroke="#b6c9d3"/>')
label(28,361,'What did the five remaining particles lose?',25,ink,True)
label(28,394,'Share of 883 previously coordinated chains that were close again in the later window',17,muted)
for j,(mode,factor,text) in enumerate([(0,1,'Keep sixth neighbour'),(1,1,'Remove both links'),(2,1,'Keep links, cap boost¹'),(4,1,'Use two local loops'),(3,1.2,'Raise end speeds 20%²')]):
    rows=[r for r in cuts if r['change']==mode and r['factor']==factor]
    assert sum(r['eligible'] for r in rows)==883
    value=sum(r['before_and_after'] for r in rows)/883
    bar(433+41*j,text,value,f'{value:.2%}',green if mode in (3,4) else blue)
label(28,644,'¹ Only one visiting unit affects the speed of each exposed end. The links stay in place.',16,muted)
label(28,673,'² After disconnection, the model increases the speed factor of the two end clocks.',16,muted)
svg.append('</svg>')
result='\n'.join(svg)
ET.fromstring(result)
print(result)
