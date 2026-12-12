/* Partie 13 : propositions relatives. */
EXERCITIA.part({
  id: 'rel', num: 13, titre: 'Les propositions relatives',
  resume: 'acl:relcl, fonction du relatif, relatives autonomes (csubj:relcl, ccomp:relcl, advcl:relcl, xcomp:relcl), ubi relatif, relative antéposée, relatif de liaison, interrogative indirecte.',
  regles: ['REL-1…5', 'CIR-3', 'EX-3', 'CN-3'],
  intro: `Le relatif joue **deux rôles** : il a une fonction dans sa proposition (\`nsubj\`, \`obj\`, \`obl\`…), et sa proposition dépend de l'antécédent (\`acl:relcl\`). Le sous-type \`:relcl\` se décide **toujours** (GEN-6).`,
  sections: [
    {
      titre: 'Relative avec antécédent',
      lecon: `- La relative dépend de son **antécédent** en \`acl:relcl\`. Sa tête est le **prédicat** de la relative (REL-1). Un démonstratif corrélatif (*is qui*, *id quod*) est un antécédent.
- Le relatif **garde sa fonction** dans la relative : \`nsubj\`, \`obj\`, \`obl\`… Il est \`PRON\` ; le relatif **déterminant** accordé à un nom (*quo die*, *quae res*) est \`DET\` \`det\` (REL-3, DET-3).
- Si la relative a une copule, la règle de *sum* s'y applique : dans *qui in mensa est*, *mensa* est la tête de la relative.`,
      ex: [
        { s: 'puer puer NOUN 4 nsubj; quem qui PRON 3 obj; uides video VERB 1 acl:relcl; currit curro VERB 0 root', fr: 'L\'enfant que tu vois court.', ask: [['rel', 2, ['nsubj', 'mark', 'det']], ['head', 3]], n: { 2: 'Le relatif garde sa fonction dans la relative : objet de *uides* (REL-3).', 3: 'La relative dépend de l\'antécédent en `acl:relcl` (REL-1).' }, r: 'REL-1 REL-3' },
        { s: 'liber liber NOUN 6 nsubj; qui qui PRON 4 nsubj; in in ADP 4 case; mensa mensa NOUN 1 acl:relcl; est sum AUX 4 cop; meus meus DET 0 root; est sum AUX 6 cop', fr: 'Le livre qui est sur la table est à moi.', ask: [['head', 2], ['head', 4]], n: { 2: 'Dans la relative, *in mensa est* : le lieu est prédicat et tête ; *qui* est son sujet (COP-1, REL-3).', 4: 'La tête de la relative dépend de l\'antécédent (REL-1).', 6: 'Le possessif attribut est la tête de la principale (DET-5).' }, r: 'REL-1 REL-3 COP-1' },
        { s: 'urbs urbs NOUN 5 nsubj; in in ADP 3 case; qua qui PRON 4 obl:lmod; habito habito VERB 1 acl:relcl; magna magnus ADJ 0 root; est sum AUX 5 cop', fr: 'La ville où j\'habite est grande.', ask: [['rel', 3, ['obl', 'nmod', 'mark']], ['head', 3]], n: { 3: 'Le relatif a sa fonction dans la relative : lieu, `obl:lmod` (REL-3, LT-1).', 2: 'La préposition dépend du relatif (PRE-1).' }, r: 'REL-3' },
        { s: 'is is DET 4 nsubj:pass; qui qui PRON 3 nsubj; laborat laboro VERB 1 acl:relcl; laudatur laudo VERB 0 root', fr: 'Celui qui travaille est loué.', ask: [['head', 3], ['upos', 1]], n: { 3: 'Le démonstratif corrélatif est un antécédent : `acl:relcl` de *is* (REL-1).', 1: '*is* : `DET` (DET-1).' }, r: 'REL-1' },
        { s: 'Marcus Marcus PROPN 4 nsubj; eo is DET 3 det; die dies NOUN 4 obl:tmod; uenit venio VERB 0 root; quo qui PRON 7 obl:tmod; Gaius Gaius PROPN 7 nsubj; abiit abeo VERB 3 acl:relcl', fr: 'Marcus est arrivé le jour où Gaius est parti.', ask: [['rel', 5, ['mark', 'obl', 'det']], ['head', 7]], n: { 5: '*quo* « où » (« ce jour-là ») a une fonction de temps dans la relative : `obl:tmod` (REL-3, LT-2).', 7: 'La relative dépend de l\'antécédent *die*.' }, r: 'REL-1 REL-3' },
        { s: 'puer puer NOUN 4 nsubj; quem qui PRON 3 obj; uides video VERB 1 acl:relcl; currit curro VERB 0 root', fr: 'L\'enfant que tu vois court.', ask: [['err', 3, 4, 'advcl']], e: 'Une relative avec antécédent dépend de lui, et non du verbe principal : `acl:relcl` (REL-1).', r: 'REL-1' },
      ]
    },
    {
      titre: 'Relatives autonomes et adverbes relatifs',
      lecon: `Sans antécédent, la relative prend la **relation de sa fonction** dans la phrase, suivie de \`:relcl\` (REL-2) : sujet \`csubj:relcl\`, objet \`ccomp:relcl\`, circonstant \`advcl:relcl\`, attribut d'un verbe copulatif autre que *sum* \`xcomp:relcl\`.

- Au sens de lieu, *ubi*, *unde*, *quo*, *qua* sont des **adverbes relatifs** (\`ADV\`, \`advmod:lmod\` dans leur proposition). Leur proposition est \`acl:relcl\` de l'antécédent (*locus ubi…*) ou \`advcl:relcl\` sans antécédent (CIR-3).
- Une relative **antéposée** reprise par un pronom (*qui…, is…*) est \`acl:relcl\` de ce pronom ; reprise par un adverbe (*ubi…, ibi…*), elle dépend du prédicat principal ; jamais \`dislocated\` (EX-3).
- Une relative sans antécédent qui complète un **adjectif** (*dignus qui…*) est \`ccomp:relcl\` (CN-3).`,
      ex: [
        { s: 'qui qui PRON 3 nsubj; bene bene ADV 3 advmod; amat amo VERB 5 csubj:relcl; bene bene ADV 5 advmod; castigat castigo VERB 0 root', fr: 'Qui aime bien châtie bien.', ask: [['rel', 3, ['acl:relcl', 'nsubj', 'csubj']], 'arbre'], n: { 3: 'Relative sans antécédent, sujet de la principale : `csubj:relcl` (REL-2).', 1: 'Le relatif est sujet dans sa relative (REL-3).' }, r: 'REL-2 REL-3' },
        { s: 'quae qui PRON 2 obj; dixisti dico VERB 3 ccomp:relcl; audiui audio VERB 0 root', fr: 'J\'ai entendu ce que tu as dit.', ask: [['rel', 2, ['acl:relcl', 'ccomp', 'obj']], ['rel', 1]], n: { 2: 'Relative autonome objet : `ccomp:relcl` (REL-2).', 1: '`obj` de *dixisti* (REL-3).' }, r: 'REL-2' },
        { s: 'Marcus Marcus PROPN 2 nsubj; fit fio VERB 0 root; quod qui PRON 2 xcomp:relcl; pater pater NOUN 3 nsubj; est sum AUX 3 cop', fr: 'Marcus devient ce qu\'est son père.', ask: [['head', 5], ['rel', 3, ['acl:relcl', 'ccomp:relcl', 'nsubj']]], n: { 5: 'Dans la relative, le relatif est l\'attribut de *est* : il en est la tête (COP-1).', 3: 'La relative est l\'attribut de *fio* : `xcomp:relcl` (REL-2).' }, r: 'REL-2 COP-1' },
        { s: 'uideo video VERB 0 root; locum locus NOUN 1 obj; ubi ubi ADV 5 advmod:lmod; Marcus Marcus PROPN 5 nsubj; habitat habito VERB 2 acl:relcl', fr: 'Je vois l\'endroit où habite Marcus.', ask: [['upos', 3], ['rel', 3, ['mark', 'advmod', 'obl:lmod']]], n: { 3: '*ubi* de lieu : adverbe relatif, `ADV` `advmod:lmod` dans sa proposition, et non subordonnant (CIR-3).', 5: 'Avec antécédent : `acl:relcl` (CIR-3).' }, r: 'CIR-3' },
        { s: 'ubi ubi ADV 3 advmod:lmod; Marcus Marcus PROPN 3 nsubj; habitat habito VERB 5 advcl:relcl; ibi ibi ADV 5 advmod:lmod; maneo maneo VERB 0 root', fr: 'Là où habite Marcus, je reste.', ask: [['rel', 3, ['acl:relcl', 'dislocated', 'advcl']], ['head', 3]], n: { 3: 'Relative de lieu reprise par un adverbe : elle dépend du prédicat principal en `advcl:relcl`, sans être `dislocated` (EX-3, CIR-3).', 4: 'L\'adverbe de reprise garde sa relation (EX-3).' }, r: 'EX-3 CIR-3' },
        { s: 'qui qui PRON 2 nsubj; laborat laboro VERB 3 acl:relcl; is is DET 4 nsubj:pass; laudatur laudo VERB 0 root', fr: 'Celui qui travaille, celui-là est loué.', ask: [['head', 2], ['rel', 2, ['csubj:relcl', 'dislocated', 'advcl:relcl']]], n: { 2: 'Relative antéposée reprise par un pronom : `acl:relcl` de ce pronom (EX-3, REL-1).' }, r: 'EX-3 REL-1' },
        { s: 'Marcus Marcus PROPN 2 nsubj; dignus dignus ADJ 0 root; est sum AUX 2 cop; qui qui PRON 5 nsubj:pass; laudetur laudo VERB 2 ccomp:relcl', fr: 'Marcus mérite d\'être loué.', ask: [['rel', 5, ['acl:relcl', 'xcomp', 'csubj:relcl']], ['rel', 4]], n: { 5: 'Relative sans antécédent qui complète un adjectif : `ccomp:relcl` (CN-3).', 4: 'Le relatif garde sa fonction : sujet d\'un passif (REL-3).' }, r: 'CN-3 REL-3' },
        { t: 'tri', q: 'Relation de la relative en italique :', cats: ['`acl:relcl`', '`csubj:relcl`', '`ccomp:relcl`', '`advcl:relcl`'], l: [['puer *quem uides* currit', 0], ['*qui bene amat* bene castigat', 1], ['*quae dixisti* audiui', 2], ['*ubi habitat*, ibi maneo', 3], ['locum *ubi habitat* uideo', 0], ['is *qui laborat* laudatur', 0], ['dignus est *qui laudetur*', 2], ['*qui laborat*, is laudatur', 0]], e: 'Avec antécédent (y compris un pronom de reprise) : `acl:relcl` (REL-1, EX-3). Sans antécédent : la fonction dans la phrase + `:relcl` (REL-2) ; complément d\'adjectif : `ccomp:relcl` (CN-3).', r: 'REL-1 REL-2 EX-3 CN-3' },
      ]
    },
    {
      titre: 'Relatif de liaison et interrogative indirecte',
      lecon: `- **Relatif de liaison** : il commence une phrase de l'édition (après un point, un point-virgule). Sa proposition est la **racine** de la phrase, et le relatif garde sa fonction (REL-4). Après une virgule, c'est une relative ordinaire.
- **Interrogative indirecte** (*nescio quid dicas*) : \`ccomp\` (ou \`csubj\`), **pas une relative**, donc pas de \`:relcl\` (REL-5). Indices : subjonctif après un verbe de question, de savoir ou de dire ; formes propres à l'interrogatif (*quis*, *quid*, *uter*).`,
      ex: [
        { s: 'quem qui PRON 3 obj; Caesar Caesar PROPN 3 nsubj; laudauit laudo VERB 0 root', fr: '(Phrase précédente.) Celui-ci, César le loua.', ask: [['head', 3], ['rel', 1, ['nsubj', 'det', 'mark']]], n: { 3: 'Relatif de liaison en début de phrase : sa proposition est la racine (REL-4).', 1: 'Le relatif garde sa fonction : `obj` (REL-4).' }, r: 'REL-4' },
        { s: 'quae qui DET 2 det; res res NOUN 4 nsubj; Caesarem Caesar PROPN 4 obj; mouit moveo VERB 0 root', fr: '(Phrase précédente.) Cette chose émut César.', ask: [['upos', 1], ['rel', 1]], n: { 1: 'Relatif de liaison accordé à un nom : `DET` `det` (DET-3, REL-3).' }, r: 'REL-4 DET-3' },
        { s: 'nescio nescio VERB 0 root; quid quis PRON 3 obj; dicas dico VERB 1 ccomp', fr: 'Je ne sais pas ce que tu dis.', ask: [['rel', 3, ['ccomp:relcl', 'acl:relcl', 'obj']], ['lemme', 2]], n: { 3: 'Interrogative indirecte (subjonctif, forme *quid*) : `ccomp`, pas de `:relcl` (REL-5).', 2: '*quid* interrogatif : lemme *quis*, `PRON` (DET-2).' }, r: 'REL-5 DET-2' },
        { s: 'quae qui PRON 2 obj; dixisti dico VERB 3 ccomp:relcl; audiui audio VERB 0 root', fr: 'J\'ai entendu ce que tu as dit.', ask: [['err', 2, 3, 'ccomp']], e: 'Indicatif, sens de « ce que » : relative autonome, et non interrogative. Le sous-type `:relcl` est obligatoire (REL-2, test de REL).', r: 'REL-2 REL-5' },
        { t: 'tri', q: 'Relative autonome (`:relcl`) ou interrogative indirecte (`ccomp`) ?', cats: ['relative autonome', 'interrogative indirecte'], l: [['audiui *quae dixisti*', 0], ['nescio *quid dicas*', 1], ['rogo *quis uenerit*', 1], ['lego *quae scripsisti*', 0], ['scio *ubi sit*', 1], ['amo *quos amas*', 0]], e: 'Indicatif et sens de « ce que / ceux que » : relative (REL-2). Subjonctif après un verbe de question ou de savoir, ou *quis* / *quid* : interrogative (REL-5).', r: 'REL-2 REL-5' },
      ]
    }
  ]
});
