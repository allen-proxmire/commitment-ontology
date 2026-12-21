"""Two independent checks. Run next to routes.py and passages.py."""
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from routes import run
from passages import estimate

dark='#162e46';teal='#00756e';red='#b34b23'
mpl.rcParams.update({'svg.hashsalt':'paid','svg.fonttype':'none','font.size':11,
    'text.color':dark,'axes.labelcolor':dark,'xtick.color':dark,'ytick.color':dark,
    'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#95acbc'})
fig,(p,q)=plt.subplots(1,2,figsize=(11,4.5))
fig.subplots_adjust(left=.075,bottom=.23,right=.975,top=.81,wspace=.32)
log=[]
run(8,3,'keep',0,trace=log)
t,active,flux,c=np.array(log).T
for y,color,style,label in [(active,dark,'-','Still maintained'),(flux,red,'--','Carrying the field')]:
    p.step(np.r_[t,79],np.r_[y,y[-1]],color=color,ls=style,lw=2.8,where='post',label=label)
p.set(xlim=(36,80),ylim=(-70,1640),xticks=[40,50,60,70,78],yticks=[0,400,800,1200,1600],xlabel='Paid round')
p.legend(loc='lower left',frameon=False,fontsize=10)
p.text(78,1270,str(int(active[-1])),ha='right',weight='bold')
p.text(75.7,55,str(int(flux[-1])),ha='right',weight='bold',color=red)
p.set_title('How many links are in use?',loc='left',weight='bold',pad=24)
p.text(0,1.04,'Protect the busiest links  ·  one run',transform=p.transAxes)
a=np.array([estimate(k,k//2,1) for k in (2,4,8)])
x=np.arange(3)
for j,off,color,label in [(1,-.18,dark,'Per decision'),(4,.18,teal,'Per crossing')]:
    bars=q.bar(x+off,100*a[:,j]/a[0,j],.34,color=color,label=label)
    q.bar_label(bars,fmt='%.0f%%',fontsize=10,padding=3)
q.set(xticks=x,xticklabels=['2 to 1','4 to 2','8 to 4'],xlabel='Starting supplies',ylim=(0,120),yticks=[0,25,50,75,100])
q.set_title('Does the same ratio give the same flow?',loc='left',weight='bold',pad=24,fontsize=13)
q.text(0,1.04,'Net transfer relative to the 2 to 1 case',transform=q.transAxes)
q.legend(frameon=False,ncol=2,loc='lower center',bbox_to_anchor=(.5,-.41),fontsize=10)
for ax in (p,q):
    ax.set_axisbelow(True)
    ax.grid(axis='y',color='#dde7ec')
fig.text(.075,.042,'The path between the ends fails before round 79.',fontsize=10)
fig.savefig('tests.svg',metadata={'Date':None})
fig.savefig('preview.png',dpi=95)
