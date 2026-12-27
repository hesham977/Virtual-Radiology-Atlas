import sys; sys.path.insert(0,'/home/claude/r'); from mk import *; from scipy import ndimage as nd
q=np.load('seg/t1c.npz'); V,L=q['V'].astype(np.float32),q['L'].copy(); mid=134; Z,Y,X=np.indices(L.shape,dtype=np.int16)
for l in np.unique(L)[1:]:                                            # specks away
    a,k=nd.label(L==l); s=nd.sum(L==l,a,range(k+1)); L[(L==l)&(s[a]<.03*s.max())]=0
bs=L==16; up=Z<181+(Y-173)*(-9/29.); dn=Z>224+(Y-190)*(-14/24.)
midb=bs&up; med=bs&dn&~up; pons=bs&~up&~dn
wm=np.isin(L,(2,41)); s=wm&(np.abs(X-mid)<=7)&(Z<152); s=nd.binary_opening(s,np.ones((3,3,3))); a,k=nd.label(s); c=nd.sum(s,a,range(k+1)); cc=a==c.argmax(); print('cc',cc.sum(),np.argwhere(cc).min(0),np.argwhere(cc).max(0))
np.savez_compressed('seg/cc.npz',cc=cc)
B=[('cerebral cortex',3,42,'nerve','#d9a7a0'),('cerebral white matter',2,41,'nerve','#e9e2cf'),('lateral ventricle',4,43,'nerve','#4cc9f0'),('inferior horn of lateral ventricle',5,44,'nerve','#6ea8ff'),('thalamus',10,49,'nerve','#ffd23f'),('caudate nucleus',11,50,'nerve','#ff9f43'),('putamen',12,51,'nerve','#ff6b6b'),('globus pallidus',13,52,'nerve','#ff9cc8'),('hippocampus',17,53,'nerve','#7ae582'),('amygdaloid body',18,54,'nerve','#c58bf0'),('nucleus accumbens',26,58,'nerve','#f78bd0'),('ventral diencephalon (hypothalamus and subthalamus)',28,60,'nerve','#a98f5f'),('cerebellar cortex',8,47,'nerve','#c08f7a'),('cerebellar white matter',7,46,'nerve','#e7d3a8')]
lb=[(f'{s} {n}',g,(L,(l,r)[s=='Right']),c) for n,l,r,g,c in B for s in ('Left','Right')]
lb+=[('Third ventricle','nerve',(L,14),'#2ee6c5'),('Fourth ventricle','nerve',(L,15),'#79c9e0'),('Corpus callosum (middle part)','nerve',cc,'#fff3b0'),('Midbrain','nerve',midb,'#f4a261'),('Pons','nerve',pons,'#e76f51'),('Medulla oblongata','nerve',med,'#9d6bce')]
# .6 -> .7 mm
R=.7; f=.6/R; from scipy.ndimage import zoom; sh=[int(round(k*f)) for k in V.shape]; v=zoom(V,[a/b for a,b in zip(sh,V.shape)],order=1); ix=[np.minimum(((np.arange(a)+.5)/a*b).astype(int),b-1) for a,b in zip(sh,V.shape)]; dn_=lambda m:m[np.ix_(*ix)]
Q=np.zeros(L.shape,np.uint8); 
for i,(n,g,m,c) in enumerate(lb): Q[(m[0]==m[1]) if isinstance(m,tuple) else m]=i+1
Q=dn_(Q); lb=[(n,g,(Q,i+1),c) for i,(n,g,m,c) in enumerate(lb)]
P=[('Superior colliculus',134,190,157),('Inferior colliculus',134,199,168),('Splenium of corpus callosum',134,192,128),('Cerebellar tonsil',134,240,214),('Tentorium cerebelli',134,262,164)]
S=dict(image_id='t1',gender='m',magnetic_field_strength='7',repetition_time='',echo_time='',slice_thickness='0.5')
w=(np.clip(v/150,0,1)*255)
save('t17t','mr',w,(R,R,R),lb,'brain','ax',S,dict(seq='t1_3d',stations=1,src='ds003563',pts=[]))
from ov import ov; m=int(mid*f); ov('mr_t17t',[('sag',m),('sag',m-28),('cor',150),('cor',125),('ax',120),('ax',135),('ax',150),('ax',175)],'/tmp/ov.png:4')
