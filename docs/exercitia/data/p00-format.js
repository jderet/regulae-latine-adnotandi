/* Partie 0 : le format CoNLL-U, la logique d'UD et les principes de décision. */
EXERCITIA.apropos = `Ces exercices accompagnent la norme **Regulae Latine adnotandi** (pages *Règles* et *Lemmatisation* du site). Ils ne travaillent que les règles **établies** de la norme : celles qui suivent les guides d'UD, l'analyse de Pinkster ou la pratique des treebanks, et que l'auteur a validées.

**Ce qui est laissé de côté.** Les écarts « en attente de validation » listés plus bas. Les cas qui demandent un dictionnaire ou une base externe : identifiants \`Lemme=\` du Vocabularium, numéros d'homonymes, Du Cange. Les formules propres aux chartes et aux éditions diplomatiques.

**Les phrases.** Ce sont des phrases minimales écrites pour l'exercice, pour isoler une règle à la fois. Elles imitent la prose classique sans citer d'auteur. Le texte garde *u* pour la consonne (*uenit*), comme la plupart des éditions et des treebanks. Les lemmes suivent la graphie de la norme, avec *v* et *j* (*venio*, *jam*). La ponctuation est omise, sauf dans la section qui lui est consacrée, pour que chaque arbre ne montre que la syntaxe.

**La progression.** Les parties vont des fondations (format, catégories, lemmes, traits) à la proposition simple, puis à la phrase complexe et aux marges de la phrase. Chaque section commence par un rappel des règles. Elle propose d'abord des exercices de reconnaissance (catégorie, relation, tête), puis de discrimination (classements, vrai ou faux, erreur à trouver), et enfin l'annotation d'une phrase entière. La dernière partie mélange tout.

**Les types d'exercices.** Relation d'un mot (sa tête est indiquée). Tête d'un mot (clic). Catégorie. Lemme (saisie libre, graphie exigée). Traits morphologiques. Classement. Questions de cours, vrai ou faux. Erreur à trouver dans un arbre. Arbre complet (tête et relation de chaque mot, parfois avec la catégorie).

**Contrôle.** Toutes les phrases sont exportées en CoNLL-U et passées au vérificateur de la norme (\`scripts/verifier.py\`) par \`node scripts/exercitia.mjs verifier\`, qui contrôle aussi que chaque arbre est bien formé, que chaque règle citée existe et que chaque lemme figure dans le Vocabularium.

**Numérotation.** Le chapitre *Segmentation* de la lemmatisation numérote ses règles LT-1 à LT-7, comme la fiche *Lieu et temps*. Ici, elles sont appelées SEG-1 à SEG-7 pour éviter la confusion.`;

EXERCITIA.exclues = [
  ['VOC-1', 'apostrophe écrite dans une subordonnée : rattachée au prédicat principal ou à celui de la subordonnée. Les exercices ne mettent l\'apostrophe que dans des propositions simples.'],
  ['VOC-3', '*o* : `INTJ` `discourse` ou `PART` `advmod:emph`. Aucun exercice ne porte sur *o*, ni sur *o si* (MOD-1).'],
  ['INT-5', 'particule d\'une question indirecte (*-ne*, *num*, *utrum*, *an*, *si*) : `mark` ou `discourse`. Les questions indirectes des exercices sont introduites par un pronom ou un adverbe interrogatif, qui garde sa fonction (point établi).'],
  ['CO-5', 'proposition juxtaposée explicative : `parataxis` ou `conj`. Les exercices n\'emploient pas de juxtaposition sans coordonnant entre propositions.'],
  ['FOC-1', 'particules exclusives et particularisantes (*solum*, *tantum*, *modo*, *saltem*, *demum*…) : `advmod:emph` ou `advmod`. Seules *etiam*, *quoque* et *et* « aussi » sont travaillées en `advmod:emph`.'],
];

