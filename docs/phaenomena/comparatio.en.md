# Comparison: *quam* and the ablative of comparison

*maior quam frater*, *maior fratre*, *magis amat quam timet*: the second term of a comparison of inequality is introduced by *quam* or put in the ablative. Pinkster (*Oxford Latin Syntax*, II, § 14.1 and ch. 20) stresses that this second term is almost never a full clause: the comparison holds between two constituents of one clause, much as in coordination. UD leaves the choice to Latin. The Latin subtypes `obl:cmp` and `advcl:cmp` exist, but the treebanks agree neither on their use, nor on the category of *quam*, nor on the word the second term attaches to.

## Rule

!!! abstract "Standard"
    **CMP-1.** *quam* introducing the second term of a comparison is `SCONJ` and depends on that second term: as `case` if it is a single term (CMP-2), as `mark` if it is a clause (CMP-3), like any introducer ([GEN-11](principia.md#rule)). So does *atque* / *ac* after *alius*, *aliter*, *idem*, *aeque*, *par*, *similis*, *contra*, *perinde*, *proinde*, *pariter*, *secus* and *iuxta*, and *et* after the same words (*aeque et tu*). In *ac si* and *quam si*, both words are `mark` ([CIR-10](circumstantiales.md#rule)).

    **CMP-2.** A verbless second term is `obl:cmp`, whether it is a nominal (noun, pronoun, substantivized adjective) or a prepositional phrase: *melior quam reditus*, *plus quam semel*. *quam* is its `case`. The term keeps the case it would have in the clause, and its own dependents stay attached to it. There is no `orphan`.

    **CMP-3.** A second term that contains a verb (finite, infinitive or participle) is `advcl:cmp`: *maior quam putabam*. So is a verbless second term that keeps two constituents, each of which would depend on the verb: *plus Caesar equitibus quam Pompeius peditibus ualebat*. It is `advcl:cmp`, with the remnant promoted by the order of [ELL-1](ellipsis.md#rule) and the others as `orphan`.

    **CMP-4.** The ablative of comparison (*bove latior*, *luce clarius*) is `obl:cmp` of the comparative.

    **CMP-5.** The second term attaches to the word that carries the degree or the comparison:

    - the synthetic comparative (*melior*, *latius*);
    - with *magis*, *plus*, *minus* or *potius*, the word that this adverb modifies (*magis idoneus quam…*: the term goes under *idoneus*);
    - with *malo* or *praestat*, the verb itself;
    - with *alius*, *aliter*, *idem*, *par*, *similis*, *contra*, *pariter* or *secus* + *atque* / *quam*, the word that expresses identity or difference (*aliter ac putabam*, *idem sentio atque tu*). After *perinde* and *proinde*, the second term depends on the main predicate ([COR-3](correlatiuae.md#rule)).

    *prius… quam* and *ante… quam* are not covered by CMP-5: they introduce a temporal clause, `advcl` of the main predicate, even when separated ([CIR-5](circumstantiales.md#rule)). Without a verb, the clause follows [CIR-6](circumstantiales.md#rule).

    **CMP-6.** The measure of difference (*multo maior*, *paulo ante*, *eo magis*) is `obl` of the comparative, not `obl:cmp`. It is a neuter in the ablative, not an adverb: *multo*, *tanto*, *quanto* and *aliquanto* are `DET` (*multus*, *tantus*, *quantus*, *aliquantus*, [DET-1](determinans.md#rule)), *paulo* and *nimio* `ADJ` (*paulus*, *nimius*), *nihilo* `NOUN` (*nihilum*), just as *eo* and *quo* are forms of *is* and *qui* ([COR-7](correlatiuae.md#rule)). It can also depend on *malo* and *praesto* (*multo malo*, *multo praestat*). But *longe* and the fixed accusative *multum*, *aliquantum*, *paulum* are adverbs, `ADV` `advmod` (*longe melior*, *multum maior*, [LA-3](../lemmatisatio/aduerbia.md#regles)).

    **CMP-7.** *quam* that introduces no second term is `ADV` `advmod` of the word it grades: *quam* + superlative (*quam maximas copias*, *quam primum*, *quam celerrime*), like exclamatory *quam* ([INT-9](interrogatio.md#rule)). *quamuis* and *quamlibet* "however … you like" before an adjective or adverb (*quamuis multi*) are also `ADV` `advmod` when they cannot be replaced by *quamquam* "although"; otherwise they are subordinators ([CIR-2](circumstantiales.md#rule)). *mirum quam*, *mirum quantum*, *nimium quantum*, *incredibile quantum*, *immane quantum*, *sane quam*, *admodum quam*, *nimis quam*, *mire quam* "extremely" are `fixed` ([FIX-2](fixed.md#rule)) and `advmod` of the graded word.

    **CMP-8.** A number with a comparative without *quam*. With *maior*, *minor* (*maior annos sexaginta*, *minor annis uiginti*), the measure noun, in the accusative, ablative or genitive, is `obl:cmp` of the comparative: it gives the limit, as *quam* would, not the difference (CMP-6). With *plus*, *amplius*, *minus*, *longius*, *propius*, it is the adverb that depends on the number ([PRE-4](praepositiones.md#rule)).

    **CMP-9.** Second term in another form: dative (*nulli inferior*), genitive (Late Latin), phrase in *ab* (*alter ab illo*, *alius ab*), *prae* (*minoris prae illo*), *praeter*, *supra*, *ultra* (*praeter ceteros*, with a degree). It is `obl:cmp` of the word that carries the degree or the difference, like the ablative (CMP-4), except the dative of adjectives that require this case in the positive (*par*, *similis*: `obl:arg`, [OBQ-4](obliqui.md#rule)). With no degree expressed, the prepositional phrase is `obl`.

    **CMP-10.** Other uses of *quam*. Without a comparative (*tacita bona est mulier quam loquens* "rather than"), the second term depends on the word it is opposed to, with the relations of CMP-2 and CMP-3. Two comparatives (*longior quam latior*): the second is `obl:cmp` of the first. *potius quam ut*, *maior quam ut*, *maior quam qui*: the clause is `advcl:cmp` of the graded word, *quam* and *ut* are both its `mark`, and the relative keeps its function.

    **CMP-11.** Words that reinforce a comparative. Superfluous *magis* (*magis aptior*), *adhuc* and *iam* "still" (*adhuc melior*) are `ADV` `advmod` of the comparative; *etiam* (*etiam maior*) is `advmod:emph` ([FOC-1](focus.md#rule)). *magis* and *potius* "rather", opposing two terms, are `advmod` of the preferred one.

    **CMP-12.** Reinforced superlative. With a verb of possibility (*quam maximas potest copias*), *quam* introduces a clause: it is `SCONJ` `mark` of *potest*, which is `advcl:cmp` of the superlative. Without a verb, CMP-7 applies. *uel*, *etiam* before a superlative are `advmod:emph`; *longe*, *multo* follow CMP-6. *unus* "above all others" (*iustissimus unus*) is `nummod` of the superlative. The reference term is `obl` in the genitive ([NOM-2](nomen.md#rule)), as with *ex*, *inter*, *ante*.

**Tests.** A verbless second term that could be a subject or an object (*quam Pompeius*) stays a single term, so CMP-2 applies. No clause is rebuilt. CMP-3 applies only when at least two constituents remain.

**Grounds.**

- Pinkster (II, ch. 20; § 14.1 (iii)) describes degree comparison as a relation "between two constituents within the same clause". It resembles coordination, and the verb is rarely expressed after *quam* (§ 20.5).
- *atque* is used after expressions of identity and difference (§ 20.6).
- The ablative of comparison is mostly restricted to comparative adjectives and adverbs (§ 20.7).
- A single term is therefore not a reduced clause: it is `obl:cmp`, not `advcl:cmp`. UD says the same: the introducer of the second term is `case` before a nominal and `mark` before a clause, hence CMP-1. The Latin treebanks keep `mark` and `advcl:cmp` in both cases.
- UD attaches the second term to the word that carries the degree (in English, *than John* depends on *taller*, not on *more*).
- The subtype `obl:cmp` is used by CIRCSE and UDante for the ablative.
- For Pinkster, *quam* + superlative, *quamuis* and *quamlibet* "however", and expressions like *mirum quam* are degree modifiers of the adjective (I, § 11.97–11.98: *admodum quam saevos*, *mirum quam inimicus*). The concessive use of *quamuis* derives from this (§ 11.97). Hence CMP-7. For Pinkster, *multo*, *paulo*, *tanto*, *quanto*, *aliquanto*, *nimio* and *nihilo* with a comparative are adjectives of amount in the ablative of measure, also used with *malo*, *praesto* and *ante* (II, § 20.10; *On Latin Adverbs*, p. 14, on *multo maius*). Hence CMP-6. *longe* is an adverb there. *multum* (*multum maius*) is an adverb in *On Latin Adverbs* (p. 14) and a neuter accusative in II, § 20.10; this standard follows LA-3. PROIEL makes *quam* + superlative `ADV` `advmod` (29 times out of 37).
- For the following rules, Pinkster (II): § 20.9, numerical limit (CMP-8); § 20.8, second term in the dative, in the genitive or under a preposition (CMP-9); § 20.5, 20.10–20.14 and 16.53, *quam* without a comparative, double comparative and *quam ut* (CMP-10); § 19.61 and 20.10, *magis* "rather" and superfluous *magis* (CMP-11); § 20.31–20.32, reinforced superlative (CMP-12). *mirum quantum* and its variants are described in I, § 7.135, 10.65 and 11.98.

**Compared with adnotationes-latinae.** The rule is the same for the relation of the second term (decision 33). It departs from that standard on *quam* before a single term: `case`, not `mark` (22 December 2026), to follow UD. This page settles the attachment after *magis* (CMP-5), on which CIRCSE (on the verb) and Perseus (on the comparative) disagree, and the threshold for an elliptical clause (CMP-3).

## At a glance

| Standard | *bove latior* (ablative) | *melior quam reditus* (noun) | *magis … quam* (adverb) |
|---|---|---|---|
| UD (general rule) | `obl`; `obl:cmp` subtype specific to Latin | `obl`, introducer `case`; the Latin page also has `advcl:cmp` | — |
| [CIRCSE](../normes/circse.md) | **`obl:cmp`** | `advcl:cmp` (16), `obl:cmp` (2); *quam* SCONJ `mark` | term on **the verb** |
| [Perseus](../normes/perseus.md) | `obl` | `advcl:cmp`; *quam* SCONJ `mark` | term on the comparative |
| [PROIEL (UD)](../normes/proiel-ud.md) | `obl` or `obl:arg` | **term under *quam***, with the relation of its case (`nsubj`, `obj`, `obl`); *quam* ADV `advmod` of the comparative | term under *quam* |
| [ITTB](../normes/ittb.md) | `obl` | `advcl:cmp`; *quam* SCONJ `mark` | term on the comparative |
| [LLCT](../normes/llct.md) | (2 occurrences) | (1 occurrence, `nmod`) | — |
| [UDante](../normes/udante.md) | **`obl:cmp`** (22 against 6 `obl`) | `advcl:cmp`; *quam* SCONJ `mark` | term on the verb |
| [LDT](../normes/ldt.md) | `ADV` | *quam* `AuxC` under the comparative, term `ADV` (or `SBJ`, `OBJ`) under *quam* | under *quam* |
| [PROIEL](../normes/proiel.md) | `obl` | *quam* `obl` of the comparative, term `comp` (clause) or with the function of its case | under *quam* |
| [adnotationes-latinae](../normes/adnotationes.md) | `obl:cmp` | **`obl:cmp`** (decision 33); clause `advcl:cmp`; *quam* SCONJ `mark` | not specified |

### Points of divergence

- **The nominal second term: `advcl:cmp` or `obl:cmp`.** After *quam*, the noun agrees in case with the first term (*melius exilium est quam reditus*): it can be read as an elliptical clause (*quam reditus [est]*) or as a plain constituent. The four UD treebanks that have the subtype choose the clause: `advcl:cmp`, even with no verb (CIRCSE 16 times out of 18, Perseus, ITTB, UDante). CIRCSE keeps `obl:cmp` for the ablative only. The adnotationes-latinae standard does the opposite for the noun (decision 33: `obl:cmp`), which sets it apart from CIRCSE; this is also Pinkster's reading, for whom the verb is "very rarely" expressed after *quam*.
- **The ablative of comparison.** CIRCSE and UDante mark it `obl:cmp`; Perseus, ITTB and PROIEL leave it as `obl` (the LDT had `ADV`), and PROIEL often makes it a governed complement (`obl:arg`, 56 times). The ablative of comparison differs from an ordinary ablative only by the presence of the comparative: the measure of difference (*multo maior*, *eo magis*) is not a second term and stays `obl`.
- **Attachment.** When the comparative is an adjective (*latior*, *nobiliori*), all attach the second term to the adjective. When it is an adverb (*magis*, *potius*, *patientius*), CIRCSE and UDante attach the term to the verb the adverb modifies (CIRCSE 13 times out of 17, UDante 18 out of 29), Perseus and ITTB to the adverb itself.
- **PROIEL.** The original format makes *quam* the head of the second term, which is analysed as a clause (`comp`) or according to its case. The conversion keeps this structure: *quam* is an adverb (`advmod`) of the comparative and the term depends on it as `nsubj`, `obj`, `obl` or `ccomp`. The second term is thus never marked as such.
- ***quam* in other uses.** Exclamative or interrogative *quam* (*quam pulcher!*), *quam* + superlative (*quam primum*), *tam … quam* (equality) and *priusquam*, *postquam* are not counted here. *tam … quam* raises the same question as inequality.

## Frequencies

Each *quam* that follows a comparative within six words (a form with `Degree=Cmp`, or *magis*, *plus*, *potius*, *prius*, *malo*, *minus*, *amplius*), unless it precedes a superlative; each ablative without preposition that depends on a comparative adjective or adverb, except ablatives of measure (*multo*, *paulo*, *eo*, *quo*, *tanto*, *quanto*, *nihilo*). Analysis: for *quam*, the form of the second term (noun or clause), the relation of *quam*, the relation of the term and the word it attaches to; for the ablative, its relation.

--8<-- "comparatio-frequences.en.md"

## Examples

Highlighted words are the second term and the comparative (and *quam*). The last two examples show, in CIRCSE, a nominal second term in `advcl:cmp` attached to the verb, then one of the two second terms in `obl:cmp`.

--8<-- "comparatio-exemples.en.md"
