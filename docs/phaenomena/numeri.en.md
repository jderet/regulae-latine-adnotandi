# Numbers

*quattuor animalium*, *denariis ducentis*, *septuaginta duos*, *duo milia passuum*, *pars secunda*, *anno uicesimo sexto*, *legio X*, *bis*, *bini*: cardinals are `NUM` and depend on the counted noun as `nummod`. Ordinals are adjectives. Multiplicative adverbs are adverbs.

The treebanks agree on simple cardinals (`NUM` `nummod`). They diverge on:

- compound numbers (`flat`, `fixed`, `nummod`, `compound`);
- *milia*;
- the relation of ordinals (`amod`, `nmod`, `flat`);
- Roman numerals.

## Rule

!!! abstract "Standard"
    **NUM-1.** Cardinals (*unus* to *nongenti*, singular *mille*) are `NUM`, with the feature `NumType=Card`. With a noun, they depend on it as `nummod`. Used alone, they take the relation of their function (`nsubj`, `obj`, `obl`…). *unus* falls under [DET-4](determinans.md#rule).

    **NUM-2.** Plural *milia* is a number noun: `NUM` (`NumType=Card`), the head of its phrase. The multiplier depends on it as `nummod` (*duo milia*), and the counted thing, in the genitive, as `nmod` ([NOM-2](nomen.md#rule)): *duo milia passuum*. Singular *mille*, whether it agrees or is indeclinable, is `nummod` of the noun (*mille passus*). With a genitive (*mille passuum*), it is the head of its phrase, like *milia* (test 1), and the genitive is its `nmod`.

    **NUM-3.** A compound number written as several words is a unit:

    - without a conjunction (*uiginti tres*, *septuaginta duo*, *centum quinquaginta*), the first word is the head and the others depend on it as `flat`;
    - with *et* (*tres et uiginti*), the numbers are coordinated: `conj` and `cc` ([CO-1](coordinatio.md#rule)).

    The head of the number carries the relation of the phrase (`nummod` of the counted noun, or the function).

    **NUM-4.** Ordinals (*primus*, *secundus*… *millesimus*) are `ADJ`, with the feature `NumType=Ord`. They depend on the noun as `amod`, or take their function when used alone ([SUB-2](substantiuum.md#rule)): in *ad sextum dicendum*, *sextum* is `obl`. One exception: a fraction or tax named without *pars* (*tertia* "a third", *decuma* "the tithe"), which has a noun entry, is `NOUN` ([SUB-1](substantiuum.md#rule)); in *tertia pars*, *tertia* is `ADJ` `amod`.

    A compound ordinal (*uicesimus sextus*) follows NUM-3: the first word is the head, the others are `flat`. The adverbial forms *primum*, *primo*, *secundo*, *tertio*, *postremo* ("firstly") are `ADV` `advmod`.

    **NUM-5.** A Roman numeral has the category and relation of the word one would read, with `NumForm=Roman` and its value in MISC (`NumValue=10`):

    - read as a cardinal (*milia passuum XX*), it is `NUM` `nummod`;
    - read as an ordinal (*legio X*, *anno XII*, *Kal. Ian. III*), it is `ADJ` `amod`, with `NumType=Ord`, like *decimus* (NUM-4).

    Choose the ordinal when Latin would read an ordinal (*legio decima*, *anno duodecimo*).

    **NUM-6.** Distributives (*singuli*, *bini*, *terni*) are `ADJ` with `NumType=Dist`, and `amod` of the noun. Multiplicative adverbs (*semel*, *bis*, *ter*, *quater*, *deciens*, *milliens*; the lemma always ends in *-iens*, [LN-4](../lemmatisatio/numeralia.md)) are `ADV` with `NumType=Mult`, and `advmod` of the verb or of the number they multiply (*bis mille*).

    **NUM-7.** A number inside a measure keeps its own rule, and the measure takes the relation given by the relevant page:

    - age: *annos natus uiginti*, where *annos* is `obl:tmod` of *natus* ([LT-2](loca-tempora.md#rule));
    - distance: *duo milia passuum abest*, where *milia* is `obl:lmod` ([LT-1](loca-tempora.md#rule));
    - price: *denariis ducentis*, `obl` of verbs of buying, `obl:arg` of verbs of costing ([OBQ-5](obliqui.md#rule)).

**Tests.**

1. Cardinal or number noun? If the word governs a genitive or carries a multiplier (*milia*, *centena milia*), it is the head (NUM-2). Otherwise it is `nummod`.
2. Cardinal or ordinal Roman numeral? Read it aloud. If Latin would say *decem*, it is `NUM` `nummod`. If it would say *decimus*, it is `ADJ` `amod`.

**Grounds.**

- Pinkster describes numerals among the word classes (I, ch. 3) and among noun-phrase modifiers (I, ch. 11).
- He treats *milia* + genitive as a partitive construction, alongside the partitive apposition of measure nouns (§ 11.88). Hence NUM-2.
- UD defines `nummod` for a number modifying a noun. It uses `NumType` (`Card`, `Ord`, `Dist`, `Mult`) and `NumForm` for the class and spelling of a number.
- For compound numbers, UD uses `flat` in languages where no element is clearly the head, or `compound`. The Latin treebanks that annotate the most compound numbers use `flat` (Perseus, LLCT). Hence NUM-3.
- The [adnotationes-latinae](../normes/adnotationes.md) standard fixes Roman numerals: `NUM`, `NumForm=Roman`, value in MISC, ordinals as `amod` with `NumType=Ord`. NUM-5 follows it, except for the category of the ordinal: UD puts ordinals among `ADJ` whatever their spelling, and *legio X* thus has the same tree as *legio decima*.

**Compared with adnotationes-latinae.** This page follows that standard for Roman numerals, except the ordinal, `ADJ` and not `NUM` (NUM-5, 22 December 2026). It settles the other cases without departing from it.

## Summary

| Standard | *quattuor animalium* | *septuaginta duo* | *duo milia passuum* | *anno uicesimo* | *legio X* |
|---|---|---|---|---|---|
| UD (general rule) | `NUM` `nummod` | `flat` or `compound` | — | `ADJ` `amod` | `NumForm=Roman` |
| [CIRCSE](../normes/circse.md) | `NUM` `nummod` | `flat` | *milia* `NUM` `flat` | `ADJ` `amod` | — |
| [Perseus](../normes/perseus.md) | `NUM` `nummod` | `flat` or **`nummod`** | *milia* `obj`, `obl` | `ADJ` `amod`; sometimes `ADV` | `NUM` `nummod`, `NumForm=Roman` |
| [PROIEL (UD)](../normes/proiel-ud.md) | `NUM` `nummod` | **`fixed`** or **`nummod`** | *milia* as head (`obl`, `nmod`) | **`ADJ` `nmod`** | **`ADV`**, no `NumForm` |
| [ITTB](../normes/ittb.md) | `NUM` `nummod` | **`compound`** | — | `ADJ` `amod`; *ad sextum* **`NOUN` `advcl`** | — |
| [LLCT](../normes/llct.md) | `NUM` `nummod` | `flat` or `conj` | — | `ADJ` `amod`; **`flat`** in dates | `NUM` `nummod`, `NumForm=Roman` |
| [UDante](../normes/udante.md) | `NUM` `nummod` | — | — | `ADJ` `amod` | `NUM` `nummod`, `NumForm=Roman` |
| [adnotationes-latinae](../normes/adnotationes.md) | not specified | not specified | not specified | not specified | `NUM`, `NumForm=Roman`, ordinal `amod` |

### Points of divergence

- **Compound numbers.**
    - PROIEL annotates them as `fixed` (53 cases) or as `nummod` of one number on the other (101).
    - ITTB uses `compound`.
    - Perseus and LLCT use `flat`. LLCT also coordinates numbers (`conj`, 71 cases).
- **Ordinals.**
    - PROIEL attaches ordinals as `nmod` (270 cases), like nouns.
    - In replies to objections (*ad sextum dicendum*), ITTB makes the bare ordinal `NOUN` `advcl` (285 cases).
    - In charter dates, LLCT makes the ordinal after *anno* or *indictione* `flat` (600 cases).
- **Roman numerals.** They are rare outside PROIEL, which tags them `ADV`, often `fixed`, with no `NumForm`.
- ***milia*.** Perseus and PROIEL make it the head of its phrase, as NUM-2 does. CIRCSE once attaches it as `flat` to another number.

## Frequencies

Three kinds of number are counted:

- cardinals from *duo* to *mille*, plus *milia* (*unus* is covered on the determiners page);
- ordinals from *primus* to *millesimus*;
- Roman numerals of at least two letters, plus *V* and *X*.

Analysis: category and relation. A cardinal that depends on another number is counted as a "compound number".

--8<-- "numeri-frequences.en.md"

## Examples

Highlighted words are the number (and, for a compound number, the number it depends on). The last three examples show:

- a compound number as `fixed` in PROIEL;
- *ad sextum dicendum* as `NOUN` `advcl` in ITTB;
- a date ordinal as `flat` in LLCT.

--8<-- "numeri-exemples.en.md"
