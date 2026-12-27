import sys,json,gzip,numpy as np,cv2
sys.path.insert(0,'/home/claude/r'); C={}
def ld(k):
    if k not in C:
        J=json.load(open(f'vra/data-rad/{k}.json')); s=tuple(J['dim'][::-1]); C.clear(); C[k]=(J,)+tuple(np.frombuffer(gzip.open(f'vra/data-rad/{k}.{t}.bin.gz').read(),np.uint8).reshape(s) for t in('img','lab'))
    return C[k]
def best(k,p,n):
    J,_,L=ld(k); i=[l['id'] for l in J['labels'] if l['n'] in ([n] if isinstance(n,str) else n)]; m=np.isin(L,i); return int(m.sum({'ax':(1,2),'cor':(0,2),'sag':(0,1)}[p]).argmax())
def gr(items,out,cols=4,W=480):
    """items: (study,plane,slice,(r0,r1,c0,c1) or None,(level,width) or None)"""
    I=[]
    for it in items:
        k,p,z,cr,win=(tuple(it)+(None,None))[:5]; J,V,L=ld(k); z=z if isinstance(z,int) else best(k,p,z); sx,sy,sz=J['sp']
        s,a,b=(V[z],sy,sx) if p=='ax' else (V[:,z],sz,sx) if p=='cor' else (V[:,:,z],sz,sy)
        s=s.astype(np.float32)
        if 'lut' in J: s=np.array(J['lut'],np.float32)[s.astype(int)]; l,w=win or (40,400); s=(s-l+w/2)/w*255
        elif win: s=(s-win[0]+win[1]/2)/win[1]*255
        r0,r1,c0,c1=cr or (0,s.shape[0],0,s.shape[1]); s=s[r0:r1,c0:c1].clip(0,255).astype('u1'); f=W/(s.shape[1]*b); h=int(s.shape[0]*a*f); s=cv2.cvtColor(cv2.resize(s,(W,h),interpolation=cv2.INTER_CUBIC),8)
        st=10 if max(r1-r0,c1-c0)<160 else 20
        for c in range((c0//st+1)*st,c1,st): x=int((c-c0+.5)*b*f); cv2.line(s,(x,0),(x,h),(60,90,60),1) if 0 else cv2.putText(s,str(c),(x-8,h-3),0,.32,(0,255,255),1); cv2.line(s,(x,h-14),(x,h-18),(0,255,255),1)
        for r in range((r0//st+1)*st,r1,st): y=int((r-r0+.5)*a*f); cv2.putText(s,str(r),(0,y+3),0,.32,(0,255,255),1); cv2.line(s,(22,y),(26,y),(0,255,255),1)
        cv2.putText(s,f'{k[3:]} {p}{z}',(30,14),0,.5,(0,255,0),1); I.append(s)
    R=[]
    for i in range(0,len(I),cols):
        q=I[i:i+cols]; h=max(x.shape[0] for x in q); q=[np.vstack([x,np.zeros((h-x.shape[0],W,3),'u1')]) for x in q]+[np.zeros((h,W,3),'u1')]*(cols-len(q)); R.append(np.hstack(q))
    cv2.imwrite(out,np.vstack(R)); print(np.vstack(R).shape)
