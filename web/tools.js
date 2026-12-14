(() => {
  'use strict';
  const id = name => document.getElementById(name);
  const data = name => JSON.parse(id(name).textContent);
  const results = data('bench-data');
  const studies = data('records');
  const citations = data('bib-data');
  const datasets = [...new Set(results.map(r => r.dataset))];

  function el(tag, ...children) {
    const item = document.createElement(tag);
    item.append(...children);
    return item;
  }
  function block(className, ...children) {
    const item = el('div', ...children);
    item.className = className;
    return item;
  }
  function link(text, url) {
    const a = el('a', text);
    a.href = url;
    return a;
  }
  function choices(select, entries, selected) {
    select.replaceChildren(...entries.map(([value, text]) => new Option(text, value)));
    if (entries.some(([v]) => v === selected)) select.value = selected;
  }
  function note(title, text, warning = false) {
    return block(warning ? 'tool-note warning' : 'tool-note', el('strong', title), text);
  }
  const benchmarkLink = dataset => link('View results ↗', '?compare=' + encodeURIComponent(dataset) + '#benchmarks');

  // Curated matches. A primary supervision tag alone cannot distinguish, for
  // example, a labelled subset of keyframes from a fully labelled target set.
  const targets = {
    detection: ['Action unit detection', ['DISFA', 'BP4D']],
    intensity: ['Action unit intensity', ['DISFA', 'BP4D']],
    expression: ['Expression recognition', ['RAF-DB', 'FER+']],
    pain: ['Pain intensity', ['UNBC-McMaster']],
    binary: ['Pain presence', ['UNBC-McMaster']]
  };
  const examples = {
    detection: {
      sparse: {
        label: 'Sparse keyframes (2% or 5%)',
        papers: [['Knowledge-Spreader', 'Knowledge-Spreader:']],
        reason: 'Keep the unlabelled frames around each labelled keyframe. For a 2% budget, start with one labelled frame in every 50.',
        check: 'Keep the sampling interval, action unit (AU) list, subject split and F1 averaging rule fixed. A random 2% subset can contain different actions.',
        tutorial: true
      },
      external: {
        label: 'Labelled target + unlabelled EmotioNet',
        papers: [['MLCR', 'Multi-label Co-regularization'], ['WSRTL', 'Weakly Supervised Regional and Temporal']],
        reason: 'Both methods use labelled target data and additional unlabelled faces. Train the supervised baseline on the same target frames.',
        check: 'Match the EmotioNet subset and three subject folds. The published backbones differ, so a gap in F1 cannot isolate the effect of supervision.'
      },
      noisy: {
        label: 'Trusted and noisy AU labels',
        papers: [['ReCoT', 'ReCoT:']],
        reason: 'Separate trusted annotations from the larger pool of potentially incorrect labels. Record the clean fraction and where the noisy labels came from.',
        check: 'Distinguish an unknown AU label from a verified negative. Use the same noise process and the same external data when comparing models.'
      },
      coarse: {
        label: 'Image labels without AU locations',
        papers: [['Attention and relation learning', 'Facial Action Unit Detection Using Attention'], ['Disagreement Matters', 'Disagreement Matters:']],
        reason: 'Image labels indicate which AUs occur but leave their locations unspecified. These papers study spatial attention under that constraint.',
        check: 'Match the AU set and three-fold protocol. Score occurrence separately from the quality of any spatial explanation.'
      },
      text: {
        label: 'Image–text pairs or AU descriptions',
        papers: [['CLEF', 'Weakly-Supervised Text-Driven'], ['Semantic prompts', 'Facial Action Unit Detection with the Semantic Prompt']],
        reason: 'Descriptions give a model information about facial actions. Use these studies to design a representation or prompt baseline.',
        check: 'Record the pretraining data and any labels used in fine-tuning. Separate zero-shot tests from supervised adaptation.'
      }
    },
    intensity: {
      random: {
        label: 'Random intensity ratings (2% of frames)',
        papers: [['Sanchez et al.', 'Semi-supervised Facial Action Unit Intensity Estimation with Contrastive']],
        reason: 'Randomly sample labelled frames within the training split. Preserve the intensity scale and save the sampled frame IDs for each seed.',
        check: 'Report ICC(3,1) and mean absolute error (MAE). Detection F1 measures a different target.',
        tutorial: true
      },
      partial: {
        label: 'Partial intensity ratings',
        papers: [['Trend-aware supervision', 'Trend-Aware Supervision:']],
        reason: 'Use a fixed subset of intensity ratings and the remaining unlabelled frames. Train an additional supervised baseline on the same labelled subset.',
        check: 'Match the intensity scale, sampling rule, AU set and subject partitions. Report variation across labelled subsets.'
      },
      peak: {
        label: 'Peak intensity for each sequence',
        datasets: ['DISFA'],
        papers: [['Bilateral ordinal regression', 'Bilateral Ordinal Relevance'], ['Dynamic ordinal fields', 'Multi-Instance Dynamic Ordinal Random Fields for Weakly Supervised Facial Behavior']],
        reason: 'A sequence maximum constrains the strongest response while leaving frame intensities unknown. These methods relate a coarse target to frame estimates.',
        check: 'Verify how clips were cut and how their maxima were obtained. Compare the same AUs, folds and frame-level metrics.'
      }
    },
    expression: {
      natural: {
        label: 'Naturally ambiguous class labels',
        papers: [['SCN', 'Suppressing Uncertainties'], ['EAC', 'Learn from All: Erasing']],
        reason: 'Compare methods that account for uncertainty in the supplied labels. Retain the standard test partition and document how votes become class labels.',
        check: 'Match the class set and backbone. Keep results on natural ambiguity separate from experiments with injected noise.'
      },
      partial: {
        label: 'Some labelled and some unlabelled faces',
        papers: [['Ada-CM', 'Towards Semi-Supervised Deep Facial'], ['ReMoP', 'Towards Regularized Mixture']],
        reason: 'Start with the same labelled subset and unlabelled pool for each method. Report class balance alongside the fraction of labelled images.',
        check: 'Record random seeds, pseudo-label thresholds and the validation budget. A larger external pool changes the comparison.'
      },
      synthetic: {
        label: 'Artificially corrupted labels',
        papers: [['Dynamic label noise suppression', 'Dynamic Label Noise Suppression'], ['Frequency-guided expert modulation', 'Frequency-Guided Expert Modulation']],
        reason: 'These studies include symmetric noise experiments. Fix the clean split and corruption seed before changing the method.',
        check: 'Record the noise rate, transition rule and validation labels. Report synthetic corruption separately from real annotation disagreement.'
      },
      votes: {
        label: 'Multiple votes per face',
        datasets: ['FER+'],
        papers: [['Crowd label distributions', 'Training deep networks for facial expression recognition with crowd']],
        reason: 'Keep the distribution of votes and compare it with a majority-vote target trained on the same faces.',
        check: 'Document the tie rule, class mapping and any discarded votes. Evaluate both models on identical test targets.'
      }
    },
    pain: {
      max: {
        label: 'Maximum pain level per video',
        papers: [['WSDA', 'Deep Weakly Supervised Domain Adaptation'], ['WSDA-OR', 'Deep domain adaptation with ordinal']],
        reason: 'These domain adaptation experiments use the maximum frame label as a sequence target on a six-level scale. Confirm that you have compatible source data.',
        check: 'Preserve the ordinal conversion, I3D features and leave-one-subject-out folds. Match MAE with MAE and keep the correlation measures separate.'
      }
    },
    binary: {
      video: {
        label: 'One pain label per video',
        papers: [['Multiple instance learning', 'Weakly supervised pain localization using']],
        reason: 'Treat each video as a bag of frames. The review compares videos with observer pain intensity (OPI) of zero against those rated at least three.',
        check: 'Verify the threshold, which videos were excluded and the held-out subject. A video decision does not measure frame-level intensity accuracy.'
      }
    }
  };

  const target = id('base-task');
  const dataset = id('base-dataset');
  const labels = id('base-labels');
  function match() {
    const choice = examples[target.value][labels.value];
    const refs = choice.papers.map(([name, prefix]) => {
      const paper = studies.find(r => r.title.startsWith(prefix));
      if (!paper) return el('p', 'Check the bibliography for ', name, '.');
      const row = el('p', link(name + ' ↗', paper.paper_url), ' · ' + paper.venue + ' ' + paper.year);
      if (paper.code_url) row.append(' · ', link('Code', paper.code_url));
      return row;
    });
    let check = choice.check;
    if (labels.value === 'random') check += dataset.value === 'DISFA'
      ? ' Use three subject-independent folds on DISFA.'
      : ' Use the official BP4D train and validation partitions.';
    const actions = block('actions', link('Browse ' + dataset.value + ' papers ↗', '?q=' + encodeURIComponent(dataset.value) + '#library'));
    if (choice.tutorial) actions.append(link('2% example ↓', '#tutorial'));
    id('baseline-results').replaceChildren(block('tool-result',
      el('article', el('h3', 'Suggested starting ' + (refs.length > 1 ? 'points' : 'point')), ...refs, el('p', choice.reason)),
      el('article', el('h3', 'Before you compare'), el('p', check), actions)));
  }
  function loadLabels(keep) {
    const rows = Object.entries(examples[target.value])
      .filter(([, row]) => !row.datasets || row.datasets.includes(dataset.value))
      .map(([key, row]) => [key, row.label]);
    choices(labels, rows, keep ? labels.value : '');
    match();
  }
  function loadDatasets() {
    choices(dataset, targets[target.value][1].map(d => [d, d]), dataset.value);
    loadLabels(false);
  }
  choices(target, Object.entries(targets).map(([key, [name]]) => [key, name]));
  target.onchange = loadDatasets;
  dataset.onchange = () => loadLabels(true);
  labels.onchange = match;
  loadDatasets();

  // Dataset profiles are derived from the benchmark records, so each fact
  // can be traced back to a protocol and an original results table.
  const taskName = {AU: 'AU detection', Expression: 'Expression recognition', Pain: 'Pain intensity'};
  const unique = items => [...new Set(items)];
  const dsA = id('dataset-a');
  const dsB = id('dataset-b');
  function profile(name) {
    const rows = results.filter(r => r.dataset === name);
    const list = el('dl');
    list.className = 'tool-data';
    function line(heading, ...content) {
      list.append(el('dt', heading), el('dd', ...content));
    }
    line('Reported metrics', unique(rows.map(r => r.metric)).join(', '));
    for (const protocol of unique(rows.map(r => r.protocol))) {
      const group = rows.filter(r => r.protocol === protocol);
      line(unique(group.map(r => r.method)).join(' · '), protocol, ' ', link(group[0].source + ' ↗', group[0].source_url));
    }
    return el('article', el('h3', name), el('p', taskName[rows[0].task] + ' · ' + rows.length + ' reported values'), list,
      block('actions', benchmarkLink(name), link('Find papers ↗', '?q=' + encodeURIComponent(name) + '#library')));
  }
  function compareDatasets() {
    const a = results.find(r => r.dataset === dsA.value);
    const b = results.find(r => r.dataset === dsB.value);
    const out = id('dataset-results');
    if (a === b) {
      out.replaceChildren(note('Choose a second dataset', 'Select two different datasets to compare the recorded protocols.', true));
      return;
    }
    const text = a.task !== b.task
      ? 'These results measure different targets. Choose the dataset that supports the prediction you want to make.'
      : a.task === 'AU'
        ? 'The external-data experiments cover different AU sets. Check the shared AUs and averaging rule before designing a transfer study.'
        : 'The class counts differ. Map the common classes and repeat evaluation before drawing conclusions across datasets.';
    out.replaceChildren(block('tool-result', profile(a.dataset), profile(b.dataset)), note('Across datasets', text));
  }
  for (const select of [dsA, dsB]) {
    choices(select, datasets.map(d => [d, d]), select === dsA ? 'DISFA' : 'BP4D');
    select.onchange = compareDatasets;
  }
  compareDatasets();

  const first = id('check-a');
  const second = id('check-b');
  const pair = id('tex-pair');
  const group = id('tex-group');
  const fields = ['dataset', 'task', 'setting', 'metric', 'protocol'];
  function differences(a, b) {
    return fields.filter(field => a[field] !== b[field]);
  }
  function resultCard(r) {
    return el('article', el('h3', r.method + ' · ' + r.value + ' ' + r.metric), el('p', r.dataset + ' · ' + taskName[r.task]),
      el('p', r.protocol), block('actions', link('Original paper ↗', r.paper_url), link(r.source + ' ↗', r.source_url)));
  }
  function rowLabel(r) {
    const budget = r.protocol.match(/^(\d+%) labels/);
    return [r.dataset, r.method, budget && budget[1] + ' labels', r.value + ' ' + r.metric].filter(Boolean).join(' · ');
  }
  function check() {
    const a = results[first.value];
    const b = results[second.value];
    const diff = differences(a, b);
    const messages = {
      dataset: 'The datasets differ.',
      task: 'The prediction targets differ.',
      setting: 'The supervision settings differ.',
      metric: 'The metrics measure different quantities.',
      protocol: 'The annotation budget, training data or evaluation protocol differs.'
    };
    if (a.dataset === b.dataset && [a, b].every(r => /^\d+% labels/.test(r.protocol))) {
      messages.protocol = 'The labelled fractions differ. Use this pair to study the label budget, not to rank methods.';
    }
    let status;
    if (a === b) {
      status = note('Same result selected twice', 'Choose a different second observation to check a pair.', true);
    } else if (diff.length) {
      status = note('Keep these results separate', diff.map(f => messages[f]).join(' '), true);
    } else if (a.protocol.includes('Backbones differ')) {
      status = note('Shared protocol, different backbones', 'Report both architectures. The observed difference cannot be attributed to the training method alone.');
    } else {
      status = note('Recorded fields match', 'Check the original splits, preprocessing, averaging and extra training data before interpreting any difference.');
    }
    id('check-results').replaceChildren(block('tool-result', resultCard(a), resultCard(b)), status);
    pair.disabled = a === b || diff.length > 0;
    const matched = results.filter(r => differences(a, r).length === 0);
    group.textContent = 'First protocol · ' + matched.length + ' ' + (matched.length === 1 ? 'row' : 'rows') + ' (.tex) ↓';
    group.hidden = !pair.disabled && matched.length === 2;
    group.onclick = () => downloadTable(matched);
    pair.onclick = () => { if (!pair.disabled) downloadTable([a, b]); };
  }
  for (const select of [first, second]) {
    for (const name of datasets) {
      const group = el('optgroup');
      group.label = name;
      results.forEach((r, i) => {
        if (r.dataset === name) group.append(new Option(rowLabel(r), i));
      });
      select.append(group);
    }
    select.onchange = check;
  }
  const example = results.filter(r => r.dataset === 'RAF-DB');
  first.value = String(results.indexOf(example[0] || results[0]));
  second.value = String(results.indexOf(example[1] || results[1]));
  check();

  // Plain LaTeX snippet with no extra packages. The comments preserve the
  // study and table references even when the result file is shared separately.
  function latex(text) {
    const special = {'\\': '\\textbackslash{}', '~': '\\textasciitilde{}', '^': '\\textasciicircum{}', '·': '--'};
    return text.replace(/[\\~^·%$_#&{}]/g, char => special[char] || '\\' + char);
  }
  function downloadTable(rows) {
    const r = rows[0];
    const source = [...document.querySelectorAll('link[rel="canonical"]')][0]?.href;
    const lines = [
      '% Published results, not independent replications. Check protocols and add citations before publication.',
      '% Guide: ' + (source || 'https://praveena2j.github.io/weak-supervision/'),
      '% Use studies.bib for the original papers. Use survey.bib for the review and its synthesis.',
      ...unique(rows.map(row => '% ' + row.source + ': ' + row.source_url)),
      ...(rows.some(row => row.source.startsWith('Review')) ? ['% Source table: \\cite{praveen2026weakly} https://doi.org/10.1109/TAFFC.2026.3677128'] : []),
      '\\begin{table}[htbp]',
      '  \\centering',
      '  \\caption{' + latex(taskName[r.task] + ' on ' + r.dataset + '. ' + r.protocol) + '}',
      '  \\begin{tabular}{lr}',
      '    \\hline',
      '    Method & ' + latex(r.metric) + ' \\\\',
      '    \\hline'
    ];
    for (const row of rows) {
      const key = citations[row.paper_url]?.key;
      lines.push('    % ' + (key ? '\\cite{' + key + '} ' : '') + row.paper_url,
        '    ' + latex(row.method) + ' & ' + latex(row.value) + ' \\\\');
    }
    lines.push('    \\hline', '  \\end{tabular}', '\\end{table}', '');
    const a = document.createElement('a');
    a.download = [r.dataset, r.metric.replace(/[^a-z0-9]/gi, ''), 'results.tex'].join('-');
    a.href = URL.createObjectURL(new Blob([lines.join('\n')], {type:'application/x-tex;charset=utf-8'}));
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 5000);
  }

  const tools = {'#tools': 'open-baseline', '#dataset-comparison': 'open-datasets', '#protocol-check': 'open-checker'};
  function activate(hash) {
    if (!Object.hasOwnProperty.call(tools, hash)) return;
    for (const [anchor, name] of Object.entries(tools)) {
      const button = id(name);
      button.setAttribute('aria-pressed', String(hash === anchor));
      id(button.getAttribute('aria-controls')).hidden = hash !== anchor;
    }
  }
  for (const [hash, name] of Object.entries(tools)) {
    id(name).onclick = () => {
      activate(hash);
      if (location.protocol !== 'file:') history.replaceState(null, '', hash);
    };
  }
  window.addEventListener('hashchange', () => activate(location.hash));
  activate(Object.hasOwnProperty.call(tools, location.hash) ? location.hash : '#tools');
  id('tool-switch').hidden = false;
})();
