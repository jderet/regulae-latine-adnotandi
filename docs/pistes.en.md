# Further directions

This page gathers possible extensions of the standard. None of them is in force: the current rules remain those of the pages and of the [Rules](regulae.md) page. Each direction states what the standard does today, what exists elsewhere, and under what conditions it could be adopted.

## Theme and focus

### What the standard does today

The tree records functions, not information structure. *Caesar uicit* and *uicit Caesar* receive the same tree, in which *Caesar* is `nsubj` ([ORD-1](phaenomena/ordo.md#rule)). Theme and focus are visible only where a syntactic element carries them ([GEN-9](phaenomena/principia.md#rule)):

- a dislocated theme, often resumed by a pronoun, is `dislocated` (*omne quod est honestum, id…*; [EX-1](phaenomena/extra.md#rule));
- a focus particle is `advmod:emph` and depends on the word it bears on (*uel Priamo*; [FOC-1](phaenomena/focus.md#rule), [FOC-3](phaenomena/focus.md#rule)).

There are two reasons for this choice. First, no standard comparable to UD exists for information structure. Second, the pragmatic value of Latin word order is disputed. Devine and Stephens (2006) posit a basic order whose departures carry pragmatic value. Panhuis (1982) and Spevak (2010) instead start from topic and focus. Annotating focus from word order alone would settle this debate inside the tree, and two annotators would not always settle it the same way.

### Existing schemes

| Scheme | What it records | Limit for this standard |
|---|---|---|
| Prague topic-focus articulation (PDT) | Each node of the deep layer is contextually bound (`t`), contrastive (`c`) or non-bound (`f`). Nodes are ordered by communicative dynamism. | Requires a tectogrammatical layer that UD lacks. Annotates the whole focus domain. |
| LISA (Potsdam; Dipper et al. 2007) | Topic (aboutness, frame-setting), focus (new, contrastive), information status | Annotates constituents, not words. |
| QUD (De Kuthy, Reiter and Riester 2018) | Focus, background, contrastive topic, derived from the implicit question each utterance answers | Requires reconstructing the discourse structure. |
| PROIEL givenness (Haug, Eckhoff and Welo 2014) | Old, accessible or new referent, and anaphoric links | Records referent status, not theme and focus. Absent from the UD version of PROIEL. |
| UD proposal (Mus, Dyer, Corbetta and Kahane 2026) | Topic, focus and contrast, only when overtly marked | Still a proposal. |

### The UD proposal

The proposal presented at UDW 2026 is the closest to this standard, because it rests on the same principle as GEN-9: only overtly marked elements are annotated, and no role is inferred from context alone. It changes neither relations nor features. Everything goes in the MISC column:

- `ISRole` gives the role, on the head of the constituent: `Top`, `Foc`, or their contrastive variants `CTop` and `CFoc`;
- `ISMarker[Top]` or `ISMarker[Foc]` gives the means that marks this role: `Morph` (particle, affix), `Dislocation`, `Cleft`, `Inversion`, `Position`, `Agr`, or `Construction` when it cannot be determined.

The authors illustrate it on Wolof, Japanese, Tundra Nenets, Hungarian and Italian. Latin is not among them. The guidelines are not yet final, and no inter-annotator agreement has been published.

### What an optional layer would look like

The two cases the standard already recognises would translate directly:

| Construction | Current rule | Possible MISC annotation |
|---|---|---|
| Dislocated theme (*omne quod est honestum, id… oritur*) | *omne* `dislocated` (EX-1) | *omne*: `ISRole=Top|ISMarker[Top]=Dislocation` |
| Scalar particle (*uel Priamo*) | *uel* `advmod:emph` of *Priamo* (FOC-1) | *Priamo*: `ISRole=Foc`; *uel*: `ISMarker[Foc]=Morph` |

Thanks to FOC-3, the word bearing the focus would always be the head of the particle. The layer could therefore be derived automatically from existing trees, with no new annotator decision.

Several questions would remain open:

1. **Additives** (*etiam*, *quoque*, *et* "also"): is their scope a focus in the proposal's sense, which defines focus as the most prominent element of the utterance? Or should `Foc` be limited to exclusive and particularising particles?
2. **Contrast**: *quidem* in *quidem… sed* pairs often marks a contrastive topic. Should it receive `CTop`, although [FOC-4](phaenomena/focus.md#rule) excludes it from focus particles?
3. **Position**: the value `Position` presupposes a slot reserved for focus, like the preverbal slot in Hungarian. For Latin, whether such a slot exists is part of the debate mentioned above. It would therefore not be used, in line with ORD-1.
4. **Clefts and fronted relatives**: should *is est qui…* or a fronted relative resumed by a demonstrative ([EX-3](phaenomena/extra.md#rule)) be marked?

### Latin examples

All examples below are attested. When the sentence is in a UD treebank, its name and sentence id are given. The proposed annotation follows Mus et al. (2026). "Derivable" means the layer could be drawn automatically from a tree annotated according to the current standard.

**1. Dislocated theme** (`ISMarker[Top]=Dislocation`). Derivable from `dislocated` (EX-1).

- *Sed omne quod est honestum, id quattuor partium oritur ex aliqua* "But everything honourable arises from one of these four parts" (Cicero, *De officiis*, I, 15; PROIEL 86068). *omne*: `ISRole=Top|ISMarker[Top]=Dislocation`. The theme is resumed by *id*.
- *bonum uero semen, hii sunt filii regni* "The good seed, these are the children of the kingdom" (Vulgate, Matthew 13:38; PROIEL 13477). *semen*: `ISRole=Top|ISMarker[Top]=Dislocation`.

**2. Focus particles** (`ISMarker[Foc]=Morph`). Derivable from `advmod:emph` (FOC-1, FOC-3) and from *ne… quidem* (NEG-4), since the particle depends on the word it highlights.

- *uel Priamo miseranda manus* "a band to be pitied even by Priam" (Virgil, *Aeneid*, XI, 259). *Priamo*: `ISRole=Foc`; *uel*: `ISMarker[Foc]=Morph`.
- *ne ferrum quidem superest* "not even iron is plentiful" (Tacitus, *Germania*, 6; CIRCSE Latin_Tacitus_Ger_prose-28). *ferrum*: `ISRole=Foc`; *ne* and *quidem*: `ISMarker[Foc]=Morph`. The marker is discontinuous: the proposal does not say whether it should be recorded on both tokens.

**3. Contrastive topic** (`ISRole=CTop`). Not derivable: *quidem* on its own depends on the predicate as `discourse` (FOC-4), not on the word it marks.

- *et illi quidem ibant gaudentes a conspectu concilii* "They, for their part, departed from the council rejoicing" (Vulgate, Acts 5:41; PROIEL 23688). Here *quidem* renders Greek *μέν*. *illi*: `ISRole=CTop`; *quidem*: `ISMarker[CTop]=Morph`.

**4. Question focus: *-ne*** (`ISMarker[Foc]=Morph`). Not derivable: *-ne* depends on the predicate (INT-2), whatever word it is attached to.

- *mene incepto desistere uictam?* "Am I, defeated, to give up my undertaking?" (Virgil, *Aeneid*, I, 37). *-ne* is attached to *me*, on which Juno's indignation bears. *me*: `ISRole=Foc`; *ne*: `ISMarker[Foc]=Morph`. Were *-ne* attached to the verb, the tree would be the same: only the layer would tell the difference.

**5. Lexical triggers: interrogatives and *ipse*.** Some words mark focus by themselves; role and marker are then carried by the same token. The authors plan to deal with these cases later. They would be derivable from the lemma for interrogatives, but not for *ipse*, which is not always contrastive.

- *quo usque tandem abutere, Catilina, patientia nostra?* "How long, Catiline, will you abuse our patience?" (Cicero, *In Catilinam*, I, 1; Perseus). *quo usque* carries the focus of the question, and *tandem* reinforces it.
- *quis potest dimittere peccata nisi solus Deus?* "Who can forgive sins but God alone?" (Vulgate, Luke 5:21; PROIEL 16618). *quis*: `ISRole=Foc`.
- *qui misit me Pater, ipse testimonium perhibuit de me* "The Father who sent me, he himself has borne witness of me" (Vulgate, John 5:37; PROIEL 18749). *ipse*: `ISRole=CFoc|ISMarker[CFoc]=Morph`.

**6. Constructions** (`ISMarker[Top]=Construction`). Inverse attraction without resumption is not derivable, since it has no relation of its own.

- Inverse attraction. *urbem quam statuo, uestra est* "The city I am founding is yours" (Virgil, *Aeneid*, I, 573). The noun takes the accusative of the relative clause and is fronted as topic. *urbem*: `ISRole=Top|ISMarker[Top]=Construction`.
- Inverse attraction with resumption. *lapidem quem reprobauerunt aedificantes, hic factus est in caput anguli* "The stone which the builders rejected, the same is become the head of the corner" (Vulgate, Matthew 21:42; PROIEL 14063). Resumption by *hic* makes the case derivable from `dislocated`.
- Fronted relative clause with resumption. *qui autem perseuerauerit in finem, hic saluus erit* "He that endures to the end, he shall be saved" (Vulgate, Matthew 10:22; PROIEL 13230). PROIEL makes it `dislocated`, the standard does not (EX-3). This is open question 4.

No cleft (*is est qui…* with focus value) was found in the Latin treebanks. The value `Cleft` would therefore remain unused.

**7. What would not be annotated.** In these sentences only word order marks prominence. Like ORD-1, the proposal leaves them unannotated.

- *fuimus Troes, fuit Ilium* "We have been Trojans, Ilium has been" (Virgil, *Aeneid*, II, 325). The fronted verbs carry verum focus: it is over.
- *Horum omnium fortissimi sunt Belgae* "Of all these, the bravest are the Belgae" (Caesar, *Gallic War*, I, 1; PROIEL). The predicate is fronted.

### Conditions for adoption

- The UD proposal must lead to final guidelines and be applied to at least one released treebank.
- The layer would stay optional and limited to MISC. No current rule would change, and a tree without this layer would still conform.
- Each adopted value should follow from an existing rule (EX-1, FOC-1) or from a new rule grounded in Pinkster, like the other pages.
- The benchmark should check that the layer is consistent with the relations: no `ISMarker[Foc]=Morph` without `advmod:emph`, for instance.

## Information status of referents

The PROIEL scheme records, for each noun phrase, whether its referent is old, accessible or new in the discourse, and which antecedent it refers to. This is a different dimension from theme and focus, and it presupposes coreference annotation. The CorefUD format, which puts entities in MISC (`Entity=…`), would allow it to be added without touching the tree. This direction has not been studied yet.

## Sources

- Mus, N., Dyer, A., Corbetta, C. and Kahane, S. (2026). [Bringing Information Structure to Universal Dependencies](https://aclanthology.org/2026.udw-1.20/). *UDW 2026*, 229-241.
- [Annotation on the tectogrammatical layer in the Prague Dependency Treebank](https://ufal.mff.cuni.cz/pdt2.0/doc/manuals/en/t-layer/html/index.html) (`tfa` attribute).
- Dipper, S., Götze, M. and Skopeteas, S. (eds.) (2007). [Information Structure in Cross-Linguistic Corpora](https://publishup.uni-potsdam.de/files/2036/Kapitel6_07.pdf). *Interdisciplinary Studies on Information Structure* 7.
- De Kuthy, K., Reiter, N. and Riester, A. (2018). [QUD-Based Annotation of Discourse Structure and Information Structure](https://aclanthology.org/L18-1304.pdf). *LREC 2018*.
- Haug, D., Eckhoff, H. and Welo, E. (2014). [The theoretical foundations of givenness annotation](https://www.benjamins.com/catalog/la.213.02hau). In Bech and Eide (eds.), *Information Structure and Syntactic Change in Germanic and Romance Languages*, 17-52. See also the [PROIEL annotation guidelines](https://dev.syntacticus.org/proiel-givenness-annotation-v1.pdf).
- Devine, A. M. and Stephens, L. D. (2006). *Latin Word Order: Structured Meaning and Information*. Oxford University Press.
- Spevak, O. (2010). *Constituent Order in Classical Latin Prose*. Benjamins.
- Panhuis, D. (1982). *The Communicative Perspective in the Sentence: A Study of Latin Word Order*. Benjamins.
