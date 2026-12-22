/* Exercitia : exercices d'annotation du latin selon les Regulae Latine adnotandi.
 * Le moteur lit les parties déclarées par EXERCITIA.part({...}) dans data/*.js,
 * développe chaque phrase modèle en plusieurs exercices, et garde les résultats
 * dans le localStorage du navigateur. */
'use strict';

const EXERCITIA = window.EXERCITIA = { parts: [], regles: {}, exclues: [] };
EXERCITIA.part = p => EXERCITIA.parts.push(p);

/* ---------- Inventaires ---------- */

const UPOS = {
  NOUN: 'nom commun', PROPN: 'nom propre', PRON: 'pronom', DET: 'déterminant', ADJ: 'adjectif',
  NUM: 'numéral cardinal', VERB: 'verbe', AUX: 'auxiliaire / copule (sum)', ADV: 'adverbe',
  ADP: 'préposition', SCONJ: 'subordonnant', CCONJ: 'coordonnant', PART: 'particule',
  INTJ: 'interjection', PUNCT: 'ponctuation', X: 'autre (mot étranger, mutilé)'
};

const RELS = [
  ['Noyau de la proposition', {
    'nsubj': 'sujet', 'nsubj:pass': 'sujet d\'un verbe passif', 'nsubj:outer': 'sujet de sum quand l\'attribut est une proposition', 'obj': 'objet à l\'accusatif',
    'obl:arg': 'complément exigé à un autre cas (ou datif du destinataire)', 'csubj': 'proposition sujet',
    'csubj:pass': 'proposition sujet d\'un verbe passif', 'ccomp': 'proposition argument (objet)',
    'xcomp': 'argument sans sujet propre / attribut obligatoire', 'root': 'racine'
  }],
  ['Circonstants', {
    'obl': 'complément nominal circonstanciel', 'obl:lmod': 'complément de lieu', 'obl:tmod': 'complément de temps',
    'obl:agent': 'complément d\'agent', 'obl:cmp': 'second terme de comparaison sans verbe',
    'advmod': 'adverbe', 'advmod:lmod': 'adverbe de lieu', 'advmod:tmod': 'adverbe de temps',
    'advmod:neg': 'négation', 'advmod:emph': 'particule d\'emphase',
    'advcl': 'proposition circonstancielle', 'advcl:abs': 'ablatif (ou autre cas) absolu',
    'advcl:pred': 'prédicat secondaire', 'advcl:cmp': 'proposition comparative', 'advcl:relcl': 'relative autonome circonstant'
  }],
  ['Relatives et discours', {
    'acl:relcl': 'relative adnominale', 'csubj:relcl': 'relative autonome sujet', 'ccomp:relcl': 'relative autonome objet',
    'xcomp:relcl': 'relative autonome attribut', 'ccomp:reported': 'discours direct', 'csubj:reported': 'discours direct sujet (verbe passif)',
    'parataxis:reporting': 'verbe d\'opinion en incise'
  }],
  ['Groupe nominal', {
    'nmod': 'complément du nom', 'amod': 'adjectif épithète', 'det': 'déterminant', 'nummod': 'numéral',
    'appos': 'apposition', 'acl': 'proposition complément du nom / participe épithète', 'flat': 'suite plate (nombre composé, grec)',
    'flat:name': 'suite d\'un nom propre', 'flat:redup': 'répétition'
  }],
  ['Mots grammaticaux', {
    'case': 'introducteur d\'un groupe nominal', 'mark': 'introducteur d\'une proposition', 'cc': 'coordonnant', 'cop': 'copule',
    'cop:outer': 'copule dont l\'attribut est une proposition',
    'aux': 'auxiliaire', 'aux:pass': 'auxiliaire du passif', 'fixed': 'expression figée'
  }],
  ['Autres', {
    'conj': 'conjoint', 'conj:expl': 'coordination épitactique', 'parataxis': 'juxtaposition, parenthèse',
    'orphan': 'reste d\'une ellipse', 'discourse': 'connecteur, particule, interjection', 'vocative': 'apostrophe',
    'dislocated': 'thème ou queue qui double un pronom', 'reparandum': 'faux départ', 'punct': 'ponctuation', 'dep': 'mot mutilé'
  }]
];
const GLOSE = {};
RELS.forEach(([, g]) => Object.assign(GLOSE, g));
const RELSET = new Set(Object.keys(GLOSE));
/* Liste d'auto-complétion des relations, créée une fois pour toute la page. */
function listeRels() {
  let d = document.getElementById('liste-rels');
  if (!d) {
    d = el('datalist', { id: 'liste-rels' }, ...Object.keys(GLOSE).map(r => el('option', { value: r }, GLOSE[r])));
    document.body.append(d);
  }
  return d;
}

const FEATVALS = {
  Case: ['Nom', 'Gen', 'Dat', 'Acc', 'Abl', 'Voc', 'Loc'], Gender: ['Masc', 'Fem', 'Neut'], Number: ['Sing', 'Plur'],
  Degree: ['Pos', 'Cmp', 'Sup'], Person: ['1', '2', '3'], Mood: ['Ind', 'Sub', 'Imp'],
  Tense: ['Pres', 'Past', 'Fut', 'Pqp', '(aucun)'], Aspect: ['Imp', 'Perf', 'Prosp'], Voice: ['Act', 'Pass'],
  VerbForm: ['Fin', 'Inf', 'Part', 'Ger', 'Gdv', 'Sup'],
  PronType: ['Prs', 'Dem', 'Rel', 'Int', 'Ind', 'Tot', 'Neg', 'Emp'], NumType: ['Card', 'Ord', 'Dist', 'Mult'],
  Polarity: ['Neg', '(aucun)'], Reflex: ['Yes', '(aucun)'], Poss: ['Yes', '(aucun)'], Abbr: ['Yes', '(aucun)'],
  NumForm: ['Roman', '(aucun)']
};

/* Groupes de relations voisines, pour tirer des distracteurs plausibles. */
const VOISINS = [
  ['nsubj', 'nsubj:pass', 'obj', 'obl:arg', 'obl', 'xcomp'],
  ['obj', 'obl:arg', 'obl', 'obl:lmod', 'xcomp'],
  ['obl', 'obl:arg', 'obl:lmod', 'obl:tmod', 'obl:agent', 'obl:cmp', 'nmod'],
  ['advmod', 'advmod:lmod', 'advmod:tmod', 'advmod:neg', 'advmod:emph', 'discourse'],
  ['ccomp', 'xcomp', 'csubj', 'csubj:pass', 'advcl', 'acl'],
  ['advcl', 'advcl:abs', 'advcl:pred', 'advcl:cmp', 'acl', 'xcomp'],
  ['acl', 'acl:relcl', 'amod', 'nmod', 'advcl:pred'],
  ['acl:relcl', 'csubj:relcl', 'ccomp:relcl', 'advcl:relcl', 'acl'],
  ['nmod', 'amod', 'det', 'nummod', 'appos', 'flat:name'],
  ['case', 'mark', 'cc', 'advmod', 'fixed'],
  ['cop', 'aux', 'aux:pass'],
  ['conj', 'appos', 'parataxis', 'flat', 'orphan'],
  ['ccomp:reported', 'parataxis:reporting', 'parataxis', 'ccomp'],
  ['vocative', 'discourse', 'dislocated', 'appos', 'nsubj'],
];

/* ---------- Utilitaires ---------- */

