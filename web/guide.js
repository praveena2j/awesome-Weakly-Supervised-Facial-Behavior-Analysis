'use strict';
const $ = s => document.querySelector(s);
const records = JSON.parse($('#records').textContent);
const cards = Array.from(document.querySelectorAll('.item'));
const form = $('#filters');
const params = new URLSearchParams(location.search);
const size = 10;
let page = 1;
let matches = [];
let shareQuery = "";
const normalize = s => s.toLowerCase().replace(/fer\+/g, 'ferplus').replace(/[^a-z0-9]+/g, '');
const searchText = records.map(r => normalize([r.title,r.task,r.task.includes('AU')?'facial action unit':'',r.venue,r.year,r.dataset_notes,r.supervision_setting,r.annotation_budget_notes,r.evaluation_protocol_notes].join(' ')));
function show(scroll = false) {
  const filters = new FormData(form);
  const words = (filters.get('q') || '').trim().split(/\s+/).map(normalize);
  const task = filters.get('task');
  matches = records.map((r,i) => i).filter(i => {
    const r = records[i];
    return (!task || r.task.split(' / ').includes(task)) &&
      (!filters.get('setting') || r.supervision_setting === filters.get('setting')) &&
      (!filters.get('family') || r.prediction_family === filters.get('family')) &&
      (!filters.get('year') || r.year === filters.get('year')) &&
      (!filters.has('code') || r.code_url) && (!filters.has('notes') || r.dataset_notes) &&
      words.every(w => searchText[i].includes(w));
  });
  const n = matches.length, max = Math.max(1,Math.ceil(n/size));
  page = Math.max(1,Math.min(page,max));
  const start = size*(page-1);
  const visible = new Set(matches.slice(start,start+size));
  cards.forEach((el,i) => { el.hidden = !visible.has(i); });
  $('#count').textContent = n ? (start+1)+'–'+Math.min(n,start+size)+' of '+n+(n===1?' paper':' papers') : '0 papers';
  $('#empty').hidden = n>0;
  $('.pager').hidden = max<=1;
  $('#page').textContent = page+' / '+max;
  $('#prev').disabled = page===1;
  $('#next').disabled = page===max;
  $('#export').disabled = !n;
  const query = new URLSearchParams();
  for(const [k,v] of filters) if(v) query.set(k,v);
  if(page>1) query.set('page',String(page));
  const tab = $('#tabs [aria-pressed="true"]');
  if(tab && tab.dataset.group!=='BP4D') query.set('compare',tab.dataset.group);
  const str = query.toString();
  shareQuery = str ? "?" + str : "";
  if(location.protocol!=='file:') history.replaceState(null,'',location.pathname+(str?'?'+str:'')+location.hash);
  if(scroll) $('#selection').scrollIntoView();
  if(!$('#selection').hidden) updateSelection();
}
function choose(name) {
  const tabs = Array.from(document.querySelectorAll('#tabs button'));
  if(!tabs.some(el=>el.dataset.group===name)) name = tabs[0].dataset.group;
  tabs.forEach(el=>el.setAttribute('aria-pressed',String(el.dataset.group===name)));
  document.querySelectorAll('.group').forEach(el=>{el.hidden=el.dataset.group!==name;});
}
for(const el of form.elements) {
  const v=params.get(el.name);
  if(!el.name || !v) continue;
  if(el.type==='checkbox') el.checked = v==='1';
  else if(!el.options || Array.from(el.options).some(o=>o.value===v)) el.value=v;
}
page=Number.parseInt(params.get('page'),10)||1;
form.addEventListener('input',()=>{page=1;show();});
form.addEventListener('submit',e=>e.preventDefault());
form.addEventListener('reset',()=>{page=1;requestAnimationFrame(()=>show());});
$('#prev').onclick=()=>{page--;show(true);};
$('#next').onclick=()=>{page++;show(true);};
$('#tabs').onclick=e=>{if(e.target.dataset.group){choose(e.target.dataset.group);show();}};
$('#export').onclick=()=>{
  const fields=Object.keys(records[0]);
  const origin=document.querySelector('link[rel=canonical]').href+'#library';
  const quote=v=>'"'+v.replaceAll('"','""')+'"';
  const csv=[[...fields,'bibliography_url','taxonomy_doi'],...matches.map(i=>[...fields.map(k=>records[i][k]),origin,'10.1109/TAFFC.2026.3677128'])].map(row=>row.map(quote).join(',')).join('\r\n');
  const a=document.createElement('a');
  a.href=URL.createObjectURL(new Blob([csv+'\r\n'],{type:'text/csv;charset=utf-8'}));
  a.download='facial-affect-'+matches.length+'-papers.csv';
  a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000);
};
async function copyText(button,text) {
  const label=button.textContent;
  try { await navigator.clipboard.writeText(text);button.textContent='Copied ✓'; }
  catch {window.prompt('Copy this text',text);return;}
  button.disabled=true;
  setTimeout(()=>{button.textContent=label;button.disabled=false;},1800);
}
$('#copy').onclick=e=>copyText(e.currentTarget,$('#bib').textContent);
$('#share').onclick=e=>copyText(e.currentTarget,document.querySelector('link[rel=canonical]').href+shareQuery+'#library');
choose(params.get('compare'));
for(const id of ['#tabs','#filters','#export','#copy']) $(id).hidden=false;
show();

// Selection is local to this open page. No researcher queries leave the browser.
const bibliography = JSON.parse($('#bib-data').textContent);
const picks = cards.map(card => card.querySelector('.pick input'));
function updateSelection() {
  const n = picks.filter(el => el.checked).length;
  $('#picked').textContent = n+' selected';
  $('#clear-picks').disabled = $('#pick-bib').disabled = !n;
  $('#pick-matches').disabled = matches.every(i => picks[i].checked);
}
picks.forEach(input => {
  input.parentElement.hidden = false;
  input.addEventListener('change',updateSelection);
});
$('#selection').hidden = false;
$('#pick-matches').onclick = () => {
  matches.forEach(i => {picks[i].checked=true;});
  updateSelection();
};
$('#clear-picks').onclick = () => {
  picks.forEach(el => {el.checked=false;});
  updateSelection();
};
$('#pick-bib').onclick = () => {
  const entries = records.filter((row,i) => picks[i].checked).map(row => bibliography[row.paper_url].bib);
  if (!entries.length) return;
  const a=document.createElement('a');
  const header = '% Selected studies from https://praveena2j.github.io/weak-supervision/\n% Cite original studies for methods and results. Review taxonomy: https://doi.org/10.1109/TAFFC.2026.3677128\n\n';
  a.href=URL.createObjectURL(new Blob([header,entries.join('\n\n'),'\n'],{type:'application/x-bibtex;charset=utf-8'}));
  a.download='facial-affect-'+entries.length+'-studies.bib';
  a.click();
  setTimeout(()=>URL.revokeObjectURL(a.href),5000);
};
updateSelection();
