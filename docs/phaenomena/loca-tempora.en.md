# Place and time

*in Italia*, *Romam uenit*, *domi manet*, *eo die*, *multos annos regnauit*, *ibi*, *tum*: place and time are expressed by a prepositional phrase, by a bare case (locative, accusative of direction, ablative of time, accusative of duration) or by an adverb. Pinkster (*Oxford Latin Syntax*, I, ch. 10) classes them as adjuncts, noting that after a verb of motion it is not always clear whether the direction is an adjunct or an argument (§ 10.7). For Latin, UD offers four subtypes: `obl:lmod` and `obl:tmod` for nouns, `advmod:lmod` and `advmod:tmod` for adverbs. The treebanks use them very unevenly, and do not agree on the relation of the accusative of direction.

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
