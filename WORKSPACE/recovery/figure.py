"""Show the timing effect and its matched survival comparison."""
import sys
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from timing import simulate,gaps

ink,green,red,muted='#122f46','#017769','#ae4925','#426078'
mpl.rcParams.update({'svg.hashsalt':'recovery','svg.fonttype':'none',
                     'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,
                     'ytick.color':ink,'font.size':10})
fig,(a,b)=plt.subplots(1,2,figsize=(12.3,5.2),gridspec_kw={'width_ratios':[1.45,1]})
fig.subplots_adjust(left=.064,right=.973,top=.73,bottom=.25,wspace=.22)
for ax in (a,b):
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0,pad=6)
    ax.set_axisbelow(True)
    ax.grid(axis='y',color='#dfe6ea')
for m,c,label in [('immediate',red,'Send immediately'),('measure',green,'Use local timing')]:
    p,_,_=simulate(mode=m,kick=(0,5,.18))
    a.plot(range(7,18),gaps(p)[6:],marker='o',ms=5,linewidth=2.1,color=c,
           label=label,linestyle='-' if m=='measure' else '--')
a.set_xticks(range(7,18))
a.set_yticks([.52,.60,.70,.80,.88,1.])
a.set_ylim(.46,1.01)
a.set_title('Does the disturbance persist?',loc='left',size=14,pad=51,weight='bold')
a.set_xlabel('Departure gap number',labelpad=10)
a.legend(frameon=False,ncol=2,loc='lower left',bbox_to_anchor=(-.025,1.04))
a.annotate('One delay',xy=(11,.88),xytext=(8.5,.924),arrowprops={'arrowstyle':'->','color':ink})
a.text(7,.966,'Gap length',color=muted)
rows=[s.split() for s in Path('timing.txt').read_text().splitlines() if s.startswith('pulse 0.')]
for m,c,offset in [('immediate',red,-.185),('measure',green,.185)]:
    data=[int(r[4]) for r in rows if r[2]==m]
    rects=b.bar(np.arange(3)+offset,data,.345,color=c)
    b.bar_label(rects,padding=4,weight='bold',color=c)
b.set_xticks(range(3),[r[1] for r in rows if r[2]=='measure'])
b.set_ylim(0,990)
b.set_yticks([0,200,400,600,800,896])
b.set_xlabel('Size of change in processing time',labelpad=10)
b.set_title('Who finishes all 18 crossings?',loc='left',size=14,pad=51,weight='bold')
b.text(0,1.086,'Completed runs out of 896 cases per change',transform=b.transAxes)
fig.text(.062,.041,'One receipt takes 0.58 instead of 0.40 to process.',color=muted)
fig.text(.61,.041,'The grid includes both delays and early releases.',color=muted)
fig.savefig('results.svg',metadata={'Date':None})
if '--preview' in sys.argv:fig.savefig('preview.png',dpi=94)
