import sys; sys.path.insert(0,'/home/claude/r'); import re; src=open('/home/claude/r/abd.py').read().replace("X>93+(Z<160)*(160-Z)*1.2","X>ix-9").replace("&(Y<152)","&(Y<iy+7)"); exec(src.split("if __name__=='__main__'")[0])
off=np.array([Z0,Y0,X0]); W=lambda P:[(z-Z0,y-Y0,x-X0) for z,x,y in P]
def tube(P,r,lo,hi,free=None):
    cost=1/np.clip((g-60)/100,.05,1.5)**2; cost[g>330]=30; pts=W(P); path=[]
    for p,q in zip(pts,pts[1:]):
        l=np.maximum(np.minimum(p,q)-np.array([3,10,10]),0); h=np.minimum(np.maximum(p,q)+np.array([4,11,11]),a.shape); s=tuple(slice(u,v) for u,v in zip(l,h)); m=MCP_Geometric(cost[s]); m.find_costs([tuple(np.array(p)-l)]); path+=[tuple(np.array(t)+l) for t in m.traceback(tuple(np.array(q)-l))]
    t=np.zeros(a.shape,bool); t[tuple(np.array(path).T)]=True; d=edt(~t); return ((d<=r)&(g>lo)&(g<hi))|(d<1.01)
ce=tube([(182,138,132),(184,137,127),(184,134,117)],2.2,105,400); sma=tube([(190,133,131),(193,134,124),(196,135,121),(200,134,117),(204,135,115),(208,135,113),(212,138,112),(216,137,113)],2.4,95,400)
sp_a=tube([(184,137,127),(182,141,133),(180,150,140),(179,157,148)],1.8,100,400)
lrv=tube([(201,122,128),(201,132,125),(200,145,128),(200,155,138),(200,160,146)],3.4,100,175)|tube([(204,122,128),(204,135,124),(204,150,132),(206,155,141),(208,156,147)],3.4,100,175); lrv&=~AO&~IV
rrv=tube([(204,112,133),(205,104,138),(207,102,141),(210,100,148)],3.6,100,190)&~IV
smv=PVM&(Z>=199)|tube([(204,126,112),(208,127,109),(212,127,109),(216,127,108),(224,127,108),(230,132,108)],3.6,120,400); spv=PVM&(X>=132)&(Z<199)&~smv; pv=PVM&~smv&~spv
# branches inside the liver, shared out between the hepatic veins and the portal vein by the way through the lumen
md=np.median(a[LV]); lv=nd.binary_dilation(LV,iterations=2); v=lv&(g>md+24)&~IV&(M!=K['gallbladder']); v=nd.binary_opening(v,iterations=1)|(v&(g>md+40)); l,k=nd.label(v,np.ones((3,3,3))); s=nd.sum(v,l,range(k+1)); v&=s[l]>60
near=lambda P:[tuple(np.argwhere(v)[np.argmin(((np.argwhere(v)-np.array(p))**2).sum(1))]) for p in W(P)]
SD=[('Right hepatic vein',near(RHV[1:9])),('Middle hepatic vein',near(MHV[1:9])),('Left hepatic vein',near([(146,112,121),(150,112,118),(154,117,110),(158,119,106)])),('p',near([(178,85,130),(178,95,130),(174,97,118),(170,98,108),(166,102,112),(174,65,128),(170,64,130),(166,65,130),(162,60,130),(182,85,150)])+[tuple(q) for q in np.argwhere(pv&v)[::20]])]
D=np.full(a.shape,1e9); O=np.zeros(a.shape,np.uint8)
for i,(n,q) in enumerate(SD): d,_=MCP_Geometric(np.where(v,1.,25.)).find_costs(q); m=v&(d<D)&(d<90); D[m]=d[m]; O[m]=i+1
pv|=(O==4)
E=[]; used={'liver','portal_vein_and_splenic_vein'}
for k_,i in K.items():
    m=M==i
    if i==0 or k_ in used or m.sum()<150: continue
    if k_ not in T: print('no name',k_); continue
    E.append((*T[k_][:2],m,T[k_][2]))
