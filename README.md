# Weakly Supervised Learning for Facial Affective Behavior Analysis: A Review

[**Explore 110 papers**](https://praveena2j.github.io/weak-supervision/#library) · [Compare benchmarks](https://praveena2j.github.io/weak-supervision/#benchmarks) · [One-page field guide](guide/field-guide.pdf) · [AU tutorial](guide/action-units.md)

A companion bibliography and practical reading guide for researchers working with **coarse, incomplete, noisy, or indirect annotations** for facial expression recognition, facial action unit (AU) analysis, and intensity estimation.

**Companion to the published survey**

R. Gnana Praveen, Patrick Cardinal, and Eric Granger. *Weakly Supervised Learning for Facial Affective Behavior Analysis: A Review.* **IEEE Transactions on Affective Computing**, vol. 17, no. 2, pp. 1521–1543, 2026.

[Published paper](https://doi.org/10.1109/TAFFC.2026.3677128) · [Open-access preprint](https://arxiv.org/abs/2101.09858) · [Read in HTML](https://arxiv.org/html/2101.09858v7) · [BibTeX](survey.bib) · [RIS](survey.ris) · [Citation](#citation)

**14 December 2026** · 110 papers, including 16 from 2026. The index includes training and evaluation notes for all 110 papers and 19 implementation links. [Browse the 2026 additions](https://praveena2j.github.io/weak-supervision/?year=2026#library).

[Paper index (CSV)](data/methods.csv) · [JSON](data/methods.json) · [Benchmark data](data/benchmarks.csv) · [Fields and sources](data/README.md)

[![Four forms of weak supervision with example tasks, from clip labels to proxy signals](guide/taxonomy.svg)](https://praveena2j.github.io/weak-supervision/)

## Research tools

[Find a baseline](https://praveena2j.github.io/weak-supervision/#tools) · [Compare datasets](https://praveena2j.github.io/weak-supervision/#dataset-comparison) · [Check a pair of results](https://praveena2j.github.io/weak-supervision/#protocol-check) · [Watch the three-minute walkthrough](https://praveena2j.github.io/weak-supervision/#walkthrough) · [YouTube](https://youtu.be/QYRzg2wHRVs)

Which approach fits a 2% label budget on DISFA? Compare sparse keyframes for detection with random frames for intensity estimation. Select papers across multiple filters to download BibTeX, or export a LaTeX table for records with matching protocols. [All study references](data/studies.bib) and the [survey citation](survey.bib) are available separately.

**Reading guides** · [Facial expressions](https://praveena2j.github.io/weak-supervision/facial-expression-recognition/) · [Action units](https://praveena2j.github.io/weak-supervision/action-unit-detection/) · [Noisy labels](https://praveena2j.github.io/weak-supervision/noisy-labels/) · [Pain estimation](https://praveena2j.github.io/weak-supervision/pain-estimation/) · [Datasets](https://praveena2j.github.io/weak-supervision/datasets/) · [Benchmarks](https://praveena2j.github.io/weak-supervision/benchmarks/) · [Recent advances](https://praveena2j.github.io/weak-supervision/recent-advances/)

**Hugging Face reading lists** · [Overview](https://huggingface.co/collections/praveena2j/weakly-supervised-facial-behavior-analysis) · [Noisy labels](https://huggingface.co/collections/praveena2j/facial-expression-recognition-with-noisy-labels) · [Action units](https://huggingface.co/collections/praveena2j/semi-supervised-facial-action-unit-detection) · [Pain](https://huggingface.co/collections/praveena2j/weakly-supervised-pain-estimation)

## Contents

- [Start here](#start-here)
- [Taxonomy: identify your supervision setting](#taxonomy)
- [Classification papers](#classification)
- [Regression and intensity estimation papers](#regression)
- [Datasets and annotation sources](#datasets)
- [Comparing methods](#comparing-methods)
- [Research questions](#research-questions)
- [Citation](#citation)
- [Contributing](#contributing)
- [Version and coverage](#version-and-coverage)

<a id="start-here"></a>

## Start here

| What do you want to do? | Browse a filtered selection |
| --- | --- |
| Recognize expressions with limited annotations | [Semi-supervised facial expression recognition](https://praveena2j.github.io/weak-supervision/?task=Expression&setting=incomplete#library) |
| Learn from unreliable expression labels | [Noisy labels and ambiguous annotations](https://praveena2j.github.io/weak-supervision/?task=Expression&setting=inaccurate#library) |
| Detect facial action units when only a few frames are labelled | [AU detection with incomplete labels](https://praveena2j.github.io/weak-supervision/?task=AU&setting=incomplete&family=classification#library) |
| Evaluate language and foundation models | [Vision-language and other proxy signals](https://praveena2j.github.io/weak-supervision/?setting=indirect#library) |
| Estimate pain intensity from a single label per clip | [Weakly supervised pain assessment](https://praveena2j.github.io/weak-supervision/?task=Pain&family=regression#library) |

1. **Choose your prediction task:** expression category, AU occurrence, or expression/AU intensity.
2. **Identify the annotations you can actually use during training:** the taxonomy below separates their granularity, availability, reliability, and relationship to the target task.
3. **Browse the matching paper section**, then check its datasets, label budget, and evaluation protocol before choosing a baseline.

For a first reading, start with Section III of the survey for the taxonomy, Section IV for classification, Section V for regression, and Section VI for research opportunities.

**Scope:** This bibliography focuses on methods that use weak annotations. Self-supervised pretraining is relevant when it supports such a setting; purely self-supervised methods without external supervision are outside the survey's scope. The repository provides literature and resource links; implementations are linked in the paper tables.

<a id="taxonomy"></a>

## Taxonomy: identify your supervision setting

The survey organizes methods by **supervision setting × affective task**. These four settings describe the annotations available for each target task.

| Setting | What annotations are available? | Browse |
| :--- | :--- | :--- |
| **Inexact (global)** | Labels are coarser than the desired prediction, such as a video label for frame-level analysis or an image label for spatial localization. | [Classification](#classification-inexact) · [Regression](#regression-inexact) |
| **Incomplete (sparse)** | Only some images, frames, or target AUs are annotated; the remaining labels are missing. | [Classification](#classification-incomplete) · [Regression](#regression-incomplete) |
| **Inaccurate (noisy)** | Labels are available but may be wrong, ambiguous, or inconsistent across annotators. | [Classification](#classification-inaccurate) |
| **Indirect (proxy)** | A related signal supplies supervision, such as expression labels for AU recognition or language for facial behavior learning. | [Classification](#classification-indirect) |

**Settings can overlap.** For example, AU learning may combine partial AU annotations with expression labels. A text-supervised pretraining stage may also be followed by supervised fine-tuning. Check the supervision used at each stage and the target prediction being evaluated.

The regression bibliography below is organized into the inexact and incomplete settings reviewed in Section V. The four-category taxonomy also helps formulate questions about noisy and proxy supervision for intensity estimation.

<a id="classification"></a>

## Classification papers

Expression recognition predicts categories; AU recognition predicts the presence of facial muscle actions. The retained pain-classification entries use discrete pain labels.

**Table conventions:** `—` means that a code link has not been recorded here. It does not establish whether an implementation exists. Rows are grouped for navigation; publication order does not indicate performance.

<a id="classification-inexact"></a>

### Inexact annotations

Start here for multiple instance learning (MIL), temporal localization from sequence labels, or AU region discovery from image-level labels. Record the relationship between the training label and the output you need: a video-level classification result alone does not establish frame-level localization quality.

| Paper | Venue | Year | Code | Task |
| :--- | :--- | :---: | :---: | :--- |
| [Disagreement Matters: Exploring Internal Diversification for Redundant Attention in Generic Facial Action Analysis](https://doi.org/10.1109/TAFFC.2023.3286838) | IEEE TAFFC | 2024 | — | AU |
| [Learning Pain from Action Unit Combinations: A Weakly Supervised Approach via Multiple Instance Learning](https://ieeexplore.ieee.org/document/8887215) | IEEE TAFFC | 2022 | — | Pain |
| [Facial Action Unit Detection Using Attention and Relation Learning](https://doi.org/10.1109/TAFFC.2019.2948635) | IEEE TAFFC | 2022 | — | AU |
| [Lomo: Latent ordinal model for facial analysis in videos](https://ieeexplore.ieee.org/document/7780971) | CVPR | 2016 | — | Expression |
| [Identifying user-specific facial affects from spontaneous expressions with minimal annotation](https://ieeexplore.ieee.org/abstract/document/7308029) | IEEE TAFFC | 2016 | — | Expression |
| [Multi-instance Hidden Markov Model for facial expression recognition](https://ieeexplore.ieee.org/document/7163116) | FG | 2015 | — | Expression |
| [Regularized Multi-Concept MIL for weakly-supervised facial behavior categorization](https://www.bmva-archive.org.uk/bmvc/2014/papers/paper003/index.html) | BMVC | 2014 | — | Expression |
| [Weakly supervised pain localization using multiple instance learning](https://ieeexplore.ieee.org/document/6553762) | FG | 2013 | — | Pain |

<a id="classification-incomplete"></a>

### Incomplete annotations

Start here for semi-supervised expression recognition and AU learning with missing labels. When selecting a baseline, distinguish a small fully labelled subset from samples with only some AUs labelled; these are different annotation budgets.

| Paper | Venue | Year | Code | Task |
| :--- | :--- | :---: | :---: | :--- |
| [An Enhanced Adaptive Confidence Margin for Semi-Supervised Facial Expression Recognition](https://doi.org/10.1109/tpami.2025.3612953) | IEEE TPAMI | 2026 | — | Expression |
| [A Shared Latent for Partially-Labeled Multi-Task Facial Affect Recognition](https://arxiv.org/abs/2607.16285) | arXiv | 2026 | — | Expression / AU |
| [Semi-Supervised Facial Expression Recognition based on Dynamic Threshold and Negative Learning](https://arxiv.org/abs/2601.05556) | arXiv | 2026 | — | Expression |
| [Bridging the gaps: Utilizing unlabeled face recognition datasets to boost semi-supervised facial expression recognition](https://doi.org/10.1016/j.neucom.2026.133796) | Neurocomputing | 2026 | — | Expression |
| [Towards Regularized Mixture of Predictions for Class-Imbalanced Semi-Supervised Facial Expression Recognition (ReMoP)](https://ijcai.org/proceedings/2025/154) | IJCAI | 2025 | [GitHub](https://github.com/hangyu94/ReMoP) | Expression |
| [DDL: Dynamic Direction Learning for Semi-Supervised Facial Expression Recognition](https://doi.org/10.1109/TAFFC.2025.3558884) | IEEE TAFFC | 2025 | — | Expression |
| [Exploring the Boundaries of Semi-Supervised Facial Expression Recognition Using In-Distribution, Out-of-Distribution, and Unconstrained Data](https://doi.org/10.1109/taffc.2024.3424882) | IEEE TAFFC | 2025 | — | Expression |
| [Exploring Facial Expression Recognition through Semi-Supervised Pre-training and Temporal Modeling](https://doi.org/10.1109/cvprw63382.2024.00492) | CVPRW | 2024 | — | Expression |
| [RMFER: Semi-supervised Contrastive Learning for Facial Expression Recognition with Reaction Mashup Video](https://doi.org/10.1109/wacv57701.2024.00581) | WACV | 2024 | [GitHub](https://github.com/yunseongcho/RMFER) | Expression |
| [Boosting Facial Expression Recognition by A Semi-Supervised Progressive Teacher](https://ieeexplore.ieee.org/abstract/document/9629313) | IEEE TAFFC | 2023 | — | Expression |
| [Rethinking Pseudo-Labeling for Semi-Supervised Facial Expression Recognition With Contrastive Self-Supervised Learning](https://ieeexplore.ieee.org/abstract/document/10121455) | IEEE Access | 2023 | — | Expression |
| [Knowledge-Spreader: Learning Semi-Supervised Facial Action Dynamics by Consistifying Knowledge Granularity](https://openaccess.thecvf.com/content/ICCV2023/papers/Li_Knowledge-Spreader_Learning_Semi-Supervised_Facial_Action_Dynamics_by_Consistifying_Knowledge_Granularity_ICCV_2023_paper.pdf) | ICCV | 2023 | — | AU |
| [Weakly Supervised Regional and Temporal Learning for Facial Action Unit Recognition](https://arxiv.org/abs/2204.00379) | IEEE TMM | 2023 | — | AU |
| [Exploring Large-scale Unlabeled Faces to Enhance Facial Expression Recognition](https://doi.org/10.1109/cvprw59228.2023.00616) | CVPRW | 2023 | — | Expression |
| [LION: Label Disambiguation for Semi-supervised Facial Expression Recognition with Progressive Negative Learning](https://doi.org/10.24963/ijcai.2023/78) | IJCAI | 2023 | — | Expression |
| [Semi-Supervised Facial Expression Recognition by Exploring False Pseudo-Labels](https://doi.org/10.1109/icme55011.2023.00048) | ICME | 2023 | — | Expression |
| [Semi-Supervised Contrastive Learning with Soft Mask Attention for Facial Action Unit Detection](https://doi.org/10.1109/icassp49357.2023.10095708) | ICASSP | 2023 | — | AU |
| [Towards Semi-Supervised Deep Facial Expression Recognition With an Adaptive Confidence Margin](https://ieeexplore.ieee.org/document/9880204) | CVPR | 2022 | [GitHub](https://github.com/hangyu94/Ada-CM) | Expression |
| [Margin-Mix: Semi–Supervised Learning for Face Expression Recognition](https://link.springer.com/chapter/10.1007/978-3-030-58592-1_1) | ECCV | 2020 | — | Expression |
| [A Weakly Supervised learning technique for classifying facial expressions](https://www.sciencedirect.com/science/article/abs/pii/S0167865518304161) | PRL | 2019 | — | Expression |
| [Semi-supervised facial expression recognition using reduced spatial features and Deep Belief Networks](https://www.sciencedirect.com/science/article/abs/pii/S0925231219311579) | Neurocomputing | 2019 | — | Expression |
| [Handling missing labels and class imbalance challenges simultaneously for facial action unit recognition](https://link.springer.com/article/10.1007/s11042-018-6836-1) | MTA | 2019 | — | AU |
| [Dual Semi-Supervised Learning for Facial Action Unit Recognition](https://ojs.aaai.org/index.php/AAAI/article/view/4909) | AAAI | 2019 | — | AU |
| [Multi-label Co-regularization for Semi-supervised Facial Action Unit Recognition](https://proceedings.neurips.cc/paper_files/paper/2019/hash/cf67355a3333e6e143439161adc2d82e-Abstract.html) | NeurIPS | 2019 | [GitHub](https://github.com/nxsEdson/MLCR) | AU |
| [Expression-assisted facial action unit recognition under incomplete AU annotation](https://www.sciencedirect.com/science/article/abs/pii/S0031320316301765) | PR | 2017 | — | AU |
| [Deep Facial Action Unit Recognition From Partially Labeled Data](https://openaccess.thecvf.com/content_iccv_2017/html/Wu_Deep_Facial_Action_ICCV_2017_paper.html) | ICCV | 2017 | — | AU |
| [Facial action unit recognition under incomplete data based on multi-label learning with missing labels](https://www.sciencedirect.com/science/article/abs/pii/S0031320316301583) | PR | 2016 | — | AU |
| [Exploiting Sparsity and Co-occurrence Structure for Action Unit Recognition](https://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=7163081) | FG | 2015 | — | AU |
| [Multi-label learning with missing labels for image annotation and facial action unit recognition](https://www.sciencedirect.com/science/article/abs/pii/S0031320315000412) | PR | 2015 | — | AU |

<a id="classification-inaccurate"></a>

### Inaccurate annotations

Start here for learning with noisy labels, uncertain examples, annotator disagreement, or label distributions. When comparing results, state whether the noise is naturally occurring or artificially introduced.

| Paper | Venue | Year | Code | Task |
| :--- | :--- | :---: | :---: | :--- |
| [PEGCL: Pseudo-Entropy Guided Complementary Learning for Robust Facial Expression Recognition Under Label Noise](https://doi.org/10.1109/tmm.2026.3672285) | IEEE TMM | 2026 | — | Expression |
| [A Dual-Branch Heterogeneous Network Approach for Facial Expression Recognition with Noisy Labels](https://doi.org/10.1109/smc63593.2026.11788932) | IEEE SMC | 2026 | — | Expression |
| [PCD-Net: prior-context collaborative learning for robust facial expression recognition under noisy labels](https://doi.org/10.1038/s41598-026-71490-6) | Scientific Reports | 2026 | — | Expression |
| [TRUEFER: Teacher-Guided Robust Uncertainty Estimation for Facial Expression Recognition](https://doi.org/10.1109/acii71584.2026.11799224) | ACII | 2026 | — | Expression |
| [Frequency-Guided Expert Modulation for Noisy-Label Facial Expression Recognition](https://doi.org/10.3390/jimaging12080350) | Journal of Imaging | 2026 | — | Expression |
| [Label Distribution Learning for Facial Expression Recognition Based on Multi-Granularity Perception](https://doi.org/10.1109/taffc.2026.3683177) | IEEE TAFFC | 2026 | — | Expression |
| [Dynamic Label Noise Suppression with Optimal Teacher Pool for Facial Expression Recognition](https://openaccess.thecvf.com/content/CVPR2026/papers/Yang_Dynamic_Label_Noise_Suppression_with_Optimal_Teacher_Pool_for_Facial_CVPR_2026_paper.pdf) | CVPR | 2026 | — | Expression |
| [ReSup: Reliable Label Noise Suppression for Facial Expression Recognition](https://doi.org/10.1109/taffc.2025.3549017) | IEEE TAFFC | 2025 | — | Expression |
| [Navigating Label Ambiguity for Facial Expression Recognition in the Wild](https://doi.org/10.1609/aaai.v39i4.32476) | AAAI | 2025 | — | Expression |
| [Label distribution learning for compound facial expression recognition in‐the‐wild: A comparative study](https://doi.org/10.1111/exsy.13724) | Expert Systems | 2025 | — | Expression |
| [Mining label-free consistency regularization for noisy facial expression recognition](https://doi.org/10.1007/s40747-024-01722-7) | Complex & Intelligent Systems | 2025 | — | Expression |
| [V-NAW: Video-Based Noise-Aware Adaptive Weighting for Facial Expression Recognition](https://doi.org/10.1109/cvprw67362.2025.00561) | CVPRW | 2025 | — | Expression |
| [Facial Expression Recognition With Label-Noisy Under Dual-Branch Noise Extraction and Suppression](https://doi.org/10.1109/taffc.2024.3519359) | IEEE TAFFC | 2025 | — | Expression |
| [Diving Into Sample Selection for Facial Expression Recognition With Noisy Annotations](https://doi.org/10.1109/tbiom.2024.3435498) | IEEE TBIOM | 2025 | — | Expression |
| [Uncertain Facial Expression Recognition via Multi-Task Assisted Correction](https://doi.org/10.1109/tmm.2023.3301209) | IEEE TMM | 2024 | — | Expression |
| [Transformer-Augmented Network With Online Label Correction for Facial Expression Recognition](https://doi.org/10.1109/taffc.2023.3285231) | IEEE TAFFC | 2024 | — | Expression |
| [SNEFER: Stopping the Negative Effect of Noisy Labels Adaptively in Facial Expression Recognition](https://doi.org/10.1109/jsen.2024.3389674) | IEEE Sensors Journal | 2024 | — | Expression |
| [Focusing on All Refined Attention Regions for Noisy Label Facial Expression Recognition](https://doi.org/10.1109/icme57554.2024.10688109) | ICME | 2024 | — | Expression |
| [ReCoT: Regularized Co-Training for Facial Action Unit Recognition with Noisy Labels](https://papers.bmvc2023.cvml.group/0102.pdf) | BMVC | 2023 | — | AU |
| [Uncertainty-aware Label Distribution Learning for Facial Expression Recognition](https://doi.org/10.1109/wacv56688.2023.00603) | WACV | 2023 | [GitHub](https://github.com/minhnhatvt/label-distribution-learning-fer-tf) | Expression |
| [LA-Net: Landmark-Aware Learning for Reliable Facial Expression Recognition under Label Noise](https://doi.org/10.1109/iccv51070.2023.01892) | ICCV | 2023 | — | Expression |
| [TP-FER: An Effective Three-phase Noise-tolerant Recognizer for Facial Expression Recognition](https://doi.org/10.1145/3570329) | ACM TOMM | 2023 | — | Expression |
| [Large-Scale Facial Expression Recognition Using Dual-Domain Affect Fusion for Noisy Labels](https://doi.org/10.1109/cvprw59228.2023.00603) | CVPRW | 2023 | — | Expression |
| [Teaching with Soft Label Smoothing for Mitigating Noisy Labels in Facial Expressions](https://www.ecva.net/papers/eccv_2022/papers_ECCV/html/2267_ECCV_2022_paper.php) | ECCV | 2022 | [GitHub](https://github.com/toharl/soft) | Expression |
| [Self-Paced Label Distribution Learning for In-The-Wild Facial Expression Recognition](https://dl.acm.org/doi/abs/10.1145/3503161.3547960) | ACM MM | 2022 | — | Expression |
| [MAN: Mining Ambiguity and Noise for Facial Expression Recognition in the Wild](https://www.sciencedirect.com/science/article/abs/pii/S0167865522003105) | PRL | 2022 | — | Expression |
| [Learn from All: Erasing Attention Consistency for Noisy Label Facial Expression Recognition](https://link.springer.com/chapter/10.1007/978-3-031-19809-0_24) | ECCV | 2022 | [GitHub](https://github.com/zyh-uaiaaaa/Erasing-Attention-Consistency) | Expression |
| [Relative Uncertainty Learning for Facial Expression Recognition](https://proceedings.neurips.cc/paper/2021/hash/9332c513ef44b682e9347822c2e457ac-Abstract.html) | NeurIPS | 2021 | [GitHub](https://github.com/zyh-uaiaaaa/Relative-Uncertainty-Learning) | Expression |
| [Dive Into Ambiguity: Latent Distribution Mining and Pairwise Uncertainty Estimation for Facial Expression Recognition](https://openaccess.thecvf.com/content/CVPR2021/html/She_Dive_Into_Ambiguity_Latent_Distribution_Mining_and_Pairwise_Uncertainty_Estimation_CVPR_2021_paper.html) | CVPR | 2021 | — | Expression |
| [Suppressing Uncertainties for Large-Scale Facial Expression Recognition](https://openaccess.thecvf.com/content_CVPR_2020/html/Wang_Suppressing_Uncertainties_for_Large-Scale_Facial_Expression_Recognition_CVPR_2020_paper.html) | CVPR | 2020 | [GitHub](https://github.com/kaiwang960112/Self-Cure-Network) | Expression |
| [Facial Expression Recognition with Inconsistently Annotated Datasets](https://openaccess.thecvf.com/content_ECCV_2018/html/Jiabei_Zeng_Facial_Expression_Recognition_ECCV_2018_paper.html) | ECCV | 2018 | — | Expression |
| [Learning Facial Action Units From Web Images With Scalable Weakly Supervised Clustering](https://openaccess.thecvf.com/content_cvpr_2018/html/Zhao_Learning_Facial_Action_CVPR_2018_paper.html) | CVPR | 2018 | [GitHub](https://github.com/zkl20061823/WSC) | AU |
| [Reliable Crowdsourcing and Deep Locality-Preserving Learning for Expression Recognition in the Wild](https://openaccess.thecvf.com/content_cvpr_2017/html/Li_Reliable_Crowdsourcing_and_CVPR_2017_paper.html) | CVPR | 2017 | — | Expression |
| [Recognition of Action Units in the Wild with Deep Nets and a New Global-Local Loss](https://ieeexplore.ieee.org/document/8237690) | ICCV | 2017 | — | AU |
| [Training deep networks for facial expression recognition with crowd-sourced label distribution](https://dl.acm.org/doi/abs/10.1145/2993148.2993165) | ACM ICMI | 2016 | — | Expression |

<a id="classification-indirect"></a>

### Indirect annotations

Start here when supervision comes from another task or modality. The AU entries below transfer information from expression labels or related priors; the language-based entries provide examples of dialogue, caption, description, and LLM-derived supervision. Read each paper's training and evaluation stages to distinguish representation learning, fine-tuning, linear probing, and zero-shot evaluation.

| Paper | Venue | Year | Code | Task |
| :--- | :--- | :---: | :---: | :--- |
| [PE-CLIP: A Parameter-Efficient Fine-Tuning of Vision Language Models for Dynamic Facial Expression Recognition](https://doi.org/10.1145/3786789) | ACM TOMM | 2026 | — | Expression |
| [Hierarchical Vision-Language Interaction for Facial Action Unit Detection](https://doi.org/10.1109/taffc.2026.3665903) | IEEE TAFFC | 2026 | — | AU |
| [LaCoVL-FER: Landmark-Guided Contrastive Learning Network with Vision-Language Enhancement for Facial Expression Recognition](https://arxiv.org/abs/2605.19821) | arXiv | 2026 | — | Expression |
| [HS-CLIP: Hierarchy-aligned Stage-wise CLIP Adaptation for Dynamic Facial Expression Recognition](https://doi.org/10.1145/3767308.3835444) | ACM MM | 2026 | — | Expression |
| [Multi-Granularity Facial Emotional Representation With Unlabeled Data and Textual Supervision](https://doi.org/10.1109/tip.2026.3675883) | IEEE TIP | 2026 | — | Expression / AU |
| [Enhancing Zero-Shot Facial Expression Recognition by LLM Knowledge Transfer (Exp-CLIP)](https://arxiv.org/abs/2405.19100) | WACV | 2025 | [GitHub](https://github.com/zengqunzhao/Exp-CLIP) | Expression |
| [Multimodal Prompt Alignment for Facial Expression Recognition](https://doi.org/10.1109/iccv51701.2025.01169) | ICCV | 2025 | — | Expression |
| [Knowledge-Enhanced Facial Expression Recognition With Emotional-to-Neutral Transformation](https://doi.org/10.1109/tmm.2025.3604916) | IEEE TMM | 2025 | [GitHub](https://github.com/hangyu94/KE2NT) | Expression |
| [Behavior-prompted Learning with Tree Attention for Advanced Facial Action Unit Detection](https://doi.org/10.1109/ijcnn64981.2025.11228100) | IJCNN | 2025 | — | AU |
| [EmoCLIP: A Vision-Language Method for Zero-Shot Video Facial Expression Recognition](https://arxiv.org/abs/2310.16640) | FG | 2024 | [GitHub](https://github.com/NickyFot/EmoCLIP) | Expression |
| [CLIPER: A Unified Vision-Language Framework for In-the-Wild Facial Expression Recognition](https://doi.org/10.1109/icme57554.2024.10687508) | ICME | 2024 | [GitHub](https://github.com/muse1998/CLIPER) | Expression |
| [FineCLIPER: Multi-modal Fine-grained CLIP for Dynamic Facial Expression Recognition with AdaptERs](https://doi.org/10.1145/3664647.3680827) | ACM MM | 2024 | — | Expression |
| [CEPrompt: Cross-Modal Emotion-Aware Prompting for Facial Expression Recognition](https://doi.org/10.1109/tcsvt.2024.3424777) | IEEE TCSVT | 2024 | [GitHub](https://github.com/HaoliangZhou/CEPrompt) | Expression |
| [Open-Set Video-based Facial Expression Recognition with Human Expression-sensitive Prompting](https://doi.org/10.1145/3664647.3681583) | ACM MM | 2024 | [GitHub](https://github.com/cosinehuang/HESP) | Expression |
| [Domain Knowledge Enhanced Vision-Language Pretrained Model for Dynamic Facial Expression Recognition](https://doi.org/10.1145/3664647.3681708) | ACM MM | 2024 | [GitHub](https://github.com/liliupeng28/DK-CLIP) | Expression |
| [Towards End-to-End Explainable Facial Action Unit Recognition via Vision-Language Joint Learning](https://doi.org/10.1145/3664647.3681443) | ACM MM | 2024 | — | AU |
| [Facial Action Unit Detection with the Semantic Prompt](https://doi.org/10.1109/icme57554.2024.10687446) | ICME | 2024 | — | AU |
| [Learning Emotion Representations from Verbal and Nonverbal Communication (EmotionCLIP)](https://arxiv.org/abs/2305.13500) | CVPR | 2023 | [GitHub](https://github.com/Xeaver/EmotionCLIP) | Expression |
| [Weakly-Supervised Text-Driven Contrastive Learning for Facial Behavior Understanding (CLEF)](https://arxiv.org/abs/2304.00058) | ICCV | 2023 | — | Expression / AU |
| [Exploring Domain Knowledge for Facial Expression-Assisted Action Unit Activation Recognition](https://ieeexplore.ieee.org/abstract/document/8329513) | IEEE TAFFC | 2020 | — | AU |
| [Weakly supervised facial action unit recognition through adversarial training](https://ieeexplore.ieee.org/document/8578331) | CVPR | 2018 | — | AU |
| [Weakly Supervised Facial Action Unit Recognition With Domain Knowledge](https://ieeexplore.ieee.org/abstract/document/8472814) | IEEE TCYB | 2018 | — | AU |
| [Classifier Learning With Prior Probabilities for Facial Action Unit Recognition](https://openaccess.thecvf.com/content_cvpr_2018/html/Zhang_Classifier_Learning_With_CVPR_2018_paper.html) | CVPR | 2018 | — | AU |
| [From Emotions to Action Units with Hidden and Semi-Hidden-Task Learning](https://ieeexplore.ieee.org/document/7410779) | ICCV | 2015 | — | AU |

The expression-to-AU papers previously grouped under inexact supervision are placed here to match Section IV-D of the updated survey. Methods using both expression labels and partial AU labels may also be relevant to [incomplete supervision](#classification-incomplete).

<a id="regression"></a>

## Regression and intensity estimation papers

Use this section when the output is a graded intensity or a continuous score. Record the scale and whether targets are ordinal levels, frame-level trajectories, or sequence-level summaries.

<a id="regression-inexact"></a>

### Inexact annotations

These papers connect sequence-level or other coarse annotations with finer predictions. Check how each sequence label is defined, how instances are aggregated, and which annotations are available for evaluation.

| Paper | Venue | Year | Code | Task |
| :--- | :--- | :---: | :---: | :--- |
| [Deep domain adaptation with ordinal regression for pain assessment using weakly-labeled videos](https://www.sciencedirect.com/science/article/abs/pii/S026288562100072X) | IVC | 2021 | [GitHub](https://github.com/praveena2j/WSDAOR) | Pain |
| [Deep Weakly Supervised Domain Adaptation for Pain Localization in Videos](https://ieeexplore.ieee.org/abstract/document/9320216) | FG | 2020 | — | Pain |
| [Deep Recurrent Multi-instance Learning with Spatio-temporal Features for Engagement Intensity Prediction](https://dl.acm.org/doi/abs/10.1145/3242969.3264981) | ACM ICMI | 2018 | — | Expression |
| [Multi-Instance Dynamic Ordinal Random Fields for Weakly Supervised Facial Behavior Analysis](https://ieeexplore.ieee.org/abstract/document/8347018) | TIP | 2018 | — | AU |
| [Bilateral Ordinal Relevance Multi-Instance Regression for Facial Action Unit Intensity Estimation](https://openaccess.thecvf.com/content_cvpr_2018/html/Zhang_Bilateral_Ordinal_Relevance_CVPR_2018_paper.html) | CVPR | 2018 | — | AU |
| [Multi-Instance Dynamic Ordinal Random Fields for Weakly-Supervised Pain Intensity Estimation](https://link.springer.com/chapter/10.1007/978-3-319-54184-6_11) | ACCV | 2016 | — | Pain |

<a id="regression-incomplete"></a>

### Incomplete annotations

These papers use partial intensity annotations. A protocol based on selected peak/valley frames should be distinguished from one using randomly sampled frames, even when their annotation percentages are similar.

| Paper | Venue | Year | Code | Task |
| :--- | :--- | :---: | :---: | :--- |
| [Trend-Aware Supervision: On Learning Invariance for Semi-supervised Facial Action Unit Intensity Estimation](https://doi.org/10.1609/aaai.v38i1.27803) | AAAI | 2024 | — | AU |
| [Deep Facial Action Unit Recognition and Intensity Estimation from Partially Labelled Data](https://ieeexplore.ieee.org/document/8705351) | IEEE TAFFC | 2021 | — | AU |
| [Semi-supervised Facial Action Unit Intensity Estimation with Contrastive Learning](https://openaccess.thecvf.com/content/ACCV2020/papers/Sanchez_Semi-supervised_Facial_Action_Unit_Intensity_Estimation_with_Contrastive_Learning_ACCV_2020_paper.pdf) | ACCV | 2020 | — | AU |
| [Joint Representation and Estimator Learning for Facial Action Unit Intensity Estimation](https://openaccess.thecvf.com/content_CVPR_2019/html/Zhang_Joint_Representation_and_Estimator_Learning_for_Facial_Action_Unit_Intensity_CVPR_2019_paper.html) | CVPR | 2019 | — | AU |
| [Context-Aware Feature and Label Fusion for Facial Action Unit Intensity Estimation With Partially Labeled Data](https://openaccess.thecvf.com/content_ICCV_2019/html/Zhang_Context-Aware_Feature_and_Label_Fusion_for_Facial_Action_Unit_Intensity_ICCV_2019_paper.html) | ICCV | 2019 | — | AU |
| [Semi-Supervised Deep Neural Network for Joint Intensity Estimation of Multiple Facial Action Units](https://ieeexplore.ieee.org/abstract/document/8867879) | IEEE Access | 2019 | — | AU |
| [Weakly-Supervised Deep Convolutional Neural Network Learning for Facial Action Unit Intensity Estimation](https://openaccess.thecvf.com/content_cvpr_2018/html/Zhang_Weakly-Supervised_Deep_Convolutional_CVPR_2018_paper.html) | CVPR | 2018 | — | AU |
| [Facial Expression Intensity Estimation Using Ordinal Information](https://www.cv-foundation.org/openaccess/content_cvpr_2016/html/Zhao_Facial_Expression_Intensity_CVPR_2016_paper.html) | CVPR | 2016 | — | Expression |

<a id="datasets"></a>

## Datasets and annotation sources

Choose a dataset by the task and annotation type you need. Dataset availability alone does not define a weak-supervision protocol: papers may deliberately hide labels or aggregate them into coarser targets. Follow the linked provider or paper for access information.

| Dataset and source | Relevant annotations or tasks | Detail to record |
| :--- | :--- | :--- |
| [UNBC-McMaster](https://www.jeffcohn.net/resources/) | Pain-related facial behavior and intensity | Pain-label definition, frame/sequence granularity, subject split |
| [DISFA](https://doi.org/10.1109/T-AFFC.2013.4) | AU occurrence and intensity | AU subset, intensity-to-occurrence threshold, annotation mask |
| [BP4D](https://www.jeffcohn.net/resources/) | Spontaneous facial behavior and AU analysis | Dataset version, annotated segments, AU subset, subject split |
| [RAF-DB](https://openaccess.thecvf.com/content_cvpr_2017/html/Li_Reliable_Crowdsourcing_and_CVPR_2017_paper.html) | Facial expression categories | Basic/compound subset and labelled/unlabelled partition |
| [FER+](https://github.com/microsoft/FERPlus) | Multiple annotators' expression labels | Label-distribution handling, class set, aggregation rule |
| [AffectNet](https://arxiv.org/abs/1708.03985) | Expression categories and valence/arousal | Class set, additional-data use, labelled/unlabelled role |
| [MAFW](https://mafw-database.github.io/MAFW/) | Dynamic expressions with textual descriptions | Category set, split, caption use, zero-shot/fine-tuning setup |
| [FERA 2015 partitions](https://www.jeffcohn.net/resources/) | AU occurrence and intensity benchmarks | Official partition, AU subset, intensity protocol |

<a id="comparing-methods"></a>

## Comparing methods

[Compare 24 reported values](https://praveena2j.github.io/weak-supervision/#benchmarks) for BP4D, DISFA, RAF-DB, FER+ and UNBC-McMaster. The [downloadable table](data/benchmarks.csv) links each value to its paper and source table. Use the [AU walkthrough](guide/action-units.md) for a worked example.

| Study and protocol | BP4D detection F1 (%) | DISFA detection F1 (%) |
| --- | ---: | ---: |
| [Knowledge-Spreader](https://openaccess.thecvf.com/content/ICCV2023/papers/Li_Knowledge-Spreader_Learning_Semi-Supervised_Facial_Action_Dynamics_by_Consistifying_Knowledge_Granularity_ICCV_2023_paper.pdf), 2% keyframe labels | 62.5 | 52.8 |
| Knowledge-Spreader, 5% keyframe labels | 63.9 | 56.9 |

These are the original authors’ Table 1 results. Sparse keyframe supervision differs from labelling the entire target training set and adding external unlabelled data.

Use the survey's comparison tables as a starting point, and record the following before comparing reported scores:

- **Task and targets:** expression classes, selected AUs, label thresholds, or intensity scale.
- **Partition:** dataset version, subject identities, folds, and train/validation/test split. Use validation data for model selection and reserve test targets for final evaluation.
- **Annotation budget:** number of labelled samples or AU labels, sampling unit, masking procedure, and random seeds.
- **Additional information:** external datasets, pretrained backbones, proxy labels, captions, and language-model outputs.
- **Evaluation mode:** supervised fine-tuning, linear probing, zero-shot transfer, or cross-dataset testing.
- **Metric:** expression accuracy or recall with its averaging rule; AU F1 with the AU subset and averaging rule; or intensity MAE, PCC, and ICC with the exact definition used.

For a baseline you plan to reuse, also record its code revision, preprocessing, and available checkpoints. Treat scores from different protocols as separate comparisons.

<a id="research-questions"></a>

## Research questions

Possible starting questions for a project or reading group:

- How does performance change when the same annotation budget is spent on more clips, more labelled frames, or more AUs per frame?
- How robust is a method when sparse annotations and naturally noisy labels occur together?
- Does a proxy-supervised representation retain its advantage when the downstream label budget, backbone, and extra data are matched?
- Can an intensity-estimation method transfer across subjects or datasets while preserving the ordering and calibration of predictions?

Use Section VI of the survey for further discussion of few-shot learning, multimodal supervision, fairness, micro-expressions, language models, and unified models.

<a id="citation"></a>

## Citation

If the survey's taxonomy, analysis, or companion bibliography is useful for your research, please cite the published paper. Cite the original method and dataset papers when using their contributions.

```bibtex
@article{praveen2026weakly,
  author  = {Praveen, R. Gnana and Cardinal, Patrick and Granger, Eric},
  title   = {Weakly Supervised Learning for Facial Affective Behavior Analysis: A Review},
  journal = {IEEE Transactions on Affective Computing},
  year    = {2026},
  volume  = {17},
  number  = {2},
  pages   = {1521--1543},
  doi     = {10.1109/TAFFC.2026.3677128},
  url     = {https://doi.org/10.1109/TAFFC.2026.3677128}
}
```

The open-access manuscript remains available as [arXiv:2101.09858](https://arxiv.org/abs/2101.09858). Publication details are also listed in the [ÉTS institutional record](https://espace2.etsmtl.ca/id/eprint/33679/).

<a id="contributing"></a>

## Contributing

Suggestions for relevant papers, implementations, dataset links, and corrections are welcome. [Open an issue](https://github.com/praveena2j/awesome-Weakly-Supervised-Facial-Behavior-Analysis/issues/new), [submit a pull request](https://github.com/praveena2j/awesome-Weakly-Supervised-Facial-Behavior-Analysis/compare), or [email R. Gnana Praveen](mailto:praveenrgp1988@gmail.com).

For a paper suggestion, include:

- Title, venue/year, and a stable paper link.
- Target task and proposed supervision category, with a brief explanation.
- An implementation link when available, identifying whether it is official or a reproduction.
- For a correction, the affected entry and a source supporting the change.

Copy this row into the relevant table:

```markdown
| [Paper title](PAPER_URL) | Venue | Year | — | Expression / AU / Pain |
```

Replace `—` with a linked implementation when available.

<a id="version-and-coverage"></a>

## Version and coverage

The [March 2026 manuscript](https://arxiv.org/abs/2101.09858v7) defines the taxonomy. This selective companion index also covers later work through December 2026. New additions include semi-supervised expression recognition, learning with label noise, vision-language models, AU intensity prediction and partially annotated multi-task data. These additions extend the bibliography beyond the published review.

A paper may span multiple tasks or signals. Vision-language entries describe the use of a proxy signal and may require fully labelled downstream training. Entries marked arXiv are indexed as preprints. The index does not claim exhaustive coverage.

See [data and build instructions](data/README.md) for validation, curation and publishing details.
