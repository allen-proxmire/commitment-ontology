"""Compare two conditional mechanical readings near their minimum length."""
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from feedback import integrate,b
from pull import periodic,trace
mpl.rcParams.update({'svg.hashsalt':'minimum-length','svg.fonttype':'none',
 'font.family':'DejaVu Sans','font.size':10,'text.color':'#162e44',
 'axes.labelcolor':'#30465b','xtick.color':'#30465b','ytick.color':'#30465b'})
fig=plt.figure(figsize=(12.5,6.35))
fig.text(.066,.916,'What happens when the two ends reach balance?',size=20,weight='bold')
fig.text(.066,.853,'The same proposed stretch energy gives different motion depending on what is allowed to move.',size=12)
a=fig.add_axes([.085,.278,.37,.42]); c=fig.add_axes([.575,.278,.37,.42])
teal,orange,blue='#006e68','#ad4821','#4767a1'
for ax in (a,c):
    ax.spines[:].set_visible(False)
    ax.grid(axis='y',color='#dce4ed')
    ax.set_axisbelow(True)
    ax.tick_params(length=0,pad=6)
a.set(xlim=(0,14),ylim=(-1.12,1.12),yticks=[-1,-.5,0,.5,1],ylabel='Imbalance relative to its starting value',xlabel='Elapsed time (model units)')
a.set_title('Reversible pattern',pad=16,loc='left',weight='bold',fontsize=14)
a.axhline(0,lw=1,color='#738899')
t=np.linspace(0,14,800)
for lam,color in [(2.5,orange),(1,teal)]:
    sol,_=integrate(lam,14)
    a.plot(t,sol.sol(t)[0],color=color,lw=2.4)
sol,_=integrate(1,14)
c.set(xlim=(-.5,.5),ylim=(-.004,.067),yticks=[0,.02,.04,.06],xticks=[-.5,-.25,0,.25,.5],ylabel='Length above the minimum',xlabel='Fraction of a length cycle from balance')
c.set_title('Two ways to reach the minimum',pad=16,loc='left',weight='bold',fontsize=14)
s=np.linspace(-.5,.5,400)
x=sol.sol((.5+s)*sol.t_events[1][1])[0]
c.plot(s,1/(1-(b*x)**2)-1,color=teal,lw=2.5)
_,_,args=periodic()
row,hist=trace(args,1,tol=5.e-13,history=True)
t,L=np.array(hist).T
for sign in [-1,1]:
    sel=t<=.5+1.e-10
    c.plot(sign*t[sel],L[sel]-1,color=blue,lw=2.4)
c.plot([0],[0],'o',ms=5,color='#162e44')
for x0,y,c0,lab in [(.085,.165,teal,'Unit coupling crosses balance.'),(.085,.109,orange,'Stronger coupling (2.5) stays on one side.'),
                    (.575,.165,teal,'Stock-based length turns smoothly.'),(.575,.109,blue,'Reflected pulses give a sharp turn.')]:
    fig.text(x0,y,lab,color=c0,weight='bold',size=10.5)
fig.text(.085,.033,'Trial models only. The right panel aligns the minima and rescales time separately for the two curves.',size=10)
fig.savefig('turn.svg',metadata={'Date':None})
fig.savefig('preview.png',dpi=90)
