"""Scores for identifying the first neighbour late in the experiment."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'circulation','font.family':'DejaVu Sans'})
ink='#15364C';gray='#40596D';teal='#006B60';rust='#A34119'
raw=[s.split() for s in Path(__file__).with_name('reference.txt').read_text().splitlines()]
def get(k,name):return 100*float(raw[k][raw[k].index(name)+1])
fig=plt.figure(figsize=(10.6,5.6))
def word(x,y,s,n=11,c=ink,b=False,ha='left'):
    fig.text(x,y,s,fontsize=n,color=c,fontweight='bold' if b else 'normal',va='center',ha=ha)
word(.04,.925,'What reveals the first neighbour hundreds of exchanges later?',16,b=True)
word(.04,.85,'One observation at a randomly chosen exchange from 429 through 512. The observer knows the route lengths.',10.6,gray)
ax=fig.add_axes([.38,.227,.535,.53])
ax.spines[:].set_visible(False)
ax.set_ylim(-.5,4.5);ax.set_xlim(0,108)
ax.set_yticks([]);ax.set_xticks([0,25,50,75,100],['0%','25%','50%','75%','100%'])
ax.tick_params(length=0,pad=5,labelsize=10,colors=gray)
for x in [0,25,50,75,100]:ax.axvline(x,color='#CFDCE3',zorder=0,lw=.8)
ax.axvline(50,color=ink,ls='--',lw=1,zorder=3)
for i,(s,v,c) in enumerate([('Both, with identical routes',get(3,'joint'),rust),
                             ('Both, initial supply unknown',get(2,'joint'),rust),
                             ('Both, initial supply known',get(0,'joint'),teal),
                             ('Return on arrival alone',get(0,'direct'),gray),
                             ('Shared supply alone',get(0,'pool'),gray)]):
    ax.barh(i,v,height=.48,color=c)
    word(.04,.227+.106*(i+.5),s,11,c,i==2)
    ax.text(v+1.5,i,f'{v:.1f}%',color=c,weight='bold',fontsize=10,va='center')
word(.04,.112,'The dashed line marks chance. The 96% result assumes a starting supply of 1.75 units and steady travel times.',10,ink,True)
word(.04,.06,'With unknown initial supply, the observer gives equal weight to starts of 1.25 and 1.75 units.',10,gray)
fig.savefig('two_readings.svg',metadata={'Date':None})
