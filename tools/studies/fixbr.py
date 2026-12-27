import sys; sys.path.insert(0,'/home/claude/r'); from gr import *; import os
k='mr_t17t'; J,V,L=ld(k); L=L.copy(); V=V.copy(); N={l['n']:l for l in J['labels']}
cc=N['Corpus callosum (middle part)']['id']; 
zz,yy,xx=np.indices(L.shape); b=np.interp(yy,[107,141,147,152,156],[110,103,102,104,112]); f=(L==cc)&(yy>=107)&(yy<=156)&(zz>b); print('fornix',f.sum())
i=max(N[n]['id'] for n in N)+1
if 'Fornix' not in N: L[f]=i; J['labels'].append(dict(id=i,key='fornix',n='Fornix',g='nerve',col='#ffcf8a'))
v=np.isin(L,[l['id'] for l in J['labels'] if 'ventral dien' in l['n']]); print('VDC',[(z,int(v[z].sum())) for z in range(134,160,2)])
c=v&(zz>=143)&~((abs(xx-114.5)<8)&(yy<139))&(yy>129); print('crus',c.sum()); L[c]=N['Midbrain']['id']
ml=float(np.prod(J['sp']))/1000
for l in J['labels']:
    z,y,x=np.nonzero(L==l['id']); l['c']=[int(x.mean()),int(y.mean()),int(z.mean())]; l['b']=[int(t) for t in (x.min(),y.min(),z.min(),x.max(),y.max(),z.max())]; l['ml']=round(len(z)*ml,1)
open(f'vra/data-rad/{k}.lab.bin.gz','wb').write(gzip.compress(L.tobytes(),9,mtime=0)); json.dump(J,open(f'vra/data-rad/{k}.json','w'),ensure_ascii=False,separators=(',',':'))
