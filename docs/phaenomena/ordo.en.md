# Word order, hyperbaton and tmesis

*magnum nobis attulit dolorem*, *collo dare bracchia circum*, *per mihi gratum est*, *quae me cumque uocant terrae*. In Latin the words of a constituent need not be adjacent:

- an adjective can be separated from its noun (hyperbaton);
- a preverb can be separated from its verb (tmesis);
- *-cumque* can be separated from the relative.

Dependency analysis follows the grammar, not word position, so non-projective trees are common. Depending on the treebank, 4 to 25 % of adjectives, determiners and numerals are separated from their noun by a word outside the noun phrase. The rate is highest in CIRCSE's poetry.

## Rule

!!! abstract "Standard"
    **ORD-1.** A word's position never changes its relation. A constituent receives the same analysis whatever the order (*Caesar uicit* / *uicit Caesar*). Only rules that say so explicitly take position into account. It is used to find the word something depends on: the scope of focus particles ([FOC-3](focus.md#rule)), the predicate of a connective ([PAR-3](particulae.md#rule)) or of an interjection ([VOC-3](uocatiuus.md#rule)), punctuation ([EX-6](extra.md#rule)). It is also used to choose the head among words with the same function: first conjunct ([CO-1](coordinatio.md#rule), [ELL-2](ellipsis.md#rule)), first noun ([NOM-3](nomen.md#rule), [NP-1](nomina.md#rule)), leftmost remnant among those of equal rank ([ELL-1](ellipsis.md#rule)), nearest head ([GEN-4](principia.md#rule)). In none of these cases does position change the relation. The only exception: a phrase outside the clause is a theme if it precedes it (`dislocated`, [EX-1](extra.md#rule)) and a tail if it follows it (`appos`, [EX-4](extra.md#rule)). Pinkster defines them by their position (II, § 22.14 and 22.16).

    **ORD-2.** Hyperbaton: a word separated from its head by other words depends on its grammatical head, however far away it is (*magnum* `amod` of *dolorem* in *magnum nobis attulit dolorem*). Non-projective trees are allowed. A word is never attached to a neighbour to avoid crossing branches, and `dep`, `orphan` and `reparandum` are never used for that purpose.

    **ORD-3.** Discontinuous conjunct (*Gallos uicit et Belgas*): the second conjunct depends on the first as `conj`, and its conjunction is `cc` ([CO-1](coordinatio.md#rule), [CO-2](coordinatio.md#rule)), even if the verb separates them.

    **ORD-4.** Tmesis of a compound verb (*collo dare bracchia circum*, *inter enim iecta est*, *de me hortatur*): tokens follow the text. The isolated preverb is `ADV`, lemmatised under its own form (*circum*, *inter*, *de*), and depends on the verb as `advmod`. The verb keeps the lemma of its written form (*do*, *iacio*, *hortor*). The intensive prefix *per* separated from its adjective or adverb (*per mihi gratum*) is also `ADV` `advmod` of that word. The negative prefix *in-* separated by *-que* (*inque salutatam*) is likewise `ADV` `advmod` of the participle. Poetic splits that do not detach a preverb (*cere comminuit brum*, *conque tubernalem*) follow the segmentation of the text ([SEG-6](../lemmatisatio/segmentatio.md#regles)).

    **ORD-5.** *-cumque*, *-libet* and *-uis* separated from their pronoun or adverb (*quae me cumque*, *qua te libet*) are `PART`, lemmatised *cumque*, *libet*, *uis*, and depend on the pronoun or adverb as `fixed`. This is the only exception to the contiguity requirement of [FIX-1](fixed.md#rule).

    **ORD-6.** Second-position enclitics (*-que*, *-ue*, *-ne*, *enim*, *autem*, *uero*, *quidem*) attach by function, not to their host: [CO-2](coordinatio.md#rule), [INT-2](interrogatio.md#rule), [PAR-3](particulae.md#rule), [FOC-4](focus.md#rule).

    **ORD-7.** Constituent written outside its clause, or on the boundary of two clauses.

    - It is written before the subordinator or in the main clause, but has a function only in the subordinate clause (*unam rem uereor ne non probes*): it depends on the predicate of the subordinate clause.
    - It opens the sentence, is followed by a subordinate clause, and fits both clauses (*Agamemnon, cum deuouisset Dianae filiam, immolauit*): it depends on the main predicate.
    - An initial dative or accusative required by the subordinate clause alone (*Caesari cum id nuntiatum esset, maturat*) depends on that clause.
    - Nominative *quisque* or *ipse* written inside an ablative absolute (*relictis suis quisque stationibus concurrerunt*) depend on the main predicate, as `advcl:pred` or `nsubj` ([NOM-9](nomen.md#rule)).

**Tests.**

1. Which noun does a discontinuous adjective belong to? The one it agrees with and whose meaning it restricts, even at a distance. If agreement is ambiguous, follow the reference translation.
2. Tmesis or adverb? If the simple verb lacks the intended meaning and the compound has it (*de… hortatur* = *dehortatur*), it is tmesis: apply ORD-4. The annotation is the same in both cases; only the verb's lemma depends on it.

**Grounds.**

- Pinkster (II, § 23.1) notes that the words of a constituent need not be adjacent: discontinuity ("hyperbaton") is very common in poetry and not rare in prose. A constituent-based analysis must therefore ignore adjacency. Hence ORD-1 and ORD-2.
- Discontinuity of coordinated constituents is described in § 23.101. Hence ORD-3.
- § 23.102 describes tmesis in the strict sense (separation of preverb and verb), and also that of *per-* and of *-cumque*, *-libet*, *-uis*. Hence ORD-4 and ORD-5.
- The position of the enclitics (*-que*, *-ue*, *-ne*) is described in § 23.36–23.37. Hence ORD-6.
- ORD-7 follows II, § 23.65 and 23.67 (*Agamemnon, cum deuouisset…*, Cic. *Off.* 3.95; *relictis suis quisque stationibus*, Liv. 32.24.4). Tmesis of negative *in-* is described in § 23.102–23.103.

**Compared with adnotationes-latinae.** That standard does not deal with word order. It sets no rule on projectivity or tmesis. This page does not depart from it.

## Summary

| Standard | hyperbaton | non-projective trees | separated *-cumque* |
|---|---|---|---|
| UD (general rule) | grammatical head | allowed | — |
| [CIRCSE](../normes/circse.md) | grammatical head | 59 % of sentences | — |
| [Perseus](../normes/perseus.md) | grammatical head | 41 % of sentences | **`ADP` `case`** or **`SCONJ` `mark`** |
| [PROIEL (UD)](../normes/proiel-ud.md) | grammatical head | 25 % of sentences | **`SCONJ` `mark`** (9 cases) |
| [ITTB](../normes/ittb.md) | grammatical head | 36 % of sentences | — |
| [LLCT](../normes/llct.md) | grammatical head | 29 % of sentences | — |
| [UDante](../normes/udante.md) | grammatical head | 50 % of sentences | — |
| [adnotationes-latinae](../normes/adnotationes.md) | not specified | not specified | not specified |

### Points of divergence

- **Hyperbaton.** The treebanks agree: all attach the discontinuous word to its grammatical head.
- **Separated *-cumque*.** PROIEL makes it a subordinator (`SCONJ` `mark`) of the relative clause. Perseus uses `mark` once and `case` once.

## Frequencies

Each adjective, determiner or numeral (`amod`, `det`, `nummod`) is counted as discontinuous if it is separated from its noun by at least one word (punctuation excluded) that does not belong to the noun phrase.

--8<-- "ordo-frequences.en.md"

## Examples

Highlighted words are the adjective or determiner and its noun. The last example shows a discontinuous adjective in CIRCSE.

--8<-- "ordo-exemples.en.md"
