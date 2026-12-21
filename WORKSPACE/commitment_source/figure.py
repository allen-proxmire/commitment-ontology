"""Plot the two leading diagnostics from the reproduced results."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl
mpl.rcParams.update({'svg.hashsalt':'positive-source','svg.fonttype':'none',
 'font.family':'DejaVu Sans','font.size':11,'text.color':'#162e44',
 'axes.labelcolor':'#30465b','xtick.color':'#30465b','ytick.color':'#30465b'})
fig=plt.figure(figsize=(12.5,6.35))
fig.text(.06,.92,'Two assumptions that change the answer',size=21,weight='bold')
fig.text(.06,.855,'The left test varies the clock response. The right test limits the number of draws allowed per attempt.',size=12)
a=fig.add_axes([.085,.275,.36,.42])
b=fig.add_axes([.593,.275,.36,.42])
for ax in (a,b):
    ax.spines[:].set_visible(False)
    ax.grid(axis='y',color='#dce4ed')
    ax.set_axisbelow(True)
    ax.tick_params(length=0,pad=6)
a.set_title('Extra field at the midpoint',pad=16,loc='left',weight='bold',fontsize=13)
b.set_title('Error in the 4–2 versus 2–1 flow ratio',pad=16,loc='left',weight='bold',fontsize=13)
teal,orange='#006e68','#ab4622'
s=np.array([list(map(float,line.split()[1:])) for line in Path('source.txt').read_text().splitlines() if line.startswith('True ')])
a.plot(s[:,0],s[:,3],marker='o',ms=6,color=teal,lw=2.5)
a.axhline(0,color=orange,lw=2,ls='--')
a.text(.03,4.3,'Clock slows with depletion',fontsize=10.5,color=teal,weight='bold')
a.text(.26,.34,'Rate fixed',fontsize=10.5,color=orange,weight='bold')
a.set(xlabel='Total nominal draw rate (model units)',ylabel='Split versus concentrated (%)',ylim=(-.3,5.6),xlim=(-.01,.51))
r=np.array([list(map(float,l.split())) for l in Path('competition.txt').read_text().splitlines()[1:7]])
error=100*abs(r[:,2]-1)
b.semilogy(r[:,0],error,lw=2.5,marker='o',ms=6,color=teal)
b.set(xticks=[1,2,4,8,12,16],xlabel='Maximum draws before rejection',ylabel='Relative error (%)',ylim=(.00004,50),xlim=(.5,16.5))
b.set_yticks([.0001,.001,.01,.1,1,10],['0.0001','0.001','0.01','0.1','1','10'])
b.minorticks_off()
b.text(8.8,.1,'8 draws   0.056%',color=teal,weight='bold',fontsize=10.5)
b.text(6.2,.000135,'16 draws   0.000123%',color=teal,weight='bold',fontsize=10.5)
fig.text(.06,.125,'Two sources share the same nominal rate as one.',fontsize=11,weight='bold')
fig.text(.06,.068,'Feedback changes their actual combined draw.',fontsize=10.5)
fig.text(.563,.125,'P1 predicts equal net flow at equal ratios.',fontsize=11,weight='bold')
fig.text(.563,.068,'Each vertical step is a tenfold change. Both panels use model data.',fontsize=10.5)
fig.savefig('checks.svg',metadata={'Date':None})
fig.savefig('preview.png',dpi=90)
