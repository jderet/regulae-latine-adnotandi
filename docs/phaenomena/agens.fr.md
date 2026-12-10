# Complément d'agent

*a nemine iudicatur*, *uentis agitata*, *mihi faciendum est* : celui ou ce qui fait l'action d'un verbe passif s'exprime par *a/ab* et l'ablatif, par l'ablatif seul pour une force ou une chose, et par le datif auprès de l'adjectif verbal. UD offre le sous-type `obl:agent`, que tous les treebanks n'emploient pas. Reste à savoir lesquelles de ces trois constructions il couvre.

## En bref

| Norme | *a me factum* | *uentis agitata* (force) | *mihi faciendum est* |
|---|---|---|---|
| UD (règle générale) | `obl:agent` (sous-type facultatif) ou `obl` | `obl` | `obl` ou `obl:agent` |
| [CIRCSE](../normes/circse.md) | `obl:agent` | **`obl:agent`** (106), `obl` pour l'instrument (236) | `obl:agent` |
| [Perseus](../normes/perseus.md) | `obl` (pas de sous-type) | `obl` ou `obj` | `obl` |
| [PROIEL (UD)](../normes/proiel-ud.md) | **`obl:agent`** (de `ag`) | `obl` (`obl:agent` 27 fois) | `obl:agent` (43) ou `obl:arg` |
| [ITTB](../normes/ittb.md) | **`obl:agent`** (85 %) | `obl` (`obl:agent` 15 fois) | `obl:arg` |
| [LLCT](../normes/llct.md) | **`obl:arg`** (99 %) | `obl` | `obl:arg` |
| [UDante](../normes/udante.md) | `obl:agent`, `obl` ou `obl:arg` | `obl:agent` (83) ou `obl` (115) | `obl:arg` ou `obl` |
| [LDT](../normes/ldt.md) | `OBJ` sous `AuxP` (44 sur 50) | `ADV` ou `OBJ` | `OBJ` |
| [PROIEL](../normes/proiel.md) | `ag` sur la préposition | `ag` (rare) | `ag` |
| [adnotationes-latinae](../normes/adnotationes.md) | `obl:agent` | `obl:agent` (décision 105) | `obl:agent` (décision 34) |

### Points de divergence

- **Sous-type ou non.** Perseus n'a pas d'`obl:agent` : son agent est un simple `obl`, que le LDT annotait `OBJ` (44 compléments en *a/ab* sur 50 sous un passif). LLCT, qui a le sous-type, ne l'emploie que 2 fois. Il range l'agent avec les compléments régis (`obl:arg`), y compris dans les formules des chartes (*a me factum*, *rogatus a*). Avec PROIEL et ITTB, la distinction est nette : l'`ag` du format d'origine devient `obl:agent`.
- ***a/ab* n'est pas toujours l'agent.** Sous un passif, *a/ab* marque aussi la séparation ou l'origine (*a Sarmatis separatur*, *ab inferis reuersus*). Dans CIRCSE, 10 compléments en *a/ab* sur 23 sont des agents ; les autres sont `obl:lmod`, `obl:arg` ou `obl`. Dans PROIEL, 28 % restent `obl` (`obl` ou `adv` dans le format d'origine).
- **L'ablatif d'une force.** CIRCSE donne aussi `obl:agent` à l'ablatif sans préposition d'une chose qui agit (*deserta uento*, *iugo premitur*, *manu* 10 fois) et au parent après *natus* (*Ioue natus*, 8 fois sur 12). C'est le gros de ses agents : 112 de ses 138 `obl:agent` sont des ablatifs sans préposition. L'instrument et le moyen restent `obl`, deux fois plus nombreux (236). UDante suit la même voie (83 `obl:agent`, 115 `obl`). PROIEL et ITTB réservent presque toujours le sous-type au complément en *a/ab* et laissent l'ablatif seul en `obl`.
- **Le datif d'agent.** CIRCSE et PROIEL le mettent en `obl:agent` ; ITTB, LLCT et UDante en `obl:arg`, comme un datif régi ; Perseus en `obl`.
- **adnotationes-latinae** suit CIRCSE sur les trois points (décisions 34 et 105). Pour l'ablatif sans préposition, la frontière entre la force et l'instrument est une question de sens : la chaîne ne la tranche pas par une règle.

## Fréquences

Chaque complément nominal d'un verbe au passif introduit par *a* ou *ab* (`a/ab`) ; chaque datif sans préposition d'un adjectif verbal construit avec *sum* (`Dat`) ; chaque ablatif sans préposition que le treebank marque `obl:agent` (`Abl`). Analyse : construction et relation du complément.

--8<-- "agens-frequences.fr.md"

## Exemples

Les mots en couleur sont le complément et le verbe. Le dernier exemple montre un agent en *a/ab* dans CIRCSE, dont la plupart des agents sont des ablatifs seuls.

--8<-- "agens-exemples.fr.md"
