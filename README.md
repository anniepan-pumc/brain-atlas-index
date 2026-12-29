# 人脑分割图谱与工具索引

**[打开在线检索页](https://anniepan-pumc.github.io/brain-atlas-index/)** · [AAL3 图谱](https://anniepan-pumc.github.io/brain-atlas-index/#atlas-001) · [FreeSurfer 个体分割](https://anniepan-pumc.github.io/brain-atlas-index/#atlas-005) · [反馈问题](https://github.com/anniepan-pumc/brain-atlas-index/issues)

本索引供神经影像研究者查找人脑图谱、配准模板和个体分割工具。你可以从研究任务出发，比较不同资源的适用人群、影像空间和分区方式，再查阅获取步骤与原始文献。

截至 2026 年 12 月 28 日，索引收录 **10 类、185 项资源**，关联 **228 条引用记录**。同一图谱的不同版本、空间或衍生形式可能分别列项。仓库仅提供检索页和说明文档，不包含图谱文件、标签表、模型权重或受试者数据。

## 按研究任务查找资源

| 研究任务 | 可从这些条目开始 | 使用前先核对 |
| --- | --- | --- |
| 从功能磁共振影像提取脑区时间序列 | [AAL3](https://anniepan-pumc.github.io/brain-atlas-index/#atlas-001) · [Schaefer 2018](https://anniepan-pumc.github.io/brain-atlas-index/#atlas-064) | 需要解剖分区还是功能分区，输出的时间序列与脑区标签如何对应 |
| 从个体 T1 加权影像测量脑结构 | [FreeSurfer aseg](https://anniepan-pumc.github.io/brain-atlas-index/#atlas-005) · [Desikan–Killiany](https://anniepan-pumc.github.io/brain-atlas-index/#atlas-006) | 目标是皮层下结构体积、皮层厚度还是表面积 |
| 分析海马亚区 | [HippoSF](https://anniepan-pumc.github.io/brain-atlas-index/#atlas-016) · [ASHS-PMC](https://anniepan-pumc.github.io/brain-atlas-index/#atlas-138) · [HippUnfold](https://anniepan-pumc.github.io/brain-atlas-index/#atlas-142) | 扫描序列与分辨率是否符合要求，各协议如何划分海马亚区 |
| 统计白质微结构指标 | [JHU 白质标签](https://anniepan-pumc.github.io/brain-atlas-index/#atlas-034) · [JHU 纤维束概率图](https://anniepan-pumc.github.io/brain-atlas-index/#atlas-035) | 按离散标签分区统计，还是按纤维束概率加权 |
| 选择标准空间配准参考 | [FSL MNI152 T1](https://anniepan-pumc.github.io/brain-atlas-index/#atlas-051) · [ICBM 152 2009c 非对称版](https://anniepan-pumc.github.io/brain-atlas-index/#atlas-185) | 模板的完整空间名称、对称性和体素大小是否与分区图一致 |
| 分析胎儿或婴幼儿脑发育 | [CRL 胎儿图谱](https://anniepan-pumc.github.io/brain-atlas-index/#atlas-150) · [dHCP 新生儿图谱](https://anniepan-pumc.github.io/brain-atlas-index/#atlas-161) · [UNC 婴幼儿图谱](https://anniepan-pumc.github.io/brain-atlas-index/#atlas-168) | 模板采用哪种年龄定义，是否覆盖受试者接受扫描时的年龄 |

## 检索与使用

1. **输入关键词**　可搜索脑区、图谱名、文件名、方法、作者、DOI 或 PMID。用空格组合条件，例如 `海马 体积`。输入 `#005` 可查找 FreeSurfer 的 `recon-all / aseg` 条目。
2. **筛选结果**　例如，选择“局部结构”并搜索 `丘脑`，再按获取方式缩小范围。点击“重置”可清除条件。
3. **点击资源名称**　“获取步骤”说明如何取得文件或软件。“常用方法”给出一种分析思路和检查要点，可尝试搜索 `NiftiLabelsMasker` 或 `标签融合`。“引用与适用范围”说明每条文献与该资源的关系。
4. **复制引文或分享条目**　点击“定位本项”后复制浏览器地址，即可分享该条目。可单独复制一条引文，也可用“复制本项引用”复制全部关联记录。

**离线使用**　打开仓库中的 [index.html](./index.html)，下载原始文件，再用浏览器打开。访问原始文献、项目页面或在线服务时需要联网。

## 两个容易混淆的例子

### 下载了 AAL3v2，为什么文件名是 AAL3v1？

[GIN 用户手册（第 1–2 页）](https://gin.cnrs.fr/wp-content/uploads/AAL3_UserGuide_April2024.pdf) 说明，2024 年发布的 AAL3v2 软件包更新了许可说明，图谱数据沿用 AAL3v1。1 mm 版本对应 `AAL3v1_1mm.nii.gz`，2 mm 版本对应 `AAL3v1.nii.gz`。做区域统计时，请配合同一版本的标签表使用。

使用 [CAT12 转换版](https://anniepan-pumc.github.io/brain-atlas-index/#atlas-004) 时，请记录转换后的参考空间和实际文件名。提取区域指标前，确认图谱与目标影像使用的网格一致。

### FreeSurfer 的分割图和体积表分别在哪里？

运行 `recon-all` 后，在受试者目录中打开 `mri/aseg.mgz`，将分割标签叠加在个体结构像上检查边界。需要汇总皮层下结构体积时，查看 `stats/aseg.stats`，或用 `asegstats2table` 合并多名受试者的结果。文件用途和命令选项可查阅 [FreeSurfer 输出说明](https://surfer.nmr.mgh.harvard.edu/fswiki/ReconAllOutputFiles)与[统计表工具文档](https://surfer.nmr.mgh.harvard.edu/fswiki/asegstats2table)。

## 在论文中记录与引用

为便于复现，建议在论文的方法部分交代三件事。

- **用了哪一版资源**　记录图谱和软件的全名、版本、实际文件名及对应标签表。
- **怎样对齐影像**　说明参考空间、体素大小或表面网格、配准方向和重采样方法。
- **怎样计算指标**　说明区域的选取规则、统计量和质量控制步骤。使用概率图时，报告阈值或加权规则。

优先引用实际使用的图谱、数据集和算法。使用衍生版时，区分原始分区与后续转换方法。例如，[Rolls 等（2020）](https://doi.org/10.1016/j.neuroimage.2019.116189)介绍了 AAL3 的分区定义，软件包和文件版本则应结合发布说明记录。

书目整理自 [Europe PMC](https://europepmc.org/)、[Crossref](https://search.crossref.org/)、[DataCite](https://commons.datacite.org/) 和 G-Node。185 项资源与书目之间共有 276 条关联。按 DOI 去重后，共有 204 条学术文献、2 条预印本和 22 条数据记录。

同名数据集可能有多个 DOI。例如，[MultiConn](https://anniepan-pumc.github.io/brain-atlas-index/#atlas-059) 的 [2021 年版](https://doi.org/10.5281/zenodo.4919132) 和 [2026 年版](https://doi.org/10.5281/zenodo.20341016) 标题相同，引用时应选取实际使用的版本。部分条目还列出了相关方法或评测研究，请根据研究中采用的方法选择引文。

## 获取范围与局限

每个条目按主要获取方式归入一类。92 项可公开下载，48 项随软件提供，15 项需注册或确认许可，14 项提供代码与模型，4 项提供在线服务，7 项需联系申请（编号 069、110、123、167、171、176、183）。

以下 5 项已有论文、代码或项目线索，完整资源的获取途径仍需确认。详见 [GIF](https://anniepan-pumc.github.io/brain-atlas-index/#atlas-095)、[DeepNAT](https://anniepan-pumc.github.io/brain-atlas-index/#atlas-102)、[PSP 皮层下图谱](https://anniepan-pumc.github.io/brain-atlas-index/#atlas-117)、[JHU-neonate-SS](https://anniepan-pumc.github.io/brain-atlas-index/#atlas-166) 和 [Chinese2020](https://anniepan-pumc.github.io/brain-atlas-index/#atlas-178)。

条目顺序不代表性能排名。“常用方法”是研究用法示例，具体参数需结合所用版本、输入数据和研究设计确定。

图谱、软件、模型权重和衍生文件可能采用不同的使用条款。整理过程中发现，BrainSeg、SUIT 和 OSBA 的不同发布材料对许可范围的表述有差异。使用、修改或分享前，请核对相应版本的原始声明，必要时向发布方确认。

## 补充与纠错

欢迎通过 [GitHub Issues](https://github.com/anniepan-pumc/brain-atlas-index/issues) 提交条目编号、资源名称、需修正的内容及可核对的论文或项目链接。请勿附上受试者影像、个人信息或受限访问凭证。

---

本说明文档使用 `scientific-writing` 辅助编写和检查数据一致性。工具出处见 Kassis T、Agarwal V、He Y、Patel D、Brueckner AM（2026）的预印本 [Scientific Agent Skills: A Library of Procedural Knowledge for Research Agents](https://doi.org/10.48550/arXiv.2609.00065)。
