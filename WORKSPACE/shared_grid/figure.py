"""Illustrate which test distinguishes the proposed response rules."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
from trace import expectation,packet

ink='#173046'
blue='#205f9a'
red='#ad4321'
green='#00786b'
plt.rcParams.update({'svg.hashsalt':'shared-grid','svg.fonttype':'none','text.color':ink,
                     'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink,'font.size':11,
                     'figure.facecolor':'white'})
fig=plt.figure(figsize=(11,5.7))
fig.text(.065,.91,'Can the next system tell how the first was prepared?',weight='bold',fontsize=20)
fig.text(.065,.83,'One unresolved particle makes 64 deposits. The trial probe checks for a packet by time 6.',fontsize=13)
ax=fig.add_axes([.085,.215,.43,.53])
for edge in ax.spines.values():
    edge.set_visible(False)
ax.grid(color='#dce4ea')
ax.set_axisbelow(True)
ax.tick_params(length=0,pad=5)
ax.set(xlim=(0,1),ylim=(-.03,1.03),xticks=np.arange(5)/4,yticks=np.arange(5)/4,
       xlabel='Initial probability on the left',ylabel='Chance of a packet')
ax.xaxis.set_major_formatter(PercentFormatter(1,0))
ax.yaxis.set_major_formatter(PercentFormatter(1,0))
p=np.linspace(0,1,401)
y=[int(packet(i,64,6) is not None) for i in range(65)]
ax.plot(p,p,color=blue,lw=2.5)
ax.plot(p,[expectation(x,y) for x in p],color=red,lw=3)
ax.scatter([.5,.5],[.5,expectation(.5,y)],s=70,zorder=3,c=[blue,red])
for ypos,col,val,t1,t2 in [(.67,blue,'50.0%','Left or right, chosen at random','All deposits land on that side.'),
                            (.38,red,'3.0%','Equal superpositions, opposite signs','Each deposit has a fresh 50/50 draw.')]:
    fig.text(.565,ypos,val,fontsize=21,weight='bold',color=col)
    fig.text(.565,ypos-.068,t1,fontsize=12,weight='bold',color=col)
    fig.text(.565,ypos-.125,t2,fontsize=11)
fig.text(.065,.045,'Both mixtures give the same quantum state. The mismatch comes from the proposed stock readout.',fontsize=11)
fig.savefig('probe.svg',metadata={'Date':None})
fig.savefig('probe.png',dpi=100)
