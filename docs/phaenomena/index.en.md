# Phenomena

Every page opens with a **Rule** section. It gives the single analysis this site proposes, with tests for doubtful cases and its grounds in Pinkster, UD and the treebanks. All the rules are gathered on the [Rules](../regulae.md) page. The page then follows the same plan:

1. **Summary**: a table giving, standard by standard, the analysis of the phenomenon, from the UD treebanks to the original formats and the adnotationes-latinae standard;
2. **Points of divergence**: what really separates the standards, with figures;
3. **Frequencies**: for each UD treebank, the most frequent analyses of the phenomenon, counted by the [script](../methode.md);
4. **Examples**: one sentence per treebank, following that treebank's most frequent analysis, with its tree and CoNLL-U lines. For Perseus and PROIEL, the same sentence is added in its original format.

## Pages

| Page | What diverges |
|---|---|
| [Textual ambiguity: alternative trees](ambiguitas.md) | a sentence with two readings (*hic puer currit*): reference tree and alternative trees in a companion file |
| [Copula: *sum*](copula.md) | which word is the head, *sum* or the predicate; *sum* in the obligative periphrasis |
| [Ablative absolute](ablativus-absolutus.md) | `advcl:abs` or `advcl`; dating formulae |
| [Accusative and infinitive](accusativus-cum-infinitivo.md) | `ccomp` or `csubj`; `xcomp` or `ccomp` after *iubeo*, *sino* |
| [Gerund and gerundive](gerundium-gerundivum.md) | morphological distinction; preposition `case` or `mark` |
| [Coordination with *-que*](coordinatio.md) | splitting; attachment to the host or to the head of the conjunct; *neque* |
| [Dependents shared by conjuncts](coordinatio-communia.md) | object shared by two verbs; information lost in the basic tree; enhanced layer (CO-9) |
| [Verbless clauses](sine-verbo.md) | head when the predicate is a dative, a genitive or an adverb; PROIEL empty node, LDT `ExD` |
| [Verb ellipsis](ellipsis.md) | `orphan` or empty node; verb missing from the first conjunct; ellipsis outside coordination |
| [Governed obliques](obliqui.md) | `obl:arg`, `obl` or `obj` for a governed ablative, genitive or dative; `iobj` |
| [Participles](participium.md) | `acl` on the noun or `advcl` on the verb; `amod`, `nmod`; `advcl:pred` |
| [Relative clauses](relativa.md) | `acl:relcl` or `acl`; free relatives with or without `:relcl`; connecting relative |
| [Completive *ut* clauses](ut-completiva.md) | `ccomp` or `advcl` after verbs of asking, ordering and fearing |
| [Predicative adjectives](praedicatiuum.md) | `advcl:pred` or `xcomp`; attachment to the verb or the noun |
| [Adjectives and participles used as nouns](substantiuum.md) | NOUN under the dictionary noun, or ADJ / VERB under the source word |
| [Possessive genitive: *eius*, *illius*](possessiuus.md) | `det` or `nmod`; DET or PRON; lemma of the possessive used on its own |
| [Agent complement](agens.md) | `obl:agent`, `obl` or `obl:arg`; ablative of a force; dative of agent |
| [Comparison](comparatio.md) | nominal second term `advcl:cmp` or `obl:cmp`; ablative `obl:cmp` or `obl`; attachment to the verb or the adverb; *quam* as head in PROIEL |
| [Object complement](complementum-obiecti.md) | `xcomp` or `advcl:pred`; complement or accusative and infinitive without *esse* |
| [Determiners and pronouns](determinans.md) | fixed `DET` or `PRON` by use; *is* as `PRON`; *multus*, *totus* as `ADJ` in PROIEL |
| [Reported speech](oratio.md) | speech `ccomp:reported` of the verb in any position, or inserted verb as `parataxis`; speech outside the sentence in PROIEL |
| [Place and time](loca-tempora.md) | `obl:lmod`, `obl:tmod` used or not; accusative of direction `obj`, `obl:arg` or `obl:lmod` |
| [Uses of cases and constructions](usus.md) | optional `Usus` layer in MISC; no UD treebank records the use; Harrington tags (Perseids) |
| [Adverbial clauses](circumstantiales.md) | *ubi* and *quando* as `SCONJ` or adverbs; *nisi* "except" as `advcl:cmp` (PROIEL) or `CCONJ` (LLCT) |
| [Questions](interrogatio.md) | *-ne* split or joined; particles as `PART` `discourse` or `ADV` `advmod`; *an* as `cc`, `mark` or `discourse` |
| [Negation](negatio.md) | `PART` `advmod:neg` or `ADV` `advmod`; local negation; prohibitive *ne*; *nec* "not even" |
| [Particles and connectives](particulae.md) | *igitur*, *ergo* as `discourse` or `cc`; *tamen*, *at*; attachment after a subordinator |
| [Prepositions](praepositiones.md) | *mecum* fused or split; prepositions with no complement; *usque ad*; *causa* |
| [The noun phrase](nomen.md) | apposition as `appos`, `nmod` or `flat`; pronoun genitives; partitives |
| [Vocatives and interjections](uocatiuus.md) | *o* as `PART` `advmod:emph` or `INTJ` `discourse`; *ecce*; *uae* + dative |
| [Numbers](numeri.md) | compound numbers as `flat`, `fixed` or `compound`; ordinals as `amod` or `nmod`; Roman numerals |
| [Proper names and abbreviations](nomina.md) | `flat:name`, `flat` or `nmod`; descent; `Abbr=Yes`; dates |
| [Impersonal verbs and the reflexive](impersonalia.md) | *oportet* + infinitive as `csubj`, `ccomp` or `xcomp`; impersonal passive; *se* |
| [The double accusative](accusatiuus-duplex.md) | person as `iobj` or `obj`; two `obj` (PROIEL) |
| [quod and quin complement clauses](quod-quin.md) | `advcl` or argument; *hoc… quod* as `acl`; *quin* as `advcl:cmp` (UDante) |
| [Correlatives and comparatives of manner](correlatiuae.md) | *sicut* as `advcl` or `advcl:cmp`; *sicut* as `ADV` (PROIEL); *tam… quam* |
| [Dislocation, parenthesis, punctuation and root](extra.md) | `dislocated` for resumed relatives (PROIEL) or details (LLCT); punctuation |
| [Fixed expressions](fixed.md) | `fixed` absent (Perseus, UDante) or very broad (LLCT) |
| [The supine](supinum.md) | supine as `NOUN` (Perseus, ITTB); *-um* as `ccomp` (PROIEL); *iri* as `AUX` |
| [Focus adverbs](focus.md) | `advmod:emph`, `advmod` or `discourse` (PROIEL); *et* "also" as `CCONJ` |
| [Lemmas and features](lemmata.md) | *se*/*sui*, *ac*/*atque*, v/j, deponent `Voice`, participle `Tense` |
| [Noun and adjective complements](complementa.md) | infinitive under a noun as `acl`, `ccomp` (PROIEL) or `xcomp` (LLCT) |
| [Wishes, injunctions, middle voice](modus.md) | *age* as `INTJ`, `conj` or `discourse`; *uide* + subjunctive as `conj` |
| [Word order, hyperbaton, tmesis](ordo.md) | separated *-cumque* as `mark` or `case` |

## Coverage

Every chapter of Pinkster is covered by at least one page and its rule. The chapter-by-chapter mapping is on the [Coverage](../couverture.md) page.
