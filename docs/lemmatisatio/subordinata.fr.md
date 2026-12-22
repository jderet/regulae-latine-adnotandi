# Lemmes traités dans l'article d'un autre

Un dictionnaire définit souvent un mot dans l'article d'un autre mot dont il dérive. Le Lewis & Short traite l'adverbe *docte* dans l'article *doceo*, *Romanus* dans l'article *Roma*, *bonum* « le bien » dans l'article *bonus*. Le Gaffiot fait de même après « || », le Georges après « *Adv.* » ou « *Dav.* ». La question est de savoir si ces mots sont des lemmes à part entière.

**Réponse.** Oui, dès qu'ils sont un autre mot (un autre lexème) que celui de l'article. La place d'un mot dans un dictionnaire est un choix de rédaction : elle ne dit rien de son statut. Ce qui décide, c'est la différence entre flexion et dérivation.

- Un mot **dérivé** a son propre lemme, où qu'il soit défini. C'est le cas d'un adverbe, d'un nom ou d'un adjectif tirés d'un autre mot, d'un mot tiré d'un nom propre, d'un diminutif.
- Une **forme** d'un autre mot n'est pas un lemme, même si un dictionnaire lui donne une vedette. C'est le cas d'un degré, d'un participe en emploi verbal ou d'une forme fléchie.

La suite expose les preuves (§ 1 à 3), puis les règles LD-1 à LD-9 (§ 4).

## 1. L'ampleur de la question

Le Vocabularium dit, pour chaque lemme, où le Lewis & Short le définit (sa vedette principale, colonne `unite` de `vedettes.tsv`). Un identifiant à suffixe désigne un sous-lemme : *docte* est `n14602.4`, le quatrième sens de l'article *doceo* (`n14602`).

--8<-- "lemmatisatio-subordinata-vocabularium.fr.md"

