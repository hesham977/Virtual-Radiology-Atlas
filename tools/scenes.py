"""data/scenes.json: ready-made scenes; every stop names a study, a plane, a slice, the structures that are coloured and named points"""
import sys,json,re; sys.path.insert(0,'/home/claude/r'); from gr import *
B=lambda *a:[s+x for x in a for s in('Right ','Left ')]; R=[]
def S(reg,t,st,n,c): R.append(dict(reg=reg,t=t,st=st,n=n,cl=c))
br,tf='mr_t17t','mr_tof7t'
nuc=B('caudate nucleus','putamen','globus pallidus','thalamus')
S('Brain','Deep nuclei and internal capsule',[
 (br,'ax',128,nuc,[('Anterior limb of internal capsule',91,101),('Genu of internal capsule',104,118),('Posterior limb of internal capsule',94,131),('Genu of corpus callosum',115,86),('Septum pellucidum',116,104),('Columns of fornix',115,118),('Third ventricle',115,133),('Pineal gland',115,163),('Insula',61,125)],'Axial, level of the interventricular foramina'),
 (br,'ax',136,nuc+B('nucleus accumbens'),[('Anterior commissure',116,117)],'Axial, level of the anterior commissure'),
 (br,'cor',120,nuc+B('amygdaloid body'),[('Columns of fornix',111,132)],'Coronal, through the anterior thalamus')],
 ['The **caudate nucleus** forms the lateral wall of the frontal horn; the **thalamus** forms the lateral wall of the third ventricle.','**Putamen + globus pallidus = lentiform nucleus**; caudate nucleus + putamen = striatum.','The **internal capsule** lies between the caudate nucleus and thalamus medially and the lentiform nucleus laterally: anterior limb, genu, posterior limb.','The insula is lateral to the putamen, separated from it by the external capsule, claustrum and extreme capsule.'],
 'The lenticulostriate branches of the middle cerebral artery supply much of the striatum and internal capsule: a small lacunar infarct in the posterior limb can give a pure motor hemiparesis of the opposite side.')
S('Brain','Ventricular system',[
 (br,'ax',123,B('lateral ventricle')+['Third ventricle'],[],'Axial, bodies and frontal horns of the lateral ventricles'),
 (br,'cor',138,B('lateral ventricle','inferior horn of lateral ventricle')+['Third ventricle'],[],'Coronal, third ventricle between the two thalami'),
 (br,'sag',115,['Third ventricle','Fourth ventricle','Corpus callosum (middle part)','Fornix'],[('Cerebral aqueduct',166,142),('Pineal gland',165,128)],'Median sagittal, third ventricle to fourth ventricle'),
 (br,'ax',171,['Fourth ventricle','Pons'],[],'Axial, fourth ventricle behind the pons')],
 ['Flow of cerebrospinal fluid: lateral ventricles → **interventricular foramina** → third ventricle → **cerebral aqueduct** → fourth ventricle → median and lateral apertures → subarachnoid space.','The frontal horn, body, occipital horn and temporal (inferior) horn make up each lateral ventricle.','On this T1 image cerebrospinal fluid is dark.'],
 'A block at the narrow cerebral aqueduct enlarges the lateral and third ventricles while the fourth ventricle stays of normal size (non-communicating hydrocephalus).')
S('Brain','Medial temporal lobe',[
 (br,'cor',138,B('hippocampus','inferior horn of lateral ventricle'),[],'Coronal, body of the hippocampus'),
 (br,'cor',124,B('amygdaloid body','hippocampus'),[],'Coronal, amygdaloid body'),
 (br,'sag','Left hippocampus',B('hippocampus','amygdaloid body','inferior horn of lateral ventricle'),[],'Sagittal, long axis of the left hippocampus')],
 ['The **hippocampus** lies in the floor of the inferior horn of the lateral ventricle.','The **amygdaloid body** lies in front of and above the head of the hippocampus, at the tip of the inferior horn.','The parahippocampal gyrus is below and medial; its hook in front is the uncus.'],
 'Atrophy of the hippocampus with widening of the inferior horn is an early imaging sign in Alzheimer disease; hippocampal sclerosis is a common cause of temporal lobe epilepsy.')
S('Brain','Brainstem',[
 (br,'sag',115,['Midbrain','Pons','Medulla oblongata','Fourth ventricle'],[('Tectum of midbrain (quadrigeminal plate)',166,137),('Cerebral aqueduct',166,142),('Mammillary body',133,145),('Basilar artery',134,159),('Vermis of cerebellum',204,151),('Splenium of corpus callosum',166,110),('Interthalamic adhesion',137,122)],'Median sagittal'),
 (br,'ax',147,['Midbrain']+B('hippocampus'),[('Right cerebral peduncle',97,141),('Left cerebral peduncle',131,141),('Mammillary bodies',111,133),('Right optic tract',100,125),('Left optic tract',128,126),('Interpeduncular fossa',114,143),('Tectum of midbrain (quadrigeminal plate)',107,166),('Right posterior cerebral artery',89,150)],'Axial, midbrain'),
 (br,'ax',160,['Pons','Fourth ventricle'],[('Basilar artery',112,133),('Right superior cerebellar peduncle',104,176),('Left superior cerebellar peduncle',126,176)],'Axial, upper pons'),
 (br,'ax',171,['Pons','Fourth ventricle']+B('cerebellar cortex','cerebellar white matter'),[('Right middle cerebellar peduncle',91,170),('Left middle cerebellar peduncle',139,170)],'Axial, middle cerebellar peduncles')],
 ['From above downwards: **midbrain, pons, medulla oblongata**.','The superior, middle and inferior cerebellar peduncles join the cerebellum to the midbrain, pons and medulla; the middle one is the largest.','The basilar artery runs in the basilar sulcus on the front of the pons.'],
 'Downward herniation of the uncus presses on the oculomotor nerve and the cerebral peduncle: dilated pupil on the same side with weakness, usually of the opposite side.')
al=lambda *a:['Right '+x for x in a]+['Left '+x for x in a]
mid='middle cerebral artery: ';ant='anterior cerebral artery: ';pos='posterior cerebral artery: '
AR=al('internal carotid artery',mid+'M1 segment',mid+'M2 segment and branches',ant+'A1 segment',pos+'P1 segment',pos+'P2 segment and branches','superior cerebellar artery')+['Anterior cerebral arteries: A2 segment','Basilar artery','Left posterior communicating artery']
S('Brain','Circle of Willis',[
 (tf,'ax',95,al('internal carotid artery',pos+'P1 segment',pos+'P2 segment and branches','superior cerebellar artery')+['Basilar artery','Left posterior communicating artery'],[],'Axial thick slab, posterior part of the circle',dict(m=16)),
 (tf,'ax',88,AR,[],'Axial projection of the whole circle',dict(m=60)),
 (tf,'ax',93,al('internal carotid artery',mid+'M1 segment',ant+'A1 segment')+['Anterior cerebral arteries: A2 segment'],[],'Axial thick slab, anterior part of the circle',dict(m=10)),
 (tf,'cor',115,al('internal carotid artery',mid+'M1 segment',mid+'M2 segment and branches',ant+'A1 segment')+['Anterior cerebral arteries: A2 segment'],[],'Coronal projection: division of the internal carotid arteries',dict(m=30))],
 ['The cerebral arterial circle joins the two **internal carotid** arteries and the **basilar** artery around the optic chiasma and interpeduncular fossa.','Members: anterior communicating artery, A1 segments, internal carotid arteries, posterior communicating arteries, P1 segments.','A complete, symmetrical circle is found in only a part of the population. In this person only the left posterior communicating artery is large enough to be outlined.','Time-of-flight MR angiography shows flowing blood as bright without contrast medium. A thick slab shows the brightest point of many slices together.'],
 'Saccular aneurysms arise mostly at branching points of the circle, the anterior communicating artery and the origin of the posterior communicating artery being among the commonest sites; an aneurysm at the latter can compress the oculomotor nerve.')
