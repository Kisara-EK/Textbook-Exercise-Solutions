from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root=Path(__file__).resolve().parents[1]
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,'pdf.fonttype':42})
q=np.arange(1,13)
fig,axes=plt.subplots(1,2,figsize=(9.2,3.6),layout='constrained')
ax=axes[0]
y=q.astype(float)**(1/q)
ax.plot(q,y,'o',ms=4,color='#355d82')
ax.plot(3,3**(1/3),'o',ms=7,color='#a83636')
ax.annotate('maximum at q = 3',xy=(3,3**(1/3)),xytext=(4.1,1.47),arrowprops={'arrowstyle':'->','color':'#a83636'},color='#a83636',fontsize=9)
ax.set(xlabel='Base q (integer)',ylabel=r'$f(q)^{1/n}=q^{1/q}$',xticks=[1,2,3,4,6,8,10,12],ylim=(.97,1.51),title='Idealized efficiency')
ax.grid(axis='y',alpha=.18)
ax=axes[1]
q2=np.arange(2,13);counts=np.array([int(k)**(20//int(k)) for k in q2])
colors=['#a83636' if k in [2,4] else '#6c91ad' for k in q2]
ax.bar(q2,counts,color=colors,width=.7)
ax.text(2,1050,'1024',ha='center',fontsize=9,color='#a83636')
ax.text(4,1050,'1024',ha='center',fontsize=9,color='#a83636')
ax.text(3,755,'729',ha='center',fontsize=9)
ax.set(xlabel='Base q (integer)',ylabel=r'$q^{\lfloor20/q\rfloor}$',xticks=q2,ylim=(0,1170),title='20 symbols; whole ranks only')
ax.grid(axis='y',alpha=.18)
for a in axes:
 a.spines['top'].set_visible(False);a.spines['right'].set_visible(False)
fig.savefig(root/'figures/radix_efficiency.pdf',bbox_inches='tight')
fig.savefig(root/'figures/radix_efficiency.png',dpi=150,bbox_inches='tight')
