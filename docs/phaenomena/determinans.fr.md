# Déterminants et pronoms : *hic*, *ille*, *is*, *omnis*

*haec omnia comperi*, *ille portus*, *hoc impossibile est*, *curauit eos omnes* : les démonstratifs (*hic*, *iste*, *ille*), l'anaphorique *is*, *idem*, *ipse*, les indéfinis et les quantifieurs (*quidam*, *aliquis*, *omnis*, *nullus*, *alius*, *multus*, *totus*) s'emploient soit avec un nom, soit seuls. Pinkster (*Oxford Latin Syntax*, I, § 3.8) appelle « déterminant » le premier emploi et « pronom » le second, mais il s'agit pour lui des mêmes mots, aux mêmes formes. UD distingue `DET` et `PRON` et laisse chaque langue décider si la catégorie suit le mot ou l'emploi. Les treebanks latins ont fait les deux choix.

## En bref

| Norme | *ille portus* (avec un nom) | *hoc impossibile est* (seul) | *is* seul (*nomen eius*) | *multus*, *totus* |
|---|---|---|---|---|
| UD (règle générale) | `DET`, relation `det` | `DET` ou `PRON`, selon la langue | — | — |
| [CIRCSE](../normes/circse.md) | `DET` `det` | **`DET`** (catégorie fixe) | `PRON` (Tacite), `DET` (Sénèque) | `DET` ; *multus* souvent `amod` |
| [Perseus](../normes/perseus.md) | `DET` `det` | **`DET`** | **`PRON`** (190), `DET` avec un nom (38) | `DET` |
| [PROIEL (UD)](../normes/proiel-ud.md) | `DET` `det` | **`PRON`** (catégorie selon l'emploi) | `PRON` | **`ADJ`** `amod` |
| [ITTB](../normes/ittb.md) | `DET` `det` | `DET` | `PRON`, même avec un nom | `DET` |
| [LLCT](../normes/llct.md) | `DET` `det` | `DET` | `PRON`, même avec un nom | `DET` |
| [UDante](../normes/udante.md) | `DET` `det` | `DET` | `PRON` | `DET` |
| [LDT](../normes/ldt.md) | pronom (`p`) `ATR` ; *omnis*, *multus*, *totus* adjectifs (`a`) | pronom (`p`) | pronom (`p`) | adjectif (`a`) |
| [PROIEL](../normes/proiel.md) | `Pd` (démonstratif), `Px` (indéfini, *omnis*, *alius*) | les mêmes | **`Pp`** (pronom personnel) | `A-` (adjectif) |
| [adnotationes-latinae](../normes/adnotationes.md) | `DET` | **`DET`** (décision 16) | **`DET`** | `DET` (*multus*, *paucus*, *totus*, *cunctus*) |

### Points de divergence

- **Catégorie fixe ou catégorie selon l'emploi.** CIRCSE, Perseus, ITTB, LLCT et UDante gardent `DET` à un démonstratif ou à un quantifieur employé seul : *hoc impossibile est*, *haec omnia comperi* (*omnia* `DET` `obj`). L'emploi pronominal ne se lit alors que dans la relation (`nsubj`, `obj`…). PROIEL donne `PRON` au même mot employé seul (61 % des occurrences comptées) et `DET` avec un nom. C'est la seule différence de taille, mais elle touche des milliers de mots : dans PROIEL, *hic* est `PRON` 1 421 fois et `DET` 778 fois.
- ***is*, toujours à part.** Le seul pronom-déterminant que presque tous les treebanks mettent en `PRON`, même avec un nom dans ITTB et LLCT : ITTB a 4 668 *is* `PRON` employés seuls, LLCT 2 281. PROIEL le range dès son format d'origine parmi les pronoms personnels (`Pp`). Perseus le met en `DET` avec un nom et en `PRON` seul. CIRCSE suit deux conventions : `PRON` chez Tacite (44), `DET` chez Sénèque (2 sur 4) (voir [CIRCSE](../normes/circse.md#deux-conventions-seneque-et-tacite)). La norme adnotationes-latinae suit Sénèque et met *is* en `DET` partout, comme les autres démonstratifs.
- ***aliquis*, *quisquam*.** `PRON` partout, y compris avec un nom (*aliqua res*), sauf dans PROIEL (`DET` avec un nom). La norme les range aussi parmi les `PRON`.
- **Les adjectifs de quantité.** PROIEL met *multus*, *totus*, *solus*, *alter*, *ceterus* en `ADJ` (`amod` avec un nom), comme le faisait son format d'origine (`A-`). Les autres treebanks en font des `DET`. CIRCSE mélange les deux relations : *multus* y est `amod` 16 fois et `det` 7 fois.
- **Ce qui n'est pas compté ici.** Les possessifs (voir [Génitif possessif](possessiuus.md)), le relatif et l'interrogatif *qui*, *quis* et *unus*. Deux de ces mots restent à trancher. Le *qui* adjectif (*qua de causa*, *quod facinus*) est `DET` dans Perseus et LLCT, `PRON` ailleurs et dans la norme. *unus* est `NUM` dans CIRCSE et PROIEL, `DET` dans ITTB, LLCT et UDante, `ADJ` ou `NUM` dans Perseus ; la norme ne le nomme pas. *hic* adverbe (« ici ») est `ADV` partout et laissé de côté.

## Fréquences

Chaque occurrence de *hic*, *ille*, *iste*, *is*, *ipse*, *idem*, *omnis*, *nullus*, *ullus*, *alius*, *alter*, *ceterus*, *reliquus*, *quisque*, *quidam*, *aliquis*, *quisquam*, *totus*, *solus*, *cunctus*, *multus*, *paucus*, *uterque*, *talis*, *tantus*, sauf *hic* adverbe. Elle est comptée comme déterminant si elle est `det`, `amod` ou `nummod` d'un nom de même cas, et comme employée seule sinon : un démonstratif qui détermine un pronom (*eos omnes*) compte donc parmi les mots seuls. Analyse : emploi et catégorie.

--8<-- "determinans-frequences.fr.md"

## Exemples

Les mots en couleur sont le pronom-déterminant et, s'il en détermine un, le nom. Les deux derniers exemples montrent *multi* `ADJ` employé seul dans PROIEL, puis *eius* `PRON` dans ITTB.

--8<-- "determinans-exemples.fr.md"
