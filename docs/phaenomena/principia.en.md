# Decision principles

The pages settle each construction. What remains are cases where two rules seem to apply, where the text allows two readings, or where a page's tests give no clear answer. This page sets a single default choice for those cases. Two annotators applying the standard therefore reach the same tree, even when they hesitate.

## Rule

!!! abstract "Standard"
    **GEN-1.** Rule priority. A rule specific to a construction overrides a general rule. A rule on the construction's own page overrides a cross-reference from another page. If two pages still conflict, the rule about the more specific word (a lemma named in the rule) overrides the one about a class.

    **GEN-2.** Text. The edition's text is annotated as it stands, with its punctuation and sentence division ([EX-7](extra.md#rule)), without correction or completion. A word added by the editor in angle brackets is annotated like any word of the text. A lacuna or a damaged word falls under [EX-8](extra.md#rule). Words wrongly run together are split into tokens, without changing the text ([SEG-8](../lemmatisatio/segmentatio.md#regles)).

    **GEN-3.** Reading. When the text allows several analyses with different meanings (genuine ambiguity, not the annotator's hesitation), follow the corpus's reference translation. If there is none, choose the reading given by the standard commentaries. Otherwise take the default given by the page or lemma concerned ([LH-4](../lemmatisatio/homonyma.md)) and, if there is none, apply GEN-4 to GEN-7. Mark the case with `Doubt=Yes` in MISC (adnotationes-latinae's `NOTE doute`). The tree so chosen is the reference tree, and each other reading is kept as an alternative tree in a companion file ([AMB-1 to AMB-7](ambiguitas.md#rule)).

    **GEN-4.** Attachment. When a dependent can attach to two heads without changing the meaning (for instance an adjunct between a main clause and an infinitive), attach it to the lower head in the tree, i.e. the subordinate verb. For a dependent shared by conjuncts, [CO-4](coordinatio.md#rule) applies. Between two heads at the same level, take the nearer in linear order; if they are equally near, the one on the left.

    **GEN-5.** Argument or adjunct. A complement is an argument (`obj`, `obl:arg`, `ccomp`, `xcomp`) only if the test of the relevant page is positive ([OBQ-1](obliqui.md#rule), [UT-1](ut-completiva.md#rule), [ACI-2](accusativus-cum-infinitivo.md#rule)). In case of doubt, it is an adjunct: `obl`, `advcl`, `advmod`.

    **GEN-6.** Subtype. A subtype (`obl:lmod`, `obl:tmod`, `advmod:tmod`, `advcl:pred`, `acl:relcl`…) is used only if its condition is met. In case of doubt, use the base relation (`obl`, `advmod`, `advcl`, `acl`). The exceptions are `:relcl`, `:pass` and `:agent`: they depend on form, so they can always be decided.

    **GEN-7.** Reconstruction. A missing word is restored only in the cases provided for: *sum* ([SV-1](sine-verbo.md#rule)) and the verb of an elliptical conjunct ([ELL-1](ellipsis.md#rule)). No empty node is ever added. No ellipsis is assumed when the sentence can be analysed without one ([CMP-2](comparatio.md#rule)).

    **GEN-8.** Category and lemma. The pages' closed lists decide first ([DET-1](determinans.md#rule), [LEM-5](lemmata.md#rule)). Failing that, follow the Vocabularium entry that matches the meaning of the passage ([LEM-1](lemmata.md#rule), [SUB-1](substantiuum.md#rule)). As a rule, the category depends on the lemma, not on the use. The pages themselves name the words whose category follows the use: words that are sometimes prepositions and sometimes adverbs ([PRE-4](praepositiones.md#rule)), the interrogative, the *qu-* indefinites and the relative ([DET-3](determinans.md#rule)), *an* ([INT-4](interrogatio.md#rule)), *uero* and *ergo* ([PAR-2](particulae.md#rule)), *tam* and *quam* ([COR-5](correlatiuae.md#rule)), lexicalized participles ([PTC-5](participium.md#rule)), Roman numerals, cardinal or ordinal ([NUM-5](numeri.md#rule)), the nouns that the Vocabularium records only as adjectives, *senex*, *adulescens*… ([SUB-1](substantiuum.md#rule)), and coordinators and subordinators with several uses: *et* and *uel* “also, even” `ADV` ([FOC-2](focus.md#rule)), *nec* “not even” `PART` ([NEG-5](negatio.md#rule)), *cum* and *tum* `CCONJ` in *cum… tum* ([CO-6](coordinatio.md#rule)), *ut* and *ita* `CCONJ` between two constituents ([CO-14](coordinatio.md#rule)), *cum* “when” `ADV` after a noun of time ([REL-12](relativa.md#rule)), *qui* in wishes `ADV` ([MOD-8](modus.md#rule)), exclamatory *ut* `ADV` ([INT-9](interrogatio.md#rule)), *modo* “provided that” `SCONJ` ([FOC-4](focus.md#rule)), *atque* `SCONJ` after a word of identity or difference ([CMP-1](comparatio.md#rule)), *licet* “although” `SCONJ` ([CIR-2](circumstantiales.md#rule)), *ubi*, *quo*, *quando* and *quotiens* `SCONJ` when they introduce an adverbial clause, `ADV` elsewhere ([CIR-2](circumstantiales.md#rule), [CIR-3](circumstantiales.md#rule), [INT-1](interrogatio.md#rule)), *quamuis* and *quamlibet* `ADV` of degree ([CMP-7](comparatio.md#rule)), *quin* “why not” `ADV` ([QQ-5](quod-quin.md#rule)), *quod* `PART` in *quod si* ([FIX-4](fixed.md#rule)). A preverb separated from its verb is `ADV` ([ORD-4](ordo.md#rule)). *necesse* is `ADJ` and *mane* `ADV`, although the Vocabularium labels them nouns; *nedum* is `CCONJ` ([CO-12](coordinatio.md#rule)), although it labels it `SCONJ`.

    **GEN-9.** Information structure. Theme, focus and topic are annotated only through `dislocated` ([EX-1](extra.md#rule)) and `advmod:emph` ([FOC-1](focus.md#rule)). Word order is not encoded ([ORD-1](ordo.md#rule)). No other relation or feature marks salience.

    **GEN-10.** Agreement. Agreement helps to find the head of an adjective, but never decides a relation by itself. A verb agreeing by sense (*pars militum capti sunt*), with the nearest conjunct (*dixit hoc Zosippus et Ismenias*), with the complement (*amantium irae amoris integratio est*) or with a phrase in *cum* (*Syrus cum illo consusurrant*) keeps the same subject, annotated as if agreement were regular. The features (`Number`, `Gender`) record the written form.

    **GEN-11.** Clause or nominal. A clause is any group headed by a verb used as a predicate (finite form, infinitive, gerund, dominant gerundive or participle), or by a noun or adjective with a subject of its own. Three consequences follow:

    - **Relation.** A clause takes only clause relations: `csubj`, `ccomp`, `xcomp`, `advcl`, `acl`, `parataxis`, with their subtypes; a nominal takes only nominal relations: `nsubj`, `obj`, `obl`, `nmod`, `appos`, with their subtypes. `conj`, `vocative`, `dislocated` and `orphan` suit both. A substantivized participle is a noun ([PTC-4](participium.md#rule)). A subject or object complement and a secondary predicate are `xcomp` or `advcl:pred` even when they are nominal ([OC-1](complementum-obiecti.md#rule), [PRD-1](praedicatiuum.md#rule)).
    - **Subject.** `xcomp` assumes that the subject is found in the governing clause. With a subject of its own, the clause is `ccomp` ([ACI-1](accusativus-cum-infinitivo.md#rule), [CN-2](complementa.md#rule), [GER-4](gerundium-gerundivum.md#rule)).
    - **Introducer.** The invariable word that introduces a clause is `mark`, the one that introduces a nominal is `case`, whatever its category: prepositions ([PRE-1](praepositiones.md#rule), [PRE-7](praepositiones.md#rule)), comparative *quam* and *atque* ([CMP-1](comparatio.md#rule)). The preposition of a nominal used as predicate stays `case`, even if that predicate has a subject: in *qui in castris erant*, *in* introduces the noun *castris*, not the clause. The promoted remnant of an elliptical clause ([ELL-3](ellipsis.md#rule)) counts as a clause: *sicut oues*, *nisi Petrus* have `mark`.

**Tests.**

1. Ambiguity or hesitation? If the two analyses give two different translations, it is an ambiguity (GEN-3). If they give the same translation, it is a hesitation, and GEN-4 to GEN-6 settle it.
2. GEN-4 applies only after the pages' rules. It never serves to contradict an explicit rule.

**Grounds.**

- Pinkster (II, § 23.1) points out that order does not make constituents. Hence GEN-9.
- UD's general guidelines ask for a modifier to attach to the word it modifies. When two words qualify, UD leaves the choice open, and this standard fixes it (GEN-4).
- The choice of adjunct (GEN-5) and of base relation (GEN-6) follows UD's principle that a subtype refines a relation without replacing it. An annotator who leaves out the subtype therefore produces a less precise analysis, not a wrong one.
- GEN-10 sums up I, chapter 13 (§ 13.2–13.15): agreement by sense, with the nearest conjunct, with the complement or the apposition. Pinkster describes variation in agreement there, without changing the function of the subject.
- GEN-11 gathers UD principles: separate relations for clauses and nominals, `xcomp` reserved for clauses without a subject of their own, `mark` and `case` told apart by what they introduce. Pinkster (II, § 14.1–14.14) likewise recognises infinitives, gerunds and dominant constructions as clauses, because they have a predicate and its arguments.

**Compared with adnotationes-latinae.** That standard asks for "the most probable reading" and for doubt to be noted (`doute:`), as GEN-3 does. It sets no order of priority or default choices. This page does not depart from it.

## See also

- [Coverage](../couverture.md): the Pinkster chapters and the pages that settle them.
- [Verification](../verification.md): automatic checking of the rules and the reference corpus.
