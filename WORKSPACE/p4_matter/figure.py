"""Regenerate the two diagnostic panels from the solvers."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matter import run
from curvature import test
from clocks import compare

plt.rcParams.update({'svg.hashsalt':'p4-matter','svg.fonttype':'none',
                     'font.size':10,'axes.spines.right':False,'axes.spines.top':False,
                     'axes.edgecolor':'#b6bec8','text.color':'#192c40','axes.labelcolor':'#192c40',
                     'xtick.color':'#455566','ytick.color':'#455566'})
fig,(ax,bx)=plt.subplots(1,2,figsize=(11.4,4.45))
fig.subplots_adjust(left=.082,right=.97,bottom=.21,top=.76,wspace=.34)
fig.text(.022,.91,'Two tests of the proposed dynamics',fontsize=17,weight='bold')
ax.set_title('One link, near a change of direction',loc='left',pad=12,weight='bold')
z=run(momenta=(0,2))
t,i,*_=z['example']
ticks=np.arange(t-2,t+3)
u,j=z['trace'][ticks,:,i].T
ax.axhline(0,color='#92a3b4',lw=1)
ax.axvspan(t-.18,t+.18,color='#fff1cc')
for v,label,c,m in [(u,'Lapse difference','#1268a5','o'),(j,'Net flow','#b14319','s'),
                    (u*compare(z['mode']),'Two-way clocks','#167565','^')]:
    ax.plot(ticks,v,'--',color=c,lw=1.2)
    ax.scatter(ticks,v,color=c,marker=m,label=label,s=32)
ax.set_xticks(ticks)
ax.legend(frameon=False,fontsize=9,loc='upper right',handlelength=1)
ax.set_xlabel('Tick')
ax.set_ylabel('Fraction of peak lapse difference')
bx.set_title('How early can the diagonal respond?',loc='left',pad=12,weight='bold')
bx.axvspan(8,8*np.sqrt(3)-2,color='#ffefdc')
bx.axvline(8*np.sqrt(3)-2,color='#94610f',ls='--')
bx.text(11.68,.44,'Earliest allowed by distance',ha='right',fontsize=9,color='#825512')
assert test(.25)[-1,2]!=0
for t,y,label,c in [(9,1.3,'Recorded update','#b14319'),(13,.7,'Delayed comparison','#167565')]:
    bx.plot([8,t],[y,y],color=c,lw=3.5)
    bx.scatter(t,y,color=c,s=57)
    bx.text(t,y+.105,'Tick '+str(t),ha='center',color=c,weight='bold')
    bx.text(t+(.22 if t==13 else 0),y-.16,label,ha='center',color=c)
bx.set(xlim=(7.55,14.55),ylim=(.32,1.65),yticks=[],xticks=range(8,15),xlabel='Tick of spatial curvature response')
bx.spines['left'].set_visible(False)
fig.text(.023,.045,'Left: at tick 716, both clock readings are positive and flow is negative.     Right: the shaded region is outside the unit-speed cone.',fontsize=9.2)
fig.savefig('flow.svg',metadata={'Date':None})
if __name__=='__main__':
    import sys
    if '--png' in sys.argv:
        fig.savefig('flow.png',dpi=108)