Un lemme du Vocabularium sur sept est donc défini dans l'article d'un autre mot. Le plus souvent, c'est un sous-lemme numéroté. Plus rarement, c'est un simple renvoi : le Lewis & Short écrit « *abstrūsē*, v. *abstrudo* » et traite l'adverbe dans l'article du verbe, sans lui donner de sous-lemme. Dans les treebanks, ces lemmes couvrent près de 36 000 mots, environ un sur vingt-cinq, surtout des adverbes, des adjectifs substantivés et des pronoms (*vos*, que le Lewis & Short traite dans l'article *tu*).

Les dictionnaires ne s'accordent pas sur cette répartition. Sur les 3 511 sous-lemmes du Gaffiot, 2 436 sont aussi des sous-lemmes du Lewis & Short, mais 267 y ont leur propre article. Le Lewis & Short donne même parfois un mot deux fois, en sous-lemme et en article : *doctus* est défini dans *doceo* (`n14602.2`) et à part (`n14621`), et le Vocabularium en fait un renvoi `doublon` (décision 87). Un critère qui dépend du dictionnaire choisi et peut changer d'une page à l'autre ne peut pas fonder une norme univoque.

## 2. Ce que disent les sources

### 2.1 Universal Dependencies

Les directives générales d'UD (*Morphology: General Principles*, section *Lemmas*) distinguent les deux cas :

- les formes **fléchies** d'un mot partagent un lemme, et le lemme d'un adjectif ou d'un adverbe est son positif ;
- un **dérivé** garde son propre lemme (*organization* et non *organize*).

Le participe est traité comme une forme du verbe (`VerbForm=Part`). La documentation de `VerbForm` admet toutefois une « zone grise » entre le verbe et l'adjectif, et laisse chaque langue tagger le participe `VERB` ou `ADJ` selon le contexte. UD ne dit rien de l'endroit où un dictionnaire définit le mot : le critère est morphologique, pas lexicographique.

### 2.2 Morphologie : flexion et dérivation

La morphologie distingue le **lexème** (le mot du lexique, avec tout son paradigme) de ses **formes**. La flexion relie les formes d'un même lexème. La dérivation relie un lexème à un autre lexème, souvent en changeant sa catégorie. Le lemme est la forme de citation d'un lexème. Il y a donc exactement autant de lemmes que de lexèmes.

Appliqué au latin :

- **degrés** : le comparatif et le superlatif sont des formes de l'adjectif (UD : trait `Degree`). *maior* n'est pas un lemme, même avec sa propre vedette.
- **participes** : ce sont des formes du verbe. Un participe devenu adjectif (*doctus* « savant ») est un autre lexème, produit par conversion. Le même mot *docti* peut donc relever de l'un ou de l'autre selon l'emploi : c'est la « zone grise » d'UD, que la norme tranche par l'UPOS (LJ-5).
- **adverbes en *-e*, *-ter*, *-im*** : leur statut a été discuté en linguistique latine. Pinkster (1972, ch. 5) examine la thèse flexionnelle sous ses trois formes :
    - adverbe et adjectif, formes d'un même lexème ;
    - morphème vide (Kuryłowicz) ;
    - cas adverbial (Bergsland, Hjelmslev).

  Il la rejette et conclut pour la **dérivation**. L'adverbe n'a ni nombre ni genre, il n'est pas réservé au verbe, et il évolue souvent autrement que l'adjectif (*sane* « certes » / *sanus* « sain »). Il cite *docte* comme exemple. Hummel (2014) rappelle que la question se pose aussi pour l'anglais *-ly*. La norme suit donc à la fois Pinkster, UD, WFL et la pratique des corpus (§ 2.4) : un adverbe dérivé est un autre lemme.
- **degrés de l'adverbe** : selon Pinkster, *prudentissime* est apparenté au superlatif *prudentissimus*. Ce n'est pas, à strictement parler, un degré de *prudenter*. La norme garde néanmoins *prudentissime* sous *prudenter*, avec `Degree=Abs`. UD traite le degré comme une flexion (trait `Degree`), et tous les corpus le notent dans l'analyse, sans en faire un lemme (LA-4). C'est un choix assumé de cohérence avec la règle des adjectifs (LJ-3).
- **substantivation** : *bonum* « le bien » est un nom tiré de l'adjectif par conversion. WFL l'enregistre comme une règle de formation (A-To-N : *malus* ⇒ *malum*).

### 2.3 Lexicographie

Le choix des entrées (la macrostructure) et le choix de la forme du lemme sont deux décisions distinctes du lexicographe. Regrouper des dérivés dans l'article de leur base (sous-entrées, *run-on entries*) est une économie de place. Ce n'est pas une thèse sur le statut des mots. Trois faits le montrent dans nos dictionnaires :

1. les trois dictionnaires ne regroupent pas les mêmes mots (§ 1) ;
2. le Lewis & Short définit parfois un même mot deux fois (*doctus*, *incitatus*) ;
3. le Lewis & Short fait d'un adverbe tantôt un article (*severe*, qu'il redonne dans *severus*), tantôt un sous-lemme (*absurde* dans *absurdus*, *aequaliter* dans *aequalis*), tantôt un simple renvoi vers l'article du verbe (*abstruse*, v. *abstrudo*).

Le Vocabularium en tire la conséquence. Selon sa décision 87, chaque article et chaque sous-lemme du Lewis & Short qui définit un mot est un lemme, de même que le mot qu'un renvoi dit traité ailleurs. Ce sont aussi des lemmes les participes-adjectifs et les adjectifs substantivés auxquels un des trois dictionnaires donne une vedette. Un comparatif ou un superlatif en vedette n'est pas un lemme : il est rattaché à son positif (entrée `degré`).

### 2.4 Corpus et ressources

