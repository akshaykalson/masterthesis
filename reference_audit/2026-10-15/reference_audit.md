# Thesis reference and citation audit

Audit date: 15 October 2026. File reviewed: `C:/Users/aksha/Documents/Local Projects/Thesis/main.pdf` and its included LaTeX sources, `main.bbl`, and `bib/example.bib`.

## Outcome

All 48 printed bibliography entries correspond to identifiable, real sources. I found no invented paper in this bibliography. However, that does **not** mean every bibliographic field or every interpretation is correct. There are two definite metadata corrections, several statements needing qualification, and some optional completeness improvements below.

The bibliography contains **47 research works and one official documentation entry**, not 48 research papers. Reference [41] is TorchVision documentation. Reference [45], Baidya et al., is deliberately included through `\nocite`; it currently has no visible in-text citation. Neither should be removed automatically.

The requested heading change to **Declaration** has been made and compiled. No bibliography entry, cited scientific claim, experiment, or results figure was changed during this audit.

## What was checked

The audit distinguished three questions: whether each work exists; whether its identifying information is accurate; and whether the relevant passages, methods, tables, or figures support its use in the thesis. Local papers were checked against publisher/proceedings records, author-hosted papers, official documentation, or arXiv versions as appropriate. Version and online-versus-issue dates were distinguished rather than treating every discrepancy as an error.

The relevant source passages were examined, not just paper titles. The checks do not independently reproduce the papers' experiments or validate their underlying datasets. A supported citation means the thesis fairly represents the cited evidence, not that the original result has been independently replicated.

Mechanical checks found:

| Check | Result |
|---|---:|
| Printed bibliography entries | 48 |
| Entries stored in the BibTeX database | 78 |
| Visible citation commands in included sources | 95 |
| Individual source uses after expanding multi-source citations | 113 |
| Distinct visibly cited sources | 47 |
| Citation links in the compiled PDF, including repeated captions/list entries | 116 |
| Undefined citation keys, duplicate database keys, or broken citation destinations | 0 |
| Contents / figure-list / table-list entries checked | 92 / 28 / 24 |
| Navigation audit issues | 0 |

The 30 unused database entries do not appear in the printed bibliography and were not part of this 48-entry audit. They were not deleted. The machine-readable `citation_inventory.json` in this folder records every included citation paragraph, source line, and PDF citation location. The individual assessments below cover repeated uses as well as the first mention.

The parallel agents returned partial findings before hitting their usage limit again. The final assessment was completed centrally; their preliminary findings were not accepted without checking. In particular, an initial suspicion about TransFER page numbers was resolved as a legitimate difference between CVF and IEEE pagination.

## Corrections and qualifications to consider

### 1. Definite bibliography corrections

**[3] POSTER++ has the wrong DOI in the BibTeX database.** The title, seven authors, journal, volume 157, article 110951, and 2025 issue year are correct. Replace `10.1109/DICTA68720.2025.11302420` with **`10.1016/j.patcog.2024.110951`**. The current DOI identifies Maiden et al.'s *Complex Facial Expression Recognition Using Deep Knowledge Distillation of Basic Features*, which is reference [5], not POSTER++. The current bibliography style does not print this DOI, so the error is in the source database rather than the visible POSTER++ entry. Sources: [POSTER++ publisher record](https://www.sciencedirect.com/science/article/pii/S0031320324007027), [POSTER++ registered metadata](https://api.crossref.org/works/10.1016%2Fj.patcog.2024.110951), [Maiden DOI record](https://doi.org/10.1109/DICTA68720.2025.11302420).

**[26] IGKD combines a 2025 journal volume with the year 2024.** For *Image and Vision Computing*, volume 154, article 105365, use **2025**. The local published PDF explicitly prints `154 (2025) 105365`; the DOI's `2024` component is not the journal issue year. The key `zhang2024information` can remain unchanged because a BibTeX key is only an internal identifier. Source: [publisher DOI](https://doi.org/10.1016/j.imavis.2024.105365).

### 2. Statements needing clearer qualifications

