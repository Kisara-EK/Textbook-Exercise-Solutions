from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,'pdf.fonttype':42})
fig=plt.figure(figsize=(10.5,3.6),layout='constrained')
ax=fig.add_subplot(131)
ax.plot([0,1,1,0,0],[0,0,1,1,0],color='#4c5968',lw=1.4)
ax.plot([0,1],[0,1],color='#b33737',lw=2.4)
ax.text(.45,.58,r'$\Delta$',color='#b33737',fontsize=14)
ax.set(xlim=(-.12,1.12),ylim=(-.12,1.12),aspect='equal',xticks=[0,1],yticks=[0,1],title=r'(a) $[0,1]\times[0,1]$')
for s in ax.spines.values():s.set_visible(False)
ax=fig.add_subplot(132)
ax.axhline(0,color='#89919a',ls='--',lw=.8)
ax.axvline(0,color='#89919a',ls='--',lw=.8)
ax.plot([-1.2,1.2],[-1.2,1.2],color='#b33737',lw=2.4)
ax.text(.38,.58,r'$\Delta$',color='#b33737',fontsize=14)
ax.set(xlim=(-1.2,1.2),ylim=(-1.2,1.2),aspect='equal',xticks=[],yticks=[],title=r'(b) $\mathbb{R}\times\mathbb{R}$')
for s in ax.spines.values():s.set_visible(False)
ax=fig.add_subplot(133,projection='3d')
u,v=np.meshgrid(np.linspace(0,2*np.pi,80),np.linspace(0,2*np.pi,35))
R,r=2,.65
ax.plot_surface((R+r*np.cos(v))*np.cos(u),(R+r*np.cos(v))*np.sin(u),r*np.sin(v),color='#a1b7c7',alpha=.18,linewidth=0,shade=True)
t=np.linspace(0,2*np.pi,600)
ax.plot((R+r*np.cos(t))*np.cos(t),(R+r*np.cos(t))*np.sin(t),r*np.sin(t),color='#b33737',lw=2.4,zorder=50)
ax.plot_wireframe((R+r*np.cos(v))*np.cos(u),(R+r*np.cos(v))*np.sin(u),r*np.sin(v),rstride=5,cstride=9,color='#6b8294',alpha=.3,linewidth=.45)
ax.set_title(r'(e) $S^1\times S^1$',pad=6)
ax.view_init(elev=56,azim=-52)
ax.set_box_aspect([2*(R+r),2*(R+r),2*r]);ax.set_axis_off()
fig.savefig(root/'figures/cartesian_diagonals.pdf',bbox_inches='tight')
fig.savefig(root/'figures/cartesian_diagonals.png',dpi=160,bbox_inches='tight')
