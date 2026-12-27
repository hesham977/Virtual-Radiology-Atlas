import sys; sys.path.insert(0,'/home/claude/r'); from knee import *
V=S[:,30:500,60:512]; oy,ox=30,60; ps=.29296875                                                # [slice medial->lateral][down][back]
N,H,Wd=V.shape
def vox(n):
    m=trimesh.load(f'src/ok/stl/{n}.stl'); m.merge_vertices(); M=np.zeros(V.shape,bool)
    for k in range(N):
        z=k*1.5+.013
        if not m.bounds[0][2]-.01<z<m.bounds[1][2]+.01: continue
        s=trimesh.intersections.mesh_plane(m,[0,0,1],[0,0,z]); 
        if not len(s): continue
        # even-odd filling from the crossing segments, line by line
        a,b=s[:,0,:2],s[:,1,:2]; f=np.zeros((H,Wd),bool); 
        for r in range(H):
            y=(r+oy)*ps+.0007; c=((a[:,1]<=y)&(b[:,1]>y))|((b[:,1]<=y)&(a[:,1]>y))
            if c.any(): xs=np.sort(a[c,0]+(y-a[c,1])*(b[c,0]-a[c,0])/(b[c,1]-a[c,1]))/ps-ox; 
            else: continue
            for u,w in zip(xs[::2],xs[1::2]): f[r,max(0,int(np.ceil(u))):max(0,int(np.floor(w))+1)]=True
        M[k]=nd.binary_closing(f,iterations=1)
    return M
L={n:vox(n) for n in ('femur','tibia','femur_cartilage','lat_tibial_cartilage','med_tibial_cartilage','med_meniscus','lat_meniscus','acl','pcl','mcl','lcl')}
g=nd.gaussian_filter(V,(0,1.2,1.2)); hi=np.percentile(V,99.7); 
np.savez_compressed('seg/knee.npz',V=V,**L); print({k:int(v.sum()) for k,v in L.items()})
C=dict(femur=(80,200,255),tibia=(80,255,200),femur_cartilage=(255,160,60),lat_tibial_cartilage=(255,220,60),med_tibial_cartilage=(255,220,60),med_meniscus=(255,60,220),lat_meniscus=(255,60,220),acl=(60,60,255),pcl=(60,255,60),mcl=(255,90,90),lcl=(255,90,90))
I=[]
for k in (8,13,18,22,25,28,30,33,37,42,48,52):
    a=np.clip(V[k]/hi*255,0,255).astype('u1'); a=np.stack([a]*3,-1).astype(float)
    for n,c in C.items(): a[L[n][k]]=a[L[n][k]]*.55+np.array(c)*.45
    a=a.astype('u1').copy(); cv2.putText(a,str(k),(5,20),0,.7,(0,255,255),2); 
    for v in range(0,H,50): cv2.putText(a,str(v),(0,v+4),0,.35,(0,255,255),1)
    for v in range(0,Wd,50): cv2.putText(a,str(v),(v,H-4),0,.35,(0,255,255),1)
    I.append(a)
cv2.imwrite('/tmp/k1.png',cv2.resize(np.vstack([np.hstack(I[i:i+4]) for i in (0,4,8)]),None,fx=.85,fy=.85,interpolation=cv2.INTER_AREA))
