# Relative clauses

*Verbi quod dixerat ei Iesus*, *quae mente agitaui, audistis*, *qui bene amat, bene castigat*: a relative clause usually depends on an antecedent, but Latin also uses it without one, in place of a noun (subject, object, complement), and at the head of a sentence to link it to the previous one (*quae cum ita sint*, the connecting relative). UD attaches the relative clause to its antecedent as `acl:relcl`. Without an antecedent, should it keep `acl:relcl`, take the relation of the missing noun, or both?

## Rule

!!! abstract "Standard"
    **REL-1.** A relative clause with an antecedent depends on it as `acl:relcl`. A correlative demonstrative (*is qui*, *id quod*) counts as an antecedent. Exception: the relative clause of purpose (REL-2).

    **REL-2.** A relative clause without an antecedent (an "autonomous" relative) takes the relation of its function in the sentence, with the subtype `:relcl`:

    - subject: `csubj:relcl` (*qui bene amat, bene castigat*);
    - object: `ccomp:relcl` (*quae mente agitaui, audistis*);
    - argument in the dative, genitive or ablative: also `ccomp:relcl` (*resolui argentum cui debeo*);
    - secondary predicate (the relative clause of purpose): `advcl:relcl` of the verb, even when the noun the relative refers to is expressed (*legatos misit qui pacem peterent*: *peterent* depends on *misit*), as in [PRD-1](praedicatiuum.md#rule);
    - apposition to a whole clause: `advcl:relcl` of that clause's predicate (*quod non spero*, *quod caput est*). With a pronoun (*id quod non spero*), *id* is `advcl:pred` ([NOM-7](nomen.md#rule)) and the relative is `acl:relcl` of *id* (REL-1);
    - adjunct: `advcl:relcl`;
    - complement of a copular verb, or object complement: `xcomp:relcl` (*fio quod es*);
    - complement of *sum*: the relative clause is the predicate, hence the head, and the subject of *sum* is `nsubj:outer` (*hoc est quod uolo*: *uolo* is the head; [COP-2](copula.md#rule));
    - complement of a noun: `acl:relcl`;
    - complement of an adjective (*dignus qui imperet*): `ccomp:relcl` ([CN-3](complementa.md#rule)).

    **REL-3.** The relative pronoun, determiner or adverb keeps its function inside the relative clause (*quae* `obj` of *agitaui*). The relative pronoun is `PRON`. The relative determiner (*quae res*, *quo die*) is `DET` `det` ([DET-3](determinans.md#rule)).

    **REL-4.** A connective relative starts a sentence of the edition (*Quae cum ita sint…*, *Quibus rebus cognitis…*). Its clause is the root of that sentence, and the relative keeps its function. After a semicolon or a colon the edition does not cut the sentence ([EX-7](extra.md#rule)): the clause of the connective relative then attaches to the preceding main clause, like a second main clause ([CO-5](coordinatio.md#rule)), as `conj` if the relative stands for *et is* or *sed is*, as `parataxis` if it stands for *is enim*.

    **REL-5.** An indirect question (*nescio quid dicas*) is `ccomp` of the verb that governs it, `csubj` if it is the subject, and `csubj:pass` after a passive verb ([INT-5](interrogatio.md#rule)). It is `acl` if it complements a noun (*quaestio utrum*: [CN-1](complementa.md#rule)). It is not a relative clause.

    **REL-6.** Interlaced relative clause: the relative pronoun belongs to a clause subordinate to the relative clause (*quem qui audiunt mirantur*, *quae ne fieri possent perfecerat*, *quem scio uenisse*). It has its function in that lowest clause and depends on its predicate. The relative clause attaches to the antecedent through its main predicate (*mirantur*, *perfecerat*, *scio*), as `acl:relcl`.

    **REL-7.** Attraction. A relative pronoun in the case of the antecedent (*notante iudice quo nosti*) or an antecedent in the case of the relative pronoun (*urbem quam statuo uestra est*) keeps the relation its function calls for: *urbem* is `nsubj` of *uestra* although accusative. The `Case` feature records the written form. The same holds for a relative pronoun agreeing with its complement (*animal, quem uocamus hominem*).

    **REL-8.** *quae tua prudentia est*, *qua es prudentia* "such is your wisdom": an autonomous relative clause commenting on the utterance, `advcl:relcl` of the main predicate (REL-2). Its head is its predicate under [COP-1](copula.md#rule): *quae* in the nominative (*prudentia* `nsubj`), *prudentia* in the ablative of quality (*qua* `det`).

    **REL-9.** A noun or adjective inside the relative clause. A relative agreeing with a noun is always `DET` `det` of that noun (REL-3).

    - The antecedent is repeated (*iter, quo itinere uenit*) or taken up by an apposition (*Cumae, quam urbem tenebat*): the relative clause is `acl:relcl` of the first noun, and the second keeps its function inside the relative clause.
    - The antecedent is written only inside the relative clause (*quam urbem statuo, uestra est*): the relative clause is autonomous (REL-2).
    - An adjective, often a superlative (*uasa quae pulcherrima uiderat*), is a secondary predicate inside the relative clause, `advcl:pred` of its verb ([PRD-1](praedicatiuum.md#rule)).

    **REL-10.** Relative pronoun not repeated, or resumed. When a second coordinated clause would need a relative in another case (*quos adduxerat neque adfuerant*), its predicate is `conj` of the first and the relative is not restored ([GEN-7](principia.md#rule)). A personal or anaphoric pronoun that resumes the relative within the same clause (*cuius fructus eius*, Late Latin) is its `appos` ([NOM-3](nomen.md#rule)); the relative keeps its function.

    **REL-11.** *quisquis*, *quicumque*, *utercumque*, *ubicumque*, *quoquo* introduce relative clauses like any other. If the clause fills a slot in the main clause (*quidquid rogaueris dabo*), REL-2 applies. If it is concessive ("whatever…", *quidquid id est, timeo Danaos*), it is `advcl:relcl` of the main predicate. The word keeps its function in its own clause.

    **REL-12.** Relative adverbs of time, cause and person. After a noun of time, *cum* "when" (*fuit tempus cum*), after *causa*, *ratio*, *res*, the words *cur*, *quare*, *quamobrem* (*causa cur*), and *unde*, *ubi*, *quo* referring to a person (*is unde petitur*) are relative adverbs: `ADV`, `advmod:tmod` for *cum*, `advmod` for cause, `advmod:lmod` for the others. The clause is `acl:relcl` of the noun or pronoun, as in [CIR-3](circumstantiales.md#rule). *ex quo* "since", without an antecedent, is the relative pronoun: *quo* `obl:tmod`, the clause `advcl:relcl`.

    **REL-13.** Other slots of the autonomous relative clause. Coordinated with a noun (*erum et lenonem et qui dedit*), it is `conj` of the noun. As subject of an ablative absolute (*remisso quod erepturi erant*), it is `csubj:relcl` of the participle. Used as an address (*o qui regis terras, audi*), it is `vocative` ([VOC-1](uocatiuus.md#rule)). Under a preposition (*praeter quos nominaui*), it is `advcl:relcl` (`ccomp:relcl` if the verb requires the phrase), with the preposition as `mark` ([PRE-7](praepositiones.md#rule)).

    **REL-14.** Several relative clauses. Coordinated, with or without a conjunction, and with the same scope (*leges quibus pareant, quas obseruent*): the second is `conj` of the first ([CO-5](coordinatio.md#rule)), and each relative pronoun keeps its function. Nested, when the second bears on the antecedent as already determined by the first (*eis qui trans Rhenum incolunt, quibuscum bellum gerunt*): each is `acl:relcl` of the antecedent. The test is coordination: if *et* can be added, the first analysis applies. A relative clause that expands an autonomous relative clause (*qui fruges inuenerunt, a quibus exculti sumus*) is `acl:relcl` of the predicate of the latter. A preposition left out before the relative (*in ista sum sententia qua te fuisse scio*) is not restored.

**Tests.**

1. Connective relative or sentence-final relative clause? Follow the edition's sentence division. After a full stop, a question mark or an exclamation mark, apply REL-4: the clause is the root. After a semicolon or a colon, REL-4 also applies, but the clause depends on the preceding main clause. After a comma, the clause is a relative clause (REL-1).
2. Autonomous relative or indirect question, with the shared forms (*quae*, *quod*, *ubi*)?
    - The subjunctive after a verb of asking, knowing or saying points to an indirect question (REL-5).
    - The indicative points to a relative clause (REL-2).
    - Forms that only the interrogative has (*quis*, *quid*, *uter*) always mark an indirect question.
3. Relative clause of purpose or adnominal relative? The clause of purpose is in the subjunctive, depends on a verb of action (*mitto*, *do*, *relinquo*, *deligo*, *uenio*, *arcesso*) and says what the action is for: *qui* can be replaced by *ut is* (REL-2). If the clause says which person or thing is meant, it is `acl:relcl` (REL-1).

**Grounds.**

- Pinkster (II, § 18.16) also gives the autonomous relative as a third argument in the dative or ablative (ex. c, *resolui argentum quoi debeo*, Pl. *Men.* 929; ex. n), and as a secondary predicate: the clause "of purpose", whose subject refers to an argument of the main clause, even a named one (*legatos qui istum laudarent miserit*, Cic. *Ver.* 2.13). He sets it apart from the adnominal relative (§ 18.16, ex. ae; § 18.26). A secondary predicate depends on the verb (PRD-1), hence `advcl:relcl`.
- A relative that comments on a whole clause is a "clausal apposition" (§ 18.27: *quod imperatum est*, *quod caput est*, *id quod non spero*). `appos` links noun phrases; for a relative that modifies a clause, UD has `advcl:relcl`.
- Pinkster (II, ch. 18) distinguishes three types:
    - adnominal relative clauses (§ 18.3–18.14);
    - autonomous relative clauses, which fill the same functions as noun phrases: subject, object, adjunct (§ 18.15–18.16);
    - relative connexion, which links independent sentences (§ 18.28).
- He admits that the line between connexion and an afterthought relative is not always certain (§ 18.28). The standard therefore relies on the edition's punctuation.
- The connective relative stands for *et is*, *sed is* or *is enim* (§ 18.28). These are the links that CO-5 separates, hence `conj` or `parataxis` when the edition does not cut the sentence. Pinkster adds that editors vary in their punctuation.
- For relatives versus indirect questions, Pinkster (II, § 15.61) gives mood and the form of the pronoun as clues.
- UD allows the `:relcl` subtype on clausal relations. CIRCSE, ITTB, UDante and LLCT use it for autonomous relatives.
- For the following rules, Pinkster (II): § 18.2 and 18.10, interlaced relative clauses (REL-6); § 18.8, attraction (REL-7; Verg. *Aen.* 1.573); § 18.27, disjunct relative clauses (REL-8); § 18.14 and 18.18, adjective inside the relative clause and repeated noun (REL-9); § 18.30, relative not repeated or superfluous (REL-10); § 18.31–18.33, indefinite relatives (REL-11); § 18.37–18.39 and 16.26, relative adverbs, *cum* included (REL-12); § 18.16 and 22.56, functions of the autonomous relative clause (REL-13).
- REL-14 follows II, § 18.13 (multiple relative clauses, coordinated or nested), 18.17 (expanded autonomous relative clause; Cic. *Tusc.* 1.62) and 18.11 (omitted preposition; Cic. *Leg.* 3.33).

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
