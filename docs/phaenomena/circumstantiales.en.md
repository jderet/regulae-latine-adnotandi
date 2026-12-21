# Adverbial clauses

*ubi dominus odit*, *si ante non fiat repetitio*, *quia me colitis*, *quamquam fessus*: a clause introduced by a subordinator states the time, cause, condition or concession of the main action. UD attaches it to the predicate it modifies as `advcl`, and attaches the subordinator to its own predicate as `mark`. The treebanks agree on this principle. They diverge on four points:

- words that are both subordinators and relative or interrogative adverbs (*ubi*, *quando*, *quotiens*);
- *nisi* "except";
- compound subordinators (*simul ac*, *pro eo quod*);
- verbless clauses (*quamquam fessus*).

## Rule

!!! abstract "Standard"
    **CIR-1.** An adverbial clause depends on the predicate it modifies as `advcl`, with no semantic subtype. That predicate may belong to the main clause or to another subordinate clause. The subordinator is `SCONJ` and depends on its own clause's predicate as `mark`. The only subtypes are those of other pages: `advcl:cmp` ([CMP-3](comparatio.md#rule)), `advcl:abs` ([ABS-1](ablativus-absolutus.md#rule)), `advcl:pred` ([PRD-1](praedicatiuum.md#rule)) and `advcl:relcl` ([REL-2](relativa.md#rule)).

    **CIR-2.** The following are `SCONJ`:

    - time: *cum*, *ubi*, *ut*, *quando*, *quotiens*, *postquam*, *posteaquam*, *antequam*, *priusquam*, *dum*, *donec*, *quoad*, *simul* (*ac*);
    - cause: *quia*, *quoniam*, *quod*, *quandoquidem*, *siquidem*, and *cum*;
    - condition: *si*, *nisi*, *ni*, *sin*, *siue*, *seu*, and *dum*, *modo*, *dummodo* "provided that" ([FOC-4](focus.md#rule));
    - concession: *etsi*, *etiamsi*, *tametsi*, *quamquam*, *quamuis* (except the degree adverb, [CMP-7](comparatio.md#rule)), and *licet* used as a conjunction;
    - purpose and result: *ut*, *ne*, *quo*, *quominus*, *quin* ([UT-2](ut-completiva.md#rule)).

    **CIR-3.** In the sense of place, *ubi*, *unde*, *quo* and *qua* are relative adverbs, not subordinators. They are `ADV`, with the relation `advmod:lmod` inside their own clause. Their clause is `acl:relcl` of the antecedent (*locus ubi…*), or `advcl:relcl` if there is none. Interrogative *ubi* (*ubi me recondam*) falls under REL-5. In the sense of time ("when", "as soon as"), *ubi* falls under CIR-2.

    **CIR-4.** The position of the clause changes nothing. Before, after or inside the main clause, it depends on the same predicate. A correlative in the main clause depends on the main predicate, and the subordinate clause does not attach to it. These correlatives are *tum*, *ita*, *sic*, *eo* (the adverb "for that reason", not the ablative of *is*), *ideo*, *idcirco*, *propterea* and *tamen*. They are `advmod`, or `advmod:tmod` for *tum*. In *tum demum*, *demum* is `advmod:emph` of *tum* ([FOC-1](focus.md#rule)).

    **CIR-5.** Compound subordinators:

    - Written as two adjacent words (*simul ac*, *ut primum*, *postea quam*, *ante quam*, *prius quam*, *etiam si*, *tam etsi*): the first word is `mark` and keeps its own category ([FIX-1](fixed.md#rule): *simul*, *postea*, *prius*, *etiam*, *tam* `ADV`, *ante* `ADV` by [PRE-4](praepositiones.md#rule), *ut* `SCONJ`), and the following ones depend on it as `fixed`.
    - Separated (*prius… quam*, *ante… quam*): the first word is `advmod:tmod` of the main predicate ([LT-3](loca-tempora.md#rule)), and *quam* is `mark` of the subordinate clause.
    - Preposition + pronoun + *quod* (*pro eo quod*, *ex eo quod*, *in eo quod*): *eo* keeps its relation (`obl`), and the *quod* clause is `acl` of *eo*.

    **CIR-6.** A verbless subordinate clause (*si quis*, *si forte*, *quamquam fessus*, *etsi iratus*, *nemo nisi Petrus*) is headed by the remnant promoted by [ELL-1](ellipsis.md#rule). That remnant is `advcl`, and the subordinator is its `mark`. *nisi* "except" after a negation or a question (*non… nisi*, *nemo nisi*, *nihil nisi*) falls under this rule. It is `advcl`, not `advcl:cmp`, because it is not a comparison of degree.

    **CIR-7.** *quamquam*, *etsi* or *tametsi* at the start of an independent sentence, meaning "and yet" (*quamquam quid loquor?*), stays `SCONJ` `mark`. Its clause is the root.

    **CIR-8.** Two coordinated subordinate clauses: the second depends on the first as `conj` ([CO-1](coordinatio.md#rule)). Each keeps its own subordinator (*siue… siue*, *si… sin*). A subordinator that is not repeated attaches only to the first conjunct.

**Tests.**

1. *ubi* of time or of place? If it can be replaced by *cum* or *postquam*, apply CIR-2. If it can be replaced by *in quo loco*, apply CIR-3.
2. *cum* conjunction or preposition? *cum* + finite verb is `SCONJ` (CIR-2). *cum* + ablative is `ADP` `case`. *cum* X *tum* Y “not only X but above all Y”, between two terms with the same function, is a coordination ([CO-6](coordinatio.md#rule)); *cum* + finite verb… *tum* “when…, then” is a temporal clause taken up by its correlative (CIR-2, CIR-4). If *cum* can be replaced by *et*, it is CO-6.
3. Adverbial or complement *quod*, *quia*, *quoniam*? If the clause answers "why?" and the main verb is complete without it, apply CIR-1. If it is the object or subject of the verb (*dico quia…*, *accedit quod…*), see the page on *quod* complement clauses.
4. Conditional or interrogative *si*? After a verb of asking or waiting (*quaero si*, *exspecto si*), *si* introduces an indirect question (`ccomp`). Elsewhere, apply CIR-1.

**Grounds.**

- Pinkster (II, ch. 16) classifies satellite clauses by meaning: space (§ 16.6), time (§ 16.7–16.18), manner (§ 16.33), reason (§ 16.39), purpose (§ 16.49), result (§ 16.54), condition (§ 16.55), concession (§ 16.68–16.80).
- The subordinator marks the semantic relation to the main clause. A correlative in the main clause can make that relation explicit: *ideo quia* (§ 16.2).
- In space clauses, the subordinator also has a function in its own clause. *unde* is then a relative adverb, like relative pronouns (§ 16.2). Hence CIR-3.
- Compound subordinators of the form preposition + *quod* are described in § 16.84. The prepositional phrase cannot be omitted, so it is a constituent of the main clause, which the *quod* clause specifies.
- Verbless satellite clauses are described in § 16.114–16.119.
- UD attaches every adverbial clause as `advcl` and its subordinator as `mark`. Semantic subtypes (time, cause) are not defined for Latin.
- Every treebank follows this principle: `SCONJ` `mark` · `advcl` is the most frequent analysis everywhere, from 45 % in LLCT to 87 % in Perseus.

**Compared with adnotationes-latinae.** The principle is the same (`advcl`, `mark`). This page settles *ubi* of place (CIR-3), compound subordinators (CIR-5), *nisi* "except" (CIR-6) and sentence-initial *quamquam* (CIR-7).

## Summary

| Standard | *si*, *cum*, *quia* + verb | *ubi* "when" | *ubi* "where" | *quando* | *nemo nisi Petrus* |
|---|---|---|---|---|---|
| UD (general rule) | `SCONJ` `mark`, clause `advcl` | `mark` | relative adverb | `mark` or adverb | — |
| [CIRCSE](../normes/circse.md) | `mark` · `advcl` | `SCONJ` `mark` | `ADV` `advmod:lmod` | **`ADV` `advmod:tmod`** | `mark` · `advcl` |
| [Perseus](../normes/perseus.md) | `mark` · `advcl` | `SCONJ` `mark` (sometimes `ADV` `mark`) | `ADV` `advmod:lmod` | `ADV` `advmod` | `mark`; `obl` or `nmod` |
| [PROIEL (UD)](../normes/proiel-ud.md) | `mark` · `advcl` | **`ADV` `advcl`** | `ADV` `advcl` or `advmod` | `ADV` `advcl` | **`ADV` `mark` · `advcl:cmp`** |
| [ITTB](../normes/ittb.md) | `mark` · `advcl` | `SCONJ` `mark` | `ADV` `advmod:lmod` | **`SCONJ` `mark`** | `mark` · `advcl` |
| [LLCT](../normes/llct.md) | `mark` · `advcl` | — | `ADV` `advmod:lmod` (*ubi dicitur*) | `SCONJ` `mark` | **`CCONJ` `mark`**, root |
| [UDante](../normes/udante.md) | `mark` · `advcl` | `SCONJ` `mark` | `ADV` `advmod:lmod` | `ADV` `advmod:tmod` | `mark` · `advcl` |
| [LDT](../normes/ldt.md) | conjunction `AuxC` as head; verb `ADV` below it | `AuxC` | | | |
| [PROIEL](../normes/proiel.md) | conjunction as head (`adv`); verb `pred` below it | `adv` | `adv` | `adv` | |
| [adnotationes-latinae](../normes/adnotationes.md) | `mark` · `advcl` | not specified | `advmod:lmod` (closed list) | not specified | not specified |

### Points of divergence

- ***ubi* and *quando*.** These are originally relative and interrogative adverbs.
    - CIRCSE, UDante and LLCT leave *quando* as an adverb (`advmod:tmod`), and use `SCONJ` for *ubi* only in the sense of time.
    - ITTB and LLCT make *quando* `SCONJ` (185 and 45 cases).
    - PROIEL leaves both as adverbs, with the relation `advcl` (138 *ubi*, 26 *quando*).
    - The LDT and PROIEL make the conjunction the head of the clause. The conversion to UD moves it down to `mark`.
- ***nisi* "except".** After a negation (*non eicit daemones nisi in Beelzebub*), PROIEL makes *nisi* an `ADV` `mark` of an `advcl:cmp` clause (111 cases), as if it were a comparison. LLCT tags as `CCONJ` the clause-initial *nisi* of charters (*nisi tantum… reddere debeamus*), whose clause becomes the root (117 cases). The other treebanks keep `SCONJ` `mark` · `advcl`.
- **Complement *quia*.** In the New Testament, *quia* and *quoniam* often introduce a complement clause after a verb of saying (*dico uobis quia…*). PROIEL annotates it as `ccomp` (303 *quia*). See the page on *quod* complement clauses.
- **Coordinated clause or root.** Some subordinate clauses are `conj` of another one (CIRCSE 6 %), or the root of the sentence (ITTB 6 %, LLCT 10 %). The second case occurs when the edition cuts the sentence before the main clause, or in charter clauses.

## Frequencies

Each occurrence of a subordinator from a closed list is counted: *cum*, *ubi*, *quando*, *postquam*, *posteaquam*, *antequam*, *priusquam*, *dum*, *donec*, *quoad*, *quia*, *quoniam*, *si*, *nisi*, *ni*, *sin*, *etsi*, *etiamsi*, *tametsi*, *quamquam*, *quamuis*, *quotiens*.

Two words are left out: *cum* as a preposition, and *quod*, which mostly introduces complement clauses.

Analysis: the category and relation of the subordinator, then, if it is `mark`, the relation of the clause it introduces.

--8<-- "circumstantiales-frequences.en.md"

## Examples

Highlighted words are the subordinator and the predicate of its clause. The selection favours *ubi* and *quando*, the most debated words. The last three examples show:

- interrogative adverb *ubi* in CIRCSE;
- *nisi* "except" as `advcl:cmp` in PROIEL;
- *nisi* as a `CCONJ` root in LLCT.

--8<-- "circumstantiales-exemples.en.md"
