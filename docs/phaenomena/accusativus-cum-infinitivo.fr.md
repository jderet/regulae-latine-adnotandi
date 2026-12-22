# Proposition infinitive

*Dico te errare*, *oportet deum esse*, *sinite paruulos uenire* : un infinitif dont le sujet est à l'accusatif forme une proposition complétive. Elle est l'objet d'un verbe de parole, de pensée ou de volonté, ou le sujet d'un verbe impersonnel. Deux questions se posent : quelle relation relie l'infinitif à son verbe, et de qui dépend l'accusatif ?

## Règle

!!! abstract "Norme"
    **ACI-1.** La proposition infinitive (accusatif + infinitif) a pour tête l'infinitif. Celui-ci dépend du verbe principal en `ccomp` si la proposition est objet, en `csubj` si elle est sujet (*necesse est*, *oportet*, *constat*), et en `csubj:pass` si elle est sujet d'un verbe passif (*traditur*, *dicitur*, *creditur*), comme en [IMP-5](impersonalia.md#regle). L'accusatif est le sujet de l'infinitif : `nsubj`, ou `nsubj:pass` si l'infinitif est passif. Cela vaut aussi sans accusatif exprimé, quand le sujet de l'infinitif n'est pas celui du verbe principal : sujet laissé au contexte (*iubet abire*, ACI-3) ou infinitif sans sujet (*spero fore ut uincas*, [UT-4](ut-completiva.md#regle)). Si le sujet est celui du verbe principal, ACI-2 s'applique. Si un pronom annonce l'infinitive (*illud scio, te errare*), elle dépend de ce pronom en `acl` ([QQ-3](quod-quin.md#regle)).

    **ACI-2.** Un infinitif sans sujet propre, dont le sujet est celui du verbe principal (*possum*, *uolo* sans accusatif, *incipio*, *debeo*, *statuo*), est `xcomp`. Il l'est aussi après *habeo* « avoir à, pouvoir » (*habeo dicere*).

    **ACI-3.** Verbes d'ordre et de permission. L'accusatif peut être le destinataire de l'ordre ou de la permission : il est alors l'objet du verbe principal, et l'infinitif est `xcomp`.

    - *iubeo*, *ueto*, *sino* : si l'infinitif est actif, l'accusatif est `obj` et l'infinitif `xcomp` (*iubet eos castra munire*). Si l'infinitif est passif (*pontem rescindi iubet*), ou s'il n'y a pas d'accusatif, la proposition est une infinitive en `ccomp`.
    - *cogo*, *prohibeo*, *doceo*, *adigo*, *impello* : toujours `obj` + `xcomp`.
    - *patior*, *uolo*, *nolo*, *malo*, *cupio*, *postulo*, *impero* + accusatif + infinitif : une infinitive en `ccomp`, que l'infinitif soit actif ou passif (*uolo te uenire*). Sans accusatif, l'infinitif dont le sujet est celui du verbe principal est `xcomp` (ACI-2 : *uolo abire*, *malo mori*, *noli abire*). Sinon, la proposition est une infinitive en `ccomp` (ACI-1).

    **ACI-4.** Nominatif + infinitif (*dicitur esse*, *uidetur fecisse*) : le nominatif est le sujet du verbe principal (`nsubj:pass` de *dicitur*, `nsubj` de *uidetur*), et l'infinitif est `xcomp`.

    **ACI-5.** Un infinitif racine reste racine : discours indirect continu, infinitif de narration, infinitif d'ordre. L'accusatif y garde la relation `nsubj`.

    **ACI-6.** Infinitif de but, après un verbe de mouvement ou après *do*, *ministro* (*abiit uisere*, *bibere da*, *aurum arcessere ibit*) : il est `advcl` du verbe, comme le supin ([SUP-2](supinum.md#regle)), et non `xcomp`. Test : on peut le remplacer par *ut* + subjonctif ou par un supin.

**Tests.** Pour un verbe absent des listes d'ACI-3, on cherche s'il a un sens avec l'accusatif seul (*iubeo te* « je te donne un ordre », *cogo te*). Si oui, on applique `obj` + `xcomp`. Si non (*uolo te*), on applique `ccomp`.

**Fondements.** Pinkster (II, § 15.91–15.110) traite l'infinitive comme une proposition argument dont l'accusatif est le sujet. C'est l'analyse de toutes les normes. Pour *iubeo*, il retient deux cadres (§ 15.100 (vi)) : un cadre à trois places, avec un objet (le destinataire) et un infinitif prolatif, et un cadre à deux places, dont l'argument est une infinitive non déclarative, active ou passive. Pour *patior*, il ne trouve aucun indice du cadre à trois places. Pour *sino* et *ueto*, il reprend les deux cadres de l'OLD. La norme rend cette distinction applicable par un critère formel : la voix de l'infinitif. L'infinitif passif ne peut pas avoir pour sujet le destinataire, ce qui exclut le cadre à trois places. Les verbes de volonté (§ 15.100 (i)) prennent l'infinitive (`ccomp`). La règle d'UD est la même : `xcomp` pour un sujet contrôlé, `ccomp` pour une proposition qui a son sujet propre.

ACI-6 suit II, § 16.86, qui range cet infinitif parmi les satellites de but. *habeo* + infinitif est décrit en I, § 7.27, l'infinitif d'ordre en I, § 6.32.

**Par rapport à adnotationes-latinae.** Le principe est le même. La norme tranche le cas des verbes d'ordre, que la norme écrite laissait ouvert. Sur ce point, CIRCSE préfère `xcomp`, Perseus et PROIEL `ccomp`.

## En bref

| Norme | Infinitif → verbe | Accusatif → |
|---|---|---|
| [CIRCSE](../normes/circse.md), [Perseus](../normes/perseus.md), [PROIEL (UD)](../normes/proiel-ud.md), [LLCT](../normes/llct.md), [UDante](../normes/udante.md) | `ccomp` (objet) ; `csubj` quand la proposition est sujet (*necesse est*, *oportet*) | l'infinitif, en `nsubj` (`nsubj:pass` si l'infinitif est passif) |
| [ITTB](../normes/ittb.md) | même règle, mais `csubj` est le cas le plus fréquent, à cause des impersonnels de l'argumentation scolastique (*oportet*, *manifestum est*, *necesse est*) | idem |
| [LDT](../normes/ldt.md) | `OBJ` (`SBJ` quand la proposition est sujet) | l'infinitif, en `SBJ` |
| [PROIEL](../normes/proiel.md) | `comp` | l'infinitif, en `sub` |
| [adnotationes-latinae](../normes/adnotationes.md) | `ccomp`, et `csubj` pour le sujet d'un impersonnel | l'infinitif, en `nsubj` ou `nsubj:pass` |

Toutes les normes font donc de l'accusatif le sujet de l'infinitif, et non l'objet du verbe principal. La proposition infinitive est traitée comme une proposition complète. Ce n'est pas le cas de l'infinitif complément de *possum*, *uolo* ou *incipio*, qui n'a pas de sujet propre (`xcomp` en UD).

### Points de divergence

- **Sujet ou objet** : l'infinitif est `ccomp` ou `csubj` selon la fonction de la proposition. Le partage dépend surtout du genre des textes. `csubj` représente 59 % des cas dans ITTB et 30 % dans UDante, 13 % dans CIRCSE, et 5 % au plus dans Perseus, PROIEL et LLCT.
- **Verbes d'ordre et de permission** (*iubeo*, *sino*, *cogo*, *ueto* + infinitif) : c'est la vraie divergence entre les treebanks. L'accusatif peut être l'objet du verbe principal, qui contrôle le sujet de l'infinitif (`xcomp`). Il peut aussi être le sujet d'une proposition infinitive (`ccomp`). Perseus et PROIEL choisissent surtout `ccomp` (*sinite paruulos uenire* : *paruulos* `nsubj` de *uenire*). CIRCSE, ITTB et LLCT choisissent surtout `xcomp`.

  | | CIRCSE | Perseus | PROIEL | ITTB | LLCT | UDante |
  |---|---:|---:|---:|---:|---:|---:|
  | `xcomp` | 29 | 9 | 33 | 23 | 12 | 4 |
  | `ccomp` | 8 | 45 | 119 | 7 | 4 | 5 |

- **Infinitif sans sujet propre** (*malo dicere*, *statui parare*, *cogo* + infinitif) : `xcomp` le plus souvent, mais une part va en `ccomp`, surtout dans Perseus (56 `ccomp` contre 312 `xcomp`), PROIEL (258 contre 1 930) et UDante (105 contre 473) ; CIRCSE (14 contre 244) et ITTB (29 contre 3 969) s'en tiennent presque toujours à `xcomp`, que suit la norme adnotationes-latinae. Ces comptes portent sur les infinitifs sans `nsubj` qui dépendent d'un verbe.

- **Infinitif racine** (13 % dans Perseus, 8 % dans PROIEL) : il s'agit du discours indirect continu, dont le verbe introducteur est dans une phrase précédente, et de l'infinitif de narration.

## Fréquences

Infinitifs qui ont un sujet à l'accusatif : relation de l'infinitif et relation de l'accusatif.

--8<-- "accusativus-cum-infinitivo-frequences.fr.md"

## Exemples

Les mots en couleur sont l'infinitif et son sujet à l'accusatif.

--8<-- "accusativus-cum-infinitivo-exemples.fr.md"
