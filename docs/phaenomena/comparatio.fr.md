# Comparaison : *quam* et ablatif de comparaison

*maior quam frater*, *maior fratre*, *magis amat quam timet* : le second terme d'une comparaison d'inégalité s'introduit par *quam* ou se met à l'ablatif. Pinkster (*Oxford Latin Syntax*, II, § 14.1 et ch. 20) souligne que ce second terme n'est presque jamais une proposition complète : la comparaison porte sur deux constituants d'une même proposition, à la manière d'une coordination. UD laisse le latin choisir. Les sous-types latins `obl:cmp` et `advcl:cmp` existent, mais les treebanks ne s'accordent ni sur leur emploi, ni sur la catégorie de *quam*, ni sur le mot auquel le second terme se rattache.

## En bref

| Norme | *bove latior* (ablatif) | *melior quam reditus* (nom) | *magis … quam* (adverbe) |
|---|---|---|---|
| UD (règle générale) | `obl` ; sous-type `obl:cmp` propre au latin | pas de règle commune | — |
| [CIRCSE](../normes/circse.md) | **`obl:cmp`** | `advcl:cmp` (16), `obl:cmp` (2) ; *quam* SCONJ `mark` | terme sur **le verbe** |
| [Perseus](../normes/perseus.md) | `obl` | `advcl:cmp` ; *quam* SCONJ `mark` | terme sur le comparatif |
| [PROIEL (UD)](../normes/proiel-ud.md) | `obl` ou `obl:arg` | **terme sous *quam***, avec la relation de son cas (`nsubj`, `obj`, `obl`) ; *quam* ADV `advmod` du comparatif | terme sous *quam* |
| [ITTB](../normes/ittb.md) | `obl` | `advcl:cmp` ; *quam* SCONJ `mark` | terme sur le comparatif |
| [LLCT](../normes/llct.md) | (2 occurrences) | (1 occurrence, `nmod`) | — |
| [UDante](../normes/udante.md) | **`obl:cmp`** (22 contre 6 `obl`) | `advcl:cmp` ; *quam* SCONJ `mark` | terme sur le verbe |
| [LDT](../normes/ldt.md) | `ADV` | *quam* `AuxC` sous le comparatif, terme `ADV` (ou `SBJ`, `OBJ`) sous *quam* | sous *quam* |
| [PROIEL](../normes/proiel.md) | `obl` | *quam* `obl` du comparatif, terme `comp` (proposition) ou de la fonction de son cas | sous *quam* |
| [adnotationes-latinae](../normes/adnotationes.md) | `obl:cmp` | **`obl:cmp`** (décision 33) ; proposition `advcl:cmp` ; *quam* SCONJ `mark` | non précisé |

### Points de divergence

- **Le second terme nominal : `advcl:cmp` ou `obl:cmp`.** Après *quam*, le nom s'accorde en cas avec le premier terme (*melius exilium est quam reditus*) : on peut y voir une proposition elliptique (*quam reditus [est]*) ou un simple constituant. Les quatre treebanks UD qui ont le sous-type choisissent la proposition : `advcl:cmp`, même sans verbe (CIRCSE 16 fois sur 18, Perseus, ITTB, UDante). CIRCSE ne réserve `obl:cmp` qu'à l'ablatif. La norme adnotationes-latinae fait l'inverse pour le nom (décision 33 : `obl:cmp`), ce qui la sépare de CIRCSE ; c'est aussi la lecture de Pinkster, pour qui le verbe est « très rarement » exprimé après *quam*.
- **L'ablatif de comparaison.** CIRCSE et UDante le marquent `obl:cmp` ; Perseus, ITTB et PROIEL le laissent en `obl` (le LDT l'annotait `ADV`), et PROIEL en fait souvent un complément régi (`obl:arg`, 56 fois). L'ablatif de comparaison se distingue d'un ablatif ordinaire par la seule présence du comparatif : la mesure de la différence (*multo maior*, *eo magis*) n'est pas un second terme et reste `obl`.
- **Le rattachement.** Quand le comparatif est un adjectif (*latior*, *nobiliori*), tous rattachent le second terme à l'adjectif. Quand c'est un adverbe (*magis*, *potius*, *patientius*), CIRCSE et UDante rattachent le terme au verbe que l'adverbe modifie (CIRCSE 13 fois sur 17, UDante 18 sur 29), Perseus et ITTB à l'adverbe lui-même.
- **PROIEL.** Le format d'origine fait de *quam* la tête du second terme, lui-même analysé comme une proposition (`comp`) ou selon son cas. La conversion garde cette structure : *quam* est un adverbe (`advmod`) du comparatif et le terme dépend de lui en `nsubj`, `obj`, `obl` ou `ccomp`. Le second terme n'y est donc jamais marqué comme tel.
- ***quam* dans les autres emplois.** *quam* exclamatif ou interrogatif (*quam pulcher !*), *quam* + superlatif (*quam primum*), *tam … quam* (égalité) et *priusquam*, *postquam* ne sont pas comptés ici. *tam … quam* soulève la même question que l'inégalité.

## Fréquences

Chaque *quam* qui suit, à six mots au plus, un comparatif (forme en `Degree=Cmp`, ou *magis*, *plus*, *potius*, *prius*, *malo*, *minus*, *amplius*), sauf s'il précède un superlatif ; chaque ablatif sans préposition qui dépend d'un adjectif ou d'un adverbe au comparatif, hors ablatifs de mesure (*multo*, *paulo*, *eo*, *quo*, *tanto*, *quanto*, *nihilo*). Analyse : pour *quam*, forme du second terme (nom ou proposition), relation de *quam*, relation du terme et mot auquel il est rattaché ; pour l'ablatif, sa relation.

--8<-- "comparatio-frequences.fr.md"

## Exemples

Les mots en couleur sont le second terme et le comparatif (et *quam*). Les deux derniers exemples montrent, dans CIRCSE, un second terme nominal en `advcl:cmp` rattaché au verbe, puis l'un des deux seconds termes en `obl:cmp`.

--8<-- "comparatio-exemples.fr.md"
