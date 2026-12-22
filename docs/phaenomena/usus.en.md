# Uses of cases and constructions

*gladio occidit*, *odio fecit*, *magni aestimat*, *tremit artus*, *tres annos regnauit*, *paucis diebus*, *in urbem uenit*, *ex urbe uenit*, *togam induitur*, *Gallia diuisa est*: UD reduces to `obl`, `obl:lmod` or `obl:tmod` uses that Latin grammar keeps apart (ablative of means, of cause, of price; accusative of respect, of duration; direction and origin). Nor does it separate the autocausative passive from the true passive. This page adds an optional layer, the `Usus` key of the MISC column, which records the use in Pinkster's terms. The UD tree is left unchanged.

## Rule

!!! abstract "Standard"
    **US-1.** Optional layer. The MISC key `Usus` records the use of a constituent when neither the UD relation nor the case recovers it. A corpus may leave it out; if it fills it, it follows US-1 to US-5. The value goes on the head of the constituent: the noun or pronoun of a noun phrase, the governed noun of a prepositional phrase (*in urbem*: on *urbem*), the adverb, the predicate for voice (US-5). Never on a function word (`case`, `det`, `amod`, `mark`). If two values fit equally well (cause or reason: *odio*), none is given.

    **US-2.** The value comes from the closed list below. It names the function, not the case: the case is read from `Case`, the preposition from the head's `case`. *Romam*, *in urbem* and *huc* are all `Usus=Dir`; *gladio* and *per exploratores* are `Usus=Instr` ([AG-5](agens.md#rule)).

    **US-3.** Nothing is recorded where the tree already says it: subject, object (`obj`), agent (`obl:agent`), standard of comparison (`obl:cmp`), ablative absolute (`advcl:abs`), address (`vocative`), clause. Two exceptions: the internal object, which is `obj` but which the tree does not distinguish from the object (`Usus=Int`, [OBQ-7](obliqui.md#rule)); and a genitive, dative or ablative predicate, head of the clause with *sum* or `xcomp` ([OC-6](complementum-obiecti.md#rule)), which gets its value (*hoc regis est*: `Usus=Poss`), and likewise a dative, genitive or ablative secondary predicate, `advcl:pred` ([PRD-4, PRD-6](praedicatiuum.md#rule), *auxilio mittere*: `Usus=Fin`, *infesto animo uenit*: `Usus=Desc`). The relations allowed are thus `obl`, its subtypes `obl:arg`, `obl:lmod`, `obl:tmod`, `nmod`, `advmod`, `advmod:lmod`, `advmod:tmod`, `advcl:pred`, `root`, `xcomp`, `obj` for `Int` only, any clausal relation for a predicate that heads its clause with *sum* (*dico hoc regis esse*: *regis* `ccomp`, `Usus=Poss`), and, for a word that takes over another's function, `conj`, `appos`, `orphan`, `dislocated`.

    **US-4.** The value agrees with the rest of the annotation. A place value (`Loc`, `Dir`, `Src`, `Path`, `ExtL`) is never on an `obl:tmod` or `advmod:tmod`, nor a time value (`Temp`, `Dur`, `Intra`) on an `obl:lmod` or `advmod:lmod`. Without a preposition, the case of the noun must be one of those the list allows for the value (`Resp`: accusative, ablative or genitive; `Benef`: dative).

    **US-5.** Voice. A passive verb (`Voice=Pass`) whose subject has no external agent gets `Usus=Decaus` if no agent is conceivable (*Gallia est omnis diuisa in partes tres*) and `Usus=Autocaus` if the subject takes an active part in the process (*lauor*, *uertor*, *togam induitur*, [DA-8](accusatiuus-duplex.md#rule)). The true passive, which allows an agent, gets nothing.

    **US-6.** Values fixed by form. In the following configurations the value is imposed. `scripts/usus.py` fills them in, and the verifier rejects any other value there:

    - `obl:lmod`: *in* or *sub* + accusative → `Dir`; *in* or *sub* + ablative, *apud* → `Loc`; *ab*, *ex*, *de* → `Src` (except *a fronte*, *a tergo*, *ab latere*, *a dextra*, *ab ea parte*, which state a position); locative → `Loc`; proper name, *domum*, *rus* in the accusative → `Dir`; *domo*, *rure* → `Src`;
    - `obl:tmod`: bare accusative, *per* + accusative → `Dur`; *intra* + accusative → `Intra`; *ante*, *post* + accusative → `Temp`;
    - `advmod:lmod`: *huc*, *illuc*, *istuc*, *quo*, *eo*, *intro*, *foras* → `Dir`; *hinc*, *illinc*, *inde*, *unde*, *undique*, *utrimque* → `Src`; *ibi*, *hic*, *illic*, *ubi*, *ubique*, *alibi*, *intus*, *foris* → `Loc`; *qua*, *hac*, *illac* → `Path`;
    - genitive `nmod` of a quantifier, an indefinite or interrogative pronoun, a numeral, *pars*, or genitive plural with a superlative (`obl` of the adjective, [NOM-2](nomen.md#rule)) → `Part`;
    - genitive of *magnus*, *paruus*, *tantus*, *quantus*, *plurimus*, *nihilum*, *floccus*… complementing a verb or predicate with *sum* → `Pret`;
    - ablative of *multus*, *paulus*, *tantus*, *quantus*, *aliquantus*, *nihilum* ([CMP-6](comparatio.md#rule)) with a comparative, or an ablative complementing adverbial *ante* / *post* (*multis post annis*) → `Mens`;
    - genitive of *animus* with an adjective or verb → `Resp`; genitive after *misereor*, *miseret*, *piget*, *pudet*, *paenitet*, *taedet* → `Caus`;
    - genitive or *de* + ablative after a judicial verb (*accuso*, *arguo*, *damno*, *condemno*, *absoluo*, *postulo*…) → `Crim`; *capitis*, *capite* → `Poena`.

    Outside these configurations, the value depends on meaning and is left to the annotator.

**List of values.** Each value points to the section of Pinkster (*Oxford Latin Syntax* I) that defines it, and to the matching tag of the Harrington tagset (Perseids). The "case" column gives the cases allowed without a preposition (US-4).

| Value | Use | Case | Pinkster I | Harrington |
|---|---|---|---|---|
| `Loc` | position in space (*Romae*, *in urbe*, *ibi*) | Abl, Loc | § 10.3–10.6 | AB-LOCAT, L-LOCAT |
| `Dir` | direction, goal (*Romam*, *in urbem*, *huc*) | Acc, Dat | § 10.7–10.12 | A-ORIENT |
| `Src` | source, separation (*Roma*, *ex urbe*, *hinc*, *abstinere cibo*) | Abl | § 10.13–10.16, § 4.44 | AB-SEPAR, AB-ORIENT |
| `Path` | path (*ea uia*, *per agros*, *qua*) | Abl | § 10.22–10.25 | — |
| `ExtL` | extent of space (*tria milia passuum*) | Acc, Abl | § 10.18–10.21 | A-EXTENT |
| `Temp` | position in time (*eo die*, *hieme*) | Abl | § 10.27–10.30 | AB-LOCAT |
| `Dur` | extent of time (*tres annos*, *per triennium*) | Acc, Abl | § 10.31–10.34 | A-EXTENT |
| `Intra` | time within which (*paucis diebus*, *in hoc triduo*) | Abl | § 10.36–10.38 | — |
| `Mann` | manner (*summa diligentia*, *dulce ridet*) | Abl, Acc | § 10.43–10.47 | AB-MANN, A-ADVERB |
| `Norm` | norm (*more maiorum*, *lege*) | Abl | § 10.49–10.52 | — |
| `Instr` | means, instrument (*gladio*, *per exploratores*) | Abl | § 10.53–10.55 | AB-MEANS |
| `Pret` | price, value (*magno emere*, *magni aestimare*) | Abl, Gen | § 10.56–10.60, § 4.32, § 4.65 | AB-PRICE, G-VALUE |
| `Quant` | quantity (adjectival *multum*, *plurimum*) | Acc, Abl | § 10.62–10.65 | A-ADVERB |
| `Mens` | degree, measure of difference (*multo maior*, *paulo ante*) | Abl | § 10.61, § 10.66 | AB-DEGDIF |
| `Benef` | beneficiary, interest (*sibi domum aedificat*) | Dat | § 10.69–10.71 | D-INTER |
| `Assoc` | accompaniment (*cum amicis*, *sine te*) | — | § 10.72 | AB-ACCOMP |
| `Circ` | accompanying circumstance (*magno cum periculo*, *silentio*) | Abl | § 10.74–10.76 | AB-ACCOMP |
| `Caus` | inanimate cause (*gaudio lacrimae cadunt*, *misereor tui*) | Abl, Gen | § 10.77–10.80, § 4.35 | AB-CAUSE |
| `Rat` | reason for an action (*odio*, *propter integritatem*) | Abl | § 10.86–10.89 | AB-CAUSE |
| `Fin` | purpose (*auxilio mittere*, *praesidio esse*, *suadendae legis*) | Dat, Gen | § 10.82–10.85, § 9.34, § 9.43 | D-PURP |
| `Resp` | respect (*tremit artus*, *pede claudus*, *animi aeger*) | Acc, Abl, Gen | § 10.90–10.95 | A-RESPECT, AB-RESPECT |
| `Symp` | sympathetic dative (*misero mihi malae dolent*) | Dat | § 10.96 | — |
| `Iud` | dative of point of view (*dativus iudicantis*) | Dat | § 10.102 | D-REFER |
| `Poss` | possession (*domus patris*, *est mihi liber*, *hoc regis est*) | Gen, Dat | § 11.47, § 9.30, § 4.26 | G-POSS, G-CHAR, D-POSS |
| `Desc` | description, quality (*uir magni ingenii*, *summa uirtute*) | Gen, Abl | § 11.48, § 11.63, § 9.31, § 9.35 | G-DESC, AB-DESCRIP |
| `Part` | partitive, quantity (*pars militum*, *satis eloquentiae*) | Gen | § 11.49–11.60, § 9.32 | G-PART |
| `Def` | definition (*urbs Romae*, *nomen amicitiae*) | Gen | § 11.61 | — |
| `ArgObj` | object argument of a noun (*amor patriae*) | Gen | § 11.70–11.71 | G-OBJEC |
| `ArgSubj` | subject argument of a noun (*aduentus Caesaris*) | Gen | § 11.70–11.71 | — |
| `Crim` | charge (*furti accusare*) | Gen, Abl | § 4.63 | G-CHARGE |
| `Poena` | penalty (*capitis damnare*) | Gen, Abl | § 4.64 | — |
| `Int` | internal object (*uitam uiuere*, *turbas turbare*) | Acc | § 4.21, § 4.10 | A-INTOBJ |
| `Excl` | exclamation (*me miserum!*) | Acc, Nom | § 6.35 | A-EXCLAM |
| `Decaus` | decausative passive (verb) | — | § 5.18 | — |
| `Autocaus` | autocausative passive (verb) | — | § 5.19–5.20 | — |

**Tests.**

1. Which question does the constituent answer? *ubi?* → `Loc`; *quo?* → `Dir`; *unde?* → `Src`; *qua?* → `Path`; *quando?* → `Temp`; *quamdiu?* → `Dur`; *quanto tempore?* → `Intra`; *quomodo?* → `Mann`; *qua re?* → `Instr`; *quanti?* → `Pret`; *qua parte?* → `Resp`; *cui?* (for whose benefit) → `Benef`.
2. `Caus` or `Rat`? If the constituent names a thing that brings the event about without intending it (*gaudio*, *fame*), it is `Caus`. If it gives the reason why someone acts (*odio*, *propter integritatem*), it is `Rat`. If both readings remain possible, nothing is recorded (US-1).
3. `Mann` or `Circ`? If the constituent can be replaced by a manner adverb (*summa diligentia* → *diligentissime*), it is `Mann`. Otherwise (*magno cum periculo*), it is `Circ`.
4. `Decaus`, `Autocaus` or true passive? If *a* + agent can be added without changing the meaning, it is a true passive (nothing). If the subject acts on itself ("wash", "turn", "dress"), it is `Autocaus`. If the process happens with no conceivable agent ("be divided", "break"), it is `Decaus`.

**Grounds.**

- Pinkster classifies adjuncts by their semantic function, not by their case (I, ch. 10): the same function is expressed by a bare case, a prepositional phrase or an adverb (*Romam*, *in urbem*, *huc*, § 10.7–10.10). US-2 renders this by keeping the value apart from the case.
- He does the same for constituents of the noun phrase (ch. 11: possessive genitive, genitive of description, partitive, genitive of definition, arguments of verbal nouns) and for arguments of price, charge and penalty (§ 4.32, § 4.63–4.65).
- He distinguishes the true passive from the decausative and autocausative passives, which do not allow an agent (§ 5.18–5.20); hence US-5.
- The correspondences of US-6 take up the uses that Pinkster ties to a form: *in* + accusative and ablative (§ 10.9, § 10.5), *ab*, *ex*, *de* (§ 10.15), place adverbs (§ 10.6, § 10.10, § 10.16, § 10.25), the partitive after quantifiers, pronouns and superlatives (§ 11.51–11.54), genitives of price (§ 10.59, § 4.65), the ablative of measure with a comparative (§ 10.61: *multo plus*; II, § 20.10), *animi* (§ 10.93), emotion verbs (§ 4.35, § 4.48), judicial verbs (§ 4.63–4.64). Positional *a fronte*, *a tergo* are excluded from `Src`, because *ab* there marks the side where something is, not the origin.
- The Harrington tagset (Perseids, 2017) already records these uses for Latin, with school-grammar names (A-RESPECT, AB-MEANS, D-INTER…), but in a scheme of its own where the tag replaces the relation: "many of the terms for case usages or types of construction also describe the semantic force of the construction, not just the syntax". The `Usus` layer keeps the UD tree and adds the value beside it, like `LocFig=Yes` ([LT-4](loca-tempora.md#rule)).

**Compared with adnotationes-latinae.** adnotationes-latinae has no layer of uses. `Usus` changes none of its analyses: the key is optional and only added to MISC.

## Pre-annotation

`python3 scripts/usus.py input.conllu -o output.conllu` adds the US-6 values; `--stats` counts them without writing anything. On the six UD treebanks as they are, the script fills few constituents, because most of them use neither `obl:lmod` nor `obl:tmod` (see [Place and time](loca-tempora.md)). On a corpus annotated by this standard, the share rises: 11.6% of the `obl`, `nmod` and `advmod:lmod` of the gold corpus (24 of 207, leaving out the sentences written for this page).

| Treebank | values added | share of `obl`, `nmod`, `advmod:lmod` | most frequent values |
|---|---|---|---|
| CIRCSE | 400 | 9.3% | `Loc` 113, `Dir` 109, `Src` 96, `Part` 48 |
| Perseus | 107 | 2.6% | `Part` 44, `Src` 22, `Loc` 18 |
| PROIEL | 634 | 1.9% | `Part` 493, `Mens` 91, `Caus` 27 |
| ITTB | 2,423 | 3.9% | `Src` 1,305, `Part` 955, `Loc` 151 |
| LLCT | 1,801 | 4.0% | `Loc` 951, `Part` 585, `Src` 261 |
| UDante | 337 | 4.5% | `Src` 113, `Part` 103, `Loc` 95 |

The verifier finds no breach of rules US-1 to US-6 in these pre-annotated files.

## Correspondences

| Scheme | What it records | Relation to `Usus` |
|---|---|---|
| UD | relation (`obl`, `obl:lmod`, `obl:tmod`, `obl:agent`, `obl:cmp`) and `Case` | `Usus` refines `obl` and its subtypes; uses the tree already gives (agent, comparison, ablative absolute) get none (US-3) |
| Harrington (Perseids) | one tag per use, in place of the relation: A-RESPECT, AB-MEANS, D-INTER… | mostly the same split; the Harrington tag is recovered by combining `Case` and `Usus` (AB-MEANS = `Case=Abl` + `Usus=Instr`), or from the UD relation (AB-AGENT = `obl:agent` + `Case=Abl`, AB-ABSOL = `advcl:abs`, A-DO = `obj`) |
| IT-TB, tectogrammatical layer | Prague semantic roles (ACT, PAT, ADDR, MEANS, CAUS, REG…) | broader roles: REG covers `Resp`, MEANS `Instr`; no counterpart for voice |
| PROIEL (original format) | `obl` argument against `adv` adjunct, `ag`, `part`, `xobj`, `xadv` | separates argument and adjunct, like `obl:arg`, without the use |
| LDT (Perseus) | `ADV` for all adverbials | no uses |