function hash(s) { let h = 2166136261; for (const c of s) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } return h >>> 0; }
function rng(seed) { let s = seed || 1; return () => { s = Math.imul(s ^ (s >>> 15), 2246822507) + 0x9e3779b9 | 0; s ^= s >>> 13; return ((s >>> 0) % 100000) / 100000; }; }
function melange(arr, seed) { const r = rng(seed); const a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
function el(tag, attrs, ...enfants) {
  const e = document.createElement(tag);
  if (attrs) for (const [k, v] of Object.entries(attrs)) {
    if (k === 'html') e.innerHTML = v; else if (k.startsWith('on')) e.addEventListener(k.slice(2), v);
    else if (v !== false && v != null) e.setAttribute(k, v === true ? '' : v);
  }
  for (const c of enfants.flat()) if (c != null && c !== false) e.append(c instanceof Node ? c : document.createTextNode(c));
  return e;
}
/* Mini-markdown : *latin*, **gras**, `code`, listes « - », paragraphes, blocs ``` … ```. */
function fmtLigne(s, liens = true) {
  const r = esc(s)
    .replace(/`([^`]+)`/g, '<code>$1</code>')
    .replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>')
    .replace(/\*([^*]+)\*/g, '<em class="la">$1</em>');
  return liens ? r.replace(/\b([A-Z]{2,4}-\d{1,2})\b/g, '<a href="#/ref/$1" class="lien-regle">$1</a>') : r;
}
function fmt(s) {
  if (!s) return '';
  const codes = [];
  const src = String(s).trim().replace(/```\n?([\s\S]*?)\n?```/g, (m, c) => `\n\n\u0000${codes.push(c) - 1}\u0000\n\n`);
  const blocs = src.trim().split(/\n\s*\n/).filter(b => b.trim());
  return blocs.map(b => {
    const k = b.trim().match(/^\u0000(\d+)\u0000$/);
    if (k) return '<pre class="code">' + esc(codes[+k[1]]) + '</pre>';
    const lignes = b.split('\n');
    if (lignes.every(l => /^\s*- /.test(l))) return '<ul>' + lignes.map(l => '<li>' + fmtLigne(l.replace(/^\s*- /, '')) + '</li>').join('') + '</ul>';
    return '<p>' + lignes.map(fmtLigne).join('<br>') + '</p>';
  }).join('');
}
function uv(s) { return s.toLowerCase().replace(/v/g, 'u').replace(/j/g, 'i'); }
function duree(sec) { const m = Math.round(sec / 60); return m < 60 ? `${m} min` : `${Math.floor(m / 60)} h ${String(m % 60).padStart(2, '0')}`; }

/* ---------- Phrases ---------- */

/* « forme lemme UPOS tête relation [traits] ; … ». Une forme précédée de ~ est
 * soudée au mot précédent à l'affichage (enclitique, mot multi-tokens). */
function parseS(str) {
  return str.split(';').map(s => s.trim()).filter(Boolean).map((t, i) => {
    const f = t.split(/\s+/);
    let form = f[0], colle = false;
    if (form.startsWith('~')) { colle = true; form = form.slice(1); }
    const feats = f[5] && f[5] !== '_' ? Object.fromEntries(f[5].split('|').map(x => x.split('='))) : {};
    return { id: i + 1, form, lemma: f[1], upos: f[2], head: +f[3], rel: f[4], feats, colle };
  });
}
function texte(toks) {
  let s = '';
  toks.forEach((t, i) => {
    if (i === 0) s = t.form;
    else if (t.colle || t.upos === 'PUNCT' && /^[.,;:!?)»]/.test(t.form)) s += t.form;
    else s += ' ' + t.form;
  });
  return s;
}

/* ---------- Développement des items ---------- */

const DUREES = { qcm: 25, vf: 12, rel: 20, head: 15, upos: 12, lemme: 15, err: 35, saisie: 30 };
function estimer(it) {
  if (it.type === 'ordre') return 8 * it.lignes.length + 10;
  if (it.type === 'trous') return 10 * it.trous.length + 12;
  if (it.type === 'arbre') return it.tokens.filter(t => t.upos !== 'PUNCT').length * (it.avecUpos ? 20 : 14);
  if (it.type === 'tri') return 6 * it.lignes.length + 8;
  if (it.type === 'feats') return 8 * it.traits.length + 6;
  return DUREES[it.type] || 30;
}

function developper() {
  EXERCITIA.parts.sort((a, b) => a.num - b.num);
  for (const p of EXERCITIA.parts) {
    p.items = [];
    p.sections.forEach((sec, si) => {
      sec.id = `${p.id}.${si}`;
      sec.part = p;
      sec.items = [];
      (sec.ex || []).forEach((raw, ri) => {
        const base = { part: p, sec, r: raw.r, e: raw.e, notes: raw.n || {} };
        const push = (o, k) => {
          const it = Object.assign({}, base, o);
          it.id = `${p.id}:${si}:${ri}:${k}`;
          it.duree = estimer(it);
          sec.items.push(it); p.items.push(it);
        };
        if (raw.s) {
          const tokens = parseS(raw.s);
          const asks = raw.ask || ['arbre'];
          asks.forEach((a, k) => {
            const spec = typeof a === 'string' ? [a] : a;
            const [type, w, x, y] = spec;
            const commun = { tokens, fr: raw.fr, w };
            if (type === 'arbre' || type === 'arbre+upos') push(Object.assign(commun, { type: 'arbre', avecUpos: type === 'arbre+upos' }), k);
            else if (type === 'rel') push(Object.assign(commun, { type: 'rel', opts: x }), k);
            else if (type === 'head') push(Object.assign(commun, { type: 'head' }), k);
            else if (type === 'upos') push(Object.assign(commun, { type: 'upos' }), k);
            else if (type === 'lemme') push(Object.assign(commun, { type: 'lemme', alt: x || [] }), k);
            else if (type === 'feats') push(Object.assign(commun, { type: 'feats', traits: x }), k);
            else if (type === 'err') push(Object.assign(commun, { type: 'err', fauxHead: x, fauxRel: y }), k);
            else console.warn('type inconnu', type, raw);
          });
        } else if (raw.t === 'qcm') push({ type: 'qcm', q: raw.q, o: raw.o, a: raw.a }, 0);
        else if (raw.t === 'vf') push({ type: 'vf', q: raw.q, a: raw.a }, 0);
        else if (raw.t === 'tri') push({ type: 'tri', q: raw.q, cats: raw.cats, lignes: raw.l }, 0);
        else if (raw.t === 'ordre') push({ type: 'ordre', q: raw.q, lignes: raw.l }, 0);
        else if (raw.t === 'saisie') push({ type: 'saisie', q: raw.q, a: raw.a, ph: raw.ph }, 0);
        else if (raw.t === 'trous') push({ type: 'trous', q: raw.q, code: raw.code, trous: raw.b }, 0);
        else console.warn('item inconnu', raw);
      });
    });
    p.duree = p.items.reduce((s, it) => s + it.duree, 0);
  }
}

/* ---------- Mémoire ---------- */

const CLE = 'exercitia-v1';
let MEM = { res: {} };
try { MEM = JSON.parse(localStorage.getItem(CLE)) || MEM; } catch (e) { /* stockage indisponible */ }
function sauver() { try { localStorage.setItem(CLE, JSON.stringify(MEM)); } catch (e) { /* rien */ } }
function noter(it, ok) {
  const r = MEM.res[it.id] || { n: 0, ok: 0 };
  r.n++; if (ok) r.ok++; r.dernier = ok; r.t = Date.now();
  MEM.res[it.id] = r; sauver();
}
function bilan(items) {
  let faits = 0, justes = 0;
  for (const it of items) { const r = MEM.res[it.id]; if (r) { faits++; if (r.dernier) justes++; } }
  return { faits, justes, total: items.length };
}

/* ---------- Arbre en arcs (SVG) ---------- */

let _ctx;
function largeur(txt, police) {
  if (!_ctx) _ctx = document.createElement('canvas').getContext('2d');
  _ctx.font = police; return _ctx.measureText(txt).width;
}
const NS = 'http://www.w3.org/2000/svg';
function svg(tag, attrs, txt) {
  const e = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs || {})) e.setAttribute(k, v);
  if (txt != null) e.textContent = txt;
  return e;
}
/* opts : heads/rels (pour afficher une autre analyse que l'analyse modèle),
 * faux (ids dont l'arc est faux), cible (id mis en évidence), upos (bool). */
function dessinerArbre(tokens, opts = {}) {
  const heads = opts.heads || tokens.map(t => t.head);
  const rels = opts.rels || tokens.map(t => t.rel);
  const faux = opts.faux || new Set();
  const pad = 14;
  const ws = tokens.map(t => Math.max(largeur(t.form, '16px Georgia'), opts.upos !== false ? largeur(t.upos, '10px monospace') : 0, 18));
  const gaps = tokens.map(() => 22);
  let xs = [];
  const placer = () => { xs = []; let x = pad; ws.forEach((w, i) => { xs.push(x + w / 2); x += w + gaps[i]; }); return x - gaps[gaps.length - 1] + pad; };
  placer();
  const arcs = [];
  tokens.forEach((t, i) => {
    const h = heads[i];
    if (h > 0) arcs.push({ d: i, h: h - 1, l: Math.min(i, h - 1), r: Math.max(i, h - 1) });
  });
  arcs.sort((a, b) => (a.r - a.l) - (b.r - b.l));
  // Écarte les mots pour que chaque étiquette tienne au-dessus de son arc.
  for (const a of arcs) {
    const besoin = largeur(rels[a.d], '11px monospace') + 22, dist = xs[a.r] - xs[a.l];
    if (dist < besoin) { for (let k = a.l; k < a.r; k++) gaps[k] += (besoin - dist) / (a.r - a.l); placer(); }
  }
  const largeurTot = placer();
  for (const a of arcs) {
    let lv = 0;
    for (const o of arcs) if (o !== a && o.lvl && o.l >= a.l && o.r <= a.r) lv = Math.max(lv, o.lvl);
    a.lvl = lv + 1;
  }
  const maxLvl = arcs.reduce((m, a) => Math.max(m, a.lvl), 0);
  const H = 26, base = (maxLvl + 1) * H + 22;
  const hauteur = base + (opts.upos !== false ? 44 : 30);
  const s = svg('svg', { class: 'arbre' + (opts.interactif ? ' interactif' : ''), width: largeurTot, height: hauteur, viewBox: `0 0 ${largeurTot} ${hauteur}` });
  const arcCls = i => faux.has(i + 1) ? 'faux' : (opts.cible === i + 1 ? 'cible' : '');
  for (const a of arcs) {
    const y = base - a.lvl * H;
    const dir = a.d > a.h ? 1 : -1;
    const x1 = xs[a.h] + dir * Math.min(6, ws[a.h] / 4), x2 = xs[a.d];
    const c = arcCls(a.d);
    const r = 5;
    s.append(svg('path', { class: 'arc ' + c, d: `M${x1},${base - 4} L${x1},${y + r} Q${x1},${y} ${x1 + dir * r},${y} L${x2 - dir * r},${y} Q${x2},${y} ${x2},${y + r} L${x2},${base - 8}` }));
    s.append(svg('path', { class: 'fleche ' + c, d: `M${x2 - 4},${base - 10} L${x2 + 4},${base - 10} L${x2},${base - 3} Z` }));
    const lab = rels[a.d];
    const lw = largeur(lab, '11px monospace') + 6, mx = (x1 + x2) / 2;
    s.append(svg('rect', { class: 'fondetiq', x: mx - lw / 2, y: y - 8, width: lw, height: 15, rx: 3 }));
    s.append(svg('text', { class: 'etiq ' + c, x: mx, y: y + 4, 'text-anchor': 'middle' }, lab));
  }
  tokens.forEach((t, i) => {
    if (heads[i] === 0) {
      const c = arcCls(i);
      const y = 12;
      s.append(svg('path', { class: 'arc ' + c, d: `M${xs[i]},${y + 8} L${xs[i]},${base - 8}` }));
      s.append(svg('path', { class: 'fleche ' + c, d: `M${xs[i] - 4},${base - 10} L${xs[i] + 4},${base - 10} L${xs[i]},${base - 3} Z` }));
      s.append(svg('text', { class: 'etiq ' + c, x: xs[i], y: y + 3, 'text-anchor': 'middle' }, rels[i] === 'root' ? 'root' : rels[i]));
    }
    if (opts.marque && opts.marque.has(i + 1)) s.append(svg('rect', { class: 'marque', x: xs[i] - ws[i] / 2 - 4, y: base + 1, width: ws[i] + 8, height: 22, rx: 4 }));
    // Zone de saisie à la souris (arbre complet) : un rectangle par mot, porteur de son id.
    if (opts.interactif) s.append(svg('rect', { class: 'zone-mot' + (opts.choisi === i + 1 ? ' choisi' : '') + (opts.figes && opts.figes.has(i + 1) ? ' fige' : ''), 'data-id': i + 1, x: xs[i] - ws[i] / 2 - 6, y: base + 1, width: ws[i] + 12, height: 24, rx: 5 }));
    s.append(svg('text', { class: 'forme', x: xs[i], y: base + 17, 'text-anchor': 'middle' }, t.form));
    if (opts.upos !== false) s.append(svg('text', { class: 'upos', x: xs[i], y: base + 33, 'text-anchor': 'middle' }, t.upos));
  });
  return s;
}
function boiteArbre(tokens, opts, legende) {
  const b = el('div', { class: 'arbre-boite' });
  if (legende) b.append(el('div', { class: 'legende' }, legende));
  b.append(dessinerArbre(tokens, opts));
  return b;
}

/* ---------- Affichage de la phrase ---------- */

function phraseEl(tokens, { cible, tete, cliquable, onclic } = {}) {
  const p = el('div', { class: 'phrase' });
  tokens.forEach(t => {
    const cls = ['jeton'];
    if (t.colle) cls.push('colle');
    if (cible === t.id) cls.push('cible');
    if (tete === t.id) cls.push('tete');
    if (cliquable) cls.push('cliquable');
    const j = el(cliquable ? 'button' : 'span', { class: cls.join(' '), 'data-id': t.id, type: cliquable ? 'button' : null }, (t.colle ? '‑' : '') + t.form);
    if (cliquable) { j.style.font = 'inherit'; j.style.color = 'inherit'; j.addEventListener('click', () => onclic(t.id, j)); }
    p.append(j, ' ');
  });
  return p;
}
function traductionEl(fr) { return fr ? el('p', { class: 'traduction' }, '« ' + fr + ' »') : null; }

/* ---------- Rendu des exercices ---------- */
/* Chaque fonction renvoie { el, verifier() → { ok, detail, arbreOpts } }. */

function optionsRel(it) {
  const tok = it.tokens[it.w - 1];
  const gold = tok.rel;
  let opts;
  if (it.opts) opts = [gold, ...it.opts.filter(o => o !== gold)];
  else {
    const pool = new Set();
    VOISINS.forEach(g => { if (g.includes(gold)) g.forEach(r => pool.add(r)); });
    pool.delete(gold); pool.delete('root');
    let autres = melange([...pool], hash(it.id));
    if (autres.length < 3) autres = autres.concat(melange(['obl', 'nmod', 'advmod', 'obj', 'conj', 'advcl'].filter(r => r !== gold && !autres.includes(r)), hash(it.id) + 1));
    opts = [gold, ...autres.slice(0, 4)];
  }
  return melange(opts, hash(it.id + 'o'));
}

function blocOptions(valeurs, { libelle = v => v, colonne = false, multiple = false } = {}) {
  const box = el('div', { class: 'options' + (colonne ? ' colonne' : '') });
  const choisis = new Set();
  const boutons = valeurs.map((v, i) => {
    const b = el('button', { class: 'option', type: 'button', 'data-k': i + 1 },
      i < 9 ? el('span', { class: 'touche' }, String(i + 1)) : null);
    const lib = el('span', { html: libelle(v) });
    b.append(lib);
    b.addEventListener('click', () => {
      if (box.dataset.fige) return;
      if (multiple) { choisis.has(v) ? choisis.delete(v) : choisis.add(v); b.classList.toggle('choisi'); }
      else { choisis.clear(); choisis.add(v); boutons.forEach(x => x.classList.remove('choisi')); b.classList.add('choisi'); }
    });
    box.append(b);
    return b;
  });
  return { box, choisis, boutons, valeurs };
}
function marquerOptions(bloc, justes) {
  bloc.box.dataset.fige = '1';
  bloc.boutons.forEach((b, i) => {
    const v = bloc.valeurs[i];
    if (justes.has(v)) b.classList.add('juste');
    else if (bloc.choisis.has(v)) b.classList.add('faux');
  });
}

const RENDUS = {
  rel(it) {
    const tok = it.tokens[it.w - 1];
    const tete = tok.head ? it.tokens[tok.head - 1] : null;
    const bloc = blocOptions(optionsRel(it), { libelle: r => `<code>${esc(r)}</code>` });
    const e = el('div', null,
      el('p', { class: 'consigne' }, 'Quelle relation relie le mot surligné à sa tête ?'),
      phraseEl(it.tokens, { cible: it.w, tete: tok.head }), traductionEl(it.fr),
      el('p', { class: 'indice-tete', html: tete ? `Mot : <b>${esc(tok.form)}</b> · tête : <b>${esc(tete.form)}</b> (encadrée en pointillés)` : '' }),
      bloc.box);
    return {
      el: e, bloc,
      verifier() {
        if (!bloc.choisis.size) return null;
        const ok = bloc.choisis.has(tok.rel);
        marquerOptions(bloc, new Set([tok.rel]));
        return { ok, detail: ok ? '' : `Réponse attendue : <code>${esc(tok.rel)}</code> (${esc(GLOSE[tok.rel] || '')}).`, arbreOpts: { cible: it.w } };
      }
    };
  },

  head(it) {
    const tok = it.tokens[it.w - 1];
    let choix = null;
    const racine = el('button', { class: 'jeton cliquable', type: 'button' }, '⊤ racine de la phrase');
    racine.style.font = 'inherit'; racine.style.color = 'inherit';
    const ph = phraseEl(it.tokens, {
      cible: it.w, cliquable: true, onclic: (id, j) => {
        if (e.dataset.fige) return;
        choix = id; ph.querySelectorAll('.choisi').forEach(x => x.classList.remove('choisi')); racine.classList.remove('choisi'); j.classList.add('choisi');
      }
    });
    racine.addEventListener('click', () => { if (e.dataset.fige) return; choix = 0; ph.querySelectorAll('.choisi').forEach(x => x.classList.remove('choisi')); racine.classList.add('choisi'); });
    const e = el('div', null,
      el('p', { class: 'consigne', html: `De quel mot <b class="la">${esc(tok.form)}</b> dépend-il ? Clique sur sa tête (ou sur « racine » s'il est la racine).` }),
      ph, traductionEl(it.fr), el('div', { class: 'options' }, racine));
    return {
      el: e,
      verifier() {
        if (choix === null) return null;
        e.dataset.fige = '1';
        const ok = choix === tok.head;
        const marquer = (id, cls) => { const j = id === 0 ? racine : ph.querySelector(`[data-id="${id}"]`); j && j.classList.add(cls); };
        if (!ok) marquer(choix, 'faux');
        marquer(tok.head, 'juste');
        const t = tok.head ? it.tokens[tok.head - 1].form : 'racine';
        return { ok, detail: ok ? '' : `Tête attendue : <b class="la">${esc(t)}</b>, relation <code>${esc(tok.rel)}</code>.`, arbreOpts: { cible: it.w } };
      }
    };
  },

  upos(it) {
    const tok = it.tokens[it.w - 1];
    const vals = Object.keys(UPOS).filter(u => u !== 'PUNCT' || tok.upos === 'PUNCT');
    const bloc = blocOptions(vals, { libelle: u => `<code>${u}</code> <span class="doux petit">${esc(UPOS[u])}</span>` });
    const e = el('div', null,
      el('p', { class: 'consigne', html: `Quelle est la catégorie (UPOS) de <b class="la">${esc(tok.form)}</b> ?` }),
      phraseEl(it.tokens, { cible: it.w }), traductionEl(it.fr), bloc.box);
    return {
      el: e, bloc,
      verifier() {
        if (!bloc.choisis.size) return null;
        const ok = bloc.choisis.has(tok.upos);
        marquerOptions(bloc, new Set([tok.upos]));
        return { ok, detail: ok ? '' : `Catégorie attendue : <code>${tok.upos}</code>.`, arbreOpts: { cible: it.w } };
      }
    };
  },

  lemme(it) {
    const tok = it.tokens[it.w - 1];
    const inp = el('input', { type: 'text', autocomplete: 'off', autocapitalize: 'off', spellcheck: 'false', placeholder: 'lemme…' });
    const e = el('div', null,
      el('p', { class: 'consigne', html: `Quel est le lemme de <b class="la">${esc(tok.form)}</b> ? (graphie de la norme : <i>v</i> et <i>j</i> consonantiques, majuscule seulement aux noms propres)` }),
      phraseEl(it.tokens, { cible: it.w }), traductionEl(it.fr), inp);
    setTimeout(() => inp.focus(), 30);
    return {
      el: e, champ: inp,
      verifier() {
        const v = inp.value.trim();
        if (!v) return null;
        inp.disabled = true;
        const attendus = [tok.lemma, ...(it.alt || [])];
        let ok = attendus.includes(v), detail = '';
        if (!ok) {
          if (attendus.some(a => a.toLowerCase() === v.toLowerCase())) detail = `Presque : attention à la casse. Lemme attendu : <b class="la">${esc(tok.lemma)}</b> (LX-3 : majuscule pour les noms propres et leurs adjectifs, minuscule sinon).`;
          else if (attendus.some(a => uv(a) === uv(v))) detail = `Bon mot, mauvaise graphie : le lemme s'écrit <b class="la">${esc(tok.lemma)}</b>, avec <i>v</i> / <i>j</i> consonantiques (LX-3, LG-2).`;
          else detail = `Lemme attendu : <b class="la">${esc(tok.lemma)}</b>.`;
        }
        inp.classList.add(ok ? 'juste' : 'faux');
        return { ok, detail, arbreOpts: { cible: it.w } };
      }
    };
  },

  feats(it) {
    const tok = it.tokens[it.w - 1];
    const sels = it.traits.map(f => {
      const s = el('select', null, el('option', { value: '' }, '—'), ...FEATVALS[f].map(v => el('option', { value: v }, v)));
      return [f, s];
    });
    const table = el('table', { class: 'annot' }, el('tr', null, el('th', null, 'Trait'), el('th', null, 'Valeur')),
      ...sels.map(([f, s]) => el('tr', null, el('td', null, el('code', null, f)), el('td', null, s))));
    const e = el('div', null,
      el('p', { class: 'consigne', html: `Donne les traits de <b class="la">${esc(tok.form)}</b> (UPOS <code>${tok.upos}</code>, lemme <i class="la">${esc(tok.lemma)}</i>). « (aucun) » : le trait est absent.` }),
      phraseEl(it.tokens, { cible: it.w }), traductionEl(it.fr), table);
    return {
      el: e,
      verifier() {
        if (sels.some(([, s]) => !s.value)) return null;
        let ok = true; const fautes = [];
        for (const [f, s] of sels) {
          const g = tok.feats[f] || '(aucun)';
          const bon = s.value === g;
          s.classList.add(bon ? 'juste' : 'faux'); s.disabled = true;
          if (!bon) { ok = false; fautes.push(`<code>${f}=${esc(g)}</code>`); }
        }
        const tous = Object.entries(tok.feats).map(([k, v]) => `${k}=${v}`).join('|') || '_';
        return { ok, detail: (ok ? '' : 'Attendu : ' + fautes.join(', ') + '. ') + `FEATS complet : <code>${esc(tous)}</code>.`, arbreOpts: { cible: it.w } };
      }
    };
  },

  arbre(it) {
    const toks = it.tokens;
    const relOpts = () => {
      const s = el('select', null, el('option', { value: '' }, '—'));
      RELS.forEach(([g, rs]) => s.append(el('optgroup', { label: g }, ...Object.keys(rs).map(r => el('option', { value: r }, r)))));
      return s;
    };
    const lignes = toks.map(t => {
      const h = el('select', null, el('option', { value: '' }, '—'), el('option', { value: '0' }, '0 · racine'),
        ...toks.filter(o => o.id !== t.id).map(o => el('option', { value: o.id }, `${o.id} · ${o.form}`)));
      const r = relOpts();
      /* Saisie au clavier de la relation, synchronisée avec le menu. */
      const ri = el('input', { type: 'text', class: 'saisie-rel', list: listeRels().id, placeholder: 'ou tape…', autocomplete: 'off', autocapitalize: 'off', spellcheck: 'false' });
      const u = it.avecUpos ? el('select', null, el('option', { value: '' }, '—'), ...Object.keys(UPOS).map(x => el('option', { value: x }, x))) : null;
      if (t.upos === 'PUNCT') { h.value = t.head; r.value = t.rel; ri.value = t.rel; h.disabled = r.disabled = ri.disabled = true; if (u) { u.value = 'PUNCT'; u.disabled = true; } }
      r.addEventListener('change', () => { ri.value = r.value; ri.classList.remove('inconnu'); if (r.value === 'root') h.value = '0'; });
      ri.addEventListener('input', () => {
        const v = ri.value.trim().toLowerCase();
        const connu = RELSET.has(v);
        r.value = connu ? v : '';
        ri.classList.toggle('inconnu', v !== '' && !connu);
        if (v === 'root') h.value = '0';
      });
      ri.addEventListener('keydown', ev => {
        if (ev.key !== 'Enter' || !RELSET.has(ri.value.trim().toLowerCase())) return;
        const suivants = lignes.slice(lignes.findIndex(l => l.ri === ri) + 1).filter(l => !l.ri.disabled);
        if (suivants.length) { ev.preventDefault(); ev.stopPropagation(); (suivants[0].u || suivants[0].h).focus(); }
      });
      if (h) h.addEventListener('change', () => { if (h.value === '0') { r.value = 'root'; ri.value = 'root'; ri.classList.remove('inconnu'); } });
      const att = el('td', { class: 'attendu' });
      return { t, h, r, ri, u, att, tr: el('tr', null, el('td', { class: 'idx' }, t.id), el('td', { class: 'forme' }, (t.colle ? '‑' : '') + t.form), u ? el('td', null, u) : null, el('td', null, h), el('td', { class: 'col-rel' }, r, ri), att) };
    });
    const table = el('table', { class: 'annot' },
      el('tr', null, el('th', null, '#'), el('th', null, 'Mot'), it.avecUpos ? el('th', null, 'UPOS') : null, el('th', null, 'Tête'), el('th', null, 'Relation'), el('th', null, '')),
      ...lignes.map(l => l.tr));
    /* Arbre dessiné en direct, que l'on peut construire à la souris :
     * glisser un mot vers sa tête, ou cliquer le mot puis sa tête. */
    let choisi = null, fini = false, fauxSaisie = new Set(), glisse = null;
    const figes = new Set(toks.filter(t => t.upos === 'PUNCT').map(t => t.id));
    const zone = el('div', { class: 'arbre-boite arbre-saisie' });
    const bRacine = el('button', { type: 'button', class: 'bouton-racine', 'data-racine': '1', title: 'Rattacher le mot choisi à la racine' }, '⊤ racine');
    const aide = el('p', { class: 'doux petit aide-souris' }, 'À la souris : glisse chaque mot vers sa tête, ou clique le mot puis sa tête. Pour la racine, glisse le mot sur « ⊤ racine », ou clique-le puis clique ce bouton. Les menus se remplissent tout seuls.');
    const dessiner = () => {
      const heads = lignes.map(l => l.h.value === '' ? null : +l.h.value);
      const rels = lignes.map(l => l.r.value || '?');
      zone.replaceChildren(dessinerArbre(toks, { heads, rels, upos: false, interactif: !fini, choisi, figes, faux: fauxSaisie }));
      bRacine.disabled = fini;
      bRacine.classList.toggle('pret', choisi !== null);
    };
    const relier = (dep, tete) => {
      if (fini || figes.has(dep) || dep === tete) return;
      const l = lignes[dep - 1];
      if (tete !== 0 && l.r.value === 'root') { l.r.value = ''; l.ri.value = ''; }
      l.h.value = String(tete);
      l.h.dispatchEvent(new Event('change'));
      choisi = null; dessiner();
    };
    // Cible sous le pointeur : un mot (son id), la racine (0) ou rien (null).
    const cibleSous = (x, y) => {
      const c = document.elementFromPoint(x, y);
      if (!c) return null;
      if (c.closest('[data-racine]')) return 0;
      const z = c.closest('.zone-mot');
      return z ? +z.getAttribute('data-id') : null;
    };
    zone.addEventListener('pointerdown', ev => {
      const z = ev.target.closest('.zone-mot');
      if (!z || fini || ev.button > 0) return;
      ev.preventDefault();
      zone.setPointerCapture(ev.pointerId);
      glisse = { dep: +z.getAttribute('data-id'), x0: ev.clientX, y0: ev.clientY, bouge: false, trait: null };
    });
    zone.addEventListener('pointermove', ev => {
      if (!glisse) return;
      if (!glisse.bouge && Math.hypot(ev.clientX - glisse.x0, ev.clientY - glisse.y0) < 6) return;
      if (figes.has(glisse.dep)) return;
      glisse.bouge = true;
      const s = zone.querySelector('svg'), r = s.getBoundingClientRect();
      const z = s.querySelector(`.zone-mot[data-id="${glisse.dep}"]`);
      const x1 = +z.getAttribute('x') + +z.getAttribute('width') / 2, y1 = +z.getAttribute('y');
      if (!glisse.trait) { glisse.trait = svg('line', { class: 'trait-souris' }); s.append(glisse.trait); }
      Object.entries({ x1, y1, x2: ev.clientX - r.left, y2: ev.clientY - r.top }).forEach(([k, v]) => glisse.trait.setAttribute(k, v));
      s.querySelectorAll('.zone-mot.survol').forEach(n => n.classList.remove('survol'));
      const c = cibleSous(ev.clientX, ev.clientY);
      bRacine.classList.toggle('survol', c === 0);
      if (c) s.querySelector(`.zone-mot[data-id="${c}"]`)?.classList.add('survol');
    });
    const finGlisse = ev => {
      if (!glisse) return;
      const { dep, bouge } = glisse; glisse = null;
      bRacine.classList.remove('survol');
      if (bouge) {
        const c = cibleSous(ev.clientX, ev.clientY);
        if (c !== null && c !== dep) relier(dep, c); else dessiner();
      } else if (choisi === null) { if (!figes.has(dep)) { choisi = dep; dessiner(); } }
      else if (choisi === dep) { choisi = null; dessiner(); }
      else relier(choisi, dep);
    };
    zone.addEventListener('pointerup', finGlisse);
    zone.addEventListener('pointercancel', () => { glisse = null; dessiner(); });
    bRacine.addEventListener('click', () => { if (choisi !== null) relier(choisi, 0); });
    lignes.forEach(l => { [l.h, l.r].forEach(x => x.addEventListener('change', dessiner)); l.ri.addEventListener('input', dessiner); });
    dessiner();
    const e = el('div', null,
      el('p', { class: 'consigne' }, it.avecUpos ? 'Annote toute la phrase : catégorie, tête et relation de chaque mot.' : 'Annote toute la phrase : pour chaque mot, sa tête et sa relation.'),
      el('div', { class: 'phrase' }, texte(toks)), traductionEl(it.fr),
      el('div', { class: 'saisie-souris' }, aide, bRacine, zone), table);
    return {
      el: e,
      verifier() {
        if (lignes.some(l => !l.h.value || !l.r.value || (l.u && !l.u.value))) return null;
        let ok = true; const faux = new Set(); let n = 0, j = 0;
        const heads = [], rels = [];
        for (const l of lignes) {
          const t = l.t;
          heads.push(+l.h.value); rels.push(l.r.value);
          if (t.upos === 'PUNCT') continue;
          n++;
          const bh = +l.h.value === t.head, br = l.r.value === t.rel, bu = !l.u || l.u.value === t.upos;
          l.h.classList.add(bh ? 'juste' : 'faux'); l.r.classList.add(br ? 'juste' : 'faux'); l.ri.classList.add(br ? 'juste' : 'faux'); if (l.u) l.u.classList.add(bu ? 'juste' : 'faux');
          [l.h, l.r, l.ri, l.u].forEach(s => s && (s.disabled = true));
          if (bh && br && bu) j++;
          else {
            ok = false; faux.add(t.id);
            const parts = [];
            if (!bu) parts.push(t.upos);
            if (!bh) parts.push('tête ' + (t.head ? `${t.head} · ${toks[t.head - 1].form}` : '0'));
            if (!br) parts.push(t.rel);
            l.att.textContent = '→ ' + parts.join(', ');
          }
        }
        // L'arbre saisi se fige et montre en rouge les mots mal analysés.
        fini = true; choisi = null; fauxSaisie = faux; dessiner();
        return {
          ok, detail: ok ? 'Toute la phrase est juste.' : `${j} mot(s) sur ${n} entièrement justes. En rouge dans l'arbre ci-dessous : les mots que tu avais mal analysés.`,
          arbreOpts: { faux }, score: j / n
        };
      }
    };
  },

  err(it) {
    const toks = it.tokens;
    const heads = toks.map(t => t.id === it.w ? it.fauxHead : t.head);
    const rels = toks.map(t => t.id === it.w ? it.fauxRel : t.rel);
    let choix = null;
    const ph = phraseEl(toks, {
      cliquable: true, onclic: (id, j) => {
        if (e.dataset.fige) return;
        choix = id; ph.querySelectorAll('.choisi').forEach(x => x.classList.remove('choisi')); j.classList.add('choisi');
      }
    });
    const e = el('div', null,
      el('p', { class: 'consigne' }, 'Cette analyse contient une seule erreur (tête ou relation). Clique sur le mot mal analysé.'),
      ph, traductionEl(it.fr), boiteArbre(toks, { heads, rels }, 'Analyse proposée :'));
    return {
      el: e,
      verifier() {
        if (choix === null) return null;
        e.dataset.fige = '1';
        const ok = choix === it.w;
        if (!ok) ph.querySelector(`[data-id="${choix}"]`).classList.add('faux');
        ph.querySelector(`[data-id="${it.w}"]`).classList.add('juste');
        const t = toks[it.w - 1];
        const fh = it.fauxHead ? toks[it.fauxHead - 1].form : 'racine', vh = t.head ? toks[t.head - 1].form : 'racine';
        const avant = `<b class="la">${esc(t.form)}</b> : <code>${esc(it.fauxRel)}</code> de <i class="la">${esc(fh)}</i>`;
        const apres = `<code>${esc(t.rel)}</code> de <i class="la">${esc(vh)}</i>`;
        return { ok, detail: `L'erreur portait sur ${avant} ; il faut ${apres}.`, arbreOpts: { cible: it.w } };
      }
    };
  },

  qcm(it) {
    const multiple = Array.isArray(it.a);
    const bloc = blocOptions(it.o, { libelle: v => fmtLigne(v, false), colonne: true, multiple });
    const e = el('div', null, el('div', { class: 'consigne', html: fmt(it.q) }),
      multiple ? el('p', { class: 'doux petit' }, 'Plusieurs réponses possibles.') : null, bloc.box);
    return {
      el: e, bloc,
      verifier() {
        if (!bloc.choisis.size) return null;
        const justes = new Set((multiple ? it.a : [it.a]).map(i => it.o[i]));
        const ok = justes.size === bloc.choisis.size && [...justes].every(v => bloc.choisis.has(v));
        marquerOptions(bloc, justes);
        return { ok, detail: '' };
      }
    };
  },

  vf(it) {
    const bloc = blocOptions(['Vrai', 'Faux']);
    const e = el('div', null, el('p', { class: 'doux petit' }, 'Vrai ou faux ?'), el('div', { class: 'consigne', html: fmt(it.q) }), bloc.box);
    return {
      el: e, bloc,
      verifier() {
        if (!bloc.choisis.size) return null;
        const g = it.a ? 'Vrai' : 'Faux';
        const ok = bloc.choisis.has(g);
        marquerOptions(bloc, new Set([g]));
        return { ok, detail: '' };
      }
    };
  },

  tri(it) {
    const rangs = it.lignes.map(([lib, cat]) => {
      let choix = null;
      const bs = it.cats.map((c, i) => {
        const b = el('button', { class: 'option', type: 'button', html: fmtLigne(c, false) });
        b.addEventListener('click', () => { if (e.dataset.fige) return; choix = i; bs.forEach(x => x.classList.remove('choisi')); b.classList.add('choisi'); });
        return b;
      });
      return { lib, cat, bs, get choix() { return choix; }, ligne: el('div', { class: 'tri-ligne' }, el('div', { class: 'lib', html: fmtLigne(lib, false) }), el('div', { class: 'choix' }, ...bs)) };
    });
    const e = el('div', null, el('div', { class: 'consigne', html: fmt(it.q) }), ...rangs.map(r => r.ligne));
    return {
      el: e,
      verifier() {
        if (rangs.some(r => r.choix === null)) return null;
        e.dataset.fige = '1';
        let j = 0;
        rangs.forEach(r => {
          r.bs[r.cat].classList.add('juste');
          if (r.choix === r.cat) j++; else r.bs[r.choix].classList.add('faux');
        });
        return { ok: j === rangs.length, detail: `${j} sur ${rangs.length} bien classés.`, score: j / rangs.length };
      }
    };
  },

  /* Remettre des lignes dans l'ordre : it.lignes est donné dans le bon ordre. */
  ordre(it) {
    const n = it.lignes.length;
    let ordre = melange([...Array(n).keys()], hash(it.id));
    if (ordre.every((v, i) => v === i)) ordre.reverse();
    const liste = el('ol', { class: 'ordre' });
    const dessiner = () => {
      liste.innerHTML = '';
      ordre.forEach((k, i) => {
        const monter = el('button', { type: 'button', class: 'fleche', title: 'Monter', disabled: i === 0 || null }, '↑');
        const descendre = el('button', { type: 'button', class: 'fleche', title: 'Descendre', disabled: i === n - 1 || null }, '↓');
        monter.addEventListener('click', () => { if (e.dataset.fige) return; [ordre[i - 1], ordre[i]] = [ordre[i], ordre[i - 1]]; dessiner(); });
        descendre.addEventListener('click', () => { if (e.dataset.fige) return; [ordre[i + 1], ordre[i]] = [ordre[i], ordre[i + 1]]; dessiner(); });
        const cls = e.dataset.fige ? (k === i ? ' juste' : ' faux') : '';
        liste.append(el('li', { class: 'ordre-ligne' + cls }, el('span', { class: 'lib', html: fmtLigne(it.lignes[k], false) }),
          e.dataset.fige ? null : el('span', { class: 'fleches' }, monter, descendre)));
      });
    };
    const e = el('div', null, el('div', { class: 'consigne', html: fmt(it.q) }),
      el('p', { class: 'doux petit' }, 'Déplace les lignes avec les flèches.'), liste);
    dessiner();
    return {
      el: e,
      verifier() {
        e.dataset.fige = '1';
        const j = ordre.filter((k, i) => k === i).length;
        dessiner();
        const ok = j === n;
        const detail = ok ? '' : 'Ordre attendu :<ol>' + it.lignes.map(l => '<li>' + fmtLigne(l, false) + '</li>').join('') + '</ol>';
        return { ok, detail };
      }
    };
  },

  /* Réponse tapée : it.a liste les réponses admises (casse, espaces et chevrons ignorés). */
  saisie(it) {
    const norm = v => String(v).trim().toLowerCase().replace(/^<|>$/g, '').replace(/\s+/g, ' ');
    const inp = el('input', { type: 'text', class: 'saisie-libre', autocomplete: 'off', autocapitalize: 'off', spellcheck: 'false', placeholder: it.ph || 'réponse…' });
    const e = el('div', null, el('div', { class: 'consigne', html: fmt(it.q) }), inp);
    setTimeout(() => inp.focus(), 30);
    return {
      el: e,
      verifier() {
        if (!inp.value.trim()) return null;
        inp.disabled = true;
        const ok = it.a.some(a => norm(a) === norm(inp.value));
        inp.classList.add(ok ? 'juste' : 'faux');
        return { ok, detail: ok ? '' : `Réponse attendue : <code>${esc(it.a[0])}</code>.` };
      }
    };
  },

  /* Code à compléter : {{0}}, {{1}}… sont des menus ; le premier choix de chaque it.trous[i] est le bon. */
  trous(it) {
    const sels = [];
    const pre = el('pre', { class: 'code trous' });
    String(it.code).split(/(\{\{\d+\}\})/).forEach(bout => {
      const m = bout.match(/^\{\{(\d+)\}\}$/);
      if (!m) { pre.append(bout); return; }
      const opts = it.trous[+m[1]];
      const s = el('select', null, el('option', { value: '' }, '……'), ...melange(opts, hash(it.id + m[1])).map(o => el('option', { value: o }, o)));
      sels[+m[1]] = s;
      pre.append(s);
    });
    const e = el('div', null, el('div', { class: 'consigne', html: fmt(it.q) }), pre);
    return {
      el: e,
      verifier() {
        if (sels.some(s => !s.value)) return null;
        let j = 0;
        sels.forEach((s, i) => { const ok = s.value === it.trous[i][0]; if (ok) j++; s.classList.add(ok ? 'juste' : 'faux'); s.disabled = true; });
        const ok = j === sels.length;
        const detail = ok ? '' : 'Réponses attendues : ' + it.trous.map(t => `<code>${esc(t[0])}</code>`).join(', ') + '.';
        return { ok, detail };
      }
    };
  }
};

