# Lemmes traités dans l'article d'un autre

Un dictionnaire définit souvent un mot dans l'article d'un autre mot dont il dérive. Le Lewis & Short traite l'adverbe *docte* dans l'article *doceo*, *Romanus* dans l'article *Roma*, *bonum* « le bien » dans l'article *bonus*. Le Gaffiot fait de même après « || », le Georges après « *Adv.* » ou « *Dav.* ». La question est de savoir si ces mots sont des lemmes à part entière.

**Réponse.** Oui, dès qu'ils sont un autre mot (un autre lexème) que celui de l'article. La place d'un mot dans un dictionnaire est un choix de rédaction : elle ne dit rien de son statut. Ce qui décide, c'est la différence entre flexion et dérivation.

- Un mot **dérivé** a son propre lemme, où qu'il soit défini. C'est le cas d'un adverbe, d'un nom ou d'un adjectif tirés d'un autre mot, d'un mot tiré d'un nom propre, d'un diminutif.
- Une **forme** d'un autre mot n'est pas un lemme, même si un dictionnaire lui donne une vedette. C'est le cas d'un degré, d'un participe en emploi verbal ou d'une forme fléchie.

La suite expose les preuves (§ 1 à 3), puis les règles LD-1 à LD-8 (§ 4).

## 1. L'ampleur de la question

Le Vocabularium dit, pour chaque lemme, où le Lewis & Short le définit (sa vedette principale, colonne `unite` de `vedettes.tsv`). Un identifiant à suffixe désigne un sous-lemme : *docte* est `n14602.4`, le quatrième sens de l'article *doceo* (`n14602`).

--8<-- "lemmatisatio-subordinata-vocabularium.fr.md"

