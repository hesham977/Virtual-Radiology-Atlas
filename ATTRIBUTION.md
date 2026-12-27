# Virtual Radiology Atlas: sources and licences

© 2026 Prof. Hesham N. Mustafa (interface, software and simulated X-ray views). Free website for anatomy teaching; not for diagnosis.

## Imaging data (CT, MRI, simulated X-ray)
Files in `data-rad/` (about 320 MB, 53 studies; each case downloads only when chosen), prepared for the 3D Anatomy Atlas and moved here.
- **CT** cases come from the *TotalSegmentator CT dataset* **version 3.0.0** (Wasserthal J, Department of Research and Analysis, University Hospital Basel),
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), DOI https://doi.org/10.5281/zenodo.22688904.
  Reference: Wasserthal J, Breit HC, Meyer MT, et al. TotalSegmentator: robust segmentation of 104 anatomic structures in CT images. *Radiol Artif Intell.* 2023;5(5):e230024. https://doi.org/10.1148/ryai.230024
- **MRI** cases come from the *TotalSegmentator MRI dataset* **version 3.0.0** (Wasserthal J, Akinci D'Antonoli T, University Hospital Basel),
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), DOI https://doi.org/10.5281/zenodo.22688334.
  Reference: Akinci D'Antonoli T, Berger LK, Indrakanti AK, et al. TotalSegmentator MRI: robust sequence-independent segmentation of multiple anatomic structures in MRI. *Radiology.* 2025;314(2):e241613. https://doi.org/10.1148/radiol.241613

| Modality | Case | Region | Sex | Age | Contrast / sequence | Labelled structures | Simulated X-ray |
|---|---|---|---|---|---|---|---|
| CT | `s0777` | whole body | m | 74 | contrast | 114 | yes |
| CT | `s1159` | whole body | f | 50 | contrast | 113 | yes |
| CT | `s0790` | whole body | f | 37 | contrast | 113 | yes |
| CT | `s1845` | whole body | f | 16 | contrast | 110 | yes |
| CT | `s1580` | whole body | m | 9 | no contrast | 114 | yes |
| CT | `s1621` | whole body | m | 3 | no contrast | 108 | yes |
| CT | `s1700` | whole body | f | <1 | no contrast | 110 | yes |
| CT | `s1194` | head | m | 19 |  | 8 |  |
| CT | `s0849` | head and neck CT angiography | m | 81 | contrast | 58 |  |
| CT | `s0021` | neck | m | 45 | no contrast | 62 | yes |
| CT | `s1278` | chest | m | 60 | no contrast | 88 | yes |
| CT | `s0788` | chest | f | 65 | no contrast | 98 | yes |
| CT | `s0115` | chest CT angiography | m | 51 | contrast | 90 | yes |
| CT | `s0977` | heart | m | 69 | contrast | 72 |  |
| CT | `s1052` | heart and thoracic aorta | m | 73 | contrast | 86 |  |
| CT | `s1338` | spine | m | 81 | no contrast | 89 |  |
| CT | `s0030` | abdomen and pelvis | f | 74 | no contrast | 78 | yes |
| CT | `s0119` | abdomen and pelvis | m | 42 | no contrast | 82 | yes |
| CT | `s1121` | pelvis and lower limbs CT angiography | f | 32 | contrast | 56 | yes |
| MR | `s1036` | whole body | m | 51 | T1 | 49 |  |
| MR | `s1112` | whole body | f | 34 | T1 | 47 |  |
| MR | `s0682` | whole body | f | 1 | T1 | 43 |  |
| MR | `s0854` | abdomen | m | 7 | T1 | 41 |  |
| MR | `s0055` | brain | m | 28 | T1 3D | 4 |  |
| MR | `s0761` | brain | f | 15 | T2 | 7 |  |
| MR | `s0378` | neck | f | 47 | T2 | 10 |  |
| MR | `s0428` | cervical spine | f | 38 | T2 | 9 |  |
| MR | `s0593` | thoracic spine | f | 45 | T2 | 22 |  |
| MR | `s0607` | lumbar spine | f | 66 | T2 | 30 |  |
| MR | `s0390` | sacrum and sacro-iliac joints | f | 50 | T1 | 24 |  |
| MR | `s0146` | shoulder | m | 44 | T1 | 8 |  |
| MR | `s0076` | elbow | m | 80 | T1 | 1 |  |
| MR | `s0431` | wrist | f | 81 | T1 | 0 |  |
| MR | `s0288` | chest | f | 50 | T1 | 30 |  |
| MR | `s0118` | breasts and chest | f | 49 | T2 | 11 |  |
| MR | `s0511` | chest and abdomen | m | 51 | BSSFP | 31 |  |
| MR | `s0219` | abdomen | m | 71 | T2 | 44 |  |
| MR | `s0206` | pelvis | f | 52 | T2 | 31 |  |
| MR | `s0557` | hip | m | 70 | T1 | 19 |  |
| MR | `s0398` | thigh | m | 47 | T1 | 14 |  |
| MR | `s0379` | knee | f | 51 | STIR | 1 |  |
| MR | `s0134` | ankle | m | 34 | T1 | 0 |  |

