import sys,numpy as np,time; sys.path.insert(0,'/home/claude/r'); from pv import *; import SimpleITK as sitk
from scipy.ndimage import zoom,gaussian_filter
sitk.ProcessObject.SetGlobalDefaultNumberOfThreads(2)
n=load('src/tof.nii.gz'); a=np.asanyarray(n.dataobj)[:,:,250:566].astype(np.float32); T=a.transpose(2,1,0)[::-1,::-1,::-1]; T=T.copy(); np.save('seg/tof_z.npy',(T/T.max()*0+T).clip(0,1500).astype(np.int16)); print(T.shape)
t5=zoom(gaussian_filter(T,1.2),.25/1.,order=1); z=np.load('seg/brain_0559_06.npz'); v=zoom(gaussian_filter(z['v'].astype(np.float32),.8),.6/1.,order=1)
F=sitk.GetImageFromArray(t5); M=sitk.GetImageFromArray(v); msk=sitk.GetImageFromArray((t5>20).astype(np.uint8)); best=None
for dz in (20,35,50,65,80,95):
    R=sitk.ImageRegistrationMethod(); R.SetMetricAsMattesMutualInformation(40); R.SetMetricSamplingStrategy(R.RANDOM); R.SetMetricSamplingPercentage(.05,1); R.SetMetricFixedMask(msk); R.SetInterpolator(sitk.sitkLinear); R.SetOptimizerAsRegularStepGradientDescent(2.,.01,120); R.SetOptimizerScalesFromPhysicalShift(); R.SetShrinkFactorsPerLevel([3,1]); R.SetSmoothingSigmasPerLevel([2,0])
    c=[(s-1)/2 for s in t5.shape[::-1]]; e=sitk.Euler3DTransform(); e.SetCenter(c); e.SetTranslation(((v.shape[2]-t5.shape[2])/2,(v.shape[1]-t5.shape[1])/2,dz)); R.SetInitialTransform(e,False)
    try: r=R.Execute(F,M); q=R.GetMetricValue(); print(dz,q,[round(p,2) for p in r.GetParameters()],flush=True); best=(q,r) if best is None or q<best[0] else best
    except Exception as ex: print(dz,str(ex)[-100:])
sitk.WriteTransform(best[1],'seg/tof2t1.tfm'); m=sitk.GetArrayFromImage(sitk.Resample(M,F,best[1],sitk.sitkLinear)); 
k=t5.shape[0]//2; A=np.hstack([np.clip(t5[k]/300*255,0,255),np.clip(m[k]*1.3,0,255),np.clip(m[k]*1.3,0,255)*.5+np.clip(t5[k]/300*255,0,255)*.5]); B=np.hstack([np.clip(t5[:,100]/300*255,0,255),np.clip(m[:,100]*1.3,0,255),np.clip(m[:,100]*1.3,0,255)*.5+.5*np.clip(t5[:,100]/300*255,0,255)]); Image.fromarray(np.vstack([A,B]).astype('u1')).resize((1440,int(1440*(A.shape[0]+B.shape[0])/A.shape[1]))).save('/tmp/b3.png')
L=z['L']; print('left x',np.where(L==2)[2].mean(),'right x',np.where(L==41)[2].mean())
