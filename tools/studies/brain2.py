import sys,numpy as np; sys.path.insert(0,'/home/claude/r'); from pv import *; from scipy.ndimage import zoom
import colorsys
S='0559'; z=np.load(f'seg/brain_{S}.npz'); V=z['V']; P=z['P']; o=z['o']; s=z['s']; LB=sorted([0,14,15,16,2,3,4,5,7,8,10,11,12,13,17,18,26,28,41,42,43,44,46,47,49,50,51,52,53,54,58,60]); R=.6
v=zoom(V,s/R,order=1); shp=v.shape
# labels at .6 mm: linear interpolation of the probabilities, one label at a time
ix=[np.clip((np.arange(shp[k])+.5)*R/1.-.5-o[k],0,P.shape[k+1]-1) for k in range(3)]; from scipy.ndimage import map_coordinates
best=np.zeros(shp,np.uint8); mx=np.full(shp,-1.,np.float32)
G=[np.floor(i).astype(int) for i in ix]; W=[(i-g).astype(np.float32) for i,g in zip(ix,G)]; H=[np.minimum(g+1,P.shape[k+1]-1) for k,g in enumerate(G)]
def lin(p):
    a=p[G[0]]*(1-W[0])[:,None,None]+p[H[0]]*W[0][:,None,None]; a=a[:,G[1]]*(1-W[1])[None,:,None]+a[:,H[1]]*W[1][None,:,None]; return a[:,:,G[2]]*(1-W[2])+a[:,:,H[2]]*W[2]
for c,l in enumerate(LB): q=lin(P[c].astype(np.float32)); k=q>mx; best[k]=l; mx[k]=q[k]
np.savez_compressed(f'seg/brain_{S}_06.npz',v=v,L=best); print(shp)
def ov(sl,lb):
    rgb=np.stack([sl]*3,-1).astype(float); 
    for l in np.unique(lb): 
        if l: c=np.array(colorsys.hsv_to_rgb((l*.137)%1,.8,1))*255; m=lb==l; rgb[m]=rgb[m]*.6+c*.4
    return rgb.astype('u1')
A=[ov(v[k],best[k]) for k in (150,175,200,225)]+[ov(v[:,k],best[:,k]) for k in (150,190)]+[ov(v[:,:,k],best[:,:,k]) for k in (133,95)]
im_=[Image.fromarray(a).resize((360,int(360*a.shape[0]/a.shape[1]))) for a in A]; H_=max(i.height for i in im_); C=Image.new('RGB',(360*4,H_*2)); [C.paste(i,(360*(k%4),H_*(k//4))) for k,i in enumerate(im_)]; C.save('/tmp/b2.png')
