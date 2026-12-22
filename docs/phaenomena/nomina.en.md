# Proper names and abbreviations

*Pontio Pilato*, *Clodii Macri*, *Iesu Christi*, *Dantes Alagherii*, *Marcus Marci filius*, *Forum Iulii*, *M. Tullius*, *a. d. III Kal. Apr.*, *M. Messala M. Pisone consulibus*: a proper name can span several words, and texts abbreviate first names, months and formulas.

UD attaches the parts of a proper name with no internal structure as `flat:name`, headed on the left. The treebanks with many names (Perseus, PROIEL, UDante) follow this principle. ITTB and LLCT use `nmod`, and CIRCSE sometimes coordinates. Abbreviations are marked (`Abbr=Yes`) only in ITTB and UDante.

## Rule

!!! abstract "Standard"
    **NP-1.** A proper name made of several proper nouns in the same case, with no internal syntactic structure, is headed by its first word. The following words depend on it as `flat:name`, and all are `PROPN`. This covers:

    - first name, family name and cognomen (*Gaius Iulius Caesar*, *Clodius Macer*, *Pontius Pilatus*);
    - name and surname (*Simon Petrus*, *Iesus Christus*, *Ugolinus Bucciola*).

    The head carries the relation of the whole name.

    **NP-2.** A genitive element expressing descent or belonging (*Dantes Alagherii*, *Hannibal Gisgonis*, *Caecilia Metelli*) is not a part of the name in the same case. It is `nmod` of the name ([NOM-1](nomen.md#rule)). *filius*, *filia*, *uxor* in *Marcus Marci filius* are `appos` of the name ([NOM-3](nomen.md#rule)), and the genitive is `nmod` of *filius*.

    **NP-3.** A proper name with internal structure keeps that structure, with `PROPN` on its proper-noun words: *Forum Iulii* (*Iulii* `nmod`), *Aquae Sextiae* (*Sextiae* `amod`, `ADJ`), *Sanctus Petrus* (*Sanctus* `amod`).

    A cognomen capitalised by the edition (*Alexander Magnus*, *Scipio Africanus*) is `PROPN` `flat:name`. An adjective written in lower case (*Alexander magnus*) is `amod`.

    **NP-4.** A common noun joined to a proper name (*Pontio Pilato praesidi*, *Andrea clerico*, *rex Ptolemaeus*) falls under apposition ([NOM-3](nomen.md#rule)). Two people named in a row, with or without a conjunction (*Castorem Pollucemque*), are coordinated: `conj` ([CO-1](coordinatio.md#rule)).

    **NP-5.** An abbreviated word (*M.*, *C.*, *Cn.*, *Kal.*, *Id.*, *Non.*, *a. d.*, *cos.*, *cap.*, *S.P.Q.R.*) keeps its written form in FORM, full stop included. It receives the lemma, category and features of the full word, plus `Abbr=Yes`, and the relation that word would receive. A multiword initialism written as one token (*S.P.Q.R.*) is a single token, not split: `PROPN` if it names an entity (*S.P.Q.R.*), `NOUN` otherwise (*S.C.* "decree of the senate").

    **NP-6.** Dates:

    - *Kalendis Ianuariis*, *Idibus Martiis*: the day noun is `obl:tmod` of the verb, and the month name, an adjective, is its `amod`;
    - *ante diem tertium Kalendas Apriles* (*a. d. III Kal. Apr.*): *diem* is `obl:tmod` of the verb, *ante* is its `case`, *tertium* (or *III*) its `amod` ([NUM-5](numeri.md#rule)), *Kalendas* its `nmod`, and *Apriles* `amod` of *Kalendas*. The date can itself be governed by another preposition (*in ante diem V Kalendas Nouembris*, *ex ante diem*): this one is also `case` of *diem*, and *ante* stays `case`;
    - *pridie Kalendas Ianuarias*, *postridie Idus*: *pridie* is an adverb, `ADV` `advmod:tmod` of the verb ([LT-3](loca-tempora.md#rule)), and the day noun it governs is its `obl`;
    - a consular date (*M. Messala M. Pisone consulibus*) is an ablative absolute ([ABS-1](ablativus-absolutus.md#rule)): *consulibus* is the `advcl:abs` head, and the consuls' names are its `nsubj`, coordinated with each other.

**Tests.**

1. `flat:name` or `nmod`? If the two proper nouns are in the same case and together name a single person or place, it is `flat:name`. If they are in different cases, it is `nmod`.
2. One person or two? If *et* can be inserted without changing the meaning, there are two people (`conj`). *Castor Pollux* names two gods, and the test shows it.

**Grounds.**

- Pinkster describes proper names within the noun phrase (I, ch. 11) and the combinations of nouns that look like appositions (§ 11.81, § 11.89).
- A proper name and a noun of office form a restrictive apposition (§ 11.81). Hence NP-4.
- In *pridie Kalendas Ianuarias* he takes *pridie* as an adverb governing a noun phrase, not a preposition, since it is normally used without a case form; he finds the accusative *Kalendas* hard to explain, there as in *ante diem tertium Kalendas* (I, § 12.24).
- UD provides `flat:name` for multiword person names, headed on the left, and ordinary syntactic analysis for names with internal structure. It provides `Abbr=Yes` for abbreviations, whose written form is kept.
- The treebanks that annotate the most compound names use `flat:name`: PROIEL 452 same-case cases out of 480, Perseus 17 out of 17.
- The date governed by a second preposition is described in II, § 23.6 (Cic. *Catil.* 1.7), and I, § 10.29.

**Compared with adnotationes-latinae.** That standard covers neither compound names nor abbreviations. This page does not depart from it.

## Summary

| Standard | *Pontius Pilatus* | *Iesu Christi* | *Dantes Alagherii* | *Castorem Pollucemque* | abbreviation |
|---|---|---|---|---|---|
| UD (general rule) | `flat:name` | `flat:name` | `nmod` | `conj` | `Abbr=Yes` |
| [CIRCSE](../normes/circse.md) | `flat:name` | — | `nmod` | `conj` | — |
| [Perseus](../normes/perseus.md) | `flat:name` | `flat:name` | **`flat:name`** | — | — |
| [PROIEL (UD)](../normes/proiel-ud.md) | `flat:name` | `flat:name`; sometimes `nmod` | `nmod` | `conj` | **`ADV` `fixed`**, no `Abbr` |
| [ITTB](../normes/ittb.md) | — | **`nmod`** | — | — | `Abbr=Yes` |
| [LLCT](../normes/llct.md) | **`nmod`** or `flat` | **`nmod`** | `nmod` | — | — |
| [UDante](../normes/udante.md) | `flat:name` or `flat` | `flat:name` | `nmod` | `conj` | `Abbr=Yes`; sometimes **`X`** |
| [adnotationes-latinae](../normes/adnotationes.md) | not specified | not specified | not specified | not specified | not specified |

### Points of divergence

- **Internal relation.** Perseus, PROIEL and UDante use `flat:name`. LLCT uses `nmod` (65 same-case cases) or `flat` with no subtype, and ITTB uses `nmod` (*iesu christi*).
- **Descent.** Perseus attaches the genitive of descent as `flat:name` (7 cases), as part of the name. The other treebanks use `nmod`.
- **Abbreviations.**
    - ITTB marks `Abbr=Yes` on references (*cap.*, *nom.*) and gives them the category of the full word.
    - UDante sometimes tags them `X`.
    - PROIEL tags date abbreviations `ADV` `fixed`.

## Frequencies

Two cases are counted:

- two adjacent proper nouns, one depending on the other, either in the same case (compound name) or in different cases (descent);
- abbreviated words (`Abbr=Yes`, or a form of one to four letters with a capital and a full stop).

Analysis: relation, plus category for abbreviations.

--8<-- "nomina-frequences.en.md"

## Examples

Highlighted words are the two names (or the abbreviation). The last three examples show:

- *iesu christi* as `nmod` in ITTB;
- *Castorem Pollucemque* coordinated in CIRCSE;
- the descent name *Dantes Alagherii* as `nmod` in UDante.

--8<-- "nomina-exemples.en.md"
