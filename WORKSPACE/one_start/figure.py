"""A continuous beginning and its budget. Preview via --preview."""
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from opening_one import trial

matplotlib.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'one-launch',
                            'font.size':11,'text.color':'#172f46',
                            'axes.labelcolor':'#172f46','xtick.color':'#35536a',
                            'ytick.color':'#35536a'})
fig,axes=plt.subplots(2,1,figsize=(10,7.6))
fig.subplots_adjust(left=.15,right=.95,top=.87,bottom=.115,hspace=.83)
a,b=axes
navy='#274f88'
teal='#008376'
rust='#a63d16'
fig.text(.065,.935,'One opening, five units',size=20,weight='bold')
for ax in axes:
    for edge in ax.spines.values():
        edge.set_visible(False)
    ax.tick_params(length=0,pad=7)
    ax.set_axisbelow(True)
a.grid(axis='x',color='#dce5e8')
a.set_title('A sends twice before B can answer',loc='left',pad=10,weight='bold')
p=trial(352)[2][:5]
for k,f in enumerate(p):
    y=4-k
    a.plot([f.start/100,f.land/100],[y,y],lw=10,
           color=[navy,teal][f.side],solid_capstyle='butt')
    a.text(f.start/100+.5,y,f'{f.start/100:.2f} – {f.land/100:.2f}',
           ha='center',va='center',color='white',size=9,weight='bold')
a.plot([1,1.10],[3.73,3.30],ls=':',lw=2,color=rust,zorder=0)
a.plot([1.27,1.42],[2.7,2.26],ls=':',lw=2,color=rust,zorder=0)
a.text(1.08,4,'B processes the first arrival and replies at 1.42',va='center',color=rust)
a.set(yticks=range(4,-1,-1),yticklabels=['A to B','A to B','B to A','B to A','A to B'],
      xlim=(0,4),ylim=(-.45,4.45),xlabel='Time in crossings')
b.set_title('The same five units pay for different runs',loc='left',weight='bold',pad=12)
b.grid(axis='y',color='#dce5e8')
xs=list(range(240,401))
ys=[trial(x)[0] for x in xs]
assert min(ys)>=0
b.step([x/100 for x in xs],ys,where='mid',lw=2.7,color=navy)
for x,label,place in [(250,'Equal split · 4 trips',(2.46,8)),
                      (352,'3.51 to 3.54 · 18 trips',(2.85,18.4))]:
    b.scatter(x/100,ys[x-240],s=45,c=rust,zorder=3)
    b.annotate(label,(x/100,ys[x-240]),xytext=place,weight='bold',color=rust,
               arrowprops=dict(arrowstyle='-',color=rust))
b.set(xlim=(2.4,4),ylim=(0,20),yticks=[0,4,8,12,16,18],ylabel='Continuous trips',
      xlabel='Initial share at A  (B receives the rest)')
fig.text(.065,.022,'Closed pair  /  First spacing 0.72  /  Readiness threshold 1.054  /  No outside supply',size=10)
fig.savefig('results.svg',metadata={'Date':None})
if '--preview' in sys.argv:
    fig.savefig('preview.png',dpi=100)
