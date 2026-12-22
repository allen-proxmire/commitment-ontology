"""Show the joint probabilities of two tentative answers. No sampled data."""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import re

mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'CO-kept','font.family':'DejaVu Sans'})
ink='#17324A'
muted='#445F74'
teal='#006F68'
ochre='#F0C57D'
fig=plt.figure(figsize=(10,4.9))
def put(x,y,t,sz=11,c=ink,b=False):
    fig.text(x,y,t,va='center',fontsize=sz,color=c,weight='bold' if b else 'normal')
put(.04,.92,'Same chance each time, different chances of two yeses',16,ink,True)
put(.04,.83,'Two starting states of the older clock. The newcomer has a 77.5% chance of a yes on either request.',11,muted)
line=next(s for s in Path('twice.txt').read_text().splitlines() if 'range (10, 12)' in s)
p,a,b=map(float,re.findall(r'0\.\d+',line))
assert p==.775
colors=[teal,ochre,ink]
ax=fig.add_axes((.05,.255,.9,.369))
ax.set(xlim=(-.171,1.005),ylim=(-.5,1.5))
ax.axis('off')
for i,(u,name) in enumerate(((a,'First state'),(b,'Second state'))):
    values=[u,2*(p-u),1-2*p+u]
    assert abs(values[0]+.5*values[1]-p)<1e-12
    ax.text(-.014,1-i,name,ha='right',va='center',color=ink,weight='bold',fontsize=11)
    x=0
    for j,(v,c) in enumerate(zip(values,colors)):
        ax.barh(1-i,v,left=x,height=.73,color=c,edgecolor='white',linewidth=1.6)
        ax.text(x+.5*v,1-i,f'{v*100:.2f}%',color=ink if j==1 else 'white',ha='center',va='center',fontsize=10,weight='bold')
        x+=v
for x,t,c in zip((.185,.42,.65),('Two yeses','One yes','No yeses'),colors):
    put(x,.706,'■',14,c)
    put(x+.023,.706,t,11,ink,True)
put(.04,.165,'The second state produces more matching answers, including more pairs of noes.',11,ink,True)
put(.04,.079,'Model probabilities for pulse dates 10 and 12. Both requests are tentative. No payment occurs between them.',10,muted)
fig.savefig('two_answers.svg',metadata={'Date':None})
fig.savefig('/tmp/two_answers7.png',dpi=100)
