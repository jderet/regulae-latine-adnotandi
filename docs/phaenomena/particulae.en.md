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
    **PAR-1.** Coordinators keep their analysis when they link two sentences: *et*, *-que*, *atque*, *ac*, *nec*, *neque*, *aut*, *uel*, *sed*, *at*, *ast*, *atqui*, *uerum* ("but"). They are `CCONJ` and depend as `cc` on the predicate of the clause they introduce ([CO-2](coordinatio.md#rule)). At the start of a sentence, that predicate is the root.

    **PAR-2.** Connectives and interactional particles depend as `discourse` (PAR-3):

    - `PART`: *nam*, *namque*, *enim*, *etenim*, *autem*, *igitur*, *itaque*, *quidem*, *equidem*, *nempe*;
    - `ADV`: *ergo*, *uero*, *quippe*, which also have a use as an adverb or a postposition (*uero* "truly", *illius ergo*).

    They are never `cc` or `advmod`. *uerum* "but" is a coordinator (PAR-1); *uero* is a connective.

    **PAR-3.** A sentence connective depends on the predicate of the sentence it links to the previous one, that is, the main predicate. This holds even when it is written in second position inside an initial subordinate clause or inside a constituent (*cum autem uenisset*, *si enim*, *in eo autem*). Other placements:

    - in a coordinated clause, it depends on that conjunct's predicate;
    - in a subordinate clause placed after its main clause, it depends on the subordinate predicate;
    - in a verbless clause, it depends on the promoted head ([ELL-1](ellipsis.md#rule)).

    **PAR-4.** Linking adverbs are `ADV` `advmod` of the predicate: *tamen*, *ceterum*, *contra*, *nihilominus*, *porro*, *praeterea*, *proinde*, *item*, *itidem*, *ideo*, *idcirco*, *propterea*, *ita*, *sic*. So are adverbs of attitude: *certe*, *profecto*, *sane*, *scilicet* "naturally", *uidelicet*, *fortasse*, *forsitan*, *immo*. Adverbs of time and place follow [LT-3](loca-tempora.md#rule) (*tum*, *deinde*, *postea*: `advmod:tmod`).

    **PAR-5.** A restatement introduced by *id est*, *hoc est*, *scilicet*, *uidelicet* or *nempe* ("that is", "namely") depends on what it restates: as `appos` if it is nominal, as `parataxis` if it is a clause. The marker depends on the restatement:

    - *scilicet*, *uidelicet* and *nempe* are `ADV` `advmod`;
    - *id est* and *hoc est* are fixed expressions: *id* (or *hoc*) is the head, *est* depends on it as `fixed`, and the whole is `advmod`.

    **PAR-6.** When a sentence has several particles (*sed tamen*, *at enim*, *et quidem*, *nam et*), each gets its own analysis, and all depend on the same predicate. They do not depend on one another.

**Tests.**

1. Coordinator or connective? A coordinator opens its clause. A connective either comes second, after the first constituent (*autem*, *enim*, *igitur*, *uero*, *quidem*), or can follow a coordinator in the same clause (*sed autem*, *et enim*, *at uero*). A word that passes either test is not `cc`.
2. `discourse` or `advmod`? Check whether the word can be negated or questioned along with the rest of the clause. *tamen* can (*non tamen*), hence `advmod`. *autem*, *enim* and *igitur* cannot, hence `discourse`.
3. Restatement or coordination? If the second element refers to the same thing as the first, more precisely, it is a restatement (PAR-5). If it adds something else, it is a coordination ([CO-1](coordinatio.md#rule)).

**Grounds.**

- Pinkster (II, ch. 24) studies the devices that link a sentence to the previous one (§ 24.14). He distinguishes three groups:
    - coordinators used between sentences, i.e. syndetic connexion (*-que*, *atque*, *et*, *nec*: § 24.15–24.20; *ast*, *at*, *atqui*, *sed*, *uerum*: § 24.23–24.29);
    - connectives: *autem* (§ 24.26), *ceterum* (§ 24.27), *uero* (§ 24.33), *nam* (§ 24.36), *namque* (§ 24.37), *etenim* (§ 24.38), *quippe* (§ 24.39), *igitur* (§ 24.43), *itaque* (§ 24.44);
    - interactional particles: *enim* (§ 24.40), *nempe* (§ 24.41), *ergo* (§ 24.45).
- *tamen* (§ 24.31), *nihilominus* (§ 24.32) and *contra* (§ 24.30) are described as adverbs.
- *autem* can follow *sed* in the same clause (§ 24.26).
- A connective's scope is the whole sentence, hence PAR-3.
- Epexegetic additions, which specify a word without a corresponding conjunct, are described in § 19.67.
- UD defines `discourse` for words that play no syntactic role in the clause, and `cc` for coordinators.
- The treebanks use `discourse` for *nam*, *enim*, *autem* and *igitur* (95 % to 100 % of cases, CIRCSE aside).
- When the connective follows an initial subordinator, they attach it to the main predicate (PROIEL 188 vs 21, ITTB 1,238 vs 63, UDante 47 vs 19).

**Compared with adnotationes-latinae.** *nam*, *enim* and *autem* are `PART` `discourse`, as in that standard.

**Departure, to be validated.** The standard makes *igitur*, *ergo* (decision 15) and *itaque* (decision 38) `CCONJ` `cc`, "as in CIRCSE". This page makes them `discourse` connectives (PAR-2), for four reasons:

- Pinkster classes them as connectives, not coordinators (§ 24.43–24.45).
- They come second in their clause (test 1).
- CIRCSE has only ten of them, split evenly.
- All the other treebanks use `discourse` (ITTB: 3,304 *igitur* out of 3,384).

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
