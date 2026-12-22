/* Partie 14 : circonstancielles, comparaison, corrélatives. */
EXERCITIA.part({
  id: 'circ', num: 14, titre: 'Circonstancielles et comparaison',
  resume: 'advcl et mark, corrélatifs, subordonnants composés, subordonnée sans verbe, quam, obl:cmp et advcl:cmp, ablatif de comparaison, mesure de la différence, manière (sicut, ita… ut), tam… quam, consécutives.',
  regles: ['CIR-1…8', 'UT-2', 'CMP-1…6', 'COR-1…9'],
  intro: `Une subordonnée circonstancielle est \`advcl\` du prédicat qu'elle modifie, **sans sous-type de sens** : temps, cause, condition, concession, but ont tous \`advcl\`. Seule la **comparaison** a ses sous-types : \`obl:cmp\` pour un terme sans verbe, \`advcl:cmp\` pour une proposition.`,
  sections: [
    {
      titre: 'Les circonstancielles',
      lecon: `- La subordonnée dépend du **prédicat qu'elle modifie** en \`advcl\`, quel que soit son sens. Le subordonnant (*cum*, *si*, *quia*, *postquam*, *dum*, *quamquam*, *ut* final…) est \`SCONJ\` \`mark\` du prédicat de **sa** proposition (CIR-1, CIR-2).
- Une finale ou consécutive non requise par le verbe est aussi \`advcl\` (UT-2).
- La **place** ne change rien. Un **corrélatif** de la principale (*tum*, *ita*, *tamen*, *ideo*) dépend du prédicat principal (\`advmod\`, \`advmod:tmod\` pour *tum*) ; la subordonnée ne se rattache pas à lui (CIR-4).
- **Subordonnants composés** : en deux mots contigus (*simul ac*, *ut primum*), le premier est \`mark\` et le second \`fixed\` ; séparés (*prius… quam*), le premier est \`advmod:tmod\` du prédicat principal, *quam* \`mark\` (CIR-5).
- Une subordonnée **sans verbe** (*quamquam fessus*) a pour tête le reste promu (ELL-1), en \`advcl\` (CIR-6).`,
      ex: [
        { s: 'si si SCONJ 2 mark; uenies venio VERB 3 advcl; gaudebo gaudeo VERB 0 root', fr: 'Si tu viens, je me réjouirai.', ask: [['rel', 2, ['ccomp', 'advcl:cmp', 'csubj']], ['head', 1]], n: { 2: 'Condition : `advcl`, sans sous-type (CIR-1).', 1: 'Le subordonnant dépend du prédicat de sa proposition (CIR-1).' }, r: 'CIR-1 CIR-2' },
        { s: 'cum cum SCONJ 3 mark; Caesar Caesar PROPN 3 nsubj; uenisset venio VERB 5 advcl; hostes hostis NOUN 5 nsubj; fugerunt fugio VERB 0 root', fr: 'Comme César était arrivé, les ennemis s\'enfuirent.', ask: ['arbre', ['upos', 1]], n: { 1: '*cum* + subjonctif : subordonnant, `SCONJ` `mark` (CIR-2).', 3: '`advcl` du prédicat principal (CIR-1).' }, r: 'CIR-1 CIR-2' },
        { s: 'legati legatus NOUN 2 nsubj; uenerunt venio VERB 0 root; ut ut SCONJ 5 mark; pacem pax NOUN 5 obj; peterent peto VERB 2 advcl', fr: 'Les ambassadeurs vinrent pour demander la paix.', ask: [['rel', 5, ['ccomp', 'xcomp', 'acl']]], n: { 5: 'Finale non exigée par *uenio* : `advcl` (UT-2).' }, r: 'UT-2' },
        { s: 'Marcus Marcus PROPN 7 nsubj; postquam postquam SCONJ 4 mark; Romam Roma PROPN 4 obl:lmod; uenit venio VERB 7 advcl; amicos amicus NOUN 7 obj; statim statim ADV 7 advmod:tmod; uisitauit visito VERB 0 root', fr: 'Marcus, après être arrivé à Rome, rendit aussitôt visite à ses amis.', ask: [['head', 4], ['head', 1]], n: { 4: 'La subordonnée, insérée dans la principale, dépend du même prédicat (CIR-4).', 1: '*Marcus* est le sujet de la principale.' }, r: 'CIR-4' },
        { s: 'quamquam quamquam SCONJ 2 mark; fessus fessus ADJ 6 advcl; erat sum AUX 2 cop; tamen tamen ADV 6 advmod; Marcus Marcus PROPN 6 nsubj; laborauit laboro VERB 0 root', fr: 'Bien qu\'il fût fatigué, Marcus travailla pourtant.', ask: [['head', 1], ['rel', 2, ['xcomp', 'advcl:pred', 'ccomp']]], n: { 1: '*fessus erat* : l\'adjectif prédicat est tête de la subordonnée, *quamquam* en dépend (COP-1, CIR-1).', 4: 'Le corrélatif dépend du prédicat principal (CIR-4).', 2: 'La subordonnée est `advcl` du prédicat principal.' }, r: 'CIR-1 CIR-4 COP-1' },
        { s: 'simul simul ADV 4 mark; ac atque CCONJ 1 fixed; Caesar Caesar PROPN 4 nsubj; uenit venio VERB 6 advcl; hostes hostis NOUN 6 nsubj; fugerunt fugio VERB 0 root', fr: 'Dès que César arriva, les ennemis s\'enfuirent.', ask: [['rel', 2, ['cc', 'mark', 'advmod']], ['upos', 1]], n: { 2: 'Subordonnant composé de deux mots contigus : le second est `fixed` du premier (CIR-5). Son lemme est *atque* (LEM-5).', 1: '*simul* : `SCONJ` `mark` (CIR-5).' }, r: 'CIR-5' },
        { s: 'prius prius ADV 2 advmod:tmod; abiit abeo VERB 0 root; quam quam SCONJ 5 mark; Marcus Marcus PROPN 5 nsubj; ueniret venio VERB 2 advcl', fr: 'Il partit avant que Marcus ne vînt.', ask: [['head', 1], ['rel', 1, ['mark', 'fixed', 'case']]], n: { 1: 'Subordonnant composé en deux parties séparées : le premier mot est `advmod:tmod` du prédicat principal (CIR-5, LT-3).', 3: '*quam* est `mark` de la subordonnée.' }, r: 'CIR-5' },
        { s: 'quamquam quamquam SCONJ 2 mark; fessus fessus ADJ 3 advcl; laborauit laboro VERB 0 root', fr: 'Quoique fatigué, il travailla.', ask: [['rel', 2, ['advcl:pred', 'amod', 'xcomp']], ['head', 1]], n: { 2: 'Subordonnée sans verbe : le reste promu est `advcl`, et le subordonnant son `mark` (CIR-6).', 1: 'Le subordonnant dépend du reste promu, tête de la subordonnée (CIR-6).' }, r: 'CIR-6' },
        { t: 'vf', q: 'Une subordonnée de condition reçoit `advcl:cond`, une subordonnée de temps `advcl:tmod`.', a: false, e: '`advcl` n\'a pas de sous-type de sens. Les seuls sous-types sont `advcl:cmp`, `advcl:abs`, `advcl:pred` et `advcl:relcl` (CIR-1).', r: 'CIR-1' },
      ]
    },
    {
      titre: 'La comparaison de degré',
      lecon: `- *quam* est \`SCONJ\` \`mark\` ; il dépend du **second terme** (CMP-1).
- Un second terme **sans verbe** (*maior quam Gaius*) est \`obl:cmp\` ; il garde son cas ; pas d'\`orphan\` (CMP-2).
- Un second terme **avec un verbe** (*maior quam putabam*) est \`advcl:cmp\` (CMP-3).
- L'**ablatif de comparaison** (*luce clarius*) est \`obl:cmp\` du comparatif (CMP-4).
- Le second terme se rattache au **mot qui porte le degré** : le comparatif (*melior*), ou le mot que modifient *magis*, *plus*, *minus* (*magis idoneus quam…* : sous *idoneus*) (CMP-5).
- La **mesure de la différence** (*multo maior*, *paulo ante*) est \`obl\`, non \`obl:cmp\` (CMP-6).`,
      ex: [
        { s: 'Marcus Marcus PROPN 2 nsubj; maior magnus ADJ 0 root; est sum AUX 2 cop; quam quam SCONJ 5 mark; Gaius Gaius PROPN 2 obl:cmp', fr: 'Marcus est plus grand que Gaius.', ask: [['rel', 5, ['nsubj', 'advcl:cmp', 'conj']], ['head', 4]], n: { 5: 'Second terme sans verbe : `obl:cmp` du comparatif (CMP-2).', 4: '*quam* dépend du second terme (CMP-1).' }, r: 'CMP-1 CMP-2' },
        { s: 'uia via NOUN 2 nsubj; longior longus ADJ 0 root; est sum AUX 2 cop; quam quam SCONJ 5 mark; putabam puto VERB 2 advcl:cmp', fr: 'La route est plus longue que je ne pensais.', ask: [['rel', 5, ['obl:cmp', 'ccomp', 'advcl']], ['lemme', 2]], n: { 5: 'Second terme avec un verbe : `advcl:cmp` (CMP-3).', 2: 'Comparatif : lemme du positif, *longus* (LJ-3).' }, r: 'CMP-3 LJ-3' },
        { s: 'sol sol NOUN 3 nsubj; luna luna NOUN 3 obl:cmp; maior magnus ADJ 0 root; est sum AUX 3 cop', fr: 'Le soleil est plus grand que la lune.', ask: [['rel', 2, ['obl', 'nmod', 'nsubj']]], n: { 2: 'Ablatif de comparaison : `obl:cmp` du comparatif (CMP-4).' }, r: 'CMP-4' },
        { s: 'Marcus Marcus PROPN 3 nsubj; multo multus DET 3 obl; maior magnus ADJ 0 root; est sum AUX 3 cop', fr: 'Marcus est beaucoup plus grand.', ask: [['rel', 2, ['obl:cmp', 'advmod', 'det']], ['upos', 2]], n: { 2: 'Mesure de la différence : `obl` du comparatif, non `obl:cmp` (CMP-6). C\'est l\'ablatif de *multus*, `DET`, et non un adverbe.' }, r: 'CMP-6 DET-1' },
        { s: 'Marcus Marcus PROPN 3 nsubj; magis magis ADV 3 advmod; idoneus idoneus ADJ 0 root; est sum AUX 3 cop; quam quam SCONJ 6 mark; Gaius Gaius PROPN 3 obl:cmp', fr: 'Marcus est plus apte que Gaius.', ask: [['head', 6], ['head', 2]], n: { 6: 'Avec *magis*, le second terme se rattache au mot que *magis* modifie, *idoneus* (CMP-5).', 2: '*magis* est `advmod` de l\'adjectif.' }, r: 'CMP-5' },
        { s: 'Marcus Marcus PROPN 2 nsubj; maior magnus ADJ 0 root; est sum AUX 2 cop; quam quam SCONJ 5 mark; Gaius Gaius PROPN 2 obl:cmp', fr: 'Marcus est plus grand que Gaius.', ask: [['err', 4, 2, 'mark']], e: '*quam* dépend du second terme, *Gaius*, et non du comparatif (CMP-1).', r: 'CMP-1' },
        { t: 'tri', q: 'Relation du mot en italique :', cats: ['`obl:cmp`', '`advcl:cmp`', '`obl`'], l: [['maior quam *Gaius*', 0], ['maior quam *putabam*', 1], ['*luce* clarior', 0], ['*multo* maior', 2], ['*paulo* ante', 2], ['melior quam *ego*', 0], ['plus quam *credis*', 1], ['*eo* magis', 2]], e: 'Second terme sans verbe et ablatif de comparaison : `obl:cmp` (CMP-2, CMP-4). Second terme avec verbe : `advcl:cmp` (CMP-3). Mesure de la différence : `obl` (CMP-6).', r: 'CMP-2 CMP-3 CMP-4 CMP-6' },
      ]
    },
    {
      titre: 'Manière, égalité, conséquence',
      lecon: `- **Manière** (*ut*, *sicut*, *uelut*, *tamquam*, *quasi*) : \`advcl:cmp\` du prédicat modifié ; subordonnant \`SCONJ\` \`mark\` (COR-1). Sans verbe (*sicut oues*), le reste promu est \`advcl:cmp\`, jamais \`obl:cmp\` (COR-2).
- **Corrélatif** de manière (*ita*, *sic*) : \`advmod\` du prédicat principal ; la subordonnée dépend aussi de ce prédicat (COR-3).
- **Égalité** *tam… quam* : *tam* est \`advmod\` du mot gradué ; le terme en *quam* en dépend (\`obl:cmp\` ou \`advcl:cmp\`) (COR-4). Sans mot gradué, entre deux termes de même fonction (*tam clerici quam laici*), c'est une **coordination** : *tam* et *quam* \`CCONJ\` \`cc\` (COR-5).
- **Consécutive** annoncée (*ita… ut*, *tantus… ut*) : \`advcl\`, non comparative (COR-8).
- *quasi* « environ » (*quasi decem*) : \`ADV\` \`advmod\` (COR-9).`,
      ex: [
        { s: 'ut ut SCONJ 2 mark; dixi dico VERB 4 advcl:cmp; ita ita ADV 4 advmod; feci facio VERB 0 root', fr: 'Comme je l\'ai dit, ainsi j\'ai fait.', ask: [['head', 2], ['rel', 2, ['advcl', 'obl:cmp', 'ccomp']]], n: { 2: 'La comparative dépend du prédicat principal, non du corrélatif *ita* (COR-3).', 3: 'Corrélatif : `advmod` du prédicat principal (COR-3).' }, r: 'COR-1 COR-3' },
        { s: 'milites miles NOUN 4 nsubj; sicut sicut SCONJ 3 mark; oues ovis NOUN 4 advcl:cmp; fugerunt fugio VERB 0 root', fr: 'Les soldats s\'enfuirent comme des moutons.', ask: [['rel', 3, ['obl:cmp', 'nmod', 'conj']], ['lemme', 3]], n: { 3: 'Comparative de manière sans verbe : le reste promu est `advcl:cmp`, et non `obl:cmp` (COR-2).' }, r: 'COR-2' },
        { s: 'Marcus Marcus PROPN 3 nsubj; tam tam ADV 3 advmod; fortis fortis ADJ 0 root; est sum AUX 3 cop; quam quam SCONJ 6 mark; Gaius Gaius PROPN 3 obl:cmp', fr: 'Marcus est aussi courageux que Gaius.', ask: [['head', 2], ['head', 6]], n: { 2: '*tam* gradue l\'adjectif : `advmod` de *fortis* (COR-4).', 6: 'Le terme en *quam* dépend du mot gradué ; sans verbe : `obl:cmp` (COR-4).' }, r: 'COR-4' },
        { s: 'tam tam CCONJ 2 cc; clerici clericus NOUN 5 nsubj; quam quam CCONJ 4 cc; laici laicus NOUN 2 conj; uenerunt venio VERB 0 root', fr: 'Clercs aussi bien que laïcs sont venus.', ask: [['upos', 3], ['rel', 4, ['obl:cmp', 'nsubj', 'advcl:cmp']]], n: { 3: 'Sans mot gradué, entre deux termes de même fonction : coordination, *quam* est `CCONJ` (COR-5).', 4: '`conj` du premier terme (COR-5).' }, r: 'COR-5' },
        { s: 'tanta tantus DET 2 det; uis vis NOUN 3 nsubj; fuit sum AUX 0 root; ut ut SCONJ 6 mark; muri murus NOUN 6 nsubj; caderent cado VERB 3 advcl', fr: 'Il y eut une force si grande que les murs tombèrent.', ask: [['rel', 6, ['advcl:cmp', 'ccomp', 'acl']], ['upos', 1]], n: { 6: 'Consécutive annoncée par un corrélatif : `advcl`, non comparative (COR-8, UT-2).', 1: '*tantus* : `DET` (DET-1).' }, r: 'COR-8 UT-2' },
        { s: 'quasi quasi ADV 2 advmod; decem decem NUM 3 nummod; milites miles NOUN 4 nsubj; uenerunt venio VERB 0 root', fr: 'Environ dix soldats sont venus.', ask: [['upos', 1], ['head', 1]], n: { 1: '*quasi* « environ » : `ADV` `advmod` du mot modifié (COR-9).' }, r: 'COR-9' },
        { s: 'milites miles NOUN 4 nsubj; sicut sicut SCONJ 3 mark; oues ovis NOUN 4 advcl:cmp; fugerunt fugio VERB 0 root', fr: 'Les soldats s\'enfuirent comme des moutons.', ask: [['err', 3, 1, 'nmod']], e: '*sicut oues* compare la manière de fuir : comparative de manière, `advcl:cmp` du prédicat *fugerunt* (COR-1, COR-2).', r: 'COR-1 COR-2' },
        { t: 'qcm', q: 'Pourquoi *sicut oues* est-il `advcl:cmp` et non `obl:cmp` ?', o: ['`obl:cmp` est réservé au second terme d\'une comparaison de degré ; une comparaison de manière sans verbe est une ellipse (`advcl:cmp`)', 'Parce que *oues* est au nominatif', 'Parce que *sicut* est un adverbe', 'Parce que la phrase est au parfait'], a: 0, e: 'Seule la comparaison de degré à un terme emploie `obl:cmp` (CMP-2). Une comparative de manière sans verbe suit l\'ellipse : `advcl:cmp` (COR-2, ELL-3).', r: 'COR-2 CMP-2 ELL-3' },
      ]
    }
  ]
});
