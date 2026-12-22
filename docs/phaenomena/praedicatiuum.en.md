# Predicative adjectives

*Laetus uenit*, *nudus asto*, *satis uiuus peruenero*, *abeunt securi domum*: the adjective agrees with the subject (or object), but says what state it is in at the time of the action. It is neither an attribute nor the complement of a verb of being (*fio*, *uideor*). UD has no relation of its own for this free predicative: should it attach to the verb or to the noun, as `xcomp`, as `advcl`, or with the `advcl:pred` subtype?

## Rule

!!! abstract "Standard"
    **PRD-1.** An adjective, noun or quantifier used as a (free) secondary predicate states the condition of its referent during the action of the main verb. It depends on that verb as `advcl:pred`: *laetus uenit*, *nudus asto*, *abeunt securi domum*, *quaestorem consul ornaram*, *quos omnes uicit*. It never depends on the noun.

    **PRD-2.** The complement of a copular verb other than *sum* (*fio*, *uideor*, *maneo*, *euado*, *exsisto*, *appareo*, *nascor*, *appellor*, *dicor*, *clueo*, *audio* "be reputed") is obligatory. It depends on the verb as `xcomp`. So does the perfect participle with *fio* (*coctus fieret*, Late Latin), and with *deuenio* meaning "become": neither is ever `aux:pass` ([COP-4](copula.md#rule)). With *uenio*, a verb of motion, the participle is a free secondary predicate (PRD-1).

    **PRD-3.** The object complement is `xcomp` ([OC-1](complementum-obiecti.md#rule)).

    **PRD-4.** Secondary predicate in another case. A genitive of quality (*annorum octoginta profectus est*) and an optional predicative dative (*auxilio uenit*, *dono dedit*, *praesidio reliquit*) are `advcl:pred` of the verb, like an agreeing noun. The dative of the person stays `obl:arg` or `obl`. If the dative is required (*laudi ducere*), it is `xcomp` ([OC-6](complementum-obiecti.md#rule)). A dative with a genitive or a possessive saying for whom the action is done (*librum lego meae uoluptati*) is `obl`. The ablative and the prepositional phrase come under PRD-6.

    **PRD-5.** *idem* and *ipse* referring to a subject or object already expressed and separated from it (*Caesar haec idem fecit* "also did this"): *idem* "at the same time, also" and *ipse* "in person" are `advcl:pred` of the verb, whatever their case. Next to the noun or pronoun (*Caesar ipse*, *ego idem*), they are its `det` ([DET-5](determinans.md#rule), [DET-6](determinans.md#rule)). Alone, with no other subject in the sentence (*ipse uenit*), they are `nsubj`.

    **PRD-6.** Secondary predicate in the ablative or under a preposition. An optional phrase that says in what state, with what appearance or equipment the subject or object is during the action is `advcl:pred` of the verb. The noun is its head, the adjective its `amod`, the preposition its `case`. The class of the noun decides:

    - *animus*, *mens*, *pectus* in the ablative with a modifier (*infesto animo uenit*, *magno animo pugnat*, *obstinata mente perfer*);
    - a body part, garment or attire in the ablative with a modifier (*turbido uultu stabat*, *ueste famulari se inmisit*), if test 5 is positive;
    - the same nouns and weapons under *cum* or *sine* (*stetit cum telo*, *cum gladio cruento comprensus*, *sine mente iacet*);
    - a noun of feeling under *cum* or *sine* with *sum* and a verb of position, *sto*, *sedeo*, *iaceo* (*cum timore domi esse*: `advcl:pred` of *domi*);
    - *pro* and *in* "in the capacity of, by way of" (*pro consule missus est*, *in magno munere dedit*).

    A participle agreeing with a noun of these classes is its `acl` ([PTC-1](participium.md#rule)): *demisso capite discessit*, *crinibus passis ibant* are not ablative absolutes. They are if the participle has an agent or complement of its own, or if the body part does not belong to the subject or object ([ABS-1](ablativus-absolutus.md#rule)).

    These stay `obl`: manner, expressed by a noun of action, quality or feeling (*magna cura scribit*, *mira celeritate*, *cum dignitate uiuit*, *hoc modo*), the company of a person (*cum amicis uenit*) and the instrument (*sua manu scripsit*, *oculis uidit*).

**Tests**, applied in order:

1. Secondary predicate or attribute? Set the adjective apart in a clause "and he was … at that moment". If the statement keeps its meaning, it is a secondary predicate (PRD-1). If the adjective identifies the referent, it is an attribute (`amod`).
2. Secondary predicate or adverb? An agreeing adjective is a predicate (PRD-1), even when English renders it with an adverb (*laetus* "gladly").
3. Secondary predicate or apposition? A noun limited to the time of the action (*consul*, "when I was consul") is a predicate (PRD-1). A noun that identifies the referent permanently is an apposition (`appos`).
4. Optional or obligatory? If removing the word changes the meaning of the verb (*fit*, *uidetur*), apply PRD-2. Otherwise, apply PRD-1.
5. State or instrument, for a body part or garment? If the phrase can be set apart with *sum* (*turbido uultu erat*, *demisso capite erat*), apply PRD-6. Otherwise (*sua manu scripsit*), it is an instrument, `obl`.

**Grounds.**

- Pinkster (II, ch. 21) defines the secondary predicate as an optional constituent that agrees with an argument without being its attribute. It holds at the time of the main verb (§ 21.1: *maesti… se receperunt*, *quos omnes vicit*, *quaestorem consul ornaram*).
- He distinguishes it from the adverb (§ 21.20) and from apposition (§ 21.21).
- For Pinkster, no relation of meaning links the secondary predicate to the verb. The standard still attaches it to the verb, for two reasons:
    - UD has no double attachment in the basic tree;
    - the verb is the only head that gives the same tree whether the noun is expressed or not.
- Pinkster contrasts this optional constituent with the obligatory complements of copular verbs (I, § 4.97) and the object complement (I, § 4.87). This is UD's distinction between `advcl` and `xcomp`.
- PRD-4 follows II, § 21.10 (genitive) and 21.11, table 21.1 (optional predicative dative). PRD-6 follows II, § 21.12 (ablative: Pl. *Aul.* 79; Cic. *Ver.* 2.149; Turp. *com.* 167–168) and 21.13 (preposition: Cic. *Catil.* 1.15; Cic. *Att.* 16.6.2). Pinkster gives the classes of nouns there, and treats *demisso capite* (Cic. *Clu.* 58) and *crinibus passis* (Verg. *Aen.* 1.480) with secondary predicates, noting that one may hesitate with the ablative absolute. Nouns of action, quality and feeling form manner adjuncts (I, § 10.44 and 10.46). PRD-5 follows I, § 11.142–11.146, and II, § 21.24. The copular verbs added to PRD-2 come from I, § 4.97.
- *fio* with a perfect participle is described in I, § 5.17 (Petr. 74.4), with *uenio* and *deuenio* in the appendix. Pinkster sees an incipient auxiliary there; the standard departs from him, because *fio* is not in UD's list of Latin auxiliaries ([Departures from Pinkster](../regulae.md#departures-from-pinkster)).

**Compared with adnotationes-latinae.** The rule is the same for adjectives (decisions 25 and 28). This page adds quantifier predicates and the tests. **Validated departure** (11 December 2026; the same as [NOM-5](nomen.md#rule)): that standard makes a noun predicated of a pronoun or of an unexpressed subject `xcomp` (*nos consules perferemus*, *ego uideo consul*, *te imperatorem desiderant*). PRD-1 makes it `advcl:pred` (*quaestorem consul ornaram*), like the adjective, because Pinkster treats these nouns as secondary predicates (ch. 21), not as complements required by the verb. PRD-4 and PRD-5 settle points the standard does not deal with. **Departure validated** (22 December 2026): the standard marks every adjunct in the ablative or under a preposition `obl`; PRD-6 takes out those that Pinkster places among the secondary predicates.

## At a glance

| Standard | *nudus asto* | Attachment | Complement of a verb of being (*fit nudus*) |
|---|---|---|---|
| UD (general rule) | `xcomp` or `advcl`; subtype `advcl:pred` allowed | the verb | `xcomp` |
| [CIRCSE](../normes/circse.md) | **`advcl:pred`** (90%) | the verb | `xcomp` |
| [Perseus](../normes/perseus.md) | **`xcomp`** | **the verb or the noun** (49% and 45%), following the LDT | `xcomp` |
| [PROIEL (UD)](../normes/proiel-ud.md) | `xcomp` or `advcl` | mostly the verb; `acl` on the noun | `xcomp` |
| [ITTB](../normes/ittb.md) | `xcomp` on the verb, or `advcl:pred` on the noun | both | `xcomp` |
| [LLCT](../normes/llct.md) | `xcomp` | the verb | `xcomp` |
| [UDante](../normes/udante.md) | `advcl:pred` (60%), otherwise `xcomp` | the verb | `xcomp` |
| [LDT](../normes/ldt.md) | `ATV` (on the noun) or `AtvV` (on the verb) | both | `PNOM` |
| [PROIEL](../normes/proiel.md) | `xadv` (adverbial) or `xobj`, with a secondary `xsub` edge to the noun | the verb | `xobj` |
| [adnotationes-latinae](../normes/adnotationes.md) | `advcl:pred` (decision 25), as in CIRCSE | the verb | `xcomp` (decision 28) |

### Points of divergence

- **`advcl:pred` or `xcomp`.** CIRCSE introduced `advcl:pred` for the free predicative, and UDante took it up. The converted treebanks stay with `xcomp`, the relation UD first gives to controlled predicative complements: Perseus (94% of its predicatives), LLCT (99%), PROIEL and ITTB (about half). CIRCSE keeps `xcomp` for the complement of verbs of being (*fit*, *uidetur*) and, most of the time, for object complements (*facere miserum*), but not always (*inuiolata reddat*: `advcl:pred`; see [Object complement](complementum-obiecti.md)).
- **Verb or noun (Perseus).** The LDT distinguishes a predicative attached to the noun (`ATV`, *miserae… mihi*) from one attached to the verb (`AtvV`). The conversion keeps both heads and uses `xcomp` in both cases: one Perseus predicative in two depends on the noun or pronoun (*forsan et miserae mihi*: *miserae* `xcomp` of *mihi*). Elsewhere the predicative almost always depends on the verb, except in ITTB, which makes a third of its predicatives `advcl:pred` on the noun.
- **Predicative or attribute.** The line is blurred, especially in poetry (*tardas adverterit auris*, *perpetuum deducite carmen*). An attribute (`amod`) is not counted here, so neither is a predicative that a treebank annotated as `amod`.
- **Participles.** The appositive participle raises the same question: see [Participles](participium.md), where CIRCSE uses `advcl:pred` for 22% of its participles.

## Frequencies

Each adjective (ADJ) as `advcl:pred`, `xcomp`, `advcl` or `acl`, without a copula, whose head is not a verb of being or a verb with an object complement (*sum*, *fio*, *uideor*, *uideo*, *maneo*, *appello*, *uoco*, *nomino*, *dico*, *existimo*, *puto*, *iudico*, *reputo*, *aestimo*, *arbitror*, *credo*, *censeo*, *habeo*, *reddo*, *facio*, *efficio*, *creo*, *declaro*, *duco*, *nascor*, *euado*, *exsisto*, *appareo*, *praesto*, *ostendo*, *sentio*, *inuenio*, *relinquo*, *nuncupo*). Analysis: relation of the adjective and part of speech of its head.

--8<-- "praedicatiuum-frequences.en.md"

## Examples

The highlighted words are the adjective and its head. The last example, from Phaedrus, shows a predicative that Perseus attaches to the pronoun.

--8<-- "praedicatiuum-exemples.en.md"
