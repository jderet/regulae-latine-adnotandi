# Relative clauses

*Verbi quod dixerat ei Iesus*, *quae mente agitaui, audistis*, *qui bene amat, bene castigat*: a relative clause usually depends on an antecedent, but Latin also uses it without one, in place of a noun (subject, object, complement), and at the head of a sentence to link it to the previous one (*quae cum ita sint*, the connecting relative). UD attaches the relative clause to its antecedent as `acl:relcl`. Without an antecedent, should it keep `acl:relcl`, take the relation of the missing noun, or both?

## Rule

!!! abstract "Standard"
    **REL-1.** A relative clause with an antecedent depends on it as `acl:relcl`. A correlative demonstrative (*is qui*, *id quod*) counts as an antecedent.

    **REL-2.** A relative clause without an antecedent (an "autonomous" relative) takes the relation of its function in the sentence, with the subtype `:relcl`:

    - subject: `csubj:relcl` (*qui bene amat, bene castigat*);
    - object: `ccomp:relcl` (*quae mente agitaui, audistis*);
    - adjunct: `advcl:relcl`;
    - complement of a copular verb, or object complement: `xcomp:relcl` (*fio quod es*). With *sum*, a relative subject complement is not a predicate under [COP-1](copula.md#rule): *sum* is the head, and the relative depends on it as `xcomp:relcl` (*hoc est quod uolo*; [COP-2](copula.md#rule));
    - complement of a noun: `acl:relcl`;
    - complement of an adjective (*dignus qui imperet*): `ccomp:relcl` ([CN-3](complementa.md#rule)).

    **REL-3.** The relative pronoun, determiner or adverb keeps its function inside the relative clause (*quae* `obj` of *agitaui*). The relative pronoun is `PRON`. The relative determiner (*quae res*, *quo die*) is `DET` `det` ([DET-3](determinans.md#rule)).

    **REL-4.** A connective relative starts a sentence of the edition (*Quae cum ita sint…*, *Quibus rebus cognitis…*). Its clause is the root of that sentence, and the relative keeps its function.

    **REL-5.** An indirect question (*nescio quid dicas*) is `ccomp` of the verb that governs it, `csubj` if it is the subject, and `csubj:pass` after a passive verb ([INT-5](interrogatio.md#rule)). It is `acl` if it complements a noun (*quaestio utrum*: [CN-1](complementa.md#rule)). It is not a relative clause.

**Tests.**

1. Connective relative or sentence-final relative clause? Follow the edition's sentence division. After a full stop, a question mark or a semicolon, apply REL-4. After a comma, the clause is a relative clause (REL-1).
2. Autonomous relative or indirect question, with the shared forms (*quae*, *quod*, *ubi*)?
    - The subjunctive after a verb of asking, knowing or saying points to an indirect question (REL-5).
    - The indicative points to a relative clause (REL-2).
    - Forms that only the interrogative has (*quis*, *quid*, *uter*) always mark an indirect question.

**Grounds.**

- Pinkster (II, ch. 18) distinguishes three types:
    - adnominal relative clauses (§ 18.3–18.14);
    - autonomous relative clauses, which fill the same functions as noun phrases: subject, object, adjunct (§ 18.15–18.16);
    - relative connexion, which links independent sentences (§ 18.28).
- He admits that the line between connexion and an afterthought relative is not always certain (§ 18.28). The standard therefore relies on the edition's punctuation.
- For relatives versus indirect questions, Pinkster (II, § 15.61) gives mood and the form of the pronoun as clues.
- UD allows the `:relcl` subtype on clausal relations. CIRCSE, ITTB, UDante and LLCT use it for autonomous relatives.

**Compared with adnotationes-latinae.** The rule is the same (decision 30). This page adds the tests for connexion and for indirect questions.

## At a glance

| Standard | Relative with an antecedent | Free relative (*quae agitaui, audistis*) | Connecting relative |
|---|---|---|---|
| UD (general rule) | `acl:relcl` on the antecedent | the relation of the missing noun; `:relcl` subtype allowed | root of its sentence |
| [CIRCSE](../normes/circse.md) | `acl:relcl` | relation of the missing noun **with the `:relcl` subtype** (`csubj:relcl`, `ccomp:relcl`, `advcl:relcl`) | root |
| [Perseus](../normes/perseus.md) | `acl:relcl` | **`acl:relcl` on the main verb**, or a plain relation (`csubj`, `advcl`); never a `:relcl` subtype other than on `acl` | root |
| [PROIEL (UD)](../normes/proiel-ud.md) | **`acl`**, no subtype | plain relation (`nsubj`, `obj`, `advcl`…) | root |
| [ITTB](../normes/ittb.md), [UDante](../normes/udante.md) | `acl:relcl` | relation with `:relcl`, as in CIRCSE | root |
| [LLCT](../normes/llct.md) | `acl:relcl` | relation with `:relcl`, mostly `ccomp:relcl` | root |
| [LDT](../normes/ldt.md) | verb of the relative `ATR` of the antecedent | verb of the relative with the function of the missing noun (`OBJ`, `SBJ`) | `PRED` |
| [PROIEL](../normes/proiel.md) | verb of the relative `atr` of the antecedent | function of the missing noun | `pred` |
| [adnotationes-latinae](../normes/adnotationes.md) | `acl:relcl` | as in CIRCSE: relation of the missing noun with `:relcl` (decision 30) | root |

In every case the relative pronoun keeps its function inside the clause (*quae* `obj` of *agitaui*); only the relation linking the clause to the rest of the sentence varies.

### Points of divergence

- **`:relcl` subtype outside `acl`.** CIRCSE, ITTB, UDante and LLCT mark a free relative by its function plus the `:relcl` subtype: 156 cases in CIRCSE, 2,579 in ITTB. Perseus only uses `acl:relcl` (288): a free relative there is either `acl:relcl` attached to the main verb (*quae mente agitaui* → *audistis*), or a plain relation (`csubj`, 10% of relatives). In the LDT, the verb of such a clause bore the function of the missing noun (`OBJ`); the conversion turns it into `acl:relcl`.
- **`acl` or `acl:relcl`.** PROIEL has no `:relcl` subtype at all: a relative clause is `acl`, like an attributive participle, and a free relative takes the plain relation of the missing noun (`nsubj`, `obj`, `advcl`). To find relative clauses in PROIEL, one has to go through the relative pronoun.
- **Connecting relative.** *Quae cum ita sint*, *quibus rebus cognitis*: the relative picks up the previous sentence, and its clause is a main clause. All treebanks make it the root of the sentence. This covers 3 to 11% of relatives: 11% in PROIEL, ITTB and UDante, 5% in CIRCSE, 3% in the LLCT charters.
- **Relative or indirect question.** *Memorare possum, quibus in locis… fuderit*: *quibus* is an interrogative here, and the clause is the object of *memorare* (`ccomp`), not a relative. UD Perseus sometimes analyses such clauses as relatives (`acl:relcl`), and lemmatises a few connecting relatives under *quis*.

## Frequencies

Each relative word (*qui*, *quicumque*, `PronType=Rel`), with the predicate of its clause (the first verb, or word carrying a copula, above it): relation of that predicate and part of speech of its head (a noun in the broad sense: relative with an antecedent; a verb: most often a free relative). Coordinated relatives (`conj`) are left out.

--8<-- "relativa-frequences.en.md"

## Examples

The highlighted words are the relative word and the predicate of its clause. The last example, from Sallust's *Catiline*, shows a free relative attached as `acl:relcl` to the main verb in Perseus.

--8<-- "relativa-exemples.en.md"
