import json,os,re
R='/home/claude/r/vra/'; D=R+'data-rad/'
J=lambda k:json.load(open(f'{D}{k}.json'))
def W(k,j): json.dump(j,open(f'{D}{k}.json','w'),ensure_ascii=False,separators=(',',':'))
mb=lambda k:round(sum(os.path.getsize(f'{D}{k}.{a}.bin.gz') for a in('img','lab'))/1e6,1)
ADD={'ct_s0021':'Neck muscles were outlined with the open TotalSegmentator head and neck models; the internal jugular veins were traced from the contrast medium. Checked slice by slice for this atlas.',
'ct_s0115':'The trachea and the bronchi down to the lobar bronchi were traced from their air for this atlas.',
'ct_s0287':'The arteries were traced from the contrast medium for this atlas; only the left leg is shown.',
'ct_s0617':'Added for this atlas: hepatic and portal vein branches, coeliac trunk, splenic, superior mesenteric and renal vessels traced from the contrast medium; muscles of the abdominal wall outlined with the open TotalSegmentator abdominal muscle model (transversus abdominis: the inner layer, traced here). Liver segments are flat planes laid through the hepatic veins, the umbilical fissure and the division of the portal vein: a teaching approximation of Couinaud\'s scheme.'}
SRC={'mr_t17t':'ds003563','mr_tof7t':'ds003563'}
for k,t in ADD.items(): j=J(k); j['add']=t; W(k,j)
j=J('mr_t17t'); j['pts']=[]; W('mr_t17t',j)
# named points of the scenes also belong to the study itself, where they lie on its own plane
S=json.load(open(R+'data/scenes.json')) if os.path.exists(R+'data/scenes.json') else []
NEW='mr_t17t mr_spd190 ct_vhfoot ct_vhknee ct_s0287 ct_s0617'.split()
for k in NEW:
    j=J(k); a={'ax':2,'cor':1,'sag':0}[j['plane']]; P=[]
    for s in S:
        for e in s['st']:
            if e['s']==k and e['p']==j['plane']:
                for n,x,y in e.get('q',[]):
                    p=[n]+({2:[x,y,e['k']],1:[x,e['k'],y],0:[e['k'],x,y]}[a]); P+=[p] if p not in P else []
    if P: j['pts']=P
    else: j.pop('pts',None)
    W(k,j)
for k in 'mr_tof7t mr_hvsmr27 mr_knax mr_kncor'.split():
    j=J(k)
    if 'pts' in j and not j['pts']: j.pop('pts'); W(k,j)
C=json.load(open(D+'cases.json'))
def put(m,i,reg,sex,age,after,**x):
    k=f'{m}_{i}'; C[m]=[c for c in C[m] if c['id']!=i]; e=dict(id=i,reg=reg); 
    if sex: e['sex']=sex
    if age is not None: e['age']=age
    e['mb']=mb(k); e.update(x); p=next(q for q,c in enumerate(C[m]) if c['id']==after)+1; C[m].insert(p,e)
put('ct','s0617','abdpv','m',57,'s0119'); put('ct','vhknee','knee','m',38,'s1121'); put('ct','s0287','legcta','m',80,'vhknee'); put('ct','vhfoot','anklefoot','m',38,'s0287')
put('mr','t17t','brain','m',None,'s0055',seq='t1_7t'); put('mr','tof7t','braincta','m',None,'t17t',seq='tof'); put('mr','spd190','lumbar','f',None,'s0607',seq='t2'); put('mr','hvsmr27','heart','',17,'s0288',seq='bssfp',ped=True)
put('mr','knsag','kneesag','f',70,'s0379',seq='ge3d'); put('mr','kncor','kneecor','f',70,'knsag',seq='ge3d'); put('mr','knax','kneeax','f',70,'kncor',seq='ge3d')
for i,k in (('s0021','ct_s0021'),('s0115','ct_s0115')):
    for c in C['ct']:
        if c['id']==i: c['mb']=mb(k)
json.dump(C,open(D+'cases.json','w'),ensure_ascii=False,separators=(',',':')); print({m:len(C[m]) for m in C},[ (c['id'],c['mb']) for m in('ct','mr') for c in C[m]][-30:])
