"""Rebuild the chart using only the two saved tables."""
from pathlib import Path
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
blue='#233F5A';teal='#007269';rust='#B34620'
mpl.rcParams.update({'svg.hashsalt':'mobile','svg.fonttype':'none','font.size':10,
    'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#97A8B2',
    'text.color':blue,'axes.labelcolor':blue,'xtick.color':blue,'ytick.color':blue})
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.9))
fig.subplots_adjust(left=.075,bottom=.225,right=.965,top=.795,wspace=.285)
rows=[line.split() for line in Path('moving.txt').read_text().splitlines()]
for i,(reader,col,label) in enumerate([('place',teal,'Local count'),('chain',rust,'Traveling count'),
                                      ('chain_role',blue,'Traveling count and coefficients')]):
    r,=[r for r in rows if r[:4]==['near',reader,'48','0']]
    values=100*np.array(r[7:11],float)
    a.bar(np.arange(4)+.24*(i-1),values,width=.215,color=col,label=label)
    if i==1:
        for j in [2,3]:a.text(j,values[j]+1.3,f'{values[j]:.1f}%',color=col,ha='center',weight='bold')
a.set(xticks=range(4),xticklabels=['First','Second','Third','Fourth'],ylim=(0,61),
      ylabel='Chance of an offer (%)',xlabel='Offer in an uninterrupted run')
a.legend(loc='upper left',frameon=False,fontsize=9)
a.set_title('A second offer can look ordinary',loc='left',pad=26,weight='bold')
a.text(0,1.05,'Starting ages 0, 1 and 2, with stock held at eight',transform=a.transAxes)
d=[r.split() for r in Path('passage.txt').read_text().splitlines() if ' ample ' in r]
x=[int(r[0]) for r in d]
for idx,col,m,label in [(15,rust,'o','Travel and turns per round trip'),(12,teal,'s','Squared outward flow at unit rate')]:
    y=np.array([float(r[idx]) for r in d])
    b.plot(range(len(x)),y,c=col,marker=m,lw=2.2,label=label)
    b.text(len(x)-1,y[-1]+1.7,'%.2f'%y[-1],color=col,ha='center',weight='bold')
b.set(xticks=range(len(x)),xticklabels=x,xlim=(-.3,7.55),ylim=(0,45),
      xlabel='Separation in hops (doubling)',ylabel='Value in each model’s units')
b.legend(loc='upper left',frameon=False,fontsize=9)
b.set_title('Distance still costs crossings',loc='left',pad=26,weight='bold')
b.text(0,1.05,'Same spreading routes, two ways of counting cost',transform=b.transAxes)
for ax in (a,b):
    ax.set_axisbelow(True);ax.grid(axis='y',color='#DEE7EB')
fig.text(.075,.054,'Each later bar asks what happens after all earlier offers succeed.',fontsize=9.4)
fig.text(.574,.054,'The two measures have different units. Compare their growth.',fontsize=9.4)
fig.savefig('results.svg',metadata={'Date':None})
fig.savefig('preview.png',dpi=92)