const NOMS_TYPES = {
  rel: 'Relation', head: 'Tête', upos: 'Catégorie', lemme: 'Lemme', feats: 'Traits', arbre: 'Arbre complet',
  err: 'Trouver l\'erreur', qcm: 'Question', vf: 'Vrai ou faux', tri: 'Classement',
  ordre: 'Remettre en ordre', saisie: 'Réponse libre', trous: 'Compléter le code'
};

/* ---------- Vues ---------- */

const app = () => document.getElementById('app');
let SESSION = null;

function vueAccueil() {
  const tous = EXERCITIA.parts.flatMap(p => p.items);
  const b = bilan(tous);
  const total = EXERCITIA.parts.reduce((s, p) => s + p.duree, 0);
  const c = app(); c.innerHTML = '';
  c.append(
    el('h1', null, 'S\'entraîner à annoter le latin'),
    el('p', { html: fmt('Ces exercices apprennent à appliquer les règles **qui ne font pas débat** de la norme *Regulae Latine adnotandi* : lemmes, catégories, traits et arbres de dépendances en UD. Chaque partie commence par un rappel des règles, puis va du plus simple (reconnaître) au plus complet (annoter une phrase entière). Les phrases sont des phrases minimales, écrites pour l\'exercice, avec *u* pour la consonne comme dans la plupart des éditions ; les lemmes, eux, suivent la graphie de la norme (*venio*, *jam*).') }),
    el('div', { class: 'bilan' },
      el('div', null, el('b', null, String(tous.length)), 'exercices'),
      el('div', null, el('b', null, duree(total)), 'de travail estimé'),
      el('div', null, el('b', null, `${b.faits}`), 'déjà faits'),
      el('div', null, el('b', null, b.faits ? Math.round(100 * b.justes / b.faits) + ' %' : '—'), 'de réussite')
    ));
  const etages = [['Fondations', 0, 3], ['La proposition simple', 4, 8], ['Phrase complexe', 9, 14], ['Marges de la phrase et révision', 15, 17], ['Ressources liées', 18, 99]];
  for (const [nom, a, z] of etages) {
    const ps = EXERCITIA.parts.filter(p => p.num >= a && p.num <= z);
    if (!ps.length) continue;
    c.append(el('div', { class: 'etage' }, nom));
    const g = el('div', { class: 'grille' });
    for (const p of ps) {
      const bp = bilan(p.items);
      g.append(el('div', { class: 'carte' },
        el('h3', null, el('a', { href: `#/p/${p.id}` }, el('span', { class: 'num' }, p.num + '.'), p.titre)),
        el('div', { class: 'doux petit' }, p.resume),
        el('div', { class: 'regles' }, (p.regles || []).join(' · ')),
        el('div', { class: 'pied' },
          el('span', { class: 'petit doux' }, `${p.items.length} ex. · ${duree(p.duree)}`),
          el('div', { class: 'barre', title: `${bp.faits}/${bp.total}` }, el('i', { style: `width:${100 * bp.faits / bp.total}%` })),
          el('a', { class: 'bouton second', href: `#/p/${p.id}` }, bp.faits ? 'Continuer' : 'Ouvrir'))));
    }
    c.append(g);
  }
  c.append(el('p', { class: 'doux petit', style: 'margin-top:2rem' }, 'Tes résultats sont gardés dans ce navigateur. ',
    el('a', { href: '#', onclick: ev => { ev.preventDefault(); if (confirm('Effacer tous tes résultats ?')) { MEM = { res: {} }; sauver(); vueAccueil(); } } }, 'Tout effacer')));
}

