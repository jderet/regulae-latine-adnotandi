# Annotation rules

This page gathers the rules of the standard proposed by this site. Each rule is written out, with its tests and its grounds, in the "Rule" section of its page. Only the statement is repeated here, without the lists, tests and grounds, with a link to the page.

## Principles

The standard aims to give **a single analysis** to every construction, leaving the annotator no choice. Its rules are set in this order:

1. **UD's general guidelines.** They set the frame: the content word is the head, the copula and function words are dependents, a clausal argument is `ccomp`/`xcomp` and an adjunct clause `advcl`. The standard never departs from them.
2. **Pinkster's analysis** (*The Oxford Latin Syntax*, 2015 and 2021). Where UD leaves a choice, the rule follows Pinkster's description of the construction, in particular his distinctions between argument and satellite, between obligatory complement and secondary predicate, and between adnominal and autonomous relative clauses. Each page cites the section.
3. **Majority treebank practice.** Where Pinkster does not settle the annotation, or where his distinction cannot be expressed in UD, the rule follows the majority of the six UD treebanks. The figures are given on each page.
4. **A formal criterion.** Where a distinction could only be drawn on meaning, the rule replaces it with a formal test: case, voice, agreement, the edition's punctuation, the dictionary entry. The test is given under the rule.

## Departures from the adnotationes-latinae norm

Most rules restate the [adnotationes-latinae](normes/adnotationes.md) norm, which follows CIRCSE, or settle its open questions. They depart from it on twenty-two points, all validated (the dates are given on each page). Eighteen follow Pinkster (*Oxford Latin Syntax*; *On Latin Adverbs*, 1972), one of them (PAR-2) together with most treebanks. One follows UD's Latin page and CIRCSE (OR-1). The last three keep information that the standard lets drop (CO-9, AMB, SEG-8):