Sex, age and scanner settings are as listed in the datasets' `meta.csv`. "Contrast" is judged from the aortic attenuation (median above 150 HU).
MRI weightings are judged from the listed TR/TE and the image contrast (fat, fluid), as the datasets do not name the sequences.
- **Adaptations**: volumes reoriented to radiological display and cropped to the body; CT table and outside air set to -1024 HU; CT intensities stored in 8 bits by a
  piecewise-linear table (about 2.2 HU per step between -150 and 260 HU, coarser outside); MRI in-plane pixels no finer than 0.6 mm, intensities stored in 8 bits;
  in whole-body MRI the brightness of each acquisition station is matched to its neighbour at the join. Segmentations are merged into one label map;
  structures with fewer than 20 voxels in a case are left out. Label names are rewritten in TA/FMA English (e.g. "autochthon" = deep (intrinsic) back muscles).
- **Simulated X-rays** (`xr_*`): digitally reconstructed radiographs computed here from the CT cases marked above: parallel projection, attenuation from HU
  (bone boosted 1.6x above water), intravenous contrast removed from soft-tissue structures (capped at 55 HU), then large-kernel range compression and mild edge
  enhancement. For each pixel the labels give the two structures that attenuate the ray most. These are teaching images, **not acquired radiographs**.


## Label corrections (December 2026)
In CT s1621 the vertebral ends of ribs 8 to 12 were renumbered; two impossible source labels were removed (prostate in the female infant s1700, gluteus maximus at the shoulder in s1278). The names of all labels, left and right sides, and the order of the ribs and vertebrae were checked in every study.