EXERCITIA.part({
  id: 'format', num: 0, titre: 'Prise en main : format et principes',
  resume: 'Le format CoNLL-U, la tête et la racine, la logique d\'UD (le mot plein gouverne), les principes de décision de la norme.',
  regles: ['GEN-1…9', 'ORD-1', 'EX-7'],
  intro: `Une annotation en dépendances donne à chaque mot **une catégorie** (UPOS), **un lemme**, des **traits** morphologiques, et surtout **une tête** et **une relation**. Cette partie installe ces notions et les principes que la norme applique quand plusieurs analyses semblent possibles.`,
  sections: [
    {
      titre: 'Le format CoNLL-U',
      lecon: `Chaque mot occupe une ligne de dix colonnes : ID, FORM (forme écrite), LEMMA, UPOS (catégorie), XPOS, FEATS (traits), HEAD (numéro de la tête), DEPREL (relation), DEPS, MISC.

- Chaque mot a **une seule tête**. La tête 0 désigne la **racine** : un seul mot par phrase a la tête 0 et la relation \`root\` (EX-7).
- La relation dit le rôle du dépendant auprès de sa tête : \`nsubj\` (sujet), \`obj\` (objet), \`obl\` (complément circonstanciel nominal), \`amod\` (adjectif épithète)…
- Un mot sans dépendant est une feuille. Les mots grammaticaux (\`case\`, \`mark\`, \`cc\`, \`cop\`, \`aux\`) sont toujours des feuilles.

Dans *Marcus rosam amat*, *amat* est la racine, *Marcus* son \`nsubj\` et *rosam* son \`obj\`.`,
      ex: [
        { t: 'qcm', q: 'Combien de mots ont la tête 0 dans une phrase annotée selon la norme ?', o: ['Un seul', 'Un par proposition', 'Un par verbe conjugué', 'Aucun : la racine n\'a pas de ligne'], a: 0, e: 'Une phrase n\'a qu\'une racine : le prédicat de la proposition principale (EX-7). Les autres propositions dépendent de lui.', r: 'EX-7' },
        { t: 'qcm', q: 'Quelle colonne indique de quel mot dépend un mot ?', o: ['HEAD', 'DEPREL', 'LEMMA', 'FEATS'], a: 0, e: 'HEAD donne le numéro (ID) de la tête ; DEPREL donne la relation qui les unit.', r: 'EX-7' },
        { t: 'vf', q: 'Un mot peut avoir deux têtes si son rôle concerne deux verbes à la fois.', a: false, e: 'En UD de base, chaque mot a exactement une tête. Pour un dépendant commun à des conjoints, la norme choisit le premier conjoint (CO-4) ; entre deux têtes possibles, la plus basse (GEN-4).', r: 'CO-4 GEN-4' },
        { t: 'vf', q: 'Si deux principales sont coordonnées, la racine est le prédicat de la première.', a: true, e: 'Le premier conjoint est la tête de la coordination (CO-1) ; il porte donc la racine, et le second en dépend en `conj`.', r: 'EX-7 CO-1' },
        { t: 'qcm', q: 'Dans *Marcus rosam amat*, quelle est la ligne de *rosam* ?', o: ['`2 rosam rosa NOUN … 3 obj`', '`2 rosam rosam NOUN … 3 obj`', '`2 rosam rosa NOUN … 0 root`', '`2 rosam rosa NOUN … 1 obj`'], a: 0, e: 'Le lemme est le nominatif singulier *rosa* ; la tête est *amat* (mot 3), et la relation `obj`.', r: 'LS-1 OBQ-1' },
        { s: 'Marcus Marcus PROPN 3 nsubj; rosam rosa NOUN 3 obj; amat amo VERB 0 root', fr: 'Marcus aime la rose.', ask: [['head', 1], ['head', 3]], e: 'Le verbe conjugué est la racine ; le sujet et l\'objet en dépendent directement.', r: 'EX-7 OBQ-1' },
      ]
    },
    {
      titre: 'Le mot plein gouverne',
      lecon: `UD fait du **mot plein** la tête de son groupe. Les mots grammaticaux en dépendent :

- la préposition dépend du nom qu'elle régit (\`case\`) : dans *in horto*, la tête est *horto* ;
- le subordonnant dépend du verbe de sa proposition (\`mark\`) ;
- la copule *sum* dépend de l'attribut (\`cop\`) : dans *Caesar consul erat*, la racine est *consul* (COP-1) ;
- la conjonction de coordination dépend du conjoint qu'elle introduit (\`cc\`, CO-2).

C'est la tête du groupe qui porte la relation du groupe entier : dans *puella in horto cantat*, *horto* est \`obl:lmod\` de *cantat*.`,
      ex: [
        { s: 'puella puella NOUN 4 nsubj; in in ADP 3 case; horto hortus NOUN 4 obl:lmod; cantat canto VERB 0 root', fr: 'La jeune fille chante dans le jardin.', ask: [['head', 2], ['rel', 2]], n: { 2: 'La préposition dépend du nom qu\'elle régit, jamais du verbe (PRE-1).', 3: 'C\'est le nom, et non la préposition, qui se rattache au verbe ; il porte la relation du groupe.' }, e: 'Lieu au sens propre : `obl:lmod` (LT-1).', r: 'PRE-1 LT-1' },
        { s: 'Caesar Caesar PROPN 2 nsubj; consul consul NOUN 0 root; erat sum AUX 2 cop', fr: 'César était consul.', ask: [['head', 3], ['head', 1]], n: { 3: '*sum* copule dépend de l\'attribut, qui est la tête (COP-1).', 1: 'Le sujet dépend du prédicat, ici l\'attribut *consul*.' }, r: 'COP-1' },
        { s: 'Marcus Marcus PROPN 4 nsubj; et et CCONJ 3 cc; Gaius Gaius PROPN 1 conj; ueniunt venio VERB 0 root', fr: 'Marcus et Gaius viennent.', ask: [['head', 2], ['head', 3]], n: { 2: 'La conjonction dépend du conjoint qu\'elle introduit (CO-2).', 3: 'Le second conjoint dépend du premier en `conj` (CO-1).' }, r: 'CO-1 CO-2' },
        { s: 'si si SCONJ 2 mark; uenies venio VERB 3 advcl; gaudebo gaudeo VERB 0 root', fr: 'Si tu viens, je me réjouirai.', ask: [['head', 1], ['head', 2]], n: { 1: 'Le subordonnant dépend du verbe de sa proposition (`mark`).', 2: 'La subordonnée se rattache par son verbe au verbe principal.' }, r: 'CIR-1' },
        { t: 'qcm', q: 'Dans *cum amicis ambulat*, de quel mot dépend *cum* ?', o: ['*amicis*', '*ambulat*', 'de la racine', 'de rien : c\'est la tête du groupe'], a: 0, e: 'La préposition est `case` du nom qu\'elle régit (PRE-1). Le groupe se rattache au verbe par *amicis*.', r: 'PRE-1' },
        { t: 'qcm', q: 'Lesquels de ces mots sont toujours des feuilles, sans dépendant ?', o: ['une préposition `case`', 'un subordonnant `mark`', 'une copule `cop`', 'un nom `obj`', 'un verbe `advcl`'], a: [0, 1, 2], e: 'Les mots grammaticaux (`case`, `mark`, `cc`, `cop`, `aux`, `punct`) n\'ont pas de dépendant, sauf `fixed` ou `conj` dans des cas très limités. Le vérificateur de la norme contrôle ce point.', r: 'PRE-1 CIR-1 COP-1' },
        { s: 'puer puer NOUN 4 nsubj; ad ad ADP 3 case; ludum ludus NOUN 4 obl:lmod; it eo VERB 0 root', fr: 'Le garçon va à l\'école.', ask: [['err', 2, 4, 'obl']], e: 'Une préposition ne se rattache jamais au verbe : elle est `case` du nom qu\'elle introduit (PRE-1).', r: 'PRE-1' },
      ]
    },
    {
      titre: 'Premiers arbres',
      lecon: `Pour annoter une phrase, on procède dans cet ordre :

- trouver le **prédicat principal** : c'est la racine ;
- rattacher à lui ses **arguments** (sujet, objet) et ses **circonstants** ;
- rattacher à chaque nom ses dépendants (adjectifs, déterminants, compléments du nom) ;
- rattacher les mots grammaticaux au mot plein qu'ils accompagnent.

Relations utiles ici : \`nsubj\` sujet, \`obj\` objet à l'accusatif, \`amod\` adjectif épithète, \`det\` déterminant, \`obl\` circonstant nominal.`,
      ex: [
        { s: 'uir vir NOUN 4 nsubj; bonus bonus ADJ 1 amod; librum liber NOUN 4 obj; legit lego VERB 0 root', fr: 'L\'homme de bien lit un livre.', ask: ['arbre'], e: '*bonus* s\'accorde avec *uir* et en dépend en `amod`.', r: 'NOM-6' },
        { s: 'milites miles NOUN 3 nsubj; urbem urbs NOUN 3 obj; ceperunt capio VERB 0 root', fr: 'Les soldats ont pris la ville.', ask: ['arbre'], r: 'OBQ-1' },
        { s: 'dominus dominus NOUN 3 nsubj; seruum servus NOUN 3 obj; uocat voco VERB 0 root', fr: 'Le maître appelle l\'esclave.', ask: [['lemme', 2], ['lemme', 3]], e: 'Le texte écrit *u* ; le lemme prend le *v* consonantique du Vocabularium : *servus*, *voco* (LX-3, LG-2).', r: 'LX-3 LG-2' },
        { s: 'hic hic DET 2 det; puer puer NOUN 3 nsubj; currit curro VERB 0 root', fr: 'Ce garçon court.', ask: ['arbre', ['upos', 1]], n: { 1: '*hic* accordé à un nom est `DET` `det` (DET-1, DET-5).' }, r: 'DET-1 DET-5' },
        { s: 'agricola agricola NOUN 4 nsubj; magnum magnus ADJ 3 amod; agrum ager NOUN 4 obj; arat aro VERB 0 root', fr: 'Le paysan laboure un grand champ.', ask: ['arbre'], n: { 1: 'Nom de la 1re déclinaison, masculin : son genre ne change rien à la relation.' }, r: 'NOM-6' },
        { s: 'pueri puer NOUN 4 nsubj; in in ADP 3 case; uia via NOUN 4 obl:lmod; ludunt ludo VERB 0 root', fr: 'Les garçons jouent dans la rue.', ask: ['arbre'], r: 'LT-1 PRE-1' },
        { s: 'Marcus Marcus PROPN 4 nsubj; epistulam epistula NOUN 4 obj; amico amicus NOUN 4 obl:arg; scribit scribo VERB 0 root', fr: 'Marcus écrit une lettre à un ami.', ask: ['arbre'], n: { 3: 'Le datif du destinataire est `obl:arg` : `iobj` n\'est pas employé en latin (OBQ-2).' }, r: 'OBQ-2' },
      ]
    },
    {
      titre: 'Principes de décision',
      lecon: `Quand une construction admet plusieurs analyses, la norme décide sans laisser de choix :

- **GEN-1** : la règle la plus spécifique l'emporte (règle de construction > règle générale ; lemme nommé > classe).
- **GEN-2** : on annote le texte de l'édition tel quel, avec sa ponctuation, sans corriger.
- **GEN-4** : un dépendant qui peut se rattacher à deux têtes **sans changer le sens** va à la tête la **plus basse** (le verbe subordonné).
- **GEN-5** : en cas de doute, un complément est **circonstant** (\`obl\`, \`advcl\`, \`advmod\`), pas argument.
- **GEN-6** : en cas de doute, on prend la **relation de base** (\`obl\` plutôt que \`obl:lmod\`), sauf pour \`:relcl\`, \`:pass\` et \`:agent\`, qui se décident toujours par la forme.
- **GEN-7** : on ne restitue un mot absent que dans les cas prévus (*sum*, verbe d'un membre elliptique), et on **n'ajoute jamais de nœud vide**.
- **ORD-1** : la **place** d'un mot ne change jamais sa relation.`,
      ex: [
        { t: 'qcm', q: 'Un complément peut être soit un argument (`obl:arg`), soit un circonstant (`obl`), et le test de la fiche ne permet pas de trancher. Que fait-on ?', o: ['`obl`', '`obl:arg`', '`dep`', 'On ajoute `Doubt=Yes` et on laisse la relation vide'], a: 0, e: '`obl` couvre à la fois les arguments obliques et les circonstants ; `obl:arg` n\'est qu\'une précision qui marque l\'argument. En cas de doute, on garde la relation de base `obl` (GEN-5) : l\'analyse est moins précise, mais pas fausse. Ex. *gladio utitur* `obl:arg`, *gladio urbem cepit* `obl`.', r: 'GEN-5' },
        { t: 'qcm', q: 'Un complément nominal ressemble à un lieu, mais on n\'est pas sûr qu\'il s\'agisse d\'un lieu au sens propre. Quelle relation ?', o: ['`obl`', '`obl:lmod`', '`advmod:lmod`', '`nmod`'], a: 0, e: 'GEN-6 : un sous-type n\'est employé que si sa condition est remplie ; dans le doute, la relation de base.', r: 'GEN-6 LT-4' },
        { t: 'vf', q: 'Dans le doute entre `nsubj` et `nsubj:pass`, on prend `nsubj`, la relation de base.', a: false, e: '`:pass` (comme `:relcl` et `:agent`) dépend de la forme et se décide toujours : verbe passif → `nsubj:pass` (GEN-6).', r: 'GEN-6' },
        { t: 'qcm', q: 'Un circonstant peut se rattacher au verbe principal ou au verbe d\'une infinitive qui en dépend, sans que le sens change. Où le rattache-t-on ?', o: ['au verbe de l\'infinitive (la tête la plus basse)', 'au verbe principal (la tête la plus haute)', 'au mot le plus proche, quel qu\'il soit', 'à la racine en `dep`'], a: 0, e: 'GEN-4 : la tête la plus basse dans l\'arbre. Le mot le plus proche ne départage que deux têtes de même niveau.', r: 'GEN-4' },
        { t: 'vf', q: 'Dans une phrase où le verbe *sum* est sous-entendu (*Caesar consul*), on ajoute un nœud vide pour *sum*.', a: false, e: 'GEN-7 : jamais de nœud vide. On analyse comme si *sum* était écrit : *consul* est la tête (SV-1).', r: 'GEN-7 SV-1' },
        { t: 'vf', q: 'Dans *uicit Caesar* et *Caesar uicit*, *Caesar* reçoit la même relation.', a: true, e: 'ORD-1 : la place d\'un mot ne change jamais sa relation.', r: 'ORD-1' },
        { t: 'qcm', q: 'Une fiche donne une règle générale pour les adverbes de temps, et une autre fiche une règle qui nomme le lemme *modo*. Laquelle s\'applique à *modo* ?', o: ['celle qui nomme le lemme', 'la règle générale', 'celle de la fiche la plus récente', 'aucune : on note `Doubt=Yes`'], a: 0, e: 'GEN-1 : la règle qui porte sur le mot le plus spécifique (lemme nommé) l\'emporte sur celle qui porte sur une classe.', r: 'GEN-1' },
        { t: 'qcm', q: 'L\'édition imprime une faute évidente. Que fait l\'annotateur ?', o: ['Il garde la forme du texte et lui donne le lemme du mot juste (`Typo=Yes`)', 'Il corrige la forme dans FORM', 'Il supprime le mot', 'Il l\'annote en `dep`'], a: 0, e: 'GEN-2 : on annote le texte tel qu\'il est. La faute garde sa forme ; le lemme est celui du mot juste, avec `Typo=Yes` (LG-9).', r: 'GEN-2 LG-9' },
        { t: 'qcm', q: 'L\'édition imprime *tamengenio* : deux mots collés par erreur. Que fait l\'annotateur ?', o: ['Il sépare *tamen* et *genio* en deux tokens, chacun avec son analyse, et marque l\'espace manquante (`SpaceAfter=No|CorrectSpaceAfter=Yes`)', 'Il garde un seul token `X` avec `Doute=`', 'Il en fait un mot multi-tokens (`7-8 tamengenio`)', 'Il garde un seul token avec `Typo=Yes`'], a: 0, e: 'LT-8 : des mots collés par erreur sont des tokens séparés, comme si l\'espace était écrite ; le texte de l\'édition ne change pas (GEN-2). Le mot multi-tokens est réservé aux fusions régulières (*-que*, *mecum*), et une espace manquante n\'est pas une faute de forme : pas de `Typo=Yes`.', r: 'GEN-2 SEG-8' },
        { t: 'vf', q: 'La norme encode le thème et le focus par l\'ordre des mots dans l\'arbre.', a: false, e: '*Caesar uicit* et *uicit Caesar* reçoivent le même arbre : *Caesar* est `nsubj` dans les deux cas (ORD-1). Le fichier garde l\'ordre du texte, mais aucune relation ne change selon la place d\'un mot. Thème et focus ne sont notés que lorsqu\'un élément syntaxique les porte : `dislocated` (thème repris par un pronom) et `advmod:emph` (*solum*, *tantum*) (GEN-9).', r: 'GEN-9 ORD-1' },
        { s: 'Gallos Gallus PROPN 2 obj; uicit vinco VERB 0 root; Caesar Caesar PROPN 2 nsubj', fr: 'César vainquit les Gaulois.', ask: ['arbre', ['lemme', 1]], n: { 1: 'Nom de peuple : lemme au singulier, *Gallus* (LS-4). Malgré sa place en tête, c\'est l\'objet (ORD-1).' }, r: 'ORD-1 LS-4' },
      ]
    }
  ]
});
