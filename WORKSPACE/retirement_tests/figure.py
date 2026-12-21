"""Run after survival.py and record.py."""
from pathlib import Path
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from math import log
mpl.rcParams.update({'svg.hashsalt':'retirement-tests','svg.fonttype':'none',
                     'font.family':'DejaVu Sans','font.size':11,'text.color':'#142e41',
                     'axes.labelcolor':'#344b5f','xtick.color':'#344b5f','ytick.color':'#344b5f'})
navy,teal,gold='#355d89','#00766b','#ad461f'
data=np.loadtxt('survival.txt',skiprows=1)
assert '720 720' in Path('record.txt').read_text()
fig=plt.figure(figsize=(11,5.7))
fig.text(.063,.90,'What does an average flow leave out?',fontsize=19,weight='bold')
fig.text(.063,.83,'Each rule gives the same mean current in every surviving state. The chance of a final hop varies.')
ax=fig.add_axes([.088,.22,.54,.49])
for row,p,color in zip(data[[0,2,4]],(0.,.05,(1-log(2))/2),(navy,teal,gold)):
    t=np.arange(21)
    assert abs(row[-2]-(1-p)**20)<1e-8
    ax.plot(t,100*(1-p)**t,color=color,lw=2.6)
    ax.scatter(20,row[-2]*100,color=color,s=35)
    ax.text(20.5,row[-2]*100,f'{row[-2]*100:.1f}%',color=color,va='center',weight='bold')
    ax.text(10,(1-p)**10*100+(8 if p else -8),f'{p*100:.2f}% per attempt',color=color,ha='left',fontsize=10)
ax.set(xlim=(0,24),ylim=(0,106),xticks=[0,5,10,15,20],yticks=[0,25,50,75,100],xlabel='Attempts',ylabel='Chance the link survives (%)')
ax.set_title('One link, three possible lifetimes',weight='bold',loc='left',pad=14)
ax.grid(axis='y',color='#e2e9ed')
ax.spines[:].set_visible(False)
ax.tick_params(length=0,pad=7)
fig.text(.675,.74,'What the probes recover',weight='bold',size=13)
for y,v,desc in [(.60,'720','possible transfer orders'),(.44,'1','distinct final record allocation'),(.28,'720','distinct timed probe signatures')]:
    fig.text(.68,y,v,weight='bold',size=20,color=teal)
    fig.text(.68,y-.046,desc,fontsize=10)
fig.text(.063,.062,'Separate model tests. The final-hop probabilities are choices. The timing test assumes passive probes and identifiable neighbors.',fontsize=9.3)
fig.savefig('comparison.svg',metadata={'Date':None})
