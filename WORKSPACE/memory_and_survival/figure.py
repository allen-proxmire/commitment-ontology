"""Directly plot the best full-pair decision for each amount of coordination."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from maintenance import policies,frontier

ink='#162d40'
blue='#165b92'
teal='#00765f'
muted='#486072'
plt.rcParams.update({'svg.hashsalt':'alternation','svg.fonttype':'none',
                     'text.color':ink,'axes.labelcolor':ink,'xtick.color':muted,
                     'ytick.color':muted,'font.size':11,'figure.facecolor':'white'})
fig=plt.figure(figsize=(10,6.3))
fig.text(.055,.925,'Which rounds need a shared decision?',weight='bold',fontsize=20)
fig.text(.055,.865,'All 65,536 schedules tested. Both examples below pay for eight rounds with perfect copying.',
         fontsize=11.5,color=muted)
c,p,_=policies(1)
for row,(label,bits) in enumerate([('Every other round','10'*8),('First eight rounds','1'*8+'0'*8)]):
    y=.78-.07*row
    fig.text(.055,y,label,va='center',weight='bold')
    for j,b in enumerate(bits):
        col=teal if b=='1' else '#e1e8ee'
        fig.add_artist(plt.Rectangle((.282+.031*j,y-.018),.024,.036,color=col))
    fig.text(.808,y,f'{p[int(bits[::-1],2)]:.2%} correct',weight='bold',va='center')
fig.text(.28,.638,'Green = shared choice      Gray = independent choices',fontsize=10,color=muted)
ax=fig.add_axes([.115,.18,.82,.39])
for s in ax.spines.values():
    s.set_visible(False)
ax.tick_params(length=0,pad=6)
ax.grid(axis='y',color='#dfe6ed',lw=.8)
ax.set_axisbelow(True)
for r,color,marker,title in [(1,teal,'o','Perfect copying'),(.99,blue,'s','99% copy probability')]:
    c,p,_=policies(r)
    y=frontier(c,p)*100
    ax.plot(range(17),y,color=color,linewidth=2,marker=marker,ms=5,label=title)
ax.set(xlim=(-.3,16.3),ylim=(47,103),yticks=[50,60,70,75,80,90,100],xticks=range(17))
ax.set_ylabel('Best accuracy (%)',labelpad=8)
ax.set_xlabel('Number of coordinated rounds',labelpad=8)
ax.legend(frameon=False,loc='upper left')
fig.text(.055,.029,'The reader sees both marks after the last round. A blind guess scores 50%.',color=muted)
fig.savefig('rounds.svg',metadata={'Date':None})
fig.savefig('rounds.png',dpi=100)
