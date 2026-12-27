import sys,numpy as np; sys.path.insert(0,'/home/claude/r'); from pv import *; import SimpleITK as sitk; from scipy import ndimage as nd; import cv2
T=np.load('seg/tof_z.npy').astype(np.float32); R=.4; t=nd.zoom(T,.25/R,order=1); print(t.shape); np.save('seg/tof04.npy',t)
z=np.load('seg/brain_0559_06.npz'); L=sitk.GetImageFromArray(z['L']); L.SetSpacing((.6,)*3); V=sitk.GetImageFromArray(z['v']); V.SetSpacing((.6,)*3)
tf=sitk.ReadTransform('seg/tof2t1.tfm'); F=sitk.GetImageFromArray(t); F.SetSpacing((R,)*3)      # the transform was found with 1 mm voxels: index = mm
l=sitk.GetArrayFromImage(sitk.Resample(L,F,tf,sitk.sitkNearestNeighbor)); np.save('seg/tof_lab.npy',l)
br=nd.binary_dilation(nd.binary_fill_holes(nd.binary_closing(l>0,iterations=6)),iterations=5); zz=np.arange(t.shape[0]); 
bg=nd.uniform_filter(nd.median_filter(t[::3,::3,::3],7),3); bg=nd.zoom(bg,np.array(t.shape)/np.array(bg.shape),order=1); r=t/np.maximum(bg,25)
# the carotid arteries below the brain: a box in the middle
Y,X=np.mgrid[:t.shape[1],:t.shape[2]]; m=(r>1.75)&(t>120); c,k=nd.label(m,np.ones((3,3,3))); 
inn=br.copy(); mid=(np.abs(X-t.shape[2]/2)<62)&(np.abs(Y-t.shape[1]*.42)<70); inn|=mid[None]
m&=inn; c,k=nd.label(m,np.ones((3,3,3))); s=nd.sum(m,c,range(1,k+1)); print(np.sort(s)[-12:]); m=np.isin(c,[i+1 for i in np.argsort(s)[-6:] if s[i]>1500]); np.save('seg/tof_v.npy',m); print(m.sum())
def mip(ax):
    d=np.where(m,t,0).max(ax); d=np.clip(d/900*255,0,255).astype('u1'); return d
A=mip(0); cv2.imwrite('/tmp/t0.png',cv2.resize(A,None,fx=2.4,fy=2.4)); 
for i,ax in ((1,1),(2,2)): cv2.imwrite(f'/tmp/t{i}.png',cv2.resize(mip(ax),None,fx=2.4,fy=2.4))
