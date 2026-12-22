# Place and time

*in Italia*, *Romam uenit*, *domi manet*, *eo die*, *multos annos regnauit*, *ibi*, *tum*: place and time are expressed by a prepositional phrase, by a bare case (locative, accusative of direction, ablative of time, accusative of duration) or by an adverb. Pinkster (*Oxford Latin Syntax*, I, ch. 10) classes them as adjuncts, noting that after a verb of motion it is not always clear whether the direction is an adjunct or an argument (§ 10.7). For Latin, UD offers four subtypes: `obl:lmod` and `obl:tmod` for nouns, `advmod:lmod` and `advmod:tmod` for adverbs. The treebanks use them very unevenly, and do not agree on the relation of the accusative of direction.

## Rule

!!! abstract "Standard"
    **LT-1.** A place expression in the literal sense is `obl:lmod`, with or without a preposition:

    - position (*in Italia*);
    - direction (*in urbem*, *Romam*, *domum*, *rus*);
    - origin (*ex urbe*, *Roma*, *domo*);
    - route (*per agros*, *ea uia*);
    - extent (*mille passus ambulat*, *duo milia passuum abest*).

    The locative (*Romae*, *domi*, *ruri*, *humi*) is also `obl:lmod`, with `Case=Loc`.

    **LT-2.** A time expression is `obl:tmod`, with or without a preposition: point in time (*eo die*, *hieme*, *in tempore*), duration (*tres annos*, *per triennium*), time within which (*paucis diebus*). Age is a duration: *annos uiginti natus*, *annos* `obl:tmod` of *natus*.

    **LT-3.** Place adverbs (*ibi*, *hic*, *illuc*, *inde*, *ubi*) are `advmod:lmod`. Time adverbs are `advmod:tmod`: any adverb that places the action in time, measures its duration or gives its frequency, in the positive as in the comparative (*tum*, *nunc*, *iam*, *mox*, *postea*, *antea*, *prius*, *ante*, *post*, *deinde*, *olim*, *hodie*, *semper*, *cotidie*, *saepe*, *diu*, *diutius*, *saepius*). *primum*, *primo* "firstly", which mark an order, remain `advmod` ([NUM-4](numeri.md#rule)).

    **LT-4.** A figurative place (*in eo errore*; *ex eo* meaning "as a result") is `obl`, with `LocFig=Yes` in MISC. If the verb requires it (*pertinere ad*), it is `obl:arg` ([OBQ-6](obliqui.md#rule)), with the same feature.

    **LT-5.** These subtypes also apply when the place is required by the verb (*eo Romam*, *habito Romae*, *uenio ex urbe*, *duo milia passuum abest*) or by an adjective of dimension (*fossa pedes decem lata*: *pedes* `obl:lmod` of *lata*). The measure of a difference with a comparative stays `obl` (*pede altior*, *paulo ante*: [CMP-6](comparatio.md#rule)). Direction is never `obj`, even without a preposition, except after a compound verb of motion or *peto* (LT-7).

    **LT-6.** A place or time that is the predicate of *sum* heads the clause ([COP-1](copula.md#rule)). It therefore has no `obl` relation.

    **LT-7.** A compound verb of motion whose preverb governs the accusative of the place without a preposition (*adeo*, *aggredior*, *circumeo*, *exeo*, *ineo*, *ingredior*, *obeo*, *praetereo*, *subeo*, *transeo*, *transgredior*) takes that accusative as its object, `obj`: *domum adire*, *flumen transire*, *limen exire*. The accusative indeed becomes the subject of the passive (*flumen transitur*). The same holds for *peto* "to make for", which is transitive: *Romam petiit*, *caelum petunt*. If the verb also has a moved object (*milites flumen traducit*), apply [DA-3](accusatiuus-duplex.md#rule).

    **LT-8.** Frozen accusative of direction (*infitias ire* "deny", *suppetias uenire* "come to help", *malam crucem ire*, *uenum dare*): the noun does not name a real place. It is `obl:arg` of the verb, with `LocFig=Yes` (LT-4), never `obj`: it does not become the subject in the passive. The object, if there is one, is `obj` (*aliquem uenum dare*). *pessum* (*pessum dare*, *pessum ire*) is `ADV` `advmod`.

    **LT-9.** Several place or time expressions, one specifying the other (*apud Heium Messanae*, *hic in urbe*, *postero die mane*, *cras hora sexta*): each depends on the verb, with its own relation. They do not depend on each other and are neither coordinated nor in apposition ([CO-10](coordinatio.md#rule)). Only two nouns in the same case naming the same place are in apposition ([NOM-3](nomen.md#rule)).

    **LT-10.** *abhinc* + accusative or ablative (*abhinc annos trecentos*, *abhinc triennium*): *abhinc* is `ADV` `advmod:tmod` of the verb, and the time elapsed depends on it as `obl`, like the measure with the adverbs *ante* and *post* ([PRE-4](praepositiones.md#rule)).

    **LT-11.** Weather and conditions of the moment: *caelum*, *aer*, *mare*, *uentus*, *aestus*, *annona*, *uilitas*, *caritas*, *otium*, *tumultus* in the ablative, alone or with *in* (*mari tranquillo*, *caelo sereno*, *hac annona*, *in otio*). The phrase is `obl` of the verb, without a subtype, and the adjective is `amod` of the noun: it is neither a time expression (LT-2) nor an ablative absolute. With another noun or a pronoun of which the adjective is the predicate (*me uiuo*, *patre inuito*), [ABS-1](ablativus-absolutus.md#rule) applies.

**Tests.**

1. Literal or figurative place? Replace the expression with *ibi* / *eo* / *inde*. If the spatial sense survives, apply LT-1. Otherwise, apply LT-4.
2. Time or another ablative? The ablative of a time noun (*die*, *nocte*, *anno*, *hora*, *aetate*, *bello* "in wartime") answers "when?". It is `obl:tmod`, unless the verb governs it ([OBQ-1](obliqui.md#rule)).
3. Accusative of duration or object? A time accusative with a numeral or quantifier (*tres annos*, *multos dies*) is `obl:tmod`. Without one, after a transitive verb, it is an object (*noctes exercet*).

**Grounds.**

- Pinkster (I, ch. 10) treats place and time expressions together, whether they are arguments or satellites.
- Direction and origin can be arguments (§ 10.7; I, § 4.41–4.45).
- The bare accusative of *domus*, *rus* and town names marks direction (§ 10.8, § 10.17). The locative marks position (§ 10.4).
- The ablative marks time (§ 10.28), the accusative extent (§ 10.32).
- Extent of space answers *quam longe?* and belongs to the place expressions (§ 10.18–10.19). *absum* and *disto* require it (§ 4.84), and so "normally" do *altus*, *latus*, *longus*, *crassus*, with the same means as at clause level (§ 4.104). Pinkster hesitates to call it an argument of the adjective ("perhaps", § 11.92). LT-5 gives the place subtype whether the complement is required or not, so the question need not be settled.
- Extent of time answers *quam diu?* and measures a duration or the distance between two events (§ 10.31). Age, the distance from birth, falls under it.
- Nothing in Pinkster makes *Romam* an object: direction without a preposition has the same function as *in urbem*.
- The subtypes `obl:lmod`, `obl:tmod`, `advmod:lmod` and `advmod:tmod` are UD's for Latin. CIRCSE, UDante and ITTB use them.
- Compound verbs of motion that govern the accusative are another matter (*quam urbem adisti*, *limen exirem*): they can be passivized (I, § 4.22), so the accusative is their object; hence LT-7. *peto* "to go after, to make for" likewise has an object (I, § 4.3) and can be passivized (*consulatus petebatur*). It takes the bare accusative of any noun (*orientem petit*), whereas direction without a preposition is mostly limited to town names, *domus* and *rus* (§ 10.8). The treebanks agree: the bare accusative of *transeo*, *adeo*, *praetereo*, *ineo* or *exeo* is `obj` 83 times in PROIEL, 54 in ITTB, 27 in CIRCSE and 24 in Perseus and in UDante; only LLCT makes it `obl` (13 times).
- LT-8 follows I, § 10.8 (accusative of direction without a preposition). LT-9 follows I, § 10.3 and 10.27: several place or time adjuncts may co-occur, one narrowing the other, each at clause level. LT-10 follows I, § 10.27 (*Demosthenes, qui abhinc annos prope trecentos fuit*, Cic. *Div.* 2.118).
- LT-11 follows I, § 10.40, which separates these adjuncts from time expressions. II, § 16.117 admits that they are hard to tell from adjectival ablative absolutes: the list of nouns therefore replaces meaning with a formal criterion ([GEN-5](principia.md#rule)).

**Compared with adnotationes-latinae.** The rule is the same (decision 37). It extends `obl:lmod` to town names, origin and route, and `obl:tmod` to the accusative of duration. These points were open in the norm. Finally, it defines the time adverb by its meaning (LT-3): the norm referred to closed lists that it does not give, and cites only six adverbs.

## At a glance

| Standard | *in Italia*, *Romae* (place) | *eo die* (time) | *Romam*, *domum* (direction) | *ibi*, *tum* (adverbs) |
|---|---|---|---|---|
| UD (general rule) | `obl`; `obl:lmod` subtype specific to Latin | `obl`; `obl:tmod` | `obl` | `advmod`; `advmod:lmod`, `advmod:tmod` |
| [CIRCSE](../normes/circse.md) | **`obl:lmod`** (486), in the literal sense only | **`obl:tmod`** (57) | **`obj`** | `advmod:lmod` (193), `advmod:tmod` (459) |
| [Perseus](../normes/perseus.md) | `obl` | `obl` | `obj` | `advmod:lmod` (56), `advmod:tmod` (231), otherwise `advmod` |
| [PROIEL (UD)](../normes/proiel-ud.md) | `obl` | `obl` | **`obl:arg`** (73) | `advmod`: no subtype |
| [ITTB](../normes/ittb.md) | `obl` (`obl:lmod` 6 times) | `obl` | `obj` | `advmod:lmod` (1,464), `advmod:tmod` (967) |
| [LLCT](../normes/llct.md) | `obl` (`obl:lmod` 3 times) | `obl` (*anno*, *die* in dating formulas) | — | `advmod:lmod` (1,222), `advmod:tmod` (412) |
| [UDante](../normes/udante.md) | `obl`; `obl:lmod` 63 times | `obl`; `obl:tmod` 15 times | `obj` | `advmod:lmod` (215), `advmod:tmod` (319) |
| [LDT](../normes/ldt.md) | `ADV` (under `AuxP` for a preposition) | `ADV` | **`OBJ`** (11 times out of 12) | `ADV` |
| [PROIEL](../normes/proiel.md) | `adv` or `obl` | `adv` | `obl` | `adv` |
| [adnotationes-latinae](../normes/adnotationes.md) | `obl:lmod` in the literal sense, `obl` with `LocFig=Yes` in the figurative sense (decision 37) | `obl:tmod` | **`obl:lmod`** (*Romam*) | `advmod:lmod`, `advmod:tmod`, closed lists |

### Points of divergence

- **Noun subtypes.** `obl:lmod` and `obl:tmod` have really been used only by CIRCSE (486 and 57) and, much less, by UDante (63 and 15). Perseus and PROIEL have none; ITTB and LLCT, a handful. The adverb subtypes are more widely shared: only PROIEL lacks them.
- **Literal and figurative sense (CIRCSE).** CIRCSE gives `obl:lmod` to concrete places only: *in* + ablative is `obl:lmod` 136 times and `obl` 126 times, *ex* `obl:lmod` 20 times and `obl` 32 times. The line depends on meaning, as in the adnotationes-latinae standard (decision 37: *in animo* is `obl`, with `LocFig=Yes`). CIRCSE also gives `obl:lmod` to the poets' bare ablative (*terris*, *caelo*: 140 times) and to the dative of direction (*it clamor caelo*: 17 times).
- **The accusative of direction.** *domum*, *rus* and town names in the accusative, after a verb of motion (*domum uenit*, *Ephesum mittens*), are `obj` in CIRCSE, Perseus, ITTB and UDante, like a direct object; the LDT already had `OBJ`. PROIEL makes them `obl:arg`, from the `obl` of its original format. The adnotationes-latinae standard chooses `obl:lmod` (*Romam*), and thus departs from CIRCSE. This is one of its departures already noted (*domum*, *rus*: 16 `obj` against 3 in CIRCSE).
- **The ablative of time.** `obl` everywhere, except in CIRCSE (16 `obl:tmod`, 8 `obl`, some of them genuine time adjuncts: *qua luce*, *serenis noctibus*) and UDante (3 `obl:tmod`).
- **The accusative of duration** (*dies multos moraretur*, *triginta et octo annos habens*): `obl` in PROIEL, `obj` or `obl` in Perseus. It is rare in the other treebanks, where the time accusatives found are almost all genuine objects (*noctes exercet*). In the LLCT charters, *dies duo* (days of labour service owed) is `dislocated:obj`.
- **The locative** (*domi*, *humi*, *Romae*, *Thebis*): `obl:lmod` or `obl` in CIRCSE (5 and 3), `obl` elsewhere; PROIEL sometimes makes it `obl:arg` (14 times).

## Frequencies

Only nouns in a bare case, without preposition, are counted here; prepositional phrases and adverbs are described above. A time noun (*dies*, *nox*, *annus*, *hora*, *mensis*, *tempus*…) in the ablative (ablative of time), or in the accusative with a numeral or a quantifier (*multos*, *totam*, *paucos*: accusative of duration); *domus*, *rus*, *humus*, *militia* or a town name, in the locative with a verb, or in the accusative (direction) or ablative (origin) with a verb of motion (*uenio*, *eo*, *redeo*, *mitto*…; transitive *fugio* and *peto* are excluded). Subjects, conjuncts and governed ablatives (*tempore indigere*) are left out. Analysis: construction and relation.

--8<-- "loca-tempora-frequences.en.md"

## Examples

Highlighted words are the noun and its head. The last two examples show an accusative of direction: `obj` in CIRCSE, `obl:arg` in PROIEL.

--8<-- "loca-tempora-exemples.en.md"
