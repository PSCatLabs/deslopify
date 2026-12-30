"""How far did the painting move the drawing? Compares the trunk edges of two pictures, in the rows
between the lantern and the ground, in pixels of the 1024 x 1536 layout.
   python3 measure_drift.py layout.png painting.jpg      (needs Pillow and numpy)"""
import sys
from PIL import Image
import numpy as np
L,P=[np.asarray(Image.open(f).convert("RGB").resize((1024,1536))).astype(int) for f in sys.argv[1:3]]
def edges(a,y):
    # warm = trunk (r>=b+2), cool = gap; smooth over 5px; dark marks -> None
    r=a[y-2:y+3].mean(0); w=(r[:,0]-r[:,2]); w=np.convolve(w,np.ones(3)/3,'same'); return r,w
# threshold halfway between trunk and gap medians
def thr(a):
    b=a[720:1200]; t=(b[:,500:530,0]-b[:,500:530,2]); g=(b[:,430:480,0]-b[:,430:480,2]); return (np.median(t)+np.median(g))/2
tl,tp=thr(L),thr(P); d=[]
for y in range(720,1220,2):
    rl,wl=edges(L,y); rp,wp=edges(P,y)
    s=wl>tl; ex=[x for x in range(6,1018) if s[x]!=s[x-1]]
    for x in ex:
        if rl[max(0,x-8):x+9].min()<120 or rp[max(0,x-8):x+9].min()<130: continue
        sp=wp>tp; c=[q for q in range(max(1,x-25),min(1023,x+26)) if sp[q]!=sp[q-1] and sp[q]==s[x]]
        if c: d.append((x,min(c,key=lambda q:abs(q-x))-x))
        else: d.append((x,99))
v=np.array([q for _,q in d]); ok=v[v!=99]
print("edge samples",len(v),"missing",(v==99).sum(),"mean abs px",abs(ok).mean().round(2),"p95",np.percentile(abs(ok),95),"max",abs(ok).max(),"bias",ok.mean().round(2))
# lantern red blob bbox/centroid
for n,a in(("layout",L),("painting",P)):
    m=(a[...,0]>190)&(a[...,1]<110)&(a[...,2]<80); y,x=np.nonzero(m); print(n,"lantern",x.min(),x.max(),y.min(),y.max(),"centroid",x.mean().round(1),y.mean().round(1))
