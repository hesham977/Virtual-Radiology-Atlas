import sys; sys.path.insert(0,'/home/claude/r'); from gr import *; from scipy import ndimage as nd
for k in ('mr_knsag','mr_knax','mr_kncor'):
    J,V,L=ld(k); L=L.copy(); e=next(l for l in J['labels'] if l['n']=='Right patella'); a={'sag':2,'ax':0,'cor':1}[J['plane']]; m=L==e['id']; o=np.zeros_like(m); st=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))
    for i in range(m.shape[a]):
        s=m.take(i,a).astype('u1')
        if not s.any(): continue
        q=cv2.morphologyEx(s,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))); q=cv2.morphologyEx(q,cv2.MORPH_OPEN,st); l,n=nd.label(q)
        if n: c=np.bincount(l.ravel()); c[0]=0; q=l==c.argmax(); o[(slice(None),)*a+(i,)]=q
    o&=m|(L==0); print(k,m.sum(),o.sum()); L[m]=0; L[o]=e['id']; z,y,x=np.nonzero(o); e['c']=[int(x.mean()),int(y.mean()),int(z.mean())]; e['b']=[int(t) for t in(x.min(),y.min(),z.min(),x.max(),y.max(),z.max())]; e['ml']=round(len(z)*float(np.prod(J['sp']))/1000,1)
    open(f'vra/data-rad/{k}.lab.bin.gz','wb').write(gzip.compress(L.tobytes(),9,mtime=0)); json.dump(J,open(f'vra/data-rad/{k}.json','w'),ensure_ascii=False,separators=(',',':'))
