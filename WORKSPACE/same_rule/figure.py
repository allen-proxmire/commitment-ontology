"""Build the figure from the recorded paid simulations and audited boundaries."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from release import feasible

rows=[s.split() for s in Path('stress.txt').read_text().split('closed pair with')[1].splitlines()[1:]]
x=[float(r[0])/10000 for r in rows[::2]]
a=[int(r[3]) for r in rows[::2]]
b=[int(r[3]) for r in rows[1::2]]
assert len(x)==len(a)==len(b)==6 and x[1]==5 and (a[1],b[1])==(13,295)
ink='#1e3549'
red='#b44a1e'
teal='#00786b'
plt.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'local-relay',
                     'font.size':11,'text.color':ink,'axes.labelcolor':ink,
                     'ytick.color':ink,'xtick.color':ink})
fig,(l,r)=plt.subplots(1,2,figsize=(12,5.2))
fig.subplots_adjust(left=.067,right=.965,top=.72,wspace=.42,bottom=.20)
fig.text(.055,.89,'When can a second try keep the relation alive?',size=20,weight='bold')
for ax in (l,r):
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.set_axisbelow(True)
    ax.tick_params(length=0,pad=7)
l.set_title('Closed runs reaching 18 trips out of 300',loc='left',size=12,pad=17,weight='bold')
l.grid(axis='y',color='#d6e1e6')
l.set(xlim=(0,16),xticks=[.5,5,7,10,15],ylim=(-8,315),yticks=[0,100,200,300],
      xlabel='Maximum travel variation (%)')
for y,c,mark in ((a,red,'s'),(b,teal,'o')):
    l.plot(x[:4]+x[5:],y[:4]+y[5:],color=c,lw=2.6,marker=mark,ms=6)
l.annotate('295 with a paid retry',(5,295),(3.8,185),color=teal,weight='bold',
           arrowprops=dict(arrowstyle='-',color=teal))
l.annotate('13 with one try',(5,13),(6.3,83),color=red,weight='bold',
           arrowprops=dict(arrowstyle='-',color=red))
r.set_title('Latest usable return of 0.99 before trip 18',loc='left',size=12,pad=17,weight='bold')
r.set(xlim=(12.045,12.42),ylim=(-.55,2.55),yticks=[],xticks=[12.06,12.16,12.26,12.36],
      xlabel='Time in crossings')
r.axvline(12.36,color=ink,ls=':',lw=1.3)
for k,(label,end,rule) in enumerate([
    ('Immediate use',1236,lambda t:t),('React after 0.02',1234,lambda t:t+2),
    ('Fixed attempt',1208,lambda t:1208)]):
    assert feasible(end,rule(end),0) and not feasible(end+1,rule(end+1),0)
    r.plot([12.06,end/100],[k,k],lw=8,color=teal,solid_capstyle='butt')
    r.text(12.06,k+.19,label,weight='bold')
    r.text(end/100+.006,k,f'{end/100:.2f}',va='center',color=teal,weight='bold',bbox=dict(facecolor='white',edgecolor='none',pad=.6))
fig.text(.055,.045,'Left • 0.001 per cue or retry, clocks off by ±0.1%.     Right • Fixed 17-trip history, no cue fee, last landing at 12.36.',size=10)
fig.savefig('results.svg',metadata={'Date':None})
if '--preview' in sys.argv:
    fig.savefig('preview.png',dpi=100)
