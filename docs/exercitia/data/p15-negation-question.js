/* Partie 15 : négation, question, particules et modalités. */
EXERCITIA.part({
  id: 'negint', num: 15, titre: 'Négation, question, particules',
  resume: 'advmod:neg et portée, ne… quidem, nec, mots négatifs ; question directe, -ne, num, utrum… an ; connecteurs (discourse), adverbes de liaison, etiam / quoque ; souhait et ordre.',
  regles: ['NEG-1…8', 'INT-1…4', 'INT-9', 'PAR-1…6', 'FOC-2…4', 'MOD-1…3', 'MOD-6'],
  intro: `Ces petits mots se rattachent selon leur **portée** : la négation au mot qu'elle nie, le connecteur au prédicat de la phrase qu'il relie, la particule d'emphase au mot qu'elle met en relief. Une question directe n'a **pas de structure propre** : son arbre est celui d'une déclarative.`,
  sections: [
    {
      titre: 'La négation',
      lecon: `- *non*, *haud* et l'adverbe *nē* sont \`PART\`, \`Polarity=Neg\`, et dépendent du mot qu'ils nient en \`advmod:neg\` (NEG-1).
- **Portée** : si la négation porte sur toute la proposition, elle dépend du **prédicat** (le verbe, ou le prédicat nominal) ; si elle porte sur un seul constituant (*non magnum agrum*), elle dépend de **ce constituant** (NEG-2). On ne la déplace pas selon le sens.
- *nē* adverbe (défense : *ne feceris*) est \`PART\` \`advmod:neg\` ; *nē* qui introduit une subordonnée est \`SCONJ\` \`mark\` ; même lemme *ne* (NEG-3).
- *ne… quidem* : *ne* (\`advmod:neg\`) et *quidem* (\`discourse\`) dépendent tous deux du mot encadré (NEG-4).
- *nec*, *neque* : \`CCONJ\` \`Polarity=Neg\`, \`cc\` (NEG-5).
- Mots négatifs : *nemo*, *nihil* \`PRON\` ; *nullus* \`DET\` ; *numquam* \`advmod:tmod\` ; *nusquam* \`advmod:lmod\` ; *nihil* adverbial (« en rien ») \`obl\` (NEG-6).
- Une négation seule (*an non ?*) est le reste promu (NEG-7). Plusieurs négations : chacune son analyse (NEG-8).`,
      ex: [
        { s: 'Marcus Marcus PROPN 3 nsubj; non non PART 3 advmod:neg Polarity=Neg; uenit venio VERB 0 root', fr: 'Marcus n\'est pas venu.', ask: [['upos', 2], ['head', 2]], n: { 2: 'Négation de proposition : `PART` `advmod:neg` du prédicat, `Polarity=Neg` (NEG-1, NEG-2).' }, r: 'NEG-1 NEG-2' },
        { s: 'non non PART 2 advmod:neg; magnum magnus ADJ 3 amod; agrum ager NOUN 4 obj; emit emo VERB 0 root', fr: 'Il a acheté un champ pas très grand.', ask: [['head', 1]], n: { 1: 'Négation locale : elle ne porte que sur *magnum* et en dépend (NEG-2).' }, r: 'NEG-2' },
        { s: 'ne ne PART 2 advmod:neg; feceris facio VERB 0 root', fr: 'Ne le fais pas !', ask: [['upos', 1], ['rel', 1, ['mark', 'cc', 'discourse']]], n: { 1: '*nē* de défense dans une indépendante : adverbe, `PART` `advmod:neg` (NEG-3).' }, r: 'NEG-3' },
        { s: 'ne ne PART 2 advmod:neg; Marcus Marcus PROPN 4 nsubj; quidem quidem PART 2 discourse; uenit venio VERB 0 root', fr: 'Pas même Marcus n\'est venu.', ask: [['head', 1], ['head', 3]], n: { 1: '*ne… quidem* : les deux mots dépendent du mot encadré (NEG-4).', 3: '*quidem* : `PART` `discourse` (NEG-4, FOC-4).' }, r: 'NEG-4' },
        { s: 'Marcus Marcus PROPN 2 nsubj; legit lego VERB 0 root; nec neque CCONJ 4 cc Polarity=Neg; scribit scribo VERB 2 conj', fr: 'Marcus lit et n\'écrit pas.', ask: [['rel', 3, ['advmod:neg', 'mark', 'discourse']], ['feats', 3, ['Polarity']]], n: { 3: '*nec* coordonnant : `CCONJ` `cc`, avec `Polarity=Neg` ; jamais découpé (NEG-5). Lemme normalisé : *neque* (LEM-5).' }, r: 'NEG-5' },
        { s: 'nemo nemo PRON 2 nsubj; uenit venio VERB 0 root', fr: 'Personne n\'est venu.', ask: [['upos', 1], ['rel', 1, ['advmod:neg', 'det', 'obj']]], n: { 1: '*nemo* garde sa catégorie (`PRON`) et sa fonction (`nsubj`), avec `PronType=Neg` (NEG-6).' }, r: 'NEG-6' },
        { s: 'nullum nullus DET 2 det; librum liber NOUN 3 obj; legi lego VERB 0 root', fr: 'Je n\'ai lu aucun livre.', ask: [['upos', 1], ['rel', 1, ['advmod:neg', 'amod', 'nmod']]], n: { 1: '*nullus* : `DET` `det` (NEG-6, DET-1).' }, r: 'NEG-6' },
        { s: 'Marcus Marcus PROPN 3 nsubj; numquam numquam ADV 3 advmod:tmod; ridet rideo VERB 0 root', fr: 'Marcus ne rit jamais.', ask: [['rel', 2, ['advmod:neg', 'advmod', 'obl:tmod']]], n: { 2: '*numquam* : `ADV` `advmod:tmod` (NEG-6).' }, r: 'NEG-6' },
        { s: 'uenies venio VERB 0 root; an an CCONJ 3 cc; non non PART 1 conj', fr: 'Viendras-tu ou non ?', ask: [['rel', 3, ['advmod:neg', 'orphan', 'discourse']], ['rel', 2, ['discourse', 'mark', 'advmod']]], n: { 3: 'La négation reste seule : elle est le reste promu, et prend la relation du membre absent, `conj` (NEG-7, ELL-1).', 2: 'Dans une question double, *an* est le coordonnant `CCONJ` `cc` du second membre (INT-4).' }, r: 'NEG-7 INT-4' },
        { s: 'nemo nemo PRON 3 nsubj; non non PART 3 advmod:neg; uenit venio VERB 0 root', fr: 'Tout le monde est venu.', ask: [['head', 2]], n: { 2: 'Chaque négateur garde son analyse, même si le sens est positif : *non* nie le prédicat (NEG-8).' }, r: 'NEG-8' },
        { s: 'Marcus Marcus PROPN 3 nsubj; non non PART 3 advmod:neg; uenit venio VERB 0 root', fr: 'Marcus n\'est pas venu.', ask: [['err', 2, 1, 'advmod:neg']], e: 'La négation porte sur toute la proposition, et non sur *Marcus* : elle dépend du prédicat (NEG-2).', r: 'NEG-2' },
      ]
    },
    {
      titre: 'La question directe et l\'exclamation',
      lecon: `- Une question directe a l'arbre d'une **déclarative** : sa racine est le prédicat (INT-1). Le pronom ou déterminant interrogatif **garde sa fonction** (*quis* \`nsubj\`, *quem librum* : *quem* \`det\`). Adverbes interrogatifs : \`advmod:lmod\` (*ubi*, *unde*, *quo*), \`advmod:tmod\` (*quando*), \`advmod\` (*cur*, *quomodo*).
- *-ne* est un token séparé, \`PART\`, lemme *ne* ; il dépend du **prédicat**, non de son hôte, en \`discourse\` dans une question directe (INT-2).
- *num*, *nonne*, *utrum*, *an* : \`PART\`, \`discourse\` du prédicat dans une question directe (INT-3).
- **Question double** (*utrum… an…*) : le second membre est \`conj\` du premier, *an* est son coordonnant \`CCONJ\` \`cc\` (INT-4). *an* qui ouvre une question simple (*an amas ?*) reste \`PART\`.
- Le subjonctif de délibération (*quid faciam ?*) n'a pas de structure propre : \`Mood=Sub\`, racine (MOD-6).
- **Exclamation** (*quam magnus !*) : comme une question ; *quam* exclamatif est \`ADV\` \`advmod\` (INT-9).`,
      ex: [
        { s: 'quis quis PRON 2 nsubj; uenit venio VERB 0 root', fr: 'Qui est venu ?', ask: [['rel', 1, ['mark', 'discourse', 'obj']], ['upos', 1]], n: { 1: 'Le pronom interrogatif garde sa fonction : sujet (INT-1). `PRON` (DET-2).' }, r: 'INT-1 DET-2' },
        { s: 'quem qui DET 2 det; librum liber NOUN 3 obj; legis lego VERB 0 root', fr: 'Quel livre lis-tu ?', ask: [['upos', 1], ['rel', 1, ['obj', 'nsubj', 'mark']]], n: { 1: 'Interrogatif accordé à un nom : `DET` `det`, lemme *qui* (INT-1, DET-3).' }, r: 'INT-1 DET-3' },
        { s: 'ubi ubi ADV 2 advmod:lmod; habitas habito VERB 0 root', fr: 'Où habites-tu ?', ask: [['rel', 1, ['mark', 'advmod', 'obl:lmod']]], n: { 1: 'Adverbe interrogatif de lieu : `advmod:lmod` (INT-1).' }, r: 'INT-1' },
        { s: 'cur cur ADV 2 advmod; abis abeo VERB 0 root', fr: 'Pourquoi pars-tu ?', ask: [['rel', 1, ['discourse', 'mark', 'advmod:tmod']]], n: { 1: '*cur* : `ADV` `advmod` (INT-1).' }, r: 'INT-1' },
        { s: 'uenis venio VERB 0 root; ~ne ne PART 1 discourse', fr: 'Viens-tu ?', ask: [['upos', 2], ['lemme', 2]], n: { 2: '*-ne* : token séparé, `PART`, lemme *ne*, `discourse` du prédicat dans une question directe (INT-2).' }, r: 'INT-2' },
        { s: 'Marcum Marcus PROPN 3 obj; ~ne ne PART 3 discourse; uidisti video VERB 0 root', fr: 'Est-ce Marcus que tu as vu ?', ask: [['head', 2]], n: { 2: '*-ne* est attaché à *Marcum*, mais il dépend du prédicat de sa proposition, non de son hôte (INT-2).' }, r: 'INT-2' },
        { s: 'num num PART 3 discourse; Marcus Marcus PROPN 3 nsubj; uenit venio VERB 0 root', fr: 'Marcus est-il donc venu ?', ask: [['upos', 1], ['rel', 1, ['mark', 'advmod', 'advmod:neg']]], n: { 1: 'Particule interrogative en question directe : `PART` `discourse` (INT-3).' }, r: 'INT-3' },
        { s: 'utrum utrum PART 2 discourse; manes maneo VERB 0 root; an an CCONJ 4 cc; abis abeo VERB 2 conj', fr: 'Restes-tu ou pars-tu ?', ask: [['head', 4], ['rel', 3, ['discourse', 'mark', 'advmod']]], n: { 4: 'Second membre : `conj` du premier (INT-4).', 3: '*an* : coordonnant `CCONJ` `cc` du second membre (INT-4).', 1: '*utrum* reste `discourse` du premier membre (INT-4).' }, r: 'INT-4' },
        { s: 'quid quis PRON 2 obj; faciam facio VERB 0 root Mood=Sub|Number=Sing|Person=1|Tense=Pres|VerbForm=Fin|Voice=Act', fr: 'Que dois-je faire ?', ask: [['feats', 2, ['Mood']], ['rel', 1, ['mark', 'nsubj', 'discourse']]], n: { 2: 'Subjonctif de délibération : `Mood=Sub`, et la proposition reste racine (MOD-6).', 1: '*quid* objet (INT-1).' }, r: 'MOD-6 INT-1' },
        { s: 'quam quam ADV 2 advmod; magnus magnus ADJ 0 root; est sum AUX 2 cop', fr: 'Comme il est grand !', ask: [['upos', 1], ['rel', 1, ['mark', 'discourse', 'advmod:emph']]], n: { 1: '*quam* exclamatif : `ADV` `advmod` du mot qu\'il modifie (INT-9).' }, r: 'INT-9' },
        { s: 'uenis venio VERB 0 root; ~ne ne PART 1 discourse', fr: 'Viens-tu ?', ask: [['err', 2, 1, 'mark']], e: 'Dans une question **directe**, *-ne* est `discourse` (INT-2).', r: 'INT-2' },
      ]
    },
    {
      titre: 'Connecteurs, adverbes de liaison, emphase',
      lecon: `- Les **coordonnants** gardent leur analyse entre deux phrases (*sed*, *et*, *at*) : \`CCONJ\` \`cc\` du prédicat de leur proposition (PAR-1).
- Les **connecteurs** sont \`discourse\` (PAR-2) : \`PART\` pour *nam*, *enim*, *autem*, *igitur*, *itaque*, *ergo*, *quippe*, *nempe*, *quidem*, et *uero* connecteur. Jamais \`cc\` ni \`advmod\`. *uero* « vraiment » (réponse, *sed uero*) est \`ADV\` \`advmod\` ; *ceterum* « mais » est un coordonnant \`CCONJ\` \`cc\` (PAR-1, PAR-2).
- Un connecteur dépend du **prédicat principal** de la phrase qu'il relie, même écrit en deuxième position dans une subordonnée initiale (*cum autem uenisset*) (PAR-3).
- **Adverbes de liaison** (*tamen*, *praeterea*, *ita*, *sic*) et **d'attitude** (*certe*, *fortasse*) : \`ADV\` \`advmod\` (PAR-4).
- Plusieurs particules : chacune son analyse, toutes sur le même prédicat (PAR-6).
- **Emphase** : *etiam* et *quoque* « aussi » sont \`advmod:emph\` ; *quoque* est \`PART\`, *etiam* \`ADV\` (FOC-2). *etiam* dépend du constituant qui le **suit**, *quoque* de celui qui le **précède** (FOC-3). *quidem* n'est pas une particule d'emphase : \`discourse\` (FOC-4).
- **Souhait, ordre** : *utinam* \`ADV\` \`advmod\` du prédicat (MOD-1) ; *age* \`VERB\` \`discourse\` (MOD-2) ; *fac uenias* → \`ccomp\` de *fac* (MOD-3).`,
      ex: [
        { s: 'nam nam PART 3 discourse; Marcus Marcus PROPN 3 nsubj; uenit venio VERB 0 root', fr: 'Car Marcus est venu.', ask: [['rel', 1, ['cc', 'advmod', 'mark']], ['upos', 1]], n: { 1: 'Connecteur : `PART` `discourse` (PAR-2).' }, r: 'PAR-2' },
        { s: 'Marcus Marcus PROPN 3 nsubj; autem autem PART 3 discourse; abiit abeo VERB 0 root', fr: 'Marcus, lui, est parti.', ask: [['head', 2]], n: { 2: '*autem* est en deuxième position, après *Marcus*, mais il dépend du prédicat de la phrase (PAR-3, ORD-6).' }, r: 'PAR-3 ORD-6' },
        { s: 'cum cum SCONJ 3 mark; autem autem PART 4 discourse; uenisset venio VERB 4 advcl; abiit abeo VERB 0 root', fr: 'Mais, comme il était venu, il partit.', ask: [['head', 2]], n: { 2: 'Écrit dans la subordonnée initiale, le connecteur relie toute la phrase à la précédente : il dépend du prédicat principal (PAR-3).' }, r: 'PAR-3' },
        { s: 'sed sed CCONJ 3 cc; Marcus Marcus PROPN 3 nsubj; abiit abeo VERB 0 root', fr: 'Mais Marcus est parti.', ask: [['rel', 1, ['discourse', 'advmod', 'mark']]], n: { 1: 'Coordonnant en tête de phrase : il garde son analyse, `cc` du prédicat (PAR-1).' }, r: 'PAR-1' },
        { s: 'itaque itaque PART 2 discourse; abiit abeo VERB 0 root', fr: 'C\'est pourquoi il est parti.', ask: [['rel', 1, ['cc', 'advmod', 'mark']], ['upos', 1]], n: { 1: '*itaque* est un connecteur : `PART` `discourse`, jamais `cc` ni `advmod` (PAR-2, écart validé).' }, r: 'PAR-2' },
        { s: 'ergo ergo PART 2 discourse; abiit abeo VERB 0 root', fr: 'Il est donc parti.', ask: [['upos', 1], ['rel', 1, ['cc', 'advmod', 'mark']]], n: { 1: '*ergo* est une particule d\'interaction, comme *enim* : `PART` `discourse`. Pinkster le range avec *igitur* et *itaque*, contre les adverbes *ideo*, *idcirco* (PAR-2).' }, r: 'PAR-2 PAR-7' },
        { s: 'Marcus Marcus PROPN 3 nsubj; uero vero PART 3 discourse; abiit abeo VERB 0 root', fr: 'Marcus, lui, est parti.', ask: [['upos', 2]], n: { 2: '*uero* postposé, seul connecteur de la phrase : `PART` `discourse` (PAR-2).' }, r: 'PAR-2' },
        { s: 'sed sed CCONJ 4 cc; uero vero ADV 4 advmod; Marcus Marcus PROPN 4 nsubj; abiit abeo VERB 0 root', fr: 'Mais vraiment, Marcus est parti.', ask: [['upos', 2], ['rel', 2, ['discourse', 'cc', 'advmod:emph']]], n: { 2: 'Après un coordonnant dans la même proposition, *uero* est l\'adverbe « vraiment » : `ADV` `advmod` (PAR-2).' }, r: 'PAR-2' },
        { s: 'ceterum ceterum CCONJ 3 cc; uos vos PRON 3 nsubj; considerate considero VERB 0 root', fr: 'Mais vous, réfléchissez.', ask: [['upos', 1], ['rel', 1, ['advmod', 'discourse', 'mark']]], n: { 1: '*ceterum* « mais », en tête de phrase : coordonnant adversatif, comme *sed* (PAR-1).' }, r: 'PAR-1' },
        { s: 'tamen tamen ADV 2 advmod; abiit abeo VERB 0 root', fr: 'Il est pourtant parti.', ask: [['rel', 1, ['discourse', 'cc', 'advmod:emph']]], n: { 1: 'Adverbe de liaison : `ADV` `advmod` (PAR-4).' }, r: 'PAR-4' },
        { s: 'sed sed CCONJ 4 cc; tamen tamen ADV 4 advmod; Marcus Marcus PROPN 4 nsubj; abiit abeo VERB 0 root', fr: 'Mais pourtant Marcus est parti.', ask: [['head', 2]], n: { 2: 'Plusieurs particules dépendent toutes du même prédicat, jamais les unes des autres (PAR-6).' }, r: 'PAR-6' },
        { s: 'etiam etiam ADV 2 advmod:emph; Marcus Marcus PROPN 3 nsubj; uenit venio VERB 0 root', fr: 'Marcus aussi est venu.', ask: [['head', 1], ['upos', 1]], n: { 1: '*etiam* précède sa portée : il dépend du constituant qui le suit, *Marcus* (FOC-3). `ADV` (FOC-2).' }, r: 'FOC-2 FOC-3' },
        { s: 'Marcus Marcus PROPN 3 nsubj; quoque quoque PART 1 advmod:emph; uenit venio VERB 0 root', fr: 'Marcus aussi est venu.', ask: [['head', 2], ['upos', 2]], n: { 2: '*quoque* suit sa portée : il dépend du constituant qui le précède, *Marcus* (FOC-3). `PART` (FOC-2).' }, r: 'FOC-2 FOC-3' },
        { s: 'utinam utinam ADV 2 advmod; ueniat venio VERB 0 root', fr: 'Pourvu qu\'il vienne !', ask: [['upos', 1], ['rel', 1, ['mark', 'discourse', 'advmod:emph']]], n: { 1: '*utinam* : `ADV` `advmod` du prédicat ; la proposition est racine (MOD-1).' }, r: 'MOD-1' },
        { s: 'age ago VERB 2 discourse; eamus eo VERB 0 root', fr: 'Allons, partons !', ask: [['rel', 1, ['conj', 'parataxis', 'advmod']], ['lemme', 1]], n: { 1: '*age* devant une exhortation : `VERB`, lemme *ago*, `discourse` du prédicat, et non `conj` ou `parataxis` (MOD-2).' }, r: 'MOD-2' },
        { s: 'fac facio VERB 0 root; uenias venio VERB 1 ccomp', fr: 'Fais en sorte de venir.', ask: [['rel', 2, ['conj', 'parataxis', 'xcomp']]], n: { 2: 'Subjonctif sans subordonnant après *fac* : `ccomp`, ce n\'est pas une coordination (MOD-3).' }, r: 'MOD-3' },
        { t: 'tri', q: 'Relation du mot en italique :', cats: ['`discourse`', '`advmod`', '`cc`', '`advmod:emph`'], l: [['*nam* uenit', 0], ['*tamen* uenit', 1], ['*sed* uenit', 2], ['*etiam* Marcus uenit', 3], ['Marcus *enim* uenit', 0], ['*fortasse* ueniet', 1], ['Marcus *quoque* uenit', 3], ['*igitur* uenit', 0], ['Marcus *quidem* uenit', 0], ['*utinam* ueniat', 1], ['*at* Marcus uenit', 2], ['*ergo* uenit', 0]], e: 'Connecteurs (*nam*, *enim*, *igitur*, *ergo*, *quidem*) : `discourse` (PAR-2, FOC-4). Adverbes de liaison et d\'attitude, *utinam* : `advmod` (PAR-4, MOD-1). Coordonnants : `cc` (PAR-1). Additifs *etiam*, *quoque* : `advmod:emph` (FOC-2).', r: 'PAR-1 PAR-2 PAR-4 FOC-2 FOC-4 MOD-1' },
      ]
    }
  ]
});
