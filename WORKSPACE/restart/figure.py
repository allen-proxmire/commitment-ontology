"""Two local checks. Use computed post-break balances and calibrated intervals."""
import sys
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from again import first,U
from local import play,gaps

ink,green,red,grey='#143149','#007969','#b14928','#405c70'
mpl.rcParams.update({'svg.hashsalt':'restart','svg.fonttype':'none',
                     'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,
                     'ytick.color':ink,'font.size':10})
fig,(a,b)=plt.subplots(1,2,figsize=(12.3,5.1),gridspec_kw={'width_ratios':[1,1.35]})
fig.subplots_adjust(left=.056,right=.965,top=.74,bottom=.25,wspace=.24)
for ax in (a,b):
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0,pad=6)
    ax.set_axisbelow(True)
    ax.grid(axis='y',color='#dfe6ea')
ready=[first(k,50)[1].ready[0]/U for k in ('reserve','fee')]
rects=a.bar(range(3),[ready[0],ready[1],ready[0]-.50],color=[green,red,grey],width=.61)
a.bar_label(rects,fmt='%.3f',padding=-19,weight='bold',color='white')
a.axhline(1.034,ls='--',color=ink,linewidth=1.6)
a.set_ylim(0,1.68)
a.set_xticks([0,1,2],['Reserve\nreturned','Fee\nspent','Reserve\nposted again'])
a.set_yticks([0,.5,1,1.5])
a.text(.72,1.115,'1.034 needed to send',weight='bold',size=10)
a.set_title('Can the next flight be funded?',loc='left',size=14,pad=48,weight='bold')
a.text(0,1.09,'Free at each place after two crossings',transform=a.transAxes)
for mode,color,label in [('once',red,'First estimate'),('tag',green,'Three readings + wait report')]:
    p,_=play(kick=(0,2,.12),policy=mode)
    b.plot(range(7,18),gaps(p)[6:],color=color,marker='o',ms=5,label=label,ls='--' if mode=='once' else '-')
b.set_ylim(.53,.88)
b.set_xticks(range(7,18))
b.set_yticks([.58,.64,.70,.76,.82])
b.set_xlabel('Departure gap number',labelpad=11)
b.set_title('Can an early error be corrected?',loc='left',size=14,pad=48,weight='bold')
b.legend(loc='lower left',frameon=False,bbox_to_anchor=(-.04,1.032),ncol=2,fontsize=9.5,columnspacing=1.35)
b.text(7,.855,'Gap length',color=grey)
fig.text(.056,.037,'A single flight and its processing are included.',color=grey)
fig.text(.5,.037,'Processing of A’s second flight took 0.52 instead of 0.40.',color=grey)
fig.savefig('results.svg',metadata={'Date':None})
if '--preview' in sys.argv:fig.savefig('preview.png',dpi=94)
