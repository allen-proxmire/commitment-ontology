"""Draw two checks with the same account and menu routines as the tests."""
import sys
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from contact import replay, pause, wind_down, first, U
from choices import witness

ink, green, rust, grey = '#123048','#007567','#ad4024','#476276'
mpl.rcParams.update({'svg.hashsalt':'after_break','svg.fonttype':'none',
                     'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,
                     'ytick.color':ink,'font.size':11})
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.9))
fig.subplots_adjust(left=.075,right=.96,top=.74,bottom=.27,wspace=.32)
for ax in (a,b):
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0,pad=7)
    ax.set_axisbelow(True)
    ax.grid(axis='y',color='#dfe6ea')
fig.text(.048,.90,'When can A reply?',fontsize=17,weight='bold')
fig.text(.54,.90,'Which end can afford to send?',fontsize=17,weight='bold')
fig.text(.048,.818,'Same first trip from B, different release times',color=grey)
fig.text(.54,.818,'Same free balances, different bills coming due',color=grey)
s=pause(first('fee',50)[1],.1)
for mask,name,color,y in ((2,'Only B releases',rust,.35),(3,'Both release',green,.78)):
    z=wind_down(s,mask)
    delays=[d/100 for d in range(41) if replay(z,'BA',1+d/100)[0]>=0]
    a.scatter(delays,[y]*len(delays),color=color,s=58,zorder=3)
    a.text(0,y+.09,name,color=color,weight='bold')
    if mask==2:
        a.text(0,y-.02,'Wait until processing ends',color=grey,va='center')
a.set(xlim=(-.012,.415),ylim=(.15,1.02),yticks=[],xticks=[0,.1,.2,.3,.4],
      xlabel='Time since the new arrival at A')
a.grid(axis='x',color='#dde6e9',lw=.8)
fig.text(.048,.07,'Each dot marks a reply affordable through settlement.',fontsize=10,color=grey)
for rev in (0,1):
    x,y=10360,10350
    moves=witness(x,y,rev)[1]
    for i,value in enumerate((x,y)):
        pos=3*rev+i
        ok=1+i in moves
        margin=value-(10370 if rev==i else 10340)
        assert ok==(margin>=0)
        color=green if ok else rust
        b.bar(pos,margin,width=.74,color=color)
        b.text(pos,margin+(1 if ok else -1),'AB'[i]+(' can' if ok else ' short'),
               ha='center',va='bottom' if ok else 'top',color=color,weight='bold')
b.set(xticks=[.5,3.5],xticklabels=['A receives next','B receives next'],ylim=(-29,29),
      yticks=[-20,-10,0,10,20],yticklabels=['−.002','−.001','0','+.001','+.002'])
b.axhline(0,color=ink,lw=1)
b.set_xlabel('Surplus or shortfall after allowing for costs',labelpad=9)
fig.text(.54,.07,'A has 1.036 free and B has 1.035 in both cases.',fontsize=10,color=grey)
fig.savefig('results.svg',metadata={'Date':None})
if '--preview' in sys.argv:
    fig.savefig('preview.png',dpi=105)
