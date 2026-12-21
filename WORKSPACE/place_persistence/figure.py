"""Local schematic above start-time tests. Blue lines are older contacts."""
from pathlib import Path
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from replace import replace,cube,U

mpl.rcParams.update({'svg.hashsalt':'place-persistence','svg.fonttype':'none',
                     'font.family':'DejaVu Sans','font.size':11,'text.color':'#142e41',
                     'axes.labelcolor':'#344b5f','xtick.color':'#344b5f','ytick.color':'#344b5f'})
navy,teal,gold='#365a82','#007468','#ba562d'
data=replace(cube(8),5*U,U,'links',True,True)[3]
assert data[2][3:5]==(4,4) and data[-1][4]==6
fig=plt.figure(figsize=(11,7.2))
fig.text(.05,.933,'Can a new place take over six relationships?',size=19,weight='bold')
fig.text(.05,.877,'Trial with five units per place and at most one unit transferred per step. Each gray dot is a neighbor.')
for n,(title,sub) in enumerate([('Before transfer','Old place holds 5.00'),('After three switches','Old holds 2.00  /  New holds 2.87'),('After seven steps','New place holds 4.70')]):
    ax=fig.add_axes([.04+.315*n,.536,.29,.283])
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set(xlim=(-1.5,1.5),ylim=(-1.25,1.25))
    angles=np.radians([60,0,-60,120,180,240])
    for i,theta in enumerate(angles):
        x,y=1.3*np.cos(theta),1.08*np.sin(theta)
        new=n==2 or (n==1 and i<3)
        source=(.43 if new else -.43) if n==1 else 0
        ax.plot([x,source],[y,0],color=teal if new else navy,lw=2.1)
        ax.scatter(x,y,s=160,color='#c9d6df',zorder=4)
    if n==1:
        ax.plot([-.43,.43],[0,0],color=gold,lw=3)
    for label,x,color in ([('Old',0,navy)] if n==0 else [('New',0,teal)] if n==2 else [('Old',-.43,navy),('New',.43,teal)]):
        ax.scatter(x,0,s=1200,color=color,zorder=5)
        ax.text(x,0,label,color='white',fontsize=10,ha='center',va='center',weight='bold',zorder=6)
    ax.set_title(title,fontsize=12,weight='bold')
    fig.text(.185+.315*n,.508,sub,ha='center',fontsize=10)
fig.text(.05,.415,'How long can the old place wait before starting?',size=15,weight='bold')
fig.text(.05,.368,'Latest successful start after paid rounds. The original six links alone can last through round 66.')
summary={}
for row in Path('replace.txt').read_text().splitlines():
    if row.startswith('side rule rate transfer-at-switch last-start 8'):
        _,rule,rate,swap,last=row.split()[-5:]
        summary[rule,rate,swap]=int(last)
ax=fig.add_axes([.285,.126,.65,.195])
labels=['Link costs only','Link and place costs']
for j,(swap,color) in enumerate([('True',teal),('False',navy)]):
    for i,rule in enumerate(['links','mixed']):
        value=summary[rule,'1.0',swap]
        y=1-i+.16*(1-2*j)
        ax.barh(y,value,height=.25,color=color)
        ax.text(value+.7,y,str(value),va='center',weight='bold',color=color)
ax.set(xlim=(0,66),yticks=[0,1],yticklabels=labels[::-1],xticks=[0,10,20,30,40,50,60,66])
ax.tick_params(length=0,pad=7)
ax.spines[:].set_visible(False)
ax.grid(axis='x',color='#e3e8eb')
ax.set_axisbelow(True)
fig.text(.073,.034,'Switch contacts directly',color=teal,weight='bold')
fig.text(.4,.034,'Require both contacts to be funded at the switch',color=navy,weight='bold')
fig.savefig('takeover.svg',metadata={'Date':None})