| Ressource | Adverbe dérivé | Participe employé comme adjectif | Degré | Source |
|---|---|---|---|---|
| LASLA (Forcellini) | lemme propre (27 821 mots contre 335, presque tous des degrés) | lemme propre en emploi adjectival (17 097 mots), sous le verbe sinon (73 862) | positif, degré noté dans l'analyse | Mellet et Purnelle 2002 ; Denooz 1978 ; mesure (§ 2.6) |
| Index Thomisticus | sous l'adjectif | sous le verbe, sauf termes techniques (*efficiens*) et noms lexicalisés (*adventus*) | positif | Passarotti et al. 2020, 2025 |
| ITTB dans UD 2.18 | lemme propre (6 832 mots contre 320, dont 166 *maxime* sous *magne*) | sous le verbe (16 228 contre 358) | positif | mesure ci-dessous |
| PROIEL | lemme propre (2 901 mots contre 35 ; environ 1 300 mots que LiLa n'avait pas en 2019) | sous le verbe | positif | Mambrini et Passarotti 2019 ; mesure |
| Perseus (LDT) | sous l'adjectif, en majorité (277 contre 122) | sous le verbe | positif | mesure |
| LemLat 3.0 | sous l'adjectif | hypolemme | — | Mambrini et Passarotti 2019 |
| LiLa | hypolemme (*faciliter* sous *facilis*) | hypolemme (*doctus* sous *doceo*) ; nom lexicalisé = lemme (*intellectus*) | quelques comparatifs en hypolemmes (*exterior*) | Passarotti et al. 2020, 2025 |
| WFL | dérivé (suffixe *-ter* : *imperabiliter*) | — | — | Litta et al. 2020 |
| PaLaFra | forme gardée (lemme propre) | sous le verbe, même *doctus* | positif | Reichle 2017 |
| Vocabularium | lemme | lemme si un dictionnaire lui donne une vedette | positif | décisions 6, 10, 87 |

Seul LiLa donne un statut intermédiaire, l'**hypolemme** : « une forme du paradigme flexionnel d'un mot qui peut servir de lemme ». L'hypolemme est relié à son lemme par `lila:isHypolemma`. Ce n'est pas une norme. LiLa veut relier des corpus qui ont tranché différemment, sans les réécrire. Passarotti et al. (2025) mesurent ces divergences sur six corpus : 2 202 types de participes (41 173 mots) y sont tantôt `VERB`, tantôt `ADJ`, avec une entropie moyenne de 0,76. *confusa* est ainsi `ADJ` 20 fois et `VERB` 23 fois. Une norme univoque doit faire ce que LiLa s'interdit : choisir.

### 2.5 Ce que font les treebanks UD

Pour chaque mot, on compare le lemme du treebank et le lemme normatif. La troisième colonne compte les mots dont le lemme normatif est un sous-lemme du Lewis & Short. La quatrième compte, parmi eux, ceux que le treebank rattache au mot de l'article. Les deux suivantes portent sur les adverbes tirés d'un adjectif ou d'un participe : le lemme du treebank est-il l'adverbe ou sa base ? Les deux dernières portent sur les mots marqués `VerbForm=Part`.

--8<-- "lemmatisatio-subordinata-treebanks.fr.md"

La dernière ligne n'est pas un treebank UD : c'est le corpus du LASLA relié à LiLa (§ 2.6). Elle ne compte pas dans les colonnes « Attestés dans UD » et « Mots dans UD » du § 1.

Les treebanks donnent leur propre lemme aux mots que le Lewis & Short définit dans un autre article. Sur 35 900 mots, 427 seulement reçoivent le lemme de l'article, dont 273 dans Perseus. Seul Perseus rattache encore la plupart des adverbes à leur adjectif (*certe* ⇒ *certus*, *facile* ⇒ *facilis*), parce qu'il hérite de Morpheus. Les participes sont presque partout sous le verbe. UDante fait exception, avec 792 participes sous leur propre lemme, surtout des noms et des prépositions lexicalisés (*natura*, *secundum*).

### 2.6 Le Forcellini et le LASLA, mesurés

Le LASLA lemmatise « selon le dictionnaire », et son dictionnaire est le Forcellini (§ 2.2 de l'[état de l'art](status-quaestionis.md)). On peut donc vérifier sur pièces si un mot traité dans l'article d'un autre y reçoit le lemme de l'article. Deux sources ouvertes le permettent :

- le Forcellini dans l'édition Corradini (Padoue, 1864–1871), numérisé et océrisé sur archive.org (volumes A à S, plus les préfaces) ;
- le corpus du LASLA relié à LiLa, publié sur Zenodo (CIRCSE/LASLA v1.0.1, 1 839 371 mots, licence CC BY-NC-SA). Chaque mot y porte son lemme LASLA, sa catégorie et son lien vers un lemme ou un hypolemme de LiLa.

