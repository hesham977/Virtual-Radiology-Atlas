import sys,glob,numpy as np,pydicom,trimesh,cv2; from scipy import ndimage as nd
def vol(d): F=sorted(glob.glob(f'src/ok/{d}/*.dcm')); X=[pydicom.dcmread(f) for f in F]; return np.stack([x.pixel_array for x in X]).astype(np.float32),X
S,X=vol('sagittal'); print(S.shape,[tuple(X[i].ImagePositionPatient) for i in (0,1,-1)])
for n in sorted(glob.glob('src/ok/stl/*.stl')): m=trimesh.load(n); print(n.split('/')[-1],len(m.faces),m.bounds.round(1).tolist(),m.is_watertight)
p=np.percentile(S,99.7); I=[np.clip(S[k]/p*255,0,255).astype('u1') for k in (8,16,22,28,36)]; cv2.imwrite('/tmp/k0.png',cv2.resize(np.hstack(I),None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
for d in('axial','coronal'):
    A,Y=vol(d); p=np.percentile(A,99.7); cv2.imwrite(f'/tmp/k_{d}.png',cv2.resize(np.hstack([np.clip(A[k]/p*255,0,255).astype('u1') for k in (10,18,24,32)]),None,fx=.7,fy=.7,interpolation=cv2.INTER_AREA))
