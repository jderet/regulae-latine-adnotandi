# Pistes supplémentaires

Cette page rassemble des extensions possibles de la norme. Aucune n'est en vigueur : les règles actuelles restent celles des fiches et de la page [Règles](regulae.md). Chaque piste dit ce que la norme fait aujourd'hui, ce qui existe ailleurs, et à quelles conditions on pourrait l'adopter.

## Thème et focus

### Ce que fait la norme aujourd'hui

L'arbre note les fonctions, pas la structure informationnelle. *Caesar uicit* et *uicit Caesar* reçoivent le même arbre, où *Caesar* est `nsubj` ([ORD-1](phaenomena/ordo.md#regle)). Le thème et le focus ne sont visibles que là où un élément syntaxique les porte ([GEN-9](phaenomena/principia.md#regle)) :

- un thème disloqué, souvent repris par un pronom, est `dislocated` (*omne quod est honestum, id…* ; [EX-1](phaenomena/extra.md#regle)) ;
- une particule focalisante est `advmod:emph` et dépend du mot sur lequel elle porte (*uel Priamo* ; [FOC-1](phaenomena/focus.md#regle), [FOC-3](phaenomena/focus.md#regle)).

Ce choix a deux raisons. D'abord, aucun standard comparable à UD n'existe pour la structure informationnelle. Ensuite, en latin, la valeur pragmatique de l'ordre des mots est discutée. Devine et Stephens (2006) posent un ordre de base dont les écarts ont une valeur pragmatique. Panhuis (1982) et Spevak (2010) partent au contraire du topique et du focus. Annoter le focus à partir de la seule place des mots reviendrait à trancher ce débat dans l'arbre, et deux annotateurs ne le trancheraient pas toujours de la même façon.

### Les schémas existants

| Schéma | Ce qu'il note | Limite pour cette norme |
|---|---|---|
| Prague, articulation topique-focus (PDT) | Chaque nœud de la couche profonde est lié au contexte (`t`), contrastif (`c`) ou non lié (`f`). Les nœuds sont ordonnés selon le dynamisme communicatif. | Suppose une couche tectogrammaticale qu'UD n'a pas. Annote tout le domaine du focus. |
| LISA (Potsdam ; Dipper et al. 2007) | Topique (de quoi on parle, cadre), focus (nouveau, contrastif), statut informationnel | Annote des constituants, non des mots. |
| QUD (De Kuthy, Reiter et Riester 2018) | Focus, arrière-plan, topique contrastif, à partir de la question implicite à laquelle répond chaque énoncé | Demande de reconstruire la structure du discours. |
| *Givenness* de PROIEL (Haug, Eckhoff et Welo 2014) | Référent ancien, accessible ou nouveau, et liens anaphoriques | Note le statut des référents, non le thème et le focus. Absent de la version UD de PROIEL. |
| Proposition UD (Mus, Dyer, Corbetta et Kahane 2026) | Topique, focus et contraste, seulement quand ils sont marqués en surface | Encore à l'état de proposition. |

### La proposition UD

La proposition présentée à UDW 2026 est la plus proche de cette norme, car elle repose sur le même principe que GEN-9 : on n'annote que ce qui est marqué en surface, et on n'infère pas de rôle à partir du contexte seul. Elle ne touche ni aux relations ni aux traits. Tout va dans la colonne MISC :

- `ISRole` porte le rôle, sur la tête du constituant : `Top`, `Foc`, ou leurs variantes contrastives `CTop` et `CFoc` ;
- `ISMarker[Top]` ou `ISMarker[Foc]` indique le moyen qui marque ce rôle : `Morph` (particule, affixe), `Dislocation`, `Cleft`, `Inversion`, `Position`, `Agr`, ou `Construction` quand on ne sait pas trancher.

Les auteurs l'illustrent sur le wolof, le japonais, le nénètse, le hongrois et l'italien. Le latin n'y figure pas. Les guides d'annotation ne sont pas encore fixés, et aucun accord entre annotateurs n'a été publié.

### Ce que donnerait une couche optionnelle

Les deux cas que la norme reconnaît déjà se traduiraient directement :

| Construction | Règle actuelle | Annotation MISC possible |
|---|---|---|
| Thème disloqué (*omne quod est honestum, id… oritur*) | *omne* `dislocated` (EX-1) | *omne* : `ISRole=Top|ISMarker[Top]=Dislocation` |
| Particule scalaire (*uel Priamo*) | *uel* `advmod:emph` de *Priamo* (FOC-1) | *Priamo* : `ISRole=Foc` ; *uel* : `ISMarker[Foc]=Morph` |

Grâce à FOC-3, le mot qui porte le focus serait toujours la tête de la particule. La couche pourrait donc être produite automatiquement à partir des arbres existants, sans nouvelle décision d'annotateur.

Plusieurs questions resteraient ouvertes :

1. **Les additives** (*etiam*, *quoque*, *et* « aussi ») : leur portée est-elle un focus au sens de la proposition, qui le définit comme l'élément le plus saillant de l'énoncé ? Ou faut-il limiter `Foc` aux exclusives et aux particularisantes ?
2. **Le contraste** : *quidem* dans les couples *quidem… sed* marque souvent un topique contrastif. Faudrait-il lui donner `CTop`, alors que [FOC-4](phaenomena/focus.md#regle) l'exclut des focalisants ?
3. **La position** : la valeur `Position` suppose une place réservée au focus, comme la place préverbale en hongrois. Pour le latin, l'existence d'une telle place fait partie du débat évoqué plus haut. Elle ne serait donc pas employée, conformément à ORD-1.
4. **Les clivées et les relatives antéposées** : faut-il marquer *is est qui…* ou une relative antéposée reprise par un démonstratif ([EX-3](phaenomena/extra.md#regle)) ?

### Exemples latins

Tous les exemples ci-dessous sont attestés. Quand la phrase figure dans un treebank UD, son nom et l'identifiant de la phrase sont donnés. L'annotation proposée suit Mus et al. (2026). La mention « déductible » signifie que la couche se tirerait automatiquement de l'arbre annoté selon la norme actuelle.

**1. Thème disloqué** (`ISMarker[Top]=Dislocation`). Déductible de `dislocated` (EX-1).

- *Sed omne quod est honestum, id quattuor partium oritur ex aliqua* « Mais tout ce qui est honnête naît de l'une de ces quatre parties » (Cicéron, *De officiis*, I, 15 ; PROIEL 86068). *omne* : `ISRole=Top|ISMarker[Top]=Dislocation`. Le thème est repris par *id*.
- *bonum uero semen, hii sunt filii regni* « La bonne semence, ce sont les fils du Royaume » (Vulgate, Matthieu 13, 38 ; PROIEL 13477). *semen* : `ISRole=Top|ISMarker[Top]=Dislocation`.

**2. Particules focalisantes** (`ISMarker[Foc]=Morph`). Déductible de `advmod:emph` (FOC-1, FOC-3) et de *ne… quidem* (NEG-4), car la particule dépend du mot qu'elle met en relief.

- *uel Priamo miseranda manus* « une troupe digne de pitié, même pour Priam » (Virgile, *Énéide*, XI, 259). *Priamo* : `ISRole=Foc` ; *uel* : `ISMarker[Foc]=Morph`.
- *ne ferrum quidem superest* « même le fer n'abonde pas » (Tacite, *Germanie*, 6 ; CIRCSE Latin_Tacitus_Ger_prose-28). *ferrum* : `ISRole=Foc` ; *ne* et *quidem* : `ISMarker[Foc]=Morph`. Le marqueur est discontinu : la proposition ne dit pas s'il faut le noter sur les deux tokens.

**3. Topique contrastif** (`ISRole=CTop`). Non déductible : *quidem* seul dépend du prédicat en `discourse` (FOC-4), et non du mot qu'il marque.

- *et illi quidem ibant gaudentes a conspectu concilii* « Eux, de leur côté, quittaient le Sanhédrin pleins de joie » (Vulgate, Actes 5, 41 ; PROIEL 23688). *quidem* traduit ici le grec *μέν*. *illi* : `ISRole=CTop` ; *quidem* : `ISMarker[CTop]=Morph`.

**4. Focus d'une question : *-ne*** (`ISMarker[Foc]=Morph`). Non déductible : *-ne* dépend du prédicat (INT-2), quel que soit le mot auquel il est attaché.

- *mene incepto desistere uictam ?* « Moi, renoncer vaincue à mon entreprise ? » (Virgile, *Énéide*, I, 37). *-ne* est attaché à *me*, sur lequel porte l'indignation de Junon. *me* : `ISRole=Foc` ; *ne* : `ISMarker[Foc]=Morph`. Si *-ne* était attaché au verbe, l'arbre serait le même : seule la couche ferait la différence.

**5. Déclencheurs lexicaux : interrogatifs et *ipse*.** Certains mots marquent le focus par eux-mêmes ; le rôle et le marqueur sont alors portés par le même token. Les auteurs prévoient de traiter ces cas plus tard. Ils seraient déductibles du lemme pour les interrogatifs, mais pas pour *ipse*, qui n'est pas toujours contrastif.

- *quo usque tandem abutere, Catilina, patientia nostra ?* « Jusqu'à quand enfin, Catilina, abuseras-tu de notre patience ? » (Cicéron, *Catilinaires*, I, 1 ; Perseus). *quo usque* porte le focus de la question, et *tandem* le renforce.
- *quis potest dimittere peccata nisi solus Deus ?* « Qui peut remettre les péchés, sinon Dieu seul ? » (Vulgate, Luc 5, 21 ; PROIEL 16618). *quis* : `ISRole=Foc`.
- *qui misit me Pater, ipse testimonium perhibuit de me* « Le Père qui m'a envoyé, lui-même a rendu témoignage de moi » (Vulgate, Jean 5, 37 ; PROIEL 18749). *ipse* : `ISRole=CFoc|ISMarker[CFoc]=Morph`.

**6. Constructions** (`ISMarker[Top]=Construction`). L'attraction inverse sans reprise n'est pas déductible, car elle n'a pas de relation propre.

- Attraction inverse. *urbem quam statuo, uestra est* « La ville que je fonde est vôtre » (Virgile, *Énéide*, I, 573). Le nom passe à l'accusatif de la relative et se place en tête comme topique. *urbem* : `ISRole=Top|ISMarker[Top]=Construction`.
- Attraction inverse avec reprise. *lapidem quem reprobauerunt aedificantes, hic factus est in caput anguli* « La pierre qu'ont rejetée les bâtisseurs, c'est elle qui est devenue la pierre d'angle » (Vulgate, Matthieu 21, 42 ; PROIEL 14063). La reprise par *hic* rend le cas déductible de `dislocated`.
- Relative antéposée reprise. *qui autem perseuerauerit in finem, hic saluus erit* « Celui qui aura persévéré jusqu'à la fin, celui-là sera sauvé » (Vulgate, Matthieu 10, 22 ; PROIEL 13230). PROIEL la met en `dislocated`, la norme non (EX-3). C'est la question ouverte n° 4.

Aucune clivée (*is est qui…* à valeur de focus) n'a été relevée dans les treebanks latins. La valeur `Cleft` resterait donc sans emploi.

**7. Ce qui ne serait pas annoté.** Dans ces phrases, seule la place des mots marque le relief. La proposition, comme ORD-1, ne les annote pas.

- *fuimus Troes, fuit Ilium* « Nous avons été Troyens, Ilion a été » (Virgile, *Énéide*, II, 325). Les verbes placés en tête portent un focus de vérité : c'est fini.
- *Horum omnium fortissimi sunt Belgae* « De tous ceux-là, les plus braves sont les Belges » (César, *Guerre des Gaules*, I, 1 ; PROIEL). Le prédicat est placé en tête.

### Conditions d'adoption

- La proposition UD doit aboutir à des guides fixés et être appliquée à au moins un treebank publié.
- La couche resterait optionnelle et limitée à MISC. Aucune règle actuelle ne changerait, et un arbre sans cette couche resterait conforme.
- Chaque valeur adoptée devrait venir d'une règle déjà écrite (EX-1, FOC-1) ou d'une nouvelle règle fondée sur Pinkster, comme les autres fiches.
- Le banc d'essai devrait vérifier que la couche est cohérente avec les relations : pas de `ISMarker[Foc]=Morph` sans `advmod:emph`, par exemple.

## Statut informationnel des référents

Le schéma de PROIEL note, pour chaque groupe nominal, si son référent est ancien, accessible ou nouveau dans le discours, et à quel antécédent il renvoie. C'est une autre dimension que le thème et le focus, qui suppose une annotation de la coréférence. Le format CorefUD, qui place les entités dans MISC (`Entity=…`), permettrait de l'ajouter sans toucher à l'arbre. Cette piste n'est pas étudiée pour l'instant.

## Sources

- Mus, N., Dyer, A., Corbetta, C. et Kahane, S. (2026). [Bringing Information Structure to Universal Dependencies](https://aclanthology.org/2026.udw-1.20/). *UDW 2026*, 229-241.
- [Annotation on the tectogrammatical layer in the Prague Dependency Treebank](https://ufal.mff.cuni.cz/pdt2.0/doc/manuals/en/t-layer/html/index.html) (attribut `tfa`).
- Dipper, S., Götze, M. et Skopeteas, S. (éd.) (2007). [Information Structure in Cross-Linguistic Corpora](https://publishup.uni-potsdam.de/files/2036/Kapitel6_07.pdf). *Interdisciplinary Studies on Information Structure* 7.
- De Kuthy, K., Reiter, N. et Riester, A. (2018). [QUD-Based Annotation of Discourse Structure and Information Structure](https://aclanthology.org/L18-1304.pdf). *LREC 2018*.
- Haug, D., Eckhoff, H. et Welo, E. (2014). [The theoretical foundations of givenness annotation](https://www.benjamins.com/catalog/la.213.02hau). Dans Bech et Eide (éd.), *Information Structure and Syntactic Change in Germanic and Romance Languages*, 17-52. Voir aussi les [guides d'annotation de PROIEL](https://dev.syntacticus.org/proiel-givenness-annotation-v1.pdf).
- Devine, A. M. et Stephens, L. D. (2006). *Latin Word Order: Structured Meaning and Information*. Oxford University Press.
- Spevak, O. (2010). *Constituent Order in Classical Latin Prose*. Benjamins.
- Panhuis, D. (1982). *The Communicative Perspective in the Sentence: A Study of Latin Word Order*. Benjamins.
