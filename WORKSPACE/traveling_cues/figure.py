"""Build both figures from the checked tables, without web assets."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np

ink='#17354b'
teal='#007569'
clay='#ad4c24'
light='#dce6ef'
plt.rcParams.update({'svg.hashsalt':'traveling-cues','svg.fonttype':'none','font.size':11,
                     'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink})


def save(fig,name):
    fig.savefig(name+'.svg',metadata={'Date':None})
    if '--preview' in sys.argv:
        fig.savefig(name+'.png',dpi=100)


def clean(a):
    for spine in a.spines.values():
        spine.set_visible(False)
    a.tick_params(length=0,pad=7)
    a.set_axisbelow(True)


data=Path('orders.txt').read_text().splitlines()
orders={s.split()[0]:float(s.split()[2]) for s in data if len(s.split()[0])==16}
c='0'+'1'*14+'0'
d='1'*7+'00'+'1'*7
results=Path('carrier.txt').read_text().splitlines()
rates=[float(s.split()[2]) for s in results if s.startswith(('outside/','middle/'))]
fig=plt.figure(figsize=(11,6))
fig.text(.055,.908,'Two different outcomes from the same mix of encounters',size=18,weight='bold')
fig.text(.055,.831,'Each row uses two rounds of independent choices and fourteen rounds of copying.',size=12)
a=fig.add_axes([.055,.482,.89,.28])
a.axis('off')
a.set(xlim=(-3.7,19.5),ylim=(-.1,3))
for k in range(16):
    a.text(k+.45,2.57,str(k+1),ha='center',size=10)
a.text(-3.7,2.57,'Round',weight='bold')
a.text(17.75,2.57,'Mean score',ha='center',weight='bold')
for row,pattern,label in [(1.4,c,'Outside'),(.42,d,'Middle')]:
    for k,v in enumerate(pattern):
        a.add_patch(Rectangle((k,row),.9,.7,color=teal if v=='0' else light))
    a.text(-3.7,row+.35,label,weight='bold',va='center',size=13)
    a.text(17.75,row+.35,f'{orders[pattern]:.4f}',va='center',ha='center',size=14,weight='bold')
for x,fill,label in [(.244,teal,'Independent choices'),(.50,light,'Copy the traveling cue')]:
    fig.patches.append(Rectangle((x,.435),.018,.027,facecolor=fill,transform=fig.transFigure))
    fig.text(x+.025,.438,label)
b=fig.add_axes([.30,.13,.60,.206])
clean(b)
b.axvline(0,lw=1,color=ink,zorder=0)
b.set(xlim=(-.02,.02),ylim=(-.5,1.5),xticks=[],yticks=[1,0],
      yticklabels=['A outside, B middle','A middle, B outside'])
for i,rate in enumerate(rates):
    b.barh(1-i,rate,height=.56,color=clay if rate<0 else teal)
    b.text(rate/2,1-i,f'{abs(rate):.4f} toward '+('A' if rate<0 else 'B'),
           color='white',ha='center',va='center',weight='bold')
fig.text(.055,.36,'Measured net trips per unit time',size=13,weight='bold')
fig.text(.055,.052,'Equal maintained stocks and identical prices. Each result averages 16 runs of 2,000 departures.',size=10)
save(fig,'order')

rows=Path('gradient.txt').read_text().split('33, multiplicity, L R Lprime Rprime weights')[1]
v=np.array([list(map(float,s.split())) for s in rows.strip().splitlines()])
fig,(a,b)=plt.subplots(1,2,figsize=(11,5))
fig.subplots_adjust(left=.075,right=.96,top=.69,bottom=.24,wspace=.25)
fig.text(.055,.89,'Which states approach zero energy?',size=19,weight='bold')
fig.text(.055,.81,'A 32-site ring with equal turns between neighbors and fixed links. Each dot is one allowed winding.',size=11)
for ax in (a,b):
    clean(ax)
    ax.set(xlim=(-4,184),xticks=[0,45,90,135,180],xlabel='Turn per link in degrees')
    ax.grid(axis='y',color=light)
a.plot(v[:,0]*11.25,v[:,1],marker='o',ms=5,color=teal)
a.set_title('33rd energy magnitude',loc='left',weight='bold',size=12,pad=10)
a.set(ylim=(-.007,.215),yticks=[0,.05,.10,.15,.2])
a.annotate('0.0051 at 135°',(135,.00505),(57,.062),color=teal,weight='bold',
           arrowprops={'arrowstyle':'-','color':teal})
b.plot(v[:-1,0]*11.25,100*v[:-1,6],marker='o',ms=5,color=clay)
b.set_title('Mirror component of that energy group',loc='left',weight='bold',size=12,pad=10)
b.set(ylim=(-4,106),yticks=[0,25,50,75,100],yticklabels=['0%','25%','50%','75%','100%'])
b.text(115,64,'92% at 135°',color=clay,weight='bold')
fig.text(.055,.047,'At 180° the two groups share zero energy. The right panel omits that mixed group. All energies use model units.',size=10)
save(fig,'mirror')
