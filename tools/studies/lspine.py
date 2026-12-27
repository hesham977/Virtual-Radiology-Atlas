import sys; sys.path.insert(0,'/home/claude/r'); from mk import *; import SimpleITK as si
g=lambda f: si.GetArrayFromImage(si.DICOMOrient(si.ReadImage(f),'LPS'))[::-1]
A,M=g('src/sp/190_t2.mha').astype(float),g('src/sp/190_t2_m.mha'); hi=np.percentile(A[M>0],99.7)*.9; V=(np.clip(A/hi,0,1)**.8*255).astype(np.uint8)
O=['Fifth','Fourth','Third','Second','First']; vn=[f'{o} lumbar vertebra (L{5-i})' for i,o in enumerate(O)]+['Twelfth thoracic vertebra (T12)','Eleventh thoracic vertebra (T11)','Tenth thoracic vertebra (T10)']
dn=['L5–S1','L4–L5','L3–L4','L2–L3','L1–L2','T12–L1','T11–T12','T10–T11']; c1=['#e2c48c','#c9b07c']; 
E=[(vn[i],'bone',M==i+1,c1[i%2]) for i in range(8)]+[(f'Intervertebral disc {dn[i]}','cartilage',M==201+i,['#6fd3b0','#49b5d6'][i%2]) for i in range(8)]+[('Vertebral canal and dural sac','nerve',M==100,'#f6d65a')]
save('spd190','mr',V,(4.4,.72917,.72917),E,'lumbar','sag',dict(image_id='190',age=None,gender='f',magnetic_field_strength='1.5',repetition_time='3900',echo_time='106',slice_thickness='4',pathology='no_pathology'),dict(seq='t2',stations=1,src='spider',pts=[]))
from ov import ov; from gr import gr; ov('mr_spd190',[('sag',7),('sag',4)],'/tmp/ov.png:2',W=700); gr([('mr_spd190','sag',7,(0,384,120,384)),('mr_spd190','sag',6,(0,384,120,384)),('mr_spd190','sag',4,(0,384,120,384))],'/tmp/g1.png',3,640)