S('Brain','Internal carotid artery and M1',[
 (tf,'cor',115,al('internal carotid artery',mid+'M1 segment',ant+'A1 segment'),[],'Coronal thick slab, division of the internal carotid artery',dict(m=18)),
 (tf,'ax',93,al('internal carotid artery',mid+'M1 segment',mid+'M2 segment and branches'),[],'Axial thick slab, M1 in the stem of the lateral sulcus',dict(m=14)),
 (br,'cor',120,B('putamen','globus pallidus','caudate nucleus'),[('Right internal carotid artery',103,167),('Left internal carotid artery',126,167)],'Coronal T1, the arteries below the brain')],
 ['The internal carotid artery ends lateral to the optic chiasma by dividing into the **anterior** and **middle cerebral** arteries.','**M1** runs laterally in the stem of the lateral sulcus and gives the lenticulostriate arteries upwards to the basal nuclei.','At the insula it becomes the M2 segments.'],
 'Occlusion of M1 causes weakness and sensory loss of the opposite face and arm, with aphasia when the dominant hemisphere is involved; it is a main target of mechanical thrombectomy.')
nk='ct_s0021'
S('Neck','Carotid arteries and jugular veins',[
 (nk,'ax',117,B('common carotid artery','internal jugular vein','sternocleidomastoid')+['Thyroid gland'],[('Trachea',87,58)],'Axial, level of the thyroid gland'),
 (nk,'ax',95,B('common carotid artery','internal jugular vein','sternocleidomastoid'),[],'Axial, level of C6'),
 (nk,'cor',68,B('common carotid artery','internal jugular vein')+['Thyroid gland'],[],'Coronal, along the vessels')],
 ['The **carotid sheath** holds the common (higher up the internal) carotid artery medially, the internal jugular vein laterally and the vagus nerve behind and between them.','It lies deep to the sternocleidomastoid.','The common carotid artery usually divides at the level of the upper border of the thyroid cartilage (C3–C4).'],
 'The internal jugular vein is punctured for central venous access lateral to the carotid pulse; ultrasound guidance shows the compressible vein beside the round, pulsating artery.')
S('Neck','Scalene muscles and carotid vessels, left side',[
 (nk,'ax',111,['Left scalenus anterior','Left scalenus medius','Left scalenus posterior','Left sternocleidomastoid','Left levator scapulae','Left common carotid artery','Left internal jugular vein','Left longus colli and longus capitis'],[],'Axial, lower neck'),
 (nk,'ax',125,['Left scalenus anterior','Left scalenus medius','Left scalenus posterior','Left common carotid artery','Left internal jugular vein','Left first rib'],[],'Axial, near the first rib'),
 (nk,'cor','Left scalenus medius',['Left scalenus anterior','Left scalenus medius','Left scalenus posterior','Left first rib'],[],'Coronal, from the transverse processes to the first ribs')],
 ['**Scalenus anterior** and **scalenus medius** descend from the cervical transverse processes to the first rib; scalenus posterior reaches the second rib.','The roots of the **brachial plexus** and the **subclavian artery** pass between scalenus anterior and medius (interscalene gap).','The **phrenic nerve** descends on the front of scalenus anterior; the subclavian vein passes in front of that muscle.'],
 'Narrowing of the interscalene gap, for example by a cervical rib, can compress the lower trunk of the brachial plexus or the subclavian artery (thoracic outlet syndrome). Interscalene nerve block is given in this gap.')
wb='ct_s0790'
S('Shoulder','Left shoulder girdle',[
 (wb,'ax',192,['Left scapula','Left humerus','Left clavicle'],[('Glenoid cavity',242,120),('Intertubercular sulcus',250,97),('Lesser tubercle of humerus',243,97),('Greater tubercle of humerus',258,96),('Subscapularis',215,126),('Infraspinatus',233,140),('Deltoid',270,112)],'Axial, glenohumeral joint'),
 (wb,'ax',180,['Left scapula','Left humerus','Left clavicle'],[('Coracoid process',230,98),('Spine of scapula',226,137),('Head of humerus',252,105),('Supraspinatus',222,130)],'Axial, coracoid process and spine of scapula'),
 (wb,'cor',118,['Left scapula','Left humerus','Left clavicle'],[('Acromion',250,168),('Acromioclavicular joint',240,168),('Head of humerus',252,187),('Glenoid cavity',242,190)],'Coronal, acromioclavicular and glenohumeral joints',dict(b=[185,155,280,235]))],
 ['The girdle is formed by the **clavicle** and **scapula**; it meets the trunk only at the sternoclavicular joint.','The large humeral head faces a small, shallow glenoid cavity: great mobility at the price of stability, which depends on the rotator cuff.','Subscapularis lies in front of the scapula; supraspinatus above and infraspinatus below its spine.'],
 'The shoulder is the most often dislocated large joint; the head usually passes forwards and downwards and may injure the axillary nerve.')
S('Shoulder','Sternoclavicular joints',[
 (wb,'ax',197,B('clavicle')+['Sternum','Brachiocephalic trunk','Left brachiocephalic vein','Right brachiocephalic vein','Trachea and main bronchi'],[('Right sternoclavicular joint',131,81),('Left sternoclavicular joint',157,81),('Manubrium of sternum',143,78)],'Axial'),
 (wb,'cor',80,B('clavicle')+['Sternum'],[('Jugular notch',144,193),('Right sternoclavicular joint',130,197),('Left sternoclavicular joint',157,197)],'Coronal')],
 ['The sternal end of the clavicle meets the **manubrium** and the first costal cartilage; it is a saddle-shaped synovial joint with a complete **articular disc**.','It is the only synovial joint between the upper limb and the trunk.','Directly behind the joints lie the brachiocephalic veins, the great arteries and the trachea.'],
 'A posterior dislocation of the sternoclavicular joint is rare but dangerous, because the medial end of the clavicle can press on the trachea and great vessels.')
ch='ct_s0115'; bro=['Trachea','Right main bronchus','Right superior lobar bronchus','Bronchus intermedius','Right middle lobar bronchus','Right inferior lobar bronchus','Left main bronchus','Left superior lobar bronchus','Left inferior lobar bronchus']
S('Thorax','Carina and bronchi',[
 (ch,'ax',87,bro+['Aorta','Superior vena cava'],[('Carina of trachea',150,101)],'Axial, division of the trachea','lung'),
 (ch,'ax',92,bro+['Aorta','Superior vena cava'],[],'Axial, right superior lobar bronchus','lung'),
 (ch,'cor',99,bro,[],'Coronal, main bronchi','lung')],
 ['The trachea divides at the **carina**, at about the level of the sternal angle (T4–T5), lower on deep inspiration.','The **right main bronchus** is wider, shorter and more vertical than the left.','Right: superior lobar bronchus and bronchus intermedius, which gives the middle and inferior lobar bronchi. Left: superior and inferior lobar bronchi.'],
 'Inhaled foreign bodies pass more often into the right bronchial tree. Widening of the angle at the carina may point to enlarged lymph nodes or an enlarged left atrium.')
