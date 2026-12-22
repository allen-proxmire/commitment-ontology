"""Display the two pulse controls and the exact time needed at high stock."""
from anchor import trial,F
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'return','font.family':'DejaVu Sans'})
ink='#16354A';gray='#435F73';teal='#006D61';rust='#A34019'
fig=plt.figure(figsize=(10.4,5.45))
def word(x,y,s,n=11,c=ink,b=False,ha='left'):
    fig.text(x,y,s,fontsize=n,color=c,fontweight='bold' if b else 'normal',va='center',ha=ha)
word(.043,.93,'What starts the second delivery?',18,b=True)
word(.043,.85,'The short and long first routes are tested separately. The next unit stays available for 1.143 time units.',11,gray)
ax=fig.add_axes([.34,.233,.603,.48])
ax.set_xlim(0,2.38);ax.set_ylim(-.6,7.8)
ax.spines[:].set_visible(False)
ax.set_yticks([])
ax.set_xticks([0,.5,1,1.5,2])
ax.tick_params(length=0,labelsize=10,colors=gray)
ax.axvspan(0,8/7,color='#E2F2EE')
ax.axvline(8/7,color=teal,ls='--',lw=1.2)
word(.34+.603*8/7/2.38,.745,'Unit leaves',10,teal,True,'center')
for i,(n,anchor,title,sub) in enumerate([(1,'return','Whole beats','Return starts the route'),(None,'return','Exact crossing','Return starts the route'),(None,'prior','Exact crossing','Route already underway')]):
    y=6.55-2.93*i
    yf=.233+.48*(y+.6)/8.4
    word(.042,yf+.021,title,11,ink,True)
    word(.042,yf-.023,sub,9.4,gray)
    for j,l in enumerate([32,33]):
        _,_,needs,ok=trial(l,n,anchor)
        q=y+.42-.84*j
        c=teal if ok else rust
        ax.text(-.075,q,['Short','Long'][j],ha='right',va='center',fontsize=10,color=gray)
        ax.barh(q,float(needs),height=.58,color=c)
        ax.text(float(needs)+(-.26 if ok else .035),q,'Takes' if ok else 'Misses',color='white' if ok else c,fontsize=10,weight='bold',va='center')
word(.641,.145,'Time needed after the second unit arrives',10,gray,True,'center')
word(.043,.063,'An earlier launch can preserve a timing difference even when the receiver keeps no leftover progress.',10.5,ink,True)
fig.savefig('pulse.svg',metadata={'Date':None})