**Ce que dit le Forcellini.** La préface de Furlanetto, reprise par Corradini, annonce que les participes et les degrés des noms et des adverbes sont indiqués dans l'article du mot de base, et répétés « à la fin du mot » (*in calce vocabuli*). Ce ne sont donc pas des vedettes. L'article ABDO se termine ainsi par « *Abditus, a, um, est etiam adject.* », suivi de son comparatif et de son superlatif. *Abundans* n'a qu'un renvoi : « *v. abundo* ». Les adverbes dérivés, au contraire, ont presque toujours leur article : « DOCTE, *adverb.* », « ABSURDE, *adverb.* (*absurdus*) », « ACERBE, *adverb.* (*acerbus*) ». C'est l'inverse du Lewis & Short, qui met *docte* dans *doceo* et *absurde* dans *absurdus*.

On a relevé les vedettes de l'océrisation (29 491 vedettes lisibles, de A à S). On a ensuite cherché parmi elles les sous-lemmes du Lewis & Short. La lecture automatique ne retrouve qu'environ une vedette sur deux, quelle que soit la catégorie : c'est le témoin de la dernière ligne. Il faut donc lire les taux relativement à ce témoin. Pour les adverbes, une seconde passe cherche aussi, dans tout le texte, les débuts de ligne « *x*, *adverb.* » que la casse de l'océrisation avait cachés. Elle ajoute 37 vedettes, et 32 au témoin. Le reste des vedettes est illisible dans l'océrisation (*ACUTE 2 )*, notes mêlées au texte). Seule une relecture des pages imprimées le retrouverait. La comparaison au témoin ne dépend pas de ce reste.

| Sous-lemmes du Lewis & Short (A à S, hors noms propres) | Vedettes du Forcellini retrouvées | Témoin : articles du L&S de même catégorie |
|---|---:|---:|
| adverbe tiré d'un adjectif (*absurde*, *acerbe*) | 51 % | 48 % (adverbes) |
| adverbe tiré d'un participe (*abjecte*, *abundanter*) | 61 % | 48 % (adverbes) |
| participe-adjectif (*absconditus*, *abstinens*) | 66 % | 53 % (adjectifs) |
| participe substantivé (*acceptum*, *acta*) | 42 % | 51 % (noms) |
| adjectif substantivé (*adversarius*, *aequus*) | 39 % | 51 % (noms) |
| nom tiré d'un nom (*abbatissa*, *angustia*) | 33 % | 51 % (noms) |

Le Forcellini donne leur article aux adverbes dérivés et aux participes-adjectifs au moins aussi souvent qu'aux mots que le Lewis & Short traite en article. Il en donne moins aux noms tirés d'un adjectif ou d'un autre nom. Les deux dictionnaires regroupent donc les mots différemment. Le même mot est tantôt une vedette, tantôt une sous-entrée, selon le dictionnaire ouvert.

**Ce que fait le LASLA.** Les mesures du § 2.5, appliquées à tout le corpus, donnent ceci :

- **Adverbes dérivés** : 27 821 mots reçoivent leur propre lemme. 335 ont un autre lemme, et ce sont presque tous des degrés : le LASLA met *postremo* sous *posterius* (248 mots) et *potissimum* sous *potius* (24). Aucun adverbe n'est rattaché à son adjectif.
- **Participes-adjectifs** : le LASLA leur donne un lemme propre quand ils sont employés comme adjectifs, même si le Forcellini ne les traite que dans l'article du verbe. *abditus* `ADJ` 34 fois, mais 48 fois sous *abdo* ; *absolutus* 31 et 84 sous *absolvo* ; *abiectus* 20 et 66 sous *abicio*. En tout, 17 097 mots `ADJ` ont pour lemme un participe-adjectif (*altus*, *privatus*, *tutus*, *notus*, *falsus*, *beatus*, *paratus*, *doctus*…). Dans LiLa, ces lemmes sont reliés à un hypolemme. Les 73 862 participes `VERB` sont sous le verbe.
- **Lemme de l'article** : sur 92 707 mots dont le lemme normatif est un sous-lemme du Lewis & Short, le LASLA n'en rattache que 185 au mot de l'article.

**Conclusion.** Le LASLA, seul grand corpus dont le lemme est défini par un dictionnaire, ne suit pas la mise en page de ce dictionnaire. *abditus* a son lemme quand il est adjectif, alors que le Forcellini le traite dans *abdo*. Le critère réel du LASLA est donc celui de la norme : un autre mot a son lemme, une forme n'en a pas, et l'emploi tranche pour le participe.

