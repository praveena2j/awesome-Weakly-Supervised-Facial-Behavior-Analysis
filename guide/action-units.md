# Which facial action unit baseline fits my labels?

[Explore AU papers](https://praveena2j.github.io/weak-supervision/?task=AU#library) · [Compare results](https://praveena2j.github.io/weak-supervision/#benchmarks) · [Field guide](field-guide.pdf)

A practical guide to weakly supervised facial action unit (AU) recognition and intensity estimation on BP4D and DISFA.

**Start with the prediction.** If you need to know whether an AU occurs, choose a detection method. If you need to measure how strongly it appears, choose an intensity estimator. Even two experiments using 2% of the same dataset can answer different questions.

The [open review](https://arxiv.org/html/2101.09858v7) explains the taxonomy in Section III. Section IV covers detection and Section V covers intensity estimation. The [companion bibliography](https://github.com/praveena2j/awesome-Weakly-Supervised-Facial-Behavior-Analysis) links to additional methods and implementations.

## Choose a starting point

| What training labels do you have? | Start with | Match these details before comparing results |
|---|---|---|
| Occurrence labels for a few keyframes in each video | [Knowledge-Spreader, ICCV 2023](https://openaccess.thecvf.com/content/ICCV2023/papers/Li_Knowledge-Spreader_Learning_Semi-Supervised_Facial_Action_Dynamics_by_Consistifying_Knowledge_Granularity_ICCV_2023_paper.pdf) | Compare the same fraction of labelled frames and the same sampling rule. Table 1 reports F1 across several budgets, including 2% and 5% on both datasets. |
| A labelled target training set and extra faces without AU labels | [MLCR, NeurIPS 2019](https://proceedings.neurips.cc/paper_files/paper/2019/hash/cf67355a3333e6e143439161adc2d82e-Abstract.html) and [WSRTL, IEEE TMM 2023](https://arxiv.org/abs/2204.00379) | See Table III of the review for the setting with unlabelled EmotioNet images. Check the backbone, external data, subject folds and AU list. |
| Some trusted occurrence labels and a second set with errors | [ReCoT, BMVC 2023](https://papers.bmvc2023.cvml.group/0102.pdf) | Record how many clean labels are available, how the noisy ones were generated, and whether external images were used. |
| Intensity labels for a small random sample of frames | [Sanchez et al., ACCV 2020](https://openaccess.thecvf.com/content/ACCV2020/papers/Sanchez_Semi-supervised_Facial_Action_Unit_Intensity_Estimation_with_Contrastive_Learning_ACCV_2020_paper.pdf) | The paper samples 2% of frames and reports ICC(3,1) and mean absolute error. It uses three subject-independent folds for DISFA and the official train and validation partitions for BP4D. |

## Worked example · Two experiments with 2% labels

A team wants to detect whether each AU occurs on DISFA. It can label one frame in every 50 and use the surrounding video. **Knowledge-Spreader** is the closest starting point above. Its Table 1 reports a DISFA F1 score of 52.8 at 2% labels and 56.9 at 5%. Those numbers describe the original experiments. A different keyframe sampling rule can change which expressions appear in the labelled set.

A second team wants to estimate intensity using 2% randomly selected frames. **Sanchez et al.** provide a closer match. Their ICC measures agreement and their mean absolute error measures prediction error. Neither metric can be ranked against the first team's detection F1.

## What to report with each baseline

- Name the dataset, subject split, selected AUs and target. For binary labels derived from intensity, give the threshold.
- Give the number of labelled frames or individual AU labels, the denominator, the sampling rule and the random seed. Missing labels and verified negatives need separate encodings.
- Identify the source of any additional data, the pretraining setup and the backbone.
- Report per-AU scores and the averaging rule. For intensity, give the ICC variant and intensity scale.

## Citing the sources

Cite the original method papers for algorithms and numerical results. When using the taxonomy or cross-method synthesis, the published review is [R. Gnana Praveen, Patrick Cardinal and Eric Granger, *Weakly Supervised Learning for Facial Affective Behavior Analysis: A Review*, IEEE Transactions on Affective Computing 17(2), 1521–1543 (2026)](https://doi.org/10.1109/TAFFC.2026.3677128).
