# Atlas preview sources · 图谱预览来源

[English guide](README.md) · [中文指南](README.zh-CN.md) · [Notices / 第三方声明](NOTICES.txt)

The images are modified illustrations made for this noncommercial research index. Only selected color slices are included. No intensity scans or full label volumes are included. The source and terms of each example apply separately to its preview. The references in the entry describe the underlying research.

这些图片是为非商业研究索引制作的彩色切面。仅收录选定的切面，不含原始强度影像或完整分割体积。各图源的条款分别适用于对应图片，原始研究文献可从条目中查看。

[New examples](#additional-examples) · [Online sources](#on-demand-sources) · [Local files](#local-only)  
[新增示例](#additional-examples) · [按需加载](#on-demand-sources) · [仅限本机](#local-only)

[Atlases · 98](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en) · [Segmentation tools · 7](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=en)  
[图谱与模板 · 98](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh) · [分割工具 · 7](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=zh)

**105 public previews** cover 61 built-in illustrations and 44 source-hosted examples. Among the 102 examples in the earlier local edition, 95 are represented here, including an alternate thalamus reconstruction for 017. Ten additional entries now have examples. Seven more records can be viewed from a compatible local edition. They are excluded from the public count.

**公开预览共 105 项**，含 61 项内置示例和 44 项从数据源按需读取的示例。原本机版的 102 项中有 95 项可公开查看（017 使用替代版本），另新增 10 项。其余 7 项可从兼容的本机版读取，不计入公开数量。

## Reading the panels · 如何读图

Each plane samples up to five slices from the occupied part of the volume. The opening slice favors broad coverage and visible regions. The axes move independently. Coordinates are one-based indices on a right–anterior–superior (RAS) grid, not millimeters or stereotactic coordinates. Axial and coronal panels show anatomical left on screen left. The sagittal view puts anterior on the left. Markers are suppressed when laterality is uncertain (068 and 180).

每个方向从有分区覆盖的范围中选取最多五层，优先显示覆盖较广、分区较多的切面。三个方向各自选层。序号按 RAS 网格从 1 开始，不能用作毫米坐标或立体定位坐标。轴位和冠状位的图像左侧对应解剖左侧，矢状位的前方在左。第 068、180 项存在方向不确定性，省略待核实的标记。

The renderer reorients image axes from the affine, resamples oblique labels by nearest neighbor, crops empty margins and preserves in-plane proportions. Colors distinguish labels within a preview. They have no shared anatomical meaning across atlases. The viewer reports IDs for sampled regions and names where a matching key is available. The method for probabilities is described in each relevant panel. Views are for orientation only.

根据文件的仿射矩阵重排方向，倾斜网格用最近邻插值重采样，去除空边并保留面内比例。颜色只在当前预览内区分标签。点选可见分区可查看编号，有匹配名称时一并显示。概率图的显示方法见各条目。预览仅供辨认，不用于测量。

For discrete volumes the [renderer](tools/render.py) uses NumPy, SciPy and NiBabel. Run `python tools/render.py LABELS.nii.gz output` on an authorized local label map to produce the three strips. The source releases, including the GIN distribution packages and CAT12 conversion, are linked below.

离散标签图的[渲染脚本](tools/render.py)依赖 NumPy、SciPy 和 NiBabel。用获准使用的本地标签图执行 `python tools/render.py LABELS.nii.gz output` 可生成三个方向的切片序列。

### Atlas 001

[AAL3v1 · official 1 / 2 mm](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-001) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-001) · [Source / 来源](https://www.gin.cnrs.fr/en/tools/aal/) · GIN · GNU GPL · [Notices](NOTICES.txt)

`AAL3v1_1mm.nii.gz`

Rolls ET, Huang CC, Lin CP, Feng J, Joliot M (2020). [Automated anatomical labelling atlas 3](https://doi.org/10.1016/j.neuroimage.2019.116189).

### Atlas 002

[AAL2 · 2015](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-002) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-002) · [Source / 来源](https://www.gin.cnrs.fr/wp-content/uploads/aal2_for_SPM12.tar.gz) · GIN · GNU GPL · [Notices](NOTICES.txt)

`ROI_MNI_V5.nii`

Rolls ET, Joliot M, Tzourio-Mazoyer N (2015). [Implementation of a new parcellation of the orbitofrontal cortex in the automated anatomical labeling atlas](https://doi.org/10.1016/j.neuroimage.2015.07.075).

### Atlas 003

[AAL · 2002](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-003) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-003) · [Source / 来源](https://www.gin.cnrs.fr/wp-content/uploads/aal_for_SPM8.zip) · GIN · GNU GPL · [Notices](NOTICES.txt)

`ROI_MNI_V4.nii`

Tzourio-Mazoyer N, Landeau B, Papathanassiou D, Crivello F, Etard O, Delcroix N, Mazoyer B, Joliot M (2002). [Automated anatomical labeling of activations in SPM using a macroscopic anatomical parcellation of the MNI MRI single-subject brain](https://doi.org/10.1006/nimg.2001.0978).

### Atlas 004

[AAL3 · CAT12](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-004) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-004) · [Source / 来源](https://github.com/ChristianGaser/cat12/tree/main/templates_MNI152NLin2009cAsym) · GIN · GNU GPL / CAT12 · GPL-2.0 · [Notices](NOTICES.txt)

`aal3.nii.gz`

Rolls ET, Huang CC, Lin CP, Feng J, Joliot M (2020). [Automated anatomical labelling atlas 3](https://doi.org/10.1016/j.neuroimage.2019.116189).  
Gaser C, Dahnke R, Thompson PM, Kurth F, Luders E, The Alzheimer's Disease Neuroimaging Initiative (2024). [CAT: a computational anatomy toolbox for the analysis of structural MRI data](https://doi.org/10.1093/gigascience/giae049).

### Atlas 005

[recon-all / aseg](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=en#atlas-005) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=zh#atlas-005) · [Source / 来源](https://surfer.nmr.mgh.harvard.edu/fswiki/FreeSurferSoftwareLicense) · MGH · [FreeSurfer Software License](NOTICES.txt)

`fsaverage / aseg.mgz`

Fischl B, Salat DH, Busa E, Albert M, Dieterich M, Haselgrove C, van der Kouwe A, Killiany R, Kennedy D, Klaveness S, Montillo A, Makris N, Rosen B, Dale AM (2002). [Whole brain segmentation: automated labeling of neuroanatomical structures in the human brain](https://doi.org/10.1016/s0896-6273(02)00569-x).  
Fischl B (2012). [FreeSurfer](https://doi.org/10.1016/j.neuroimage.2012.01.021).

### Atlas 006

[Desikan–Killiany · DK / aparc](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-006) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-006) · [Source / 来源](https://surfer.nmr.mgh.harvard.edu/fswiki/FreeSurferSoftwareLicense) · MGH · [FreeSurfer Software License](NOTICES.txt)

`fsaverage / aparc+aseg.mgz`

Desikan RS, Ségonne F, Fischl B, Quinn BT, Dickerson BC, Blacker D, Buckner RL, Dale AM, Maguire RP, Hyman BT, Albert MS, Killiany RJ (2006). [An automated labeling system for subdividing the human cerebral cortex on MRI scans into gyral based regions of interest](https://doi.org/10.1016/j.neuroimage.2006.01.021).

### Atlas 007

[Destrieux · aparc.a2009s](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-007) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-007) · [Source / 来源](https://surfer.nmr.mgh.harvard.edu/fswiki/FreeSurferSoftwareLicense) · MGH · [FreeSurfer Software License](NOTICES.txt)

`fsaverage / aparc.a2009s+aseg.mgz`

Destrieux C, Fischl B, Dale A, Halgren E (2010). [Automatic parcellation of human cortical gyri and sulci using standard anatomical nomenclature](https://doi.org/10.1016/j.neuroimage.2010.06.010).

### Atlas 008

[Desikan–Killiany–Tourville · DKT](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-008) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-008) · [Source / 来源](https://github.com/ChristianGaser/cat12/tree/main/templates_MNI152NLin2009cAsym) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

`lotter2025_DKT.nii.gz`

Klein A, Tourville J (2012). [101 labeled brain images and a consistent human cortical labeling protocol](https://doi.org/10.3389/fnins.2012.00171).  
Lotter LD (2025). [FreeSurfer parcellations in MNI space](https://doi.org/10.12751/g-node.2mnxpm).

### Atlas 009

[aparc.a2005s · legacy](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-009) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-009) · [Source / 来源](https://surfer.nmr.mgh.harvard.edu/fswiki/FreeSurferSoftwareLicense) · MGH · [FreeSurfer Software License](NOTICES.txt)

`fsaverage / aparc.a2005s+aseg.mgz`

Fischl B, van der Kouwe A, Destrieux C, Halgren E, Ségonne F, Salat DH, Busa E, Seidman LJ, Goldstein J, Kennedy D, Caviness V, Makris N, Rosen B, Dale AM (2004). [Automatically parcellating the human cerebral cortex](https://doi.org/10.1093/cercor/bhg087).  
Destrieux C, Fischl B, Dale A, Halgren E (2010). [Automatic parcellation of human cortical gyri and sulci using standard anatomical nomenclature](https://doi.org/10.1016/j.neuroimage.2010.06.010).

### Atlas 010

[wmparc](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-010) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-010) · [Source / 来源](https://surfer.nmr.mgh.harvard.edu/fswiki/FreeSurferSoftwareLicense) · MGH · [FreeSurfer Software License](NOTICES.txt)

`cvs_avg35 / wmparc.mgz`

Desikan RS, Ségonne F, Fischl B, Quinn BT, Dickerson BC, Blacker D, Buckner RL, Dale AM, Maguire RP, Hyman BT, Albert MS, Killiany RJ (2006). [An automated labeling system for subdividing the human cerebral cortex on MRI scans into gyral based regions of interest](https://doi.org/10.1016/j.neuroimage.2006.01.021).  
Fischl B (2012). [FreeSurfer](https://doi.org/10.1016/j.neuroimage.2012.01.021).

### Atlas 011

[fsaverage](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-011) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-011) · [Source / 来源](https://surfer.nmr.mgh.harvard.edu/fswiki/FreeSurferSoftwareLicense) · MGH · [FreeSurfer Software License](NOTICES.txt)

`fsaverage / aparc.a2005s+aseg.mgz`

Fischl B, Sereno MI, Tootell RB, Dale AM (1999). [High-resolution intersubject averaging and a coordinate system for the cortical surface](https://doi.org/10.1002/(sici)1097-0193(1999)8:4<272::aid-hbm10>3.0.co;2-4).  
Fischl B (2012). [FreeSurfer](https://doi.org/10.1016/j.neuroimage.2012.01.021).

### Atlas 012

[CVS avg35 / avg35_inMNI152](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-012) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-012) · [Source / 来源](https://surfer.nmr.mgh.harvard.edu/fswiki/FreeSurferSoftwareLicense) · MGH · [FreeSurfer Software License](NOTICES.txt)

`cvs_avg35_inMNI152 / aparc.a2009s+aseg.mgz`

Postelnicu G, Zollei L, Fischl B (2009). [Combined volumetric and surface registration](https://doi.org/10.1109/tmi.2008.2004426).

### Atlas 014

[Lotter 2025 · CAT12](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-014) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-014) · [Source / 来源](https://github.com/ChristianGaser/cat12/tree/main/templates_MNI152NLin2009cAsym) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

`lotter2025_a2009s.nii.gz`

Lotter LD (2025). [FreeSurfer parcellations in MNI space](https://doi.org/10.12751/g-node.2mnxpm).  
Gaser C, Dahnke R, Thompson PM, Kurth F, Luders E, The Alzheimer's Disease Neuroimaging Initiative (2024). [CAT: a computational anatomy toolbox for the analysis of structural MRI data](https://doi.org/10.1093/gigascience/giae049).

### Atlas 015

[Pandora · GMParc](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-015) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-015) · [Source / 来源](https://github.com/MASILab/Pandora-WhiteMatterAtlas) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

`aparc+aseg.nii.gz`

Hansen CB, Yang Q, Lyu I, Rheault F, Kerley C, Chandio BQ, Fadnavis S, Williams O, Shafer AT, Resnick SM, Zald DH, Cutting LE, Taylor WD, Boyd B, Garyfallidis E, Anderson AW, Descoteaux M, Landman BA, Schilling KG (2021). [Pandora: 4-D White Matter Bundle Population-Based Atlases Derived from Diffusion MRI Fiber Tractography](https://doi.org/10.1007/s12021-020-09497-1).  
Fischl B (2012). [FreeSurfer](https://doi.org/10.1016/j.neuroimage.2012.01.021).

### Atlas 021

[SAMSEG](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=en#atlas-021) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=zh#atlas-021) · [Source / 来源](https://surfer.nmr.mgh.harvard.edu/fswiki/FreeSurferSoftwareLicense) · MGH · [FreeSurfer Software License](NOTICES.txt)

`MNI 2009c Asym / samseg.t1.nii.gz`

Puonti O, Iglesias JE, Van Leemput K (2016). [Fast and sequence-adaptive whole-brain segmentation using parametric Bayesian modeling](https://doi.org/10.1016/j.neuroimage.2016.09.011).

### Atlas 022

[SynthSeg](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=en#atlas-022) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=zh#atlas-022) · [Source / 来源](https://surfer.nmr.mgh.harvard.edu/fswiki/FreeSurferSoftwareLicense) · MGH · [FreeSurfer Software License](NOTICES.txt)

`MNI 2009c Asym / synthseg.t1.nii.gz`

Billot B, Greve DN, Puonti O, Thielscher A, Van Leemput K, Fischl B, Dalca AV, Iglesias JE, ADNI (2023). [SynthSeg: Segmentation of brain MRI scans of any contrast and resolution without retraining](https://doi.org/10.1016/j.media.2023.102789).

### Atlas 023

[ScLimbic](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=en#atlas-023) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=zh#atlas-023) · [Source / 来源](https://surfer.nmr.mgh.harvard.edu/fswiki/FreeSurferSoftwareLicense) · MGH · [FreeSurfer Software License](NOTICES.txt)

`MNI 2009c Asym / sclimbic.t1.nii.gz`

Greve DN, Billot B, Cordero D, Hoopes A, Hoffmann M, Dalca AV, Fischl B, Iglesias JE, Augustinack JC (2021). [A deep learning toolbox for automatic segmentation of subcortical limbic structures from MRI images](https://doi.org/10.1016/j.neuroimage.2021.118610).

### Atlas 030

[Cerebellar Atlas in MNI152 space after normalization with FLIRT](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-030) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-030) · [Source / 来源](https://fsl.fmrib.ox.ac.uk/fsl/docs/license.html) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

`Cerebellum-MNIflirt-maxprob-thr25-1mm.nii.gz`

Diedrichsen J, Balsters JH, Flavell J, Cussans E, Ramnani N (2009). [A probabilistic MR atlas of the human cerebellum](https://doi.org/10.1016/j.neuroimage.2009.01.045).

### Atlas 031

[Cerebellar Atlas in MNI152 space after normalization with FNIRT](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-031) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-031) · [Source / 来源](https://fsl.fmrib.ox.ac.uk/fsl/docs/license.html) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

`Cerebellum-MNIfnirt-maxprob-thr25-1mm.nii.gz`

Diedrichsen J, Balsters JH, Flavell J, Cussans E, Ramnani N (2009). [A probabilistic MR atlas of the human cerebellum](https://doi.org/10.1016/j.neuroimage.2009.01.045).

### Atlas 032

[Harvard-Oxford Cortical Structural Atlas](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-032) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-032) · [Source / 来源](https://fsl.fmrib.ox.ac.uk/fsl/docs/license.html) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

`HarvardOxford-cort-maxprob-thr25-1mm.nii.gz`

Makris N, Goldstein JM, Kennedy D, Hodge SM, Caviness VS, Faraone SV, Tsuang MT, Seidman LJ (2006). [Decreased volume of left and total anterior insular lobule in schizophrenia](https://doi.org/10.1016/j.schres.2005.11.020).  
Frazier JA, Chiu S, Breeze JL, Makris N, Lange N, Kennedy DN, Herbert MR, Bent EK, Koneru VK, Dieterich ME, Hodge SM, Rauch SL, Grant PE, Cohen BM, Seidman LJ, Caviness VS, Biederman J (2005). [Structural brain magnetic resonance imaging of limbic and thalamic volumes in pediatric bipolar disorder](https://doi.org/10.1176/appi.ajp.162.7.1256).

### Atlas 033

[Harvard-Oxford Subcortical Structural Atlas](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-033) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-033) · [Source / 来源](https://fsl.fmrib.ox.ac.uk/fsl/docs/license.html) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

`HarvardOxford-sub-maxprob-thr25-1mm.nii.gz`

Frazier JA, Chiu S, Breeze JL, Makris N, Lange N, Kennedy DN, Herbert MR, Bent EK, Koneru VK, Dieterich ME, Hodge SM, Rauch SL, Grant PE, Cohen BM, Seidman LJ, Caviness VS, Biederman J (2005). [Structural brain magnetic resonance imaging of limbic and thalamic volumes in pediatric bipolar disorder](https://doi.org/10.1176/appi.ajp.162.7.1256).  
Makris N, Goldstein JM, Kennedy D, Hodge SM, Caviness VS, Faraone SV, Tsuang MT, Seidman LJ (2006). [Decreased volume of left and total anterior insular lobule in schizophrenia](https://doi.org/10.1016/j.schres.2005.11.020).

### Atlas 054

[Pandora White Matter Atlas](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-054) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-054) · [Source / 来源](https://github.com/MASILab/Pandora-WhiteMatterAtlas) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

`AFQ.nii.gz`

Hansen CB, Yang Q, Lyu I, Rheault F, Kerley C, Chandio BQ, Fadnavis S, Williams O, Shafer AT, Resnick SM, Zald DH, Cutting LE, Taylor WD, Boyd B, Garyfallidis E, Anderson AW, Descoteaux M, Landman BA, Schilling KG (2021). [Pandora: 4-D White Matter Bundle Population-Based Atlases Derived from Diffusion MRI Fiber Tractography](https://doi.org/10.1007/s12021-020-09497-1).

### Atlas 056

[HCP population tract atlas · Yeh 2022](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-056) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-056) · [Source / 来源](https://brain.labsolver.org/hcp_trk_atlas.html) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

`HCP1065 · 64 maps`

Yeh FC (2022). [Population-based tract-to-region connectome of the human brain and its hierarchical topology](https://doi.org/10.1038/s41467-022-32595-4).  
Yeh FC, Panesar S, Fernandes D, Meola A, Yoshino M, Fernandez-Miranda JC, Vettel JM, Verstynen T (2018). [Population-averaged atlas of the macroscale human structural connectome and its network topology](https://doi.org/10.1016/j.neuroimage.2018.05.027).

### Atlas 064

[Schaefer 2018](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-064) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-064) · [Source / 来源](https://raw.githubusercontent.com/ThomasYeoLab/CBIG/master/stable_projects/brain_parcellation/Schaefer2018_LocalGlobal/Parcellations/MNI/Schaefer2018_200Parcels_17Networks_order_FSLMNI152_1mm.nii.gz) · CBIG · [MIT](NOTICES.txt)

`Schaefer2018_200Parcels_17Networks_order_FSLMNI152_1mm.nii.gz`

Schaefer A, Kong R, Gordon EM, Laumann TO, Zuo XN, Holmes AJ, Eickhoff SB, Yeo BTT (2018). [Local-Global Parcellation of the Human Cerebral Cortex from Intrinsic Functional Connectivity MRI](https://doi.org/10.1093/cercor/bhx179).

### Atlas 065

[Yeo 2011](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-065) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-065) · [Source / 来源](https://raw.githubusercontent.com/ThomasYeoLab/CBIG/master/stable_projects/brain_parcellation/Yeo2011_fcMRI_clustering/1000subjects_reference/Yeo_JNeurophysiol11_SplitLabels/MNI152/Yeo2011_17Networks_N1000.split_components.FSL_MNI152_1mm.nii.gz) · CBIG · [MIT](NOTICES.txt)

`Yeo2011_17Networks_N1000.split_components.FSL_MNI152_1mm.nii.gz`

Yeo BT, Krienen FM, Sepulcre J, Sabuncu MR, Lashkari D, Hollinshead M, Roffman JL, Smoller JW, Zöllei L, Polimeni JR, Fischl B, Liu H, Buckner RL (2011). [The organization of the human cerebral cortex estimated by intrinsic functional connectivity](https://doi.org/10.1152/jn.00338.2011).

### Atlas 066

[Tian · Melbourne Subcortex](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-066) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-066) · [Source / 来源](https://github.com/yetianmed/subcortex/blob/master/license.txt) · [Melbourne Subcortex Atlas](https://github.com/yetianmed/subcortex/blob/master/license.txt)

`Tian_Subcortex_S4_7T.nii.gz`

Tian Y, Margulies DS, Breakspear M, Zalesky A (2020). [Topographic organization of the human subcortex unveiled with functional connectivity gradients](https://doi.org/10.1038/s41593-020-00711-6).

### Atlas 068

[Arterial Atlas · Liu](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-068) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-068) · [Source / 来源](https://github.com/Chin-Fu-Liu/Arterial_Atlas) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

`ArterialAtlas.nii`

Liu CF, Hsu J, Xu X, Kim G, Sheppard SM, Meier EL, Miller MI, Hillis AE, Faria AV (2023). [Digital 3D Brain MRI Arterial Territories Atlas](https://doi.org/10.1038/s41597-022-01923-0).

### Atlas 078

[CerebrA](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-078) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-078) · [Source / 来源](https://doi.gin.g-node.org/10.12751/g-node.be5e62/) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)

`CerebrA.nii`

Manera AL, Dadar M, Fonov V, Collins DL (2020). [CerebrA, registration and manual label correction of Mindboggle-101 atlas for MNI-ICBM152 template](https://doi.org/10.1038/s41597-020-0557-9).

### Atlas 079

[SRI24](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-079) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-079) · [Source / 来源](https://www.nitrc.org/forum/forum.php?forum_id=2284) · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/)

`lpba40.nii.gz`

Rohlfing T, Zahr NM, Sullivan EV, Pfefferbaum A (2010). [The SRI24 multichannel atlas of normal adult human brain structure](https://doi.org/10.1002/hbm.20906).

### Atlas 084

[CoBrALab · MAGeTbrain](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-084) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-084) · [Source / 来源](https://github.com/CoBrALab/atlases) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

`5-atlas-subcortical / brain2_labels.mnc`

Chakravarty MM, Steadman P, van Eede MC, Calcott RD, Gu V, Shaw P, Raznahan A, Collins DL, Lerch JP (2013). [Performing label-fusion-based segmentation using multiple automatically generated templates](https://doi.org/10.1002/hbm.22092).  
Winterburn JL, Pruessner JC, Chavez S, Schira MM, Lobaugh NJ, Voineskos AN, Chakravarty MM (2013). [A novel in vivo atlas of human hippocampal subfields using high-resolution 3 T magnetic resonance imaging](https://doi.org/10.1016/j.neuroimage.2013.02.003).  
Park MT, Pipitone J, Baer LH, Winterburn JL, Shah Y, Chavez S, Schira MM, Lobaugh NJ, Lerch JP, Voineskos AN, Chakravarty MM (2014). [Derivation of high-resolution MRI atlases of the human cerebellum at 3T and segmentation using multiple automatically generated templates](https://doi.org/10.1016/j.neuroimage.2014.03.037).  
Tullo S, Devenyi GA, Patel R, Park MTM, Collins DL, Chakravarty MM (2018). [Warping an atlas derived from serial histology to 5 high-resolution MRIs](https://doi.org/10.1038/sdata.2018.107).

### Atlas 088

[USCBrain · BrainSuite](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-088) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-088) · [Source / 来源](https://brainsuite.org/uscbrainatlas/) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

`USCBrain.label.nii.gz`

Joshi AA, Choi S, Liu Y, Chong M, Sonkar G, Gonzalez-Martinez J, Nair D, Wisnowski JL, Haldar JP, Shattuck DW, Damasio H, Leahy RM (2022). [A hybrid high-resolution anatomical MRI atlas with sub-parcellation of cortical gyri using resting fMRI](https://doi.org/10.1016/j.jneumeth.2022.109566).

### Atlas 105

[CIT168 Subcortical (Pauli)](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-105) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-105) · [Source / 来源](https://osf.io/jkzwp/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

`CIT168toMNI152-2009c_prob.nii.gz`

Pauli WM, Nili AN, Tyszka JM (2018). [A high-resolution probabilistic in vivo atlas of human subcortical brain nuclei](https://doi.org/10.1038/sdata.2018.63).  
Tyszka, Julian Michael; Okamoto, Masako; Pauli, Wolfgang Martin; Nili, Amanda (2017). [Reinforcement Learning Atlas](https://doi.org/10.17605/osf.io/jkzwp).

### Atlas 106

[CIT168 Amygdala (Tyszka & Pauli)](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-106) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-106) · [Source / 来源](https://github.com/canlab/Neuroimaging_Pattern_Masks/blob/master/Atlases_and_parcellations/2016_CIT168_Amygdala_v1.0.3/LICENSE.txt) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

`CIT168_pAmyNuc_1mm_MNI.nii.gz`

Tyszka JM, Pauli WM (2016). [In vivo delineation of subdivisions of the human amygdaloid complex in a high-resolution group template](https://doi.org/10.1002/hbm.23289).

### Atlas 107

[HOA 2.0 Subcortical Parcellations](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-107) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-107) · [Source / 来源](https://github.com/HOA-2/SubcorticalParcellations/blob/main/LICENSE.md) · [3D Slicer, Part B](NOTICES.txt)

`malf2Labels.nii.gz`

Rushmore RJ, Sunderland K, Carrington H, Chen J, Halle M, Lasso A, Papadimitriou G, Prunier N, Rizzoni E, Vessey B, Wilson-Braun P, Rathi Y, Kubicki M, Bouix S, Yeterian E, Makris N (2022). [Anatomically curated segmentation of human subcortical structures in high resolution magnetic resonance imaging: An open science approach](https://doi.org/10.3389/fnana.2022.894606).

### Atlas 125

[NSD Hypothalamus (Neudorfer)](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-125) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-125) · [Source / 来源](https://zenodo.org/records/3724192) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

`atlas_labels_0.5mm.nii.gz`

Neudorfer C, Germann J, Elias GJB, Gramer R, Boutet A, Lozano AM (2020). [A high-resolution in vivo magnetic resonance imaging atlas of the human hypothalamic region](https://doi.org/10.1038/s41597-020-00644-6).  
Germann, Jurgen; Neudorfer, Clemens; Elias, Gavin J.B; Boutet, Alexandre; Gramer, Robert; Lozano, Andres M (2020). [NSD_hypothalamus_atlas](https://doi.org/10.5281/zenodo.3724192).

### Atlas 128

[Harvard Ascending Arousal Network Atlas](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-128) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-128) · [Source / 来源](https://datadryad.org/dataset/doi%3A10.5061/dryad.zw3r228d2) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)

`AAN_Brainstem_MNI152_1mm_v2p0.nii.gz`

Edlow, Brian; Kinney, Hannah (2023). [Harvard Ascending Arousal Network Atlas – Version 2.0](https://doi.org/10.5061/dryad.zw3r228d2).  
Edlow BL, Takahashi E, Wu O, Benner T, Dai G, Bu L, Grant PE, Greer DM, Greenberg SM, Kinney HC, Folkerth RD (2012). [Neuroanatomic connectivity of the human ascending arousal system critical to consciousness and its disorders](https://doi.org/10.1097/nen.0b013e3182588293).  
Edlow BL, Olchanyi M, Freeman HJ, Li J, Maffei C, Snider SB, Zöllei L, Iglesias JE, Augustinack J, Bodien YG, Haynes RL, Greve DN, Diamond BR, Stevens A, Giacino JT, Destrieux C, van der Kouwe A, Brown EN, Folkerth RD, Fischl B, Kinney HC (2024). [Multimodal MRI reveals brainstem connections that sustain wakefulness in human consciousness](https://doi.org/10.1126/scitranslmed.adj4303).

### Atlas 130

[Probabilistic LC Atlas (NeuroVault 807770)](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-130) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-130) · [Source / 来源](https://osf.io/z49dv/) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)

`mean_label_MNI1mm_LC_all.nii.gz`

Lee TH, Kim SH, Neal J, Katz B, Kim IH (2024). [A collection of 157 individual neuromelanin-sensitive images accompanied by non-linear neuromelanin-sensitive atlas and a probabilistic locus coeruleus atlas](https://doi.org/10.1016/j.dib.2024.110140).  
Andlab-Virginia-Tech (2024). [157 neuromelanin-sensitive image dataset (age: 8 - 64yrs)](https://doi.org/10.17605/osf.io/z49dv).

### Atlas 132

[CoBrALab 5-atlas-subcortical](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-132) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-132) · [Source / 来源](https://github.com/CoBrALab/atlases/blob/master/LICENCE.txt) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

`labels_manual / brain1_labels.mnc`

Tullo S, Devenyi GA, Patel R, Park MTM, Collins DL, Chakravarty MM (2018). [Warping an atlas derived from serial histology to 5 high-resolution MRIs](https://doi.org/10.1038/sdata.2018.107).

### Atlas 133

[CoBrALab Habenula](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-133) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-133) · [Source / 来源](https://github.com/CoBrALab/atlases/blob/master/LICENCE.txt) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

`labels / brain1_labels.mnc`

Germann J, Gouveia FV, Martinez RCR, Zanetti MV, de Souza Duran FL, Chaim-Avancini TM, Serpa MH, Chakravarty MM, Devenyi GA (2020). [Fully Automated Habenula Segmentation Provides Robust and Reliable Volume Estimation Across Large Magnetic Resonance Imaging Datasets, Suggesting Intriguing Developmental Trajectories in Psychiatric Disease](https://doi.org/10.1016/j.bpsc.2020.01.004).

### Atlas 134

[CoBrALab Amygdala](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-134) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-134) · [Source / 来源](https://github.com/CoBrALab/atlases/blob/master/LICENCE.txt) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

`labels / brain1_labels.mnc`

Entis JJ, Doerga P, Barrett LF, Dickerson BC (2012). [A reliable protocol for the manual segmentation of the human amygdala and its subregions using ultra-high resolution MRI](https://doi.org/10.1016/j.neuroimage.2011.12.073).  
Treadway MT, Waskom ML, Dillon DG, Holmes AJ, Park MTM, Chakravarty MM, Dutra SJ, Polli FE, Iosifescu DV, Fava M, Gabrieli JDE, Pizzagalli DA (2015). [Illness progression, recent stress, and morphometry of hippocampal subfields and medial prefrontal cortex in major depression](https://doi.org/10.1016/j.biopsych.2014.06.018).

### Atlas 135

[CoBrALab / Winterburn](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-135) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-135) · [Source / 来源](https://github.com/CoBrALab/atlases/blob/master/LICENCE.txt) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

`labels / brain1_labels.mnc`

Winterburn JL, Pruessner JC, Chavez S, Schira MM, Lobaugh NJ, Voineskos AN, Chakravarty MM (2013). [A novel in vivo atlas of human hippocampal subfields using high-resolution 3 T magnetic resonance imaging](https://doi.org/10.1016/j.neuroimage.2013.02.003).

### Atlas 136

[CoBrALab Hippocampal White Matter](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-136) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-136) · [Source / 来源](https://github.com/CoBrALab/atlases/blob/master/LICENCE.txt) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

`labels / brain1_labels.mnc`

Amaral RSC, Park MTM, Devenyi GA, Lynn V, Pipitone J, Winterburn J, Chavez S, Schira M, Lobaugh NJ, Voineskos AN, Pruessner JC, Chakravarty MM, Alzheimer’s Disease Neuroimaging Initiative (2018). [Manual segmentation of the fornix, fimbria, and alveus on high-resolution 3T MRI: Application via fully-automated mapping of the human memory circuit white and grey matter in healthy and pathological aging](https://doi.org/10.1016/j.neuroimage.2016.10.027).

### Atlas 138

[ASHS-PMC](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-138) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-138) · [Source / 来源](https://huggingface.co/datasets/upennpatchlab/ashs_atlases) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

`upennpmc_20210803 · refspace_meanseg_left.nii.gz`

Yushkevich PA, Pluta JB, Wang H, Xie L, Ding SL, Gertje EC, Mancuso L, Kliot D, Das SR, Wolk DA (2015). [Automated volumetry and regional thickness analysis of hippocampal subfields and medial temporal cortical structures in mild cognitive impairment](https://doi.org/10.1002/hbm.22627).

### Atlas 139

[ASHS-PMC-T1 / T1ext](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-139) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-139) · [Source / 来源](https://huggingface.co/datasets/upennpatchlab/ashs_atlases) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

`upennpmc_t1_20230717 · refspace_meanseg_left.nii.gz`

Xie L, Wisse LEM, Pluta J, de Flores R, Piskin V, Manjón JV, Wang H, Das SR, Ding SL, Wolk DA, Yushkevich PA, Alzheimer's Disease Neuroimaging Initiative (2019). [Automated segmentation of medial temporal lobe subregions on in vivo T1-weighted MRI in early stages of Alzheimer's disease](https://doi.org/10.1002/hbm.24607).  
Wuestefeld A, Pichet Binette A, van Westen D, Strandberg O, Stomrud E, Mattsson-Carlgren N, Janelidze S, Smith R, Palmqvist S, Baumeister H, Berron D, Yushkevich PA, Hansson O, Spotorno N, Wisse LEM (2024). [Medial temporal lobe atrophy patterns in early-versus late-onset amnestic Alzheimer's disease](https://doi.org/10.1186/s13195-024-01571-z).  
Sadeghpour N, Lim SA, Wuestefeld A, Denning AE, Ittyerah R, Trotman W, Chung E, Sadaghiani S, Prabhakaran K, Bedard ML, Ohm DT, Artacho-Pérula E, de Onzoño Martin MMI, Muñoz M, Romero FJM, González JCD, Del Arroyo Jiménez M, Del Marcos Rabal M, Insausti Serrano AM, González NV, Sánchez SC, de la Rosa Prieto C, Insausti R, McMillan C, Lee EB, Detre JA, Das SR, Xie L, Tisdall MD, Irwin DJ, Wolk DA, Yushkevich PA, Wisse LEM (2025). [Developing an Anatomically Valid Segmentation Protocol for Anterior Regions of the Medial Temporal Lobe for Neurodegenerative Diseases](https://doi.org/10.1002/hipo.70027).

### Atlas 140

[ASHS ABC / Magdeburg](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-140) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-140) · [Source / 来源](https://huggingface.co/datasets/upennpatchlab/ashs_atlases) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

`abc_prisma_20200406 · refspace_meanseg_left.nii.gz`

Yushkevich PA, Pluta JB, Wang H, Xie L, Ding SL, Gertje EC, Mancuso L, Kliot D, Das SR, Wolk DA (2015). [Automated volumetry and regional thickness analysis of hippocampal subfields and medial temporal cortical structures in mild cognitive impairment](https://doi.org/10.1002/hbm.22627).  
Berron D, Vieweg P, Hochkeppler A, Pluta JB, Ding SL, Maass A, Luther A, Xie L, Das SR, Wolk DA, Wolbers T, Yushkevich PA, Düzel E, Wisse LEM (2017). [A protocol for manual segmentation of medial temporal lobe subregions in 7 Tesla MRI](https://doi.org/10.1016/j.nicl.2017.05.022).

### Atlas 145

[CoBrALab Cerebellum](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-145) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-145) · [Source / 来源](https://github.com/CoBrALab/atlases/blob/master/LICENCE.txt) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

`labels / brain1_labels.mnc`

Park MT, Pipitone J, Baer LH, Winterburn JL, Shah Y, Chavez S, Schira MM, Lobaugh NJ, Lerch JP, Voineskos AN, Chakravarty MM (2014). [Derivation of high-resolution MRI atlases of the human cerebellum at 3T and segmentation using multiple automatically generated templates](https://doi.org/10.1016/j.neuroimage.2014.03.037).

### Atlas 153

[dHCP fetal atlas (Uus)](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-153) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-153) · [Source / 来源](https://doi.gin.g-node.org/10.12751/g-node.ysgsy1/) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)

`tissue-t30.00_dhcp-19.nii.gz`

Uus AU, Kyriakopoulou V, Makropoulos A, Fukami-Gartner A, Cromb D, Davidson A, Cordero-Grande L, Price AN, Grigorescu I, Williams LZJ, Robinson EC, Lloyd D, Pushparajah K, Story L, Hutter J, Counsell SJ, Edwards AD, Rutherford MA, Hajnal JV, Deprez M (2023). [BOUNTI: Brain vOlumetry and aUtomated parcellatioN for 3D feTal MRI](https://doi.org/10.1101/2023.04.18.537347).  
Uus A, Kyriakopoulou V, Cordero Grande L, Christiaens D, Pietsch M, Price A, Wilson S, Patkee P, Karolis S, Schuh A, Gartner A, Williams L, Hughes E, Arichi T, O'Muircheartaigh J, Hutter J, Robinson E, Tournier JD, Rueckert D, Counsell S, Rutherford M, Deprez M, Hajnal JV, Edwards AD (2023). [Multi-channel spatio-temporal MRI atlas of the normal fetal brain development from the developing Human Connectome Project](https://doi.org/10.12751/g-node.ysgsy1).

### Atlas 155

[SBA fetal atlas (Fidon)](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-155) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-155) · [Source / 来源](https://zenodo.org/records/5484068) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)

`GA29 operated · parcellation.nii.gz`

Fidon L, Viola E, Mufti N, David AL, Melbourne A, Demaerel P, Ourselin S, Vercauteren T, Deprest J, Aertsen M (2021). [A spatio-temporal atlas of the developing fetal brain with spina bifida aperta](https://doi.org/10.12688/openreseurope.13914.2).  
Fidon, Lucas; Viola, Elizabeth; Mufti, Nada; David, Anna; Melbourne, Andrew; Demaerel, Philippe; Ourselin, Sebastien; Vercauteren, Tom; Deprest, Jan; Aertsen, Michael (2021). [Spina Bifida Aperta Spatio-temporal Brain MRI Atlas](https://doi.org/10.5281/zenodo.5484068).

### Atlas 161

[dHCP volumetric atlas (Schuh)](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-161) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-161) · [Source / 来源](https://doi.gin.g-node.org/10.12751/g-node.d2b353/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

`tpl-dhcpVol_cohort-40_res-1_desc-structures_dseg.nii.gz`

Schuh A, Makropoulos A, Robinson EC, Cordero-Grande L, Hughes E, Hutter J, Price AN, Murgasova M, Teixeira RPAG, Tusor N, Steinweg JK, Victor S, Rutherford MA, Hajnal JV, Edwards AD, Rueckert D (2018). [Unbiased construction of a temporally consistent morphological atlas of neonatal brain development](https://doi.org/10.1101/251512).  
Schuh A, Makropoulos A, Robinson EC, Cordero-Grande L, Hughes E, Hutter J, Price AN, Murgasova M, Teixeira RPAG, Tusor N, Steinweg J, Victor S, Rutherford MA, Hajnal JV, Edwards AD, Rueckert D (2018). [Unbiased and temporally consistent morphological atlas of neonatal brain development](https://doi.org/10.12751/g-node.d2b353).

### Atlas 162

[M-CRIB](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-162) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-162) · [Source / 来源](https://osf.io/2yx8u/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

`M-CRIB_orig_P01_parc.nii.gz`

Alexander B, Murray AL, Loh WY, Matthews LG, Adamson C, Beare R, Chen J, Kelly CE, Rees S, Warfield SK, Anderson PJ, Doyle LW, Spittle AJ, Cheong JLY, Seal ML, Thompson DK (2017). [A new neonatal cortical and subcortical brain atlas: the Melbourne Children's Regional Infant Brain (M-CRIB) atlas](https://doi.org/10.1016/j.neuroimage.2016.09.068).

### Atlas 163

[M-CRIB 2.0](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-163) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-163) · [Source / 来源](https://osf.io/4vthr/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

`M-CRIB_2-0_P01_parc.nii.gz`

Alexander B, Loh WY, Matthews LG, Murray AL, Adamson C, Beare R, Chen J, Kelly CE, Anderson PJ, Doyle LW, Spittle AJ, Cheong JLY, Seal ML, Thompson DK (2019). [Desikan-Killiany-Tourville Atlas Compatible Version of M-CRIB Neonatal Parcellated Whole Brain Atlas: The M-CRIB 2.0](https://doi.org/10.3389/fnins.2019.00034).

### Atlas 165

[M-CRIB-WM](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-165) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-165) · [Source / 来源](https://osf.io/mnwv9/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

`M-CRIB-WM_P02_parc_smallrange.nii.gz`

Alexander B, Yang JY, Yao SHW, Wu MH, Chen J, Kelly CE, Ball G, Matthews LG, Seal ML, Anderson PJ, Doyle LW, Cheong JLY, Spittle AJ, Thompson DK (2020). [White matter extension of the Melbourne Children's Regional Infant Brain atlas: M-CRIB-WM](https://doi.org/10.1002/hbm.24948).

### Atlas 173

[Age-specific white matter atlas (6–8 years)](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-173) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-173) · [Source / 来源](https://neurovault.org/collections/7114/) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)

`CRICBristol · 21 maps`

Spencer APC, Byrne H, Lee-Kelland R, Jary S, Thoresen M, Cowan FM, Chakkarapani E, Brooks JCW (2022). [An Age-Specific Atlas for Delineation of White Matter Pathways in Children Aged 6-8 Years](https://doi.org/10.1089/brain.2021.0058).

## Additional examples

新增内置示例

### Atlas 013

[Brodmann ex vivo / PALS-B12](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-013) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-013) · [Source / 来源](https://surfer.nmr.mgh.harvard.edu/fswiki/BrodmannAreaMaps) · [FreeSurfer terms](NOTICES.txt)

`fsaverage · *_exvivo.thresh.label`

FreeSurfer 8.1.0. For each cortical voxel in the fsaverage ribbon, the nearest white or pial vertex supplies its thresholded ex vivo label. Overlapping vertices are omitted. Display IDs separate hemispheres.

在 fsaverage 皮层带内就近取白质面或软脑膜面顶点的离体阈值标签。重叠顶点留空，显示编号区分左右半球。

Fischl B, Rajendran N, Busa E, Augustinack J, Hinds O, Yeo BT, Mohlberg H, Amunts K, Zilles K, Zilles K (2008). [Cortical folding patterns and predicting cytoarchitecture](https://doi.org/10.1093/cercor/bhm225).  
Van Essen DC (2005). [A Population-Average, Landmark- and Surface-based (PALS) atlas of human cerebral cortex](https://doi.org/10.1016/j.neuroimage.2005.06.058).

### Atlas 059

[MultiConn](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-059) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-059) · [Source / 来源](https://doi.org/10.5281/zenodo.4919132) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

`wmatlas.scale1.bundcount.nii.gz`

Alemán-Gómez, Griffa, Houde, Najdenovska, Bach Cuadra, Descoteaux and Hagmann. Scale 1 bundle counts grouped by powers of two, from 1 to ≥512. Colors indicate count ranges.

第 1 尺度的体素纤维束数量，从 1 到 ≥512 按 2 的幂分档。颜色表示数量范围，不区分纤维束名称。

Alemán-Gómez Y, Griffa A, Houde JC, Najdenovska E, Magon S, Cuadra MB, Descoteaux M, Hagmann P (2022). [A multi-scale probabilistic atlas of the human connectome](https://doi.org/10.1038/s41597-022-01624-8).  
Alemán-Gómez, Yasser; Griffa, Alessandra; Houde, J. C.; Najdenovska, Elena; Bach Cuadra, Meritxell; Descoteaux, Maxime; Hagmann, Patric (2021). [Dataset: A multi-scale probabilistic atlas of the human connectome](https://doi.org/10.5281/zenodo.4919132).  
Alemán-Gómez, Yasser; Griffa, Alessandra; Houde, J. C.; Najdenovska, Elena; Bach Cuadra, Meritxell; Spencer, Arthur PC; Descoteaux, Maxime; Hagmann, Patric (2026). [Dataset: A multi-scale probabilistic atlas of the human connectome](https://doi.org/10.5281/zenodo.20341016).

### Atlas 076

[Mindboggle-101](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-076) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-076) · [Source / 来源](https://doi.org/10.5281/zenodo.22070005) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [FreeSurfer terms](NOTICES.txt)

`DKT31atlas101subjects.gcs → fsaverage`

Klein and Tourville. The two DKT31atlas101subjects classifiers from [Mindboggle](https://osf.io/kgdey/) were applied to the left and right fsaverage spheres with FreeSurfer 8.1.0 mris_ca_label, projected as in 013. The [separate manual subcortical set](https://doi.org/10.5281/zenodo.22071825) was not used.

用 FreeSurfer 在 fsaverage 双侧球面上运行 Mindboggle-101 的 DKT31 分类器，再按第 013 项的方法投影。未使用单独发布的手工皮层下标注。

Klein A, Tourville J (2012). [101 labeled brain images and a consistent human cortical labeling protocol](https://doi.org/10.3389/fnins.2012.00171).

### Atlas 090

[OASIS-30 · ANTs Atropos](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-090) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-090) · [Source / 来源](https://github.com/templateflow/tpl-OASIS30ANTs/blob/master/template_description.json) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

`tpl-OASIS30ANTs_res-1_desc-tissues6_dseg.nii.gz`

Avants and Tustison, OASIS30ANTs via TemplateFlow. Six tissue classes from the res-1 segmentation, with its matching TSV.

采用 TemplateFlow 的 OASIS30ANTs 六类组织图和配套 TSV。

[TemplateFlow volume / 图源](https://templateflow.s3.amazonaws.com/tpl-OASIS30ANTs/tpl-OASIS30ANTs_res-1_desc-tissues6_dseg.nii.gz)

Avants BB, Tustison NJ, Wu J, Cook PA, Gee JC (2011). [An open source multivariate framework for n-tissue segmentation with evaluation on public data](https://doi.org/10.1007/s12021-011-9109-y).  
Tustison NJ, Cook PA, Klein A, Song G, Das SR, Duda JT, Kandel BM, van Strien N, Stone JR, Gee JC, Avants BB (2014). [Large-scale evaluation of ANTs and FreeSurfer cortical thickness measurements](https://doi.org/10.1016/j.neuroimage.2014.05.044).  
Marcus DS, Wang TH, Parker J, Csernansky JG, Morris JC, Buckner RL (2007). [Open Access Series of Imaging Studies (OASIS): cross-sectional MRI data in young, middle aged, nondemented, and demented older adults](https://doi.org/10.1162/jocn.2007.19.9.1498).

### Atlas 113

[MASSP (Nighres)](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=en#atlas-113) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=zh#atlas-113) · [Source / 来源](https://doi.org/10.21942/uva.19646313.v1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

`massp2021-parcellation_decade-18to80.nii.gz`

Bazin and Forstmann. The published 18–80 year MASSP 2021 parcellation was reoriented from RPS to RAS. This example does not contain the Nighres model priors.

MASSP 2021 的 18–80 岁分区图从 RPS 重排为 RAS。未使用算法包的先验文件。

Bazin PL, Alkemade A, Mulder MJ, Henry AG, Forstmann BU (2020). [Multi-contrast anatomical subcortical structures parcellation](https://doi.org/10.7554/elife.59430).  
Bazin PL, Groot JM, Miletic S, Groenewegen L, Trutti AC, Mulder MJ, Forstmann BU, Alkemade A (2025). [Automated parcellation and atlasing of the human subcortex with ultra-high resolution quantitative MRI](https://doi.org/10.1162/imag_a_00560).  
Bazin, P.L.E.A.; Forstmann, B.U.; Alkemade, J.M.; Miletić, S.; Isherwood, S.J.S (2022). [MASSP 2021 Lifespan Probabilistic Atlas](https://doi.org/10.21942/uva.19646313.v1).

### Atlas 168

[UNC Infant 0-1-2 (Shi)](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-168) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-168) · [Source / 来源](https://github.com/templateflow/tpl-UNCInfant/blob/master/template_description.json) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

`tpl-UNCInfant_cohort-1_atlas-AAL_res-1_dseg.nii.gz`

Shi, Yap, Wu, Jia, Gilmore, Lin and Shen. TemplateFlow cohort 1, neonatal AAL, curated by O. Esteban.

采用 TemplateFlow 第 1 组新生儿 AAL 分区，来源为 Shi 等的 UNC 婴儿图谱。

[TemplateFlow volume / 图源](https://templateflow.s3.amazonaws.com/tpl-UNCInfant/cohort-1/tpl-UNCInfant_cohort-1_atlas-AAL_res-1_dseg.nii.gz)

Shi F, Yap PT, Wu G, Jia H, Gilmore JH, Lin W, Shen D (2011). [Infant brain atlases from neonates to 1- and 2-year-olds](https://doi.org/10.1371/journal.pone.0018746).

### Atlas 175

[MNI Pediatric / NIHPD](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-175) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-175) · [Source / 来源](https://github.com/templateflow/tpl-MNIPediatricAsym) · [MNI notice](NOTICES.txt)

`MNIPediatricAsym · cohort 1 · 2 mm · CSF / GM / WM`

Fonov, Evans, Botteron, Almli, McKinstry and Collins. TemplateFlow cohort 1, 4.5–18.5 years, 2 mm. The highest of CSF, GM and WM tissue priors is shown above a 0.10 minimum.

全龄组 4.5–18.5 岁，2 mm。比较脑脊液、灰质、白质先验，最大值低于 0.10 留空。

[CSF](https://templateflow.s3.amazonaws.com/tpl-MNIPediatricAsym/cohort-1/tpl-MNIPediatricAsym_cohort-1_res-2_label-CSF_probseg.nii.gz) · [GM](https://templateflow.s3.amazonaws.com/tpl-MNIPediatricAsym/cohort-1/tpl-MNIPediatricAsym_cohort-1_res-2_label-GM_probseg.nii.gz) · [WM](https://templateflow.s3.amazonaws.com/tpl-MNIPediatricAsym/cohort-1/tpl-MNIPediatricAsym_cohort-1_res-2_label-WM_probseg.nii.gz)

Fonov V, Evans AC, Botteron K, Almli CR, McKinstry RC, Collins DL, Brain Development Cooperative Group (2011). [Unbiased average age-appropriate atlases for pediatric studies](https://doi.org/10.1016/j.neuroimage.2010.07.033).  
Fonov V, Evans A, McKinstry R, Almli C, Collins D (2009). [Unbiased nonlinear average age-appropriate brain templates from birth to adulthood](https://doi.org/10.1016/s1053-8119(09)70884-5).

### Atlas 180

[Chinese adult multimodal atlas](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-180) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-180) · [Source / 来源](https://github.com/bieqa/AdultBrainAtlas) · [Attribution · NITRC](https://www.nitrc.org/projects/adultatlas/)

`adult_atlas_label_20Func_94WM.img`

Anqi Qiu and colleagues. The label image has 20 functional and 94 white matter regions. Some names disagree with the side inferred from the header. All directional markers and names are withheld. Do not use for laterality.

Anqi Qiu 团队发布的 20 个功能区及 94 个白质区。部分名称与文件头所示侧别不一致，隐藏所有方向标记和脑区名称，不可用于判断侧别。

Zhu J, Qiu A (2022). [Chinese adult brain atlas with functional and white matter parcellation](https://doi.org/10.1038/s41597-022-01476-2).

## On-demand sources

按需加载的原项目文件

The browser contacts the selected host only after a click. It checks the file against its SHA-256 digest before generating the views in memory. This repository contains no rendered cuts for these entries. Source conditions and citations still apply. Files may be unavailable when the original service changes or is unreachable.

点击后浏览器才向对应图源发出请求，核对 SHA-256 后在内存中生成切面。仓库不收录这些条目的预览图。请遵守图源的使用条件并引用原始工作。图源更新或不可达时，在线预览可能暂时无法使用。

- **034–050** · [Oxford FSL terms](https://fsl.fmrib.ox.ac.uk/fsl/docs/license.html) · [FSL data](https://git.fmrib.ox.ac.uk/fsl/data_atlases) · [XTRACT](https://git.fmrib.ox.ac.uk/fsl/data_atlases_xtract). For permitted noncommercial research. Check the individual atlas terms. 047 and 050 use published 75% summary maps. 048 and 049 use 50%.  
  仅用于符合 FSL 及各图源要求的非商业研究。047、050 使用官方 75% 汇总图，048、049 使用 50% 汇总图。与本机版所用的多通道文件不同。
- **017** · [CANlab thalamic reconstruction](https://github.com/canlab/Neuroimaging_Pattern_Masks/tree/961d0033f7074ef8d6c25c6ac318d016a92bba12/Atlases_and_parcellations/2018_Iglesias_thalamic_reconstruction). The published region list defines 46 nonoverlapping nuclei from 618 participants. Its asymmetric MNI2009c coordinates differ from the symmetric FreeSurfer reference below.  
  采用 618 人的 CANlab 重建版，46 个丘脑核团互不重叠。它使用非对称 MNI2009c 网格，与下方 FreeSurfer 对称参考版有别。
- **027** · [openCANLab2024](https://github.com/canlab/Neuroimaging_Pattern_Masks/tree/961d0033f7074ef8d6c25c6ac318d016a92bba12/Atlases_and_parcellations/2024_CANLab_atlas) coarse 2 mm. The browser reads the 496 published labels and in-mask voxel indices directly from the verified MAT workspace. No MATLAB code runs.  
  采用开放替代版粗分区。浏览器直接读取已核对的 MAT 文件中的 496 个标签及掩膜内索引，不执行 MATLAB 代码。
- **019, 111, 120, 129** · [CANlab builds](https://github.com/canlab/Neuroimaging_Pattern_Masks/tree/961d0033f7074ef8d6c25c6ac318d016a92bba12/Atlases_and_parcellations). Use the linked build notes and original references. 019, 120 and 129 show the highest channel with a minimum of 0.10. 111 is a combined coverage mask, with no per-nucleus separation.  
  019、120、129 取各体素最大概率通道，低于 10% 留空。111 只显示合并掩膜，不区分核团。
- **077** · [Mindboggle joint fusion](https://doi.org/10.5281/zenodo.22070005) in MNI152, loaded from the project. The restrictions on [manual labels](https://doi.org/10.5281/zenodo.22071825) are separate.  
  从 Mindboggle 项目读取 MNI152 联合融合图。手工标注有独立条款。
- **089** · [SPM tissue priors](https://github.com/spm/spm/blob/main/spm_templates.md) from IXI. 51 MB. Only the first three channels are compared at a 0.10 minimum.  
  从 SPM12 项目读取约 51 MB，比较灰质、白质、脑脊液前三个通道，低于 10% 留空。
- **115** · [HybraPD](https://github.com/SMILE-Lab-ShanghaiTech/HybraPD). Research use only. 仅限科研。

### Online 017

[ThalamicNuclei · FreeSurfer](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=en#atlas-017) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=zh#atlas-017) · [Project / 项目](https://surfer.nmr.mgh.harvard.edu/fswiki/SubfieldAtlasesICBMspace)

- [iglesias_HCP278_ST76_PG264_MNI152NLin2009cAsym_atlas_regions.mat](https://raw.githubusercontent.com/canlab/Neuroimaging_Pattern_Masks/961d0033f7074ef8d6c25c6ac318d016a92bba12/Atlases_and_parcellations/2018_Iglesias_thalamic_reconstruction/iglesias_HCP278_ST76_PG264_MNI152NLin2009cAsym_atlas_regions.mat)

### Online 019

[HypothalamicSubunits · Billot](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=en#atlas-019) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=zh#atlas-019) · [Project / 项目](https://github.com/canlab/Neuroimaging_Pattern_Masks/tree/master/Atlases_and_parcellations/2020_iglesias_hypothalamus)

- [iglesias_hypothal_hcp278_MNI152NLin2009cAsym_probability_maps.nii.gz](https://raw.githubusercontent.com/canlab/Neuroimaging_Pattern_Masks/961d0033f7074ef8d6c25c6ac318d016a92bba12/Atlases_and_parcellations/2020_iglesias_hypothalamus/iglesias_hypothal_hcp278_MNI152NLin2009cAsym_probability_maps.nii.gz)

### Online 024

[Brainnetome · BNA246](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-024) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-024) · [Project / 项目](https://atlas.brainnetome.org/download.html)

- [bnatlas.nii.gz](https://raw.githubusercontent.com/brainnetome/bnatlasviewer/222a037a2295421156b50f4ec269ecdab59ebef0/content/bnatlas.nii.gz)

### Online 026

[Julich-Brain · 3.0.3 / 3.1](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-026) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-026) · [Project / 项目](https://github.com/canlab/Neuroimaging_Pattern_Masks/tree/master/Atlases_and_parcellations/2020_JulichBrain_v3.0.3)

- [julichbrain3.nii.gz](https://raw.githubusercontent.com/ChristianGaser/cat12/6b71e09b92cb29cb58e40af65299ef00716bf279/templates_MNI152NLin2009cAsym/julichbrain3.nii.gz)

### Online 027

[CANLab2024](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-027) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-027) · [Project / 项目](https://github.com/canlab/Neuroimaging_Pattern_Masks/tree/master/Atlases_and_parcellations/2024_CANLab_atlas)

- [openCANLab2024_MNI152NLin2009cAsym_coarse_2mm.mat](https://raw.githubusercontent.com/canlab/Neuroimaging_Pattern_Masks/961d0033f7074ef8d6c25c6ac318d016a92bba12/Atlases_and_parcellations/2024_CANLab_atlas/src/openCANLab2024_MNI152NLin2009cAsym_coarse_2mm.mat)

### Online 028

[Neuroparc · 1 mm volumes](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-028) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-028) · [Project / 项目](https://github.com/neurodata/neuroparc/tree/master/atlases/label/Human)

- [Desikan_space-MNI152NLin6_res-1x1x1.nii.gz](https://raw.githubusercontent.com/neurodata/neuroparc/5a5e7469671e65cb58087c47b69d0edb71dc2966/atlases/label/Human/Desikan_space-MNI152NLin6_res-1x1x1.nii.gz)

### Online 034

[JHU ICBM-DTI-81 White-Matter Labels](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-034) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-034) · [Project / 项目](https://fsl.fmrib.ox.ac.uk/fsl/docs/install/index.html)

- [JHU-ICBM-labels-1mm.nii.gz](https://git.fmrib.ox.ac.uk/api/v4/projects/813/repository/files/JHU%2FJHU-ICBM-labels-1mm.nii.gz/raw?ref=b3ad6133f723052d8295c48c68bbc8ab05961874&lfs=true)

### Online 035

[JHU White-Matter Tractography Atlas](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-035) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-035) · [Project / 项目](https://fsl.fmrib.ox.ac.uk/fsl/docs/install/index.html)

- [JHU-ICBM-tracts-maxprob-thr25-1mm.nii.gz](https://git.fmrib.ox.ac.uk/api/v4/projects/813/repository/files/JHU%2FJHU-ICBM-tracts-maxprob-thr25-1mm.nii.gz/raw?ref=b3ad6133f723052d8295c48c68bbc8ab05961874&lfs=true)

### Online 036

[Juelich Histological Atlas](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-036) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-036) · [Project / 项目](https://fsl.fmrib.ox.ac.uk/fsl/docs/install/index.html)

- [Juelich-maxprob-thr25-1mm.nii.gz](https://git.fmrib.ox.ac.uk/api/v4/projects/813/repository/files/Juelich%2FJuelich-maxprob-thr25-1mm.nii.gz/raw?ref=b3ad6133f723052d8295c48c68bbc8ab05961874&lfs=true)

### Online 037

[MNI Structural Atlas](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-037) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-037) · [Project / 项目](https://fsl.fmrib.ox.ac.uk/fsl/docs/install/index.html)

- [MNI-maxprob-thr25-1mm.nii.gz](https://git.fmrib.ox.ac.uk/api/v4/projects/813/repository/files/MNI%2FMNI-maxprob-thr25-1mm.nii.gz/raw?ref=b3ad6133f723052d8295c48c68bbc8ab05961874&lfs=true)

### Online 038

[Human Sensorimotor Tracts Labels](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-038) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-038) · [Project / 项目](https://fsl.fmrib.ox.ac.uk/fsl/docs/install/index.html)

- [SMATT-labels-1mm.nii.gz](https://git.fmrib.ox.ac.uk/api/v4/projects/813/repository/files/SMATT%2FSMATT-labels-1mm.nii.gz/raw?ref=b3ad6133f723052d8295c48c68bbc8ab05961874&lfs=true)

### Online 039

[Subthalamic Nucleus Atlas](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-039) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-039) · [Project / 项目](https://fsl.fmrib.ox.ac.uk/fsl/docs/install/index.html)

- [STN-maxprob-thr0-0.5mm.nii.gz](https://git.fmrib.ox.ac.uk/api/v4/projects/813/repository/files/STN%2FSTN-maxprob-thr0-0.5mm.nii.gz/raw?ref=b3ad6133f723052d8295c48c68bbc8ab05961874&lfs=true)

### Online 040

[Oxford-Imanova Striatal Structural Atlas](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-040) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-040) · [Project / 项目](https://fsl.fmrib.ox.ac.uk/fsl/docs/install/index.html)

- [striatum-structural-1mm.nii.gz](https://git.fmrib.ox.ac.uk/api/v4/projects/813/repository/files/Striatum%2Fstriatum-structural-1mm.nii.gz/raw?ref=b3ad6133f723052d8295c48c68bbc8ab05961874&lfs=true)

### Online 041

[Oxford-Imanova Striatal Connectivity Atlas 3 sub-regions](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-041) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-041) · [Project / 项目](https://fsl.fmrib.ox.ac.uk/fsl/docs/install/index.html)

- [striatum-con-label-thr25-3sub-1mm.nii.gz](https://git.fmrib.ox.ac.uk/api/v4/projects/813/repository/files/Striatum%2Fstriatum-con-label-thr25-3sub-1mm.nii.gz/raw?ref=b3ad6133f723052d8295c48c68bbc8ab05961874&lfs=true)

### Online 042

[Oxford-Imanova Striatal Connectivity Atlas 7 sub-regions](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-042) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-042) · [Project / 项目](https://fsl.fmrib.ox.ac.uk/fsl/docs/install/index.html)

- [striatum-con-label-thr25-7sub-1mm.nii.gz](https://git.fmrib.ox.ac.uk/api/v4/projects/813/repository/files/Striatum%2Fstriatum-con-label-thr25-7sub-1mm.nii.gz/raw?ref=b3ad6133f723052d8295c48c68bbc8ab05961874&lfs=true)

### Online 043

[Talairach Daemon Labels](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-043) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-043) · [Project / 项目](https://fsl.fmrib.ox.ac.uk/fsl/docs/install/index.html)

- [Talairach-labels-1mm.nii.gz](https://git.fmrib.ox.ac.uk/api/v4/projects/813/repository/files/Talairach%2FTalairach-labels-1mm.nii.gz/raw?ref=b3ad6133f723052d8295c48c68bbc8ab05961874&lfs=true)

### Online 044

[Oxford Thalamic Connectivity Probability Atlas](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-044) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-044) · [Project / 项目](https://fsl.fmrib.ox.ac.uk/fsl/docs/install/index.html)

- [Thalamus-maxprob-thr25-1mm.nii.gz](https://git.fmrib.ox.ac.uk/api/v4/projects/813/repository/files/Thalamus%2FThalamus-maxprob-thr25-1mm.nii.gz/raw?ref=b3ad6133f723052d8295c48c68bbc8ab05961874&lfs=true)

### Online 045

[XTRACT HCP Probabilistic Tract Atlases](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-045) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-045) · [Project / 项目](https://fsl.fmrib.ox.ac.uk/fsl/docs/install/index.html)

- [xtract-tract-atlases-maxprob5-1mm.nii.gz](https://git.fmrib.ox.ac.uk/api/v4/projects/1004/repository/files/XTRACT%2Fxtract-tract-atlases-maxprob5-1mm.nii.gz/raw?ref=8755cb3200be3eae1e412209bc55b4b68cb3c0cb&lfs=true)

### Online 046

[XTRACT Neonate Probabilistic Tract Atlases](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-046) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-046) · [Project / 项目](https://fsl.fmrib.ox.ac.uk/fsl/docs/install/index.html)

- [xtract-neo-tract-atlases-maxprob5-p8mm.nii.gz](https://git.fmrib.ox.ac.uk/api/v4/projects/1004/repository/files/XTRACT%2Fxtract-neo-tract-atlases-maxprob5-p8mm.nii.gz/raw?ref=8755cb3200be3eae1e412209bc55b4b68cb3c0cb&lfs=true)

### Online 047

[Mars Parietal connectivity-based parcellation](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-047) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-047) · [Project / 项目](https://fsl.fmrib.ox.ac.uk/fsl/docs/install/index.html)

- [Parietal_thr75_summaryimage_1mm.nii.gz](https://git.fmrib.ox.ac.uk/api/v4/projects/813/repository/files/MarsParietalParcellation%2FParietal_thr75_summaryimage_1mm.nii.gz/raw?ref=b3ad6133f723052d8295c48c68bbc8ab05961874&lfs=true)

### Online 048

[Mars TPJ connectivity-based parcellation](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-048) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-048) · [Project / 项目](https://fsl.fmrib.ox.ac.uk/fsl/docs/install/index.html)

- [TPJ_thr50_summaryimage_1mm.nii.gz](https://git.fmrib.ox.ac.uk/api/v4/projects/813/repository/files/MarsTPJParcellation%2FTPJ_thr50_summaryimage_1mm.nii.gz/raw?ref=b3ad6133f723052d8295c48c68bbc8ab05961874&lfs=true)

### Online 049

[Sallet Dorsal Frontal connectivity-based parcellation](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-049) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-049) · [Project / 项目](https://fsl.fmrib.ox.ac.uk/fsl/docs/install/index.html)

- [DorsalFrontal_thr50_summaryimage_1mm.nii.gz](https://git.fmrib.ox.ac.uk/api/v4/projects/813/repository/files/SalletDorsalFrontalParcellation%2FDorsalFrontal_thr50_summaryimage_1mm.nii.gz/raw?ref=b3ad6133f723052d8295c48c68bbc8ab05961874&lfs=true)

### Online 050

[Neubert Ventral Frontal connectivity-based parcellation](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-050) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-050) · [Project / 项目](https://fsl.fmrib.ox.ac.uk/fsl/docs/install/index.html)

- [VentralFrontal_thr75_summaryimage_1mm.nii.gz](https://git.fmrib.ox.ac.uk/api/v4/projects/813/repository/files/NeubertVentralFrontalParcellation%2FVentralFrontal_thr75_summaryimage_1mm.nii.gz/raw?ref=b3ad6133f723052d8295c48c68bbc8ab05961874&lfs=true)

### Online 058

[NatBrainLab · Catani / Thiebaut de Schotten](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-058) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-058) · [Project / 项目](https://github.com/rordenlab/MRIcroGL/tree/master/Resources/atlas)

- [natbrainlab.nii.gz](https://raw.githubusercontent.com/rordenlab/MRIcroGL/d853f053d83aa8098caeddc001d276c3c5ecf8f4/Resources/atlas/natbrainlab.nii.gz)

### Online 067

[Thalamic nuclei · Lausanne / MIAL](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-067) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-067) · [Project / 项目](https://zenodo.org/records/1405484)

- [thalamus.nii.gz](https://raw.githubusercontent.com/ChristianGaser/cat12/6b71e09b92cb29cb58e40af65299ef00716bf279/templates_MNI152NLin2009cAsym/thalamus.nii.gz)

### Online 070

[Neuromorphometrics · SPM](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-070) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-070) · [Project / 项目](https://github.com/spm/spm12/tree/main/tpm)

- [labels_Neuromorphometrics.nii](https://raw.githubusercontent.com/spm/spm12/03ac9473cad402407b6472228377c0167fdc54b8/tpm/labels_Neuromorphometrics.nii)

### Online 075

[IBSR v2.0](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-075) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-075) · [Project / 项目](https://www.nitrc.org/frs/?group_id=48&release_id=3124)

- [ibsr.nii.gz](https://raw.githubusercontent.com/ChristianGaser/cat12/6b71e09b92cb29cb58e40af65299ef00716bf279/templates_MNI152NLin2009cAsym/ibsr.nii.gz)

### Online 077

[OASIS-TRT-20 · Mindboggle](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-077) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-077) · [Project / 项目](https://osf.io/kgdey/)

- [OASIS-TRT-20_jointfusion_DKT31_CMA_labels_in_MNI152_v2.nii.gz](https://raw.githubusercontent.com/nipy/mindboggle/bc10812979d42e94b8a01ad8f98b4ceae33169e5/mindboggle/data/OASIS-TRT-20_jointfusion_DKT31_CMA_labels_in_MNI152_v2.nii.gz)

### Online 082

[NextBrain · MNI152 1 mm derivative](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-082) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-082) · [Project / 项目](https://github.com/compneurobilbao/nextbrain-mni-atlas)

- [nextbrain_wholebrain_MNI152_1mm.nii.gz](https://raw.githubusercontent.com/compneurobilbao/nextbrain-mni-atlas/27826640aa5d1644e135d8be99ae25194352428c/nextbrain_wholebrain_MNI152_1mm.nii.gz)

### Online 083

[JHU-MNI-SS Type II · Mori](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-083) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-083) · [Project / 项目](https://github.com/ChristianGaser/cat12/tree/main/templates_MNI152NLin2009cAsym)

- [mori.nii.gz](https://raw.githubusercontent.com/ChristianGaser/cat12/6b71e09b92cb29cb58e40af65299ef00716bf279/templates_MNI152NLin2009cAsym/mori.nii.gz)

### Online 085

[CAT12 · Cobra](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-085) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-085) · [Project / 项目](https://github.com/ChristianGaser/cat12/tree/main/templates_MNI152NLin2009cAsym)

- [cobra.nii.gz](https://raw.githubusercontent.com/ChristianGaser/cat12/6b71e09b92cb29cb58e40af65299ef00716bf279/templates_MNI152NLin2009cAsym/cobra.nii.gz)

### Online 086

[CAT12 · volumetric atlases](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-086) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-086) · [Project / 项目](https://github.com/ChristianGaser/cat12/tree/main/templates_MNI152NLin2009cAsym)

- [neuromorphometrics.nii.gz](https://raw.githubusercontent.com/ChristianGaser/cat12/6b71e09b92cb29cb58e40af65299ef00716bf279/templates_MNI152NLin2009cAsym/neuromorphometrics.nii.gz)

### Online 087

[CAT12 · Anatomy 3](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-087) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-087) · [Project / 项目](https://github.com/ChristianGaser/cat12/tree/main/templates_MNI152NLin2009cAsym)

- [anatomy3.nii.gz](https://raw.githubusercontent.com/ChristianGaser/cat12/6b71e09b92cb29cb58e40af65299ef00716bf279/templates_MNI152NLin2009cAsym/anatomy3.nii.gz)

### Online 089

[SPM TPM · IXI](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-089) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-089) · [Project / 项目](https://github.com/spm/spm12/tree/main/tpm)

- [TPM.nii](https://raw.githubusercontent.com/spm/spm12/03ac9473cad402407b6472228377c0167fdc54b8/tpm/TPM.nii)

### Online 111

[ATAG (Keuken)](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-111) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-111) · [Project / 项目](https://www.nitrc.org/projects/atag/)

- [Nonlinear_combined_masks_threshold033.nii.gz](https://raw.githubusercontent.com/canlab/Neuroimaging_Pattern_Masks/961d0033f7074ef8d6c25c6ac318d016a92bba12/Atlases_and_parcellations/2014_Keuken_7T_subcortex/Nonlinear_combined_masks_threshold033.nii.gz)

### Online 114

[MuSus-100](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-114) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-114) · [Project / 项目](https://github.com/SMILE-Lab-ShanghaiTech/MuSus-100_Atlas)

- [mixed.nii.gz](https://raw.githubusercontent.com/SMILE-Lab-ShanghaiTech/MuSus-100_Atlas/e564cdb9a61df41ee08086d77c1049588eaa8b6d/label/mixed.nii.gz)

### Online 115

[HybraPD](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-115) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-115) · [Project / 项目](https://github.com/SMILE-Lab-ShanghaiTech/HybraPD)

- [PD_template_label_08.nii.gz](https://raw.githubusercontent.com/SMILE-Lab-ShanghaiTech/HybraPD/14298f1cf8d29228238ca181060d1f40a0fa915f/PD_template_label_08.nii.gz)

### Online 118

[NMS-SNc](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-118) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-118) · [Project / 项目](https://github.com/apoorvasafai/NMS-SNc-atlas)

- [SN_L_probatlas27_50.nii.gz](https://raw.githubusercontent.com/apoorvasafai/NMS-SNc-atlas/17119e158ef449f8bcddd7a988336061deb21425/SN_L_probatlas27_50.nii.gz)

### Online 120

[Nucleus accumbens (Cartmell)](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-120) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-120) · [Project / 项目](https://www.lead-dbs.org/release/download.php?id=data_pcloud)

- [lh-presumed-core_MNI152NLin2009cAsym.nii.gz](https://raw.githubusercontent.com/canlab/Neuroimaging_Pattern_Masks/961d0033f7074ef8d6c25c6ac318d016a92bba12/Atlases_and_parcellations/2019_Cartmell_NAcCoreShell/src/lh-presumed-core_MNI152NLin2009cAsym.nii.gz)
- [lh-presumed-shell_MNI152NLin2009cAsym.nii.gz](https://raw.githubusercontent.com/canlab/Neuroimaging_Pattern_Masks/961d0033f7074ef8d6c25c6ac318d016a92bba12/Atlases_and_parcellations/2019_Cartmell_NAcCoreShell/src/lh-presumed-shell_MNI152NLin2009cAsym.nii.gz)
- [rh-presumed-core_MNI152NLin2009cAsym.nii.gz](https://raw.githubusercontent.com/canlab/Neuroimaging_Pattern_Masks/961d0033f7074ef8d6c25c6ac318d016a92bba12/Atlases_and_parcellations/2019_Cartmell_NAcCoreShell/src/rh-presumed-core_MNI152NLin2009cAsym.nii.gz)
- [rh-presumed-shell_MNI152NLin2009cAsym.nii.gz](https://raw.githubusercontent.com/canlab/Neuroimaging_Pattern_Masks/961d0033f7074ef8d6c25c6ac318d016a92bba12/Atlases_and_parcellations/2019_Cartmell_NAcCoreShell/src/rh-presumed-shell_MNI152NLin2009cAsym.nii.gz)

### Online 129

[Levinson–Bari Limbic Brainstem Atlas](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-129) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-129) · [Project / 项目](https://www.uclahealth.org/departments/neurosurgery/research/research-grant-funding/surgical-neuromodulation-and-brain-mapping-lab/research-areas)

- [01_LC_ATLAS_2022a.nii.gz](https://raw.githubusercontent.com/canlab/Neuroimaging_Pattern_Masks/961d0033f7074ef8d6c25c6ac318d016a92bba12/Atlases_and_parcellations/2023_levinson_bari_limbic_brainstem_atlas/src/01_LC_ATLAS_2022a.nii.gz)
- [02_NTS_ATLAS_2022a.nii.gz](https://raw.githubusercontent.com/canlab/Neuroimaging_Pattern_Masks/961d0033f7074ef8d6c25c6ac318d016a92bba12/Atlases_and_parcellations/2023_levinson_bari_limbic_brainstem_atlas/src/02_NTS_ATLAS_2022a.nii.gz)
- [03_VTA_ATLAS_2022a.nii.gz](https://raw.githubusercontent.com/canlab/Neuroimaging_Pattern_Masks/961d0033f7074ef8d6c25c6ac318d016a92bba12/Atlases_and_parcellations/2023_levinson_bari_limbic_brainstem_atlas/src/03_VTA_ATLAS_2022a.nii.gz)
- [04_PAG_ATLAS_2022a.nii.gz](https://raw.githubusercontent.com/canlab/Neuroimaging_Pattern_Masks/961d0033f7074ef8d6c25c6ac318d016a92bba12/Atlases_and_parcellations/2023_levinson_bari_limbic_brainstem_atlas/src/04_PAG_ATLAS_2022a.nii.gz)
- [05_DRN_ATLAS_2022ai.nii.gz](https://raw.githubusercontent.com/canlab/Neuroimaging_Pattern_Masks/961d0033f7074ef8d6c25c6ac318d016a92bba12/Atlases_and_parcellations/2023_levinson_bari_limbic_brainstem_atlas/src/05_DRN_ATLAS_2022ai.nii.gz)

### Online 144

[SUIT / Diedrichsen Anatom](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-144) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-144) · [Project / 项目](https://github.com/DiedrichsenLab/cerebellar_atlases)

- [atl-Anatom_space-SUIT_dseg.nii](https://raw.githubusercontent.com/DiedrichsenLab/cerebellar_atlases/6857dfa732de6dd60c94da2f84d0b15ccf316618/Diedrichsen_2009/atl-Anatom_space-SUIT_dseg.nii)

### Online 152

[CHN fetal brain atlas](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-152) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-152) · [Project / 项目](https://github.com/Thea-Eddie-Amy/CHN-fetal-brain-atlas)

- [Atlas_30w_labels.nii.gz](https://raw.githubusercontent.com/Thea-Eddie-Amy/CHN-fetal-brain-atlas/6c5d0e34a84dd17addccc18f4533b7bceca6b44d/Atlas_30w_labels.nii.gz)

### Online 154

[Ganglionic Eminence fetal atlas](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-154) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-154) · [Project / 项目](https://github.com/tommaso-ciceri/MRI-based-spatio-temporal-atlas-of-ganglionic-eminence)

- [tissue-t30.00_dhcp.nii.gz](https://raw.githubusercontent.com/tommaso-ciceri/MRI-based-spatio-temporal-atlas-of-ganglionic-eminence/f6c04efcf56d75b06ae89c049f342373a9fba25a/parcellations/tissues_21/tissue-t30.00_dhcp.nii.gz)

### Online 184

[THOMAS · CAT12 conversion](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-184) · [中文](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-184) · [Project / 项目](https://github.com/ChristianGaser/cat12/tree/main/templates_MNI152NLin2009cAsym)

- [thalamic_nuclei.nii.gz](https://raw.githubusercontent.com/ChristianGaser/cat12/6b71e09b92cb29cb58e40af65299ef00716bf279/templates_MNI152NLin2009cAsym/thalamic_nuclei.nii.gz)

## Local only

本机补充图谱及 017 的原版

Choose **Connect local previews** and select your existing local edition HTML on each page. Seven new local entries and the original 017 preview are accepted after digest verification. The page does not execute scripts in that file, upload its contents, or store them after the tab closes. You can also open a single authorized NIfTI file within a record. The original files and the local edition are not distributed here.

分别在两页选择“连接本机预览”并选取已有的扩展版 HTML。页面只接受通过校验的以下 7 项补充预览及 017 的原版本机预览，不执行文件中的脚本，不上传或持久保存文件内容。也可以在条目内打开获准使用的单个 NIfTI 文件。仓库不提供这些图谱文件及本机扩展版。

[016 HippoSF · FreeSurfer](https://surfer.nmr.mgh.harvard.edu/fswiki/SubfieldAtlasesICBMspace) · [017 ThalamicNuclei · FreeSurfer](https://surfer.nmr.mgh.harvard.edu/fswiki/SubfieldAtlasesICBMspace) · [018 BrainstemSS · FreeSurfer](https://surfer.nmr.mgh.harvard.edu/fswiki/SubfieldAtlasesICBMspace)

017 also offers the CANlab reconstruction online. The FreeSurfer ICBM maps have no confirmed independent redistribution grant here. Extract the original .nii.gz and select one side for the hippocampus. The most likely channel wins, with channel 0 hidden.

017 也可在线查看 CANlab 重建版。FreeSurfer ICBM 概率图的独立再发布权限尚未确认。解压后选择原版 .nii.gz，海马图谱一次打开一侧。取最大概率通道，通道 0 作为背景。

[071 LONI LPBA40](https://resource.loni.usc.edu/resources/atlases-downloads/) · [074 Hammers n30r95](https://brain-development.org/brain-atlases/adult-brain-atlases/)

Obtain LPBA40 or Hammers through the provider and follow the applicable agreement.

LPBA40、Hammers 需遵守原项目的申请与使用协议。

[080 BCI-DNI · BrainSuite](https://forums.brainsuite.org/download/)

The local USCLobes example is a coarse test release. The full BCI-DNI atlas requires separate access.

本机 USCLobes 粗分版限测试用途，完整 BCI-DNI 需另行获取。

[108 DISTAL](https://www.lead-dbs.org/release/download.php?id=data_pcloud)

The scope of permission for the separately downloaded DISTAL template bundle needs confirmation.

DISTAL 独立模板包的授权范围仍待确认。

[131 VTA 7T (Trutti)](https://osf.io/9pzj3/)

The OSF maps have no confirmed separate redistribution grant here. Choose a single original hemisphere probability file to see coverage at 10% or more.

未确认 OSF 数据的独立再发布授权。选择单侧原版概率图，显示概率至少 10% 的区域。