## Studies and labels added in r13 (December 2026)
| Files | Study | Source and licence | Labels |
|---|---|---|---|
| `mr_t17t`, `mr_tof7t` | brain, 3D T1 and time-of-flight angiography, 7 T, healthy volunteer | Lüsebrink F, Mattern H, Yakupov R, et al. *Sci Data* 2021;8:138, https://doi.org/10.1038/s41597-021-00923-w (OpenNeuro ds003563), CC0 | brain regions with SynthSeg (Billot B, et al. *Med Image Anal* 2023; Apache-2.0), brain stem, corpus callosum and fornix divided here; arteries traced and named here |
| `mr_knsag`, `mr_kncor`, `mr_knax` | right knee of a body donor (f, 70), 1 T | Open Knee, generation 1 (Erdemir A, Sibole S, et al., Cleveland Clinic; images: B. Borotikar), https://simtk.org/projects/openknee, **CC BY-SA 3.0** | surface models of the project turned into labels; these adapted files are shared under CC BY-SA 3.0 |
| `mr_hvsmr27` | heart, balanced SSFP, 1.5 T (17 years, listed as normal) | HVSMR-2.0, patient 27: Pace DF, et al. *Sci Data* 2024;11:721, https://doi.org/10.1038/s41597-024-03469-9, CC BY 4.0 | chambers and vessels of the data set; myocardium of the left ventricle added here |
| `mr_spd190` | lumbar spine, T2, 1.5 T (f) | SPIDER, study 190: van der Graaf JW, et al. *Sci Data* 2024;11:264, https://doi.org/10.1038/s41597-024-03090-w, CC BY 4.0 | vertebrae, discs and canal of the data set, levels counted from L5–S1 upwards |
| `ct_vhfoot`, `ct_vhknee` | ankle and foot, knee of the Visible Human Male | U.S. National Library of Medicine; aligned CT: Andreassen TE, et al. *Sci Data* 2023;10:34, https://doi.org/10.1038/s41597-022-01905-2, CC BY 4.0; bone models: BoneHub, https://huggingface.co/datasets/BoneHub/visible-human-3d-models, CC BY 4.0 | bone models turned into labels |
| `ct_s0287` | left leg, CT angiography (m, 80) | TotalSegmentator CT dataset v3.0.0, CC BY 4.0 | arteries traced here |
| `ct_s0617` | abdomen, portal venous phase (m, 57, no pathology) | TotalSegmentator CT dataset v3.0.0, CC BY 4.0 | hepatic and portal veins, coeliac trunk, splenic, superior mesenteric and renal vessels traced here; liver segments as flat planes through the hepatic veins, the umbilical fissure and the division of the portal vein (a teaching approximation of Couinaud's scheme); muscles of the abdominal wall with the TotalSegmentator abdominal muscle model (transversus abdominis: the inner layer, traced here) |
| `ct_s0021`, `ct_s0115` | existing studies | as above | neck muscles with the TotalSegmentator head and neck models, internal jugular veins traced here; trachea and bronchi down to the lobar bronchi traced here |

All volumes were cropped, some resampled, and stored in 8 bits. Every added label was looked at in slices before use; small errors at the borders are possible.

## Scenes
`data/scenes.json` (44 scenes, choice of views, colours, named points and texts) was written for this atlas (`tools/scenes.py`). The points were placed on the images by hand. All rights reserved.

## Structure names
Translated structure names (`data/names.json`) are shared with the [3D Anatomy Atlas](https://github.com/hesham977/Anatomy-Atlas).

## Checking

- r5: a random sample of 300 of the 2,125 structure outlines was looked at one by one, and the sides and the order of all vertebrae and ribs were checked by program. Changes to the TotalSegmentator labels: the part of the "spinal cord" label below L1-L2 (L2-L3 in the newborn) is now a separate structure, cauda equina, in CT, MRI and X-ray views; labels that also hold the main bronchi or the coccyx are named "Trachea and main bronchi" and "Sacrum and coccyx".
- r7: a second random sample of 300 other outlines was looked at (2 corrected). The bladder outline of MRI s0206 was redrawn; isolated specks of the CT outlines that lie far from their organ were removed; the label "heart" of the source also holds the pulmonary trunk and is now named "Heart and pulmonary trunk". Named points (201 on 38 slices: ankle, wrist, knee, elbow, shoulder, head MRI and head CT), the lectures, the question bank and the clinical cases are original work of the author of this atlas.
- r8: the statements and numbers of the lectures, questions and cases were compared with standard anatomy textbooks (levels, borders, relations, nerve roots, vessels) and with published radiological reference values (Hounsfield units, soft-tissue widths, bowel and vessel widths); four statements were made more exact.
- r9: real X-ray films and ultrasound pictures were added (below). The names, the points and the texts are original work of the author of this atlas and were compared with standard anatomy and radiology references; in r10 three statements (clavicle, metatarsals, hip bone) were made more exact.

## Real X-ray films and ultrasound pictures (`data-film/`)

From [Wikimedia Commons](https://commons.wikimedia.org/). Radiographs were converted to grey and saved as WebP; pictures marked "adapted" were also cropped or had film markings covered. Pictures under a ShareAlike licence keep that licence.

| Picture | Author | Licence | Source |
| --- | --- | --- | --- |
| Skull, occipitofrontal view | Ptrump16 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) | [file](https://commons.wikimedia.org/wiki/File:Paranasal_sinuses_radiograph_occipitofrontal.jpg) |
| Paranasal sinuses, occipitomental (Waters) view | Ptrump16 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) | [file](https://commons.wikimedia.org/wiki/File:Paranasal_sinuses_radiograph_occipitomental.jpg) |
| Skull, lateral view | Ptrump16 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) | [file](https://commons.wikimedia.org/wiki/File:Paranasal_sinuses_radiograph_lateral_projection.jpg) |
| Cervical spine, lateral view | Staff at the Department of Radiology, UC San Diego Health | Public domain | [file](https://commons.wikimedia.org/wiki/File:X-ray_of_the_cervical_spine_of_a_20_year_old_male_-_lateral.jpg) |
| Atlas and axis, open-mouth view | Staff at the Department of Radiology, UC San Diego Health | Public domain | [file](https://commons.wikimedia.org/wiki/File:X-ray_of_the_cervical_spine_of_a_20_year_old_male_-_odontoid.jpg) |
| Lumbar spine, AP view | FitBro | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) | [file](https://commons.wikimedia.org/wiki/File:AP_lumbar_xray.jpg) |
| Chest, PA view | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:Normal_posteroanterior_%28PA%29_chest_radiograph_%28X-ray%29.jpg) |
| Chest, lateral view | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:Normal_lateral_chest_radiograph_%28X-ray%29.jpg) |
| Pneumonia of the right middle lobe | James Heilman, MD | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) | [file](https://commons.wikimedia.org/wiki/File:PneumonisWedge09.JPG), adapted |
| Pulmonary oedema | James Heilman, MD | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) | [file](https://commons.wikimedia.org/wiki/File:PulmEdema.PNG) |
| Tumour of the left lung | James Heilman, MD | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) | [file](https://commons.wikimedia.org/wiki/File:Lung_Cancer_on_Chest_X-Ray.jpg) |
| Left tension pneumothorax | Clinical Cases (clinicalcases.org) | [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5) | [file](https://commons.wikimedia.org/wiki/File:Pneumothorax_CXR.jpg) |
| Emphysema, lateral view | James Heilman, MD | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) | [file](https://commons.wikimedia.org/wiki/File:Barrowchest.JPG), adapted |
| Chronic obstructive pulmonary disease | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:X-ray_of_COPD_exacerbation_-_anteroposterior_view.jpg) |
| Cavity of the lung with a fluid level | Cerevisae | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) | [file](https://commons.wikimedia.org/wiki/File:Chest_X-ray_of_right_upper_to_mid_zone_lung_cavity_with_air_fluid_level.jpg) |
| Large left pleural effusion | James Heilman, MD | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) | [file](https://commons.wikimedia.org/wiki/File:Effusionhalf.PNG), adapted |
| Pneumonia of the left lower lobe with a small effusion | James Heilman, MD | [CC BY 3.0](https://creativecommons.org/licenses/by/3.0) | [file](https://commons.wikimedia.org/wiki/File:LLL_pneumonia_with_effusionM.jpg), adapted |
| Free gas under the diaphragm | James Heilman, MD | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) | [file](https://commons.wikimedia.org/wiki/File:Free_air2010.JPG) |
| Bowel obstruction, film taken standing | James Heilman, MD | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) | [file](https://commons.wikimedia.org/wiki/File:Upright_abdominal_X-ray_demonstrating_a_bowel_obstruction.jpg), adapted |
| Large bowel obstruction, film taken standing | James Heilman, MD | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) | [file](https://commons.wikimedia.org/wiki/File:LargeBowelObsUp2008.jpg), adapted |
| Kidney stones | Bill Rhodes from Asheville | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0) | [file](https://commons.wikimedia.org/wiki/File:Kidney_stones_abdominal_X-ray.jpg) |
| Staghorn stone of the right kidney | Nevit Dilmen | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) | [file](https://commons.wikimedia.org/wiki/File:Radiology_1300228.JPG) |
| Pelvis, AP view (male, 18 years) | Staff at the Department of Radiology, UC San Diego Health | Public domain | [file](https://commons.wikimedia.org/wiki/File:X-ray_of_the_pelvis_of_an_18_year_old_male_-_case_3_-_anteroposterior.jpg) |
| Pelvis of a child of 3 years | Staff at the Department of Radiology, UC San Diego Health | Public domain | [file](https://commons.wikimedia.org/wiki/File:X-ray_of_the_pelvis_of_a_3_year_old_male_-_case_1_-_anteroposterior.jpg) |
| Hysterosalpingogram | Jmarchn | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) | [file](https://commons.wikimedia.org/wiki/File:Hysterosalpingography_Normal.png) |
| Shoulder, true AP (Grashey) view | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:Anteroposterior_glenoid_%28Grashey_view%29_X-ray_of_a_normal_shoulder.jpg) |
| Shoulder, Y view (right) | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:Y-projection_X-ray_of_a_normal_shoulder.jpg) |
| Anterior dislocation of the shoulder (right) | James Heilman, MD | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) | [file](https://commons.wikimedia.org/wiki/File:AnterDisAP.png) |
| Fracture of the clavicle (left) | Majorkev | [CC BY 3.0](https://creativecommons.org/licenses/by/3.0) | [file](https://commons.wikimedia.org/wiki/File:Clavicle_Fracture_Left.jpg), adapted |
| Posterior dislocation of the shoulder (right) | Hellerhoff | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) | [file](https://commons.wikimedia.org/wiki/File:Typische_hintere_Schulterluxation_43M_-_CR_-_001.jpg) |
| Elbow, AP view (left) | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:X-ray_of_normal_elbow_by_anteroposterior_projection.jpg) |
| Elbow, lateral view | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:X-ray_of_normal_elbow_by_lateral_projection.jpg) |
| Supracondylar fracture of the humerus (child) | James Heilman, MD | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) | [file](https://commons.wikimedia.org/wiki/File:Supracondylar09.JPG) |
| Wrist, lateral view | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:X-ray_of_normal_wrist_by_lateral_projection_%28crop%29.jpg) |
| Wrist, PA view (left) | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:X-ray_of_normal_wrist_by_dorsoplantar_projection_%28crop%29.jpg) |
| Colles fracture (left) | Lucien Monfils | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) | [file](https://commons.wikimedia.org/wiki/File:Collesfracture.jpg) |
| Smith fracture (left) | James Heilman, MD | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) | [file](https://commons.wikimedia.org/wiki/File:Smith2019Frac.jpg) |
| Hand, PA view (left) | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:X-ray_of_normal_hand_by_dorsoplantar_projection.jpg) |
| Boxer fracture (left) | Roberto J. Galindo | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) | [file](https://commons.wikimedia.org/wiki/File:Boxers_fracture.JPG), adapted |
| Hip, AP view (right) | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:X-ray_of_a_normal_hip.jpg) |
| Knee, lateral view | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:X-ray_of_a_normal_knee_by_lateral_projection.jpg) |
| Patella, skyline view (right) | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:X-ray_of_a_normal_patella.jpg) |
| Knee, AP view (right) | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:X-ray_of_a_normal_knee_by_anteroposterior_projection.jpg) |
| Osteoarthritis of both knees | NP2025 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) | [file](https://commons.wikimedia.org/wiki/File:Varus_Knee_Osteoarthritis_Xray.jpg) |
| Fracture of the lateral tibial plateau (left) | LottieLattes | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) | [file](https://commons.wikimedia.org/wiki/File:Lateral_Tibial_Plateau_fracture_XRay_with_Depression.jpg) |
| Ankle, lateral view | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:X-ray_of_normal_ankle_-_lateral.jpg) |
| Ankle, frontal view | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:X-ray_of_normal_ankle_-_frontal.jpg) |
| Foot, oblique view (right) | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:X-ray_of_normal_right_foot_by_oblique_projection.jpg) |
| Foot, lateral view, standing (right) | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:X-ray_of_normal_right_foot_by_lateral_projection.jpg), adapted |
| Foot, dorsoplantar view (right) | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:X-ray_of_normal_right_foot_by_dorsoplantar_projection.jpg) |
| Jones fracture of the fifth metatarsal (right) | Lucien Monfils | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) | [file](https://commons.wikimedia.org/wiki/File:Jonesfracture.jpg) |
| Fracture of the calcaneus | Jojo | [CC BY-SA 3.0](http://creativecommons.org/licenses/by-sa/3.0/) | [file](https://commons.wikimedia.org/wiki/File:Calcaneus_Fracture.jpg) |
| Nodule of the thyroid gland | Hellerhoff | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) | [file](https://commons.wikimedia.org/wiki/File:Hyperplastischer_Strumaknoten_51W_-_US_-_001.jpg) |
| Liver, sagittal view | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:Ultrasonography_of_a_normal_liver.jpg) |
| Right kidney of an adult | Kristoffer Lindskov Hansen, Michael Bachmann Nielsen and Caroline Ewertsen | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0) | [file](https://commons.wikimedia.org/wiki/File:Normal_adult_kidney.jpg) |
| Kidney of a child | Kristoffer Lindskov Hansen, Michael Bachmann Nielsen and Caroline Ewertsen | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0) | [file](https://commons.wikimedia.org/wiki/File:Normal_pediatric_kidney.jpg) |
| Spleen | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:Maximum_length_of_spleen_on_ultrasonography.jpg) |
| Abdominal aorta, transverse view | James Heilman, MD | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) | [file](https://commons.wikimedia.org/wiki/File:US_normal_abdominal_aorta.JPG) |
| Hepatorenal recess | Drahreg01 | [CC BY-SA 3.0](http://creativecommons.org/licenses/by-sa/3.0/) | [file](https://commons.wikimedia.org/wiki/File:MorisonNoText.png), adapted |
| Gallbladder and liver | Ptrump16 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) | [file](https://commons.wikimedia.org/wiki/File:Gallbladder_and_common_bile_duct_ultrasound.jpg) |
| Acute cholecystitis with gallstones | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:Ultrasonography_of_cholecystitis.jpg) |
| Abdominal aortic aneurysm with a clot | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:Ultrasonography_of_abdominal_aortic_aneurysm_with_mural_thrombus.jpg) |
| Hydronephrosis | Kristoffer Lindskov Hansen, Michael Bachmann Nielsen and Caroline Ewertsen | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0) | [file](https://commons.wikimedia.org/wiki/File:Ultrasonography_of_hydronephrosis_with_dilated_anechoic_pelvis_and_calyces%2C_along_with_cortical_atrophy.jpg) |
| Acute appendicitis | Hellerhoff | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) | [file](https://commons.wikimedia.org/wiki/File:Appendizitis_Sonographie.jpg) |
| Uterus, transvaginal view | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:Triple-line_endometrium.jpg) |
| Haemorrhagic ovarian cyst | Mme Mim | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) | [file](https://commons.wikimedia.org/wiki/File:Haemorrhagic_ovarian_cyst_ultrasound.jpg) |
| Ovarian hyperstimulation, mild | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:Vaginal_ultrasonography_in_mild_ovarian_hyperstimulation_syndrome_-_coronal.jpg) |
| Deep vein thrombosis | Mikael Häggström | [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en) | [file](https://commons.wikimedia.org/wiki/File:Ultrasonography_of_deep_vein_thrombosis_of_the_femoral_vein.jpg) |
| Fetus of 12 weeks | Wolfgang Moroder | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) | [file](https://commons.wikimedia.org/wiki/File:CRL_Crown_rump_length_12_weeks_ecografia_Dr._Wolfgang_Moroder.jpg), adapted |
| Nuchal translucency, 13 weeks | Wolfgang Moroder | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) | [file](https://commons.wikimedia.org/wiki/File:Nuchal_translucency_Dr._Wolfgang_Moroder.jpg), adapted |
| Fetal neck and oesophagus, 12 weeks | Wolfgang Moroder | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) | [file](https://commons.wikimedia.org/wiki/File:Fetal_oesophagus_at_12_weeks_ecografia_Dr._Wolfgang_Moroder.jpg), adapted |
| Hydatidiform mole | Mme Mim | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) | [file](https://commons.wikimedia.org/wiki/File:Molar_pregnancy_0001.jpg) |

In review: in the abdominal study `ct_s0617` the iliacus is named apart from the iliopsoas down to the level where it joins the psoas major.
