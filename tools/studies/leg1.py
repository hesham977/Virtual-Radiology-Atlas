import sys,numpy as np; sys.path.insert(0,'/home/claude/r'); from pv import *; from mk import *; from scipy import ndimage as nd; import cv2
a=np.asanyarray(load('src/ts/s0287_I.nii.gz').dataobj).astype(np.float32); M=np.asanyarray(load('src/ts/s0287_M.nii.gz').dataobj); print(a.shape)
a=a[::-1,::-1,::-1].transpose(2,1,0)[-300:]; M=M[::-1,::-1,::-1].transpose(2,1,0)[-300:]; x0,x1=20,158                 # right leg: small x
print([ (int(k),int((M==k).sum())) for k in np.unique(M[:,:,:158])]); body=a>-250; print('body x',np.where(body.any((0,1)))[0][[0,-1]],'y',np.where((a>-100).any((0,2)))[0][[0,-1]])
np.savez_compressed('seg/leg.npz',a=a.astype(np.int16),M=M)
def mip(b,ax,lo=100,hi=600): return np.clip((b.max(ax)-lo)/(hi-lo)*255,0,255).astype('u1')
b=a[:,:,:158]; A=[cv2.resize(mip(b,1),None,fx=3,fy=3),cv2.resize(mip(b,2),None,fx=3,fy=3)]; cv2.imwrite('/tmp/l0.png',np.hstack(A)[:, :1500])