gv=['Aorta','Brachiocephalic trunk','Left common carotid artery','Left subclavian artery','Superior vena cava','Right brachiocephalic vein','Left brachiocephalic vein']
S('Thorax','Great vessels',[
 (ch,'ax',52,gv+['Trachea'],[],'Axial, the three branches of the arch'),
 (ch,'ax',68,gv+['Trachea'],[],'Axial, arch of the aorta'),
 (ch,'ax',84,gv+['Trachea'],[('Ascending aorta',147,73),('Descending aorta',166,118)],'Axial, below the arch'),
 (ch,'cor',76,gv,[],'Coronal, ascending aorta and arch')],
 ['Branches of the arch from right to left: **brachiocephalic trunk, left common carotid artery, left subclavian artery**.','The two brachiocephalic veins join behind the right first costal cartilage to form the **superior vena cava**, on the right of the ascending aorta.','The arch begins and ends at the level of the sternal angle.'],
 'Dissection of the ascending aorta (Stanford type A) is a surgical emergency; the descending aorta alone is type B. The arterial phase of CT angiography shows both.')
S('Thorax','Lobes of the lungs',[
 (ch,'ax',100,['Superior lobe of right lung','Middle lobe of right lung','Inferior lobe of right lung','Superior lobe of left lung','Inferior lobe of left lung'],[],'Axial, level of the lung roots','lung'),
 (ch,'sag',92,['Superior lobe of right lung','Middle lobe of right lung','Inferior lobe of right lung'],[],'Sagittal, right lung: oblique and horizontal fissures','lung'),
 (ch,'sag',212,['Superior lobe of left lung','Inferior lobe of left lung'],[],'Sagittal, left lung: oblique fissure','lung'),
 (ch,'cor',95,['Superior lobe of right lung','Middle lobe of right lung','Inferior lobe of right lung','Superior lobe of left lung','Inferior lobe of left lung'],[],'Coronal','lung')],
 ['Right lung: three lobes, parted by the **oblique** and **horizontal** fissures. Left lung: two lobes and one oblique fissure; the lingula belongs to the superior lobe.','The inferior lobes lie mostly behind; the middle lobe lies in front, against the heart.'],
 'In consolidation of the middle lobe the right border of the heart becomes blurred on a frontal radiograph; in the inferior lobe the diaphragm becomes blurred (silhouette sign).')
S('Thorax','Cervicothoracic outlet',[
 (ch,'ax',22,B('clavicle','first rib','subclavian artery','common carotid artery')+['Trachea','Esophagus','Superior lobe of right lung','Superior lobe of left lung'],[],'Axial, apices of the lungs'),
 (ch,'ax',28,B('clavicle','first rib','subclavian artery','common carotid artery','brachiocephalic vein')+['Trachea','Esophagus'],[],'Axial, superior thoracic aperture'),
 (ch,'cor',88,B('first rib','subclavian artery','common carotid artery')+['Trachea'],[],'Coronal')],
 ['The **superior thoracic aperture** is bounded by the first thoracic vertebra, the first ribs with their cartilages and the upper border of the manubrium.','The trachea lies in front of the oesophagus; the great vessels pass on both sides.','The apex of the lung rises above the medial third of the clavicle into the root of the neck.'],
 'A tumour of the lung apex (Pancoast) can invade the lower roots of the brachial plexus and the cervicothoracic (stellate) ganglion: pain in the arm and Horner syndrome.')
ht='mr_hvsmr27'; hc=['Right atrium','Right ventricle','Left atrium','Left ventricle','Myocardium of left ventricle']
S('Thorax','Pulmonary trunk and its division',[
 (ch,'ax',100,['Aorta','Superior vena cava','Left main bronchus','Bronchus intermedius'],[('Pulmonary trunk',162,80),('Right pulmonary artery',146,90),('Left superior pulmonary vein',180,92),('Left pulmonary artery, descending part',189,105)],'Axial CT, right pulmonary artery behind the ascending aorta'),
 (ch,'ax',92,['Aorta','Superior vena cava','Left main bronchus','Right main bronchus'],[('Left pulmonary artery',178,97),('Pulmonary trunk',162,84)],'Axial CT, left pulmonary artery'),
 (ht,'ax',62,['Pulmonary trunk and arteries','Aorta','Superior vena cava'],[],'Axial MRI, pulmonary trunk to left pulmonary artery'),
 (ht,'ax',80,['Pulmonary trunk and arteries','Right ventricle','Aorta','Superior vena cava'],[],'Axial MRI, right pulmonary artery')],
 ['The pulmonary trunk begins at the right ventricle, lies first in front and then to the **left of the ascending aorta** and divides below the arch.','The **right pulmonary artery** passes behind the ascending aorta and superior vena cava; the **left** arches over the left main bronchus.','The CT was timed for the aorta, so the pulmonary arteries are less bright here.'],
 'A saddle embolus lies across the division of the pulmonary trunk. CT pulmonary angiography is timed so that the pulmonary arteries are the brightest vessels.')
S('Thorax','Chambers of the heart (MRI)',[
 (ht,'ax',140,hc+['Aorta'],[],'Axial, four chambers'),
 (ht,'ax',103,hc+['Aorta'],[],'Axial, root of the aorta'),
 (ht,'cor',170,hc+['Aorta','Pulmonary trunk and arteries'],[],'Coronal, left ventricle to ascending aorta'),
 (ht,'sag',105,hc+['Pulmonary trunk and arteries'],[],'Sagittal, right ventricle in front of the left')],
 ['The **right ventricle** is the most anterior chamber, the **left atrium** the most posterior, next to the oesophagus and descending aorta.','The right atrium forms the right border of the heart; the left ventricle forms the apex and most of the left border.','The wall of the left ventricle is about three times as thick as that of the right.','Bright-blood (balanced SSFP) MRI: blood is bright, myocardium dark.'],
 'A penetrating wound beside the left sternal border most often strikes the right ventricle. An enlarged left atrium presses on the oesophagus and lifts the left main bronchus.')
ab='ct_s0617'; seg=['Liver segment '+x for x in('I (caudate lobe)','II (left lateral superior)','III (left lateral inferior)','IV (left medial)','V (right anterior inferior)','VI (right posterior inferior)','VII (right posterior superior)','VIII (right anterior superior)')]
hv=['Right hepatic vein','Middle hepatic vein','Left hepatic vein']; pv='Hepatic portal vein and its branches'
S('Abdomen','Segments of the liver',[
 (ab,'ax',38,seg+hv,[],'Axial, above the division of the portal vein','liver'),
 (ab,'ax',56,seg+hv+[pv],[],'Axial, umbilical part of the left portal vein','liver'),
 (ab,'ax',76,seg+[pv],[],'Axial, below the division of the portal vein: segments III, IV, V, VI','liver'),
 (ab,'cor',68,seg+hv+[pv],[],'Coronal','liver')],
 ['Couinaud divides the liver into **eight segments**, each with its own branch of the portal vein, hepatic artery and bile duct.','The three **hepatic veins** run between sectors; the plane of the right and left **portal veins** parts the upper from the lower segments.','Middle hepatic vein: between right and left liver. Right hepatic vein: between right anterior (V, VIII) and right posterior (VI, VII) segments. Umbilical fissure: between IV and II–III.','In this scene the borders are flat planes laid through these veins, as in daily reporting; the true borders are curved and vary between people.'],
 'Because each segment has its own supply and drainage, one or more segments can be removed without harming the rest of the liver.')
