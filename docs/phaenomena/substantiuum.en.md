# Adjectives and participles used as nouns

*Omnia haec mala* "all these evils", *uidit ferum* "he saw the beast", *iussa perferre* "to carry out the orders", *coniugis, nati, patris* "of the son": an adjective or participle used on its own stands for a noun. The dictionary often gives it an entry of its own (*malum*, *fera*, *iussum*, *natus*), sometimes a mere cross-reference (*mălum, i, v. malus*). Should it be annotated as a noun, under that lemma, or as the adjective or verb it comes from?

## Rule

!!! abstract "Standard"
    **SUB-1.** An adjective or participle used as a noun is `NOUN`, under the noun's lemma, if the Vocabularium has a noun entry for that sense ([LS-6](../lemmatisatio/substantiua.md)). An entry drawn from a bare Lewis & Short cross-reference is enough (*mălum, i, v. malus*). Examples: *malum*, *bonum*, *fera*, *iussum*, *mandatum*, *natus* "son", *amicus*, *uicinus*, *superi*. A few very common nouns that the Vocabularium records only as adjectives or participles are `NOUN` when they stand alone and `ADJ` with a noun, under the same lemma: *senex*, *adulescens*, *ueteranus*, *amans* "lover", *oriens*… (closed list in [LS-6](../lemmatisatio/substantiua.md)).

    **SUB-2.** Otherwise it keeps the category (`ADJ`, `VERB` or `DET`) and the lemma of the adjective or verb. It takes the relation of its function (`nsubj`, `obj`, `obl`…): *fortes fortuna adiuuat*, *miseri*, *omnia*.

    **SUB-3.** Substantival plurals of the quantifiers of [DET-1](determinans.md#rule) are `DET`, under the lemma of the singular, even when Lewis & Short or the Vocabularium gives them a noun entry (an exception to SUB-1 and to [LS-3](../lemmatisatio/substantiua.md)): *omnes*, *omnia* ⇒ *omnis*; *cuncti*, *cuncta* ⇒ *cunctus*; *multi*, *multa* ⇒ *multus*; *pauci*, *pauca* ⇒ *paucus*; *ceteri*, *cetera* ⇒ *ceterus*; *reliqui* ⇒ *reliquus*; *plerique* ⇒ *plerusque*; *nonnulli* ⇒ *nonnullus*; *complures* and *aliquot*, which have no singular, keep their form. They are never `NOUN`. Homographs with an unrelated sense keep their own entry: *multa* "fine" (`NOUN`), *ceterum* "besides", a `CCONJ` coordinator ([PAR-1](particulae.md#rule)).

    **SUB-4.** An infinitive, adverb, prepositional phrase or quoted word used as a noun. With a neuter determiner or adjective (*hoc ridere meum*, *mane nouum*, *istud "fortasse"*), it is the head, keeps its category and lemma, and takes the relation of its function (`csubj` or `ccomp` for the infinitive, `nsubj`, `obj`… for the others, [OR-7](oratio.md#rule)). The determiner is its `det`, the adjective its `amod`. If the determiner refers to an understood noun whose gender and number it has (*illum cum armis aureis*, *illa supra*), the determiner is the head: the phrase is its `nmod`, the adverb its `advmod`.

**Tests.** Open the Lewis & Short article. If a noun entry matches the sense of the passage, apply SUB-1. If there is only the adjective, or if the passage does not have the sense of the noun entry, apply SUB-2. For example, *mala* "bad things" does not match the entry *malum* "misfortune".

**Grounds.**

- Pinkster (I, § 3.5) describes the "substantively used" adjective. Its number and case no longer depend on agreement, and its gender refers to sex or to generic reference. It is a use of the adjective, which remains an adjective (although *vicinus* in his example (b) is a lexicalized noun).
- The standard separates the two cases with an external, checkable criterion: the dictionary entry. A lexicalized noun is `NOUN`; an occasional use stays `ADJ`.
- CIRCSE, ITTB and LLCT follow the dictionary (86 to 94 % `NOUN`). The rule departs from them only for occasional uses, which it leaves in the adjective's category, as Perseus and PROIEL do.
- SUB-3 makes an exception to the dictionary criterion for quantifiers:
    - **Pinkster treats them as quantifiers, not nouns.** In § 11.11 (*Substantival use of quantifiers*), *multi*, *pauci*, *plerique* used as the head of a noun phrase remain quantifiers, and a determiner can modify them: *ex illis paucis* (Fron. Str. 4.6.1). In § 11.157 he treats *omnes*, *omnia*, *cuncti*, *cuncta* likewise, as the substantival use of the "quantifying pronouns" *omnis* and *cunctus*.
    - **Their noun entry does not mark another word.** The sense it gives ("the few", "all things", "the many") is that of the substantival use itself. SUB-1's criterion aims instead at a change of lexeme (*bonum* "the good", *natus* "son").
    - **The treebanks are almost unanimous.** These substantival forms are `DET` (`ADJ` or `PRON` in PROIEL) under the singular: *omnia* 1,407 times. `NOUN` appears only in a few dozen Perseus cases (*omnia* 10, *omnes* 7, *multa* 4) and once in CIRCSE (*multi*).

SUB-4 follows I, § 11.8 (infinitive) and 11.21–11.23 (prepositional phrase, adverb, other expressions used as heads).

**Compared with adnotationes-latinae.** The rule is the same (decision 11), except for the nouns in the LS-6 list (*senex*, *adulescens*), added on 22 December 2026. It adds the sense condition (the passage must have the sense of the noun entry) and the case of the plurals of quantifiers, which decision 16 already classes as `DET`.

## At a glance

| Standard | Part of speech | Lemma |
|---|---|---|
| [CIRCSE](../normes/circse.md) | **NOUN** (94%) | **the noun**: *malum*, *fera*, *natus*, *superi* |
| [Perseus](../normes/perseus.md) | mostly ADJ or VERB, sometimes NOUN | the adjective or verb: *malus*, *ferus*, *iubeo*, *nascor*; but *omnia*, *omnes* as NOUN under their own lemma |
| [PROIEL (UD)](../normes/proiel-ud.md) | mostly ADJ or VERB (67%) | the adjective or verb, except well-established nouns (*mandatum*) |
| [ITTB](../normes/ittb.md) | **NOUN** (86%) | the noun: *bonum*, *malum* |
| [LLCT](../normes/llct.md) | NOUN (82%) | the noun: *mandatum*, *debitum* |
| [UDante](../normes/udante.md) | split: NOUN (52%), ADJ (38%) | split |
| [LDT](../normes/ldt.md) | the category of the adjective (`a`) or participle (`v`) | the adjective or verb |
| [PROIEL](../normes/proiel.md) | `A-` or `V-`; `Nb` for established nouns | the adjective or verb |
| [adnotationes-latinae](../normes/adnotationes.md) | NOUN if Lewis & Short has a noun entry, cross-references included; otherwise ADJ (decision 11) | the dictionary noun |

### Points of divergence

- **Dictionary or form.** CIRCSE, ITTB and LLCT follow the dictionary: a word with a noun entry is NOUN under that lemma, even when the entry is only a cross-reference (*mălum, i, v. malus*). Perseus and PROIEL follow the form: *mala* "evils" stays ADJ under *malus*, *iussa* stays VERB under *iubeo*. The lemma *malum* as NOUN occurs 6 times in Perseus, 70 times in CIRCSE, which has only 10 ADJ *malus*.
- **Perseus is not consistent.** It makes some plurals NOUN under a lemma of their own (*omnia*, *omnes*, *multa*, *pauca*), but leaves *mali*, *ferae* or *bonum* as ADJ. The Sallust survey had shown the same wavering (*mortalis* ADJ 9 times, NOUN once).
- **Participles used as nouns.** *iussum*, *monitum*, *mandatum*, *debitum*, *natus* "son": VERB under the verb in Perseus and PROIEL, with a nominal relation (`obj`, `nmod`); NOUN under the noun in CIRCSE, LLCT and in the adnotationes-latinae standard when Lewis & Short has the entry.
- **Consequence for evaluation.** Between a standard that follows the dictionary and a treebank that follows the form, each such word counts as two errors, of part of speech and of lemma: 31 of each on the adnotationes-latinae poetry control set (Propertius, Phaedrus, Ovid, Virgil).

## Frequencies

Each word of the following list used as a noun (subject, object, oblique, `nmod`, `conj`, `appos` or vocative; not `amod` or `det`), under the noun's lemma or the source word's, when its form fits the noun: *malum* (*malus*), *bonum* (*bonus*), *fera* (*ferus*), *superi* (*superus*), *planum* (*planus*), *cauum* (*cauus*), *penetrale* (*penetralis*), *natus* (*nascor*), *monitum* (*moneo*), *iussum* (*iubeo*), *mandatum* (*mando*), *debitum* (*debeo*). Analysis: part of speech, and own lemma (the noun) or source lemma.

--8<-- "substantiuum-frequences.en.md"

## Examples

The highlighted word is the adjective or participle used as a noun.

--8<-- "substantiuum-exemples.en.md"
