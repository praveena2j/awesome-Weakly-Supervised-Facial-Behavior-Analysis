"""Generate self-contained reading guides from the bibliography and reported results."""
import json
from html import escape as esc
from urllib.parse import urlencode

REVIEW = 'https://arxiv.org/html/2101.09858v7'
HOME = '../index.html'


def anchor(url, label, klass=''):
    attr = f' class="{klass}"' if klass else ''
    return f'<a href="{esc(url)}"{attr}>{esc(label)}</a>'


def section(title, body):
    return f'<section><h2>{esc(title)}</h2>{body}</section>'


def table(title, headers, rows, wide=False):
    kind = 'wide' if wide else 'numbers'
    headings = ''.join(f'<th scope="col">{esc(t)}</th>' for t in headers)
    cells = ''.join(
        '<tr><th scope="row">' + row[0] + '</th>' +
        ''.join(f'<td>{cell}</td>' for cell in row[1:]) + '</tr>' for row in rows
    )
    return (f'<div class="scroll" tabindex="0" role="region" aria-label="{esc(title)}">'
            f'<table class="{kind}"><caption>{esc(title)}</caption><thead><tr>{headings}</tr>'
            f'</thead><tbody>{cells}</tbody></table></div>')


def source(label, url=REVIEW):
    return '<p class="source">Source · ' + anchor(url, label + ' ↗') + '</p>'


def fields(*items):
    return '<div class="fields">' + ''.join(
        f'<div><h3>{esc(title)}</h3><p>{esc(text)}</p></div>' for title, text in items
    ) + '</div>'


def papers(rows):
    cards = []
    for r in rows:
        tag = r['supervision_setting']
        code = anchor(r['code_url'], 'Code ↗') if r['code_url'] else ''
        cards.append(f"""<article class="study"><div class="meta">
<span class="tag {esc(tag)}">{esc(tag.capitalize())}</span>
<b>{esc(r['venue'])} · {esc(r['year'])}</b>{code}</div>
<h3>{anchor(r['paper_url'], r['title'])}</h3>
<p>{esc(r['annotation_budget_notes'])} {esc(r['evaluation_protocol_notes'])}</p></article>""")
    return '<div class="sources">' + ''.join(cards) + '</div>'


def library(params):
    return HOME + '?' + urlencode(params) + '#library'


def results(dataset):
    return HOME + '?' + urlencode({'compare': dataset}) + '#benchmarks'