- **Appositive participle** ([PTC-2](phaenomena/participium.md#rule)): attached to the verb as `advcl:pred`, not to the noun as `acl`.
- **Bare ablative of a force** and origin after *natus* ([AG-3, AG-4](phaenomena/agens.md#rule)): `obl`, not `obl:agent`.
- **Complement of an adjective** (*dignus*, *plenus*, *cupidus*) ([OBQ-4](phaenomena/obliqui.md#rule)): `obl:arg`.
- **Attributive interrogative, indefinite and relative** ([DET-3](phaenomena/determinans.md#rule)): `DET`, not `PRON` (*qui uir?*, *quis homo?*, *aliqua res*, *quo die*). The lemma follows the word, as in that standard: *quis*, *aliquis*, relative *qui*.
- ***quidam*, *quisque*, *unusquisque*, *quilibet*, *quiuis*** ([DET-3](phaenomena/determinans.md#rule)): `PRON` standing alone, `DET` when attributive, not `DET` in every case (decision 105), like *aliquis*.
- **Object complement** ([OC-2](phaenomena/complementum-obiecti.md#rule)): never `advcl:pred`.
- **Direct speech with inserted *inquit*** ([OR-1](phaenomena/oratio.md#rule)): the speech depends on the verb as `ccomp:reported`, wherever the verb stands.
- ***igitur*, *ergo*, *itaque*** ([PAR-2](phaenomena/particulae.md#rule)): `discourse` connectives, not `CCONJ` `cc` (decisions 15 and 38), to follow Pinkster and every treebank but CIRCSE.
- **Noun agreeing with a pronoun or an unexpressed subject** ([NOM-5](phaenomena/nomen.md#rule), [PRD-1](phaenomena/praedicatiuum.md#rule)): `advcl:pred` if it is limited to the time of the action, otherwise `appos` of the pronoun or `nsubj`, not `xcomp`.
- **Dominant participle** ([PTC-3](phaenomena/participium.md#rule), [GER-2](phaenomena/gerundium-gerundivum.md#rule)): the participle is the head and the noun its `nsubj:pass`, instead of the participle as `acl` of the noun.
- ***ergo*, *quippe*** ([PAR-2](phaenomena/particulae.md#rule)): `PART` `discourse`, not `ADV`.
- ***uero*** ([PAR-2](phaenomena/particulae.md#rule)): connective `PART` `discourse`, adverb `ADV` `advmod` (answers, *sed uero*).
- ***ceterum* "but"** ([PAR-1](phaenomena/particulae.md#rule)): `CCONJ` `cc`, not `ADV` `advmod`.
- ***an* as a coordinator** ([INT-4](phaenomena/interrogatio.md#rule)): `CCONJ` `cc`, not `PART`.
- ***o*** ([VOC-3](phaenomena/uocatiuus.md#rule)): `INTJ` `discourse`, not `PART` `advmod:emph` (decision 18), because Pinkster treats it as a summons and expressive interjection (§ 22.50, § 22.52).
- **Particle of an indirect question** ([INT-5](phaenomena/interrogatio.md#rule)): `mark`, not `discourse`, because Pinkster sees it as the mark of subordination, like *si* (§ 15.49–15.50, § 15.57).
- **Exclusive and particularizing particles** (*solum*, *tantum*, *saltem*) ([FOC-1](phaenomena/focus.md#rule)): `advmod:emph`, not `advmod`, because Pinkster puts them in a single class with *etiam* and *quoque* (§ 22.20).
- **Explanatory juxtaposed clause** ([CO-5](phaenomena/coordinatio.md#rule)): `parataxis`, not `conj`, because Pinkster separates asyndetic coordination from explanatory sentence connexion (§ 19.14, § 24.47).
- **Address inside a subordinate clause** ([VOC-1](phaenomena/uocatiuus.md#rule)): attached to the main predicate, not to the subordinate one, because Pinkster treats it as an independent unit addressed to the whole sentence (§ 22.56).
- **Arguments shared by coordinated predicates** ([CO-9](phaenomena/coordinatio.md#rule)): recorded in the enhanced layer (`DEPS`), which that standard leaves empty.
- **Textual ambiguity** ([AMB-1 to AMB-7](phaenomena/ambiguitas.md#rule)): each other reading is kept as an alternative tree in a `.alt.conllu` file, instead of a mere doubt in NOTE.
- **Words run together by mistake** ([SEG-8](lemmatisatio/segmentatio.md#regles)): split into tokens, instead of a single `X` token with `Doute=mots_soudés`.

No departure is still awaiting validation.

## Rules by page

### [Decision principles](phaenomena/principia.md#rule)

| Rule | Statement |
|---|---|
| [GEN-1](phaenomena/principia.md#rule) | Rule priority. A rule specific to a construction overrides a general rule. A rule on the construction's own page overrides a cross-reference from another page. If two pages still conflict, the rule about the more specific word (a lemma named in the rule) overrides the one about a class. |
| [GEN-2](phaenomena/principia.md#rule) | Text. The edition's text is annotated as it stands, with its punctuation and sentence division ([EX-7](phaenomena/extra.md#rule)), without correction or completion. A word added by the editor in angle brackets is annotated like any word of the text. A lacuna or a damaged word falls under [EX-8](phaenomena/extra.md#rule). Words wrongly run together are split into tokens, without changing the text ([SEG-8](lemmatisatio/segmentatio.md#regles)). |
| [GEN-3](phaenomena/principia.md#rule) | Reading. When the text allows several analyses with different meanings (genuine ambiguity, not the annotator's hesitation), follow the corpus's reference translation. If there is none, choose the reading given by the standard commentaries. Otherwise apply GEN-4 to GEN-7. Mark the case with `Doubt=Yes` in MISC (adnotationes-latinae's `NOTE doute`). The tree so chosen is the reference tree, and each other reading is kept as an alternative tree in a companion file ([AMB-1 to AMB-7](phaenomena/ambiguitas.md#rule)). |
| [GEN-4](phaenomena/principia.md#rule) | Attachment. When a dependent can attach to two heads without changing the meaning (for instance an adjunct between a main clause and an infinitive), attach it to the lower head in the tree, i.e. the subordinate verb. For a dependent shared by conjuncts, [CO-4](phaenomena/coordinatio.md#rule) applies. Between two heads at the same level, take the nearer in linear order; if they are equally near, the one on the left. |
| [GEN-5](phaenomena/principia.md#rule) | Argument or adjunct. A complement is an argument (`obj`, `obl:arg`, `ccomp`, `xcomp`) only if the test of the relevant page is positive ([OBQ-1](phaenomena/obliqui.md#rule), [UT-1](phaenomena/ut-completiva.md#rule), [ACI-2](phaenomena/accusativus-cum-infinitivo.md#rule)). In case of doubt, it is an adjunct: `obl`, `advcl`, `advmod`. |
| [GEN-6](phaenomena/principia.md#rule) | Subtype. A subtype (`obl:lmod`, `obl:tmod`, `advmod:tmod`, `advcl:pred`, `acl:relcl`…) is used only if its condition is met. In case of doubt, use the base relation (`obl`, `advmod`, `advcl`, `acl`). The exceptions are `:relcl`, `:pass` and `:agent`: they depend on form, so they can always be decided. |
| [GEN-7](phaenomena/principia.md#rule) | Reconstruction. A missing word is restored only in the cases provided for: *sum* ([SV-1](phaenomena/sine-verbo.md#rule)) and the verb of an elliptical conjunct ([ELL-1](phaenomena/ellipsis.md#rule)). No empty node is ever added. No ellipsis is assumed when the sentence can be analysed without one ([CMP-2](phaenomena/comparatio.md#rule)). |
| [GEN-8](phaenomena/principia.md#rule) | Category and lemma. The pages' closed lists decide first ([DET-1](phaenomena/determinans.md#rule), [LEM-5](phaenomena/lemmata.md#rule)). Failing that, follow the Vocabularium entry that matches the meaning of the passage ([LEM-1](phaenomena/lemmata.md#rule), [SUB-1](phaenomena/substantiuum.md#rule)). As a rule, the category depends on the lemma, not on the use. The pages themselves name the words whose category follows the use: words that are sometimes prepositions and sometimes adverbs ([PRE-4](phaenomena/praepositiones.md#rule)), the interrogative, the *qu-* indefinites and the relative ([DET-3](phaenomena/determinans.md#rule)), *an* ([INT-4](phaenomena/interrogatio.md#rule)), *uero* and *ergo* ([PAR-2](phaenomena/particulae.md#rule)), *tam* and *quam* ([COR-5](phaenomena/correlatiuae.md#rule)), lexicalized participles ([PTC-5](phaenomena/participium.md#rule)), and coordinators and subordinators with several uses: *et* and *uel* “also, even” `ADV` ([FOC-2](phaenomena/focus.md#rule)), *cum* and *tum* `CCONJ` in *cum… tum* ([CO-6](phaenomena/coordinatio.md#rule)), exclamatory *ut* `ADV` ([INT-9](phaenomena/interrogatio.md#rule)), *modo* “provided that” `SCONJ` ([FOC-4](phaenomena/focus.md#rule)), *atque* `SCONJ` after a word of identity or difference ([CMP-1](phaenomena/comparatio.md#rule)), *licet* “although” `SCONJ` ([CIR-2](phaenomena/circumstantiales.md#rule)), *ubi*, *quo*, *quando* and *quotiens* `SCONJ` when they introduce an adverbial clause, `ADV` elsewhere ([CIR-2](phaenomena/circumstantiales.md#rule), [CIR-3](phaenomena/circumstantiales.md#rule), [INT-1](phaenomena/interrogatio.md#rule)), *quamuis* and *quamlibet* `ADV` of degree ([CMP-7](phaenomena/comparatio.md#rule)), *quin* “why not” `ADV` ([QQ-5](phaenomena/quod-quin.md#rule)), *quod* `PART` in *quod si* ([FIX-4](phaenomena/fixed.md#rule)). A preverb separated from its verb is `ADV` ([ORD-4](phaenomena/ordo.md#rule)). *necesse* is `ADJ`, although the Vocabularium labels it a noun. |
| [GEN-9](phaenomena/principia.md#rule) | Information structure. Theme, focus and topic are annotated only through `dislocated` ([EX-1](phaenomena/extra.md#rule)) and `advmod:emph` ([FOC-1](phaenomena/focus.md#rule)). Word order is not encoded ([ORD-1](phaenomena/ordo.md#rule)). No other relation or feature marks salience. |

### [Textual ambiguity: alternative trees](phaenomena/ambiguitas.md#rule)

| Rule | Statement |
|---|---|
| [AMB-1](phaenomena/ambiguitas.md#rule) | Ambiguity or hesitation. There are two cases. |
| [AMB-2](phaenomena/ambiguitas.md#rule) | Reference tree. The main file contains exactly one tree per sentence. In a case of ambiguity, it is the tree of the reading chosen by [GEN-3](phaenomena/principia.md#rule): the reference translation, then the standard commentaries, then the default of the page or lemma concerned. Words whose analysis changes from one reading to the other, including in the `DEPS` column alone ([CO-9](phaenomena/coordinatio.md#rule)), carry `Doubt=Yes` in MISC. `Doute=…` (lemma outside the Vocabularium, undecidable homonym, gap) marks instead a doubt with no alternative tree. The sentence lists its alternatives in a comment: `# alt = b`, or `# alt = b c` if there are several. |
| [AMB-3](phaenomena/ambiguitas.md#rule) | Alternative tree. Each other reading is a complete tree, valid in UD. It has the same words, unless the ambiguity concerns the segmentation itself (*quin* or *qui ne*). It fills every column, and it is written in a companion file with the same name as the main file and the extension `.alt.conllu`. Its comments: |
| [AMB-4](phaenomena/ambiguitas.md#rule) | One tree per ambiguity. An alternative tree differs from the reference on a single ambiguity. Everything else is identical, word for word. Two independent ambiguities in a sentence give two trees (`~b`, `~c`), not the four combinations, which a script computes if needed. If the ambiguities depend on each other, because the choice in one changes the analysis of the other, write one tree per possible combination. |
| [AMB-5](phaenomena/ambiguitas.md#rule) | Opening threshold. An alternative reading is opened if it meets one of these conditions: |
| [AMB-6](phaenomena/ambiguitas.md#rule) | Use. Counts, frequencies and training use the reference trees only, and the sentence counts once. A parser or an annotator is scored against the best of the sentence's analyses: its output is compared with the reference and with each alternative tree, and the highest score is kept. A corpus search may cover both files. |
| [AMB-7](phaenomena/ambiguitas.md#rule) | Lemma only. An ambiguity that concerns only the lemma, with the same category and syntax (*malum* "evil" or "apple", *populus* "people" or "poplar" with no agreement), follows the same rule. The alternative tree then differs only in LEMMA and in the `Lemme=` identifier in MISC. If the meaning cannot be decided for lack of context (fragment, corrupt text), no alternative is opened, and [LH-6](lemmatisatio/homonyma.md#regles) applies: the lowest homonym number, with `Doute=homonyme`. |

### [Copula: *sum*](phaenomena/copula.md#rule)

| Rule | Statement |
|---|---|
| [COP-1](phaenomena/copula.md#rule) | *sum* (UPOS `AUX`, lemma *sum*) is `cop` whenever it has a predicate and is not an auxiliary (COP-3). The predicate is the head of the clause. It carries the subject (`nsubj`), the negation, the adjuncts and the clause's own relation in the sentence. The predicate may be: |
| [COP-2](phaenomena/copula.md#rule) | *sum* is the head (still `AUX`) only when it has no predicate at all. This is the existential use: *fuit olim senex*, *est deus*, *sunt qui dicant*. A time adjunct (*olim*) does not count as a predicate. *sum* is also the head when its subject complement is a relative clause without an antecedent (*hoc est quod uolo*): the relative depends on it as `xcomp:relcl` ([REL-2](phaenomena/relativa.md#rule)). |
| [COP-3](phaenomena/copula.md#rule) | Auxiliary *sum*. It is `aux:pass` in the perfect passive (*laudatus est*) and in the obligative periphrasis (*delenda est*). It is `aux` in the perfect of deponents (*locutus est*) and in the periphrastic future (*facturus est*). The verb form is the head. COP-3 overrides COP-1: when *sum* is an auxiliary, a place expression, an ablative or a dative depends on the verb form and is not a predicate (*Romae occisus est*: *occisus* is the head, *Romae* depends on *occisus*). |
| [COP-4](phaenomena/copula.md#rule) | Only *sum* is a copula. *fio*, *uideor*, *maneo*, *euado*, *nascor*, *appellor* and *dicor* are full verbs: they are heads, and their complement is `xcomp`. |

### [Ablative absolute](phaenomena/ablativus-absolutus.md#rule)

| Rule | Statement |
|---|---|
| [ABS-1](phaenomena/ablativus-absolutus.md#rule) | The predicate of the ablative absolute heads the group. It depends on the predicate of the main clause as `advcl:abs`. The predicate may be a participle (*urbe capta*), a noun (*Caesare duce*, *me consule*) or an adjective (*Hannibale uiuo*). |
| [ABS-2](phaenomena/ablativus-absolutus.md#rule) | The ablative noun is the subject of that predicate: |
| [ABS-3](phaenomena/ablativus-absolutus.md#rule) | An ablative participle without a noun (*audito*, *comperto*, *cognito quod…*) is still `advcl:abs`. The clause that depends on it is its subject (`csubj:pass`). |
| [ABS-4](phaenomena/ablativus-absolutus.md#rule) | The nominative and accusative absolute (Pinkster II, § 16.95 and § 16.97) follow the same rules, with `advcl:abs`. So does the genitive absolute (§ 16.96). |
| [ABS-5](phaenomena/ablativus-absolutus.md#rule) | A connective relative inside an ablative absolute (*quibus rebus cognitis*) keeps its subject function (`nsubj:pass` of *cognitis*). Its clause is the root of the sentence ([REL-4](phaenomena/relativa.md#rule)). |

### [Accusative and infinitive](phaenomena/accusativus-cum-infinitivo.md#rule)

| Rule | Statement |
|---|---|
| [ACI-1](phaenomena/accusativus-cum-infinitivo.md#rule) | The infinitive clause (accusative + infinitive) is headed by the infinitive. The infinitive depends on the main verb as `ccomp` if the clause is the object, as `csubj` if it is the subject (*necesse est*, *oportet*, *constat*), and as `csubj:pass` if it is the subject of a passive verb (*traditur*, *dicitur*, *creditur*), as in [IMP-5](phaenomena/impersonalia.md#rule). The accusative is the subject of the infinitive: `nsubj`, or `nsubj:pass` if the infinitive is passive. This also holds with no expressed accusative, when the subject of the infinitive is not that of the main verb: a subject left to the context (*iubet abire*, ACI-3) or an infinitive with no subject (*spero fore ut uincas*, [UT-4](phaenomena/ut-completiva.md#rule)). If the subject is that of the main verb, ACI-2 applies. If a pronoun announces the infinitive clause (*illud scio, te errare*), the clause depends on that pronoun as `acl` ([QQ-3](phaenomena/quod-quin.md#rule)). |
| [ACI-2](phaenomena/accusativus-cum-infinitivo.md#rule) | An infinitive with no subject of its own, whose subject is the subject of the main verb, is `xcomp`. This is the case after *possum*, *uolo* without an accusative, *incipio*, *debeo* and *statuo*. |
| [ACI-3](phaenomena/accusativus-cum-infinitivo.md#rule) | Verbs of ordering and allowing. The accusative may be the addressee of the order or permission. It is then the object of the main verb, and the infinitive is `xcomp`. |
| [ACI-4](phaenomena/accusativus-cum-infinitivo.md#rule) | Nominative + infinitive (*dicitur esse*, *uidetur fecisse*). The nominative is the subject of the main verb (`nsubj:pass` of *dicitur*, `nsubj` of *uidetur*), and the infinitive is `xcomp`. |
| [ACI-5](phaenomena/accusativus-cum-infinitivo.md#rule) | A root infinitive stays the root. This covers continuous indirect speech and the historical infinitive. The accusative keeps the `nsubj` relation. |

### [Gerund and gerundive](phaenomena/gerundium-gerundivum.md#rule)

| Rule | Statement |
|---|---|
| [GER-1](phaenomena/gerundium-gerundivum.md#rule) | The gerund and the gerundive are `VERB`, with the verb's lemma. The gerund has `VerbForm=Ger`, the gerundive `VerbForm=Gdv`. |
| [GER-2](phaenomena/gerundium-gerundivum.md#rule) | A gerundive agreeing with a noun forms a "dominant" clause headed by the gerundive (*ad pacem petendam*: *petendam* is the head). The noun is its subject, `nsubj:pass`. The same holds in the genitive (*pacis petendae causa*) and in the dative. It is otherwise when the noun is itself the object of the verb (*curo pontem faciendum*: GER-4), and when the gerundive is attributive or predicative (*uir laudandus*, *libros legendos misit*: GER-6). *ab urbe condita* is treated alike for the participle ([PTC-3](phaenomena/participium.md#rule)). |
| [GER-3](phaenomena/gerundium-gerundivum.md#rule) | A preposition introducing a gerund or gerundive (*ad*, *in*, *de*, *ob*) is `mark` of the *-nd-* form. The gerund keeps its verbal dependents (*ad pugnandum*; *cupiditas agros uastandi*: *agros* `obj`). |
| [GER-4](phaenomena/gerundium-gerundivum.md#rule) | The relation of the group in the sentence: |
| [GER-5](phaenomena/gerundium-gerundivum.md#rule) | In the obligative periphrasis (*delenda est Carthago*), the gerundive is the head and *sum* is `aux:pass` ([COP-3](phaenomena/copula.md#rule)). The dative of agent is `obl:agent` ([AG-2](phaenomena/agens.md#rule)). |
| [GER-6](phaenomena/gerundium-gerundivum.md#rule) | In two uses the agreeing gerundive is not the head of the group: the noun keeps its relation in the sentence. |

### [Coordination with *-que*](phaenomena/coordinatio.md#rule)

| Rule | Statement |
|---|---|
| [CO-1](phaenomena/coordinatio.md#rule) | The first conjunct heads the coordination. Each later conjunct depends on it as `conj`. |
| [CO-2](phaenomena/coordinatio.md#rule) | A coordinating conjunction (`CCONJ`, `cc`) depends on the head of the conjunct it introduces, not on the word it is written on. This covers *et*, *atque*, *ac*, *-que*, *aut*, *uel*, *-ue*, *sed*, *nec* and *neque*. In *studiisque ardentibus ausum talia deposcunt*, *que* attaches to *deposcunt*. In paired coordination (*et… et*, *neque… neque*, *aut… aut*), each conjunction depends on the head of its own conjunct, the first one included. |
| [CO-3](phaenomena/coordinatio.md#rule) | *-que*, *-ue* and *-ne* form a multiword token with their host (`4-5 uirumque` → `uirum` + `que`). *neque*, *nec* and *atque* stay single words. |
| [CO-4](phaenomena/coordinatio.md#rule) | A dependent shared by all conjuncts depends on the first conjunct, wherever it stands, even after the last conjunct (*nutrit et fouet eam*: *eam* → *nutrit*). A dependent of one conjunct only depends on that conjunct. Sharing is recorded under CO-9. |
| [CO-5](phaenomena/coordinatio.md#rule) | Conjuncts set side by side without a conjunction are also `conj`, provided they have the same function, stand on the same level and do not refer to the same thing (*ueni, uidi, uici*). Two nouns in the same case that refer to the same entity are an apposition ([NOM-3](phaenomena/nomen.md#rule)). Two juxtaposed independent clauses that do not form a series are `parataxis`: a parenthesis, an explanation or justification (the link would be *nam* or *enim*, not *et*), or direct speech without a verb of saying. The adversative relation (*nolo uictimas; agninis placari uolo*), which *sed* or *at* would express, stays `conj`. |
| [CO-6](phaenomena/coordinatio.md#rule) | *non solum… sed etiam*, *cum… tum* and *et… et* are coordinations. *non* is `advmod:neg`, *solum* and *etiam* are `advmod:emph` ([FOC-1](phaenomena/focus.md#rule)), *sed* is `cc`, *cum* and *tum* `cc`. *cum… tum* is a coordination only between two terms with the same function (*cum in pace tum in bello*); *cum* + finite verb… *tum* is a temporal clause with a correlative ([CIR-4](phaenomena/circumstantiales.md#rule)). |
| [CO-7](phaenomena/coordinatio.md#rule) | Epitactic coordination, i.e. a specification added by a coordinator with no corresponding conjunct in what precedes (*multa euenient, et merito meo*; *prohibiti estis, et prohibiti summa cum iniuria*; *ueteranos tueri debeo, sed eos quibus sanitas est*; *idque*, *et quidem*). The specification depends on the head of what it specifies as `conj:expl`, and the coordinator is its `cc` (adnotationes-latinae standard). If the specification has no verb, its first remnant heads it, following [ELL-1](phaenomena/ellipsis.md#rule). Without a coordinator there is no epitactic coordination: the specification is `appos` if nominal ([NOM-3](phaenomena/nomen.md#rule)), `parataxis` if it is a clause (CO-5). Pinkster finds the proposed asyndetic cases doubtful (II, § 19.70). Reformulation with *id est*, *scilicet*, *uidelicet* falls under [PAR-5](phaenomena/particulae.md#rule). |
| [CO-8](phaenomena/coordinatio.md#rule) | A word repeated in sequence without a coordinator for emphasis (*iam iam*, *ego ego*, *i i*): the repetition depends on the first word as `flat:redup`. With a coordinator (*iam iamque*, *magis magisque*, *etiam atque etiam*), it is ordinary coordination (CO-1, CO-2). |
| [CO-9](phaenomena/coordinatio.md#rule) | An argument shared by coordinated predicates is recorded in the enhanced layer (the `DEPS` column). This covers `nsubj`, `nsubj:pass`, `csubj`, `obj`, `ccomp`, `xcomp` and `obl:arg`. The basic tree stays as CO-4 has it. In `DEPS`, the argument gets its relation to each conjunct that shares it (*bellum indixit aut intulit*: *bellum* has `obj` to *indixit* and `obj` to *intulit*). A dependent without this propagation belongs to the first conjunct only. In a sentence where something is propagated, the `DEPS` column of every word repeats its basic head and relation (`HEAD:DEPREL`), and the propagated relations are added to it. In other sentences, `DEPS` is `_`. If the sharing depends on interpretation (*accepit panem et benedixit*: blessing the bread, or blessing God), it is a textual ambiguity ([AMB-1 to AMB-7](phaenomena/ambiguitas.md#rule)). The reference tree follows the reading chosen by [GEN-3](phaenomena/principia.md#rule), and by default does not propagate. The other reading is an alternative tree that differs from the reference only in the `DEPS` column. The shared argument carries `Doubt=Yes` in both trees. Adjuncts (`obl`, `advmod`, `advcl`) are not propagated. |
| [CO-10](phaenomena/coordinatio.md#rule) | Conjuncts need not be of the same category. It is enough that they have the same function at the same level: adverb and noun (*recte atque ordine*), prepositional phrase and adverb (*ex animo ac uere*), adverb and clause (*nunc et dum nocte premuntur*), noun and clause (*consanguinitate et quod…*). Each conjunct keeps its category and its dependents (`case`, `mark`), and the second is `conj` of the first (CO-1). A preposition used without a complement after a prepositional phrase (*in urbe et extra*) is an adverb ([PRE-4](phaenomena/praepositiones.md#rule)), `conj` of the noun. Two words juxtaposed at different levels (*ibi tum*, *multi ciues boni*), on the other hand, are not coordinated: each depends on its own head. |

### [Verbless clauses](phaenomena/sine-verbo.md#rule)

| Rule | Statement |
|---|---|
| [SV-1](phaenomena/sine-verbo.md#rule) | A clause with no verb and no copula is analysed as if *sum* were written. The head is chosen by rule [COP-1](phaenomena/copula.md#rule). The predicate is the head, whatever its form: nominative, genitive, dative, ablative, prepositional phrase or adverb (*hic Suebiae finis*: *hic* head, *finis* `nsubj`). No empty node is added. |
| [SV-2](phaenomena/sine-verbo.md#rule) | If the missing verb is a full verb, the ellipsis rule applies (ELL-1). The verb may be written in a neighbouring member, or only suggested by the sense: *Petrus autem ad eam* ("went"). |
| [SV-3](phaenomena/sine-verbo.md#rule) | A verbless clause made of a single phrase is the root of its sentence, with its dependents. This covers titles, addresses, dates and exclamations (*o tempora*). |

### [Verb ellipsis](phaenomena/ellipsis.md#rule)

| Rule | Statement |
|---|---|
| [ELL-1](phaenomena/ellipsis.md#rule) | When a full verb is missing, one remnant is promoted to head. Take the first one available in this order: `nsubj` > `obj` > `obl:arg` > `obl` > `advmod` > `ccomp` / `xcomp` / `advcl` > others. At equal rank, take the leftmost. The other remnants depend on the promoted one as `orphan`. The promoted remnant takes the relation the verb would have had (`conj`, `advcl`, root…). |
| [ELL-2](phaenomena/ellipsis.md#rule) | The order of the members decides the structure, not where the verb is. In *partem tributorum Sarmatae, partem Quadi… imponunt*, the verb is written only in the second member. The first, verbless member is then the head of the coordination. The member that contains the verb depends on it as `conj`. |
| [ELL-3](phaenomena/ellipsis.md#rule) | ELL-1 also applies outside coordination: in answers, in isolated sentences, and in clauses of manner (*sicut…*, *ut…*). The one exception is degree comparison with a single second term (*melior quam reditus*): it is not an ellipsis, see [CMP-2](phaenomena/comparatio.md#rule). |
| [ELL-4](phaenomena/ellipsis.md#rule) | If the missing verb is *sum*, the verbless-clause rule applies ([SV-1](phaenomena/sine-verbo.md#rule)), not ELL-1. |
| [ELL-5](phaenomena/ellipsis.md#rule) | Genitive of a god's name without a head noun (*ad Dianae*, *a Vestae*, "to the temple of"): *aedem* is not restored ([GEN-7](phaenomena/principia.md#rule)). The genitive heads the phrase and keeps `Case=Gen`. It takes the relation the missing noun would have (`obl:lmod` for a place, [LT-1](phaenomena/loca-tempora.md#rule)), and the preposition is its `case`. |

### [Governed ablative, genitive and dative](phaenomena/obliqui.md#rule)

| Rule | Statement |
|---|---|
| [OBQ-1](phaenomena/obliqui.md#rule) | Only the accusative object is `obj`. A complement that the verb requires in another case is `obl:arg`: |
| [OBQ-2](phaenomena/obliqui.md#rule) | The dative recipient of three-place verbs (*do*, *dico*, *mitto*, *promitto*, *ostendo*, *affero*) is `obl:arg`. It stays so when the verb is used as a support verb (*magnum nobis attulit dolorem*, *spem alicui dare*): the dative is the verb's third argument, not a free dative. `iobj` is not used for Latin. |
| [OBQ-3](phaenomena/obliqui.md#rule) | A free dative (interest, ethical, judgement) is `obl`. The possessive dative with *sum* is the predicate ([COP-1](phaenomena/copula.md#rule)), unless a subject complement or a place is present: it is then `obl` of that predicate (*mihi domus Romae est*: *Romae* is the head, *mihi* `obl`). |
| [OBQ-4](phaenomena/obliqui.md#rule) | The complement that a two-place adjective requires is also `obl:arg`: *dignus*, *plenus*, *cupidus*, *similis*, *carus*, *aptus*, *memor*, *peritus*. The genitive of quantity (*satis pecuniae*) is `nmod`. |
| [OBQ-5](phaenomena/obliqui.md#rule) | The price or value is `obl:arg` of verbs meaning to cost, to be worth or to value (*magni aestimo*, *magno constat*, *minimo ualet*): the verb requires it. It is `obl` of verbs of buying, selling and hiring (*emo*, *uendo*, *ueneo*, *loco*, *conduco*: *uendo decem denariis*, *magno emit*), which are complete in meaning without it. |
| [OBQ-6](phaenomena/obliqui.md#rule) | A prepositional phrase required by the verb is `obl:arg`, by the same test as OBQ-1. This covers the associative *cum* of verbs that need two participants (*coire cum*, *coniurare cum*, *communicare aliquid cum aliquo*), the *ab* of verbs of difference (*differre ab*, *dissentire ab*, *abhorrere ab*), and the other constructions that Lewis & Short or Latin-VALLEX give the verb (*pertinere ad*, *temperare a*). It also holds for a required figurative place (*pertinere ad*). A literal place, even when required, stays `obl:lmod` ([LT-5](phaenomena/loca-tempora.md#rule)). |
| [OBQ-7](phaenomena/obliqui.md#rule) | The accusative of an intransitive verb used transitively is `obj`. This covers the internal object, of the same root or meaning as the verb (*turbas turbare*, *fraudem frausus sit*, *uitam uiuere*), and the extended use of an intransitive verb (*flere aliquem*). The accusative of duration falls under [LT-2](phaenomena/loca-tempora.md#rule), and the adverbial neuter under [DA-9](phaenomena/accusatiuus-duplex.md#rule). |

### [Participles](phaenomena/participium.md#rule)

| Rule | Statement |
|---|---|
| [PTC-1](phaenomena/participium.md#rule) | An attributive participle restricts or characterizes its noun independently of the time of the main action (*possidens paelex*, *res gestae*, *tela fabricata*). It depends on the noun as `acl`. A `VERB` participle is never `amod`; a lexicalized `ADJ` participle (PTC-5) is `amod`, like an adjective (*uir doctus*). |
| [PTC-2](phaenomena/participium.md#rule) | A predicative (appositive) participle states the condition or action of its referent during the action of the main verb (*terribilem picea tectus caligine uultum*, *comminatus eiecit*, *quae hinc modo flens abiit*). It depends on the main verb as `advcl:pred`, whether or not the noun is expressed. |
| [PTC-3](phaenomena/participium.md#rule) | A dominant participle carries the main content of the group and cannot be removed without changing what is said (*ab urbe condita*, *post Christum natum*, *occisus dictator*). It heads the group, and the noun is its subject: `nsubj:pass` if the participle is passive (*ab urbe condita*), `nsubj` if it is active or deponent (*post Christum natum*), as in the ablative absolute ([ABS-2](phaenomena/ablativus-absolutus.md#rule)). The group takes the relation the noun would have: `obl` under a preposition, `nsubj` as subject. |
| [PTC-4](phaenomena/participium.md#rule) | A substantivized participle takes the relation of its function (`obj`, `nsubj`…). For its category and lemma, see [SUB-1](phaenomena/substantiuum.md#rule). |
| [PTC-5](phaenomena/participium.md#rule) | Participles are `VERB`, with the verb's lemma. The exception is a lexicalized participle that the seven formal tests of [LD-4](lemmatisatio/subordinata.md#4-regles) classify as `ADJ` ([LJ-5](lemmatisatio/adiectiua.md)). It is then `ADJ`, under its own lemma. In the comparative or superlative (*doctior*), or coordinated with an adjective (*doctus et prudens*), a participle with an adjective entry in the Vocabularium is `ADJ`. Otherwise, only the participle-adjectives that are `ADJ` by default in the closed list drawn from LASLA are (*doctus*, *notus*, *tacitus*, *apertus*, *paratus*, *sapiens*, *patiens*…): see the [full list](lemmatisatio/subordinata.md#7-liste-fermee-des-participes-adjectifs) (277 `ADJ` by default out of 617). A substantivized participle falls under [SUB-1](phaenomena/substantiuum.md#rule) (PTC-4). |

### [Relative clauses](phaenomena/relativa.md#rule)

| Rule | Statement |
|---|---|
| [REL-1](phaenomena/relativa.md#rule) | A relative clause with an antecedent depends on it as `acl:relcl`. A correlative demonstrative (*is qui*, *id quod*) counts as an antecedent. Exception: the relative clause of purpose (REL-2). |
| [REL-2](phaenomena/relativa.md#rule) | A relative clause without an antecedent (an "autonomous" relative) takes the relation of its function in the sentence, with the subtype `:relcl`: |
| [REL-3](phaenomena/relativa.md#rule) | The relative pronoun, determiner or adverb keeps its function inside the relative clause (*quae* `obj` of *agitaui*). The relative pronoun is `PRON`. The relative determiner (*quae res*, *quo die*) is `DET` `det` ([DET-3](phaenomena/determinans.md#rule)). |
| [REL-4](phaenomena/relativa.md#rule) | A connective relative starts a sentence of the edition (*Quae cum ita sint…*, *Quibus rebus cognitis…*). Its clause is the root of that sentence, and the relative keeps its function. After a semicolon or a colon the edition does not cut the sentence ([EX-7](phaenomena/extra.md#rule)): the clause of the connective relative then attaches to the preceding main clause, like a second main clause ([CO-5](phaenomena/coordinatio.md#rule)), as `conj` if the relative stands for *et is* or *sed is*, as `parataxis` if it stands for *is enim*. |
| [REL-5](phaenomena/relativa.md#rule) | An indirect question (*nescio quid dicas*) is `ccomp` of the verb that governs it, `csubj` if it is the subject, and `csubj:pass` after a passive verb ([INT-5](phaenomena/interrogatio.md#rule)). It is `acl` if it complements a noun (*quaestio utrum*: [CN-1](phaenomena/complementa.md#rule)). It is not a relative clause. |

### [Completive *ut* and *ne* clauses](phaenomena/ut-completiva.md#rule)

| Rule | Statement |
|---|---|
| [UT-1](phaenomena/ut-completiva.md#rule) | A clause in *ut*, *ne*, *ut non* or *quominus* with the subjunctive is `ccomp` of the verb whose argument it is, or `csubj` if it is the subject, and `csubj:pass` if it is the subject of a passive verb (*imperatum est ut*, *persuasum est ut*). *ut* / *ne* is `SCONJ` `mark`. If a pronoun announces it (*id ago ut…*), it depends on that pronoun as `acl` ([QQ-3](phaenomena/quod-quin.md#rule)). This applies to verbs of: |
| [UT-2](phaenomena/ut-completiva.md#rule) | An adverbial purpose or result clause is `advcl`. No verb requires it (*uenit ut uideret*; *tanta uis fuit ut…*). |
| [UT-3](phaenomena/ut-completiva.md#rule) | An *ut* clause that complements a noun (*spes ut…*, *consilium ne…*) is `acl`. |
| [UT-4](phaenomena/ut-completiva.md#rule) | *fore ut* and *futurum esse ut* + subjunctive, standing in for the future infinitive: *fore* or *futurum* (lemma *sum*, `AUX`) is the head, like existential *sum* ([COP-2](phaenomena/copula.md#rule)), and the *ut* clause is its `csubj` ([IMP-1](phaenomena/impersonalia.md#rule)). *esse* is `aux` of *futurum* ([COP-3](phaenomena/copula.md#rule)). The whole takes the relation of the infinitive clause: `ccomp` of *spero*, *puto* ([ACI-1](phaenomena/accusativus-cum-infinitivo.md#rule)). |

### [Predicative adjectives](phaenomena/praedicatiuum.md#rule)

| Rule | Statement |
|---|---|
| [PRD-1](phaenomena/praedicatiuum.md#rule) | An adjective, noun or quantifier used as a (free) secondary predicate states the condition of its referent during the action of the main verb. It depends on that verb as `advcl:pred`: *laetus uenit*, *nudus asto*, *abeunt securi domum*, *quaestorem consul ornaram*, *quos omnes uicit*. It never depends on the noun. |
| [PRD-2](phaenomena/praedicatiuum.md#rule) | The complement of a copular verb other than *sum* (*fio*, *uideor*, *maneo*, *euado*, *nascor*, *appellor*, *dicor*) is obligatory. It depends on the verb as `xcomp`. |
| [PRD-3](phaenomena/praedicatiuum.md#rule) | The object complement is `xcomp` ([OC-1](phaenomena/complementum-obiecti.md#rule)). |

### [Adjectives and participles used as nouns](phaenomena/substantiuum.md#rule)

| Rule | Statement |
|---|---|
| [SUB-1](phaenomena/substantiuum.md#rule) | An adjective or participle used as a noun is `NOUN`, under the noun's lemma, if the Vocabularium has a noun entry for that sense ([LS-6](lemmatisatio/substantiua.md)). An entry drawn from a bare Lewis & Short cross-reference is enough (*mălum, i, v. malus*). Examples: *malum*, *bonum*, *fera*, *iussum*, *mandatum*, *natus* "son", *amicus*, *uicinus*, *superi*. |
| [SUB-2](phaenomena/substantiuum.md#rule) | Otherwise it keeps the category (`ADJ`, `VERB` or `DET`) and the lemma of the adjective or verb. It takes the relation of its function (`nsubj`, `obj`, `obl`…): *fortes fortuna adiuuat*, *miseri*, *omnia*. |
| [SUB-3](phaenomena/substantiuum.md#rule) | Substantival plurals of the quantifiers of [DET-1](phaenomena/determinans.md#rule) are `DET`, under the lemma of the singular, even when Lewis & Short or the Vocabularium gives them a noun entry (an exception to SUB-1 and to [LS-3](lemmatisatio/substantiua.md)): *omnes*, *omnia* ⇒ *omnis*; *cuncti*, *cuncta* ⇒ *cunctus*; *multi*, *multa* ⇒ *multus*; *pauci*, *pauca* ⇒ *paucus*; *ceteri*, *cetera* ⇒ *ceterus*; *reliqui* ⇒ *reliquus*; *plerique* ⇒ *plerusque*; *nonnulli* ⇒ *nonnullus*. They are never `NOUN`. Homographs with an unrelated sense keep their own entry: *multa* "fine" (`NOUN`), *ceterum* "besides", a `CCONJ` coordinator ([PAR-1](phaenomena/particulae.md#rule)). |

### [Possessive genitive: *eius*, *illius*](phaenomena/possessiuus.md#rule)

| Rule | Statement |
|---|---|
| [POS-1](phaenomena/possessiuus.md#rule) | A genitive of *is*, *ille*, *hic*, *ipse* or *idem* that complements a noun and refers to the possessor, not to the thing itself, is `nmod`, even when its form matches the noun's (*patris eius* “of his father”): *pater eius*, *in synagoga eorum*, *patrimonium illius*. Its category stays `DET`, by [DET-1](phaenomena/determinans.md#rule). |
| [POS-2](phaenomena/possessiuus.md#rule) | An attributive possessive (*meus*, *tuus*, *suus*, *noster*, *uester*) is `DET` `det` of its noun. As a predicate, it heads the clause, even when it agrees with the subject ([DET-5](phaenomena/determinans.md#rule)): *liber meus est*: *meus* is the head, *liber* `nsubj`. |
| [POS-3](phaenomena/possessiuus.md#rule) | A genitive demonstrative that refers to the same thing as a genitive noun (*huius rei*, *eius belli* “of that war”) is `det`. Test: put the noun in the nominative. If the pronoun becomes *is*, *hic*… (*ea res*), it is `det`; if it stays genitive (*pater eius*), it is `nmod` (POS-1). |
| [POS-4](phaenomena/possessiuus.md#rule) | A possessive standing alone (*suos*, *meis*: "his people", "my people") keeps its lemma (*suus*, *meus*) and its category (`DET`). It takes the relation of its function. |

### [Agent complement](phaenomena/agens.md#rule)

| Rule | Statement |
|---|---|
| [AG-1](phaenomena/agens.md#rule) | An *a/ab* + ablative complement of a passive verb or of a gerundive (*a te faciendum*) is `obl:agent` if it names the entity that would be the subject of the active verb (*a me factum*, *a Caesare uictus*). *a/ab* is `case`. |
| [AG-2](phaenomena/agens.md#rule) | The dative of agent is `obl:agent`, with the gerundive (*mihi faciendum est*) and with the perfect passive (*mihi consilium captum est*). |
| [AG-3](phaenomena/agens.md#rule) | The bare ablative of a thing that acts, whether cause or means, is `obl`, even under a passive: *uentis agitata*, *iugo premitur*, *fame interierunt*. |
| [AG-4](phaenomena/agens.md#rule) | Origin after *natus*, *ortus* or *genitus* (*Ioue natus*, *ab Hercule ortus*) is `obl`. Separation in *a/ab* under a passive (*a Sarmatis separatur*) is `obl` or `obl:lmod` ([LT-1](phaenomena/loca-tempora.md#rule)). |
| [AG-5](phaenomena/agens.md#rule) | *per* + accusative of a person, naming the intermediary through whom the action is done, is `obl`, never `obl:agent`, even under a passive (*per exploratores Caesar certior factus est*, *quod dictum est a Domino per prophetam*). This also holds when the *per* phrase names the party responsible for the action (*factae per Caesarem*). *per* is `case`. |

### [Comparison: *quam* and the ablative of comparison](phaenomena/comparatio.md#rule)

| Rule | Statement |
|---|---|
| [CMP-1](phaenomena/comparatio.md#rule) | *quam* introducing the second term of a comparison is `SCONJ` `mark`. It depends on the second term of the comparison. So does *atque* / *ac* after *alius*, *aliter*, *idem*, *aeque*, *par*, *similis*, *contra*, *perinde*, *proinde*, *pariter* and *secus*. |
| [CMP-2](phaenomena/comparatio.md#rule) | A verbless second term is `obl:cmp`, whether it is a nominal (noun, pronoun, substantivized adjective) or a prepositional phrase: *melior quam reditus*, *plus quam semel*. It keeps the case it would have in the clause, and its own dependents stay attached to it. There is no `orphan`. |
| [CMP-3](phaenomena/comparatio.md#rule) | A second term that contains a verb (finite, infinitive or participle) is `advcl:cmp`: *maior quam putabam*. So is a verbless second term that keeps two constituents, each of which would depend on the verb: *plus Caesar equitibus quam Pompeius peditibus ualebat*. It is `advcl:cmp`, with the remnant promoted by the order of [ELL-1](phaenomena/ellipsis.md#rule) and the others as `orphan`. |
| [CMP-4](phaenomena/comparatio.md#rule) | The ablative of comparison (*bove latior*, *luce clarius*) is `obl:cmp` of the comparative. |
| [CMP-5](phaenomena/comparatio.md#rule) | The second term attaches to the word that carries the degree or the comparison: |
| [CMP-6](phaenomena/comparatio.md#rule) | The measure of difference (*multo maior*, *paulo ante*, *eo magis*) is `obl` of the comparative, not `obl:cmp`. It is a neuter in the ablative, not an adverb: *multo*, *tanto* and *quanto* are `DET` (*multus*, *tantus*, *quantus*, [DET-1](phaenomena/determinans.md#rule)), *paulo*, *aliquanto* and *nimio* `ADJ` (*paulus*, *aliquantus*, *nimius*), *nihilo* `NOUN` (*nihilum*), just as *eo* and *quo* are forms of *is* and *qui* ([COR-7](phaenomena/correlatiuae.md#rule)). It can also depend on *malo* and *praesto* (*multo malo*, *multo praestat*). But *longe* and the fixed accusative *multum*, *aliquantum*, *paulum* are adverbs, `ADV` `advmod` (*longe melior*, *multum maior*, [LA-3](lemmatisatio/aduerbia.md#regles)). |
| [CMP-7](phaenomena/comparatio.md#rule) | *quam* that introduces no second term is `ADV` `advmod` of the word it grades: *quam* + superlative (*quam maximas copias*, *quam primum*, *quam celerrime*), like exclamatory *quam* ([INT-9](phaenomena/interrogatio.md#rule)). *quamuis* and *quamlibet* "however … you like" before an adjective or adverb (*quamuis multi*) are also `ADV` `advmod` when they cannot be replaced by *quamquam* "although"; otherwise they are subordinators ([CIR-2](phaenomena/circumstantiales.md#rule)). *mirum quam*, *mirum quantum*, *sane quam*, *admodum quam* "extremely" are `fixed` ([FIX-2](phaenomena/fixed.md#rule)) and `advmod` of the graded word. |

### [Object complement](phaenomena/complementum-obiecti.md#rule)

| Rule | Statement |
|---|---|
| [OC-1](phaenomena/complementum-obiecti.md#rule) | With verbs meaning make, render, elect, appoint, consider, regard as or call, the object is `obj`. The second accusative, which states what the object is or becomes, is `xcomp` of the verb. This covers *facio*, *efficio*, *reddo*, *creo*, *declaro*, *eligo*, *puto*, *existimo*, *duco*, *iudico*, *habeo*, *appello*, *uoco*, *nomino*, *dico*, *praesto* and *praebeo*. Examples: *consulem eum creant*, *te felicem puto*, *irritum facitis praeceptum*. |
| [OC-2](phaenomena/complementum-obiecti.md#rule) | The object complement is never `advcl:pred`, not even with *reddo*, *praesto* and *habeo*. |
| [OC-3](phaenomena/complementum-obiecti.md#rule) | In the passive, the former object is `nsubj:pass` and the complement is `xcomp` (*consul creatur*, *dicitur deus optimus*). |
| [OC-4](phaenomena/complementum-obiecti.md#rule) | With verbs of opinion: |
| [OC-5](phaenomena/complementum-obiecti.md#rule) | A complement introduced by *pro* or *tamquam* (*pro hoste habere*) is still `xcomp`, with *pro* as its `case`. |
| [OC-6](phaenomena/complementum-obiecti.md#rule) | An object complement that is not in the accusative is also `xcomp` of the verb: predicative dative (*laudi ducere*, *uitio dare*, *ludibrio habere*, *odio habere*), genitive (*aliquid sui iuris facere*) or adverb (*tepide habere*, *ita habere*). The dative of the person (*mihi*, *tibi*) keeps its relation (`obl:arg` or `obl`, [OBQ-2](phaenomena/obliqui.md#rule), [OBQ-3](phaenomena/obliqui.md#rule)). |
| [OC-7](phaenomena/complementum-obiecti.md#rule) | *se habere* "to be in such a state, to behave" + manner adverb (*bene se habet*, *res sic se habet*, *parce ac duriter se habere*) is not an object complement: the adverb is `advmod` of the verb, even though it is required, and *se* is `obj` ([IMP-7](phaenomena/impersonalia.md#rule)). OC-6 applies only when the adverb qualifies an object other than the subject (*aliquem tepide habere* "to treat coldly"). |

### [Place and time](phaenomena/loca-tempora.md#rule)

| Rule | Statement |
|---|---|
| [LT-1](phaenomena/loca-tempora.md#rule) | A place expression in the literal sense is `obl:lmod`, with or without a preposition: |
| [LT-2](phaenomena/loca-tempora.md#rule) | A time expression is `obl:tmod`, with or without a preposition: point in time (*eo die*, *hieme*, *in tempore*), duration (*tres annos*, *per triennium*), time within which (*paucis diebus*). Age is a duration: *annos uiginti natus*, *annos* `obl:tmod` of *natus*. |
| [LT-3](phaenomena/loca-tempora.md#rule) | Place adverbs (*ibi*, *hic*, *illuc*, *inde*, *ubi*) are `advmod:lmod`. Time adverbs are `advmod:tmod`: any adverb that places the action in time, measures its duration or gives its frequency, in the positive as in the comparative (*tum*, *nunc*, *iam*, *mox*, *postea*, *antea*, *prius*, *ante*, *post*, *deinde*, *olim*, *hodie*, *semper*, *cotidie*, *saepe*, *diu*, *diutius*, *saepius*). *primum*, *primo* "firstly", which mark an order, remain `advmod` ([NUM-4](phaenomena/numeri.md#rule)). |
| [LT-4](phaenomena/loca-tempora.md#rule) | A figurative place (*in eo errore*; *ex eo* meaning "as a result") is `obl`, with `LocFig=Yes` in MISC. If the verb requires it (*pertinere ad*), it is `obl:arg` ([OBQ-6](phaenomena/obliqui.md#rule)), with the same feature. |
| [LT-5](phaenomena/loca-tempora.md#rule) | These subtypes also apply when the place is required by the verb (*eo Romam*, *habito Romae*, *uenio ex urbe*, *duo milia passuum abest*) or by an adjective of dimension (*fossa pedes decem lata*: *pedes* `obl:lmod` of *lata*). The measure of a difference with a comparative stays `obl` (*pede altior*, *paulo ante*: [CMP-6](phaenomena/comparatio.md#rule)). Direction is never `obj`, even without a preposition, except after a compound verb of motion or *peto* (LT-7). |
| [LT-6](phaenomena/loca-tempora.md#rule) | A place or time that is the predicate of *sum* heads the clause ([COP-1](phaenomena/copula.md#rule)). It therefore has no `obl` relation. |
| [LT-7](phaenomena/loca-tempora.md#rule) | A compound verb of motion whose preverb governs the accusative of the place without a preposition (*adeo*, *aggredior*, *circumeo*, *exeo*, *ineo*, *ingredior*, *obeo*, *praetereo*, *subeo*, *transeo*, *transgredior*) takes that accusative as its object, `obj`: *domum adire*, *flumen transire*, *limen exire*. The accusative indeed becomes the subject of the passive (*flumen transitur*). The same holds for *peto* "to make for", which is transitive: *Romam petiit*, *caelum petunt*. If the verb also has a moved object (*milites flumen traducit*), apply [DA-3](phaenomena/accusatiuus-duplex.md#rule). |

### [Uses of cases and constructions](phaenomena/usus.md#rule)

| Rule | Statement |
|---|---|
| [US-1](phaenomena/usus.md#rule) | Optional layer. The MISC key `Usus` records the use of a constituent when neither the UD relation nor the case recovers it. A corpus may leave it out; if it fills it, it follows US-1 to US-5. The value goes on the head of the constituent: the noun or pronoun of a noun phrase, the governed noun of a prepositional phrase (*in urbem*: on *urbem*), the adverb, the predicate for voice (US-5). Never on a function word (`case`, `det`, `amod`, `mark`). If two values fit equally well (cause or reason: *odio*), none is given. |
| [US-2](phaenomena/usus.md#rule) | The value comes from the closed list below. It names the function, not the case: the case is read from `Case`, the preposition from the head's `case`. *Romam*, *in urbem* and *huc* are all `Usus=Dir`; *gladio* and *per exploratores* are `Usus=Instr` ([AG-5](phaenomena/agens.md#rule)). |
| [US-3](phaenomena/usus.md#rule) | Nothing is recorded where the tree already says it: subject, object (`obj`), agent (`obl:agent`), standard of comparison (`obl:cmp`), ablative absolute (`advcl:abs`), address (`vocative`), clause. Two exceptions: the internal object, which is `obj` but which the tree does not distinguish from the object (`Usus=Int`, [OBQ-7](phaenomena/obliqui.md#rule)); and a genitive, dative or ablative predicate, head of the clause with *sum* or `xcomp` ([OC-6](phaenomena/complementum-obiecti.md#rule)), which gets its value (*hoc regis est*: `Usus=Poss`). The relations allowed are thus `obl`, its subtypes `obl:arg`, `obl:lmod`, `obl:tmod`, `nmod`, `advmod`, `advmod:lmod`, `advmod:tmod`, `root`, `xcomp`, `obj` for `Int` only, any clausal relation for a predicate that heads its clause with *sum* (*dico hoc regis esse*: *regis* `ccomp`, `Usus=Poss`), and, for a word that takes over another's function, `conj`, `appos`, `orphan`, `dislocated`. |
| [US-4](phaenomena/usus.md#rule) | The value agrees with the rest of the annotation. A place value (`Loc`, `Dir`, `Src`, `Path`, `ExtL`) is never on an `obl:tmod` or `advmod:tmod`, nor a time value (`Temp`, `Dur`, `Intra`) on an `obl:lmod` or `advmod:lmod`. Without a preposition, the case of the noun must be one of those the list allows for the value (`Resp`: accusative, ablative or genitive; `Benef`: dative). |
| [US-5](phaenomena/usus.md#rule) | Voice. A passive verb (`Voice=Pass`) whose subject has no external agent gets `Usus=Decaus` if no agent is conceivable (*Gallia est omnis diuisa in partes tres*) and `Usus=Autocaus` if the subject takes an active part in the process (*lauor*, *uertor*, *togam induitur*, [DA-8](phaenomena/accusatiuus-duplex.md#rule)). The true passive, which allows an agent, gets nothing. |
| [US-6](phaenomena/usus.md#rule) | Values fixed by form. In the following configurations the value is imposed. `scripts/usus.py` fills them in, and the verifier rejects any other value there: |

### [Determiners and pronouns: *hic*, *ille*, *is*, *omnis*](phaenomena/determinans.md#rule)

| Rule | Statement |
|---|---|
| [DET-1](phaenomena/determinans.md#rule) | For lexemes that can stand alone or go with a noun, the category depends on the lemma, not on the use: they are `DET` in both uses. Only the words of DET-3 are exceptions (*quis*, *qui*, *aliquis*, *quispiam*, *quidam*, *quisque*, *unusquisque*, *quilibet*, *quiuis*, *ecquis*, *numquis*): the other interrogatives, relatives and indefinites of the list (*uter*, *qualis*, *quantus*, *quot*, *quicumque*) follow DET-1. These lexemes are: |
| [DET-2](phaenomena/determinans.md#rule) | Pronouns that only stand alone are `PRON`: *ego*, *tu*, *nos*, *uos*, *sui*, *quisquam* / *quicquam* (its determiner is *ullus*), *nemo*, *nihil*. |
| [DET-3](phaenomena/determinans.md#rule) | The interrogative, the relative and the *qu-* indefinites: *quis*, *qui*, *aliquis*, *quispiam*, *quidam*, *quisque*, *unusquisque*, *quilibet* and *quiuis*, along with the interrogative indefinites *ecquis* (*ecqui*) and *numquis* ([INT-3](phaenomena/interrogatio.md#rule)), which keep their lemma. The list is closed. The paradigm of these words contrasts an independent form with a determiner form: *quis* / *qui* (*uir*), *quid* / *quod* (*facinus*), *aliquis* / *aliqui*, *aliquid* / *aliquod*, *quippiam* / *quodpiam*, *quiddam* / *quoddam*, *quidque* / *quodque*, *quidlibet* / *quodlibet*, *quiduis* / *quoduis*. They are annotated as follows: |
| [DET-4](phaenomena/determinans.md#rule) | *unus* is `NUM` (`NumType=Card`), and `nummod` with a noun, whatever its sense ("one", "alone"). |
| [DET-5](phaenomena/determinans.md#rule) | Relations: |

### [Reported speech](phaenomena/oratio.md#rule)

| Rule | Statement |
|---|---|
| [OR-1](phaenomena/oratio.md#rule) | Direct speech depends on the verb of saying as `ccomp:reported`, wherever the verb stands: before the speech, after it, or inserted in it. The verb may be *inquam*, *aio*, *dico*, *respondeo*, *clamo*, *exclamo*, *for*, *interrogo*, and so on. The head of the speech is the predicate of its first clause. If the speech has no verb, the head is the remnant promoted by [ELL-1](phaenomena/ellipsis.md#rule). Examples: *Ante hos sex menses male, ait, dixisti mihi* (*dixisti* is `ccomp:reported` of *ait*); *Melibeus ait: «Tu… habebis?»*. |
| [OR-2](phaenomena/oratio.md#rule) | With a passive or impersonal verb of saying (*dictum est*, *scriptum est*, *legitur*, *dicitur*), direct speech is `csubj:reported`. |
| [OR-3](phaenomena/oratio.md#rule) | The verb of saying and the first sentence of the speech form a single tree, even when a colon separates them. Later sentences of the speech are separate trees, each with its own root. A new inserted verb (*inquit*) in one of them governs that sentence in turn, by OR-1. In the first sentence, clauses after the first attach to it by [CO-1 and CO-5](phaenomena/coordinatio.md#rule). |
| [OR-4](phaenomena/oratio.md#rule) | A verb of opinion, request or perception used as a parenthesis depends on the predicate of the clause as `parataxis:reporting`. This covers *credo*, *opinor*, *puto*, *quaeso*, *precor*, *obsecro*, *oro*, *spero*, *scio* and *uideo* when they govern no clause: *parce, precor*; *Perlege, deprecor, Fortuitorum Remedia*. |
| [OR-5](phaenomena/oratio.md#rule) | A word that announces the speech (*hoc*, *haec*, *sic*, *ita*) keeps its own relation: `obj` for *hoc*, `advmod` for *sic*. The speech remains `ccomp:reported` of the verb (*sic hoc respondit: «…»*). |
| [OR-6](phaenomena/oratio.md#rule) | Indirect speech: |
| [OR-7](phaenomena/oratio.md#rule) | A quotation used as a noun (*hoc ipsum «honeste, sapienter, iuste»*) takes the relation of its function (`nsubj`, `obj`, `nmod`). *hoc* is its `det`. Its internal structure is kept. |

### [Adverbial clauses](phaenomena/circumstantiales.md#rule)

| Rule | Statement |
|---|---|
| [CIR-1](phaenomena/circumstantiales.md#rule) | An adverbial clause depends on the predicate it modifies as `advcl`, with no semantic subtype. That predicate may belong to the main clause or to another subordinate clause. The subordinator is `SCONJ` and depends on its own clause's predicate as `mark`. The only subtypes are those of other pages: `advcl:cmp` ([CMP-3](phaenomena/comparatio.md#rule)), `advcl:abs` ([ABS-1](phaenomena/ablativus-absolutus.md#rule)), `advcl:pred` ([PRD-1](phaenomena/praedicatiuum.md#rule)) and `advcl:relcl` ([REL-2](phaenomena/relativa.md#rule)). |
| [CIR-2](phaenomena/circumstantiales.md#rule) | The following are `SCONJ`: |
| [CIR-3](phaenomena/circumstantiales.md#rule) | In the sense of place, *ubi*, *unde*, *quo* and *qua* are relative adverbs, not subordinators. They are `ADV`, with the relation `advmod:lmod` inside their own clause. Their clause is `acl:relcl` of the antecedent (*locus ubi…*), or `advcl:relcl` if there is none. Interrogative *ubi* (*ubi me recondam*) falls under REL-5. In the sense of time ("when", "as soon as"), *ubi* falls under CIR-2. |
| [CIR-4](phaenomena/circumstantiales.md#rule) | The position of the clause changes nothing. Before, after or inside the main clause, it depends on the same predicate. A correlative in the main clause depends on the main predicate, and the subordinate clause does not attach to it. These correlatives are *tum*, *ita*, *sic*, *eo* (the adverb "for that reason", not the ablative of *is*), *ideo*, *idcirco*, *propterea* and *tamen*. They are `advmod`, or `advmod:tmod` for *tum*. In *tum demum*, *demum* is `advmod:emph` of *tum* ([FOC-1](phaenomena/focus.md#rule)). |
| [CIR-5](phaenomena/circumstantiales.md#rule) | Compound subordinators: |
| [CIR-6](phaenomena/circumstantiales.md#rule) | A verbless subordinate clause (*si quis*, *si forte*, *quamquam fessus*, *etsi iratus*, *nemo nisi Petrus*) is headed by the remnant promoted by [ELL-1](phaenomena/ellipsis.md#rule). That remnant is `advcl`, and the subordinator is its `mark`. *nisi* "except" after a negation or a question (*non… nisi*, *nemo nisi*, *nihil nisi*) falls under this rule. It is `advcl`, not `advcl:cmp`, because it is not a comparison of degree. |
| [CIR-7](phaenomena/circumstantiales.md#rule) | *quamquam*, *etsi* or *tametsi* at the start of an independent sentence, meaning "and yet" (*quamquam quid loquor?*), stays `SCONJ` `mark`. Its clause is the root. |
| [CIR-8](phaenomena/circumstantiales.md#rule) | Two coordinated subordinate clauses: the second depends on the first as `conj` ([CO-1](phaenomena/coordinatio.md#rule)). Each keeps its own subordinator (*siue… siue*, *si… sin*). A subordinator that is not repeated attaches only to the first conjunct. |

### [Questions](phaenomena/interrogatio.md#rule)

| Rule | Statement |
|---|---|
| [INT-1](phaenomena/interrogatio.md#rule) | A direct question has no structure of its own. Its root is the predicate, as in a declarative sentence. An interrogative pronoun or determiner (*quis*, *quid*, *qui*, *uter*, *qualis*, *quantus*, *quot*) keeps its function in the sentence: `nsubj`, `obj`, `obl`, `det`, `nmod`… An interrogative adverb is `ADV`: |
| [INT-2](phaenomena/interrogatio.md#rule) | The enclitic *-ne* is a token separate from its host, within a multiword token (*potesne* → *potes* + *ne*), like *-que* ([CO-3](phaenomena/coordinatio.md#rule)). Its lemma is *ne*, it is `PART`, and it depends on the predicate of its clause, not on its host. It is `discourse` in a direct question and `mark` in an indirect question (INT-5). |
| [INT-3](phaenomena/interrogatio.md#rule) | The question particles *num*, *nonne*, *numquid*, *ecquid*, *utrum*, *utrumne* ("one particle", Pinkster I, § 6.20) and *an* are `PART`. Only *an* linking two members is a coordinator, `CCONJ` (INT-4). They depend on the predicate of the clause they question: |
| [INT-4](phaenomena/interrogatio.md#rule) | In an alternative question (*utrum… an…*, *-ne… an…*, *… an…*), the second member is `conj` of the first ([CO-1](phaenomena/coordinatio.md#rule)), and *an* is its coordinator, `CCONJ` `cc`. The same holds for *an* "or" between two terms outside a question (*duobus an tribus mensibus*). *utrum* or *-ne* in the first member stays `discourse` or `mark` of that member. *an* is the particle `PART` `discourse` (or `mark`) only when it opens a simple question, with no first member in the same sentence (*an amas?*). |
| [INT-5](phaenomena/interrogatio.md#rule) | An indirect question is `ccomp` of the verb that governs it. It is `csubj` when it is the subject (*incertum est utrum…*), and `csubj:pass` after a passive verb (*quaeritur utrum…*). |
| [INT-6](phaenomena/interrogatio.md#rule) | Interrogative *si* (*quaero si*, *exspecto si*, *uide si*) and the non-enclitic *ne* of "pseudo-questions" (*uide ne*) are `SCONJ` `mark`, as elsewhere. Only the relation of their clause changes: `ccomp`, not `advcl`. |
| [INT-7](phaenomena/interrogatio.md#rule) | Some expressions are used as indefinites: *nescio quis*, *nescio quid*, *nescio qui* + noun, *nescio quomodo*, *nescio an*. When such an expression is a constituent of another clause and has no verb of its own (*grande nescio quid parat*, *nescio qua dulcedine*), it is fixed. |
| [INT-8](phaenomena/interrogatio.md#rule) | A verbless question (*quid?*, *quid tum?*, *cur?*, *quo mihi fortunam?*) follows [SV-1](phaenomena/sine-verbo.md#rule) and [ELL-1](phaenomena/ellipsis.md#rule): the promoted remnant is the root. *quid?* on its own is a `PRON` root. |
| [INT-9](phaenomena/interrogatio.md#rule) | An exclamation (*quam magnus!*, *ut…!*, *qualis artifex pereo!*) is treated like a direct question. Exclamatory *quam* and *ut* are `ADV` `advmod` of the word they modify, and *qualis* keeps its function. |
| [INT-10](phaenomena/interrogatio.md#rule) | Proleptic accusative ("pseudo-object"): an accusative of the main verb that is at the same time the subject of the object clause (*nosti Marcellum quam tardus sit*) is `obj` of the main verb. The clause stays `ccomp` ([INT-5](phaenomena/interrogatio.md#rule), [UT-1](phaenomena/ut-completiva.md#rule)), and no subject is restored in it ([GEN-7](phaenomena/principia.md#rule)). |

### [Negation](phaenomena/negatio.md#rule)

| Rule | Statement |
|---|---|
| [NEG-1](phaenomena/negatio.md#rule) | *non*, *haud* and the adverb *nē* (prohibitive, and the first part of *ne… quidem*) are `PART`, with the feature `Polarity=Neg`. They depend on the word they negate as `advmod:neg`. |
| [NEG-2](phaenomena/negatio.md#rule) | Two kinds of negation are distinguished: |
| [NEG-3](phaenomena/negatio.md#rule) | Adverb *nē* and conjunction *nē* are two words with the same lemma *ne*: |
| [NEG-4](phaenomena/negatio.md#rule) | In *ne… quidem*, *ne* (`PART` `advmod:neg`) and *quidem* (`PART` `discourse`) both depend on the word they enclose, which is the word in focus (in *ne epistula quidem*, it is *epistula*). If that word is the predicate, they depend on the predicate. *ne quidem* written side by side, with no word between, is a fixed expression: *quidem* depends on *ne* as `fixed`, and *ne* depends on the word in focus as `advmod:neg` (adnotationes-latinae standard). |
| [NEG-5](phaenomena/negatio.md#rule) | *nec*, *neque*, *neue* and *neu* are `CCONJ` with `Polarity=Neg`, and are never split ([CO-3](phaenomena/coordinatio.md#rule)). As coordinators they are `cc` of the conjunct they introduce ([CO-2](phaenomena/coordinatio.md#rule)). In *nec… nec*, each *nec* is `cc` of its conjunct, the first included. *nec* meaning "not even" (= *ne… quidem*), with no conjunct, is `advmod:neg` of the word it puts in focus. |
| [NEG-6](phaenomena/negatio.md#rule) | Negative words keep their category and function, with the feature `PronType=Neg`: |
| [NEG-7](phaenomena/negatio.md#rule) | A negation can stand alone when the rest of the clause is understood: *an non?*, *si non*, *uel non*, *non ego*. As the only remnant, the negator is promoted: it takes the relation of the missing clause (`conj`, `advcl`…). If other constituents remain (*non ego*), the promoted remnant is chosen by the order of [ELL-1](phaenomena/ellipsis.md#rule) (*ego*), and the negator depends on it as `orphan`, like the other remnants. *necne* falls under [INT-4](phaenomena/interrogatio.md#rule). |
| [NEG-8](phaenomena/negatio.md#rule) | When a clause has several negators (*non nihil*, *nemo non*, *non nescio*, *neque… non*), each one gets its own analysis under NEG-1 to NEG-6. None are merged, even when the meaning is positive. |
| [NEG-9](phaenomena/negatio.md#rule) | Three further cases: |
| [NEG-10](phaenomena/negatio.md#rule) | *minus* used as a mild negation (*minus probari* "not to be approved") remains the adverb *minus* (lemma *parum*, `ADV`), `advmod` of the word it modifies, without `Polarity=Neg`: only the negators of NEG-1 (*non*, *haud*, adverbial *ne*) and *nec* "not even" (NEG-5) are `advmod:neg`. In *si minus* "otherwise", *minus* is the promoted remnant (NEG-7): `advcl`, with *si* as `mark`. *quominus* falls under [UT-1](phaenomena/ut-completiva.md#rule). |

### [Particles and connectives](phaenomena/particulae.md#rule)

| Rule | Statement |
|---|---|
| [PAR-1](phaenomena/particulae.md#rule) | Coordinators keep their analysis when they link two sentences: *et*, *-que*, *atque*, *ac*, *nec*, *neque*, *aut*, *uel*, *sed*, *at*, *ast*, *atqui*, *uerum* and *ceterum* ("but", "for the rest"). They are `CCONJ` and depend as `cc` on the predicate of the clause they introduce ([CO-2](phaenomena/coordinatio.md#rule)). At the start of a sentence, that predicate is the root. |
| [PAR-2](phaenomena/particulae.md#rule) | Connectives and interactional particles are `PART` and depend as `discourse` (PAR-3): *nam*, *namque*, *enim*, *etenim*, *autem*, *igitur*, *itaque*, *ergo*, *quippe*, *nempe*, *quidem*, *equidem*, and connective *uero*. They are never `cc` or `advmod`. *uerum* "but" is a coordinator (PAR-1). Three words also have another use: |
| [PAR-3](phaenomena/particulae.md#rule) | A sentence connective depends on the predicate of the sentence it links to the previous one, that is, the main predicate. This holds even when it is written in second position inside an initial subordinate clause or inside a constituent (*cum autem uenisset*, *si enim*, *in eo autem*). Other placements: |
| [PAR-4](phaenomena/particulae.md#rule) | Linking adverbs are `ADV` `advmod` of the predicate: *tamen*, *contra*, *nihilominus*, *porro*, *praeterea*, *proinde*, *item*, *itidem*, *ideo*, *idcirco*, *propterea*, *ita*, *sic*. So are adverbs of attitude: *certe*, *profecto*, *sane*, *scilicet* "naturally", *uidelicet*, *fortasse*, *forsitan*, *immo*. Adverbs of time and place follow [LT-3](phaenomena/loca-tempora.md#rule) (*tum*, *deinde*, *postea*: `advmod:tmod`). |
| [PAR-5](phaenomena/particulae.md#rule) | A restatement introduced by *id est*, *hoc est*, *scilicet*, *uidelicet* or *nempe* ("that is", "namely") depends on what it restates: as `appos` if it is nominal, as `parataxis` if it is a clause. The marker depends on the restatement: |
| [PAR-6](phaenomena/particulae.md#rule) | When a sentence has several particles (*sed tamen*, *at enim*, *et quidem*), each gets its own analysis, and all depend on the same predicate. In *nam et*, *et* "also" is not a connective but an emphasizing particle: it is `ADV` `advmod:emph` of the word in its scope ([FOC-1](phaenomena/focus.md#rule)). They do not depend on one another. |
| [PAR-7](phaenomena/particulae.md#rule) | Particles (`PART`). An invariable word that is neither a preposition (`ADP`), nor a coordinator (`CCONJ`), nor a subordinator (`SCONJ`), nor an interjection (`INTJ`) is `PART` if it is not part of the content of its clause: it has a fixed place (first, second, or right after its scope), it never hosts an enclitic (*-ne*, *-que*), it never forms an answer on its own, and it can be neither negated nor questioned. Otherwise it is `ADV` (*tamen*, *contra*, *ideo*, *certe*, *profecto*, *etiam*, *solum*). This rule adds no word beyond the closed lists of the pages, which are, for the whole standard: |

### [Prepositions](phaenomena/praepositiones.md#rule)

| Rule | Statement |
|---|---|
| [PRE-1](phaenomena/praepositiones.md#rule) | A preposition is `ADP`, with the feature `AdpType=Prep`. It depends as `case` on the head of the phrase it governs: the noun, pronoun or nominalised word, never an adjective or determiner in that phrase. The head carries the relation of the phrase. |
| [PRE-2](phaenomena/praepositiones.md#rule) | A postposition gets the same analysis, with `AdpType=Post`: *tenus* (*Tauro tenus*), *uersus* (*Romam uersus*). A preposition placed after its complement keeps `Prep` (*quem contra*, *his de rebus*). |
| [PRE-3](phaenomena/praepositiones.md#rule) | *causa*, *gratia* and *fine* / *fini* ("for the sake of", "as far as") with a genitive remain `NOUN`. They take the relation of the phrase, usually `obl`, and the genitive depends on them as `nmod`: *honoris causa*, *huius rei gratia*. |
| [PRE-4](phaenomena/praepositiones.md#rule) | The same word can be a preposition or an adverb: *ante*, *post*, *contra*, *circa*, *circum*, *prope*, *iuxta*, *supra*, *infra*, *intra*, *extra*, *ultra*, *citra*, *coram*, *pone*, *subter*, *super*, *propter*, *praeter*, *secundum*, *usque*, *clam*, *palam*. Use decides. If it governs a case form, it is `ADP` `case`. Otherwise it is `ADV`, with the adverb relations: |
| [PRE-5](phaenomena/praepositiones.md#rule) | *usque* before a preposition (*usque ad mortem*, *usque in finem*) is `ADV` `advmod` of the noun governed by that preposition. Before a noun without a preposition (*usque Romam*), it falls under PRE-4 and is `ADP` `case`. For *usque quaque*, *usquequo* and *adusque*, see the page on fixed expressions. |
| [PRE-6](phaenomena/praepositiones.md#rule) | A preposition before an adverb (*ex inde*, *de repente*, *a foris*, *in perpetuum*, *de improuiso*) depends on that word as `case`. The word keeps its category, and the phrase takes the word's relation (`advmod`, `advmod:lmod`, or `obl` for a nominalised adjective). Adverbs written as one word (*abhinc*, *deinde*, *interea*, *postea*, *quamobrem*) are not split. |
| [PRE-7](phaenomena/praepositiones.md#rule) | A preposition governing an infinitive or a clause (*inter ualere et aegrotare*, *praeter quod*, *pro eo quod*) depends on the infinitive or pronoun as `case`. The phrase is `obl`, or `advcl` if its head is a finite verb. |
| [PRE-8](phaenomena/praepositiones.md#rule) | When two coordinated prepositions govern a single noun (*ante et post brumam*), the first is `case` of the noun, the second is `conj` of the first, and the conjunction is `cc` of the second. A preposition that is not repeated before coordinated nouns (*in urbe et agris*) depends only on the first conjunct ([CO-4](phaenomena/coordinatio.md#rule)). |

### [The noun phrase](phaenomena/nomen.md#rule)

| Rule | Statement |
|---|---|
| [NOM-1](phaenomena/nomen.md#rule) | Every nominal dependent of a noun is `nmod`, with no subtype, whatever its meaning. This covers: |
| [NOM-2](phaenomena/nomen.md#rule) | In a partitive phrase, the quantity word is the head: *multi militum*, *pars exercitus*, *nihil noui*, *quis nostrum*, *unus ex illis*, *duo milia passuum*, *satis pecuniae* ([OBQ-4](phaenomena/obliqui.md#rule)). The genitive, or the phrase with *ex* / *de*, is `nmod` of that word, and that word carries the relation of the phrase. After a superlative or an adjective (*fortissimi omnium*, *primus omnium*), the partitive genitive is `obl` of the adjective. |
| [NOM-3](phaenomena/nomen.md#rule) | Two nouns in the same case that refer to the same entity, with no conjunction or copula, form an apposition: *urbs Roma*, *Tarquinius rex*, *flumen Rhenus*, *Petrus apostolus*, *dominus Iesus*. The first is the head, and the second depends on it as `appos`, whatever the order of common and proper noun. |
| [NOM-4](phaenomena/nomen.md#rule) | Exceptions to NOM-3: |
| [NOM-5](phaenomena/nomen.md#rule) | A noun agreeing with an expressed personal pronoun (*nos consules*, *ego Lemiso*, *uos philosophi*) follows the same choice: |
| [NOM-6](phaenomena/nomen.md#rule) | An adverb that modifies a noun, a quantifier or a number in a noun phrase (*non ita multi*, *circiter mille*, *paene omnes*, *sane pauci*) depends as `advmod` on the word it modifies: *multi*, *mille* ([PRE-4](phaenomena/praepositiones.md#rule)), *omnes*, *pauci*. An adjective is `amod`, a participle `acl` ([PTC-1](phaenomena/participium.md#rule)). |
| [NOM-7](phaenomena/nomen.md#rule) | A clausal apposition is a noun phrase that comments on the whole preceding clause (*rem non difficilem*, *id quod*). It depends on that clause's predicate as `appos`. An autonomous relative clause in this role falls under [REL-2](phaenomena/relativa.md#rule). |
| [NOM-8](phaenomena/nomen.md#rule) | *partim* is `ADV`, `advmod` of the predicate of each member (*partim in pompa, partim in acie*). Followed by a partitive genitive of which it names a part (*eorum partim … uoluerunt*), it heads the phrase ([NOM-2](phaenomena/nomen.md#rule)) and takes the relation of its function (`nsubj`). The genitive is its `nmod`. |

### [Vocatives and interjections](phaenomena/uocatiuus.md#rule)

| Rule | Statement |
|---|---|
| [VOC-1](phaenomena/uocatiuus.md#rule) | A noun (or pronoun, or nominalised adjective) used in address depends as `vocative` on the predicate of the clause it is addressed in. This holds wherever it stands: at the start, inserted, or at the end. |
| [VOC-2](phaenomena/uocatiuus.md#rule) | A noun used in address has `Case=Voc`, even when its form is the same as the nominative (*patres conscripti*, *stulti*). Its dependents have their usual relations: *mea*, *bone* as `amod` or `det`, *adulescentum* as `nmod`. |
| [VOC-3](phaenomena/uocatiuus.md#rule) | Interjections are `INTJ`: *o*, *heu*, *eheu*, *heus*, *eho*, *ecce*, *en*, *em*, *uae*, *pro*, *ehem*, *euge*, *eia*, *ei*, and the oaths *hercle*, *mehercule*, *pol*, *edepol*, *ecastor*. |
| [VOC-4](phaenomena/uocatiuus.md#rule) | *ecce* and *en* + nominative or accusative (*ecce homo*, *en Priamus*, *ecce me*) form a verbless sentence ([SV-1](phaenomena/sine-verbo.md#rule)). The noun is the root, and *ecce* depends on it as `discourse`. In *ecce tibi Sebosus!*, *tibi* is not what *ecce* points at but an ethical dative: it is `obl` of the noun, or of the verb if there is one ([OBQ-3](phaenomena/obliqui.md#rule)). The accusative of exclamation (*me miserum!*) is likewise the root. |
| [VOC-5](phaenomena/uocatiuus.md#rule) | *uae*, *ei*, *heu* + dative (*uae uictis*, *ei mihi*): the interjection is the root, and the dative depends on it as `obl`. If the sentence has a verb, the interjection stays `discourse` of the verb and the dative is `obl` of the verb. |
| [VOC-6](phaenomena/uocatiuus.md#rule) | Verbs used as interjections or formulas: |

### [Numbers](phaenomena/numeri.md#rule)

| Rule | Statement |
|---|---|
| [NUM-1](phaenomena/numeri.md#rule) | Cardinals (*unus* to *nongenti*, singular *mille*) are `NUM`, with the feature `NumType=Card`. With a noun, they depend on it as `nummod`. Used alone, they take the relation of their function (`nsubj`, `obj`, `obl`…). *unus* falls under [DET-4](phaenomena/determinans.md#rule). |
| [NUM-2](phaenomena/numeri.md#rule) | Plural *milia* is a number noun: `NUM` (`NumType=Card`), the head of its phrase. The multiplier depends on it as `nummod` (*duo milia*), and the counted thing, in the genitive, as `nmod` ([NOM-2](phaenomena/nomen.md#rule)): *duo milia passuum*. Singular *mille*, whether it agrees or is indeclinable, is `nummod` of the noun (*mille passus*). With a genitive (*mille passuum*), it is the head of its phrase, like *milia* (test 1), and the genitive is its `nmod`. |
| [NUM-3](phaenomena/numeri.md#rule) | A compound number written as several words is a unit: |
| [NUM-4](phaenomena/numeri.md#rule) | Ordinals (*primus*, *secundus*… *millesimus*) are `ADJ`, with the feature `NumType=Ord`. They depend on the noun as `amod`, or take their function when used alone ([SUB-2](phaenomena/substantiuum.md#rule)): in *ad sextum dicendum*, *sextum* is `obl`. |
| [NUM-5](phaenomena/numeri.md#rule) | A Roman numeral is `NUM`, with `NumForm=Roman` and its value in MISC (`NumValue=10`): |
| [NUM-6](phaenomena/numeri.md#rule) | Distributives (*singuli*, *bini*, *terni*) are `ADJ` with `NumType=Dist`, and `amod` of the noun. Multiplicative adverbs (*semel*, *bis*, *ter*, *quater*, *decies*, *millies*) are `ADV` with `NumType=Mult`, and `advmod` of the verb or of the number they multiply (*bis mille*). |
| [NUM-7](phaenomena/numeri.md#rule) | A number inside a measure keeps its own rule, and the measure takes the relation given by the relevant page: |

### [Proper names and abbreviations](phaenomena/nomina.md#rule)

| Rule | Statement |
|---|---|
| [NP-1](phaenomena/nomina.md#rule) | A proper name made of several proper nouns in the same case, with no internal syntactic structure, is headed by its first word. The following words depend on it as `flat:name`, and all are `PROPN`. This covers: |
| [NP-2](phaenomena/nomina.md#rule) | A genitive element expressing descent or belonging (*Dantes Alagherii*, *Hannibal Gisgonis*, *Caecilia Metelli*) is not a part of the name in the same case. It is `nmod` of the name ([NOM-1](phaenomena/nomen.md#rule)). *filius*, *filia*, *uxor* in *Marcus Marci filius* are `appos` of the name ([NOM-3](phaenomena/nomen.md#rule)), and the genitive is `nmod` of *filius*. |
| [NP-3](phaenomena/nomina.md#rule) | A proper name with internal structure keeps that structure, with `PROPN` on its proper-noun words: *Forum Iulii* (*Iulii* `nmod`), *Aquae Sextiae* (*Sextiae* `amod`, `ADJ`), *Sanctus Petrus* (*Sanctus* `amod`). |
| [NP-4](phaenomena/nomina.md#rule) | A common noun joined to a proper name (*Pontio Pilato praesidi*, *Andrea clerico*, *rex Ptolemaeus*) falls under apposition ([NOM-3](phaenomena/nomen.md#rule)). Two people named in a row, with or without a conjunction (*Castorem Pollucemque*), are coordinated: `conj` ([CO-1](phaenomena/coordinatio.md#rule)). |
| [NP-5](phaenomena/nomina.md#rule) | An abbreviated word (*M.*, *C.*, *Cn.*, *Kal.*, *Id.*, *Non.*, *a. d.*, *cos.*, *cap.*, *S.P.Q.R.*) keeps its written form in FORM, full stop included. It receives the lemma, category and features of the full word, plus `Abbr=Yes`, and the relation that word would receive. A multiword initialism written as one token (*S.P.Q.R.*) is a single `PROPN` token, not split. |
| [NP-6](phaenomena/nomina.md#rule) | Dates: |

### [Impersonal verbs and the reflexive](phaenomena/impersonalia.md#rule)

| Rule | Statement |
|---|---|
| [IMP-1](phaenomena/impersonalia.md#rule) | The clause that goes with an impersonal verb is its subject: `csubj`. This covers an infinitive clause (with or without an accusative), a clause with *ut*, *quod* or *ne*, and a subjunctive without a subordinator. |
| [IMP-2](phaenomena/impersonalia.md#rule) | The accusative with *oportet* + infinitive (*te oportet ire*) is the subject of the infinitive (`nsubj` of *ire*), which is `csubj` of *oportet*. The dative with *licet*, *libet*, *placet*, *expedit* (*licet mihi*) is `obl:arg` of the impersonal verb ([OBQ-1](phaenomena/obliqui.md#rule)). When the infinitive is *esse* with a predicate (*licet mihi esse beato*), the predicate heads the `csubj` clause and *esse* is its `cop` ([COP-1](phaenomena/copula.md#rule)). |
| [IMP-3](phaenomena/impersonalia.md#rule) | Verbs of feeling (*pudet*, *piget*, *paenitet*, *taedet*, *miseret*): |
| [IMP-4](phaenomena/impersonalia.md#rule) | *interest* and *refert*: the person concerned, in the genitive (*aratoris interest*), or the possessive in the feminine ablative (*mea*, *tua*, *sua*), is `obl:arg`; the possessive stays `DET`. The thing that matters is `csubj` (a clause) or `nsubj` (a neuter pronoun). |
| [IMP-5](phaenomena/impersonalia.md#rule) | Impersonal passive (*pugnatum est*, *itur*, *uentum est*, *mihi persuasum est*, *dictum est*): the participle is the head, *est* is `aux:pass`, and there is no subject. A clause depending on the verb (*dictum est quod…*, *persuasum est ut…*) is `csubj:pass`. A dative required by the verb is `obl:arg` ([OBQ-1](phaenomena/obliqui.md#rule): *mihi persuasum est*). The dative of agent is `obl:agent` ([AG-2](phaenomena/agens.md#rule): *mihi deliberatum est*), and a free dative `obl` ([OBQ-3](phaenomena/obliqui.md#rule)). |
| [IMP-6](phaenomena/impersonalia.md#rule) | Weather verbs (*pluit*, *tonat*, *ningit*, *lucescit*, *uesperascit*) normally have no subject. A noun in the nominative, if there is one, is `nsubj` (*pluit nimbus*, *dies illucescit*); what falls is `obj` in the accusative (*sanguinem pluit*) and `obl` in the ablative (*imbri lapidauit*). An expletive subject is never added, and the relation `expl` is not used in Latin. |
| [IMP-7](phaenomena/impersonalia.md#rule) | The reflexive *sui* / *sibi* / *se* is `PRON`, with `Reflex=Yes`. It always takes the relation of its function: |
| [IMP-8](phaenomena/impersonalia.md#rule) | Impersonal *est* ("it is possible, it is allowed, it is the case that") + infinitive or clause (*scire est*, *est ut*): *est* is the head (`AUX`, [COP-2](phaenomena/copula.md#rule)), and the infinitive or clause is its `csubj` (IMP-1). Impersonal *habet* (*bene habet* "that's good") is `VERB` with no subject. In Late Latin, *habet* "there is" (and *facit*) takes an accusative: it is `obj`, unless it is an extent of space or time (`obl:lmod`, `obl:tmod`, [LT-1, LT-2](phaenomena/loca-tempora.md#rule)). |

### [The double accusative](phaenomena/accusatiuus-duplex.md#rule)

| Rule | Statement |
|---|---|
| [DA-1](phaenomena/accusatiuus-duplex.md#rule) | With verbs of teaching and asking (*doceo*, *edoceo*, *dedoceo*, *rogo*, *interrogo*, *perrogo*, *consulo*, *percontor*, *oro*, *posco*, *reposco*, *exposco*, *flagito*, *postulo*, *celo*), the person in the accusative is `obj`: it is the accusative that becomes subject in the passive (*doceor*, *rogatus sum*). The thing taught, asked for or concealed is `obl:arg`, whether it is a noun (*sapientiam*, *modium tritici*) or a neuter pronoun (*quicquam*, *hoc*, *id*). If the person is not in the accusative, whether absent (*artem docet*) or in a prepositional phrase (*nummos ab eo poscit*: *eo* `obl:arg`, [OBQ-6](phaenomena/obliqui.md#rule)), the thing is the verb's only accusative: it is `obj` ([OBQ-1](phaenomena/obliqui.md#rule)), and `nsubj:pass` in the passive (*consulatus petitur*). |
| [DA-2](phaenomena/accusatiuus-duplex.md#rule) | With *moneo*, *admoneo*, *hortor*, *cogo* and a neuter pronoun or adjective (*hoc te moneo*, *id te cogit*, *pauca te hortor*), the person is `obj` and the neuter is `obl:arg`, as in DA-1. Without the person, the neuter is `obj`. |
| [DA-3](phaenomena/accusatiuus-duplex.md#rule) | With compounds of *trans*, *circum*, *praeter* (*traduco*, *traicio*, *transporto*, *circumduco*, *transmitto*), the thing moved is `obj`, and the place crossed or gone round is `obl:lmod` ([LT-1](phaenomena/loca-tempora.md#rule), [LT-5](phaenomena/loca-tempora.md#rule)): *milites flumen traducit*. |
| [DA-4](phaenomena/accusatiuus-duplex.md#rule) | In the passive, the former object is `nsubj:pass`, and the retained accusative keeps its relation (`obl:arg` or `obl:lmod`): *rogatus sententiam*, *Rhenum traducti*. |
| [DA-5](phaenomena/accusatiuus-duplex.md#rule) | The thing can be a clause: an indirect question (*rogo te quid facias*) or an *ut* clause (*rogo te ut uenias*). It is then `ccomp` ([INT-5](phaenomena/interrogatio.md#rule), [UT-1](phaenomena/ut-completiva.md#rule)), and the person stays `obj`. |
| [DA-6](phaenomena/accusatiuus-duplex.md#rule) | It is not a double accusative when the second accusative is the object complement (*eum consulem creant*, *me miserum facis*). That falls under [OC-1](phaenomena/complementum-obiecti.md#rule) (`xcomp`), and both accusatives become nominatives in the passive. |
| [DA-7](phaenomena/accusatiuus-duplex.md#rule) | The accusative of respect, naming the body part or aspect concerned, is `obl` of the verb or adjective it specifies, even with a passive participle: *tremit artus*, *os umerosque deo similis*, *nuda pedem*. It is not an object. |
| [DA-8](phaenomena/accusatiuus-duplex.md#rule) | With a verb of dressing in the autocausative passive (*induor*, *exuor*, *cingor*, *accingor*, *amicior*), the accusative of the garment is `obj`: *indutus togam*, *galeam induitur*. The subject stays `nsubj:pass` ([MOD-5](phaenomena/modus.md#rule)). |
| [DA-9](phaenomena/accusatiuus-duplex.md#rule) | A neuter accusative used as a manner or quantity adjunct ("adverbial accusative"): |

### [*quod* and *quin* complement clauses](phaenomena/quod-quin.md#rule)

| Rule | Statement |
|---|---|
| [QQ-1](phaenomena/quod-quin.md#rule) | A clause with *quod*, *quia* or *quoniam* that is the object of the verb is `ccomp`, and its subordinator is `SCONJ` `mark`. This covers: |
| [QQ-2](phaenomena/quod-quin.md#rule) | A *quod* clause that is the subject is `csubj`: *accedit quod*, *fit quod*, *bene accidit quod*, *apparet quod*, *constat quod*. After a passive verb (*dicitur quod*, *non dicitur quod*), it is `csubj:pass`. |
| [QQ-3](phaenomena/quod-quin.md#rule) | A *quod* clause that develops a preparatory pronoun or a noun of fact (*hoc… quod*, *illud… quod*, *ex eo quod*, *in hoc quod*, *ea res quod*) depends on that pronoun or noun as `acl`. The pronoun keeps its function: `nsubj`, `obj`, `obl`… The same holds for an *ut* or *ne* clause or an infinitive clause that develops a preparatory pronoun (*hoc utile est, ut…*, *id ago ut…*, *illud scio, te errare*): it depends on the pronoun as `acl`, not on the verb as `ccomp` or `csubj` ([UT-1](phaenomena/ut-completiva.md#rule), [ACI-1](phaenomena/accusativus-cum-infinitivo.md#rule)). |
| [QQ-4](phaenomena/quod-quin.md#rule) | Causal *quod* ("because") is `advcl` ([CIR-1](phaenomena/circumstantiales.md#rule)), including after *damno* and *condemno* (*damnatus est quod…*). *quod* of respect at the start of a sentence ("as to the fact that") is also `advcl` of the main predicate, when that predicate has no slot for the clause (*quod scribis…, mihi mens integra est*). In *quod ad me attinet* "as far as I am concerned" (and with *pertinet*), *quod* is not a subordinator: it is the relative (`PRON`, lemma *qui*), `nsubj` of *attinet*, and the clause is a free relative, `advcl:relcl` ([REL-2](phaenomena/relativa.md#rule)). The same holds for *quae ad… attinent* and *quantum ad… attinet*. *quod* at the start of a sentence with no main clause (*quod nihil… praedicatur*, a heading or thesis) makes its clause the root. |
| [QQ-5](phaenomena/quod-quin.md#rule) | *quin*: |
| [QQ-6](phaenomena/quod-quin.md#rule) | Relative or conjunction *quod*? If *quod* has a function in its clause (subject, object), it is the relative pronoun ([REL-3](phaenomena/relativa.md#rule)). Otherwise it is the conjunction `SCONJ`. |

### [Correlatives and comparatives of manner](phaenomena/correlatiuae.md#rule)

| Rule | Statement |
|---|---|
| [COR-1](phaenomena/correlatiuae.md#rule) | A clause of manner or comparison introduced by *ut*, *sicut*, *sicuti*, *uelut*, *ueluti*, *tamquam*, *quasi*, *quemadmodum*, *ceu* or *prout* is `advcl:cmp` of the predicate it modifies. The subordinator is `SCONJ` and depends on the predicate of its clause as `mark`. The predicate it modifies can also be a predicative noun or adjective (*perfecti sicut pater*). |
| [COR-2](phaenomena/correlatiuae.md#rule) | A verbless comparative of manner (*sicut oues*, *uelut umbra*, *tamquam hostis*, *ut consul*) follows [ELL-3](phaenomena/ellipsis.md#rule). The promoted remnant is `advcl:cmp`, and the subordinator is its `mark`. It is not `obl:cmp`: only one-term comparison of degree ([CMP-2](phaenomena/comparatio.md#rule)) uses that relation. |
| [COR-3](phaenomena/correlatiuae.md#rule) | A correlative of manner in the main clause (*ita*, *sic*, *item*, *proinde*, *perinde*, *eodem modo*) depends on the main predicate as `advmod` (or `obl` if it is nominal). The subordinate clause also depends on that predicate, not on the correlative ([CIR-4](phaenomena/circumstantiales.md#rule)). This holds whether the subordinate clause comes first (*sicut… sic*) or second (*ita… ut*). |
| [COR-4](phaenomena/correlatiuae.md#rule) | Comparison of equality (*tam… quam*, *aeque… ac*, *non minus… quam*): *tam* is `advmod` of the word it grades. The clause or term introduced by *quam* depends on that same word ([CMP-5](phaenomena/comparatio.md#rule)). It is `advcl:cmp` if it contains a verb, and `obl:cmp` if it is a single term ([CMP-2](phaenomena/comparatio.md#rule), [CMP-3](phaenomena/comparatio.md#rule)). |
| [COR-5](phaenomena/correlatiuae.md#rule) | *tam… quam* "both… and", with no graded word and between two terms with the same function (*tam de casis quam de rebus*, *tam clerici quam laici*), is a coordination ([CO-6](phaenomena/coordinatio.md#rule)). The second term is `conj` of the first. *tam* and *quam* are `CCONJ`, each `cc` of the term it introduces. |
| [COR-6](phaenomena/correlatiuae.md#rule) | *tantus… quantus*, *talis… qualis*, *tot… quot*, *totiens… quotiens*: the clause of *quantus*, *qualis*, *quot* or *quotiens* is comparative. It is `advcl:cmp` of the correlative, which carries the degree or quality ([CMP-5](phaenomena/comparatio.md#rule)). The relative keeps its function in its clause ([REL-3](phaenomena/relativa.md#rule)). The correlative keeps its own: `det` of a noun, subject complement, `obj`… *tantus*, *talis*, *quantus* and *qualis* are `DET` ([DET-1](phaenomena/determinans.md#rule)). Without a correlative (*qualis erat*, *quantum potest*), the clause of *quantus*, *qualis* or *quot* is `advcl:cmp` of the predicate it modifies. *quotiens* without *totiens* is a temporal subordinator, "whenever": `SCONJ` `mark`, clause `advcl` ([CIR-2](phaenomena/circumstantiales.md#rule)). |
| [COR-7](phaenomena/correlatiuae.md#rule) | Proportional comparison (*quo… eo*, *quanto… tanto*): *quo* and *quanto* are the measure of difference in their clause, as `obl` ([CMP-6](phaenomena/comparatio.md#rule)). Their clause is `advcl:cmp` of the main predicate. *eo* (ablative of *is*, `DET`) and *tanto* are `obl` of the comparative in the main clause. |
| [COR-8](phaenomena/correlatiuae.md#rule) | A consecutive clause announced by a correlative (*ita… ut*, *tam… ut*, *tantus… ut*, *adeo… ut*, *talis… ut*) is not comparative. It is `advcl` of the main predicate ([UT-2](phaenomena/ut-completiva.md#rule)); the correlative stays `advmod`, `amod` or `det`. |
| [COR-9](phaenomena/correlatiuae.md#rule) | *quasi*, *tamquam* or *uelut* meaning "so to speak" or "about", with no comparison that can be reconstructed (*quasi quidam*, *quasi decem*), are `ADV` `advmod` of the word they modify. |

### [Dislocation, parenthesis, punctuation and root](phaenomena/extra.md#rule)

| Rule | Statement |
|---|---|
| [EX-1](phaenomena/extra.md#rule) | A theme is a noun phrase placed first, with no marked function in the clause that follows and often resumed by a pronoun (*cancer ater, is olet*; hanging nominative). It is `dislocated` of the predicate of that clause, with no subtype. The resumptive pronoun keeps its function (*is* `nsubj`). |
| [EX-2](phaenomena/extra.md#rule) | A fronted constituent that carries a preposition or a case marking it as a complement (*de forma*, *ceterum de…*) is not a theme. It is `obl` of the main predicate. A clause in *quod ad… attinet* or *pertinet* is not `dislocated` either: it is a relative clause, `advcl:relcl` of the main predicate ([QQ-4](phaenomena/quod-quin.md#rule)). |
| [EX-3](phaenomena/extra.md#rule) | A preposed relative clause resumed by a word in the main clause is not `dislocated`: |
| [EX-4](phaenomena/extra.md#rule) | A tail is a detail added after the clause that refers to the same thing as one of its constituents (*hanc… sacram urnam Veneris*; *pretium recepi, argento soledos dece*). It is `appos` of that constituent ([NOM-3](phaenomena/nomen.md#rule)), even if that constituent is a pronoun. It is not `dislocated`. A tail introduced by *dico* ("I mean") has *dico* as its head, as `parataxis`. |
| [EX-5](phaenomena/extra.md#rule) | A parenthesis is a sentence or clause inserted with no grammatical link (*balbi non sumus*, *nec quisquam alius affuit*). It is `parataxis` of the predicate of the host clause. Exceptions: |
| [EX-6](phaenomena/extra.md#rule) | Punctuation (adnotationes-latinae standard): each mark is `PUNCT`, with its form as lemma, attached as `punct`, and never has dependents. It attaches by the first of these cases that applies: |
| [EX-7](phaenomena/extra.md#rule) | Root: each sentence has a single root, the predicate of its main clause. If there are several coordinated main clauses, it is the first conjunct ([CO-1](phaenomena/coordinatio.md#rule)). A verbless sentence follows [SV-1](phaenomena/sine-verbo.md#rule) to [SV-3](phaenomena/sine-verbo.md#rule). A sentence is bounded by the edition's full stop, question mark and exclamation mark. Semicolons and colons do not split it ([OR-3](phaenomena/oratio.md#rule)). |
| [EX-8](phaenomena/extra.md#rule) | Lacunae and editorial signs (*[--]*, *†*, *\*\*\**, *+*, *< >*) are `PUNCT` `punct`, attached according to EX-6. A damaged word whose function cannot be determined is `X`, attached as `dep` to the predicate of its clause. This is the only use of `dep`. |
| [EX-9](phaenomena/extra.md#rule) | A scribal repetition or correction kept by the edition (dittography, false start): the abandoned form is `reparandum` of the form that replaces it. It keeps its category and has no other dependent. |

### [Fixed expressions and compound subordinators](phaenomena/fixed.md#rule)

| Rule | Statement |
|---|---|
| [FIX-1](phaenomena/fixed.md#rule) | `fixed` is used only for a sequence of adjacent words that fills the role of a single grammatical word (adverb, subordinator, preposition, connective, interjection) and whose parts cannot be inflected, modified or separated. The first word is the head: it takes the relation of the whole expression, and each following word depends on it directly as `fixed`, with no other dependents. Each word keeps its own category and lemma. The only exception to adjacency: *-cumque*, *-libet* and *-uis* separated from their pronoun ([ORD-5](phaenomena/ordo.md#rule)). |
| [FIX-2](phaenomena/fixed.md#rule) | Closed list of `fixed` expressions: |
| [FIX-3](phaenomena/fixed.md#rule) | Sequences with a part that inflects or can be modified are not `fixed`. They receive their ordinary analysis: |
| [FIX-4](phaenomena/fixed.md#rule) | *quod* before *si*, *nisi*, *ubi*, *cum*, *ut* or *utinam* at the start of a sentence (*quod si…*, *quod ubi…*) is a connective. It is `PART` (lemma *quod*) and depends on the main predicate as `discourse` ([PAR-3](phaenomena/particulae.md#rule)). It is neither a pronoun nor a subordinator, and it does not form a fixed expression with *si*. |
| [FIX-5](phaenomena/fixed.md#rule) | Charter formulas: |

### [The supine](phaenomena/supinum.md#rule)

| Rule | Statement |
|---|---|
| [SUP-1](phaenomena/supinum.md#rule) | The supine is `VERB`, with the feature `VerbForm=Sup` and a case: `Case=Acc` for *-um*, `Case=Abl` for *-u*. Its lemma is the verb's (*salutatum* → *saluto*). It is not a `NOUN`. |
| [SUP-2](phaenomena/supinum.md#rule) | The supine in *-um* after a verb of motion, or a verb implying motion (*eo*, *uenio*, *mitto*, *proficiscor*, *uoco*, *do*), is `advcl` of that verb: it is a purpose clause. It is not `obj`, `obl:lmod`, `ccomp` or `xcomp`. Its complements depend on it (*rogatum auxilium*: *auxilium* is `obj` of *rogatum*). |
| [SUP-3](phaenomena/supinum.md#rule) | The supine in *-u* that specifies an adjective or an evaluative expression (*facilis*, *difficilis*, *mirabilis*, *incredibilis*, *dignus*, *horribilis*, *optimus*, *fas*, *nefas*, *opus est*) is `advcl` of that adjective or predicate noun. It is neither `obl` nor `nmod`. |
| [SUP-4](phaenomena/supinum.md#rule) | Future passive infinitive (*urbem captum iri*, *se occisum iri*): *iri* is a `VERB` in the infinitive and heads the clause, taking the clause's relation (`ccomp` in an infinitive clause, [ACI-1](phaenomena/accusativus-cum-infinitivo.md#rule)). The supine depends on it as `advcl`, under SUP-2. The accusative noun (*urbem*) is the `obj` of the supine, not the subject of *iri*, which is impersonal. `aux` is not used: only *sum* is an auxiliary ([COP-3](phaenomena/copula.md#rule)). |
| [SUP-5](phaenomena/supinum.md#rule) | A form in *-um* or *-u* is a supine only in the uses of SUP-2 (*-um* after a verb of motion) and SUP-3 (*-u* with an expression of evaluation). Everywhere else it is the fourth-declension verbal noun, `NOUN` under its own lemma: with a determiner, an adjective or a preposition, in a noun function (subject, object, complement of a noun), or as a complement of a verb or of another adjective. Examples: *auditu* in *auditu percipere*, *maior natu*, *in conspectum*, *intellectu* "by the intellect". |

### [Focus adverbs](phaenomena/focus.md#rule)

| Rule | Statement |
|---|---|
| [FOC-1](phaenomena/focus.md#rule) | Emphasizing particles are `advmod:emph` and depend on the word that is their scope. This covers additive and scalar particles (*etiam*, *quoque*, *et* and *uel* "also, even", *adeo* "even, indeed"), exclusive particles (*solum*, *tantum*, *modo*, *tantummodo*, *solummodo*, *dumtaxat*) and particularizing particles (*saltem*, *demum*, *praesertim*, *imprimis*). If the scope is the whole clause, or the predicate itself, they depend on the predicate. |
| [FOC-2](phaenomena/focus.md#rule) | Categories: |
| [FOC-3](phaenomena/focus.md#rule) | Scope and position. The particle depends on the head of the constituent that is its scope, and its position shows which one. *quoque*, *solum*, *modo*, *demum*, *dumtaxat* and *adeo* follow their scope: they depend on the head of the constituent immediately before them. Exception: in *non solum* and *non modo*, *solum* and *modo* precede their scope (FOC-5). After *atque*, *ac* or *et*, *adeo* precedes its scope, the second conjunct, and depends on its head (*hoc consilio atque adeo hac amentia*). *etiam*, *et*, *uel*, *saltem*, *praesertim* and *imprimis* precede their scope: they depend on the head of the constituent immediately after them. *tantum*, *tantummodo* and *solummodo* have no fixed position: they depend on the head of whichever neighbouring constituent the meaning contrasts with others (*locum tantum… mutarat* "had changed only the place": *locum*; *tantummodo gloriae auidus* "greedy only for glory": *gloriae*). If the meaning does not decide, they depend on the constituent before them, as *solum* does, and at the start of a clause on the one after them. If the scope is a subordinate clause (*praesertim cum*, *saltem si*), the particle depends on the predicate of that clause. *etiam si* written as adjacent words is not covered: it is a compound subordinator ([CIR-5](phaenomena/circumstantiales.md#rule)). |
| [FOC-4](phaenomena/focus.md#rule) | The following are not emphasizing particles and keep their ordinary analysis: |
| [FOC-5](phaenomena/focus.md#rule) | *non solum… sed etiam* and *non modo… sed etiam*: *solum*, *modo* and *etiam* are `advmod:emph`, *non* is `advmod:neg`, and *sed* is `cc` ([CO-6](phaenomena/coordinatio.md#rule)). *solum* and *modo* depend on the head of the first term, which follows them, and *non* depends on *solum* or *modo*, the word it negates ([NEG-1](phaenomena/negatio.md#rule)). *etiam* and *sed* depend on the head of the second term (*non solum Romae sed etiam Athenis*: *solum* → *Romae*, *etiam* → *Athenis*). |

### [Lemmas and morphological features](phaenomena/lemmata.md#rule)

| Rule | Statement |
|---|---|
| [LEM-1](phaenomena/lemmata.md#rule) | Reference. The lemma is the spelling of an entry of the adnotationes-latinae Vocabularium ([LX-1](lemmatisatio/principia.md)), which gathers the headwords of Lewis & Short, then Gaffiot and Georges. It is written without quantities, in lower case except for proper names, with consonantal *v* and *j* as in Lewis & Short (*venio*, *jam*). The MISC column gives the entry identifier (`Lemme=`), the Lewis & Short entry (`LS=`) or failing that the Gaffiot one (`Gaffiot=`), and the LiLa *Lemma Bank* lemma (`LiLa=`). A word missing from the Vocabularium follows [LX-8](lemmatisatio/principia.md). |
| [LEM-2](phaenomena/lemmata.md#rule) | Verbs: |
| [LEM-3](phaenomena/lemmata.md#rule) | Nouns: |
| [LEM-4](phaenomena/lemmata.md#rule) | Adjectives, pronouns and determiners: |
| [LEM-5](phaenomena/lemmata.md#rule) | Normalised lemmas: |
| [LEM-6](phaenomena/lemmata.md#rule) | Splitting and special forms: |
| [LEM-7](phaenomena/lemmata.md#rule) | Features (FEATS). Only the following features are used, with these values: |
| [LEM-8](phaenomena/lemmata.md#rule) | Tense and aspect: |
| [LEM-9](phaenomena/lemmata.md#rule) | Deponents have `Voice=Pass` on every passive-form word, and `Voice=Act` on their present and future participles and their gerund. This follows the form, like the `p` code of the adnotationes-latinae standard. |

### [Noun and adjective complement clauses](phaenomena/complementa.md#rule)

| Rule | Statement |
|---|---|
| [CN-1](phaenomena/complementa.md#rule) | A clause that complements a noun is `acl` of that noun, whatever its type. This covers: |
| [CN-2](phaenomena/complementa.md#rule) | A clause that complements an adjective depends on it: |
| [CN-3](phaenomena/complementa.md#rule) | A relative clause without an antecedent that complements an adjective (*dignus qui imperet*, *indignos quos habeas*, *idoneus qui*) is `ccomp:relcl` of the adjective, following [REL-2](phaenomena/relativa.md#rule). The relative keeps its function inside the relative clause ([REL-3](phaenomena/relativa.md#rule)). |
| [CN-4](phaenomena/complementa.md#rule) | If the noun or adjective is the predicate of *sum* (expressed or not) and the clause is its subject, the clause is `csubj` of the predicate, not `acl` or `ccomp`. Examples: *tempus est abire*, *mos est*, *necesse est*, *opus est*, *facile est*, *utile est*, *aequum est*, *fas est*, and *mihi uiuere Christus est* ([IMP-1](phaenomena/impersonalia.md#rule), [COP-1](phaenomena/copula.md#rule)). If the predicate adjective has its own nominal subject (*paratus sum pugnare*), CN-2 applies again. |
| [CN-5](phaenomena/complementa.md#rule) | A clause that complements an adverb (*apte ad dicendum*, *satis ad uiuendum*) depends on it as `advcl`. A comparative clause falls under [COR-1](phaenomena/correlatiuae.md#rule). |

### [Wishes, injunctions and the middle voice](phaenomena/modus.md#rule)

| Rule | Statement |
|---|---|
| [MOD-1](phaenomena/modus.md#rule) | *utinam* is `ADV` and depends on the predicate of the wish clause as `advmod`. That clause is the root. *o si* + subjunctive of wish: *o* follows [VOC-3](phaenomena/uocatiuus.md#rule), *si* is `SCONJ` `mark` of the predicate, and the clause stays the root, like an independent clause introduced by a subordinator ([CIR-7](phaenomena/circumstantiales.md#rule)). |
| [MOD-2](phaenomena/modus.md#rule) | *age*, *agite*, *agedum* before an imperative or a hortatory subjunctive are `VERB` (lemma *ago*). They depend on the predicate of the order as `discourse`, not as `conj` or `parataxis`. *sis* ("if you please") and *sodes* used as politeness formulas are `ADV` `discourse`. *amabo*, *quaeso*, *obsecro* and *precor* fall under [OR-4](phaenomena/oratio.md#rule). |
| [MOD-3](phaenomena/modus.md#rule) | *fac*, *uide*, *caue*, *uelim*, *nolim*, *malim*, *uellem* + subjunctive with no subordinator (*fac uenias*, *uelim scribas*, *uide sis*): the subjunctive clause is `ccomp` of the verb of will ([NEG-9](phaenomena/negatio.md#rule) for *caue*). It is not a coordination. *noli* + infinitive falls under [ACI-2](phaenomena/accusativus-cum-infinitivo.md#rule). |
| [MOD-4](phaenomena/modus.md#rule) | The historical infinitive and the exclamatory infinitive clause (*me miserum esse!*) remain roots ([ACI-5](phaenomena/accusativus-cum-infinitivo.md#rule)). The verbless exclamatory accusative (*me miserum!*) follows [SV-3](phaenomena/sine-verbo.md#rule). |
| [MOD-5](phaenomena/modus.md#rule) | Middle voice and intransitivisation (*lauor*, *uertor*, *moueor*, *feror* "rush", *exerceor*, *delector*): the verb keeps `Voice=Pass`, and its subject is `nsubj:pass`, since the form is passive ([LEM-9](phaenomena/lemmata.md#rule)). Deponents, by contrast, have an `nsubj` subject (adnotationes-latinae standard). With an active verb and *se* (*se mouet*), *se* is `obj` ([IMP-7](phaenomena/impersonalia.md#rule)). |
| [MOD-6](phaenomena/modus.md#rule) | A subjunctive of wish, exhortation, deliberation or possibility in an independent clause (*eamus*, *quid faciam?*, *dicat aliquis*) has no structure of its own. The mood is carried by the feature `Mood=Sub`, and the clause is the root. |
| [MOD-7](phaenomena/modus.md#rule) | An *ut* clause used as an indignant question (*tu ut umquam te corrigas?*, *egone ut te interpellem?*) is the root of its sentence. *ut* is `SCONJ` `mark` of its predicate, like sentence-initial *quamquam* ([CIR-7](phaenomena/circumstantiales.md#rule)), and *-ne* follows [INT-2](phaenomena/interrogatio.md#rule). |

### [Word order, hyperbaton and tmesis](phaenomena/ordo.md#rule)

| Rule | Statement |
|---|---|
| [ORD-1](phaenomena/ordo.md#rule) | A word's position never changes its relation. A constituent receives the same analysis whatever the order (*Caesar uicit* / *uicit Caesar*). Only rules that say so explicitly take position into account. It is used to find the word something depends on: the scope of focus particles ([FOC-3](phaenomena/focus.md#rule)), the predicate of a connective ([PAR-3](phaenomena/particulae.md#rule)) or of an interjection ([VOC-3](phaenomena/uocatiuus.md#rule)), punctuation ([EX-6](phaenomena/extra.md#rule)). It is also used to choose the head among words with the same function: first conjunct ([CO-1](phaenomena/coordinatio.md#rule), [ELL-2](phaenomena/ellipsis.md#rule)), first noun ([NOM-3](phaenomena/nomen.md#rule), [NP-1](phaenomena/nomina.md#rule)), leftmost remnant among those of equal rank ([ELL-1](phaenomena/ellipsis.md#rule)), nearest head ([GEN-4](phaenomena/principia.md#rule)). In none of these cases does position change the relation. |
| [ORD-2](phaenomena/ordo.md#rule) | Hyperbaton: a word separated from its head by other words depends on its grammatical head, however far away it is (*magnum* `amod` of *dolorem* in *magnum nobis attulit dolorem*). Non-projective trees are allowed. A word is never attached to a neighbour to avoid crossing branches, and `dep`, `orphan` and `reparandum` are never used for that purpose. |
| [ORD-3](phaenomena/ordo.md#rule) | Discontinuous conjunct (*Gallos uicit et Belgas*): the second conjunct depends on the first as `conj`, and its conjunction is `cc` ([CO-1](phaenomena/coordinatio.md#rule), [CO-2](phaenomena/coordinatio.md#rule)), even if the verb separates them. |
| [ORD-4](phaenomena/ordo.md#rule) | Tmesis of a compound verb (*collo dare bracchia circum*, *inter enim iecta est*, *de me hortatur*): tokens follow the text. The isolated preverb is `ADV`, lemmatised under its own form (*circum*, *inter*, *de*), and depends on the verb as `advmod`. The verb keeps the lemma of its written form (*do*, *iacio*, *hortor*). The intensive prefix *per* separated from its adjective or adverb (*per mihi gratum*) is also `ADV` `advmod` of that word. |
| [ORD-5](phaenomena/ordo.md#rule) | *-cumque*, *-libet* and *-uis* separated from their pronoun or adverb (*quae me cumque*, *qua te libet*) are `PART`, lemmatised *cumque*, *libet*, *uis*, and depend on the pronoun or adverb as `fixed`. This is the only exception to the contiguity requirement of [FIX-1](phaenomena/fixed.md#rule). |
| [ORD-6](phaenomena/ordo.md#rule) | Second-position enclitics (*-que*, *-ue*, *-ne*, *enim*, *autem*, *uero*, *quidem*) attach by function, not to their host: [CO-2](phaenomena/coordinatio.md#rule), [INT-2](phaenomena/interrogatio.md#rule), [PAR-3](phaenomena/particulae.md#rule), [FOC-4](phaenomena/focus.md#rule). |
