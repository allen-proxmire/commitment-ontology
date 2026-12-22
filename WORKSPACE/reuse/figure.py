"""Two local observations, generated from the exact stock and clock simulation."""
from reuse import run,encode
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
plt.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'reuse','font.family':'DejaVu Sans'})
fig=plt.figure(figsize=(10,5.35))
ink='#173247'; muted='#465E70'; teal='#007063'; rust='#A6431D'
def label(x,y,s,n=11,c=ink,b=False,ha='left'):
    fig.text(x,y,s,fontsize=n,color=c,fontweight='bold' if b else 'normal',va='center',ha=ha)
label(.04,.928,'Same renewal dates, different local readings',18,b=True)
label(.04,.85,'The receiver keeps the progress left over after each renewal. The arrows show how that reading changes.',10.5,muted)
for i,(order,c) in enumerate([('Short then long',teal),('Long then short',rust)]):
    _,_,arr,pay,_,checks=run(encode(str(i)))
    a,b,d=[s.xb for s in checks]
    assert pay==[34,68,102] and a==d==2
    cx=.26+.48*i
    label(cx,.752,order,13,c,True,'center')
    ax=fig.add_axes([cx-.144,.263,.288,.46])
    ax.set_aspect('equal');ax.set(xlim=(-1.34,1.34),ylim=(-1.34,1.34))
    ax.axis('off')
    ax.add_patch(plt.Circle((0,0),1,color='#DBE4EA',fill=False,lw=1.8))
    def xy(x,r=1):
        t=2*np.pi*(x-2)/7
        return np.array([r*np.sin(t),r*np.cos(t)])
    for j in range(7):
        x,y=xy(j)
        ax.scatter(x,y,s=642,color=ink if j==a else c if j==b else '#ECF2F4',zorder=2)
        ax.text(x,y,str(j),ha='center',va='center',fontsize=11,weight='bold',
                color='white' if j in (a,b) else muted)
    for k,(p,q) in enumerate([(a,b),(b,d)]):
        ax.add_patch(FancyArrowPatch(xy(p),xy(q),arrowstyle='-|>',mutation_scale=14,
            connectionstyle='arc3,rad='+str(-.21 if i else .21),shrinkA=16,shrinkB=16,
            lw=2,color=ink if k else c,zorder=3))
    label(cx,.223,'Remaining progress      '+str(a)+'   →   '+str(b)+'   →   '+str(d),11,c,True,'center')
    label(cx,.16,'Arrivals on beats '+str(arr[1])+' and '+str(arr[2]),10.5,muted,False,'center')
label(.5,.066,'In both cases the receiver renews on beats 34, 68 and 102. At the end it reads 2 again.',11,ink,True,'center')
fig.savefig('readings.svg',metadata={'Date':None})
