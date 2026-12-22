# Emplois des cas et des constructions

*gladio occidit*, *odio fecit*, *magni aestimat*, *tremit artus*, *tres annos regnauit*, *paucis diebus*, *in urbem uenit*, *ex urbe uenit*, *togam induitur*, *Gallia diuisa est* : UD réduit à `obl`, `obl:lmod` ou `obl:tmod` des emplois que la grammaire latine distingue (ablatif de moyen, de cause, de prix ; accusatif de relation, de durée ; direction et origine). Il ne distingue pas non plus le passif autocausatif du vrai passif. Cette fiche ajoute une couche facultative, la clé `Usus` de la colonne MISC, qui note l'emploi avec la terminologie de Pinkster. L'arbre UD n'en est pas modifié.

## Règle

!!! abstract "Norme"
    **US-1.** Couche facultative. La clé `Usus` de MISC note l'emploi d'un constituant quand ni la relation UD ni le cas ne permettent de le retrouver. Un corpus peut ne pas la remplir ; s'il la remplit, il suit US-1 à US-5. La valeur se met sur la tête du constituant : le nom ou le pronom d'un groupe nominal, le nom régi d'un groupe prépositionnel (*in urbem* : sur *urbem*), l'adverbe, le prédicat pour la voix (US-5). Jamais sur un mot-outil (`case`, `det`, `amod`, `mark`). Si deux valeurs conviennent également (cause ou motif : *odio*), on n'en met pas.

    **US-2.** La valeur est prise dans la liste fermée ci-dessous. Elle nomme la fonction, non le cas : le cas se lit dans `Case`, la préposition dans le `case` de la tête. *Romam*, *in urbem* et *huc* sont tous trois `Usus=Dir` ; *gladio* et *per exploratores* sont `Usus=Instr` ([AG-5](agens.md#regle)).

    **US-3.** On ne note rien là où l'arbre suffit : sujet, objet (`obj`), complément d'agent (`obl:agent`), second terme de comparaison (`obl:cmp`), ablatif absolu (`advcl:abs`), apostrophe (`vocative`), proposition. Deux exceptions : l'objet interne, qui est `obj` mais que l'arbre ne distingue pas de l'objet (`Usus=Int`, [OBQ-7](obliqui.md#regle)) ; le génitif, le datif ou l'ablatif attribut, tête de la proposition avec *sum* ou `xcomp` ([OC-6](complementum-obiecti.md#regle)), qui reçoit sa valeur (*hoc regis est* : `Usus=Poss`), et de même le datif, le génitif ou l'ablatif prédicat secondaire, `advcl:pred` ([PRD-4, PRD-6](praedicatiuum.md#regle), *auxilio mittere* : `Usus=Fin`, *infesto animo uenit* : `Usus=Desc`). Les relations admises sont donc `obl`, ses sous-types `obl:arg`, `obl:lmod`, `obl:tmod`, `nmod`, `advmod`, `advmod:lmod`, `advmod:tmod`, `advcl:pred`, `root`, `xcomp`, `obj` pour `Int` seulement, toute relation de proposition pour l'attribut tête avec *sum* (*dico hoc regis esse* : *regis* `ccomp`, `Usus=Poss`), et, pour un mot qui reprend la fonction d'un autre, `conj`, `appos`, `orphan`, `dislocated`.

    **US-4.** La valeur s'accorde avec le reste de l'annotation. Une valeur de lieu (`Loc`, `Dir`, `Src`, `Path`, `ExtL`) n'est jamais sur un `obl:tmod` ou un `advmod:tmod`, ni une valeur de temps (`Temp`, `Dur`, `Intra`) sur un `obl:lmod` ou un `advmod:lmod`. Sans préposition, le cas du nom doit être l'un de ceux que la liste admet pour la valeur (`Resp` : accusatif, ablatif ou génitif ; `Benef` : datif).

    **US-5.** Voix. Un verbe passif (`Voice=Pass`) dont le sujet n'a pas d'agent extérieur reçoit `Usus=Decaus` si aucun agent n'est concevable (*Gallia est omnis diuisa in partes tres*) et `Usus=Autocaus` si le sujet prend part activement au procès (*lauor*, *uertor*, *togam induitur*, [DA-8](accusatiuus-duplex.md#regle)). Le vrai passif, qui admet un agent, ne reçoit rien.

    **US-6.** Valeurs fixées par la forme. Dans les configurations suivantes, la valeur est imposée. `scripts/usus.py` les remplit, et le vérificateur refuse toute autre valeur à leur place :

    - `obl:lmod` : *in* ou *sub* + accusatif → `Dir` ; *in* ou *sub* + ablatif, *apud* → `Loc` ; *ab*, *ex*, *de* → `Src` (sauf *a fronte*, *a tergo*, *ab latere*, *a dextra*, *ab ea parte*, qui disent une position) ; locatif → `Loc` ; nom propre, *domum*, *rus* à l'accusatif → `Dir` ; *domo*, *rure* → `Src` ;
    - `obl:tmod` : accusatif sans préposition, *per* + accusatif → `Dur` ; *intra* + accusatif → `Intra` ; *ante*, *post* + accusatif → `Temp` ;
    - `advmod:lmod` : *huc*, *illuc*, *istuc*, *quo*, *eo*, *intro*, *foras* → `Dir` ; *hinc*, *illinc*, *inde*, *unde*, *undique*, *utrimque* → `Src` ; *ibi*, *hic*, *illic*, *ubi*, *ubique*, *alibi*, *intus*, *foris* → `Loc` ; *qua*, *hac*, *illac* → `Path` ;
    - génitif `nmod` d'un quantifieur, d'un pronom indéfini ou interrogatif, d'un nombre, de *pars*, ou génitif pluriel d'un superlatif (`obl` de l'adjectif, [NOM-2](nomen.md#regle)) → `Part` ;
    - génitif de *magnus*, *paruus*, *tantus*, *quantus*, *plurimus*, *nihilum*, *floccus*… complément d'un verbe ou attribut avec *sum* → `Pret` ;
    - ablatif de *multus*, *paulus*, *tantus*, *quantus*, *aliquantus*, *nihilum* ([CMP-6](comparatio.md#regle)) auprès d'un comparatif, ou ablatif complément de *ante* / *post* adverbes (*multis post annis*) → `Mens` ;
    - génitif de *animus* auprès d'un adjectif ou d'un verbe → `Resp` ; génitif après *misereor*, *miseret*, *piget*, *pudet*, *paenitet*, *taedet* → `Caus` ;
    - génitif ou *de* + ablatif après un verbe judiciaire (*accuso*, *arguo*, *damno*, *condemno*, *absoluo*, *postulo*…) → `Crim` ; *capitis*, *capite* → `Poena`.

    Hors de ces configurations, la valeur dépend du sens et reste à l'annotateur.

**Liste des valeurs.** Chaque valeur renvoie à la section de Pinkster (*Oxford Latin Syntax* I) qui la définit, et à l'étiquette correspondante du jeu Harrington (Perseids). La colonne « cas » donne les cas admis sans préposition (US-4).

| Valeur | Emploi | Cas | Pinkster I | Harrington |
|---|---|---|---|---|
| `Loc` | position dans l'espace (*Romae*, *in urbe*, *ibi*) | Abl, Loc | § 10.3–10.6 | AB-LOCAT, L-LOCAT |
| `Dir` | direction, but (*Romam*, *in urbem*, *huc*) | Acc, Dat | § 10.7–10.12 | A-ORIENT |
| `Src` | origine, séparation (*Roma*, *ex urbe*, *hinc*, *abstinere cibo*) | Abl | § 10.13–10.16, § 4.44 | AB-SEPAR, AB-ORIENT |
| `Path` | chemin (*ea uia*, *per agros*, *qua*) | Abl | § 10.22–10.25 | — |
| `ExtL` | étendue d'espace (*tria milia passuum*) | Acc, Abl | § 10.18–10.21 | A-EXTENT |
| `Temp` | position dans le temps (*eo die*, *hieme*) | Abl | § 10.27–10.30 | AB-LOCAT |
| `Dur` | étendue de temps (*tres annos*, *per triennium*) | Acc, Abl | § 10.31–10.34 | A-EXTENT |
| `Intra` | temps dans lequel (*paucis diebus*, *in hoc triduo*) | Abl | § 10.36–10.38 | — |
| `Mann` | manière (*summa diligentia*, *dulce ridet*) | Abl, Acc | § 10.43–10.47 | AB-MANN, A-ADVERB |
| `Norm` | norme (*more maiorum*, *lege*) | Abl | § 10.49–10.52 | — |
| `Instr` | moyen, instrument (*gladio*, *per exploratores*) | Abl | § 10.53–10.55 | AB-MEANS |
| `Pret` | prix, valeur (*magno emere*, *magni aestimare*) | Abl, Gen | § 10.56–10.60, § 4.32, § 4.65 | AB-PRICE, G-VALUE |
| `Quant` | quantité (*multum*, *plurimum* adjectifs) | Acc, Abl | § 10.62–10.65 | A-ADVERB |
| `Mens` | degré, mesure de la différence (*multo maior*, *paulo ante*) | Abl | § 10.61, § 10.66 | AB-DEGDIF |
| `Benef` | bénéficiaire, intérêt (*sibi domum aedificat*) | Dat | § 10.69–10.71 | D-INTER |
| `Assoc` | accompagnement (*cum amicis*, *sine te*) | — | § 10.72 | AB-ACCOMP |
| `Circ` | circonstance accessoire (*magno cum periculo*, *silentio*) | Abl | § 10.74–10.76 | AB-ACCOMP |
| `Caus` | cause inanimée (*gaudio lacrimae cadunt*, *misereor tui*) | Abl, Gen | § 10.77–10.80, § 4.35 | AB-CAUSE |
| `Rat` | motif d'une action (*odio*, *propter integritatem*) | Abl | § 10.86–10.89 | AB-CAUSE |
| `Fin` | but (*auxilio mittere*, *praesidio esse*, *suadendae legis*) | Dat, Gen | § 10.82–10.85, § 9.34, § 9.43 | D-PURP |
| `Resp` | relation (*tremit artus*, *pede claudus*, *animi aeger*) | Acc, Abl, Gen | § 10.90–10.95 | A-RESPECT, AB-RESPECT |
| `Symp` | datif sympathique (*misero mihi malae dolent*) | Dat | § 10.96 | — |
| `Iud` | datif du point de vue (*dativus iudicantis*) | Dat | § 10.102 | D-REFER |
| `Poss` | possession (*domus patris*, *est mihi liber*, *hoc regis est*) | Gen, Dat | § 11.47, § 9.30, § 4.26 | G-POSS, G-CHAR, D-POSS |
| `Desc` | description, qualité (*uir magni ingenii*, *summa uirtute*) | Gen, Abl | § 11.48, § 11.63, § 9.31, § 9.35 | G-DESC, AB-DESCRIP |
| `Part` | partitif, quantité (*pars militum*, *satis eloquentiae*) | Gen | § 11.49–11.60, § 9.32 | G-PART |
| `Def` | définition (*urbs Romae*, *nomen amicitiae*) | Gen | § 11.61 | — |
| `ArgObj` | argument objet d'un nom (*amor patriae*) | Gen | § 11.70–11.71 | G-OBJEC |
| `ArgSubj` | argument sujet d'un nom (*aduentus Caesaris*) | Gen | § 11.70–11.71 | — |
| `Crim` | chef d'accusation (*furti accusare*) | Gen, Abl | § 4.63 | G-CHARGE |
| `Poena` | peine (*capitis damnare*) | Gen, Abl | § 4.64 | — |
| `Int` | objet interne (*uitam uiuere*, *turbas turbare*) | Acc | § 4.21, § 4.10 | A-INTOBJ |
| `Excl` | exclamation (*me miserum !*) | Acc, Nom | § 6.35 | A-EXCLAM |
| `Decaus` | passif décausatif (verbe) | — | § 5.18 | — |
| `Autocaus` | passif autocausatif (verbe) | — | § 5.19–5.20 | — |

**Tests.**

1. Quelle question le constituant permet-il de poser ? *ubi?* → `Loc` ; *quo?* → `Dir` ; *unde?* → `Src` ; *qua?* → `Path` ; *quando?* → `Temp` ; *quamdiu?* → `Dur` ; *quanto tempore?* → `Intra` ; *quomodo?* → `Mann` ; *qua re?* → `Instr` ; *quanti?* → `Pret` ; *qua parte?* → `Resp` ; *cui?* (au profit de qui) → `Benef`.
2. `Caus` ou `Rat` ? Si le constituant désigne une chose qui produit l'événement sans le vouloir (*gaudio*, *fame*), c'est `Caus`. S'il donne la raison pour laquelle quelqu'un agit (*odio*, *propter integritatem*), c'est `Rat`. Si les deux lectures restent possibles, on ne note rien (US-1).
3. `Mann` ou `Circ` ? Si on peut remplacer le constituant par un adverbe de manière (*summa diligentia* → *diligentissime*), c'est `Mann`. Sinon (*magno cum periculo*), c'est `Circ`.
4. `Decaus`, `Autocaus` ou vrai passif ? Si on peut ajouter *a* + agent sans changer le sens, c'est un vrai passif (rien). Si le sujet agit sur lui-même (« se laver », « se tourner », « s'habiller »), c'est `Autocaus`. Si le procès arrive sans agent concevable (« se diviser », « se briser »), c'est `Decaus`.

**Fondements.** Pinkster classe les satellites par leur fonction sémantique et non par leur cas (I, ch. 10) : une même fonction s'exprime par un cas seul, un groupe prépositionnel ou un adverbe (*Romam*, *in urbem*, *huc*, § 10.7–10.10). C'est ce que rend US-2, qui sépare la valeur du cas. Il fait de même pour les constituants du groupe nominal (ch. 11 : génitif possessif, de description, partitif, de définition, arguments des noms verbaux) et pour les arguments de prix, de chef d'accusation et de peine (§ 4.32, § 4.63–4.65). Il distingue le vrai passif du passif décausatif et du passif autocausatif, qui n'admettent pas d'agent (§ 5.18–5.20), d'où US-5. Le jeu d'étiquettes Harrington (Perseids, 2017) note déjà ces emplois en latin, avec des noms de la grammaire scolaire (A-RESPECT, AB-MEANS, D-INTER…), mais dans un schéma propre, où l'étiquette remplace la relation : « beaucoup de ces termes décrivent aussi la valeur sémantique de la construction, et non seulement sa syntaxe ». La couche `Usus` garde l'arbre UD et ajoute la valeur à côté, comme `LocFig=Yes` ([LT-4](loca-tempora.md#regle)). Les correspondances de US-6 reprennent les emplois que Pinkster lie à une forme : *in* + accusatif et ablatif (§ 10.9, § 10.5), *ab*, *ex*, *de* (§ 10.15), adverbes de lieu (§ 10.6, § 10.10, § 10.16, § 10.25), partitif après quantifieurs, pronoms et superlatifs (§ 11.51–11.54), génitifs de prix (§ 10.59, § 4.65), ablatif de mesure avec un comparatif (§ 10.61 : *multo plus* ; II, § 20.10), *animi* (§ 10.93), verbes d'émotion (§ 4.35, § 4.48), verbes judiciaires (§ 4.63–4.64). Les positions *a fronte*, *a tergo* sont exclues de `Src`, parce que *ab* y marque le côté où l'on se trouve, et non l'origine.

**Par rapport à adnotationes-latinae.** La norme adnotationes-latinae n'a pas de couche d'emplois. `Usus` ne change aucune de ses analyses : la clé est facultative et ne s'ajoute qu'à MISC.

## Pré-annotation

`python3 scripts/usus.py entree.conllu -o sortie.conllu` ajoute les valeurs de US-6 ; `--stats` les compte sans rien écrire. Sur les six treebanks UD, tels quels, le script remplit peu de constituants, parce que la plupart n'emploient ni `obl:lmod` ni `obl:tmod` (voir [Lieu et temps](loca-tempora.md)). Sur un corpus annoté selon la norme, la part monte : 11,6 % des `obl`, `nmod` et `advmod:lmod` du corpus d'or (24 sur 207, hors phrases écrites pour cette fiche).

| Treebank | valeurs ajoutées | part des `obl`, `nmod`, `advmod:lmod` | valeurs les plus fréquentes |
|---|---|---|---|
| CIRCSE | 400 | 9,3 % | `Loc` 113, `Dir` 109, `Src` 96, `Part` 48 |
| Perseus | 107 | 2,6 % | `Part` 44, `Src` 22, `Loc` 18 |
| PROIEL | 634 | 1,9 % | `Part` 493, `Mens` 91, `Caus` 27 |
| ITTB | 2 423 | 3,9 % | `Src` 1 305, `Part` 955, `Loc` 151 |
| LLCT | 1 801 | 4,0 % | `Loc` 951, `Part` 585, `Src` 261 |
| UDante | 337 | 4,5 % | `Src` 113, `Part` 103, `Loc` 95 |

Le vérificateur ne relève aucun écart aux règles US-1 à US-6 dans ces fichiers pré-annotés.

## Correspondances

| Schéma | Ce qu'il note | Rapport avec `Usus` |
|---|---|---|
| UD | relation (`obl`, `obl:lmod`, `obl:tmod`, `obl:agent`, `obl:cmp`) et `Case` | `Usus` précise `obl` et ses sous-types ; les emplois que l'arbre donne déjà (agent, comparaison, ablatif absolu) n'en reçoivent pas (US-3) |
| Harrington (Perseids) | une étiquette par emploi, à la place de la relation : A-RESPECT, AB-MEANS, D-INTER… | même découpage pour l'essentiel ; l'étiquette Harrington se retrouve en combinant `Case` et `Usus` (AB-MEANS = `Case=Abl` + `Usus=Instr`), ou la relation UD (AB-AGENT = `obl:agent` + `Case=Abl`, AB-ABSOL = `advcl:abs`, A-DO = `obj`) |
| IT-TB, couche tectogrammaticale | rôles sémantiques du treebank de Prague (ACT, PAT, ADDR, MEANS, CAUS, REG…) | rôles plus généraux : REG couvre `Resp`, MEANS `Instr` ; pas d'équivalent des voix |
| PROIEL (format d'origine) | `obl` argument contre `adv` satellite, `ag`, `part`, `xobj`, `xadv` | distingue argument et satellite, comme `obl:arg`, sans l'emploi |
| LDT (Perseus) | `ADV` pour tous les compléments circonstanciels | aucun emploi |
