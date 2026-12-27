import sys; sys.path.insert(0,'/home/claude/r'); from mk import *; import nibabel as nib; from scipy import ndimage as nd; from skimage.segmentation import watershed
f=lambda n:np.asanyarray(nib.as_closest_canonical(nib.load(f'src/hv/p27{n}.nii.gz')).dataobj)[::-1,::-1,::-1].transpose(2,1,0)
a=f('').astype(np.float32); m=f('_seg').astype(np.uint8); zz,yy,xx=np.where(m>0); print(a.shape,zz.min(),zz.max(),yy.min(),yy.max(),xx.min(),xx.max())
b=a.max(0)>np.percentile(a,80); s=(slice(max(zz.min()-12,0),zz.max()+14),slice(130,470),slice(0,160)); a,m=a[s],m[s]
sp=(1.1,.703125,.703125); g=nd.gaussian_filter(a,(1,1,.6)); bl=np.median(a[m==1]); lu=np.percentile(a,30); print("blood",bl,"lung",lu, a.shape)
smp=(.703,.703,1.1); dL=nd.distance_transform_edt(m!=1,sampling=smp); pool=m>0
cand=(~pool)&(g>bl*.16)&(g<bl*.62)&(dL<10.5)
# only around the ventricle: away from the atria, aorta and pulmonary trunk
dA=nd.distance_transform_edt(~np.isin(m,(3,4,5,6,7)),sampling=smp); cand&=(dA>3.5)
cand|=(~pool)&(dL<2.2)&(dA>4)
cand=nd.binary_opening(cand,iterations=3); l,n=nd.label(cand); c=np.bincount(l.ravel()); c[0]=0; my=l==c.argmax(); my=nd.binary_closing(my,iterations=2)&~pool; my=nd.binary_dilation(my,iterations=1)&cand|my; print('myo ml',my.sum()*np.prod(smp)/1000,'LV',(m==1).sum()*np.prod(smp)/1000)
N=[('Left ventricle','heart',1,'#ff5d6c'),('Right ventricle','heart',2,'#4d82f0'),('Left atrium','heart',3,'#ffb347'),('Right atrium','heart',4,'#39c0e0'),('Aorta','artery',5,'#ff3b3b'),('Pulmonary trunk and arteries','artery',6,'#8f7cf7'),('Superior vena cava','vein',7,'#3f6fe8'),('Inferior vena cava','vein',8,'#2f9fe8')]
E=[(n,gk,m==i,c) for n,gk,i,c in N]+[('Myocardium of left ventricle','heart',my,'#d98a7a')]
np.savez_compressed('seg/heart.npz',a=a.astype(np.int16),m=m,my=my)
hi=np.percentile(a[m>0],98); V=(np.clip(a/hi,0,1)**.8*255).astype(np.uint8)
save('hvsmr27','mr',V,sp,E,'heart','ax',dict(image_id='pat27',age=17,gender='',pathology='no_pathology',magnetic_field_strength='1.5',slice_thickness='1.1'),dict(seq='bssfp',stations=1,src='hvsmr',pts=[]))
from ov import ov; n=a.shape[0]; ov('mr_hvsmr27',[('ax',int(n*q)) for q in (.12,.25,.35,.45,.55,.65,.75,.85)]+[('cor',130),('cor',170),("sag",70),("sag",105)],'/tmp/ov.png:4',W=480)