## 3. Conclusion de l'enquête

Toutes les sources lues vont dans le même sens :

- UD et la morphologie posent un critère, flexion ou dérivation ;
- la lexicographie montre que la place dans l'article n'en est pas un ;
- les corpus récents, comme le Vocabularium, font des dérivés des lemmes ;
- le LASLA, dont le lemme est défini par un dictionnaire, ne suit pas la mise en page de ce dictionnaire (§ 2.6) ;
- LiLa décrit l'hésitation sans la trancher.

Aucune source ne défend l'idée qu'un mot défini dans l'article d'un autre devrait prendre le lemme de cet article. La seule pratique qui le fait est celle de Morpheus et de LemLat pour les adverbes, et ce n'est pas une doctrine : elle vient de ce que leur lexique ne contient pas ces adverbes. LiLa (Mambrini et Passarotti 2019) a d'ailleurs prévu de les ajouter comme lemmes.

Reste le participe, seul cas où un même mot du texte relève de l'un ou de l'autre selon l'emploi. Le LASLA le tranche par l'emploi, mais cas par cas. La norme le tranche par sept tests formels et ordonnés, dont le dernier est une liste fermée tirée de l'usage du LASLA (LD-4). Deux annotateurs qui l'appliquent arrivent donc au même lemme.

## 4. Règles