**DeiT, Section 3.1.3, `literature_review.tex:147–149`.** The 85.2% accuracy is real, but it belongs to distilled DeiT-B at **384 × 384 with the 1,000-epoch setting**. It should not read as an unqualified like-for-like improvement over the earlier 300-epoch results. The paper also reports 84.5% for the ordinary distilled 384-pixel setting and 83.4% at 224 pixels. A minimal correction is to retain 85.2% and add the resolution and training-duration qualification. Source: [Touvron et al., Table 5](https://proceedings.mlr.press/v139/touvron21a.html).

**ViT patch size, Section 3.1.3, `literature_review.tex:133`.** “Their standard ViT models used 16 × 16 patches” is too broad. The original paper also evaluates 32 × 32 patches and a ViT-H/14 configuration. Say that **ViT-B/16 uses 16 × 16 patches**, or use “for example” when discussing the original family. The background description of the specific ViT-B/16 implementation is otherwise consistent. Source: [Dosovitskiy et al.](https://arxiv.org/abs/2010.11929).

**Noise-range rationale, Section 4.7, `methodology.tex:763–769`, [43].** Sarih et al. genuinely use Gaussian standard deviations 0.02, 0.04, 0.06, 0.08, and 0.10. However, their experiment concerns **randomized-smoothing certification on CIFAR-10**, including different noise-training settings. It is not simply ordinary corruption testing or the generation of optimized adversarial examples. Replace the description of “deliberately designed image changes” with the actual certification setting. Treat the matching numbers as **a numerical precedent**, not validation of the best severity range for clean-trained FERPlus models. Source: [Sarih et al., Sections 2–4](https://doi.org/10.1016/j.iswa.2025.200555).

**Blur-range rationale, Section 4.7, `methodology.tex:865–868`, [44].** Kumar et al.'s Table 9 includes 0.5, 1.0, 1.5, and 2.0, continuing to 3.5. The experiment uses a **Gaussian point-spread-function model of atmospheric-turbulence blur**, on faces resized to **200 × 200**. Therefore “their blur model was different” needs more precise wording: this is the same general Gaussian-blur family, but a different experimental setting and image size. Matching sigma values do not establish matching perceptual difficulty or validate the chosen FERPlus range. Suggested meaning: “These values also appear in previous FER blur experiments, although the image dimensions and implementation differ.” Source: [Kumar et al., blur experiment and Table 9](https://doi.org/10.1007/s11042-025-20993-x).

### 3. Optional improvements, not fabricated citations

- **[23] FERMam:** the work is now published as *Scientific Reports* **16, 13826 (2026)**. Add the volume and article number to the current abbreviated entry. The local file is an article-in-press version, explaining the missing details. [Final publisher record](https://www.nature.com/articles/s41598-026-44396-6).
- **[24] CE-KD and [28] Dodge–Karam:** each has proceedings pages **1–6**, which could be added. Their existing identities and venues are correct.
- **[5] Maiden:** its correct DOI can optionally be added to its own entry. Retain this foundation paper.
- **Task Description, `taskdescription.tex:7`, [1,5]:** the broad statement about what “most existing FER studies” do is a literature-level synthesis, not a finding directly demonstrated by the Maiden experiment. If this text is editable, qualify it as a gap in the **reviewed literature**. If it is an approved institutional task description, do not silently rewrite it. The more narrowly worded gap in Chapter 3 is defensible for the reviewed set.
- **Bai, Section 3.3.1:** the reported KD-to-teacher comparison is correct, but it does not show whether KD improves the same student over its non-distilled baseline. Table 4 gives ResNet-50* 55.6 mCE and Table 9 gives its distilled version 54.2, a 1.4-point reduction in error. If this discussion is used to explain KD benefit, include that comparison rather than interpreting failure to match the teacher as failure to improve. Also, the improved ResNet setting with 52.3 mCE has **75.7%** clean accuracy, whereas 76.9% belongs to the original ResNet setting. [Bai et al., Tables 4, 7, and 9](https://arxiv.org/abs/2111.05464).

### 4. Page-number discrepancies that are not errors

Do **not** automatically change these valid CVF page ranges to the alternative IEEE ranges:

| Paper | Current, confirmed CVF range | Alternative IEEE pagination |
|---|---|---|
| [19] TransFER | 3601–3610 | 3581–3590 |
| [31] Bhojanapalli et al. | 10231–10241 | 10211–10221 |
| [36] Lee et al. | 199–208 | 198–207 |

The current ranges appear in the official [TransFER CVF record](https://openaccess.thecvf.com/content/ICCV2021/html/Xue_TransFER_Learning_Relation-Aware_Facial_Expression_Representations_With_Transformers_ICCV_2021_paper.html), [Bhojanapalli CVF record](https://openaccess.thecvf.com/content/ICCV2021/html/Bhojanapalli_Understanding_Robustness_of_Transformers_for_Image_Classification_ICCV_2021_paper.html), and [Lee CVF record](https://openaccess.thecvf.com/content/WACV2024/html/Lee_Hard_Sample-Aware_Consistency_for_Low-Resolution_Facial_Expression_Recognition_WACV_2024_paper.html). This corrects the preliminary suggestion that TransFER's current range was wrong.

## Entry-by-entry assessment

Locations below use filenames in `contents/global`. Exact occurrence lines, paragraphs, and report-page labels are in `citation_inventory.json`. “Supported” means no material mismatch was found for the cited claim, subject to the audit limits above.

### References 1–16

**[1] Li and Deng — Deep Facial Expression Recognition: A Survey.** Real; *IEEE Transactions on Affective Computing* 13(3), 1195–1215, 2022. The DOI contains 2020 because of earlier online publication; 2022 is a valid volume/issue year. Used in Task Description, Abstract, Chapter 1, background, and literature review. FER applications, conventional/deep approaches, and the role of FER2013/EmotiW are supported. The broad field-wide gap statement needs the qualification noted above. [Source](https://doi.org/10.1109/TAFFC.2020.2981446).

**[2] Bodapati et al. — FERNet.** Real; journal 103(2), 439–448, 2022, with online publication in 2021. Used in Task Description and Section 3.1.2. Architecture and training descriptions are supported. Table 5 confirms FERNet **69.57%, 2.3M**; the AlexNet-based FER comparison **69.30%, 7.17M**; and the VGG-based FER comparison **65.03%, 84M**. The current thesis correctly describes these as FER adaptations, not original ImageNet accuracies. FERNet still has a final classifier; avoiding large hidden dense layers must not become a claim of having no dense layer at all. [Source](https://doi.org/10.1007/s40031-021-00681-8).

**[3] Mao et al. — POSTER++.** Real; *Pattern Recognition* 157, 110951, 2025. Used in Task Description, background, and Section 3.1.3. The local author version supports the one-way landmark-to-image guidance, parameter/FLOP reductions **71.8M → 43.7M, 15.7G → 8.4G**, and accuracies **92.21 / 67.49 / 63.77%**. The local early version is titled POSTER V2 and has a shorter author list; this is a version difference, not a fabricated work. Correct the DOI as described above. [Published record](https://doi.org/10.1016/j.patcog.2024.110951), [author version](https://arxiv.org/abs/2301.12149).

**[4] Mansourian et al. — A Comprehensive Survey on Knowledge Distillation.** Real; *Transactions on Machine Learning Research*, 2025. Used across Task Description, Abstract, Chapter 1, background, Section 3.2, and future work. The information-transfer taxonomy, offline/online/self-distillation distinctions, heterogeneous-layer matching issues, and teacher/student limitations are supported. The short quoted phrase describing logits as a straightforward KD source is present in the paper. “And others” is an abbreviated author list, not evidence of a fake entry. [Official record](https://openreview.net/forum?id=3cbJzdR78B).

**[5] Maiden et al. — Complex Facial Expression Recognition Using Deep Knowledge Distillation of Basic Features.** Real; DICTA 2025, pages 1–8. Presently cited only in the Task Description. It is relevant to FER distillation, but cannot by itself prove a field-wide absence of degradation research. Retain it; adding its DOI is optional. [Source](https://doi.org/10.1109/DICTA68720.2025.11302420).

**[6] Goodfellow et al. — Challenges in Representation Learning: A Report on Three Machine Learning Contests.** Real; *Neural Information Processing*, 117–124, 2013. Used in background, Section 3.1.2, and dataset methodology. The FER2013 competition, **35,887** web-collected faces, **48 × 48** grayscale format, and seven classes are supported by the FER competition section. The thesis's later filtering/counts are its own processing, not necessarily the original paper's retained sample counts. [Author paper](https://arxiv.org/abs/1307.0414).

**[7] Barsoum et al. — Training Deep Networks for Facial Expression Recognition with Crowd-Sourced Label Distribution.** Real; ICMI 2016, 279–283. Used in background and dataset methodology. FER+ relabelling, ten taggers, eight expression categories including contempt, and the distinction between majority and distribution-based training are supported. This citation establishes the dataset; the notebook establishes the thesis-specific filtering. [Source](https://doi.org/10.1145/2993148.2993165), [author paper](https://arxiv.org/abs/1608.01041).

**[8] Dosovitskiy et al. — An Image Is Worth 16x16 Words.** Real; ICLR 2021. Used in background, the reproduced architecture figure, and Section 3.1.3. Patch embeddings, position/class tokens, transformer encoder, and ViT-B dimensions are supported by the architecture section and model table. Correct the overly broad patch-size sentence described above. [Source](https://arxiv.org/abs/2010.11929).

**[9] Hendrycks and Dietterich — Benchmarking Neural Network Robustness to Common Corruptions and Perturbations.** Real; ICLR 2019. Used in Chapter 1, background, Section 3.3.1, and evaluation methodology. The ImageNet-C/P purposes, 15 standard corruptions, severity levels, additional validation corruptions, and corruption-error framework are appropriate. These benchmarks also allow individual-corruption analysis: they must not be described as providing only an inseparable combined degradation. The current contribution paragraph says they *can* provide an overall score, which is acceptable. [Source](https://arxiv.org/abs/1903.12261).

**[10] Shan et al. — Facial Expression Recognition Based on Local Binary Patterns: A Comprehensive Study.** Real; *Image and Vision Computing* 27(6), 803–816, 2009. Used in background and Section 3.1.1. The LBP/SVM account and cross-dataset generalization limitations are supported, including the paper's across-dataset evaluation. No numerical result is misquoted. [Source](https://doi.org/10.1016/j.imavis.2008.08.005).

**[11] Dalal and Triggs — Histograms of Oriented Gradients for Human Detection.** Real; CVPR 2005, volume 1, 886–893. Used for the generic HOG descriptor in background. This is a human-detection paper, not an FER experiment; its use to explain the feature representation is appropriate. It should not be cited as direct FER performance evidence. [Original paper](https://www.cs.princeton.edu/courses/archive/fall13/cos429/papers/Dalal05.pdf).

**[12] Ma et al. — ShuffleNet V2.** Real; ECCV 2018, 116–131. Used in the background explanations/figures/table and student-selection methodology. The four efficiency guidelines, channel split/shuffle, standard versus downsampling units, and x0.5 channels **24, 48, 96, 192, 1024** agree with Figure 3 and Table 5. The eight-class head and 349,992 parameters concern the thesis implementation, not the paper's 1,000-class model; the text makes that adaptation explicit. [Official record](https://openaccess.thecvf.com/content_ECCV_2018/html/Ningning_Light-weight_CNN_Architecture_ECCV_2018_paper.html).

**[13] Vaswani et al. — Attention Is All You Need.** Real; NeurIPS 2017, volume 30. Used in the background to introduce the Transformer and attention for sequence modelling. Supported; the thesis does not incorrectly attribute the original vision-transformer architecture to this paper. [Source](https://arxiv.org/abs/1706.03762).

**[14] Buciluă et al. — Model Compression.** Real; KDD 2006, 535–541. Used for the historical idea of a compact neural network imitating a large model/ensemble. The abstract and method support this use. [Original author-hosted paper](https://www.cs.cornell.edu/~caruana/compression.kdd06.pdf), [publication DOI](https://doi.org/10.1145/1150402.1150464).

**[15] Hinton, Vinyals, and Dean — Distilling the Knowledge in a Neural Network.** Real; arXiv:1503.02531, 2015, correctly identified as a preprint. Used for soft-target KD, temperature and the T-squared scaling, and training-gradient reasoning in results/conclusion. The method supports these statements. It does not independently establish why this thesis's strong-noise result occurred; the report appropriately retains that explanation as a hypothesis. [Source](https://arxiv.org/abs/1503.02531).

**[16] Dhall et al. — Static Facial Expression Analysis in Tough Conditions.** Real; ICCV Workshops 2011, 2106–2112. Used in Section 3.1.1 for SFEW and realistic visual variation. The dataset/protocol paper supports the historical statement. [Source](https://doi.org/10.1109/ICCVW.2011.6130508).

### References 17–32

**[17] Krizhevsky et al. — ImageNet Classification with Deep Convolutional Neural Networks.** Real; NeurIPS 2012, volume 25. Used in Section 3.1.2 for AlexNet's role in learned image features. The current paragraph explicitly states that AlexNet was not originally an FER model. Supported. [Proceedings paper](https://papers.nips.cc/paper_files/paper/2012/file/c399862d3b9d6b76c8436e924a68c45b-Paper.pdf).

**[18] Simonyan and Zisserman — Very Deep Convolutional Networks for Large-Scale Image Recognition.** Real; ICLR 2015. Used in Section 3.1.2. The VGG-16 description of 13 convolutional plus three fully connected layers, small 3 × 3 filters, and approximately 138M parameters is supported by the architecture and parameter tables. [Source](https://arxiv.org/abs/1409.1556).

**[19] Xue et al. — TransFER.** Real; ICCV 2021. Used twice in Section 3.1 for facial-region ambiguity and the CNN/transformer system. The reported **90.91% RAF-DB, 66.23% AffectNet, 90.83% FERPlus** and attention-dropping account agree with the paper. The current **3601–3610** pages are valid CVF pagination; no correction is required. [Official record](https://openaccess.thecvf.com/content/ICCV2021/html/Xue_TransFER_Learning_Relation-Aware_Facial_Expression_Representations_With_Transformers_ICCV_2021_paper.html).

**[20] Touvron et al. — Training Data-Efficient Image Transformers and Distillation through Attention.** Real; ICML 2021, PMLR 139, 10347–10357. Used in Section 3.1.3. Model sizes, ImageNet-only training, RegNetY teacher, and accuracy values are real. Qualify the **85.2%** result with its **384-pixel, 1,000-epoch** setting. The three ordinary DeiT sizes and the slightly larger distilled versions should not be conflated. [Official record and paper](https://proceedings.mlr.press/v139/touvron21a.html).

**[21] Zheng et al. — POSTER.** Real; ICCV Workshops 2023, 3146–3155. Used in Section 3.1.3. The image/landmark two-stream cross-fusion, multi-scale design, and **92.05 / 91.62 / 67.31 / 63.34%** results are supported. The workshop venue is correct. [Official paper](https://openaccess.thecvf.com/content/ICCV2023W/AMFG/papers/Zheng_POSTER_A_Pyramid_Cross-Fusion_Transformer_Network_for_Facial_Expression_Recognition_ICCVW_2023_paper.pdf).

**[22] Jin et al. — Mamba-Enhanced Emotion Analysis TinyML Models for Embedded Devices Deployment.** Real; *IEEE Transactions on Consumer Electronics* 71(4), 12137–12148, 2025. Used in Section 3.1.4. The compact system's combination of CNN feature extraction, Mamba, and distillation is supported by the method. The thesis does not make an unsupported numerical or universal superiority claim. [Source](https://doi.org/10.1109/TCE.2025.3614990).

**[23] Gao et al. — FERMam.** Real; *Scientific Reports* 16, 13826, 2026. Used in Section 3.1.4. The CNN/Mamba, landmark, and multi-scale account is supported. Add final volume/article details if desired; the existing title, authors, DOI, and year identify the correct work. [Publisher record](https://www.nature.com/articles/s41598-026-44396-6).

**[24] Win et al. — CE-KD.** Real; AVSS 2025. Used in Section 3.2, research-gap synthesis, clean-results discussion, and conclusion. Tables 6–7 confirm the quoted overall gains: FERPlus **45.03 → 52.78** and **76.89 → 77.19**; RAF-DB **37.42 → 54.34** and **57.33 → 76.96**. FERPlus three-layer class changes **disgust +25.00, anger −6.35, fear −10.72 points** also match. This supports uneven class gains, not a causal explanation of the thesis's corruption results. [Source](https://doi.org/10.1109/AVSS65446.2025.11149936).

**[25] Huang and Tsai — PIDViT.** Real; *IEEE Transactions on Affective Computing* 14(4), 3281–3293, 2023. Used in Section 3.2 and the research-gap synthesis. Frontal-face teacher guidance, pose-oriented student training, and **87.47% Occlusion-RAF-DB** are supported; Table 8 reports 0.8747. The thesis correctly avoids attributing the entire system result solely to KD. [Source](https://doi.org/10.1109/TAFFC.2022.3220972).

**[26] Zhang et al. — Information Gap Based Knowledge Distillation for Occluded Facial Expression Recognition.** Real. Used in Section 3.2 and the research-gap synthesis. The complete/occluded input design and **87.19% versus 84.06%** ResNet-18 comparison agree with the paper. Correct the bibliography's journal year to **2025**; the method and numerical citation are not fabricated. [Source](https://doi.org/10.1016/j.imavis.2024.105365).

**[27] Georgescu and Ionescu — Teacher–Student Training and Triplet Loss for Facial Expression Recognition under Occlusion.** Real; the conference is named ICPR 2020, with proceedings published in **2021**, pages 2288–2295. Used in Section 3.2.3 and the synthesis. **82.75%** is the combined student-embedding result for lower-half-visible FER+ faces, not a generic full-face score. The thesis states that distinction. Do not confuse this two-author conference paper with a later expanded paper with a third author. [Source](https://doi.org/10.1109/ICPR48806.2021.9412493), [author paper](https://arxiv.org/abs/2008.01003).

**[28] Dodge and Karam — Understanding How Image Quality Affects Deep Neural Networks.** Real; QoMEX 2016. Used in Section 3.3, its reproduced figure, and Section 5.6.4. Four ImageNet CNNs, 10,000 validation images, and the first/last-layer comparison for one cat image agree with the paper. Figure 4 supports the qualitative distinction between blur and noise responses. It does not test KD or FER and does not prove the mechanism in ShuffleNet; the current results paragraph clearly states these limits. [Source](https://arxiv.org/abs/1604.04004), [publication DOI](https://doi.org/10.1109/QoMEX.2016.7498955).

**[29] Russakovsky et al. — ImageNet Large Scale Visual Recognition Challenge.** Real; *International Journal of Computer Vision* 115(3), 211–252, 2015. Used alongside [9] to describe ImageNet-1K/ILSVRC-2012 and its validation set. The object-classification context, 1,000 classes, and 50,000 validation images are supported. [Source](https://doi.org/10.1007/s11263-015-0816-y).

**[30] Paul and Chen — Vision Transformers Are Robust Learners.** Real; AAAI 36(2), 2071–2081, 2022. Used in noise/blur review, synthesis, and teacher-selection rationale. Table 3 confirms mCE **76.70, 58.27, 45.45**; Figure 1 visually confirms severity-5 accuracies **24.37, 31.27, 42.24, 39.52, 49.94%** for the named models. The 19-corruption accuracy average differs from the 15-corruption mCE protocol, as the thesis states. Table 4 supports mFR **58 versus 33.064**. These are indirect object-classification findings, not proof of FER or KD robustness. [Source](https://doi.org/10.1609/aaai.v36i2.20103).

**[31] Bhojanapalli et al. — Understanding Robustness of Transformers for Image Classification.** Real; ICCV 2021. Used in noise/blur review and synthesis. Supplementary Appendix C explicitly says the reported average includes **95** conditions, despite the main text first introducing the standard 75. Supplementary Table 3 confirms **52.22 versus 46.14%** and **65.83 versus 52.97%** for the named training-data/model comparisons. The training-data and model-size qualifications in the thesis are appropriate. Current CVF page numbers are valid. [Official record](https://openaccess.thecvf.com/content/ICCV2021/html/Bhojanapalli_Understanding_Robustness_of_Transformers_for_Image_Classification_ICCV_2021_paper.html), [supplement](https://openaccess.thecvf.com/content/ICCV2021/supplemental/Bhojanapalli_Understanding_Robustness_of_ICCV_2021_supplemental.pdf).

**[32] Bai et al. — Are Transformers More Robust Than CNNs?** Real; NeurIPS 2021, volume 34. Used in Sections 3.3.1–3.3.2. Tables 4, 7, and 9 support the quoted mCE values **57.9 / 52.3 / 48.0**, the additional benchmark accuracies, and KD results **54.2 / 49.3**. Keep the distinction between comparison with the teacher and comparison with the same student trained without KD. The optional clarification above would make this distinction harder to misread. [Source](https://arxiv.org/abs/2111.05464).

### References 33–48

**[33] Gu, Tresp, and Qin — Are Vision Transformers Robust to Patch Perturbations?** Real; ECCV 2022, LNCS 13672, 404–421. The local filename's 2021 date reflects an earlier version. Used in Section 3.3.2. The matched CNN/DeiT comparison, 16 × 16 patches, 15 natural corruption types, and the contrast with attention-targeting adversarial patches are supported. These are patch-local tests, not identical to whole-image Gaussian blur. The thesis states the patch setting. [Source](https://doi.org/10.1007/978-3-031-19775-8_24).

**[34] Xu et al. — Facial Expression Recognition with Controlled Privacy Preservation and Feature Compensation.** Real; WACV 2025, 2611–2621. Used in Section 3.3.2 and synthesis. Table 1 confirms **87.201%** without privacy transformation, **77.778%** for Gaussian Blur 2, and **20.968%** for Gaussian Blur 1. The latter is the stronger privacy setting; the thesis correctly describes strength rather than treating the method labels as ordered severity values. It also correctly identifies video FER/privacy testing rather than the thesis's static-image experiment. [Official paper](https://openaccess.thecvf.com/content/WACV2025/papers/Xu_Facial_Expression_Recognition_with_Controlled_Privacy_Preservation_and_Feature_Compensation_WACV_2025_paper.pdf).

**[35] Cao et al. — CREMA-D.** Real; *IEEE Transactions on Affective Computing* 5(4), 377–390, 2014. Used for dataset context in Section 3.3.2. The publication record and authors' dataset documentation confirm **7,442 clips, 91 actors, ages 20–74, 12 sentence choices, six emotions**. Full PMC access was blocked by a browser check, so the audit used the publication abstract/record and official dataset repository for these specific facts, not a claim to have read the entire article. [Publication record](https://pubmed.ncbi.nlm.nih.gov/25653738/), [authors' dataset documentation](https://github.com/CheyneyComputerScience/CREMA-D).

**[36] Lee et al. — Hard Sample-Aware Consistency for Low-Resolution Facial Expression Recognition.** Real; WACV 2024. Used in Section 3.3.3, synthesis, and resolution rationale. The shared-network, high/low-resolution consistency and hard-sample treatment are supported; the thesis correctly distinguishes this from a separate large-teacher/small-student setup. Its use supports the importance of resolution loss, not proof that the thesis's chosen dimensions are optimal. Current **199–208** pages match CVF. [Official record](https://openaccess.thecvf.com/content/WACV2024/html/Lee_Hard_Sample-Aware_Consistency_for_Low-Resolution_Facial_Expression_Recognition_WACV_2024_paper.html).

**[37] Vo et al. — Pyramid with Super Resolution for In-the-Wild Facial Expression Recognition.** Real; *IEEE Access* 8, 131988–132001, 2020. Used in Section 3.3.3 and synthesis. The multi-scale CNN/super-resolution account is supported. It is correctly presented as resolution-aware FER rather than KD. [Source](https://doi.org/10.1109/ACCESS.2020.3010018).

**[38] Huang et al. — Feature Map Distillation of Thin Nets for Low-Resolution Object Recognition.** Real; *IEEE Transactions on Image Processing* 31, 1364–1379, 2022. Used in Section 3.3.3, synthesis, and the reduced-resolution results discussion. Despite the broad title, the paper actually evaluates FER on **CK+, RAF-DB, and ExpW**. Its combined feature-map and soft-target transfer, with higher-resolution teacher information and low-resolution student training, supports the current account. It is not equivalent to clean-only logit KD. [Source](https://doi.org/10.1109/TIP.2022.3141255).

**[39] Cho and Hariharan — On the Efficacy of Knowledge Distillation.** Real; ICCV 2019, CVF pages 4794–4802. Used for the temperature rationale in methodology. The experimental setup explicitly uses **T = 4**; this supports precedent, not universal optimality. The present wording makes a reasonable limited use of this evidence. [Official record](https://openaccess.thecvf.com/content_ICCV_2019/html/Cho_On_the_Efficacy_of_Knowledge_Distillation_ICCV_2019_paper.html).

**[40] Çuğu et al. — MicroExpNet.** Real; IPTA 2019, 1–6. Used in the temperature rationale. Its search explicitly includes **2, 4, 8, 16, 20, 32, 64**. Therefore citing it for inclusion of 2, 4, and 8 is accurate; it does not establish that these are uniquely best values for this thesis. [Source](https://doi.org/10.1109/IPTA.2019.8936114).

**[41] TorchVision Contributors — ViT-B/16 Model and Pretrained Weight Documentation.** Real official software documentation, **not a research paper**. Used in shared input preparation. The documented normalization mean **(0.485, 0.456, 0.406)** and standard deviation **(0.229, 0.224, 0.225)** match the thesis. The thesis should distinguish its own image resizing from the documentation's complete weight-specific resize/crop transform, and currently cites this source for normalization. [Official documentation](https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.vit_b_16.html).

**[42] Loshchilov and Hutter — Decoupled Weight Decay Regularization.** Real; ICLR 2019. Used in the optimizer explanation. The distinction between Adam's L2-style regularization and decoupled weight decay/AdamW is directly supported. This does not independently justify a particular thesis learning rate or decay coefficient, and the citation is not presented as doing so. [Conference paper](https://arxiv.org/abs/1711.05101).

**[43] Sarih et al. — Certified Accuracy and Robustness.** Real; *Intelligent Systems with Applications* 27, 200555, 2025. Used for noise-level precedent. The stated sigma values are correct, but the certification/randomized-smoothing context must be described accurately and not treated as validation of the FER severity range. See the recommended wording qualification above. [Source](https://doi.org/10.1016/j.iswa.2025.200555).

**[44] Kumar et al. — Robustness of Facial Expression Recognition Systems in the Presence of Mild and Uniform Blur.** Real; *Multimedia Tools and Applications* 84, 46405–46433, 2025. Used for blur-level precedent. Table 9 supports the numerical values. Its Gaussian turbulence-blur model and 200 × 200 faces require the qualification described above. This is not a direct comparison with the thesis's 48 × 48 Gaussian-blur severity. [Source](https://doi.org/10.1007/s11042-025-20993-x).

**[45] Baidya et al. — Combining Different V1 Brain Model Variants to Improve Robustness to Image Corruptions in CNNs.** Real; NeurIPS 2021 SVRHM workshop, arXiv:2110.10645. The local paper explicitly identifies the workshop. Currently bibliography-only through `\nocite{baidya2021combining}` in `results.tex:601`; there is no visible thesis claim to validate against it. The old teacher-versus-student discussion is not silently assumed to remain. Retain unless the user separately requests removal or a new citation. [Source](https://arxiv.org/abs/2110.10645).

**[46] Lo et al. — Modeling Uncertainty for Low-Resolution Facial Expression Recognition.** Real; *IEEE Transactions on Affective Computing* 15(1), 198–209, 2024; DOI registered with 2023. Used in the low-resolution results interpretation. The abstract and method support the discussion of ambiguity from poor image resolution and expression-label uncertainty. The report does not present it as proof of the mechanism behind its own KD gains. [Source](https://doi.org/10.1109/TAFFC.2023.3264719).

**[47] Selvaraju et al. — Grad-CAM.** Real; ICCV 2017, 618–626. Used in Section 5.6 to introduce and explain the visualizations. The class-score gradients, spatial averaging into channel weights, weighted feature-map combination, and ReLU agree with the method. Using a pre-softmax class score and the final convolutional layer is supported. The source supports coarse class-related localization, not a causal account of how KD changed training. The report retains that limitation. [Author paper](https://arxiv.org/abs/1610.02391), [publication DOI](https://doi.org/10.1109/ICCV.2017.74).

**[48] Zeiler and Fergus — Visualizing and Understanding Convolutional Networks.** Real; ECCV 2014, LNCS 8689, 818–833. Used at the end of Section 5.6.4 to propose occlusion sensitivity as future work. Section 4.2 and Figure 7 cover image regions and measure changes in classification probability. This supports the suggested class-score sensitivity test, but not a claim that it alone explains training-induced filter changes. The current text uses it appropriately. [Source](https://arxiv.org/abs/1311.2901), [publication DOI](https://doi.org/10.1007/978-3-319-10590-1_53).

## Scope of changes and reproducibility

- Changed report source: only the heading in `contents/global/ai_declaration.tex`, from “Declaration of AI Use” to “Declaration”. The declaration body is unchanged.
- Updated the supporting navigation-check script to recognize the renamed heading. Rebuilt `main.pdf`; the declaration is report page 95 / physical PDF page 109, and the contents points to it correctly.
- No proposed reference correction in this audit has yet been applied. No paper was removed.
- Backup: `writeup_backups/main_iteration93_before.pdf` and the corresponding declaration-source backup.
- Audited output SHA-256: `cc7e9b3e7958c7420048e0cb9d2191ab7129f7936eee9b209cff0bbdd67baf01`.
- Reproducible structural check: `audit_citation_integrity.py`. Full citation occurrence snapshot: `citation_inventory.json`.
- Supporting primary-paper text and registered metadata are cached under `tmp/pdfs/iteration93_reference_evidence`. Temporary server failures were not interpreted as evidence that a paper was fake; primary alternatives were used. The special access limitation for [35] is stated in its entry.

**Bottom line:** the bibliography is not a collection of hallucinated papers. It contains real works and mostly supported uses, but the DOI/year errors and the identified wording qualifications should be corrected before calling it fully checked and finalized.
