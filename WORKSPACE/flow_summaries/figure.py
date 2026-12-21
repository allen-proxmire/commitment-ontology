"""Draw comparisons from the checked text output files."""
import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np
from pathlib import Path
mpl.rcParams.update({'svg.hashsalt':'co-summary-2026','svg.fonttype':'none',
 'font.family':'DejaVu Sans','font.size':11,'text.color':'#162e44',
 'axes.labelcolor':'#30465b','xtick.color':'#30465b','ytick.color':'#30465b'})
fig=plt.figure(figsize=(12.4,6.4))
fig.text(.063,.917,'How much information does a prediction need?',size=21,weight='bold')
fig.text(.063,.853,'Two places sharing a fixed supply. Each calculation predicts how the average split will change.',size=12)
a=fig.add_axes([.088,.285,.355,.405])
b=fig.add_axes([.576,.285,.37,.405])
for ax in (a,b):
    ax.spines[:].set_visible(False)
    ax.grid(axis='y',color='#dce4ed')
    ax.set_axisbelow(True)
    ax.tick_params(length=0,pad=6)
    ax.set_xticks([4,8,12,16,20,24,28,32])
    ax.set_xlim(3.5,32.5)
    ax.set_xlabel('Total free units')
a.set_title('For exact predictions',pad=16,loc='left',weight='bold',fontsize=13)
b.set_title('If we keep only two numbers',pad=16,loc='left',weight='bold',fontsize=13)
colors=['#006e68','#ad4821','#4767a1']
rows=[r.split() for r in Path('memory.txt').read_text().splitlines()]
r=np.array([list(map(int,z)) for z in rows if len(z)==4 and z[0].isdigit()])
a.step(r[:,0],r[:,1],where='mid',color='#28465c',lw=2.3)
a.scatter(r[:,0],r[:,1],color='#28465c',s=16)
a.set(ylim=(0,16.2),yticks=[0,3,6,9,12,15],ylabel='Independent averages required')
a.text(5,13.4,'All three rules agree',size=11,color='#28465c',weight='bold')
for i,m in enumerate(['sender','uniform','mobile']):
    r=np.array([[float(z[0]),float(z[3])] for z in rows if z[1]==m])
    b.plot(r[:,0],r[:,1],color=colors[i],lw=2.6)
    fig.text([.175,.414,.66][i],.135,['Sender only','Equal splits','Mobile assignments'][i],color=colors[i],weight='bold')
b.set(ylim=(-.02,.67),yticks=[0,.15,.3,.45,.6],ylabel='Weighted RMS error (%)')
fig.text(.063,.054,'Each rule uses its own two slowest imbalance modes. The error gives rare starting splits less weight. Results are from models.',size=10.5)
fig.savefig('summary.svg',metadata={'Date':None})
fig.savefig('preview.png',dpi=90)
