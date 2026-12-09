# Method index

`methods.csv` and `methods.json` contain the same 61 selected bibliography entries. Filter by prediction family, supervision setting, task, venue, or year.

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

Source: the companion README and the linked original papers, with taxonomy from [Praveen et al., IEEE TAFFC 2026](https://doi.org/10.1109/TAFFC.2026.3677128).
