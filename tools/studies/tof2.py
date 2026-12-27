import sys,numpy as np; sys.path.insert(0,'/home/claude/r'); from pv import *; from scipy import ndimage as nd; import cv2,heapq
t=np.load('seg/tof04.npy'); m0=np.load('seg/tof_v.npy'); Z0,Y0,X0=15,125,55; t=t[15:192,125:385,55:345]; m0=m0[15:192,125:385,55:345]; print(t.shape)
g=nd.gaussian_filter(t,.6); bg=nd.zoom(nd.median_filter(t[::3,::3,::3],9),np.array(t.shape)/np.array(t[::3,::3,::3].shape),order=1); m=m0&(g>285)&(g>bg*1.9); lo=m0&(g>200)&(g>bg*1.75); c,k=nd.label(lo,np.ones((3,3,3))); keep=np.unique(c[m]); s=nd.sum(m,c,range(k+1)); m=lo&np.isin(c,[i for i in keep if i and s[i]>60]); print(m.sum())
from skimage.graph import MCP_Geometric
def pt(px,py,zr=(0,999)):                      # pixel of the axial picture -> voxel on the brightest vessel near it
    x,y=px/2.4-X0,py/2.4-Y0; b=None
    for dy in range(-2,3):
        for dx in range(-2,3):
            j,i=int(round(y))+dy,int(round(x))+dx; col=np.where(m[:,j,i],g[:,j,i],0); col[:zr[0]]=0; col[zr[1]:]=0; k_=col.argmax()
            if b is None or col[k_]>b[0]: b=(col[k_],(k_,j,i))
    return b
if __name__=='__main__':
    P=dict(icaR=(425,590),icaL=(535,590),m1R=(360,545),m1L=(640,575),bifR=(290,505),a1R=(462,545),a1L=(520,530),a2=(495,425),p2R=(395,690),p2L=(575,700),p1R=(455,630),p1L=(515,632),ba=(465,652),pcaR=(425,840),pcaL=(545,870),m2R=(250,600),m2L=(735,590))
    for k_,p in P.items(): print(k_,pt(*p))
    np.save('seg/tof_m.npy',m)
    def view(ax,sx=3): d=np.where(m,g,0).max(ax); return cv2.resize(np.clip(d/900*255,0,255).astype('u1'),None,fx=sx,fy=sx)
    # close view of the circle, axial and from behind (coronal), with a grid in voxels
    def crop(ax,a,b,sx=6):
        s=[slice(None)]*3; o=[i for i in range(3) if i!=ax]; s[o[0]]=slice(*a); s[o[1]]=slice(*b); d=np.where(m,g,0)[tuple(s)].max(ax); im_=cv2.resize(np.clip(d/800*255,0,255).astype('u1'),None,fx=sx,fy=sx); im_=cv2.cvtColor(im_,cv2.COLOR_GRAY2BGR)
        for v in range((a[0]+9)//10*10,a[1],10): cv2.putText(im_,str(v),(0,(v-a[0])*sx+4),0,.35,(0,255,255),1); cv2.line(im_,(0,(v-a[0])*sx),(im_.shape[1],(v-a[0])*sx),(60,60,0),1)
        for v in range((b[0]+9)//10*10,b[1],10): cv2.putText(im_,str(v),((v-b[0])*sx,10),0,.35,(0,255,255),1); cv2.line(im_,((v-b[0])*sx,0),((v-b[0])*sx,im_.shape[0]),(60,60,0),1)
        return im_
    cv2.imwrite('/tmp/c0.png',crop(0,(70,190),(70,220))); m_=m.copy(); 
    m[:,:70]=0; m[:,185:]=0; cv2.imwrite('/tmp/c1.png',crop(1,(60,165),(70,220))); m[:]=m_; m[:,:,:85]=0; m[:,:,205:]=0; cv2.imwrite('/tmp/c2.png',crop(2,(60,165),(60,200)))