function vuePartie(id) {
  const p = EXERCITIA.parts.find(x => x.id === id);
  if (!p) return vueAccueil();
  const c = app(); c.innerHTML = '';
  const idx = EXERCITIA.parts.indexOf(p);
  c.append(el('p', { class: 'fil' }, el('a', { href: '#/' }, 'Parcours'), ' › Partie ' + p.num),
    el('h1', null, `${p.num}. ${p.titre}`),
    el('div', { html: fmt(p.intro || p.resume) }),
    el('p', { class: 'doux petit' }, `${p.items.length} exercices · environ ${duree(p.duree)} · règles : ${(p.regles || []).join(', ')}`));
  p.sections.forEach((sec, si) => {
    const b = bilan(sec.items);
    const d = sec.items.reduce((s, it) => s + it.duree, 0);
    const lecon = el('div', { class: 'lecon', html: fmt(sec.lecon) });
    const pli = el('details', { class: 'lecon-pliee', open: b.faits === 0 ? true : null }, el('summary', null, 'Rappel des règles'), lecon);
    c.append(el('div', { class: 'section' },
      el('div', { class: 'tete-section' },
        el('h2', null, `${p.num}.${si + 1} ${sec.titre}`),
        el('div', { class: 'actions' },
          el('span', { class: 'doux petit' }, `${b.faits}/${b.total} faits · ${b.justes} justes · ${duree(d)}`),
          el('a', { class: 'bouton', href: `#/s/${p.id}/${si}` }, b.faits ? 'Recommencer' : 'S\'entraîner'),
          b.faits > b.justes ? el('a', { class: 'bouton second', href: `#/s/${p.id}/${si}/erreurs` }, 'Mes erreurs') : null)),
      sec.lecon ? pli : null));
  });
  const nav = el('div', { class: 'barre-actions' });
  if (idx > 0) nav.append(el('a', { class: 'bouton second', href: `#/p/${EXERCITIA.parts[idx - 1].id}` }, '← Partie précédente'));
  if (idx < EXERCITIA.parts.length - 1) nav.append(el('a', { class: 'bouton second', href: `#/p/${EXERCITIA.parts[idx + 1].id}` }, 'Partie suivante →'));
  c.append(nav);
}

