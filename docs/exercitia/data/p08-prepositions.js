/* Partie 8 : prépositions. */
EXERCITIA.part({
  id: 'prep', num: 8, titre: 'Les prépositions',
  resume: 'case sur la tête du groupe, postpositions et mecum, causa et gratia, préposition ou adverbe, usque, préposition devant un adverbe ou une proposition, prépositions coordonnées.',
  regles: ['PRE-1…8'],
  intro: `Une préposition n'est jamais la tête de son groupe : elle dépend du **nom qu'elle régit** en \`case\`, et c'est ce nom qui porte la relation du groupe (\`obl\`, \`obl:lmod\`, \`nmod\`…). Le reste de cette partie règle les cas limites.`,
  sections: [
    {
      titre: 'La préposition dépend de la tête du groupe',
      lecon: `Une préposition est \`ADP\` (\`AdpType=Prep\`). Elle dépend en \`case\` de la **tête** du groupe qu'elle régit : le nom, le pronom ou le mot substantivé, **jamais un adjectif ou un déterminant** de ce groupe, même s'il est plus proche (PRE-1).

La place n'y change rien : *magna cum laude*, *qua de causa* : *cum* et *de* sont \`case\` de *laude* et *causa*.

Une **postposition** (*tenus*, *uersus*) a la même analyse, avec \`AdpType=Post\`. *mecum*, *tecum*, *quibuscum* se découpent : *me* + *cum* ; le pronom porte la relation, *cum* est son \`case\` (PRE-2).`,
      ex: [
        { s: 'in in ADP 3 case; magnam magnus ADJ 3 amod; urbem urbs NOUN 4 obl:lmod; uenit venio VERB 0 root', fr: 'Il vient dans une grande ville.', ask: [['head', 1], ['rel', 1, ['mark', 'advmod', 'obl']]], n: { 1: 'La préposition dépend du nom régi, non de l\'adjectif qui la suit (PRE-1).' }, r: 'PRE-1' },
        { s: 'Marcus Marcus PROPN 5 nsubj; magna magnus ADJ 4 amod; cum cum ADP 4 case; laude laus NOUN 5 obl; uicit vinco VERB 0 root', fr: 'Marcus l\'a emporté avec de grands éloges.', ask: [['head', 3], ['head', 2]], n: { 3: '*cum* est placé après l\'adjectif, mais il est `case` du nom *laude* (PRE-1).', 2: 'L\'adjectif est `amod` du nom.', 4: 'La tête du groupe porte sa relation : manière, `obl`.' }, r: 'PRE-1' },
        { s: 'qua qui DET 3 det; de de ADP 3 case; causa causa NOUN 4 obl; abiit abeo VERB 0 root', fr: 'Pour cette raison, il est parti.', ask: [['head', 2], ['upos', 1]], n: { 2: '*de* est `case` de *causa*, la tête du groupe (PRE-1).', 1: 'Relatif de liaison accordé à un nom : `DET` (DET-3).' }, r: 'PRE-1 DET-3' },
        { s: 'me ego PRON 3 obl; ~cum cum ADP 1 case; ambulat ambulo VERB 0 root', fr: 'Il se promène avec moi.', ask: [['head', 2], ['rel', 1, ['nmod', 'obj', 'case']]], n: { 2: '*mecum* est découpé : *cum* est `case` du pronom (PRE-2).', 1: 'Le pronom porte la relation du groupe : accompagnement, `obl`.' }, r: 'PRE-2' },
        { s: 'cum cum ADP 2 case; amicis amicus NOUN 3 obl; cenat ceno VERB 0 root', fr: 'Il dîne avec ses amis.', ask: [['err', 1, 3, 'case']], e: 'La préposition ne dépend jamais du verbe : elle est `case` du nom qu\'elle régit, et c\'est le nom qui dépend du verbe (PRE-1).', r: 'PRE-1' },
        { t: 'qcm', q: '*in hac urbe* : de quel mot *in* dépend-il ?', o: ['*urbe*', '*hac*', 'du verbe', 'il est la tête du groupe'], a: 0, e: 'La préposition dépend de la tête du groupe, le nom, jamais du déterminant (PRE-1).', r: 'PRE-1' },
      ]
    },
    {
      titre: 'causa, gratia',
      lecon: `*causa*, *gratia* (« pour », « en vue de ») avec un génitif **restent des noms** (\`NOUN\`). Ils prennent la relation du groupe (\`obl\` en général), et le génitif en dépend en \`nmod\` : *honoris causa* (PRE-3). Le possessif de *mea causa* est \`det\`.

**Test** : *causa* s'accorde avec le possessif (*mea causa*) : c'est un nom, où qu'il soit placé.`,
      ex: [
        { s: 'honoris honor NOUN 2 nmod; causa causa NOUN 3 obl; uenit venio VERB 0 root', fr: 'Il est venu pour l\'honneur.', ask: [['upos', 2], ['head', 1]], n: { 2: '*causa* reste un nom (PRE-3).', 1: 'Le génitif est `nmod` de *causa*.' }, r: 'PRE-3' },
        { s: 'mea meus DET 2 det; causa causa NOUN 4 obl; hoc hic DET 4 obj; fecit facio VERB 0 root', fr: 'Il a fait cela pour moi.', ask: [['rel', 1, ['nmod', 'case', 'obl']], ['rel', 2, ['case', 'mark', 'advmod']]], n: { 1: 'Possessif accordé : `det` (PRE-3, POS-2).', 2: '*causa* est le nom tête du groupe : `obl`.' }, r: 'PRE-3 POS-2' },
        { s: 'pacis pax NOUN 2 nmod; gratia gratia NOUN 4 obl; legatos legatus NOUN 4 obj; misit mitto VERB 0 root', fr: 'Il envoya des ambassadeurs pour la paix.', ask: [['err', 1, 4, 'obl']], e: '*gratia* n\'est pas une postposition : c\'est un nom, tête du groupe en `obl`, et le génitif *pacis* en dépend en `nmod` (PRE-3).', r: 'PRE-3' },
      ]
    },
    {
      titre: 'Préposition ou adverbe ?',
      lecon: `*ante*, *post*, *contra*, *circa*, *prope*, *supra*… sont prépositions **s'ils régissent une forme casuelle** (\`ADP\` \`case\`), adverbes sinon (PRE-4). L'adverbe prend :

- \`advmod:tmod\` au sens de temps (*paulo ante*, *post* « ensuite ») ;
- \`advmod:lmod\` au sens de lieu (*prope* « auprès », *supra*) ;
- \`advmod\` sinon (*contra* « en retour »).

*multis post annis* : *post* est un adverbe \`advmod:tmod\` du verbe, et l'ablatif de mesure *annis* en dépend en \`obl\`.

*usque* devant une préposition (*usque ad mortem*) est \`ADV\` \`advmod\` du nom (PRE-5).
Une préposition devant un adverbe (*de repente*, *in perpetuum*) est \`case\` de l'adverbe, qui garde sa catégorie (PRE-6).`,
      ex: [
        { s: 'post post ADP 2 case; bellum bellum NOUN 3 obl:tmod; rediit redeo VERB 0 root', fr: 'Après la guerre, il revint.', ask: [['upos', 1], ['rel', 1, ['advmod:tmod', 'mark', 'obl']]], n: { 1: '*post* régit l\'accusatif *bellum* : préposition, `ADP` `case` (PRE-4).' }, r: 'PRE-4' },
        { s: 'post post ADV 2 advmod:tmod; rediit redeo VERB 0 root', fr: 'Ensuite, il revint.', ask: [['upos', 1], ['rel', 1, ['case', 'advmod', 'mark']]], n: { 1: '*post* ne régit rien : adverbe de temps, `ADV` `advmod:tmod` (PRE-4).' }, r: 'PRE-4' },
        { s: 'multis multus DET 2 det; annis annus NOUN 3 obl; post post ADV 4 advmod:tmod; rediit redeo VERB 0 root', fr: 'Bien des années après, il revint.', ask: [['upos', 3], ['head', 2]], n: { 3: '*post* ne régit pas *annis* (ablatif de mesure) : adverbe (PRE-4).', 2: 'L\'ablatif de mesure dépend de l\'adverbe en `obl` (PRE-4).' }, r: 'PRE-4' },
        { s: 'prope prope ADP 2 case; urbem urbs NOUN 3 obl:lmod; habitat habito VERB 0 root', fr: 'Il habite près de la ville.', ask: [['upos', 1]], n: { 1: '*prope* régit l\'accusatif : `ADP` (PRE-4).' }, r: 'PRE-4' },
        { s: 'hostes hostis NOUN 3 nsubj; prope prope ADV 3 advmod:lmod; stabant sto VERB 0 root', fr: 'Les ennemis se tenaient tout près.', ask: [['upos', 2], ['rel', 2, ['case', 'advmod', 'advmod:tmod']]], n: { 2: 'Sans régime, *prope* est un adverbe ; au sens de lieu, `advmod:lmod` (PRE-4).' }, r: 'PRE-4' },
        { s: 'usque usque ADV 3 advmod; ad ad ADP 3 case; mortem mors NOUN 4 obl:tmod; pugnauit pugno VERB 0 root', fr: 'Il combattit jusqu\'à la mort.', ask: [['upos', 1], ['head', 1]], n: { 1: '*usque* devant une préposition : `ADV` `advmod` du nom régi (PRE-5).' }, r: 'PRE-5' },
        { s: 'de de ADP 2 case; repente repente ADV 3 advmod; abiit abeo VERB 0 root', fr: 'Il partit tout à coup.', ask: [['head', 1], ['upos', 2]], n: { 1: 'La préposition dépend de l\'adverbe en `case` (PRE-6).', 2: 'L\'adverbe garde sa catégorie, et le groupe prend sa relation, `advmod` (PRE-6).' }, r: 'PRE-6' },
        { t: 'tri', q: '`ADP` (préposition) ou `ADV` (adverbe) ?', cats: ['`ADP`', '`ADV`'], l: [['*ante* urbem', 0], ['paulo *ante*', 1], ['*post* bellum', 0], ['multis *post* annis', 1], ['*contra* hostes', 0], ['*circa* muros', 0], ['*supra* scripsi', 1], ['*usque* ad mortem', 1], ['*usque* Romam', 0], ['*prope* adsunt', 1]], e: 'Préposition si le mot régit une forme casuelle (PRE-4). *multis post annis* : *annis* n\'est pas régi par *post* mais en dépend comme mesure. *usque* devant *ad* est adverbe ; devant un nom seul, il est préposition (PRE-5).', r: 'PRE-4 PRE-5' },
      ]
    },
    {
      titre: 'Coordination et propositions',
      lecon: `- Une préposition **non répétée** devant des noms coordonnés (*in urbe et agris*) ne dépend que du **premier** conjoint (PRE-8, CO-4).
- Deux prépositions coordonnées pour un seul nom (*ante et post bellum*) : la première est \`case\` du nom, la seconde \`conj\` de la première, et *et* \`cc\` de la seconde (PRE-8).
- Une préposition qui régit un **infinitif** ou un **pronom suivi d'une proposition** (*pro eo quod*) dépend de cet infinitif ou de ce pronom en \`case\` (PRE-7). *antequam*, *postquam*, *priusquam* sont des subordonnants (partie 14).`,
      ex: [
        { s: 'in in ADP 2 case; urbe urbs NOUN 5 obl:lmod; et et CCONJ 4 cc; agris ager NOUN 2 conj; uiuunt vivo VERB 0 root', fr: 'Ils vivent en ville et aux champs.', ask: [['head', 1], ['head', 4]], n: { 1: 'Préposition non répétée : elle ne dépend que du premier conjoint (PRE-8, CO-4).', 4: 'Second conjoint : `conj` du premier (CO-1).', 3: 'La conjonction dépend du conjoint qu\'elle introduit (CO-1).' }, r: 'PRE-8 CO-4 CO-1' },
        { s: 'ante ante ADP 4 case; et et CCONJ 3 cc; post post ADP 1 conj; bellum bellum NOUN 5 obl:tmod; laborauit laboro VERB 0 root', fr: 'Il a travaillé avant et après la guerre.', ask: [['head', 3], ['rel', 3, ['case', 'cc', 'advmod']]], n: { 3: 'La seconde préposition est `conj` de la première (PRE-8).', 1: 'La première préposition est `case` du nom (PRE-8).' }, r: 'PRE-8' },
        { s: 'Marcum Marcus PROPN 5 obj; pro pro ADP 3 case; eo is DET 5 obl; quod quod SCONJ 7 mark; nos nos PRON 7 obj; adiuuit adjuvo VERB 3 acl; laudo laudo VERB 0 root', fr: 'Je loue Marcus parce qu\'il nous a aidés.', ask: [['head', 2], ['lemme', 6]], n: { 2: '*pro* dépend du pronom *eo* en `case` ; la proposition en *quod* complète *eo* (PRE-7).', 6: '*j* consonantique dans le lemme : *adjuvo* (LX-3).' }, r: 'PRE-7' },
      ]
    }
  ]
});