RN=['','I','II','III','IV','V','VI','VII','VIII']; SC=['','#f4f1de','#ffb347','#6ea8ff','#7ae582','#e07fd0','#ff6b6b','#ffd23f','#4cc9c0']; WN=['','I (caudate lobe)','II (left lateral superior)','III (left lateral inferior)','IV (left medial)','V (right anterior inferior)','VI (right posterior inferior)','VII (right posterior superior)','VIII (right anterior superior)']
E+=[('Liver segment '+WN[i],'dig',S==i,SC[i]) for i in range(1,9)]
V_='#4d82f0'; E+=[('Right hepatic vein','vein',O==1,'#2f5fd8'),('Middle hepatic vein','vein',O==2,'#5fa0ff'),('Left hepatic vein','vein',O==3,'#8fd0ff'),('Hepatic portal vein and its branches','vein',pv,'#a06be0'),('Splenic vein','vein',spv,'#7f8cff'),('Superior mesenteric vein','vein',smv,'#5a78e8'),('Left renal vein','vein',lrv,'#39c0e0'),('Right renal vein','vein',rrv,'#39a0e0'),('Celiac trunk','artery',ce,'#ff8a5c'),('Splenic artery','artery',sp_a,'#ffb08a'),('Superior mesenteric artery','artery',sma,'#ff5d8f')]
try:
    B=flip(np.asanyarray(load('seg/s0617_952.nii.gz').dataobj)).astype(int)[Z0:Z1,Y0:Y1,X0:X1]; fr=(M==0)
    crest=min(np.nonzero((M==K['hip_right'])|(M==K['hip_left']))[0]); up=np.indices(M.shape)[0]<crest+4
    body=np.isin(B,(13,14)); d_,q_=edt(~body,return_indices=True); cy,cx=np.nonzero(M[60]>0); C0=np.array([np.median(cy),np.median(cx)])
    yy,xx=np.indices(M.shape)[1:]; rin=np.hypot(yy-C0[0],xx-C0[1]); inner=rin<rin[tuple(q_)]-.4
    tv=(d_<=4.5)&(d_>0)&inner&(g>5)&(g<110)&fr&(B==0); tv=nd.binary_opening(tv,np.ones((2,2,2))); print('transversus',tv.sum())
    for s,i in (('Right',0),('Left',1)):
        for n,k_,c in (('rectus abdominis',3,'#ff8f6b'),('external oblique',11,'#ffd23f'),('internal oblique',13,'#7ae582'),('quadratus lumborum',21,'#c58bf0'),('latissimus dorsi',7,'#b0584e'),('serratus anterior',5,'#e0a96d')):
            m=big((B==k_+i)&fr,.1); E.append((f'{s} {n}','muscle',m,c)); print(s,n,m.sum())
        E.append((f'{s} transversus abdominis','muscle',big(tv&(B[tuple(q_)]==13+i),.05),'#6fb7ff'))
        E.append((f'{s} psoas major','muscle',big(((B==19+i)|(up&(M==K['iliopsoas_'+s.lower()])))&(fr|(M==K['iliopsoas_right'])|(M==K['iliopsoas_left'])),.1),'#ff9cc8'))
except FileNotFoundError: print('walls later')
lu=lut_ct(); CS=dict(image_id='s0617',age=57,gender='m',study_type='ct thorax-abdomen-pelvis',manufacturer='siemens',scanner_model='',kvp='',slice_thickness='',pathology='no_pathology')
import csv; r=next(r for r in csv.reader(open('/tmp/tsmeta.csv',encoding='utf-8-sig'),delimiter=';') if r[0]=='s0617'); CS.update(manufacturer=r[6],scanner_model=r[7],kvp=r[8])
save('s0617','ct',quant(a,lu),(1.5,)*3,E,'abdpv','ax',CS,dict(contrast=True,pts=[]),lu)
from ov import ov; ov('ct_s0617',[('ax',z) for z in (105,118,130,145,158,170)]+[('cor',56),('cor',95)],'/tmp/ov.png:3',W=640)
