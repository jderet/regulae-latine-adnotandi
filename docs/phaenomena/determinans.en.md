# Determiners and pronouns: *hic*, *ille*, *is*, *omnis*

*haec omnia comperi*, *ille portus*, *hoc impossibile est*, *curauit eos omnes*: the demonstratives (*hic*, *iste*, *ille*), the anaphoric *is*, *idem*, *ipse*, the indefinites and the quantifiers (*quidam*, *aliquis*, *omnis*, *nullus*, *alius*, *multus*, *totus*) are used either with a noun or alone. Pinkster (*Oxford Latin Syntax*, I, § 3.8) calls the first use "determiner" and the second "pronoun", but for him these are the same words, with the same forms. UD distinguishes `DET` and `PRON` and leaves each language to decide whether the category follows the word or the use. The Latin treebanks have made both choices.

## Rule

!!! abstract "Standard"
    **DET-1.** For lexemes that can stand alone or go with a noun, the category depends on the lemma, not on the use: they are `DET` in both uses. The interrogative, the *qu-* indefinites and the relative are the exception ([DET-3](determinans.md#rule)). These lexemes are:

    - demonstratives: *hic*, *iste*, *ille*;
    - *is*, *idem*, *ipse*;
    - pronominal adjectives: *alius*, *alter*, *uter* ("which of two"; *uter, utris* "wineskin" is a noun), *uterque*, *neuter*, *ullus*, *nullus*, *solus*, *totus*, *unusquisque*;
    - indefinites: *quidam*, *quisque*, *quicumque*, *quilibet*, *quiuis*;
    - quantifiers: *omnis*, *cunctus*, *ceterus*, *reliquus*, *multus*, *paucus*, *plerusque* (*plerique*), *nonnullus*;
    - correlatives: *talis*, *tantus*, *qualis*, *quantus*, *tot*, *quot*;
    - possessives: *meus*, *tuus*, *suus*, *noster*, *uester*.

    **DET-2.** Pronouns that only stand alone are `PRON`: *ego*, *tu*, *nos*, *uos*, *sui*, *quisquam* / *quicquam* (its determiner is *ullus*), *nemo*, *nihil*.

    **DET-3.** The interrogative, the *qu-* indefinites and the relative. The paradigm of these words contrasts an independent form with a determiner form: *quis* / *qui* (*uir*), *quid* / *quod* (*facinus*), *aliquis* / *aliqui*, *aliquid* / *aliquod*, *quippiam* / *quodpiam*. They are annotated as follows:

    - **Lemma: one word, one lemma**, whatever the form. The interrogative is *quis* in all its uses: *quis uenit?*, *quid uis?*, *quis homo?*, *qui uir?*, *quod facinus?*, *quae mater?*, *qui uocat?*, *qui sunt fratres mei?*. The indefinite after *si*, *nisi*, *ne*, *num* is also *quis*: *si quis*, *si qua res*, *ne quis tumultus*. The indefinite "some, someone" is *aliquis* (*aliquid*, *aliqua res*, *aliquod tempus*), likewise *quispiam*. The relative is *qui* (*qui uenit*, *quae res*, *quo die*).
    - **Category: by use.** The word is `PRON` standing alone (*quis uenit?*, *qui uocat?*, *aliquid*, *qui dixit*) and `DET` agreeing with a noun (*quis homo?*, *qui uir?*, *aliqua res*, *quo die*), as UD does for interrogative and relative words.
    - **Interrogative or relative.** The form does not tell them apart (*quae*, *quod*, *quo*); the syntax does, and the `PronType` feature records it (`Int`, `Ind`, `Rel`). An indirect question and a free relative are told apart by [REL-5](relativa.md#rule) and [INT-5](interrogatio.md#rule).
    - Adverbial *qui* "how" (*qui fit ut*, *qui potui*) is `ADV`, lemma *qui* (homonym 2 in the Vocabularium).

    **DET-4.** *unus* is `NUM` (`NumType=Card`), and `nummod` with a noun, whatever its sense ("one", "alone").

    **DET-5.** Relations:

    - a `DET` agreeing with a noun depends on it as `det`;
    - a `DET` standing alone takes the relation of its function: `nsubj`, `obj`, `obl`, `nmod`…;
    - a predicative `DET` heads the clause ([COP-1](copula.md#rule)).

**Tests.** *qui* or *quis*: ask whether the word asks a question (or introduces the indefinite after *si*), or refers back to an antecedent. In the first case the lemma is *quis*, whatever the form (*qui uir?* ⇒ *quis*); in the second, *qui* (*qua de causa* as a connecting relative ⇒ *qui*). For a lemma missing from the lists, check two things: can it agree with a noun, and does it take pronominal inflection (genitive in *-ius*, dative in *-i*)? If so, it is `DET`. Otherwise it is `ADJ` (*similis*, *magnus*).

**Grounds.**

- Pinkster (I, § 3.8) contrasts personal pronouns, which can only stand alone, with the other pronouns. These "have in common the fact that they can be used both independently and as determiners", with the same forms apart from a few exceptions: *quis* / *qui*, *quid* / *quod*.
- Possessives behave like adjectives (*ibid.*). UD classes them as `DET` when they determine a noun.
- A fixed category per lemma is what CIRCSE (Seneca), Perseus, ITTB and LLCT do for *hic* and *ille*. It is the only option that gives a constant tag without interpretation.
- Quantifiers (*omnis*, *multus*) are `DET` in every UD treebank except PROIEL.
- The distinct forms *quis* / *qui* ground DET-3:
    - **One word, two forms.** In § 3.8 Pinkster lists *quis* "who" and *qui* "which" under a single heading, the interrogative pronouns. He presents *quis* / *qui* (*vir*) and *quid* / *quod* (*facinus*) as the exceptions to the rule that the independent and determiner uses of one pronoun share the same forms. They are therefore two forms of one word, not two words. He presents the indefinite pairs *aliquis* / *aliqui* and *quis* / *qui* ("somebody" / "some") the same way.
    - **An unstable alternation.** In § 11.28 he notes that the nominative masculine singular forms *qui* and *quis* "are in practice not well distinguished": Cicero's *quis… orator* has the pronoun's form and the determiner's use. In § 11.160 he gives the reverse: Plautus's *qui vocat?* and *quae fuit mater tua?* have the determiner's form and the pronoun's use. The neuter keeps the two forms apart better (§ 11.160), although *quid* is "sometimes used as determiner" (§ 6.19). A lemma that followed the form would depend on this free alternation. A lemma that followed the use would split in two a word that Pinkster treats as one. Hence the first point of DET-3: one word, one lemma.
    - **The relative is another word.** Pinkster lists it separately (§ 3.8, "relative pronouns"), and it has its own syntax (ch. 18). Giving it the lemma of the interrogative determiner, as lemmatising by use would, would merge two words whose forms merely coincide.
    - **The category follows the use.** For *hic* the independent and determiner uses share the same forms, and the category follows the lemma (DET-1). For the words of DET-3 the paradigm itself distinguishes the two uses (*quis* / *qui*, *quid* / *quod*, *aliquid* / *aliquod*), so the category follows a fact of form, the presence of an agreeing noun, without interpretation. This is also UD's convention for interrogative and relative words: determiners when they modify a noun, pronouns otherwise.

**Compared with adnotationes-latinae.** The rule is the same (decisions 16 and 17). *unus* is `NUM`, as in that standard, which lists it among the cardinals. For the lemma, DET-3 follows that standard, which asks for "*quid*, *quis* interrogative → *quis*; relative → *qui*", as does CIRCSE (71 interrogative determiners lemmatised *quis*). For the category, it departs from it: the standard tags *qui*, *quis* and *aliquis* `PRON` in every case, DET-3 makes them `DET` when they agree with a noun. This departure was validated for *qui* on 11 December 2026, then extended to *quis* and *aliquis* on 12 December 2026. The DET-1 list takes over that standard's list, which already tags *quicumque* `DET`; it adds *uter* "which of the two", which the standard does not name, on the model of *uterque* and *neuter*. This addition was validated on 13 December 2026.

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
- ***aliquis*, *quisquam*.** `PRON` everywhere, even with a noun (*aliqua res*), except in PROIEL (`DET` with a noun). The adnotationes-latinae standard also lists them as `PRON`. This standard keeps *quisquam* `PRON` (DET-2) and treats *aliquis* by use (DET-3).
- **Adjectives of quantity.** PROIEL tags *multus*, *totus*, *solus*, *alter*, *ceterus* as `ADJ` (`amod` with a noun), as its original format did (`A-`). The other treebanks make them `DET`. CIRCSE mixes the two relations: *multus* is `amod` 16 times and `det` 7 times.
- **What is not counted here.** Possessives (see [Possessive genitive](possessiuus.md)), relative and interrogative *qui*, *quis*, and *unus*, which DET-3 and DET-4 settle. Adjectival *qui* (*qua de causa*, *quod facinus*) is `DET` in Perseus and LLCT, `PRON` in the other treebanks and in the adnotationes-latinae standard; this standard makes it `DET` (DET-3). *unus* is `NUM` in CIRCSE and PROIEL, `DET` in ITTB, LLCT and UDante, `ADJ` or `NUM` in Perseus; this standard makes it `NUM` (DET-4). Adverbial *hic* ("here") is `ADV` everywhere and left out.

## Frequencies

Each occurrence of *hic*, *ille*, *iste*, *is*, *ipse*, *idem*, *omnis*, *nullus*, *ullus*, *alius*, *alter*, *ceterus*, *reliquus*, *quisque*, *quidam*, *aliquis*, *quisquam*, *totus*, *solus*, *cunctus*, *multus*, *paucus*, *uterque*, *talis*, *tantus*, except adverbial *hic*. It counts as a determiner if it is `det`, `amod` or `nummod` of a noun in the same case, and as used alone otherwise: a demonstrative that determines a pronoun (*eos omnes*) thus counts among the words used alone. Analysis: use and category.

--8<-- "determinans-frequences.en.md"

## Examples

Highlighted words are the pronoun-determiner and, if it determines one, the noun. The last two examples show *multi* as `ADJ` used alone in PROIEL, then *eius* as `PRON` in ITTB.

--8<-- "determinans-exemples.en.md"
