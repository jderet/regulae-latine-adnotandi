# Textual ambiguity: alternative trees

*Hic puer currit* reads either "this boy runs" (*hic* a determiner of *puer*) or "here, the boy runs" (*hic* an adverb of place). This is not a flaw in the standard: the text itself has two readings. The standard must remove disagreements that come from the standard, but it must not erase those that come from the text. This page fixes how all readings are kept without losing the uniqueness of the analysis: one reference tree per sentence, and complete alternative trees stored separately.

## Rule

!!! abstract "Standard"
    **AMB-1.** Ambiguity or hesitation. There are two cases.

    - **Annotator hesitation.** The possible analyses give the same translation, or a formal test of the standard decides between them. The standard decides, and no alternative tree is ever opened.
    - **Textual ambiguity.** The analyses give different translations, and no formal test decides between them. This is the only situation in which an alternative tree is opened.

    This is test 1 of [GEN-3](principia.md#rule).

    **AMB-2.** Reference tree. The main file contains exactly one tree per sentence. In a case of ambiguity, it is the tree of the reading chosen by [GEN-3](principia.md#rule): the reference translation, then the standard commentaries, then the default of the page or lemma concerned. Words whose analysis changes from one reading to the other, including in the `DEPS` column alone ([CO-9](coordinatio.md#rule)), carry `Doubt=Yes` in MISC. `Doute=…` (lemma outside the Vocabularium, undecidable homonym, gap) marks instead a doubt with no alternative tree. The sentence lists its alternatives in a comment: `# alt = b`, or `# alt = b c` if there are several.

    **AMB-3.** Alternative tree. Each other reading is a complete tree, valid in UD. It has the same words, unless the ambiguity concerns the segmentation itself (*quin* or *qui ne*). It fills every column, and it is written in a companion file with the same name as the main file and the extension `.alt.conllu`. Its comments:

    - `# sent_id`: the reference sentence's identifier followed by `~b`, `~c`…;
    - `# alt_of`: the reference sentence's identifier;
    - `# alt_desc`: the reading in one line, with its translation (`hic adverb of place: "here, the boy runs"`);
    - `# alt_source`: what grounds the reading, i.e. the translation or commentary that gives it, or `forme` if it rests only on the analysis of the form (AMB-5);
    - `# text`: identical to the reference.

    **AMB-4.** One tree per ambiguity. An alternative tree differs from the reference on a single ambiguity. Everything else is identical, word for word. Two independent ambiguities in a sentence give two trees (`~b`, `~c`), not the four combinations, which a script computes if needed. If the ambiguities depend on each other, because the choice in one changes the analysis of the other, write one tree per possible combination.

    **AMB-5.** Opening threshold. An alternative reading is opened if it meets one of these conditions:

    - it is given by a published translation or a standard commentary;
    - it passes every formal test of the standard (agreement, case, verb construction, the edition's punctuation, vowel quantities) and gives a complete sentence whose meaning fits the immediate context.

    It is not opened if it requires a correction of the text ([GEN-2](principia.md#rule)), an ellipsis the standard does not allow ([GEN-7](principia.md#rule)) or a meaning absent from Lewis & Short. A marginal reading is opened only on a formal clue. For instance, *hic* as a subject pronoun with *puer* in apposition requires appositive punctuation.

    **AMB-6.** Use. Counts, frequencies and training use the reference trees only, and the sentence counts once. A parser or an annotator is scored against the best of the sentence's analyses: its output is compared with the reference and with each alternative tree, and the highest score is kept. A corpus search may cover both files.

    **AMB-7.** Lemma only. An ambiguity that concerns only the lemma, with the same category and syntax (*malum* "evil" or "apple", *populus* "people" or "poplar" with no agreement), follows the same rule. The alternative tree then differs only in LEMMA and in the `Lemme=` identifier in MISC. If the meaning cannot be decided for lack of context (fragment, corrupt text), no alternative is opened, and [LH-6](../lemmatisatio/homonyma.md#regles) applies: the lowest homonym number, with `Doute=homonyme`.

**Tests.**

1. Translate both analyses. If the translations are the same, it is a hesitation (AMB-1): apply the standard with no alternative.
2. Look for the page's formal test that excludes one of the readings (agreement, case, punctuation, quantity, correlative). If there is one, the excluded reading is not opened.
3. Check that the alternative tree differs from the reference only in the words of the ambiguity (AMB-4).

**Example: *hic puer currit*.** The category of *hic* decides between the two homonyms of the Vocabularium ([LH-2](../lemmatisatio/homonyma.md#regles)), and the category is read from the syntax. With no translation or commentary, the default is the determiner, per the table in [LH-4](../lemmatisatio/homonyma.md#regles). The adverb is opened under AMB-5: no formal test excludes it (*hic* can agree with *puer*, but does not have to), and "here, the boy runs" is a complete meaning.

Main file:

```
# sent_id = ex:1
# text = hic puer currit
# alt = b
1	hic	hic	DET	_	Case=Nom|Gender=Masc|Number=Sing|PronType=Dem	2	det	_	Lemme=L032208|Doubt=Yes
2	puer	puer	NOUN	_	Case=Nom|Gender=Masc|Number=Sing	3	nsubj	_	_
3	currit	curro	VERB	_	Mood=Ind|Number=Sing|Person=3|Tense=Pres|Aspect=Imp|VerbForm=Fin|Voice=Act	0	root	_	_
```

Companion file (`.alt.conllu`):

```
# sent_id = ex:1~b
# alt_of = ex:1
# alt_desc = hic adverb of place: "here, the boy runs"
# alt_source = forme
# text = hic puer currit
1	hic	hic	ADV	_	_	3	advmod:lmod	_	Lemme=L032209|Doubt=Yes
2	puer	puer	NOUN	_	Case=Nom|Gender=Masc|Number=Sing	3	nsubj	_	_
3	currit	curro	VERB	_	Mood=Ind|Number=Sing|Person=3|Tense=Pres|Aspect=Imp|VerbForm=Fin|Voice=Act	0	root	_	_
```

In the Latin UD treebanks, *hic* followed by a nominative masculine singular noun is DET 96 times, ADV 6 times and PRON 6 times. The ADV cases show the clues that force the adverb: a correlative of place (*ecce hic Christus aut illic*, *hic uultur illic luctifer bubo*), or a noun that cannot take the demonstrative (*si fuisses hic, frater meus non fuisset mortuus*). In those sentences the adverb is the reference and the determiner is not opened.

**Grounds.**

- UD gives one tree per sentence, and the sentence identifier must be unique across the whole treebank ([CoNLL-U Plus format](https://universaldependencies.org/ext-format.html)). The main file therefore remains ordinary CoNLL-U. The alternative trees are in a separate file, with suffixed identifiers, and also pass the validator.
- The enhanced layer (`DEPS`, [CO-9](coordinatio.md#rule)) does not fit: it adds relations that all hold at once. It would say that *hic* is both `det` and `advmod`, not one or the other.
- A complete tree, rather than a list of differences in MISC, can be validated and queried as it is. It also stays consistent when a reading changes several words (ablative absolute or `obl`, relative or indirect question).
- The table in the next section shows how other projects keep or discard ambiguity.

**Compared with adnotationes-latinae.** **Validated departure** (12 December 2026): adnotationes-latinae chooses "the most probable reading" and records the doubt in NOTE (`doute:`), without keeping the other reading. Of the corpus's 173,599 `Doute=` marks, almost all concern the lemma (64,521 `lemme_hors_vocabularium`) or the state of the text (corrupt text, cut sentence, abbreviation). Reading ambiguities are recorded only in free text and rarely: 42 `lecture_incertaine`, 8 `forme_ambiguë`, 4 `construction_ambiguë`, 3 `rattachement_incertain`. The discarded reading is never described. AMB-2 keeps adnotationes-latinae's choice as the reference, and AMB-3 adds the tree of the other reading.

## State of the art

| Project | What is kept in case of ambiguity | What the standard draws from it |
|---|---|---|
| Universal Dependencies (CoNLL-U format) | A single tree; sentence identifier unique in the treebank. No provision for a second reading. | The main file follows this constraint (AMB-2). |
| Penn Treebank (Taylor, Marcus and Santorini 2003) | Several tags on one word (`JJ\|VBN`) when the category cannot be decided or the annotator hesitates. | Ambiguity of a single word, with no tree: not enough when the head and the relation change with the category, as for *hic*. |
| LinGO Redwoods, HPSG (Oepen, Flickinger, Toutanova and Manning 2002; Oepen et al. 2004) | Every analysis the grammar produces, with the one the annotator chose through "discriminants". | The closest model: one analysis chosen, the others kept. The standard keeps only plausible readings (AMB-5), not the whole forest of analyses. |
| LDT, PROIEL, IT-TB, LASLA, Latin UD treebanks | A single analysis, with no mark of the other reading. | No Latin corpus keeps the discarded reading. |
| adnotationes-latinae | One analysis, with a free-text doubt (see above). | Starting point of AMB-2. |
| Plank, Hovy and Søgaard (2014) | Study of disagreements between annotators (parts of speech): most concern "linguistically debatable" cases, not errors, and they are systematic across domains. | A repeated disagreement often signals a real ambiguity. AMB-1 separates these cases from the hesitations the standard must settle. |
| Uma, Fornaciari, Hovy, Paun, Plank and Poesio (2021) | Survey of methods that learn from all annotations instead of a single "gold" answer. | Grounds AMB-6: evaluate against the set of admitted readings, not against one alone. |

## References

- Oepen, S., Flickinger, D., Toutanova, K. and Manning, C. D. (2002). LinGO Redwoods: A Rich and Dynamic Treebank for HPSG. *TLT 2002*. <https://www-nlp.stanford.edu/pubs/oepen2002tlt.pdf>
- Oepen, S., Flickinger, D., Toutanova, K. and Manning, C. D. (2004). LinGO Redwoods. *Research on Language and Computation* 2, pp. 575-596.
- Plank, B., Hovy, D. and Søgaard, A. (2014). Linguistically debatable or just plain wrong? *ACL 2014*, pp. 507-511. <https://aclanthology.org/P14-2083>
- Taylor, A., Marcus, M. and Santorini, B. (2003). The Penn Treebank: An Overview. In A. Abeillé (ed.), *Treebanks*, Kluwer.
- Uma, A., Fornaciari, T., Hovy, D., Paun, S., Plank, B. and Poesio, M. (2021). Learning from Disagreement: A Survey. *Journal of Artificial Intelligence Research* 72, pp. 1385-1470.
- Universal Dependencies, [CoNLL-U Plus Format](https://universaldependencies.org/ext-format.html).

## See also

- [Decision principles](principia.md): GEN-3 chooses the reference reading.
- [Homonyms](../lemmatisatio/homonyma.md): the table of LH-4, with the *hic* row.
