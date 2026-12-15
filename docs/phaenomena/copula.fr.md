# Copule : *sum*

*Gallia est omnis diuisa*, *uita breuis est*, *Caesar consul erat* : le verbe *sum* relie un sujet à un attribut (adjectif, nom, pronom, groupe prépositionnel, adverbe). Il sert aussi d'auxiliaire (*amatus est*, *delenda est*) et peut avoir un sens plein (*est deus*, « Dieu existe »). La question est de savoir qui est la tête de la proposition copulative : le verbe ou l'attribut.

## Règle

!!! abstract "Norme"
    **COP-1.** *sum* (UPOS `AUX`, lemme *sum*) est `cop` dès qu'il a un prédicat. Le prédicat est la tête de la proposition. Il porte le sujet (`nsubj`), la négation, les circonstants et la relation de la proposition dans la phrase. Peuvent être prédicat :

    - un nom ou un pronom au nominatif (*Caesar consul erat*) ;
    - un adjectif, un participe adjectival, un quantificateur ou un numéral ;
    - un génitif de qualité ou d'appartenance (*haec sunt ingenii*) ;
    - un datif prédicatif (*cordi est*) ;
    - un ablatif de qualité (*tam firmo pectore est*) ;
    - un adverbe d'état ou de manière (*bene est*) ;
    - un complément de lieu (*Romae est*, *in conuiuio fuit*) ;
    - un datif de possession (*est mihi liber* : *mihi* tête, *liber* `nsubj`).

    **COP-2.** *sum* n'est tête (toujours `AUX`) que s'il n'a aucun prédicat : emploi existentiel (*fuit olim senex*, *est deus*, *sunt qui dicant*). Un circonstant de temps (*olim*) ne compte pas comme prédicat.

    **COP-3.** *sum* auxiliaire. Il est `aux:pass` au parfait passif (*laudatus est*) et dans la périphrase obligative (*delenda est*). Il est `aux` au parfait des déponents (*locutus est*) et au futur périphrastique (*facturus est*). La forme verbale est la tête.

    **COP-4.** Seul *sum* est copule. *fio*, *uideor*, *maneo*, *euado*, *nascor*, *appellor* et *dicor* sont des verbes pleins : ils sont têtes, et leur attribut est `xcomp`.

**Tests.**

1. Un participe parfait passif avec *sum* : il est verbal (COP-3) si on peut lui donner un agent ou un circonstant de temps propre à l'action (*urbs a Gallis capta est*). Sinon, il est adjectival (COP-1) : *doctus est* « il est savant ». Dans le doute, on applique COP-3.
2. Un ablatif ou un groupe prépositionnel avec *sum* est prédicat (COP-1). Il n'est circonstant de *sum* existentiel que s'il répond à « quand ? » ou « pourquoi ? ».
3. Dans une infinitive (*Orestem se esse*), les mêmes règles s'appliquent : *Orestem* est tête, *se* `nsubj`, *esse* `cop`.

**Fondements.** Pinkster (*Oxford Latin Syntax* I, § 4.91–4.97) distingue la copule, qui a pour arguments un sujet et un attribut (§ 4.92 ; liste des catégories qui peuvent être attribut au tableau 9.6, § 9.21), l'auxiliaire, qui couvre le parfait passif, le parfait des déponents, le futur périphrastique et la périphrase obligative (§ 4.93), *sum* existentiel (§ 4.94), *sum* avec un adverbe (§ 4.95), et les verbes copulatifs *fio* et *maneo* (§ 4.97). Il traite à part *sum* avec un lieu (§ 4.42) et *sum* avec un datif de possession (§ 4.26). UD impose que l'attribut soit la tête et que *sum* soit son dépendant `cop`. Il réserve `cop` à une seule copule par langue. Pour le lieu et le datif, la norme ne suit pas la distinction de sens de Pinkster, pour deux raisons. Les treebanks y mettent *sum* en `cop` dans leur grande majorité (lieu : ITTB 1 926 contre 183, PROIEL 410 contre 75, CIRCSE 10 contre 0, UDante 50 contre 0). Surtout, une proposition doit avoir le même arbre avec ou sans *sum* écrit (voir [Proposition sans verbe](sine-verbo.md)).

**Par rapport à adnotationes-latinae.** La norme est la même. Elle précise seulement le test du participe et la liste des prédicats.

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

## Fréquences

Analyse de chaque occurrence du lemme *sum* : relation de *sum*, ou « tête » quand il gouverne sa proposition.

--8<-- "copula-frequences.fr.md"

## Exemples

Les mots en couleur sont *sum* et sa tête.

--8<-- "copula-exemples.fr.md"
