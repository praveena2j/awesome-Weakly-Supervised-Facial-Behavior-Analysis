# Method index

`methods.csv` and `methods.json` contain the same 110 selected bibliography entries. Filter by prediction family, supervision setting, task, venue, or year.

Each entry includes its paper URL and any implementation link recorded in the README. An empty code URL means the index has not recorded a link. Dataset, annotation-budget, and evaluation-protocol notes are populated only where their supporting source is provided. Empty notes mean those details have not been extracted; they do not describe the paper's capabilities.

The index is a reading aid. It does not rank methods or claim complete literature coverage through 2026. A publication year follows the listed venue, which may differ from an earlier preprint or early-access date. See each original paper before selecting an experimental protocol.

## Fields

| Field | Meaning |
| --- | --- |
| title, venue, year | Bibliographic metadata |
| prediction_family | classification or regression |
| supervision_setting | inexact, incomplete, inaccurate, or indirect |
| task | Expression, AU, Pain, or multiple tasks |
| paper_url, code_url | Paper and recorded implementation links |
| dataset_notes | Selected dataset context, when extracted |
| annotation_budget_notes | What supervision the cited setting uses |
| evaluation_protocol_notes | Details needed to interpret that setting |
| protocol_source_url | Source for the extracted protocol notes |

The companion README and original studies follow the taxonomy from [Praveen et al., IEEE TAFFC 2026](https://doi.org/10.1109/TAFFC.2026.3677128).

## Evidence and coverage

The December 2026 update retains 61 earlier entries and adds 49 studies. Candidate discovery used [OpenAlex](https://openalex.org/) title and abstract searches for facial expression recognition, action units and facial affect. We also used conference proceedings and publisher records. DOI links identify the source articles. Publication years follow the proceedings or journal issue when available. Three additions are listed by preprint ID.

This is a selective reading list. A protocol note may draw on a paper's abstract or the review's comparison tables. Notes indicate what to check when matching experiments. The dataset field includes only selected named datasets. Missing fields mean a detail was not recorded. Repository links point to implementation files, with no guarantee of reproducibility.

## Benchmark data

[CSV](benchmarks.csv) and [JSON](benchmarks.json) contain 24 reported values. Each record identifies the dataset, method, task, supervision setting, metric and value. The protocol field describes a specific setting. The source field and URL identify the table. The paper URL identifies the original method. These values have not been remeasured.

- [Review, Tables II to IV](https://arxiv.org/html/2101.09858v7) for natural expression label uncertainty, AU detection with external images and pain intensity regression.
- [Li et al., ICCV 2023, Table 1](https://openaccess.thecvf.com/content/ICCV2023/papers/Li_Knowledge-Spreader_Learning_Semi-Supervised_Facial_Action_Dynamics_by_Consistifying_Knowledge_Granularity_ICCV_2023_paper.pdf) for AU detection under two keyframe budgets.

## Update the interactive guide

1. Edit the matching CSV and JSON files together, retaining the same field order and string values. Add a source for each protocol note and verify any code link. Update the matching README section, coverage figures and date in the site template.
2. Run `python3 scripts/build.py build` from the repository root with Python 3.9 or newer. The builder checks parity, unique paper links, benchmark references and HTTPS URLs. It generates a static site with all records embedded, so visitors can browse the bibliography without an external API.
3. Publish the output files to the `weak-supervision/` directory of the [personal site](https://github.com/praveena2j/praveena2j.github.io). The published guide is [here](https://praveena2j.github.io/weak-supervision/).

## Citation exports and research tools

[studies.bib](studies.bib) contains one record per indexed paper. The entries draw on Crossref, the linked proceedings, and arXiv. Conference years follow the listed editions. Check the source before submitting a manuscript. For a new entry, include a unique lowercase alphanumeric key, a URL matching the paper URL, and one blank line between records. Run the builder after changes. It validates the paper-to-reference mapping, generates seven topic guides, and writes a sitemap alongside the main page.

The baseline finder uses hand-picked examples. The compatibility checker groups by dataset, task, supervision, metric and protocol text. Matching recorded fields does not verify unreported differences such as random seeds. Recheck these tools and the examples in the topic pages when revising the data. The guide runs locally with no search API, sign-in, or tracking scripts.

The [walkthrough](../guide/walkthrough.md) uses the interface as of 14 December 2026. It includes English captions and locally synthesized narration.

Use `python3 scripts/build.py --offline offline` to create the downloadable edition with explicit file paths. The filtered CSV includes the guide URL and the taxonomy DOI, separate from each study’s paper URL.
