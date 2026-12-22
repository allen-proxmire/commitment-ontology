"""Success from the last progress reading with neutral scoring of stops."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
plt.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'return_memory','font.family':'DejaVu Sans'})
ink='#15354B';gray='#405D70';teal='#006F65';rust='#A03C15'
data={}
for line in Path(__file__).with_name('race.txt').read_text().splitlines():
    p=line.split()
    if p[0]=='gate':g=int(p[1])
    if p[1]=='neutral_stops':data[g,p[0]]=float(p[3])
fig=plt.figure(figsize=(10.5,5.4))
def word(x,y,s,n=11,c=ink,b=False,ha='left'):
    fig.text(x,y,s,fontsize=n,color=c,fontweight='bold' if b else 'normal',va='center',ha=ha)
word(.044,.93,'Can the final reading identify who acted first?',18,b=True)
word(.044,.853,'Two neighbours compete. B returns half a unit. The timing of that return changes what B can tell.',11,gray)
ax=fig.add_axes([.32,.235,.55,.50])
ax.spines[:].set_visible(False)
ax.set_ylim(-.5,3.5);ax.set_xlim(45,95)
ax.set_xticks([50,60,70,80,90],['50%','60%','70%','80%','90%'])
ax.set_yticks([])
ax.tick_params(length=0,labelsize=10,colors=gray)
for x in [50,60,70,80,90]:ax.axvline(x,color='#B6C9D0' if x==50 else '#DEEAED',lw=1,zorder=0)
for y,(label,v,c) in enumerate([('Cyclic timing rule',data[100,'all'],teal),('Wait for progress 4',data[4,'all'],teal),('Fixed one-beat delay',data[-1,'all'],teal),('Wait for progress 4',data[4,'calibrated'],rust)]):
    ax.barh(y,v*100-50,left=50,color=c,height=.48)
    ax.text(100*v+.65,y,f'{100*v:.1f}%',va='center',color=c,weight='bold',fontsize=11)
    word(.043,.235+.125*(y+.5)+.016,label,11,ink,True)
    word(.043,.235+.125*(y+.5)-.025,'Prepared starts' if y==3 else 'Independent starts',10,c)
ax.axhline(2.5,color='#B6C9D0',lw=.9)
word(.045,.116,'50% is chance. If the second delivery never arrives, the score counts a guess.',10.5,ink,True)
word(.045,.058,'Each bar uses the best interpretation of the final reading for its own timing rule and starting conditions.',10,gray)
fig.savefig('timing.svg',metadata={'Date':None})
