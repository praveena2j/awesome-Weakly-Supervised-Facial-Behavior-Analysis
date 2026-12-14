# Choosing a facial analysis baseline with limited labels

[Interactive guide](https://praveena2j.github.io/weak-supervision/) · [IEEE Transactions on Affective Computing review](https://doi.org/10.1109/TAFFC.2026.3677128)

## 00:00 · Choose a baseline with limited labels

You can afford to label just two frames in every hundred. Which facial analysis baseline would give you a fair comparison?

## 00:08 · Start with the training signal

This interactive companion to the review brings together 110 papers. Use it to find methods that fit your experiments and check how their results were measured.

## 00:18 · What labels do you have?

One label for a whole clip gives inexact supervision. A few labelled frames give incomplete supervision. Noisy annotations are inaccurate. A related task can provide indirect supervision.

## 00:31 · Detect an action unit

Let’s work through an example on DISFA. In the baseline finder, choose action unit detection, then select sparse keyframes. The question here is whether a facial movement occurs.

## 00:43 · Label one frame in every 50

Knowledge-Spreader uses regularly spaced keyframes and learns from unlabelled neighbours. For a 2% budget, that means labelling one frame in every 50.

## 00:53 · Estimate the strength of a movement

Now switch to intensity estimation. Sánchez and colleagues randomly sampled 2% of the frames and rated how strong each action was. The same budget can support two very different experiments.

## 01:07 · Choose a metric for the task

For detection, F1 balances precision and recall. For intensity, look at agreement and mean absolute error. You can’t rank those scores against detection F1.

## 01:18 · Filter the bibliography

To find the underlying studies, open the bibliography and search for DISFA. Set the task to action unit and choose incomplete supervision.

## 01:27 · Check the evaluation details

Expand a paper to see its annotation budget and evaluation notes. Follow the source link to confirm the sampling rule and which participants were held out.

## 01:37 · Save a reading list

Select the studies that match your question and export their BibTeX records. Copy the link to share your current filters with a collaborator.

## 01:46 · Compare datasets before scores

For an expression recognition study, compare the datasets first. These experiments use seven classes on RAF-DB and eight on FER Plus. Keep their accuracy scores in separate tables.

## 01:59 · Read the reported results

Back on DISFA, look at these two detection results for Knowledge-Spreader. The reported F1 rises from 52.8 to 56.9 as the label budget changes.

## 02:10 · Spot a mismatch in the protocol

Select the two results in the comparison tool. Even with the same dataset and method, one experiment uses more than twice as many labels. This comparison tells you about the label budget.

## 02:22 · Export a matched pair

Now select two methods on the same RAF-DB split. Check the details in both source papers, then download a LaTeX table for your draft.

## 02:32 · Find recent studies

The guide also includes selected papers published after the review. Use the year filter to find recent work, or narrow the list to papers with code.

## 02:41 · Credit the right source

Cite the original studies for their methods and scores. If you use the taxonomy or the synthesis across studies, the review’s citation is available here.

## 02:51 · Try your own label budget

Start with your training labels, choose the prediction you need, and check the protocol before comparing results.

Narration was synthesized locally with Kokoro. The benchmark values are reported results from [Li et al., ICCV 2023, Table 1](https://openaccess.thecvf.com/content/ICCV2023/papers/Li_Knowledge-Spreader_Learning_Semi-Supervised_Facial_Action_Dynamics_by_Consistifying_Knowledge_Granularity_ICCV_2023_paper.pdf). The intensity example follows [Sanchez et al., ACCV 2020](https://openaccess.thecvf.com/content/ACCV2020/papers/Sanchez_Semi-supervised_Facial_Action_Unit_Intensity_Estimation_with_Contrastive_Learning_ACCV_2020_paper.pdf).
