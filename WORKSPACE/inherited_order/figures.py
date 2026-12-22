"""Two diagrams generated entirely from the saved results."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from defects import reduced,patch

ink='#16354c'
red='#b44620'
teal='#007369'
gray='#526f85'
plt.rcParams.update({'svg.hashsalt':'inherited-order','svg.fonttype':'none','font.size':11,
                     'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink})


def panels(title,subtitle):
    fig,(a,b)=plt.subplots(1,2,figsize=(12,5.45))
    fig.subplots_adjust(left=.072,right=.96,bottom=.22,top=.71,wspace=.265)
    fig.text(.05,.89,title,weight='bold',size=19)
    fig.text(.05,.811,subtitle,size=11.5)
    for ax in (a,b):
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.grid(axis='y',color='#d6e3e9')
        ax.tick_params(length=0,pad=7)
        ax.set_axisbelow(True)
    return fig,a,b


def save(fig,name,foot):
    fig.text(.051,.04,foot,fontsize=10)
    fig.savefig(name+'.svg',metadata={'Date':None})
    if '--preview' in sys.argv:
        fig.savefig(name+'.png',dpi=100)


def heading(ax,title):
    ax.set_title(title,loc='left',weight='bold',pad=13,fontsize=12)


fig,a,b=panels('What survives when the order is carried forward?',
              'Each local turn begins with the arrangement produced by the previous turn. All 40,320 orders are tracked.')
rows=[s.split() for s in Path('history.txt').read_text().splitlines() if s.startswith('outside middle')]
x=[int(r[4]) for r in rows[:-1]]
for col,color,marker,label in [(5,red,'s','First and last'),(6,teal,'o','Middle two')]:
    a.plot(x,[float(r[col]) for r in rows[:-1]],marker=marker,color=color,ms=5,lw=2.5,label=label)
heading(a,'Old schedules converge to the same score')
a.set(xscale='log',xticks=[1,2,4,8,16],xticklabels=['1','2','4','8','16'],
      xlabel='Local turn',ylim=(.99,1.238),yticks=[1,1.05,1.10,1.15,1.20])
a.legend(frameon=False,loc='lower right',title='Independent rounds',title_fontsize=10,bbox_to_anchor=(1,.10))
a.annotate('1.218',(9,1.218),(7,1.163),color=gray,arrowprops={'arrowstyle':'-','color':gray})
heading(b,'Difference in mean score between two starting groups')
rows=[s.split() for s in Path('memory.txt').read_text().splitlines()]
for val,c,m in [('1',ink,'o'),('0.999',teal,'s'),('0.99',red,'^')]:
    pts=[(int(r[1]),float(r[2])) for r in rows if r[0]==val and int(r[1])<=128]
    if val=='1':
        pts=[(0,.75),(128,.75)]
    b.plot(*zip(*pts),color=c,marker=m,lw=2.2,ms=4)
for tx,ty,c,label in [(58,.674,ink,'100% copy'),(70,.368,teal,'99.9% copy'),(42,.103,red,'99% copy')]:
    b.text(tx,ty,label,color=c,weight='bold')
b.set(xlim=(-3,133),ylim=(-.015,.8),xticks=[0,32,64,96,128],yticks=[0,.25,.5,.75],xlabel='Local turns since preparation')
save(fig,'history','Right panel • The two groups start at opposite extremes of the perfect-copy rule. A fresh choice can still repeat the previous sign.')

fig,a,b=panels('Where the low-energy states collect',
              'The two arrangements in the left panel each cost 4 on a 32-site ring. The two sharp boundaries lie eight sites apart.')
theta=patch(32,8)
e,v=np.linalg.eigh(reduced(theta))
group=abs(abs(e)-np.sort(abs(e))[2])<1e-10
w=(abs(v[:,group].reshape(2,32,4,-1))**2).sum(axis=(0,2)).mean(axis=-1)
assert np.isclose(1/sum(w**2),5.18805649)
# Start the plot four sites before the patch.
heading(a,'Share of the first group above zero energy')
a.bar(np.arange(32),100*np.roll(w,4),color=red,width=.82)
a.axhline(100/32,color=teal,lw=2,ls='--')
a.text(15,5.3,'Spread evenly',color=teal,weight='bold')
a.text(15,18,'Two sharp turns',color=red,weight='bold')
for k in (3.5,11.5):
    a.axvline(k,color=gray,lw=1,ls=':')
a.set(xlim=(-.9,32),ylim=(0,24),yticks=[0,5,10,15,20],yticklabels=['0%','5%','10%','15%','20%'],
      xlabel='Sites around the ring',xticks=[0,4,8,12,16,20,24,28])
rows=[s.split() for s in Path('defects.txt').read_text().splitlines() if s.startswith('width8:')]
angle=[float(r[0].split(':')[1]) for r in rows]
b.semilogy(angle,[float(r[3]) for r in rows],color=red,lw=2,marker='o',ms=5)
b.axhline(.01,color=gray,ls=':',lw=1.5)
b.text(151,.0115,'Test level 0.01',color=gray)
heading(b,'Energy falls as the two turns approach 180°')
b.set(xlim=(149,181.5),xticks=[150,160,170,180],yticks=[.003,.01,.03,.1],yticklabels=['0.003','0.010','0.030','0.100'],
      xlabel='Turn at each boundary in degrees')
save(fig,'boundaries','Left panel • The dashed line is the uniform share of 1/32. Right panel • An eight-site patch with variable angle, in model energy units.')
