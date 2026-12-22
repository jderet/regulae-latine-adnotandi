# Lemmas and morphological features

Two treebanks can have the same tree and still differ in the LEMMA and FEATS columns. The differences found:

- *se* → *sui* or *se*;
- *ac* → *ac* or *atque*;
- *maxime* → *magis*, *magne* or *magnus*;
- *uenio* or *venio*;
- deponents with `Voice=Act` or `Pass`;
- `Tense` present or absent on participles.

This page settles the lemma and the feature set. It takes the lemma conventions of the adnotationes-latinae standard, which refers to Lewis & Short, and the harmonised feature set shared by CIRCSE, ITTB, LLCT and UDante.

## Rule

!!! abstract "Standard"
    **LEM-1.** Reference. The lemma is the spelling of an entry of the adnotationes-latinae Vocabularium ([LX-1](../lemmatisatio/principia.md)), which gathers the headwords of Lewis & Short, then Gaffiot and Georges. It is written without quantities, in lower case except for proper names, with consonantal *v* and *j* as in Lewis & Short (*venio*, *jam*). The MISC column gives the entry identifier (`Lemme=`), the Lewis & Short entry (`LS=`) or failing that the Gaffiot one (`Gaffiot=`), and the LiLa *Lemma Bank* lemma (`LiLa=`). A word missing from the Vocabularium follows [LX-8](../lemmatisatio/principia.md).

    **LEM-2.** Verbs:

    - the lemma is the first person singular present indicative, active (*dico*), or passive in form for deponents (*sequor*); an impersonal verb with no common personal use has the third person as lemma (*oportet*, *licet*, *pudet*, closed list in [LV-1](../lemmatisatio/verba.md)), the others the first person (*pluo*, *accido*);
    - every form of "to be" has the lemma *sum*, including the *st* split off *certumst*;
    - *possum*, *fio*, *nolo* and *malo* have their own lemma, and so does *videor* "seem" (adnotationes-latinae standard; Pinkster treats it as a copular and near-auxiliary verb, I, § 4.97–4.98), but "be seen", a true passive, is *video*;
    - participles, gerunds, gerundives and supines take the verb's lemma, except lexicalised participles ([PTC-5](participium.md#rule)).

    **LEM-3.** Nouns:

    - the lemma is the nominative singular, or the plural for *pluralia tantum* (*arma*, *castra*, *tenebrae*);
    - peoples take the singular (*Germanus*, not *Germani*; *Quiris*, not *Quirites*; [LS-4](../lemmatisatio/substantiua.md));
    - a proper name keeps the nominative of its own declension, Greek included (*Dido*, *Giton*); a woman's name is its own lemma (*Iulia*, not *Iulius*);
    - a nominalised adjective follows [SUB-1](substantiuum.md#rule).

    **LEM-4.** Adjectives, pronouns and determiners:

    - the lemma is the masculine nominative singular;
    - comparatives and superlatives take the lemma of the positive when there is one: *maior*, *maximus* → *magnus*; *melior*, *optimus* → *bonus*; *summus*, *superior* → *superus*; *extremus* → *exter*; *infimus*, *imus* → *inferus*; *plurimus* → *multus*; without a positive adjective, the comparative is the lemma: *propior*, *proximus* → *propior*; *interior*, *intimus* → *interior*; *prior*, *primus*, *ulterior* and *ultimus* keep their own lemma ([LJ-3](../lemmatisatio/adiectiua.md));
    - the same holds for adverbs: *magis*, *maxime* → *magis*; *melius*, *optime* → *bene*; *minus*, *minime* → *parum*; *diutius* → *diu*;
    - derived adverbs keep their own lemma (*fortiter*, *valde*).

    **LEM-5.** Normalised lemmas:

    - *se*, *sibi*, *sese* → *sui*;
    - *ac* → *atque*; *nec* → *neque*;
    - *e* → *ex*; *a*, *abs* → *ab*;
    - *nil* → *nihil*;
    - interrogative *quis*, *quid* → *quis*; the relative → *qui*;
    - archaic or Late spellings → the classical lemma (*voltis* → *volo*, *quoi* → *qui* if relative, *quis* if interrogative, *quom* → *cum*, *seo* → *sive*).

    **LEM-6.** Splitting and special forms:

    - enclitics are separate words, each with its own lemma (*que*, *ne*, *ve*, the *cum* of *mecum*);
    - prodelision is split (*certumst* → *certum* + *st*);
    - abbreviations take the lemma of the full word ([NP-5](nomina.md#rule));
    - a Roman numeral has its form as lemma ([NUM-5](numeri.md#rule));
    - a word in Greek script has its form as lemma and is `X` with `Foreign=Yes`. The first word of a Greek group takes the function of the group, and the others depend on it as `flat`.

    **LEM-7.** Features (FEATS). Only the following features are used, with these values:

    - `NOUN`, `PROPN`: `Case` (Nom, Gen, Dat, Acc, Abl, Voc, Loc), `Gender` (Masc, Fem, Neut), `Number` (Sing, Plur);
    - `ADJ`: in addition, `Degree` (Pos, Cmp, Sup), and `NumType` for numerals ([NUM-4](numeri.md#rule), [NUM-6](numeri.md#rule));
    - `DET`, `PRON`: `Case`, `Gender`, `Number` and `PronType` (Prs, Dem, Rel, Int, Ind, Tot, Neg, and Emp for *ipse*). Add `Degree` for quantifiers that have degree (*plures*, *plurimi*, lemma *multus*), `Person` for personal pronouns, `Poss=Yes` for possessives, and `Reflex=Yes` for *sui* and *suus*;
    - `VERB`, `AUX`: `VerbForm` (Fin, Inf, Part, Ger, Gdv, Sup);
        - finite forms add `Mood` (Ind, Sub, Imp), `Tense`, `Aspect`, `Voice` (Act, Pass), `Person` and `Number`;
        - participles and infinitives add `Aspect` and `Voice` with no `Tense`, and participles also add `Case`, `Gender` and `Number`;
        - the gerundive takes the participle's features (`Aspect=Prosp`); the gerund and the supine take `Case` (and `Voice`, [LEM-9](#rule));
    - `ADP`: `AdpType` (Prep, Post) ([PRE-1](praepositiones.md#rule), [PRE-2](praepositiones.md#rule));
    - `ADV`: `Degree` where there is degree, `NumType=Mult` ([NUM-6](numeri.md#rule)), `PronType=Neg` for negative adverbs ([NEG-6](negatio.md#rule));
    - any category: `Polarity=Neg` for negators ([NEG-1](negatio.md#rule)), `Abbr=Yes`, `NumForm=Roman`, `Foreign=Yes`, `Typo=Yes` ([LG-9](../lemmatisatio/graphia.md)).

    The features `InflClass`, `Form`, `Variant` (except `Variant=Greek`, [LS-9](../lemmatisatio/substantiua.md)), `Compound`, `NameType`, `Proper`, `AdvType`, `PartType` and `ExtPos` are not used.

    **LEM-8.** Tense and aspect:

    | Form | `Tense` | `Aspect` |
    |---|---|---|
    | present | Pres | Imp |
    | imperfect | Past | Imp |
    | future | Fut | Imp |
    | perfect | Past | Perf |
    | pluperfect | Pqp | Perf |
    | future perfect | Fut | Perf |
    | present participle, present infinitive | — | Imp |
    | perfect participle, perfect infinitive | — | Perf |
    | future participle, future infinitive *fore*, gerundive | — | Prosp |

    In compound forms (*amatus est*), each word carries its own features: the participle has `Aspect=Perf`, and *sum* has the tense of its form.

    **LEM-9.** Deponents have `Voice=Pass` on every passive-form word, and `Voice=Act` on their present and future participles and their gerund. This follows the form, like the `p` code of the adnotationes-latinae standard.

**Tests.**

1. Own lemma or base lemma? Look the form up as a Vocabularium entry. An adjective or participle has its own lemma only if there is an adjective or noun entry (PTC-5, SUB-1). A comparative or superlative has its own lemma only if there is no positive (*prior*, *ultimus*).
2. `Voice` of a deponent? Look at the ending, not the meaning: *-tur*, *-ri*, *-tus est* give Pass; *-ns* or *-turus* give Act.

**Grounds.**

- Pinkster (I, ch. 3) describes word classes and their inflectional categories: number, case and gender for nominals (§ 3.2–3.9), the categories of the finite verb (§ 3.12) and the non-finite forms (§ 3.13–3.21).
- He calls deponents the verbs that are passive in form and active in meaning, which nonetheless have active present and future participles (§ 3.12). Hence LEM-9 and test 2.
- The Latin tense system opposes *infectum* forms and *perfectum* forms (§ 7.4), which the `Aspect` feature expresses (Imp, Perf). Hence LEM-8.
- The lemma conventions are those of the adnotationes-latinae standard.
- The feature set is UD Latin's harmonised set (CIRCSE, ITTB, LLCT, UDante), without the features peculiar to a few treebanks.

**Compared with adnotationes-latinae.** That standard settles lemmas (LEM-1 to LEM-6) and encodes morphology as nine-character positional tags. This page keeps its lemmas and translates its tags into UD features.

**Departures** (22 December 2026): a few lemmas published by the Vocabularium change, because corpus usage and the regularity of the series speak against them. They are *magis* (not *magnopere*), *propior* (not *propinquus*), *pudet* and *piget* (not *pudeo*, *pigeo*), *spons* (not *sponte*), *noctu* (not *nocte*), the multiplicatives in *-iens*, and the singular for every people. The `Lemme=` identifier is still the Vocabularium's. The reasons are in the [decisions of 22 December 2026](../lemmatisatio/index.md#decisions-du-22122026) (in French).

## Summary

| Standard | *se* | *ac* | *maxime* | spelling | finite deponent | participle |
|---|---|---|---|---|---|---|
| UD Latin (harmonised) | *sui* | *atque* | — | u/i | Pass | `Aspect`, no `Tense` |
| [CIRCSE](../normes/circse.md) | *sui* | *ac* or *atque* | *magis* | u/i | Pass | `Aspect` |
| [Perseus](../normes/perseus.md) | *sui* | *atque* | *magnus* | **v/j** | **Act** or Pass | `Aspect` |
| [PROIEL (UD)](../normes/proiel-ud.md) | ***se*** | *atque* | *magis* | **v/j** | Pass | **`Tense`** |
| [ITTB](../normes/ittb.md) | *sui* | *atque* | ***magne*** | u/i | Pass | `Aspect` |
| [LLCT](../normes/llct.md) | *sui* | ***hic*** or *atque* | — | u/i | — | `Aspect` |
| [UDante](../normes/udante.md) | *sui* | *atque* | *magis* | u/i | Pass | `Aspect` |
| [adnotationes-latinae](../normes/adnotationes.md) | *sui* | *atque* | *magnopere* (this page: *magis*) | v/j (Lewis & Short) | `p` (Pass) | — |

### Points of divergence

- **Reflexive.** PROIEL lemmatises *se* and *sibi* as *se* (757 and 187 cases). The other treebanks use *sui*.
- ***ac*, *nec*.** CIRCSE keeps *ac* and *nec* as lemmas half the time, and ITTB keeps *nec* (812 cases). LLCT confuses *ac* with *hac* (49 cases lemmatised *hic*).
- **Adverb degrees.** *maxime* has the lemma *magis* (PROIEL, UDante), *magne* (ITTB) or *magnus* (Perseus).
- **Spelling.** Perseus and PROIEL write *v* and *j* in lemmas; the other treebanks use only *u* and *i*.
- **Deponents.** Perseus gives 36 finite deponent forms `Voice=Act`, against 31 with Pass.
- **Participles.** PROIEL marks `Tense` on participles and infinitives, but no `Aspect` on the future.

## Frequencies

Three things are counted:

- the lemma given to a few forms (*se*, *sibi*, *ac*, *nec*, *maior*, *maxime*, *magis*, *e*, *nil*…);
- the `Voice` of finite deponent forms;
- verb, noun and adjective lemmas containing *v* or *j*.

--8<-- "lemmata-frequences.en.md"

## Examples

The highlighted word is the counted form. The last two examples show *se* lemmatised as *se* in PROIEL and a deponent with `Voice=Act` in Perseus.

--8<-- "lemmata-exemples.en.md"