def build_topics(out, methods, bench, schema):
    """Write topic pages and return tuples for the navigation and sitemap."""
    by_url = {m['paper_url']: m for m in methods}

    # Explain the choice each example illustrates when two studies share index notes.
    guidance = {
        'With an Adaptive Confidence Margin': 'Try an adaptive confidence margin when some training faces lack labels. Inspect which classes receive enough confident predictions.',
        '(ReMoP)': 'ReMoP addresses class imbalance in pseudo-labels. Compare the distribution of assigned labels with the labelled training subset.',
        '(EmotionCLIP)': 'EmotionCLIP learns from verbal and nonverbal cues. In a linear probe experiment, count the labels used to train the classifier on frozen features.',
        'EmoCLIP:': 'EmoCLIP uses video descriptions. For a zero-shot test, record the descriptions used to represent each candidate emotion.',
        'Pain Localization in Videos': 'WSDA studies where pain expressions occur using weak supervision across domains. Check which source samples carry frame-level annotations.',
        'ordinal regression for pain assessment': 'WSDA-OR models the ordering of intensity ratings. Inspect how the model encodes adjacent levels and converts predictions back to scores.',
        'Erasing Attention Consistency': 'EAC uses consistency of attention under image transformations. Check how augmentations interact with ambiguous labels.',
        'Teaching with Soft Label Smoothing': 'SLS softens label targets using model confidence. Use the same training partition before comparing with a hard-label baseline.',
    }

    def study(*terms):
        chosen = []
        for term in terms:
            matches = [m for m in methods if term.casefold() in m['title'].casefold()]
            if len(matches) != 1:
                raise ValueError(f'Topic guide expects a unique title match for {term!r}')
            selected = matches[0]
            if term in guidance:
                selected = dict(selected, annotation_budget_notes=guidance[term], evaluation_protocol_notes='')
            chosen.append(selected)
        return papers(chosen)

    def row(method, dataset, metric=None, budget=None):
        rows = [r for r in bench if r['method'] == method and r['dataset'] == dataset
                and (metric is None or r['metric'] == metric)
                and (budget is None or r['protocol'].startswith(budget))]
        if len(rows) != 1:
            raise ValueError(f'Check topic table for {method}, {dataset}, {metric}, {budget}')
        return rows[0]

    def method_link(r):
        code = by_url[r['paper_url']]['code_url']
        return anchor(r['paper_url'], r['method']) + (' · ' + anchor(code, 'Code') if code else '')

    def paired(method_names, datasets, metric):
        return [(method_link(row(m, datasets[0], metric)),
                 *(esc(row(m, d, metric)['value']) for d in datasets)) for m in method_names]

    pages = []

    def add(slug, short, title, description, heading, choices, cta, target, body):
        pages.append((slug, short, title, description, heading, choices, cta, target, body))

    add('facial-expression-recognition', 'Expression recognition',
        'Weakly supervised facial expression recognition',
        'Choose a facial expression recognition baseline for missing labels, disputed classes or text supervision. Compare protocols on RAF-DB, FER+ and MAFW.',
        'What information do you have?',
        [('Labels for a subset', 'Preserve the same labelled examples across runs.'),
         ('Conflicting votes', 'Keep the vote distribution if it is available.'),
         ('Descriptions or captions', 'Record how text and images were paired.')],
        'Browse expression papers', library({'task': 'Expression'}),
        section('How many images can you label?', f"""
<p>Imagine a budget of 400 expressions on RAF-DB. Choose the 400 training images once, record their IDs and mark the remaining training images as unlabelled. Train a supervised reference model on those 400 examples. Then try a semi-supervised method on exactly the same subset with access to the remaining images.</p>
<p>Run the pair again with several random subsets. A method that selects confident predictions may have very few examples of a rare class early in training. Report the number of accepted pseudo-labels by class alongside accuracy.</p>
<p class="check"><b>A different question.</b> If you use all available labels and add a separate collection of unlabelled faces, the experiment measures the value of external data. Give this experiment its own results table.</p>
{source('Review, Section IV and Figure 5')}""") +
        section('Choose a starting point', """
<p>Ada-CM and ReMoP address partial supervision. EmotionCLIP and EmoCLIP illustrate how language can support representation learning. Check whether the downstream evaluation uses any target labels.</p>""" +
                study('With an Adaptive Confidence Margin', '(ReMoP)', '(EmotionCLIP)', 'EmoCLIP:')) +
        section('What to include in a results table', fields(
            ('Training set', 'Give the labelled image count, class distribution, source of additional faces and sampling seeds.'),
            ('Evaluation', 'Identify the split, label vocabulary and metric. RAF-DB and FER+ use different class sets in the review.'),
            ('Model access', 'List pretraining data, frozen layers and any target examples used to tune prompts or thresholds.'))))

    au = ['BP4D', 'DISFA']
    ks = row('Knowledge-Spreader', 'DISFA', 'F1 (%)', '2%')
    sparse = [(budget + ' of frames', *(esc(row('Knowledge-Spreader', d, 'F1 (%)', budget)['value'])
                                        for d in au)) for budget in ('2%', '5%')]
    add('action-unit-detection', 'Action unit detection',
        'Facial action unit detection with limited labels',
        'Compare sparse keyframe supervision on DISFA and BP4D. Distinguish facial action unit detection from intensity estimation when only 2% of frames are labelled.',
        'What do you need to predict?',
        [('Presence', 'Predict whether each action unit occurs. Report F1.'),
         ('Intensity', 'Estimate strength. Check the rating scale, ICC variant and absolute error.'),
         ('Missing labels', 'Leave unknown entries out of the supervised loss.')],
        'Find sparse AU studies', library({'task': 'AU', 'setting': 'incomplete'}),
        section('What does a 2% annotation budget buy?', f"""
<p>For 5,000 training frames, a 2% budget buys 100 fully labelled frames. Spacing them every 50 frames leaves unlabelled neighbours that a temporal model can use. Random sampling can put several annotations in the same short event. Record the sampled IDs so another team can repeat the experiment.</p>
{table('Knowledge-Spreader · F1 (%) for action unit detection', ['Label budget', *au], sparse)}
{source('Li et al., ICCV 2023, Table 1', ks['source_url'])}
<p>Read down one dataset column to see what changes with the label budget. In a new experiment, reserve participants for testing before sampling training frames. Record the AU list, intensity threshold for presence and how per-AU F1 scores are averaged.</p>""") +
        section('Two studies with different targets', """
<p>Knowledge-Spreader uses sparse keyframes for detection. Sanchez et al. sample frames at random for intensity estimation. Their shared annotation percentage hides differences in both sampling and prediction.</p>""" +
                study('Knowledge-Spreader:', 'Intensity Estimation with Contrastive Learning')) +
        section('What if the extra images come from EmotioNet?', f"""
<p>MLCR and WSRTL use labelled target training data with additional unlabelled images. This gives the model a different training signal from sparse target keyframes. The review compares 12 AUs on BP4D and eight on DISFA under three folds. The backbones differ, so the scores alone cannot isolate the effect of the learning rule.</p>
{table('Labelled target data plus unlabelled EmotioNet · F1 (%)', ['Method', *au], paired(['MLCR', 'WSRTL'], au, 'F1 (%)'))}
{source('Review, Table III')}"""))

    expression = ['RAF-DB', 'FER+']
    add('noisy-labels', 'Noisy labels',
        'Facial expression recognition with noisy labels',
        'Compare five methods for noisy facial expression labels on RAF-DB and FER+. Separate uncertainty in crowd annotations from deliberately corrupted labels.',
        'Where does uncertainty enter?',
        [('Annotators disagree', 'Compare vote distributions and hard labels.'),
         ('Labels were flipped', 'State the rate and the rule for class changes.'),
         ('Predictions supply labels', 'Track errors introduced during training.')],
        'Find noisy-label studies', library({'task': 'Expression', 'setting': 'inaccurate'}),
        section('Does the same method lead on both datasets?', f"""
<p>For these five methods, SLS reports the highest accuracy on RAF-DB and EAC on FER+. All ten entries use ResNet-18 and the standard partitions. The seven-class and eight-class tasks differ, so compare within each column.</p>
{table('Natural label uncertainty · Accuracy (%)', ['Method', 'RAF-DB · 7 classes', 'FER+ · 8 classes'], paired(['SCN', 'DMUE', 'RUL', 'SLS', 'EAC'], expression, 'Accuracy (%)'))}
{source('Review, Table II')}
<p class="check"><b>Before ranking methods</b> check whether pretraining, augmentation, validation and seed selection match. A small gap between published scores alone gives no estimate of run-to-run variation.</p>""") +
        section('Design a noise experiment', fields(
            ('Native votes', 'Keep the original annotator counts when possible. Compare training with the majority label against training with the vote distribution.'),
            ('Synthetic noise', 'Perturb only the training labels. Save the changed image IDs, original labels, random seed and class transition rule.'),
            ('Evaluation', 'Hold out the same examples. Separate results for native ambiguity and each level of injected noise. State how you chose the checkpoint.'))) +
        section('Where to start reading', study('crowd-sourced label distribution', 'Erasing Attention Consistency',
                                                'Teaching with Soft Label Smoothing', 'Frequency-Guided Expert Modulation')))

    pain = 'UNBC-McMaster'
    pain_rows = [(method_link(row(m, pain, 'MAE')), *(esc(row(m, pain, metric)['value'])
                  for metric in ('MAE', 'PCC', 'ICC'))) for m in ('WSDA', 'WSDA-OR')]
    add('pain-estimation', 'Pain intensity estimation',
        'Weakly supervised pain intensity estimation',
        'Study video-level labels for facial pain intensity estimation on UNBC-McMaster. Compare WSDA and WSDA-OR with matched ordinal scales and subject splits.',
        'Which quantity does the label describe?',
        [('Presence', 'Whether a sequence contains a pain expression.'),
         ('Peak', 'The largest frame-level score in a sequence.'),
         ('Trajectory', 'How the score changes from frame to frame.')],
        'Browse pain studies', library({'task': 'Pain'}),
        section('From a clip label to a frame estimate', f"""
<p>A clip with frame scores of 0, 1, 4, 1 and 0 has the same peak as one with 4, 4, 4, 4 and 4. A single maximum leaves the time and duration of the expression unknown. This is why a sequence-level label provides only partial information for a frame-level model.</p>
<p>The review’s regression example converts the Prkachin and Solomon Pain Intensity (PSPI) scale into six levels. Scores from 0 to 3 keep their values, 4–5 map to 4 and 6–15 map to 5. The maximum converted score supplies the sequence target. A separate observer’s clip rating may follow a different rule.</p>
{source('Review, Section V, regression protocols')}""") +
        section('Compare matched ordinal scales', f"""
<p>Both entries use I3D features, a six-level target and leave-one-subject-out evaluation. Lower mean absolute error (MAE) indicates smaller errors on that scale. Pearson correlation (PCC) measures linear association. For intraclass correlation (ICC), check the exact agreement model before comparing with other studies.</p>
{table('UNBC-McMaster · Published results', ['Method', 'MAE ↓', 'PCC ↑', 'ICC ↑'], pain_rows)}
{source('Review, Table IV')}
<p class="check"><b>Reproduction check.</b> Keep subjects separate across folds, document any source-domain data and preserve the conversion rule. An MAE on the original 0–15 scale has different units.</p>""") +
        section('Original studies', study('Pain Localization in Videos', 'ordinal regression for pain assessment')))

    dataset_choices = [
        ('RAF-DB', 'Expression category', 'Seven classes in Table II. Keep compound expression experiments separate.'),
        ('FER+', 'Expression category or votes', 'Eight classes in Table II. Specify how crowd votes become a target.'),
        ('BP4D', 'Action unit presence', 'The three-fold comparison uses 12 AUs. Check whether external images are included.'),
        ('DISFA', 'Action unit presence or intensity', 'The eight-AU detection protocol uses a threshold of 2. Preserve the scale for intensity estimation.'),
        (pain, 'Pain expression intensity', 'Check the ordinal mapping, sequence aggregation and held-out subjects.')]
    add('datasets', 'Dataset guide', 'Facial behavior analysis datasets',
        'Choose among RAF-DB, FER+, BP4D, DISFA and UNBC-McMaster by prediction target, label availability and evaluation protocol.',
        'Start with the unit of annotation',
        [('An image', 'A class or a distribution of votes.'),
         ('A frame', 'One or more facial actions with separate labels.'),
         ('A sequence', 'A single label summarising many frames.')],
        'Compare datasets', HOME + '#dataset-comparison',
        section('Which dataset fits your experiment?', """
<p>The same collection can support several tasks. The examples below use specific settings from the review. Select a dataset to see published results and their sources.</p>""" +
                table('Five datasets and example protocols', ['Dataset', 'Prediction', 'Check before comparing'],
                      [(anchor(results(d), d), task, note) for d, task, note in dataset_choices], wide=True) +
                source('Review, Sections II, IV and V')) +
        section('Count annotation effort consistently', """
<p>Consider 100 frames with 12 action units per frame. A complete label matrix has 1,200 entries. Labelling two whole frames and labelling one action unit on 24 different frames each produces 24 entries, or 2%. Only the first plan reveals all co-occurrences in a labelled frame.</p>
<p>When you publish a percentage, specify its denominator and whether annotators selected frames at random, at regular intervals or around peaks.</p>""") +
        section('Build a comparable subset', fields(
            ('Partition first', 'Separate participants before sampling. Keep identities, clips and neighbouring frames in their assigned split.'),
            ('Fix the target', 'Save the exact categories, action units or intensity mapping and document ambiguous or excluded cases.'),
            ('Share the recipe', 'Record seeds, fold definitions and selection rules. Check dataset terms before distributing any annotations or sample IDs.'))))

    add('benchmarks', 'Benchmark guide', 'Facial behavior analysis benchmarks',
        'Interpret reported accuracy, F1, MAE and correlation across expression recognition, action unit detection and pain estimation. Check protocols before comparing scores.',
        'Do these results belong together?',
        [('Same target?', 'Match the dataset, labels, classes and unit of prediction.'),
         ('Same training budget?', 'Check labelled subsets, additional data and pretraining.'),
         ('Same measurement?', 'Align splits, metrics and averaging rules.')],
        'Check a comparison', HOME + '#protocol-check',
        section('A comparison that changes two things at once', f"""
<p>Consider two F1 values from DISFA. One model learns from a small fraction of labelled keyframes. The other has access to labelled target data and unlabelled external images. The numbers share a metric and dataset, but the training resources differ.</p>
{table('DISFA · Two different training settings', ['Method', 'F1 (%)', 'Training signal'],
       [(method_link(r), esc(r['value']), esc(r['protocol'])) for r in (ks, row('MLCR', 'DISFA'))], wide=True)}
<p class="source">Sources · {anchor(ks['source_url'], 'Li et al., Table 1')} and {anchor(REVIEW, 'Review, Table III')}</p>
<p class="check"><b>A more informative comparison.</b> Fix the labelled frame IDs and external data for both methods, train each on the same folds and report per-AU scores and variation across runs.</p>""") +
        section('Pick a metric that answers the question', fields(
            ('Expression accuracy', 'What fraction of test images received the target class? Check class balance and report the set of candidate classes.'),
            ('AU detection F1', 'How do precision and recall balance for each action unit? State the presence threshold and macro or micro averaging.'),
            ('Intensity error', 'How far are predictions from the target ratings? Keep MAE in the units of the scale and report the ICC variant separately.'))) +
        section('Take the evidence with you', f"""
<p>The {len(bench)} reported values include a source table and original method link for each entry. They are transcribed from publications. Recheck the original papers for training details and cite them when reporting individual scores.</p>
<div class="actions">{anchor('../benchmarks.csv', 'Results CSV ↓', 'btn')}{anchor(HOME + '#benchmarks', 'See all result tables →')}</div>"""))

    new = [r for r in methods if r['year'] == '2026']
    groups = [('incomplete', 'Partial labels and extra data'),
              ('inaccurate', 'Uncertainty and noise'),
              ('indirect', 'Language and visual supervision'),
              ('inexact', 'Coarse supervision')]
    sections = []
    for setting, title in groups:
        group = [r for r in new if r['supervision_setting'] == setting]
        if group:
            sections.append(section(title, papers(group)))
    add('recent-advances', 'Recent advances', 'Recent advances in weakly supervised facial analysis',
        f'Explore {len(new)} selected 2026 studies on expression recognition and facial action units, with notes on annotation assumptions, comparisons and preprints.',
        'How to read this update',
        [('Coverage', 'The selection extends the review and includes overlapping publication dates.'),
         ('Status', 'Entries marked arXiv are listed as preprints.'),
         ('Sources', 'Each title links to the original research record.')],
        'Filter 2026 studies', library({'year': '2026'}),
        section('Three questions for 2026 studies', """
<p>Two studies may both use unlabelled faces while giving the model very different hints. A shared representation can transfer information from another task. A text description supplies information about what to look for. A teacher may decide which existing labels to revise.</p>""" +
                fields(('Missing labels', 'Which tasks are annotated on the same frame? Check how much additional data the model receives.'),
                       ('Label reliability', 'Did annotators disagree, or did the experiment artificially flip labels? Distinguish peak accuracy from the final checkpoint.'),
                       ('Text supervision', 'Who wrote the descriptions? Check whether the model saw labelled examples from the target dataset during fine-tuning.'))) +
        ''.join(sections))

    index = [(slug, short, desc) for slug, short, _, desc, *_ in pages]
    for slug, short, title, desc, heading, choices, cta, target, body in pages:
        url = schema['url'] + slug + '/'
        meta = {
            '@context': 'https://schema.org', '@type': 'WebPage', 'url': url,
            'name': title, 'description': desc, 'inLanguage': 'en',
            'isPartOf': {'@type': 'WebSite', 'url': schema['url'], 'name': 'Facial affect research'},
            'citation': {'@type': 'ScholarlyArticle', '@id': schema['@id'], 'name': schema['name']}}
        related = ''.join(anchor('../' + dest + '/index.html', label + ' →')
                          for dest, label, _ in index if dest != slug)
        examples = ''.join(f'<li><b>{esc(k)}</b>{esc(v)}</li>' for k, v in choices)
        rendered = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} | Facial affect research</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{esc(url)}">
