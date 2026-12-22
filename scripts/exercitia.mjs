#!/usr/bin/env node
/* Outils des exercices (docs/exercitia).
 *
 *   node scripts/exercitia.mjs regles    écrit docs/exercitia/data/regles.js à partir de docs/regulae.fr.md
 *                                         et des chapitres de docs/lemmatisatio
 *   node scripts/exercitia.mjs verifier  contrôle les données : arbres bien formés, inventaires, réponses
 *                                         (QCM, vrai/faux, classements, mises en ordre, réponses libres, code à compléter),
 *                                         règles citées, lemmes présents dans le Vocabularium ; exporte
 *                                         toutes les phrases en CoNLL-U et les passe à scripts/verifier.py
 */
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const RACINE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const EXO = path.join(RACINE, 'docs', 'exercitia');
const VOCAB = path.resolve(RACINE, '..', 'adnotationes-latinae', 'scripts', 'annotation', 'lemmes.tsv');
const EXCLUES = [];
// Lemmes imposés par une règle explicite alors que le Vocabularium n'a pas d'entrée de ce nom :
// fio (LV-4, LEM-2 ; le Vocabularium en fait un renvoi vers facio) ; formes publiées par LV-1, LS-3, LS-10, LA-3 et LN-4.
const LEMMES_IMPOSES = new Set(['fio', 'pudet', 'piget', 'spons', 'noctu', 'superi', 'deciens', 'milliens']);

const sansLiens = s => s.replace(/\[([^\]]+)\]\([^)]*\)/g, '$1');

function regles() {
  const out = {};
  let fiche = '';
  for (const l of fs.readFileSync(path.join(RACINE, 'docs', 'regulae.fr.md'), 'utf8').split('\n')) {
    const m = l.match(/^### \[(.+?)\]\(/);
    if (m) fiche = m[1].replace(/\*/g, '');
    const r = l.match(/^\| \[([A-Z]+-\d+)\]\([^)]*\) \| (.*) \|$/);
    if (r && fiche) out[r[1]] = { f: fiche, t: sansLiens(r[2]).trim() };
  }
  const dir = path.join(RACINE, 'docs', 'lemmatisatio');
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.fr.md')).sort()) {
    const src = fs.readFileSync(path.join(dir, f), 'utf8');
    const titre = (src.match(/^# (.+)$/m) || [, f])[1];
    for (const l of src.split('\n')) {
      const r = l.match(/^\s*\*\*((?:L[A-Z]|SEG)-\d+)\.\s*(.*?)\*\*\s*(.*)$/);
      if (!r) continue;
      let t = sansLiens(((r[2] ? r[2] + ' ' : '') + r[3]).trim());
      if (t.length > 420) t = t.slice(0, 417).replace(/\s+\S*$/, '') + '…';
      out[r[1]] = { f: 'Lemmatisation · ' + titre, t };
    }
  }
  for (const id of EXCLUES) delete out[id];
  const js = '/* Généré par scripts/exercitia.mjs regles : ne pas modifier à la main. */\n'
    + 'EXERCITIA.regles = ' + JSON.stringify(out, null, 1) + ';\n';
  fs.writeFileSync(path.join(EXO, 'data', 'regles.js'), js);
  console.log(`${Object.keys(out).length} règles écrites dans data/regles.js`);
}

/* ---- Chargement des données comme le fait le navigateur ---- */

function charger() {
  const ctx = { console };
  ctx.window = ctx;
  ctx.EXERCITIA = { parts: [], regles: {}, exclues: [], part(p) { this.parts.push(p); } };
  vm.createContext(ctx);
  const html = fs.readFileSync(path.join(EXO, 'index.html'), 'utf8');
  const fichiers = [...html.matchAll(/<script src="(data\/[^"?]+)[^"]*"/g)].map(m => m[1]);
  for (const f of fichiers) {
    const p = path.join(EXO, f);
    if (!fs.existsSync(p)) { console.log(`ABSENT ${f}`); continue; }
    vm.runInContext(fs.readFileSync(p, 'utf8'), ctx, { filename: f });
  }
  return ctx.EXERCITIA;
}

function parseS(str) {
  return str.split(';').map(s => s.trim()).filter(Boolean).map((t, i) => {
    const f = t.split(/\s+/);
    let form = f[0], colle = false;
    if (form.startsWith('~')) { colle = true; form = form.slice(1); }
    let feats = {};
    if (f[5] && f[5] !== '_') feats = Object.fromEntries(f[5].split('|').map(x => x.split('=')));
    return { id: i + 1, form, lemma: f[1], upos: f[2], head: +f[3], rel: f[4], feats, colle, champs: f.length, brut: t };
  });
}

