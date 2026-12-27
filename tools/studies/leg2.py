import sys; sys.path.insert(0,'/home/claude/r'); from mk import *; from scipy import ndimage as nd; import cv2
z=np.load('seg/leg.npz'); a=z['a'][:,150:320,158:290].astype(np.float32); print(a.shape)
body=a>-250; l,k=nd.label(nd.binary_opening(body,iterations=2)); s=nd.sum(body,l,range(1,k+1)); body=l==s.argmax()+1
sh=a>260; B=np.zeros(a.shape,bool)
for i in range(len(a)):
    m=sh[i]&body[i]; l,k=nd.label(m); 
    if not k: continue
    s=nd.sum(m,l,range(k+1)); mx=nd.maximum(a[i],l,range(k+1)); keep=[j for j in range(1,k+1) if mx[j]>750 and s[j]>25]; q=np.isin(l,keep); q=nd.binary_closing(np.pad(q,4),iterations=4)[4:-4,4:-4]; B[i]=nd.binary_fill_holes(q)
B=nd.binary_opening(B,np.ones((1,3,3)))|(B&(a>500)); Bd=nd.binary_dilation(B,iterations=1); er=nd.binary_erosion(body,iterations=4)
v=(a>165)&er&~Bd; l,k=nd.label(v,np.ones((3,3,3))); s=nd.sum(v,l,range(k+1)); v=np.isin(l,[j for j in range(1,k+1) if s[j]>90]); np.savez_compressed('seg/leg2.npz',a=a.astype(np.int16),B=B,v=v); print(k,np.sort(s)[-8:])
def g(m,ax): 
    d=np.where(m,a,0).max(ax); im=cv2.resize(np.clip(d/500*255,0,255).astype('u1'),None,fx=4,fy=4); im=cv2.cvtColor(im,cv2.COLOR_GRAY2BGR)
    for y in range(0,300,20): cv2.putText(im,str(y),(0,y*4+4),0,.4,(0,255,255),1)
    for x in range(0,im.shape[1]//4,20): cv2.putText(im,str(x),(x*4,10),0,.4,(0,255,255),1)
    return im
cv2.imwrite('/tmp/l1.png',np.hstack([g(v,1),g(v,2),g(B,1)]))
