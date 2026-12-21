"""Paid motion up to the seventh unit of time, with strict gaps visible."""
import sys
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from replies import proposals, measure

ink,teal,blue,grey,rose='#12304b','#007562','#30619f','#425b71','#f7d9ce'
mpl.rcParams.update({'svg.hashsalt':'return_trip','svg.fonttype':'none',
                     'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,
                     'ytick.color':ink,'font.size':11})
fig,ax=plt.subplots(figsize=(11.4,5.6))
fig.subplots_adjust(left=.23,right=.944,top=.79,bottom=.21)
fig.text(.044,.913,'What keeps the relationship alive?',weight='bold',fontsize=18)
fig.text(.044,.849,'Each bar is one whole unit in motion. The same five units fund each experiment.',color=grey)
ax.spines[:].set_visible(False)
ax.tick_params(length=0,pad=8)
ax.set(xlim=(0,7),ylim=(-.6,5.95),xticks=list(range(8)),yticks=[],xlabel='Elapsed time since the opening departure')
ax.grid(axis='x',color='#dbe6ed',linewidth=.8,zorder=0)
for mode,y,label in [('land',4.8,'Reply at landing'),('clear',2.55,'Reply after processing'),
                     ('double',.3,'Two initial replies')]:
    p=proposals(mode)
    n,k=measure(p)
    ax.text(-2.04,y+.4,label,weight='bold',fontsize=11.5,va='center')
    ax.text(-2.04,y-.16,f'{k} uninterrupted '+('trip' if k==1 else 'trips'),fontsize=10.5,va='center',color=grey)
    until=0
    for i,f in enumerate(p[:n]):
        start=f.start/100
        if start>=7:
            break
        if start>until:
            ax.fill_between([until,start],y-.34,y+.91,color=rose,edgecolor='none',zorder=1)
        yy=y+(.59 if i%2==0 else 0)
        ax.barh(yy,1,height=.49,left=start,color=(blue,teal)[f.side],zorder=3)
        if start<=6.65:
            ax.text(min(start+.5,6.8),yy,str(i+1),ha='center',va='center',color='white',weight='bold',clip_on=True)
        until=f.land/100
    if mode=='land':
        ax.text(4.15,y+.24,'Trip 5 cannot be funded',color=grey,fontsize=10.5)
fig.legend(handles=[Patch(color=blue,label='A sends'),Patch(color=teal,label='B sends'),
                    Patch(color=rose,label='Gap in motion')],frameon=False,ncol=3,
           loc='lower left',bbox_to_anchor=(.032,.012))
fig.text(.94,.05,'Only the first 7 time units are shown.',ha='right',color=grey,fontsize=10)
fig.savefig('results.svg',metadata={'Date':None})
if '--preview' in sys.argv:
    fig.savefig('preview.png',dpi=110)
