[![Brain Atlas Index · Human brain atlases and segmentation tools](assets/atlas.svg)](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en)

**English**　·　[简体中文](README.zh-CN.md)　　|　　**[Atlases and templates ↗](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en)**　·　**[Segmentation tools ↗](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=en)**

# Human brain atlases and segmentation tools

Find an atlas that matches your study population and image space, locate the files, and identify the work to cite. The index covers anatomical and functional parcellations, registration templates, manually labeled datasets and tools for individual scans.

**185 resources** · **228 unique references** · Catalog snapshot of 28 December 2026

| Search page | Coverage | Public previews |
| --- | --- | ---: |
| [Atlases and templates · 152 entries](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en) | Anatomical and functional parcellations, registration templates and manually labeled datasets | 98 |
| [Segmentation tools · 33 entries](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=en) | Software, models, pipelines and online services for individual scans | 7 |

## Follow links between atlases and tools

Choose **With related tools** on the atlas page to find 40 linked entries. Expand [DKT #008](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-008) and select [FastSurfer #100](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=en#atlas-100) under **Related segmentation tools** for the output file name, method and references. Follow DKT under **Related atlases and templates** to return.

The pages share **61 two-way relationships**. Each entry keeps its ID and appears once, under its primary use. Links describe the role of each resource, including outputs, atlas libraries, labeling protocols and research datasets. A shared data source or an anatomical comparison does not establish compatibility. Check the input format, space and label definitions separately.

## Preview an atlas

Try [AAL3](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-001), [FreeSurfer aseg](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=en#atlas-005), [Schaefer 2018](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-064) or [the neonatal dHCP atlas](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-161). Select **Preview** to see axial, coronal and sagittal sections. Adjust each slider independently, select a region for its ID and available name, or choose **Enlarge**. Colors distinguish regions within that example.

The two pages offer **105 public examples** in total. Select **With previews** to filter the current page. These cover 95 of the 102 entries in the earlier local edition and ten additional entries.

- **61 built-in examples** work offline, including [Mindboggle-101](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-076), [MASSP](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=en#atlas-113) and [UNC Infant](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-168). Captions distinguish regional labels, probabilities, coverage masks and counts.
- **44 online examples** load from the source project on request. The browser checks the files and renders the views locally. Try [JHU](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-034), [XTRACT](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-045) or the [nucleus accumbens](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-120). Check the source conditions before use.
- **Seven further previews are local only.** If you already have a compatible local edition, choose **Connect local previews** and select `atlas-index-local.html` on each page for 112 examples in total. Reconnect after switching pages. [Thalamus](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=en#atlas-017) switches from the online CANlab reconstruction to the local FreeSurfer reference. Choose **Disconnect** to remove the local previews. No file contents are uploaded.
- **Open local labels** accepts axis-aligned 3D NIfTI-1 nonnegative integer labels up to 128 MiB uncompressed and 32 million voxels. [Hippocampus and amygdala](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=en#atlas-016), [thalamus](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=en#atlas-017), [brainstem](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=en#atlas-018) and [VTA](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-131) also accept specific probability files listed in the viewer.

These are selected cuts for visual comparison. Use the original release for measurements. See [preview sources and methods](PREVIEWS.md) and [third-party notices](NOTICES.txt).

## Start with a research question

| Research question | Start here | What to check |
| --- | --- | --- |
| How do I build a functional connectivity matrix? | [AAL3](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-001) · [Schaefer](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-064) · [Yeo](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-065) | Do you need anatomical regions or functional networks? Do time series columns follow the label key? |
| How do I measure volume or thickness from T1 MRI? | [FreeSurfer aseg](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=en#atlas-005) · [DK](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-006) · [FastSurfer](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=en#atlas-100) | Is a labeled volume sufficient, or does the measure require reconstructed surfaces? |
| Which hippocampal subfields can I measure? | [HippoSF](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=en#atlas-016) · [ASHS-PMC](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-138) · [HippUnfold](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-142) | Check the required sequences, subfield boundaries and whether outputs use voxels or surfaces. |
| How do I summarize white matter FA or MD? | [JHU labels](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-034) · [JHU tract probabilities](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-035) · [TractSeg](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=en#atlas-063) | Choose between discrete labels, population probability weights and subject-specific tract masks. |
| Which reference should I register to? | [FSL MNI152](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-051) · [Asymmetric ICBM 2009c](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-185) | Check the full space name, symmetry, voxel size and affine matrix. |
| Which template fits a developmental cohort? | [CRL fetal](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-150) · [dHCP neonatal](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-161) · [UNC infant](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-168) | Match age at scan to the template’s definition of gestational, postmenstrual or postnatal age. |

## Search, compare and share

1. **Combine terms.** Try `hippocampal volume`, `FreeSurfer 海马` or `AAL3v1_1mm`. Spaces require all terms to match. Search by author, DOI, PMID or entry ID. Entering `#005` on the atlas page gives you a link to the tool.
2. **Narrow the results.** Select “Regional anatomy”, search for `thalamus` and filter by access type. Switching languages preserves the query, filters and expanded entries.
3. **Select a resource name.** “How to access” points to files or an application route. “Common method” describes one analysis and the checks it calls for. “References and scope” explains why each source is listed.
4. **Save a reference or link.** Copy one citation or all citations for an entry. “Copy link” gives you a public URL with the current language and entry ID, such as [FreeSurfer #005](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=en#atlas-005).

**Offline use** · Save the raw [index.html](./index.html) and [tools.html](./tools.html) files in the same folder. Keep both file names. Open either page in a browser to search, switch languages, follow links between entries and view built-in examples. Online examples and external links require a connection.

## Two practical questions about versions and outputs

### Why does the AAL3v2 package contain AAL3v1 files?

The [GIN user guide, pp. 1–2](https://gin.cnrs.fr/wp-content/uploads/AAL3_UserGuide_April2024.pdf) explains that AAL3v2 updated the package terms while retaining the AAL3v1 atlas. Use `AAL3v1_1mm.nii.gz` for 1 mm or `AAL3v1.nii.gz` for 2 mm. Match the label table and preserve gaps in the IDs. For the [CAT12 conversion](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-004), also record the target space and file name.

### Where does FreeSurfer store the labels and measurements?

In a subject’s `recon-all` directory, `mri/aseg.mgz` contains voxel labels. Overlay it on the T1 image in Freeview to inspect boundaries. The file `stats/aseg.stats` contains measurements including regional volumes. Use `asegstats2table` to gather these across participants. See the [output file guide](https://surfer.nmr.mgh.harvard.edu/fswiki/ReconAllOutputFiles) and [command documentation](https://surfer.nmr.mgh.harvard.edu/fswiki/asegstats2table).

## Report and cite your analysis

Record the atlas and software versions, file names, label key, reference space, transform direction, interpolation, regional summaries and quality checks. For probability maps, specify the threshold or weighting rule.

- **Cite the release you used.** [Rolls et al. (2020)](https://doi.org/10.1016/j.neuroimage.2019.116189) describes AAL3. Credit any subsequent conversion separately. The [2021](https://doi.org/10.5281/zenodo.4919132) and [2026](https://doi.org/10.5281/zenodo.20341016) releases of [MultiConn](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-059) share a title but have distinct DOIs.
- **Interpret the counts.** Versions and spaces may have separate entries. The 185 entries link to references 276 times. Deduplication by DOI yields 204 papers, 2 preprints and 22 dataset records from Europe PMC, Crossref, DataCite and G-Node. Some references describe an upstream method or an evaluation. Check the original before citing it.

## Scope and corrections

The repository provides metadata, source links and selected color previews. Atlas files, label tables, model weights and participant data stay with their providers. Check the terms of each release. The order of entries does not rank performance.

Access to the complete resources remains unconfirmed for [GIF](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=en#atlas-095), [DeepNAT](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=en#atlas-102), the [PSP subcortical atlas](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-117), [JHU-neonate-SS](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-166) and [Chinese2020](https://anniepan-pumc.github.io/brain-atlas-index/?lang=en#atlas-178). To suggest an update, open a [GitHub issue](https://github.com/anniepan-pumc/brain-atlas-index/issues) in English or Chinese with the entry ID, correction and a source link. Keep personal information, participant images and credentials private.
