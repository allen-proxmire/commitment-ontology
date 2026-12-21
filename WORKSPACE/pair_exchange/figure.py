"""Plot the upper energy branch and a pair evolving with its length."""
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from geometry import change
from pair import moving
mpl.rcParams.update({'svg.hashsalt':'two-patterns','svg.fonttype':'none',
 'font.family':'DejaVu Sans','font.size':10,'text.color':'#162e44',
 'axes.labelcolor':'#30465b','xtick.color':'#30465b','ytick.color':'#30465b'})
teal,orange,blue='#006e68','#ad4821','#4767a1'
def save(fig,name):
    fig.savefig(name+'.svg',metadata={'Date':None})
    fig.savefig(name+'.png',dpi=90)
    plt.close(fig)
fig=plt.figure(figsize=(12.5,6.35))
fig.text(.066,.915,'Does the electric interaction hold the pair together?',size=20,weight='bold')
fig.text(.066,.851,'Both panels use a trial field coefficient of 2. All lengths, energies and times are in model units.',size=12)
a=fig.add_axes([.077,.282,.38,.425]); c=fig.add_axes([.575,.282,.37,.425])
for ax in (a,c):
    ax.spines[:].set_visible(False)
    ax.grid(axis='y',color='#dce4ed')
    ax.set_axisbelow(True)
    ax.tick_params(length=0,pad=6)
a.set(xlim=(.4,3),ylim=(0,9),ylabel='Energy above the reference',xlabel='Link length')
a.set_title('Effect of field spreading',pad=16,loc='left',weight='bold',fontsize=14)
L=np.linspace(.4,3,180)
for s,color in [(0,teal),(1,blue),(2,orange)]:
    E=[change(x,s,2.)[0][-1] for x in L]
    a.plot(L,E,color=color,lw=2.5)
    if not s:
        j=np.argmin(E);a.scatter([L[j]],[E[j]],s=55,c=color,zorder=4)
a.text(2.03,5.95,'Fixed area',color=teal,weight='bold')
a.text(2.,3.48,'Area grows as length',color=blue,weight='bold')
a.text(1.72,.32,'Area grows as length²',color=orange,weight='bold')
c.set(xlim=(0,80),ylim=(.885,1.025),ylabel='Link length',xlabel='Elapsed time')
c.set_title('Moving ends with fixed area',pad=16,loc='left',weight='bold',fontsize=14)
z=moving(phase=np.pi,timespan=80)
c.plot(z[:,0],z[:,1],color=teal,lw=2.2)
c.axhline(.93984693,ls=':',color='#52687c')
c.text(1,1.011,'Initial phase difference of half a cycle',color=teal,weight='bold')
for x,y,lab in [(.078,.153,'Only the fixed-area curve here has a minimum.'),
                (.078,.093,'These curves follow the upper energy state.'),
                (.575,.153,'The freely evolving pair contracts and expands.'),
                (.575,.093,'The dotted line marks the upper-branch minimum.')]:
    fig.text(x,y,lab,size=10.5,weight='bold' if y>.1 else 'normal')
save(fig,'pair_motion')

fig=plt.figure(figsize=(10,4.6))
fig.text(.055,.873,'Same amounts, different relationships',size=19,weight='bold')
fig.text(.055,.782,'Every place has three neighbors. Only dots are places. Crossings are separate paths.',size=11)
theta=np.pi/2+np.arange(6)*np.pi/3
v=np.array([np.cos(theta),np.sin(theta)]).T
for left,extra,title,colour in [(.09,[(0,3),(1,4),(2,5)],'No triangles',blue),
                                (.56,[(0,2),(3,5),(1,4)],'Two triangles',teal)]:
    ax=fig.add_axes([left,.141,.35,.59]);ax.set_aspect('equal')
    ax.set(xlim=(-1.22,1.22),ylim=(-1.25,1.25));ax.axis('off')
    for i,j in [(i,(i+1)%6) for i in range(6)]+extra:
        ax.plot(*v[[i,j]].T,lw=2.6,color=colour)
    if colour==teal:
        for start in (0,3):
            ax.fill(*v[start:start+3].T,alpha=.14,color=teal)
    ax.scatter(*v.T,s=180,edgecolor='white',lw=1.4,color=colour,zorder=3)
    fig.text(left+.175,.07,title,size=13,weight='bold',color=colour,ha='center')
save(fig,'arrangement')
