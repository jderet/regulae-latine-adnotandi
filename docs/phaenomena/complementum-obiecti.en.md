# Object complement

*consulem eum creant*, *te felicem puto*, *irritum facitis praeceptum*, *quod ipsi glesum uocant*: with verbs meaning to make, render, elect, consider or call, a second accusative says what the object becomes or is. Pinkster (*Oxford Latin Syntax*, I, § 4.87) treats it as a third argument of the verb, the "object complement", not as a free predicative. In the passive, the object becomes the subject and the complement goes into the nominative (*consul creatur*, *dicitur deus optimus*). Here UD has a clear rule: the obligatory complement is `xcomp` of the verb, the object `obj`. Nearly all treebanks follow it; the question is where the line runs with the free predicative and with the accusative and infinitive without *esse*.

## Rule

!!! abstract "Standard"
    **OC-1.** With verbs meaning make, render, elect, appoint, consider, regard as or call, the object is `obj`. The second accusative, which states what the object is or becomes, is `xcomp` of the verb. This covers *facio*, *efficio*, *reddo*, *creo*, *declaro*, *eligo*, *puto*, *existimo*, *duco*, *iudico*, *habeo*, *appello*, *uoco*, *nomino*, *dico*, *praesto* and *praebeo*. Examples: *consulem eum creant*, *te felicem puto*, *irritum facitis praeceptum*.

    **OC-2.** The object complement is never `advcl:pred`, not even with *reddo*, *praesto* and *habeo*.

    **OC-3.** In the passive, the former object is `nsubj:pass` and the complement is `xcomp` (*consul creatur*, *dicitur deus optimus*).

    **OC-4.** With verbs of opinion:

    - without *esse* (*te felicem puto*): `obj` + `xcomp`;
    - with *esse* (*te felicem esse puto*), the clause is an AcI: *felicem* is the head and `ccomp`, *te* `nsubj`, *esse* `cop`;
    - with a perfect passive participle and no *esse* (*urbem captam puto*): still `obj` + `xcomp`.

    **OC-5.** A complement introduced by *pro* or *tamquam* (*pro hoste habere*, *tamquam patrem colit*) is still `xcomp`, with *pro* as its `case` and *tamquam* as its `mark`, as in [COR-2](correlatiuae.md#rule).

    **OC-6.** An object complement that is not in the accusative is also `xcomp` of the verb: predicative dative (*laudi ducere*, *uitio dare*, *ludibrio habere*, *odio habere*), genitive (*aliquid sui iuris facere*), adverb (*tepide habere*, *ita habere*) or ablative with *utor* (*eo amico utebatur*: *eo* `obl:arg`, *amico* `xcomp`). The dative of the person (*mihi*, *tibi*) keeps its relation (`obl:arg` or `obl`, [OBQ-2](obliqui.md#rule), [OBQ-3](obliqui.md#rule)).

    **OC-7.** *se habere* "to be in such a state, to behave" + manner adverb (*bene se habet*, *res sic se habet*, *parce ac duriter se habere*) is not an object complement: the adverb is `advmod` of the verb, even though it is required, and *se* is `obj` ([IMP-7](impersonalia.md#rule)). OC-6 applies only when the adverb qualifies an object other than the subject (*aliquem tepide habere* "to treat coldly").

    **OC-8.** *lucri facere* "gain", *compendi facere* "save", *sumpti facere* "spend" (*aliquid lucri facere*): the genitive is frozen and does not say what the object becomes. It is not an object complement (OC-6) but `obl:arg` of the verb. It keeps this relation in the passive (*pecunia lucri facta est*).

    **OC-9.** *habeo*, *teneo* + object + perfect passive participle (*compertum habeo*, *exploratum habeo*, *uinctum habere aliquem*): the verb stays the head, the object is `obj` and the participle `xcomp`, like any object complement (OC-1). *habeo* is never `aux` ([COP-4](copula.md#rule)). If the object is a clause (*compertum habeo te errare*), it is `ccomp` of *habeo*.

**Tests.** Object complement or free predicative? Remove the second accusative. If the meaning of the verb changes (*reddo* "render" → "give back"; *facio* "make (into)" → "do"), apply OC-1. If it does not, the word is a free predicative ([PRD-1](praedicatiuum.md#rule)).

**Grounds.**

- Pinkster (I, § 4.87–4.89) treats the object complement as a third argument of the verb.
- He notes the ambiguity with an AcI without *esse* after *puto* (§ 4.87).
- Table 9.7 (§ 9.20) lists the categories that can be object complements.
- UD encodes the obligatory complement as `xcomp` (page `xcomp`: *I consider her honest*).
- Every UD treebank follows this analysis, CIRCSE included in 17 cases out of 21.
- The presence of *esse* is the formal criterion that separates the object complement from the AcI (OC-4).
- Pinkster also counts as object complements the genitive (§ 9.42), the predicative dative (§ 9.43: *ludibrio … me habuisti*, *vitio dabis*), the ablative (§ 9.44), the adverb (§ 9.45: *tepide habeantur*) and the prepositional phrase (§ 9.46); hence OC-5 and OC-6.
- With *se habere*, the manner adverb is obligatory (*parce ac duriter se habere*, Ter. *Ad.* 45–6), but it is an adjunct required by the verb, not a complement: Pinkster compares it with the object required by transitive verbs (*On Latin Adverbs*, 1972, § 6.1.2.2); hence OC-7. The treebanks agree: `advmod` in ITTB (60 times), UDante (20) and PROIEL (7 against 6 `xcomp`).
- OC-8 follows I, § 4.67: these genitives are idioms outside the case system. OC-9 follows I, § 4.88 and 7.37, where the participle is an object complement and not part of a perfect. *utor* with a second ablative is described in § 4.89.

**Compared with adnotationes-latinae.** The rule is the same (decision 28). **Validated departure** (11 December 2026): it also rules out `advcl:pred`, which CIRCSE uses 4 times with *reddo*, *praesto* and *habeo*.

## At a glance

| Standard | *me desomnem facere* | In the passive (*Casa noua dicitur*) | *te felicem puto* |
|---|---|---|---|
| UD (general rule) | object `obj`, complement `xcomp` of the verb | subject `nsubj:pass`, complement `xcomp` | `obj` + `xcomp` |
| [CIRCSE](../normes/circse.md) | `obj` + `xcomp` (17); **`advcl:pred`** for 4 adjectives (*reddo*, *praesto*, *habeo*) | `nsubj:pass` + `xcomp` | `obj` + `xcomp` (`ccomp` once) |
| [Perseus](../normes/perseus.md) | `obj` + `xcomp` | `nsubj:pass` + `xcomp` | `obj` + `xcomp` |
| [PROIEL (UD)](../normes/proiel-ud.md) | `obj` + `xcomp` | `nsubj:pass` + `xcomp` | `obj` + `xcomp` (48); `ccomp` 4 times |
| [ITTB](../normes/ittb.md) | `obj` + `xcomp` | `nsubj:pass` + `xcomp` (the most frequent in the treebank) | `obj` + `xcomp` |
| [LLCT](../normes/llct.md) | `obj` + `xcomp` | `nsubj:pass` + `xcomp` (*qui dicitur*, *qui uocatur*) | — |
| [UDante](../normes/udante.md) | `obj` + `xcomp`; `advcl:pred` 5 times | `nsubj:pass` + `xcomp` | `obj` + `xcomp`; `ccomp` 3 times |
| [LDT](../normes/ldt.md) | object `OBJ`, complement **`OCOMP`** | `SBJ` + `PNOM` | `OBJ` + `OCOMP` |
| [PROIEL](../normes/proiel.md) | object `obj`, complement **`xobj`**, with an `xsub` secondary edge to the object | `sub` + `xobj` | `obj` + `xobj` |
| [adnotationes-latinae](../normes/adnotationes.md) | `obj` + `xcomp` (complement of verbs with a complement, decision 28; *te imperatorem desiderant*) | `nsubj:pass` + `xcomp` (*appellor*) | not specified |

### Points of divergence

- **General agreement.** This is one of the few phenomena on which the six UD treebanks concur: the object is `obj`, the complement `xcomp` of the verb, never of the object. The original formats had a relation of their own (`OCOMP` in the LDT, `xobj` in PROIEL), which the conversions render as `xcomp`.
- **`advcl:pred` for some adjectives.** CIRCSE, which in principle keeps `advcl:pred` for the free predicative (see [Predicative adjectives](praedicatiuum.md)), also uses it for 4 adjectival object complements out of 21: after *praesto* (*te … praestare … insontem*, *securum … cultorem praestat*), *reddo* (*quae … inuiolata ac digna reddat*) and *habeo* (*quod habet proprium furor*), whereas *facio miserum*, *facere innocentes* are `xcomp`. UDante does the same 5 times. Nothing sets these verbs apart from the others: the complement is just as obligatory.
- **Complement or accusative and infinitive without *esse*.** After verbs of opinion (*puto*, *existimo*, *credo*, *duco*, *iudico*), one may hesitate between an object with its complement and an accusative and infinitive with *esse* understood (Pinkster, § 4.87: *Afros Romanam crederes aciem*). The treebanks almost always read a complement (`obj` + `xcomp`); only a few sentences have the adjective or noun as `ccomp`, with the accusative as its subject (CIRCSE 1, Perseus 1, PROIEL 4, UDante 3). When *esse* is written, it is an accusative and infinitive (see [Accusative and infinitive](accusativus-cum-infinitivo.md)).
- **Non-agreeing complements.** Pinkster also counts as object complements a prepositional phrase (*pro castris habete*), an adverb (*sic habent*) and the predicative dative (*odio habeo*). They are not counted here. UD likewise attaches a complement introduced by *as* (*regard her as honest*) as `xcomp`.
- **The passive.** The passive subject is `nsubj:pass` and the nominative complement `xcomp`, everywhere. CIRCSE once has `nsubj` (*scelus uirtus uocatur*). The passive of these verbs resembles the copula: *dicitur*, *uocatur*, *appellatur* are full verbs, and only *sum* is `cop` (see [Copula](copula.md)).

## Frequencies

After a verb meaning to make, render, elect (*facio*, *efficio*, *reddo*, *creo*, *declaro*, *designo*, *eligo*, *constituo*), consider (*puto*, *existimo*, *duco*, *iudico*, *arbitror*, *habeo*, *credo*, *numero*, *aestimo*), call (*appello*, *uoco*, *nomino*, *nuncupo*, *dico*) or show (*praesto*, *praebeo*): in the active, two nominal accusatives without preposition depending on the verb, excluding the subject of an infinitive and a dislocated object, or an adjective or noun in `ccomp` that carries an accusative subject without *esse*; in the passive, two nominatives depending on the verb. Complements that carry *esse* are left out. Analysis: voice, and the relations of the two words.

--8<-- "complementum-obiecti-frequences.en.md"

## Examples

Highlighted words are the verb, the object (or subject) and the complement. The last example shows an object complement in `advcl:pred` in CIRCSE.

--8<-- "complementum-obiecti-exemples.en.md"
