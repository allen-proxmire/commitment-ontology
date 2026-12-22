"""The receiver crosses the threshold after the sender has converged."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from receive import run,A,B
plt.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'passed','font.family':'DejaVu Sans'})
fig=plt.figure(figsize=(10,5.55))
ink='#15374A'
muted='#446176'
teal='#007366'
rust='#AE4018'
def put(x,y,s,size=11,c=ink,b=False):
    fig.text(x,y,s,fontsize=size,color=c,fontweight='bold' if b else 'normal',va='center')
put(.046,.925,'A difference of one beat reaches the second particle',16,b=True)
put(.046,.839,'Both particles draw on the same supply. The receiver needs 60 steps to renew.',11,muted)
ax=fig.add_axes([.105,.249,.7,.49])
ax.set(xlim=(13.8,16.18),ylim=(49.5,62.9),xticks=[14,15,16],yticks=[51,53,55,57,60])
ax.tick_params(length=0,pad=8,labelsize=10,colors=muted)
ax.spines[:].set_visible(False)
ax.axhline(60,color=muted,ls='--',lw=1.1)
ax.text(13.94,60.63,'Renewal threshold',color=muted,size=10)
ax.axvline(15,color='#CCD9DE',lw=1.1,zorder=0)
for word,c,s in [(A,teal,'Renews'),(B,rust,'Waits')]:
    q=run(word)
    y=[r[2][1]+60*r[3][1] for r in q[13:]]
    ax.plot([14,15,16],y,'o-',lw=2.8,color=c,ms=8)
    ax.text(16.08,y[-1],f'{y[-1]}  {s}',size=11,color=c,weight='bold',va='center',clip_on=False)
    ax.text(15.0,y[1]+(1.3 if word==A else -1.3),str(y[1]),color=c,size=11,weight='bold',ha='center')
ax.scatter([14],[51],color=ink,s=59,zorder=5)
ax.text(13.93,51.87,'51',color=ink,size=11,weight='bold')
put(.052,.181,'Beat',10,muted,True)
put(.165,.127,'Sender renewed on beat 15',10.8,teal,True)
put(.53,.127,'Sender renewed on beat 14',10.8,rust,True)
put(.052,.054,'At the end of beat 15 the sender and all supplies agree. Both receivers gain six steps on beat 16.',10,ink)
fig.savefig('receiver.svg',metadata={'Date':None})