Un lemme du Vocabularium sur sept est donc défini dans l'article d'un autre mot. Le plus souvent, c'est un sous-lemme numéroté. Plus rarement, c'est un simple renvoi : le Lewis & Short écrit « *abstrūsē*, v. *abstrudo* » et traite l'adverbe dans l'article du verbe, sans lui donner de sous-lemme. Dans les treebanks, ces lemmes couvrent près de 35 000 mots, environ un sur vingt-six, surtout des adverbes, des adjectifs substantivés et des pronoms (*vos*, que le Lewis & Short traite dans l'article *tu*).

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
- **adverbes en *-e*, *-ter*, *-im*** : leur statut est discuté en linguistique latine. Pinkster (1972, ch. 5) examine les deux analyses : forme de l'adjectif, ou mot dérivé. Hummel (2014) relève que les deux thèses ont leurs partisans, pour *-iter* comme pour l'anglais *-ly*. Pour une norme d'annotation, le changement de catégorie tranche (adjectif ⇒ adverbe) : c'est le choix d'UD, de WFL et de la plupart des treebanks (§ 2.4).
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
| LASLA (Forcellini) | lemme propre (*aliter*, *breviter*, *graviter*, *pariter*) | lemme propre en emploi adjectival | positif, degré noté dans l'analyse | Mellet et Purnelle 2002 ; Passarotti et al. 2025 ; Denooz 1978 |
| Index Thomisticus | sous l'adjectif | sous le verbe, sauf termes techniques (*efficiens*) et noms lexicalisés (*adventus*) | positif | Passarotti et al. 2020, 2025 |
| ITTB dans UD 2.18 | lemme propre (6 219 mots contre 167) | sous le verbe (16 228 contre 358) | positif | mesure ci-dessous |
| PROIEL | lemme propre (2 536 mots contre 125 ; environ 1 300 mots que LiLa n'avait pas en 2019) | sous le verbe | positif | Mambrini et Passarotti 2019 ; mesure |
| Perseus (LDT) | sous l'adjectif, en majorité (268 contre 104) | sous le verbe | positif | mesure |
| LemLat 3.0 | sous l'adjectif | hypolemme | — | Mambrini et Passarotti 2019 |
| LiLa | hypolemme (*faciliter* sous *facilis*) | hypolemme (*doctus* sous *doceo*) ; nom lexicalisé = lemme (*intellectus*) | quelques comparatifs en hypolemmes (*exterior*) | Passarotti et al. 2020, 2025 |
| WFL | dérivé (suffixe *-ter* : *imperabiliter*) | — | — | Litta et al. 2020 |
| PaLaFra | forme gardée (lemme propre) | sous le verbe, même *doctus* | positif | Reichle 2017 |
| Vocabularium | lemme | lemme si un dictionnaire lui donne une vedette | positif | décisions 6, 10, 87 |

Seul LiLa donne un statut intermédiaire, l'**hypolemme** : « une forme du paradigme flexionnel d'un mot qui peut servir de lemme ». L'hypolemme est relié à son lemme par `lila:isHypolemma`. Ce n'est pas une norme. LiLa veut relier des corpus qui ont tranché différemment, sans les réécrire. Passarotti et al. (2025) mesurent ces divergences sur six corpus : 2 202 types de participes (41 173 mots) y sont tantôt `VERB`, tantôt `ADJ`, avec une entropie moyenne de 0,76. *confusa* est ainsi `ADJ` 20 fois et `VERB` 23 fois. Une norme univoque doit faire ce que LiLa s'interdit : choisir.

### 2.5 Ce que font les treebanks UD

Pour chaque mot, on compare le lemme du treebank et le lemme normatif. La troisième colonne compte les mots dont le lemme normatif est un sous-lemme du Lewis & Short. La quatrième compte, parmi eux, ceux que le treebank rattache au mot de l'article. Les deux suivantes portent sur les adverbes tirés d'un adjectif ou d'un participe : le lemme du treebank est-il l'adverbe ou sa base ? Les deux dernières portent sur les mots marqués `VerbForm=Part`.

--8<-- "lemmatisatio-subordinata-treebanks.fr.md"

Les treebanks donnent leur propre lemme aux mots que le Lewis & Short définit dans un autre article. Sur 34 700 mots, 423 seulement reçoivent le lemme de l'article, dont 258 dans Perseus. Seul Perseus rattache encore la plupart des adverbes à leur adjectif (*certe* ⇒ *certus*, *facile* ⇒ *facilis*), parce qu'il hérite de Morpheus. Les participes sont presque partout sous le verbe. UDante fait exception, avec 792 participes sous leur propre lemme, surtout des noms et des prépositions lexicalisés (*natura*, *secundum*).

## 3. Conclusion de l'enquête

Toutes les sources lues vont dans le même sens :

- UD et la morphologie posent un critère, flexion ou dérivation ;
- la lexicographie montre que la place dans l'article n'en est pas un ;
- les corpus récents, comme le Vocabularium, font des dérivés des lemmes ;
- LiLa décrit l'hésitation sans la trancher.

Aucune source ne défend l'idée qu'un mot défini dans l'article d'un autre devrait prendre le lemme de cet article. La seule pratique qui le fait est celle de Morpheus et de LemLat pour les adverbes, et ce n'est pas une doctrine : elle vient de ce que leur lexique ne contient pas ces adverbes. LiLa (Mambrini et Passarotti 2019) a d'ailleurs prévu de les ajouter comme lemmes.

Reste le participe, seul cas où un même mot du texte relève de l'un ou de l'autre selon l'emploi. La norme le tranche par la catégorie : `ADJ` ⇒ lemme du participe-adjectif, `VERB` ⇒ lemme du verbe (LJ-5).

## 4. Règles

!!! abstract "Norme"
    **LD-1. La place dans le dictionnaire ne compte pas.** Un mot est un lemme s'il a son entrée dans le Vocabularium, qu'un dictionnaire le définisse dans son propre article, dans l'article d'un autre mot (sous-lemme) ou par un renvoi (*abstruse*, v. *abstrudo*). Son identifiant est le sien (`Lemme=L000400`), et `LS=` donne l'unité où le Lewis & Short le définit, sous-lemme compris (`docte` : `n14602.4`). Un mot n'est jamais lemmatisé sous l'article qui le contient.

    **LD-2. Critère : un autre mot, ou une forme du même mot.** Un mot défini dans l'article d'un autre est un lemme s'il remplit une des conditions suivantes :

    1. il change de catégorie (adverbe tiré d'un adjectif ou d'un participe, nom tiré d'un adjectif ou d'un participe, adjectif tiré d'un nom propre) ;
    2. il porte un suffixe de dérivation (diminutif, féminin, patronyme, nom d'habitants : *abbatissa*, *Abantiades*, *Abellani*) ;
    3. il a son propre énoncé et son propre sens défini.

    Il n'est **pas** un lemme s'il occupe une case du paradigme du mot de l'article : degré (*maior*, entrée `degré`), participe en emploi verbal, forme fléchie (renvoi `forme` : *votus*, *nexi*), autre genre ou autre nombre sans définition propre (renvoi `genre-nombre` : *caelus*, *Abderitae*), autre graphie (renvoi `graphie`).

    **LD-3. Adverbes dérivés.** Un adverbe a toujours son propre lemme (LA-2), même :

    - quand le Lewis & Short le définit dans l'article de l'adjectif (*absurde*, *acerbe*, *similiter*) ou du verbe (*docte*, *absolute*) ;
    - quand le treebank le rattache à sa base (Perseus : *certe* ⇒ *certus*, normatif *certe*) ;
    - quand aucun dictionnaire ne l'a. On le construit alors (LX-8 : *certitudinaliter*, *connaturaliter*), sans jamais le ramener à l'adjectif.

    Son comparatif et son superlatif prennent l'adverbe au positif (LA-4 : *severissime* ⇒ *severe*, *abundantius* ⇒ *abundanter*).

    **LD-4. Participes-adjectifs.** Un sous-lemme participe-adjectif (*abditus*, *praedictus*, *doctus*) est un lemme du lexique, mais un mot du texte ne le prend que s'il est `ADJ` selon LJ-5. En emploi verbal, le même mot prend le lemme du verbe (LV-5). La catégorie décide, jamais la place dans le dictionnaire : *praedicta* `ADJ` « susdite » ⇒ *praedictus* ; *praedicta* `VERB` « annoncée » ⇒ *praedico*.

    **LD-5. Noms tirés d'un adjectif ou d'un participe.** Un sous-lemme nom (*bonum*, *acceptum*, *subjectum*, *abortivum*) est le lemme d'un mot `NOUN` employé dans ce sens (LS-6). Un emploi substantivé occasionnel, sans entrée de nom, garde le lemme de l'adjectif (*boni viri* ⇒ *bonus* ; *bona* « les biens » ⇒ *bonum*).

    **LD-6. Dérivés de noms propres.** L'adjectif (*Romanus*, `ADJ`), le nom d'habitants (*Abellani* ⇒ *Abellanus*, au singulier, LS-4) et le patronyme (*Abantiades*) ont chacun leur lemme, distinct du nom de lieu ou de personne de l'article (*Roma*, *Abella*, *Abas*). Quand l'adjectif et le nom de peuple ont la même graphie, le Vocabularium les distingue par l'identifiant (*Romanus* `ADJ` L061481, *Romanus* `PROPN` L061482).

    **LD-7. Doublons.** Un mot défini à la fois en sous-lemme et en article (*doctus*, *incitatus*) n'a qu'un lemme, celui du Vocabularium. L'autre vedette est un renvoi `doublon`. `LS=` donne la vedette principale.

    **LD-8. Correspondance avec LiLa.** Un hypolemme de LiLa correspond à un lemme de la norme dans deux cas : un adverbe dérivé, et un participe-adjectif employé `ADJ`. Pour un participe en emploi verbal, la norme prend le lemme dont l'hypolemme dépend (`lila:isHypolemma`). `LiLa=` donne toujours le nœud qui correspond au lemme normatif.

## 5. Tests

1. **Le mot change-t-il de catégorie ?** Si oui, c'est un autre lemme (*docte* adverbe ≠ *doceo* verbe).
2. **Peut-on le placer dans le paradigme du mot de l'article ?** Si oui (cas, degré, temps, voix, participe en emploi verbal), c'est une forme de ce mot (*maxime* ⇒ *magnopere* par LA-4 ; *doctum* `VERB` ⇒ *doceo*).
3. **Le dictionnaire lui donne-t-il un énoncé et un sens propres ?** Si oui, c'est un lemme. S'il ne donne qu'un autre genre ou un autre nombre, sans définition, c'est un renvoi (*caelus* ⇒ *caelum*).

## 6. Limites de l'enquête

- **Non lus.** Plusieurs travaux n'ont pas pu être lus en entier :
    - le chapitre de Fantoli, Passarotti et Longrée (2024) sur le lien entre le LASLA et LiLa (éditeur payant ; l'article de 2022 sur le même sujet a été lu) ;
    - le chapitre 5 de Pinkster (1972), dont on n'a que le résumé de l'éditeur ;
    - les manuels de lexicographie (Atkins et Rundell 2008 ; Svensén 2009) ;
    - la mise en page du Forcellini.

  Aucun de ces textes ne pourrait changer la conclusion : il faudrait qu'il fasse de la place dans un dictionnaire un critère de lemme, ce que ne fait aucune ressource connue.
- **Classes résiduelles.** La classe « autres » du § 1 a été dépouillée mot par mot, du plus fréquent au moins fréquent. Chaque cas relève d'une règle existante :
    - pronoms pluriels traités dans l'article du singulier (*vos* dans *tu*) : lemmes propres (LP-2, décision du 11/12). Cela explique que Perseus et UDante écrivent *vos* ⇒ *tu*. *nobiscum*, que le Lewis & Short traite dans *ego*, est découpé en deux mots (LT-2) ;
    - composés et soudures traités dans l'article d'un de leurs éléments (*unusquisque* dans *unus*, *prout* dans *pro*, *antequam* dans *ante*, *crucifigo* dans *crux*, *satisfacio* dans *satis*, *hujuscemodi* dans *modus*) : lemmes propres (LT-5 : un composé que le Vocabularium a garde son lemme) ;
    - cas figés pris comme adverbes (*forte* dans *fors*, *numero* dans *numerus*, *partim* dans *pars*) : lemmes propres (LA-3) ;
    - noms propres tirés d'un nom commun ou d'un adjectif (*Campus*, *Superi*, *Tertius*) : lemmes propres (LR-7) ;
    - variantes de voix (*adstipulo* / *astipulor*) : deux lemmes au Vocabularium, comme les *lemma variants* de LiLa ;
    - superlatif défini dans l'article du positif (*novissimus* dans *novus*, 57 mots) : un degré, donc le positif (LD-2, LJ-3), même si le Vocabularium en fait une entrée `lemme`. *ultimus*, *potior* et les autres degrés sans positif usuel gardent leur lemme (liste fermée de LJ-3) ;
    - natures douteuses héritées des dictionnaires (*assiduissime* noté adjectif) : LX-7 s'applique, le lemme vient du Vocabularium et la catégorie des fiches.
- **Mesures.** L'article qui contient un sous-lemme est retrouvé par l'identifiant d'unité du Lewis & Short. Quand plusieurs lemmes partagent cet article, on prend celui dont la graphie est la plus proche. La répartition en classes est donc approximative à quelques unités près. Les totaux ne le sont pas.
