# Virtual Radiology Atlas: sources and licences

© 2026 Prof. Hesham N. Mustafa (interface, software and simulated X-ray views). Free website for anatomy teaching; not for diagnosis.

## Imaging data (CT, MRI, simulated X-ray)
Files in `data-rad/` (about 250 MB, 42 cases; each case downloads only when chosen), prepared for the 3D Anatomy Atlas and moved here.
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

## Structure names
Translated structure names (`data/names.json`) are shared with the [3D Anatomy Atlas](https://github.com/hesham977/Anatomy-Atlas).

## Checking

- r5: a random sample of 300 of the 2,125 structure outlines was looked at one by one, and the sides and the order of all vertebrae and ribs were checked by program. Changes to the TotalSegmentator labels: the part of the "spinal cord" label below L1-L2 (L2-L3 in the newborn) is now a separate structure, cauda equina, in CT, MRI and X-ray views; labels that also hold the main bronchi or the coccyx are named "Trachea and main bronchi" and "Sacrum and coccyx".
- r7: a second random sample of 300 other outlines was looked at (2 corrected). The bladder outline of MRI s0206 was redrawn; isolated specks of the CT outlines that lie far from their organ were removed; the label "heart" of the source also holds the pulmonary trunk and is now named "Heart and pulmonary trunk". Named points (201 on 38 slices: ankle, wrist, knee, elbow, shoulder, head MRI and head CT), the lectures, the question bank and the clinical cases are original work of the author of this atlas.
- r8: the statements and numbers of the lectures, questions and cases were compared with standard anatomy textbooks (levels, borders, relations, nerve roots, vessels) and with published radiological reference values (Hounsfield units, soft-tissue widths, bowel and vessel widths); four statements were made more exact.
