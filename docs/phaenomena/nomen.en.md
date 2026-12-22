# The noun phrase

*urbs Roma*, *Chrysopolim, urbem in Arabia*, *piscatores hominum*, *uir summa uirtute*, *multi militum*, *nihil noui*, *amor in patriam*, *nos consules*: a noun can have several kinds of dependent:

- another noun in the same case (apposition);
- a genitive;
- an ablative of quality;
- a prepositional phrase.

UD gives `nmod` to every nominal dependent of a noun, and `appos` to the second of two nouns that refer to the same entity. The treebanks agree on the genitive (`nmod`, over 95 % everywhere). They diverge on apposition (`appos`, `nmod`, `flat`), on the head of appositions, and on pronoun genitives.

## Rule

!!! abstract "Standard"
    **NOM-1.** Every nominal dependent of a noun is `nmod`, with no subtype, whatever its meaning. This covers:

    - the genitive of possession, subject, object, part, quality, definition and material (*piscatores hominum*, *amor patriae*, *uir magni ingenii*, *urbs Romae*);
    - the ablative of quality (*uir summa uirtute*);
    - the adnominal dative;
    - the prepositional phrase (*amor in patriam*, *liber de amicitia*).

    Genitives of *is*, *ille*, *hic* fall under [POS-1](possessiuus.md#rule) (`nmod`), possessives under [POS-2](possessiuus.md#rule) (`det`).

    **NOM-2.** In a partitive phrase, the quantity word is the head: *multi militum*, *pars exercitus*, *nihil noui*, *quis nostrum*, *unus ex illis*, *duo milia passuum*, *satis pecuniae* ([OBQ-4](obliqui.md#rule)). The genitive, or the phrase with *ex* / *de*, is `nmod` of that word, and that word carries the relation of the phrase. After a superlative or an adjective (*fortissimi omnium*, *primus omnium*), the partitive genitive is `obl` of the adjective.

    **NOM-3.** Two nouns in the same case that refer to the same entity, with no conjunction or copula, form an apposition: *urbs Roma*, *Tarquinius rex*, *flumen Rhenus*, *Petrus apostolus*, *dominus Iesus*. The first is the head, and the second depends on it as `appos`, whatever the order of common and proper noun.

    A detached apposition (*Chrysopolim cepere, urbem in Arabia*) is also `appos` of the noun it takes up, even at a distance. A place name after *in loco*, *in uico*, *in fundo* (*in loco Padule*) is `appos`.

    **NOM-4.** Exceptions to NOM-3:

    - the parts of a multiword proper name (*Marcus Tullius Cicero*) are `flat:name` (see the proper names page);
    - a noun limited to the time of the action (*consul*, *puer*, *dux*, "when he was consul") is a secondary predicate, `advcl:pred` of the verb ([PRD-1](praedicatiuum.md#rule), test 3);
    - a noun in the same case that expresses a measure (*farinam libras quattuor*) is `nmod` (partitive apposition).

    **NOM-5.** A noun agreeing with an expressed personal pronoun (*nos consules*, *ego Lemiso*, *uos philosophi*) follows the same choice:

    - if it identifies the referent, it is `appos` of the pronoun;
    - if it is limited to the time of the action (*nos consules perferemus*, "as consuls"), it is `advcl:pred`.

    With an unexpressed subject the same test applies: the nominative noun is `nsubj` if it identifies the referent (*philosophi sumus exorti*, *Themistocles ueni*), and `advcl:pred` if it is limited to the time of the action (*quaestorem consul ornaram*, [PRD-1](praedicatiuum.md#rule)).

    **NOM-6.** An adverb that modifies a noun, a quantifier or a number in a noun phrase (*non ita multi*, *circiter mille*, *paene omnes*, *sane pauci*) depends as `advmod` on the word it modifies: *multi*, *mille* ([PRE-4](praepositiones.md#rule)), *omnes*, *pauci*. An adjective is `amod`, a participle `acl` ([PTC-1](participium.md#rule)).

    **NOM-7.** A clausal apposition is a noun phrase that comments on a whole clause (*rem non difficilem*, *id quod non spero*). It depends on that clause's predicate as `advcl:pred`: it is a secondary predicate whose subject is the fact itself. `appos` links two nominals only (NOM-3). An autonomous relative clause in this role (*quod non spero*) is likewise `advcl:relcl` ([REL-2](relativa.md#rule)).

    **NOM-8.** *partim* is `ADV`, `advmod` of the predicate of each member (*partim in pompa, partim in acie*). Followed by a partitive genitive of which it names a part (*eorum partim … uoluerunt*), it heads the phrase ([NOM-2](nomen.md#rule)) and takes the relation of its function (`nsubj`). The genitive is its `nmod`.

    **NOM-9.** Distributive terms. *alius alium*, *alter alterum*, *quisque*, *uterque* with a plural verb (*alius alium percontamur*, *pro se quisque pugnant*) say how the action is shared out within the subject: the nominative is `advcl:pred` of the verb ([PRD-1](praedicatiuum.md#rule)), and the other term keeps its function (*alium* `obj`). With a singular verb, the nominative is the subject (`nsubj`). When the parts spell out a noun in the same case (*classes, alteram Misenensem, alteram Rauennatem*), the first is `appos` of the noun (NOM-3) and the next ones `conj` of the first.

    **NOM-10.** Complements of an action noun. They keep the case or preposition they would have with the verb (*receptui signum*, *domum reditus*, *supplicatio dies quindecim*, *hanc rem curatio*), but depend on the noun as `nmod`, never as `obj` or `obl` (NOM-1). An adverb is `advmod` (NOM-6: *bis die frictio*, *deinceps anni*).

    **NOM-11.** Neuter, adverb of place or of quantity + genitive (*hoc noctis*, *id aetatis*, *quid noui*, *ubi terrarum*, *largiter auri*): the first word is the head, with the relation of its function, and the genitive is `nmod` (NOM-2). The same holds for *intus*, *foras*, *longe* and *altrinsecus* with a genitive (*intus aedium*): they stay `ADV` and are not `case`. Adverbial *id aetatis*, *id temporis* are `obl` or `obl:tmod`. An agreeing neuter adjective (*quid laetabile*, *nihil magnificum*) is `amod` of the pronoun. The adjectives *summus*, *medius*, *extremus*, *reliquus* "the top of, the middle of" (*summus mons*) are attributes of the noun, which stays the head.

    **NOM-12.** Enallage. An adjective that agrees with one noun but by sense qualifies another noun of the phrase (*Alexandri Phrygio sub pectore*, *angusti claustra Pelori*) is `amod` of the noun it agrees with. It is not attached to the other one. Likewise an attributive adjective worth a genitive (*pugna Cannensis*, *erilis filius*) stays `amod`.

**Tests.**

1. Apposition or complement? Pinkster's criteria (§ 11.80) are: same function, same case, same referent, and either noun can be removed without changing the structure. If all are met, it is `appos`. If the nouns differ in case, it is `nmod`.
2. Apposition or secondary predicate? If it can be paraphrased by "when he was…" or "as…", it is `advcl:pred`. Otherwise it is `appos`.
3. Head of a partitive? The head is the word that agrees with the verb or carries the case the sentence requires. In *multi militum ceciderunt*, it is *multi*.

**Grounds.**

- Pinkster (I, § 11.79–11.90) defines nominal apposition by four criteria (§ 11.80): same function, either element can be omitted, same referent, and hence same case. This is test 1.
- He distinguishes several kinds of apposition:
    - restrictive apposition, i.e. proper name + noun of office or kinship (§ 11.81);
    - non-restrictive apposition (§ 11.82);
    - apposition with an unexpressed first or second person (§ 11.86), hence NOM-5;
    - partitive apposition of measure nouns (§ 11.88);
    - clausal apposition (§ 11.90), hence NOM-7. The standard departs from the name: UD restricts `appos` to two nominals, and a phrase that judges a fact is its predicate.
- The order *urbs Roma* is by far the more common (over 150 to 1, § 11.81), but the order is free. So that the rule does not depend on meaning, NOM-3 always takes the first noun as head, as UD requires.
- Adnominal arguments of verbal nouns (*amor patriae*, *amor in patriam*) are described in § 11.70–11.74. The ambiguity between secondary predicate and apposition is discussed in § 21.21.
- UD defines `appos` as a noun that immediately follows another noun and defines or modifies it. The relation always goes from left to right. `nmod` covers every other nominal dependent of a noun.
- All six treebanks annotate the adnominal genitive as `nmod` (CIRCSE 1,044 out of 1,048, ITTB 15,895 out of 16,439).
- For Pinkster, *partim* "partly" shares some features of the noun *pars*: it can take a partitive genitive and trigger plural agreement (I, § 13.38: *eorum partim … voluerunt*); hence NOM-8. The treebanks make it `ADV` `advmod` (ITTB 14 times, PROIEL 11).
- NOM-9 follows I, § 5.26, 11.85 and 13.11, and II, § 21.23. NOM-10 follows I, § 11.65–11.72. NOM-11 follows I, § 11.13, 11.59–11.60 and 11.77. *intus aedium* (Apul. *Met.* 8.29.6) and the adverbs used in the same way are described in I, § 12.27.
- NOM-12 follows I, § 11.78 (Lucr. 1.474; Verg. *Aen.* 3.411): the adjective is transferred to the other noun, which Pinkster regards as a matter of style.

**Compared with adnotationes-latinae.** **Validated departure** (11 December 2026). That standard makes a noun agreeing with a pronoun or with an unexpressed subject `xcomp`, "never `appos`" (*nos consules perferemus*, *ego uideo consul*, *te imperatorem desiderant*). NOM-5 applies the secondary-predicate test instead, like [PRD-1](praedicatiuum.md#rule) and [OC-2](complementum-obiecti.md#rule): `advcl:pred` if the noun is limited to the time of the action; if it identifies the referent, `appos` of the pronoun or, without a pronoun, `nsubj`; never `xcomp`. Pinkster treats these nouns as appositions (§ 11.86) or secondary predicates, not as complements required by the verb.

## Summary

| Standard | adnominal genitive | *urbs Roma* | *Petrus apostolus* | *in loco Padule* | *multi militum* |
|---|---|---|---|---|---|
| UD (general rule) | `nmod` | `appos`, head on the left | `appos` | `appos` | head = quantity |
| [CIRCSE](../normes/circse.md) | `nmod` | `appos` or `flat` | `appos` | — | `nmod` |
| [Perseus](../normes/perseus.md) | `nmod` | `appos`; often **`nmod`** or **`flat:name`** | `appos` | — | `nmod` |
| [PROIEL (UD)](../normes/proiel-ud.md) | `nmod`; **`det`** for *eius*, *eorum* | `appos` (673); sometimes **`flat:name`** | `appos` | — | `nmod` |
| [ITTB](../normes/ittb.md) | `nmod` | **`nmod`** (523) or `flat` | `nmod` | — | `nmod` |
| [LLCT](../normes/llct.md) | `nmod` | `appos` (4,439) or **`nmod`** (4,192) | `appos` | **`flat`** | `nmod` |
| [UDante](../normes/udante.md) | `nmod` | `nmod`, `flat` or `appos` | `appos` or `flat` | — | `nmod` |
| [adnotationes-latinae](../normes/adnotationes.md) | `nmod` | not specified | not specified | not specified | not specified |

### Points of divergence

- **Apposition.** Two adjacent nouns in the same case are:
    - `appos` in PROIEL, CIRCSE and half of LLCT;
    - `nmod` in ITTB (523 cases) and in the other half of LLCT (4,192);
    - often `flat` or `flat:name` in Perseus, UDante and LLCT, which then treat the common noun as part of the proper name.
- **Head.** For a common noun and a proper noun adjacent in the same case, every treebank usually takes the first word as head (PROIEL 414 vs 17, UDante 47 vs 1). LLCT is the exception one time in ten (616 cases out of 6,567 headed on the right).
- **Pronoun genitives.** PROIEL tags the genitives *eius*, *eorum* as `det` (950 cases). The other treebanks use `nmod`, which POS-1 follows.
- **Adnominal ablative and dative.** These are rare. Most treebanks use `nmod`; ITTB and UDante use `obl`, as if they depended on the verb.

## Frequencies

Each nominal dependent (`NOUN`, `PROPN`, `PRON`) of a noun is counted, without a preposition. Three cases are distinguished:

- same case as the head, at most two words away, with a relation other than `conj`, `nsubj` or `det` (a likely apposition);
- genitive;
- ablative or dative.

Analysis: relation.

--8<-- "nomen-frequences.en.md"

## Examples

Highlighted words are the dependent and the noun it depends on. The selection favours appositions. The last three examples show:

- an apposition as `nmod` in ITTB;
- a pronoun genitive as `det` in PROIEL;
- *in loco Padule* as `flat` in LLCT.

--8<-- "nomen-exemples.en.md"
