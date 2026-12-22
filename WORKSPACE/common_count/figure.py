"""Progress before each debit, and the later effect on B in a separate run."""
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from paired import h,case
from prefix import m,route
from beat import run,flip
from dataclasses import replace

mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'one-count','font.family':'DejaVu Sans','font.size':10})
ink,blue,gold,gray,grid='#152F44','#195699','#B44C16','#4F6476','#DCE5EC'
fig,(ax,bx)=plt.subplots(1,2,figsize=(11.4,5.35),gridspec_kw={'width_ratios':[1.55,1]})
fig.subplots_adjust(left=.075,right=.965,top=.73,bottom=.21,wspace=.25)
fig.text(.042,.905,'Unequal progress can still produce one count',color=ink,size=18,weight='bold')
fig.text(.042,.838,'Two separate tests   /   One whole unit of progress is needed to renew.',color=gray,size=11.5)
def gain(g,cm,who):
    return [e[-2 if who=='A' else -1] for e in run(g,cm,detail=True)['log'] if e[1]=='beat-'+who]
for a,head in ((ax,'A completes on beats 2, 4 and 6'),(bx,'B can feel the next reservation')):
    a.set_title(head,loc='left',color=ink,pad=15,weight='bold')
    a.set_ylim(0,1.43)
    a.set_yticks([0,.5,1])
    a.tick_params(length=0,pad=6,colors=ink)
    for spine in a.spines.values():
        spine.set_visible(False)
    a.grid(axis='y',color=grid)
    a.set_axisbelow(True)
    a.axhline(1,color=ink,lw=1.25,ls='--',zorder=3)
for side,g,c,lab in ((-1,h,blue,'Left first'),(1,flip(h),gold,'Right first')):
    vals=gain(g,case,'A')
    ax.bar([j+side*.17 for j in range(1,7)],vals,width=.31,label=lab,color=c)
    for j,y in enumerate(vals,1):
        if j%2==0 and side==1:
            ax.text(j,y+.05,f'{y:.2f}',ha='center',color=ink,weight='bold')
ax.set_xticks(range(1,7))
ax.set_xlabel('Beat number',color=gray,labelpad=9)
ax.set_ylabel('Progress before payment',color=gray,labelpad=8)
ax.legend(frameon=False,ncol=2,loc='upper center',bbox_to_anchor=(.5,-.20),labelcolor=ink)
for i,limit in enumerate((5,6)):
    for side,g,c in ((-1,route,blue),(1,flip(route),gold)):
        val=gain(g,replace(m,advances=limit),'B')[2]
        x=i+side*.196
        bx.bar(x,val,width=.355,color=c)
        bx.text(x,val+.055,f'{val:.3f}',ha='center',color=ink,weight='bold')
bx.set_xticks([0,1],['First five','First six'])
bx.set_xlabel('A renewals covered in advance',color=gray,labelpad=9)
fig.text(.772,.051,'B’s progress on its third beat.',ha='center',color=gray,size=9.5)
fig.savefig('beats.svg',metadata={'Date':None})
if __name__=='__main__':
    import sys
    if '--preview' in sys.argv:
        fig.savefig('preview.png',dpi=100)
