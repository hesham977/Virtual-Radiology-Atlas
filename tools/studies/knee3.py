import sys; sys.path.insert(0,'/home/claude/r'); from knee import *; from mk import *
z=np.load('seg/knee.npz'); V=z['V'].astype(np.float32); hi=np.percentile(V,99.7); N,H,W=V.shape; oy,ox=30,60; ps=.29296875
g=nd.gaussian_filter(V,(0,1.,1.))/hi; busy=np.zeros(V.shape,bool)
for n in ('femur','tibia','femur_cartilage','lat_tibial_cartilage','med_tibial_cartilage','med_meniscus','lat_meniscus'): busy|=z[n]
def marrow(seed,ks,th,it=3):
    M=np.zeros(V.shape,bool); 
    for rng in (range(seed[0],ks[1]+1),range(seed[0]-1,ks[0]-1,-1)):
        cur=None
        for k in rng:
            a=nd.binary_erosion((g[k]>th)&~busy[k],iterations=it); l,c=nd.label(a); 
            if cur is None: i=l[seed[1],seed[2]] if k==seed[0] else np.bincount(l[prev],minlength=c+1)[1:].argmax()+1 if l[prev].any() else 0
            else: q=np.bincount(l[cur],minlength=c+1); q[0]=0; i=q.argmax() if q.sum() else 0
            if not i: break
            b=nd.binary_dilation(l==i,iterations=it+2)&~busy[k]; b=nd.binary_fill_holes(b); s=b.sum(); 
            if cur is not None and s>1.6*cur.sum()+400: break
            M[k]=b; cur=b
            if k==seed[0]: prev=b
    return M
al=np.zeros((H,W),np.uint8); cv2.fillPoly(al,[np.array([(55,150),(120,150),(126,180),(157,262),(159,285),(140,309),(55,309)],np.int32)],1); fat_all=marrow((26,240,105),(16,46),.42); g0=g.copy(); g[:,al==0]=0; pat=marrow((26,240,105),(16,44),.40); g[:]=g0; hof=fat_all&~nd.binary_dilation(pat,np.ones((1,5,5)))&(al==0)|(marrow((33,320,165),(17,46),.45)&(al==0)); fib=marrow((52,370,310),(45,54),.40); fib[:,:,:250]=False
def poly(P,k0,k1):
    M=np.zeros(V.shape,bool); 
    for k in range(k0,k1+1): a=np.zeros((H,W),np.uint8); cv2.fillPoly(a,[np.array(P,np.int32)],1); M[k]=a>0
    return M
lig=poly([(112,306),(138,308),(160,342),(183,374),(197,396),(172,386),(142,352)],23,37)&(g<.45); lig=nd.binary_closing(lig,np.ones((1,5,5)))&~pat
print(pat.sum(),fib.sum(),lig.sum(),np.where(pat.any((1,2)))[0][[0,-1]],np.where(fib.any((1,2)))[0][[0,-1]] if fib.any() else '')
np.savez_compressed('seg/knee_x.npz',pat=pat,fib=fib,lig=lig,hof=hof&~lig)
I=[]
for k in (19,22,26,30,34,38,42,46,48,50,52,54):
    a=np.clip(V[k]/hi*255,0,255).astype('u1'); a=np.stack([a]*3,-1).astype(float)
    for m,c in ((pat,(80,200,255)),(hof,(255,0,200)),(fib,(80,255,80)),(lig,(255,80,80))): a[m[k]]=a[m[k]]*.55+np.array(c)*.45
    a=a.astype('u1').copy(); cv2.putText(a,str(k),(5,20),0,.7,(0,255,255),2); I.append(a)
cv2.imwrite('/tmp/k1.png',cv2.resize(np.vstack([np.hstack(I[i:i+4]) for i in (0,4,8)]),None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
