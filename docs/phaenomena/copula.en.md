# Copula: *sum*

*Gallia est omnis diuisa*, *uita breuis est*, *Caesar consul erat*: the verb *sum* links a subject to a predicate (adjective, noun, pronoun, prepositional phrase, adverb). It is also an auxiliary (*amatus est*, *delenda est*) and can have a full meaning (*est deus*, "God exists"). The question is which word heads the copular clause: the verb or the predicate.

## Rule

!!! abstract "Standard"
    **COP-1.** *sum* (UPOS `AUX`, lemma *sum*) is `cop` whenever it has a predicate and is not an auxiliary (COP-3). The predicate is the head of the clause. It carries the subject (`nsubj`), the negation, the adjuncts and the clause's own relation in the sentence. The predicate may be:

    - a noun or pronoun in the nominative (*Caesar consul erat*);
    - an adjective, an adjectival participle, a quantifier or a numeral;
    - a genitive of quality or of belonging (*haec sunt ingenii*);
    - a predicative dative (*cordi est*);
    - an ablative of quality (*tam firmo pectore est*);
    - an adverb of state (*ita est*, *palam est*) or of manner (*bene est*);
    - a place expression (*Romae est*, *in conuiuio fuit*);
    - a possessive dative (*est mihi liber*: *mihi* is the head, *liber* `nsubj`).

    **Several candidates.** A clause has only one predicate. When several constituents from the list are present, the first one in the following order is the predicate, and the others depend on it:

    1. a subject complement: noun or pronoun in the nominative, adjective, adjectival participle, quantifier, numeral, genitive, predicative dative, ablative of quality, or adverb of state (*ita*, *sic*, *palam*, *clam*, *frustra*, *impune*, *praesto*). A place expression is then an adjunct of the subject complement, as `obl:lmod` ([LT-1](loca-tempora.md#rule)): *Caesar Romae consul erat*: *consul* is the head, *Romae* `obl:lmod` of *consul*. A dative required by the adjective depends on it as `obl:arg` ([OBQ-4](obliqui.md#rule)): *mihi carus est*: *carus* is the head;
    2. otherwise, a place expression. An adverb of behaviour (*comiter*, *iucunde*, *libenter*) depends on it as `advmod`: *in conuiuio comiter fuit*: *conuiuio* is the head;
    3. otherwise, a possessive dative. An adjective or ablative of quality describing the subject is an attribute of the subject: *Samia mihi mater fuit* "I had a Samian mother": *mihi* is the head, *mater* `nsubj`, *Samia* `amod` of *mater*;
    4. otherwise, an adverb of manner (*bene est*).

    A possessive dative that is not the predicate is `obl` of the predicate ([OBQ-3](obliqui.md#rule)). A candidate that depends on another one is not the predicate: a genitive or ablative complementing a noun (*uir magni ingenii est*: *uir* is the head), a dative required by an adjective. Between an agreeing adjective (or adjectival participle) and noun, the adjective is the predicate. Between two nouns in the nominative, the subject is the definite one (proper name, pronoun, noun with a determiner); failing that, the first of the two is the predicate (as in [SV](sine-verbo.md#rule), test 2).

    **COP-2.** *sum* is the head (still `AUX`) only when it has no predicate at all. This is the existential use: *fuit olim senex*, *est deus*, *sunt qui dicant*. A time adjunct (*olim*) does not count as a predicate. *sum* is also the head when its subject complement is a relative clause without an antecedent (*hoc est quod uolo*): the relative depends on it as `xcomp:relcl` ([REL-2](relativa.md#rule)).

    **COP-3.** Auxiliary *sum*. It is `aux:pass` in the perfect passive (*laudatus est*) and in the obligative periphrasis (*delenda est*). It is `aux` in the perfect of deponents (*locutus est*) and in the periphrastic future (*facturus est*). The verb form is the head. COP-3 overrides COP-1: when *sum* is an auxiliary, a place expression, an ablative or a dative depends on the verb form and is not a predicate (*Romae occisus est*: *occisus* is the head, *Romae* depends on *occisus*).

    **COP-4.** Only *sum* is a copula. *fio*, *uideor*, *maneo*, *euado*, *nascor*, *appellor* and *dicor* are full verbs: they are heads, and their complement is `xcomp`.

    **COP-5.** A name with *nomen est* (*nomen mihi est Phronesium*, *cui Veterum nomen est*): the name given is the predicate, hence the head, whether it agrees with *nomen* (nominative), agrees with the person (dative) or is in the genitive. *nomen* is its `nsubj` and the person in the dative its `obl` ([OBQ-3](obliqui.md#rule)). This rule overrides the order of COP-1, which would make the proper name the subject. With *nomen do*, *indo*, *impono* (*Gelasimo nomen mi indidit*), *nomen* is `obj`, the person `obl:arg`, and the name given is `xcomp` of the verb, whatever its case ([OC-6](complementum-obiecti.md#rule)); in the passive, *nomen* is `nsubj:pass`.

    **COP-6.** Cleft sentences. *Charilaus fuit qui uenit*, *quis est qui reuocat?*: the subject complement of *sum* is an autonomous relative clause; *sum* is the head (COP-2), the highlighted term is `nsubj` and the relative is `xcomp:relcl`. The same holds for *hoc est quod*, *quid est quod*, *quid est cur* "that is why, why on earth", where *quod* is an adverbial accusative of the relative pronoun, `obl` in its own clause. If the relative only says what sort of person or thing exists (*nemo est qui nesciat*, *nihil est quod timeas*, subjunctive), it is `acl:relcl` of the pronoun ([REL-1](relativa.md#rule)). If the highlighted term is an adverb or an adjunct phrase (*non temere est quod coruos cantat*, *iam diu est cum…*, *tertius dies est quod…*, *inde est quod*), it is the predicate, hence the head, *est* is `cop`, and the *quod* or *cum* clause is `csubj`, with its subordinator as `mark`.

    **COP-7.** *sum* + participle. If the participle is `ADJ` under [PTC-5](participium.md#rule) (*sapiens est*, *patiens est*, *doctus est*, *paratus est*), *sum* is `cop` (COP-1). If it is `VERB`, the sequence is a single verbal expression: the participle is the head, and *sum* is `aux` with a present participle (*bibentes sunt*, *erat docens*), `aux:pass` or `aux` with a perfect participle (COP-3). In the perfect passive, *sum* stays `aux:pass` in all its tenses (*laudatus fui*, *deletum fuisse*), including the infinitive *fore* (*dices deceptum fore*).

**Tests.**

1. Participle with *sum*: its category decides, and it follows the same procedure as without *sum* ([PTC-5](participium.md#rule), [LD-4](../lemmatisatio/subordinata.md#4-regles)). If it is `VERB`, *sum* is an auxiliary (COP-3): this always holds for a future participle, a gerundive, a deponent, or a participle with an *ab* agent (*urbs a Gallis capta est*, *cras profecturus est*, *porta a seruo aperta est*). If it is `ADJ`, *sum* is a copula (COP-1): *doctus est* "he is learned", *porta aperta est* "the door is open", *notum est*.
2. An ablative or prepositional phrase with non-auxiliary *sum* is a predicate (COP-1), unless a higher-ranking candidate is present: it is then an adjunct of that candidate (*Caesar Romae consul erat*). It is an adjunct of existential *sum* only when it answers "when?" or "why?".
3. Inside an infinitive clause (*Orestem se esse*) the same rules apply: *Orestem* is the head, *se* `nsubj`, *esse* `cop`.
4. A dative and an adjective with *sum*. If the adjective requires the dative (*carus*, *similis*, *utilis*, *amicus*), the adjective is the predicate (rank 1). Otherwise, if the clause can be rendered with *habeo* and the adjective as an attribute (*Samia mihi mater fuit* ⇒ *Samiam matrem habui*), it is a possessive dative (rank 3). When in doubt, the adjective is the predicate.

**Grounds.**

- Pinkster (*Oxford Latin Syntax* I, § 4.91–4.97) separates these uses of *sum*:
    - the copula, with a subject and a subject complement as arguments (§ 4.92; table 9.6 in § 9.21 lists what can be a subject complement);
    - the auxiliary: perfect passive, perfect of deponents, periphrastic future and the obligative periphrasis (§ 4.93);
    - existential *sum* (§ 4.94);
    - *sum* with an adverb (§ 4.95);
    - the copular verbs *fio* and *maneo* (§ 4.97).
- Pinkster treats *sum* with a place (§ 4.42) and *sum* with a possessive dative (§ 4.26) separately.
- UD requires the predicate to be the head, with *sum* as its `cop` dependent. It allows a single copula per language.
- For place and dative, the standard does not follow Pinkster's distinction of meaning, for two reasons:
    - most treebanks make *sum* `cop` there. For place: ITTB 1,926 against 183, PROIEL 410 against 75, CIRCSE 10 against 0, UDante 50 against 0;
    - above all, a clause must have the same tree whether or not *sum* is written (see [Verbless clauses](sine-verbo.md)).
- The order of candidates follows Pinkster's analysis. These uses of *sum* are distinct (§ 4.92, end), and a clause realises only one of them: when two candidates are present, one is an argument and the other an adjunct.
    - **Rank 1 before rank 2.** Place is not among the subject complements of table 9.6 (§ 9.21), and a place adjunct can go with any type of state of affairs (§ 10.3). Pinkster thus lists *Is apud scortum corruptelae est liberis* (Plautus, *As.* 867) among predicative datives used as subject complements (§ 9.34): *apud scortum* is an adjunct there. Adverbs of state (*ita*, *sic*, *palam*, *frustra*, *impune*, *praesto*) are true subject complements (§ 9.36).
    - **Rank 2 before adverbs of behaviour.** In *cum in conuiuio comiter et iucunde fuisses* (Cic. *Deiot.* 19), *sum* means "to be somewhere" because of *in conuiuio* (§ 4.95). Adverbs derived from adjectives that describe behaviour are manner adjuncts there (§ 9.36).
    - **Rank 3 and test 4.** Pinkster lists *Samia mihi mater fuit* (Terence, *Eun.* 106) and *sunt mihi bis septem praestanti corpore Nymphae* (Virgil, *Aen.* 1.71) among possessive datives (§ 4.26): the adjective and the ablative of quality describe the subject. He compares the construction with *habeo* (§ 4.26), hence the test.
    - **Complement of the subject complement.** The valency of *sum* plus its subject complement is that of the subject complement (§ 4.92: *dignus* with the ablative). An adjective's complement therefore depends on it.
    - Pinkster hesitates over an adverb on its own: he treats *bene fui* as two-place *sum* (§ 4.95), but takes several adverbs of this type as manner adjuncts (§ 9.36). The standard keeps the adverb as predicate when it is alone (rank 4).

COP-5 follows the appendix to § 13.18 (I), which gives the three agreement patterns of the name with *nomen est* and *nomen do*: the name says what the *nomen* is, so it is the complement. COP-6 follows II, § 22.12 (*Charilaus fuit qui…*, Liv. 8.25.10; *non temere est quod*, Pl. *Aul.* 624) and, for *hoc est quod* and *quid est cur*, II, § 15.14 and 18.39. *fore* with the perfect participle is described in I, § 7.75 (Pl. *St.* 610). COP-7 follows I, § 7.79: *sum* and the present participle form a complex verbal expression there; the medieval treebanks (ITTB, LLCT) use `aux`.

**Departures from Pinkster.** Two analyses knowingly depart from Pinkster: *sum* with a place or a possessive dative stays `cop` (COP-1), and *fio* with a perfect participle is not an auxiliary (COP-4). The reasons are summed up on the [Rules](../regulae.md#departures-from-pinkster) page.

**Compared with adnotationes-latinae.** The rule is the same. This page only spells out the participle test (since 22 December 2026, that of LD-4, with or without *sum*), the list of predicates and their order when there are several.

## Summary

| Standard | Head of *Caesar consul erat* | *sum* | Predicate | Periphrasis *delenda est* |
|---|---|---|---|---|
| UD (all treebanks) | the predicate *consul* | `cop` | head (carries `nsubj`) | see below |
| [CIRCSE](../normes/circse.md), [Perseus](../normes/perseus.md), [ITTB](../normes/ittb.md), [UDante](../normes/udante.md) | predicate | `cop` | head | gerundive is the head, *sum* is `aux:pass` |
| [PROIEL (UD)](../normes/proiel-ud.md) | predicate | `cop` | head | gerundive is the head, *sum* is **`cop`** |
| [LDT](../normes/ldt.md), [IT-TB](../normes/it-tb.md) | ***sum*** (`PRED`) | head | `PNOM` | *sum* is the head, gerundive `PNOM` (measured in LDT 2.1) |
| [PROIEL](../normes/proiel.md) | ***sum*** (`pred`) | head | `xobj`, with a secondary `xsub` edge to the subject | *sum* is the head, gerundive `xobj` |
| [adnotationes-latinae](../normes/adnotationes.md) | predicate | `cop` | head | gerundive is the head, *sum* is `aux:pass` |

UD thus reverses the analysis of the original formats: where the LDT and PROIEL make *sum* the predicate, UD treats it as a function word that depends on the predicate. This choice, shared by all UD languages, aligns Latin with languages that have no overt copula (*omnia praeclara rara*): a clause without *sum* has the same head as a copular clause. See [Verbless clauses](sine-verbo.md).

### What varies between UD treebanks

- **Only *sum* is a copula.** Verbs of state (*fio*, *uideor*, *maneo*, *appellor*) are full verbs, and their predicate is `xcomp`. No treebank uses `cop` for any verb other than *sum*.
- **Obligative periphrasis** (*delenda est*, *seruandum est*): *sum* is `aux:pass` everywhere except PROIEL, where it stays `cop`. LLCT has almost no occurrences.
- **`aux` auxiliary**: PROIEL uses it for the perfect of deponents (*polliciti sunt*) and the future participle (*facturus est*); ITTB and LLCT mostly for the Late and Medieval Latin periphrasis *sum* + present participle (*est habens*).
- ***sum* as head**: when nothing can be the predicate (*est deus*, *sunt qui dicant*), *sum* heads its clause. This accounts for 10 to 20 % of occurrences in PROIEL, ITTB and LLCT, far fewer in CIRCSE and Perseus.

## Frequencies

Analysis of every occurrence of the lemma *sum*: the relation of *sum*, or "head" when it governs its clause.

--8<-- "copula-frequences.en.md"

## Examples

The coloured words are *sum* and its head.

--8<-- "copula-exemples.en.md"
