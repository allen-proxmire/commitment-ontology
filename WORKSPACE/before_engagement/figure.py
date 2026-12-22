"""Plot the actual free stock, and B's carry before and after its sample."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
from setup_pair import trial
from window import samples

plt.rcParams.update({'font.size':11,'svg.hashsalt':'before_engagement','svg.fonttype':'none',
                     'text.color':'#18344d','axes.labelcolor':'#18344d',
                     'xtick.color':'#37566d','ytick.color':'#37566d'})
teal,rust,ink='#006b70','#b34219','#18344d'
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.4),gridspec_kw={'width_ratios':[1.23,1]})
fig.subplots_adjust(top=.74,bottom=.21,left=.075,right=.975,wspace=.25)
fig.text(.05,.895,'The supply difference ends before the clock difference does',fontsize=17,weight='bold')
for ax in (a,b):
    ax.spines[:].set_visible(False)
    ax.grid(axis='y',color='#dbe5e9')
    ax.tick_params(length=0,pad=6)
    ax.set_axisbelow(True)
a.set_title('Free stock on the left',weight='bold',loc='left',pad=14)
b.set_title('B’s progress before spending',weight='bold',loc='left',pad=14)
a.axvspan(63/11,70/11,color='#e4f2f0')
a.axvline(68/11,color=ink,ls=':',lw=1.7)
for d,col,text in [(82,teal,'Early payment'),(81,rust,'Late payment')]:
    y=trial(d)
    x=[5.36]+[z[0] for z in y['log'] if 5.36<=z[0]<=7.1]+[7.1]
    v=[.15]+[z[2] for z in y['log'] if 5.36<=z[0]<=7.1]+[.65]
    a.step(x,v,where='post',color=col,lw=3,ls='-' if d==82 else '--',label=text)
    a.plot(68/11,samples(y)[3][2],'o',color=col,ms=8)
    z=[e[12] for e in samples(y)[2:]]
    b.plot([3,4,5],z,marker='o',lw=2.5,color=col,ls='-' if d==82 else '--')
    for k in [4,5]:
        b.text(k,z[k-3]+(.072 if d==82 else -.13),f'{z[k-3]:.3f}',ha='center',color=col,weight='bold')
a.text(68/11,.82,'B samples here',ha='center',fontsize=10)
a.set(ylim=(0,.95),yticks=[.15,.4,.65],xlim=(5.36,7.1),xticks=[5.5,6,6.5,7],xlabel='Model time')
a.legend(loc='lower right',bbox_to_anchor=(1,.04),frameon=False,fontsize=10)
b.axhline(1,color=ink,ls=':',lw=1.5)
b.text(2.91,1.045,'One unit needed',fontsize=10)
b.set(ylim=(0,1.32),yticks=[0,.5,1],xlim=(2.9,5.24),xticks=[3,4,5],xlabel='Beat of clock B')
fig.text(.05,.035,'Both runs receive two units at time 7.7. B sees 1.15 units in both runs at its fifth beat. The earlier sample decides whether B can pay.',fontsize=10)
fig.savefig('window.svg',metadata={'Date':None})
path=Path('window.svg')
path.write_text(''.join(line.rstrip()+'\n' for line in path.read_text().splitlines()))