<link rel="icon" href="../mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="../guide.css">
<link rel="stylesheet" href="../topics.css">
<meta property="og:type" content="article">
<meta property="og:url" content="{esc(url)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{esc(schema['url'])}preview.png">
<meta property="og:image:alt" content="Four forms of supervision for facial analysis">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(meta, ensure_ascii=False)}</script>
</head>
<body class="topic" id="top">
<a class="skip" href="#guide">Skip to guide</a>
<header><div class="wrap nav">
<a class="logo" href="{HOME}"><img src="../mark.svg" width="30" height="30" alt="">Facial affect research</a>
<nav aria-label="Research guide"><a href="{HOME}#tools">Tools</a><a href="{HOME}#library">Papers</a><a href="{HOME}#benchmarks">Benchmarks</a><a href="#cite">Cite</a><a href="{esc(schema['subjectOf']['url'])}">GitHub ↗</a></nav>
</div></header>
<main id="guide">
<div class="hero"><div class="wrap intro">
<div><p class="eyebrow">Research guide &nbsp; / &nbsp; IEEE TAFFC 2026</p>
<h1>{esc(title)}</h1><p class="dek">{esc(desc)}</p>
<div class="actions">{anchor(target, cta + ' →', 'btn solid')}{anchor(REVIEW, 'Read the review ↗')}</div></div>
<aside class="example"><p class="eyebrow">Experiment design</p>
<h2>{esc(heading)}</h2><ul>{examples}</ul></aside></div></div>
<div class="wrap">
{body}
<section id="cite"><h2>Cite the sources</h2>
<p>Cite the review for its taxonomy and synthesis. Credit individual studies for methods, results and subsequent advances.</p>
<p class="reference">R. Gnana Praveen, Patrick Cardinal and Eric Granger.
{anchor(schema['@id'], schema['name'])}. <em>IEEE Transactions on Affective Computing</em>, 17(2), 1521–1543, 2026.</p>
<div class="actions"><a class="btn" href="../survey.bib" download>BibTeX ↓</a><a class="btn" href="../survey.ris" download>RIS ↓</a><a href="{HOME}#cite">View citation →</a></div></section>
<section><h2>Explore more guides</h2><nav class="more" aria-label="Related topics">{related}</nav></section>
</div></main>
<footer><div class="wrap row"><a href="{HOME}">← Interactive bibliography</a><a href="{esc(schema['subjectOf']['url'])}/issues/new">Suggest a correction ↗</a><a href="#top">Back to top ↑</a></div></footer>
</body></html>"""
        directory = out / slug
        directory.mkdir(parents=True, exist_ok=True)
        (directory / 'index.html').write_text(rendered, encoding='utf-8')
    return index
