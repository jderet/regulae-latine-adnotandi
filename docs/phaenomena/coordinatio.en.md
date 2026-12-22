# Coordination with *-que*

*Senatus populusque Romanus*, *Lauiniaque uenit litora*: the enclitic *-que* coordinates by attaching to the first word of the second conjunct. For *et*, the UD treebanks agree: the first conjunct is the head, the following ones are `conj`, and the conjunction is `cc` on the conjunct it introduces. *-que* raises two further questions. Should it be split from its host, and how? Should it attach to its host, or to the head of the conjunct, which is not always the same word?

## Rule

!!! abstract "Standard"
    **CO-1.** The first conjunct heads the coordination. Each later conjunct depends on it as `conj`.

    **CO-2.** A coordinating conjunction (`CCONJ`, `cc`) depends on the head of the conjunct it introduces, not on the word it is written on. This covers *et*, *atque*, *ac*, *-que*, *aut*, *uel*, *-ue*, *siue*, *seu*, *an* ([INT-4](interrogatio.md#rule)), *nec*, *neque*, *neue*, *neu*, *sed*, *at*, *ast*, *atqui*, *uerum*, *ceterum*, *nedum* (CO-12). *cum* + ablative is never a coordinator, even with a plural verb (*Syrus cum illo consusurrant*: *illo* `obl`, [GEN-10](principia.md#rule)). Corrective *immo*, *magis*, *potius* are adverbs, `ADV` `advmod` ([PAR-4](particulae.md#rule), [CMP-11](comparatio.md#rule)). In *studiisque ardentibus ausum talia deposcunt*, *que* attaches to *deposcunt*. In paired coordination (*et… et*, *neque… neque*, *aut… aut*), each conjunction depends on the head of its own conjunct, the first one included.

    **CO-3.** *-que*, *-ue* and *-ne* form a multiword token with their host (`4-5 uirumque` → `uirum` + `que`). *neque*, *nec* and *atque* stay single words.

    **CO-4.** A dependent shared by all conjuncts depends on the first conjunct, wherever it stands, even after the last conjunct (*nutrit et fouet eam*: *eam* → *nutrit*). A dependent of one conjunct only depends on that conjunct. Sharing is recorded under CO-9.

    **CO-5.** Conjuncts set side by side without a conjunction are also `conj`, provided they have the same function, stand on the same level and do not refer to the same thing (*ueni, uidi, uici*). Two nouns in the same case that refer to the same entity are an apposition ([NOM-3](nomen.md#rule)). Two juxtaposed independent clauses that do not form a series are `parataxis`: a parenthesis, an explanation or justification (the link would be *nam* or *enim*, not *et*), or direct speech without a verb of saying. The adversative relation (*nolo uictimas; agninis placari uolo*), which *sed* or *at* would express, stays `conj`.

    **CO-6.** *non solum… sed etiam*, *cum… tum* and *et… et* are coordinations. *non* is `advmod:neg`, *solum* and *etiam* are `advmod:emph` ([FOC-1](focus.md#rule)), *sed* is `cc`, *cum* and *tum* `cc`. *cum… tum* is a coordination only between two terms with the same function (*cum in pace tum in bello*); *cum* + finite verb… *tum* is a temporal clause with a correlative ([CIR-4](circumstantiales.md#rule)).

    **CO-7.** Epitactic coordination, i.e. a specification added by a coordinator with no corresponding conjunct in what precedes (*multa euenient, et merito meo*; *prohibiti estis, et prohibiti summa cum iniuria*; *ueteranos tueri debeo, sed eos quibus sanitas est*; *idque*, *et quidem*). The specification depends on the head of what it specifies as `conj:expl`, and the coordinator is its `cc` (adnotationes-latinae standard). If the specification has no verb, its first remnant heads it, following [ELL-1](ellipsis.md#rule). Without a coordinator there is no epitactic coordination: the specification is `appos` if nominal ([NOM-3](nomen.md#rule)), `parataxis` if it is a clause (CO-5). Pinkster finds the proposed asyndetic cases doubtful (II, § 19.70). Reformulation with *id est*, *scilicet*, *uidelicet* falls under [PAR-5](particulae.md#rule).

    **CO-8.** A word repeated in sequence without a coordinator for emphasis (*iam iam*, *ego ego*, *i i*): the repetition depends on the first word as `flat:redup`. With a coordinator (*iam iamque*, *magis magisque*, *etiam atque etiam*), it is ordinary coordination (CO-1, CO-2).

    **CO-9.** An argument shared by coordinated predicates is recorded in the enhanced layer (the `DEPS` column). This covers `nsubj`, `nsubj:pass`, `csubj`, `csubj:pass`, `obj`, `ccomp`, `xcomp` and `obl:arg`. The basic tree stays as CO-4 has it. In `DEPS`, the argument gets its relation to each conjunct that shares it (*bellum indixit aut intulit*: *bellum* has `obj` to *indixit* and `obj` to *intulit*). A dependent without this propagation belongs to the first conjunct only. In a sentence where something is propagated, the `DEPS` column of every word repeats its basic head and relation (`HEAD:DEPREL`), and the propagated relations are added to it. In other sentences, `DEPS` is `_`. If the sharing depends on interpretation (*accepit panem et benedixit*: blessing the bread, or blessing God), it is a textual ambiguity ([AMB-1 to AMB-7](ambiguitas.md#rule)). The reference tree follows the reading chosen by [GEN-3](principia.md#rule), and by default does not propagate. The other reading is an alternative tree that differs from the reference only in the `DEPS` column. The shared argument carries `Doubt=Yes` in both trees. Adjuncts (`obl`, `advmod`, `advcl`) are not propagated.

    **CO-10.** Conjuncts need not be of the same category. It is enough that they have the same function at the same level (for different functions, see CO-13): adverb and noun (*recte atque ordine*), prepositional phrase and adverb (*ex animo ac uere*), adverb and clause (*nunc et dum nocte premuntur*), noun and clause (*consanguinitate et quod…*). Each conjunct keeps its category and its dependents (`case`, `mark`), and the second is `conj` of the first (CO-1). A preposition used without a complement after a prepositional phrase (*in urbe et extra*) is an adverb ([PRE-4](praepositiones.md#rule)), `conj` of the noun. Two words juxtaposed at different levels (*ibi tum*, *multi ciues boni*), on the other hand, are not coordinated: each depends on its own head.

    **CO-11.** Layered coordination: a group of conjuncts is itself coordinated with another term (*peditesque equitesque et classis*, *ferro ignique uel fame*, *a et b, aut c et d*). Each group follows CO-1: its first term is the head and its other terms depend on it. Between groups, the head of the second depends on the head of the first as `conj`. The conjunction depends on the head of what it introduces (CO-2). Conjunctions and punctuation show the groups; if they do not, the coordination has a single layer.

    **CO-12.** *nedum* "let alone" is a coordinator between two terms or two clauses: `CCONJ` `cc` of the second, which is `conj` of the first (*satrapa numquam sufferre queat, nedum tu possis*, *in uestitu, nedum in uita*). The subjunctive verb changes nothing. In *nedum ut*, *ut* is `mark` of the second conjunct.

    **CO-13.** Coordination of different functions. A coordinator may link two constituents each of which would have its own relation to the same head (*quo tempore aut qua in re*, *quis et quando*, *et plura et a pluribus dicta*). Form decides: the second is `conj` of the first, keeps its case and preposition, and gets no other relation. No understood verb is assumed ([GEN-7](principia.md#rule)).

    **CO-14.** *ut… ita* (*sic*) between two constituents with the same function, without a verb of its own in the *ut* member (*Dolabellam ut Tarsenses ita Laodiceni arcessierunt*), is a coordination, like *tam… quam* ([COR-5](correlatiuae.md#rule)). The second term is `conj` of the first, and *ut* and *ita* are `CCONJ`, each `cc` of the term it introduces. If the *ut* member has its own verb, it is a comparative clause ([COR-1](correlatiuae.md#rule), [COR-3](correlatiuae.md#rule)), even when the meaning is concessive ("while… yet"). *sicut*, *quemadmodum*, *uelut* stay comparative ([COR-2](correlatiuae.md#rule)).

    **CO-15.** Figures of coordination. The tree follows the form, not the paraphrase. Zeugma (*pacem an bellum gerens*, *et in urbe et in eadem mente permanent*): the conjuncts depend on the one verb written, even if it suits only one of them or changes meaning between them, and no second verb is restored ([GEN-7](principia.md#rule)). Hendiadys (*molem et montes*, *ferro et compagibus*): the two nouns are coordinated, and neither is `nmod` of the other. Hysteron proteron (*moriamur et in media arma ruamus*): the first conjunct is the first one written (CO-1), whatever the order of events. When the conjuncts bear different relations to the verb, CO-13 applies.

**Tests.** For juxtaposition without a conjunction, try inserting a coordinator (*et*, *sed*, *aut*). If the meaning is unchanged, apply CO-5 (`conj`). If the link can only be rendered by an explanatory connector (*nam*, *enim*), or the second clause comments on the first, use `parataxis`. Sharing (CO-9): repeat the argument with the second conjunct (*bellum indixit aut bellum intulit*). If the sentence keeps its meaning and the case fits the second verb's construction, propagate. If the second verb reads just as well with no complement (*Da veniam fassae; non patienter amo*), do not. If both readings are plausible, open an alternative tree (CO-9).

**Grounds.**

- Pinkster (II, ch. 19) distinguishes:
    - syndetic coordination (§ 19.2) and asyndetic coordination (§ 19.14);
    - conjunctive and disjunctive coordinators (§ 19.23, § 19.43);
    - adversative coordination (§ 19.61);
    - quasi-coordinators (§ 19.71).
- For asyndeton he separates two phenomena (§ 19.14). Asyndetic coordination joins conjoins, and "it is possible to supply one of the overt coordinators": this is the test of CO-5. Asyndetic sentence connexion links independent sentences, which cannot form a single compound sentence.
- Among its relations Pinkster singles out the explanatory or justificatory one (§ 24.47: *Miser sum. ° Argentum nusquam invenio mutuom*, Pl. *Ps.* 80, where the second sentence explains the first). That link would be *nam* or *enim*, which the standard treats as connectives (`discourse`), not coordinators (PAR-2). If the editor joins the two sentences with a colon or semicolon, they do not become conjuncts: `parataxis`, UD's relation for clauses "placed side by side without any explicit coordination".
- The adversative relation (§ 24.47, ex. f–g) would instead be *sed* or *at*, which are coordinators (§ 19.61): it stays `conj`.
- Every treebank keeps `parataxis` for part of its juxtapositions (PROIEL 356, LLCT 168, ITTB 107, CIRCSE 58, Perseus 44, UDante 11), alongside thousands of conjuncts with no coordinator.
- The basic tree does not distinguish a dependent shared by all the conjuncts from one that belongs to the first alone (CO-4). The UD guidelines acknowledge this, and the enhanced layer exists to restore the distinction. The page [Dependents shared by conjuncts](coordinatio-communia.md) measures the loss and reviews the state of the art.
- CO-9 applies the propagation of outgoing dependencies of enhanced UD, limited to core arguments as in the rule-based system of Nivre et al. (2018). This is how Finnish TDT, Swedish Talbanken and Italian ISDT do it. The LDT (shared dependent attached to the conjunction) and PROIEL (secondary edges) already recorded sharing, and the conversion to UD lost it. See [Dependents shared by conjuncts](coordinatio-communia.md).
- Epitactic coordination (§ 19.67), which adds a specification with no corresponding conjunct, justifies the `conj:expl` subtype (CO-7).
- UD's general rule puts the first conjunct at the head and attaches the conjunction to the conjunct that follows it.
- CIRCSE, PROIEL, ITTB, LLCT and UDante apply this rule (0 to 7 % deviations). Perseus alone attaches the conjunction to its host, in 65 % of cases. This comes from the conversion of the LDT.
- In *On Latin Adverbs* (1972, § 7.3.1.1–7.3.1.2), Pinkster shows that coordination does not require categorial equivalence (*recte atque ordine*, *ex animo ac vere*, *nunc et dum nocte premuntur*) but functional equivalence at the same level (*multi et boni cives* against *multi cives boni*). He also counts *in urbe et extra* as a coordination with a preposition used without a complement (§ 9.1), and coordinates an ablative noun with a causal clause (§ 11.3: *consanguinitate et … quod*). Hence CO-10. The treebanks coordinate adverb and noun in this way (ITTB 275 times, PROIEL 50, UDante 36).
- CO-11 follows II, § 19.66: Pinkster distinguishes multiple coordination from layered coordination, and the tree renders the difference by the level of the `conj` relations. CO-12 follows II, § 19.72, which makes *nedum* a quasi-coordinator of constituents and clauses (Ter. *Hau.* 454; Cic. *Fam.* 7.28.1). The Vocabularium makes it a subordinator; the closed list of CO-2 takes precedence ([GEN-8](principia.md#rule)). CO-13 follows II, § 19.80 (Cic. *Div. Caec.* 27; Cic. *Balb.* 56). CO-14 follows II, § 19.74, which places *ut… ita* among the correlative coordinators when it links constituents, and § 20.25 for comparison. *cum* + ablative is treated in § 19.42 (II): it resembles a coordinator without being one.
- CO-15 follows II, § 19.82–19.84 (Sal. *Jug.* 46.8; Cic. *Catil.* 2.11; Verg. *Aen.* 1.61 and 2.353). Pinkster finds these notions ill defined and describes all three patterns as ordinary coordination.

**Compared with adnotationes-latinae.** **Validated departure** (12 December 2026): adnotationes-latinae leaves the `DEPS` column empty, whereas CO-9 records shared arguments there. The rule is the same for conjuncts (CO-1 to CO-4), for `conj:expl` (CO-7) and for `flat:redup` (CO-8) and for serial asyndeton (*ueni, uidi, uici*: `conj`). **Validated departure** (12 December 2026): that standard keeps `parataxis` for parentheses and inserted clauses, and makes every juxtaposed main clause `conj`. CO-5 also uses `parataxis` for a juxtaposed clause that explains or justifies the previous one without being on the same level. Pinkster distinguishes asyndetic coordination from asyndetic sentence connexion (§ 19.14, § 24.47), and UD keeps `conj` for items of equal rank. The standard does not deal with *nedum*, with *ut… ita* between two constituents, or with layered coordination: CO-11 to CO-15 settle them after Pinkster (22 December 2026). The Vocabularium, however, labels *nedum* `SCONJ`.

## Summary

| Standard | Splitting of *-que* | *-que* attached to | *neque*, *nec* |
|---|---|---|---|
| [CIRCSE](../normes/circse.md), [ITTB](../normes/ittb.md), [UDante](../normes/udante.md) | multiword token (`4-5 uirumque` → `uirum` + `que`) | the head of the conjunct (*Lauiniaque uenit*: *que* → *uenit*) | one word |
| [Perseus](../normes/perseus.md) | multiword token | **its host**, even when the host is not the head of the conjunct | split (*nec* → *ne* + *c*) |
| [PROIEL (UD)](../normes/proiel-ud.md) | separate token, no range line | the head of the conjunct | split (*ne* + *que*) |
| [LLCT](../normes/llct.md) | separate token, since *que* is often written apart in the charters; otherwise multiword token | the head of the conjunct | sometimes split |
| [LDT](../normes/ldt.md) | separate word, written `-que` | *-que* is the **head of the coordination** (`COORD`), and the conjuncts depend on it with the `_CO` suffix | |
| [PROIEL](../normes/proiel.md) | separate word | *que* is the **head of the coordination**, and the conjuncts carry the relation of the group | split |
| [adnotationes-latinae](../normes/adnotationes.md) | multiword token | the head of the conjunct, as in CIRCSE | one word |

The original formats make the conjunction the head of the coordination. UD makes it a dependent of the following conjunct. The conversion must therefore choose which word of the second conjunct *-que* attaches to. The UD rule is to attach the conjunction to the head of the conjunct.

### Points of divergence

- **Host or head of the conjunct.** In *Confremuere omnes studiisque ardentibus ausum talia deposcunt* (Perseus), the second conjunct is *studiis … deposcunt*, whose head is *deposcunt*. Perseus nevertheless attaches *que* to *studiis*, its host, and the coordination can then be read only from the `conj` relation of *deposcunt*. Share of *-que* attached to a host that is not the head of its conjunct:

  | CIRCSE | Perseus | PROIEL | ITTB | LLCT | UDante |
  |---:|---:|---:|---:|---:|---:|
  | 3 % | 65 % | 2 % | 0 % | 0 % | 7 % |

- **Splitting.** This is a tokenisation difference, not a syntactic one. It still matters for evaluation: a parser trained on PROIEL produces a *que* token where the CIRCSE gold text expects a multiword token.
- ***neque* split.** PROIEL splits *neque* into *ne* + *que* (754 cases), and Perseus splits *nec* into *ne* + *c* (100 cases). CIRCSE, ITTB and UDante keep a single word (CCONJ). These cases are excluded from the frequencies below.

## Frequencies

Each *-que* with `cc` (excluding *neque*): splitting (MWT: multiword token; token: separate word), then the word it attaches to (host or other word) and that word's relation.

--8<-- "coordinatio-frequences.en.md"

## Examples

The coloured words are *que*, the word it attaches to and, if different, its host.

--8<-- "coordinatio-exemples.en.md"
