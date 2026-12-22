"""Charts of proposal-register information and motion during a wait."""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'commonrule','font.family':'DejaVu Sans'})
ink='#15324A'
muted='#40596E'
teal='#007369'
red='#A4411B'
def put(x,y,t,sz=11,c=ink,bold=False):
    fig.text(x,y,t,va='center',fontsize=sz,color=c,weight='bold' if bold else 'normal')
def style(ax):
    ax.set_axisbelow(True)
    ax.grid(axis='y',color='#DDE7EC')
    ax.spines[:].set_visible(False)
    ax.tick_params(colors=muted,length=0,pad=7)
def save(name):
    fig.savefig(name+'.svg',metadata={'Date':None})
    fig.savefig('/tmp/'+name+'6.png',dpi=88)
    plt.close(fig)
lines=Path('contact.txt').read_text().splitlines()
gap=[float(x.rsplit('[',1)[0].split()[-1])*100 for x in lines if x.startswith('P alone')]
assert np.allclose(gap,[7.58629427,18.73646173])
fig=plt.figure(figsize=(10,4.5))
put(.05,.92,'What can a neighbour learn from the same proposal?',16,ink,True)
put(.05,.822,'Largest change in the chance of a positive result as the input varies, in percentage points',11,muted)
a=fig.add_axes([.23,.27,.71,.47])
style(a)
a.grid(False)
a.grid(axis='x',color='#DFE7ED')
a.set(xlim=(-1,22),ylim=(-.45,1.55),yticks=[0,1],yticklabels=['Joint rule','Store and memory'],xticks=range(0,21,5))
for j,z in enumerate(gap[::-1]):
    a.barh(j,z,height=.34,color=red)
    a.plot(0,j,'o',color=teal,markersize=10,markeredgecolor='white')
    a.text(z+.5,j,f'{z:.2f}',color=red,va='center',weight='bold')
put(.055,.145,'●  Reading P’s own win gives zero in both cases.',10,teal,True)
put(.49,.145,'The bars use interference in P’s proposal alone.',10,red,True)
put(.05,.057,'Each rule is fixed across 67 schedules. The interference test assumes an isolated proposal with no separate copy.',10,muted)
save('proposal')
lines=Path('wait_motion.txt').read_text().splitlines()
a81=[float(x.split()[-2])*100 for x in lines if '81 0.45' in x]
values=[0,25,50,100]
assert len(a81)==4
fig=plt.figure(figsize=(9.3,4.5))
put(.055,.92,'Same grants, different electrical readings',16,ink,True)
put(.055,.825,'Chance of a positive meter reading when A is waiting, for the 81° input',11,muted)
ax=fig.add_axes([.105,.265,.825,.46])
style(ax)
ax.set(ylim=(23,43),yticks=[25,30,35,40],yticklabels=['25%','30%','35%','40%'],xticks=values,
       xticklabels=['Stopped','Quarter speed','Half speed','Full speed'],xlim=(-9,108))
ax.scatter(values,a81,color=teal,s=85)
for x,y in zip(values,a81):
    ax.text(x,y+1.5,f'{y:.2f}%',weight='bold',ha='center',color=teal)
put(.055,.129,'The horizontal axis shows how fast the relative phase advances during the wait.',10,muted)
put(.055,.055,'The newcomer’s grant chance stays at 67.49% in all four cases under fair selection.',10,ink,True)
save('motion')
