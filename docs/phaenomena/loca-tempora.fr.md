# Lieu et temps

*in Italia*, *Romam uenit*, *domi manet*, *eo die*, *multos annos regnauit*, *ibi*, *tum* : le lieu et le temps s'expriment par un groupe prépositionnel, par un cas seul (locatif, accusatif de direction, ablatif de temps, accusatif de durée) ou par un adverbe. Pinkster (*Oxford Latin Syntax*, I, ch. 10) les range parmi les circonstants (*adjuncts*), en notant qu'après un verbe de mouvement on ne sait pas toujours si la direction est circonstant ou argument (§ 10.7). UD offre pour le latin quatre sous-types : `obl:lmod` et `obl:tmod` pour les noms, `advmod:lmod` et `advmod:tmod` pour les adverbes. Les treebanks les emploient très inégalement, et ne s'accordent pas sur la relation de l'accusatif de direction.

## En bref

| Norme | *in Italia*, *Romae* (lieu) | *eo die* (temps) | *Romam*, *domum* (direction) | *ibi*, *tum* (adverbes) |
|---|---|---|---|---|
| UD (règle générale) | `obl` ; sous-type `obl:lmod` propre au latin | `obl` ; `obl:tmod` | `obl` | `advmod` ; `advmod:lmod`, `advmod:tmod` |
| [CIRCSE](../normes/circse.md) | **`obl:lmod`** (486), au sens propre seulement | **`obl:tmod`** (57) | **`obj`** | `advmod:lmod` (193), `advmod:tmod` (459) |
| [Perseus](../normes/perseus.md) | `obl` | `obl` | `obj` | `advmod:lmod` (56), `advmod:tmod` (231), `advmod` sinon |
| [PROIEL (UD)](../normes/proiel-ud.md) | `obl` | `obl` | **`obl:arg`** (73) | `advmod` : aucun sous-type |
| [ITTB](../normes/ittb.md) | `obl` (`obl:lmod` 6 fois) | `obl` | `obj` | `advmod:lmod` (1 464), `advmod:tmod` (967) |
| [LLCT](../normes/llct.md) | `obl` (`obl:lmod` 3 fois) | `obl` (*anno*, *die* des datations) | — | `advmod:lmod` (1 222), `advmod:tmod` (412) |
| [UDante](../normes/udante.md) | `obl` ; `obl:lmod` 63 fois | `obl` ; `obl:tmod` 15 fois | `obj` | `advmod:lmod` (215), `advmod:tmod` (319) |
| [LDT](../normes/ldt.md) | `ADV` (sous `AuxP` pour une préposition) | `ADV` | **`OBJ`** (11 fois sur 12) | `ADV` |
| [PROIEL](../normes/proiel.md) | `adv` ou `obl` | `adv` | `obl` | `adv` |
| [adnotationes-latinae](../normes/adnotationes.md) | `obl:lmod` au sens propre, `obl` et `LocFig=Yes` au sens figuré (décision 37) | `obl:tmod` | **`obl:lmod`** (*Romam*) | `advmod:lmod`, `advmod:tmod`, listes fermées |

### Points de divergence

- **Les sous-types des noms.** `obl:lmod` et `obl:tmod` n'ont été vraiment employés que par CIRCSE (486 et 57) et, beaucoup moins, par UDante (63 et 15). Perseus et PROIEL n'en ont aucun ; ITTB et LLCT, une poignée. Les sous-types des adverbes sont mieux partagés : seul PROIEL n'en a pas.
- **Sens propre et sens figuré (CIRCSE).** CIRCSE ne met `obl:lmod` qu'au lieu concret : *in* + ablatif est `obl:lmod` 136 fois et `obl` 126 fois, *ex* `obl:lmod` 20 fois et `obl` 32 fois. La frontière tient au sens, comme dans la norme adnotationes-latinae (décision 37 : *in animo* est `obl`, avec `LocFig=Yes`). CIRCSE donne aussi `obl:lmod` à l'ablatif sans préposition des poètes (*terris*, *caelo* : 140 fois) et au datif de direction (*it clamor caelo* : 17 fois).
- **L'accusatif de direction.** *domum*, *rus* et les noms de villes à l'accusatif, après un verbe de mouvement (*domum uenit*, *Ephesum mittens*), sont `obj` dans CIRCSE, Perseus, ITTB et UDante, comme un complément d’objet ; le LDT les annotait déjà `OBJ`. PROIEL les met en `obl:arg`, d'après l'`obl` de son format d'origine. La norme adnotationes-latinae choisit `obl:lmod` (*Romam*), et se sépare donc de CIRCSE. C'est l'un de ses écarts déjà relevés (*domum*, *rus* : 16 `obj` contre 3 dans CIRCSE).
- **L'ablatif de temps.** Partout `obl`, sauf dans CIRCSE (16 `obl:tmod`, 8 `obl`, dont certains vrais compléments de temps : *qua luce*, *serenis noctibus*) et UDante (3 `obl:tmod`).
- **L'accusatif de durée** (*dies multos moraretur*, *triginta et octo annos habens*) : `obl` dans PROIEL, `obj` ou `obl` dans Perseus. Il est rare dans les autres treebanks, où les accusatifs de temps repérés sont presque tous de vrais objets (*noctes exercet*). Dans les chartes de LLCT, *dies duo* (journées de corvée dues) est `dislocated:obj`.
- **Le locatif** (*domi*, *humi*, *Romae*, *Thebis*) : `obl:lmod` ou `obl` dans CIRCSE (5 et 3), `obl` ailleurs ; PROIEL en fait parfois un `obl:arg` (14 fois).

## Fréquences

Seuls les noms à un cas seul, sans préposition, sont comptés ici ; les groupes prépositionnels et les adverbes sont décrits plus haut. Un nom de temps (*dies*, *nox*, *annus*, *hora*, *mensis*, *tempus*…) à l'ablatif (ablatif de temps), ou à l'accusatif avec un nombre ou un quantifieur (*multos*, *totam*, *paucos* : accusatif de durée) ; *domus*, *rus*, *humus*, *militia* ou un nom de ville, au locatif auprès d'un verbe, ou à l'accusatif (direction) ou à l'ablatif (origine) auprès d'un verbe de mouvement (*uenio*, *eo*, *redeo*, *mitto*… ; *fugio* et *peto*, transitifs, en sont exclus). Les sujets, les conjoints et l'ablatif régi (*tempore indigere*) sont laissés de côté. Analyse : construction et relation.

--8<-- "loca-tempora-frequences.fr.md"

## Exemples

Les mots en couleur sont le nom et sa tête. Les deux derniers exemples montrent un accusatif de direction : `obj` dans CIRCSE, `obl:arg` dans PROIEL.

--8<-- "loca-tempora-exemples.fr.md"
