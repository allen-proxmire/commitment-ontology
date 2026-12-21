"""Run after the text outputs, from this directory."""
import sys
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({'svg.hashsalt':'co-flow-curvature','svg.fonttype':'none',
                     'font.size':10,'axes.spines.right':False,'axes.spines.top':False,
                     'axes.edgecolor':'#adbaca','text.color':'#192c40','axes.labelcolor':'#192c40',
                     'xtick.color':'#455566','ytick.color':'#455566'})
fig,(a,b)=plt.subplots(1,2,figsize=(11.2,4.45))
fig.subplots_adjust(left=.078,right=.97,bottom=.22,top=.75,wspace=.32)
fig.text(.024,.91,'What can the flow tell us about distance?',fontsize=17,weight='bold')
a.set_title('Matter added to a regular network',loc='left',weight='bold',pad=14)
s,p,w,v=np.loadtxt('matter.txt',skiprows=3).T
for z,c,m,label in [(v,'#b14319','^','Optical weight supplied'),(w,'#137468','s','Spatial weight supplied'),
                    (p,'#165b99','o','Unchanged links')]:
    a.plot(s,100*(z-1),marker=m,color=c,lw=2)
    a.text(4.23,100*(z[-1]-1),label,va='center',color=c,fontsize=9)
a.set(xlim=(.7,8.5),ylim=(-1,12),xticks=s,xlabel='Smoothing scale',ylabel='Change in inferred length (%)')
b.set_title('Distance errors on irregular networks',loc='left',weight='bold',pad=14)
near=np.array([float(l.split()[-1]) for l in Path('finite.txt').read_text().splitlines()
               if l.startswith('cloud') and 'radius 12 ' in l])
far=np.loadtxt('farther.txt',skiprows=1)[:,3]
x=np.arange(1,6)
b.bar(x-.19,100*near,.38,color='#165b99',label='Original probes')
b.bar(x+.19,100*far,.38,color='#bd591c',label='More distant probes')
b.set(xlabel='Random network',xticks=x,ylim=(0,62),ylabel='Relative RMS error (%)')
b.legend(ncol=2,frameon=False,loc='upper center',fontsize=9)
fig.text(.025,.04,'Left   Only the assumed weights produced stretching.     Right   A single reference length sets the scale in each comparison.',fontsize=9.5)
fig.savefig('distance.svg',metadata={'Date':None})
if '--png' in sys.argv:
    fig.savefig('distance.png',dpi=108)
