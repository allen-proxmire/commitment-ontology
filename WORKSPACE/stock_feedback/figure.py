"""Two checks: sign of flow after a pulse and location of record deposits."""
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
import numpy as np
from compare import run

mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'stock-feedback',
 'font.family':'DejaVu Sans','font.size':10.5,'text.color':'#173345',
 'axes.labelcolor':'#254455','xtick.color':'#254455','ytick.color':'#254455'})
fig,axes=plt.subplots(1,2,figsize=(12.6,5.7))
fig.subplots_adjust(left=.085,right=.967,top=.695,bottom=.255,wspace=.35)
navy,teal,rust='#355b88','#007367','#b74419'
fig.text(.044,.91,'A delayed response changes the direction of flow',fontsize=19,weight='bold')
fig.text(.044,.833,'Illustrative calculations. The first panel uses a single link. The second follows the same pulse through six receivers.',fontsize=10.5)
for ax in axes:
    ax.spines[['top','right','left']].set_visible(False)
    ax.grid(axis='y',color='#d9e3eb')
    ax.set_axisbelow(True)
    ax.tick_params(length=0,pad=5)
ax=axes[0]
x=np.linspace(0,9,901)
def U(t):
    return .1*(1-np.exp(-min(t,1)))*np.exp(-max(t-1,0))
z=[1.]
p=[]
for start,end,d in ((0,1,.1),(1,9,0)):
    sol=solve_ivp(lambda t,y:U(t)-np.log(y)-d,(start,end),z,
                  dense_output=True,rtol=1e-10,atol=1e-12)
    z=sol.y[:,-1]
    p.extend(sol.sol(x[(x>=start)&(x<end)])[0])
p=np.r_[p,z]
u=np.array([U(t) for t in x])
j=u-np.log(p)
ax.set_title('A    Flow after a brief draw',loc='left',weight='bold',pad=13,fontsize=12)
ax.axvspan(0,1,color='#dbe7ee')
ax.axhline(0,color='#647886',lw=.9)
ax.plot(x,100*u,c=navy,ls='--',lw=2,label='Field strength U')
ax.plot(x,100*j,c=teal,lw=2.5,label='Net inflow / conductance')
ax.fill_between(x,100*j,0,where=j<0,color=rust,alpha=.65)
ax.annotate('Flow reverses',xy=(3.65,-.48),xytext=(4.65,2.2),
            color=rust,arrowprops={'arrowstyle':'->','color':rust})
ax.legend(frameon=False,loc='upper right',fontsize=10)
ax.set_xlim(0,9)
ax.set_ylim(-1.5,11)
ax.set_xlabel('Time in units of the pulse length',labelpad=8)
ax.set_ylabel('Dimensionless value × 100')
a,b=[run(i,'plain',1600).R[:6] for i in 'AB']
ax=axes[1]
ax.set_title('B    Where the record accumulates',loc='left',weight='bold',pad=13,fontsize=12)
for i,(row,col) in enumerate([(a,navy),(b,teal)]):
    ax.bar(np.arange(1,7)+(i-.5)*.39,row*1000,width=.37,color=col,label='Schedule '+'AB'[i])
ax.legend(frameon=False,ncol=2,fontsize=9.5,loc='upper right')
ax.set_xlabel('Receiver in order of first visit',labelpad=8)
ax.set_ylabel('Retained amount × 1,000')
ax.set_ylim(0,47)
fig.text(.055,.064,'The field stays positive after the draw ends at time 1.',fontsize=10.5,weight='bold')
fig.text(.54,.064,'Both totals agree when optical feedback is off.',fontsize=10.5,weight='bold')
fig.savefig('flow.svg',metadata={'Date':None})
