# Governed ablative, genitive and dative

*Abutere patientia nostra*, *obliuiscere caedis*, *parcere subiectis*: some verbs govern a case other than the accusative. Their complement is an argument, just like a direct object, but it does not have that form. UD reserves `obj` for the direct object (in Latin, the accusative) and classes other complements as obliques (`obl`), sometimes marked by the subtype `obl:arg`. Should these complements be `obj`, `obl:arg` or plain `obl`?

## Rule

!!! abstract "Standard"
    **OBQ-1.** Only the accusative object is `obj`. A complement that the verb requires in another case is `obl:arg`:

    - in the ablative: *utor*, *fruor*, *potior*, *careo*, *egeo*, *abundo*;
    - in the genitive: *obliuiscor*, *memini*, *misereor*;
    - in the dative: *parco*, *noceo*, *impero*, *pareo*, *faueo*, *studeo*, *credo*, and compounds such as *praesum* and *insto*.

    **OBQ-2.** The dative recipient of three-place verbs (*do*, *dico*, *mitto*, *promitto*, *ostendo*, *affero*) is `obl:arg`. It stays so when the verb is used as a support verb (*magnum nobis attulit dolorem*, *spem alicui dare*): the dative is the verb's third argument, not a free dative. `iobj` is not used for Latin.

    **OBQ-3.** A free dative (interest, ethical, judgement) is `obl`. The possessive dative with *sum* is the predicate ([COP-1](copula.md#rule)), unless a subject complement or a place is present: it is then `obl` of that predicate (*mihi domus Romae est*: *Romae* is the head, *mihi* `obl`).

    **OBQ-4.** The complement that a two-place adjective requires is also `obl:arg`: *dignus*, *plenus*, *cupidus*, *similis*, *carus*, *aptus*, *memor*, *peritus*. The genitive of quantity (*satis pecuniae*) is `nmod`.

    **OBQ-5.** The price or value is `obl:arg` of verbs meaning to cost, to be worth or to value (*magni aestimo*, *magno constat*, *minimo ualet*): the verb requires it. It is `obl` of verbs of buying, selling and hiring (*emo*, *uendo*, *ueneo*, *loco*, *conduco*: *uendo decem denariis*, *magno emit*), which are complete in meaning without it.

    **OBQ-6.** A prepositional phrase required by the verb is `obl:arg`, by the same test as OBQ-1. This covers the associative *cum* of verbs that need two participants (*coire cum*, *coniurare cum*, *communicare aliquid cum aliquo*), the *ab* of verbs of difference (*differre ab*, *dissentire ab*, *abhorrere ab*), and the other constructions that Lewis & Short or Latin-VALLEX give the verb (*pertinere ad*, *temperare a*). It also holds for a required figurative place (*pertinere ad*). A literal place, even when required, stays `obl:lmod` ([LT-5](loca-tempora.md#rule)).

    **OBQ-7.** The accusative of an intransitive verb used transitively is `obj`. This covers the internal object, of the same root or meaning as the verb (*turbas turbare*, *fraudem frausus sit*, *uitam uiuere*), and the extended use of an intransitive verb (*flere aliquem*). The accusative of duration falls under [LT-2](loca-tempora.md#rule), and the adverbial neuter under [DA-9](accusatiuus-duplex.md#rule).

**Tests.** A complement is required if either condition holds:

- Lewis & Short or Latin-VALLEX gives the verb or adjective this construction, in this sense;
- or, without the complement, the verb changes meaning or becomes incomplete (*utor* alone, *parco* alone).

Otherwise the complement is `obl`. A doubt between `obl:arg` and `obl` is settled by the valency list, not by intuition.

**Grounds.**

- Pinkster (I, § 4.23–4.36) treats these complements as the objects of two-place verbs governing a case other than the accusative: dative (§ 4.24–4.25), ablative (§ 4.28–4.32), genitive (§ 4.34–4.36).
- He treats the recipient as the third argument of three-place verbs (§ 4.52; for *affero*, § 4.52: *nisi mi huc argenti affert*, and § 4.82: *affer mihi arma*). Among support verbs, whose object names the event, he cites *affero* with this same dative (§ 4.4: *suspicionem multis attulit*).
- He treats the adjective's complement as an argument (§ 4.92: *dignus verberibus*).
- UD keeps `obj` for the direct object and classes the other arguments as obliques.
- The subtype `obl:arg` is used by CIRCSE, PROIEL, ITTB and UDante.
- Perseus uses `obj` for ablatives and genitives. This is a leftover of the LDT's `OBJ` relation, which did not distinguish cases, and the standard does not follow it.
- Prepositional phrases are arguments for him just as cases are: associative *cum* (§ 4.38, table 4.8; with three places, § 4.69: *cum periculis nostris sua communicare*), the *ab* of verbs of difference (§ 4.39: *ab hac consuetudine differunt*), and other prepositions (§ 4.40, § 4.68–4.70); hence OBQ-6. He calls the accusatives of *turbas turbare* or *fraudem frausus sit* cognate objects (§ 4.21), and describes the transitive use of one-place verbs (§ 4.10: *fleo* + accusative); hence OBQ-7.
- Price is for him an argument of verbs of costing, being worth and valuing (§ 4.32, § 4.65), but a satellite of verbs of buying, selling and hiring (§ 10.56: *emi uirginem triginta minis*); hence OBQ-5.

**Compared with adnotationes-latinae.** The rule is the same (decision 21). It already gives `obl:arg` to prepositional arguments (*pertineo ad*), as OBQ-6 does. There is one **validated departure** (11 December 2026): complements of adjectives, which the norm left as `obl` or `nmod`, are `obl:arg` here (OBQ-4).

## At a glance

| Standard | *utor*, *careo* + abl. | *obliuiscor* + gen. | *parco*, *impero* + dat. | Recipient of *do*, *dico* |
|---|---|---|---|---|
| UD (general rule) | `obl` (subtype `obl:arg` allowed) | `obl` | `obl` or `iobj` | `iobj` or `obl` |
| [CIRCSE](../normes/circse.md) | `obl:arg` | `obl:arg` | `obl:arg` | `obl:arg` |
| [Perseus](../normes/perseus.md) | **`obj`** | **`obj`** | `obl` | mostly `obl:arg`, otherwise `obl` |
| [PROIEL (UD)](../normes/proiel-ud.md), [ITTB](../normes/ittb.md), [UDante](../normes/udante.md) | `obl:arg` | `obl:arg` | `obl:arg` | `obl:arg` |
| [LLCT](../normes/llct.md) | rare (`obl`) | — | `obl:arg` | `obl:arg` |
| [LDT](../normes/ldt.md) | `OBJ`, like the accusative | `OBJ` | `OBJ` | `OBJ` |
| [PROIEL](../normes/proiel.md) | `obl` (oblique argument, distinct from `adv`) | `obl` | `obl` | `obl` |
| [adnotationes-latinae](../normes/adnotationes.md) | `obl:arg` if the valency list gives the verb this case, `obl` otherwise | `obl:arg` | `obl:arg` | `obl:arg` (decision 21) |

`iobj` is almost absent from Latin treebanks: 8 in CIRCSE, 4 in Perseus, 6 in ITTB, 28 in LLCT, 1 in UDante, none in PROIEL. The recipient dative is an oblique like the others.

### Points of divergence

- **`obj` outside the accusative (Perseus).** The LDT does not distinguish cases in its `OBJ` relation, which also covers 1,301 ablatives and 101 genitives in LDT 2.1. The conversion to UD keeps `obj` for the ablative and the genitive: UD Perseus has 198 ablative and 34 genitive `obj` out of 2,501, against 2 and 2 out of 2,772 in CIRCSE. In the *Catilinarians*: *abutere patientia nostra*, *obliuiscere caedis*, and even *meis praesidiis circumclusum*, which is not a governed complement.
- **Dative of intransitive verbs.** Perseus makes the dative of *parco*, *impero*, *noceo* `obl`, but most recipients of *do* and *dico* `obl:arg` (50 out of 72). The other UD treebanks mostly make both `obl:arg`.
- **Argument or adjunct.** `obl:arg` requires knowing which cases the verb governs. PROIEL takes this from its original format, which separates the governed oblique (`obl`) from the adjunct (`adv`). The adnotationes-latinae standard relies on a valency list (Latin-VALLEX, CIRCSE, Lewis & Short) and uses `obl:arg` only when the verb has that case there: a dative or ablative depending on an adjective (*carus*, *dignus*) stays `obl` or `nmod`.

## Frequencies

Each noun, pronoun, determiner or adjective without a preposition, in the ablative, genitive or dative, depending on a verb that governs that case: *utor*, *abutor*, *fruor*, *fungor*, *potior*, *uescor*, *careo*, *egeo*, *indigeo* (ablative); *obliuiscor*, *memini*, *reminiscor*, *misereor* (genitive); *parco*, *impero*, *noceo*, *faueo*, *pareo*, *resisto*, *obsequor*, *studeo*, *inuideo*, *ignosco*, *persuadeo*, *obtempero*, *subuenio*, *medeor* (dative). Analysis: case and relation.

--8<-- "obliqui-frequences.en.md"

## Examples

The highlighted words are the verb and its complement.

--8<-- "obliqui-exemples.en.md"
