"""Exact probabilities for the same total charge divided among different counts."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
from record import projector,probs,distribution

ink='#183143'
plt.rcParams.update({'svg.hashsalt':'record-spread','svg.fonttype':'none','text.color':ink,
                     'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink,'font.size':11,
                     'figure.facecolor':'white'})
fig=plt.figure(figsize=(10.6,5.6))
fig.text(.055,.893,'Same total record, different spatial variation',weight='bold',fontsize=21)
fig.text(.055,.817,'Both histories leave 40.73% inside the chosen sphere on average. The dashed line marks that mean.',fontsize=12)
p,b=projector()
for j,(K,color) in enumerate([(16,'#205b9a'),(64,'#087566')]):
    left=.09+.48*j
    ax=fig.add_axes([left,.238,.38,.425])
    for edge in ax.spines.values():
        edge.set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis='y',color='#dce4ea')
    ax.tick_params(length=0,pad=6)
    P=distribution(probs(K,0.,p,b))
    # Match the bins by rounding to the nearest sixteenth with half up.
    bins=(np.arange(K+1)*16+K//2)//K
    if K>16:
        # Symmetric interval around each shared center. Split exact ties.
        z=np.arange(K+1)*16/K
        v=np.bincount(bins,weights=.5*P,minlength=17)+np.bincount(
            np.ceil(z-.5).astype(int),weights=.5*P,minlength=17)
    else:
        v=P
    assert abs(v.sum()-1)<1e-12
    ax.bar(np.arange(17)/16,v,width=.052,color=color)
    ax.axvline(p,ls='--',color=ink,lw=1.6)
    ax.set(xlim=(-.035,1.035),ylim=(0,.435),xticks=np.arange(5)/4,yticks=np.arange(5)/10)
    ax.xaxis.set_major_formatter(PercentFormatter(1,0))
    ax.yaxis.set_major_formatter(PercentFormatter(1,0))
    ax.set_xlabel('Fraction of total inside the sphere',labelpad=9)
    if not j:
        ax.set_ylabel('Probability')
    fig.text(left,.708,f'{K} deposits',weight='bold',fontsize=15,color=color)
    fig.text(left+.154,.709,f'Spread {100*np.sqrt((p*(1-p)-b*b/2)/K):.2f} points',fontsize=12)
fig.text(.055,.048,'Exact model distributions in equal bins. Each deposit lands independently. Spread is the standard deviation.',fontsize=11)
fig.savefig('spread.svg',metadata={'Date':None})
fig.savefig('spread.png',dpi=100)
