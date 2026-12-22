# Souhaits, injonctions et voix moyenne

*utinam ille omnes copias eduxisset !*, *o si…*, *agedum, commoda matri manum*, *dic age*, *uelim scribas*, *fac uenias*, *caue facias*, *sis*, *lauor*, *uertitur*. Le latin marque le souhait et l'ordre par des particules (*utinam*), par des formes verbales figées en modulateurs (*age*, *sis*) et par des verbes de volonté construits avec un subjonctif sans subordonnant (*uelim scribas*, *fac uenias*). La voix moyenne (*lauor* « je me lave », *uertitur* « il se tourne ») a la forme du passif sans complément d'agent. Ces constructions sont rares, et les treebanks les traitent au cas par cas : *age* est `INTJ` (CIRCSE) ou `VERB` en `conj`, `parataxis` ou `discourse` (PROIEL, UDante), et *uideo* + subjonctif est parfois une coordination.

## Règle

!!! abstract "Norme"
    **MOD-1.** *utinam* est `ADV` et dépend du prédicat de la proposition de souhait en `advmod`. Cette proposition est la racine. *o si* + subjonctif de souhait : *o* suit [VOC-3](uocatiuus.md#regle), *si* est `SCONJ` `mark` du prédicat, et la proposition reste la racine, comme une proposition indépendante introduite par un subordonnant ([CIR-7](circumstantiales.md#regle)).

    **MOD-2.** *age*, *agite*, *agedum* devant un impératif ou un subjonctif d'exhortation sont `VERB` (lemme *ago*). Ils dépendent du prédicat de l'ordre en `discourse`, et non en `conj` ou `parataxis`. *sis* (« si tu veux ») et *sodes* employés comme formules de politesse sont `ADV` `discourse`. *amabo*, *quaeso*, *obsecro* et *precor* relèvent d'[OR-4](oratio.md#regle).

    **MOD-3.** *fac*, *uide*, *caue*, *uelim*, *nolim*, *malim*, *uellem* + subjonctif sans subordonnant (*fac uenias*, *uelim scribas*, *uide sis*) : la proposition au subjonctif est `ccomp` du verbe de volonté ([NEG-9](negatio.md#regle) pour *caue*). Ce n'est pas une coordination. *noli* + infinitif relève de [ACI-2](accusativus-cum-infinitivo.md#regle).

    **MOD-4.** L'infinitif de narration et l'infinitive d'exclamation (*me miserum esse !*) restent racines ([ACI-5](accusativus-cum-infinitivo.md#regle)). L'accusatif d'exclamation sans verbe (*me miserum !*) suit [SV-3](sine-verbo.md#regle).

    **MOD-5.** Voix moyenne et intransitivation (*lauor*, *uertor*, *moueor*, *feror* « se précipiter », *exerceor*, *delector*) : le verbe garde `Voice=Pass`, et son sujet est `nsubj:pass`, puisque la forme est passive ([LEM-9](lemmata.md#regle)). Les déponents, eux, ont un sujet `nsubj` (norme adnotationes-latinae). Avec un verbe actif et *se* (*se mouet*), *se* est `obj` ([IMP-7](impersonalia.md#regle)).

    **MOD-6.** Le subjonctif de souhait, d'exhortation, de délibération ou de possibilité dans une indépendante (*eamus*, *quid faciam ?*, *dicat aliquis*) n'a pas de structure propre. Le mode est porté par le trait `Mood=Sub`, et la proposition est la racine.

    **MOD-7.** Une proposition en *ut* employée comme question indignée (*tu ut umquam te corrigas ?*, *egone ut te interpellem ?*) est la racine de sa phrase. *ut* est `SCONJ` `mark` de son prédicat, comme *quamquam* en tête de phrase ([CIR-7](circumstantiales.md#regle)), et *-ne* suit [INT-2](interrogatio.md#regle).

    **MOD-8.** Proposition indépendante ouverte par un subordonnant : souhait en *ut* (*ut te di perdant*), comparaison en *quasi* (*quasi tu nescias !*), condition en *si* seule, question directe en *si* (*si licet sabbato curare ?*, latin tardif). Le subordonnant est `SCONJ` `mark` et la proposition est la racine, comme en MOD-1 et MOD-7. *qui* de souhait (*qui illum di perdant*) est l'adverbe *qui*, `ADV` `advmod`, comme *utinam*.

    **MOD-9.** Serments et formules au subjonctif. Une formule insérée sans lien (*ita me di ament*, *ita uiuam*, *pace tua dixerim*) est `parataxis` du prédicat de la phrase, comme une parenthèse ([EX-5](extra.md#regle)) ; *ita* est `advmod` du verbe de la formule. Si l'affirmation jurée dépend de la formule par un subordonnant (*peream ni piscem putaui esse*, *moriar si…*, *ita me di ament ut ego laetor*), la formule est la principale, et la proposition en *ni*, *nisi*, *si* est `advcl`, celle en *ut* `advcl:cmp` ([COR-3](correlatiuae.md#regle)).

    **MOD-10.** Sujet d'un impératif. Un nominatif qui dit qui doit agir est `nsubj`, même quand le verbe est à la deuxième personne (*aperite aliquis*, *tu abi*). Il n'est `vocative` que s'il sert à appeler ([VOC-1](uocatiuus.md#regle)). L'impératif futur de troisième personne (*seruus esto*) a un sujet ordinaire.

**Tests.**

1. Coordination ou complément ? Si le second verbe au subjonctif dit le contenu de la volonté du premier (*fac uenias* = « fais en sorte que tu viennes »), c'est MOD-3. S'il ajoute une seconde action, c'est une coordination.
2. Passif ou moyen ? L'annotation est la même dans les deux cas (`nsubj:pass`). Seule la présence d'un complément d'agent ([AG-1](agens.md#regle)) distingue le passif, et elle ne change pas la relation du sujet.

**Fondements.** Pinkster (I, § 6.27–6.33) décrit les phrases impératives et leurs modulateurs. Des formes verbales comme *age* ou *amabo* modulent la force directive sans régir de proposition (§ 6.29), d'où MOD-2. Il traite *utinam* comme le marqueur du souhait dans les phrases au subjonctif, et note qu'il ne se combine pas avec l'impératif (§ 6.30), d'où MOD-1. Les verbes de volonté au subjonctif construits avec un subjonctif sans *ut* sont des propositions arguments (II, § 15.64), d'où MOD-3. Le chapitre 5 (I) décrit l'intransitivation par le passif et le réfléchi : la forme passive sans agent exprime le moyen, d'où MOD-5. Pinkster décrit les propositions en *ut* employées seules comme questions indignées, souvent avec *-ne* sur *ego* ou *tu* (§ 6.26), d'où MOD-7.

MOD-8 suit I, § 6.17 (question directe en *si* ; Vulg. *Luc.* 14.3) et 7.57 (souhaits avec *ut* et *qui*), et II, § 16.66 (*quasi* sans principale). MOD-9 suit I, § 7.57, et II, § 22.47 (serments). MOD-10 suit I, § 7.63 (*aperite aliquis*, Pl. *Mer.* 131).

**Par rapport à adnotationes-latinae.** La norme fait de tout verbe autre que *sum* un `VERB` (*age*), et du sujet d'un verbe passif, mais non d'un déponent, un `nsubj:pass`. La présente fiche reprend ces choix et ne s'en écarte pas.

## En bref

| Norme | *utinam* | *age* + impératif | *uelim* + subjonctif | moyen (*uertitur*) |
|---|---|---|---|---|
| UD (règle générale) | `advmod` | `discourse` | `ccomp` | `nsubj:pass` |
| [CIRCSE](../normes/circse.md) | `ADV` `advmod` | **`INTJ`** `discourse` | `ccomp` | — |
| [Perseus](../normes/perseus.md) | `ADV` `advmod` | — | `ccomp` | — |
| [PROIEL (UD)](../normes/proiel-ud.md) | `ADV` `advmod` | `VERB` **`conj`** ou **`parataxis`** | `ccomp` ; *uide* **`conj`** | — |
| [ITTB](../normes/ittb.md) | — | — | *uide* **`conj`** | — |
| [LLCT](../normes/llct.md) | — | — | — | — |
| [UDante](../normes/udante.md) | **`advmod:emph`** ou **`discourse`** | `VERB` `discourse` | **`conj`** | — |
| [adnotationes-latinae](../normes/adnotationes.md) | non précisé | `VERB` | non précisé | `nsubj:pass` |

### Points de divergence

- ***age*.** CIRCSE en fait une interjection (`INTJ`, 5 cas). PROIEL le coordonne à l'impératif qu'il introduit ou le met en `parataxis`. UDante emploie `discourse`.
- ***uide* + subjonctif.** PROIEL (2 cas), ITTB et UDante coordonnent les deux verbes (`conj`), au lieu de faire du subjonctif le complément.
- ***utinam*.** UDante hésite entre `advmod:emph` et `discourse`. Les autres treebanks emploient `advmod`.

## Fréquences

Trois cas sont comptés :

- chaque *utinam*, *o si*, *age*, *agite*, *agedum*, *sis* (sauf la forme de *sum*) et *sodes*, avec sa catégorie et sa relation ;
- chaque *facio*, *uolo*, *nolo*, *malo*, *uideo* ou *caueo* à l'impératif ou au subjonctif (hors troisième personne) qui a un subjonctif dépendant sans subordonnant, avec la relation de ce subjonctif.

--8<-- "modus-frequences.fr.md"

## Exemples

Les mots en couleur sont la particule ou le modulateur, ou le verbe de volonté et son subjonctif. Le dernier exemple montre *uideo* + subjonctif coordonnés dans PROIEL.

--8<-- "modus-exemples.fr.md"