function lancer(items, titre, retour) {
  SESSION = { items, i: 0, justes: 0, titre, retour, fini: false, resultats: [] };
  afficherItem();
}

function afficherItem() {
  const S = SESSION, c = app();
  c.innerHTML = '';
  if (S.i >= S.items.length) return afficherFin();
  const it = S.items[S.i];
  const rendu = RENDUS[it.type](it);
  S.rendu = rendu; S.verifie = false;
  const retour = el('div');
  const bVerif = el('button', { type: 'button' }, 'Vérifier');
  const bSuiv = el('button', { type: 'button', class: 'second' }, 'Passer');
  bVerif.addEventListener('click', () => verifierItem(retour, bVerif, bSuiv));
  bSuiv.addEventListener('click', () => { if (!S.verifie) S.resultats.push(null); S.i++; afficherItem(); });
  c.append(
    el('div', { class: 'session-haut' },
      el('div', { class: 'fil' }, el('a', { href: S.retour }, '← ' + S.titre), ` · ${it.part.num}.${it.part.sections.indexOf(it.sec) + 1} ${it.sec.titre}`),
      el('div', { class: 'compteur' }, `${S.i + 1} / ${S.items.length}`)),
    el('div', { class: 'barre', style: 'margin-top:.4rem' }, el('i', { style: `width:${100 * S.i / S.items.length}%` })),
    el('div', { class: 'exercice' }, el('span', { class: 'type' }, NOMS_TYPES[it.type]), rendu.el, retour,
      el('div', { class: 'barre-actions' }, bVerif, bSuiv, el('span', { class: 'raccourci' }, 'Entrée : vérifier / suivant · 1-9 : choisir'))));
  S.boutons = { bVerif, bSuiv, retour };
  window.scrollTo(0, 0);
}

