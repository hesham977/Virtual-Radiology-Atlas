import sys; sys.path.insert(0,'/home/claude/r'); from mk import *; import glob,pydicom,cv2; from scipy import ndimage as nd
z=np.load('seg/knee.npz'); q=np.load('seg/knee_x.npz'); ps=.29296875; R=.4
LB=[('Right femur','bone',z['femur'],None),('Right tibia','bone',z['tibia'],'#d8c9a0'),('Right patella','bone',q['pat'],'#f0d9a8'),('Right fibula','bone',q['fib'],'#c9b07a'),('Infrapatellar fat pad','cartilage',q['hof'],'#efe08a'),('Patellar ligament','cartilage',q['lig'],'#e07fd0'),
 ('Articular cartilage of femur','cartilage',z['femur_cartilage'],'#5fd0e8'),('Articular cartilage of medial tibial condyle','cartilage',z['med_tibial_cartilage'],'#58a8f0'),('Articular cartilage of lateral tibial condyle','cartilage',z['lat_tibial_cartilage'],'#4f8fe0'),
 ('Medial meniscus','cartilage',z['med_meniscus'],'#ff9f43'),('Lateral meniscus','cartilage',z['lat_meniscus'],'#ffd23f'),('Anterior cruciate ligament','cartilage',z['acl'],'#ff6b6b'),('Posterior cruciate ligament','cartilage',z['pcl'],'#7ae582'),('Tibial collateral ligament','cartilage',z['mcl'],'#c58bf0'),('Fibular collateral ligament','cartilage',z['lcl'],'#8bd0f0')]
S=z['V'].astype(np.float32); N=S.shape[0]; C=dict(image_id='knee',age=70,gender='f',magnetic_field_strength='1',repetition_time='30',echo_time='8.9',slice_thickness='1.5')
norm=lambda V:(V/np.percentile(V,99.6)*235).clip(0,255)
E=np.zeros(S.shape,np.uint8)
for i,(n,g,m,c) in enumerate(LB): E[m]=i+1
def lab_at(X,Y,Z):    # scanner mm -> label
    k=np.rint((49.692211-X)/1.5).astype(int); c=np.rint((Y+95)/ps-60).astype(int); r=np.rint((71.78392-Z)/ps-30).astype(int); ok=(k>=0)&(k<N)&(c>=0)&(c<S.shape[2])&(r>=0)&(r<S.shape[1]); o=np.zeros(np.broadcast(k,c,r).shape,np.uint8); k,c,r,ok=np.broadcast_arrays(k,c,r,ok); o[ok]=E[k[ok],r[ok],c[ok]]; return o
src='open_knee'
def go(kid,V,sp,L,plane,pts):
    lb=[(n,g,(L,i+1),c) for i,(n,g,_,c) in enumerate(LB)]; return save(kid,'mr',norm(V),sp,lb,'knee',plane,C,dict(seq='ge3d',stations=1,src=src,pts=pts))
# sagittal
h,w=[int(v*ps/R) for v in S.shape[1:]]; f=lambda a,i:np.stack([cv2.resize(x,(w,h),interpolation=i) for x in a]); s2=f(S,cv2.INTER_AREA)[::-1].transpose(1,2,0); e2=f(E,cv2.INTER_NEAREST)[::-1].transpose(1,2,0)
P=[('Quadriceps tendon',32,90,150),('Patellar articular cartilage',32,122,225),('Intercondylar eminence of tibia',32,255,285),('Tibial tuberosity',32,205,392),('Medial head of right gastrocnemius',26,385,250),('Vastus medialis',9,130,85)]
go('knsag',s2,(1.5,R,R),e2,'sag',[[n,N-1-k,int(c*ps/R),int(r*ps/R)] for n,k,c,r in P])
def ser(d):
    F=sorted(glob.glob(f'src/ok/{d}/*.dcm')); X=[pydicom.dcmread(a) for a in F]; X.sort(key=lambda x:float(x.ImagePositionPatient[2 if d=='axial' else 1])*(-1 if d=='axial' else 1)); return np.stack([x.pixel_array for x in X]).astype(np.float32),np.array([[float(v) for v in x.ImagePositionPatient] for x in X])
A,p=ser('axial'); c0,c1,r0,r1=40,450,95,512; A=A[:,r0:r1,c0:c1]; h,w=int((r1-r0)*ps/R),int((c1-c0)*ps/R); a2=np.stack([cv2.resize(x,(w,h),interpolation=cv2.INTER_AREA) for x in A]); xs=p[0,0]+ps*c0+(np.arange(w)+.5)*R; ys=p[0,1]+ps*r0+(np.arange(h)+.5)*R; print('ax',p[[0,1,-1]])
go('knax',a2,(R,R,1.5),lab_at(xs[None,None],ys[None,:,None],p[:,2][:,None,None]),'ax',[])
K,p=ser('coronal'); K=K[:,40:500,40:460]; h,w=int(460*ps/R),int(420*ps/R); k2=np.stack([cv2.resize(x,(w,h),interpolation=cv2.INTER_AREA) for x in K]); xs=p[0,0]+ps*40+(np.arange(w)+.5)*R; zs=p[0,2]-ps*40-(np.arange(h)+.5)*R; print('cor',p[[0,1,-1]])
L=lab_at(xs[None,None],p[:,1][:,None,None],zs[None,:,None]); go('kncor',k2.transpose(1,0,2),(R,1.5,R),L.transpose(1,0,2),'cor',[])
