"""Render working commitments and the echo experiment."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from loans import trial
from echo import classes

ink='#162d40'
blue='#165b92'
teal='#00765f'
muted='#455e73'
rust='#aa4622'
plt.rcParams.update({'svg.hashsalt':'loans','svg.fonttype':'none','text.color':ink,
                     'axes.labelcolor':ink,'xtick.color':muted,'ytick.color':muted,
                     'font.size':11,'figure.facecolor':'white'})
fig=plt.figure(figsize=(10,6.7))
fig.text(.055,.93,'Two units available. Each returns after three rounds.',weight='bold',fontsize=18)
fig.text(.055,.877,'Each colored square starts one loan. A shared decision needs one unit. The final read needs one too.',
         fontsize=11,color=muted)
for i in range(17):
    fig.text(.294+.032*i,.813,str(i+1) if i<16 else 'Read',ha='center',fontsize=9,color=muted)
for j,(label,policy,color) in enumerate([('Use whenever free','all',rust),('Save for odd rounds','odd',teal)]):
    y=.752-.066*j
    fig.text(.055,y,label,weight='bold',va='center')
    free=[1,1]
    qty,read,score=trial(200,(3,),policy)
    paid=0
    for i in range(1,18):
        x=.294+.032*(i-1)
        v=''
        if min(free)<=i and (policy=='all' or i%2):
            slot=free.index(min(free))
            v='AB'[slot]
            free[slot]=i+3
            paid+=1
        fig.add_artist(FancyBboxPatch((x-.0138,y-.02),.0276,.04,boxstyle='round,pad=0,rounding_size=.003',
                       fc=color if v else '#e1e8ee',ec='none'))
        fig.text(x,y,v,weight='bold',color='white',ha='center',va='center',fontsize=10)
    assert paid==qty+read
    fig.text(.87,y,f'{score:.2%}',weight='bold',color=color,va='center',fontsize=13)
fig.text(.055,.613,'A and B identify the borrowed units. Gray rounds use independent choices. Percentages show memory accuracy.',fontsize=10,color=muted)
fig.text(.055,.505,'How often did both branches get a reply in time?',fontsize=17,weight='bold')
fig.text(.055,.455,'In the hub experiment one unit returns every two rounds. The returning trips can take extra time.',fontsize=11,color=muted)
ax=fig.add_axes([.097,.113,.67,.29])
for s in ax.spines.values():
    s.set_visible(False)
ax.tick_params(length=0,pad=6)
ax.grid(axis='y',color='#dfe6ed',lw=.8)
ax.set_axisbelow(True)
xs=range(161)
data=[classes(j) for j in xs]
for a,color,label in [(1,blue,'Intact latch'),(.75,teal,'Alternating ring'),(.5,muted,'Blind choice')]:
    y=[100*(a*float(s)+(1-a)*float(r)) for s,_,r in data]
    ax.plot(xs,y,lw=2.7,color=color)
    ax.text(164,y[-1],label,va='center',color=color,weight='bold')
ax.set(xlim=(0,160),ylim=(25,103),yticks=[30,50,75,100],xticks=range(0,161,20))
ax.set_yticklabels(['30%','50%','75%','100%'])
ax.set_xlabel('Maximum extra travel time per return (ticks)',labelpad=6)
fig.savefig('returns.svg',metadata={'Date':None})
fig.savefig('returns.png',dpi=100)
