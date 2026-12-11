# Déterminants et pronoms : *hic*, *ille*, *is*, *omnis*

*haec omnia comperi*, *ille portus*, *hoc impossibile est*, *curauit eos omnes* : les démonstratifs (*hic*, *iste*, *ille*), l'anaphorique *is*, *idem*, *ipse*, les indéfinis et les quantifieurs (*quidam*, *aliquis*, *omnis*, *nullus*, *alius*, *multus*, *totus*) s'emploient soit avec un nom, soit seuls. Pinkster (*Oxford Latin Syntax*, I, § 3.8) appelle « déterminant » le premier emploi et « pronom » le second, mais il s'agit pour lui des mêmes mots, aux mêmes formes. UD distingue `DET` et `PRON` et laisse chaque langue décider si la catégorie suit le mot ou l'emploi. Les treebanks latins ont fait les deux choix.

## Règle

!!! abstract "Norme"
    **DET-1.** La catégorie dépend du lemme, non de l'emploi. Les lexèmes qui s'emploient aussi bien seuls qu'avec un nom sont `DET`, dans les deux emplois :

    - démonstratifs : *hic*, *iste*, *ille* ;
    - *is*, *idem*, *ipse* ;
    - adjectifs pronominaux : *alius*, *alter*, *uterque*, *neuter*, *ullus*, *nullus*, *solus*, *totus*, *unusquisque* ;
    - indéfinis employés comme adjectifs : *quidam*, *quisque*, *aliqui*, *quilibet*, *quiuis* ;
    - quantifiants : *omnis*, *cunctus*, *ceterus*, *reliquus*, *multus*, *paucus*, *plerique* ;
    - corrélatifs : *talis*, *tantus*, *qualis*, *quantus*, *tot*, *quot* ;
    - possessifs : *meus*, *tuus*, *suus*, *noster*, *uester*.

    **DET-2.** Les pronoms qui ne s'emploient que seuls sont `PRON` : *ego*, *tu*, *nos*, *uos*, *sui*, *quis* / *quid* (interrogatif et indéfini), *aliquis* / *aliquid*, *quisquam* / *quicquam*, *nemo*, *nihil*, *quispiam*.

    **DET-3.** *qui* est `PRON` comme pronom relatif. Il est `DET` comme déterminant relatif ou interrogatif accordé à un nom (*quae res*, *quo die*, *qui uir?*, *quod facinus?*), sous le lemme *qui*.

    **DET-4.** *unus* est `NUM` (`NumType=Card`), `nummod` avec un nom, quel que soit son sens (« un », « seul »).

    **DET-5.** Relation. Un `DET` accordé à un nom en dépend en `det`. Un `DET` employé seul reçoit la relation de sa fonction : `nsubj`, `obj`, `obl`, `nmod`… Un `DET` attribut est la tête de la proposition ([COP-1](copula.md#regle)).

**Tests.** Pour un lemme absent des listes : s'il peut s'accorder avec un nom et prendre la flexion pronominale (génitif en *-ius*, datif en *-i*), il est `DET`. Sinon, il est `ADJ` (*similis*, *magnus*).

**Fondements.** Pinkster (I, § 3.8) oppose les pronoms personnels, qui ne s'emploient que seuls, aux autres pronoms. Ceux-ci ont « en commun le fait de pouvoir être employés seuls et comme déterminants », avec les mêmes formes à quelques exceptions près : *quis* / *qui*, *quid* / *quod*. Les possessifs se comportent comme des adjectifs (Pinkster, *ibid.*). UD les range parmi les `DET` quand ils déterminent un nom. La catégorie fixe par lemme est celle de CIRCSE (Sénèque), Perseus, ITTB et LLCT pour *hic* et *ille*. Elle est la seule à donner une étiquette constante sans interprétation. Les quantifiants (*omnis*, *multus*) sont `DET` dans tous les treebanks UD sauf PROIEL. Les formes distinctes *quis* / *qui* justifient DET-2 et DET-3.

**Par rapport à adnotationes-latinae.** La norme est la même (décisions 16 et 17). *unus* est `NUM`, comme dans la norme, qui le range parmi les cardinaux. *qui* déterminant est `DET`, comme dans Perseus et LLCT, alors que la norme mettait *qui* en `PRON` dans tous les cas.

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
