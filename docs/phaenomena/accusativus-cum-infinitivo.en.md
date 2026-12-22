# Accusative and infinitive

*Dico te errare*, *oportet deum esse*, *sinite paruulos uenire*: an infinitive with an accusative subject forms a complement clause. It is the object of a verb of saying, thinking or wanting, or the subject of an impersonal verb. Two questions arise: which relation links the infinitive to its verb, and what does the accusative depend on?

## Rule

!!! abstract "Standard"
    **ACI-1.** The infinitive clause (accusative + infinitive) is headed by the infinitive. The infinitive depends on the main verb as `ccomp` if the clause is the object, as `csubj` if it is the subject (*necesse est*, *oportet*, *constat*), and as `csubj:pass` if it is the subject of a passive verb (*traditur*, *dicitur*, *creditur*), as in [IMP-5](impersonalia.md#rule). The accusative is the subject of the infinitive: `nsubj`, or `nsubj:pass` if the infinitive is passive. This also holds with no expressed accusative, when the subject of the infinitive is not that of the main verb: a subject left to the context (*iubet abire*, ACI-3) or an infinitive with no subject (*spero fore ut uincas*, [UT-4](ut-completiva.md#rule)). If the subject is that of the main verb, ACI-2 applies. If a pronoun announces the infinitive clause (*illud scio, te errare*), the clause depends on that pronoun as `acl` ([QQ-3](quod-quin.md#rule)).

    **ACI-2.** An infinitive with no subject of its own, whose subject is the subject of the main verb, is `xcomp`. This is the case after *possum*, *uolo* without an accusative, *incipio*, *debeo*, *statuo* and *habeo* "have to, be able to" (*habeo dicere*).

    **ACI-3.** Verbs of ordering and allowing. The accusative may be the addressee of the order or permission. It is then the object of the main verb, and the infinitive is `xcomp`.

    - *iubeo*, *ueto*, *sino*: with an active infinitive, the accusative is `obj` and the infinitive `xcomp` (*iubet eos castra munire*). With a passive infinitive (*pontem rescindi iubet*), or with no accusative, the clause is an infinitive clause, `ccomp`.
    - *cogo*, *prohibeo*, *doceo*, *adigo*, *impello*: always `obj` + `xcomp`.
    - *patior*, *uolo*, *nolo*, *malo*, *cupio*, *postulo*, *impero* + accusative + infinitive: an infinitive clause, `ccomp`, whether the infinitive is active or passive (*uolo te uenire*). With no accusative, an infinitive whose subject is that of the main verb is `xcomp` (ACI-2: *uolo abire*, *malo mori*, *noli abire*). Otherwise the clause is an infinitive clause, `ccomp` (ACI-1).

    **ACI-4.** Nominative + infinitive (*dicitur esse*, *uidetur fecisse*). The nominative is the subject of the main verb (`nsubj:pass` of *dicitur*, `nsubj` of *uidetur*), and the infinitive is `xcomp`.

    **ACI-5.** A root infinitive stays the root. This covers continuous indirect speech, the historical infinitive and the infinitive of command. The accusative keeps the `nsubj` relation.

    **ACI-6.** Infinitive of purpose, after a verb of movement or after *do*, *ministro* (*abiit uisere*, *bibere da*, *aurum arcessere ibit*): it is `advcl` of the verb, like the supine ([SUP-2](supinum.md#rule)), not `xcomp`. Test: it can be replaced by *ut* + subjunctive or by a supine.

**Tests.** For a verb missing from the ACI-3 lists, ask whether it makes sense with the accusative alone. If it does (*iubeo te* "I give you an order", *cogo te*), use `obj` + `xcomp`. If it does not (*uolo te*), use `ccomp`.

**Grounds.**

- Pinkster (II, § 15.91–15.110) treats the AcI as an argument clause whose accusative is its subject. Every standard has this analysis.
- For *iubeo*, he keeps two verb frames (§ 15.100 (vi)):
    - a three-place frame, with an object (the addressee) and a prolative infinitive;
    - a two-place frame, filled by a non-declarative AcI with an active or passive infinitive.
- For *patior* he finds no evidence of a three-place frame. For *sino* and *ueto* he follows the OLD's two frames.
- The standard makes this distinction applicable with a formal criterion: the voice of the infinitive. A passive infinitive cannot have the addressee as its subject, which rules out the three-place frame.
- Verbs of wishing (§ 15.100 (i)) take the AcI (`ccomp`).
- UD draws the same line: `xcomp` for a controlled subject, `ccomp` for a clause with its own subject.
- ACI-6 follows II, § 16.86, which places this infinitive among purpose satellites. *habeo* + infinitive is described in I, § 7.27, the infinitive of command in I, § 6.32.

**Compared with adnotationes-latinae.** The principle is the same. The standard settles the case of verbs of ordering, which the written norm left open. On this point CIRCSE prefers `xcomp`, Perseus and PROIEL `ccomp`.

## Summary

| Standard | Infinitive → verb | Accusative → |
|---|---|---|
| [CIRCSE](../normes/circse.md), [Perseus](../normes/perseus.md), [PROIEL (UD)](../normes/proiel-ud.md), [LLCT](../normes/llct.md), [UDante](../normes/udante.md) | `ccomp` (object); `csubj` when the clause is a subject (*necesse est*, *oportet*) | the infinitive, as `nsubj` (`nsubj:pass` if the infinitive is passive) |
| [ITTB](../normes/ittb.md) | same rule, but `csubj` is the most frequent case, because of the impersonals of scholastic argument (*oportet*, *manifestum est*, *necesse est*) | same |
| [LDT](../normes/ldt.md) | `OBJ` (`SBJ` when the clause is a subject) | the infinitive, as `SBJ` |
| [PROIEL](../normes/proiel.md) | `comp` | the infinitive, as `sub` |
| [adnotationes-latinae](../normes/adnotationes.md) | `ccomp`, and `csubj` for the subject of an impersonal | the infinitive, as `nsubj` or `nsubj:pass` |

All standards therefore make the accusative the subject of the infinitive, not the object of the main verb. The accusative and infinitive is treated as a full clause. This is not the case for the infinitive complement of *possum*, *uolo* or *incipio*, which has no subject of its own (`xcomp` in UD).

### Points of divergence

- **Subject or object**: the infinitive is `ccomp` or `csubj` depending on the function of the clause. The split depends mostly on the genre of the texts. `csubj` accounts for 59 % of cases in ITTB, 30 % in UDante, 13 % in CIRCSE, and 5 % or less in Perseus, PROIEL and LLCT.
- **Verbs of ordering and permitting** (*iubeo*, *sino*, *cogo*, *ueto* + infinitive): this is the real divergence between treebanks. The accusative can be the object of the main verb, which controls the subject of the infinitive (`xcomp`). It can also be the subject of an accusative-and-infinitive clause (`ccomp`). Perseus and PROIEL mostly choose `ccomp` (*sinite paruulos uenire*: *paruulos* is `nsubj` of *uenire*). CIRCSE, ITTB and LLCT mostly choose `xcomp`.

  | | CIRCSE | Perseus | PROIEL | ITTB | LLCT | UDante |
  |---|---:|---:|---:|---:|---:|---:|
  | `xcomp` | 29 | 9 | 33 | 23 | 12 | 4 |
  | `ccomp` | 8 | 45 | 119 | 7 | 4 | 5 |

- **Infinitive with no subject of its own** (*malo dicere*, *statui parare*, *cogo* + infinitive): mostly `xcomp`, but some go to `ccomp`, especially in Perseus (56 `ccomp` against 312 `xcomp`), PROIEL (258 against 1,930) and UDante (105 against 473); CIRCSE (14 against 244) and ITTB (29 against 3,969) almost always keep to `xcomp`, which the adnotationes-latinae standard follows. These counts cover infinitives without `nsubj` that depend on a verb.

- **Infinitive as root** (13 % in Perseus, 8 % in PROIEL): this covers continuous indirect speech, whose introducing verb is in an earlier sentence, and the historical infinitive.

## Frequencies

Infinitives with an accusative subject: relation of the infinitive and relation of the accusative.

--8<-- "accusativus-cum-infinitivo-frequences.en.md"

## Examples

The coloured words are the infinitive and its accusative subject.

--8<-- "accusativus-cum-infinitivo-exemples.en.md"
