"""Two consequences of discarding microscopic information."""
import numpy as np
from scipy.linalg import expm
import matplotlib as mpl
import matplotlib.pyplot as plt
from local import law,models
from clock import read
mpl.rcParams.update({'svg.hashsalt':'remaining-motion','svg.fonttype':'none',
 'font.family':'DejaVu Sans','font.size':11,'text.color':'#162e44',
 'axes.labelcolor':'#30465b','xtick.color':'#30465b','ytick.color':'#30465b'})
fig=plt.figure(figsize=(12.3,6.35))
fig.text(.06,.917,'What an average can hide',size=22,weight='bold')
fig.text(.06,.852,'Two places, one relationship. All values are calculated for trial rules. No experimental data.',size=12)
a=fig.add_axes([.085,.275,.36,.425])
b=fig.add_axes([.585,.275,.36,.425])
for ax in (a,b):
    ax.spines[:].set_visible(False)
    ax.grid(axis='y',color='#dce4ed')
    ax.set_axisbelow(True)
    ax.tick_params(length=0,pad=6)
    ax.set_xlim(0,4)
a.set_title('Same starting average, different futures',pad=16,loc='left',weight='bold',fontsize=12)
b.set_title('Can a clock remember an early difference?',pad=16,loc='left',weight='bold',fontsize=12)
colors=['#006e68','#ad4821','#4767a1']
ts=np.linspace(0,4,180)
for i,m in enumerate(models):
    k,p,Q=law(6,m)
    v=np.array([1,0,-3,2,0])/3
    a.plot(ts,[v@expm(Q*t)@k for t in ts],lw=2.8,color=colors[i])
a.set(ylim=(-.0007,.021),yticks=[0,.005,.01,.015,.02],xlabel='Elapsed time',ylabel='Extra units at A, on average')
a.axhline(0,color='#728095',lw=1.3,ls='--')
k,p,Q=law(4,'sender')
v=np.array([-.25,.5,-.25])
b.plot(ts,[100*v@read(4,'sender',1.9,t) for t in ts],lw=2.8,color='#006e68')
b.plot(ts,[100*v@expm(Q*t)@read(4,'sender',1.9,1.) for t in ts],lw=2.8,color='#7e4b87')
b.set(ylim=(-1,53),yticks=[0,10,20,30,40,50],xlabel='Delay inserted in the trial',ylabel='Tick probability gap (percentage points)')
b.text(1.12,15,'Wait between beats',color='#006e68',weight='bold')
b.text(1.12,2.6,'Wait before the first beat',color='#7e4b87',weight='bold')
for i,s in enumerate(['Sender only','Equal splits','Mobile units']):
    fig.text([.079,.207,.335][i],.13,s,weight='bold',color=colors[i])
fig.text(.075,.073,'Six units. The dashed line starts and stays at 3–3 on average.',size=10)
fig.text(.57,.13,'Four units. A clock that can read this difference would',size=10)
fig.text(.57,.073,'fail the preparation test under the stated assumptions.',size=10)
fig.savefig('summaries.svg',metadata={'Date':None})
fig.savefig('preview.png',dpi=87)
