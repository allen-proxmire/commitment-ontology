"""Draw the cumulative first-payment probabilities from enumerated histories."""
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from pair import paths, Model, due

mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'co-pair',
                     'font.family':'DejaVu Sans','font.size':11})
m=Model(k=3,stop=3.4)
fig,ax=plt.subplots(figsize=(9.4,4.6))
fig.subplots_adjust(left=.09,right=.97,top=.8,bottom=.17)
ink='#162D42'
fig.text(.055,.90,'When does the second chain get its first renewal?',size=17,weight='bold',color=ink)
fig.text(.055,.835,'Share of runs funded by each time  /  Whole transfers, fresh draws, k = 3',color='#475B6B')
ax.grid(axis='y',color='#DEE6ED',lw=.9)
ax.axvline(2.95,ls=':',color='#647786',lw=1.4)
ax.text(2.96,.92,'2.95',color='#475B6B')
for ps,color,label,y,style in [
        ((1.,0.),'#274D94','Localized mixture    50%',.5,'-'),
        ((.5,),'#9B400E','Superposition mixture    75%',.75,'--')]:
    rows=[r for p in ps for r in paths(p,m)]
    x=[2.47]+sorted(set(r['paid'] for r in rows))+[3.38]
    v=[sum(r['prob'] for r in rows if due(r,t))/len(ps) for t in x]
    ax.step(x,v,where='post',lw=2.7,color=color,ls=style)
    ax.text(2.67,y+.045,label,fontsize=10.5,weight='bold',color=color)
    ax.scatter([2.95],[y],s=52,c=color,zorder=4)
ax.text(3.26,.85,'Both 100%\nby 3.25',ha='center',color=ink,fontsize=10.5)
ax.set_xlim(2.47,3.38)
ax.set_ylim(-.045,1.065)
ax.set_yticks([0,.25,.5,.75,1])
ax.yaxis.set_major_formatter(PercentFormatter(xmax=1,decimals=0))
ax.set_xlabel('Time in model units',labelpad=10,color=ink)
ax.tick_params(length=0,pad=7,colors=ink)
for spine in ax.spines.values():
    spine.set_visible(False)
fig.savefig('payment.svg',metadata={'Date':None})
if __name__=='__main__':
    import sys
    if '--preview' in sys.argv:
        fig.savefig('preview.png',dpi=105)
