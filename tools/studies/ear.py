"""ct_ear1: cone-beam CT of the right temporal bone ZETA of the OpenEar library (doi 10.5281/zenodo.1473724, CC BY 4.0), the bone of the "Real ear" of the 3D Anatomy Atlas.
   python3 tools/studies/ear.py CBCT_Unembedded.nrrd Segmentation.seg.nrrd <data-sec/ear of the Anatomy atlas>
The grid is that of the real ear (origin at the stapes, turned by 25 degrees to the planes of the body): x = -29.4 + .25 i (to the midline), front = 39.4 - .25 j, up = 29.2 - .25 k."""
import sys,json,gzip,zlib,math,os,re,numpy as np
from scipy import ndimage as N
import mk; mk.R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../data-rad/')
def nrrd(p):
    f=open(p,'rb'); h={}
    while True:
        l=f.readline().decode('latin1').rstrip('\r\n')
        if not l: break
        m=re.match(r'([^#:]+):=?\s*(.*)',l)
        if m: h[m[1]]=m[2]
    d=zlib.decompressobj(31).decompress(f.read()) if h['encoding'] in('gzip','gz') else f.read(); s=[int(x) for x in h['sizes'].split()][::-1]
    return h,np.frombuffer(d,{'short':'<i2','unsigned short':'<u2','unsigned char':'u1','uint8':'u1'}[h['type']]).reshape(s)
def geo(h):      # origin and step in right-anterior-superior millimetres
    v=[float(x) for x in re.findall(r'-?\d[\d.e-]*',h['space directions'])][-9:]; o=[float(x) for x in re.findall(r'-?\d[\d.e-]*',h['space origin'])]; f=np.array([-1,-1,1]) if 'left-posterior' in h['space'] else np.ones(3)
    return np.array(o)*f,np.array([v[0],v[4],v[8]])*f
SP=.25; nx,ny,nz=226,348,293; c,s=math.cos(math.radians(25)),math.sin(math.radians(25))
K,J,I=np.meshgrid(np.arange(nz,dtype=np.float32),np.arange(ny,dtype=np.float32),np.arange(nx,dtype=np.float32),indexing='ij'); X=-29.4+SP*I; Z=39.4-SP*J; Y=29.2-SP*K; del I,J,K
P=(33+Z*s+X*c,21.5-Y,22+Z*c-X*s)      # z, y, x of the scan
h,V=nrrd(sys.argv[1]); o,d=geo(h); print('scan',o,d,V.shape,V.min(),V.max()); V=N.gaussian_filter(V.astype(np.float32),.7)
at=lambda o,d:[(P[a]-o[2-a])/d[2-a] for a in range(3)]
v=N.map_coordinates(V,at(o,d),order=1,cval=-1000.,mode='constant').astype(np.float32); del V
# outlines: first the whole segmentation of the source, then the finer label volume of the real ear over it
h,S=nrrd(sys.argv[2]); 
if S.ndim==4: print('layers',S.shape)
seg={h[f'Segment{i}_Name']:(int(h.get(f'Segment{i}_LabelValue',1)),int(h.get(f'Segment{i}_Layer',i if S.ndim==4 else 0))) for i in range(60) if f'Segment{i}_Name' in h}; print(seg)
so,sd=geo(h); q=[np.rint(a).astype(np.int32) for a in at(so,sd)]; n3=S.shape[:3]; ok=(q[0]>=0)&(q[1]>=0)&(q[2]>=0)&(q[0]<n3[0])&(q[1]<n3[1])&(q[2]<n3[2])
def src(name):
    l,y=seg[name]; A=S[...,y] if S.ndim==4 else S; m=np.zeros(v.shape,bool); m[ok]=A[q[0][ok],q[1][ok],q[2][ok]]==l; return m
M=json.load(open(sys.argv[3]+'/index.json'))['l']; L=np.frombuffer(gzip.open(sys.argv[3]+'/labels.bin.gz').read(),np.uint8).reshape(M['n'][::-1])
q2=[np.rint((a-M['o'][i])/M['h']).astype(np.int32) for i,a in((2,Z),(1,Y),(0,X))]; ok2=np.ones(v.shape,bool)
for a,n in zip(q2,M['n'][::-1]): ok2&=(a>=0)&(a<n)
F=np.zeros(v.shape,np.uint8); F[ok2]=L[q2[0][ok2],q2[1][ok2],q2[2][ok2]]; ID={b:int(a) for a,b in M['names'].items()}
del X,Y,Z,P,q2
OUT=dict(eac='External Auditory Canal',ica='Carotis Interna',fac='Facial Nerve')      # parts that go on beyond the photographs
bone=src('Bone')|(F==ID['bone']); l,n=N.label(bone); z=np.bincount(l.ravel()); z[0]=0; bone=(z>2000)[l]
near=N.distance_transform_edt(~bone)*SP; body=N.binary_fill_holes(N.binary_erosion(np.pad(near<2.5,12),iterations=8))[12:-12,12:-12,12:-12]; keep=N.distance_transform_edt(~body)*SP<1.5      # the bone with its air spaces; outside it the picture is left blank
v[~keep]=-1000
# air cells: air inside the bone that has no name yet
named=(F>0)&(F!=ID['bone'])&(F!=ID['dura']); solid=bone|(v>150); ring=np.zeros(v.shape,np.uint8)
for ax in range(3):      # a cell is ringed by bone in at least two of the three planes
    w=np.moveaxis(solid,ax,0); r=np.moveaxis(ring,ax,0)
    for k in range(len(w)): r[k]+=N.binary_fill_holes(N.binary_dilation(w[k]))&~w[k]
