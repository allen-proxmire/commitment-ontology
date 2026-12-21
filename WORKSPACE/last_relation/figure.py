"""Plot the final-event budgets. The dot positions come from the runs."""
from pathlib import Path
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt

mpl.rcParams.update({'svg.hashsalt':'last-relation','svg.fonttype':'none',
                     'font.family':'DejaVu Sans','font.size':11,'text.color':'#122e44',
                     'axes.labelcolor':'#324a5a','xtick.color':'#324a5a','ytick.color':'#324a5a'})
lines=Path('attrition.txt').read_text().splitlines()[2::2]
data=np.array([[float(x) for x in s.split()[2:]] for s in lines])
assert data.shape==(6,12) and np.all(data[1::2]==.99)
assert (data>=1.02).sum()==36 and (data>=12.04).sum()==5
fig,ax=plt.subplots(figsize=(10.8,5.3))
fig.subplots_adjust(left=.19,right=.96,top=.71,bottom=.24)
fig.text(.045,.9,'What can the last exchange afford?',weight='bold',size=20)
fig.text(.045,.825,'72 runs with one payment rule per run. Each dot is the amount left after closing the final link.')
ax.axvspan(0,1.02,color='#f9e5d8')
ax.axvspan(1.02,12.04,color='#eef3f7')
ax.axvspan(12.04,22,color='#dcf3ef')
for x in [1.02,12.04]:
    ax.axvline(x,color='#637c87',ls='--',lw=1)
for j,row in enumerate(data[::2]):
    for k,v in enumerate(row):
        ax.scatter(v,3-j+.16*((k*5)%12-5.5)/5.5,color='#06756b' if v>=12.04 else '#365f8c',
                   s=48,edgecolors='white',lw=.8,zorder=4)
ax.scatter(.99,0,color='#ab431e',s=70,zorder=5)
ax.text(1.5,0,'All 36 ended with 0.99',va='center',color='#973e20',weight='bold')
ax.text(1.02,3.64,'1.02   New pair',color='#365f8c',weight='bold')
ax.text(12.04,3.64,'12.04   Branching begins',color='#06756b',weight='bold')
ax.set_ylim(-.5,3.5)
ax.set_xlim(0,22)
ax.set_yticks([3,2,1,0],['64 places','216 places','512 places','Shared payment'])
ax.set_xticks(range(0,23,2))
ax.set_xlabel('Remaining units of possibility',labelpad=8)
ax.tick_params(length=0,pad=7)
ax.spines[:].set_visible(False)
for y in [.5,1.5,2.5]:
    ax.axhline(y,color='white',lw=2)
fig.text(.045,.048,'Top three rows require each end to pay its own half. In the bottom row either end can cover the other.',fontsize=10)
fig.savefig('last_exchange.svg',metadata={'Date':None})
