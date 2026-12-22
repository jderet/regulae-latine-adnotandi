/* Partie 16 : discours rapporté, apostrophe, marges de la phrase, ponctuation, expressions figées, ordre des mots. */
EXERCITIA.part({
  id: 'marges', num: 16, titre: 'Discours, marges de la phrase et ponctuation',
  resume: 'ccomp:reported, csubj:reported, parataxis:reporting ; vocatif, ecce, uae ; thème et queue (dislocated) ; ponctuation ; fixed ; hyperbate.',
  regles: ['OR-1…7', 'VOC-2', 'VOC-4', 'VOC-5', 'EX-1…7', 'FIX-1…4', 'ORD-1', 'ORD-2'],
  intro: `Cette partie traite de ce qui entoure la proposition : le **discours rapporté** et son verbe introducteur, l'**apostrophe** et les interjections, le **thème** détaché, la **ponctuation**, les **expressions figées**. Ici, la ponctuation est écrite et annotée.`,
  sections: [
    {
      titre: 'Le discours rapporté',
      lecon: `- Le **discours direct** dépend du verbe de parole en \`ccomp:reported\`, quelle que soit la place du verbe : avant, après ou en incise (*inquit*). Le verbe de parole est donc la **racine** (OR-1). La tête du discours est le prédicat de sa première proposition.
- Verbe de parole **passif** ou impersonnel (*scriptum est*, *dicitur*) : \`csubj:reported\` (OR-2).
- Le verbe de parole et la **première phrase** du discours forment un seul arbre, même séparés par un deux-points (OR-3).
- Verbe d'opinion ou de demande **en incise**, sans proposition régie (*quaeso*, *credo*, *precor*) : \`parataxis:reporting\` du prédicat (OR-4).
- Un mot qui **prépare** le discours (*sic*, *hoc*) garde sa relation (OR-5).
- **Discours indirect libre**, sans verbe introducteur : l'infinitif est la racine (OR-6).`,
      ex: [
        { s: 'Marcus Marcus PROPN 2 nsubj; ait aio VERB 0 root; : : PUNCT 4 punct; uenio venio VERB 2 ccomp:reported', fr: 'Marcus dit : « Je viens. »', ask: [['rel', 4, ['ccomp', 'parataxis', 'conj']], ['lemme', 2]], n: { 4: 'Discours direct : `ccomp:reported` du verbe de parole (OR-1, écart validé).', 2: '*ait* : verbe défectif, lemme *aio* (LV-1).', 3: 'Signe placé avant une unité dépendante : il se rattache à la tête de cette unité (EX-6).' }, r: 'OR-1 EX-6' },
        { s: 'cras cras ADV 2 advmod:tmod; ueniam venio VERB 3 ccomp:reported; inquit inquam VERB 0 root; Marcus Marcus PROPN 3 nsubj', fr: '« Je viendrai demain », dit Marcus.', ask: [['head', 2], ['lemme', 3]], n: { 2: 'Même en incise, le verbe de parole est la tête : le discours en dépend en `ccomp:reported` (OR-1).', 3: 'Lemme *inquam* (LV-1).' }, r: 'OR-1' },
        { s: 'scriptum scribo VERB 0 root; est sum AUX 1 aux:pass; : : PUNCT 4 punct; noli nolo VERB 1 csubj:reported; timere timeo VERB 4 xcomp', fr: 'Il est écrit : « Ne crains pas. »', ask: [['rel', 4, ['ccomp:reported', 'ccomp', 'parataxis']], ['rel', 5, ['ccomp', 'obj', 'csubj']]], n: { 4: 'Verbe de parole passif : `csubj:reported` (OR-2).', 5: '*noli* + infinitif : `xcomp` (NEG-9, ACI-2).' }, r: 'OR-2 NEG-9' },
        { s: 'ueni venio VERB 0 root; , , PUNCT 3 punct; quaeso quaeso VERB 1 parataxis:reporting', fr: 'Viens, je t\'en prie.', ask: [['rel', 3, ['ccomp:reported', 'discourse', 'conj']], ['head', 2]], n: { 3: 'Verbe de demande en incise, sans proposition régie : `parataxis:reporting` du prédicat (OR-4).', 2: 'Virgule avant une incise : elle se rattache à la tête de l\'incise (EX-6).' }, r: 'OR-4 EX-6' },
        { s: 'sic sic ADV 2 advmod; respondit respondeo VERB 0 root; : : PUNCT 4 punct; nolo nolo VERB 2 ccomp:reported', fr: 'Il répondit ainsi : « Je ne veux pas. »', ask: [['rel', 1, ['ccomp:reported', 'discourse', 'mark']], ['rel', 4]], n: { 1: 'Le mot qui prépare le discours garde sa relation : `advmod` (OR-5).', 4: 'Le discours reste `ccomp:reported` du verbe (OR-5).' }, r: 'OR-5' },
        { s: 'Caesarem Caesar PROPN 4 nsubj; in in ADP 3 case; Galliam Gallia PROPN 4 obl:lmod; iturum eo VERB 0 root; esse sum AUX 4 aux', fr: '(Il disait que) César partirait en Gaule.', ask: ['arbre'], n: { 4: 'Discours indirect libre, sans verbe introducteur : l\'infinitif (ici futur périphrastique) est la racine (OR-6, ACI-5).', 1: 'L\'accusatif garde la relation `nsubj` (OR-6).' }, r: 'OR-6' },
        { s: 'cras cras ADV 2 advmod:tmod; ueniam venio VERB 3 ccomp:reported; inquit inquam VERB 0 root; Marcus Marcus PROPN 3 nsubj', fr: '« Je viendrai demain », dit Marcus.', ask: [['err', 2, 3, 'parataxis']], e: 'L\'incise *inquit* n\'est pas une parenthèse : le verbe de parole gouverne le discours, qui en dépend en `ccomp:reported`, et non en `parataxis` (OR-1, EX-5).', r: 'OR-1 EX-5' },
      ]
    },
    {
      titre: 'Apostrophe et interjections',
      lecon: `- Le nom en apostrophe dépend du prédicat en \`vocative\` (relation UD). Il porte \`Case=Voc\`, même quand sa forme se confond avec le nominatif ; ses dépendants ont leur relation habituelle (*mi fili* : *mi* \`det\`) (VOC-2).
- Écrite à l'intérieur d'une subordonnée, l'apostrophe dépend quand même du **prédicat principal** : elle s'adresse à toute la phrase (VOC-1).
- ***ecce*** / ***en*** + nom (*ecce homo*) : phrase sans verbe ; le nom est la racine, *ecce* en dépend en \`discourse\` (VOC-4, SV-1).
- Les **interjections** (*o*, *heu*, *heus*, *hercle*) sont \`INTJ\` \`discourse\`. *o* devant une apostrophe ou une exclamation dépend du nom qui suit ; ce n'est pas une particule \`PART\` (VOC-3, LI-6).
- ***uae*** + datif (*uae uictis*) : l'interjection est la racine, le datif en dépend en \`obl\` (VOC-5).`,
      ex: [
        { s: 'ueni venio VERB 0 root; , , PUNCT 3 punct; Marce Marcus PROPN 1 vocative Case=Voc|Gender=Masc|Number=Sing', fr: 'Viens, Marcus.', ask: [['rel', 3, ['nsubj', 'obj', 'appos']], ['feats', 3, ['Case']]], n: { 3: 'Apostrophe : `vocative` du prédicat, `Case=Voc` (VOC-2).', 2: 'Signe avant une apostrophe : rattaché à la tête de l\'apostrophe (EX-6).' }, r: 'VOC-2 EX-6' },
        { s: 'si si SCONJ 2 mark; uenies venio VERB 6 advcl; , , PUNCT 4 punct; Marce Marcus PROPN 6 vocative Case=Voc|Gender=Masc|Number=Sing; , , PUNCT 4 punct; gaudebo gaudeo VERB 0 root', fr: 'Si tu viens, Marcus, je me réjouirai.', ask: [['head', 4]], n: { 4: 'L\'apostrophe est écrite dans la subordonnée, mais elle s\'adresse à toute la phrase : elle dépend du prédicat principal *gaudebo* (VOC-1, Pinkster § 22.56).' }, r: 'VOC-1' },
        { s: 'audi audio VERB 0 root; mi meus DET 3 det; fili filius NOUN 1 vocative Case=Voc|Gender=Masc|Number=Sing', fr: 'Écoute, mon fils.', ask: [['lemme', 2], ['rel', 2, ['amod', 'nmod', 'vocative']]], n: { 2: '*mi* : vocatif de *meus*, `DET` `det` du nom (VOC-2, POS-2).', 3: '`Case=Voc` (VOC-2).' }, r: 'VOC-2 POS-2' },
        { s: 'ecce ecce INTJ 2 discourse; homo homo NOUN 0 root', fr: 'Voici l\'homme.', ask: [['head', 1], ['upos', 1]], n: { 1: '*ecce* + nom : le nom est la racine, *ecce* en dépend en `discourse` (VOC-4).' }, r: 'VOC-4' },
        { s: 'audi audio VERB 0 root; o o INTJ 3 discourse; Marce Marcus PROPN 1 vocative Case=Voc|Gender=Masc|Number=Sing', fr: 'Écoute, ô Marcus.', ask: [['upos', 2], ['head', 2], ['rel', 2, ['advmod:emph', 'vocative', 'mark']]], n: { 2: '*o* est une interjection d\'appel (Pinkster § 22.50) : `INTJ` `discourse`, rattaché à l\'apostrophe qu\'il introduit, et non `PART` `advmod:emph` (VOC-3, LI-6).' }, r: 'VOC-3 LI-6' },
        { s: 'uae vae INTJ 0 root; uictis vinco VERB 1 obl', fr: 'Malheur aux vaincus !', ask: [['rel', 2, ['obl:arg', 'iobj', 'nmod']], ['lemme', 1]], n: { 2: '*uae* + datif : l\'interjection est la racine, le datif est `obl` (VOC-5). Participe substantivé : `VERB`, lemme *vinco* (PTC-4).', 1: '*v* consonantique : lemme *vae*.' }, r: 'VOC-5 PTC-4' },
      ]
    },
    {
      titre: 'Thème, queue, racine',
      lecon: `- **Thème** : groupe nominal en tête, sans fonction marquée dans la proposition qui suit, souvent repris par un pronom (*ille uir, eum non noui*) : \`dislocated\` du prédicat. Le pronom de reprise garde sa fonction (EX-1).
- Un constituant en tête qui porte une **préposition** ou un cas de complément (*de amicitia…*) n'est **pas** un thème : \`obl\` (EX-2).
- **Queue** : groupe ajouté après la proposition, de même référent qu'un constituant. Il double un **pronom** (*eum laudo, Marcum*) : \`dislocated\` du prédicat, comme le thème. Il précise un **nom** (*pretium recepi, denarios decem*) : \`appos\` de ce nom (EX-4).
- Une **parenthèse** sans lien grammatical est \`parataxis\` du prédicat hôte (EX-5).
- Chaque phrase a **une seule racine**, le prédicat de sa principale ; le point-virgule et le deux-points ne coupent pas la phrase (EX-7).`,
      ex: [
        { s: 'ille ille DET 2 det; uir vir NOUN 5 dislocated; eum is DET 5 obj; non non PART 5 advmod:neg; noui nosco VERB 0 root', fr: 'Cet homme-là, je ne le connais pas.', ask: [['rel', 2, ['obj', 'nsubj', 'appos']], ['rel', 3]], n: { 2: 'Groupe en tête sans fonction marquée, repris par *eum* : `dislocated` (EX-1).', 3: 'Le pronom de reprise garde sa fonction (EX-1).', 5: '*noui* « je connais » : lemme *nosco* (LV-6).' }, r: 'EX-1 LV-6' },
        { s: 'de de ADP 2 case; amicitia amicitia NOUN 4 obl; multa multus DET 4 obj; dixit dico VERB 0 root', fr: 'Sur l\'amitié, il a dit beaucoup de choses.', ask: [['rel', 2, ['dislocated', 'nmod', 'obl:arg']]], n: { 2: 'Un constituant en tête avec une préposition n\'est pas un thème : `obl` (EX-2).' }, r: 'EX-2' },
        { s: 'eum is DET 2 obj; laudo laudo VERB 0 root; Marcum Marcus PROPN 2 dislocated', fr: 'Je le loue, Marcus.', ask: [['rel', 3, ['appos', 'obj', 'vocative']], ['head', 3]], n: { 3: 'Queue qui double le pronom *eum*, déjà objet : `dislocated` du prédicat, comme un thème (EX-4).' }, r: 'EX-4' },
        { t: 'qcm', q: 'Une phrase de l\'édition contient deux propositions principales séparées par un point-virgule. Combien de racines ?', o: ['Une : le point-virgule ne coupe pas la phrase ; la seconde principale dépend de la première', 'Deux : une par principale', 'Autant que de verbes', 'Aucune : on choisit la ponctuation comme tête'], a: 0, e: 'Chaque phrase a une seule racine ; le point, le point d\'interrogation et le point d\'exclamation seuls la délimitent (EX-7).', r: 'EX-7' },
      ]
    },
    {
      titre: 'La ponctuation',
      lecon: `Chaque signe est \`PUNCT\`, de lemme sa forme, en \`punct\`, **sans dépendant** (EX-6). On le rattache :

- entre des **conjoints** : au conjoint qui **suit** ;
- **avant ou après** une subordonnée, une apposition, une apostrophe, une parenthèse : à la **tête de cette unité** ;
- signes **appariés** (guillemets, parenthèses) : tous deux à la tête de l'unité encadrée ;
- signe **final** : à la **racine** ;
- sinon : au nœud le plus haut qui garde l'arbre projectif.`,
      ex: [
        { s: 'Marcus Marcus PROPN 2 nsubj; uenit venio VERB 0 root; . . PUNCT 2 punct', fr: 'Marcus est venu.', ask: [['head', 3], ['upos', 3]], n: { 3: 'Le signe final se rattache à la racine ; `PUNCT`, lemme égal à la forme (EX-6).' }, r: 'EX-6' },
        { s: 'Marcus Marcus PROPN 6 nsubj; , , PUNCT 3 punct; Gaius Gaius PROPN 1 conj; et et CCONJ 5 cc; Titus Titus PROPN 1 conj; uenerunt venio VERB 0 root; . . PUNCT 6 punct', fr: 'Marcus, Gaius et Titus sont venus.', ask: [['head', 2], ['head', 7]], n: { 2: 'Entre deux conjoints, la virgule se rattache au conjoint qui suit (EX-6).', 7: 'Signe final : racine.' }, r: 'EX-6 CO-1' },
        { s: 'si si SCONJ 2 mark; uenies venio VERB 4 advcl; , , PUNCT 2 punct; gaudebo gaudeo VERB 0 root; . . PUNCT 4 punct', fr: 'Si tu viens, je me réjouirai.', ask: [['head', 3]], n: { 3: 'Virgule après une subordonnée : elle se rattache à la tête de cette subordonnée (EX-6).' }, r: 'EX-6' },
        { s: 'Marcus Marcus PROPN 2 nsubj; uenit venio VERB 0 root; . . PUNCT 2 punct', fr: 'Marcus est venu.', ask: [['err', 3, 1, 'punct']], e: 'Le signe final se rattache à la racine, pas au mot qui le précède (EX-6).', r: 'EX-6' },
      ]
    },
    {
      titre: 'Expressions figées et ordre des mots',
      lecon: `- \`fixed\` est réservé à une **liste fermée** de suites contiguës qui valent un seul mot grammatical (*quam ob rem*, *simul ac*, *id est*, *ne quidem* en contact). Le premier mot est tête et prend la relation de l'expression ; les suivants en dépendent en \`fixed\` et gardent catégorie et lemme (FIX-1, FIX-2).
- Les suites dont un élément fléchit (*res publica*, *pater familias*) ou un corrélatif + subordonnant (*ita ut*) ont leur **analyse ordinaire** (FIX-3).
- *quod* devant *si*, *ubi*, *cum* en tête de phrase (*quod si…*) est un connecteur : \`PART\` \`discourse\` du prédicat principal (FIX-4).
- La **place** d'un mot ne change jamais sa relation (ORD-1). Un mot séparé de sa tête (**hyperbate**) dépend de sa tête grammaticale, quelle que soit la distance ; les arbres non projectifs sont permis (ORD-2).`,
      ex: [
        { s: 'quam qui DET 4 advmod; ob ob ADP 1 fixed; rem res NOUN 1 fixed; abiit abeo VERB 0 root', fr: 'C\'est pourquoi il est parti.', ask: [['head', 3], ['rel', 2, ['case', 'mark', 'flat']]], n: { 3: 'Chaque mot suivant dépend directement du premier (FIX-1).', 2: '*quam ob rem* est dans la liste fermée : `fixed` (FIX-2).', 1: 'La tête prend la relation du mot unique correspondant, *quare* : `advmod` (FIX-2).' }, r: 'FIX-1 FIX-2' },
        { s: 'rem res NOUN 3 obj; publicam publicus ADJ 1 amod; defendit defendo VERB 0 root', fr: 'Il défend l\'État.', ask: [['rel', 2, ['fixed', 'flat', 'nmod']]], n: { 2: '*res publica* fléchit : ce n\'est pas une expression `fixed`, mais un nom et son adjectif, `amod` (FIX-3).' }, r: 'FIX-3' },
        { s: 'quod quod PART 4 discourse; si si SCONJ 3 mark; ueneris venio VERB 4 advcl; gaudebo gaudeo VERB 0 root', fr: 'Or, si tu viens, je me réjouirai.', ask: [['upos', 1], ['head', 1]], n: { 1: '*quod si* en tête de phrase : *quod* est un connecteur, `PART` `discourse` du prédicat principal ; il ne forme pas d\'expression figée avec *si* (FIX-4).' }, r: 'FIX-4 PAR-3' },
        { s: 'magnum magnus ADJ 4 amod; nobis nos PRON 3 obl:arg; attulit affero VERB 0 root; dolorem dolor NOUN 3 obj', fr: 'Il nous a causé une grande douleur.', ask: [['head', 1], ['lemme', 3]], n: { 1: 'Hyperbate : l\'adjectif dépend de son nom *dolorem*, quelle que soit la distance (ORD-2).', 3: 'Lemme *affero* (LV-10).' }, r: 'ORD-2 LV-10' },
        { t: 'qcm', q: 'Dans *Caesar uicit* et *uicit Caesar*, la relation de *Caesar* :', o: ['est la même, `nsubj`', 'est `nsubj` dans le premier, `obj` dans le second', 'dépend de la ponctuation', 'est `dislocated` quand il est en tête'], a: 0, e: 'La place d\'un mot ne change jamais sa relation (ORD-1).', r: 'ORD-1' },
        { t: 'tri', q: '`fixed` ou analyse ordinaire ?', cats: ['`fixed`', 'analyse ordinaire'], l: [['*quam ob rem*', 0], ['*res publica*', 1], ['*simul ac*', 0], ['*ita ut*', 1], ['*id est* « c\'est-à-dire »', 0], ['*pater familias*', 1], ['*quod si*', 1], ['*ne quidem* (en contact)', 0]], e: '`fixed` seulement pour la liste fermée de FIX-2. Ce qui fléchit, ou un corrélatif suivi d\'un subordonnant, garde son analyse (FIX-3) ; *quod si* : connecteur + subordonnant (FIX-4).', r: 'FIX-2 FIX-3 FIX-4' },
      ]
    }
  ]
});
