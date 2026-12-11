# Determiners and pronouns: *hic*, *ille*, *is*, *omnis*

*haec omnia comperi*, *ille portus*, *hoc impossibile est*, *curauit eos omnes*: the demonstratives (*hic*, *iste*, *ille*), the anaphoric *is*, *idem*, *ipse*, the indefinites and the quantifiers (*quidam*, *aliquis*, *omnis*, *nullus*, *alius*, *multus*, *totus*) are used either with a noun or alone. Pinkster (*Oxford Latin Syntax*, I, § 3.8) calls the first use "determiner" and the second "pronoun", but for him these are the same words, with the same forms. UD distinguishes `DET` and `PRON` and leaves each language to decide whether the category follows the word or the use. The Latin treebanks have made both choices.

## Rule

!!! abstract "Standard"
    **DET-1.** The category depends on the lemma, not on the use. Lexemes that can stand alone or go with a noun are `DET` in both uses:

    - demonstratives: *hic*, *iste*, *ille*;
    - *is*, *idem*, *ipse*;
    - pronominal adjectives: *alius*, *alter*, *uterque*, *neuter*, *ullus*, *nullus*, *solus*, *totus*, *unusquisque*;
    - indefinites used as adjectives: *quidam*, *quisque*, *aliqui*, *quilibet*, *quiuis*;
    - quantifiers: *omnis*, *cunctus*, *ceterus*, *reliquus*, *multus*, *paucus*, *plerique*;
    - correlatives: *talis*, *tantus*, *qualis*, *quantus*, *tot*, *quot*;
    - possessives: *meus*, *tuus*, *suus*, *noster*, *uester*.

    **DET-2.** Pronouns that only stand alone are `PRON`: *ego*, *tu*, *nos*, *uos*, *sui*, *quis* / *quid* (interrogative and indefinite), *aliquis* / *aliquid*, *quisquam* / *quicquam*, *nemo*, *nihil*, *quispiam*.

    **DET-3.** *qui* is `PRON` as a relative pronoun. It is `DET` as a relative or interrogative determiner agreeing with a noun (*quae res*, *quo die*, *qui uir?*, *quod facinus?*), under the lemma *qui*.

    **DET-4.** *unus* is `NUM` (`NumType=Card`), and `nummod` with a noun, whatever its sense ("one", "alone").

    **DET-5.** Relations:

    - a `DET` agreeing with a noun depends on it as `det`;
    - a `DET` standing alone takes the relation of its function: `nsubj`, `obj`, `obl`, `nmod`…;
    - a predicative `DET` heads the clause ([COP-1](copula.md#rule)).

**Tests.** For a lemma missing from the lists, check two things: can it agree with a noun, and does it take pronominal inflection (genitive in *-ius*, dative in *-i*)? If so, it is `DET`. Otherwise it is `ADJ` (*similis*, *magnus*).

**Grounds.**

- Pinkster (I, § 3.8) contrasts personal pronouns, which can only stand alone, with the other pronouns. These "have in common the fact that they can be used both independently and as determiners", with the same forms apart from a few exceptions: *quis* / *qui*, *quid* / *quod*.
- Possessives behave like adjectives (*ibid.*). UD classes them as `DET` when they determine a noun.
- A fixed category per lemma is what CIRCSE (Seneca), Perseus, ITTB and LLCT do for *hic* and *ille*. It is the only option that gives a constant tag without interpretation.
- Quantifiers (*omnis*, *multus*) are `DET` in every UD treebank except PROIEL.
- The distinct forms *quis* / *qui* justify DET-2 and DET-3.

**Compared with adnotationes-latinae.** The rule is the same (decisions 16 and 17). *unus* is `NUM`, as in that standard, which lists it among the cardinals. Determiner *qui* is `DET`, as in Perseus and LLCT, whereas the norm put *qui* in `PRON` in every case.

## At a glance

| Standard | *ille portus* (with a noun) | *hoc impossibile est* (alone) | *is* alone (*nomen eius*) | *multus*, *totus* |
|---|---|---|---|---|
| UD (general rule) | `DET`, relation `det` | `DET` or `PRON`, depending on the language | — | — |
| [CIRCSE](../normes/circse.md) | `DET` `det` | **`DET`** (fixed category) | `PRON` (Tacitus), `DET` (Seneca) | `DET`; *multus* often `amod` |
| [Perseus](../normes/perseus.md) | `DET` `det` | **`DET`** | **`PRON`** (190), `DET` with a noun (38) | `DET` |
| [PROIEL (UD)](../normes/proiel-ud.md) | `DET` `det` | **`PRON`** (category by use) | `PRON` | **`ADJ`** `amod` |
| [ITTB](../normes/ittb.md) | `DET` `det` | `DET` | `PRON`, even with a noun | `DET` |
| [LLCT](../normes/llct.md) | `DET` `det` | `DET` | `PRON`, even with a noun | `DET` |
| [UDante](../normes/udante.md) | `DET` `det` | `DET` | `PRON` | `DET` |
| [LDT](../normes/ldt.md) | pronoun (`p`) `ATR`; *omnis*, *multus*, *totus* adjectives (`a`) | pronoun (`p`) | pronoun (`p`) | adjective (`a`) |
| [PROIEL](../normes/proiel.md) | `Pd` (demonstrative), `Px` (indefinite, *omnis*, *alius*) | the same | **`Pp`** (personal pronoun) | `A-` (adjective) |
| [adnotationes-latinae](../normes/adnotationes.md) | `DET` | **`DET`** (decision 16) | **`DET`** | `DET` (*multus*, *paucus*, *totus*, *cunctus*) |

### Points of divergence

- **Fixed category or category by use.** CIRCSE, Perseus, ITTB, LLCT and UDante keep `DET` for a demonstrative or quantifier used alone: *hoc impossibile est*, *haec omnia comperi* (*omnia* `DET` `obj`). The pronominal use then shows only in the relation (`nsubj`, `obj`…). PROIEL gives `PRON` to the same word used alone (61% of the occurrences counted) and `DET` with a noun. This is the only large difference, but it affects thousands of words: in PROIEL, *hic* is `PRON` 1,421 times and `DET` 778 times.
- ***is*, always apart.** The one pronoun-determiner that nearly all treebanks tag `PRON`, even with a noun in ITTB and LLCT: ITTB has 4,668 *is* tagged `PRON` used alone, LLCT 2,281. PROIEL already classes it among personal pronouns (`Pp`) in its original format. Perseus tags it `DET` with a noun and `PRON` alone. CIRCSE follows two conventions: `PRON` in Tacitus (44), `DET` in Seneca (2 out of 4) (see [CIRCSE](../normes/circse.md#two-conventions-seneca-and-tacitus)). The adnotationes-latinae standard follows Seneca and tags *is* `DET` throughout, like the other demonstratives.
- ***aliquis*, *quisquam*.** `PRON` everywhere, even with a noun (*aliqua res*), except in PROIEL (`DET` with a noun). The standard also lists them as `PRON`.
- **Adjectives of quantity.** PROIEL tags *multus*, *totus*, *solus*, *alter*, *ceterus* as `ADJ` (`amod` with a noun), as its original format did (`A-`). The other treebanks make them `DET`. CIRCSE mixes the two relations: *multus* is `amod` 16 times and `det` 7 times.
- **What is not counted here.** Possessives (see [Possessive genitive](possessiuus.md)), relative and interrogative *qui*, *quis*, and *unus*. Two of these words are still to be settled. Adjectival *qui* (*qua de causa*, *quod facinus*) is `DET` in Perseus and LLCT, `PRON` elsewhere and in the standard. *unus* is `NUM` in CIRCSE and PROIEL, `DET` in ITTB, LLCT and UDante, `ADJ` or `NUM` in Perseus; the standard does not name it. Adverbial *hic* ("here") is `ADV` everywhere and left out.

## Frequencies

Each occurrence of *hic*, *ille*, *iste*, *is*, *ipse*, *idem*, *omnis*, *nullus*, *ullus*, *alius*, *alter*, *ceterus*, *reliquus*, *quisque*, *quidam*, *aliquis*, *quisquam*, *totus*, *solus*, *cunctus*, *multus*, *paucus*, *uterque*, *talis*, *tantus*, except adverbial *hic*. It counts as a determiner if it is `det`, `amod` or `nummod` of a noun in the same case, and as used alone otherwise: a demonstrative that determines a pronoun (*eos omnes*) thus counts among the words used alone. Analysis: use and category.

--8<-- "determinans-frequences.en.md"

## Examples

Highlighted words are the pronoun-determiner and, if it determines one, the noun. The last two examples show *multi* as `ADJ` used alone in PROIEL, then *eius* as `PRON` in ITTB.

--8<-- "determinans-exemples.en.md"
