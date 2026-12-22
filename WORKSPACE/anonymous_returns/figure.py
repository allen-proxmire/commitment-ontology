"""Plot end-of-event stock and the delayed arrival from the actual traces."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from competition import probe,compare,at,packet
plt.rcParams.update({'font.size':11,'svg.hashsalt':'anonymous_returns','svg.fonttype':'none',
                     'text.color':'#18344d','axes.labelcolor':'#18344d',
                     'xtick.color':'#37566d','ytick.color':'#37566d'})
teal,rust,ink='#006b70','#b34219','#18344d'
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.45),gridspec_kw={'width_ratios':[1.28,1]})
fig.subplots_adjust(top=.72,bottom=.23,left=.062,right=.977,wspace=.21)
fig.text(.038,.888,'The balances match, but the next shipment arrives at different times',
         fontsize=16,weight='bold')
earlyLate=compare(6.,m=probe,end=8.7)
for ax,t0,t1,ticks,title,limit,locs in [
    (a,5.42,8.32,[5.5,6,6.5,7,7.5,8],'What the third particle changes',(0,1.43),[.15,.65,1.15]),
    (b,8.26,8.68,[8.3,8.4,8.5,8.6],'When the next unit reaches the left',(.32,2.04),[.65,1.15,1.65])]:
    ax.set_title(title,loc='left',weight='bold',pad=14)
    ax.spines[:].set_visible(False)
    ax.grid(axis='y',color='#dbe5e9')
    ax.set_axisbelow(True)
    ax.tick_params(length=0,pad=7)
    ax.set(xlim=(t0,t1),ylim=limit,yticks=locs,xticks=ticks,xlabel='Model time')
    for row,col,ls,label in zip(earlyLate,[rust,teal],['--','-'],['A paid late','A paid early']):
        x=sorted({t0,t1}|{r[0] for r in row if t0<r[0]<t1})
        ax.step(x,[at(row,t)[2] for t in x],where='post',color=col,ls=ls,
                lw=2.7,label=label,zorder=4 if col==rust else 3)
        if ax==b:
            time=packet(row)
            ax.text(time,1.79,f'{time:.3f}',ha='center',weight='bold',color=col)
a.axvline(6,color=ink,ls=':',lw=1.2)
a.text(6,1.27,'C samples',ha='center',fontsize=10)
a.axvspan(7.7,8.2,color='#e6f2f0')
a.text(7.95,1.27,'C pays',ha='center',fontsize=10)
a.legend(loc='upper center',frameon=False,fontsize=10)
b.axvspan(packet(earlyLate[1]),packet(earlyLate[0]),color='#e6f2f0')
fig.text(.04,.045,'Both panels show free possibility on the left after simultaneous events. A new unit enters on the right at 8.3.',fontsize=10.5)
fig.savefig('shipment.svg',metadata={'Date':None})
path=Path('shipment.svg')
path.write_text(''.join(line.rstrip()+'\n' for line in path.read_text().splitlines()))
