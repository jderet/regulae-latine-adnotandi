# Vérification automatique

Une norme univoque doit pouvoir être contrôlée. Le script [`scripts/verifier.py`](https://github.com/jderet/regulae-latine-adnotandi/blob/main/scripts/verifier.py) lit un ou plusieurs fichiers CoNLL-U et signale, phrase par phrase, chaque infraction aux règles de la norme qu'on peut vérifier mécaniquement. Chaque écart porte le numéro de la règle enfreinte.

```bash
python3 scripts/verifier.py corpus.conllu --details 5
```

Le vérificateur contrôle la forme de l'arbre, l'inventaire des relations, les catégories fermées, les mots-outils sans dépendants et les lemmes normalisés. Il ne juge pas l'interprétation : une phrase sans écart peut encore être mal analysée (un `obl` pour un `obl:arg`, par exemple) : c'est ce que mesure le [banc d'essai](benchmark.md). Il sert de première passe avant la relecture, et de test de non-régression pour un corpus annoté selon la norme.

## Règles contrôlées

| Règle | Écart signalé |
|---|---|
| [AG-3](phaenomena/agens.md#regle) | `obl:agent` sans *a/ab* ni datif |
| [AG-5](phaenomena/agens.md#regle) | `obl:agent` en *per* |
| [CIR-1](phaenomena/circumstantiales.md#regle) | `SCONJ` hors de `mark` |
| [CO-2](phaenomena/coordinatio.md#regle) | *-que*/*-ue* ou `CCONJ` hors de `cc` |
| [COP-1](phaenomena/copula.md#regle) | *sum* non `AUX` |
| [COP-3](phaenomena/copula.md#regle) | `aux` ou `aux:pass` autre que *sum* |
| [COP-4](phaenomena/copula.md#regle) | copule ou `AUX` autre que *sum* |
| [DET-1](phaenomena/determinans.md#regle) | lemme de la liste des déterminants non `DET` |
| [DET-2](phaenomena/determinans.md#regle) | lemme de la liste des pronoms non `PRON` |
| [DET-3](phaenomena/determinans.md#regle) | mot de DET-3 (*qui*, *quis*, *aliquis*, *quidam*, *quisque*…) : `DET` sans nom, ou accordé à un nom sans être `DET` ; lemme *aliqui* ; *qui* interrogatif ou indéfini |
| [DET-5](phaenomena/determinans.md#regle) | `det` sur un mot non `DET`, sauf *nescio* figé (INT-7) |
| [EX-8](phaenomena/extra.md#regle) | `dep` sur un mot non endommagé |
| [FIX-1](phaenomena/fixed.md#regle) | `fixed` non contigu |
| [FOC-1](phaenomena/focus.md#regle) | *solum*, *solummodo*, *tantummodo*, *dumtaxat*, *saltem* en `advmod` ou `discourse` |
| [FOC-2](phaenomena/focus.md#regle) | *et*/*uel* « même » en `CCONJ` (*nec* « pas même » `advmod:neg` admis, NEG-5) |
| [GER-3](phaenomena/gerundium-gerundivum.md#regle) | préposition `case` d'un gérondif |
| [LEM-5](phaenomena/lemmata.md#regle) | lemme non normalisé (*se*, *ac*, *nec*, *e*, *abs*, *nil*) |
| [NEG-1](phaenomena/negatio.md#regle) | *non*/*haud* hors de `PART` `advmod:neg`, sauf négation promue (NEG-7 : *si non*) |
| [NP-1](phaenomena/nomina.md#regle) | `flat:name` hors de `PROPN` |
| [NUM-1](phaenomena/numeri.md#regle) | `nummod` sur un mot non `NUM` |
| [OBQ-2](phaenomena/obliqui.md#regle) | `iobj` |
| [PAR-1](phaenomena/particulae.md#regle) | *ceterum* hors de `CCONJ` `cc` |
| [PAR-2](phaenomena/particulae.md#regle) | *igitur*, *ergo*, *itaque* en `cc` ; connecteur de la liste non `PART` ; *uero* ni `PART` `discourse` ni `ADV` `advmod` |
| [INT-5](phaenomena/interrogatio.md#regle) | particule interrogative `discourse` dans une question indirecte (`ccomp`, `csubj`) |
| [INT-4](phaenomena/interrogatio.md#regle) | *an* `cc` non `CCONJ`, ou `CCONJ` hors de `cc` |
| [VOC-1](phaenomena/uocatiuus.md#regle) | `vocative` rattaché à un prédicat subordonné (`advcl`, `acl`, `csubj`) |
| [VOC-3](phaenomena/uocatiuus.md#regle) | *o* non `INTJ` |
| [SUB-3](phaenomena/substantiuum.md#regle) | pluriel d'un quantifiant lemmatisé au pluriel (*omnes*, *pauci*…) |
| [PRE-1](phaenomena/praepositiones.md#regle) | `ADP` hors de `case`, ou `case` sur un mot non `ADP` |
| [PTC-1](phaenomena/participium.md#regle) | participe en `amod` |
| [IMP-6](phaenomena/impersonalia.md#regle) | relation `expl` |
| inventaire | relation absente de la norme (`nsubj:outer`, `flat:gov`, `dislocated:csubj`…) |
| inventaire | dépendant d'un mot-outil (`case`, `mark`, `cc`, `cop`, `aux`, `punct`) |
| [EX-6](phaenomena/extra.md#regle), [EX-7](phaenomena/extra.md#regle) | `PUNCT` sans `punct` ou l’inverse ; nombre de racines différent de 1 |

## Application aux treebanks UD

Écarts pour 1 000 mots, et nombre brut entre parenthèses. Ces chiffres mesurent la distance de chaque treebank à la norme, non sa qualité : chaque treebank suit sa propre norme.

| Règle | [CIRCSE](normes/circse.md) | [Perseus](normes/perseus.md) | [PROIEL](normes/proiel-ud.md) | [ITTB](normes/ittb.md) | [LLCT](normes/llct.md) | [UDante](normes/udante.md) |
|---|---|---|---|---|---|---|
| **Total** | **22,7 (661)** | **30,3 (884)** | **111,4 (22901)** | **31,4 (14157)** | **48,5 (11751)** | **31,6 (1753)** |
| AG-3 | 3,9 (112) | — | 0,2 (34) | 0,1 (35) | — | 1,9 (105) |
| AG-5 | — | — | 0,1 (14) | 0,0 (1) | — | 0,1 (4) |
| CIR-1 | 0,2 (7) | 0,8 (24) | 1,0 (207) | 0,1 (32) | 0,0 (9) | 0,2 (11) |
| CO-2 | — | 0,1 (4) | 0,1 (15) | 2,6 (1164) | 0,7 (163) | 0,1 (3) |
| COP-1 | — | 0,0 (1) | — | — | — | — |
| COP-3 | — | — | 0,1 (12) | — | 0,1 (14) | — |
| COP-4 | — | — | 0,1 (12) | — | 0,1 (14) | — |
| DET-1 | 1,7 (49) | 8,0 (235) | 56,7 (11662) | 11,0 (4942) | 9,9 (2404) | 5,7 (315) |
| DET-2 | 0,3 (9) | 1,4 (42) | 0,2 (44) | 0,0 (15) | 0,0 (6) | 0,3 (18) |
| DET-3 | 4,2 (122) | 3,6 (104) | 1,9 (388) | 6,8 (3064) | 5,5 (1345) | 4,7 (263) |
| DET-5 | 0,8 (24) | 0,1 (2) | 6,2 (1270) | 0,2 (83) | 23,2 (5622) | 0,3 (15) |
| EX-8 | — | — | 0,2 (48) | — | — | — |
| FIX-1 | — | — | 0,0 (8) | 0,0 (2) | — | — |
| FOC-1 | 0,1 (2) | 0,1 (3) | 0,2 (47) | 1,3 (565) | 0,0 (2) | 0,2 (11) |
| FOC-2 | 1,1 (31) | 2,3 (67) | 0,0 (1) | 2,5 (1136) | 2,0 (495) | 1,4 (78) |
| GER-3 | — | — | 1,3 (262) | — | — | — |
| INT-4 | 1,1 (31) | 0,2 (7) | — | — | — | — |
| INT-5 | 0,0 (1) | 0,0 (1) | — | — | — | 0,1 (8) |
| LEM-5 | 5,1 (147) | — | 4,9 (1012) | 1,8 (812) | 0,2 (50) | 0,8 (47) |
| NEG-1 | 0,0 (1) | — | 13,3 (2735) | 0,2 (77) | — | 0,5 (25) |
| NP-1 | 0,0 (1) | — | — | — | — | 0,1 (3) |
| NUM-1 | — | — | — | — | — | 0,0 (1) |
| OBQ-2 | 0,3 (8) | 0,1 (4) | — | 0,0 (6) | 0,1 (28) | 0,0 (1) |
| PAR-1 | 0,2 (7) | 0,3 (9) | — | 0,0 (1) | — | — |
| PAR-2 | 0,5 (15) | 1,6 (46) | 23,8 (4890) | 4,1 (1826) | 0,9 (227) | 5,2 (291) |
| PRE-1 | 0,2 (5) | 0,5 (14) | 0,4 (77) | 0,3 (119) | 2,4 (578) | 0,2 (12) |
| PTC-1 | 0,4 (12) | 7,4 (215) | 0,0 (7) | — | — | — |
| SUB-3 | 0,3 (10) | 0,9 (25) | — | — | — | 0,0 (1) |
| VOC-1 | 0,3 (8) | 0,3 (8) | — | 0,0 (1) | — | 0,1 (8) |
| VOC-3 | 1,2 (36) | 0,3 (8) | — | 0,0 (4) | — | 0,4 (23) |
| inventaire | 0,7 (20) | 0,2 (5) | 0,7 (153) | 0,6 (255) | 3,3 (792) | 8,6 (476) |
| mots-outils | 0,1 (3) | 2,1 (60) | 0,0 (3) | 0,0 (17) | 0,0 (2) | 0,6 (34) |

Les plus gros postes viennent de choix de catégorie (DET-1 : PROIEL et ITTB font de *is*, *ille*, *hic* des `PRON`) et de relations propres à un treebank (`nsubj:outer`, `flat:gov`). Pour convertir un treebank vers la norme, ce sont donc les premières corrections à automatiser.

## Corpus de référence

Le fichier [`tests/reference.conllu`](https://github.com/jderet/regulae-latine-adnotandi/blob/main/tests/reference.conllu) contient quinze phrases annotées selon la norme. Chacune porte, dans un commentaire `# regles`, les règles qu'elle illustre : copule, phrase sans verbe, hyperbate, conjoint disjoint, *-que*, ablatif absolu, adjectif verbal, infinitive, relative autonome, finale, agent, redoublement, *ne… quidem*, déterminant, comparaison. Le vérificateur n'y trouve aucun écart :

```bash
python3 scripts/verifier.py tests/reference.conllu
```

Toute modification de la norme ou du vérificateur doit laisser ce résultat à zéro. Lors de sa rédaction, le vérificateur a d'ailleurs relevé une erreur dans le corpus : *quidem* rattaché en `fixed` dans *ne Caesar quidem*, au lieu de `discourse` ([NEG-4](phaenomena/negatio.md#regle)).

## Conversion automatique

Le script [`scripts/convertir.py`](https://github.com/jderet/regulae-latine-adnotandi/blob/main/scripts/convertir.py) applique les corrections qui ne demandent aucune interprétation : lemmes normalisés, catégories des listes fermées, *non*/*haud*, *et* « même », connecteurs, préposition d'un gérondif, `iobj`, participe `amod`, agent sans *a/ab* ou en *per*, sous-types hors norme ramenés à la relation de base, coordonnant en `mark`, les mots de DET-3 (*quis*, *aliquis*, *quidam*, *quisque*…) selon l'emploi (`DET` avec un nom, `PRON` seul) et *aliqui* ⇒ *aliquis* (DET-3), pluriels des quantifiants (SUB-3), *ergo*, *quippe*, *uero*, *ceterum* et *an* coordonnant (PAR-1, PAR-2, INT-4), *o* `INTJ` (VOC-3), particule d'une question indirecte en `mark` (INT-5), particules exclusives en `advmod:emph` (FOC-1), *iam* en `det`, *una*/*simul cum* et *usque* ([FIX-3](phaenomena/fixed.md#regle), [PRE-5](phaenomena/praepositiones.md#regle)). Il fait aussi deux corrections de structure, sans ambiguïté. L'apostrophe rattachée à un prédicat subordonné remonte au prédicat principal ([VOC-1](phaenomena/uocatiuus.md#regle)). Et le pronom personnel rattaché en `det` à un nom (*ego Lupus*, 5 100 cas dans LLCT) devient la tête, et le nom son `appos` ([NOM-5](phaenomena/nomen.md#regle)). Chaque mot modifié reçoit dans MISC la liste des règles appliquées (`Regula=DET-1,LEM-5`).

```bash
python3 scripts/convertir.py entree.conllu > sortie.conllu
```

| Treebank | mots corrigés | écarts avant | écarts après | réduction |
|---|---|---|---|---|
| [CIRCSE](normes/circse.md) | 646 | 661 | 20 | 97 % |
| [Perseus](normes/perseus.md) | 779 | 884 | 99 | 89 % |
| [PROIEL](normes/proiel-ud.md) | 21219 | 22901 | 463 | 98 % |
| [ITTB](normes/ittb.md) | 13373 | 14157 | 521 | 96 % |
| [LLCT](normes/llct.md) | 16320 | 11751 | 75 | 99 % |
| [UDante](normes/udante.md) | 1624 | 1753 | 124 | 93 % |

Les écarts restants demandent une relecture, car leur correction change la structure de l'arbre. Il s'agit surtout :

- des subordonnants et des prépositions employés hors de `mark` et de `case` ;
- des dépendants de mots-outils.

Le corpus de référence passe par le convertisseur sans être modifié, et le vérificateur n'y trouve toujours aucun écart.

## Incohérences internes

Le vérificateur ne voit que les règles qu'on peut écrire. Le script [`scripts/variations.py`](https://github.com/jderet/regulae-latine-adnotandi/blob/main/scripts/variations.py) cherche une autre sorte d'erreur : les endroits où un corpus se contredit. Il applique la méthode des *variation n-grams* (Dickinson et Meurers 2003 ; Boyd, Dickinson et Meurers 2008). Une même suite de mots, dans le même contexte, devrait recevoir la même annotation. Le script relève donc chaque mot, ou chaque paire de mots, qui reçoit deux annotations différentes alors que ses voisins sont identiques.

```bash
python3 scripts/variations.py corpus.conllu --details 5
```

Le script ne connaît aucune règle de la norme et ne dit pas quelle annotation est la bonne : l'annotation minoritaire est seulement la suspecte la plus probable. Une variation n'est pas toujours une erreur, car une ambiguïté réelle ([AMB](phaenomena/ambiguitas.md#regle)) peut donner deux analyses justes d'une même suite de mots. Deux réglages permettent d'avoir moins d'alertes, mais plus sûres :

- `--contexte K` exige K mots identiques de chaque côté du noyau. La valeur par défaut est 1 : une variation au bord du n-gram n'est jamais retenue, car le contexte qu'on ne voit pas l'explique souvent ;
- en mode relations, les variations d'**étiquette** (deux relations différentes entre les mêmes mots) sont listées avant les variations de **rattachement** (mots reliés ici, non reliés là), qui sont moins sûres.

Avec `--strict`, le code de sortie vaut 1 dès qu'une variation est trouvée.

Noyaux variables dans les treebanks UD (contexte 1, portée 6) :

| Treebank | catégories (UPOS, lemme) | relations : étiquette | relations : rattachement |
|---|---|---|---|
| [CIRCSE](normes/circse.md) | 4 | 0 | 1 |
| [Perseus](normes/perseus.md) | 18 | 1 | 6 |
| [PROIEL](normes/proiel-ud.md) | 263 | 80 | 150 |
| [ITTB](normes/ittb.md) | 743 | 361 | 1 626 |
| [LLCT](normes/llct.md) | 116 | 216 | 963 |
| [UDante](normes/udante.md) | 27 | 7 | 35 |

Les textes qui se répètent, comme les formules des chartes de LLCT ou les citations bibliques de PROIEL, donnent beaucoup de n-grams communs, et donc beaucoup de points de comparaison. Par exemple, PROIEL annote *quod dictum est per Esaiam prophetam* deux fois avec *Esaiam* en `obl` et une fois en `obl:agent`. Dans le corpus d'or du banc d'essai, le script a relevé *nobis* dans *magnum nobis attulit dolorem* : la phrase ord-02 l'annotait en `obl`, et la phrase norme-03-ord du corpus de référence en `obl:arg`. La phrase ord-02 a été corrigée selon [OBQ-2](phaenomena/obliqui.md#regle). Le cas *per Esaiam* a donné lieu à une règle nouvelle, [AG-5](phaenomena/agens.md#regle). Depuis, le corpus d'or et le corpus de référence passent `--strict`.
