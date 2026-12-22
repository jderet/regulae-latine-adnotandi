# Supin

*uenit ad me salutatum*, *eo cubitum*, *legatos mittunt rogatum auxilium*, *incredibile memoratu*, *facile factu*, *uisu et auditu horrida*, *urbem captum iri* : le latin a deux supins. Le supin en *-um* exprime le but après un verbe de mouvement. Le supin en *-u* précise un adjectif. Ils ressemblent à l'accusatif et à l'ablatif d'un nom verbal de la quatrième déclinaison (*auditus*, *uisus*, *intellectus*), avec lequel on les confond. Les treebanks les analysent de façons très diverses :

- seuls CIRCSE et PROIEL ont le trait `VerbForm=Sup` (32 cas) ;
- les autres traitent le supin comme un `NOUN` en `obl` ou en `obj` (*cubitum* dans Perseus) ;
- PROIEL rattache le supin en *-um* en `ccomp` aussi souvent qu'en `advcl` (11 cas chacun).

## Règle

!!! abstract "Norme"
    **SUP-1.** Le supin est `VERB`, avec le trait `VerbForm=Sup` et un cas : `Case=Acc` en *-um*, `Case=Abl` en *-u*. Son lemme est celui du verbe (*salutatum* → *saluto*). Ce n'est pas un `NOUN`.

    **SUP-2.** Le supin en *-um* après un verbe de mouvement ou qui implique un mouvement (*eo*, *uenio*, *mitto*, *proficiscor*, *uoco*, *do*) est `advcl` de ce verbe : c'est une proposition finale. Il n'est ni `obj`, ni `obl:lmod`, ni `ccomp`, ni `xcomp`. Ses compléments dépendent de lui (*rogatum auxilium* : *auxilium* `obj` de *rogatum*).

    **SUP-3.** Le supin en *-u* qui précise un adjectif ou une expression d'évaluation (*facilis*, *difficilis*, *mirabilis*, *incredibilis*, *dignus*, *horribilis*, *optimus*, *fas*, *nefas*, *opus est*) est `advcl` de cet adjectif ou de ce nom prédicat. Ce n'est ni `obl` ni `nmod`. Le groupe inséré comme un commentaire (*mirabile dictu*) est `parataxis` ([EX-5](extra.md#regle)), avec le supin `advcl` de l'adjectif.

    **SUP-4.** Infinitif futur passif (*urbem captum iri*, *se occisum iri*) : *iri* est un `VERB` à l'infinitif, tête de la proposition, avec la relation de celle-ci (`ccomp` dans une infinitive, [ACI-1](accusativus-cum-infinitivo.md#regle)). Le supin en dépend en `advcl`, selon SUP-2. Le nom à l'accusatif (*urbem*) est l'`obj` du supin. Ce n'est pas le sujet de *iri*, qui est impersonnel. On n'emploie pas `aux` : seul *sum* est auxiliaire ([COP-3](copula.md#regle)).

    **SUP-5.** Une forme en *-um* ou en *-u* n'est un supin que dans les emplois de SUP-2 (*-um* après un verbe de mouvement) et de SUP-3 (*-u* auprès d'une expression d'évaluation). Partout ailleurs, c'est le nom verbal de la quatrième déclinaison, `NOUN` sous son propre lemme : avec un déterminant, un adjectif ou une préposition, en fonction de nom (sujet, objet, complément du nom), ou en complément d'un verbe ou d'un autre adjectif. Exemples : *auditu* dans *auditu percipere*, *maior natu*, *in conspectum*, *intellectu* « par l'intelligence ».

**Tests.**

1. Supin ou nom ? Si l'on peut ajouter un adjectif (*auditu acri*) ou si la forme régit un objet (*rogatum auxilium*), on a respectivement un nom (SUP-5) ou un supin (SUP-1).
2. But ou direction ? Si la phrase contient déjà une direction (*huc*, *ad uicinam*), le supin n'en est pas une autre : c'est SUP-2.

**Fondements.** Pinkster (I, § 3.21) décrit les deux supins comme d'anciennes formes nominales qui n'ont plus de propriétés nominales : ils n'acceptent ni déterminant ni adjectif. Il note qu'une forme en *-u* peut se confondre avec l'ablatif d'un nom verbal de relation. D'où SUP-1, SUP-5 et le test 1. Le supin en *-um* est une proposition satellite de but, avec ses propres arguments. Ce n'est pas un complément de direction : *questum* coexiste avec *huc* et *ad uicinam* (II, § 16.112), d'où SUP-2 et le test 2. Le supin en *-u*, presque limité aux adjectifs, est un satellite de relation (§ 16.113), d'où SUP-3. *captum iri* remplace l'infinitif futur passif. C'est historiquement *iri*, infinitif passif impersonnel d'*eo*, accompagné d'un supin de but (I, § 3.21 ; II, § 7.72), d'où SUP-4.

**Par rapport à adnotationes-latinae.** La norme donne au supin le lemme du verbe et le code `u` du mode. Elle fait de tout verbe autre que *sum* un `VERB`, ce que SUP-4 respecte pour *iri*. La présente fiche ne s'en écarte pas.

## En bref

| Norme | *uenit salutatum* | *incredibile memoratu* | *captum iri* |
|---|---|---|---|
| UD (règle générale) | `advcl` | `advcl` | — |
| [CIRCSE](../normes/circse.md) | — | `VERB` **`obl`** | — |
| [Perseus](../normes/perseus.md) | **`NOUN` `obj`/`obl`** | **`NOUN` `nmod`** | — |
| [PROIEL (UD)](../normes/proiel-ud.md) | `advcl` ou **`ccomp`** | `advcl` | **supin tête, *iri* `AUX` `aux`** |
| [ITTB](../normes/ittb.md) | — | **`NOUN` `obl`** | — |
| [LLCT](../normes/llct.md) | — | — | — |
| [UDante](../normes/udante.md) | — | — | — |
| [adnotationes-latinae](../normes/adnotationes.md) | lemme du verbe | lemme du verbe | non précisé |

### Points de divergence

- **Catégorie.** Perseus, ITTB, LLCT et UDante n'ont aucun supin `VerbForm=Sup`. Ils traitent ces formes comme des noms, en `obj`, `obl` ou `nmod`.
- ***ccomp*.** PROIEL rattache le supin en *-um* en `ccomp` (11 cas) aussi souvent qu'en `advcl` (11 cas), selon le verbe.
- ***iri*.** PROIEL fait de *iri* un `AUX` `aux` du supin (4 cas). La règle garde *iri* comme verbe tête.

## Fréquences

Sont comptées les formes portant `VerbForm=Sup`, les formes en *-tu* / *-su* qui dépendent d'un adjectif d'une liste (*facilis*, *dignus*, *mirabilis*…), et les formes verbales en *-tum* / *-sum* qui dépendent d'un verbe de mouvement. Analyse : catégorie et relation.

--8<-- "supinum-frequences.fr.md"

## Exemples

Les mots en couleur sont le supin et le mot dont il dépend.

--8<-- "supinum-exemples.fr.md"
