"""Show the first four flights and distinguish two candidate rules."""
import sys
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from stages import local

ink,blue,green,grey,orange='#15304a','#295c99','#00776a','#465e72','#aa421f'
mpl.rcParams.update({'svg.hashsalt':'prepared','svg.fonttype':'none',
                     'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,
                     'ytick.color':ink,'font.size':10})
fig,(a,b)=plt.subplots(1,2,figsize=(12.2,4.75))
fig.subplots_adjust(left=.063,right=.96,top=.72,bottom=.24,wspace=.32)
for ax in (a,b):
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0,pad=6)
    ax.set_axisbelow(True)
    ax.grid(color='#dbe5eb',linewidth=.8)
fig.text(.034,.89,'One opening, four overlapping trips',weight='bold',fontsize=15)
fig.text(.548,.89,'What triggers B’s second trip?',weight='bold',fontsize=15)
fig.text(.034,.795,'B gets a cue at 0.69 and responds at 0.71.',color=grey,fontsize=11)
fig.text(.548,.795,'Change only the first processing time.',color=grey,fontsize=11)
p=local('both')[0]
assert p==local('sender')[0]
for i,f in enumerate(p[:4]):
    start=f.start/100
    a.barh(3-i,1,left=start,height=.6,color=[blue,green][f.side])
    a.text(start+.5,3-i,'AB'[f.side]+' sends',color='white',weight='bold',ha='center',va='center')
    if i:
        a.text(start-.04,3-i,f'{start:.2f}',ha='right',va='center',color=ink)
a.set(xlim=(0,3.2),ylim=(-.5,3.6),xticks=[0,.5,1,1.5,2,2.5,3],yticks=[],xlabel='Elapsed time')
a.axvspan(1,1.4,facecolor='#fee9dc',zorder=0)
fig.text(.048,.056,'Shading marks the first receipt being processed at B.',color=grey)
for rule,color,name,style in [('sender',blue,'Timer from first reply','--'),('both',green,'Processing ends, then 0.02','-')]:
    dots=[]
    for k in range(10,91):
        p=local(rule,work=k)[0]
        if len(p)>2:
            dots.append((k/100,p[2].start/100))
    b.plot(*zip(*dots),lw=2.7,ls=style,color=color,label=name)
b.scatter([.4],[1.42],s=65,color=orange,zorder=5)
b.annotate('Both send at 1.42',(.4,1.42),xytext=(.17,1.62),
           arrowprops={'arrowstyle':'->','color':orange},color=orange)
b.axvspan(.70,.9,facecolor='#fee9dc',zorder=0)
b.set(xlim=(.1,.9),ylim=(1.04,1.93),xticks=[.1,.2,.3,.4,.5,.6,.7,.8,.9],
      yticks=[1.1,1.3,1.5,1.7,1.9],xlabel='First processing duration')
b.set_ylabel('Departure time of B’s second trip')
b.legend(loc='upper left',frameon=False,fontsize=9.5)
fig.text(.539,.056,'At 0.70 or longer, waiting for processing breaks contact.',color=grey)
fig.savefig('results.svg',metadata={'Date':None})
if '--preview' in sys.argv:
    fig.savefig('preview.png',dpi=105)
