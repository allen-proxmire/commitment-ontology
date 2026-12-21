"""Illustrate the actual graph calculation and one write and read."""
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from network import results
from graph_bit import graph,swaps
mpl.rcParams.update({'svg.hashsalt':'network-feed','svg.fonttype':'none','font.family':'DejaVu Sans',
 'font.size':11,'text.color':'#132d43','axes.labelcolor':'#334f63',
 'xtick.color':'#334f63','ytick.color':'#334f63'})
ink='#132d43';teal='#007262';rust='#b24b19';blue='#395eae';plum='#8c4586'
def save(fig,name):
    fig.savefig(name+'.svg',metadata={'Date':None})
    fig.savefig(name+'.png',dpi=90)
    plt.close(fig)
rows=results()
fig=plt.figure(figsize=(11.6,6.2))
fig.text(.06,.903,'Wider channels move the energy minimum farther out',size=19,weight='bold')
fig.text(.06,.836,'The dots mark the lowest upper-state energy in each channel. The open cubic network keeps falling.',size=11)
ax=fig.add_axes([.101,.205,.675,.54])
ax.set(xscale='log',yscale='log',xlim=(4,512),ylim=(.02,.58))
for name,label,color,y in [('tube4','Width 4',rust,.70),('tube8','Width 8',plum,.59),
                            ('tube16','Width 16',blue,.48),('tube32','Width 32',teal,.37),
                            ('cubic','Open cubic',ink,.26)]:
    n=rows[name][:,0];e=rows[name][:,4];i=e.argmin()
    ax.plot(n,e,color=color,lw=2.8,ls='--' if name=='cubic' else '-')
    if name!='cubic':
        ax.scatter(n[i],e[i],color=color,edgecolor='white',s=70,zorder=4)
        ax.annotate(str(int(n[i])),xy=(n[i],e[i]),xytext=(0,10),textcoords='offset points',
                    ha='center',weight='bold',color=color)
    fig.text(.806,y,label,color=color,weight='bold',size=12)
    fig.text(.806,y-.043,'No minimum' if name=='cubic' else 'Minimum at '+str(int(n[i])),size=10)
for spine in ax.spines.values():spine.set_visible(False)
ax.minorticks_off()
ax.tick_params(length=0,pad=8)
ax.set_xticks([4,8,16,32,64,128,256,512],['4','8','16','32','64','128','256','512'])
ax.set_yticks([.025,.05,.1,.2,.4],['0.025','0.05','0.1','0.2','0.4'])
ax.set_axisbelow(True);ax.grid(color='#dbe3ea')
ax.set_xlabel('Separation in hops',labelpad=8)
ax.set_ylabel('Energy above vacuum',labelpad=9)
fig.text(.06,.047,'Both axes use logarithmic scales. Width counts places along each side of the square cross section. Field coefficient = 2π/137.',size=10)
save(fig,'width')
G=frozenset((x,y) for x in (0,4,5) for y in (1,2,3))
# Normalize edges for switches.
G=frozenset(tuple(sorted(e)) for e in G)
H,before,after=next(swaps(G))
fig=plt.figure(figsize=(11,5.7))
fig.text(.055,.9,'Can a signal get back in three hops?',size=20,weight='bold')
fig.text(.055,.829,'Start at the ringed place. Send the flag along every available relationship at each hop.',size=12)
v=np.empty((6,2))
# Use the same six positions on the cycle 0,3,4,1,5,2. Two colored edges change.
for t,i in enumerate([0,3,4,1,5,2]):
    v[i]=[np.cos(np.pi/2+t*np.pi/3),np.sin(np.pi/2+t*np.pi/3)]
for j,(g,s,title,c) in enumerate([(G,before,'Keep the connections',blue),(H,after,'Switch two connections',teal)]):
    ax=fig.add_axes([.07+.47*j,.246,.37,.462]);ax.set_aspect('equal');ax.axis('off')
    ax.set(xlim=(-1.22,1.22),ylim=(-1.28,1.28))
    for a,b in sorted(g):
        changed=(a,b) in s
        ax.plot(*v[[a,b]].T,color=rust if changed else '#98acbe',lw=3 if changed else 2,zorder=1+changed)
    marks={0};adj=graph(g)
    for _ in range(3):marks={k for i in marks for k in adj[i]}
    ax.scatter(*v.T,s=145,edgecolor=c,color=[c if i in marks else 'white' for i in range(6)],lw=2,zorder=4)
    ax.scatter(*v[0],s=400,facecolor='none',edgecolor=ink,lw=1.7,zorder=5)
    fig.text(.255+.47*j,.728,title,ha='center',weight='bold',size=13)
    fig.text(.255+.47*j,.175,'Flag returned' if 0 in marks else 'No return',color=c,weight='bold',ha='center',size=14)
fig.text(.055,.053,'Filled dots received the third signal. Orange marks the two links involved in the switch. Lines that cross do not meet.',size=10.5)
save(fig,'readout')
