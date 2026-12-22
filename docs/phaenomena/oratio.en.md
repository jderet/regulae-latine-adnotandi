# Reported speech

*Ante hos sex menses male, ait, dixisti mihi*, *Melibeus ait: «Tu… habebis?»*, *Regem appellas, inquam*: Latin reports words in two ways. Direct speech reproduces the words spoken. Indirect speech makes them depend on a verb of saying or thinking, most often as an accusative and infinitive. Pinkster (*Oxford Latin Syntax* II, § 14.25) notes that direct speech is not syntactically related to the verb that introduces it, whereas indirect speech is its object. UD must still attach the speech to the rest of the sentence. Does the speech depend on the verb of saying (`ccomp`, `ccomp:reported`), or the verb on the speech (`parataxis`, `parataxis:reporting`)? And does the answer depend on where the verb stands: before the speech, after it, or inserted in it?

## Rule

!!! abstract "Standard"
    **OR-1.** Direct speech depends on the verb of saying as `ccomp:reported`, wherever the verb stands: before the speech, after it, or inserted in it. The verb may be *inquam*, *aio*, *dico*, *respondeo*, *clamo*, *exclamo*, *for*, *interrogo*, and so on. The head of the speech is the predicate of its first clause. If the verb of saying itself is missing (*Tum Scipio: «Atqui nactus es…»*), the promoted remnant (*Scipio*) is the root by [ELL-1](ellipsis.md#rule), and the speech depends on it as `parataxis` ([CO-5](coordinatio.md#rule)), not as `orphan`. If the speech has no verb, the head is the remnant promoted by [ELL-1](ellipsis.md#rule). Examples: *Ante hos sex menses male, ait, dixisti mihi* (*dixisti* is `ccomp:reported` of *ait*); *Melibeus ait: «Tu… habebis?»*.

    **OR-2.** With a passive or impersonal verb of saying (*dictum est*, *scriptum est*, *legitur*, *dicitur*), direct speech is `csubj:reported`.

    **OR-3.** The verb of saying and the first sentence of the speech form a single tree, even when a colon separates them. Later sentences of the speech are separate trees, each with its own root. A new inserted verb (*inquit*) in one of them governs that sentence in turn, by OR-1. In the first sentence, clauses after the first attach to it by [CO-1 and CO-5](coordinatio.md#rule).

    **OR-4.** A verb of opinion, request or perception used as a parenthesis depends on the predicate of the clause as `parataxis:reporting`. This covers *credo*, *opinor*, *puto*, *quaeso*, *precor*, *obsecro*, *oro*, *spero*, *scio* and *uideo* when they govern no clause: *parce, precor*; *Perlege, deprecor, Fortuitorum Remedia*.

    **OR-5.** A word that announces the speech (*hoc*, *haec*, *sic*, *ita*) keeps its own relation: `obj` for *hoc*, `advmod` for *sic*. The speech remains `ccomp:reported` of the verb (*sic hoc respondit: «…»*).

    **OR-6.** Indirect speech:

    - the AcI is `ccomp` ([ACI-1](accusativus-cum-infinitivo.md#rule)), and the subordinate clauses inside it keep their ordinary relations;
    - free indirect speech, with no introducing verb in the sentence (*quae si fecisset, Pompeium in Hispanias iturum*), has its infinitive as root ([ACI-5](accusativus-cum-infinitivo.md#rule)), with the accusative as `nsubj`;
    - a command in the subjunctive within indirect speech (*Caesar in Galliam reverteretur*) has its verb as root.

    **OR-7.** A quotation used as a noun (*hoc ipsum «honeste, sapienter, iuste»*) takes the relation of its function (`nsubj`, `obj`, `nmod`). *hoc* is its `det`. Its internal structure is kept.

**Tests.**

1. Verb of saying (OR-1) or parenthesis (OR-4)?
    - A verb that introduces quoted words, the speaker's own or someone else's, is a verb of saying: *ait*, *inquit*, *inquam*, *dixit*, *respondit*.
    - A first-person present verb that modulates the utterance without introducing words is a parenthesis (*credo*, *quaeso*, *precor*). It can be removed and the utterance remains the speaker's statement, question or command.
    - *inquam* always falls under OR-1.
2. Direct or indirect speech?
    - Indirect speech is subordinate: an AcI, a subordinator (*quod*, *ut*, *ne*), or the subjunctive of an indirect question.
    - Direct speech keeps the form of an independent sentence: indicative, imperative, vocative, interjection, first and second persons of the quoted speaker.
    - An indicative clause without a subordinator after *dico* is direct speech.

**Grounds.** Pinkster (II, § 14.25) contrasts direct speech, which is "not syntactically related" to the verb of saying, with indirect speech, which is its object. The speech is therefore not a remnant of that verb when it is missing (*Tum Scipio: Atqui…*, Cic. *Rep.* 1.14, quoted in II, § 19.67), hence `parataxis`. He notes that *hoc* can announce direct speech (OR-5). He also describes free indirect speech, with no introducing verb (OR-6). He treats separately the parenthetical use of verbs of perception, cognition and communication (*opinor*, *credo*, *quaeso*: II, § 22.46), which serves to modulate the utterance (OR-4). He also covers quotations used as subject or object (I, § 9.8: OR-7). He does not list *inquit* among these parentheses.

UD must fit direct speech into the tree. Two pages give the rule:

- UD's general page (`ccomp`, "Reported speech") makes the speech `ccomp` when the verb comes before or after it. When the verb interrupts it, the speech is the head and the verb is `parataxis`.
- UD's Latin page (`ccomp:reported`, since version 2.10) treats reported speech "coherently" as the complement of the verb of saying. It keeps `parataxis:reporting` for an inserted verb that "lies in the background" (*deprecor*).

The standard follows the Latin page. The `:reported` subtype signals that this complement is not an ordinary object, which matches Pinkster's remark. It is also the only option that does not depend on where the verb stands, which cannot always be decided (*audior, uates ait, rata uerba fudi*: inserted, or following?). This is the practice of CIRCSE (9 of 9) and UDante (77 %).

**Compared with adnotationes-latinae.** **Validated departure** (11 December 2026): OR-1 departs from decision 35. That decision makes inserted *inquit* and *ait* a `parataxis:reporting` of the speech, which is not CIRCSE's practice. Decision 36 (a preceding verb: `ccomp:reported`) is kept and extended to every position. OR-4 gives `parataxis:reporting` the meaning it has in CIRCSE and on UD's Latin page: a parenthesis.

## Summary

| Standard | *dixisti, ait* (verb inserted or after) | *ait: «…»* (verb before) | Parenthetical *credo*, *precor* |
|---|---|---|---|
| UD (general page) | speech head, verb `parataxis` | speech `ccomp` | `parataxis` |
| UD (Latin page, v2.10) | speech `ccomp:reported` of the verb | speech `ccomp:reported` | `parataxis:reporting` |
| [CIRCSE](../normes/circse.md) | **speech `ccomp:reported`** (*audior… ait*) | `ccomp:reported` | `parataxis:reporting` (*parce, precor*) |
| [Perseus](../normes/perseus.md) | **verb `parataxis`** of the speech | speech `ccomp` | `parataxis` |
| [PROIEL (UD)](../normes/proiel-ud.md) | verb `parataxis` of the speech | **speech in another sentence** (*ait illis* alone) | `parataxis` |
| [ITTB](../normes/ittb.md) | rare; verb `parataxis` | speech `ccomp`; `csubj:pass` after *dicitur* | `parataxis` (`parataxis:rep`, old name) |
| [LLCT](../normes/llct.md) | — | (1 case) | — |
| [UDante](../normes/udante.md) | speech `ccomp:reported` | **`ccomp:reported`**; `csubj:reported` after *dictum est* | `parataxis:reporting` (*deprecor*) |
| [LDT](../normes/ldt.md) | speech `PRED`, verb attached as `ExD` | verb `PRED`, speech `OBJ` | |
| [PROIEL](../normes/proiel.md) | verb `parpred` (parenthetical predicate) | **speech unconnected** to the verb: two `pred` | `parpred` |
| [adnotationes-latinae](../normes/adnotationes.md) | speech head, *inquit* `parataxis:reporting` (decision 35) | speech `ccomp:reported` (decision 36) | not specified |

### Points of divergence

- **Where the verb stands.** UD's general page and Perseus change their analysis depending on whether the verb interrupts the speech. In Perseus, an inserted verb is `parataxis` of the speech in 49 % of cases (*Ante hos sex menses male, ait, dixisti mihi*), while a verb before or after the speech governs it as `ccomp` (29 %) or `obj`. The LDT already split the cases this way: the speech is `OBJ` of *inquit* when the verb comes before or after it, and an inserted *inquit* is attached to the speech as `ExD` (28 cases). CIRCSE and UDante ignore the verb's position: the speech is always `ccomp:reported`.
- **Two sentences instead of one (PROIEL).** In PROIEL's native format, direct speech is not attached to the verb of saying. It has its own predicate (`pred`), and inserted *inquam* is a parenthetical predicate (`parpred`, 29 cases). In the New Testament, *ait illis* and the reply are even two separate sentences. The conversion keeps this division: 62 % of PROIEL's *ait* and *inquit* have no speech in their sentence (*quos cum videret Iesus indigne tulit et ait illis*). PROIEL thus follows Pinkster's remark to the letter: direct speech is not related to the verb.
- **Subtypes.** `ccomp:reported`, `csubj:reported` and `parataxis:reporting` are used only by CIRCSE and UDante (166 `ccomp:reported` in UDante). ITTB keeps the old name `parataxis:rep` (2 cases), which UD 2.10 replaced with `ccomp:reported` and `csubj:reported`. It mostly uses `ccomp`, and `csubj:pass` after *dicitur* (*dicitur enim prou. 3-19 dominus sapientia fundauit terram*).
- **`parataxis:reporting` does not mean the same everywhere.** For CIRCSE and UD's Latin page it is the parenthesis (*precor*, *deprecor*). For decision 35 of adnotationes-latinae it is inserted *inquit*.

## Frequencies

Each occurrence of *inquam* or *aio* is counted, and so is each occurrence of *dico*, *respondeo*, *clamo*, *exclamo*, *conclamo*, *intono*, *for*, *loquor*, *interrogo* or *inclamo* before an indicative or imperative clause with no subordinator. Three cases are left out: a verb governing an AcI, a verb governing a subordinator (both indirect speech), and a relative clause without antecedent (*quod dicit*). Analysis:

- the speech depends on the verb, and its relation is recorded;
- the verb depends on the speech, and the verb's relation is recorded;
- or, for *inquam* and *aio* only, the sentence contains no speech.

--8<-- "oratio-frequences.en.md"

## Examples

Highlighted words are the verb of saying and the head of the speech. The last two examples show two inserted verbs treated differently. In Perseus, *inquit*, placed after the first word of the speech, still governs it as `ccomp` (*Hominem inquit quaero*). In PROIEL, inserted *inquam* is `parataxis` of the speech.

--8<-- "oratio-exemples.en.md"
