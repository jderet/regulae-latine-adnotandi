/* Partie 6 : lieu, temps, mesure. */
EXERCITIA.part({
  id: 'lieutemps', num: 6, titre: 'Lieu, temps et mesure',
  resume: 'obl:lmod, obl:tmod, advmod:lmod, advmod:tmod, lieu figuré, distance.',
  regles: ['LT-1…6', 'NUM-2', 'NUM-7'],
  intro: `Deux sous-types de \`obl\` disent **où** et **quand** : \`obl:lmod\` et \`obl:tmod\`. Leurs équivalents adverbiaux sont \`advmod:lmod\` et \`advmod:tmod\`. Ils s'emploient avec ou sans préposition, et même quand le lieu est exigé par le verbe. Un lieu **figuré** retombe sur \`obl\`.`,
  sections: [
    {
      titre: 'Le lieu : obl:lmod',
      lecon: `Un complément de lieu **au sens propre** est \`obl:lmod\`, avec ou sans préposition (LT-1) :

- **situation** : *in Italia*, et le **locatif** *Romae*, *domi*, *ruri*, *humi* (avec \`Case=Loc\`) ;
- **direction** : *in urbem*, *Romam*, *domum*, *rus* ;
- **origine** : *ex urbe*, *Roma*, *domo* ;
- **passage** : *per agros*, *ea uia*.

Même **exigé** par le verbe (*eo Romam*, *habito Romae*), le lieu reste \`obl:lmod\` ; la direction n'est **jamais** \`obj\`, même à l'accusatif sans préposition (LT-5).`,
      ex: [
        { s: 'Marcus Marcus PROPN 4 nsubj; in in ADP 3 case; Italia Italia PROPN 4 obl:lmod; habitat habito VERB 0 root', fr: 'Marcus habite en Italie.', ask: [['rel', 3, ['obl', 'obl:arg', 'nmod']]], n: { 3: 'Lieu au sens propre : `obl:lmod`, même si *habito* l\'exige (LT-1, LT-5).' }, r: 'LT-1 LT-5' },
        { s: 'milites miles NOUN 3 nsubj; Romam Roma PROPN 3 obl:lmod; uenerunt venio VERB 0 root', fr: 'Les soldats sont venus à Rome.', ask: [['rel', 2, ['obj', 'obl', 'obl:arg']], ['lemme', 3]], n: { 2: 'Accusatif de direction sans préposition : `obl:lmod`, jamais `obj` (LT-5).', 3: '*v* consonantique : *venio*.' }, r: 'LT-5 LT-1' },
        { s: 'consul consul NOUN 4 nsubj; ex ex ADP 3 case; urbe urbs NOUN 4 obl:lmod; exiit exeo VERB 0 root', fr: 'Le consul est sorti de la ville.', ask: ['arbre'], n: { 3: 'Origine : `obl:lmod` (LT-1).' }, r: 'LT-1' },
        { s: 'Marcus Marcus PROPN 3 nsubj; domum domus NOUN 3 obl:lmod; rediit redeo VERB 0 root', fr: 'Marcus est rentré chez lui.', ask: [['rel', 2, ['obj', 'obl', 'advmod']]], n: { 2: '*domum* « à la maison » : direction, `obl:lmod`, jamais `obj` (LT-5).' }, r: 'LT-5' },
        { s: 'pater pater NOUN 3 nsubj; ruri rus NOUN 3 obl:lmod Case=Loc|Gender=Neut|Number=Sing; uiuit vivo VERB 0 root', fr: 'Mon père vit à la campagne.', ask: [['rel', 2, ['obl', 'advmod:lmod', 'nmod']], ['feats', 2, ['Case']]], n: { 2: 'Locatif : `obl:lmod`, `Case=Loc`, lemme *rus* (LT-1).' }, r: 'LT-1' },
        { s: 'Romae Roma PROPN 2 obl:lmod Case=Loc|Gender=Fem|Number=Sing; habito habito VERB 0 root', fr: 'J\'habite à Rome.', ask: [['rel', 1, ['obl:arg', 'obl', 'nmod']], ['feats', 1, ['Case']]], n: { 1: 'Le lieu exigé par *habito* garde son sous-type : `obl:lmod` (LT-5) ; locatif, `Case=Loc`.' }, r: 'LT-5 LT-1' },
        { s: 'per per ADP 2 case; agros ager NOUN 3 obl:lmod; ambulamus ambulo VERB 0 root', fr: 'Nous nous promenons à travers champs.', ask: [['rel', 2], ['head', 1]], n: { 2: 'Passage : `obl:lmod` (LT-1).', 1: 'La préposition dépend du nom (PRE-1).' }, r: 'LT-1 PRE-1' },
        { s: 'Caesar Caesar PROPN 3 nsubj; Roma Roma PROPN 3 obl:lmod; profectus proficiscor VERB 0 root; est sum AUX 3 aux', fr: 'César est parti de Rome.', ask: [['rel', 2, ['obl', 'nsubj', 'obl:agent']], ['feats', 2, ['Case']]], n: { 2: 'Nom de ville à l\'ablatif d\'origine, sans préposition : `obl:lmod`, `Case=Abl` (LT-1).' }, r: 'LT-1' },
        { s: 'milites miles NOUN 3 nsubj; humi humus NOUN 3 obl:lmod Case=Loc|Gender=Fem|Number=Sing; iacent jaceo VERB 0 root', fr: 'Les soldats sont couchés par terre.', ask: [['lemme', 2], ['lemme', 3]], n: { 2: 'Locatif de *humus*, nom féminin de la 2e déclinaison (LT-1).', 3: '*i* consonantique noté *j* dans le lemme : *jaceo* (LX-3).' }, r: 'LT-1 LX-3' },
        { s: 'milites miles NOUN 3 nsubj; Romam Roma PROPN 3 obl:lmod; uenerunt venio VERB 0 root', fr: 'Les soldats sont venus à Rome.', ask: [['err', 2, 3, 'obj']], e: 'La direction n\'est jamais `obj`, même à l\'accusatif sans préposition : `obl:lmod` (LT-5).', r: 'LT-5' },
        { t: 'tri', q: 'Situation, direction, origine ou passage ? (tous `obl:lmod`)', cats: ['situation', 'direction', 'origine', 'passage'], l: [['*Romae* uiuit', 0], ['*Romam* it', 1], ['*Roma* uenit', 2], ['*per agros* it', 3], ['*domi* manet', 0], ['*domo* exit', 2], ['*rus* it', 1], ['*ea uia* iter facit', 3], ['*in urbe* est', 0], ['*in urbem* it', 1]], e: 'Les quatre valeurs reçoivent toutes `obl:lmod` (LT-1). Seule l\'analyse du cas change : locatif, accusatif ou ablatif. Attention : *in urbe est* est un prédicat de *sum*, donc tête (LT-6).', r: 'LT-1 LT-6' },
      ]
    },
    {
      titre: 'Le temps : obl:tmod',
      lecon: `Un complément de temps est \`obl:tmod\`, avec ou sans préposition (LT-2) : **date** (*eo die*, *hieme*, *in tempore*), **durée** (*tres annos*, *per triennium*), **délai** (*tribus diebus*).

**Tests** : l'ablatif d'un nom de temps (*die*, *nocte*, *anno*, *hora*, *hieme*) répond à « quand ? » : \`obl:tmod\`. Un accusatif de temps avec un numéral ou un quantifiant (*tres annos*, *multos dies*) est \`obl:tmod\` ; sans eux, après un verbe transitif, c'est un objet.`,
      ex: [
        { s: 'eo is DET 2 det; die dies NOUN 4 obl:tmod; Caesar Caesar PROPN 4 nsubj; uenit venio VERB 0 root', fr: 'Ce jour-là, César arriva.', ask: [['rel', 2, ['obl', 'obl:lmod', 'nmod']], 'arbre'], n: { 2: 'Date à l\'ablatif : `obl:tmod` (LT-2).', 1: '*is* devant un nom : `DET` en `det` (DET-1).' }, r: 'LT-2 DET-1' },
        { s: 'rex rex NOUN 4 nsubj; tres tres NUM 3 nummod; annos annus NOUN 4 obl:tmod; regnauit regno VERB 0 root', fr: 'Le roi régna trois ans.', ask: [['rel', 3, ['obj', 'obl', 'nmod']], ['rel', 2]], n: { 3: 'Accusatif de durée avec un numéral : `obl:tmod`, et non `obj` (LT-2, test 3).', 2: 'Cardinal avec un nom : `nummod` (NUM-1).' }, r: 'LT-2 NUM-1' },
        { s: 'hieme hiems NOUN 3 obl:tmod; milites miles NOUN 3 nsubj; quiescunt quiesco VERB 0 root', fr: 'En hiver, les soldats se reposent.', ask: [['rel', 1, ['obl', 'nsubj', 'obl:lmod']], ['lemme', 1]], n: { 1: 'Ablatif d\'un nom de temps : « quand ? », `obl:tmod` (LT-2).' }, r: 'LT-2' },
        { s: 'tribus tres NUM 2 nummod; diebus dies NOUN 4 obl:tmod; urbem urbs NOUN 4 obj; cepit capio VERB 0 root', fr: 'Il prit la ville en trois jours.', ask: [['rel', 2, ['obl', 'obl:arg', 'nmod']], ['lemme', 1]], n: { 2: 'Délai : `obl:tmod` (LT-2).', 1: 'Lemme du cardinal : *tres*.' }, r: 'LT-2' },
        { s: 'nocte nox NOUN 3 obl:tmod; hostes hostis NOUN 3 nsubj; fugerunt fugio VERB 0 root', fr: 'De nuit, les ennemis s\'enfuirent.', ask: [['rel', 1, ['obl', 'obl:lmod', 'advmod:tmod']]], n: { 1: 'Nom de temps à l\'ablatif : `obl:tmod`. C\'est un nom (*nox*), non un adverbe (LT-2, LT-3).' }, r: 'LT-2' },
        { s: 'Marcus Marcus PROPN 4 nsubj; multos multus DET 3 det; dies dies NOUN 4 obl:tmod; laborauit laboro VERB 0 root', fr: 'Marcus a travaillé de nombreux jours.', ask: [['rel', 3, ['obj', 'nsubj', 'obl']], ['upos', 2]], n: { 3: 'Accusatif de temps avec un quantifiant : durée, `obl:tmod` (test 3 de LT).', 2: '*multus* est un quantifiant de la liste des déterminants : `DET` (DET-1).' }, r: 'LT-2 DET-1' },
        { s: 'tres tres NUM 2 nummod; annos annus NOUN 3 obl:tmod; regnauit regno VERB 0 root', fr: 'Il régna trois ans.', ask: [['err', 2, 3, 'obj']], e: 'Un accusatif de temps accompagné d\'un numéral exprime la durée : `obl:tmod`, et non `obj` (LT-2).', r: 'LT-2' },
        { t: 'tri', q: '`obl:tmod` ou autre chose ?', cats: ['`obl:tmod`', '`obl:lmod`', '`obl`'], l: [['*eo anno* consul fuit', 0], ['*in Gallia* bellum gessit', 1], ['*gladio* pugnat', 2], ['*decem annos* regnauit', 0], ['*Athenis* uiuit', 1], ['*paucis diebus* redibit', 0], ['*magna uoce* clamat', 2], ['*domum* uenit', 1], ['*aestate* nauigant', 0]], e: 'Temps (date, durée, délai) : `obl:tmod` (LT-2). Lieu propre : `obl:lmod` (LT-1). Instrument et manière : `obl` (GEN-5).', r: 'LT-1 LT-2 GEN-5' },
      ]
    },
    {
      titre: 'Adverbes de lieu et de temps',
      lecon: `Un **adverbe de lieu** (*ibi*, *hic* « ici », *illuc*, *inde*, *hinc*, *huc*, *ubi*) est \`advmod:lmod\`. Un **adverbe de temps** (*tum*, *nunc*, *iam*, *postea*, *semper*, *diu*, *mox*, *olim*) est \`advmod:tmod\` (LT-3). Les autres adverbes (*bene*, *celeriter*, *fortiter*) sont \`advmod\`.

*hic* adverbe (« ici ») a le même lemme *hic* que le démonstratif : seule la catégorie (\`ADV\`) les distingue.`,
      ex: [
        { s: 'ibi ibi ADV 4 advmod:lmod; Caesar Caesar PROPN 4 nsubj; diu diu ADV 4 advmod:tmod; mansit maneo VERB 0 root', fr: 'César resta là longtemps.', ask: [['rel', 1, ['advmod', 'advmod:tmod', 'obl:lmod']], ['rel', 3, ['advmod', 'advmod:lmod', 'obl:tmod']]], n: { 1: 'Adverbe de lieu : `advmod:lmod` (LT-3).', 3: 'Adverbe de temps : `advmod:tmod` (LT-3).' }, r: 'LT-3' },
        { s: 'inde inde ADV 3 advmod:lmod; milites miles NOUN 3 nsubj; profecti proficiscor VERB 0 root; sunt sum AUX 3 aux', fr: 'De là, les soldats partirent.', ask: [['rel', 1], ['head', 1]], n: { 1: '*inde* au sens propre « de ce lieu » : `advmod:lmod`, rattaché au verbe (LT-3).' }, r: 'LT-3' },
        { s: 'hic hic ADV 3 advmod:lmod; pueri puer NOUN 3 nsubj; ludunt ludo VERB 0 root', fr: 'Ici, les enfants jouent.', ask: [['upos', 1], ['rel', 1, ['det', 'nsubj', 'advmod']]], n: { 1: '*hic* « ici » : adverbe de lieu, `ADV`, `advmod:lmod`. Il ne s\'accorde avec rien : ce n\'est pas le démonstratif (LT-3).' }, r: 'LT-3' },
        { s: 'milites miles NOUN 3 nsubj; fortiter fortiter ADV 3 advmod; pugnant pugno VERB 0 root', fr: 'Les soldats combattent courageusement.', ask: [['rel', 2, ['advmod:tmod', 'advmod:lmod', 'obl']]], n: { 2: 'Adverbe de manière : `advmod`, sans sous-type (LT-3, GEN-6).' }, r: 'LT-3 GEN-6' },
        { t: 'tri', q: 'Relation de l\'adverbe :', cats: ['`advmod:lmod`', '`advmod:tmod`', '`advmod`'], l: [['*ibi*', 0], ['*tum*', 1], ['*bene*', 2], ['*huc*', 0], ['*semper*', 1], ['*celeriter*', 2], ['*inde* « de là » (lieu)', 0], ['*iam*', 1], ['*hinc*', 0], ['*mox*', 1], ['*facile*', 2], ['*postea*', 1]], e: 'Lieu : `advmod:lmod` ; temps : `advmod:tmod` ; manière, degré et autres : `advmod` (LT-3).', r: 'LT-3' },
      ]
    },
    {
      titre: 'Lieu figuré et mesure',
      lecon: `- Un **lieu figuré** (*in eo errore*, *in periculo*, *ex eo* « par suite ») est \`obl\`, avec \`LocFig=Yes\` dans la colonne MISC (LT-4). **Test** : remplacer par *ibi*, *eo*, *inde* ; si le sens spatial disparaît, le lieu est figuré.
- Un lieu ou un temps **prédicat de *sum*** est la tête (LT-6).
- Une **mesure** prend la relation que lui donne sa fiche ; le nombre garde sa règle (NUM-7). L'étendue d'espace est un lieu : *duo milia passuum abest*, *milia* est \`obl:lmod\` (LT-1). L'âge est une durée : *annos uiginti natus*, *annos* est \`obl:tmod\` (LT-2). *milia* (pluriel) est \`NUM\` et tête de son groupe : *duo* en est \`nummod\`, *passuum* \`nmod\` (NUM-2).`,
      ex: [
        { s: 'in in ADP 3 case; hoc hic DET 3 det; periculo periculum NOUN 6 obl; milites miles NOUN 6 nsubj; fortiter fortiter ADV 6 advmod; pugnant pugno VERB 0 root', fr: 'Dans ce danger, les soldats combattent courageusement.', ask: [['rel', 3, ['obl:lmod', 'obl:tmod', 'nmod']]], n: { 3: 'On ne peut pas remplacer par *ibi* : lieu figuré, `obl` avec `LocFig=Yes` dans MISC (LT-4).' }, r: 'LT-4' },
        { s: 'Marcus Marcus PROPN 4 nsubj; in in ADP 3 case; errore error NOUN 4 obl; manet maneo VERB 0 root', fr: 'Marcus reste dans l\'erreur.', ask: [['rel', 3, ['obl:lmod', 'obl:arg', 'nmod']]], n: { 3: 'Situation figurée (on ne peut pas dire *ibi manet* au même sens) : `obl` + `LocFig=Yes` (LT-4).' }, r: 'LT-4' },
        { s: 'oppidum oppidum NOUN 5 nsubj; duo duo NUM 3 nummod; milia mille NUM 5 obl:lmod; passuum passus NOUN 3 nmod; abest absum VERB 0 root', fr: 'La place forte est à deux milles.', ask: [['rel', 3, ['obl', 'obj', 'nummod']], ['rel', 4, ['nummod', 'amod', 'obl']]], n: { 2: '*milia* est tête de son groupe ; le multiplicateur en dépend (NUM-2).', 4: 'La chose comptée au génitif : `nmod` de *milia* (NUM-2).', 3: 'La distance est une étendue d\'espace : `obl:lmod` (LT-1, NUM-7). Lemme *mille*.', 5: '*absum* est un composé de *sum* : `VERB` (COP-4).' }, r: 'NUM-2 NUM-7 LT-1' },
        { t: 'qcm', q: 'Où note-t-on qu\'un lieu est figuré (*in eo errore*) ?', o: ['Par la relation `obl` et `LocFig=Yes` dans la colonne MISC', 'Par une relation `obl:lfig`', 'Par `obl:lmod` et `LocFig=Yes` dans FEATS', 'On ne le note pas'], a: 0, e: 'Le lieu figuré perd le sous-type `obl:lmod` ; on garde la trace du sens figuré dans MISC (LT-4).', r: 'LT-4' },
        { t: 'tri', q: '`obl:lmod` (propre) ou `obl` (figuré) ?', cats: ['`obl:lmod`', '`obl` + LocFig'], l: [['*in eo errore* manet', 1], ['*in Gallia* bellum gerit', 0], ['*ex eo* intellegitur', 1], ['*ex urbe* exit', 0], ['*in magno periculo* pugnant', 1], ['*per agros* it', 0]], e: 'Test : remplacer par *ibi* / *inde*. Si le sens spatial demeure, `obl:lmod` (LT-1) ; sinon, `obl` avec `LocFig=Yes` (LT-4).', r: 'LT-1 LT-4' },
        { t: 'vf', q: 'Dans *Marcus Romae est*, *Romae* est `obl:lmod` de *est*.', a: false, e: 'Un lieu prédicat de *sum* est la tête de la proposition : *Romae* est racine, *est* `cop`, *Marcus* `nsubj` (LT-6, COP-1).', r: 'LT-6' },
      ]
    }
  ]
});
