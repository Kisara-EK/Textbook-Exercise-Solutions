"""Reproduce the new vector figures. Requires numpy and matplotlib."""
from pathlib import Path
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
OUT=Path(__file__).resolve().parent/'figures';OUT.mkdir(exist_ok=True)
blue='#175a86';orange='#bf622c'
def save(fig,name):
 fig.savefig(OUT/name,bbox_inches='tight');plt.close(fig)
fig,ax=plt.subplots(1,2,figsize=(10,3.3),layout='constrained')
x=np.linspace(.20,np.pi/2-.005,600);ax[0].plot(x,np.log(np.sin(x))/np.log(np.cos(x)),color=blue)
ax[0].set(xlim=(0,np.pi/2),ylim=(0,8),xlabel='$x$',ylabel='$u(x)$',title='M1.13(a): one periodic branch')
ax[0].set_xticks([0,np.pi/4,np.pi/2],['0',r'$\pi/4$',r'$\pi/2$']);ax[0].plot([np.pi/4],[1],'o',color=orange)
for lo,hi in [(-7,-1.002),(-.998,.998),(1.002,7)]:
 x=np.linspace(lo,hi,700);ax[1].plot(x,np.arctan(x**3/((1-x)*(1+x)**2)),color=blue)
ax[1].axhline(-np.pi/4,ls='--',color='gray',lw=.8);ax[1].axvline(1,ls=':',color='gray')
ax[1].plot([-1],[-np.pi/2],marker='o',mfc='white',mec=blue);ax[1].plot([3],[-np.arctan(27/32)],'o',color=orange)
ax[1].set(xlim=(-7,7),ylim=(-1.72,1.72),xlabel='$x$',ylabel='$v(x)$',title='M1.13(b): principal arctangent')
ax[1].set_yticks([-np.pi/2,-np.pi/4,0,np.pi/2],[r'$-\pi/2$',r'$-\pi/4$','0',r'$\pi/2$']);save(fig,'midterm_graphs.pdf')
fig,ax=plt.subplots(figsize=(6.5,2.8),layout='constrained');x=np.linspace(-3,3,500);ax.plot(x,[math.erf(t) for t in x],color=blue)
for y in [-1,1]:ax.axhline(y,ls='--',color='gray',lw=.8)
ax.axhline(0,color='gray',lw=.6);ax.axvline(0,color='gray',lw=.6);ax.set(xlabel='$x$',ylabel=r'$\operatorname{erf}(x)$',ylim=(-1.2,1.2));save(fig,'erf.pdf')
fig,ax=plt.subplots(figsize=(5,4),layout='constrained');t=np.linspace(0,2*np.pi,500);ax.plot(np.cos(t),np.sin(t),color=blue,label='$x^2+y^2=1$',lw=2)
for k in [-.5,-.25,.25,.5]:
 for s in [-1,1]:
  x=s*np.linspace(.2,1.35,300);ax.plot(x,k/x,color=orange,alpha=.7,lw=1)
for x,y in [(1,1),(-1,-1),(1,-1),(-1,1)]:ax.plot(x/np.sqrt(2),y/np.sqrt(2),'o',color=orange)
ax.axhline(0,color='gray',lw=.6);ax.axvline(0,color='gray',lw=.6);ax.set(xlim=(-1.4,1.4),ylim=(-1.4,1.4),xlabel='$x$',ylabel='$y$',aspect='equal',title=r'$xy=k$, $k=\pm1/4,\,\pm1/2$');ax.legend(loc='upper right',fontsize=8);save(fig,'levels.pdf')
fig,ax=plt.subplots(figsize=(6,3.4),layout='constrained');x=np.linspace(-1,2.5,500)
ax.plot(x,x*x,color=blue,label='$f(x)=x^2$');ax.plot(x,2*x,color='gray',ls='--',label='$y=2x$');ax.plot(x,2*x-1,color=orange,label='$y=2x-1$')
ax.annotate('',xy=(1,2),xytext=(1,1),arrowprops={'arrowstyle':'<->','color':'black'});ax.text(1.08,1.55,'$f^*(2)=1$');ax.plot([1],[1],'o',color=orange);ax.set(xlim=(-1,2.4),ylim=(-2,6),xlabel='$x$',ylabel='$y$');ax.legend(fontsize=8,loc='upper left');save(fig,'legendre.pdf')
fig,ax=plt.subplots(1,2,figsize=(10,3),layout='constrained');x=np.linspace(0,4,400);f=lambda x:.3*x*x+.7
ax[0].plot(x,f(x),color=blue,label='$f$');j=np.arange(5);ax[0].plot(j,f(j),'o-',color=orange,label='linear interpolant');ax[0].fill_between(j,0,f(j),color=orange,alpha=.12)
for k in j:ax[0].plot([k,k],[0,f(k)],color=orange,lw=.6)
ax[0].set(xlabel='$x$',ylabel='$y$',title='D.7(a): sum of trapezoid areas');ax[0].legend(fontsize=8)
for k in range(4):
 ax[1].plot([k,k+1],[-.5,.5],color=blue);ax[1].plot(k,-.5,'o',color=blue,ms=4);ax[1].plot(k+1,.5,'o',mfc='white',mec=blue,ms=4)
ax[1].axhline(0,color='gray',lw=.6);ax[1].set(xlabel='$x$',ylabel=r'$\omega_1(x)$',ylim=(-.7,.7),title='D.7(b): periodic sawtooth');save(fig,'euler_maclaurin.pdf')
fig,axs=plt.subplots(2,2,figsize=(8,7),layout='constrained')
for ax,q,title in zip(axs.flat,[.5,-.6,1.25,-1.2],['monotone convergence','alternating convergence','monotone divergence','alternating divergence']):
 n=7 if abs(q)<1 else 5;xs=[q**k for k in range(n+1)];bound=max(1.2,max(abs(t) for t in xs)*1.1)
 lo=-bound if q<0 else -.15;x=np.linspace(lo,bound,200);ax.plot(x,x,color='gray',ls='--',label='$y=x$');ax.plot(x,q*x,color=blue,label='$y=g(x)$')
 xx=[1];yy=[1]
 for k in range(n):xx.extend([xs[k],xs[k+1]]);yy.extend([xs[k+1],xs[k+1]])
 ax.plot(xx,yy,color=orange,lw=1,marker='.',ms=3);ax.set(xlim=(lo,bound),ylim=(lo,bound),aspect='equal',xlabel='$x$',ylabel='$y$',title=f'$q={q}$: {title}')
 ax.legend(loc='upper left',fontsize=7)
save(fig,'cobweb.pdf')
