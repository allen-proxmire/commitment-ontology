"""Show exactly where the two accumulation rules disagree."""
from clock import pulse
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

ink='#1b344d'
blue='#116493'
rust='#b74220'
slate='#435c72'
plt.rcParams.update({'svg.hashsalt':'carry','svg.fonttype':'none','text.color':ink,
                     'axes.labelcolor':ink,'xtick.color':slate,'ytick.color':slate,
                     'font.size':11})
fig=plt.figure(figsize=(10,5.8))
fig.text(.05,.925,'The same free fraction can give different tick counts',weight='bold',fontsize=18)
fig.text(.05,.855,'Two of three units or four of six are free. Only the order of the offers changes.',color=slate,fontsize=12)
fig.text(.055,.77,'Pool size at each opportunity',weight='bold')
fig.text(.72,.77,'Counts after 24 offers',weight='bold')
fig.text(.725,.707,'Raw units',weight='bold',color=rust)
fig.text(.86,.707,'Fraction',weight='bold',color=blue)
for j,(p,label) in enumerate([((3,6),'Small first'),((6,3),'Large first'),((3,3,3,6,6,6),'Groups of three')]):
    y=.596-.153*j
    qs=p*(24//len(p))
    x=z=total=frac=0
    for i,q in enumerate(qs):
        h=.077 if q==6 else .0385
        fig.add_artist(plt.Rectangle((.232+.0182*i,y-.0385),.0146,h,fc=slate,ec='none'))
        c,x=pulse(q,2*q//3,x)
        f,z=pulse(3,2,z)
        total+=c
        frac+=f
    fig.text(.055,y,label,va='center')
    for xpos,v,color in [(.774,total,rust),(.90,frac,blue)]:
        fig.text(xpos,y,str(v),va='center',ha='center',color=color,weight='bold',fontsize=20)
fig.text(.05,.151,'Raw units',color=rust,weight='bold')
fig.text(.181,.151,'Carry the unfinished amount, even when the pool changes size.')
fig.text(.05,.085,'Fraction',color=blue,weight='bold')
fig.text(.181,.085,'Carry how much of the tick is already complete.')
fig.savefig('carry.svg',metadata={'Date':None})
fig.savefig('carry.png',dpi=100)