S('Abdomen','Pancreas and splenic vein',[
 (ab,'ax',72,['Pancreas','Splenic vein','Splenic artery','Spleen','Celiac trunk',pv,'Duodenum','Stomach'],[('Common hepatic artery',114,61)],'Axial, body and tail'),
 (ab,'ax',81,['Pancreas','Splenic vein',pv,'Superior mesenteric artery','Duodenum','Aorta'],[],'Axial, neck of the pancreas in front of the portal confluence'),
 (ab,'ax',92,['Pancreas','Superior mesenteric vein','Superior mesenteric artery','Duodenum','Inferior vena cava','Left renal vein'],[],'Axial, head and uncinate process')],
 ['The **splenic vein** runs along the back of the body and tail of the pancreas and is the guide to it on CT.','It joins the superior mesenteric vein **behind the neck** to form the portal vein.','The head lies in the curve of the duodenum; the uncinate process passes behind the superior mesenteric vessels.'],
 'A carcinoma of the head can obstruct the bile duct (painless jaundice). Whether it can be removed depends largely on its contact with the superior mesenteric artery and vein.')
S('Abdomen','Compartments around the kidney',[
 (ab,'ax',93,B('kidney','renal vein','psoas major')+['Aorta','Inferior vena cava'],[('Left renal pelvis',151,95)],'Axial, hilum of the kidneys'),
 (ab,'ax',72,B('kidney','suprarenal (adrenal) gland'),[('Perinephric fat',95,102),('Right crus of diaphragm',115,72),('Left crus of diaphragm',137,82)],'Axial, perinephric fat around kidney and suprarenal gland'),
 (ab,'cor','Left kidney',B('kidney','psoas major')+['Liver segment VI (right posterior inferior)','Spleen'],[],'Coronal, kidneys on the psoas muscles')],
 ['From the kidney outwards: **fibrous capsule, perinephric fat, renal fascia, pararenal fat**.','The renal fascia encloses the kidney together with the suprarenal gland.','At the hilum from front to back: renal **vein, artery, pelvis**. The right kidney is usually a little lower than the left.','On this phase the renal pelvis is still free of contrast medium and therefore darker than the kidney.'],
 'Blood or pus from the kidney may stay within the renal fascia; in renal cell carcinoma, spread beyond this fascia is stage T4.')
S('Abdomen','Aorta and superior mesenteric artery',[
 (ab,'sag',127,['Aorta','Superior mesenteric artery','Celiac trunk','Left renal vein','Pancreas','Duodenum','Splenic vein'],[],'Sagittal, angle between the aorta and the superior mesenteric artery'),
 (ab,'ax',90,['Aorta','Superior mesenteric artery','Superior mesenteric vein','Left renal vein','Inferior vena cava'],[],'Axial, left renal vein in the angle'),
 (ab,'ax',112,['Aorta','Superior mesenteric vein','Duodenum','Inferior vena cava'],[],'Axial, horizontal part of the duodenum')],
 ['The superior mesenteric artery leaves the front of the aorta at about L1 and descends at an acute angle.','In this angle lie the **left renal vein**, the **uncinate process** and the **horizontal part of the duodenum**.','The superior mesenteric vein lies to the right of the artery.'],
 'When the angle is too narrow, the duodenum may be compressed (superior mesenteric artery syndrome) or the left renal vein (nutcracker phenomenon).')
sr=B('suprarenal (adrenal) gland')
S('Abdomen','Suprarenal glands',[
 (ab,'ax','Left suprarenal (adrenal) gland',sr+B('kidney')+['Inferior vena cava','Aorta','Pancreas','Splenic vein','Stomach'],[],'Axial, left gland'),
 (ab,'ax','Right suprarenal (adrenal) gland',sr+B('kidney')+['Inferior vena cava','Aorta','Liver segment VII (right posterior superior)'],[],'Axial, right gland behind the inferior vena cava'),
 (ab,'cor',tuple(sr),sr+B('kidney'),[],'Coronal, glands above the kidneys')],
 ['Each gland lies on the upper pole of the kidney inside the renal fascia, beside the crus of the diaphragm.','The **right** gland is triangular, behind the inferior vena cava; the **left** is semilunar, behind the pancreas and splenic vessels.','Right suprarenal vein → inferior vena cava; left suprarenal vein → left renal vein.'],
 'A lipid-rich adenoma measures 10 HU or less on CT without contrast medium, which separates most benign nodules from metastases.')
S('Abdomen','Spleen and stomach',[
 (ab,'ax',52,['Spleen','Stomach','Left kidney','Splenic vein','Colon','Inferior lobe of left lung'],[],'Axial'),
 (ab,'cor','Spleen',['Spleen','Stomach','Colon','Left kidney'],[],'Coronal'),
 (ab,'cor','Stomach',['Spleen','Stomach','Duodenum','Colon','Pancreas'],[],'Coronal, stomach')],
 ['The spleen lies against the diaphragm along the left **ninth to eleventh ribs**.','Its visceral surface touches the stomach, left kidney, left colic flexure and tail of the pancreas.','The gastrosplenic ligament carries the short gastric vessels; the splenorenal ligament carries the splenic vessels and the tail of the pancreas.'],
 'Fractures of the lower left ribs can tear the spleen, the abdominal organ most often injured in blunt trauma together with the liver.')
S('Abdomen','Hepatic veins and inferior vena cava',[
 (ab,'ax',32,hv+['Inferior vena cava','Esophagus','Aorta','Stomach'],[],'Axial, hepatic veins entering the inferior vena cava','liver'),
 (ab,'ax',40,hv+['Inferior vena cava','Aorta'],[],'Axial, just below',dict(w='liver',b=[25,10,150,115])),
 (ab,'cor',68,hv+['Inferior vena cava',pv]+B('renal vein'),[],'Coronal, inferior vena cava','liver')],
 ['The **right, middle and left hepatic veins** open into the inferior vena cava just below the diaphragm; the middle and left often share a trunk.','They have no valves and lie between the segments, whereas the portal branches run to the centre of the segments.','The inferior vena cava passes the diaphragm at T8.'],
 'Obstruction of the hepatic veins (Budd–Chiari syndrome) gives an enlarged, painful liver and ascites. In right heart failure the veins are wide.')
S('Abdomen','Coeliac trunk and mesenteric origin',[
 (ab,'ax',72,['Celiac trunk','Splenic artery','Aorta','Splenic vein',pv,'Pancreas','Inferior vena cava'],[('Common hepatic artery',114,61)],'Axial, coeliac trunk and common hepatic artery'),
 (ab,'ax',80,['Superior mesenteric artery','Aorta','Splenic vein',pv,'Pancreas','Inferior vena cava'],[],'Axial, origin of the superior mesenteric artery'),
 (ab,'sag',127,['Celiac trunk','Superior mesenteric artery','Aorta','Left renal vein','Splenic vein'],[],'Sagittal, both origins')],
 ['**Coeliac trunk** (T12–L1): left gastric, common hepatic and splenic arteries; it supplies the foregut.','**Superior mesenteric artery** (L1): about one centimetre lower; it supplies the midgut.','The inferior mesenteric artery (L3) supplies the hindgut.'],
 'The coeliac and superior mesenteric arteries communicate through the pancreaticoduodenal arcades, which can open widely when one origin is narrowed.')
