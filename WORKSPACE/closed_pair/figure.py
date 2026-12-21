"""Display the paid trajectory and the intervention at tick 14."""
from pathlib import Path
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.patches import Patch
blue='#1B3954';teal='#00746B';rust='#B94324';gold='#F1BF66';pale='#DBE6F0'
mpl.rcParams.update({'svg.hashsalt':'closed_pair','svg.fonttype':'none','font.size':10,
    'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#97A8B2',
    'text.color':blue,'axes.labelcolor':blue,'xtick.color':blue,'ytick.color':blue})
fig,(a,b)=plt.subplots(1,2,figsize=(12.35,4.9))
fig.subplots_adjust(left=.075,bottom=.235,right=.967,top=.77,wspace=.29)
tab=np.array([s.split()[1:9] for s in Path('pair.txt').read_text().splitlines() if s.startswith('path ')],int)
t,x,y,h,p,q,m,e=tab.T
assert np.all(x+y+h+p+q==500)
assert t[m>0].max()==14 and t[e>0].max()==12
a.stackplot(t,(x+y)/100,h/100,(p+q)/100,colors=[teal,gold,pale],step='post')
a.axvline(14,color=blue,ls='--',lw=1.4)
a.text(15.6,4.53,'Last fresh choice',weight='bold')
a.text(32.5,3.89,'Record',weight='bold')
a.text(32.5,2.53,'Held',weight='bold')
a.text(19,.76,'Ready to spend',color='white',weight='bold')
a.set(xticks=(0,5,10,14,20,25,30,35,40,45,50),xlim=(0,50),ylim=(0,5.1),xlabel='Ticks completed',ylabel='Units in both places together')
data=np.array([s.split()[1:] for s in Path('messages.txt').read_text().splitlines() if s.startswith('choice ')],int)
step,end=data.T
assert end[-1]==15 and end[-2]==49
b.bar(step,end-step,bottom=step,color=[teal]*14+[rust],width=.79)
b.bar(step,step,color=pale,width=.79)
b.axhline(50,color=blue,ls='--',lw=1.3)
b.text(1,51,'50 ticks without a required message',fontsize=9.5)
b.annotate('Only one more tick',xy=(14,15.4),xytext=(14.85,29),ha='right',color=rust,
           arrowprops={'arrowstyle':'->','color':rust},weight='bold',bbox={'facecolor':'white','edgecolor':'none','pad':2.2})
b.set(xticks=(0,2,4,6,8,10,12,13,14),xlim=(-.75,15.2),ylim=(0,55),xlabel='Tick when the sender chooses',ylabel='Guaranteed total ticks')
for ax,title,note in [(a,'Five units, one relationship','Longest run with at least one crossing every tick'),
                      (b,'How late can a message wait?','Best lifetime that works for either possible answer')]:
    ax.set_title(title,loc='left',weight='bold',pad=29)
    ax.text(0,1.068,note,transform=ax.transAxes)
fig.text(.072,.044,'After the last hold clears, each end has 1.00. Sending costs 1.04.',fontsize=9.2)
fig.text(.58,.044,'Pale bars show time already elapsed before the choice.',fontsize=9.2)
fig.savefig('results.svg',metadata={'Date':None})
fig.savefig('preview.png',dpi=93)
