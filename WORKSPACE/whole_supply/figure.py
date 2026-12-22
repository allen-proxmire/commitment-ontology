"""Two cases with identical total record and final progress."""
from trace import advance
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'renewals','font.family':'DejaVu Sans'})
fig=plt.figure(figsize=(10,5.1))
ink='#15374A'
muted='#446176'
teal='#067667'
rust='#A4441B'
def put(x,y,s,size=11,c=ink,b=False):
    fig.text(x,y,s,fontsize=size,color=c,fontweight='bold' if b else 'normal',va='center')
put(.045,.922,'Two renewals either way. One arrives a beat earlier.',16,b=True)
put(.045,.83,'Both clocks start round 5 with the same supply. Their unfinished progress differs.',11,muted)
ax=fig.add_axes([.185,.285,.784,.405])
ax.set(xlim=(.5,15.5),ylim=(-.6,1.73),xticks=range(1,16),yticks=[0,1],yticklabels=['History B','History A'])
ax.tick_params(length=0,pad=8,labelsize=10,colors=muted)
ax.spines[:].set_visible(False)
for j in range(5):
    if j==4:ax.axvspan(12.5,15.5,color='#E1F3F1')
    if j:ax.axvline(3*j+.5,color='#B6CAD2',lw=1)
    ax.text(3*j+2,1.54,'Round '+str(j+1),ha='center',color=ink,size=10,weight='bold')
for y,(w,c) in enumerate([('10011',rust),('10101',teal)]):
    phase=0
    for i,s in enumerate(w):
        phase,beats=advance(phase,int(s))
        for b in (1,2,3):
            ax.scatter([3*i+b],[y],s=120 if b in beats else 35,
                       edgecolor=c if b in beats else '#B0C6D1',
                       facecolor=c if b in beats else 'white',linewidth=1.3)
    assert phase==1
put(.048,.208,'Beat',10,muted,True)
put(.187,.143,'Filled circles mark renewals. Empty circles mark beats without a renewal.',10,muted)
put(.048,.061,'At beat 15 both have renewed six times. Each finishes one-third of the way to its next tick.',10.4,ink,True)
fig.savefig('timing.svg',metadata={'Date':None})
