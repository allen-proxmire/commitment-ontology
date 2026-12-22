"""Display where the complete state comparisons disagree."""
from relay import run,diff
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'moving','font.family':'DejaVu Sans'})
fig=plt.figure(figsize=(10,5.7))
ink='#15374A'
muted='#446176'
teal='#007367'
rust='#A44518'
def put(x,y,s,size=11,c=ink,b=False):
    fig.text(x,y,s,fontsize=size,color=c,fontweight='bold' if b else 'normal',va='center')
put(.045,.933,'Where does the timing difference survive?',17,b=True)
put(.045,.859,'Each row compares the same particle or link in two runs whose first renewals differed by one beat.',11,muted)
ax=fig.add_axes([.145,.21,.807,.579])
ax.set_xlim(0,251)
ax.set_ylim(-.6,14.7)
ax.set_yticks(range(15),['Particle '+str(8-j//2) if j%2==0 else 'Link '+str(7-j//2) for j in range(15)])
ax.set_xticks([1,31,63,95,127,159,191,223,246])
ax.tick_params(axis='both',length=0,labelsize=9.5,pad=7,colors=muted)
ax.spines[:].set_visible(False)
for t in range(31,224,32):ax.axvline(t,color='#D6DFE4',lw=.8,zorder=0)
a,b=[list(run(8,v)) for v in (True,False)]
for j in range(15):
    kind='progress' if not j%2 else 'tracks'
    times=[k for k,(p,q) in enumerate(zip(a,b),1) if getattr(p,kind)[j//2]!=getattr(q,kind)[j//2]]
    assert len(times)==max(times)-min(times)+1
    ax.barh(14-j,len(times),left=min(times)-.5,height=.69,color=teal if j%2==0 else rust)
for k in range(31,224,32):
    assert len(diff(a[k-1],b[k-1]))==1
    ax.scatter(k,13-2*((k-31)//32),s=35,c=ink,edgecolor='white',lw=.85,zorder=3)
ax.axvline(246,color=ink,ls=':',lw=1)
put(.047,.16,'Beat',10,muted,True)
put(.047,.096,'Particle progress differs',10,teal,True)
put(.345,.096,'Link position differs',10,rust,True)
put(.617,.096,'Dots mark a link-only difference',10,ink,True)
put(.047,.036,'Dots use the entire model state, including stock and cargo. All differences are gone by beat 246.',10,muted)
fig.savefig('handoff.svg',metadata={'Date':None})
