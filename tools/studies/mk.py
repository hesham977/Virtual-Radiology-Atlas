"""writes one study of the Radiology atlas: volume and labels as vol[z][y][x], x to the patient's left, y backwards, z downwards"""
import json,gzip,os,cv2,numpy as np
R='/home/claude/r/vra/data-rad/'; PAL=dict(bone='#e2c48c',cartilage='#7fc7a4',muscle='#c4544a',artery='#ff4545',vein='#4d82f0',nerve='#f6d65a',resp='#79c9e0',dig='#e8a064',heart='#d8605e',uro='#c78fd0',endo='#b58be0',repro='#e58fb5',finding='#ffffff')
def lut_ct(): return np.round(np.r_[np.linspace(-1024,-200,46)[:-1],np.linspace(-200,300,170)[:-1],np.linspace(300,2000,42)],1)
def quant(v,l): m=(l[1:]+l[:-1])/2; return np.searchsorted(m,v).astype(np.uint8)
def save(k,mod,V,sp,labs,reg,plane,case,extra={},lut=None,win=None):
    """labs: [(name,group,mask or (array,value),colour or None)]"""
    nz,ny,nx=V.shape; L=np.zeros(V.shape,np.uint8); J=[]; ml=float(np.prod(sp))/1000
    for n,g,m,c in labs:
        m=m[0]==m[1] if isinstance(m,tuple) else m; m=m&(L==0) if False else m
        if not m.any(): print('EMPTY',n); continue
        i=len(J)+1; L[m]=i; J.append(dict(id=i,key=n.lower().replace(' ','_')[:40],n=n,g=g,col=c or PAL[g]))
    for e in J:
        z,y,x=np.nonzero(L==e['id']); 
        if not len(z): print('COVERED',e['n']); e['b']=None; continue
        e['c']=[int(x.mean()),int(y.mean()),int(z.mean())]; e['b']=[int(v) for v in (x.min(),y.min(),z.min(),x.max(),y.max(),z.max())]; e['ml']=round(len(z)*ml,1)
    J=[e for e in J if e['b']]; H=dict(mod=mod,id=k,dim=[nx,ny,nz],sp=[round(float(s),4) for s in sp],labels=J,case=case,plane=plane,reg=reg,**extra)
    if mod=='ct': H['lut']=[round(float(v),1) for v in lut]; H['windows']=win or dict(soft=[40,400],lung=[-600,1500],bone=[450,1800],brain=[40,80],liver=[70,160])
    json.dump(H,open(f'{R}{mod}_{k}.json','w'),ensure_ascii=False,separators=(',',':'))
    for a,b in (('img',V.astype(np.uint8)),('lab',L)): open(f'{R}{mod}_{k}.{a}.bin.gz','wb').write(gzip.compress(b.tobytes(),9,mtime=0))
    mb=sum(os.path.getsize(f'{R}{mod}_{k}.{a}.bin.gz') for a in('img','lab'))/1e6; print(k,V.shape,len(J),'labels',round(mb,1),'MB'); return L,J,mb
