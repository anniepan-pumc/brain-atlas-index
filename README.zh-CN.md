[![人脑图谱与分割工具 · Brain Atlas Index](assets/atlas.svg)](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh)

**简体中文**　·　[English](README.md)　　|　　**[图谱与模板 ↗](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh)**　·　**[分割工具 ↗](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=zh)**

# 人脑图谱与分割工具

查找适合研究人群和影像空间的脑图谱，了解如何取得文件、提取指标和引用原始工作。索引同时收录解剖与功能分区、配准模板、手工标注库和个体分割工具。

**185 项资源**　·　**228 条去重引用**　·　资料截至 2026 年 12 月 28 日

| 检索页面 | 收录范围 | 公开预览 |
| --- | --- | ---: |
| [图谱与模板 · 152 项](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh) | 解剖与功能分区、配准模板、人工标注库 | 98 |
| [分割工具 · 33 项](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=zh) | 个体分割软件、模型、分析流程与在线服务 | 7 |

## 在图谱和分割工具之间跳转

在图谱页勾选“有关联工具”，可筛出 40 项图谱。展开 [DKT #008](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-008)，在“相关分割工具”中点击 [FastSurfer #100](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=zh#atlas-100)，即可查看该工具的输出文件名、使用步骤和引用。再点“相关图谱与模板”里的 DKT 即可返回。

两个页面共收录 **61 组双向关联**。每项资源按主要用途收录一次，保留原编号。关联说明会区分工具输出、配套图谱、标注协议、研究数据及其他用途。“同源数据集”表示两者使用了同一来源的数据，“解剖对照”只提示可比较的区域。请另行核对输入要求、空间和标签表。

## 查看图谱

试试 [AAL3](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-001)、[FreeSurfer aseg](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=zh#atlas-005)、[Schaefer 2018](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-064) 或 [dHCP 新生儿图谱](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-161)。点击“预览”展开轴位、冠状位和矢状位切面。三个方向可独立换层，点选彩色区域可查看标签编号和已有的脑区名称。点击“放大”可查看大图。同一示例内的颜色用来区分区域。

两页共提供 **105 项公开示例**。勾选“仅看有预览的条目”可筛选当前页。其中有 95 项覆盖原本机版的条目，另有 10 项新增示例。

- **61 项内置预览**支持离线浏览，例如 [Mindboggle-101](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-076)、[MASSP](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=zh#atlas-113) 和 [UNC 新生儿图谱](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-168)。图下注明分区、概率图、覆盖掩膜或计数图的显示方式。
- **44 项在线预览**在点击后从原项目读取并核验文件，在浏览器中生成切面。可试用 [JHU](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-034)、[XTRACT](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-045) 或 [伏隔核](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-120)。请遵守原项目的使用条件。
- **另有 7 项仅供本机查看**。若已有扩展版，请点击“连接本机预览”并选择 `atlas-index-local.html`。切换页面后需重新连接，两页合计可查看 112 项。其中 [丘脑核团](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=zh#atlas-017) 从 CANlab 在线重建版切换为 FreeSurfer 本机参考版，点击“断开”即可移除本机预览。文件内容不会上传。
- **打开本地标签图**支持正交网格的非负整数三维 NIfTI-1 标签图，解压后上限为 128 MiB、3200 万体素。[海马与杏仁核](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=zh#atlas-016)、[丘脑核团](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=zh#atlas-017)、[脑干](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=zh#atlas-018) 和 [VTA](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-131) 还支持条目中列出的特定版本概率图。

切面仅供直观比较，定量分析请使用原始版本。详见[预览来源与处理方法](PREVIEWS.md)和[第三方声明](NOTICES.txt)。

## 从研究问题开始

| 研究问题 | 建议先看 | 选择时要核对什么 |
| --- | --- | --- |
| 如何构建功能连接矩阵？ | [AAL3](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-001) · [Schaefer](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-064) · [Yeo](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-065) | 按解剖结构还是功能网络分区？时间序列的列顺序与标签表是否一致？ |
| 如何从个人 T1 影像测量体积或厚度？ | [FreeSurfer aseg](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=zh#atlas-005) · [DK](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-006) · [FastSurfer](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=zh#atlas-100) | 目标指标需要体积分割，还是还需重建皮层表面？ |
| 怎样区分海马亚区？ | [HippoSF](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=zh#atlas-016) · [ASHS-PMC](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-138) · [HippUnfold](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-142) | 有哪些扫描序列？协议如何划分亚区，结果在体积空间还是表面空间？ |
| 如何统计白质 FA 或 MD？ | [JHU 白质标签](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-034) · [JHU 纤维束概率图](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-035) · [TractSeg](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=zh#atlas-063) | 使用离散区域、群体概率权重，还是个体纤维束掩膜？ |
| 如何选择配准参考？ | [FSL MNI152](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-051) · [ICBM 2009c 非对称版](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-185) | 核对完整空间名称、对称性、体素大小和仿射矩阵。 |
| 哪套模板适合发育研究？ | [CRL 胎儿](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-150) · [dHCP 新生儿](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-161) · [UNC 婴幼儿](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-168) | 确认模板使用孕周、经后年龄还是出生后年龄，再匹配扫描时点。 |

## 检索、比较与分享

1. **输入关键词。** 试试 `海马 体积`、`FreeSurfer 海马` 或 `AAL3v1_1mm`。空格表示同时匹配。也可输入作者、DOI、PMID 或条目编号。若在图谱页输入 `#005`，结果区会提供前往工具页的链接。
2. **缩小范围。** 选择“局部结构”，搜索 `丘脑`，再按获取方式筛选。切换中英文会保留关键词、筛选条件和展开状态。
3. **展开资源名称。** “获取步骤”指向具体文件或申请渠道，“常用方法”介绍一种分析方法及检查要点，“引用与适用范围”解释文献与当前条目的关系。
4. **保存结果。** 可以复制单条引文或本项全部引文。“复制链接”会生成带有当前语言和条目编号的公开网址，例如 [FreeSurfer #005](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=zh#atlas-005)。

**离线检索**　将 [index.html](./index.html) 和 [tools.html](./tools.html) 的原始文件保存在同一目录，保留文件名。用浏览器打开任一文件即可检索、切换语言、跨页跳转和查看内置预览。在线示例和外部链接需联网。

## 两个常见的版本问题

### 下载了 AAL3v2，为什么看到 AAL3v1？

[GIN 用户手册，第 1–2 页](https://gin.cnrs.fr/wp-content/uploads/AAL3_UserGuide_April2024.pdf) 说明，AAL3v2 更新了软件包中的许可说明，图谱数据沿用 AAL3v1。1 mm 文件为 `AAL3v1_1mm.nii.gz`，2 mm 文件为 `AAL3v1.nii.gz`。请使用对应的标签表，保留编号中的空缺。若用 [CAT12 转换版](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-004)，还需记录转换后的空间和文件名。

### FreeSurfer 的分割图和统计表有什么区别？

在 `recon-all` 的受试者目录中，`mri/aseg.mgz` 记录逐体素的分割标签，可在 Freeview 中叠加到 T1 上检查边界。`stats/aseg.stats` 提供结构体积等统计量，可用 `asegstats2table` 汇总多名受试者。详见 [输出文件说明](https://surfer.nmr.mgh.harvard.edu/fswiki/ReconAllOutputFiles) 和 [汇总命令文档](https://surfer.nmr.mgh.harvard.edu/fswiki/asegstats2table)。

## 在论文中记录与引用

建议保存图谱与软件版本、实际文件名、标签表、参考空间、配准方向、重采样方法、区域统计规则和质量控制记录。使用概率图时写明阈值或加权方法。

- **按实际使用的版本选引文。** [Rolls 等（2020）](https://doi.org/10.1016/j.neuroimage.2019.116189) 描述 AAL3 分区。使用转换版时，另记录转换来源。[MultiConn](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-059) 的 [2021 年版](https://doi.org/10.5281/zenodo.4919132) 和 [2026 年版](https://doi.org/10.5281/zenodo.20341016) 数据集同名，DOI 各不相同。
- **区分资源与书目。** 同一图谱的不同版本或空间可分别列项。185 项资源共关联 276 次引用，按 DOI 去重后为 204 篇学术论文、2 篇预印本和 22 条数据记录。书目来自 Europe PMC、Crossref、DataCite 和 G-Node。部分记录是上游方法或评测研究，引用前请核对原文。

## 数据范围与反馈

仓库收录检索信息、来源链接与选定的彩色切面，不托管图谱文件、标签表、模型权重或受试者数据。获取和使用条件以相应版本的发布说明为准。条目顺序不代表性能排名。

[GIF](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=zh#atlas-095)、[DeepNAT](https://anniepan-pumc.github.io/brain-atlas-index/tools.html?lang=zh#atlas-102)、[PSP 皮层下图谱](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-117)、[JHU-neonate-SS](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-166) 和 [Chinese2020](https://anniepan-pumc.github.io/brain-atlas-index/?lang=zh#atlas-178) 仍需确认完整资源的获取途径。发现更新时，欢迎用中文或英文在 [GitHub Issues](https://github.com/anniepan-pumc/brain-atlas-index/issues) 提供条目编号、修正建议及来源链接。请勿附上可识别个人的信息、受试者影像或访问凭证。
