"""names of the new studies and scenes in Latin, French, Spanish and Portuguese"""
import json,glob,re
R='/home/claude/r/vra/'; N=json.load(open(R+'data/names.json')); u=set()
T='''Acromioclavicular joint|Articulatio acromioclavicularis|Articulation acromioclaviculaire|Articulación acromioclavicular|Articulação acromioclavicular
Acromion|Acromion|Acromion|Acromion|Acrômio
Anorectal junction|Junctio anorectalis|Jonction anorectale|Unión anorrectal|Junção anorretal
Anterior cerebral arteries: A2 segment|Arteriae cerebri anteriores: segmentum A2|Artères cérébrales antérieures : segment A2|Arterias cerebrales anteriores: segmento A2|Artérias cerebrais anteriores: segmento A2
Anterior cruciate ligament|Ligamentum cruciatum anterius|Ligament croisé antérieur|Ligamento cruzado anterior|Ligamento cruzado anterior
Anterior limb of internal capsule|Crus anterius capsulae internae|Bras antérieur de la capsule interne|Brazo anterior de la cápsula interna|Ramo anterior da cápsula interna
Aorta|Aorta|Aorte|Aorta|Aorta
Articular cartilage of femur|Cartilago articularis femoris|Cartilage articulaire du fémur|Cartílago articular del fémur|Cartilagem articular do fêmur
Articular cartilage of lateral tibial condyle|Cartilago articularis condyli lateralis tibiae|Cartilage articulaire du condyle latéral du tibia|Cartílago articular del cóndilo lateral de la tibia|Cartilagem articular do côndilo lateral da tíbia
Articular cartilage of medial tibial condyle|Cartilago articularis condyli medialis tibiae|Cartilage articulaire du condyle médial du tibia|Cartílago articular del cóndilo medial de la tibia|Cartilagem articular do côndilo medial da tíbia
Brain|Encephalon|Encéphale|Encéfalo|Encéfalo
Bronchus intermedius|Bronchus intermedius|Bronche intermédiaire|Bronquio intermedio|Brônquio intermediário
Calcaneal tuberosity|Tuber calcanei|Tubérosité du calcanéus|Tuberosidad del calcáneo|Tuberosidade do calcâneo
Cerebrospinal fluid|Liquor cerebrospinalis|Liquide cérébrospinal|Líquido cefalorraquídeo|Líquido cerebrospinal
Cerebrospinal fluid in the lumbar cistern|Liquor cerebrospinalis cisternae lumbalis|Liquide cérébrospinal de la citerne lombaire|Líquido cefalorraquídeo de la cisterna lumbar|Líquido cerebrospinal da cisterna lombar
Colon|Colon|Côlon|Colon|Colo
Columns of fornix|Columnae fornicis|Colonnes du fornix|Columnas del fórnix|Colunas do fórnice
Conus medullaris|Conus medullaris|Cône médullaire|Cono medular|Cone medular
Coracoid process|Processus coracoideus|Processus coracoïde|Apófisis coracoides|Processo coracoide
Corpus callosum (middle part)|Corpus callosum (pars media)|Corps calleux (partie médiane)|Cuerpo calloso (parte media)|Corpo caloso (parte média)
Costal cartilages|Cartilagines costales|Cartilages costaux|Cartílagos costales|Cartilagens costais
Dens of axis|Dens axis|Dent de l'axis|Diente del axis|Dente do áxis
Fibular collateral ligament|Ligamentum collaterale fibulare|Ligament collatéral fibulaire|Ligamento colateral peroneo|Ligamento colateral fibular
Fornix|Fornix|Fornix|Fórnix|Fórnice
Genu of corpus callosum|Genu corporis callosi|Genou du corps calleux|Rodilla del cuerpo calloso|Joelho do corpo caloso
Genu of internal capsule|Genu capsulae internae|Genou de la capsule interne|Rodilla de la cápsula interna|Joelho da cápsula interna
Glenoid cavity|Cavitas glenoidalis|Cavité glénoïdale|Cavidad glenoidea|Cavidade glenoidal
Greater trochanter|Trochanter major|Grand trochanter|Trocánter mayor|Trocânter maior
Greater tubercle of humerus|Tuberculum majus humeri|Tubercule majeur de l'humérus|Tubérculo mayor del húmero|Tubérculo maior do úmero
Head of humerus|Caput humeri|Tête de l'humérus|Cabeza del húmero|Cabeça do úmero
Hepatic portal vein and its branches|Vena portae hepatis et rami eius|Veine porte et ses branches|Vena porta hepática y sus ramas|Veia porta do fígado e seus ramos
Hepatic portal vein and splenic vein|Vena portae hepatis et vena splenica|Veine porte et veine splénique|Vena porta hepática y vena esplénica|Veia porta do fígado e veia esplênica
Infrapatellar fat pad|Corpus adiposum infrapatellare|Corps adipeux infrapatellaire|Cuerpo adiposo infrarrotuliano|Corpo adiposo infrapatelar
Infraspinatus|Musculus infraspinatus|Muscle infraépineux|Músculo infraespinoso|Músculo infraespinal
Insula|Insula|Insula|Ínsula|Ínsula
Intercondylar eminence of tibia|Eminentia intercondylaris tibiae|Éminence intercondylaire du tibia|Eminencia intercondílea de la tibia|Eminência intercondilar da tíbia
Intercondylar fossa|Fossa intercondylaris|Fosse intercondylaire|Fosa intercondílea|Fossa intercondilar
Interthalamic adhesion|Adhesio interthalamica|Adhérence interthalamique|Adhesión intertalámica|Aderência intertalâmica
Intertubercular sulcus|Sulcus intertubercularis|Sillon intertuberculaire|Surco intertubercular|Sulco intertubercular
Intervertebral discs|Disci intervertebrales|Disques intervertébraux|Discos intervertebrales|Discos intervertebrais
Jugular notch|Incisura jugularis|Incisure jugulaire|Escotadura yugular|Incisura jugular
Lateral condyle of tibia|Condylus lateralis tibiae|Condyle latéral du tibia|Cóndilo lateral de la tibia|Côndilo lateral da tíbia
Medial condyle of tibia|Condylus medialis tibiae|Condyle médial du tibia|Cóndilo medial de la tibia|Côndilo medial da tíbia
Lateral epicondyle of femur|Epicondylus lateralis femoris|Épicondyle latéral du fémur|Epicóndilo lateral del fémur|Epicôndilo lateral do fêmur
Medial epicondyle of femur|Epicondylus medialis femoris|Épicondyle médial du fémur|Epicóndilo medial del fémur|Epicôndilo medial do fêmur
Lateral malleolus|Malleolus lateralis|Malléole latérale|Maléolo lateral|Maléolo lateral
Lesser tubercle of humerus|Tuberculum minus humeri|Tubercule mineur de l'humérus|Tubérculo menor del húmero|Tubérculo menor do úmero
Mammillary bodies|Corpora mammillaria|Corps mamillaires|Cuerpos mamilares|Corpos mamilares
Myocardium of left ventricle|Myocardium ventriculi sinistri|Myocarde du ventricule gauche|Miocardio del ventrículo izquierdo|Miocárdio do ventrículo esquerdo
Patellar articular cartilage|Cartilago articularis patellae|Cartilage articulaire de la patella|Cartílago articular de la rótula|Cartilagem articular da patela
Patellar ligament|Ligamentum patellae|Ligament patellaire|Ligamento rotuliano|Ligamento da patela
Patellar surface of femur|Facies patellaris femoris|Surface patellaire du fémur|Cara rotuliana del fémur|Face patelar do fêmur
Perinephric fat|Capsula adiposa perirenalis|Graisse périrénale|Grasa perirrenal|Gordura perirrenal
Pharyngeal constrictors|Musculi constrictores pharyngis|Muscles constricteurs du pharynx|Músculos constrictores de la faringe|Músculos constritores da faringe
Pineal gland|Glandula pinealis|Glande pinéale|Glándula pineal|Glândula pineal
Posterior cruciate ligament|Ligamentum cruciatum posterius|Ligament croisé postérieur|Ligamento cruzado posterior|Ligamento cruzado posterior
Posterior epidural fat|Corpus adiposum epidurale posterius|Graisse épidurale postérieure|Grasa epidural posterior|Gordura epidural posterior
Posterior limb of internal capsule|Crus posterius capsulae internae|Bras postérieur de la capsule interne|Brazo posterior de la cápsula interna|Ramo posterior da cápsula interna
Posterior talocalcaneal joint|Articulatio subtalaris|Articulation subtalaire|Articulación subastragalina|Articulação subtalar
Pubic symphysis|Symphysis pubica|Symphyse pubienne|Sínfisis púbica|Sínfise púbica
Pulmonary trunk and arteries|Truncus pulmonalis et arteriae pulmonales|Tronc pulmonaire et artères pulmonaires|Tronco pulmonar y arterias pulmonares|Tronco pulmonar e artérias pulmonares
Pulmonary veins|Venae pulmonales|Veines pulmonaires|Venas pulmonares|Veias pulmonares
Quadriceps tendon|Tendo musculi quadricipitis femoris|Tendon du quadriceps|Tendón del cuádriceps|Tendão do quadríceps
Septum pellucidum|Septum pellucidum|Septum pellucidum|Septum pellucidum|Septo pelúcido
Sinus tarsi|Sinus tarsi|Sinus du tarse|Seno del tarso|Seio do tarso
Skull|Cranium|Crâne|Cráneo|Crânio
Small intestine (jejunum and ileum)|Intestinum tenue (jejunum et ileum)|Intestin grêle (jéjunum et iléum)|Intestino delgado (yeyuno e íleon)|Intestino delgado (jejuno e íleo)
Spine of scapula|Spina scapulae|Épine de la scapula|Espina de la escápula|Espinha da escápula
Splenium of corpus callosum|Splenium corporis callosi|Splénium du corps calleux|Rodete del cuerpo calloso|Esplênio do corpo caloso
Subscapularis|Musculus subscapularis|Muscle subscapulaire|Músculo subescapular|Músculo subescapular
Talonavicular joint|Articulatio talonavicularis|Articulation talonaviculaire|Articulación talonavicular|Articulação talonavicular
Tectum of midbrain (quadrigeminal plate)|Tectum mesencephali|Tectum du mésencéphale|Techo del mesencéfalo|Teto do mesencéfalo
Thyroid gland|Glandula thyroidea|Glande thyroïde|Glándula tiroides|Glândula tireoide
Tibial collateral ligament|Ligamentum collaterale tibiale|Ligament collatéral tibial|Ligamento colateral tibial|Ligamento colateral tibial
Tibial tuberosity|Tuberositas tibiae|Tubérosité du tibia|Tuberosidad de la tibia|Tuberosidade da tíbia
Vermis of cerebellum|Vermis cerebelli|Vermis du cervelet|Vermis del cerebelo|Verme do cerebelo
Vertebrae|Vertebrae|Vertèbres|Vértebras|Vértebras
Vertebral canal and dural sac|Canalis vertebralis et saccus durae matris|Canal vertébral et sac dural|Conducto vertebral y saco dural|Canal vertebral e saco dural
Linea alba|Linea alba|Ligne blanche|Línea alba|Linha alba
~amygdaloid body|Corpus amygdaloideum|Corps amygdaloïde|Cuerpo amigdalino|Corpo amigdaloide
~anterior cerebral artery: A1 segment|Arteria cerebri anterior: segmentum A1|Artère cérébrale antérieure : segment A1|Arteria cerebral anterior: segmento A1|Artéria cerebral anterior: segmento A1
~atrium|Atrium cordis|Atrium du cœur|Aurícula del corazón|Átrio do coração
~auricle (left atrial appendage)|Auricula atrii|Auricule|Orejuela|Aurícula
~biceps femoris|Musculus biceps femoris|Muscle biceps fémoral|Músculo bíceps femoral|Músculo bíceps femoral
~cerebellar cortex|Cortex cerebelli|Cortex cérébelleux|Corteza del cerebelo|Córtex cerebelar
~cerebellar white matter|Corpus medullare cerebelli|Substance blanche du cervelet|Sustancia blanca del cerebelo|Substância branca do cerebelo
~cerebral cortex|Cortex cerebri|Cortex cérébral|Corteza cerebral|Córtex cerebral
~cerebral white matter|Substantia alba cerebri|Substance blanche du cerveau|Sustancia blanca del cerebro|Substância branca do cérebro
~crus of diaphragm|Crus diaphragmatis|Pilier du diaphragme|Pilar del diafragma|Pilar do diafragma
~deep (intrinsic) back muscles|Musculi dorsi proprii|Muscles profonds du dos|Músculos profundos del dorso|Músculos profundos do dorso
~iliac artery|Arteria iliaca|Artère iliaque|Arteria ilíaca|Artéria ilíaca
~iliac vein|Vena iliaca|Veine iliaque|Vena ilíaca|Veia ilíaca
~iliopsoas|Musculus iliopsoas|Muscle iliopsoas|Músculo iliopsoas|Músculo iliopsoas
~inferior horn of lateral ventricle|Cornu inferius ventriculi lateralis|Corne inférieure du ventricule latéral|Asta inferior del ventrículo lateral|Corno inferior do ventrículo lateral
~inferior lobar bronchus|Bronchus lobaris inferior|Bronche lobaire inférieure|Bronquio lobular inferior|Brônquio lobar inferior
~middle lobar bronchus|Bronchus lobaris medius|Bronche lobaire moyenne|Bronquio lobular medio|Brônquio lobar médio
~superior lobar bronchus|Bronchus lobaris superior|Bronche lobaire supérieure|Bronquio lobular superior|Brônquio lobar superior
~longus colli and longus capitis|Musculi longus colli et longus capitis|Muscles longs du cou et de la tête|Músculos largos del cuello y de la cabeza|Músculos longos do pescoço e da cabeça
~lung|Pulmo|Poumon|Pulmón|Pulmão
~middle cerebral artery: M1 segment|Arteria cerebri media: segmentum M1|Artère cérébrale moyenne : segment M1|Arteria cerebral media: segmento M1|Artéria cerebral média: segmento M1
~middle cerebral artery: M2 segment and branches|Arteria cerebri media: segmentum M2 et rami|Artère cérébrale moyenne : segment M2 et branches|Arteria cerebral media: segmento M2 y ramas|Artéria cerebral média: segmento M2 e ramos
~posterior cerebral artery|Arteria cerebri posterior|Artère cérébrale postérieure|Arteria cerebral posterior|Artéria cerebral posterior
~posterior cerebral artery: P1 segment|Arteria cerebri posterior: segmentum P1|Artère cérébrale postérieure : segment P1|Arteria cerebral posterior: segmento P1|Artéria cerebral posterior: segmento P1
~posterior cerebral artery: P2 segment and branches|Arteria cerebri posterior: segmentum P2 et rami|Artère cérébrale postérieure : segment P2 et branches|Arteria cerebral posterior: segmento P2 y ramas|Artéria cerebral posterior: segmento P2 e ramos
~pulmonary artery, descending part|Arteria pulmonalis, pars descendens|Artère pulmonaire, partie descendante|Arteria pulmonar, parte descendente|Artéria pulmonar, parte descendente
~renal vein|Vena renalis|Veine rénale|Vena renal|Veia renal
~semimembranosus and semitendinosus|Musculi semimembranosus et semitendinosus|Muscles semi-membraneux et semi-tendineux|Músculos semimembranoso y semitendinoso|Músculos semimembranáceo e semitendíneo
~seminal vesicle|Glandula vesiculosa|Vésicule séminale|Vesícula seminal|Vesícula seminal
~sternoclavicular joint|Articulatio sternoclavicularis|Articulation sternoclaviculaire|Articulación esternoclavicular|Articulação esternoclavicular
~superior cerebellar peduncle|Pedunculus cerebellaris superior|Pédoncule cérébelleux supérieur|Pedúnculo cerebeloso superior|Pedúnculo cerebelar superior
~suprarenal (adrenal) gland|Glandula suprarenalis|Glande surrénale|Glándula suprarrenal|Glândula suprarrenal
~tibioperoneal trunk|Truncus tibiofibularis|Tronc tibiofibulaire|Tronco tibioperoneo|Tronco tibiofibular
~external oblique|Musculus obliquus externus abdominis|Muscle oblique externe de l'abdomen|Músculo oblicuo externo del abdomen|Músculo oblíquo externo do abdome
~transversus abdominis|Musculus transversus abdominis|Muscle transverse de l'abdomen|Músculo transverso del abdomen|Músculo transverso do abdome
~trapezius|Musculus trapezius|Muscle trapèze|Músculo trapecio|Músculo trapézio
~ventral diencephalon (hypothalamus and subthalamus)|Diencephalon ventrale (hypothalamus et subthalamus)|Diencéphale ventral (hypothalamus et subthalamus)|Diencéfalo ventral (hipotálamo y subtálamo)|Diencéfalo ventral (hipotálamo e subtálamo)
~ventricle|Ventriculus cordis|Ventricule du cœur|Ventrículo del corazón|Ventrículo do coração
~ischioanal fossa|Fossa ischioanalis|Fosse ischioanale|Fosa isquioanal|Fossa isquioanal
~levator ani|Musculus levator ani|Muscle élévateur de l'anus|Músculo elevador del ano|Músculo levantador do ânus
~navicular bone of foot|Os naviculare|Os naviculaire|Hueso navicular|Osso navicular
~phalanges of the big toe|Phalanges hallucis|Phalanges du gros orteil|Falanges del dedo gordo del pie|Falanges do hálux
~phalanges of the second toe|Phalanges digiti pedis secundi|Phalanges du deuxième orteil|Falanges del segundo dedo del pie|Falanges do segundo dedo do pé
~phalanges of the third toe|Phalanges digiti pedis tertii|Phalanges du troisième orteil|Falanges del tercer dedo del pie|Falanges do terceiro dedo do pé
~phalanges of the fourth toe|Phalanges digiti pedis quarti|Phalanges du quatrième orteil|Falanges del cuarto dedo del pie|Falanges do quarto dedo do pé
~phalanges of the little toe|Phalanges digiti pedis minimi|Phalanges du petit orteil|Falanges del dedo pequeño del pie|Falanges do dedo mínimo do pé'''
B={r.split('|')[0]:r.split('|')[1:] for r in T.split('\n')}
O=dict(zip('First Second Third Fourth Fifth Sixth Seventh Eighth Ninth Tenth Eleventh Twelfth'.split(),zip('prima secunda tertia quarta quinta sexta septima octava nona decima undecima duodecima'.split(),'Première Deuxième Troisième Quatrième Cinquième Sixième Septième Huitième Neuvième Dixième Onzième Douzième'.split(),'Primera Segunda Tercera Cuarta Quinta Sexta Séptima Octava Novena Décima Undécima Duodécima'.split(),['Primeira','Segunda','Terceira','Quarta','Quinta','Sexta','Sétima','Oitava','Nona','Décima','Décima primeira','Décima segunda'])))
K=dict(cervical=('cervicalis','cervicale','cervical','cervical'),thoracic=('thoracica','thoracique','torácica','torácica'),lumbar=('lumbalis','lombaire','lumbar','lombar'),sacral=('sacralis','sacrée','sacra','sacral'))
M=dict(first=('primum','Premier','Primer','Primeiro'),second=('secundum','Deuxième','Segundo','Segundo'),third=('tertium','Troisième','Tercer','Terceiro'),fourth=('quartum','Quatrième','Cuarto','Quarto'),fifth=('quintum','Cinquième','Quinto','Quinto'))
SG='I|caudate lobe|lobus caudatus|lobe caudé|lóbulo caudado|lobo caudado;II|left lateral superior|lateralis superior sinister|latéral supérieur gauche|lateral superior izquierdo|lateral superior esquerdo;III|left lateral inferior|lateralis inferior sinister|latéral inférieur gauche|lateral inferior izquierdo|lateral inferior esquerdo;IV|left medial|medialis sinister|médial gauche|medial izquierdo|medial esquerdo;V|right anterior inferior|anterior inferior dexter|antérieur inférieur droit|anterior inferior derecho|anterior inferior direito;VI|right posterior inferior|posterior inferior dexter|postérieur inférieur droit|posterior inferior derecho|posterior inferior direito;VII|right posterior superior|posterior superior dexter|postérieur supérieur droit|posterior superior derecho|posterior superior direito;VIII|right anterior superior|anterior superior dexter|antérieur supérieur droit|anterior superior derecho|anterior superior direito'
for r in SG.split(';'): n,e,*q=r.split('|'); B[f'Liver segment {n} ({e})']=[f'{a} {n} ({x})' for a,x in zip(('Segmentum hepatis','Segment hépatique','Segmento hepático','Segmento hepático'),q)]
def look(n):
    if n in B: return B[n]+['']
    m=re.match(r'(\w+) (cervical|thoracic|lumbar|sacral) vertebra(?: \((\w+)(, transitional)?\))?$',n)
    if m and m[1] in O: o,k=O[m[1]],K[m[2]]; x=f' ({m[3]})' if m[3] else ''; return [f'Vertebra {k[0]} {o[0]}{x}',f'{o[1]} vertèbre {k[1]}{x}',f'{o[2]} vértebra {k[2]}{x}',f'{o[3]} vértebra {k[3]}{x}','']
    m=re.match(r'Intervertebral (disc|foramen) (.+)$',n)
    if m: return [f'{a} {m[2]}' for a in (('Discus intervertebralis','Disque intervertébral','Disco intervertebral','Disco intervertebral') if m[1]=='disc' else ('Foramen intervertebrale','Foramen intervertébral','Agujero intervertebral','Forame intervertebral'))]+['']
    m=re.match(r'(Right|Left) (.*)$',n)
    if m:
        s=m[1][0].lower()
        if '~'+m[2] in B: return B['~'+m[2]]+[s]
        q=re.match(r'(\w+) metatarsal bone of foot$',m[2])
        if q: a=M[q[1]]; return [f'Os metatarsale {a[0]}',f'{a[1]} os métatarsien',f'{a[2]} hueso metatarsiano',f'{a[3]} osso metatarsal',s]
    m=re.match(r'Cyst of (left|right) kidney \(finding\)$',n)
    if m: return ['Cysta renis','Kyste du rein','Quiste renal','Cisto renal',m[1][0]]
for f in glob.glob(R+'data-rad/*.json'):
    if 'cases' in f: continue
    J=json.load(open(f)); u|={l['n'] for l in J.get('labels',[])}|{p[0] for p in J.get('pts') or []}
for s in json.load(open(R+'data/scenes.json')):
    for e in s['st']: u|={q[0] for q in e.get('q',[])}
miss=[]
for n in sorted(u):
    if n in N: continue
    e=look(n)
    if e: N[n]=e
    else: miss.append(n)
json.dump(N,open(R+'data/names.json','w'),ensure_ascii=False,separators=(',',':')); print(len(N),'missing',miss)
