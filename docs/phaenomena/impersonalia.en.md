# Impersonal verbs and the reflexive

*oportet Heliam uenire*, *licet mihi dicere*, *salvos sis licet*, *me pudet facti*, *mea interest*, *pugnatum est*, *pluit*, *ipsa se classis premit*: an impersonal verb has no personal subject. Its subject is a clause (infinitive, *ut*, *quod*, bare subjunctive), or it has none. Latin has no expletive subject, and the reflexive *se* is always an argument.

UD attaches a subject clause as `csubj`. The treebanks diverge:

- PROIEL uses `ccomp` and `xcomp`;
- ITTB often leaves the clause without a direct link, or attaches it as `advcl`;
- the others follow `csubj`.

## Rule

!!! abstract "Standard"
    **IMP-1.** The clause that goes with an impersonal verb is its subject: `csubj`. This covers an infinitive clause (with or without an accusative), a clause with *ut*, *quod* or *ne*, and a subjunctive without a subordinator.

    The verbs concerned are *oportet*, *licet*, *libet*, *decet*, *placet*, *constat*, *apparet*, *accidit*, *contingit*, *fit*, *sequitur*, *interest*, *refert*, and *necesse est* or *opus est* ([ACI-1](accusativus-cum-infinitivo.md#rule), [UT-1](ut-completiva.md#rule)). So in *salvos sis licet*, *sis* is `csubj` of *licet*.

    **IMP-2.** The accusative with *oportet* + infinitive (*te oportet ire*) is the subject of the infinitive (`nsubj` of *ire*), which is `csubj` of *oportet*. The dative with *licet*, *libet*, *placet*, *expedit* (*licet mihi*) is `obl:arg` of the impersonal verb ([OBQ-1](obliqui.md#rule)). When the infinitive is *esse* with a predicate (*licet mihi esse beato*), the predicate heads the `csubj` clause and *esse* is its `cop` ([COP-1](copula.md#rule)).

    **IMP-3.** Verbs of feeling (*pudet*, *piget*, *paenitet*, *taedet*, *miseret*):

    - the person who feels, in the accusative, is `obj`;
    - the cause, in the genitive, is `obl:arg`; so is the genitive of the person before whom one feels shame (*deum me pudet*);
    - if the cause is a clause or a neuter pronoun (*facti nec facti piget*, *hoc me pudet*), it is `csubj` or `nsubj`.

    **IMP-4.** *interest* and *refert*: the person concerned, in the genitive (*aratoris interest*), or the possessive in the feminine ablative (*mea*, *tua*, *sua*), is `obl:arg`; the possessive stays `DET`. The thing that matters is `csubj` (a clause) or `nsubj` (a neuter pronoun). The degree is an adjunct: `obl` for a genitive (*magni*, *tanti interest*), `advmod` for an adverb (*multum*, *maxime*). So is the purpose in *ad* + accusative, `obl` (*ad honorem nostrum interest*).

    **IMP-5.** Impersonal passive (*pugnatum est*, *itur*, *uentum est*, *mihi persuasum est*, *dictum est*): the participle is the head, *est* is `aux:pass`, and there is no subject. A clause depending on the verb (*dictum est quod…*, *persuasum est ut…*) is `csubj:pass`. A dative required by the verb is `obl:arg` ([OBQ-1](obliqui.md#rule): *mihi persuasum est*). The dative of agent is `obl:agent` ([AG-2](agens.md#rule): *mihi deliberatum est*), and a free dative `obl` ([OBQ-3](obliqui.md#rule)).

    **IMP-6.** Weather verbs (*pluit*, *tonat*, *ningit*, *lucescit*, *uesperascit*) normally have no subject. A noun in the nominative, if there is one, is `nsubj` (*pluit nimbus*, *dies illucescit*); what falls is `obj` in the accusative (*sanguinem pluit*) and `obl` in the ablative (*imbri lapidauit*). An expletive subject is never added, and the relation `expl` is not used in Latin.

    **IMP-7.** The reflexive *sui* / *sibi* / *se* is `PRON`, with `Reflex=Yes`. It always takes the relation of its function:

    - `obj` (*se torquet*);
    - `obl:arg` (*sibi*, a required dative);
    - `obl` (*secum*, *inter se*);
    - `nsubj` in an infinitive clause (*dixit se uenturum*, [ACI-1](accusativus-cum-infinitivo.md#rule)).

    It is never `expl`, even with a middle meaning (*se mouere*, *se recipere*). *inter se* "mutually" is `obl`. *inuicem* "mutually, in turn" is `ADV` `advmod`; *in uicem*, in two words, is `obl`. The superfluous reflexive dative (*tibi habe*, *sibi uelle*) is `obl` too. The possessive *suus* is `DET` with `Reflex=Yes` ([POS-2](possessiuus.md#rule)).

    **IMP-8.** Impersonal *est* ("it is possible, it is allowed, it is the case that") + infinitive or clause (*scire est*, *est ut*): *est* is the head (`AUX`, [COP-2](copula.md#rule)), and the infinitive or clause is its `csubj` (IMP-1). Impersonal *habet* (*bene habet* "that's good") is `VERB` with no subject. In Late Latin, *habet* "there is" (and *facit*) takes an accusative: it is `obj`, unless it is an extent of space or time (`obl:lmod`, `obl:tmod`, [LT-1, LT-2](loca-tempora.md#rule)).

    **IMP-9.** *uenit mihi in mentem*: *in mentem* is `obl:arg` of *uenit*, with `LocFig=Yes` ([LT-4](loca-tempora.md#rule)), and the person in the dative is `obl`. The thing thought of is `nsubj` in the nominative (*haec mihi in mentem ueniunt*), `csubj` if it is a clause (*in mentem uenit ut…*), and `obl:arg` in the genitive: the verb is then impersonal (*uenit mihi Platonis in mentem*), as in IMP-3.

    **IMP-10.** *coeptus sum*, *desitus sum* + passive infinitive (*urbs coepta est oppugnari*, *desitum est disputari*): the participle is the head, *sum* is `aux:pass`, and the infinitive is `xcomp` ([ACI-2](accusativus-cum-infinitivo.md#rule)), never `csubj:pass`. The passive of the first verb merely repeats that of the infinitive. The subject is `nsubj:pass` of *coeptus*; with an impersonal infinitive there is no subject.

    **IMP-11.** *opus est*, *usus est* "there is need of": *opus* (or *usus*), `NOUN`, is the head and *est* is `cop`. The thing needed is `obl:arg` in the ablative (*opus est pecunia*) and `nsubj` in the nominative (*dux nobis opus est*). The person in the dative is `obl`. A neuter participle in the ablative (*mature facto opus est*, *opus est istuc exquisito*) is a clause: `ccomp`. It keeps its complements: *istuc* `obj`, a clause `ccomp`. An infinitive or a clause is `csubj` (IMP-1).

**Tests.**

1. Subject or complement? Replace the clause with *hoc*. If *hoc oportet*, *hoc licet*, *hoc accidit* work, the clause is the subject (`csubj`). If you must say *hoc dico*, it is the object (`ccomp`).
2. Impersonal passive? The participle is neuter singular, no nominative noun or pronoun agrees with it, and there is no subject clause. This is IMP-5 without `csubj`.

**Grounds.**

- Pinkster (I, § 4.13–4.14) calls impersonal those verbs restricted to the third person singular, with no personal subject. Their subject is often a clause: an infinitive, or a bare subjunctive as in *salvos sis licet*. Hence IMP-1 and test 1.
- Two-place *licet* has a dative experiencer, coreferential with the subject of the infinitive (§ 4.14). Hence IMP-2.
- Verbs of feeling have the experiencer in the accusative and the cause in the genitive or as a subject clause (§ 4.48). Hence IMP-3.
- *interest* and *refert* have the person in the genitive, or the possessive in the feminine ablative (§ 4.49). Hence IMP-4.
- Verbs with no argument, such as *pluit*, are described in § 4.90. Pinkster also finds an explicit subject there (*pluit … nimbus*, Col. 10.364), and the substance in the accusative or, more often, in the ablative (*imbri lapidauit*, Liv. 43.13.4), hence IMP-6. He describes the impersonal passive in § 5.21.
- UD defines `csubj` for a subject clause, and reserves `expl` for languages with an empty subject. Latin has none.
- Four treebanks out of six use `csubj` under *licet* and *oportet* (CIRCSE, Perseus, LLCT, UDante).
- He also describes existential *est* with an infinitive or a clause as subject (§ 4.15: *scire est*), and impersonal *habet* (§ 4.16: *bene habet*; in Late Latin, *habet* and *facit* as "one-place verbs with an accusative argument", close to the *sujet réel* of French *il y a*); hence IMP-8.
- *deum me pudet* is described in § 4.48 (I, appendix), degree and purpose with *interest* in § 4.49, the superfluous reflexive dative in § 10.70 (appendix). *inuicem* is described in § 5.26. IMP-9 follows I, § 4.36 (genitive or nominative subject; Cic. *Fin.* 5.2). IMP-10 follows I, § 5.13, which treats *coepi* and *desino* as phasal auxiliaries put in the passive to match the infinitive. IMP-11 follows I, § 4.33 and 5.14, and II, § 15.133 (*opus mi est istuc exquisito*).

**Compared with adnotationes-latinae.** That standard does not detail impersonal verbs. This page extends rule [ACI-1](accusativus-cum-infinitivo.md#rule) (`csubj`) and does not depart from it.

## Summary

| Standard | *oportet* + infinitive | *licet mihi* | impersonal passive | *se* |
|---|---|---|---|---|
| UD (general rule) | `csubj` | `obl` | no subject | relation of its function |
| [CIRCSE](../normes/circse.md) | `csubj` | `obl:arg` | no subject | `obj`, `obl` |
| [Perseus](../normes/perseus.md) | `csubj` | `obl` | — | `obj`, `obl`, `nsubj` |
| [PROIEL (UD)](../normes/proiel-ud.md) | **`ccomp`** or **`xcomp`** | `obl:arg` | no subject | `obj`, `obl`, `nsubj`; sometimes **`obl:agent`** |
| [ITTB](../normes/ittb.md) | `csubj`; often **unlinked** or **`advcl`** | `obl:arg` | `csubj:pass` | `obl`, `obj`, **`nmod`** |
| [LLCT](../normes/llct.md) | `csubj` | `obl:arg` | `csubj:pass` | `obl`, `nmod` |
| [UDante](../normes/udante.md) | `csubj`; sometimes `advcl` | `obl:arg` | `csubj:pass` | `obl`, `obj` |
| [adnotationes-latinae](../normes/adnotationes.md) | not specified | not specified | not specified | not specified |

### Points of divergence

- ***oportet*, *licet*.**
    - PROIEL attaches the infinitive as `ccomp` (108 cases) or as `xcomp` (40 under *licet*), like the object of a personal verb.
    - ITTB often leaves *oportet* with no direct clause (205 cases), or attaches an *ut* clause to it as `advcl` (474 cases). UDante does the same 19 times.
- **Reflexive.** PROIEL sometimes tags *se* as `obl:agent` (34 cases), after a passive. ITTB and LLCT use `nmod` when *sui* is a genitive complement of a noun (288 and 12 cases).

## Frequencies

Two cases are counted:

- each verb from a list of impersonals (*oportet*, *licet*, *libet*, *decet*, *dedecet*, *placet*, *constat*, *apparet*, *accidit*, *contingit*, *interest*, *refert*, *pudet*, *piget*, *paenitet*, *taedet*, *miseret*), with the relation of the infinitive or clause depending on it ("-" if there is none);
- each reflexive *sui* / *se*, with its category and relation.

--8<-- "impersonalia-frequences.en.md"

## Examples

Highlighted words are the impersonal verb and its clause, or the reflexive. The last three examples show:

- a clause as `ccomp` under *oportet* in PROIEL;
- *oportet* with no attached clause in ITTB;
- an infinitive as `xcomp` under *licet* in UDante.

--8<-- "impersonalia-exemples.en.md"
