"""Peak comparison and two ways to imitate a threshold."""
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
import numpy as np
from schedules import paired,profile
mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'reversal-record',
 'font.family':'DejaVu Sans','font.size':10.5,'text.color':'#173345',
 'axes.labelcolor':'#254455','xtick.color':'#254455','ytick.color':'#254455'})
fig=plt.figure(figsize=(12.5,6.25))
fig.text(.048,.919,'Same exposure, different peak participation',fontsize=20,weight='bold')
fig.text(.048,.851,'Each schedule changes six recipients for 36 microseconds each. Only A reaches three at once.',fontsize=11)
colors=['#006f64','#355b88','#b34a22']
for i,(name,a) in enumerate(paired().items()):
    ax=fig.add_axes([.08,.514-i*.298,.382,.206])
    t,n=profile(a)
    ax.fill_between(t,n,step='post',color=colors[i],alpha=.14)
    ax.step(t,n,where='post',lw=2.3,color=colors[i])
    ax.set_ylim(0,3.45)
    ax.set_xlim(0,172)
    ax.set_xticks([0,40,80,120,160])
    ax.set_yticks(range(4))
    ax.set_ylabel('Changed')
    ax.set_title('Schedule '+name,loc='left',fontweight='bold',fontsize=11)
    ax.tick_params(length=0,pad=5)
    ax.spines[['top','right','left']].set_visible(False)
    if i==0:
        ax.set_xticklabels([])
        ax.plot([32,36],[3,3],lw=3,color=colors[2])
        ax.annotate('4 µs together',xy=(36,3),xytext=(56,2.8),arrowprops=dict(arrowstyle='->',color=colors[2]),color=colors[2])
    else:
        ax.set_xlabel('Time (µs)')
ax=fig.add_axes([.575,.216,.39,.504])
ax.set_title('How a false positive can arise',loc='left',fontsize=12,weight='bold',pad=12)
x=np.linspace(0,8,200)
ax.plot(x,np.cos(np.pi*x/8),lw=2.6,c=colors[0],label='Reversible phase interaction')
ax.plot(x,np.exp(-.2*x),lw=2.6,c=colors[1],label='Ordinary dephasing')
ax.plot([0,8],[0,0],lw=2,ls='--',c=colors[2],label='Full path selection after crossing')
ax.scatter([4],[0],color=colors[2],s=46,zorder=5)
ax.set_ylim(-1.1,1.12)
ax.set_xlim(0,8)
ax.set_yticks([-1,-.5,0,.5,1])
ax.set_xlabel('Time with three changed at once (µs)',labelpad=7)
ax.set_ylabel('Signed contrast ratio A / B')
ax.spines[['top','right','left']].set_visible(False)
ax.tick_params(length=0,pad=5)
ax.grid(axis='y',color='#dce6ed')
ax.legend(frameon=False,loc='lower left',fontsize=9.5)
fig.text(.048,.042,'Model comparison. At 4 µs two mechanisms agree. A negative ratio means the bright and dark outputs switch places.',fontsize=10.4)
fig.savefig('comparison.svg',metadata={'Date':None})
