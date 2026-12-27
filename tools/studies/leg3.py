import sys; sys.path.insert(0,'/home/claude/r'); from mk import *; from scipy import ndimage as nd; from skimage.graph import MCP_Geometric; from skimage.segmentation import watershed
z=np.load('seg/leg.npz'); a=z['a'][:,150:320,158:290].astype(np.float32)[:,:120]; M=z['M'][:,150:320,158:290][:,:120]
g=nd.gaussian_filter(a,.6); PV=[('Left popliteal artery',[(3,61,41),(25,60,46),(45,64,53),(60,72,53),(70,77,52),(80,81,50),(90,84,49),(100,85,48),(112,84,47),(128,81,47),(143,79,50)],4.7,'#ff5d5d'),('Left tibioperoneal trunk',[(143,79,50),(154,78,52)],2.8,'#ff9f43'),('Left anterior tibial artery',[(144,78,51),(150,74,63),(165,71,65),(185,72,63),(215,72,58),(250,74,48),(262,75,46)],2.2,'#ffd23f'),
 ('Left posterior tibial artery',[(154,78,51),(165,77,46),(185,75,43),(215,80,37),(250,84,30),(280,87,28),(293,88,26)],2.2,'#7ae582'),('Left fibular artery',[(155,78,52),(165,77,53),(185,80,53),(215,85,52),(250,85,45),(280,84,43)],2.2,'#6ea8ff')]
cost=1/np.clip((np.where(a>560,90,g)-60)/250,.03,1.2)**2; OA=np.zeros(a.shape,np.uint8); 
R_=4
def snap(p):
    k,y,x=p; b=max(((g[k,j,i] if a[k,j,i]<(620 if R_==1 else 430) else 0),(k,j,i)) for j in range(max(0,y-R_),y+R_+1) for i in range(max(0,x-R_),x+R_+1)); return b[1]
for i,(n,W,r,c) in enumerate(PV):
    R_=1 if i==0 else 2; w=[snap(p) for p in W]; path=[]
    for p,q in zip(w,w[1:]): 
        lo=np.maximum(np.minimum(p,q)-[2,10,10],0); hi=np.minimum(np.maximum(p,q)+[3,11,11],a.shape); s=tuple(slice(u,v) for u,v in zip(lo,hi)); m=MCP_Geometric(cost[s]); m.find_costs([tuple(np.array(p)-lo)]); path+=[tuple(np.array(t)+lo) for t in m.traceback(tuple(np.array(q)-lo))]
    P=np.array(path); val=np.median(g[tuple(P.T)]); t=np.zeros(a.shape,bool); t[tuple(P.T)]=True; d=nd.distance_transform_edt(~t); m=(d<=r)&(a>max(120,val*.5))&(a<700)|(d<.8); OA[m&(OA==0)]=i+1; print(n,len(P),round(float(val)),m.sum(),w)
body=a>-250; l,k=nd.label(nd.binary_opening(body,iterations=2)); s=nd.sum(body,l,range(1,k+1)); body=nd.binary_erosion(l==s.argmax()+1,iterations=2)
b=(nd.gaussian_filter(a,.5)>190)&body&~nd.binary_dilation(OA>0,iterations=1); b=nd.binary_closing(b,iterations=3); fm=(M==75)|(M==76); b|=fm
from skimage.morphology import convex_hull_image
YY,XX=np.indices(b.shape[1:])
for i in range(104,132):
    r=b[i]&~((XX>56)&(YY>67))&~nd.binary_dilation(fm[i],iterations=1); l,k=nd.label(r); s_=nd.sum(r,l,range(k+1)); r=s_[l]>15; r&=l>0
    if r.sum()>40: b[i]|=convex_hull_image(r)&(a[i]>20)
for ax in (0,1,2):
    q=np.moveaxis(b,ax,0); 
    for i in range(len(q)): q[i]=nd.binary_fill_holes(nd.binary_closing(np.pad(q[i],5),iterations=3)[5:-5,5:-5])
for i in range(len(b)): b[i]=nd.binary_fill_holes(b[i])
b&=OA==0; b=nd.binary_opening(b,iterations=2); 
b&=~nd.binary_dilation(OA>0,iterations=1); mk=np.zeros(a.shape,np.int32); mk[nd.binary_erosion(fm,iterations=1)]=1
l,k=nd.label(b[170]); 
for z0 in range(150,285):
    l,k=nd.label(nd.binary_erosion(b[z0]|0>0,iterations=1)); s=nd.sum(l>0,l,range(1,k+1)); o=np.argsort(s)[::-1][:2]
    for q in o: 
        if s[q]>12: cy,cx=nd.center_of_mass(l==q+1); mk[z0][l==q+1]=3 if (cx>47 and cy>72 or cx>46.5 and z0>240 and cy>78) else 2
mk[108:124,42:66,30:62]=np.where(b[108:124,42:66,30:62],2,0); mk[119:132,74:84,65:75]=np.where(b[119:132,74:84,65:75],3,0); mk[70:90,15:28]=np.where(b[70:90,15:28],4,0); mk[294:]=np.where(b[294:],5,0)
d=nd.distance_transform_edt(b); W=watershed(-d,mk,mask=b); print(np.bincount(W.ravel()),(b&(W==0)).sum())
lb=[('Left femur','bone',(W,1),'#e2c48c'),('Left tibia','bone',(W,2),'#d8c9a0'),('Left fibula','bone',(W,3),'#c9b07a'),('Left patella','bone',(W,4),'#f0d9a8')]+[(n,'artery',(OA,i+1),c) for i,(n,_,_,c) in enumerate(PV)]
lu=lut_ct(); e=294
CS=dict(image_id='s0287',age=80,gender='m',manufacturer='siemens',scanner_model='somatom definition flash',kvp='100',slice_thickness='',pathology='vascular',pathology_location='unclear')
save('s0287',*('ct',quant(a[:e],lu),(1.5,)*3),[(n,g_,(m[0][:e],m[1]),c) for n,g_,m,c in lb],'legcta','ax',CS,dict(contrast=True,pts=[]),lu)
from ov import ov; ov('ct_s0287',[('cor',78),('cor',56),('sag',50),('sag',65),('ax',85),('ax',128),('ax',150),('ax',185)],'/tmp/ov.png:4',W=420)
