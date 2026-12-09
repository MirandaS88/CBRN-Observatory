/* Observatory v2 pages. Reads ../data/site_data.json (built from the master by data/build_site_data.py).
   All document text is inserted with textContent, never as HTML. */
(function () {
  'use strict';
  const PAGE = document.body.dataset.page;
  // Light/dark switch: add ?theme=dark to any page address for the dark version.
  const STYLE = new URLSearchParams(location.search).get('theme') === 'dark' ? 'dark' : '';
  if (STYLE) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = 'v2-dive.css'; document.head.append(l); }
  document.addEventListener('click', e => {
    if (!STYLE) return; const a = e.target.closest('a[href]'); if (!a) return; const h = a.getAttribute('href');
    if (/^[a-z]+\.html/.test(h)) { e.preventDefault(); const [pg, hash] = h.split('#'); location.href = pg + '?theme=dark' + (hash ? '#' + hash : ''); }
  });
  const $ = (s, r = document) => r.querySelector(s);
  function el(tag, attrs, ...kids) {
    const n = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs || {})) {
      if (v === null || v === undefined || v === false) continue;
      if (k === 'class') n.className = v;
      else if (k === 'text') n.textContent = v;
      else if (k.startsWith('on')) n.addEventListener(k.slice(2), v);
      else n.setAttribute(k, v === true ? '' : v);
    }
    for (const k of kids.flat()) if (k !== null && k !== undefined && k !== false) n.append(k.nodeType ? k : document.createTextNode(String(k)));
    return n;
  }
  let SHORT = {}, FW = [], CARDS = [], XORDER = [], TAG = {};
  const GROUP_TEXT = {"Assessing biological risk": "How the document tests whether a model could help someone cause biological harm.", "Decisions and checks": "What happens once a risk is found, who decides, and who checks the decision.", "Safeguards around deployment": "Protections once the model is in use: monitoring, access controls, security, and testing of safeguards."};
  const GROUPS = [['Assessing biological risk', ['A1', 'A2', 'A3', 'A4', 'A5', 'A6', 'A7']], ['Decisions and checks', ['B1', 'B2', 'B3', 'B4']], ['Safeguards around deployment', ['C1', 'C2', 'C3a', 'C3b', 'C4', 'C5', 'C6']]];
  const LABEL_TEXT = { Bio: 'For biology specifically', CBRN: 'Only for CBRN as a block, or no risk named', Declined: 'Considered and declined, with a reason' };
  const NOQUOTE = 'Quote not yet linked in this draft.';
  let D, H;
  const ROLE = { a: 'fw1', b: 'card1', c: 'fw2', d: 'card2' };
  const K = id => (D && D.labels && D.labels.defaults && D.labels.defaults[ROLE[id]]) || id;  // default selections; blinded builds supply their own
  function docName(company, name) {
    let n = String(name || '');
    for (const p of [company + "'s ", company + '\u2019s ', company + ' ']) if (n.startsWith(p)) { n = n.slice(p.length); break; }
    return n;
  }

  const routeIcon = () => { const s = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); s.setAttribute('width', '26'); s.setAttribute('height', '26'); s.setAttribute('viewBox', '0 0 22 22'); s.setAttribute('aria-hidden', 'true');
    s.innerHTML = '<circle cx="11" cy="11" r="9.5" fill="none" stroke="#45464B" stroke-width="1.6"/><path d="M6.5 13.5c0-3 2-5 5-5h4m-2.2-2.4 2.4 2.4-2.4 2.4" fill="none" stroke="#45464B" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'; return s; };
  const noExIcon = () => { const s = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); s.setAttribute('width', '26'); s.setAttribute('height', '26'); s.setAttribute('viewBox', '0 0 22 22'); s.setAttribute('aria-hidden', 'true');
    s.innerHTML = '<circle cx="11" cy="11" r="9.5" fill="none" stroke="#45464B" stroke-width="1.6"/><path d="M6.5 11h9" stroke="#45464B" stroke-width="2" stroke-linecap="round"/>'; return s; };

  // ---------- shared panel
  function panel(bar, who, title, stateNode, sections) {
    const p = $('#panel'); p.replaceChildren();
    p.append(el('div', { class: 'panel-bar' }, el('span', { text: 'From the document' }), el('span', { text: bar || '' })));
    const inner = el('div', { class: 'panel-in' }, el('div', { class: 'who', text: who }), el('h2', { text: title }));
    if (stateNode) inner.append(stateNode);
    sections.forEach(s => s && inner.append(s));
    p.append(inner);
  }
  function sec(head, ...nodes) { return el('div', { class: 'sec' }, el('h3', { text: head }), ...nodes); }
  function copyText(t, btn) {
    const done = () => { const o = btn.textContent; btn.textContent = 'Copied'; setTimeout(() => { btn.textContent = o; }, 1400); };
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(t).then(done, () => fallback());
    else fallback();
    function fallback() { const a = el('textarea', { style: 'position:fixed;opacity:0' }); a.value = t; document.body.append(a); a.select(); try { document.execCommand('copy'); done(); } catch (e) {} a.remove(); }
  }
  // who: [company, document] for the citation line
  function quotes(list, emptyText, who) {
    if (!list || !list.length) return [el('p', { class: 'muted', text: emptyText })];
    return list.map(e => {
      const src = who ? who[0] + ', ' + who[1] + (e.section ? ', ' + e.section : '') : e.locator;
      const cite = '“' + e.quote + '”\n— ' + src + (e.accessed ? ', accessed ' + e.accessed : '') + (e.id ? ' (' + e.id + ')' : '');
      const b = el('button', { type: 'button', class: 'copy', text: 'Copy quote + citation' }); b.addEventListener('click', () => copyText(cite, b));
      return el('blockquote', { class: 'quote' }, '“' + e.quote + '”', el('span', { class: 'loc', text: e.locator + (e.id ? ' (' + e.id + ')' : '') }), b);
    });
  }
  function links(url, extra) {
    const box = el('div', { class: 'sec links' });
    if (url) box.append(el('a', { href: url, target: '_blank', rel: 'noopener', text: 'Read the source document ↗' }));
    if (extra) box.append(extra);
    return box;
  }
  function hd(id, align) {
    const c = H[id]; const tid = 'tip-' + PAGE + '-' + id;
    return el('button', { type: 'button', class: 'hd' + (align ? ' ' + align : ''), 'aria-describedby': tid }, c.header, el('span', { class: 'tip', role: 'tooltip', id: tid, text: c.hover }));
  }
  // normative cell description
  function describe(id, c) {
    c = c || {};
    if (id === 'B2') { const has = (c.decides && c.decides !== 'Not stated') || (c.reviews && c.reviews !== 'Not stated'); return { kind: has ? 'text' : 'blank', text: (c.decides || 'Not stated') + ' / ' + (c.reviews || 'Not stated'), value: c.text || 'Not stated', marked: has }; }
    if (id === 'B3') {
      if (c.mark === 'route') return { kind: 'route', value: 'A route to set a commitment aside is stated' + (c.detail === 'can apply to a threshold' ? ', and it can reach a threshold' : ''), sub: c.detail === 'can apply to a threshold' ? 'threshold' : '', marked: true };
      if (c.mark === 'none') return { kind: 'none', value: 'The document rules out exceptions', marked: true };
      return { kind: 'blank', value: 'Nothing stated', marked: false };
    }
    if (c.label) return { kind: 'chip', label: c.label, sub: c.detail || '', value: LABEL_TEXT[c.label] + (c.detail ? ' (' + c.detail + ')' : ''), marked: true };
    return { kind: 'blank', value: 'Not stated', marked: false };
  }
  function stateBox(v) {
    const b = el('div', { class: 'state' });
    if (v.kind === 'chip') b.append(el('span', { class: 'chip ' + v.label, text: v.label }));
    else if (v.kind === 'route') b.append(routeIcon());
    else if (v.kind === 'none') b.append(noExIcon());
    else if (v.kind === 'blank') b.append(el('span', { class: 'ring', 'aria-hidden': 'true' }));
    b.append(v.value);
    return b;
  }
  function normPanel(doc, id) {
    const r = D.normative[doc]; const c = r.cells[id] || {}; const v = describe(id, c);
    const grp = GROUPS.find(g => g[1].includes(id))[0];
    panel(grp, r.company + ' · ' + docName(r.company, r.document), H[id].header, stateBox(v), [
      sec('What the document says', ...quotes(c.evidence, v.marked ? NOQUOTE : 'Nothing in this document addresses this area.', [r.company, docName(r.company, r.document)])),
      sec('What we look for', el('p', { text: H[id].hover })),
      links(r.source_url, el('a', { href: 'compare.html#' + encodeURIComponent(doc), text: 'Put this document side by side with others →' })),
    ]);
  }

  // ---------- crosswalk
  function crosswalk() {
    const P = D.provisions; const S = { full: ['full', 'Addressed'], part: ['part', 'Partly addressed'], none: ['', 'Not addressed'], na: ['na', 'No chemical or biological content'] };
    const rows = XORDER.map(id => ({ id, company: D.crosswalk[id].company, framework: docName(D.crosswalk[id].company, D.crosswalk[id].framework), tag: TAG[id], st: P.map(p => D.crosswalk[id].cover[p.key]) }))
      .concat(D.nulls.map(n => ({ id: n.id, company: n.company, framework: docName(n.company, n.framework), st: P.map(() => 'na'), url: n.source_url })));
    let sel = K('a') + '|m41';
    const q = $('#q'), scope = $('#scope');
    function select(id, key) {
      sel = id + '|' + key; draw();
      const pi = P.findIndex(p => p.key === key); const p = P[pi]; const row = rows.find(r => r.id === id); const v = row.st[pi]; const x = D.crosswalk[id];
      const st = el('div', { class: 'state' }, el('span', { class: 'mark ' + S[v][0], 'aria-hidden': 'true' }), S[v][1]);
      let why = [el('p', { text: p.rule })];
      if (x && key === 'm81') { const nm = { ownership: 'ownership', oversight: 'oversight', support_and_monitoring: 'support and monitoring', assurance: 'assurance' }; why.unshift(el('p', { text: x.m81_roles.length ? 'Roles allocated: ' + x.m81_roles.map(k => nm[k]).join(', ') + ' (' + x.m81_roles.length + ' of 4).' : 'No role allocated.' })); }
      if (x && key === 'm13') { const it = x.m13_items; const nm = { changelog_present: 'a changelog', version_number_present: 'a version number', date_present: 'a date', rationale_given: 'a reason for the update' };
        const has = Object.keys(nm).filter(k => it[k] === 'yes').map(k => nm[k]), lacks = Object.keys(nm).filter(k => it[k] !== 'yes').map(k => nm[k]);
        why.unshift(el('p', { text: (has.length ? 'States ' + has.join(', ') + '.' : 'States none of the four.') + (lacks.length ? ' Missing: ' + lacks.join(', ') + '.' : '') })); }
      const says = key === 'm13' ? [el('p', { text: x ? 'Version: ' + x.m13_version + '. Date: ' + x.m13_date + '.' : '' })]
        : quotes(x ? x[key] : [], v === 'na' ? 'This framework has no chemical or biological content, so it is recorded as a documented absence rather than scored.' : v === 'none' ? 'No passage in the document meets this provision.' : NOQUOTE, [row.company, row.framework]);
      panel(p.short, row.company + ' · ' + docName(row.company, row.framework), p.title, st, [
        sec('What the Code asks', el('p', { text: p.ask }), el('p', { class: 'muted', text: p.code + '. Scope: ' + p.scope.toLowerCase() + '.' })),
        sec('What the framework says', ...says),
        sec('Why this assessment', ...why),
        links(x ? x.source_url : row.url, el('a', { href: 'practice.html', text: 'Good practice on biological risk →' })),
      ]);
    }
    function draw() {
      const term = q.value.trim().toLowerCase(); const sc = scope.value;
      const cols = P.map((p, i) => ({ p, i })).filter(c => sc === 'all' || (sc === 'bio') === (c.p.scope === 'Biological risk only'));
      const shown = rows.filter(r => !term || (r.company + ' ' + r.framework).toLowerCase().includes(term));
      $('#count').textContent = shown.length + ' of ' + rows.length + ' frameworks';
      const nb = cols.filter(c => c.p.scope === 'Biological risk only').length, nw = cols.length - nb;
      const t = el('table', {}, el('thead', {},
        el('tr', { class: 'grp' }, el('th', { class: 'first blank', scope: 'col' }), nb ? el('th', { colspan: nb, scope: 'colgroup', text: 'Biological risk' }) : null, nw ? el('th', { colspan: nw, class: 'g2', scope: 'colgroup', text: 'Whole document' }) : null),
        el('tr', {}, el('th', { class: 'first', scope: 'col', text: 'Framework' }), cols.map(c => el('th', { scope: 'col' }, el('span', { class: 'code', text: c.p.short }), c.p.title)))));
      const tb = el('tbody');
      shown.forEach(r => {
        const on = sel.split('|')[0] === r.id;
        const tr = el('tr', { class: (on ? 'on ' : '') + (r.st[0] === 'na' ? 'muted' : '') },
          el('td', { class: 'first' }, el('b', { text: r.company }), el('span', { text: r.framework }), r.tag ? el('span', { class: 'tag', text: r.tag }) : null));
        cols.forEach(c => { const v = r.st[c.i]; const key = r.id + '|' + c.p.key;
          tr.append(el('td', { class: 'c' }, el('button', { type: 'button', 'aria-pressed': key === sel ? 'true' : 'false', 'aria-label': r.company + ', ' + r.framework + ': ' + c.p.title + ': ' + S[v][1], onclick: () => select(r.id, c.p.key) }, el('span', { class: 'mark ' + S[v][0] })))); });
        tb.append(tr);
      });
      t.append(tb); $('#table').replaceChildren(t);
    }
    q.addEventListener('input', draw); scope.addEventListener('change', draw);
    select(K('a'), 'm41');
  }

  // ---------- full grid (all documents)
  function allDocs() {
    let view = location.hash === '#cards' ? 'C' : 'F'; const sel = { F: K('a') + '|C3b', C: K('b') + '|A2' };
    const q = $('#q'), topic = $('#topic');
    function tabs() { document.querySelectorAll('.tabs button').forEach(b => b.setAttribute('aria-selected', b.dataset.v === view ? 'true' : 'false')); }
    document.querySelectorAll('.tabs button').forEach(b => b.addEventListener('click', () => { view = b.dataset.v; tabs(); draw(); const [d, a] = sel[view].split('|'); normPanel(d, a); }));
    function draw() {
      const docs = (view === 'F' ? FW : CARDS); const term = q.value.trim().toLowerCase();
      const shown = docs.filter(k => !term || (D.normative[k].company + ' ' + D.normative[k].document + ' ' + (SHORT[k] || '')).toLowerCase().includes(term));
      $('#count').textContent = shown.length + ' of ' + docs.length + (view === 'F' ? ' frameworks' : ' system cards');
      const groups = GROUPS.filter(g => topic.value === 'all' || topic.value === g[0]);
      const ids = groups.flatMap(g => g[1]);
      const t = el('table', {}, el('thead', {},
        el('tr', { class: 'grp' }, el('th', { class: 'first blank' }), el('th', { class: 'blank' }), groups.map((g, i) => el('th', { colspan: g[1].length, scope: 'colgroup', class: i % 2 ? 'g2' : '', text: g[0] }))),
        el('tr', {}, el('th', { class: 'first', scope: 'col', text: view === 'F' ? 'Framework' : 'System card' }), el('th', { scope: 'col' }, el('span', { class: 'code', text: 'Bio' }), 'areas'),
          ids.map((id, i) => el('th', { scope: 'col' }, hd(id, i < 2 ? 'l' : i > ids.length - 3 ? 'r' : ''))))));
      const tb = el('tbody');
      shown.forEach(k => {
        const r = D.normative[k]; const on = sel[view].split('|')[0] === k;
        let nBio = 0; Object.entries(r.cells).forEach(([id, c]) => { if (c.label === 'Bio' && id !== 'B2' && id !== 'B3') nBio++; });
        const tr = el('tr', { class: on ? 'on' : '' }, el('td', { class: 'first' }, el('b', { text: view === 'F' ? r.company : SHORT[k] }), el('span', { text: view === 'F' ? docName(r.company, r.document) : r.company + ' system card' })),
          el('td', { class: 'num' }, el('b', { text: String(nBio) }), 'of 16'));
        ids.forEach(id => {
          const v = describe(id, r.cells[id]); const key = k + '|' + id;
          const inner = v.kind === 'chip' ? [el('span', { class: 'chip ' + v.label, text: v.label }), v.sub ? el('span', { class: 'detail', text: v.sub }) : null]
            : v.kind === 'route' ? [routeIcon(), v.sub ? el('span', { class: 'detail', text: v.sub }) : null]
            : v.kind === 'none' ? [noExIcon()]
            : v.kind === 'text' ? [el('span', { style: 'font-size:12.5px;line-height:1.3', text: v.text })]
            : [el('span', { class: 'ring', 'aria-hidden': 'true' })];
          tr.append(el('td', { class: 'c' }, el('button', { type: 'button', 'aria-pressed': key === sel[view] ? 'true' : 'false', 'aria-label': r.company + ', ' + r.document + ': ' + H[id].header + ': ' + v.value,
            onclick: () => { sel[view] = key; draw(); normPanel(k, id); } }, ...inner)));
        });
        tb.append(tr);
      });
      t.append(tb); $('#table').replaceChildren(t);
    }
    q.addEventListener('input', draw); topic.addEventListener('change', draw);
    tabs(); draw(); const [d, a] = sel[view].split('|'); normPanel(d, a);
  }

  // ---------- overview by area
  function practice() {
    let view = 'F'; const sel = { F: K('a') + '|A4', C: K('b') + '|A2' };
    function tabs() { document.querySelectorAll('.tabs button').forEach(b => b.setAttribute('aria-selected', b.dataset.v === view ? 'true' : 'false')); }
    document.querySelectorAll('.tabs button').forEach(b => b.addEventListener('click', () => { view = b.dataset.v; tabs(); draw(); const [d, a] = sel[view].split('|'); normPanel(d, a); }));
    function nameBtn(k, id, cls, sub, valueText) {
      const key = k + '|' + id;
      return el('button', { type: 'button', class: 'name ' + cls, 'aria-pressed': key === sel[view] ? 'true' : 'false', 'aria-label': SHORT[k] + ': ' + H[id].header + ': ' + valueText,
        onclick: () => { sel[view] = key; draw(); normPanel(k, id); } }, SHORT[k], sub ? el('small', { text: sub }) : null);
    }
    function draw() {
      const docs = view === 'F' ? FW : CARDS; const box = $('#areas'); box.replaceChildren();
      GROUPS.forEach(([gname, ids]) => {
        const g = el('section', { class: 'grp' }, el('h2', { text: gname }), el('p', { class: 'grp-text', text: GROUP_TEXT[gname] }));
        ids.forEach(id => {
          const lines = []; let ns = '';
          if (id === 'B2') {
            const by = {}; docs.forEach(k => { const c = D.normative[k].cells.B2 || {}; const r = c.reviews || 'Not stated'; (by[r] = by[r] || []).push(nameBtn(k, id, 'Plain', '', c.text || '')); });
            Object.keys(by).sort((a, b) => (a === 'Not stated') - (b === 'Not stated')).forEach(r => lines.push(['Reviewed by: ' + r, by[r]]));
            ns = 'who decides and who reviews';
          } else if (id === 'B3') {
            const route = [], noex = []; docs.forEach(k => { const c = D.normative[k].cells.B3 || {}; if (c.mark === 'route') route.push(nameBtn(k, id, 'Plain', c.detail === 'can apply to a threshold' ? 'threshold' : '', 'route stated')); else if (c.mark === 'none') noex.push(nameBtn(k, id, 'Plain', '', 'no exceptions')); });
            if (route.length) lines.push(['Route stated', route]); if (noex.length) lines.push(['No exceptions', noex]);
            const silent = docs.filter(k => !['route', 'none'].includes((D.normative[k].cells.B3 || {}).mark)).map(k => nameBtn(k, id, 'NS', '', 'nothing stated'));
            if (silent.length) lines.push(['Not stated', silent]); ns = silent.length ? '' : 'all ' + docs.length + ' say something';
          } else {
            const by = { Bio: [], CBRN: [], Declined: [] }; let n = 0;
            docs.forEach(k => { const c = D.normative[k].cells[id] || {}; if (c.label) { by[c.label].push(nameBtn(k, id, c.label, c.detail || '', c.label)); n++; } });
            ['Bio', 'CBRN', 'Declined'].forEach(L => { if (by[L].length) lines.push([L, by[L]]); });
            const none = docs.filter(k => !(D.normative[k].cells[id] || {}).label).map(k => nameBtn(k, id, 'NS', '', 'not stated'));
            if (none.length) lines.push(['Not stated', none]); ns = none.length ? '' : 'all ' + docs.length + ' address it';
          }
          g.append(el('div', { class: 'area' }, el('div', { class: 'area-top' }, hd(id, 'l'), el('span', { class: 'ns', text: ns })),
            lines.length ? lines.map(([k, items]) => el('div', { class: 'line' }, el('span', { class: 'k', text: k }), items)) : el('p', { class: 'muted', style: 'margin:0', text: 'No document addresses this area.' })));
        });
        box.append(g);
      });
    }
    tabs(); draw(); const [d, a] = sel[view].split('|'); normPanel(d, a);
  }

  // ---------- side by side
  function compare() {
    let chosen = ['a', 'b', 'c', 'd'].map(K);
    const fromHash = decodeURIComponent(location.hash.slice(1)); if (fromHash && D.normative[fromHash]) chosen = [fromHash];
    const hide = $('#hide');
    function picks() {
      const mk = k => el('button', { type: 'button', class: 'pick', 'aria-pressed': chosen.includes(k) ? 'true' : 'false', disabled: !chosen.includes(k) && chosen.length >= 4,
        onclick: () => { chosen = chosen.includes(k) ? chosen.filter(x => x !== k) : chosen.concat(k); picks(); draw(); } }, SHORT[k]);
      $('#pickF').replaceChildren(el('span', { class: 'k', text: 'Frameworks' }), ...FW.map(mk));
      $('#pickC').replaceChildren(el('span', { class: 'k', text: 'System cards' }), ...CARDS.map(mk));
    }
    function cell(k, id) {
      const c = D.normative[k].cells[id] || {}; const v = describe(id, c);
      if (!v.marked) return { has: false, node: el('td', { class: 'ns', text: 'Not stated' }) };
      const head = v.kind === 'chip' ? el('span', { class: 'chip ' + v.label, text: v.label }) : v.kind === 'route' ? el('span', { class: 'chip Plain', text: 'Route stated' }) : v.kind === 'none' ? el('span', { class: 'chip Plain', text: 'No exceptions' }) : el('span', { class: 'chip Plain', text: 'Roles named' });
      const sub = v.kind === 'text' ? c.text : v.sub; const e = (c.evidence || [])[0];
      let qt = e ? e.quote : ''; const cut = qt.length > 260; if (cut) qt = qt.slice(0, 260).replace(/\s+\S*$/, '') + ' …';
      let qn = null;
      if (e) {
        const txt = el('span', { text: '“' + qt + '”' });
        const more = cut ? el('button', { type: 'button', class: 'more', text: 'Show full quote' }) : null;
        if (more) more.addEventListener('click', () => { const open = more.textContent === 'Show less'; txt.textContent = '“' + (open ? qt : e.quote) + '”'; more.textContent = open ? 'Show full quote' : 'Show less'; });
        const r = D.normative[k]; const who = [r.company, docName(r.company, r.document)];
        const cb = quotes([e], '', who)[0].querySelector('.copy');
        qn = el('p', { class: 'q' }, txt, more, el('span', { class: 'loc', text: e.locator }), cb);
      }
      return { has: true, node: el('td', {}, el('div', {}, head, sub ? el('span', { class: 'detail', text: sub }) : null),
        qn || el('p', { class: 'q muted', text: NOQUOTE })) };
    }
    function draw() {
      if (!chosen.length) { $('#cmp').replaceChildren(el('p', { class: 'empty-state', text: 'Choose at least one document.' })); $('#count').textContent = ''; return; }
      const t = el('table', {}, el('thead', {}, el('tr', {}, el('th', { class: 'area', scope: 'col', text: 'What we look for' }),
        chosen.map(k => el('th', { scope: 'col' }, el('b', { text: SHORT[k] }), el('span', { text: k.startsWith('L2-') ? D.normative[k].company + ' system card' : docName(D.normative[k].company, D.normative[k].document) }))))));
      const tb = el('tbody'); let shown = 0, total = 0;
      GROUPS.forEach(([gname, ids], gi) => {
        const rows = [];
        ids.forEach(id => { total++; const cells = chosen.map(k => cell(k, id)); if (hide.checked && !cells.some(c => c.has)) return; shown++;
          rows.push(el('tr', {}, el('th', { class: 'area', scope: 'row' }, hd(id, 'l')), cells.map(c => c.node))); });
        if (rows.length) { tb.append(el('tr', { class: 'g' + (gi % 2 ? ' g2' : '') }, el('th', { colspan: chosen.length + 1, scope: 'colgroup' }, gname, el('span', { class: 'grp-text', text: GROUP_TEXT[gname] })))); rows.forEach(r => tb.append(r)); }
      });
      t.append(tb); $('#cmp').replaceChildren(t);
      $('#count').textContent = 'Showing ' + shown + ' of ' + total + ' areas for ' + chosen.length + ' document' + (chosen.length > 1 ? 's' : '') + (chosen.length >= 4 ? ' (four is the most)' : '');
    }
    hide.addEventListener('change', draw); picks(); draw();
  }

  function home() {
    const cos = new Set([...Object.values(D.normative).map(v => v.company), ...D.nulls.map(n => n.company)]);
    $('#about-tip').textContent = 'Covers ' + (FW.length + D.nulls.length) + ' safety frameworks and ' + CARDS.length + ' system cards from ' + cos.size + ' companies. Data: master dataset ' + D.dataset + ', codebook v0.7.8, still under review. Built by Dr Miranda Smith, Senior Fellow, Pivotal Research Fellowship, with mentorship from Dr Michael Mahar, Centre for Long-Term Resilience.';
  }

  // Hover text sits in one floating box so table edges and scroll areas never cut it off.
  const FT = el('div', { class: 'ftip', 'aria-hidden': 'true' }); document.body.append(FT);
  function showTip(b) {
    const t = b.querySelector('.tip'); if (!t) return;
    FT.textContent = t.textContent; FT.style.display = 'block';
    const r = b.getBoundingClientRect(), w = FT.offsetWidth, hgt = FT.offsetHeight;
    let left = Math.max(8, Math.min(r.left + r.width / 2 - w / 2, innerWidth - w - 8)), topY = r.bottom + 8;
    if (topY + hgt > innerHeight - 8) topY = Math.max(8, r.top - hgt - 8);
    FT.style.left = left + 'px'; FT.style.top = topY + 'px';
  }
  const hideTip = () => { FT.style.display = 'none'; };
  document.addEventListener('mouseover', e => { const b = e.target.closest('.hd'); if (b) showTip(b); else hideTip(); });
  document.addEventListener('focusin', e => { const b = e.target.closest('.hd'); if (b) showTip(b); else hideTip(); });
  document.addEventListener('focusout', hideTip); addEventListener('scroll', hideTip, true);

  const top = $('.top-in');
  if (top) top.append(el('a', { class: 'stylelink', href: (location.pathname.split('/').pop() || 'index.html') + (STYLE ? '' : '?theme=dark') + location.hash,
    style: 'align-self:center;font-size:13px;color:#C9CACD', onclick: e => { e.stopPropagation(); } , text: STYLE ? 'Light' : 'Dark' }));
  // Blinded builds define window.OBS_DATA in site_data.js; the normal site fetches the shared data file.
  const load = window.OBS_DATA ? Promise.resolve(window.OBS_DATA) : fetch('../data/site_data.json').then(r => { if (!r.ok) throw new Error(r.status); return r.json(); });
  load.then(data => {
    D = data; H = {}; data.headers.columns.forEach(c => { H[c.id] = c; });
    if (data.labels) { SHORT = data.labels.short; FW = data.labels.fw; CARDS = data.labels.cards; XORDER = data.labels.xorder; TAG = data.labels.tag || {}; }
    if (data.banner) { const b = $('.eyebrow'); if (b) b.after(el('p', { class: 'note', style: 'font-weight:600;margin-top:10px', text: data.banner })); }
    document.querySelectorAll('[data-generated]').forEach(n => { n.textContent = data.dataset; });
    ({ home, crosswalk, all: allDocs, practice, compare })[PAGE]();
  }).catch(err => {
    const m = $('main') || document.body;
    m.prepend(el('p', { class: 'note', text: 'The data could not be loaded (' + err.message + '). If you opened this file directly from your computer, serve the folder instead, for example with: python3 -m http.server' }));
  });
})();
