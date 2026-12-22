# The double accusative

*diuina scriptura nos docet hanc ueritatem*, *ouem rogabat ceruus modium tritici*, *me non rogabitis quicquam*, *hoc te moneo*, *milites flumen traducit*: some three-place verbs have two arguments in the accusative. One is the person taught or asked. The other is the thing taught or asked for, or, with compounds of *trans*, *circum* and *praeter*, the place crossed.

UD allows only one `obj` per verb. The treebanks resolve the conflict in three ways:

- `iobj` for the person (CIRCSE, Perseus, ITTB);
- two `obj` (PROIEL);
- various relations (LLCT).

Our rule [OBQ-2](obliqui.md#rule) excludes `iobj` in Latin. This page therefore fixes the second relation.

## Rule

!!! abstract "Standard"
    **DA-1.** With verbs of teaching and asking (*doceo*, *edoceo*, *dedoceo*, *rogo*, *interrogo*, *perrogo*, *consulo*, *percontor*, *oro*, *posco*, *reposco*, *exposco*, *flagito*, *postulo*, *celo*), the person in the accusative is `obj`: it is the accusative that becomes subject in the passive (*doceor*, *rogatus sum*). The thing taught, asked for or concealed is `obl:arg`, whether it is a noun (*sapientiam*, *modium tritici*) or a neuter pronoun (*quicquam*, *hoc*, *id*). If the person is not in the accusative, whether absent (*artem docet*) or in a prepositional phrase (*nummos ab eo poscit*: *eo* `obl:arg`, [OBQ-6](obliqui.md#rule)), the thing is the verb's only accusative: it is `obj` ([OBQ-1](obliqui.md#rule)), and `nsubj:pass` in the passive (*consulatus petitur*).

    **DA-2.** With *moneo*, *admoneo*, *hortor*, *cogo* and a neuter pronoun or adjective (*hoc te moneo*, *id te cogit*, *pauca te hortor*), the person is `obj` and the neuter is `obl:arg`, as in DA-1. Without the person, the neuter is `obj`.

    **DA-3.** With compounds of *trans*, *circum*, *praeter* (*traduco*, *traicio*, *transporto*, *circumduco*, *transmitto*), the thing moved is `obj`, and the place crossed or gone round is `obl:lmod` ([LT-1](loca-tempora.md#rule), [LT-5](loca-tempora.md#rule)): *milites flumen traducit*.

    **DA-4.** In the passive, the former object is `nsubj:pass`, and the retained accusative keeps its relation (`obl:arg` or `obl:lmod`): *rogatus sententiam*, *Rhenum traducti*.

    **DA-5.** The thing can be a clause: an indirect question (*rogo te quid facias*) or an *ut* clause (*rogo te ut uenias*). It is then `ccomp` ([INT-5](interrogatio.md#rule), [UT-1](ut-completiva.md#rule)), and the person stays `obj`.

    **DA-6.** It is not a double accusative when the second accusative is the object complement (*eum consulem creant*, *me miserum facis*). That falls under [OC-1](complementum-obiecti.md#rule) (`xcomp`), and both accusatives become nominatives in the passive.

    **DA-7.** The accusative of respect, naming the body part or aspect concerned, is `obl` of the verb or adjective it specifies, even with a passive participle: *tremit artus*, *os umerosque deo similis*, *nuda pedem*. It is not an object. Of two accusatives naming a whole and its part (*Latagum occupat os*), the whole is `obj` and the part `obl`.

    **DA-8.** With a verb of dressing in the autocausative passive (*induor*, *exuor*, *cingor*, *accingor*, *amicior*), the accusative of the garment is `obj`: *indutus togam*, *galeam induitur*. The subject stays `nsubj:pass` ([MOD-5](modus.md#rule)).

    **DA-9.** A neuter accusative used as a manner or quantity adjunct ("adverbial accusative"):

    - if the Vocabularium has an adverb entry for the form (*multum*, *plurimum*, *paulum*, *nimium*, *tantum*, *facile*), it is that adverb, `ADV` `advmod` ([LA-2](../lemmatisatio/aduerbia.md#regles));
    - otherwise the neuter keeps its category and lemma (`ADJ`, `DET`) and depends on the verb as `obl`, like adverbial *nihil* ([NEG-6](negatio.md#rule)): *dulce ridentem*, *acerba tuens*, *horrendum stridens*. A neuter pronoun with a verb that is complete without it is also `obl`: *quid rides?* "why are you laughing?", *id gaudeo*, *quid prodest?* "in what way?".

    A neuter that the verb requires stays `obj` (*pauca loquitur*) or `obl:arg` (DA-2).

    **DA-10.** An object incorporated into the verb: *animum aduertere rem* "notice something", *ludos facere aliquem* "make fun of someone". Noun and verb together amount to a transitive verb. The object of the whole, which becomes the subject in the passive (*id animum aduersum est*), is `obj`; the incorporated noun is `obl:arg`, like the second accusative of DA-1. If the noun is the only accusative (*animum aduerte*, *ludos facere alicui*), it is `obj`.

**Tests.**

1. Which is `obj`? Put the sentence in the passive. The accusative that becomes nominative is `obj`; the other is `obl:arg` (or `obl:lmod`).
2. Double accusative or complement? If both accusatives become nominatives in the passive (*consul creatus est*), it is a complement (DA-6).

**Grounds.**

- Pinkster (I, § 4.71–4.79) distinguishes verbs of teaching and asking (§ 4.72–4.74) from "bitransitivised" preverb compounds (§ 4.78). He also describes neuter pronouns in the accusative (§ 4.76).
- In both classes, only the second argument (the person, or the thing moved) can become subject of the passive, and the third stays in the accusative (§ 4.71). This criterion is the basis of DA-1, DA-3 and test 1.
- Pinkster calls the person "the object" (§ 4.72). When only the thing is expressed, however, it is the "single object constituent" and becomes the passive subject (§ 4.72, ex. h: *cum consulatus petebatur, non rogabatur*, Cic. *Phil.* 2.76); so too in the two-place uses of *doceo* (§ 4.74, ex. b). *perrogo*, *consulo* and *percontor* are added from § 4.73.
- Verbs whose two accusatives both become nominatives in the passive are a different type (§ 4.87). Hence DA-6.
- UD allows only one `obj` per predicate and reserves `iobj` for a second bare object. Our rule OBQ-2 does not use `iobj` in Latin, so the third argument takes the relation of the other non-object arguments, `obl:arg` ([OBQ-1](obliqui.md#rule)).
- Pinkster files the accusative of respect among respect adjuncts (I, § 10.92: *tremit artus*), including with a passive participle, whose status is "much disputed" (§ 5.7); hence DA-7. With verbs of dressing, by contrast, he speaks of an autocausative passive "governing an accusative object" (§ 5.20: *indutus*); hence DA-8. He treats neuter accusatives as manner adjuncts (§ 10.45, "inner objects" or "adverbial accusatives") or quantity adjuncts (§ 10.63: *multum*, *plurimum*); hence DA-9. The treebanks make *multum*, *plurimum* and *nimium* `ADV` `advmod` (PROIEL 31 times for *multum*).
- DA-10 follows I, § 4.79 (object incorporation). Whole and part in the accusative are treated in § 10.92 (I; Verg. *Aen.* 10.698–699), the adverbial neuter pronoun in § 4.98 (appendix) and 10.89.

**Compared with adnotationes-latinae.** That standard does not cover the double accusative, so this page does not depart from it. It departs from CIRCSE, which makes the person `iobj`, for consistency with OBQ-2.

## Summary

| Standard | *docet nos ueritatem* | *rogabat ouem modium* | *flumen traducit* |
|---|---|---|---|
| UD (general rule) | `obj` + `iobj` | `obj` + `iobj` | — |
| [CIRCSE](../normes/circse.md) | person **`iobj`**, thing `obj` | person **`iobj`** | — |
| [Perseus](../normes/perseus.md) | person **`iobj`**, thing `obj` | person **`iobj`** | — |
| [PROIEL (UD)](../normes/proiel-ud.md) | **two `obj`** | **two `obj`** | — |
| [ITTB](../normes/ittb.md) | person **`iobj`**, thing `obj` | — | — |
| [LLCT](../normes/llct.md) | — | various relations | — |
| [UDante](../normes/udante.md) | — | — | — |
| [adnotationes-latinae](../normes/adnotationes.md) | not specified | not specified | not specified |

### Points of divergence

- ***iobj*.** CIRCSE, Perseus and ITTB make the person `iobj` and the thing `obj`. This reverses the passive criterion, since it is the person that becomes subject.
- **Two *obj*.** PROIEL gives `obj` to both accusatives (14 cases), which UD's rules forbid.
- **Rarity.** The construction is rare: 41 cases across the six treebanks, none of them in UDante.

## Frequencies

Each double-accusative verb from a list (*doceo*, *edoceo*, *dedoceo*, *rogo*, *interrogo*, *oro*, *posco*, *reposco*, *flagito*, *postulo*, *celo*, *moneo*, *admoneo*, *traduco*, *traicio*, *transporto*, *circumduco*) that has two nominal accusative dependents without a preposition. Analysis: the relations of the two accusatives.

--8<-- "accusatiuus-duplex-frequences.en.md"

## Examples

Highlighted words are the verb and its two accusatives. The last example shows PROIEL's two `obj`.

--8<-- "accusatiuus-duplex-exemples.en.md"
