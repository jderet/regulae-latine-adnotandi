# Verb ellipsis

*Libera patriam metu, luctu parentes*; *lamenta ac lacrimas cito, dolorem et tristitiam tarde ponunt*: in a coordination, the verb is often written only once. The conjunct that has lost it (gapping) keeps remnants, here *luctu* and *parentes*, which no longer have a head. Latin, which readily puts the verb last, also leaves it out **in the first conjunct**, not only in later ones.

## Rule

!!! abstract "Standard"
    **ELL-1.** When a full verb is missing, one remnant is promoted to head. Take the first one available in this order: `nsubj` > `obj` > `obl:arg` > `obl` > `advmod` > `csubj` > `xcomp` > `ccomp` > `advcl` > `dislocated` > `vocative`. This is UD's order. At equal rank, take the leftmost. The other remnants depend on the promoted one as `orphan`. Function words and marginal elements (`cc`, `mark`, `discourse`, `punct`) depend on it with their ordinary relation. The promoted remnant takes the relation the verb would have had (`conj`, `advcl`, root…).

    **ELL-2.** The order of the members decides the structure, not where the verb is. In *partem tributorum Sarmatae, partem Quadi… imponunt*, the verb is written only in the second member. The first, verbless member is then the head of the coordination. The member that contains the verb depends on it as `conj`.

    **ELL-3.** ELL-1 also applies outside coordination: in answers, in isolated sentences, and in clauses of manner (*sicut…*, *ut…*). The one exception is degree comparison with a single second term (*melior quam reditus*): it is not an ellipsis, see [CMP-2](comparatio.md#rule).

    **ELL-4.** If the missing verb is *sum*, the verbless-clause rule applies ([SV-1](sine-verbo.md#rule)), not ELL-1.

    **ELL-5.** Genitive of a god's name without a head noun (*ad Dianae*, *a Vestae*, "to the temple of") or of an owner (*in Quintiliorum*, "on the estate of"): *aedem* is not restored ([GEN-7](principia.md#rule)). The genitive heads the phrase and keeps `Case=Gen`. It takes the relation the missing noun would have (`obl:lmod` for a place, [LT-1](loca-tempora.md#rule)), and the preposition is its `case`.

**Tests.** A word is a remnant only if it would depend on the missing verb. Direct speech is not a remnant: it is `parataxis` of the promoted remnant ([OR-1](oratio.md#rule)). A dependent of a remnant keeps its head: in *partem tributorum*, *tributorum* stays `nmod` of *partem*. A coordinating conjunction (`cc`) attaches to the promoted remnant of its member.

**Grounds.**

- These are UD's ellipsis rules: promotion along the function hierarchy (with `obl:arg` in place of `iobj`), and `orphan` for the other remnants.
- Pinkster (II, ch. 19) describes coordination as joining constituents of the same level, the second of which may be reduced.
- The standard does not rebuild the verb, as PROIEL does in its native format. Nor does it record it in a label, like the LDT's `ExD` suffix. UD requires a tree without empty nodes.
- Pinkster describes genitives of gods' names used without the word for the temple, mostly after a preposition (I, § 11.20: *ubi ad Dianae veneris*); hence ELL-5.

**Compared with adnotationes-latinae.** The rule is the same (decision 50). This page adds the full promotion order and the exception for comparison.

## At a glance

| Standard | Elliptical conjunct | Remnants | Verb missing from the first conjunct |
|---|---|---|---|
| UD (general rule) | the most core remnant (subject > object > oblique) is promoted to head | the other remnants are `orphan` of that remnant | the first conjunct, with its promoted head, carries the coordination; the conjunct with the verb depends on it as `conj` |
| [CIRCSE](../normes/circse.md) | UD rule | `orphan` | UD rule (Tacitus) |
| [Perseus](../normes/perseus.md) | almost never `orphan` (8 cases): remnants are attached as `conj`, `parataxis`… | | |
| [PROIEL (UD)](../normes/proiel-ud.md) | UD rule, applied **outside coordination** as well (*non in die festo*: verb understood from the context) | `orphan` | UD rule |
| [ITTB](../normes/ittb.md) | UD rule, also widely used in comparative clauses (*sicut…*) as `advcl` | `orphan` | almost never |
| [LLCT](../normes/llct.md) | rare (14 cases) | `orphan` | — |
| [UDante](../normes/udante.md) | UD rule | `orphan` | UD rule |
| [LDT](../normes/ldt.md) | no empty node: remnants attach to the node above (coordination, root) with the `ExD` suffix | `SBJ_ExD_PRED`, `OBJ_ExD_PRED`… | same treatment |
| [PROIEL](../normes/proiel.md) | an **empty node ∅V**, head of the conjunct; remnants depend on it with their real relation (`sub`, `obj`, `adv`) | ordinary relation | same treatment |
| [adnotationes-latinae](../normes/adnotationes.md) | UD rule (decision 50) | `orphan` | UD rule, as in CIRCSE (decision 50, clarified) |

UD adds no node for the missing verb in the basic tree: it elects one of the remnants, and `orphan` signals that the others do not really depend on it. PROIEL, by contrast, restores the verb, and the LDT keeps a trace of it in the `ExD` (*external dependency*) suffix.

### Points of divergence

- **Verb missing from the first conjunct.** In *partem tributorum Sarmatae, partem Quadi… imponunt*, only the second conjunct has its verb. UD and CIRCSE make the verbless first conjunct the head of the whole sentence: *Sarmatae* is the root, the first *partem* its `orphan`, and *imponunt* is `conj` of *Sarmatae*. The structure follows the order of the conjuncts, not the presence of the verb. This case belongs to prose: in CIRCSE, 18 of Tacitus's 54 elliptical clauses are first conjuncts, against only one of Seneca's 54, where the verb is almost always missing from a later conjunct.

  | Sentence (Tacitus) | Root | `orphan` | Verb |
  |---|---|---|---|
  | *raro armis nostris, saepius pecunia iuuantur* | *armis* | *raro* | *iuuantur* `conj` |
  | *iuxta Hermunduros Naristi ac deinde Marcomani et Quadi agunt* | *Naristi* | *Hermunduros* | *agunt* `conj` |
  | *ita sede finibusque in sua ripa, mente animoque nobiscum agunt* | *ripa* | *ita*, *sede* | *agunt* `conj` |

- **Frequency.** `orphan` is rare in the treebanks converted from the LDT (Perseus, LLCT), whose format did not mark ellipsis with a node. It is common in PROIEL, whose empty ∅V nodes (3,007 in the original treebank) become promoted remnants, and in UDante (7.2 elliptical clauses per 1,000 words). In CIRCSE, it is four times as frequent in Tacitus as in Seneca (9.5 against 2.3 elliptical clauses per 1,000 words).

- **Ellipsis outside coordination.** PROIEL restores a verb whenever the sentence implies one, including in an answer or an isolated sentence (*Petrus autem ad eam*; *non in die festo, ne…*). The conversion turns it into a remnant promoted to root with no coordinated conjunct: this is PROIEL's most frequent analysis (39%), and a rare one elsewhere.

- **Comparative clauses.** In ITTB, nearly one elliptical clause in three is a subordinate clause (`advcl`, `advcl:cmp`), mostly introduced by *sicut* (234 cases out of 368), then *ut* and *quam*.

## Frequencies

Each word with at least one `orphan` dependent, that is each elliptical clause, with its position: first conjunct (a root with a `conj`), later conjunct (`conj`), standalone clause (a root with no `conj`) or another relation.

--8<-- "ellipsis-frequences.en.md"

## Examples

The highlighted words are the remnant promoted to head and its `orphan` dependents. The last example, from the *Germania*, shows a verb missing from the first conjunct.

--8<-- "ellipsis-exemples.en.md"