S('Abdomen','Portal confluence',[
 (ab,'ax',82,[pv,'Splenic vein','Superior mesenteric vein','Pancreas','Inferior vena cava','Aorta','Superior mesenteric artery'],[],'Axial, splenic vein joining the portal vein'),
 (ab,'cor',50,[pv,'Splenic vein','Superior mesenteric vein','Pancreas','Duodenum'],[],'Coronal, superior mesenteric vein ascending'),
 (ab,'ax',68,[pv,'Inferior vena cava','Celiac trunk','Aorta'],[],'Axial, portal vein in the porta hepatis')],
 ['Superior mesenteric vein + splenic vein = **hepatic portal vein**, behind the neck of the pancreas at about L2.','The inferior mesenteric vein ends in the splenic vein in most people.','The portal vein ascends in the hepatoduodenal ligament behind the bile duct (right) and hepatic artery proper (left).'],
 'In portal hypertension blood returns through portosystemic anastomoses: oesophageal varices, haemorrhoidal and paraumbilical veins.')
S('Abdomen','Renal hila and renal veins',[
 (ab,'ax',90,B('renal vein','kidney')+['Inferior vena cava','Aorta','Superior mesenteric artery'],[],'Axial, left renal vein crossing in front of the aorta'),
 (ab,'ax',94,B('renal vein','kidney')+['Inferior vena cava','Aorta'],[('Left renal pelvis',151,95)],'Axial, right renal vein'),
 (ab,'cor',78,B('renal vein','kidney')+['Inferior vena cava','Aorta'],[],'Coronal')],
 ['The **left renal vein** is longer: it crosses in front of the aorta, below the origin of the superior mesenteric artery.','It receives the left suprarenal and left gonadal veins; on the right these enter the inferior vena cava directly.','The right renal artery passes behind the inferior vena cava.'],
 'A left varicocele is commoner than a right one, partly because the left testicular vein joins the left renal vein at a right angle. The long left vein makes the left kidney the usual choice in living donors.')
S('Abdomen','Psoas and quadratus lumborum',[
 (ab,'ax',138,B('psoas major','quadratus lumborum','deep (intrinsic) back muscles')+['Aorta','Inferior vena cava','Third lumbar vertebra (L3)'],[],'Axial, level of L3'),
 (ab,'cor',95,B('psoas major','quadratus lumborum','iliopsoas','kidney'),[],'Coronal'),
 (ab,'ax',190,B('psoas major','iliopsoas','gluteus medius')+['Fifth lumbar vertebra (L5)'],[],'Axial, psoas joining iliacus')],
 ['**Psoas major** arises from the lumbar vertebrae and discs, joins iliacus and ends on the lesser trochanter: chief flexor of the hip.','**Quadratus lumborum** fills the space between the twelfth rib and the iliac crest, lateral to psoas.','The lumbar plexus forms inside psoas major; the ureter and gonadal vessels descend on its front.'],
 'A psoas abscess can track along the muscle to the groin. Extension of the hip hurts when an inflamed appendix lies on the muscle (psoas sign).')
S('Abdomen','Anterolateral abdominal wall',[
 (ab,'ax',130,B('rectus abdominis','external oblique','internal oblique','transversus abdominis'),[('Linea alba',119,10)],'Axial, below the ribs'),
 (ab,'ax',145,B('rectus abdominis','external oblique','internal oblique','transversus abdominis','quadratus lumborum'),[('Linea alba',119,16)],'Axial, level of L3'),
 (ab,'cor',56,B('external oblique','internal oblique','transversus abdominis')+['Costal cartilages'],[],'Coronal, lateral muscles between ribs and pelvis')],
 ['Three flat muscles from outside inwards: **external oblique, internal oblique, transversus abdominis**.','**Rectus abdominis** lies in its sheath on both sides of the linea alba.','The nerves and vessels of the wall run between internal oblique and transversus.'],
 'Local anaesthetic placed between internal oblique and transversus (TAP block) numbs the anterior wall. Below the arcuate line the posterior rectus sheath is lacking.')
cs,ls='mr_s0428','mr_spd190'
S('Spine','Cervical spine',[
 (cs,'sag',7,['Spinal cord','Intervertebral discs','Vertebrae'],[('Dens of axis',164,92),('Intervertebral disc C2–C3',159,127),('Intervertebral disc C4–C5',160,182),('Intervertebral disc C6–C7',170,236),('Seventh cervical vertebra (vertebra prominens)',181,250),('Cerebrospinal fluid',196,110),('Cerebellum',250,36)],'Median sagittal, T2'),
 ('ct_s0790','sag',143,['Atlas (C1)','Axis (C2)','Third cervical vertebra (C3)','Fourth cervical vertebra (C4)','Fifth cervical vertebra (C5)','Sixth cervical vertebra (C6)','Seventh cervical vertebra (vertebra prominens)','First thoracic vertebra (T1)'],[],'Sagittal CT, vertebrae C1 to C7','bone')],
 ['Seven vertebrae; the **atlas** has no body, the **axis** carries the dens. There is no disc between C1 and C2.','On T2 the cerebrospinal fluid is bright and outlines the darker spinal cord.','The cord is widest at the cervical enlargement (C4–T1), which serves the upper limb.'],
 'A disc prolapse usually presses on the nerve root that leaves at that level: C5–C6 disc, C6 root; C6–C7 disc, C7 root.')
S('Spine','Thoracic spine',[
 ('mr_s0593','cor',8,['Vertebrae','Intervertebral discs','Spinal cord'],[],'Coronal MRI, bodies and discs'),
 ('ct_s1338','sag',['Seventh thoracic vertebra (T7)','Eighth thoracic vertebra (T8)'],[x+' thoracic vertebra (T%d)'%(i+1) for i,x in enumerate('First Second Third Fourth Fifth Sixth Seventh Eighth Ninth Tenth Eleventh Twelfth'.split())]+['Spinal cord'],[],'Sagittal CT, thoracic kyphosis','bone'),
 (cs,'sag',7,['Spinal cord','Intervertebral discs','Vertebrae'],[],'Sagittal T2, upper thoracic spinal cord')],
 ['Twelve vertebrae with heart-shaped bodies, long spinous processes sloping downwards and **costal facets** for the ribs.','The vertebral canal is narrowest here and the discs are thin, so the cord has little spare room.','The normal curve is a **kyphosis**.'],
 'The thoracic vertebrae are frequent sites of osteoporotic wedge fractures and of metastases. The blood supply of the lower cord depends strongly on the great radicular artery (T9–L2, usually left).')
lv=['Twelfth thoracic vertebra (T12)','First lumbar vertebra (L1)','Second lumbar vertebra (L2)','Third lumbar vertebra (L3)','Fourth lumbar vertebra (L4)','Fifth lumbar vertebra (L5)']; ld_=['Intervertebral disc '+x for x in('T12–L1','L1–L2','L2–L3','L3–L4','L4–L5','L5–S1')]
S('Spine','Lumbosacral spine',[
 (ls,'sag',7,lv+ld_,[('Conus medullaris',267,82),('Cauda equina',247,143),('Cerebrospinal fluid in the lumbar cistern',228,239),('First sacral vertebra (S1)',215,318),('Second sacral vertebra (S2)',252,342),('Posterior epidural fat',244,215)],'Median sagittal, T2'),
 (ls,'sag',4,lv+ld_,[('Intervertebral foramen L1–L2',253,125),('Intervertebral foramen L2–L3',240,164),('Intervertebral foramen L3–L4',229,210)],'Sagittal through the intervertebral foramina'),
 (ls,'sag',7,['Vertebral canal and dural sac'],[('Conus medullaris',267,82)],'Median sagittal, dural sac')],
 ['The spinal cord ends as the **conus medullaris** at about **L1–L2** in the adult; below it the roots form the **cauda equina**.','The dural sac ends at about S2.','A healthy disc is bright in its centre (nucleus pulposus) on T2 and dark at its rim.','The foramina contain bright fat around the dark nerve root.'],
 'Lumbar puncture is done at L3–L4 or L4–L5, below the end of the cord. A posterolateral prolapse of the L4–L5 disc usually presses on the L5 root, that of L5–S1 on the S1 root.')
