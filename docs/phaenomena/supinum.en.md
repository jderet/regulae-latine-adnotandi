# The supine

*uenit ad me salutatum*, *eo cubitum*, *legatos mittunt rogatum auxilium*, *incredibile memoratu*, *facile factu*, *uisu et auditu horrida*, *urbem captum iri*: Latin has two supines. The supine in *-um* expresses purpose after a verb of motion. The supine in *-u* specifies an adjective. Both look like the accusative and ablative of a fourth-declension verbal noun (*auditus*, *uisus*, *intellectus*) and are easily confused with it. The treebanks analyse them in very different ways:

- only CIRCSE and PROIEL have the feature `VerbForm=Sup` (32 cases);
- the others treat the supine as a `NOUN`, attached as `obl` or `obj` (*cubitum* in Perseus);
- PROIEL attaches the supine in *-um* as `ccomp` as often as `advcl` (11 cases each).

## Rule

!!! abstract "Standard"
    **SUP-1.** The supine is `VERB`, with the feature `VerbForm=Sup` and a case: `Case=Acc` for *-um*, `Case=Abl` for *-u*. Its lemma is the verb's (*salutatum* → *saluto*). It is not a `NOUN`.

    **SUP-2.** The supine in *-um* after a verb of motion, or a verb implying motion (*eo*, *uenio*, *mitto*, *proficiscor*, *uoco*, *do*), is `advcl` of that verb: it is a purpose clause. It is not `obj`, `obl:lmod`, `ccomp` or `xcomp`. Its complements depend on it (*rogatum auxilium*: *auxilium* is `obj` of *rogatum*).

    **SUP-3.** The supine in *-u* that specifies an adjective or an evaluative expression (*facilis*, *difficilis*, *mirabilis*, *incredibilis*, *dignus*, *horribilis*, *optimus*, *fas*, *nefas*, *opus est*) is `advcl` of that adjective or predicate noun. It is neither `obl` nor `nmod`. The phrase inserted as a comment (*mirabile dictu*) is `parataxis` ([EX-5](extra.md#rule)), with the supine as `advcl` of the adjective.

    **SUP-4.** Future passive infinitive (*urbem captum iri*, *se occisum iri*): *iri* is a `VERB` in the infinitive and heads the clause, taking the clause's relation (`ccomp` in an infinitive clause, [ACI-1](accusativus-cum-infinitivo.md#rule)). The supine depends on it as `advcl`, under SUP-2. The accusative noun (*urbem*) is the `obj` of the supine, not the subject of *iri*, which is impersonal. `aux` is not used: only *sum* is an auxiliary ([COP-3](copula.md#rule)).

    **SUP-5.** A form in *-um* or *-u* is a supine only in the uses of SUP-2 (*-um* after a verb of motion) and SUP-3 (*-u* with an expression of evaluation). Everywhere else it is the fourth-declension verbal noun, `NOUN` under its own lemma: with a determiner, an adjective or a preposition, in a noun function (subject, object, complement of a noun), or as a complement of a verb or of another adjective. Examples: *auditu* in *auditu percipere*, *maior natu*, *in conspectum*, *intellectu* "by the intellect".

**Tests.**

1. Supine or noun? If an adjective can be added (*auditu acri*), it is a noun (SUP-5). If the form governs an object (*rogatum auxilium*), it is a supine (SUP-1).
2. Purpose or direction? If the sentence already has a direction (*huc*, *ad uicinam*), the supine is not a second one: it is SUP-2.

**Grounds.**

- Pinkster (I, § 3.21) describes the two supines as old nominal forms that no longer have nominal properties: they take neither determiners nor adjectives. He notes that a form in *-u* can be confused with the ablative of a verbal noun of respect. Hence SUP-1, SUP-5 and test 1.
- The supine in *-um* is a satellite purpose clause with its own arguments. It is not a direction complement: *questum* co-occurs with *huc* and *ad uicinam* (II, § 16.112). Hence SUP-2 and test 2.
- The supine in *-u*, almost restricted to adjectives, is a satellite of respect (§ 16.113). Hence SUP-3.
- *captum iri* stands in for the future passive infinitive. Historically it is *iri*, the impersonal passive infinitive of *eo*, with a supine of purpose (I, § 3.21; II, § 7.72). Hence SUP-4.

**Compared with adnotationes-latinae.** That standard gives the supine the verb's lemma and mood code `u`. It makes every verb other than *sum* a `VERB`, which SUP-4 respects for *iri*. This page does not depart from it.

## Summary

| Standard | *uenit salutatum* | *incredibile memoratu* | *captum iri* |
|---|---|---|---|
| UD (general rule) | `advcl` | `advcl` | — |
| [CIRCSE](../normes/circse.md) | — | `VERB` **`obl`** | — |
| [Perseus](../normes/perseus.md) | **`NOUN` `obj`/`obl`** | **`NOUN` `nmod`** | — |
| [PROIEL (UD)](../normes/proiel-ud.md) | `advcl` or **`ccomp`** | `advcl` | **supine head, *iri* `AUX` `aux`** |
| [ITTB](../normes/ittb.md) | — | **`NOUN` `obl`** | — |
| [LLCT](../normes/llct.md) | — | — | — |
| [UDante](../normes/udante.md) | — | — | — |
| [adnotationes-latinae](../normes/adnotationes.md) | verb lemma | verb lemma | not specified |

### Points of divergence

- **Category.** Perseus, ITTB, LLCT and UDante have no supine marked `VerbForm=Sup`. They treat these forms as nouns, attached as `obj`, `obl` or `nmod`.
- ***ccomp*.** PROIEL attaches the supine in *-um* as `ccomp` (11 cases) as often as `advcl` (11 cases), depending on the verb.
- ***iri*.** PROIEL makes *iri* an `AUX` `aux` of the supine (4 cases). The rule keeps *iri* as the head verb.

## Frequencies

The following forms are counted:

- forms marked `VerbForm=Sup`;
- forms in *-tu* / *-su* that depend on an adjective from a list (*facilis*, *dignus*, *mirabilis*…);
- verb forms in *-tum* / *-sum* that depend on a verb of motion.

Analysis: category and relation.

--8<-- "supinum-frequences.en.md"

## Examples

Highlighted words are the supine and the word it depends on.

--8<-- "supinum-exemples.en.md"