const UPOS = new Set('NOUN PROPN PRON DET ADJ NUM VERB AUX ADV ADP SCONJ CCONJ PART INTJ PUNCT X'.split(' '));
const RELS = new Set(`root nsubj nsubj:pass nsubj:outer csubj csubj:pass csubj:outer csubj:relcl csubj:reported obj obl:arg ccomp ccomp:relcl
ccomp:reported xcomp xcomp:relcl obl obl:lmod obl:tmod obl:agent obl:cmp advcl advcl:cmp advcl:pred advcl:abs
advcl:relcl advmod advmod:tmod advmod:lmod advmod:neg advmod:emph discourse vocative dislocated nmod amod det nummod
appos acl acl:relcl flat flat:name flat:redup fixed conj conj:expl cc case mark cop cop:outer aux aux:pass parataxis
parataxis:reporting orphan reparandum punct dep`.split(/\s+/));
const FEATVALS = {
  Case: ['Nom', 'Gen', 'Dat', 'Acc', 'Abl', 'Voc', 'Loc'], Gender: ['Masc', 'Fem', 'Neut'], Number: ['Sing', 'Plur'],
  Degree: ['Pos', 'Cmp', 'Sup'], Person: ['1', '2', '3'], Mood: ['Ind', 'Sub', 'Imp'],
  Tense: ['Pres', 'Past', 'Fut', 'Pqp'], Aspect: ['Imp', 'Perf', 'Prosp'], Voice: ['Act', 'Pass'],
  VerbForm: ['Fin', 'Inf', 'Part', 'Ger', 'Gdv', 'Sup'],
  PronType: ['Prs', 'Dem', 'Rel', 'Int', 'Ind', 'Tot', 'Neg', 'Emp'], NumType: ['Card', 'Ord', 'Dist', 'Mult'],
  Polarity: ['Neg'], Reflex: ['Yes'], Poss: ['Yes'], Abbr: ['Yes'], NumForm: ['Roman'], Foreign: ['Yes'], Variant: ['Greek']
};

function cycle(heads) {
  for (let i = 1; i <= heads.length; i++) {
    const vus = new Set(); let j = i;
    while (j !== 0) { if (vus.has(j)) return true; vus.add(j); j = heads[j - 1]; if (j === undefined) return true; }
  }
  return false;
}

