# Prepositions

*in urbem*, *mecum*, *magna cum laude*, *Tauro tenus*, *honoris causa*, *multis post annis*, *ante et post brumam*, *usque ad mortem*: in UD, a preposition is a function word. It depends as `case` on the noun it governs, and that noun carries the relation of the phrase (`obl`, `nmod`, `obl:lmod`…). The Latin treebanks all apply this principle before a nominal. They diverge on:

- *mecum* (fused or split);
- *causa* and *gratia*;
- prepositions used without a complement (*ante*, *post*, *contra*, *supra*);
- *usque*.

## Rule

!!! abstract "Standard"
    **PRE-1.** A preposition is `ADP`, with the feature `AdpType=Prep`. It depends as `case` on the head of the noun phrase it governs: the noun, pronoun or nominalised word, never an adjective or determiner in that phrase. Before a clause, it is `mark` (PRE-7). The head carries the relation of the phrase.

    The position of the preposition changes nothing. In *magna cum laude*, *cum* is `case` of *laude*; in *qua de causa*, *de* is `case` of *causa*.

    **PRE-2.** A postposition gets the same analysis, with `AdpType=Post`: *tenus* (*Tauro tenus*), *uersus* (*Romam uersus*). A preposition placed after its complement keeps `Prep` (*quem contra*, *his de rebus*).

    *cum* fused with a pronoun (*mecum*, *tecum*, *secum*, *nobiscum*, *uobiscum*, *quocum*, *quacum*, *quicum*, *quibuscum*) forms a multiword token, like the enclitics ([CO-3](coordinatio.md#rule)): *me* + *cum*. The pronoun carries the relation of the phrase, and *cum* is its `case` (`AdpType=Post`).

    **PRE-3.** *causa*, *gratia* and *fine* / *fini* ("for the sake of", "as far as") with a genitive remain `NOUN`. They take the relation of the phrase, usually `obl`, and the genitive depends on them as `nmod`: *honoris causa*, *huius rei gratia*.

    In *mea causa* and *tua gratia*, the possessive is `det` ([POS-2](possessiuus.md#rule)). *ergo* (+ genitive, "because of") is `ADP` `case` (`AdpType=Post`).

    **PRE-4.** The same word can be a preposition or an adverb: *ante*, *post*, *contra*, *circa*, *circum*, *prope*, *iuxta*, *supra*, *infra*, *intra*, *extra*, *ultra*, *citra*, *coram*, *pone*, *subter*, *super*, *propter*, *praeter*, *secundum*, *usque*, *clam*, *palam*, *aduersus* (*aduersum*), *circiter*, *subtus*, *simul*, *procul*, *foras*, *foris*. Use decides. If it governs a case form, it is `ADP` `case`. Otherwise it is `ADV`, with the adverb relations:

    - `advmod:tmod` in the sense of time (*paulo ante*, *post* "afterwards");
    - `advmod:lmod` in the sense of place (*circa*, *supra*, *infra*, *prope* "nearby");
    - `advmod` otherwise (*contra* "in return", *iuxta* "likewise").

    In *multis post annis* and *paucis ante diebus*, the ablative of measure depends on the adverb *post* / *ante* as `obl`, and the adverb is `advmod:tmod` of the verb. *ad* and *circiter* before a number (*ad quadraginta*, *occisis ad hominum milibus quattuor*) are degree adverbs: `ADV` `advmod` of the number. So are *plus*, *amplius*, *minus*, *longius* and *propius* before a number without *quam* (*cum equis plus quingentis*): they govern no case, and the number keeps the case of its function.

    **PRE-5.** *usque* or *inde* before a preposition (*usque ad mortem*, *usque in finem*, *inde a principio*) is `ADV` `advmod` of the noun governed by that preposition. Before a noun without a preposition (*usque Romam*, and in Late Latin *inde* + ablative), it falls under PRE-4 and is `ADP` `case`. For *usque quaque*, *usquequo* and *adusque*, see the page on fixed expressions.

    **PRE-6.** A preposition before an adverb (*ex inde*, *de repente*, *a foris*, *in perpetuum*, *de improuiso*) depends on that word as `case`. The word keeps its category, and the phrase takes the word's relation (`advmod`, `advmod:lmod`, or `obl` for a nominalised adjective). Adverbs written as one word (*abhinc*, *deinde*, *interea*, *postea*, *quamobrem*) are not split.

    **PRE-7.** A preposition that introduces a clause is `mark` of the clause's predicate, not `case` ([GEN-11](principia.md#rule)). It remains `ADP`. This is the case before:

    - an infinitive (*inter ualere et aegrotare*);
    - an autonomous relative clause (*praeter quos nominaui*) or a *quod* clause (*praeter quod*);
    - a dominant participle or predicate (*ab urbe condita*, *ante me censorem*, [PTC-3](participium.md#rule), [PTC-6](participium.md#rule)), and the dating participle of Late Latin (*post traditam*);
    - a gerund or gerundive ([GER-3](gerundium-gerundivum.md#rule)).

    The group is `advcl` if it is an adjunct, `acl` if it complements a noun. If the verb or adjective requires it, it is `ccomp`, or `xcomp` for a gerund or an infinitive without a subject of its own ([GER-4](gerundium-gerundivum.md#rule)). When a pronoun carries the clause (*pro eo quod*), the preposition is `case` of the pronoun, which is `obl`, and the clause is its `acl` ([QQ-3](quod-quin.md#rule)).

    A preposition followed by *quam* (*antequam*, *postquam*, *priusquam*) is a compound subordinator ([CIR-5](circumstantiales.md#rule)), even when written as two words.

    **PRE-8.** When two coordinated prepositions govern a single noun (*ante et post brumam*), the first is `case` of the noun, the second is `conj` of the first, and the conjunction is `cc` of the second. A preposition that is not repeated before coordinated nouns (*in urbe et agris*) depends only on the first conjunct ([CO-4](coordinatio.md#rule)).

    **PRE-9.** A measure with a prepositional phrase (*milibus duobus ultra eum*, *citra Veliam milia passuum III*, *paucis diebus ante Kalendas*) gives the distance from the landmark. It depends as `obl` on the noun governed by the preposition, which cannot have dependents of its own. With the adverbs *ante* and *post*, it depends on the adverb (PRE-4).

**Tests.**

1. Preposition or adverb? If the following word can be removed without making the sentence ungrammatical, and the word governs no case form, it is an adverb. Otherwise it is a preposition.
2. *causa*: noun or postposition? *causa* keeps the agreement of the possessive (*mea causa*, *sua causa*), hence `NOUN`, wherever it stands.
3. Fused *cum*? In *mecum* and *quibuscum*, split. When *cum* is written separately (*cum quibus*), do not merge.

**Grounds.**

- Pinkster (I, § 12.23) defines the prepositional phrase as a unit neither of whose two elements can be omitted. `case` captures this, making the noun the head.
- He uses "preposition" for prepositions, postpositions, and words that can occupy either position.
- Many prepositions have an adverb homonym (§ 12.24). *clam* "without the knowledge of" and *palam* "in the presence of" are among them (§ 3.23), hence their place in PRE-4, as in [LA-5](../lemmatisatio/aduerbia.md#regles). His criterion is use with or without a case form, hence PRE-4. *ad* and *circa* "about" before a number are degree adverbs.
- Two prepositions can govern the same noun (*ante et post brumam*, § 12.23), hence PRE-8.
- *causa* and *gratia* (§ 12.24, § 12.27) are grammaticalised ablatives, in which the genitive is explained as a noun's complement. They keep the agreement of the possessive, which is the basis of PRE-3.
- *ergo* + genitive is the only true preposition with the genitive (§ 12.27).
- UD attaches prepositions and postpositions as `case` to the head of the noun phrase, and as `mark` to the predicate of the clause they introduce (PRE-7). Before an infinitive, ITTB and LLCT use `mark`. The feature `AdpType` distinguishes `Prep` from `Post`.
- The [adnotationes-latinae](../normes/adnotationes.md) standard gives `AdpType=Prep` and splits multiword tokens.
- In *On Latin Adverbs* (1972, § 9.1), Pinkster makes the government of a case the only criterion separating prepositions from adverbs. *ad* "about" (*occisis ad hominum milibus quattuor*, where the ablative is that of the ablative absolute), *praeter*, *prope* and *iuxta* are therefore adverbs when they govern nothing. *plus* in *cum equis plus quingentis* is also an adverb, comparable with *fere* (n. 6).
- *usque* and *inde* before a preposition are described in I, § 10.35 (*inde a principio*, Pl. *Bac.* 1006). PRE-9 follows I, § 10.3 (appendix): the extent specifies an expression of relative position.

**Compared with adnotationes-latinae.** This page follows the standard (`case`, `AdpType`, multiword tokens) and settles its borderline cases (PRE-3 to PRE-8). It does not depart from it.

## Summary

| Standard | *mecum* | *honoris causa* | *ante* with no complement | *usque ad* | *post* + dating participle |
|---|---|---|---|---|---|
| UD (general rule) | multiword token, `case` | — | `ADV` | `advmod` or `fixed` | `case` |
| [CIRCSE](../normes/circse.md) | split, `case` | — | `ADV` `advmod:tmod` | `ADP` `case` | `case` |
| [Perseus](../normes/perseus.md) | split, `case` | `NOUN` `obl` | `ADV` `advmod:tmod` | `ADV` `advmod` | `case` |
| [PROIEL (UD)](../normes/proiel-ud.md) | split, `case` | `NOUN` `obl` | `ADV` `advmod` | **`ADV` `advmod`** | `case` |
| [ITTB](../normes/ittb.md) | **fused, `PRON` `obl`** | `NOUN` `obl` | — | **`ADP` `case`** (two `case`) | `case` |
| [LLCT](../normes/llct.md) | **fused, `NOUN`** | `NOUN` `nmod` (*Dei gratia*) | — | **`ADV` `case`** | **`ADP` `mark`** |
| [UDante](../normes/udante.md) | split, `case` | `NOUN` `obl` | `ADV` `advmod:tmod` | `ADP` `case` | `case` |
| [adnotationes-latinae](../normes/adnotationes.md) | split | not specified | not specified | not specified | not specified |

### Points of divergence

- ***mecum*.** CIRCSE, Perseus, PROIEL and UDante split it (*me* + *cum*). ITTB leaves the word whole and makes it `PRON` `obl` (38 cases); LLCT makes it `NOUN` (79 cases).
- ***causa*, *gratia*.** Every treebank leaves them `NOUN`, which PRE-3 follows. Pinkster classes them as prepositions, but the agreement of the possessive argues against this.
- **Prepositions with no complement.** Every treebank makes *ante* and *post* with no complement adverbs. ITTB tags *supra* "above" as `ADV` `advmod` (633 cases), and LLCT as `ADV` `fixed` in *supra scriptus* (968 cases).
- ***usque*.** PROIEL and Perseus make it an adverb (`ADV` `advmod`, 141 cases in PROIEL). ITTB and UDante make it a second preposition (`ADP` `case`), so that the noun has two `case` dependents. LLCT mixes `ADV` `case` and `ADP` `case`.
- ***post* + participle.** LLCT makes *post* the `mark` of a dating participle (*post traditam completa*, 412 cases), because *traditam* has the value of a clause ("after it was handed over"). The standard does the same (PRE-7). PROIEL keeps `case`.

## Frequencies

Three cases are counted:

- *cum* fused with a pronoun (*mecum*) or split (*me* + *cum*);
- *causa* and *gratia* in the ablative with a genitive, without a preposition;
- prepositions with an adverb homonym (*ante*, *post*, *contra*, *circa*, *circum*, *prope*, *supra*, *infra*, *intra*, *extra*, *iuxta*, *ultra*, *citra*, *coram*, *pone*, *subter*, *usque*, *tenus*, *propter*, *secundum*).

Analysis: category and relation.

--8<-- "praepositiones-frequences.en.md"

## Examples

Highlighted words are the preposition (and, for *mecum*, the pronoun). The selection favours adverbial uses. The last three examples show:

- fused *nobiscum* in ITTB;
- *huius rei gratia* in PROIEL;
- *post* as `mark` of a participle in LLCT.

--8<-- "praepositiones-exemples.en.md"
