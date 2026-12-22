# Negation

*non metuens*, *haud dubie*, *ne feceris*, *ne epistula quidem*, *nec… nec*, *nemo*, *nihil*, *numquam*: Latin negates either a clause or a single constituent. It does so with:

- a negation adverb (*non*, *haud*, *ne*);
- a negative conjunction (*nec*, *neque*, *neue*);
- a negative word (*nemo*, *nihil*, *nullus*, *numquam*);
- a negative subordinator (*ne*, *quin*, *quominus*).

UD gives negators the feature `Polarity=Neg`, and most Latin treebanks use the relation `advmod:neg`. They agree on *non*. They diverge on the category (`PART` or `ADV`), on the attachment of local negation, and on *ne* and *nec*.

## Rule

!!! abstract "Standard"
    **NEG-1.** *non*, *haud* and the adverb *nē* (prohibitive, and the first part of *ne… quidem*) are `PART`, with the feature `Polarity=Neg`. They depend on the word they negate as `advmod:neg`.

    **NEG-2.** Two kinds of negation are distinguished:

    - **Clausal negation**: when the negation bears on the whole clause, the negator depends on the predicate. That is the verb, or the nominal predicate in a copular sentence ([COP-1](copula.md#rule)). So in *in deo non sunt accidentia*, *non* depends on *sunt*.
    - **Local negation**: when the negation bears on a single constituent, the negator depends on that constituent (*non magnum modum agri*, *non omnino*, *haud dubie*, *non uxor marito sed uxori maritus*).

    The negation is not moved according to meaning. In *non puto esse uenales*, the negation that "climbs" from the infinitive clause stays on *puto*, where it is written.

    **NEG-3.** Adverb *nē* and conjunction *nē* are two words with the same lemma *ne*:

    - In an independent or main clause of will (*ne feceris*, *ne timete*, *tu ne cede malis*), *ne* is the adverb `PART` `advmod:neg` of the predicate (NEG-1).
    - In a subordinate clause that it introduces (*timeo ne*, *ne uideretur*), *ne* is `SCONJ` `mark` ([UT-1](ut-completiva.md#rule), [CIR-2](circumstantiales.md#rule)).

    The enclitic *-ne* falls under [INT-2](interrogatio.md#rule).

    **NEG-4.** In *ne… quidem*, *ne* (`PART` `advmod:neg`) and *quidem* (`PART` `discourse`) both depend on the word they enclose, which is the word in focus (in *ne epistula quidem*, it is *epistula*). If that word is the predicate, they depend on the predicate. *ne quidem* written side by side, with no word between, is a fixed expression: *quidem* depends on *ne* as `fixed`, and *ne* depends on the word in focus as `advmod:neg` (adnotationes-latinae standard).

    **NEG-5.** *nec*, *neque*, *neue* and *neu* are `CCONJ` with `Polarity=Neg`, and are never split ([CO-3](coordinatio.md#rule)). As coordinators they are `cc` of the conjunct they introduce ([CO-2](coordinatio.md#rule)). In *nec… nec*, each *nec* is `cc` of its conjunct, the first included. *nec* meaning "not even" (= *ne… quidem*), with no conjunct, no longer coordinates: it is `PART` `advmod:neg` of the word it puts in focus, like the other negators (NEG-1).

    **NEG-6.** Negative words keep their category and function, with the feature `PronType=Neg`:

    - *nihil* is `PRON` ([DET-2](determinans.md#rule)); *nemo* is `PRON` on its own and `DET` with a noun (*nemo homo*, [DET-3](determinans.md#rule); Pinkster I, § 11.27);
    - *nullus* is `DET` ([DET-1](determinans.md#rule));
    - *numquam* and *nondum* are `ADV` `advmod:tmod`;
    - *nusquam* is `ADV` `advmod:lmod`;
    - *nequaquam*, *neutiquam* and *minime* are `ADV` `advmod`.

    Adverbial *nihil* ("in no respect": *nihil moror*, *nihil profecit*) is `obl` of the verb, like other adverbial accusatives ([DA-9](accusatiuus-duplex.md#rule)). *nonnulli*, *nonnumquam*, *nonnihil*, *nihilominus* and *nondum* are single words. *non nemo* and *non nulli*, written as two words, are local negations (NEG-2).

    **NEG-7.** A negation can stand alone when the rest of the clause is understood: *an non?*, *si non*, *uel non*, *non ego*. As the only remnant, the negator is promoted: it takes the relation of the missing clause (`conj`, `advcl`…). If other constituents remain (*non ego*), the promoted remnant is chosen by the order of [ELL-1](ellipsis.md#rule) (*ego*), and the negator depends on it as `orphan`, like the other remnants. *necne* falls under [INT-4](interrogatio.md#rule).

    **NEG-8.** When a clause has several negators (*non nihil*, *nemo non*, *non nescio*, *neque… non*), each one gets its own analysis under NEG-1 to NEG-6. None are merged, even when the meaning is positive.

    **NEG-9.** Three further cases:

    - *nolo* is a verb (`VERB`): *noli* + infinitive follows the rule for verbs of will (infinitive `xcomp`, [ACI-2](accusativus-cum-infinitivo.md#rule)).
    - In *caue* + subjunctive without a subordinator (*caue facias*), the subjunctive clause is `ccomp` of *caue*.
    - In *haud scio an*, *haud* negates *scio*, and *an* is `mark` of the question ([INT-5](interrogatio.md#rule)).

    **NEG-10.** *minus* used as a mild negation (*minus probari* "not to be approved") remains the adverb *minus* (lemma *parum*, `ADV`), `advmod` of the word it modifies, without `Polarity=Neg`: only the negators of NEG-1 (*non*, *haud*, adverbial *ne*) and *nec* "not even" (NEG-5) are `advmod:neg`. In *si minus* "otherwise", *minus* is the promoted remnant (NEG-7): `advcl`, with *si* as `mark`. *quominus* falls under [UT-1](ut-completiva.md#rule).

    **NEG-11.** *nullus* "not at all" agreeing with a definite subject or object (*is nullus uenit*, *tu nullus affueris*) does not quantify the noun: it negates the action. It is `DET` `advcl:pred` of the verb, like other predicative quantifiers ([PRD-1](praedicatiuum.md#rule)). As an attribute of a noun (*nullus homo uenit*) it is `det`; alone, with no other subject, `nsubj`.

    **NEG-12.** Itemized negation: after a negative word, *neque… neque*, *nec… nec* or *aut… aut* list what it negates (*neminem, neque amicum neque cognatum*). The first item is `appos` of the negative word ([NOM-3](nomen.md#rule)), the others are `conj` of the first, and each *neque* is `cc` of its own item (NEG-5). If the items spell out a clause negated by *non*, the first is `conj:expl` of the word it specifies ([CO-7](coordinatio.md#rule)).

**Tests.**

1. Clausal or local negation? The negation is local in either of two cases:
    - the negated word can be replaced by an antonym (*non magnum* → *paruum*, *haud dubie* → *certe*);
    - a *sed* contrasts that one constituent with another (*non uxor… sed maritus*).

    Otherwise it bears on the clause.
2. Nominal predicate: in *non est bonus*, *bonus* is the predicate (COP-1). Clausal negation therefore depends on *bonus*, wherever it is written.
3. Adverb or conjunction *ne*? If the clause could stand as an independent sentence (an order or a prohibition: imperative or prohibitive subjunctive), *ne* is the adverb. If the clause depends on a verb or expresses purpose, *ne* is the conjunction.
4. *nec* as a coordinator or meaning "not even"? If *nec* can be replaced by *et non* or *neque… neque*, it is a coordinator. If it can be replaced by *ne… quidem*, it means "not even".

**Grounds.**

- Pinkster (I, ch. 8) distinguishes clausal negation (§ 8.2–8.5) from local negation (§ 8.7). In local negation, the negator forms a syntactic unit with the word it modifies, which it usually immediately precedes. A simple adjective can replace *non magnum*: *paruum*. This is the basis of NEG-2 and test 1.
- Negator climbing (§ 8.6) is a matter of meaning: the negation written in the main clause bears on the infinitive clause. Syntax leaves it where it is.
- Pinkster describes:
    - *haud* and *non* in § 8.11;
    - *nec* and *neque*, with their "not even" use, in § 8.12: with no conjunct, `CCONJ` would not fit, and NEG-5 treats it like the other negators, just as *et* "also" is `ADV` (FOC-2);
    - adverb *ne* in § 8.13, distinct from the subordinator *ne* (§ 8.23–8.25);
    - *ne… quidem* in § 8.14, as a focus subjunct bearing on the word in focus, hence NEG-4;
    - adverbial *nihil* in § 8.18.
- Multiple negation is described in § 8.41–8.47. Each negator keeps its own scope, hence NEG-8.
- UD provides the feature `Polarity=Neg` for negation particles, and `PronType=Neg` for negative pronouns, determiners and adverbs.
- Five Latin treebanks out of six use `PART` and `advmod:neg` for *non* (from 99 % in CIRCSE to 100 % in LLCT).
- For Pinkster, *minus* is a mild negation, used at clause level, with an adjective or adverb, and in conditional and elliptical clauses (§ 8.20: *si minus*). It is not a negator in the sense of NEG-1: its lemma stays *parum* (LA-4); hence NEG-10. The treebanks make it `ADV` `advmod` (ITTB 81 times, PROIEL 63).
- NEG-11 follows I, § 8.33 (*is nullus uenit*, Pl. *As.* 408), and II, § 21.23. NEG-12 follows I, § 8.46 (epexegetic negation; *neminem neque amicum neque cognatum*, Ter. *Eu.* 147–148).

**Compared with adnotationes-latinae.** That standard makes *non*, *haud* and adverbial *ne* `PART` `advmod:neg`, and *quidem* `PART` `discourse`. It treats *ne quidem* as a `fixed` expression, which NEG-4 adopts for *ne quidem* written side by side. This page departs from it only for *nec* "not even": `PART`, not `CCONJ` (NEG-5, 22 December 2026). It settles the rest.

## Summary

| Standard | *non* (clausal) | local *non* | prohibitive *ne* | *ne… quidem* | *nec* "not even" |
|---|---|---|---|---|---|
| UD (general rule) | `advmod`, `Polarity=Neg` | on the negated word | `advmod` | — | — |
| [CIRCSE](../normes/circse.md) | `PART` `advmod:neg` on the predicate | on the noun or adjective | `PART` `advmod:neg` | on the enclosed word | `cc` |
| [Perseus](../normes/perseus.md) | `PART` `advmod:neg` | on the negated word | **`ADV` `advmod`** | ***ne* `mark`** | **`CCONJ` `advmod:emph`** |
| [PROIEL (UD)](../normes/proiel-ud.md) | **`ADV` `advmod`** | on the negated word | `ADV` `advmod` | on the enclosed word | **`ADV` `advmod`**; *neque* split into *ne* + *que* |
| [ITTB](../normes/ittb.md) | `PART` `advmod:neg` | on the negated word | — | — | **`CCONJ` `advmod:emph`** |
| [LLCT](../normes/llct.md) | `PART` `advmod:neg` | (rare) | — | — | `cc` |
| [UDante](../normes/udante.md) | `PART` `advmod:neg` | on the negated word | — | — | `cc` |
| [adnotationes-latinae](../normes/adnotationes.md) | not specified | not specified | not specified | not specified | not specified |

### Points of divergence

- **Category.** PROIEL makes *non*, *haud* and *ne* `ADV` `advmod`, with no subtype. These are the only differences on *non*: every other treebank gives `PART` `advmod:neg`.
- **Local negation.** All treebanks sometimes attach *non* to a word that is not the predicate. That word can be an adverb (*non solum*, *non ita*: 664 cases in ITTB), or a noun or adjective (CIRCSE, 72 cases out of 278). LLCT almost never does it (6 cases out of 631), even in contrasts.
- **Prohibitive *ne*.** CIRCSE makes it `PART` `advmod:neg`; Perseus and PROIEL make it `ADV` `advmod`. It is sometimes `SCONJ` `mark` of a root clause, as if it were in a subordinate clause.
- ***nec* "not even".** Perseus and ITTB use `advmod:emph` (105 cases in ITTB), which makes it a focus particle rather than a negator. PROIEL splits *neque* into *ne* + *que* and makes *ne* `ADV` `advmod` (506 cases on a `conj`).
- **Bare negation.** ITTB makes *non* the conjunct of an alternative question or alternative (*an non*, *uel non*: `conj`, 61 cases). UDante uses `orphan`.
- **Negative words.**
    - *numquam* and *nondum* are `advmod:tmod` in CIRCSE, `advmod:emph` in ITTB, and `advmod` elsewhere.
    - *nemo* is `NOUN` in Perseus.

## Frequencies

Each negator *non*, *haud* or adverb *ne* is counted. Three uses of *ne* are left out: the conjunction *ne* (`mark`), the enclitic *-ne*, and the *ne* of a split *neque*.

Analysis: the category and relation of the negator, then the nature of its head. A verb, or a word with a copula or a subject, counts as "predicate". Any other category signals local negation or a verbless clause.

--8<-- "negatio-frequences.en.md"

## Examples

Highlighted words are the negator and its head. The last three examples show:

- local contrastive negation in CIRCSE (*non uxor… sed maritus*);
- *ne* as `ADV` in Perseus;
- *non* as the conjunct of an alternative in ITTB.

--8<-- "negatio-exemples.en.md"
