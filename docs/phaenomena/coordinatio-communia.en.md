# Dependents shared by conjuncts

*Bellum indixit aut intulit*: *bellum* is the object of both verbs. Yet in the basic UD tree it depends only on the first ([CO-4](coordinatio.md#rule)). *Intulit* looks as if it had no object, like a verb used absolutely. This page asks whether information is lost, gives examples from the corpus, measures the loss, and reviews the state of the art, for Latin and for other languages. It is the basis of rule [CO-9](coordinatio.md#rule).

## 1. Short answer

**Yes, information is lost, and UD acknowledges it.** According to the UD guidelines page on `conj`, the basic scheme "cannot distinguish" a dependent of the first conjunct from a dependent shared by the whole coordination. Three pieces of information disappear:

1. **Shared or own.** *Bellum indixit aut intulit* (shared) and *Da veniam … amo* (*amo* without an object) have the same tree shape: an object under the first verb, and a second verb in `conj` without an object.
2. **The valency of the second verb.** In the tree, *intulit*, *respuunt* and *fouet* have no object. A valency dictionary or a list of constructions drawn from the corpus counts them as intransitive.
3. **The choice of interpretation.** When sharing is debatable (*accepit panem et benedixit*: does he bless the bread?), the annotator cannot record the decision.

The two original Latin traditions, the LDT and PROIEL, recorded sharing. The conversion to UD lost it, and no Latin UD treebank fills the enhanced layer (`DEPS`) that would restore it. **No ancient language uses this mechanism in UD**: not Latin, Ancient Greek, Gothic or Old Church Slavonic. Yet the PROIEL sources already have the secondary edges that would fill `DEPS` with no new annotation. The same holds for the LDT, and for the AGDT in Greek (§ 5.4).

## 2. What the UD guidelines say

- **Basic tree.** The governors and dependents of a coordination are all attached to the first conjunct ([enhanced syntax](https://universaldependencies.org/u/overview/enhanced-syntax.html)). A shared dependent is always attached to the first conjunct ([`conj`](https://universaldependencies.org/u/dep/conj.html), section *Shared Dependents and Effective Parents in Coordination*).
- **Enhanced layer.** "Propagation of outgoing dependencies" attaches a shared dependent to each conjunct. A dependent of the first conjunct alone is not propagated. The same page states that this distinction cannot be derived automatically from the basic tree.
- **What is automatic.** The reverse path is: the parent of the coordination can be propagated to all the conjuncts without ambiguity (*Senatus populusque … decreuit*: *populus* is the subject of *decreuit*).

## 3. Sentences from the corpus

The following sentences come from the adnotationes-latinae corpus, as currently annotated (read only). The "Tree" column gives the verb the object is attached to.

| Sentence (sent_id) | Tree | What is lost |
|---|---|---|
| *nec ideo populus Romanus his **bellum** indixit aut intulit* (phi0914.phi001.perseus-lat5:4297) | *bellum* → *indixit* | *intulit* looks objectless. Sharing is certain. |
| *aegri enim … **cibos** suos recusant et respuunt* (stoa0040.stoa034.opp-lat1:114) | *cibos* → *recusant* | *respuunt* looks objectless. |
| *sed nutrit et fouet **eam*** (stoa0040.stoa037a.opp-lat1:263) | *eam* → *nutrit* | The object follows *fouet* but is attached across it, and *fouet* looks objectless. UD_Latin-PROIEL does the reverse for the same sentence of Saint Paul (*eam* → *fovet*): there *nutrit* looks objectless. |
| *itaque **illos** quos baptizant sanant a uulnere idolatriae …, sed grauius feriunt uulnere schismatis* (stoa0119.stoa003.opp-lat1:5932) | *illos* → *sanant* | Sharing is certain, but *feriunt* looks objectless. |
| *Da **veniam** fassae; non patienter amo!* (phi0959.phi002.perseus-lat2:1640) | *veniam* → *Da* | Nothing: *amo* is absolute. But the tree has the same shape as the rows above. |
| *accepit Iesus **panem** et benedixit ac fregit deditque discipulis suis* (stoa0040.stoa037.opp-lat1:2063) | *panem* → *accepit* | Sharing is certain for *fregit* and *dedit*. For *benedixit* it is a question of exegesis (blessing the bread, or blessing God, used absolutely). The tree can record neither reading. |
| *ecce uirgo in utero accipiet et pariet **filium*** (stoa0104a.stoa014.opp-lat1:454) | *filium* → *pariet* | If *filium* is also the object of *accipiet* (conceive a son), the UD rule required *filium* → *accipiet*. Attachment to the nearest verb says the opposite: an object of the second verb alone. |
| *ecce uirgo in utero habebit et pariet **filium*** (stoa0040.stoa037.opp-lat1:661) | *filium* → *pariet* | Same case. |

The first five rows show the simple loss: the second verb loses its object. The last two show a double loss. The object is attached to the nearest verb, against CO-4, so the tree asserts that it is not shared.

## 4. Measurements

### 4.1 How many undecidable cases in the corpus

The adnotationes-latinae corpus has 730,089 sentences. It contains 196,961 pairs made of a verb with an object and a verb coordinated with it (`conj`).

- In 119,082 pairs, the second verb has its own complement (`obj`, `ccomp` or `xcomp`). There is no doubt.
- In the other 77,879, the tree does not say whether the object of the first verb is shared.
- Of these, about 14,000 have a second verb that is usually transitive (it has an object in more than half of its occurrences in the corpus). These are the cases where sharing is most likely and the loss most serious.

### 4.2 Where an object placed after the second verb is attached

CO-4 and the UD rule put a shared object under the first conjunct, even when it follows the second (*nutrit et fouet eam*). The table counts objects placed after the second verb when the other verb has no complement.

| Corpus | Object → 1st verb | Object → 2nd verb |
|---|---:|---:|
| CIRCSE | 14 | 192 |
| ITTB | 39 | 158 |
| LLCT | 124 | 25 |
| PROIEL | 17 | 506 |
| Perseus | 2 | 68 |
| UDante | 6 | 51 |
| adnotationes-latinae | 2,752 | 22,381 |
| adnotationes-latinae, transitive 1st verb | 912 | 1,591 |

Some attachments to the second verb are right, because the first verb is intransitive (*uenit et uidit urbem*). But the last row keeps only the cases where the first verb is usually transitive, that is, where sharing is likely. Even there, the second verb wins. The "first conjunct" rule is therefore applied neither by the treebanks (except LLCT) nor by the corpus. Attachment to the nearest verb adds a second ambiguity to the first: an object under the second verb may belong to that verb alone, or be shared and misplaced.

### 4.3 What the original formats recorded

- **Native PROIEL** (about 225,000 words). The shared object is attached to the nearest conjunct, and the other conjunct gets a secondary edge (`slash`) to it. There are 286 `obj` edges on a conjunct, 243 of them pointing to the object of a sister conjunct. They break down as follows: object before both verbs, held by the first, 123 cases; object between the two, held by the first, 79 cases; object after both, held by the second, 23 cases. Conjuncts also carry 1,490 `sub` edges (shared subject) and 522 `adv` edges. The UD conversion drops all these edges ([PROIEL (UD)](../normes/proiel-ud.md)).
- **LDT** (79,670 words). The Prague style attaches the shared dependent to the conjunction node (`COORD`), and own dependents to their conjunct. Out of 1,885 verb coordinations, there are 412 shared subjects, 149 adverbials, 69 objects, 59 prepositional phrases and 186 subordinators. Perseus's UD conversion moves them up to the first conjunct, where they merge with its own dependents.

## 5. State of the art

### 5.1 Latin

- **LDT and IT-TB guidelines** (Bamman, Passarotti, Crane and Raynaud 2007). They follow the Prague analytical layer: the conjunction heads the coordination, conjuncts carry the suffix `_CO`, and a shared dependent is attached to the conjunction. Popel et al. (2013, table 1) class the Latin treebank among those that mark both conjuncts and shared dependents (code `m11`). It is also the treebank with the highest proportion of them among those they study: 0.41 shared dependents per coordination. *Contribution*: the distinction has existed for Latin, in a format that makes it explicit, and it is frequent there.
- **PROIEL** (Haug and Jøhndal 2008). PROIEL encodes sharing with secondary edges (`slash`), on top of the tree. The shared dependent goes to the nearest conjunct (§ 4.3). *Contribution*: it is the equivalent of enhanced UD propagation, done by hand.
- **Conversions to UD.** None of the six Latin UD treebanks (CIRCSE, ITTB, LLCT, PROIEL, Perseus, UDante) fills the `DEPS` column (checked on the cached version). The PROIEL conversion drops the secondary edges. The LDT conversion moves shared dependents up to the first conjunct. *Contribution*: the loss is not inherent in the Latin data. It was introduced by the conversion.
- **I found no study devoted to shared dependents in Latin treebanks.** Work on harmonization (Gamba and Zeman 2023) and on EvaLatin evaluates the basic tree only.

### 5.2 Other languages

- **Popel, Mareček, Štěpánek, Zeman and Žabokrtský (2013)**, *Coordination Structures in Dependency Treebanks*, ACL. A typology of how 26 treebanks represent coordination. In the Prague style, the shared dependent attaches to the conjunction, and a single attribute is enough to distinguish it. In the Stanford or Moscow style (UD's), it cannot be distinguished by the shape of the tree: an extra label is needed. With nested coordinations, that label must even say which conjuncts share the dependent (p. 520-521). *Contribution*: the theoretical basis of the problem. The loss is structural, and the Prague style avoided it.
- **Nyblom, Kohonen, Haverinen, Salakoski and Ginter (2013)**, *Predicting Conjunct Propagation and Other Extended Stanford Dependencies*, DepLing. The Turku Dependency Treebank (Finnish) has a second, hand-annotated layer: conjunct propagation, external subjects, the function of relatives. It amounts to about 9% of all dependencies. A hybrid system, learned and rule-based, predicts it with an F1 of 93.1. *Contribution*: the first language where sharing is annotated by hand on a large scale. Automatic prediction is possible given annotated training data.
- **Schuster and Manning (2016)**, *Enhanced English Universal Dependencies*, LREC. They define conjunct propagation for English. For coordinated verbs, their converter does not propagate the object, because *she was reading or watching a movie* does not share it, and no syntactic cue separates the two cases. They also point out a semantic trap: *Everybody sleeps or is awake* cannot be paraphrased by propagation. *Contribution*: even in English, the distinction does not follow from rules. This is exactly the case of *Da veniam … amo*.
- **Nivre, Marongiu, Ginter, Kanerva, Montemagni, Schuster and Simi (2018)**, *Enhancing Universal Dependency Treebanks: A Case Study*, UDW. They compare three systems that add the enhanced layer in Swedish and Italian.
    - The rule-based system propagates only core arguments. Its precision is 0.94 in Swedish and 0.89 in Italian.
    - The learned system proposes every dependent of the first conjunct. Its recall is 0.97 in Swedish and 0.91 in Italian.
    - The most frequent error is to take a dependent placed to the left of the first conjunct as shared.

  *Contribution*: a semi-automatic procedure is realistic. Latin, where the object often precedes both verbs (§ 4.2, 49,092 cases in the corpus), nonetheless falls into the most frequent error case.
- **Droganova and Zeman (2019)**, *Towards Deep Universal Dependencies*, DepLing. In building a "deep" layer from UD, they note that not all dependents of the first conjunct are shared. They add that the distinction is directly available in treebanks converted from the Prague style (Arabic, Czech, Lithuanian, Slovak, Tamil). *Contribution*: where the source has it, it is converted. This is the case of the LDT and PROIEL.
- **Bouma, Seddah and Zeman (2020)**, *Overview of the IWPT 2020 Shared Task on Parsing into Enhanced Universal Dependencies*. The organizers completed the enhanced layer of several treebanks themselves. They gave up on shared dependents, which cannot be added reliably and are "sometimes difficult even for a human annotator" (loose paraphrase). The treebanks that have this information therefore got it from their source or from manual annotation. *Contribution*: there is no recognized automatic solution. Latin is not among them.
- **Gerdes and Kahane (2015)**, *Non-constituent coordination and other coordinative constructions as Dependency Graphs*, DepLing.
    - They take up Tesnière's analysis (ch. 143-145): a shared dependent is governed by each of the conjuncts.
    - Only one of these dependencies is a pure dependency, the one to the **nearest conjunct**, with which the dependent forms a prosodic unit. The others are "inherited" dependencies.
    - They reject attachment to the conjunction (Prague style), because the conjunction and the dependent do not form a unit.

  *Contribution*: a theoretical justification of attachment to the nearest conjunct, that of PROIEL and, in practice, of most Latin UD treebanks (§ 4.2). It always comes with a mark of inheritance, which UD lacks.
- **Kahane (1997)**, *Bubble trees and syntactic representations*; **Shi and Lee (2021)**, *Transition-based Bubble Parsing*. Coordination is a "bubble" containing the conjuncts. A shared dependent depends on the bubble, an own dependent on its conjunct. *Contribution*: the distinction is rendered by the structure, without an extra edge. But it is a different formalism from UD's.

### 5.3 Equivalents of CO-9 in other languages

CO-9 keeps the basic tree and records sharing in the enhanced layer. This is exactly what the UD treebanks do that have a `DEPS` column with shared dependents ("S" in table 1 of Bouma, Seddah and Zeman 2020). In UD 2.5, only 24 treebanks had an enhanced layer. Those among them that record shared dependents are listed below. The "Origin" column says where the information comes from.

| Treebank | Origin of sharing |
|---|---|
| Czech PDT, CAC, FicTree; Arabic PADT; Lithuanian ALKSNIS; Slovak SNK; Tamil TTB | Taken from the Prague-style source, where the shared dependent depends on the conjunction (Droganova and Zeman 2019). This is the case of the Latin LDT. |
| Finnish TDT | Second layer annotated by hand, about 9% of dependencies (Nyblom et al. 2013). The closest equivalent of CO-9: a basic tree, with sharing annotated separately. |
| Swedish Talbanken, PUD; Italian ISDT | Added by automatic systems, then validated by hand (Nivre et al. 2018). The model for the implementation proposed here: automatic proposal, then the annotator's decision. |
| Dutch Alpino, LassySmall | Converted from the original Alpino annotation, richer than the UD tree (Bouma 2018, cited by Droganova and Zeman 2019). |
| Polish LFG | Converted from an LFG treebank (Patejuk and Przepiórkowski 2018, cited by Droganova and Zeman 2019). |
| English EWT, PUD | Enhanced layer of Schuster and Manning (2016). Their converter does not propagate the object of coordinated verbs: the origin of the shared objects in the published version is not documented in the sources read. |
| Bulgarian BTB, Estonian EDT, French Sequoia and FQB, Latvian LVTB, Polish PDB and PUD, Ukrainian IU | Origin not checked here. |

Treebanks of ancient languages are not among them: see § 5.4.

Two treebanks show that sharing can be annotated without rewriting the tree: Finnish TDT, entirely by hand, and Swedish and Italian, by automatic proposal and validation. The two original Latin treebanks (LDT, PROIEL) show that the information can be recovered with no new annotation.

### 5.4 Ancient languages: information available, not converted

**No UD treebank of an ancient language records shared dependents.** The `DEPS` column is empty in every file checked on the `master` branch of the UD repositories (December 2026). This is the case for:

- Latin: CIRCSE, ITTB, LLCT, PROIEL, Perseus, UDante;
- Ancient Greek: PROIEL, Perseus, PTNK;
- Gothic and Old Church Slavonic: PROIEL;
- Old East Slavic: TOROT.

**Yet the sources of most of these treebanks already contain the information.** Filling `DEPS` would only require converting it, with no new annotation.

| UD treebank | Source | How the source records sharing | What would need to be done |
|---|---|---|---|
| Latin PROIEL, Ancient Greek PROIEL, Gothic PROIEL, Old Church Slavonic PROIEL, Old East Slavic TOROT | PROIEL format (XML), same scheme for all these languages | The shared dependent depends on one conjunct, and the other conjunct has a secondary edge (`slash`) to it, with its relation. In Latin: 286 `obj`, 1,490 `sub` and 522 `adv` edges on conjuncts (§ 4.3). | Convert each secondary edge between conjuncts into a `DEPS` relation. |
| Latin Perseus | LDT (Perseus), Prague style | The shared dependent depends on the conjunction (`COORD`), conjuncts carry `_CO`. In Latin: 412 subjects, 69 objects and 149 adverbials shared across 1,885 verb coordinations (§ 4.3). | Link each dependent of the conjunction to all its conjuncts in `DEPS`. |
| Ancient Greek Perseus | AGDT (Perseus), same scheme as the LDT | Same encoding, through the conjunction node. Not counted here. | Same conversion as for the LDT. |
| Latin ITTB | IT-TB, Prague style (guidelines shared with the LDT) | Same encoding in the original source. Not checked here. | Same conversion, if the source is available. |
| Latin CIRCSE, LLCT, UDante; Ancient Greek PTNK | Annotated directly in UD, or source not checked | No information to take over. | New annotation, following CO-9. |

For Latin this applies to four of the six UD treebanks: PROIEL and Perseus (checked on the original data), ITTB (to be checked), and not CIRCSE, LLCT or UDante. The other languages cited in § 5.3 (Czech, Arabic, Slovak, Lithuanian, Tamil) made this conversion from a Prague-style source (Droganova and Zeman 2019). The ancient languages never did, although their sources lend themselves to it just as well.

**Consequence for the standard.** For PROIEL and the LDT, CO-9 can be applied without annotation: the conversion restores information the original annotators had already recorded. Only corpora annotated directly in UD, including adnotationes-latinae, need new annotation.

### 5.5 What emerges

1. Everyone agrees: the basic UD tree loses the information, and it cannot be derived automatically.
2. The Latin sources (LDT, PROIEL) recorded sharing, and the conversion to UD lost it. The same holds for Ancient Greek, Gothic, Old Church Slavonic and Old East Slavic (§ 5.4).
3. Three solutions exist:
    - structure, with the conjunction as head (Prague) or bubbles;
    - an extra edge, through PROIEL's secondary edges or UD's enhanced layer;
    - an extra label (Popel et al.).

   Within UD, only the enhanced layer (`DEPS`) is standard.
4. Where the distinction exists, it comes from manual annotation or from a Prague-style source. Automatic systems reach a precision of about 0.9 on core arguments.
5. Attachment of the shared dependent wavers between the first conjunct (UD rule) and the nearest one (PROIEL, Gerdes and Kahane, actual practice of the Latin UD treebanks).

## 6. The rule adopted

The standard keeps the basic UD tree and records sharing in the enhanced layer. The wording is that of [CO-9](coordinatio.md#rule), and [CO-4](coordinatio.md#rule) specifies that the shared dependent goes to the first conjunct wherever it stands (*nutrit et fouet eam*: *eam* → *nutrit*).

**Implementation.** For the model that annotates the corpus, the simplest is a value `commun:ID,ID` in the NOTE column, placed on the shared argument, listing the other conjuncts that share it. Example: `commun:13` on *bellum* if *intulit* is word 13. A script then converts it into `DEPS`. For the LDT and PROIEL, propagation can be taken from the original data (§ 4.3) instead of being redone. The same is true for Ancient Greek, Gothic, Old Church Slavonic and Old East Slavic (§ 5.4).

**Why not attachment to the nearest conjunct.** It is more natural (Gerdes and Kahane), and it is the majority practice. But it contradicts the UD rule, it would make the corpus diverge from CIRCSE in principle, and it does not remove the ambiguity: without a mark of inheritance, an object under the second verb would remain ambiguous. Sharing must be marked anyway, and the UD rule is unambiguous. It is therefore kept for the tree.

**Why only core arguments.** Adverbials placed before the first conjunct are the main source of error for propagation systems (Nivre et al. 2018). Their scope (*tum uenit et uidit*) is often a matter of interpretation, and the UD enhanced layer does not require it.

## References

- Bamman, D., Passarotti, M., Crane, G. and Raynaud, S. (2007). *Guidelines for the Syntactic Annotation of Latin Treebanks*, v. 1.3.
- Bouma, G., Seddah, D. and Zeman, D. (2020). Overview of the IWPT 2020 Shared Task on Parsing into Enhanced Universal Dependencies. *IWPT 2020*, p. 151-161. <https://aclanthology.org/2020.iwpt-1.16>
- Droganova, K. and Zeman, D. (2019). Towards Deep Universal Dependencies. *DepLing 2019*. <https://aclanthology.org/W19-7717>
- Gerdes, K. and Kahane, S. (2015). Non-constituent coordination and other coordinative constructions as Dependency Graphs. *DepLing 2015*, p. 101-110. <https://aclanthology.org/W15-2113>
- Bouma, G. (2018). Comparing two methods for adding Enhanced Dependencies to UD treebanks. *TLT 17* (cited from Droganova and Zeman 2019, not read).
- Haug, D. and Jøhndal, M. (2008). Creating a Parallel Treebank of the Old Indo-European Bible Translations. *LaTeCH 2008*.
- Kahane, S. (1997). Bubble trees and syntactic representations. *MOL 5*.
- Nivre, J., Marongiu, P., Ginter, F., Kanerva, J., Montemagni, S., Schuster, S. and Simi, M. (2018). Enhancing Universal Dependency Treebanks: A Case Study. *UDW 2018*, p. 102-107. <https://aclanthology.org/W18-6012>
- Nyblom, J., Kohonen, S., Haverinen, K., Salakoski, T. and Ginter, F. (2013). Predicting Conjunct Propagation and Other Extended Stanford Dependencies. *DepLing 2013*, p. 252-261. <https://aclanthology.org/W13-3728>
- Patejuk, A. and Przepiórkowski, A. (2018). From Lexical Functional Grammar to Enhanced Universal Dependencies. *UDW 2018* (cited from Droganova and Zeman 2019, not read).
- Popel, M., Mareček, D., Štěpánek, J., Zeman, D. and Žabokrtský, Z. (2013). Coordination Structures in Dependency Treebanks. *ACL 2013*, p. 517-527. <https://aclanthology.org/P13-1051>
- Schuster, S. and Manning, C. D. (2016). Enhanced English Universal Dependencies: An Improved Representation for Natural Language Understanding Tasks. *LREC 2016*. <https://aclanthology.org/L16-1376>
- Shi, T. and Lee, L. (2021). Transition-based Bubble Parsing: Improvements on Coordination Structure Prediction. *ACL 2021*. <https://arxiv.org/abs/2107.06905>
- Tesnière, L. (1959). *Éléments de syntaxe structurale*, ch. 143-145.
- Universal Dependencies, [conj](https://universaldependencies.org/u/dep/conj.html) and [Enhanced Dependencies](https://universaldependencies.org/u/overview/enhanced-syntax.html).
