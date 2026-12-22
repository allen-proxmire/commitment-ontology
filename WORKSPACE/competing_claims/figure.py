"""Recreate the timing ambiguity and the repeated-proposal control."""
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from claims import effects,I,np,spectrum
from scipy.stats import binom

mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'CO-claims','font.family':'DejaVu Sans'})
ink='#183650'
teal='#00786D'
rust='#AC481F'
muted='#466177'
def label(fig,x,y,s,size=11,c=ink,b=False):
    fig.text(x,y,s,fontsize=size,color=c,weight='bold' if b else 'normal',va='center')
def style(ax):
    for h in ('right','top','left'):
        ax.spines[h].set_visible(False)
    ax.spines['bottom'].set_color('#BCD0D9')
    ax.tick_params(length=0,pad=7,labelsize=10,colors=muted)
    ax.set_axisbelow(True)
    ax.grid(axis='y',color='#DFE9EE')
def save(fig,name):
    fig.savefig(name+'.svg',metadata={'Date':None})
    fig.savefig('/tmp/'+name+'5.png',dpi=94)
    plt.close(fig)

def shuttle():
    fig=plt.figure(figsize=(10,5.3),facecolor='white')
    label(fig,.04,.93,'One traveller, two different worlds, exactly the same readings',16,ink,True)
    label(fig,.04,.85,'The traveller visits right, left, right, left. Black dots are the only observations it makes.',11,muted)
    u=np.linspace(0,2,401)
    y=2*np.exp(.25*np.cos(2*np.pi*u))
    for i in range(2):
        x=.075+.485*i
        a=fig.add_axes((x,.235,.385,.445))
        style(a)
        label(fig,x,.754,['A steady imbalance','Both ends rise and fall together'][i],12,ink,True)
        label(fig,x,.701,['Right stays high. Left stays low.','Right and left are equal at every instant.'][i],10,muted)
        if i==0:
            for z,c in [(y.min(),rust),(y.max(),teal)]:
                a.axhline(z,color=c,lw=2.6)
        else:
            a.plot(u,y,color=teal,lw=3)
        a.scatter(u[::100],y[::100],c=ink,edgecolors='white',linewidths=1.4,s=85,zorder=5)
        a.set(xlim=(-.09,2.09),ylim=(1.35,2.75),yticks=(1.558,2,2.568),
              yticklabels=['1.56','2.00','2.57'],xticks=u[::100],
              xticklabels=['R','L','R','L','R'])
        label(fig,x,.119,['True flow leads to one unit due','True net flow stays at zero'][i],11,[teal,rust][i],True)
    label(fig,.04,.044,'Each step between dots is half a trip around the circuit. Both examples use externally controlled supplies.',10,muted)
    save(fig,'shuttle')

def repeats():
    g,e,_=effects()
    p=spectrum(sum(E for (h,s),E in e.items() if 'P' in s))
    counts=[2,10,100,1000,10000,30000,100000]
    ys=[]
    for n in counts:
        k=np.arange(n+1)
        y=(binom.pmf(k,n,p[0])+binom.pmf(k,n,p[1]))/2
        v=binom.pmf(k,n,p.mean())
        ys.append(100*np.abs(y-v).sum()/2)
    fig=plt.figure(figsize=(10,4.9),facecolor='white')
    label(fig,.045,.92,'Can repeated requests tell identical quantum mixtures apart?',16,ink,True)
    label(fig,.045,.834,'Difference in the distributions of how often the newcomer wins, in percent',11,muted)
    a=fig.add_axes((.088,.24,.857,.505))
    style(a)
    a.set(xlim=(-.55,6.55),ylim=(-3,72),xticks=range(7),xticklabels=[f'{i:,}' for i in counts],
          yticks=[0,20,40,60],yticklabels=['0%','20%','40%','60%'])
    a.bar(range(7),ys,color=rust,width=.52)
    a.plot(range(7),np.zeros(7),c=teal,marker='o',lw=2.2,markersize=6)
    for i,z in enumerate(ys):
        a.text(i,z+3.5,f'{z:.3f}%' if z<1 else f'{z:.1f}%',ha='center',color=rust,fontsize=10,weight='bold')
    label(fig,.09,.122,'Fresh odds from the original wave each time',10,rust,True)
    label(fig,.546,.122,'Same competition state across requests',10,teal,True)
    label(fig,.05,.05,'Horizontal labels count tentative requests on one unchanged input. Separate copies are a different experiment.',10,muted)
    save(fig,'repeats')

if __name__=='__main__':
    shuttle()
    repeats()