!!! abstract "Norme"
    **LD-1. La place dans le dictionnaire ne compte pas.** Un mot est un lemme s'il a son entrée dans le Vocabularium, qu'un dictionnaire le définisse dans son propre article, dans l'article d'un autre mot (sous-lemme) ou par un renvoi (*abstruse*, v. *abstrudo*). Son identifiant est le sien (`Lemme=L000400`), et `LS=` donne l'unité où le Lewis & Short le définit, sous-lemme compris (`docte` : `n14602.4`). Un mot n'est jamais lemmatisé sous l'article qui le contient.

    **LD-2. Critère : un autre mot, ou une forme du même mot.** Un mot défini dans l'article d'un autre est un lemme s'il remplit une des conditions suivantes :

    1. il change de catégorie (adverbe tiré d'un adjectif ou d'un participe, nom tiré d'un adjectif ou d'un participe, adjectif tiré d'un nom propre) ;
    2. il porte un suffixe de dérivation (diminutif, féminin, patronyme, nom d'habitants : *abbatissa*, *Abantiades*, *Abellanus*) ;
    3. il a son propre énoncé et son propre sens défini.

    Il n'est **pas** un lemme s'il occupe une case du paradigme du mot de l'article : degré (*maior*, entrée `degré`), participe en emploi verbal, forme fléchie (renvoi `forme` : *votus*, *nexi*), autre genre ou autre nombre sans définition propre (renvoi `genre-nombre` : *caelus*, *Abderitae*), autre graphie (renvoi `graphie`).

    **LD-3. Adverbes dérivés.** Un adverbe a toujours son propre lemme (LA-2), même :

    - quand le Lewis & Short le définit dans l'article de l'adjectif (*absurde*, *acerbe*, *similiter*) ou du verbe (*docte*, *absolute*) ;
    - quand le treebank le rattache à sa base (Perseus : *certe* ⇒ *certus*, normatif *certe*) ;
    - quand aucun dictionnaire ne l'a. On le construit alors (LX-8 : *certitudinaliter*, *connaturaliter*), sans jamais le ramener à l'adjectif.

    Son comparatif et son superlatif prennent l'adverbe au positif (LA-4 : *severissime* ⇒ *severe*, *abundantius* ⇒ *abundanter*).

    **LD-4. Participes-adjectifs.** Un sous-lemme participe-adjectif (*abditus*, *apertus*, *doctus*) est un lemme du lexique, mais un mot du texte ne le prend que s'il est `ADJ` selon LJ-5. En emploi verbal, le même mot prend le lemme du verbe (LV-5). La catégorie décide, jamais la place dans le dictionnaire : *aperta* `ADJ` « ouverte » (*aperta porta*) ⇒ *apertus* ; *aperta* `VERB` (*porta a servo aperta*) ⇒ *aperio*. *praedictus* « susdit » n'est pas dans la liste du test 6 : il est `VERB` (test 7), lemme *praedico*, `acl` du nom ([FIX-5](../phaenomena/fixed.md#regle)).

    Pour décider, on applique les tests ci-dessous dans l'ordre. Le premier qui répond décide.

    1. **Degré.** Le mot est au comparatif ou au superlatif (*doctior*, *notissimus*, *amantissimus*) ⇒ `ADJ`. Un verbe n'a pas de degré : le degré est une flexion d'adjectif. Le lemme est l'entrée d'adjectif du Vocabularium, ou, s'il n'y en a pas, le positif construit par LX-8.
    2. **Forme verbale.** ⇒ `VERB` dans trois cas :
        - un participe futur en *-urus* ou un adjectif verbal en *-ndus*, seuls ou avec *sum* (*amaturus erat*, *delenda est*). *futurus* « à venir » (*res futurae*) ne fait pas exception, malgré son entrée au Vocabularium : Pinkster y voit l'emploi attributif du participe futur (I, § 7.80 : *rerum futurarum* ; § 11.43), et c'est une forme de *sum* : lemme *sum* ([LV-2](verba.md)), `AUX` comme toutes les formes de *sum* ([COP-2](../phaenomena/copula.md#regle)), `acl` du nom ([PTC-1](../phaenomena/participium.md#regle)) ;
        - le prédicat d'un ablatif absolu (*urbe capta*, *porta aperta* « la porte une fois ouverte ») ;
        - le participe parfait d'un déponent ou d'un semi-déponent avec *sum* (*profectus est*, *meritus est*, *ausus est*) : c'est le seul parfait de ces verbes. *tutus* n'en est pas : c'est un adjectif, que rien ne rattache plus à *tueor* (495 fois `ADJ` et jamais participe dans le LASLA).
    3. **Valence verbale.** Le participe a un dépendant que seul le verbe peut avoir : objet direct (`obj`), complément d'agent avec *ab* (`obl:agent`), complétive (`ccomp`) ⇒ `VERB` (*homines rem publicam amantes* ⇒ *amo*). Un datif, un ablatif, un groupe prépositionnel ou un infinitif ne décident pas : un adjectif les admet aussi (*invisus deis*, *contentus parvo*, *paratus ad omnia*, *paratus mori*, comme *carus deis*, *dignus laude*).
    4. **Entrée.** Le Vocabularium n'a pas d'entrée d'adjectif ou de participe-adjectif pour cette graphie ⇒ `VERB`, lemme du verbe.
    5. **Syntaxe d'adjectif.** ⇒ `ADJ` dans deux cas :
        - le mot est coordonné à un adjectif qui n'est pas un participe (*doctus et prudens*, *tacitus ac tristis*) ;
        - un participe présent régit un génitif que son verbe n'admet pas (*amans patriae*, *patiens laborum*, *appetens gloriae*, contre *amans patriam*).
    6. **Liste fermée.** Aucun des tests 1 à 5 ne s'applique. On prend la catégorie par défaut que donne la [liste des participes-adjectifs](#7-liste-fermee-des-participes-adjectifs) (§ 7) :
        - `ADJ` si plus de la moitié des mots de ce lemme sont `ADJ` dans le LASLA (*doctus* 86 %, *notus* 93 %, *apertus* 81 %, *paratus* 71 %) ;
        - `VERB` sinon (*natus* 14 %, *absolutus* 28 %, *abditus* 41 %).

        À 50 % exactement, c'est `VERB`.
    7. **Hors liste.** Un participe-adjectif du Vocabularium qui n'est pas dans la liste est `VERB`. Le participe est d'abord une forme du verbe (LD-2), et c'est le choix majoritaire de tous les corpus (Passarotti et al. 2025 : 128 325 `VERB` contre 26 162 `ADJ`).

    Les sept tests sont formels. Ils se lisent sur le Vocabularium, la morphologie, l'arbre syntaxique et une liste fermée. Aucun ne demande de juger du sens, et ils couvrent tous les cas : deux annotateurs aboutissent au même lemme. Exemples :

    - *aperta porta*, *porta aperta est* ⇒ *apertus* (test 6) ;
    - *porta a servo aperta*, *porta a servo aperta est* ⇒ *aperio* (test 3, complément d'agent) ;
    - *urbs capta est* ⇒ *capio* (test 6 : *captus* est `VERB` par défaut) ;
    - *apertior* ⇒ *apertus* (test 1) ;
    - *annos natus* ⇒ *nascor* (test 6).

    **Avec *sum*.** *sum* n'est pas un test, sauf pour les déponents. Un participe `ADJ` avec *sum* est un attribut (`cop`, [COP-1](../phaenomena/copula.md#regle)) ; un participe `VERB` forme avec *sum* un temps composé (`aux:pass` ou `aux`, [COP-3](../phaenomena/copula.md#regle)). La même procédure vaut ainsi pour le participe présent (*sapiens est*, [COP-7](../phaenomena/copula.md#regle)) et pour le participe parfait. Si *sum* imposait `VERB`, *notus est* « il est connu » et *homo notus* auraient deux lemmes. Le LASLA fait comme la norme : à côté d'une forme de *sum*, les participes `ADJ` par défaut de la liste sont `ADJ` 845 fois et `VERB` 281 fois ; les participes `VERB` par défaut sont `VERB` 2 041 fois et `ADJ` 154 fois. La liste donne donc la catégorie du LASLA dans 87 % des cas, contre 70 % si *sum* imposait `VERB`.

    La liste est tirée de l'usage mesuré du LASLA, le seul grand corpus qui a déjà tranché participe par participe. Elle est donc fixée par un corpus vérifié à la main, et non par l'annotateur.

    **LD-5. Noms tirés d'un adjectif ou d'un participe.** Un sous-lemme nom (*bonum*, *acceptum*, *subjectum*, *abortivum*) est le lemme d'un mot `NOUN` employé dans ce sens (LS-6). Un emploi substantivé occasionnel, sans entrée de nom, garde le lemme de l'adjectif (*boni viri* ⇒ *bonus* ; *bona* « les biens » ⇒ *bonum*).

    **LD-6. Dérivés de noms propres.** L'adjectif (*Romanus*, `ADJ`), le nom d'habitants (au singulier : *Germani* ⇒ *Germanus*, *Abellani* ⇒ *Abellanus*, [LS-4](substantiua.md)) et le patronyme (*Abantiades*) ont chacun leur lemme, distinct du nom de lieu ou de personne de l'article (*Roma*, *Abella*, *Abas*). Quand l'adjectif et le nom de peuple ont la même graphie, le Vocabularium les distingue par l'identifiant (*Romanus* `ADJ` L061481, *Romanus* `PROPN` L061482).

    **LD-7. Doublons.** Un mot défini à la fois en sous-lemme et en article (*doctus*, *incitatus*) n'a qu'un lemme, celui du Vocabularium. L'autre vedette est un renvoi `doublon`. `LS=` donne la vedette principale.

    **LD-8. Correspondance avec LiLa.** Un hypolemme de LiLa correspond à un lemme de la norme dans deux cas : un adverbe dérivé, et un participe-adjectif employé `ADJ`. Pour un participe en emploi verbal, la norme prend le lemme dont l'hypolemme dépend (`lila:isHypolemma`). `LiLa=` donne toujours le nœud qui correspond au lemme normatif.

    **LD-9. Défauts du Vocabularium.** Quand le Vocabularium fond un adverbe dérivé dans une autre entrée, l'adverbe garde sa propre forme de citation. Deux cas se présentent.

    - **Fondu dans un nom ou un adjectif.** *occulte* n'est qu'une vedette de *occultum* `NOUN` (L048233). Le mot reçoit alors le lemme construit *occulte* (LX-8), sans identifiant et avec `Doute=lemme_hors_vocabularium`. Il en va de même de ses degrés (*occultius*, *occultissime* ⇒ *occulte*).
    - **Publié sous une autre forme.** L'adverbe *multum* n'a pas d'entrée propre : le Vocabularium le range sous *plurimum* (L054792, sur la foi du Georges). Le lemme est le positif *multum* (LA-4, LD-2), avec l'identifiant de cette entrée. De même, l'adverbe *noctu*, que le Vocabularium range sous *nocte* (L046897), garde sa forme et prend cet identifiant (LA-3).

    Ces défauts ne changent pas le lemme d'un nom. Un nom ou un déterminant n'est jamais lemmatisé sous un adverbe : *multum* « beaucoup de choses » ⇒ *multus*, `DET` ([SUB-3](../phaenomena/substantiuum.md#regle)).

## 5. Tests

1. **Le mot change-t-il de catégorie ?** Si oui, c'est un autre lemme (*docte* adverbe ≠ *doceo* verbe).
2. **Peut-on le placer dans le paradigme du mot de l'article ?** Si oui (cas, degré, temps, voix, participe en emploi verbal), c'est une forme de ce mot (*maxime* ⇒ *magis* par LA-4 ; *doctum* `VERB` ⇒ *doceo*).
3. **Le dictionnaire lui donne-t-il un énoncé et un sens propres ?** Si oui, c'est un lemme. S'il ne donne qu'un autre genre ou un autre nombre, sans définition, c'est un renvoi (*caelus* ⇒ *caelum*).

## 6. Limites de l'enquête

- **Source fermée.** Un travail n'a pas pu être lu, faute d'accès libre.
    - **Fantoli, Passarotti et Longrée (2024).** Chapitre payant chez De Gruyter. Les données qu'il décrit sont en revanche publiques : le corpus du LASLA relié à LiLa a été dépouillé intégralement (§ 2.6). L'article de 2022 sur le même travail a été lu.

  Aucune ressource lue ne fait de la place dans un dictionnaire un critère de lemme. Ni le Forcellini lui-même, ni le LASLA, qui le suit, ne le font.
- **Classes résiduelles.** La classe « autres » du § 1 a été dépouillée mot par mot, du plus fréquent au moins fréquent. Chaque cas relève d'une règle existante :
    - pronoms pluriels traités dans l'article du singulier (*vos* dans *tu*) : lemmes propres (LP-2, décision du 11/12). Cela explique que Perseus et UDante écrivent *vos* ⇒ *tu*. *nobiscum*, que le Lewis & Short traite dans *ego*, est découpé en deux mots (SEG-2) ;
    - composés et soudures traités dans l'article d'un de leurs éléments (*unusquisque* dans *unus*, *prout* dans *pro*, *antequam* dans *ante*, *crucifigo* dans *crux*, *satisfacio* dans *satis*, *hujusmodi* dans *modus*) : lemmes propres (SEG-5 : un composé que le Vocabularium a garde son lemme) ;
    - cas figés pris comme adverbes (*forte* dans *fors*, *numero* dans *numerus*, *partim* dans *pars*) : lemmes propres (LA-3) ;
    - noms propres tirés d'un nom commun ou d'un adjectif (*Campus*, *Tertius*) : lemmes propres (LR-7) ;
    - variantes de voix (*adstipulo* / *astipulor*) : deux lemmes au Vocabularium, comme les *lemma variants* de LiLa ;
    - superlatif défini dans l'article du positif (*novissimus* dans *novus*, 57 mots) : un degré, donc le positif (LD-2, LJ-3), même si le Vocabularium en fait une entrée `lemme`. *ultimus*, *potior* et les autres degrés sans positif adjectif sont des lemmes (liste fermée de LJ-3) ;
    - natures douteuses héritées des dictionnaires (*assiduissime* noté adjectif) : LX-7 s'applique, le lemme vient du Vocabularium et la catégorie des fiches.
- **Mesures.** Les comptes sont reproductibles : `scripts/lemmatisatio.py` les produit à partir du Vocabularium, de UD 2.18 et, s'il est présent dans `.cache/lasla`, du corpus du LASLA. La classe d'un sous-lemme est définie par convention : catégorie du sous-lemme, puis catégorie de l'entrée du Vocabularium dont le lemme est la vedette de l'article. Quand aucune entrée ne porte cette vedette, on prend la graphie la plus proche. Le relevé des vedettes du Forcellini dépend de l'océrisation, d'où le témoin du § 2.6.

## 7. Liste fermée des participes-adjectifs

La table est tirée du corpus du LASLA (§ 2.6). On a pris chaque lemme `ADJ` que le LASLA relie à un hypolemme de LiLa, c'est-à-dire un participe-adjectif. Pour chacun, on compte ses mots `ADJ` et les participes `VERB` de même graphie. La dernière colonne donne la catégorie que retient le test 6 de LD-4.

--8<-- "lemmatisatio-participia.fr.md"
