# Fixed expressions and compound subordinators

*quam ob rem*, *quem ad modum*, *nihilo minus*, *me hercule*, *id est*, *simul ac*, *postea quam*, *etiam si*, *ne quidem*, but also *una cum*, *res publica*, *ita quod*, *eo quod*, *quod si*, *usque ad*, *qui supra*: some word sequences work as a single grammatical word. UD links them with `fixed`: the first word is the head and the others depend on it with no internal structure. The relation is only right if the sequence really is fixed. The treebanks use it very unevenly:

- Perseus and UDante have none;
- CIRCSE has one;
- PROIEL has 462;
- LLCT has 2,460, mostly in charter formulas (*qui supra*, *una cum*, *id est*).

This page gives the criterion and the closed list.

## Rule

!!! abstract "Standard"
    **FIX-1.** `fixed` is used only for a sequence of adjacent words that fills the role of a single grammatical word (adverb, subordinator, preposition, connective, interjection) and whose parts cannot be inflected, modified or separated. The only exception to the lack of inflection is *nescio quis* and its variants, where *quis* declines (*nescio quem*, [INT-7](interrogatio.md#rule)). The first word is the head: it takes the relation of the whole expression, and each following word depends on it directly as `fixed`, with no other dependents. Each word keeps its own category and lemma. The only exception to adjacency: *-cumque*, *-libet* and *-uis* separated from their pronoun ([ORD-5](ordo.md#rule)).

    **FIX-2.** Closed list of `fixed` expressions:

    - relative or interrogative adverbs written as several words: *quam ob rem*, *qua re*, *qua propter*, *quo modo*, *quem ad modum*, with the relation of the matching single word (*quare* `advmod`, *quemadmodum* `mark` under [COR-1](correlatiuae.md#rule));
    - adverbs and connectives: *nihilo minus*, *nihilo setius*, *id est*, *hoc est* "that is" ([PAR-5](particulae.md#rule)), *ut puta*, *uerbi gratia*, *exempli gratia*, *exempli causa* "for example", *usque quaque*, *ad usque* ([PRE-5](praepositiones.md#rule)), *mirum quam*, *mirum quantum*, *nimium quantum*, *incredibile quantum*, *immane quantum*, *sane quam*, *admodum quam*, *nimis quam*, *mire quam* "extremely" ([CMP-7](comparatio.md#rule));
    - oaths written as two words: *me hercule*, *me hercle*, *me dius fidius* (relation `discourse`, [VOC-3](uocatiuus.md#rule));
    - compound subordinators written as several words: *simul ac*, *simul atque*, *ut primum*, *postea quam*, *ante quam*, *prius quam*, *etiam si*, *tam etsi* ([CIR-5](circumstantiales.md#rule));
    - *ne quidem* written side by side ([NEG-4](negatio.md#rule));
    - *nescio quis* and its variants used as indefinites ([INT-7](interrogatio.md#rule));
    - Late Latin double prepositions (*de inter*, *de sub*, *de post*, *in ante*): the first preposition is the head and `case` of the noun, and the second is `fixed`. *in ante diem* in a date is not one of them ([NP-6](nomina.md#rule));
    - *-cumque*, *-libet* and *-uis* separated from their pronoun or adverb (*quae me cumque*): [ORD-5](ordo.md#rule).

    **FIX-3.** Sequences with a part that inflects or can be modified are not `fixed` (except *nescio quis*, FIX-1). They receive their ordinary analysis:

    - compound nouns (*res publica*, *rei publicae*, *ius iurandum*, *pater familias*, *senatus consultum*): `amod` or `nmod` ([NOM-1](nomen.md#rule)), and `acl` for *iurandum*, which is a gerundive ([GER-6](gerundium-gerundivum.md#rule));
    - correlative + subordinator (*ita ut*, *ita quod*, *sic quod*, *eo quod*, *propterea quod*, *simul cum*, *tunc cum*, *statim ut*): the correlative is `advmod` of the main predicate, or `advmod:tmod` if it is an adverb of time (*simul*, *tunc*, *statim*: [LT-3](loca-tempora.md#rule)), and the subordinator is `mark` of its clause ([CIR-4](circumstantiales.md#rule), [COR-8](correlatiuae.md#rule));
    - preposition + pronoun + *quod* (*in eo quod*, *pro eo quod*, *in tantum quod*): *eo* (*tantum*) is `obl` and the clause is `acl` of *eo* ([CIR-5](circumstantiales.md#rule), [QQ-3](quod-quin.md#rule));
    - *usque ad*, *usque in*: [PRE-5](praepositiones.md#rule);
    - *una cum* "together with": *una* is `ADV` `advmod` of the noun governed by *cum*;
    - *non nulli* and *non numquam* written separately: *non* is `advmod:neg` ([NEG-8](negatio.md#rule));
    - *magno opere*, *tanto opere*, *quanto opere*, *summo opere*, *maximo opere* in two words, which another word can separate (*magno se opere*): *opere* is `NOUN` `obl`, the adjective `amod` or `det` (*magnopere* in one word is `ADV` `advmod`);
    - *sicut et*, *siue et*, *simul et*, *necnon et*: *et* "also" is `ADV` `advmod:emph` of the following word.

    **FIX-4.** *quod* before *si*, *nisi*, *ubi*, *cum*, *ut* or *utinam* at the start of a sentence (*quod si…*, *quod ubi…*) is a connective. It is `PART` (lemma *quod*) and depends on the main predicate as `discourse` ([PAR-3](particulae.md#rule)). It is neither a pronoun nor a subordinator, and it does not form a fixed expression with *si*.

    **FIX-5.** Charter formulas:

    - *qui supra* "aforesaid" is a verbless relative clause ([ELL-1](ellipsis.md#rule)): *qui* is its head, *supra* depends on it as `orphan`, and the group is `acl:relcl` of the noun;
    - *iam dictus*, *supra dictus*, *praedictus*, *suprascriptus*: the participle is `VERB`, under the verb's lemma (*dico*, *praedico*, *suprascribo*), and `acl` of the noun ([PTC-1](participium.md#rule)): none of them is `ADJ` by default in the [PTC-5](participium.md#rule) list. An adverb written separately is `advmod` of the participle;
    - *qui fuit*, *qui uocatur* + noun: an ordinary relative clause.

**Tests.**

1. Fixed or analysable? Inflect the first word (*res publica* → *rei publicae*), insert a word, or replace a part with a synonym (*qua de re*). If any of these is possible, the sequence is not fixed.
2. One word or two? If editions also write the same expression as one word (*quare*, *quemadmodum*, *postquam*, *etsi*, *nihilominus*, *mehercule*), it is `fixed` when written as several words.

**Grounds.**

- Pinkster declines to describe *nescio quis* as an indirect question: it is an indefinite expression, often printed as one word, with no influence on the mood (I, § 7.135). Hence the exception in FIX-1.
- Pinkster treats *quam ob rem* as a relative adverb of reason, like *quare* and *cur* (II, § 18.39). Hence the first line of FIX-2 and test 2.
- Two-word compound subordinators (*postea quam*, *simul ac*) are described together with their one-word forms (§ 16.7–16.18).
- More or less fixed noun + genitive or noun + adjective combinations (*res publica*, *pater familias*) remain noun phrases with regular order and inflection (§ 23.79 and Table 23.11). Hence FIX-3.
- *quod* before *si* or *ubi* is a connective that grew out of the connecting relative: it cannot combine with *nam* or *igitur* (§ 24.22). Hence FIX-4.
- UD keeps `fixed` for grammaticalised expressions, always head-first and with no internal dependents.
- The adnotationes-latinae standard cites *quam ob rem* and *ne quidem*.
- *magno opere* is given as a separable phrase in § 10.67 (I).

**Compared with adnotationes-latinae.** That standard gives *quam ob rem* and *ne quidem* as examples of `fixed`. This page draws up the full list without departing from it.

## Summary

| Standard | *quam ob rem*, *quo modo* | *postea quam*, *simul atque* | *res publica* | *ita quod* | *una cum* | *qui supra* |
|---|---|---|---|---|---|---|
| UD (general rule) | `fixed` | `fixed` | `amod` | — | — | — |
| [CIRCSE](../normes/circse.md) | analysed | **analysed** | — | — | — | — |
| [Perseus](../normes/perseus.md) | **analysed** | — | analysed | — | — | — |
| [PROIEL (UD)](../normes/proiel-ud.md) | `fixed` | `fixed` | analysed | — | — | — |
| [ITTB](../normes/ittb.md) | — | — | — | **`fixed`** | — | — |
| [LLCT](../normes/llct.md) | — | — | — | — | **`fixed`** | **`fixed`** |
| [UDante](../normes/udante.md) | ***qua re* analysed** | — | — | analysed | — | — |
| [adnotationes-latinae](../normes/adnotationes.md) | `fixed` | not specified | not specified | not specified | not specified | not specified |

### Points of divergence

- **Expressions written as several words.** CIRCSE, Perseus and UDante analyse *quam ob rem*, *qua re*, *simul atque* or *ut primum* word by word. UDante does so for *qua re* 38 times.
- **Correlative + subordinator.** ITTB fixes *ita quod* (60 cases), *sic quod*, *simul cum* and *simul dum*.
- **Charter formulas.** LLCT fixes *qui supra* (956 cases), *una cum* (539), *id est* (431), *usque in* and *iam dictus*. The rule agrees for *id est* and analyses the others.
- **Compound numbers.** PROIEL fixes *uiginti quattuor*, which [NUM-3](numeri.md#rule) links with `flat`.

## Frequencies

Each adjacent occurrence of an expression from the FIX-2 and FIX-3 lists is counted. The expression counts as "fixed" if every word after the first depends on it as `fixed`, and as "analysed" otherwise.

--8<-- "fixed-frequences.en.md"

## Examples

Highlighted words make up the expression. The last three examples show *una cum* fixed in LLCT, *quo modo* fixed in PROIEL and *ita quod* fixed in ITTB.

--8<-- "fixed-exemples.en.md"