pe='ct_s0777'
S('Pelvis','Iliac vessels',[
 (pe,'ax',462,B('iliac artery','iliac vein','iliopsoas'),[],'Axial, common iliac vessels'),
 (pe,'ax',488,B('iliac artery','iliac vein','iliopsoas')+['Sacrum and coccyx'],[('Right external iliac artery',129,146),('Right internal iliac artery',145,146),('Left external iliac artery',180,144),('Left internal iliac artery',170,144)],'Axial, external and internal iliac arteries at the sacroiliac joints'),
 (pe,'cor',147,B('iliac artery','iliac vein','iliopsoas'),[],'Coronal')],
 ['The aorta divides at **L4**; the common iliac veins join at **L5** to form the inferior vena cava.','The common iliac artery divides in front of the **sacroiliac joint** into the external and internal iliac arteries.','The ureter crosses the vessels at or near this division.'],
 'The left common iliac vein can be compressed between the right common iliac artery and the spine (May–Thurner), which favours thrombosis of the left leg.')
pm='ct_s0119'
S('Pelvis','Hip joints',[
 (pe,'ax',532,B('femur','hip bone','iliopsoas','gluteus maximus'),[('Greater trochanter',238,168),('Left femoral artery',197,113),('Left femoral vein',188,116),('Right femoral artery',113,110),('Right femoral vein',121,117)],'Axial, heads of the femora'),
 (pm,'cor',105,B('femur','hip bone')+['Sacrum and coccyx','Urinary bladder','Prostate'],[],'Coronal')],
 ['Ball-and-socket joint: head of the **femur** and **acetabulum**, deepened by the labrum.','The iliofemoral ligament in front is the strongest and limits extension.','The femoral vessels lie in front of the joint, the vein medial to the artery; the sciatic nerve lies behind.'],
 'After a displaced fracture of the femoral neck the retinacular branches of the medial circumflex femoral artery may be torn: danger of avascular necrosis of the head.')
S('Pelvis','Gluteal muscles and greater trochanters',[
 (pe,'ax',500,B('gluteus maximus','gluteus medius','gluteus minimus','hip bone'),[],'Axial, the three layers'),
 (pm,'ax',B('gluteus minimus'),B('gluteus maximus','gluteus medius','gluteus minimus','hip bone','femur'),[],'Axial, below the iliac crest'),
 (pm,'cor',122,B('gluteus maximus','gluteus medius','gluteus minimus','femur','hip bone'),[],'Coronal, towards the greater trochanter')],
 ['From the surface inwards: **gluteus maximus, medius, minimus**.','Medius and minimus end on the **greater trochanter**; they abduct the hip and hold the pelvis level when the other foot is lifted (superior gluteal nerve).','Maximus ends on the iliotibial tract and gluteal tuberosity: extension and lateral rotation (inferior gluteal nerve).'],
 'Damage to the superior gluteal nerve lets the pelvis drop on the opposite side when standing on the affected leg (Trendelenburg sign). Injections go into the upper lateral quadrant.')
pm='ct_s0119'
S('Pelvis','Bladder, prostate and seminal vesicles',[
 (pm,'ax',280,['Urinary bladder']+B('hip bone','femur'),[('Right seminal vesicle',128,128),('Left seminal vesicle',160,128),('Rectum',147,144),('Right obturator internus',114,114),('Left obturator internus',177,114)],'Axial, seminal vesicles between bladder and rectum'),
 (pm,'ax',297,['Prostate']+B('hip bone','femur'),[('Pubic symphysis',145,82),('Anorectal junction',146,130),('Right levator ani',135,136),('Right ischioanal fossa',126,141)],'Axial, prostate'),
 (pm,'sag',145,['Urinary bladder','Prostate','Sacrum and coccyx'],[],'Sagittal, prostate below the neck of the bladder')],
 ['From front to back: pubic symphysis, bladder or prostate, seminal vesicles, **rectum**.','The seminal vesicles lie behind the base of the bladder, above the prostate; each joins the ductus deferens to form the ejaculatory duct.','The prostate surrounds the first part of the urethra between the bladder neck and the pelvic floor.'],
 'Carcinoma starts mostly in the peripheral zone and can be felt through the rectum; benign hyperplasia starts in the transition zone around the urethra. MRI, not CT, shows these zones.')
ks,ka,kc='mr_knsag','mr_knax','mr_kncor'
S('Knee','Cruciate ligaments',[
 (ks,'sag',24,['Anterior cruciate ligament','Right femur','Right tibia','Right patella','Patellar ligament'],[],'Sagittal, anterior cruciate ligament'),
 (ks,'sag',28,['Posterior cruciate ligament','Anterior cruciate ligament','Right femur','Right tibia','Right patella'],[],'Sagittal, posterior cruciate ligament'),
 (kc,'cor',33,['Anterior cruciate ligament','Posterior cruciate ligament','Tibial collateral ligament','Fibular collateral ligament','Medial meniscus','Lateral meniscus'],[],'Coronal, intercondylar fossa')],
 ['**Anterior cruciate**: from the anterior intercondylar area of the tibia up, back and laterally to the **lateral** femoral condyle; stops the tibia sliding forwards.','**Posterior cruciate**: from the posterior intercondylar area to the **medial** femoral condyle; stops the tibia sliding backwards.','Both lie inside the joint capsule but outside the synovial cavity.'],
 'A torn anterior cruciate ligament gives a positive Lachman and anterior drawer test and is often combined with a meniscal tear.')
mn=['Medial meniscus','Lateral meniscus']; ac=['Articular cartilage of femur','Articular cartilage of medial tibial condyle','Articular cartilage of lateral tibial condyle']
S('Knee','Menisci',[
 (kc,'cor',33,mn+ac+['Tibial collateral ligament','Fibular collateral ligament'],[],'Coronal'),
 (ks,'sag','Medial meniscus',mn+ac+['Right femur','Right tibia'],[],'Sagittal, medial meniscus'),
 (ks,'sag','Lateral meniscus',mn+ac+['Right femur','Right tibia','Right fibula'],[],'Sagittal, lateral meniscus'),
 (ka,'ax',tuple(mn),mn+['Right tibia'],[],'Axial')],
 ['Fibrocartilage rings, wedge-shaped in section, that deepen the tibial surface and spread load.','The **medial** meniscus is C-shaped and fixed to the tibial collateral ligament; the **lateral** is nearly circular and more mobile.','Only the outer third has a good blood supply.'],
 'The medial meniscus is torn more often in chronic instability because it is less mobile. Tears of the outer, vascular zone can heal after suture.')
S('Knee','Patella',[
 (ka,'ax',16,['Right patella','Right femur','Articular cartilage of femur'],[],'Axial, patellofemoral joint'),
 (ks,'sag','Right patella',['Right patella','Patellar ligament','Infrapatellar fat pad','Right femur'],[],'Sagittal'),
 ('ct_vhknee','ax',90,['Right patella','Right femur'],[],'Axial CT, patella','bone')],
 ['The largest **sesamoid bone**, in the tendon of quadriceps femoris.','Its posterior surface has a larger **lateral** and a smaller medial facet, covered by the thickest cartilage of the body.','It lengthens the lever arm of quadriceps in extension of the knee.'],
 'The patella dislocates almost always laterally; the high lateral lip of the femoral groove and the lowest fibres of vastus medialis resist this.')
