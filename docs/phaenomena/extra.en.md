# Dislocation, parenthesis, punctuation and root

*Cancer ater, is olet*, *De forma, ouem esse oportet corpore amplo*, *quocumque introieritis in domum, illic manete*, *pretium recepi, argento soledos dece*, *Sed (balbi non sumus) ad rem redeamus*, *pone, precor, tumores*: some constituents stand outside the clause. They precede it (theme), follow it (tail) or are inserted into it (parenthesis). UD has `dislocated` and `parataxis` for them. This page says when to use each. It also settles how punctuation attaches, how the root is chosen, and how lacunae and scribal repetitions are handled.

The treebanks use these relations very unevenly:

- PROIEL uses `dislocated` for preposed relative clauses resumed by a demonstrative (394 cases before the head);
- LLCT uses `dislocated:obj` for details added after the verb in charters (519 cases);
- CIRCSE and PROIEL have no punctuation.

## Rule

!!! abstract "Standard"
    **EX-1.** A theme is a noun phrase placed first, with no marked function in the clause that follows and often resumed by a pronoun (*cancer ater, is olet*; hanging nominative). It is `dislocated` of the predicate of that clause, with no subtype. The resumptive pronoun keeps its function (*is* `nsubj`).

    **EX-2.** A fronted constituent that carries a preposition or a case marking it as a complement (*de forma*, *ceterum de…*) is not a theme. It is `obl` of the main predicate. A clause in *quod ad… attinet* or *pertinet* is not `dislocated` either: it is a relative clause, `advcl:relcl` of the main predicate ([QQ-4](quod-quin.md#rule)).

    **EX-3.** A preposed relative clause resumed by a word in the main clause is not `dislocated`:

    - resumed by a pronoun (*qui… is*, *quae… ea*, *quicumque… ei*), it is `acl:relcl` of that pronoun ([REL-1](relativa.md#rule));
    - resumed by an adverb (*ubi… ibi*, *quocumque… illic*, *cum… tum*, *ut… ita*), it depends on the main predicate ([REL-2](relativa.md#rule), [CIR-3](circumstantiales.md#rule), [CIR-4](circumstantiales.md#rule)), and the adverb keeps its relation (`advmod:lmod`, `advmod:tmod`, `advmod`).

    **EX-4.** A tail is a phrase added after the clause that refers to the same thing as one of its constituents. That constituent decides.

    - It is a pronoun (*eum laudo, Marcum*): the pronoun fills the function and the phrase doubles it. The phrase is `dislocated` of the predicate, like the theme (EX-1), of which it is the mirror image.
    - It is a noun (*pretium recepi, argento soledos dece*): the phrase specifies it. It is its `appos` ([NOM-3](nomen.md#rule)), even when the verb separates them.

    A clause that spells out a pronoun (*hoc scio, eum uenisse*) stays `acl` of that pronoun ([QQ-3](quod-quin.md#rule)). A tail introduced by *dico* ("I mean") has *dico* as its head, as `parataxis`.

    **EX-5.** A parenthesis is a sentence or clause inserted with no grammatical link (*balbi non sumus*, *nec quisquam alius affuit*). It is `parataxis` of the predicate of the host clause. Exceptions:

    - inserted verbs of opinion or request (*credo*, *opinor*, *precor*, *quaeso*, *amabo*) fall under [OR-4](oratio.md#rule);
    - *inquit* falls under [OR-1](oratio.md#rule);
    - addresses and oaths fall under [VOC-1](uocatiuus.md#rule) and [VOC-3](uocatiuus.md#rule);
    - rephrasings fall under [PAR-5](particulae.md#rule).

    **EX-6.** Punctuation (adnotationes-latinae standard): each mark is `PUNCT`, with its form as lemma, attached as `punct`, and never has dependents. It attaches by the first of these cases that applies:

    - sentence-final punctuation attaches to the root, even after a subordinate clause or an address;
    - paired marks (brackets, dashes, quotation marks) both attach to the head of the unit they enclose, and a mark that closes a subordinate unit, an apposition, an address or a parenthesis attaches to the head of that unit (*Caesar, qui uenit, et Pompeius*: the second comma goes to *uenit*);
    - a mark separating conjuncts attaches to the following conjunct (*uenit, cum uidisset, fugit*: the first comma goes to *fugit*);
    - a mark that opens a subordinate unit, an apposition, an address or a parenthesis attaches to the head of that unit;
    - in every other case, the mark attaches to the highest node that keeps the tree projective.

    **EX-7.** Root: each sentence has a single root, the predicate of its main clause. If there are several coordinated main clauses, it is the first conjunct ([CO-1](coordinatio.md#rule)). A verbless sentence follows [SV-1](sine-verbo.md#rule) to [SV-3](sine-verbo.md#rule). A sentence is bounded by the edition's full stop, question mark and exclamation mark. Semicolons and colons do not split it ([OR-3](oratio.md#rule)).

    **EX-8.** Lacunae and editorial signs (*[--]*, *†*, *\*\*\**, *+*, *< >*) are `PUNCT` `punct`, attached according to EX-6. A damaged word whose function cannot be determined is `X`, attached as `dep` to the predicate of its clause. This is the only use of `dep`.

    **EX-9.** A scribal repetition or correction kept by the edition (dittography, false start): the abandoned form is `reparandum` of the form that replaces it. It keeps its category and has no other dependent.

    **EX-10.** Word announcing a sentence: *hoc*, *illud*, *ita*, *sic* followed, without a subordinator, by an independent clause that spells them out (*sic est factum: seruus uenit*; *hoc scio: non redibit*). The word keeps its function (*sic* `advmod`, *hoc* `obj`), and the clause is `parataxis` of the predicate that contains it. It is neither `appos` nor `ccomp`, unless it is direct speech ([OR-1](oratio.md#rule)). With a subordinator or an infinitive (*hoc scio, eum uenisse*), the clause is `acl` of the pronoun ([QQ-3](quod-quin.md#rule)).

**Tests.**

1. Theme or complement? If the fronted constituent carries the case marking or preposition required by its function in the clause, it is a complement (EX-2). Otherwise, if it is nominative without being the subject, or is resumed by a pronoun, it is a theme (EX-1).
2. Is the tail `dislocated` or `appos`? Remove the added phrase and look at what it takes up: a pronoun, it is `dislocated`; a noun, it is `appos` (EX-4). A demonstrative separated from the noun it determines is not taken up (*hanc… urnam* "this urn"): it is `det` ([ORD-2](ordo.md#rule)).
3. Parenthesis or coordination? If the insertion breaks into the host clause, or comments on the utterance without continuing it, it is a parenthesis (EX-5). Otherwise, see [CO-5](coordinatio.md#rule).

**Grounds.**

- Pinkster (II, § 22.13–22.16) distinguishes three functions outside the clause:
    - the theme precedes the clause and orients the addressee; it is often resumed by a pronoun, and generative work calls it "left dislocation" (§ 22.14);
    - the setting (such as *de forma*) has no grammatical relation with the clause;
    - the tail follows the clause and specifies one of its constituents, "in the same way as nominal appositives do" (§ 22.16).

  Hence EX-1, EX-4 and tests 1 and 2. The standard departs from Pinkster for the tail of a pronoun: he compares it to an apposition, but UD puts it with the theme, as `dislocated` ("right dislocation"), and position must not change the relation ([ORD-1](ordo.md#rule)).
- EX-2 treats a prepositional setting as an adjunct, because its preposition carries a relation that UD can express.
- A parenthesis is inserted into a host unit without affecting its structure (§ 22.44–22.45). Hence EX-5.
- Pinkster distinguishes the sentence from the clause (§ 2.3). Hence EX-7.
- UD defines:
    - `dislocated` for preposed or postposed elements with no core relation in the clause;
    - `parataxis` for juxtaposed or inserted elements;
    - `reparandum` for repairs;
    - `dep` for what cannot be analysed.
- The punctuation rule is that of the adnotationes-latinae standard, which follows UD's principles.
- EX-10 follows II, § 14.16 and 24.13: the demonstrative and the adverb prepare the following sentence without subordinating it.

**Compared with adnotationes-latinae.** That standard keeps `parataxis` for parentheses and inserted clauses, and settles punctuation as EX-6 does. It does not cover themes, tails or lacunae. This page does not depart from it.

## Summary

| Standard | theme (*cancer ater, is…*) | resumed relative (*qui…, is*) | tail (*pretium…, soledos dece*) | parenthesis | final punctuation |
|---|---|---|---|---|---|
| UD (general rule) | `dislocated` | — | `dislocated` for a pronoun, `appos` for a noun | `parataxis` | root |
| [CIRCSE](../normes/circse.md) | `dislocated:nsubj` | — | — | `parataxis` | no punctuation |
| [Perseus](../normes/perseus.md) | — | — | — | `parataxis` | root |
| [PROIEL (UD)](../normes/proiel-ud.md) | `dislocated` | **`dislocated`** | — | `parataxis` | no punctuation |
| [ITTB](../normes/ittb.md) | `dislocated:nsubj` | — | — | `parataxis` | root |
| [LLCT](../normes/llct.md) | `dislocated:nsubj` | — | **`dislocated:obj`** | `parataxis` | root |
| [UDante](../normes/udante.md) | `dislocated:obj` | — | — | `parataxis:reporting` | root (except 6) |
| [adnotationes-latinae](../normes/adnotationes.md) | not specified | not specified | not specified | `parataxis` | root |

### Points of divergence

- **Resumed relatives.** PROIEL tags as `dislocated` a preposed relative clause resumed by a demonstrative or an adverb: *quocumque introieritis…, illic manete*. These are 394 of its 511 `dislocated`; the rest are postposed.
- **Charter details.** LLCT tags as `dislocated:obj` the amount or item specified after the verb (*recepi pretium, argento soledos dece*): 519 cases after the head and 177 before.
- **Subtypes.** CIRCSE, ITTB, LLCT and UDante add to `dislocated` the function of the resumed pronoun (`:nsubj`, `:obj`, `:csubj`). The rule uses plain `dislocated` only.
- **Lacunae.** LLCT attaches the *[--]* lacunae as `dep` (124 cases after the head). The rule treats them as punctuation.

## Frequencies

Each `dislocated`, `parataxis`, `reparandum` and `dep` is counted, with its position before or after its head. The final punctuation mark of each sentence is also counted, according to whether it depends on the root or on another word.

--8<-- "extra-frequences.en.md"

## Examples

Highlighted words are the extraclausal element (or the mark) and its head. The last four examples show:

- a charter detail as `dislocated:obj` (LLCT);
- a resumed relative as `dislocated` (PROIEL);
- a lacuna as `dep` (LLCT);
- a `reparandum` (LLCT).

--8<-- "extra-exemples.en.md"
