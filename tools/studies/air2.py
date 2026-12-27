import sys; sys.path.insert(0,'/home/claude/r'); import subprocess; subprocess.run('git checkout -q data-rad/ct_s0115.json data-rad/ct_s0115.lab.bin.gz',shell=True,cwd='/home/claude/r/vra')
from neck import *; from skimage.graph import MCP_Geometric
J,V,L=cs('ct_s0115'); A=np.load('seg/air_s0115.npz')['A']; z0,z1,x0,x1=0,152,98,212; A=A[z0:z1,:,x0:x1]; y0=60; A=A[:,y0:140]; l,k=nd.label(A,np.ones((3,3,3))); A=l==np.bincount(l.ravel())[1:].argmax()+1; P=np.argwhere(A)
def near(x,z): d=(P[:,2]+x0-x)**2+(P[:,0]-z)**2; return tuple(P[np.argmin(d)])
S=[('Trachea',[(146,z) for z in range(8,86,3)],'#79c9e0'),('Right main bronchus',[(141,88),(137,91)],'#ff9f43'),('Right superior lobar bronchus',[(129,91),(122,91),(118,85)],'#ffd23f'),('Bronchus intermedius',[(132,97),(129,103),(126,109)],'#ff6b6b'),('Right middle lobar bronchus','M','#c58bf0'),('Right inferior lobar bronchus',[(119,119),(115,125),(110,133),(121,125),(121,132)],'#7ae582'),('Left main bronchus',[(151,89),(158,96),(166,101),(173,103)],'#6ea8ff'),('Left superior lobar bronchus',[(184,100),(184,90),(190,99),(192,109)],'#ff5da2'),('Left inferior lobar bronchus',[(184,111),(188,119),(193,125)],'#c5e063')]
m_=(P[:,0]>=113)&(P[:,0]<=124)&(P[:,2]+x0<136); q=P[m_]; MM=q[q[:,1]<=q[:,1].min()+3]; print(MM[0]+[0,y0,x0],len(MM)); D=np.full(A.shape,1e9); O=np.zeros(A.shape,np.uint8); C=np.where(A,1.,1e5)
for i,(n,w,c) in enumerate(S):
    d,_=MCP_Geometric(C).find_costs([tuple(q) for q in MM] if w=='M' else [near(*p) for p in w]); m=d<D; D[m]=d[m]; O[m]=i+1
O[~A]=0; F=np.zeros(L.shape,np.uint8); F[z0:z1,y0:140,x0:x1]=O; J['labels']=[l for l in J['labels'] if 'Trachea' not in l['n'] or L.__setitem__(L==l['id'],0)]
addlabels('ct_s0115',J,V,L,[(n,'resp',F==i+1,c) for i,(n,_,c) in enumerate(S)],over=('lobe','Heart','Pulmonary'))
import cv2; col=np.array([(0,0,0)]+[tuple(int(c[k:k+2],16) for k in(5,3,1)) for _,_,c in S],np.uint8); im=[cv2.resize(col[np.where(O>0,O,0).max(ax)],None,fx=5,fy=5,interpolation=cv2.INTER_NEAREST) for ax in (1,2)]; cv2.imwrite('/tmp/ov.png',np.hstack(im))
