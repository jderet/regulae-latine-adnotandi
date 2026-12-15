# Compléments régis à l'ablatif, au génitif et au datif

*Abutere patientia nostra*, *obliuiscere caedis*, *parcere subiectis* : certains verbes régissent un autre cas que l'accusatif. Leur complément est un argument, au même titre qu'un objet direct, mais il n'en a pas la forme. UD réserve `obj` à l'objet direct (en latin, l'accusatif) et range les autres compléments parmi les obliques (`obl`), en les distinguant parfois par le sous-type `obl:arg`. Faut-il appeler ces compléments `obj`, `obl:arg` ou simplement `obl` ?

## Règle

!!! abstract "Norme"
    **OBQ-1.** Seul l'objet à l'accusatif est `obj`. Un complément exigé par le verbe à un autre cas est `obl:arg`, qu'il soit à l'ablatif (*utor*, *fruor*, *potior*, *careo*, *egeo*, *abundo*), au génitif (*obliuiscor*, *memini*, *misereor*) ou au datif (*parco*, *noceo*, *impero*, *pareo*, *faueo*, *studeo*, *credo*, et les composés : *praesum*, *insto*).

    **OBQ-2.** Le datif du destinataire des verbes à trois places (*do*, *dico*, *mitto*, *promitto*, *ostendo*) est `obl:arg`. `iobj` n'est pas employé en latin.

    **OBQ-3.** Le datif libre (intérêt, éthique, jugement) est `obl`. Le datif de possession avec *sum* est le prédicat ([COP-1](copula.md#regle)), sauf si un attribut ou un lieu est présent : il est alors `obl` de ce prédicat (*mihi domus Romae est* : *Romae* tête, *mihi* `obl`).

    **OBQ-4.** Le complément exigé par un adjectif à deux places est aussi `obl:arg` : *dignus*, *plenus*, *cupidus*, *similis*, *carus*, *aptus*, *memor*, *peritus*. Le génitif de quantité (*satis pecuniae*) est `nmod`.

    **OBQ-5.** Le prix et la valeur (*magni aestimo*, *uendo decem denariis*) sont `obl:arg` des verbes d'estimation, de prix et d'achat.

**Tests.** Un complément est exigé s'il remplit l'une de ces conditions :

- le Lewis & Short ou Latin-VALLEX donne au verbe ou à l'adjectif cette construction, dans ce sens ;
- ou, sans lui, le verbe change de sens ou devient incomplet (*utor* seul, *parco* seul).

Sinon, le complément est `obl`. Un doute entre `obl:arg` et `obl` se règle par la liste de valence, et non par l'intuition.

**Fondements.** Pinkster (I, § 4.23–4.36) traite ces compléments comme les objets de verbes à deux places qui régissent un autre cas que l'accusatif : datif (§ 4.24–4.25), ablatif (§ 4.28–4.32), génitif (§ 4.34–4.36). Il traite le destinataire comme le troisième argument des verbes à trois places (§ 4.52), et le complément de l'adjectif comme un argument (§ 4.92 : *dignus verberibus*). UD réserve `obj` à l'objet direct et range les autres arguments parmi les obliques. Le sous-type `obl:arg` est celui de CIRCSE, PROIEL, ITTB et UDante. Perseus met `obj` sur les ablatifs et les génitifs. C'est un reste de la relation `OBJ` du LDT, qui ne distinguait pas les cas, et la norme ne le suit pas.

**Par rapport à adnotationes-latinae.** La norme est la même (décision 21). **Écart validé** (11 décembre 2026) sur un point : les compléments des adjectifs, que la norme laissait en `obl` ou en `nmod`, sont ici `obl:arg` (OBQ-4).

## En bref

| Norme | *utor*, *careo* + abl. | *obliuiscor* + gén. | *parco*, *impero* + dat. | Destinataire de *do*, *dico* |
|---|---|---|---|---|
| UD (règle générale) | `obl` (sous-type `obl:arg` permis) | `obl` | `obl` ou `iobj` | `iobj` ou `obl` |
| [CIRCSE](../normes/circse.md) | `obl:arg` | `obl:arg` | `obl:arg` | `obl:arg` |
| [Perseus](../normes/perseus.md) | **`obj`** | **`obj`** | `obl` | `obl:arg` le plus souvent, `obl` sinon |
| [PROIEL (UD)](../normes/proiel-ud.md), [ITTB](../normes/ittb.md), [UDante](../normes/udante.md) | `obl:arg` | `obl:arg` | `obl:arg` | `obl:arg` |
| [LLCT](../normes/llct.md) | rare (`obl`) | — | `obl:arg` | `obl:arg` |
| [LDT](../normes/ldt.md) | `OBJ`, comme l'accusatif | `OBJ` | `OBJ` | `OBJ` |
| [PROIEL](../normes/proiel.md) | `obl` (argument oblique, distinct de `adv`) | `obl` | `obl` | `obl` |
| [adnotationes-latinae](../normes/adnotationes.md) | `obl:arg` si la liste de valence donne ce cas au verbe, `obl` sinon | `obl:arg` | `obl:arg` | `obl:arg` (décision 21) |

`iobj` est presque absent des treebanks latins : 8 dans CIRCSE, 4 dans Perseus, 6 dans ITTB, 28 dans LLCT, 1 dans UDante, aucun dans PROIEL. Le datif du destinataire y est un oblique comme les autres.

### Points de divergence

- **`obj` hors de l'accusatif (Perseus).** Le LDT ne distingue pas les cas dans sa relation `OBJ`, qui couvre aussi 1 301 ablatifs et 101 génitifs dans le LDT 2.1. La conversion vers UD garde `obj` pour l'ablatif et le génitif : UD Perseus compte 198 `obj` à l'ablatif et 34 au génitif sur 2 501, contre 2 et 2 sur 2 772 dans CIRCSE. Dans les *Catilinaires* : *abutere patientia nostra*, *obliuiscere caedis*, et même *meis praesidiis circumclusum*, qui n'est pas un complément régi.
- **Datif des verbes intransitifs.** Perseus met en `obl` le datif de *parco*, *impero*, *noceo*, mais en `obl:arg` la plupart des destinataires de *do* et *dico* (50 sur 72). Les autres treebanks UD mettent le plus souvent les deux en `obl:arg`.
- **Argument ou circonstant.** `obl:arg` suppose de savoir quels cas le verbe régit. PROIEL le tire de son format d'origine, qui sépare l'oblique régi (`obl`) du circonstant (`adv`). La norme adnotationes-latinae s'appuie sur une liste de valence (Latin-VALLEX, CIRCSE, Lewis & Short) et ne met `obl:arg` que si le verbe y a ce cas : un datif ou un ablatif qui dépend d'un adjectif (*carus*, *dignus*) reste `obl` ou `nmod`.

## Fréquences

Chaque nom, pronom, déterminant ou adjectif sans préposition, à l'ablatif, au génitif ou au datif, qui dépend d'un verbe régissant ce cas : *utor*, *abutor*, *fruor*, *fungor*, *potior*, *uescor*, *careo*, *egeo*, *indigeo* (ablatif) ; *obliuiscor*, *memini*, *reminiscor*, *misereor* (génitif) ; *parco*, *impero*, *noceo*, *faueo*, *pareo*, *resisto*, *obsequor*, *studeo*, *inuideo*, *ignosco*, *persuadeo*, *obtempero*, *subuenio*, *medeor* (datif). Analyse : cas et relation.

--8<-- "obliqui-frequences.fr.md"

## Exemples

Les mots en couleur sont le verbe et son complément.

--8<-- "obliqui-exemples.fr.md"
