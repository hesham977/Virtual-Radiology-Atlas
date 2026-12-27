import sys; sys.path.insert(0,'/home/claude/r'); from mk import *; from scipy import ndimage as nd
z=np.load('seg/tof_out.npz'); t=z['t'].astype(np.float32); O=z['L']; N=[str(n) for n in z['names']]; Z,Y,X=np.indices(O.shape)
O[(O==3)&(Y>132)&(X>95)&(X<125)]=0; O[(O==3)&(X<80)]=5; 
def big(i,mn=25):
    l,k=nd.label(O==i,np.ones((3,3,3))); s=nd.sum(O==i,l,range(k+1)); O[(O==i)&(s[l]<mn)]=0
for i in range(1,len(N)+1): big(i)
C=['#ff5d5d','#ff9f43','#ffd23f','#ffe98a','#c5e063','#9ed36a','#4cc9f0','#8fd9f5','#6ea8ff','#c58bf0','#dcb3f7','#a05fe0','#c99cf0','#2ee6c5','#ff5da2','#ff9cc8','#f4f1de']
v=(np.clip(t/750,0,1)**.7*255); S=dict(image_id='tof',gender='m',magnetic_field_strength='7',repetition_time='',echo_time='',slice_thickness='0.4')
save('tof7t','mr',v,(.4,.4,.4),[(n,'artery',(O,i+1),C[i]) for i,n in enumerate(N)],'headcta','ax',S,dict(seq='tof',stations=1,src='ds003563',pts=[]))
z=np.load('seg/brain_0559_06.npz'); V=z['v'].astype(np.float32); L=z['L']; b=np.argwhere(L>0); lo=np.maximum(b.min(0)-[12,12,12],0); hi=b.max(0)+[14,14,14]; print(lo,hi,V.shape); np.savez_compressed('seg/t1c.npz',V=V[lo[0]:hi[0],lo[1]:hi[1],lo[2]:hi[2]].astype(np.uint8),L=L[lo[0]:hi[0],lo[1]:hi[1],lo[2]:hi[2]])
q=np.load('seg/t1c.npz'); V,L=q['V'],q['L']; m=int(np.median(np.argwhere(np.isin(L,(14,)))[:,2])); print(V.shape,'mid',m); import cv2
a=cv2.cvtColor(np.clip(V[:,:,m]*1.3,0,255).astype('u1'),cv2.COLOR_GRAY2BGR); a[L[:,:,m]==16]=a[L[:,:,m]==16]//2+np.array([0,60,0],'u1'); a=cv2.resize(a[120:330,90:330],None,fx=4,fy=4)
for k in range(120,330,10): cv2.putText(a,str(k),(0,(k-120)*4+4),0,.35,(0,255,255),1); cv2.line(a,(0,(k-120)*4),(960,(k-120)*4),(60,60,0),1)
for k in range(90,330,10): cv2.putText(a,str(k),((k-90)*4,10),0,.35,(0,255,255),1); cv2.line(a,((k-90)*4,0),((k-90)*4,840),(60,60,0),1)
cv2.imwrite('/tmp/bs.png',a)
