# Virtual Radiology Atlas

Labelled CT, MRI and X-ray studies for anatomy students, in the browser: https://hesham977.github.io/Virtual-Radiology-Atlas/

51 CT, 60 MRI and 14 simulated X-ray studies; 150 real X-ray films and 130 ultrasound pictures (19 of them moving); 64 historical radiographs with numbered drawings; 12 labelled sections of a real brain (7 tesla MRI); 44 ready-made scenes with coloured structures, thick slabs and a turning solid view; three linked planes with a 3D volume; whole body CT of the Visible Human Male and Female in three planes with the name of every point; 80 lecture topics, 593 questions and 100 cases with every wrong answer explained; OSPE rounds; search; student and teaching mode; 11 languages.

Static files, no build step. Sources and licences: see `ATTRIBUTION.md`.

**Licence**: free to use on the website. The program code is under the GNU AGPL 3.0. The lectures, questions, clinical cases and other original scientific content are all rights reserved and need written permission for any other use (see `LICENSE`). Third-party images keep their own open licences.

Addresses: `#scene=16` opens a scene, `#scene=16.2` its second view, `#film=<id>` a film, `#body=a.1450` or `#body=f.c.200` a slice of the whole body CT (male or female; a, c, s = plane), `#view=ct_s0777.ax.200` a slice, `#structure=liver` a structure (same names as in the Embryology atlas), `#lecture=2.3`, `#question=17`, `#case=5`.

Check of files, data and licences: `python3 tools/check.py` (`--online` also tests the source links).

Version: r17