function verifierItem(retour, bVerif, bSuiv) {
  const S = SESSION, it = S.items[S.i];
  if (S.verifie) return;
  const res = S.rendu.verifier();
  if (!res) { retour.innerHTML = ''; retour.append(el('p', { class: 'doux' }, 'Réponds d\'abord à toutes les questions.')); return; }
  S.verifie = true;
  noter(it, res.ok);
  S.resultats.push(res.ok);
  if (res.ok) S.justes++;
  retour.innerHTML = '';
  const box = el('div', { class: 'retour ' + (res.ok ? 'ok' : 'ko') },
    el('div', { class: 'verdict' }, res.ok ? '✓ Juste' : '✗ Pas tout à fait'),
    res.detail ? el('p', { html: res.detail }) : null);
  const note = it.w && it.notes[it.w];
  if (note) box.append(el('div', { html: fmt(note) }));
  if (it.type === 'arbre') Object.entries(it.notes).forEach(([k, v]) => box.append(el('div', { html: fmt(`**${it.tokens[k - 1].form}** : ${v}`) })));
  if (it.e) box.append(el('div', { html: fmt(it.e) }));
  if (it.tokens) box.append(boiteArbre(it.tokens, res.arbreOpts || {}, 'Analyse de la norme :'));
  if (it.r) {
    const ids = String(it.r).split(/[ ,]+/).filter(Boolean);
    const det = el('details', { class: 'regle-ref' }, el('summary', null, 'Règle : ' + ids.join(', ')));
    ids.forEach(id => { const R = EXERCITIA.regles[id]; det.append(el('div', { html: `<b>${id}</b> ${R ? fmtLigne(R.t) : ''}` })); });
    box.append(det);
  }
  retour.append(box);
  bVerif.disabled = true;
  bSuiv.textContent = S.i + 1 < S.items.length ? 'Suivant →' : 'Terminer';
  bSuiv.classList.remove('second');
  bSuiv.focus();
}

