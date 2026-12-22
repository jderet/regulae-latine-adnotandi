# Questions

*potesne ciues… uidere?*, *num*, *nonne cotidie extirpat…?*, *utrum… an…*, *quaeramus utrum…*, *nescio quid dicas*: Latin marks a question in one of three ways:

- with a particle (*-ne*, *num*, *nonne*, *an*, *utrum*, *numquid*, *ecquid*);
- with an interrogative word (*quis*, *cur*, *quomodo*);
- by intonation alone.

A direct question is an independent sentence. An indirect question is a clause that is an argument of a verb of knowing, saying or asking.

UD gives question particles no relation of their own, and the Latin treebanks treat them in at least five ways. They also diverge on the splitting of *-ne* and on *an*.

## Rule

!!! abstract "Standard"
    **INT-1.** A direct question has no structure of its own. Its root is the predicate, as in a declarative sentence. An interrogative pronoun or determiner (*quis*, *quid*, *qui*, *uter*, *qualis*, *quantus*, *quot*) keeps its function in the sentence: `nsubj`, `obj`, `obl`, `det`, `nmod`… An interrogative adverb is `ADV`:

    - `advmod:lmod` for place: *ubi*, *unde*, *quo*, *qua*;
    - `advmod:tmod` for time: *quando*, *quamdiu*, *quotiens*;
    - `advmod` for the rest: *cur*, *quare*, *quomodo*, *quam*, *qui* "how".

    *quare* and *quamobrem* are single adverbs. They are not split into *qua re*.

    **INT-2.** The enclitic *-ne* is a token separate from its host, within a multiword token (*potesne* → *potes* + *ne*), like *-que* ([CO-3](coordinatio.md#rule)). Its lemma is *ne*, it is `PART`, and it depends on the predicate of its clause, not on its host. It is `discourse` in a direct question and `mark` in an indirect question (INT-5).

    **INT-3.** The question particles *num*, *nonne*, *numquid*, *ecquid*, *utrum*, *utrumne* ("one particle", Pinkster I, § 6.20) and *an* are `PART`. Only *an* linking two members is a coordinator, `CCONJ` (INT-4). They depend on the predicate of the clause they question:

    - in a direct question: `discourse`;
    - in an indirect question: `mark` (INT-5).

    *numquid* and *ecquid* are not split. *ecquis*, *ecqui* and *numquis* are interrogative indefinite pronouns (`PRON` alone, `DET` with a noun, by [DET-3](determinans.md#rule)) and keep their function.

    **INT-4.** In an alternative question (*utrum… an…*, *-ne… an…*, *… an…*), the second member is `conj` of the first ([CO-1](coordinatio.md#rule)), and *an* is its coordinator, `CCONJ` `cc`. The same holds for *an* "or" between two terms outside a question (*duobus an tribus mensibus*). *utrum* or *-ne* in the first member stays `discourse` or `mark` of that member. *an* is the particle `PART` `discourse` (or `mark`) only when it opens a simple question, with no first member in the same sentence (*an amas?*).

    *necne* "or not" is the reduced second member: it is an adverb (`ADV`), `conj` of the first predicate, by [ELL-1](ellipsis.md#rule). *anne* and *annon* are treated like *an*, with *-ne* and *non* split off.

    **INT-5.** An indirect question is `ccomp` of the verb that governs it. It is `csubj` when it is the subject (*incertum est utrum…*), and `csubj:pass` after a passive verb (*quaeritur utrum…*).

    The particle (*-ne*, *num*, *utrum*, *an*), or interrogative *si*, is `mark` of the question's predicate. An interrogative pronoun or adverb is not `mark`: it keeps its function (INT-1), and the clause then has no `mark`. An indirect question is never a relative clause ([REL-5](relativa.md#rule)).

    **INT-6.** Interrogative *si* (*quaero si*, *exspecto si*, *uide si*) and the non-enclitic *ne* of "pseudo-questions" (*uide ne*) are `SCONJ` `mark`, as elsewhere. Only the relation of their clause changes: `ccomp`, not `advcl`.

    **INT-7.** Some expressions are used as indefinites: *nescio quis*, *nescio quid*, *nescio qui* + noun, *nescio quomodo*, *nescio an*. When such an expression is a constituent of another clause and has no verb of its own (*grande nescio quid parat*, *nescio qua dulcedine*), it is fixed.

    *nescio* is its head and takes the relation of the whole constituent (`obj`, `det`, `advmod`…). The interrogative word depends on it as `fixed`. As soon as the interrogative has its own verb (*nescio quid dicas*), apply INT-5.

    **INT-8.** A verbless question (*quid?*, *quid tum?*, *cur?*, *quo mihi fortunam?*) follows [SV-1](sine-verbo.md#rule) and [ELL-1](ellipsis.md#rule): the promoted remnant is the root. *quid?* on its own is a `PRON` root.

    **INT-9.** An exclamation (*quam magnus!*, *ut…!*, *qualis artifex pereo!*) is treated like a direct question. Exclamatory *quam* and *ut* are `ADV` `advmod` of the word they modify, and *qualis* keeps its function.

    **INT-10.** Proleptic accusative ("pseudo-object"): an accusative of the main verb that is at the same time the subject of the object clause (*nosti Marcellum quam tardus sit*) is `obj` of the main verb. The clause stays `ccomp` ([INT-5](interrogatio.md#rule), [UT-1](ut-completiva.md#rule)), and no subject is restored in it ([GEN-7](principia.md#rule)).

    **INT-11.** *si*, *quasi*, *tamquam*: argument or adjunct. The clause is `ccomp` when it is the argument of the verb: *si* after *exspecto*, *conor*, *miror* (*miror si uenit*), *quasi* and *tamquam* after *simulo*, *arguo*, *respondeo* (*simulat quasi eat*). Otherwise it is an adjunct: *si* "to see whether, in case" after a verb of action (*circumfunduntur, si aditum reperiant*) is `advcl`, and so is *si* after *mirum est* and *interest*; comparative *quasi* and *tamquam* are `advcl:cmp` ([COR-1](correlatiuae.md#rule)).

**Tests.**

1. Question or free relative?
    - It is an indirect question (INT-5) if *utrum* can be inserted, if it can be paraphrased by "the question of whether", or if its mood is subjunctive after a verb of knowing or saying.
    - It is a free relative ([REL-2](relativa.md#rule)) if it can be paraphrased by "what", "the one who".

    So *nescio quid dicas* is an indirect question, and *facio quod dicis* is a relative.
2. *an* coordinator or particle? If the sentence holds a first member of the question (with or without *utrum* / *-ne*), *an* is `cc` (INT-4). Otherwise it is `discourse` (direct question) or `mark` (indirect question).
3. Enclitic or conjunction *ne*?
    - If *ne* is joined to the preceding word in the text and the word is not *neque* / *nec*, it is the interrogative enclitic (INT-2).
    - If it is a separate word at the start of a clause, it is the conjunction *ne* ([UT-1](ut-completiva.md#rule)).
4. Fixed or free *nescio quis*? If no verb follows the interrogative word and the whole can be replaced by *aliquis*, *aliquid* or *aliquo modo*, apply INT-7.

**Grounds.**

- Pinkster (I, ch. 6) treats questions as a sentence type. He distinguishes:
    - sentence questions, with or without a particle (§ 6.8–6.18);
    - constituent questions, introduced by an interrogative word (§ 6.19);
    - multiple questions (§ 6.20).
- In direct questions, *-ne* (§ 6.11), *nonne* (§ 6.12), *num* and *numquid* (§ 6.13), *an* (§ 6.14) and *utrum* (§ 6.16) change the illocutionary force of the sentence. They are neither arguments nor satellites of the predicate. Hence `discourse` in direct questions.
- In indirect questions (II, § 15.45–15.60), the same particles introduce an argument clause (§ 15.51–15.56), which is a subordinator's role. Hence `mark`.
- Pinkster shows this by frequency. In direct questions the particle is very often left out. In indirect questions its absence is rare (§ 15.49), for a reason: "with most governing verbs a subordinate clause without a subordinating device would be ambiguous" (§ 15.50). The particle no longer changes the force of a sentence, since the clause has no force of its own: it signals subordination.
- Pinkster lists *si* among these "indirect question particles" alongside *-ne* (§ 15.57), and *si* is `SCONJ` `mark` in every treebank (124 cases). The same function should get the same relation. The particle keeps its category `PART`, since it is the same word as in the direct question, and UD allows `PART` as `mark`.
- Interrogative *si* has this role too (§ 6.17, § 15.57), as does non-enclitic *ne* (§ 15.58).
- In indirect constituent questions, the interrogatives have a function in their clause (§ 15.60), like relatives.
- In alternative questions, Pinkster describes *an* as linking the second member to the first (§ 6.20). He also lists it among the disjunctive coordinators (II, § 19.43), used "albeit rarely" in the sense of *aut* from Cicero onwards (*duobus an tribus mensibus*, Cic. Fam. 13.29.4). In this role *an* is a coordinator, hence `CCONJ` `cc`, as in LLCT and PROIEL. When it opens a simple question, it is a particle that changes the force of the sentence (§ 6.14), hence `PART`.
- Elliptical questions are described in § 6.25, exclamations in § 6.35.
- UD reserves `mark` for words that introduce a subordinate clause, and `discourse` for particles that play no syntactic role in the clause. The general guidelines make question particles in an indirect question (such as English *whether* and *if*) `mark`.
- Enclitics are split into multiword tokens in the [adnotationes-latinae](../normes/adnotationes.md) standard.
- Pinkster calls the proleptic accusative a "pseudo-object": an argument of the main clause, while the subordinate clause is itself the object (I, § 9.17); hence INT-10.
- INT-11 follows II, § 15.40–15.44 (argument clauses in *si*, *quasi*, *tamquam*), which classes *mirum est si* with conditionals (§ 15.42), and § 16.59 (*si* of purpose).

**Compared with adnotationes-latinae.** That standard makes interrogative *-ne* and *num* `PART` `discourse` and splits enclitics, like INT-2 and INT-3. **Validated departure** (12 December 2026): the adnotationes pipeline makes *an* `PART` in every case, whereas INT-4 makes it `CCONJ` when it is `cc`. **Validated departure** (12 December 2026): in an indirect question, INT-5 makes the particle (*-ne*, *num*, *utrum*, *an*) the `mark` of the clause, whereas that standard keeps `discourse` in every use. The treebanks are divided: for *num*, *utrum* and *an* in indirect questions, 23 `mark` (CIRCSE, Perseus, ITTB *an*, UDante *utrum*), 7 `discourse` (UDante, CIRCSE), 38 `advmod` (ITTB *utrum*, PROIEL). Pinkster treats these particles as the markers of indirect questions (§ 15.51–15.56), just like interrogative *si*, which is `SCONJ` `mark`.

## Summary

| Standard | *-ne* | *num*, *nonne* | *an* (alternative question) | *utrum* (indirect) | fixed *nescio quid* |
|---|---|---|---|---|---|
| UD (general rule) | — | `discourse`; `mark` in indirect questions | `cc` | `mark` | `fixed` |
| [CIRCSE](../normes/circse.md) | split, `PART` `discourse` | `PART` `discourse` | **`PART` `cc`** | `SCONJ` `mark` | `ccomp:relcl` |
| [Perseus](../normes/perseus.md) | often joined to its host (*Legesne*) | `PART` `discourse` | **`SCONJ` `cc`** | — | — |
| [PROIEL (UD)](../normes/proiel-ud.md) | joined | **`ADV` `advmod`** (*num*, *numquid*); `ADV` `discourse` (*nonne*) | `CCONJ` `cc` | `ADV` `advmod` | **`fixed`** under *nescio* |
| [ITTB](../normes/ittb.md) | joined | *nonne* `ADV` `advmod:emph` | `SCONJ` `mark` | **`ADV` `advmod`** | — |
| [LLCT](../normes/llct.md) | joined | — | `CCONJ` `cc` | — | — |
| [UDante](../normes/udante.md) | split, `PART` `discourse` | `PART` `discourse` | `PART` `discourse` or `CCONJ` `cc` | **`SCONJ` `mark`** | `acl` |
| [adnotationes-latinae](../normes/adnotationes.md) | split (multiword token) | not specified | not specified | not specified | not specified |

### Points of divergence

- **Splitting *-ne*.** CIRCSE and UDante split *-ne* and make it `PART` `discourse`, usually attached to the predicate (in CIRCSE, 17 of the 28 cases on the root). The other treebanks leave *-ne* joined to its host (*Legesne* is one token in Perseus), so the question word is not represented at all.
- **Category of the particles.** *num*, *nonne* and *numquid* are `PART` in CIRCSE, Perseus and UDante, and `ADV` in PROIEL and ITTB. The relation follows: `discourse` in the first group, `advmod` in the second (`advmod:emph` for *nonne* in ITTB). PROIEL nonetheless gives *nonne* `discourse` (56 cases out of 60).
- ***an*.** This is the most scattered word:

    | Treebank | *an* |
    |---|---|
    | CIRCSE | `PART` `cc` |
    | Perseus | `SCONJ` `cc` |
    | PROIEL, LLCT | `CCONJ` `cc` |
    | ITTB | `SCONJ` `mark` |
    | UDante | `PART` `discourse`, even in an alternative question |

    In LLCT, *an* is also the abbreviation of *annus* (`DET` `det` 17 times), which is left out here.
- ***utrum*.** It is `ADV` `advmod` in ITTB (*utrum christus… apparebit*, 56 cases, at the start of Aquinas's articles) and PROIEL, and `SCONJ` `mark` in UDante.
- ***nescio quid*.** Only PROIEL uses `fixed`. The others analyse *nescio* as a full verb, attached as `acl`, `conj` or `ccomp:relcl`.

## Frequencies

Each question particle is counted: *-ne* split from its host (excluding *neque* and *nec*), *num*, *nonne*, *an*, *utrum*, *numquid*, *ecquid*, *necne*. *an* as a determiner or preposition, an abbreviation in the LLCT charters, is left out.

Analysis: the category and relation of the particle, then the relation of the clause it depends on:

- `root` for a direct question;
- `ccomp` or `csubj` for an indirect question;
- `conj` for the second member of an alternative question.

--8<-- "interrogatio-frequences.en.md"

## Examples

Highlighted words are the particle and the predicate it depends on. The selection favours *-ne*, *num* and *utrum*. The last three examples show:

- *an* as `PART` `cc` in CIRCSE;
- *numquid* as `ADV` `advmod` in PROIEL;
- *utrum* as `SCONJ` `mark` of an indirect question in UDante.

--8<-- "interrogatio-exemples.en.md"
