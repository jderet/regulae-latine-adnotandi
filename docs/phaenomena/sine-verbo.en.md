# Verbless clauses

*Omnia praeclara rara*, *hic Suebiae finis*, *paucis loricae*: Latin often leaves out *sum*, especially in historians' prose and in maxims. The clause then has neither a verb nor a copula. Should it be analysed as if *sum* were written, and which word is its head when the predicate is not a nominative adjective but a dative of possession, a genitive or an adverb of place?

## Rule

!!! abstract "Standard"
    **SV-1.** A clause with no verb and no copula is analysed as if *sum* were written. The head is chosen by rule [COP-1](copula.md#rule). The predicate is the head, whatever its form: nominative, genitive, dative, ablative, prepositional phrase or adverb (*hic Suebiae finis*: *hic* head, *finis* `nsubj`). No empty node is added.

    **SV-2.** If the missing verb is a full verb, the ellipsis rule applies (ELL-1). The verb may be written in a neighbouring member, or only suggested by the sense: *Petrus autem ad eam* ("went").

    **SV-3.** A verbless clause made of a single phrase is the root of its sentence, with its dependents. This covers titles, addresses, dates, a name written alone (a shop sign, the caption of a picture) and exclamations (*o tempora*), whatever the case of the noun.

    **SV-4.** One-word answer. An adverb or particle answering a question or an order (*ita*, *etiam*, *sane*, *minime*, *non*, *immo*) is the root of its sentence and keeps its category. So is the repeated verb (*Venit? — Venit.*). If the answer contains other remains of the clause, [ELL-1](ellipsis.md#rule) designates the head (*non ego*: [NEG-7](negatio.md#rule)). When a full clause follows (*Minime, nam abiit*; *Ita, uenit*), the answer word is `parataxis` of the predicate if punctuation separates them; otherwise it has its ordinary relation. *immo* followed by a clause stays `advmod` ([PAR-4](particulae.md#rule)), with or without a comma.

    **SV-5.** Letter formulas. The heading *Cicero Attico salutem* (*s.*, *sal.*, *s. d.*) is a sentence whose verb is missing: *Cicero* is the root ([ELL-1](ellipsis.md#rule)), and *Attico* and *salutem* depend on it as `orphan`. If *dicit* (*d.*) is written, it is the head: *Cicero* `nsubj`, *Attico* `obl:arg`, *salutem* `obj`. *Vale* is the root of its sentence ([VOC-6](uocatiuus.md#rule)). Place and date (*Datum Kalendis Maiis Brundisio*) form a sentence whose root is the participle; without a participle, [ELL-1](ellipsis.md#rule).

**Tests.**

1. Missing *sum* or missing full verb: put *est* / *sunt* back. If the sentence keeps its meaning, apply SV-1. If it needs another verb (*ait*, *uenit*, *dedit*), apply SV-2.
2. Which word is the predicate: put *est* back and apply [COP-1](copula.md#rule). The subject is the nominative that names what is being talked about. An interrogative pronoun is always the predicate (*quis hic?*).
    - If an adjective and a noun agree (*rari excursus*), the adjective is the predicate.
    - Between two nouns, the subject is the definite one: a proper noun, a pronoun, or a noun with a determiner.
    - Failing that, the first noun is the predicate.

**Grounds.**

- Pinkster (I, § 4.96) describes nominal sentences as copular clauses in which the form of *sum* is not expressed.
- UD adds no node for a missing copula, since the copula has no dependents.
- CIRCSE applies this principle to every form of predicate, in Tacitus as in Seneca.
- SV-3 also follows I, § 12.17 (isolated nominatives: titles, signs, captions) and 6.35 (exclamations). SV-4 follows I, § 6.37, on the forms of answers. SV-5 follows II, § 24.50, on the opening and closing of letters.

**Compared with adnotationes-latinae.** The rule is the same (decision 68).

## At a glance

| Standard | Head of *hic Suebiae finis* | Subject | What is missing |
|---|---|---|---|
| UD (general rule) | what would be the predicate if *sum* were written | `nsubj` of the predicate | nothing is added; since the copula has no dependents, nothing needs reattaching |
| [CIRCSE](../normes/circse.md) | the predicate, **even a dative, a genitive or an adverb**: *hic*, *genti* (*duriora genti corpora*), *omnium* (*sordes omnium*) | `nsubj` | — |
| [Perseus](../normes/perseus.md) | almost never a nominal head with a subject (5 cases): LDT ellipsis is converted to `conj`, `parataxis` or `vocative` | | |
| [PROIEL (UD)](../normes/proiel-ud.md) | the predicate when the empty verb had an `xobj` (*beatus venter*); otherwise a remnant of the verb, with `orphan` (see [Verb ellipsis](ellipsis.md)) | `nsubj` | |
| [ITTB](../normes/ittb.md), [LLCT](../normes/llct.md) | rare (12 and 3 cases) | | |
| [UDante](../normes/udante.md) | the predicate, often an ablative or a prepositional phrase | `nsubj` | |
| [LDT](../normes/ldt.md) | no empty node: predicate and subject attach to the node above with the `ExD` suffix (`PNOM_ExD_PRED`, `SBJ_ExD_PRED`) | `SBJ_ExD_…` | the verb, marked by `ExD` |
| [PROIEL](../normes/proiel.md) | an **empty node ∅V** (`pred`); the predicate depends on it as `xobj` | `sub` of ∅V, with a secondary `xsub` edge from the predicate | the verb, restored as a node |
| [adnotationes-latinae](../normes/adnotationes.md) | as in CIRCSE: analysed "as if *sum* were written" (decision 68) | `nsubj` | — |

In UD, a clause without a copula raises no question of principle: since *sum* depends on the predicate anyway, its absence only removes a leaf from the tree. The difficulty is to say **what the predicate is** when it does not look like an adjective.

### Points of divergence

- **Tacitus and Seneca in CIRCSE.** The *Germania* uses nominal sentences constantly. By the criteria below, 23% of its sentences contain a clause with neither verb nor copula, against 2% in Seneca's tragedies (17 cases per 1,000 words against 2). CIRCSE applies the rule of the written copula: the head is what would be the predicate, whatever its form.

  | Sentence (Tacitus) | Head in CIRCSE | Subject |
  |---|---|---|
  | *rari excursus et fortuita pugna* | *rari* | *excursus* |
  | *hic Suebiae finis* | *hic* (adverb) | *finis* |
  | *duriora genti corpora* | *genti* (dative of possession) | *corpora* (*duriora* `amod`) |
  | *sordes omnium ac torpor procerum* | *omnium* (genitive) | *sordes* |
  | *paucis loricae* | *paucis* (dative of possession) | *loricae* |

  This is the rule Seneca follows when *est* is written (*cui ultima est fortuna*: *cui* head, *fortuna* `nsubj`). Dative, accusative and adverbial heads thus make up a quarter of Tacitus's cases (25 out of 98).

- **Empty node or promotion.** PROIEL restores the missing verb as an empty node ∅V, whether it is *sum* or a full verb. The conversion to UD removes this node and promotes one of its dependents: the predicate (`xobj`) if there is one, which becomes the head with an `nsubj`; otherwise the most core remnant, with the others as `orphan`. The LDT, which has no empty nodes, keeps a trace of the verb in the `ExD` suffix; the Perseus conversion almost never turns it into a nominal clause.

- **Ellipsis or verbless clause.** When the verb is written in a neighbouring conjunct (*frumentum robustius, sed mensurae minus refundet*), this is not a nominal sentence but the ellipsis of a full verb: see [Verb ellipsis](ellipsis.md). Such cases are left out of the frequencies below.

## Frequencies

Each word that is neither VERB nor AUX, has no `cop` or `aux` among its dependents, has an `nsubj` dependent and stands in a clause position (`root`, `conj`, `parataxis`, `ccomp`, `csubj`, `advcl`, `acl`), excluding the ablative absolute (`advcl:abs`) and the first conjunct of a coordination whose later conjunct carries the verb and shares the subject. Analysis: part of speech of the head, and its case if not nominative.

--8<-- "sine-verbo-frequences.en.md"

In CIRCSE, 98 of the 142 occurrences come from Tacitus (5,674 words), 44 from Seneca (23,381 words).

## Examples

The highlighted words are the head of the clause and its subject. The last example, from the *Germania*, shows a head in the dative of possession.

--8<-- "sine-verbo-exemples.en.md"
