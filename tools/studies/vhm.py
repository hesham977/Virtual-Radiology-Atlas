import sys,glob,numpy as np,trimesh; sys.path.insert(0,'/home/claude/r'); from pv import *; import nibabel as nib
n=nib.load('/home/claude/r/src/vhm_ct.nii.gz'); A=n.affine; print(A.round(2).tolist())
for b in ('TALUS_RIGHT','TALUS_LEFT','TIBIA_RIGHT','PATELLA_RIGHT','CALCANEUS_RIGHT'): m=trimesh.load(f'/home/claude/r/src/vhm/{b}.stl'); m.merge_vertices(); print(b,m.bounds.round(1).tolist(),m.is_watertight,len(m.faces)); print('  vox', nib.affines.apply_affine(np.linalg.inv(A),m.bounds).round(1).tolist())
