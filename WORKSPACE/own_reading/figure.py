"""Matched histories and an identical follow-up, using actual ledger values."""
from carry import history
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
plt.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'own_reading','font.family':'DejaVu Sans'})
fig=plt.figure(figsize=(10,5.25))
ink='#142E45';gray='#455F70';teal='#006C61';red='#A1411B'
def label(x,y,s,n=11,c=ink,b=False,ha='left'):
    fig.text(x,y,s,fontsize=n,color=c,fontweight='bold' if b else 'normal',va='center',ha=ha)
def box(x,y,w,h,c):
    fig.add_artist(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.006,rounding_size=0.009',
                   transform=fig.transFigure,color=c,zorder=-1,lw=0))
label(.04,.925,'A difference the receiver can use later',18,b=True)
label(.04,.847,'Both renew on beat 68. The same delivery reaches each on beat 102. Renewal requires 108.',11,gray)
for x,s in [(.14,'Earlier delivery'),(.33,'Left over'),(.53,'Before arrival'),(.726,'After adding 7'),(.895,'Result')]:
    label(x,.723,s,10,gray,True,'center')
for pos,d,c,fill in [(0,1,teal,'#E6F4F1'),(1,2,red,'#FCF0E8')]:
    rows,arr,pay,_,_=history(d,0)
    y=.587-pos*.201
    box(.04,y-.077,.92,.154,fill)
    x=rows[101].xb
    for loc,s in [(.14,'Beat '+str(arr[1])),(.33,str(rows[68].xb)),(.53,str(x)),(.726,str(x+7)),(.895,'Renews' if x+7>=108 else 'Waits')]:
        label(loc,y,s,14,c,True,'center')
    for loc in [.43,.63,.812]:label(loc,y,'→',15,gray,False,'center')
label(.04,.208,'Where was the difference?',12,ink,True)
label(.04,.127,'From beat 68 through 101, only the receiver’s unfinished progress differed in the model.',11,gray)
label(.04,.066,'Swapping that one value reversed which receiver renewed on beat 102.',11,gray)
fig.savefig('progress.svg',metadata={'Date':None})
