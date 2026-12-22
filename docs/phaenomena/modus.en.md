# Wishes, injunctions and the middle voice

*utinam ille omnes copias eduxisset!*, *o si…*, *agedum, commoda matri manum*, *dic age*, *uelim scribas*, *fac uenias*, *caue facias*, *sis*, *lauor*, *uertitur*. Latin marks wishes and orders in three ways:

- with particles (*utinam*);
- with verb forms frozen into modulators (*age*, *sis*);
- with verbs of will construed with a subjunctive and no subordinator (*uelim scribas*, *fac uenias*).

The middle voice (*lauor* "I wash myself", *uertitur* "it turns") has passive form but no agent. These constructions are rare, and the treebanks handle them case by case. *age* is `INTJ` (CIRCSE), or `VERB` attached as `conj`, `parataxis` or `discourse` (PROIEL, UDante). *uideo* + subjunctive is sometimes analysed as a coordination.

## Rule

!!! abstract "Standard"
    **MOD-1.** *utinam* is `ADV` and depends on the predicate of the wish clause as `advmod`. That clause is the root. *o si* + subjunctive of wish: *o* follows [VOC-3](uocatiuus.md#rule), *si* is `SCONJ` `mark` of the predicate, and the clause stays the root, like an independent clause introduced by a subordinator ([CIR-7](circumstantiales.md#rule)).

    **MOD-2.** *age*, *agite*, *agedum* before an imperative or a hortatory subjunctive are `VERB` (lemma *ago*). They depend on the predicate of the order as `discourse`, not as `conj` or `parataxis`. *sis* ("if you please") and *sodes* used as politeness formulas are `ADV` `discourse`. *amabo*, *quaeso*, *obsecro* and *precor* fall under [OR-4](oratio.md#rule).

    **MOD-3.** *fac*, *uide*, *caue*, *uelim*, *nolim*, *malim*, *uellem* + subjunctive with no subordinator (*fac uenias*, *uelim scribas*, *uide sis*): the subjunctive clause is `ccomp` of the verb of will ([NEG-9](negatio.md#rule) for *caue*). It is not a coordination. *noli* + infinitive falls under [ACI-2](accusativus-cum-infinitivo.md#rule).

    **MOD-4.** The historical infinitive and the exclamatory infinitive clause (*me miserum esse!*) remain roots ([ACI-5](accusativus-cum-infinitivo.md#rule)). The verbless exclamatory accusative (*me miserum!*) follows [SV-3](sine-verbo.md#rule).

    **MOD-5.** Middle voice and intransitivisation (*lauor*, *uertor*, *moueor*, *feror* "rush", *exerceor*, *delector*): the verb keeps `Voice=Pass`, and its subject is `nsubj:pass`, since the form is passive ([LEM-9](lemmata.md#rule)). Deponents, by contrast, have an `nsubj` subject (adnotationes-latinae standard). With an active verb and *se* (*se mouet*), *se* is `obj` ([IMP-7](impersonalia.md#rule)).

    **MOD-6.** A subjunctive of wish, exhortation, deliberation or possibility in an independent clause (*eamus*, *quid faciam?*, *dicat aliquis*) has no structure of its own. The mood is carried by the feature `Mood=Sub`, and the clause is the root.

    **MOD-7.** An *ut* clause used as an indignant question (*tu ut umquam te corrigas?*, *egone ut te interpellem?*) is the root of its sentence. *ut* is `SCONJ` `mark` of its predicate, like sentence-initial *quamquam* ([CIR-7](circumstantiales.md#rule)), and *-ne* follows [INT-2](interrogatio.md#rule).

    **MOD-8.** An independent clause opened by a subordinator: a wish with *ut* (*ut te di perdant*), a comparison with *quasi* (*quasi tu nescias!*), a condition with *si* on its own, a direct question with *si* (*si licet sabbato curare?*, Late Latin). The subordinator is `SCONJ` `mark` and the clause is the root, as in MOD-1 and MOD-7. *qui* in a wish (*qui illum di perdant*) is the adverb *qui*, `ADV` `advmod`, like *utinam*.

    **MOD-9.** Oaths and set phrases in the subjunctive. A phrase inserted without a link (*ita me di ament*, *ita uiuam*, *pace tua dixerim*) is `parataxis` of the predicate of the sentence, like a parenthesis ([EX-5](extra.md#rule)); *ita* is `advmod` of the verb of the phrase. If the sworn statement depends on the phrase through a subordinator (*peream ni piscem putaui esse*, *moriar si…*, *ita me di ament ut ego laetor*), the phrase is the main clause; the clause in *ni*, *nisi*, *si* is `advcl`, the one in *ut* `advcl:cmp` ([COR-3](correlatiuae.md#rule)).

    **MOD-10.** Subject of an imperative. A nominative that says who is to act is `nsubj`, even when the verb is in the second person (*aperite aliquis*, *tu abi*). It is `vocative` only if it serves as an address ([VOC-1](uocatiuus.md#rule)). The third-person future imperative (*seruus esto*) has an ordinary subject.

**Tests.**

1. Coordination or complement? If the second verb in the subjunctive states the content of the first verb's will (*fac uenias* = "see to it that you come"), it is MOD-3. If it adds a second action, it is a coordination.
2. Passive or middle? The annotation is the same either way (`nsubj:pass`). Only an agent phrase ([AG-1](agens.md#rule)) marks the passive, and it does not change the subject's relation.

**Grounds.**

- Pinkster (I, § 6.27–6.33) describes imperative sentences and their modulators. Verb forms such as *age* or *amabo* modulate directive force without governing a clause (§ 6.29). Hence MOD-2.
- He treats *utinam* as the marker of wishes in subjunctive sentences, and notes that it does not combine with the imperative (§ 6.30). Hence MOD-1.
- Verbs of will in the subjunctive construed with a subjunctive without *ut* take argument clauses (II, § 15.64). Hence MOD-3.
- Chapter 5 (I) describes intransitivisation through the passive and the reflexive: the passive form without an agent expresses the middle. Hence MOD-5.
- Pinkster describes *ut* clauses used on their own as indignant questions, often with *-ne* on *ego* or *tu* (§ 6.26); hence MOD-7.
- MOD-8 follows I, § 6.17 (direct question with *si*; Vulg. *Luc.* 14.3) and 7.57 (wishes with *ut* and *qui*), and II, § 16.66 (*quasi* without a main clause). MOD-9 follows I, § 7.57, and II, § 22.47 (oaths). MOD-10 follows I, § 7.63 (*aperite aliquis*, Pl. *Mer.* 131).

**Compared with adnotationes-latinae.** That standard makes every verb other than *sum* a `VERB` (*age*), and the subject of a passive verb, but not of a deponent, an `nsubj:pass`. This page keeps those choices and does not depart from it.

## Summary

| Standard | *utinam* | *age* + imperative | *uelim* + subjunctive | middle (*uertitur*) |
|---|---|---|---|---|
| UD (general rule) | `advmod` | `discourse` | `ccomp` | `nsubj:pass` |
| [CIRCSE](../normes/circse.md) | `ADV` `advmod` | **`INTJ`** `discourse` | `ccomp` | — |
| [Perseus](../normes/perseus.md) | `ADV` `advmod` | — | `ccomp` | — |
| [PROIEL (UD)](../normes/proiel-ud.md) | `ADV` `advmod` | `VERB` **`conj`** or **`parataxis`** | `ccomp`; *uide* **`conj`** | — |
| [ITTB](../normes/ittb.md) | — | — | *uide* **`conj`** | — |
| [LLCT](../normes/llct.md) | — | — | — | — |
| [UDante](../normes/udante.md) | **`advmod:emph`** or **`discourse`** | `VERB` `discourse` | **`conj`** | — |
| [adnotationes-latinae](../normes/adnotationes.md) | not specified | `VERB` | not specified | `nsubj:pass` |

### Points of divergence

- ***age*.** CIRCSE makes it an interjection (`INTJ`, 5 cases). PROIEL coordinates it with the imperative it introduces or uses `parataxis`. UDante uses `discourse`.
- ***uide* + subjunctive.** PROIEL (2 cases), ITTB and UDante coordinate the two verbs (`conj`) instead of making the subjunctive the complement.
- ***utinam*.** UDante wavers between `advmod:emph` and `discourse`. The other treebanks use `advmod`.

## Frequencies

Three cases are counted:

- each *utinam*, *o si*, *age*, *agite*, *agedum*, *sis* (other than the form of *sum*) and *sodes*, with its category and relation;
- each *facio*, *uolo*, *nolo*, *malo*, *uideo* or *caueo* in the imperative or subjunctive (other than the third person) that has a dependent subjunctive with no subordinator, with the relation of that subjunctive.

--8<-- "modus-frequences.en.md"

## Examples

Highlighted words are the particle or modulator, or the verb of will and its subjunctive. The last example shows *uideo* + subjunctive coordinated in PROIEL.

--8<-- "modus-exemples.en.md"
