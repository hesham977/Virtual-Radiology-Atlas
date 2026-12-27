from tof2 import *
m=np.load('seg/tof_m.npy'); pts=np.argwhere(m); from scipy.spatial import cKDTree; K=cKDTree(pts)
V=[('Right internal carotid artery',[(140,112,117),(131,128,121),(118,122,123),(107,116,121)]),('Left internal carotid artery',[(140,112,168),(131,128,167),(118,120,168),(104,112,173)]),
('Right middle cerebral artery: M1 segment',[(104,114,115),(92,103,100),(97,100,92),(93,95,82)]),('Left middle cerebral artery: M1 segment',[(97,115,176),(91,118,180),(84,122,190),(90,116,206),(94,108,216)]),
('Right middle cerebral artery: M2 segment and branches',[(80,83,72),(60,85,66)]),('Left middle cerebral artery: M2 segment and branches',[(90,95,226),(70,95,236)]),
('Right anterior cerebral artery: A1 segment',[(95,109,125),(93,100,138),(100,93,145)]),('Left anterior cerebral artery: A1 segment',[(98,103,169),(95,90,159)]),('Anterior cerebral arteries: A2 segment',[(90,84,143),(78,76,145),(60,60,150)]),
('Right posterior cerebral artery: P1 segment',[(108,141,137),(103,131,131)]),('Left posterior cerebral artery: P1 segment',[(106,142,148),(101,138,160)]),('Right posterior cerebral artery: P2 segment and branches',[(104,142,119),(103,160,110),(98,180,100)]),('Left posterior cerebral artery: P2 segment and branches',[(101,150,176),(103,168,183),(100,185,191)]),
('Basilar artery',[(140,148,134),(125,146,138),(116,145,141)]),('Right superior cerebellar artery',[(115,143,132),(117,143,121)]),('Left superior cerebellar artery',[(115,143,153),(118,143,164)]),('Left posterior communicating artery',[(104,130,166),(101,136,171)])]
cost=np.where(m,1/np.clip(g/500,.3,2),1e4); src=np.zeros(m.shape,np.uint8)
for i,(n,W) in enumerate(V):
    w=[tuple(pts[K.query(p)[1]]) for p in W]; print(n,[tuple(int(v) for v in q) for q in w],[round(float(K.query(p)[0]),1) for p in W])
    if len(w)==1: src[w[0]]=i+1; continue
    for a,b in zip(w,w[1:]):
        M=MCP_Geometric(cost); M.find_costs([a],[b]); 
        for q in M.traceback(b): 
            if src[tuple(q)]==0: src[tuple(q)]=i+1
# every voxel belongs to the vessel reached first through the lumen
M=MCP_Geometric(np.where(m,1.,1e5)); 
D=np.full(m.shape,1e9,np.float32); O=np.zeros(m.shape,np.uint8)
for i in range(1,len(V)+1):
    s=np.argwhere(src==i); 
    if not len(s): continue
    c,_=MCP_Geometric(np.where(m,1.,1e5)).find_costs([tuple(q) for q in s]); k=c<D; D[k]=c[k]; O[k]=i
O[(D>1e4)|~m]=0; np.savez_compressed('seg/tof_out.npz',t=t.clip(0,1200).astype(np.int16),L=O,names=np.array([v[0] for v in V])); print(np.bincount(O.ravel()))
import colorsys; C=np.array([(0,0,0)]+[tuple(int(255*v) for v in colorsys.hsv_to_rgb((i*.37)%1,.8 if i%2 else .55,1)) for i in range(1,len(V)+1)],np.uint8)
def mp(ax): a=O.argmax(ax)*0; d=np.where(O>0,g,0); i=d.argmax(ax); l=np.take_along_axis(O,np.expand_dims(i,ax),ax).squeeze(ax); return C[l]
A=mp(0)[40:210,40:260]; B=mp(1)[50:160,40:260]; Z=np.vstack([A,B]); cv2.imwrite('/tmp/c3.png',cv2.resize(Z[:,:,::-1],None,fx=4.5,fy=4.5,interpolation=cv2.INTER_NEAREST))
