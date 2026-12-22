/* Partie 3 : les traits morphologiques (FEATS). */
EXERCITIA.part({
  id: 'traits', num: 3, titre: 'Traits morphologiques',
  resume: 'Cas, genre, nombre et degré ; mode, temps, aspect, voix ; formes non finies ; déponents ; traits des pronoms et des mots invariables.',
  regles: ['LEM-7', 'LEM-8', 'LEM-9', 'NEG-1', 'NUM-1…6', 'LT-1', 'VOC-2', 'IMP-7'],
  intro: `La colonne FEATS n'emploie qu'un **inventaire fermé** de traits (LEM-7). Les pièges viennent surtout du **temps et de l'aspect** (LEM-8), qui découpent les temps latins en deux traits, et de la **voix des déponents** (LEM-9), qui suit la forme et non le sens.`,
  sections: [
    {
      titre: 'Nom et adjectif',
      lecon: `- \`NOUN\`, \`PROPN\` : \`Case\` (Nom, Gen, Dat, Acc, Abl, Voc, Loc), \`Gender\` (Masc, Fem, Neut), \`Number\` (Sing, Plur).
- \`ADJ\` : les mêmes, plus \`Degree\` (Pos, Cmp, Sup).
- Le **locatif** (*Romae*, *domi*, *ruri*) a \`Case=Loc\` (LT-1). Le **vocatif** a \`Case=Voc\`, même quand sa forme se confond avec le nominatif (VOC-2).
- Le genre est celui du nom, même quand la forme est ambiguë (*agricola* masculin, *manus* féminin).`,
      ex: [
        { s: 'agricola agricola NOUN 3 nsubj Case=Nom|Gender=Masc|Number=Sing; rosas rosa NOUN 3 obj Case=Acc|Gender=Fem|Number=Plur; amat amo VERB 0 root', fr: 'Le paysan aime les roses.', ask: [['feats', 1, ['Case', 'Gender', 'Number']], ['feats', 2, ['Case', 'Gender', 'Number']]], n: { 1: '*agricola* est masculin, malgré sa déclinaison.' }, e: 'Le genre suit le nom, et non sa déclinaison (LEM-7).', r: 'LEM-7' },
        { s: 'manu manus NOUN 2 obl Case=Abl|Gender=Fem|Number=Sing; scribit scribo VERB 0 root', fr: 'Il écrit à la main.', ask: [['feats', 1, ['Case', 'Gender', 'Number']]], e: '*manus* est féminin (4e déclinaison) ; ablatif singulier.', r: 'LEM-7' },
        { s: 'Romae Roma PROPN 2 obl:lmod Case=Loc|Gender=Fem|Number=Sing; habitat habito VERB 0 root', fr: 'Il habite à Rome.', ask: [['feats', 1, ['Case', 'Number']], ['rel', 1, ['obl', 'nmod', 'advmod:lmod']]], n: { 1: 'Locatif : `Case=Loc`, et la relation `obl:lmod` (LT-1).' }, r: 'LT-1 LEM-7' },
        { s: 'Marce Marcus PROPN 2 vocative Case=Voc|Gender=Masc|Number=Sing; ueni venio VERB 0 root', fr: 'Marcus, viens !', ask: [['feats', 1, ['Case']], ['rel', 1, ['nsubj', 'discourse', 'appos']]], n: { 1: 'Apostrophe : `Case=Voc` et relation `vocative` (VOC-2).' }, r: 'VOC-2' },
        { s: 'patres pater NOUN 2 vocative Case=Voc|Gender=Masc|Number=Plur; audite audio VERB 0 root', fr: 'Pères, écoutez !', ask: [['feats', 1, ['Case', 'Number']]], e: 'La forme se confond avec le nominatif, mais l\'apostrophe porte `Case=Voc` (VOC-2).', r: 'VOC-2' },
        { s: 'altior altus ADJ 0 root Case=Nom|Gender=Masc|Number=Sing|Degree=Cmp; est sum AUX 1 cop', fr: 'Il est plus haut.', ask: [['feats', 1, ['Case', 'Degree']], ['lemme', 1]], n: { 1: 'Comparatif : `Degree=Cmp`, lemme du positif *altus* (LEM-4).' }, r: 'LEM-7 LEM-4' },
        { s: 'fortissimus fortis ADJ 2 amod Case=Nom|Gender=Masc|Number=Sing|Degree=Sup; miles miles NOUN 3 nsubj; cecidit cado VERB 0 root', fr: 'Le soldat le plus courageux est tombé.', ask: [['feats', 1, ['Gender', 'Degree']]], e: 'Superlatif : `Degree=Sup`, lemme *fortis* (LEM-4, LEM-7).', r: 'LEM-7 LEM-4' },
        { s: 'bonum bonus ADJ 2 amod Case=Acc|Gender=Neut|Number=Sing|Degree=Pos; consilium consilium NOUN 3 obj Case=Acc|Gender=Neut|Number=Sing; dedit do VERB 0 root', fr: 'Il a donné un bon conseil.', ask: [['feats', 1, ['Case', 'Gender', 'Number', 'Degree']]], e: 'Accordé avec *consilium* (neutre, accusatif). Un adjectif au positif porte `Degree=Pos` (LEM-7).', r: 'LEM-7' },
      ]
    },
    {
      titre: 'Verbe conjugué : mode, temps, aspect, voix',
      lecon: `Formes personnelles : \`VerbForm=Fin\`, \`Mood\` (Ind, Sub, Imp), \`Tense\`, \`Aspect\`, \`Voice\` (Act, Pass), \`Person\`, \`Number\` (LEM-7). Temps et aspect (LEM-8) :

- présent : \`Tense=Pres\`, \`Aspect=Imp\` ;
- imparfait : \`Tense=Past\`, \`Aspect=Imp\` ;
- futur : \`Tense=Fut\`, \`Aspect=Imp\` ;
- parfait : \`Tense=Past\`, \`Aspect=Perf\` ;
- plus-que-parfait : \`Tense=Pqp\`, \`Aspect=Perf\` ;
- futur antérieur : \`Tense=Fut\`, \`Aspect=Perf\`.

Imparfait et parfait ont donc le même \`Tense=Past\` : seul l'**aspect** les distingue. Les mêmes valeurs valent au subjonctif (*amaret* : Past, Imp ; *amauisset* : Pqp, Perf).`,
      ex: [
        { s: 'puer puer NOUN 2 nsubj; cantabat canto VERB 0 root Mood=Ind|Tense=Past|Aspect=Imp|Voice=Act|Person=3|Number=Sing|VerbForm=Fin', fr: 'Le garçon chantait.', ask: [['feats', 2, ['Mood', 'Tense', 'Aspect']]], e: 'Imparfait : `Tense=Past`, `Aspect=Imp` (LEM-8).', r: 'LEM-8' },
        { s: 'puer puer NOUN 2 nsubj; cantauit canto VERB 0 root Mood=Ind|Tense=Past|Aspect=Perf|Voice=Act|Person=3|Number=Sing|VerbForm=Fin', fr: 'Le garçon a chanté.', ask: [['feats', 2, ['Tense', 'Aspect', 'Person']]], e: 'Parfait : `Tense=Past`, `Aspect=Perf` (LEM-8).', r: 'LEM-8' },
        { s: 'cras cras ADV 2 advmod:tmod; ueniam venio VERB 0 root Mood=Ind|Tense=Fut|Aspect=Imp|Voice=Act|Person=1|Number=Sing|VerbForm=Fin', fr: 'Je viendrai demain.', ask: [['feats', 2, ['Mood', 'Tense', 'Aspect', 'Person']]], e: '*ueniam* : futur de l\'indicatif (1re personne, 4e conjugaison) — `Tense=Fut`, `Aspect=Imp`. La même forme serait un subjonctif présent dans un autre contexte ; ici *cras* impose le futur.', r: 'LEM-8' },
        { s: 'cum cum SCONJ 2 mark; uenero venio VERB 3 advcl Mood=Ind|Tense=Fut|Aspect=Perf|Voice=Act|Person=1|Number=Sing|VerbForm=Fin; scribam scribo VERB 0 root', fr: 'Quand je serai arrivé, j\'écrirai.', ask: [['feats', 2, ['Tense', 'Aspect']]], e: 'Futur antérieur : `Tense=Fut`, `Aspect=Perf` (LEM-8).', r: 'LEM-8' },
        { s: 'urbs urbs NOUN 2 nsubj:pass; oppugnatur oppugno VERB 0 root Mood=Ind|Tense=Pres|Aspect=Imp|Voice=Pass|Person=3|Number=Sing|VerbForm=Fin', fr: 'La ville est assiégée.', ask: [['feats', 2, ['Tense', 'Aspect', 'Voice']], ['rel', 1, ['nsubj', 'obj', 'obl:agent']]], n: { 1: 'Sujet d\'un verbe passif : `nsubj:pass` (GEN-6).' }, e: 'Présent passif : `Tense=Pres`, `Aspect=Imp`, `Voice=Pass`.', r: 'LEM-8 GEN-6' },
        { s: 'eamus eo VERB 0 root Mood=Sub|Tense=Pres|Aspect=Imp|Voice=Act|Person=1|Number=Plur|VerbForm=Fin', fr: 'Allons !', ask: [['feats', 1, ['Mood', 'Person', 'Number']]], e: 'Subjonctif d\'exhortation : `Mood=Sub`. Il n\'a pas de structure propre : la proposition est la racine (MOD-6).', r: 'MOD-6 LEM-7' },
        { s: 'si si SCONJ 2 mark; uenisset venio VERB 4 advcl Mood=Sub|Tense=Pqp|Aspect=Perf|Voice=Act|Person=3|Number=Sing|VerbForm=Fin; eum is DET 4 obj; uidissem video VERB 0 root Mood=Sub|Tense=Pqp|Aspect=Perf|Voice=Act|Person=1|Number=Sing|VerbForm=Fin', fr: 'S\'il était venu, je l\'aurais vu.', ask: [['feats', 2, ['Mood', 'Tense', 'Aspect']], ['feats', 4, ['Mood', 'Tense', 'Person']]], e: 'Subjonctif plus-que-parfait : `Mood=Sub`, `Tense=Pqp`, `Aspect=Perf`.', r: 'LEM-8' },
        { s: 'puella puella NOUN 2 nsubj:pass; laudata laudo VERB 0 root Aspect=Perf|Voice=Pass|VerbForm=Part|Case=Nom|Gender=Fem|Number=Sing; est sum AUX 2 aux:pass Mood=Ind|Tense=Pres|Aspect=Imp|Person=3|Number=Sing|VerbForm=Fin', fr: 'La jeune fille a été louée.', ask: [['feats', 2, ['VerbForm', 'Tense', 'Aspect', 'Voice']], ['feats', 3, ['Mood', 'Tense']]], e: 'Dans une forme composée, chaque mot porte ses traits : le participe a `Aspect=Perf` sans `Tense`, et *sum* a le temps de sa propre forme, ici le présent (LEM-8).', r: 'LEM-8 COP-3' },
        { t: 'tri', q: 'Quelle paire `Tense` / `Aspect` pour chaque forme ?', cats: ['Past / Imp', 'Past / Perf', 'Pqp / Perf', 'Fut / Perf'], l: [['*amabat*', 0], ['*amauit*', 1], ['*amauerat*', 2], ['*amauerit* (futur antérieur)', 3], ['*legebant*', 0], ['*legerunt*', 1], ['*legerant*', 2], ['*legero*', 3], ['*amaret* (subj.)', 0], ['*amauisset* (subj.)', 2]], e: 'Imparfait Past/Imp, parfait Past/Perf, plus-que-parfait Pqp/Perf, futur antérieur Fut/Perf (LEM-8).', r: 'LEM-8' },
      ]
    },
    {
      titre: 'Formes non finies',
      lecon: `- **Participes** : \`VerbForm=Part\`, \`Aspect\`, \`Voice\`, \`Case\`, \`Gender\`, \`Number\`, **sans \`Tense\`** (LEM-7). Participe présent \`Aspect=Imp\` ; participe parfait \`Aspect=Perf\` ; participe futur \`Aspect=Prosp\` (LEM-8).
- **Infinitif** : \`VerbForm=Inf\`, \`Aspect\`, \`Voice\`, sans \`Tense\` ni personne. L'infinitif parfait a \`Aspect=Perf\` (LEM-8).
- **Gérondif** \`VerbForm=Ger\` ; **adjectif verbal** \`VerbForm=Gdv\`, \`Aspect=Prosp\` ; **supin** \`VerbForm=Sup\` avec un cas (*-um* Acc, *-u* Abl) (GER-1, SUP-1).`,
      ex: [
        { s: 'puella puella NOUN 3 nsubj; ridens rideo VERB 3 advcl:pred Aspect=Imp|Voice=Act|VerbForm=Part|Case=Nom|Gender=Fem|Number=Sing; intrat intro VERB 0 root', fr: 'La jeune fille entre en riant.', ask: [['feats', 2, ['VerbForm', 'Tense', 'Aspect', 'Case', 'Gender']]], e: 'Participe présent : `Aspect=Imp`, pas de `Tense` ; il s\'accorde avec *puella* (LEM-7, LEM-8).', r: 'LEM-7 LEM-8' },
        { s: 'Marcus Marcus PROPN 2 nsubj; uenturus venio VERB 0 root Aspect=Prosp|Voice=Act|VerbForm=Part|Case=Nom|Gender=Masc|Number=Sing; est sum AUX 2 aux', fr: 'Marcus va venir.', ask: [['feats', 2, ['VerbForm', 'Aspect', 'Voice']]], e: 'Participe futur : `Aspect=Prosp` (LEM-8).', r: 'LEM-8' },
        { s: 'dicit dico VERB 0 root; eum is DET 3 nsubj; uenisse venio VERB 1 ccomp Aspect=Perf|Voice=Act|VerbForm=Inf', fr: 'Il dit qu\'il est venu.', ask: [['feats', 3, ['VerbForm', 'Tense', 'Aspect']]], e: 'Infinitif parfait : `VerbForm=Inf`, `Aspect=Perf`, sans `Tense` (LEM-7, LEM-8).', r: 'LEM-7 LEM-8' },
        { s: 'Carthago Carthago PROPN 2 nsubj:pass; delenda deleo VERB 0 root Aspect=Prosp|Voice=Pass|VerbForm=Gdv|Case=Nom|Gender=Fem|Number=Sing; est sum AUX 2 aux:pass', fr: 'Carthage doit être détruite.', ask: [['feats', 2, ['VerbForm', 'Aspect', 'Voice', 'Gender']]], e: 'Adjectif verbal : `VerbForm=Gdv`, `Aspect=Prosp`, passif (GER-1, LEM-8).', r: 'GER-1 LEM-8' },
        { s: 'ars ars NOUN 3 nsubj; legendi lego VERB 1 acl VerbForm=Ger|Case=Gen; utilis utilis ADJ 0 root; est sum AUX 3 cop', fr: 'L\'art de lire est utile.', ask: [['feats', 2, ['VerbForm', 'Case']], ['rel', 2, ['nmod', 'xcomp', 'advcl']]], n: { 2: 'Gérondif complément d\'un nom : `acl` (GER-4).' }, e: 'Gérondif : `VerbForm=Ger`, avec le cas de la forme (GER-1).', r: 'GER-1 GER-4' },
        { s: 'legati legatus NOUN 2 nsubj; ueniunt venio VERB 0 root; pacem pax NOUN 4 obj; petitum peto VERB 2 advcl VerbForm=Sup|Case=Acc', fr: 'Les ambassadeurs viennent demander la paix.', ask: [['feats', 4, ['VerbForm', 'Case']]], e: 'Supin en *-um* : `VerbForm=Sup`, `Case=Acc` (SUP-1).', r: 'SUP-1' },
        { s: 'facile facilis ADJ 0 root; dictu dico VERB 1 advcl VerbForm=Sup|Case=Abl', fr: 'Facile à dire.', ask: [['feats', 2, ['VerbForm', 'Case']], ['head', 2]], n: { 2: 'Supin en *-u* : `Case=Abl` ; il dépend de l\'adjectif qu\'il précise, en `advcl` (SUP-3).' }, r: 'SUP-1 SUP-3' },
      ]
    },
    {
      titre: 'Déponents et voix',
      lecon: `La voix suit la **forme**, pas le sens (LEM-9) :

- un déponent a \`Voice=Pass\` à toutes ses formes de **forme passive** : *sequitur*, *secutus*, *sequi* ;
- mais \`Voice=Act\` à son **participe présent**, son **participe futur** et son **gérondif** : *sequens*, *secuturus*, *sequendi* ;
- le **sujet** d'un déponent reste \`nsubj\`, puisqu'il n'y a pas de passif sémantique (MOD-5) ;
- au contraire, un verbe actif employé au passif à sens moyen (*lauor* « je me lave ») a \`Voice=Pass\` et son sujet est \`nsubj:pass\` (MOD-5).`,
      ex: [
        { s: 'canis canis NOUN 3 nsubj; dominum dominus NOUN 3 obj; sequitur sequor VERB 0 root Mood=Ind|Tense=Pres|Aspect=Imp|Voice=Pass|Person=3|Number=Sing|VerbForm=Fin', fr: 'Le chien suit son maître.', ask: [['feats', 3, ['Voice']], ['rel', 1, ['nsubj:pass', 'obj', 'obl:agent']]], n: { 1: 'Sujet d\'un déponent : `nsubj`, et non `nsubj:pass` (MOD-5).', 3: 'Forme passive : `Voice=Pass` (LEM-9).' }, r: 'LEM-9 MOD-5' },
        { s: 'miles miles NOUN 4 nsubj; ducem dux NOUN 3 obj; sequens sequor VERB 4 advcl:pred Aspect=Imp|Voice=Act|VerbForm=Part|Case=Nom|Gender=Masc|Number=Sing; pugnat pugno VERB 0 root', fr: 'Le soldat combat en suivant son chef.', ask: [['feats', 3, ['VerbForm', 'Aspect', 'Voice']], ['rel', 3, ['acl', 'amod', 'xcomp']]], n: { 3: 'Participe présent d\'un déponent : `Voice=Act` (LEM-9). Prédicatif : `advcl:pred` du verbe (PTC-2).' }, r: 'LEM-9 PTC-2' },
        { s: 'dux dux NOUN 3 nsubj; milites miles NOUN 3 obj; hortatus hortor VERB 0 root Aspect=Perf|Voice=Pass|VerbForm=Part|Case=Nom|Gender=Masc|Number=Sing; est sum AUX 3 aux', fr: 'Le chef a exhorté les soldats.', ask: [['feats', 3, ['Aspect', 'Voice']], ['rel', 4, ['aux:pass', 'cop', 'root']]], n: { 3: 'Participe parfait de forme passive : `Voice=Pass` (LEM-9).', 4: 'Parfait d\'un déponent : *est* est `aux`, et non `aux:pass` (COP-3).', 1: 'Sujet d\'un déponent : `nsubj` (MOD-5).' }, r: 'LEM-9 COP-3 MOD-5' },
        { s: 'puer puer NOUN 2 nsubj:pass; lauatur lavo VERB 0 root Mood=Ind|Tense=Pres|Aspect=Imp|Voice=Pass|Person=3|Number=Sing|VerbForm=Fin', fr: 'Le garçon se lave.', ask: [['feats', 2, ['Voice']], ['rel', 1, ['nsubj', 'obj']]], n: { 1: 'Verbe actif employé au passif à sens moyen : la forme est passive, donc `nsubj:pass` (MOD-5).', 2: 'Forme passive d\'un verbe actif : `Voice=Pass`, même si le sens est réfléchi (LEM-9, MOD-5).' }, r: 'MOD-5 LEM-9' },
        { t: 'tri', q: 'Quelle valeur de `Voice` ?', cats: ['`Act`', '`Pass`'], l: [['*loquitur*', 1], ['*loquens*', 0], ['*locutus*', 1], ['*locuturus*', 0], ['*loquendi* (gérondif)', 0], ['*loqui*', 1], ['*amat*', 0], ['*amatur*', 1], ['*hortans*', 0], ['*hortati sunt*', 1]], e: 'Un déponent a `Voice=Pass` à ses formes passives, `Act` au participe présent, au participe futur et au gérondif (LEM-9).', r: 'LEM-9' },
      ]
    },
    {
      titre: 'Pronoms et mots invariables',
      lecon: `- \`DET\`, \`PRON\` : \`Case\`, \`Gender\`, \`Number\` et \`PronType\` : \`Prs\` (personnels), \`Dem\` (*hic*, *ille*, *iste*), \`Rel\` (*qui* relatif), \`Int\` (*quis* interrogatif), \`Ind\` (*aliquis*, *quidam*), \`Tot\` (*omnis*), \`Neg\` (*nemo*, *nullus*, *nihil*), \`Emp\` (*ipse*). Les personnels ont \`Person\` ; les possessifs \`Poss=Yes\` ; *sui* et *suus* \`Reflex=Yes\` (LEM-7, IMP-7).
- Négateurs (*non*, *haud*, *ne* adverbe, *nec*) : \`Polarity=Neg\` (NEG-1, NEG-5).
- Numéraux : \`NumType\` Card, Ord, Dist, Mult ; chiffres romains \`NumForm=Roman\` (NUM-1 à NUM-6).
- Abréviations : \`Abbr=Yes\` (NP-5).`,
      ex: [
        { s: 'ego ego PRON 3 nsubj Case=Nom|Number=Sing|Person=1|PronType=Prs; hoc hic DET 3 obj Case=Acc|Gender=Neut|Number=Sing|PronType=Dem; dixi dico VERB 0 root', fr: 'C\'est moi qui ai dit cela.', ask: [['feats', 1, ['Person', 'PronType']], ['feats', 2, ['Case', 'Gender', 'PronType']]], e: 'Personnel : `PronType=Prs` et `Person` ; démonstratif : `PronType=Dem` (LEM-7).', r: 'LEM-7' },
        { s: 'ipse ipse DET 2 nsubj Case=Nom|Gender=Masc|Number=Sing|PronType=Emp; uenit venio VERB 0 root', fr: 'Il est venu lui-même.', ask: [['feats', 1, ['PronType']]], e: '*ipse* : `PronType=Emp` (LEM-7).', r: 'LEM-7' },
        { s: 'nemo nemo PRON 2 nsubj Case=Nom|Gender=Masc|Number=Sing|PronType=Neg; uenit venio VERB 0 root', fr: 'Personne n\'est venu.', ask: [['feats', 1, ['PronType']]], e: 'Les mots négatifs gardent leur catégorie, avec `PronType=Neg` (NEG-6).', r: 'NEG-6' },
        { s: 'pater pater NOUN 4 nsubj; suum suus DET 3 det Case=Acc|Gender=Masc|Number=Sing|Poss=Yes|PronType=Prs|Reflex=Yes; filium filius NOUN 4 obj; laudat laudo VERB 0 root', fr: 'Le père loue son fils.', ask: [['feats', 2, ['Poss', 'Reflex']]], e: 'Possessif réfléchi : `Poss=Yes` et `Reflex=Yes` (LEM-7, IMP-7).', r: 'LEM-7 IMP-7' },
        { s: 'se sui PRON 2 obj Case=Acc|PronType=Prs|Reflex=Yes; excusat excuso VERB 0 root', fr: 'Il s\'excuse.', ask: [['feats', 1, ['Case', 'Reflex']]], e: '*sui* : `Reflex=Yes` (IMP-7).', r: 'IMP-7 LEM-7' },
        { s: 'haud haud PART 2 advmod:neg Polarity=Neg; dubito dubito VERB 0 root', fr: 'Je ne doute pas.', ask: [['feats', 1, ['Polarity']]], e: 'Négateur : `Polarity=Neg` (NEG-1).', r: 'NEG-1' },
        { s: 'legio legio NOUN 3 nsubj; X X ADJ 1 amod NumType=Ord|NumForm=Roman; uenit venio VERB 0 root', fr: 'La dixième légion arrive.', ask: [['feats', 2, ['NumType', 'NumForm']], ['rel', 2, ['nummod', 'nmod', 'flat']]], n: { 2: 'Chiffre romain lu comme ordinal (*legio decima*) : `ADJ` comme *decima*, `NumType=Ord`, `NumForm=Roman`, relation `amod` (NUM-5). Le lemme est la forme écrite, *X* (LN-5).' }, r: 'NUM-5 LN-5' },
        { s: 'M. Marcus PROPN 2 nsubj Case=Nom|Gender=Masc|Number=Sing|Abbr=Yes; dixit dico VERB 0 root', fr: 'Marcus a dit.', ask: [['feats', 1, ['Abbr']], ['lemme', 1]], n: { 1: 'Abréviation : forme écrite gardée avec son point, lemme du mot complet, `Abbr=Yes` (NP-5, LE-3).' }, r: 'NP-5 LE-3' },
        { s: 'ter ter ADV 2 advmod NumType=Mult; uenit venio VERB 0 root', fr: 'Il est venu trois fois.', ask: [['feats', 1, ['NumType']]], e: 'Adverbe multiplicatif : `NumType=Mult` (NUM-6).', r: 'NUM-6' },
      ]
    }
  ]
});
