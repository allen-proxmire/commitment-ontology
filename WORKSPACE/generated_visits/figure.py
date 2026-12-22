"""All possible totals with each exact value drawn once, not weighted by amplitude."""
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from counts import shares
from fractions import Fraction

mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'co-generate','font.family':'DejaVu Sans','font.size':11})
ink,blue,orange,gray,grid='#182E40','#155C92','#BA4A1E','#526577','#CBD6DE'
fig,ax=plt.subplots(figsize=(10.5,5.6))
fig.subplots_adjust(left=.10,right=.955,top=.785,bottom=.22)
fig.text(.049,.91,'Every route agrees through beat seven',weight='bold',color=ink,size=18)
fig.text(.049,.847,'Each dot is a possible amount earned by A. Crossing a whole number funds a renewal in this run.',color=gray,size=11.5)
for k in range(1,5):
    ax.axhline(k,color=grid,lw=1.2,ls='--',zorder=1)
ax.axvspan(7.57,8.38,color='#FFF1E8')
values={Fraction(0)}
for j,pair in enumerate(shares(),1):
    values={a+b for a in values for b in pair}
    y=sorted(float(z) for z in values)
    ax.vlines(j,y[0],y[-1],color=blue,lw=1.3,zorder=2)
    ax.scatter([j]*len(y),y,s=14,color=[orange if z>=4 else blue for z in y],zorder=3)
ax.annotate('27 amounts, all above 3',xy=(6,3.31),xytext=(3.23,3.67),color=blue,
            arrowprops={'arrowstyle':'-','color':blue},weight='bold')
ax.annotate('First split',xy=(8,4.14),xytext=(6.55,4.25),color=orange,
            arrowprops={'arrowstyle':'-','color':orange},weight='bold')
ax.set_ylim(0,4.56)
ax.set_xlim(.5,8.48)
ax.set_yticks(range(5))
ax.set_xticks(range(1,9))
ax.set_ylabel('Total progress',color=gray,labelpad=9)
ax.tick_params(length=0,pad=7,colors=ink)
for s in ax.spines.values():
    s.set_visible(False)
for j,z in enumerate([0,1,1,2,2,3,3,'3 or 4'],1):
    ax.text(j,-.19,str(z),transform=ax.get_xaxis_transform(),ha='center',weight='bold',color=orange if j==8 else ink)
ax.text(-.014,-.07,'Beat',transform=ax.transAxes,ha='right',color=gray)
ax.text(0,-.19,'Renewals',transform=ax.transAxes,ha='right',color=gray)
fig.text(.049,.028,'All visit sequences included. The number of dots does not indicate the likelihood of an outcome.',color=gray,fontsize=10)
fig.savefig('progress.svg',metadata={'Date':None})
if __name__=='__main__':
    import sys
    if '--preview' in sys.argv:
        fig.savefig('preview.png',dpi=105)
