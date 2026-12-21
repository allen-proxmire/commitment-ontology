"""Plot an opening with strictly moving coverage and compare allocations."""
import sys
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from timers import simulate,WORD
from exchange import search

ink,green,blue,orange,pale='#122e48','#007c71','#356899','#b85028','#e2e6eb'
mpl.rcParams.update({'svg.hashsalt':'first_exchange','svg.fonttype':'none',
                     'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,
                     'ytick.color':ink,'font.size':10})
fig,(a,b)=plt.subplots(1,2,figsize=(12.6,5),gridspec_kw={'width_ratios':[1.4,1]})
fig.subplots_adjust(left=.08,right=.97,top=.76,bottom=.23,wspace=.40)
for ax in (a,b):
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0,pad=6)
    ax.set_axisbelow(True)
    ax.grid(axis='x',color='#dfe6ec')
t,arrivals,_=simulate(17,1,lambda:0.)
for i in range(7):
    shade=green if WORD[i]=='A' else blue
    a.barh(i,1,left=t[i],height=.72,color=shade)
    a.barh(i,.325,left=arrivals[i],height=.72,color=pale)
    a.text(t[i]+.5,i,str(i+1),ha='center',va='center',weight='bold',color='white')
a.set_yticks(range(7),['A to B' if c=='A' else 'B to A' for c in WORD[:7]])
a.invert_yaxis()
a.set_xlabel('Time from the first departure',labelpad=11)
a.set_title('Motion continues as each arrival settles',loc='left',weight='bold',size=14,pad=47)
a.legend(handles=[Patch(color=c,label=l) for c,l in [(green,'A sends'),(blue,'B sends'),(pale,'Processing')]],
         frameon=False,ncol=3,loc='lower left',bbox_to_anchor=(-.02,1.03))
values=[search(k,h,split=x)[0] for k,h,x in [(1,True,300),(2,True,300),(2,True,250),(2,False,250)]]
bars=b.barh(range(4),values,color=[ink,orange,blue,green],height=.6)
b.bar_label(bars,padding=5,weight='bold')
b.set_xlim(0,37)
b.set_yticks(range(4),['3 / 2, held\ninstant','3 / 2, held\ndelayed','Equal, held\ndelayed','Equal, free\ndelayed'])
b.invert_yaxis()
b.set_title('How far can five units go?',loc='left',weight='bold',size=14,pad=47)
b.text(0,1.09,'Held means one unit already held at each end.',transform=b.transAxes,fontsize=9.5)
b.set_xlabel('Maximum continuous crossings',labelpad=11)
fig.text(.08,.04,'Local timers, nominal flights and 0.325 processing time.',color=ink)
fig.text(.599,.04,'Unit flights with no timing error. Delay above 0 and up to 1.',color=ink)
fig.savefig('results.svg',metadata={'Date':None})
if '--preview' in sys.argv:fig.savefig('preview.png',dpi=94)
