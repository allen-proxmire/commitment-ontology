"""Render the one-excitation ledger and the five-unit clock comparison."""
from pathlib import Path
import sys
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

ink,green,blue,orange='#15304a','#04796e','#4578a8','#b54e26'
mpl.rcParams.update({'svg.hashsalt':'during_hold','svg.fonttype':'none',
                     'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,
                     'ytick.color':ink,'font.size':10})
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.9))
fig.subplots_adjust(left=.065,right=.97,top=.74,bottom=.24,wspace=.28)
for ax in (a,b):
    ax.spines[:].set_visible(False)
    ax.set_axisbelow(True)
    ax.tick_params(length=0,pad=6)
    ax.grid(axis='y',color='#dfe6ec')

lines=Path('carrier.txt').read_text().splitlines()
data=np.array([list(map(float,l.split())) for l in lines if l.startswith('0.5 4.0 1.0 ')])
bottom=0
for index,label,col in [(4,'At B',ink),(5,'In flight',blue),(6,'Back at A',green)]:
    a.bar(range(len(data)),data[:,index],bottom=bottom,label=label,color=col,width=.78)
    bottom+=data[:,index]
a.set_xticks(range(len(data)),[f'{t:g}' for t in data[:,3]])
a.set_yticks([0,.25,.5,.75,1],['0','25%','50%','75%','100%'])
a.set_ylim(0,1.035)
a.set_xlabel('Elapsed time since arrival at B',labelpad=11)
a.set_title('Where is the single unit?',loc='left',weight='bold',size=15,pad=43)
a.legend(frameon=False,ncol=3,loc='lower left',bbox_to_anchor=(-.02,1.005))
rows=Path('local_time.txt').read_text().splitlines()
traces=[list(map(float,l.split())) for l in rows if l.startswith('0.01 0.01 0.01 ')]
control=next(l.split() for l in rows if l.startswith('strict alternation 12'))
y=[float(control[4]),traces[1][6],traces[0][6]]
bars=b.bar(range(3),y,color=[orange,blue,green],width=.61)
b.bar_label(bars,fmt='%.2f',padding=5,weight='bold')
b.set_xticks(range(3),['Strict turns','Paired sends\nextra fee','Paired sends\nbase fee'])
b.set_ylim(0,80)
b.set_title('How late is a choice guaranteed?',loc='left',weight='bold',size=15,pad=43)
b.text(0,1.07,'Earliest final choice across allowed delays',transform=b.transAxes)
fig.text(.06,.038,'Return channel open. Each bar totals one unit of probability.',color=ink)
fig.text(.563,.038,'Five units. Timing errors up to 0.01 and timer drift up to 1%.',color=ink)
fig.savefig('results.svg',metadata={'Date':None})
if '--preview' in sys.argv:fig.savefig('preview.png',dpi=94)
