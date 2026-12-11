# État de l'art

Cette page fait le point sur l'annotation syntaxique et le parsing en dépendances du latin, et en particulier sur les efforts faits pour converger vers une norme commune. Elle sert d'appui aux choix d'harmonisation du site. La synthèse est suivie d'une [annexe](#annexe-articles-resumes) qui résume chaque article cité. État des lectures : décembre 2026.

## Synthèse

### Trois traditions, puis UD

L'annotation syntaxique du latin naît entre 2006 et 2009 dans trois projets :

- le **LDT** (Perseus), sur des textes classiques, souvent poétiques ;
- l'**Index Thomisticus Treebank**, sur Thomas d'Aquin ;
- **PROIEL** (Oslo), sur les traductions anciennes du Nouveau Testament, avec des nœuds vides et des arêtes secondaires.

Les deux premiers adoptent dès 2007 des *Guidelines* communes, fondées sur la couche analytique de Prague et adaptées à la grammaire de Pinkster [[A1](#a1), [A2](#a2)]. C'est le premier effort vers une norme unique du latin. PROIEL suit sa propre voie et devient un standard pour toute une famille de langues indo-européennes anciennes [[A4](#a4), [A6](#a6)].

Universal Dependencies absorbe ensuite ces traditions par conversion. Perseus, PROIEL et ITTB sont convertis de leur format d'origine, LLCT d'un format de type Prague [[B1](#b1), [B2](#b2)]. Seuls UDante et CIRCSE sont annotés directement en UD [[B3](#b3), [B4](#b4)]. Six treebanks partagent donc les étiquettes UD sans partager la même norme.

### Ce qui rend le latin difficile à analyser

- **Ordre des mots** : les dépendances non projectives sont nombreuses, surtout en poésie [[D3](#d3)].
- **Ellipse et propositions sans verbe**, que les guides UD ne spécifient pas entièrement [[B1](#b1), [C4](#c4)].
- **Variation d'époque et de genre** : un modèle entraîné sur une variété du latin échoue sur une autre. Dès 2010, l'IT-TB et le LDT se révèlent inutilisables l'un pour l'autre, malgré leur manuel commun [[D1](#d1), [D3](#d3)].
- **Petits corpus et ponctuation hétérogène** : Perseus n'a que 18 000 mots d'entraînement, et les textes du LASLA (donc CIRCSE et les tests d'EvaLatin) n'ont pas de ponctuation [[F1](#f1), [F2](#f2)].

### Le parsing automatique

Dans le domaine des données d'entraînement, les scores sont élevés. Sur l'ITTB, le LAS passe d'environ 80 en 2010 [[D1](#d1)] à 86,5 en 2016 [[D3](#d3)], 89,4 en 2021 [[D4](#d4)] et 93,0 avec Latin BERT en 2022 [[E3](#e3)].

Hors de ce domaine, les scores s'effondrent. Avant l'harmonisation de 2023, un modèle UDPipe entraîné sur Perseus obtient 29,5 de LAS sur l'ITTB, et un modèle ITTB 33,3 sur Perseus [[C1](#c1)].

Les campagnes EvaLatin ont fait de ce problème leur objet, en évaluant sur un texte nouveau sans données d'entraînement fournies :

| Campagne | Poésie (LAS) | Prose (LAS) | Meilleur système |
|---|---|---|---|
| 2024, référence UDPipe-Perseus | 50,4 | 56,7 | |
| 2024, meilleur système | 75,8 | 77,4 | LatinPipe [[F2](#f2)] |
| 2026, référence UDPipe-CIRCSE / ITTB | 57,2 | 82,2 | |
| 2026, meilleurs systèmes | 72,9 | 84,4 | THIVLVC (poésie) [[F6](#f6)], Uppsala (prose) [[F7](#f7)] |

Les scores de 2026 comptent les sous-types. En 2026, la prose de Thomas est en partie dans le domaine de l'ITTB, puisqu'elle vient de la même source et de la même conversion [[F5](#f5)].

La trajectoire technique est la suivante :

1. analyseurs à transitions adaptés au latin, puis combinés (DeSR) [[D1](#d1), [D3](#d3)] ;
2. analyseurs neuronaux (UDPipe, Stanza) ;
3. plongements pré-entraînés (Latin BERT, LaBERTa) et entraînement sur plusieurs treebanks fusionnés [[E1](#e1)–[E4](#e4), [F2](#f2)] ;
4. depuis 2026, LLM qui corrigent une analyse en lisant les règles UD et des exemples [[F6](#f6)].

Dans ce dernier cas, la norme écrite devient une donnée d'entrée du système.

### L'harmonisation dans UD

**La reconversion de l'ITTB (2018)** visait déjà à le rapprocher des deux autres treebanks [[B1](#b1)].

**L'harmonisation de Gamba et Zeman (2023)**, intégrée à UD 2.13, est l'effort décisif [[C1](#c1), [C2](#c2)] :

- **modèle** : UDante, seul treebank alors annoté directement en UD, le plus récent, produit par l'équipe qui a écrit les directives latines ;
- **méthode** : des scripts Udapi propres à chaque treebank, plusieurs milliers d'interventions (copule, numéraux, `iobj`, DET et PART, comparatives, sous-types) ;
- **effet** : jusqu'à +18 points de LAS entre treebanks ;
- **limites reconnues** : la chute hors domaine demeure, et les sous-types ont été laissés de côté parce que l'évaluateur standard les ignore.

**Après 2023, l'harmonisation reste inachevée.**

- PROIEL reste le plus éloigné des directives. Sa version harmonisée circule à côté de l'officielle et fait gagner 3 points à LatinPipe [[F2](#f2)].
- EvaLatin agit comme une norme de fait : la référence est CIRCSE, et l'évaluateur de 2026 compte les sous-types. Les compter coûte de 2,5 à 3 points de LAS [[F5](#f5)].
- La qualité des données de référence plafonne les scores. Dans l'analyse de THIVLVC, deux annotateurs donnent raison au système dans un peu plus de la moitié des divergences tranchées, avec un accord modéré entre eux [[F6](#f6)].

### Le rapport à UD

**Ce qu'UD apporte** : un format commun, des outils, le transfert entre langues [[D5](#d5), [F7](#f7)] et des évaluations comparables.

**Ce qu'UD coûte :**

- **Conversions avec perte.** Les têtes fonctionnelles de Prague (prépositions, conjonctions, copule) doivent être inversées [[B1](#b1)]. Les arêtes secondaires et les nœuds vides de PROIEL n'ont pas d'équivalent en UD de base [[A5](#a5)].
- **Une norme qui bouge.** Les conversions anciennes dérivent : Perseus n'avait pas été mis à jour depuis 2017 [[C1](#c1)].
- **Des sous-types propres au latin** (`advcl:abs`, `obl:arg`…), indispensables mais ignorés par les mesures standard.

Le latin pousse aussi UD à évoluer : refonte proposée de `VerbForm` [[C3](#c3)], annotation de l'ellipse dans les dépendances enrichies [[C4](#c4)].

## Points d'appui pour l'harmonisation

| Principe | Appui |
|---|---|
| Prendre pour modèle une norme native UD, récente et documentée, plutôt qu'une conversion | Choix d'UDante par Gamba et Zeman [[C1](#c1)] ; de CIRCSE par EvaLatin [[F1](#f1), [F5](#f5)] |
| Traiter les sous-types comme partie de la norme | Laissés de côté en 2023 [[C1](#c1)], évalués depuis 2026 [[F5](#f5)] |
| Distinguer écart de convention et variation linguistique | Objectif déclaré de l'harmonisation de 2023 [[C1](#c1)] ; échec du transfert IT-TB ↔ LDT malgré un manuel commun [[D1](#d1)] |
| Écrire des règles explicites et motivées, pas seulement des étiquettes | Incohérences des données de référence relevées par THIVLVC [[F6](#f6)] ; règles UD utilisées comme entrée d'un LLM [[F6](#f6)] |
| Harmoniser aussi la morphologie et la tokenisation | Harmonisation morphologique [[C2](#c2)], [[C5](#c5)] ; découpage des enclitiques et des abréviations [[C1](#c1)] |
| Ne pas attendre de l'harmonisation qu'elle règle la portabilité | La chute entre genres persiste après 2023 [[C1](#c1)] ; écart poésie / prose en 2026 [[F5](#f5)] |

## Annexe : articles résumés

Chaque entrée indique ce qui a été lu : le texte intégral, ou seulement le résumé et les citations qu'en font d'autres articles. La rubrique « Pour l'harmonisation » dit ce que l'article apporte au travail de ce site.

### A. Normes d'origine

#### A1 {#a1}
**Bamman, D., Passarotti, M., Crane, G. et Raynaud, S. (2007).** *Guidelines for the Syntactic Annotation of Latin Treebanks*, v. 1.3. Tufts / Università Cattolica. <https://static.perseids.org/guidelines-syntactic-annotation-latin-1-3.pdf>
*Lecture : texte intégral (table et principes).*

Le manuel commun du LDT et de l'IT-TB. Il reprend la couche analytique du Prague Dependency Treebank et ses fonctions (PRED, SBJ, OBJ, ATR, ADV, ATV/AtvV, PNOM, OCOMP, COORD, APOS, Aux*, ExD), avec des écarts tirés de la grammaire de Pinkster. Il traite chaque fonction cas par cas (sujet à l'accusatif ou à l'ablatif, AcI, gérondif et adjectif verbal, objet indirect, agent du passif…). Il se présente comme préliminaire et veut servir aussi aux treebanks latins à venir.

*Pour l'harmonisation :* c'est la source des conventions du LDT, donc de Perseus. Plusieurs écarts de Perseus en UD s'expliquent par ces choix et par leur conversion.

#### A2 {#a2}
**Bamman, D., Passarotti, M., Busa, R. et Crane, G. (2008).** « The annotation guidelines of the Latin Dependency Treebank and Index Thomisticus Treebank: the treatment of some specific syntactic constructions in Latin ». *LREC 2008*. <https://aclanthology.org/L08-1446/>
*Lecture : texte intégral.*

Présente l'accord des deux projets sur une norme commune, en l'absence de toute norme antérieure pour le latin. Trois constructions illustrent l'adaptation du modèle de Prague au latin : l'ablatif absolu, l'AcI, le gérondif et l'adjectif verbal. Les auteurs donnent trois raisons à cette norme commune : contrôler mutuellement la cohérence, étudier la diachronie et entraîner des analyseurs.

*Pour l'harmonisation :* c'est le premier argument publié en faveur d'une norme unique du latin. Ses trois constructions restent les points sensibles des comparaisons actuelles (voir [Ablatif absolu](phaenomena/ablativus-absolutus.md), [AcI](phaenomena/accusativus-cum-infinitivo.md), [Gérondif](phaenomena/gerundium-gerundivum.md)).

#### A3 {#a3}
**Bamman, D. et Crane, G. (2011).** « The Ancient Greek and Latin Dependency Treebanks ». In *Language Technology for Cultural Heritage*, Springer, p. 79–98.
*Lecture : résumé et citations.*

Présente le développement et les usages des treebanks de Perseus pour le grec et le latin (annotation collaborative, emplois philologiques, lexiques de valence). C'est la référence habituelle de UD Perseus.

*Pour l'harmonisation :* c'est la référence à citer pour Perseus. Les conventions détaillées sont dans [A1](#a1).

#### A4 {#a4}
**Haug, D. et Jøhndal, M. (2008).** « Creating a Parallel Treebank of the Old Indo-European Bible Translations ». *LaTeCH 2008*, p. 27–34.
*Lecture : citations seulement.*

Fonde le treebank PROIEL : les traductions anciennes du Nouveau Testament (grec, latin, gotique, arménien, vieux slave) annotées en dépendances, alignées entre elles.

*Pour l'harmonisation :* c'est l'origine du schéma PROIEL, conçu pour comparer des langues et non pour suivre Prague. Cela explique son éloignement des autres treebanks latins.

#### A5 {#a5}
**Haug, D. (2012).** « From Dependency Structures to LFG Representations ». *LFG 2012*. <https://typo.uni-konstanz.de/lfg-proceedings/LFGprocCSLI/LFG2012/papers/lfg12haug.pdf>
*Lecture : texte intégral (résumé, conclusion).*

Convertit PROIEL en représentations LFG. La conversion vers les structures fonctionnelles n'est possible que parce que PROIEL enrichit les dépendances d'un partage de structure (arêtes secondaires). PROIEL a beaucoup de dépendances non projectives, que l'article traite de façon principielle dans les structures de constituants.

*Pour l'harmonisation :* l'article montre ce que PROIEL encode et qu'UD de base ne peut pas représenter. C'est l'information perdue à la conversion vers UD.

#### A6 {#a6}
**Eckhoff, H., Bech, K., Bouma, G., Eide, K., Haug, D., Haugen, O. E. et Jøhndal, M. (2018).** « The PROIEL treebank family: a standard for early attestations of Indo-European languages ». *Language Resources and Evaluation* 52, p. 29–65.
*Lecture : résumé.*

Décrit la famille de treebanks issue de PROIEL (latin, grec, gotique, vieux slave, etc.) et ses outils communs, et présente le schéma comme un standard pour les langues indo-européennes anciennes.

*Pour l'harmonisation :* PROIEL est une norme concurrente d'UD pour les langues anciennes, et non un simple format d'origine. L'harmoniser, c'est arbitrer entre deux standards.

#### A7 {#a7}
**Passarotti, M. (2019).** « The Project of the Index Thomisticus Treebank ». In M. Berti (dir.), *Digital Classical Philology*, De Gruyter.
*Lecture : citations seulement.*

La présentation de référence de l'IT-TB : corpus de Thomas d'Aquin, annotation dans le style de Prague, usages. C'est la référence habituelle de UD ITTB.

*Pour l'harmonisation :* c'est la référence à citer pour l'ITTB d'origine (voir [Index Thomisticus Treebank](normes/it-tb.md)).

### B. Conversion vers UD et treebanks natifs

#### B1 {#b1}
**Cecchini, F. M., Passarotti, M., Marongiu, P. et Zeman, D. (2018).** « Challenges in Converting the Index Thomisticus Treebank into Universal Dependencies ». *UDW 2018*, p. 27–36. <https://aclanthology.org/W18-6004/>
*Lecture : texte intégral.*

Décrit la nouvelle conversion de l'IT-TB vers UD (publiée en UD 2.3), faite pour corriger la première et pour harmoniser l'ITTB avec les deux autres treebanks latins de l'époque. Elle procède en deux phases, avec Treex et HamleDT :

- **harmonisation dans un format de Prague standard** : catégories, lemmes, noms verbaux, verbes à compléments. L'`Obj` de l'IT-TB pour le résultat, l'origine et le but devient `obl:arg` ;
- **conversion proprement dite** : traduction des fonctions en relations et inversion des têtes fonctionnelles (préposition, conjonction, copule).

L'ellipse est le cas le plus délicat. L'`ExD` de Prague ne dit pas quelle fonction avait chaque élément, et le script doit choisir la tête selon une hiérarchie (sujet > objet > oblique) reconstruite par la morphologie. Il échoue dans les coordinations elliptiques. Les auteurs introduisent aussi un sous-type pour l'apposition.

*Pour l'harmonisation :* c'est la source de plusieurs conventions de l'ITTB, dont `obl:arg` pour les obliques régis. L'article montre que la qualité d'une conversion dépend de l'information présente dans la source.

#### B2 {#b2}
**Cecchini, F. M., Korkiakangas, T. et Passarotti, M. (2020).** « A New Latin Treebank for Universal Dependencies: Charters between Ancient Latin and Romance Languages ». *LREC 2020*, p. 933–942. <https://aclanthology.org/2020.lrec-1.117/>
*Lecture : texte intégral (résumé, plan, conclusion).*

Présente UD Latin-LLCT, converti automatiquement du Late Latin Charter Treebank 2 (chartes toscanes, 774–897, style de Prague). La langue des chartes oblige à revoir plusieurs choix d'annotation : constructions de type apposition, auxiliaires des temps actifs, conjonctions nouvelles, anacoluthes, ellipses. Les auteurs annoncent des directives complètes pour le latin en UD, afin de rendre les treebanks existants et futurs plus cohérents. Le treebank entre dans UD à la version 2.6.

*Pour l'harmonisation :* le latin tardif et préroman met les catégories à l'épreuve (auxiliaires, conjonctions). L'article est à l'origine du projet de directives UD communes pour le latin.

#### B3 {#b3}
**Cecchini, F. M., Sprugnoli, R., Moretti, G. et Passarotti, M. (2020).** « UDante: First Steps Towards the Universal Dependencies Treebank of Dante's Latin Works ». *CLiC-it 2020*, p. 66–72. <https://aclanthology.org/2020.clicit-1.13/>
*Lecture : résumé et citations.*

Premier treebank latin annoté directement en UD, sur les œuvres latines de Dante. L'article décrit la conversion des fichiers TEI, la constitution d'un étalon, la formation de quatre annotateurs et la mesure de leur accord (LA, UAS, LAS).

*Pour l'harmonisation :* c'est le modèle retenu par Gamba et Zeman [[C1](#c1)], parce qu'il est natif et suit les directives les plus récentes. C'est donc la norme de référence implicite de l'harmonisation de 2023 (voir [UDante](normes/udante.md)).

#### B4 {#b4}
**UD_Latin-CIRCSE** (Iurescia, Gamba, Cecchini, Mambrini, Moretti, Passarotti, Ruffolo). Documentation du treebank, UD depuis la version 2.14. <https://universaldependencies.org/treebanks/la_circse>
*Lecture : documentation et données (UD 2.18).*

Tragédies de Sénèque et *Germanie* de Tacite. Lemmes et morphologie viennent du LASLA, la syntaxe est annotée à la main directement en UD. Aucun article ne lui est consacré. Il sert de référence aux campagnes EvaLatin [[F1](#f1), [F5](#f5)].

*Pour l'harmonisation :* c'est la norme native la plus récente et la plus riche en sous-types pour le latin classique, et le point de départ de la norme adnotationes-latinae (voir [CIRCSE](normes/circse.md)).

#### B5 {#b5}
**Fantoli, M. et de Lhoneux, M. (2022).** « Linguistic Annotation of Neo-Latin Mathematical Texts: a Pilot-Study to Improve the Automatic Parsing of the Archimedes Latinus ». *LT4HALA 2022*, p. 129–134. <https://aclanthology.org/2022.lt4hala-1.18/>
*Lecture : texte intégral (résumé, conclusion).*

Annote en UD la traduction latine des *Spirales* d'Archimède par Jacopo da San Cassiano (vers 1450) et entraîne un analyseur biaffine avec des plongements de treebank. Cette technique exploite les treebanks existants sans effacer les traits propres au texte. Les auteurs notent la difficulté d'adapter les directives existantes aux variétés non littéraires du latin.

*Pour l'harmonisation :* l'article montre que les directives latines restent pensées pour les textes littéraires. Les plongements de treebank sont une alternative à l'harmonisation pour entraîner sur des normes différentes.

### C. Harmonisation et propositions de norme

#### C1 {#c1}
**Gamba, F. et Zeman, D. (2023).** « Universalising Latin Universal Dependencies: a harmonisation of Latin treebanks in UD ». *UDW 2023*, p. 7–16. <https://aclanthology.org/2023.udw-1.2/>
*Lecture : texte intégral.*

L'article de référence sur l'harmonisation syntaxique des cinq treebanks UD latins de l'époque (ITTB, LLCT, Perseus, PROIEL, UDante).

- **Point de départ.** Les écarts de score entre treebanks viennent en partie de la variation du latin, en partie d'annotations divergentes. Il faut séparer les deux.
- **Modèle.** UDante 2.10 : natif, récent, produit par l'équipe des directives latines. Les auteurs alignent les règles d'annotation, pas la langue sur celle de Dante.
- **Méthode.** Des scripts Udapi propres à chaque treebank.
- **Interventions principales** :
  - tokenisation : *nobiscum* en mot multi-token, point d'abréviation séparé, *neque* rétabli dans Perseus ;
  - DET, PART et AUX ajoutés là où ils manquaient (surtout dans Perseus) ; *enim*, *igitur* en PART `discourse` ;
  - `expl:pass` remplacé ;
  - numéraux composés unifiés en `flat` ;
  - `iobj` remplacé par `obl:arg` ;
  - `dep` de PROIEL remplacé ;
  - `advmod` fautifs corrigés, y compris dans les dates ;
  - `cc` rattaché au second conjoint ;
  - copule inversée devant un groupe prépositionnel (2 843 cas dans l'ITTB) ;
  - comparatives en `advcl:cmp` ;
  - sous-types ajoutés : `:relcl`, `:abs`, `advmod:neg`, `:lmod`, `:tmod`.
- **Diagnostic.** Perseus, inchangé depuis 2017, et PROIEL sont les plus éloignés des directives.
- **Résultats.** Avec UDPipe, les modèles entraînés sur les données harmonisées progressent surtout sur Perseus et PROIEL : jusqu'à +18 points de LAS pour un modèle Perseus testé sur LLCT. Avec Stanza, les gains sont plus faibles.
- **Limites.** L'harmonisation ne supprime pas la chute d'un treebank à l'autre. Les sous-types ne sont pas unifiés, parce que l'évaluateur de CoNLL 2018 les ignore.

*Pour l'harmonisation :* c'est le texte fondateur, avec une méthode (un modèle natif, des scripts, des comptes d'interventions) et une liste de phénomènes à reprendre. Il laisse ouverts les sous-types et la frontière entre convention et variation.

#### C2 {#c2}
**Gamba, F. et Zeman, D. (2023).** « Latin Morphology through the Centuries: Ensuring Consistency for Better Language Processing ». *ALP 2023 (RANLP)*, p. 59–67. <https://aclanthology.org/2023.alp-1.7/>
*Lecture : texte intégral (plan, conclusion, tableaux).*

Prolonge l'harmonisation à la morphologie. Un bloc Udapi (`markFeatsBugs`) liste, pour chaque UPOS, les traits attendus et admis, et signale les traits manquants ou interdits. Des scripts les corrigent ensuite. L'exactitude morphologique croisée progresse nettement : un modèle PROIEL passe de 54,5 à 78,0 % sur les traits de l'ITTB. L'effet sur le parsing est en revanche sans tendance claire. Le flux de travail est réutilisable pour d'autres langues.

*Pour l'harmonisation :* l'article fournit un outil de contrôle des traits par catégorie et montre que l'harmonisation morphologique ne garantit pas un gain en syntaxe.

#### C3 {#c3}
**Cecchini, F. M. (2021).** « Formae reformandae: for a reorganisation of verb form annotation in Universal Dependencies illustrated by the specific case of Latin ». *UDW 2021*, p. 1–15. <https://aclanthology.org/2021.udw-1.1/>
*Lecture : texte intégral (résumé, section 6, conclusion).*

Analyse l'emploi du trait `VerbForm` dans les treebanks UD et propose une réorganisation universelle, avec le latin pour cas d'étude. Les formes non finies se répartissent en deux groupes morphologiques :

| Groupe | Formes | Valeur proposée |
|---|---|---|
| Formes adjectivales | participes, adjectif verbal, gérondif | `Part` (remplace `Ger` et `Gdv`) |
| Formes nominales | infinitif | `VNoun` |
| Formes nominales | supin | `Conv` (ou NOUN) |

Le temps ne s'applique pas aux formes non finies du latin (Pinkster). L'auteur suggère un trait terminologique pour retrouver les dénominations traditionnelles.

*Pour l'harmonisation :* l'article explique le partage actuel entre `VerbForm=Gdv` / `Ger` (CIRCSE, PROIEL) et `VerbForm=Part` + `Aspect=Prosp` (ITTB, LLCT, UDante, Perseus). C'est l'argument de fond pour choisir entre ces deux conventions (voir [Gérondif](phaenomena/gerundium-gerundivum.md), [Supin](phaenomena/supinum.md)).

#### C4 {#c4}
**Albertelli, L. S., Augello, L., Calvi, G., Clementelli, A., Iurescia, F. et Corbetta, C. (2025).** « Ellipsis in Enhanced Dependencies: A Case Study on Latin ». *CLiC-it 2025*, p. 12–20. <https://aclanthology.org/2025.clicit-1.3/>
*Lecture : texte intégral (résumé, introduction, conclusion).*

Annote à la main l'ellipse dans les dépendances enrichies de la *Germanie* (UD_Latin-CIRCSE, UD 2.15), en reconstruisant les éléments omis. Contrairement à la proposition sur laquelle il s'appuie, qui ne reconstruisait que l'ellipse du prédicat, le travail montre qu'il faut aussi traiter l'ellipse nominale. Il relève les points que les directives UD laissent sous-spécifiés. L'annotation doit entrer dans une prochaine version d'UD.

*Pour l'harmonisation :* c'est la seule norme publiée pour l'ellipse latine en dépendances enrichies, et elle vient de l'équipe de CIRCSE (voir [Ellipse](phaenomena/ellipsis.md), [Sans verbe](phaenomena/sine-verbo.md)).

#### C5 {#c5}
**Hudspeth, M., O'Connor, B. et Thompson, L. (2024).** « Latin Treebanks in Review: An Evaluation of Morphological Tagging Across Time ». arXiv:2408.06675. <https://arxiv.org/abs/2408.06675>
*Lecture : résumé et première moitié du texte.*

Évalue l'étiquetage morphologique sur les cinq treebanks UD et le LASLA (1,8 million de mots, sans syntaxe), en s'appuyant sur l'harmonisation de Gamba et Zeman. Les auteurs harmonisent en plus le LASLA et les traits *Degree*, *Tense* et *Mood*. Sur les 2 607 phrases présentes à la fois dans le LASLA et dans UD, l'accord sur *Degree* passe de 8,5 % à 69,5 %. Sur 100 erreurs examinées, la plupart viennent d'ambiguïtés sans contexte, et peu d'écarts d'annotation. LLCT (chartes) reste le domaine le plus difficile.

*Pour l'harmonisation :* l'article mesure ce qui reste de divergence morphologique après 2023, y compris avec le LASLA, d'où viennent les lemmes et traits de CIRCSE.

#### C6 {#c6}
**Passarotti, M. et al. (2020).** « Interlinking through Lemmas. The Lexical Collection of the LiLa Knowledge Base of Linguistic Resources for Latin ». *Studi e Saggi Linguistici* 58(1), p. 177–212.
*Lecture : citations seulement.*

Décrit la base de lemmes de LiLa, qui relie des ressources latines lemmatisées selon des critères différents grâce à des lemmes et hypolemmes pivots.

*Pour l'harmonisation :* c'est l'autre voie d'harmonisation, par liaison plutôt que par réannotation. Gamba et Zeman la citent comme l'effort majeur sur les lemmes (voir [LiLa](normes/lila.md)).

### D. Parsing avant les modèles pré-entraînés

#### D1 {#d1}
**Passarotti, M. et Dell'Orletta, F. (2010).** « Improvements in Parsing the Index Thomisticus Treebank. Revision, Combination and a Feature Model for Medieval Latin ». *LREC 2010*. <https://aclanthology.org/L10-1118/>
*Lecture : texte intégral (résumé, conclusion).*

Adapte l'analyseur DeSR au latin médiéval (jeu de traits ad hoc, révision, combinaison d'algorithmes) sur un IT-TB de 68 000 mots. Le LAS atteint environ 80 %, soit 9 points de mieux qu'avant. La conclusion rappelle un résultat de Passarotti et Ruffolo : bien que l'IT-TB et le LDT partagent un manuel, entraîner sur l'un pour analyser l'autre donne environ 13 % de LAS, et ajouter le LDT à l'entraînement n'apporte presque rien.

*Pour l'harmonisation :* c'est la preuve précoce qu'une norme commune ne suffit pas à rendre les données transférables. La variation linguistique compte autant que la convention.

#### D2 {#d2}
**Mambrini, F. et Passarotti, M. (2012).** « Will a Parser Overtake Achilles? First experiments on parsing the Ancient Greek Dependency Treebank ». *TLT 11*, Lisbonne.
*Lecture : résumé.*

Porte sur le grec ancien, mais avec le même schéma que le LDT. Avec MaltParser, les auteurs adaptent le modèle de traits à la syntaxe grecque et montrent l'effet de la diversité des auteurs et des genres sur les scores. Le titre renvoie à la non-projectivité du premier vers de l'*Iliade*.

*Pour l'harmonisation :* l'article documente le poids du genre et de la non-projectivité dans les langues classiques à ordre libre, valable aussi pour la poésie latine.

#### D3 {#d3}
**Ponti, E. M. et Passarotti, M. (2016).** « Differentia compositionem facit. A Slower-Paced and Reliable Parser for Latin ». *LREC 2016*. <https://aclanthology.org/L16-1108/>
*Lecture : texte intégral (résumé, conclusion).*

Compare six analyseurs sur l'IT-TB. Le meilleur est DeSR (perceptron multicouche, de droite à gauche, traits propres au latin médiéval). La combinaison de plusieurs analyseurs gagne 6,5 points de LAS sur l'état de l'art, et atteint environ 86,5 LAS / 91,0 UAS d'après les articles qui le citent. L'architecture se transporte au latin classique, mais pas le modèle : la distance d'époque et de style est trop grande. L'article rappelle que l'ordre libre du latin multiplie les dépendances non projectives.

*Pour l'harmonisation :* c'est la référence pour la non-portabilité entre latin médiéval et classique, citée par la reconversion de l'ITTB [[B1](#b1)].

#### D4 {#d4}
**Gamba, F., Passarotti, M. et Ruffolo, P. (2021).** « More Data and New Tools. Advances in Parsing the Index Thomisticus Treebank ». *CHR 2021*, CEUR 2989, p. 108–122. <https://ceur-ws.org/Vol-2989/long_paper20.pdf>
*Lecture : texte intégral (résumé, conclusion, résultats).*

Refait les expériences de 2016 sur un IT-TB plus grand, puis teste deux analyseurs neuronaux de CoNLL 2018 (ICS-PAS, TurkuNLP). Ceux-ci restent en dessous du meilleur réglage de DeSR. La combinaison de DeSR et des deux analyseurs neuronaux atteint 89,44 LAS / 92,85 UAS, le meilleur score alors publié pour le latin.

*Pour l'harmonisation :* c'est l'état de l'art dans le domaine juste avant les modèles pré-entraînés. Le plafond est d'environ 89 LAS sur une norme homogène.

#### D5 {#d5}
**Karamolegkou, A. et Stymne, S. (2021).** « Investigation of Transfer Languages for Parsing Latin: Italic Branch vs. Hellenic Branch ». *NoDaLiDa 2021*, p. 315–320. <https://aclanthology.org/2021.nodalida-main.32/>
*Lecture : texte intégral (résumé, conclusion).*

Avec peu de données latines (250 ou 500 phrases), le grec ancien aide davantage que les langues italiques, sans doute par proximité syntaxique. Les meilleurs résultats viennent de treebanks grecs du même projet d'annotation que le latin, mais l'entraînement entre projets reste compétitif. Augmenter les données latines aide plus qu'augmenter celles de la langue de transfert.

*Pour l'harmonisation :* le partage d'une norme d'annotation (PROIEL, Perseus) se voit dans les scores de transfert, mais pèse moins que la proximité des langues.

### E. Modèles pré-entraînés et entraînement sur plusieurs treebanks

#### E1 {#e1}
**Bamman, D. et Burns, P. J. (2020).** « Latin BERT: A Contextual Language Model for Classical Philology ». arXiv:2009.10053. <https://arxiv.org/abs/2009.10053>
*Lecture : résumé et extraits.*

Premier modèle BERT latin. Il améliore l'état de l'art de l'étiquetage morphosyntaxique sur les trois treebanks UD de l'époque et sert à d'autres tâches philologiques (désambiguïsation, mots manquants). Il ne traite pas lui-même le parsing.

*Pour l'harmonisation :* c'est la base des analyseurs de 2022 [[E3](#e3)]. Il n'apporte rien sur la norme elle-même.

#### E2 {#e2}
**Riemenschneider, F. et Frank, A. (2023).** « Exploring Large Language Models for Classical Philology ». *ACL 2023*, p. 15181–15199. <https://aclanthology.org/2023.acl-long.846/>
*Lecture : résumé et extraits.*

Crée des modèles RoBERTa et T5 pour le grec ancien, monolingues et multilingues avec latin et anglais. Les modèles latins de la même équipe (LaBERTa) sont utilisés par les participants d'EvaLatin [[F4](#f4)]. Les évaluations latines portent sur l'étiquetage et la lemmatisation d'EvaLatin 2022.

*Pour l'harmonisation :* l'article fournit les encodeurs disponibles, sans enjeu de norme.

#### E3 {#e3}
**Nehrdich, S. et Hellwig, O. (2022).** « Accurate Dependency Parsing and Tagging of Latin ». *LT4HALA 2022*, p. 20–25. <https://aclanthology.org/2022.lt4hala-1.3/>
*Lecture : introduction et résultats.*

Analyseur biaffine avec Latin BERT, traits morphologiques et caractères, évalué sur ITTB, PROIEL et Perseus.

| Treebank | LAS |
|---|---|
| ITTB | 93,0 |
| PROIEL | 86,3 |
| Perseus | 77,6 (80,2 avec les trois treebanks fusionnés) |

La fusion n'aide que le petit Perseus. L'article résume aussi l'historique du parsing latin : MST sur Perseus vers 54 LAS (Bamman et Crane 2008), puis DeSR.

*Pour l'harmonisation :* fusionner des treebanks non harmonisés profite surtout aux petits corpus. Les scores donnent le niveau atteint dans le domaine avant LatinPipe.

#### E4 {#e4}
**Kupari, H.-M., Henriksson, E., Laippala, V. et Kanerva, J. (2024).** « Improving Latin Dependency Parsing by Combining Treebanks and Predictions ». *NLP4DH 2024*, p. 216–228. <https://aclanthology.org/2024.nlp4dh-1.21/>
*Lecture : texte intégral (résumé, conclusion, tableaux).*

Entraîne Trankit, Stanza et un étiqueteur propre sur les cinq treebanks harmonisés, séparément et fusionnés, et teste aussi sur CIRCSE. Les gains de LAS sont nets pour les petits treebanks (+16,1 points pour UDante, +11,9 pour Perseus). Un vote par trait améliore la morphologie. Sur CIRCSE, les modèles UD plafonnent vers 84 % en UPOS et 57 % en traits, alors qu'un modèle entraîné sur le LASLA gagne 6,7 et 11,0 points. Les auteurs recommandent de régler d'abord la tokenisation des mots multi-tokens.

*Pour l'harmonisation :* l'article confirme l'intérêt des données harmonisées et fusionnées. Il montre surtout l'écart de convention entre les treebanks UD et le LASLA, donc CIRCSE, sur la morphologie.

### F. Campagnes EvaLatin et systèmes

#### F1 {#f1}
**Sprugnoli, R., Iurescia, F. et Passarotti, M. (2024).** « Overview of the EvaLatin 2024 Evaluation Campaign ». *LT4HALA 2024*, p. 190–197. <https://aclanthology.org/2024.lt4hala-1.21/>
*Lecture : texte intégral.*

Première tâche de parsing d'EvaLatin. Aucune donnée d'entraînement n'est fournie : il s'agit de choisir les bons treebanks.

- **Test** : *Hercule furieux* de Sénèque (7 711 mots, poésie) et *Germanie* de Tacite (5 669 mots, prose), tirés du LASLA, convertis en UD et annotés à la main, sans ponctuation.
- **Mesures** : LAS et CLAS, sans sous-types.
- **Référence** : UDPipe entraîné sur Perseus (50,4 / 56,7 LAS).
- **Résultats** : LatinPipe gagne (75,8 / 77,4), devant Behr et KU Leuven.

Les organisateurs nomment deux défis : la variété des styles d'annotation des treebanks et l'étendue chronologique et générique du latin. Ils retiennent trois stratégies : modèles pré-entraînés, ensembles de treebanks, harmonisation.

*Pour l'harmonisation :* les organisateurs reconnaissent eux-mêmes que la divergence des normes est l'un des deux obstacles principaux. Les données de test de 2024 sont la partie poésie et prose de CIRCSE.

#### F2 {#f2}
**Straka, M., Straková, J. et Gamba, F. (2024).** « ÚFAL LatinPipe at EvaLatin 2024: Morphosyntactic Analysis of Latin ». *LT4HALA 2024*. arXiv:2404.05839. <https://arxiv.org/abs/2404.05839>
*Lecture : texte intégral.*

Encodeur pré-entraîné ajusté, avec une tête d'attention pour le parsing et des têtes de classification pour la morphologie, en ensemble de sept réseaux. L'entraînement porte sur sept corpus : les cinq treebanks UD 2.13, le *De reparatione* de Sabellicus et l'Archimedes Latinus [[B5](#b5)]. Il utilise le PROIEL harmonisé par Gamba et Zeman.

L'ablation est le résultat le plus utile pour l'harmonisation (LAS sur le test EvaLatin) :

| Données d'entraînement | LAS |
|---|---|
| sans PROIEL | 66,2 |
| avec PROIEL d'origine | 72,3 |
| avec PROIEL harmonisé | 75,2 |
| ensemble final | 76,6 |

L'absence de ponctuation dans le test est traitée en ajoutant des points avant l'analyse.

*Pour l'harmonisation :* c'est la mesure la plus directe du gain apporté par l'harmonisation d'un treebank (+3 points), à architecture égale.

#### F3 {#f3}
**Behr, R. (2024).** « Behr at EvaLatin 2024: Latin Dependency Parsing Using Historical Sentence Embeddings ». *LT4HALA 2024*, p. 198–202. <https://aclanthology.org/2024.lt4hala-1.22/>
*Lecture : résumé.*

Ajoute à un analyseur biaffine, entraîné sur tous les treebanks UD, des plongements de phrase censés encoder l'époque du texte. Ils n'apportent aucun gain (68,3 / 69,7 LAS).

*Pour l'harmonisation :* modéliser l'époque ne compense pas les divergences de norme entre treebanks.

#### F4 {#f4}
**Mercelis, W. (2024).** « KU Leuven / Brepols-CTLO at EvaLatin 2024: Span Extraction Approaches for Latin Dependency Parsing ». *LT4HALA 2024*, p. 203–206. <https://aclanthology.org/2024.lt4hala-1.23/>
*Lecture : résumé.*

Traite le parsing comme une extraction d'empans, à la manière des questions-réponses, avec LaBERTa (59,0 / 67,3 LAS). Une seconde variante, au niveau des mots, échoue.

*Pour l'harmonisation :* l'article est surtout méthodologique, sans enjeu de norme.

#### F5 {#f5}
**Iurescia, F., Passarotti, M. et Sprugnoli, R. (2026).** « Overview of the Dependency Parsing Task at EvaLatin 2026 ». *LT4HALA 2026*, p. 211–218. <https://aclanthology.org/2026.lt4hala-1.19/>
*Lecture : texte intégral.*

- **Test** :
  - *Phéniciennes* de Sénèque (4 155 mots) : tirées du LASLA, pré-analysées par Stanza entraîné sur CIRCSE, puis revues par un expert ;
  - extrait de la *Somme théologique* (4 151 mots) : tiré de l'Index Thomisticus, annoté dans le style de Prague, puis converti.
- **Mesures** : nouvel évaluateur qui compte les sous-types ou non. Les sous-types coûtent de 2,5 à 3 points de LAS.
- **Références** : UDPipe-CIRCSE et UDPipe-ITTB (57,2 et 82,2 LAS).
- **Résultats** : THIVLVC gagne en poésie (72,9), UppsalaNLP en prose (84,4).
- **Analyse des erreurs** : `advcl` et `acl` sont les relations les plus mal analysées (F1 de 25 à 46 pour `advcl` en poésie). Pour le participe *studentes* de la préface de la *Somme*, chaque système propose une analyse différente.

*Pour l'harmonisation :* les sous-types deviennent partie de l'évaluation. La prose de test suit les conventions de l'ITTB, la poésie celles de CIRCSE. Une même campagne mêle donc deux normes.

#### F6 {#f6}
**Pommeret, L., Wagret, T. et Deret, J. (2026).** « THIVLVC: Retrieval Augmented Dependency Parsing for Latin ». *LT4HALA 2026*, p. 219–225. <https://aclanthology.org/2026.lt4hala-1.20/>
*Lecture : texte intégral.*

Une analyse UDPipe est corrigée (tête et relation) par un LLM qui reçoit les règles UD et cinq phrases de CIRCSE choisies par similarité de structure. Le système gagne 17 points de CLAS sur la référence en poésie (74,0) et 1,5 en prose (80,9).

L'analyse de 300 divergences avec la référence, jugées à l'aveugle par deux annotateurs, est la partie la plus utile pour l'harmonisation :

- le système l'emporte dans 89 des 167 cas tranchés à l'unanimité, la référence dans 78 ;
- l'accord entre annotateurs est modéré (κ de 0,32 à 0,49) ;
- la référence contient des incohérences : `obl` et `obl:arg` pour *pertineo ad*, *ex* tantôt `mark` tantôt `case`, *unde* `advmod:lmod` dans CIRCSE mais `advmod` dans EvaLatin.

*Pour l'harmonisation :* c'est la mesure de l'incertitude de la référence elle-même. Une part des « erreurs » relève de règles non écrites ou appliquées inégalement.

#### F7 {#f7}
**Stymne, S. (2026).** « UppsalaNLP at EvaLatin 2026: Multilingual parsing for Latin ». *LT4HALA 2026*, p. 429–436. <https://aclanthology.org/2026.lt4hala-1.44/>
*Lecture : texte intégral (résumé, introduction).*

MaChAmp entraîné sur huit treebanks latins (dont PROIEL harmonisé) et sur d'autres langues anciennes (grec, langues romanes médiévales). Les treebanks PROIEL des autres langues sont exclus parce que leur annotation est incohérente avec le latin. L'apport multilingue est faible, sauf en poésie. Le système arrive premier en prose et quatrième en poésie, ce qui appelle une adaptation au genre.

*Pour l'harmonisation :* la divergence de PROIEL conduit à exclure toute une famille de treebanks de l'entraînement.

#### F8 {#f8}
**Matsuda, H. et Asahara, M. (2026).** « Extending omnes flores for the EvaLatin 2026 Dependency Parsing Tasks ». *LT4HALA 2026*, p. 448–452. <https://aclanthology.org/2026.lt4hala-1.47/>
*Lecture : texte intégral (résumé, conclusion).*

Ajoute les six treebanks latins d'UD à un analyseur multilingue fondé sur un LLM. Fournir l'UPOS en entrée gagne 0,5 à 1 point de LAS en prose mais en perd 5 en poésie. Le système finit deuxième ex æquo en prose, cinquième ou sixième en poésie.

*Pour l'harmonisation :* l'UPOS de la poésie de test (conventions LASLA et CIRCSE) ne correspond pas à celui des treebanks d'entraînement. C'est un signe de plus que la morphologie n'est pas harmonisée.

### Références générales

- de Marneffe, M.-C., Manning, C. D., Nivre, J. et Zeman, D. (2021). « Universal Dependencies ». *Computational Linguistics* 47(2), p. 255–308.
- Documentation UD du latin : <https://universaldependencies.org/la/>
- Pinkster, H. (2015–2021). *The Oxford Latin Syntax*, 2 vol. Oxford University Press. La grammaire de référence des [règles](regulae.md) de ce site.