lg='ct_s0287'; la=['Left popliteal artery','Left tibioperoneal trunk','Left anterior tibial artery','Left posterior tibial artery','Left fibular artery']
S('Knee','Popliteal fossa',[
 (lg,'ax',58,['Left femur','Left popliteal artery'],[('Left popliteal vein',54,83),('Left semimembranosus and semitendinosus',31,85),('Left sartorius',18,68),('Left biceps femoris',71,78)],'Axial CT angiogram, upper part of the fossa'),
 (lg,'ax',100,['Left femur','Left popliteal artery','Left patella'],[('Medial head of left gastrocnemius',37,88),('Lateral head of left gastrocnemius',63,88)],'Axial CT angiogram, between the heads of gastrocnemius'),
 (lg,'sag',52,['Left femur','Left tibia','Left popliteal artery','Left tibioperoneal trunk'],[],'Sagittal, artery behind the joint')],
 ['Borders: **biceps femoris** (upper lateral), **semimembranosus and semitendinosus** (upper medial), the two heads of **gastrocnemius** (below).','From the surface to the depth: tibial nerve, popliteal vein, **popliteal artery**, which lies directly on the joint capsule.','The artery continues the femoral artery at the adductor hiatus and divides at the lower border of popliteus.'],
 'Because the popliteal artery is tethered above and below, it is in danger in dislocation of the knee and supracondylar fractures. Popliteal aneurysm is the commonest peripheral aneurysm.')
S('Knee','Extensor mechanism',[
 (ks,'sag',23,['Right patella','Patellar ligament','Infrapatellar fat pad','Right femur','Right tibia'],[('Quadriceps tendon',65,109),('Tibial tuberosity',150,287)],'Sagittal'),
 (ka,'ax',16,['Right patella','Right femur'],[],'Axial, patella in the femoral groove'),
 ('ct_vhknee','sag',88,['Right patella','Right femur','Right tibia'],[('Tibial tuberosity',59,167)],'Sagittal CT','bone')],
 ['Quadriceps femoris → **quadriceps tendon** → patella → **patellar ligament** → tibial tuberosity.','The **infrapatellar fat pad** lies behind the patellar ligament, inside the capsule but outside the synovial membrane.','Nerve: femoral nerve (L2–L4); the knee jerk tests mainly L3 and L4.'],
 'Rupture of the quadriceps tendon or patellar ligament, or a displaced fracture of the patella, abolishes active extension of the knee.')
vk='ct_vhknee'
S('Knee','Bony landmarks of the knee (CT)',[
 (vk,'cor',90,['Right femur','Right tibia'],[('Intercondylar fossa',103,124),('Lateral condyle of femur',74,122),('Medial condyle of femur',131,126),('Lateral condyle of tibia',64,145),('Medial condyle of tibia',122,155),('Intercondylar eminence of tibia',94,138)],'Coronal','bone'),
 (vk,'cor',70,['Right femur','Right tibia'],[('Medial epicondyle of femur',142,108),('Lateral epicondyle of femur',66,108)],'Coronal, epicondyles','bone'),
 (vk,'ax',112,['Right femur','Right patella'],[('Intercondylar fossa',105,102),('Patellar surface of femur',98,55)],'Axial, femoral condyles','bone'),
 (vk,'sag',88,['Right femur','Right tibia','Right patella'],[('Tibial tuberosity',59,167)],'Sagittal','bone')],
 ['The **medial femoral condyle** reaches lower than the lateral when the femur is held vertical; the obliquity of the shaft brings both level.','The two tubercles of the **intercondylar eminence** lie between the attachments of the cruciate ligaments.','The fibula does not take part in the knee joint.'],
 'Avulsion of the intercondylar eminence in children is the counterpart of a torn anterior cruciate ligament. A fluid level of fat and blood in the joint means a fracture into the joint.')
S('Leg, ankle and foot','Arteries of the left leg (CT angiography)',[
 (lg,'ax',150,['Left tibia','Left fibula']+la,[],'Axial, division of the popliteal artery'),
 (lg,'ax',200,['Left tibia','Left fibula']+la,[('Left tibialis anterior',66,60),('Left soleus',44,90),('Medial head of left gastrocnemius',21,94)],'Axial, middle of the leg'),
 (lg,'ax',250,['Left tibia','Left fibula']+la,[],'Axial, lower leg'),
 (lg,'sag',50,['Left tibia','Left femur']+la,[],'Sagittal')],
 ['The popliteal artery divides at the lower border of popliteus into the **anterior tibial** artery and the **tibioperoneal trunk**.','The trunk gives the **posterior tibial** and **fibular** arteries.','The anterior tibial passes over the interosseous membrane into the anterior compartment and becomes the dorsalis pedis; the posterior tibial passes behind the medial malleolus.'],
 'The three run-off vessels are checked before bypass surgery and before a fibula is taken as a free flap, because the foot must not depend on the fibular artery alone.')
ft='ct_vhfoot'
S('Leg, ankle and foot','Ankle mortise',[
 (ft,'cor',168,['Right tibia','Right talus','Right calcaneus'],[('Medial malleolus',76,76),('Sustentaculum tali',65,106)],'Coronal, tibia and talus','bone'),
 (ft,'ax',88,['Right tibia','Right fibula','Right talus'],[('Medial malleolus',67,146),('Lateral malleolus',28,186)],'Axial, talus between the malleoli','bone'),
 (ft,'cor',188,['Right fibula','Right tibia','Right calcaneus'],[('Lateral malleolus',26,88)],'Coronal, lateral malleolus','bone')],
 ['The mortise is made by the **tibia, medial malleolus and lateral malleolus**; the tenon is the trochlea of the **talus**.','The lateral malleolus reaches lower and lies further back than the medial.','The trochlea is wider in front, so the joint is most stable in dorsiflexion.'],
 'Inversion sprains tear first the anterior talofibular ligament. Widening of the mortise after a fracture points to injury of the tibiofibular syndesmosis.')
S('Leg, ankle and foot','Hindfoot and midfoot',[
 (ft,'sag',46,['Right tibia','Right talus','Right calcaneus','Right navicular bone of foot','Right cuboid bone','Right medial cuneiform bone','Right intermediate cuneiform bone','Right lateral cuneiform bone','Right second metatarsal bone of foot','Right third metatarsal bone of foot'],[('Sinus tarsi',163,106),('Head of talus',135,110),('Talonavicular joint',130,120),('Posterior talocalcaneal joint',181,93),('Calcaneal tuberosity',201,130)],'Sagittal','bone'),
 (ft,'ax',140,['Right cuboid bone','Right medial cuneiform bone','Right intermediate cuneiform bone','Right lateral cuneiform bone','Right navicular bone of foot','Right calcaneus','Right second metatarsal bone of foot'],[],'Axial, cuneiform and cuboid bones','bone'),
 (ft,'sag',28,['Right fibula','Right calcaneus','Right cuboid bone','Right lateral cuneiform bone','Right fourth metatarsal bone of foot','Right fifth metatarsal bone of foot','Right third metatarsal bone of foot'],[],'Sagittal, lateral column','bone')],
 ['Hindfoot: **talus and calcaneus**. Midfoot: navicular, cuboid and three cuneiform bones.','The transverse tarsal joint (talonavicular + calcaneocuboid) parts hindfoot and midfoot; inversion and eversion take place mainly at the subtalar and transverse tarsal joints.','The medial longitudinal arch: calcaneus, talus, navicular, cuneiforms, first three metatarsals.'],
 'The calcaneus is the tarsal bone most often broken, typically by a fall from a height. No muscle is attached to the talus; a fracture of its neck endangers the blood supply of the body.')

