"""Illustrate the shared-clock test on a phase-controlled two-site ring."""
import sys
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from echo import evolve,earned,pi

mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'phase-memory',
                     'font.family':'DejaVu Sans','font.size':11})
ink='#192f42'
muted='#455e72'
colors=['#116995','#b64621']
fig=plt.figure(figsize=(10,6.1),facecolor='white')
def label(x,y,s,**kw):
    fig.text(x,y,s,color=kw.pop('color',ink),**kw)
label(.065,.922,'Same wave at beat six, different renewal times',size=20,weight='bold')
label(.065,.864,'Both runs start with the same wave. Only the timing of two phase changes differs.',color=muted,size=12)
ax=fig.add_axes([.105,.535,.56,.217])
ax.spines[:].set_visible(False)
ax.set(xlim=(.85,8.15),ylim=(-.08,1.06),xticks=range(1,9),yticks=[0,.5,1],yticklabels=['0%','50%','100%'])
ax.tick_params(length=0,pad=6,colors=muted)
ax.grid(axis='y',color='#d6e2e8')
ax.axvspan(5.87,8.15,color='#e6f1ef')
label(.065,.79,'Weight on the left place',weight='bold',size=13)
label(.705,.79,'Phase changes',weight='bold',size=13)
label(.105,.452,'Beat number',color=muted)
label(.065,.356,'Progress toward renewal four at beat eight',weight='bold',size=13)
bar=fig.add_axes([.105,.127,.56,.166])
bar.set(xlim=(.976,1.024),ylim=(-.45,1.55),xticks=[.98,.99,1.,1.01,1.02],yticks=[])
bar.spines[:].set_visible(False)
bar.tick_params(length=0,pad=5,colors=muted)
bar.axvline(1,color=ink,lw=1.5,ls='--')
bar.text(1,1.62,'1 unit',ha='center',color=ink,weight='bold')
for j,c in enumerate(colors):
    _,p=evolve(j+1,3,7*pi/24)
    q=earned(p)
    pct=q[7]-3
    due=next(i+1 for i,v in enumerate(q) if v>=4)
    ax.plot(range(1,9),p[:8],color=c,marker=('o','s')[j],lw=2.4,ms=(10,5)[j],ls=('-','--')[j])
    label(.705,.717-.113*j,'After beats %d and %d'%(j+1,j+4),weight='bold',color=c)
    label(.705,.676-.113*j,'Carry at six   %.4f'%(q[5]-3),color=muted)
    bar.hlines(1-j,.976,1.024,color='#e5edf1',lw=4)
    bar.hlines(1-j,1,pct,color=c,lw=4)
    bar.scatter(pct,1-j,color=c,s=76,marker=('o','s')[j],zorder=3)
    label(.705,.229-.083*j,'%.5f   ·   Renews on %d'%(pct,due),weight='bold',color=c)
label(.105,.033,'Both receive the same additional 0.88298 units on beats seven and eight combined.',color=muted)
fig.savefig('echo.svg',metadata={'Date':None})
if '--preview' in sys.argv:
    fig.savefig('preview.png',dpi=100)