function afficherFin() {
  const S = SESSION, c = app();
  const faits = S.resultats.filter(x => x !== null).length;
  const rates = S.items.filter((it, i) => S.resultats[i] === false);
  c.append(el('div', { class: 'exercice fin' },
    el('div', { class: 'doux' }, S.titre),
    el('div', { class: 'score' }, faits ? `${S.justes} / ${faits}` : '—'),
    el('p', null, faits ? (S.justes === faits ? 'Parfait.' : `${faits - S.justes} exercice(s) à revoir.`) : ''),
    el('div', { class: 'barre-actions', style: 'justify-content:center' },
      rates.length ? el('button', { type: 'button', onclick: () => lancer(rates, S.titre + ' (erreurs)', S.retour) }, 'Refaire mes erreurs') : null,
      el('a', { class: 'bouton second', href: S.retour }, 'Retour'),
      suivante(S))));
}
function suivante(S) {
  const it = S.items[0];
  if (!it) return null;
  const p = it.part, si = p.sections.indexOf(it.sec);
  if (!S.retour.startsWith('#/p/')) return null;
  if (si + 1 < p.sections.length) return el('a', { class: 'bouton', href: `#/s/${p.id}/${si + 1}` }, 'Section suivante →');
  const k = EXERCITIA.parts.indexOf(p);
  if (k + 1 < EXERCITIA.parts.length) return el('a', { class: 'bouton', href: `#/p/${EXERCITIA.parts[k + 1].id}` }, 'Partie suivante →');
  return null;
}