PAL=['#ffd23f','#7ae582','#ff9a4d','#4fe0d0','#f7a8d8','#c9a2ff','#e6e07a','#8ab4ff','#b5e48c','#ffc8a2','#ff8fab','#4cc9f0','#ff5d5d']
ALT=dict(artery=['#ff4545','#ffa23a','#ff6ec7','#ffe066','#ff9d8a'],vein=['#4d82f0','#4fd8ff','#a08cff','#66f0d0'])
side=lambda n:n.replace('Right ','').replace('Left ','').replace(' of right',' of').replace(' of left',' of')
def both(L,p,ids):                                         # slice that shows all of the structures as well as possible
    a={'ax':(1,2),'cor':(0,2),'sag':(0,1)}[p]; c=np.array([(L==i).sum(a) for i in ids],float); return int((c/c.max(1,keepdims=True)).min(0).argmax())
def slab(V,L,p,z,m):
    a={'ax':0,'cor':1,'sag':2}[p]
    if not m: return V.take(z,a),L.take(z,a)
    r=range(max(0,z-m),min(V.shape[a],z+m+1)); v,l=V.take(r,a),L.take(r,a); i=np.expand_dims(v.argmax(a),a); return np.take_along_axis(v,i,a).squeeze(a),np.take_along_axis(l,i,a).squeeze(a)
def build(sheet=True):
    out=[]; bad=0; pic={}
    for i,s in enumerate(R):
        o=dict(reg=s['reg'],t=s['t'],n=s['n'],cl=s['cl'],st=[]); col={}; k=0
        for q in s['st']:                                   # the same structure keeps its colour through the scene
            J=ld(q[0])[0]; D={l['n']:l for l in J['labels']}
            for n in q[3]:
                if n in col: continue
                if n not in D: print('NO LABEL',s['t'],q[0],n); bad+=1; continue
                l=D[n]
                c=l['col']; tw=[z for z in col if side(z)==side(n) and z!=n and 'ventricle' not in n and 'atrium' not in n and 'lobe' not in n and 'main bronchus' not in n and 'hepatic vein' not in n]
                own=q[0]=='ct_s0617' and c not in('#e8a064','#c4544a','#e2c48c','#e4c456','#d68ad9','#79c9e0') or q[0]=='mr_hvsmr27'
                if tw: c=col[tw[0]]
                elif l['g'] in ALT and not own: c=next((h for h in ALT[l['g']] if h not in col.values()),c)
                elif own and c not in col.values(): pass
                else: c=PAL[k%len(PAL)]; k+=1
                col[n]=c
        for j,q in enumerate(s['st']):
            J,V,L=ld(q[0]); D={l['n']:l for l in J['labels']}; p=q[1]; z=q[2] if isinstance(q[2],int) else both(L,p,[D[n]['id'] for n in q[2]]) if isinstance(q[2],tuple) else best(q[0],p,q[2]); sp=J['sp']
            ids={D[n]['id']:col[n] for n in q[3] if n in D}; m_=(q[6].get('m',0) if len(q)>6 and isinstance(q[6],dict) else 0); l=slab(V,L,p,z,m_)[1]
            on=[n for n in q[3] if n in D and (l==D[n]['id']).sum()>=(3 if D[n]['g'] in('artery','vein') else 8)]; off=[n for n in q[3] if n not in on]
            if off: print('not on slice',s['t'],q[0],p,z,off)
            pts=[(n,x,y) for n,x,y in q[4]]; m=np.isin(l,[D[n]['id'] for n in on]); r,c=np.nonzero(m); r=np.r_[r,[y for _,_,y in pts]].astype(int); c=np.r_[c,[x for _,x,_ in pts]].astype(int)
            if len(r)==0: print('EMPTY STOP',s['t'],j); bad+=1; continue
            pw,ph=(sp[0],sp[1]) if p=='ax' else (sp[0],sp[2]) if p=='cor' else (sp[1],sp[2]); h,w=l.shape
            a=[np.percentile(c,.3),np.percentile(r,.3),np.percentile(c,99.7),np.percentile(r,99.7)]; a=[min([a[0]]+[x for _,x,_ in pts]),min([a[1]]+[y for *_,y in pts]),max([a[2]]+[x for _,x,_ in pts]),max([a[3]]+[y for *_,y in pts])]; mg=max((a[2]-a[0])*pw,(a[3]-a[1])*ph)*.13+6
            bx=[max(0,a[0]-mg/pw),max(0,a[1]-mg/ph),min(w,a[2]+mg/pw),min(h,a[3]+mg/ph)]
            e=dict(s=q[0],p=p,k=z,c=q[5],h={D[n]['id']:col[n] for n in on},b=[round(float(x)) for x in bx]); 
            if pts: e['q']=[[n,x,y] for n,x,y in pts]
            x_=q[6] if len(q)>6 else {}; x_=dict(w=x_) if isinstance(x_,str) else x_; e.update({a:b for a,b in x_.items() if a in 'wm'}); e['b']=list(x_.get('b',e['b']))
            o['st'].append(e); pic[(i,j)]=(q[0],p,z,e,pw,ph)
        out.append(o)
    json.dump(out,open('/home/claude/r/vra/data/scenes.json','w'),ensure_ascii=False,separators=(',',':')); print(len(out),'scenes',sum(len(o['st']) for o in out),'views, problems',bad)
    return out,pic
def sheet(out,pic,a,b,f,W=470,cols=4):
    I=[]
    for (i,j),(k,p,z,e,pw,ph) in pic.items():
        if not a<=i<b: continue
        J,V,L=ld(k); v,l=slab(V,L,p,z,e.get('m',0)); v=v.astype(np.float32)
        if 'lut' in J: c,w=J['windows'][e.get('w','soft')]; v=(np.array(J['lut'],np.float32)[v.astype(int)]-c+w/2)/w*255
        v=np.stack([v.clip(0,255)]*3,-1)
        for d,h in e['h'].items(): m=l==int(d); v[m]=v[m]*.55+np.array([int(h[5:7],16),int(h[3:5],16),int(h[1:3],16)])*.45
        x0,y0,x1,y1=e['b']; v=v[y0:y1,x0:x1].astype('u1'); g=min(W/((x1-x0)*pw),W/((y1-y0)*ph)); s=cv2.resize(v,(max(1,int((x1-x0)*pw*g)),max(1,int((y1-y0)*ph*g))),interpolation=cv2.INTER_CUBIC); c=np.zeros((W+16,W,3),'u1'); c[16:16+s.shape[0],:s.shape[1]]=s
        cv2.putText(c,f'{i}.{j} {k[3:]} {p}{z} {out[i]["t"][:28]}',(2,11),0,.38,(0,255,0),1)
        for n,x,y in e.get('q',[]): X,Y=int((x-x0+.5)*pw*g),16+int((y-y0+.5)*ph*g); cv2.circle(c,(X,Y),3,(0,255,255),-1); cv2.putText(c,n[:20],(X+4,Y-3),0,.33,(255,255,255),1)
        I.append(c)
    while len(I)%cols: I.append(np.zeros_like(I[0]))
    cv2.imwrite(f,np.vstack([np.hstack(I[u:u+cols]) for u in range(0,len(I),cols)]))
if __name__=='__main__':
    o,pc=build()
    for n,(a,b) in enumerate(((0,6),(6,12),(12,18),(18,24),(24,31),(31,37),(37,44))): sheet(o,pc,a,b,f'/tmp/sc{n}.png')
