import sys; sys.path.insert(0,'/home/claude/r'); from neck import *; from mk import *; from skimage.graph import MCP_Geometric; import os
a=flip(np.asanyarray(load('src/ts/s0617_I.nii.gz').dataobj)).astype(np.float32); M=flip(np.asanyarray(load('src/ts/s0617_M.nii.gz').dataobj)).astype(np.int16); Z0,Z1,Y0,Y1,X0,X1=112,345,62,232,8,246
a,M=a[Z0:Z1,Y0:Y1,X0:X1],M[Z0:Z1,Y0:Y1,X0:X1]; g=nd.gaussian_filter(a,.8); Z,Y,X=np.indices(a.shape); Z=Z+Z0;Y=Y+Y0;X=X+X0; print(a.shape)
# TotalSegmentator labels of this data set
J,_,_=cs('ct_s0119'); T={l['key']:(l['n'],l['g'],l['col']) for l in J['labels']}; J2,_,_=cs('ct_s1159'); T.update({l['key']:(l['n'],l['g'],l['col']) for l in J2['labels'] if l['key'] not in T})
CL='background spleen kidney_right kidney_left gallbladder liver stomach pancreas adrenal_gland_right adrenal_gland_left lung_upper_lobe_left lung_lower_lobe_left lung_upper_lobe_right lung_middle_lobe_right lung_lower_lobe_right esophagus trachea thyroid_gland small_bowel duodenum colon urinary_bladder prostate kidney_cyst_left kidney_cyst_right sacrum vertebrae_S1 vertebrae_L5 vertebrae_L4 vertebrae_L3 vertebrae_L2 vertebrae_L1 vertebrae_T12 vertebrae_T11 vertebrae_T10 vertebrae_T9 vertebrae_T8 vertebrae_T7 vertebrae_T6 vertebrae_T5 vertebrae_T4 vertebrae_T3 vertebrae_T2 vertebrae_T1 vertebrae_C7 vertebrae_C6 vertebrae_C5 vertebrae_C4 vertebrae_C3 vertebrae_C2 vertebrae_C1 heart aorta pulmonary_vein brachiocephalic_trunk subclavian_artery_right subclavian_artery_left common_carotid_artery_right common_carotid_artery_left brachiocephalic_vein_left brachiocephalic_vein_right atrial_appendage_left superior_vena_cava inferior_vena_cava portal_vein_and_splenic_vein iliac_artery_left iliac_artery_right iliac_vena_left iliac_vena_right humerus_left humerus_right scapula_left scapula_right clavicula_left clavicula_right femur_left femur_right hip_left hip_right spinal_cord gluteus_maximus_left gluteus_maximus_right gluteus_medius_left gluteus_medius_right gluteus_minimus_left gluteus_minimus_right autochthon_left autochthon_right iliopsoas_left iliopsoas_right brain skull rib_left_1 rib_left_2 rib_left_3 rib_left_4 rib_left_5 rib_left_6 rib_left_7 rib_left_8 rib_left_9 rib_left_10 rib_left_11 rib_left_12 rib_right_1 rib_right_2 rib_right_3 rib_right_4 rib_right_5 rib_right_6 rib_right_7 rib_right_8 rib_right_9 rib_right_10 rib_right_11 rib_right_12 sternum costal_cartilages'.split(); K={k:i for i,k in enumerate(CL)}; print(len(CL),K['liver'],K['aorta'],K['inferior_vena_cava'])
LV=M==K['liver']; PVM=M==K['portal_vein_and_splenic_vein']; IV=M==K['inferior_vena_cava']; AO=M==K['aorta']
ip=lambda z,P,j: np.interp(z,[p[0] for p in P],[p[j] for p in P])
zz=np.arange(Z0,Z1); IVC=[(138,113,130),(142,113,131),(146,111,135),(150,108,139),(158,108,140),(170,108,140),(180,107,138),(200,102,138),(240,110,135)]       # z,x,y
MHV=[(138,104,128),(142,104,128),(146,98,126),(150,93,122),(154,88,118),(158,83,115),(162,78,113),(166,75,112),(170,74,111),(178,69,111),(240,69,111)]
RHV=[(142,98,142),(146,96,143),(150,94,145),(154,92,147),(158,88,148),(162,80,149),(166,77,150),(170,75,153),(174,72,152),(178,69,152),(240,69,152)]
UMB=[(138,113,118),(150,112,118),(156,110,112),(162,104,110),(168,100,108),(174,97,105),(182,94,95),(240,92,95)]                                              # left hepatic vein above, umbilical part of the left portal vein and falciform fissure below
def col(P,j): return nd.gaussian_filter1d(ip(zz,P,j),5,mode='nearest')[:,None,None]
ix,iy=col(IVC,1),col(IVC,2); cr=lambda P:(col(P,1)-ix)*(Y-iy)-(col(P,2)-iy)*(X-ix)               # >0: on the right side of the reader who looks from the cava along the vein
cm,cr_=cr(MHV),cr(RHV); fu=X-(col(UMB,1)+(Y-col(UMB,2))*.16)
S=np.zeros(a.shape,np.uint8); right=(cm<0)&(X<ix+6); post=(cr_<0)&right; ant=right&~post; left=~right&(fu>0); med=~right&~left; low=Z>174
S[ant&~low]=8; S[ant&(Z>174)]=5; S[post&(Z<=178)]=7; S[post&(Z>178)]=6; S[med]=4; S[left]=3; S[left&((Y-107)-(Z-160)>0)]=2
cau=(Z>=152)&(Z<=187)&(X>93+(Z<160)*(160-Z)*1.2)&(X<136)&(Y>119+(X-98)*.18)&(Y<152); S[cau]=1; S[~LV]=0
for i in range(1,9): m=S==i; b=big(m,.2); S[m&~b]=0
from scipy.ndimage import distance_transform_edt as edt; _,q=edt(S==0,return_indices=True); S=np.where(LV,S[tuple(q)],0); print('segments ml',[(i,round((S==i).sum()*.003375)) for i in range(1,9)])
np.savez_compressed('seg/abd.npz',a=a.astype(np.int16),M=M,S=S)
if __name__=='__main__':
    import colorsys; C=np.array([(0,0,0),(255,255,255),(80,160,255),(255,200,60),(90,220,120),(230,90,230),(60,60,240),(240,170,40),(200,200,60)])
    I=[]
    for z in (142,150,158,166,172,178,186,200):
        s=np.stack([((g[z-Z0]-50)/130*255).clip(0,255)]*3,-1); l=S[z-Z0]; s[l>0]=s[l>0]*.6+C[l[l>0]]*.4; s=cv2.resize(s[8:140,15:175].astype('u1'),None,fx=3,fy=3); cv2.putText(s,str(z),(5,20),0,.6,(0,255,0),2); I.append(s)
    cv2.imwrite('/tmp/ov.png',np.vstack([np.hstack(I[:4]),np.hstack(I[4:])]))
