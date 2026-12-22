# Copule : *sum*

*Gallia est omnis diuisa*, *uita breuis est*, *Caesar consul erat* : le verbe *sum* relie un sujet à un attribut (adjectif, nom, pronom, groupe prépositionnel, adverbe). Il sert aussi d'auxiliaire (*amatus est*, *delenda est*) et peut avoir un sens plein (*est deus*, « Dieu existe »). La question est de savoir qui est la tête de la proposition copulative : le verbe ou l'attribut.

## Règle

!!! abstract "Norme"
    **COP-1.** *sum* (UPOS `AUX`, lemme *sum*) est `cop` dès qu'il a un prédicat et qu'il n'est pas auxiliaire (COP-3). Le prédicat est la tête de la proposition. Il porte le sujet (`nsubj`), la négation, les circonstants et la relation de la proposition dans la phrase. Peuvent être prédicat :

    - un nom ou un pronom au nominatif (*Caesar consul erat*) ;
    - un adjectif, un participe adjectival, un quantificateur ou un numéral ;
    - un génitif de qualité ou d'appartenance (*haec sunt ingenii*) ;
    - un datif prédicatif (*cordi est*) ;
    - un ablatif de qualité (*tam firmo pectore est*) ;
    - un adverbe d'état (*ita est*, *palam est*) ou de manière (*bene est*) ;
    - un complément de lieu (*Romae est*, *in conuiuio fuit*) ;
    - un datif de possession (*est mihi liber* : *mihi* tête, *liber* `nsubj`) ;
    - une proposition (*hoc est quod uolo*, *uiuere est cogitare* : COP-2).

    **Plusieurs candidats.** Une proposition n'a qu'un prédicat. Si plusieurs constituants de la liste sont présents, le premier dans l'ordre suivant est le prédicat, et les autres en dépendent :

    1. un attribut : nom ou pronom au nominatif, adjectif, participe adjectival, quantificateur, numéral, génitif, datif prédicatif, ablatif de qualité, ou adverbe d'état (*ita*, *sic*, *palam*, *clam*, *frustra*, *impune*, *praesto*). Un lieu est alors circonstant de l'attribut, en `obl:lmod` ([LT-1](loca-tempora.md#regle)) : *Caesar Romae consul erat* : *consul* tête, *Romae* `obl:lmod` de *consul*. Un datif exigé par l'adjectif en dépend en `obl:arg` ([OBQ-4](obliqui.md#regle)) : *mihi carus est* : *carus* tête ;
    2. sinon, un lieu. Un adverbe de comportement (*comiter*, *iucunde*, *libenter*) en dépend en `advmod` : *in conuiuio comiter fuit* : *conuiuio* tête ;
    3. sinon, un datif de possession. Un adjectif ou un ablatif de qualité qui qualifie le sujet en est l'épithète : *Samia mihi mater fuit* « j'avais une mère samienne » : *mihi* tête, *mater* `nsubj`, *Samia* `amod` de *mater* ;
    4. sinon, un adverbe de manière (*bene est*).

    Un datif de possession qui n'est pas prédicat est `obl` du prédicat ([OBQ-3](obliqui.md#regle)). Un candidat qui dépend d'un autre n'est pas prédicat : génitif ou ablatif complément d'un nom (*uir magni ingenii est* : *uir* tête), datif exigé par un adjectif. Entre un adjectif (ou un participe adjectival) et un nom accordés, l'adjectif est le prédicat. Un pronom interrogatif est toujours le prédicat (*quis est hic ?*, *qui sunt fratres mei ?* : *quis*, *qui* têtes, [DET-3](determinans.md#regle)). Entre deux autres termes au nominatif, le sujet est celui qui est défini (nom propre, pronom, nom accompagné d'un déterminant) ; à défaut, le premier des deux est le prédicat (comme en [SV](sine-verbo.md#regle), test 2).

    **COP-2.** Les deux cas limites.

    - **Aucun prédicat.** *sum* est alors tête (toujours `AUX`) : emploi existentiel (*fuit olim senex*, *est deus*, *sunt qui dicant*). Un circonstant de temps (*olim*) ne compte pas comme prédicat. C'est le seul cas où *sum* est tête.
    - **Le prédicat est une proposition.** Son propre prédicat est la tête de l'ensemble, comme pour tout attribut (COP-1). Il peut avoir déjà un sujet et une copule. Le sujet de *sum* est donc `nsubj:outer` (`csubj:outer` si c'est une proposition), et *sum* est `cop:outer`, qu'il y ait ou non un sujet interne. *hoc est quod uolo* : *uolo* tête, *hoc* `nsubj:outer`, *est* `cop:outer`, *quod* `obj`. *uiuere est cogitare* : *cogitare* tête, *uiuere* `csubj:outer`. Entre deux infinitifs, le premier est le sujet.

    **COP-3.** *sum* auxiliaire. Il est `aux:pass` au parfait passif (*laudatus est*) et dans la périphrase obligative (*delenda est*). Il est `aux` au parfait des déponents (*locutus est*) et au futur périphrastique (*facturus est*). La forme verbale est la tête. COP-3 l'emporte sur COP-1 : quand *sum* est auxiliaire, un lieu, un ablatif ou un datif dépend de la forme verbale et n'est pas prédicat (*Romae occisus est* : *occisus* tête, *Romae* dépendant d'*occisus*).

    **COP-4.** Seul *sum* est copule. *fio*, *uideor*, *maneo*, *euado*, *nascor*, *appellor* et *dicor* sont des verbes pleins : ils sont têtes, et leur attribut est `xcomp`.

    **COP-5.** Nom propre avec *nomen est* (*nomen mihi est Phronesium*, *cui Veterum nomen est*) : le nom donné est le prédicat, donc la tête, qu'il s'accorde avec *nomen* (nominatif), avec la personne (datif) ou qu'il soit au génitif. *nomen* est son `nsubj`, la personne au datif son `obl` ([OBQ-3](obliqui.md#regle)). Cette règle l'emporte sur l'ordre de COP-1, qui ferait du nom propre le sujet. Avec *nomen do*, *indo*, *impono* (*Gelasimo nomen mi indidit*), *nomen* est `obj`, la personne `obl:arg`, et le nom donné est `xcomp` du verbe, à quelque cas qu'il soit ([OC-6](complementum-obiecti.md#regle)) ; au passif, *nomen* est `nsubj:pass`.

    **COP-6.** Phrases clivées : *sum* relie un terme et une proposition. Le terme décide.

    - Terme défini (*Charilaus fuit qui uenit*, *hoc est quod* « voilà pourquoi ») : il est le sujet (COP-1), et la relative est le prédicat (COP-2). *uenit* est la tête, *Charilaus* `nsubj:outer`, *fuit* `cop:outer`.
    - Terme interrogatif (*quis est qui reuocat ?*, *quid est quod*, *quid est cur* « pourquoi donc »), nom sans déterminant, adjectif, adverbe ou groupe circonstanciel (*non temere est quod coruos cantat*, *iam diu est cum…*, *tertius dies est quod…*, *inde est quod*) : il est le prédicat (COP-1), donc la tête, et *est* est `cop`. La proposition est son sujet : `csubj:relcl` si c'est une relative ([REL-2](relativa.md#regle)), `csubj` si un subordonnant l'introduit, en `mark` ([CN-4](complementa.md#regle)).
    - Terme dont la relative dit seulement de quelle sorte il est (*nemo est qui nesciat*, *nihil est quod timeas*, subjonctif) : ce n'est pas une phrase clivée. *est* est existentiel, donc tête (COP-2), et la relative est `acl:relcl` du pronom ([REL-1](relativa.md#regle)).

    Dans *hoc est quod* et *quid est quod* causals, *quod* est un accusatif adverbial du relatif, `obl` dans sa proposition ; *cur* y est `advmod`.

    **COP-7.** *sum* + participe. Si le participe est `ADJ` selon [PTC-5](participium.md#regle) (*sapiens est*, *patiens est*, *doctus est*, *paratus est*), *sum* est `cop` (COP-1). S'il est `VERB`, la suite est une seule expression verbale : le participe est la tête, et *sum* est `aux` au participe présent (*bibentes sunt*, *erat docens*), `aux:pass` ou `aux` au participe parfait (COP-3). Au parfait passif, *sum* reste `aux:pass` à tous ses temps (*laudatus fui*, *deletum fuisse*), y compris à l'infinitif *fore* (*dices deceptum fore*).

**Tests.**

1. Un participe avec *sum* : sa catégorie décide, et elle suit la même procédure que sans *sum* ([PTC-5](participium.md#regle), [LD-4](../lemmatisatio/subordinata.md#4-regles)). S'il est `VERB`, *sum* est auxiliaire (COP-3) : c'est toujours le cas d'un participe futur, d'un adjectif verbal, d'un déponent, ou d'un participe qui a un agent avec *ab* (*urbs a Gallis capta est*, *cras profecturus est*, *porta a seruo aperta est*). S'il est `ADJ`, *sum* est copule (COP-1) : *doctus est* « il est savant », *porta aperta est* « la porte est ouverte », *notum est*.
2. Un ablatif ou un groupe prépositionnel avec *sum* non auxiliaire est prédicat (COP-1), sauf si un candidat de rang supérieur est présent : il en est alors circonstant (*Caesar Romae consul erat*). Il n'est circonstant de *sum* existentiel que s'il répond à « quand ? » ou « pourquoi ? ».
3. Dans une infinitive (*Orestem se esse*), les mêmes règles s'appliquent : *Orestem* est tête, *se* `nsubj`, *esse* `cop`.
4. Un datif et un adjectif avec *sum* : si l'adjectif exige le datif (*carus*, *similis*, *utilis*, *amicus*), l'adjectif est prédicat (rang 1). Sinon, si la phrase se rend par *habeo* avec l'adjectif épithète (*Samia mihi mater fuit* ⇒ *Samiam matrem habui*), c'est un datif de possession (rang 3). Dans le doute, l'adjectif est prédicat.

**Fondements.** Pinkster (*Oxford Latin Syntax* I, § 4.91–4.97) distingue la copule, qui a pour arguments un sujet et un attribut (§ 4.92 ; liste des catégories qui peuvent être attribut au tableau 9.6, § 9.21), l'auxiliaire, qui couvre le parfait passif, le parfait des déponents, le futur périphrastique et la périphrase obligative (§ 4.93), *sum* existentiel (§ 4.94), *sum* avec un adverbe (§ 4.95), et les verbes copulatifs *fio* et *maneo* (§ 4.97). Il traite à part *sum* avec un lieu (§ 4.42) et *sum* avec un datif de possession (§ 4.26). UD impose que l'attribut soit la tête et que *sum* soit son dépendant `cop`. Il réserve `cop` à une seule copule par langue. Pour le lieu et le datif, la norme ne suit pas la distinction de sens de Pinkster, pour deux raisons. Les treebanks y mettent *sum* en `cop` dans leur grande majorité (lieu : ITTB 1 926 contre 183, PROIEL 410 contre 75, CIRCSE 10 contre 0, UDante 50 contre 0). Surtout, une proposition doit avoir le même arbre avec ou sans *sum* écrit (voir [Proposition sans verbe](sine-verbo.md)).

L'ordre des candidats suit l'analyse de Pinkster. Ces emplois de *sum* sont distincts (§ 4.92, fin), et une proposition n'en réalise qu'un : quand deux candidats sont présents, l'un est argument, l'autre circonstant.

- **Rang 1 avant rang 2.** Le lieu ne figure pas parmi les attributs du tableau 9.6 (§ 9.21), et un circonstant de lieu peut accompagner tout type de procès (§ 10.3). Pinkster range ainsi *Is apud scortum corruptelae est liberis* (Plaute, *As.* 867) parmi les datifs prédicatifs attributs (§ 9.34) : *apud scortum* y est circonstant. Les adverbes d'état (*ita*, *sic*, *palam*, *frustra*, *impune*, *praesto*) sont de vrais attributs (§ 9.36).
- **Rang 2 avant les adverbes de comportement.** Dans *cum in conuiuio comiter et iucunde fuisses* (Cic. *Deiot.* 19), *sum* signifie « être quelque part » à cause d'*in conuiuio* (§ 4.95). Les adverbes tirés d'adjectifs qui décrivent un comportement y sont des circonstants de manière (§ 9.36).
- **Rang 3 et test 4.** Pinkster range *Samia mihi mater fuit* (Térence, *Eun.* 106) et *sunt mihi bis septem praestanti corpore Nymphae* (Virgile, *Én.* 1.71) parmi les datifs de possession (§ 4.26) : l'adjectif et l'ablatif de qualité y qualifient le sujet. Il rapproche cette construction de *habeo* (§ 4.26), d'où le test.
- **Complément de l'attribut.** La valence de l'ensemble formé par *sum* et l'attribut est celle de l'attribut (§ 4.92 : *dignus* avec l'ablatif). Le complément d'un adjectif en dépend donc.

Pour un adverbe seul, Pinkster hésite : il fait de *bene fui* un emploi de *sum* à deux arguments (§ 4.95), mais tient plusieurs adverbes de ce type pour des circonstants de manière (§ 9.36). La norme garde l'adverbe prédicat quand il est seul (rang 4).

COP-5 suit l'appendice du § 13.18 (I), qui donne les trois accords du nom avec *nomen est* et *nomen do* : le nom dit ce qu'est le *nomen*, c'est donc lui l'attribut. COP-6 suit II, § 22.12 (*Charilaus fuit qui…*, Liv. 8.25.10 ; *non temere est quod*, Pl. *Aul.* 624) et, pour *hoc est quod* et *quid est cur*, II, § 15.14 et 18.39. Pour l'attribut propositionnel (COP-2), UD demande que le prédicat de la proposition soit la tête et que le sujet et la copule du niveau supérieur portent le sous-type `:outer`. La page latine d'UD définit `cop:outer`. La norme y gagne un principe sans exception : *sum* n'est jamais tête quand il a un attribut. L'interrogatif attribut est déjà la règle de DET-3, et c'est l'usage des treebanks (*quis est*, *quid est* : interrogatif tête 85 fois sur 93 dans ITTB, 11 sur 13 dans UDante, 36 sur 69 dans PROIEL). *fore* avec le participe parfait est décrit en I, § 7.75 (Pl. *St.* 610). COP-7 suit I, § 7.79 : *sum* et le participe présent y forment une expression verbale complexe ; les treebanks médiévaux (ITTB, LLCT) y notent `aux`.

**Écarts avec Pinkster.** Deux analyses s'écartent sciemment de Pinkster : *sum* avec un lieu ou un datif de possession reste `cop` (COP-1), et *fio* avec un participe parfait n'est pas auxiliaire (COP-4). Les raisons sont résumées dans la page [Règles](../regulae.md#ecarts-avec-pinkster).

**Par rapport à adnotationes-latinae.** La norme est la même pour l'essentiel. La présente fiche précise le test du participe (depuis le 22 décembre 2026, celui de LD-4, avec ou sans *sum*), la liste des prédicats et leur ordre quand il y en a plusieurs. Elle règle aussi l'attribut propositionnel et les phrases clivées (COP-2, COP-6), que la norme ne traite pas : avant le 22 décembre 2026, *sum* y était tête, avec la relative en `xcomp:relcl`.

## En bref

| Norme | Tête de *Caesar consul erat* | *sum* | Attribut | Périphrase *delenda est* |
|---|---|---|---|---|
| UD (tous les treebanks) | l'attribut *consul* | `cop` | tête (porte `nsubj`) | voir ci-dessous |
| [CIRCSE](../normes/circse.md), [Perseus](../normes/perseus.md), [ITTB](../normes/ittb.md), [UDante](../normes/udante.md) | attribut | `cop` | tête | adjectif verbal tête, *sum* `aux:pass` |
| [PROIEL (UD)](../normes/proiel-ud.md) | attribut | `cop` | tête | adjectif verbal tête, *sum* **`cop`** |
| [LDT](../normes/ldt.md), [IT-TB](../normes/it-tb.md) | ***sum*** (`PRED`) | tête | `PNOM` | *sum* tête, adjectif verbal `PNOM` (mesuré dans le LDT 2.1) |
| [PROIEL](../normes/proiel.md) | ***sum*** (`pred`) | tête | `xobj`, avec une arête secondaire `xsub` vers le sujet | *sum* tête, adjectif verbal `xobj` |
| [adnotationes-latinae](../normes/adnotationes.md) | attribut | `cop` | tête | adjectif verbal tête, *sum* `aux:pass` |

UD renverse donc l'analyse des formats d'origine : là où le LDT et PROIEL font de *sum* le prédicat, UD le traite comme un mot grammatical qui dépend de l'attribut. Ce choix, commun à toutes les langues UD, aligne le latin sur les langues sans copule exprimée (*omnia praeclara rara*) : la proposition sans *sum* a la même tête que la proposition copulative. Voir la fiche [Proposition sans verbe](sine-verbo.md).

### Ce qui varie entre les treebanks UD

- **Seul *sum* est copule.** Les verbes d'état (*fio*, *uideor*, *maneo*, *appellor*) sont des verbes pleins, et leur attribut est `xcomp`. Aucun treebank n'emploie `cop` pour un autre verbe que *sum*.
- **Périphrase obligative** (*delenda est*, *seruandum est*) : *sum* est `aux:pass` partout, sauf dans PROIEL, où il reste `cop`. LLCT n'en a presque pas d'occurrences.
- **Auxiliaire `aux`** : PROIEL le donne au parfait des déponents (*polliciti sunt*) et au participe futur (*facturus est*) ; ITTB et LLCT surtout à la périphrase *sum* + participe présent du latin tardif et médiéval (*est habens*).
- ***sum* tête** : quand rien ne peut être attribut (*est deus*, *sunt qui dicant*), *sum* est la tête de sa proposition. C'est le cas de 10 à 20 % des occurrences dans PROIEL, ITTB et LLCT, beaucoup moins dans CIRCSE et Perseus.
- **Attribut propositionnel** (*hoc est quod uolo*) : quatre treebanks font du prédicat de la proposition la tête, avec `nsubj:outer` (ITTB 163, PROIEL 85, UDante 34, Perseus 2) et `cop:outer` (ITTB 47, UDante 36). Les autres cas sont annotés sans régularité.

## Fréquences

Analyse de chaque occurrence du lemme *sum* : relation de *sum*, ou « tête » quand il gouverne sa proposition.

--8<-- "copula-frequences.fr.md"

## Exemples

Les mots en couleur sont *sum* et sa tête.

--8<-- "copula-exemples.fr.md"