function vueRevoir() {
  const items = EXERCITIA.parts.flatMap(p => p.items).filter(it => MEM.res[it.id] && MEM.res[it.id].dernier === false);
  const c = app(); c.innerHTML = '';
  c.append(el('h1', null, 'Revoir mes erreurs'));
  if (!items.length) { c.append(el('p', null, 'Aucune erreur en attente. Les exercices manqués apparaîtront ici jusqu\'à ce que tu les réussisses.')); return; }
  const parPartie = {};
  items.forEach(it => (parPartie[it.part.id] = parPartie[it.part.id] || []).push(it));
  c.append(el('p', null, `${items.length} exercice(s) manqué(s) lors de ta dernière tentative.`),
    el('button', { type: 'button', onclick: () => lancer(melange(items, Date.now() % 100000), 'Révision des erreurs', '#/revoir') }, 'Tout revoir (ordre mélangé)'));
  const ul = el('ul');
  for (const p of EXERCITIA.parts) if (parPartie[p.id]) ul.append(el('li', null, el('a', { href: '#', onclick: ev => { ev.preventDefault(); lancer(parPartie[p.id], `Erreurs · ${p.titre}`, '#/revoir'); } }, `${p.num}. ${p.titre}`), ` — ${parPartie[p.id].length}`));
  c.append(el('h2', null, 'Par partie'), ul);
}

function vueRef(cible) {
  const c = app(); c.innerHTML = '';
  c.append(el('h1', null, 'Référence'),
    el('p', null, 'Les inventaires de la norme, puis l\'énoncé de chaque règle travaillée dans les exercices.'),
    el('h2', null, 'Catégories (UPOS)'));
  const t1 = el('table', { class: 'ref-table' });
  Object.entries(UPOS).forEach(([k, v]) => t1.append(el('tr', null, el('td', null, k), el('td', null, v))));
  c.append(t1, el('h2', null, 'Relations'));
  RELS.forEach(([g, rs]) => {
    c.append(el('h3', null, g));
    const t = el('table', { class: 'ref-table' });
    Object.entries(rs).forEach(([k, v]) => t.append(el('tr', null, el('td', null, k), el('td', null, v))));
    c.append(t);
  });
  c.append(el('h2', null, 'Règles travaillées'));
  const parFiche = {};
  Object.entries(EXERCITIA.regles).forEach(([id, R]) => (parFiche[R.f] = parFiche[R.f] || []).push([id, R]));
  for (const [f, rs] of Object.entries(parFiche)) {
    c.append(el('h3', null, f));
    const t = el('table', { class: 'ref-table' });
    rs.forEach(([id, R]) => t.append(el('tr', { id: 'r-' + id }, el('td', null, id), el('td', { html: fmtLigne(R.t) }))));
    c.append(t);
  }
  if (cible) { const x = document.getElementById('r-' + cible); if (x) { x.scrollIntoView(); x.style.background = 'var(--cible-fond)'; } }
}

function vueAPropos() {
  const c = app(); c.innerHTML = '';
  c.append(el('h1', null, 'À propos'), el('div', { html: fmt(EXERCITIA.apropos || '') }));
  if (EXERCITIA.exclues.length) {
    const box = el('div', { class: 'exclu' }, el('h3', null, 'Règles laissées de côté, parce qu\'elles sont en débat'));
    const ul = el('ul');
    EXERCITIA.exclues.forEach(([id, why]) => ul.append(el('li', { html: `<b>${id}</b> — ${fmtLigne(why)}` })));
    box.append(ul); c.append(box);
  }
}

function router() {
  const h = location.hash.replace(/^#\/?/, '').split('/');
  if (h[0] === 'p') return vuePartie(h[1]);
  if (h[0] === 's') {
    const p = EXERCITIA.parts.find(x => x.id === h[1]);
    const sec = p && p.sections[+h[2]];
    if (!sec) return vueAccueil();
    let items = sec.items;
    if (h[3] === 'erreurs') items = items.filter(it => MEM.res[it.id] && !MEM.res[it.id].dernier);
    return lancer(items, `${p.num}. ${p.titre}`, `#/p/${p.id}`);
  }
  if (h[0] === 'revoir') return vueRevoir();
  if (h[0] === 'ref') return vueRef(h[1]);
  if (h[0] === 'apropos') return vueAPropos();
  return vueAccueil();
}

document.addEventListener('keydown', ev => {
  if (!SESSION || !SESSION.boutons || !document.body.contains(SESSION.boutons.bVerif)) return;
  const tag = (ev.target.tagName || '').toLowerCase();
  if (ev.key === 'Enter') {
    if (tag === 'select' || tag === 'a') return;
    ev.preventDefault();
    if (!SESSION.verifie) SESSION.boutons.bVerif.click(); else SESSION.boutons.bSuiv.click();
    return;
  }
  if (tag === 'input' || tag === 'select') return;
  if (/^[1-9]$/.test(ev.key) && SESSION.rendu && SESSION.rendu.bloc && !SESSION.verifie) {
    const b = SESSION.rendu.bloc.boutons[+ev.key - 1];
    if (b) b.click();
  }
});

window.addEventListener('DOMContentLoaded', () => {
  developper();
  window.addEventListener('hashchange', router);
  router();
});