function verifier() {
  const EX = charger();
  const R = {};
  const src = fs.readFileSync(path.join(EXO, 'data', 'regles.js'), 'utf8');
  Object.assign(R, JSON.parse(src.slice(src.indexOf('=') + 1).trim().replace(/;$/, '')));
  const vocab = new Set();
  if (fs.existsSync(VOCAB)) {
    for (const l of fs.readFileSync(VOCAB, 'utf8').split('\n')) {
      const c = l.split('\t');
      if (c.length > 4 && c[0].startsWith('L') && ['lemme', 'locution'].includes(c[4])) vocab.add(c[1]);
    }
  }
  const pb = [], avert = [], conllu = [], vus = new Set(), lemmesInconnus = new Map();
  let nItems = 0, secondes = 0;
  const stats = [];
  const DUREES = { qcm: 25, vf: 12, rel: 20, head: 15, upos: 12, lemme: 15, err: 35, saisie: 30 };
  EX.parts.sort((a, b) => a.num - b.num);
  for (const p of EX.parts) {
    let np = 0, sp = 0;
    const types = {};
    p.sections.forEach((sec, si) => {
      (sec.ex || []).forEach((raw, ri) => {
        const ou = `${p.id} §${si + 1} #${ri + 1}`;
        const compte = (type, d) => { np++; sp += d; types[type] = (types[type] || 0) + 1; };
        for (const id of String(raw.r || '').split(/[ ,]+/).filter(Boolean)) {
          if (EXCLUES.includes(id)) pb.push(`${ou} : règle en débat citée (${id})`);
          else if (!R[id]) pb.push(`${ou} : règle inconnue ${id}`);
        }
        if (!raw.r && !p.horsNorme) avert.push(`${ou} : pas de règle citée`);
        if (raw.s) {
          const T = parseS(raw.s);
          if (raw.ask && !raw.ask.length) pb.push(`${ou} : phrase sans exercice`);
          const heads = T.map(t => t.head);
          T.forEach(t => {
            if (t.champs < 5) pb.push(`${ou} : jeton incomplet « ${t.brut} »`);
            if (!UPOS.has(t.upos)) pb.push(`${ou} : UPOS ${t.upos} (${t.form})`);
            if (!RELS.has(t.rel)) pb.push(`${ou} : relation ${t.rel} (${t.form})`);
            if (!(t.head >= 0 && t.head <= T.length) || t.head === t.id) pb.push(`${ou} : tête ${t.head} (${t.form})`);
            if ((t.head === 0) !== (t.rel === 'root')) pb.push(`${ou} : racine incohérente (${t.form})`);
            for (const [k, v] of Object.entries(t.feats)) if (!FEATVALS[k] || !FEATVALS[k].includes(v)) pb.push(`${ou} : trait ${k}=${v} (${t.form})`);
            if (vocab.size && !['PUNCT', 'X', 'NUM'].includes(t.upos) && !vocab.has(t.lemma) && !LEMMES_IMPOSES.has(t.lemma)) {
              lemmesInconnus.set(t.lemma, (lemmesInconnus.get(t.lemma) || []).concat(ou));
            }
          });
          // Vraisemblance : relations dont la tête a une catégorie attendue.
          const NOMINAUX = new Set(['NOUN', 'PROPN', 'PRON', 'NUM', 'ADJ', 'DET']);
          T.forEach(t => {
            const h = T[t.head - 1];
            if (!h) return;
            const regle = (rels, ok) => { if (rels.includes(t.rel) && !ok.has(h.upos)) avert.push(`${ou} : ${t.form} ${t.rel} de ${h.form} (${h.upos}) ?`); };
            regle(['amod', 'det', 'nummod', 'nmod', 'appos', 'acl', 'acl:relcl', 'flat:name'], new Set([...NOMINAUX, 'VERB']));
            regle(['obj', 'ccomp', 'xcomp', 'obl:agent', 'advcl:pred', 'advcl:abs'], new Set(['VERB', 'ADJ', 'NOUN', 'PRON', 'DET', 'ADV', 'PROPN', 'NUM']));
            regle(['case'], new Set([...NOMINAUX, 'VERB', 'ADV', 'X']));
            regle(['cop', 'aux', 'aux:pass', 'mark', 'cc', 'advmod:neg', 'nsubj', 'nsubj:pass', 'csubj', 'obl', 'obl:arg', 'obl:lmod', 'obl:tmod'], new Set([...NOMINAUX, 'VERB', 'ADV', 'AUX', 'ADP', 'INTJ', 'PART', 'SCONJ', 'CCONJ']));
            if (t.rel === 'obj' && ['NOUN', 'PROPN'].includes(h.upos)) avert.push(`${ou} : objet ${t.form} rattaché au nom ${h.form} ?`);
            if (['amod', 'det', 'nummod'].includes(t.rel) && h.upos === 'VERB' && !h.feats.VerbForm) avert.push(`${ou} : ${t.rel} ${t.form} rattaché au verbe ${h.form} ?`);
            if (['amod', 'det', 'nummod'].includes(t.rel) && h.upos === 'VERB' && h.rel === 'root' && !['Part', 'Gdv', 'Ger'].includes(h.feats.VerbForm)) avert.push(`${ou} : ${t.rel} ${t.form} rattaché à la racine verbale ${h.form} ?`);
            if (t.rel === 'cop' && !['VERB'].includes(h.upos) && h.upos === 'AUX') avert.push(`${ou} : copule rattachée à un AUX`);
          });
          if (T.filter(t => t.head === 0).length !== 1) pb.push(`${ou} : ${T.filter(t => t.head === 0).length} racines`);
          if (cycle(heads)) pb.push(`${ou} : cycle`);
          // FOC-3 : la particule d'emphase dépend de la tête du constituant voisin
          // (qui la précède pour quoque, solum…, qui la suit pour etiam, saltem… ;
          // l'un ou l'autre pour tantum, tantummodo, solummodo ; adeo après atque précède).
          const APRES = new Set(['quoque', 'solum', 'modo', 'demum', 'dumtaxat', 'adeo']);
          const AVANT = new Set(['etiam', 'et', 'vel', 'saltem', 'praesertim', 'imprimis']);
          const LIBRES = new Set(['tantum', 'tantummodo', 'solummodo']);
          const INTERNES = new Set(['amod', 'det', 'nummod', 'case', 'nmod', 'flat', 'flat:name', 'appos', 'fixed', 'acl', 'acl:relcl']);
          // Remonter du voisin jusqu'à la tête de la particule par des relations internes au constituant.
          const tient = (t, v) => {
            let n = v, ok = n.id === t.head;
            while (!ok && n.head && INTERNES.has(n.rel)) { n = T[n.head - 1]; ok = n.id === t.head; }
            return ok;
          };
          if (!cycle(heads)) T.forEach(t => {
            if (t.rel !== 'advmod:emph' || !(APRES.has(t.lemma) || AVANT.has(t.lemma) || LIBRES.has(t.lemma))) return;
            const prec = T[t.id - 2], suiv = T[t.id];
            if (LIBRES.has(t.lemma)) {
              if (!(prec && tient(t, prec)) && !(suiv && tient(t, suiv))) pb.push(`${ou} : ${t.form} devrait dépendre de la tête d'un constituant voisin (FOC-3)`);
              return;
            }
            const avant = AVANT.has(t.lemma) || (t.lemma === 'adeo' && prec && ['atque', 'et'].includes(prec.lemma));
            const v = avant ? suiv : prec;
            if (!v) { pb.push(`${ou} : ${t.form} sans constituant voisin (FOC-3)`); return; }
            if (!tient(t, v)) pb.push(`${ou} : ${t.form} devrait dépendre de la tête du constituant ${avant ? 'qui le suit' : 'qui le précède'} (${v.form}) (FOC-3)`);
          });
          const asks = raw.ask || ['arbre'];
          asks.forEach(a => {
            const [type, w, x, y] = typeof a === 'string' ? [a] : a;
            const tok = T[w - 1];
            if (type.startsWith('arbre')) { compte('arbre', T.filter(t => t.upos !== 'PUNCT').length * (type === 'arbre+upos' ? 20 : 14)); return; }
            if (!tok) { pb.push(`${ou} : ${type} sur un mot absent (${w})`); return; }
            if (type === 'rel') {
              if (tok.rel === 'root') pb.push(`${ou} : question de relation sur la racine`);
              if (x && x.includes(tok.rel)) avert.push(`${ou} : distracteurs contenant la bonne réponse ${tok.rel}`);
              if (x) x.forEach(o => { if (!RELS.has(o) && o !== 'iobj' && o !== 'expl') pb.push(`${ou} : distracteur ${o}`); }); // iobj, expl : distracteurs voulus, hors norme (OBQ-2, IMP-6)
              compte('rel', DUREES.rel);
            } else if (type === 'head' || type === 'upos') compte(type, DUREES[type]);
            else if (type === 'lemme') compte('lemme', DUREES.lemme);
            else if (type === 'feats') {
              (x || []).forEach(f => { if (!FEATVALS[f]) pb.push(`${ou} : trait demandé ${f}`); });
              compte('feats', 8 * x.length + 6);
            } else if (type === 'err') {
              if (x === tok.head && y === tok.rel) pb.push(`${ou} : « erreur » identique à la bonne analyse`);
              if (!RELS.has(y)) pb.push(`${ou} : relation fautive ${y}`);
              const h2 = heads.slice(); h2[w - 1] = x;
              if (x === w || cycle(h2)) pb.push(`${ou} : l'erreur proposée crée un cycle`);
              if ((x === 0) !== (y === 'root')) pb.push(`${ou} : erreur incohérente sur la racine`);
              compte('err', DUREES.err);
            } else pb.push(`${ou} : type ${type}`);
            if (type !== 'arbre' && !raw.e && !(raw.n && raw.n[w])) avert.push(`${ou} : ${type} sans explication`);
          });
          const txt = T.map(t => t.form).join(' ');
          if (!vus.has(txt)) {
            vus.add(txt);
            conllu.push(`# sent_id = ${p.id}-${si + 1}-${ri + 1}\n# text = ${txt}\n` + T.map(t => [t.id, t.form, t.lemma, t.upos, '_',
              Object.entries(t.feats).map(([k, v]) => `${k}=${v}`).join('|') || '_', t.head, t.rel, '_', '_'].join('\t')).join('\n') + '\n');
          }
        } else if (raw.t === 'qcm') {
          const as = Array.isArray(raw.a) ? raw.a : [raw.a];
          if (!raw.o || as.some(a => !(a >= 0 && a < raw.o.length))) pb.push(`${ou} : réponse de QCM invalide`);
          if (new Set(raw.o).size !== raw.o.length) pb.push(`${ou} : options en double`);
          if (!raw.e) avert.push(`${ou} : QCM sans explication`);
          compte('qcm', DUREES.qcm);
        } else if (raw.t === 'vf') {
          if (typeof raw.a !== 'boolean') pb.push(`${ou} : vrai/faux sans booléen`);
          if (!raw.e) avert.push(`${ou} : vrai/faux sans explication`);
          compte('vf', DUREES.vf);
        } else if (raw.t === 'tri') {
          raw.l.forEach(([, c]) => { if (!(c >= 0 && c < raw.cats.length)) pb.push(`${ou} : catégorie de tri invalide`); });
          compte('tri', 6 * raw.l.length + 8);
        } else if (raw.t === 'ordre') {
          if (!Array.isArray(raw.l) || raw.l.length < 3) pb.push(`${ou} : mise en ordre de moins de trois lignes`);
          else if (new Set(raw.l).size !== raw.l.length) pb.push(`${ou} : lignes en double`);
          if (!raw.e) avert.push(`${ou} : mise en ordre sans explication`);
          compte('ordre', 8 * raw.l.length + 10);
        } else if (raw.t === 'saisie') {
          if (!Array.isArray(raw.a) || !raw.a.length) pb.push(`${ou} : réponse libre sans réponse admise`);
          if (!raw.e) avert.push(`${ou} : réponse libre sans explication`);
          compte('saisie', DUREES.saisie);
        } else if (raw.t === 'trous') {
          const n = [...String(raw.code).matchAll(/\{\{(\d+)\}\}/g)].map(m => +m[1]);
          if (!Array.isArray(raw.b) || n.length !== raw.b.length || n.some((k, i) => k !== i)) pb.push(`${ou} : trous et menus ne correspondent pas`);
          else raw.b.forEach((o, i) => { if (o.length < 2 || new Set(o).size !== o.length) pb.push(`${ou} : menu ${i} invalide`); });
          if (!raw.e) avert.push(`${ou} : code à compléter sans explication`);
          compte('trous', 10 * (raw.b || []).length + 12);
        } else pb.push(`${ou} : item sans type`);
      });
    });
    nItems += np; secondes += sp;
    stats.push(`${String(p.num).padStart(2)}. ${p.titre.padEnd(48)} ${String(np).padStart(4)} ex. ${String(Math.round(sp / 60)).padStart(4)} min  ${Object.entries(types).map(([k, v]) => k + ':' + v).join(' ')}`);
  }
  console.log(stats.join('\n'));
  console.log(`TOTAL ${nItems} exercices, ${Math.floor(secondes / 3600)} h ${Math.round(secondes % 3600 / 60)} min, ${conllu.length} phrases distinctes`);
  if (avert.length) console.log(`\n${avert.length} avertissement(s)\n  ` + avert.slice(0, 40).join('\n  '));
  if (lemmesInconnus.size) console.log(`\nLemmes absents du Vocabularium (${lemmesInconnus.size}) :\n  ` + [...lemmesInconnus].map(([l, o]) => `${l} (${o[0]}${o.length > 1 ? ' +' + (o.length - 1) : ''})`).join('\n  '));
  const sortie = path.join(RACINE, '.cache', 'exercitia.conllu');
  fs.mkdirSync(path.dirname(sortie), { recursive: true });
  fs.writeFileSync(sortie, conllu.join('\n'));
  try {
    const py = fs.existsSync(path.join(RACINE, '.venv', 'bin', 'python')) ? path.join(RACINE, '.venv', 'bin', 'python') : 'python3';
    console.log('\nverifier.py :\n' + execFileSync(py, [path.join(RACINE, 'scripts', 'verifier.py'), sortie, '--details', '10'], { encoding: 'utf8' }));
  } catch (e) { console.log('verifier.py a échoué : ' + e.message); }
  if (pb.length) { console.log(`\n${pb.length} PROBLÈME(S)\n  ` + pb.join('\n  ')); process.exitCode = 1; }
  else console.log('\nAucun problème structurel.');
}

const cmd = process.argv[2];
if (cmd === 'regles') regles();
else if (cmd === 'verifier') verifier();
else console.log('usage : node scripts/exercitia.mjs regles|verifier');
