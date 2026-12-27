import sys,numpy as np,trimesh; sys.path.insert(0,'/home/claude/r'); from mk import *; import nibabel as nib
n=nib.load('/home/claude/r/src/vhm_ct.nii.gz'); D='/home/claude/r/src/vhm/'; s=.9375; NZ=1873
def vox(b,o,shp):       # o: first voxel (z from below,y,x) ; result [z up][y][x]
    m=trimesh.load(f'{D}{b}.stl'); m.merge_vertices(); M=np.zeros(shp,bool)
    for k in range(shp[0]):
        z=k+o[0]+.013
        if not m.bounds[0][2]<z<m.bounds[1][2]: continue
        q=trimesh.intersections.mesh_plane(m,[0,0,1],[0,0,z])
        if not len(q): continue
        a,b_=q[:,0,:2],q[:,1,:2]
        for r in range(shp[1]):
            y=(r+o[1])*s+.0007; c=((a[:,1]<=y)&(b_[:,1]>y))|((b_[:,1]<=y)&(a[:,1]>y))
            if c.any():
                xs=np.sort(a[c,0]+(y-a[c,1])*(b_[c,0]-a[c,0])/(b_[c,1]-a[c,1]))/s-o[2]
                for u,w in zip(xs[::2],xs[1::2]): M[k,r,max(0,int(np.ceil(u))):max(0,int(np.floor(w))+1)]=True
    return M
FT={'TIBIA':('tibia','#d8c9a0'),'FIBULA':('fibula','#c9b07a'),'TALUS':('talus','#5fd0e8'),'CALCANEUS':('calcaneus','#ff9f43'),'NAVICULAR':('navicular bone of foot','#7ae582'),'CUBOID':('cuboid bone','#c58bf0'),'MEDIAL_CUNEIFORM':('medial cuneiform bone','#ffd23f'),'INTERMEDIATE_CUNEIFORM':('intermediate cuneiform bone','#ff6b6b'),'LATERAL_CUNEIFORM':('lateral cuneiform bone','#6ea8ff'),
 **{f'METATARSAL_{i+1}':(w+' metatarsal bone of foot',c) for i,(w,c) in enumerate(zip(('first','second','third','fourth','fifth'),('#f4f1de','#e0a96d','#b8f2e6','#ffb3c1','#d4bfff')))},**{f'PHALANGE_FOOT_{i+1}':(w,'#e2c48c') for i,w in enumerate(('phalanges of the big toe','phalanges of the second toe','phalanges of the third toe','phalanges of the fourth toe','phalanges of the little toe'))}}
KN={'FEMUR':('femur','#e2c48c'),'TIBIA':('tibia','#5fd0e8'),'FIBULA':('fibula','#7ae582'),'PATELLA':('patella','#ff9f43')}
CS=dict(image_id='VHM',age=38,gender='m',manufacturer='ge',scanner_model='',kvp='',slice_thickness='1',pathology='')
def go(kid,T,o,shp,reg,plane,pts=[]):
    V=np.asarray(n.dataobj[o[2]:o[2]+shp[2],o[1]:o[1]+shp[1],o[0]:o[0]+shp[0]]).astype(np.float32).transpose(2,1,0)-1024; print(kid,V.min(),V.max()); lu=lut_ct(); lb=[]
    for b,(w,c) in T.items(): lb.append(('Right '+w,'bone',vox(b+'_RIGHT',o,shp)[::-1],c))
    return save(kid,'ct',quant(V[::-1],lu),(s,s,1.),lb,reg,plane,CS,dict(contrast=False,src='bonehub',pts=pts),lu)
if __name__=='__main__':
    bb=np.array([trimesh.load(f'{D}{b}_RIGHT.stl').bounds for b in FT if b not in('TIBIA','FIBULA')]); lo,hi=bb[:,0].min(0),bb[:,1].max(0); print(lo,hi)
    o=(max(0,int(lo[2])-14),max(0,int(lo[1]/s)-16),max(0,int(lo[0]/s)-16)); e=(int(hi[2])+75,int(hi[1]/s)+26,int(hi[0]/s)+18); go('vhfoot',FT,o,tuple(int(b-a) for a,b in zip(o,e)),'anklefoot','sag')
    o=(455,int(170/s),int(40/s)); go('vhknee',KN,o,(230,int(170/s),int(150/s)),'knee','cor')
