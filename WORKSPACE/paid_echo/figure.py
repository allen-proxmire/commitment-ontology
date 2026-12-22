"""Two panels from the controller and measurement calculations."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from device import pair, np, progress
from readout import rho
from meter import operators, timing, statistics

plt.rcParams.update({'font.size': 11, 'svg.hashsalt':'CO-paid-echo',
                     'svg.fonttype':'none', 'text.color':'#18344d',
                     'axes.labelcolor':'#18344d', 'xtick.color':'#37566d',
                     'ytick.color':'#37566d'})
blue, red = '#006d77', '#b64024'
fig, (a,b) = plt.subplots(1,2, figsize=(11.5,4.45))
fig.subplots_adjust(left=.079,right=.974,top=.75,bottom=.20,wspace=.33)
fig.text(.045,.9,'A finite controller changes when the clock pays',weight='bold',fontsize=19)
for ax in (a,b):
    ax.spines[:].set_visible(False)
    ax.grid(axis='y',color='#dbe5e9')
    ax.tick_params(length=0,pad=6)
    ax.set_axisbelow(True)
a.set_title('Same wave, different progress',weight='bold',loc='left',pad=14)
a.axhline(1,color='#57708a',ls='--')
for color, offset, label, run in zip([blue,red],[0.,0.],['Switch on 1 and 4','Switch on 2 and 5'],pair(),strict=True):
    g=progress(run[-1])
    a.plot(np.arange(7,11)+offset,g[6:10],marker='o',lw=2.2,color=color,label=label)
    a.annotate(f'{g[9]:.4f}',(10+offset,g[9]),xytext=(-12,12) if color==blue else (8,-20),
               textcoords='offset points',ha='center',color=color,weight='bold')
a.set(xlim=(6.75,10.5),ylim=(0,1.18),xticks=[7,8,9,10],xlabel='Beat of clock A',ylabel='Progress toward renewal 4')
a.legend(frameon=False,loc='upper left',bbox_to_anchor=(0,.86),fontsize=10)
b.set_title('What a second clock could report',weight='bold',loc='left',pad=14)
x=np.linspace(79,84,501)
G=operators((1,4))
effects=timing(G,.5)
prob=[sum(statistics(effects,rho(v))[:2]) for v in x]
b.step(x,np.array(prob)>=.5,where='post',color=red,lw=2.3,label='Sharp rule')
b.plot(x,prob,color=blue,lw=2.6,label='Probabilistic rule')
b.set(xlim=(79,84),ylim=(-.06,1.06),xlabel='Input angle in degrees, switches on 1 and 4',ylabel='Chance of a second B renewal',yticks=[0,.25,.5,.75,1])
b.yaxis.set_major_formatter(PercentFormatter(1))
b.legend(frameon=False,loc='lower right',fontsize=10)
fig.text(.045,.035,'Left uses a 52.5° input. Right includes a two-unit refill and holds A after its fourth renewal with its next unit reserved.',fontsize=10)
fig.savefig('timing.svg',metadata={'Date':None})
from pathlib import Path
path = Path('timing.svg')
path.write_text(''.join(line.rstrip()+'\n' for line in path.read_text().splitlines()))
