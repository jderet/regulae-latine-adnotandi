# Particles and connectives

*nam*, *enim*, *autem*, *igitur*, *ergo*, *itaque*, *uero*, *tamen*, *at*, *scilicet*: these words link a sentence to what precedes it, or express the speaker's attitude. Pinkster distinguishes three kinds:

- coordinators (*et*, *sed*, *at*), which also link sentences;
- connectives (*autem*, *nam*, *igitur*, *itaque*) and interactional particles (*enim*, *ergo*, *nempe*), which coordinate nothing;
- adverbs (*tamen*, *ceterum*, *certe*), which keep an adverbial use.

UD gives `cc` to coordinators, `discourse` to particles that play no role in the clause, and `advmod` to adverbs. The treebanks agree on the essentials. They diverge on:

- the category (`PART` or `ADV`);
- *at*, *tamen*, *igitur* and *ergo*;
- where to attach the particle when it is written inside a subordinate clause.

## Rule

!!! abstract "Standard"
    **PAR-1.** Coordinators keep their analysis when they link two sentences: *et*, *-que*, *atque*, *ac*, *nec*, *neque*, *aut*, *uel*, *sed*, *at*, *ast*, *atqui*, *uerum* and *ceterum* ("but", "for the rest"). They are `CCONJ` and depend as `cc` on the predicate of the clause they introduce ([CO-2](coordinatio.md#rule)). At the start of a sentence, that predicate is the root.

    **PAR-2.** Connectives and interactional particles are `PART` and depend as `discourse` (PAR-3): *nam*, *namque*, *enim*, *etenim*, *autem*, *igitur*, *itaque*, *ergo*, *quippe*, *nempe*, *quidem*, *equidem*, *ne* (*nae*) "indeed", and connective *uero*. They are never `cc` or `advmod`. *uerum* "but" is a coordinator (PAR-1). Three words also have another use:

    - *uero* is the adverb `ADV` `advmod` "truly" when it is not a connective: when it forms an answer or an affirmation on its own, with or without *immo*, *ita*, *hercle* (*uero*, *immo uero*, *ita uero*), and whenever it follows a coordinator or a connective in the same clause (*sed uero*, *at uero*, *et uero*, *an uero*). Elsewhere, postposed, it is the connective `PART` `discourse`;
    - *ergo* + genitive "because of" (*illius ergo*) is the postposition `ADP` `case` of the genitive;
    - *quippe* before *qui* or *cum* (*quippe qui*, *quippe cum*) stays `PART` `discourse` and depends on the predicate of the subordinate clause it precedes (PAR-3).

    **PAR-3.** A sentence connective depends on the predicate of the sentence it links to the previous one, that is, the main predicate. This holds even when it is written in second position inside an initial subordinate clause or inside a constituent (*cum autem uenisset*, *si enim*, *in eo autem*). Other placements:

    - in a coordinated clause, it depends on that conjunct's predicate;
    - in a subordinate clause placed after its main clause, it depends on the subordinate predicate;
    - in a verbless clause, it depends on the promoted head ([ELL-1](ellipsis.md#rule)).

    **PAR-4.** Linking adverbs are `ADV` `advmod` of the predicate: *tamen*, *contra*, *nihilominus*, *porro*, *praeterea*, *proinde*, *item*, *itidem*, *ideo*, *idcirco*, *propterea*, *ita*, *sic*. So are adverbs of attitude: *certe*, *profecto*, *sane*, *scilicet* "naturally", *uidelicet*, *fortasse*, *forsitan*, *immo*. Adverbs of time and place follow [LT-3](loca-tempora.md#rule) (*tum*, *deinde*, *postea*: `advmod:tmod`).

    **PAR-5.** A restatement introduced by *id est*, *hoc est*, *scilicet*, *uidelicet* or *nempe* ("that is", "namely") depends on what it restates: as `appos` if it is nominal, as `parataxis` if it is a clause. The marker depends on the restatement:

    - *scilicet* and *uidelicet* are `ADV` `advmod`; *nempe* is `PART` `discourse` (PAR-2);
    - *id est* and *hoc est* are fixed expressions: *id* (or *hoc*) is the head, *est* depends on it as `fixed`, and the whole is `advmod`.

    **PAR-6.** When a sentence has several particles (*sed tamen*, *at enim*, *et quidem*), each gets its own analysis, and all depend on the same predicate. In *nam et*, *et* "also" is not a connective but an emphasizing particle: it is `ADV` `advmod:emph` of the word in its scope ([FOC-1](focus.md#rule)). They do not depend on one another.

    **PAR-7.** Particles (`PART`). An invariable word that is neither a preposition (`ADP`), nor a coordinator (`CCONJ`), nor a subordinator (`SCONJ`), nor an interjection (`INTJ`) is `PART` if it is not part of the content of its clause: it has a fixed place (first, second, or right after its scope), it never hosts an enclitic (*-ne*, *-que*), it never forms an answer on its own, and it can be neither negated nor questioned. Otherwise it is `ADV` (*tamen*, *contra*, *ideo*, *certe*, *profecto*, *etiam*, *solum*). This rule adds no word beyond the closed lists of the pages, which are, for the whole standard:

    - negation: *non*, *haud*, adverbial *ne* ([NEG-1](negatio.md#rule)), *nec* "not even" ([NEG-5](negatio.md#rule));
    - questions: *-ne* ([INT-2](interrogatio.md#rule)), *num*, *nonne*, *numquid*, *ecquid*, *utrum*, *utrumne*, and *an* when it opens a simple question ([INT-3](interrogatio.md#rule));
    - connectives and interactional particles: the list in PAR-2;
    - emphasis: *quoque* ([FOC-2](focus.md#rule));
    - connective *quod* (*quod si*, [FIX-4](fixed.md#rule));
    - *cumque*, *libet*, *uis* split off by tmesis ([ORD-5](ordo.md#rule)).

    Negators are `PART` by UD convention (`Polarity=Neg`), although *non* can form an answer.

**Tests.**

1. Coordinator or connective? A coordinator opens its clause. A connective either comes second, after the first constituent (*autem*, *enim*, *igitur*, *uero*, *quidem*), or can follow a coordinator in the same clause (*sed autem*, *et enim*, *at uero*). A word that passes either test is not `cc`.
2. `discourse` or `advmod`? Check whether the word can be negated or questioned along with the rest of the clause. *tamen* can (*non tamen*), hence `advmod`. *autem*, *enim* and *igitur* cannot, hence `discourse`.
3. `PART` or `ADV`? Try attaching *-ne* to the word (*tamenne*), moving it to the end of the clause, or putting another connective before it (*sed tamen*, *itaque ideo*). If any of these is possible, it is an adverb (PAR-4). A word that accepts none of them is a particle (PAR-2, PAR-7).
4. Restatement or coordination? If the second element refers to the same thing as the first, more precisely, it is a restatement (PAR-5). If it adds something else, it is a coordination ([CO-1](coordinatio.md#rule)).

**Grounds.**

- *et* in the sense of *etiam* is an additive emphasizing particle, distinct from the connective (II, § 19.1, § 22.21).
- Pinkster (II, ch. 24) studies the devices that link a sentence to the previous one (§ 24.14). He distinguishes three groups:
    - coordinators used between sentences, i.e. syndetic connexion (*-que*, *atque*, *et*, *nec*: § 24.15–24.20; *ast*, *at*, *atqui*, *sed*, *uerum*: § 24.23–24.29);
    - connectives: *autem* (§ 24.26), *ceterum* (§ 24.27), *uero* (§ 24.33), *nam* (§ 24.36), *namque* (§ 24.37), *etenim* (§ 24.38), *quippe* (§ 24.39), *igitur* (§ 24.43), *itaque* (§ 24.44);
    - interactional particles: *enim* (§ 24.40), *nempe* (§ 24.41), *ergo* (§ 24.45).
- *tamen* (§ 24.31), *nihilominus* (§ 24.32) and *contra* (§ 24.30) are described as adverbs.
- *autem* can follow *sed* in the same clause (§ 24.26).
- A connective's scope is the whole sentence, hence PAR-3.
- Epexegetic additions, which specify a word without a corresponding conjunct, are described in § 19.67.
- The boundary between `PART` and `ADV` (PAR-2, PAR-4, PAR-7) follows Pinkster's criteria:
    - **Adverb and particle.** Pinkster (I, § 3.22) keeps the name "particles" for invariables other than adverbs. Adverbs have "sentence valence": they can answer a question on their own. They also have a free position. Connectors (§ 3.25), interactional particles (§ 3.26: *enim*, *ergo*, *nempe*) and focus particles (§ 3.27) have neither. In *On Latin Adverbs* (1972, ch. 8) he shows that *nam* and *enim* never form a sentence on their own, any more than *quidem*, *equidem*, *haud* and *ne* (pp. 137, 141). Question particles (*num*, *nonne*, *-ne*, *utrum*, *an*) "share no characteristics with most other words" of the adverb class (p. 138, n. 9).
    - **Four criteria.** In § 24.15 Pinkster separates linking adverbs from connectors and interactional particles by four criteria. An adverb is part of its clause and adds its lexical meaning to it. It can host an enclitic. It is mobile. It can occur in a subordinate clause that follows the main clause, and combine with a connector. Hence test 3, and PAR-4 for *tamen* (*tamenne*, *sed tamen*, final position: § 24.22), *contra* and *nihilominus*.
    - ***ergo*, *igitur*, *itaque*.** *On Latin Adverbs* (ch. 10) devotes a five-criterion demonstration to them. Together they contrast with the causal adverbs *eo*, *ideo*, *idcirco*, *propterea*: no correlative, use in *cur* questions, co-occurrence with *ideo*, absence from postposed subordinate clauses and from the second member of a coordination (pp. 155–161). Pinkster keeps this classification: *igitur* and *itaque* are connectors (§ 24.43–24.44), *ergo* an interactional particle like *enim* (§ 3.26, § 24.45). Making *igitur* `PART` and *ergo* `ADV`, as the treebanks do, separates two words the demonstration groups together. Hence *ergo* `PART`.
    - ***quippe*** is a connector close to *nam* (§ 3.25, § 24.39), hence `PART`.
    - ***ceterum*.** As a connector it takes first position, combines with no other connector, and "lacks the characteristic properties of adverbs", although dictionaries call it an adverb (§ 24.27). It also serves as an adversative coordinator, like *sed* and *uerum* (§ 19.61). Hence PAR-1.
    - ***uero*** has two uses (§ 24.33, "The adverb/connector vero"). The adverb asserts the truth of the content ("truly"): it is common in answers (*vero, inquam, Brute*, Cic. Brut. 300, cited in *On Latin Adverbs*, p. 140) and with *immo* and *hercle*. Alongside it there is a postposed adversative connector. The former has sentence valence and combines with *sed* (*sed vero*, § 24.33, ex. c; § 24.22, ex. b): it is an adverb. Hence the two cases of PAR-2.
    - ***nempe*** is an interactional particle (§ 3.26, § 24.41), hence `PART` in restatements too (PAR-5).
- UD defines `discourse` for words that play no syntactic role in the clause, and `cc` for coordinators.
- The treebanks use `discourse` for *nam*, *enim*, *autem* and *igitur* (95 % to 100 % of cases, CIRCSE aside).
- When the connective follows an initial subordinator, they attach it to the main predicate (PROIEL 188 vs 21, ITTB 1,238 vs 63, UDante 47 vs 19).

**Compared with adnotationes-latinae.** *nam*, *enim* and *autem* are `PART` `discourse`, as in that standard.

**Validated departure** (11 December 2026). The standard makes *igitur*, *ergo* (decision 15) and *itaque* (decision 38) `CCONJ` `cc`, "as in CIRCSE". This page makes them `discourse` connectives (PAR-2), for four reasons:

- Pinkster classes them as connectives, not coordinators (§ 24.43–24.45).
- They come second in their clause (test 1).
- CIRCSE has only ten of them, split evenly.
- All the other treebanks use `discourse` (ITTB: 3,304 *igitur* out of 3,384).

**Validated departures** (12 December 2026). That standard names neither *ergo* `ADV`, nor *quippe*, *uero* or *ceterum*. But the adnotationes pipeline and every treebank make these four words `ADV`. The changes:

- *ergo* and *quippe* become `PART` (PAR-2). The first goes against every treebank (*ergo* `ADV`: ITTB 1,053, PROIEL 419, UDante 157). The second goes against ITTB, PROIEL, Perseus and UDante. The reason is Pinkster's demonstration (1972, ch. 10; § 24.39, § 24.45).
- *uero* is `PART` as a connective, `ADV` as an adverb (PAR-2). The treebanks make it `ADV` in every case.
- *ceterum* "but" becomes `CCONJ` `cc` (PAR-1). The treebanks make it `ADV` `advmod` (CIRCSE 7, Perseus 6, ITTB 1).

## Summary

| Standard | *nam*, *enim*, *autem* | *igitur*, *itaque* | *ergo*, *uero* | *tamen* | *at* | *scilicet* "namely" |
|---|---|---|---|---|---|---|
| UD (general rule) | `discourse` | `discourse` | `discourse` | `advmod` | `cc` | — |
| [CIRCSE](../normes/circse.md) | `PART` `discourse` | `discourse` or **`CCONJ` `cc`** | `discourse` or **`cc`** | `ADV` `advmod` | `CCONJ` `cc` | `ADV` `advmod` |
| [Perseus](../normes/perseus.md) | `PART` `discourse` | *igitur* `PART` `discourse`; *itaque* **`ADV` `advmod`** | `ADV` `discourse` | `ADV` `advmod` | `CCONJ` `cc` | `ADV` `advmod` |
| [PROIEL (UD)](../normes/proiel-ud.md) | **`ADV`** `discourse` | `ADV` `discourse` | `ADV` `discourse` | **`ADV` `discourse`** | **`ADV` `discourse`** | `ADV` `advmod` |
| [ITTB](../normes/ittb.md) | `PART` `discourse` | `PART` `discourse` | `ADV` `discourse`; sometimes `advcl` | `ADV` `advmod` | `CCONJ` `cc` | **`CCONJ` `cc`** of a `conj:expl` |
| [LLCT](../normes/llct.md) | `PART` `discourse` | `PART` `discourse` | `ADV` `discourse` | `ADV` `advmod` | (the preposition *ad*) | — |
| [UDante](../normes/udante.md) | `PART` `discourse` | `PART` `discourse` | `ADV` `discourse` | `ADV` `advmod` | `CCONJ` `cc` | **`CCONJ` `cc`** of a `conj:expl` |
| [adnotationes-latinae](../normes/adnotationes.md) | `PART` `discourse` | **`CCONJ` `cc`** | *ergo* **`CCONJ` `cc`** | not specified | not specified | not specified |

### Points of divergence

- **Category.** PROIEL makes every connective `ADV`. The other treebanks reserve `PART` for *nam*, *enim*, *autem*, *igitur*, *namque* and *quidem*, and leave *ergo* and *uero* as `ADV`.
- ***tamen*.** It is `advmod` everywhere except PROIEL, which makes it `discourse` (191 cases on the root).
- ***at*.** It is a coordinator everywhere except PROIEL (`ADV` `discourse`, 172 cases). In LLCT, *at* is a spelling of the preposition *ad* (`ADP` `case`).
- ***igitur*, *ergo*, *itaque*.** CIRCSE makes half of them `CCONJ` `cc`. ITTB sometimes makes *ergo* and *uero* the head of an elliptical clause (`advcl`, 80 and 59 cases).
- ***scilicet*.** ITTB and UDante make the restatement a `conj:expl` conjunct and *scilicet* its `cc` (537 and 57 cases). The other treebanks leave *scilicet* as an adverb.
- **Attachment.** When the connective follows an initial subordinator (*cum autem*), most treebanks attach it to the main predicate. Perseus and LLCT tend to attach it to the subordinate clause (5 cases out of 7, 1 out of 1).

## Frequencies

Each connective from a closed list is counted: *nam*, *namque*, *enim*, *etenim*, *autem*, *igitur*, *itaque*, *ergo*, *uero*, *tamen*, *at*, *ceterum*, *quippe*, *nempe*. *at* as a preposition in the charters is left out.

Analysis: category and relation.

--8<-- "particulae-frequences.en.md"

## Examples

The highlighted word is the connective. The selection favours *tamen*, *uero*, *ergo*, *itaque* and *at*, on which the treebanks diverge. The last three examples show:

- *at* as `ADV` `discourse` in PROIEL;
- *ergo* as `CCONJ` `cc` in CIRCSE;
- *uero* as the head of an elliptical clause in ITTB.

--8<-- "particulae-exemples.en.md"
