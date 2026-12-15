# Automatic checking

A univocal standard must be checkable. The script [`scripts/verifier.py`](https://github.com/jderet/regulae-latine-adnotandi/blob/main/scripts/verifier.py) reads one or more CoNLL-U files and reports, sentence by sentence, every breach of the rules that can be checked mechanically. Each deviation carries the number of the rule it breaks.

```bash
python3 scripts/verifier.py corpus.conllu --details 5
```

The checker covers tree shape, the relation inventory, closed categories, function words without dependents, and normalised lemmas. It does not judge interpretation: a sentence with no deviation can still be wrongly analysed (an `obl` for an `obl:arg`, for instance): the [benchmark](benchmark.md) measures that. It serves as a first pass before review, and as a regression test for a corpus annotated to the standard.

## Rules checked

| Rule | Deviation reported |
|---|---|
| [AG-3](phaenomena/agens.md#rule) | `obl:agent` with neither *a/ab* nor dative |
| [CIR-1](phaenomena/circumstantiales.md#rule) | `SCONJ` outside `mark` |
| [CO-2](phaenomena/coordinatio.md#rule) | *-que*/*-ue* or `CCONJ` outside `cc` |
| [COP-1](phaenomena/copula.md#rule) | *sum* not `AUX` |
| [COP-3](phaenomena/copula.md#rule) | `aux` or `aux:pass` other than *sum* |
| [COP-4](phaenomena/copula.md#rule) | copula or `AUX` other than *sum* |
| [DET-1](phaenomena/determinans.md#rule) | lemma from the determiner list not `DET` |
| [DET-2](phaenomena/determinans.md#rule) | lemma from the pronoun list not `PRON` |
| [DET-3](phaenomena/determinans.md#rule) | word of DET-3 (*qui*, *quis*, *aliquis*, *quidam*, *quisque*…): `DET` with no noun, or agreeing with a noun but not `DET`; lemma *aliqui*; interrogative or indefinite *qui* |
| [DET-5](phaenomena/determinans.md#rule) | `det` on a non-`DET` word, except fixed *nescio* (INT-7) |
| [EX-8](phaenomena/extra.md#rule) | `dep` on an undamaged word |
| [FIX-1](phaenomena/fixed.md#rule) | non-contiguous `fixed` |
| [FOC-1](phaenomena/focus.md#rule) | *solum*, *solummodo*, *tantummodo*, *dumtaxat*, *saltem* as `advmod` or `discourse` |
| [FOC-2](phaenomena/focus.md#rule) | *et*/*uel* "even" as `CCONJ` (*nec* "not even" `advmod:neg` allowed, NEG-5) |
| [GER-3](phaenomena/gerundium-gerundivum.md#rule) | preposition as `case` of a gerund |
| [LEM-5](phaenomena/lemmata.md#rule) | non-normalised lemma (*se*, *ac*, *nec*, *e*, *abs*, *nil*) |
| [NEG-1](phaenomena/negatio.md#rule) | *non*/*haud* outside `PART` `advmod:neg`, except a promoted negation (NEG-7: *si non*) |
| [NP-1](phaenomena/nomina.md#rule) | `flat:name` outside `PROPN` |
| [NUM-1](phaenomena/numeri.md#rule) | `nummod` on a non-`NUM` word |
| [OBQ-2](phaenomena/obliqui.md#rule) | `iobj` |
| [PAR-1](phaenomena/particulae.md#rule) | *ceterum* other than `CCONJ` `cc` |
| [PAR-2](phaenomena/particulae.md#rule) | *igitur*, *ergo*, *itaque* as `cc`; listed connective not `PART`; *uero* neither `PART` `discourse` nor `ADV` `advmod` |
| [INT-5](phaenomena/interrogatio.md#rule) | question particle as `discourse` in an indirect question (`ccomp`, `csubj`) |
| [INT-4](phaenomena/interrogatio.md#rule) | *an* as `cc` but not `CCONJ`, or `CCONJ` outside `cc` |
| [VOC-1](phaenomena/uocatiuus.md#rule) | `vocative` attached to a subordinate predicate (`advcl`, `acl`, `csubj`) |
| [VOC-3](phaenomena/uocatiuus.md#rule) | *o* not `INTJ` |
| [SUB-3](phaenomena/substantiuum.md#rule) | plural of a quantifier lemmatised as a plural (*omnes*, *pauci*…) |
| [PRE-1](phaenomena/praepositiones.md#rule) | `ADP` outside `case`, or `case` on a non-`ADP` word |
| [PTC-1](phaenomena/participium.md#rule) | participle as `amod` |
| [IMP-6](phaenomena/impersonalia.md#rule) | `expl` relation |
| inventory | relation not in the standard (`nsubj:outer`, `flat:gov`, `dislocated:csubj`…) |
| inventory | dependent of a function word (`case`, `mark`, `cc`, `cop`, `aux`, `punct`) |
| [EX-6](phaenomena/extra.md#rule), [EX-7](phaenomena/extra.md#rule) | `PUNCT` without `punct` or the reverse; number of roots other than 1 |

## Application to the UD treebanks

Deviations per 1,000 words, with the raw count in brackets. These figures measure each treebank's distance from the standard, not its quality: each treebank follows its own standard.

| Rule | [CIRCSE](normes/circse.md) | [Perseus](normes/perseus.md) | [PROIEL](normes/proiel-ud.md) | [ITTB](normes/ittb.md) | [LLCT](normes/llct.md) | [UDante](normes/udante.md) |
|---|---|---|---|---|---|---|
| **Total** | **22.7 (661)** | **30.3 (884)** | **111.2 (22867)** | **31.4 (14156)** | **48.5 (11751)** | **31.5 (1749)** |
| AG-3 | 3.9 (112) | — | 0.2 (34) | 0.1 (35) | — | 1.9 (105) |
| CIR-1 | 0.2 (7) | 0.8 (24) | 1.0 (207) | 0.1 (32) | 0.0 (9) | 0.2 (11) |
| CO-2 | — | 0.1 (4) | 0.1 (15) | 2.6 (1164) | 0.7 (163) | 0.1 (3) |
| COP-1 | — | 0.0 (1) | — | — | — | — |
| COP-3 | — | — | 0.1 (12) | — | 0.1 (14) | — |
| COP-4 | — | — | 0.1 (12) | — | 0.1 (14) | — |
| DET-1 | 1.7 (49) | 8.0 (235) | 56.6 (11642) | 11.0 (4942) | 9.9 (2404) | 5.7 (315) |
| DET-2 | 0.3 (9) | 1.4 (42) | 0.2 (44) | 0.0 (15) | 0.0 (6) | 0.3 (18) |
| DET-3 | 4.2 (122) | 3.6 (104) | 1.9 (388) | 6.8 (3064) | 5.5 (1345) | 4.7 (263) |
| DET-5 | 0.8 (24) | 0.1 (2) | 6.2 (1270) | 0.2 (83) | 23.2 (5622) | 0.3 (15) |
| EX-8 | — | — | 0.2 (48) | — | — | — |
| FIX-1 | — | — | 0.0 (8) | 0.0 (2) | — | — |
| FOC-1 | 0.1 (2) | 0.1 (3) | 0.2 (47) | 1.3 (565) | 0.0 (2) | 0.2 (11) |
| FOC-2 | 1.1 (31) | 2.3 (67) | 0.0 (1) | 2.5 (1136) | 2.0 (495) | 1.4 (78) |
| GER-3 | — | — | 1.3 (262) | — | — | — |
| INT-4 | 1.1 (31) | 0.2 (7) | — | — | — | — |
| INT-5 | 0.0 (1) | 0.0 (1) | — | — | — | 0.1 (8) |
| LEM-5 | 5.1 (147) | — | 4.9 (1012) | 1.8 (812) | 0.2 (50) | 0.8 (47) |
| NEG-1 | 0.0 (1) | — | 13.3 (2735) | 0.2 (77) | — | 0.5 (25) |
| NP-1 | 0.0 (1) | — | — | — | — | 0.1 (3) |
| NUM-1 | — | — | — | — | — | 0.0 (1) |
| OBQ-2 | 0.3 (8) | 0.1 (4) | — | 0.0 (6) | 0.1 (28) | 0.0 (1) |
| PAR-1 | 0.2 (7) | 0.3 (9) | — | 0.0 (1) | — | — |
| PAR-2 | 0.5 (15) | 1.6 (46) | 23.8 (4890) | 4.1 (1826) | 0.9 (227) | 5.2 (291) |
| PRE-1 | 0.2 (5) | 0.5 (14) | 0.4 (77) | 0.3 (119) | 2.4 (578) | 0.2 (12) |
| PTC-1 | 0.4 (12) | 7.4 (215) | 0.0 (7) | — | — | — |
| SUB-3 | 0.3 (10) | 0.9 (25) | — | — | — | 0.0 (1) |
| VOC-1 | 0.3 (8) | 0.3 (8) | — | 0.0 (1) | — | 0.1 (8) |
| VOC-3 | 1.2 (36) | 0.3 (8) | — | 0.0 (4) | — | 0.4 (23) |
| inventaire | 0.7 (20) | 0.2 (5) | 0.7 (153) | 0.6 (255) | 3.3 (792) | 8.6 (476) |
| mots-outils | 0.1 (3) | 2.1 (60) | 0.0 (3) | 0.0 (17) | 0.0 (2) | 0.6 (34) |

The largest items come from category choices (DET-1: PROIEL and ITTB make *is*, *ille*, *hic* `PRON`) and from relations specific to one treebank (`nsubj:outer`, `flat:gov`). To convert a treebank to the standard, these are the first corrections to automate.

## Reference corpus

The file [`tests/reference.conllu`](https://github.com/jderet/regulae-latine-adnotandi/blob/main/tests/reference.conllu) holds fifteen sentences annotated to the standard. Each one lists, in a `# regles` comment, the rules it illustrates: copula, verbless clause, hyperbaton, discontinuous conjunct, *-que*, ablative absolute, gerundive, infinitive clause, free relative, purpose clause, agent, reduplication, *ne… quidem*, determiner, comparison. The checker finds no deviation in it:

```bash
python3 scripts/verifier.py tests/reference.conllu
```

Any change to the standard or the checker must keep this result at zero. While the corpus was being written, the checker in fact caught an error in it: *quidem* attached as `fixed` in *ne Caesar quidem*, instead of `discourse` ([NEG-4](phaenomena/negatio.md#rule)).

## Automatic conversion

The script [`scripts/convertir.py`](https://github.com/jderet/regulae-latine-adnotandi/blob/main/scripts/convertir.py) applies the corrections that need no interpretation:

- normalised lemmas;
- closed-list categories;
- *non*/*haud*;
- *et* "even";
- connectors;
- a preposition before a gerund;
- `iobj`;
- a participle as `amod`;
- an agent without *a/ab*;
- non-standard subtypes reduced to the base relation;
- a coordinator as `mark`;
- the words of DET-3 (*quis*, *aliquis*, *quidam*, *quisque*…) by use (`DET` with a noun, `PRON` alone) and *aliqui* ⇒ *aliquis* (DET-3);
- plurals of quantifiers (SUB-3);
- *ergo*, *quippe*, *uero*, *ceterum* and coordinating *an* (PAR-1, PAR-2, INT-4), *o* as `INTJ` (VOC-3), particle of an indirect question as `mark` (INT-5), exclusive particles as `advmod:emph` (FOC-1);
- *iam* as `det`;
- *una*/*simul cum* and *usque* ([FIX-3](phaenomena/fixed.md#rule), [PRE-5](phaenomena/praepositiones.md#rule)).

It also makes two unambiguous structural corrections. An address attached to a subordinate predicate is moved up to the main predicate ([VOC-1](phaenomena/uocatiuus.md#rule)). And a personal pronoun attached as `det` to a noun (*ego Lupus*, 5,100 cases in LLCT) becomes the head, and the noun its `appos` ([NOM-5](phaenomena/nomen.md#rule)).

Each modified word receives in MISC the list of rules applied (`Regula=DET-1,LEM-5`).

```bash
python3 scripts/convertir.py input.conllu > output.conllu
```

| Treebank | words corrected | deviations before | deviations after | reduction |
|---|---|---|---|---|
| [CIRCSE](normes/circse.md) | 646 | 661 | 20 | 97 % |
| [Perseus](normes/perseus.md) | 779 | 884 | 99 | 89 % |
| [PROIEL](normes/proiel-ud.md) | 21189 | 22867 | 463 | 98 % |
| [ITTB](normes/ittb.md) | 13372 | 14156 | 521 | 96 % |
| [LLCT](normes/llct.md) | 16320 | 11751 | 75 | 99 % |
| [UDante](normes/udante.md) | 1620 | 1749 | 124 | 93 % |

The remaining deviations need review, because fixing them changes the tree structure. They are mainly:

- subordinators and prepositions used outside `mark` and `case`;
- dependents of function words.

The reference corpus passes through the converter unchanged, and the checker still finds no deviation in it.
