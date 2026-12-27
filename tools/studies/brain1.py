import sys,numpy as np,time; sys.path.insert(0,'/home/claude/r'); sys.path.insert(0,'/home/claude/ss')
from pv import *; import SimpleITK as sitk; from scipy.ndimage import zoom; from net import seg,LB
sitk.ProcessObject.SetGlobalDefaultNumberOfThreads(2)
S=sys.argv[1]; n=load(f'src/t1_{S}.nii.gz'); a=np.asanyarray(n.dataobj).astype(np.float32).clip(0); sp=np.array(n.header.get_zooms()[:3],float)
V=a.transpose(2,1,0)[::-1,::-1,::-1].copy(); s=sp[::-1]                                         # z down, y back, x to the left
I=sitk.GetImageFromArray(V); I.SetSpacing(tuple(float(v) for v in sp)); t=time.time(); L=sitk.Shrink(I,[5]*3); m=sitk.OtsuThreshold(L,0,1,200); N=sitk.N4BiasFieldCorrectionImageFilter(); N.SetMaximumNumberOfIterations([40]*4); N.SetConvergenceThreshold(1e-4); N.Execute(L,m); f=sitk.Exp(N.GetLogBiasFieldAsImage(I)); V=V/np.maximum(sitk.GetArrayFromImage(f),.05); print('n4',time.time()-t,flush=True)
V1=zoom(V,s/1.,order=1); d=[int(np.ceil(k/16)*16) for k in V1.shape]; d=[min(q,p) for q,p in zip(d,(224,240,176))]; print(V1.shape,d); 
o=[max(0,(k-q)//2) for k,q in zip(V1.shape,d)]; o[0]=0; X=V1[o[0]:o[0]+d[0],o[1]:o[1]+d[1],o[2]:o[2]+d[2]]; pad=[(0,q-k) for q,k in zip(d,X.shape)]; X=np.pad(X,pad); P=seg(X); print(P.shape,time.time()-t,flush=True); lab=np.array(LB)[P.argmax(0)]; print({int(k):int((lab==k).sum()) for k in np.unique(lab)})
np.savez_compressed(f'seg/brain_{S}.npz',V=(V/np.percentile(V,99.9)*255).clip(0,255).astype(np.uint8),P=(P*255).astype(np.uint8),o=o,s=s)
