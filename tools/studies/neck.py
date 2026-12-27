import sys; sys.path.insert(0,'/home/claude/r'); from pv import *; from mk import PAL; import json,gzip; from scipy import ndimage as nd
R='vra/data-rad/'
def cs(k): J=json.load(open(f'{R}{k}.json')); nx,ny,nz=J['dim']; return J,*[np.frombuffer(gzip.open(f'{R}{k}.{a}.bin.gz').read(),np.uint8).reshape(nz,ny,nx).copy() for a in('img','lab')]
def flip(a): return a[::-1,::-1,::-1].transpose(2,1,0)
def offset(J,V,a):           # where the packaged volume lies in the source volume
    hu=np.array(J['lut'])[V]; best=None; 
    for z in range(a.shape[0]-V.shape[0]+1):
        for y in range(a.shape[1]-V.shape[1]+1):
            for x in range(a.shape[2]-V.shape[2]+1):
                s=a[z:z+V.shape[0]:17,y:y+V.shape[1]:9,x:x+V.shape[2]:9]; e=np.abs(np.clip(s,-1024,2000)-hu[::17,::9,::9]).mean(); best=(e,z,y,x) if best is None or e<best[0] else best
    return best
def addlabels(k,J,V,L,new,over=()):
    """new: [(name,group,mask,colour)] painted on free voxels and on the labels named in over"""
    ov=[l['id'] for l in J['labels'] if any(o in l['n'] for o in over)]; J['labels']=[l for l in J['labels'] if l['n'] not in {n[0] for n in new}]; ids=max(l['id'] for l in J['labels'])
    for i,(n,g,m,c) in enumerate(new): m=m&((L==0)|np.isin(L,ov)|(L>ids)); L[m]=ids+1+i; J['labels'].append(dict(id=ids+1+i,key=n.lower().replace(' ','_')[:40],n=n,g=g,col=c or PAL[g]))
    ml=float(np.prod(J['sp']))/1000; O=[]
    for l in J['labels']:
        p=np.nonzero(L==l['id']); 
        if not len(p[0]): print('gone',l['n']); continue
        z,y,x=p; l['c']=[int(x.mean()),int(y.mean()),int(z.mean())]; l['b']=[int(v) for v in (x.min(),y.min(),z.min(),x.max(),y.max(),z.max())]; l['ml']=round(len(z)*ml,1); O.append(l)
    J['labels']=O; json.dump(J,open(f'{R}{k}.json','w'),ensure_ascii=False,separators=(',',':')); open(f'{R}{k}.lab.bin.gz','wb').write(gzip.compress(L.astype(np.uint8).tobytes(),9,mtime=0)); print(k,len(O),'labels')
def big(m,f=.15):
    l,k=nd.label(m); 
    if k<2: return m
    s=nd.sum(m,l,range(k+1)); return m&(s[l]>f*s.max())
if __name__=='__main__':
    import subprocess; subprocess.run('git checkout -q data-rad/ct_s0021.json data-rad/ct_s0021.lab.bin.gz',shell=True,cwd='vra')
    J,V,L=cs('ct_s0021'); a=flip(np.asanyarray(load('src/ts/s0021_I.nii.gz').dataobj)); o=offset(J,V,a); print(o); _,z,y,x=o; cr=lambda q:q[z:z+V.shape[0],y:y+V.shape[1],x:x+V.shape[2]]
    A,B=[cr(flip(np.asanyarray(load(f'seg/s0021_{f}.nii.gz').dataobj)).astype(int)) for f in('778','779')]; N=[]
    for s,i in (('Right',0),('Left',1)):
        N+=[(f'{s} scalenus anterior','muscle',big(B==1+i),'#ff9f43'),(f'{s} scalenus medius','muscle',big(B==3+i),'#ffd23f'),(f'{s} scalenus posterior','muscle',big(B==5+i),'#c5e063'),(f'{s} sternocleidomastoid','muscle',big(A==1+i),'#e07fd0'),(f'{s} levator scapulae','muscle',big(A==10+i),'#7ae582'),(f'{s} trapezius','muscle',big(A==6+i),'#b0584e'),(f'{s} longus colli and longus capitis','muscle',big(B==11+i),'#c58bf0'),(f'{s} sternothyroid','muscle',big(B==7+i),'#8fd9f5'),(f'{s} thyrohyoid','muscle',big(B==9+i),'#6ea8ff')]
    N.append(('Pharyngeal constrictors','muscle',big(np.isin(A,(3,4,5)),.02),'#d98f86')); addlabels('ct_s0021',J,V,L,N)
    from ov import ov; c=[l for l in J['labels'] if l['n']=='Left scalenus anterior'][0]['c']; print(c); ov('ct_s0021',[('ax',c[2]-12),('ax',c[2]),('ax',c[2]+8),('cor',c[1])],'/tmp/ov.png:4',W=500)
    g=nd.gaussian_filter(np.array(J['lut'])[V],.6); Z,Y,X=np.indices(L.shape); W={'Right':[(50,72,57),(55,72,57),(70,72,56),(85,70,55),(95,67,57),(105,67,59),(115,67,61),(125,68,63),(135,68,62)],'Left':[(48,70,116),(55,70,115),(70,70,115),(85,69,113),(95,69,111),(105,71,109),(115,72,109),(125,72,107),(135,72,107)]}; N=[]
    for s,w in W.items():
        w=np.array(w,float); zs=np.arange(V.shape[0]); cy,cx=np.interp(zs,w[:,0],w[:,1]),np.interp(zs,w[:,0],w[:,2]); d=np.sqrt((Y-cy[:,None,None])**2+(X-cx[:,None,None])**2); m=(d<5.2)&(Z>=w[0,0])&(Z<=w[-1,0])&(g>np.where(Z<112,82,58))&(g<230); m=nd.binary_opening(m,np.ones((1,3,3))); l,k=nd.label(m); m=l==np.bincount(l.ravel())[1:].argmax()+1; N.append((f'{s} internal jugular vein','vein',m,'#4d82f0')); print(s,m.sum())
    J['contrast']=True; addlabels('ct_s0021',J,V,L,N); ov('ct_s0021',[('ax',60),('ax',85),('ax',105),('ax',130),('cor',69),('sag',57)],'/tmp/ov.png:6',W=330)