dura=(F==ID['dura'])|(src('Sinus Dura')&~ok2); closed=ring>1; air=closed&(v<-150)&(N.distance_transform_edt(body)*SP>1.2)&~named&~dura&~src('External Auditory Canal')&~src('Carotis Interna')&~src('Facial Nerve')&~src('Cochleovestibular nerve')
l,n=N.label(air); z=np.bincount(l.ravel()); z[0]=0; air=(z>60)[l]; cells=air|(F==ID['cells'])
bn=(bone|((near<.6)&(v>250)&~named))&~cells
T=[('Right temporal bone','bone',bn,None),('Cranial dura mater','nerve',dura&(near<1.01)&~bone,'#9fb7d8'),('Air cells of the temporal bone','resp',cells,'#b9dbe6')]
for k,n,g,col in (('eac','External acoustic meatus','resp','#e6b895'),('tymp','Tympanic cavity','resp','#8fd0dc'),('antr','Mastoid antrum','resp','#5fb4d6'),('drum','Tympanic membrane','nerve','#f0a994'),('mal','Malleus','bone','#f3e3b3'),('inc','Incus','bone','#ff9d5c'),('sta','Stapes','bone','#ff6a4a'),('vest','Vestibule of the bony labyrinth','nerve','#7f8fe6'),('acan','Anterior semicircular canal','nerve','#58c78a'),('pcan','Posterior semicircular canal','nerve','#3fa7a0'),('lcan','Lateral semicircular canal','nerve','#a5d45c'),('crus','Common bony limb of the semicircular canals','nerve','#2f8f6a'),('sv','Scala vestibuli of the cochlea','nerve','#c79bf0'),('st','Scala tympani of the cochlea','nerve','#8d5fd0'),('iam','Right internal acoustic meatus','nerve','#d9d2b8'),('cvn','Vestibulocochlear nerve','nerve','#f4d23c'),('cocn','Cochlear nerve','nerve','#e86bb0'),('vesn','Vestibular nerve','nerve','#7ddc5a'),('fac','Facial nerve','nerve','#ffe14d'),('chor','Chorda tympani','nerve','#ffb02e'),('ica','Right internal carotid artery','artery',None)): T.append((n,g,(F==ID[k])|(src(OUT[k])&~ok2 if k in OUT else False),col))
lut=np.linspace(-1000,3000,256)
print(np.percentile(v[bone],[1,10,50,90,99]))
add='Cone-beam CT of an isolated right temporal bone of a body donor: the same bone as the "Real ear" of the 3D Anatomy Atlas. Grey values of cone-beam CT are not Hounsfield units. Nerves, the drum and the dura are hardly seen on it: their outlines come from photographs of slices of this bone. Air cells outside the photographed part were traced here from their air.'
o=dict(n='OpenEar library, specimen ZETA',u='https://doi.org/10.5281/zenodo.1473724',c='Sieber D, Erfurt P, John S, et al. Sci Data 2019;6:180297',l=['CC BY 4.0','licenses/by/4.0/'],id='specimen ZETA',a='Turned by 25 degrees to the planes of the body, resampled to 0.25 mm and stored in 8 bits for this atlas; outlines of the library, divided further for this atlas.')
_L,_,mb=mk.save('ear1','ct',mk.quant(v,lut),(SP,)*3,T,'ear','ax',dict(image_id='ZETA',age=None,gender='',manufacturer='',scanner_model='',kvp='',slice_thickness=str(SP),pathology=''),dict(contrast=False,win='bone',cb=1,add=add,o=o),lut,dict(soft=[40,400],lung=[-600,1500],bone=[700,3400],brain=[40,80],liver=[70,160]))
f=mk.R+'ct_ear1.json'; j=json.load(open(f)); j['mb']=round(mb,1); [e.update(ml=round(float((_L==e['id']).sum())*SP**3/1000,3)) for e in j['labels'] if e['ml']<1]; json.dump(j,open(f,'w'),ensure_ascii=False,separators=(',',':'))
