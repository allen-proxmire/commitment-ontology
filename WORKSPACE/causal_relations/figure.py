"""Plot the observed diagnostics. Run after generating the text results."""
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from history import run
from geometry import limit_test

plt.rcParams.update({'svg.hashsalt':'co-causal-relations','svg.fonttype':'none',
                     'font.size':10,'axes.spines.right':False,'axes.spines.top':False,
                     'axes.edgecolor':'#adbaca','text.color':'#192c40','axes.labelcolor':'#192c40',
                     'xtick.color':'#455566','ytick.color':'#455566'})
fig,(a,b)=plt.subplots(1,2,figsize=(11.2,4.35))
fig.subplots_adjust(left=.14,right=.97,bottom=.22,top=.76,wspace=.39)
fig.text(.025,.91,'How far is the detector?  And which way does possibility flow?',fontsize=16,weight='bold')
a.set_title('One diagonal, three comparisons',loc='left',weight='bold',pad=14)
v=[9,limit_test((8,8,8),4096),24]
for i,(x,c) in enumerate(zip(v,['#b14319','#197264','#165b99'])):
    a.barh(2-i,x,color=c,height=.43)
    a.text(x+.6,2-i,format(x,'.2f') if i==1 else str(x),va='center',weight='bold')
a.set_yticks(range(3),['Shortest route','Flow distance','Field sample'])
a.set(xlim=(0,28),ylim=(-.6,2.6),xlabel='Time in unit-speed comparisons')
b.set_title('One link after the release',loc='left',weight='bold',pad=14)
t,u,j=np.array(run(ticks=7)[-1]).T
b.axhline(0,color='#92a3b4')
b.axvspan(1.8,2.2,color='#ffedcf')
b.plot(t,u,'o-',color='#165b99',label='Engagement term')
b.plot(t,j,'s--',color='#b14319',label='Net flow')
b.legend(loc='upper right',frameon=False,fontsize=9)
b.set(ylim=(-.28,1.84),xticks=t,xlabel='Ticks after release',ylabel='Flow in units of source strength')
fig.text(.025,.04,'Left   The first field sample includes one injection tick.     Right   At tick 2, flow points away from the more engaged place.',fontsize=9.5)
fig.savefig('timing.svg',metadata={'Date':None})
if '--png' in sys.argv:
    fig.savefig('timing.png',dpi=108)
