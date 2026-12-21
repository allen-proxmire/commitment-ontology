"""First three trajectories of the meeting test."""
import sys
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from meeting import meet
from outbound import plan
ink,blue,green,rust,grey='#14334a','#24629f','#00786a','#ac4022','#415b71'
mpl.rcParams.update({'svg.hashsalt':'outgoing','svg.fonttype':'none',
                     'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,
                     'ytick.color':ink,'font.size':11})
fig,a=plt.subplots(figsize=(11,5.25))
fig.subplots_adjust(left=.09,right=.95,bottom=.21,top=.75)
fig.text(.04,.894,'Can two travelers carry their own confirmation?',fontsize=18,weight='bold')
fig.text(.04,.815,'B can act on the mark only when the original traveler reaches B.',color=grey,fontsize=12)
a.spines[:].set_visible(False)
a.tick_params(length=0,pad=7)
a.set(xlim=(-.025,2.08),ylim=(-.12,1.2),xticks=[0,.5,.75,1,1.5,2],
      xticklabels=['0','0.50','0.75','1.00','1.50','2.00'],yticks=[0,1],
      yticklabels=['A','B'],xlabel='Elapsed time')
a.set_axisbelow(True)
a.grid(axis='x',color='#e0e8ed')
for y in (0,1):
    a.axhline(y,color='#a9bac4',lw=1.2)
p=plan('meet',fire=50)[0]
cross=float(meet()[2])/100
for f in p[:3]:
    color=(blue,green)[f.side]
    x=f.start/100
    a.plot([x,f.land/100],[f.side,1-f.side],lw=3,color=color)
    a.scatter([x,f.land/100],[f.side,1-f.side],color=color,s=36,zorder=3)
    t=.24 if f.side==0 else .74
    y=lambda v:f.side+v*(1-2*f.side)
    a.annotate('',(x+t,y(t)),(x+t-.06,y(t-.06)),
               arrowprops={'arrowstyle':'-|>','color':color,'mutation_scale':21})
a.plot([cross,1],[cross,1],color=rust,lw=4)
a.scatter([cross,1],[cross,1],color=rust,zorder=5,s=66,edgecolor='white')
a.text(.03,.28,'A sends',color=blue,weight='bold')
a.text(.5,1.075,'B’s first reply',ha='center',color=green,weight='bold')
a.text(1.06,1.075,'B sends again at 1.02',color=green,weight='bold')
a.annotate('Meeting at 0.75',(.74,.75),(.12,.68),color=rust,weight='bold',
           arrowprops={'arrowstyle':'->','color':rust,'connectionstyle':'arc3,rad=.14'})
a.annotate('Mark arrives at 1.00',(.995,.985),(1.39,.82),color=rust,weight='bold',
           arrowprops={'arrowstyle':'->','color':rust,'connectionstyle':'arc3,rad=-.14'})
fig.text(.042,.042,'First three trips only. The model assumes a shared path, a cue at 0.48 and a readable mark.',color=grey)
fig.savefig('results.svg',metadata={'Date':None})
if '--preview' in sys.argv:
    fig.savefig('preview.png',dpi=105)
