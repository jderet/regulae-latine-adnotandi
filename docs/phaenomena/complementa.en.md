# Noun and adjective complement clauses

*nuntium accepi te quaestorem obtigisse*, *cupiditas ut nomen illustretur*, *potestatem habeam dare*, *rationem pro quid eas habere uoletis*, *dignus aperire librum*, *nauem facilis pati*, *dignus qui imperet*, *mihi uiuere Christus est*. A clause can complement a noun or an adjective just as it complements a verb: an infinitive clause, an *ut* clause, an indirect question, a free relative. UD attaches a noun's clausal complement as `acl`, and an adjective's as `xcomp` or `ccomp`. The treebanks also use other relations:

- `ccomp` under nouns (PROIEL);
- `xcomp` under nouns (LLCT);
- `acl` under adjectives (PROIEL, ITTB).

## Rule

!!! abstract "Standard"
    **CN-1.** A clause that complements a noun is `acl` of that noun, whatever its type. This covers:

    - an infinitive clause, with or without an accusative (*nuntium te quaestorem obtigisse*, *potestatem dare*; *tempus abeundi* falls under [GER-4](gerundium-gerundivum.md#rule));
    - an *ut* or *ne* clause (*spes ut*, *timor ne*);
    - an indirect question (*quaestio utrum*, *ratio pro quid*);
    - a *quod* clause ([QQ-3](quod-quin.md#rule)).

    Its internal structure does not change: the accusative of an infinitive clause stays its `nsubj` ([ACI-1](accusativus-cum-infinitivo.md#rule)).

    **CN-2.** A clause that complements an adjective depends on it:

    - as `xcomp` if it is an infinitive with no subject of its own, whose subject is the adjective's (*dignus aperire*, *paratus pugnare*, *facilis pati*, *nescius cedere*), as for the verbs of [ACI-2](accusativus-cum-infinitivo.md#rule);
    - as `ccomp` if it has its own subject or a subordinator (*dignus ut figam*, *certus eum uenturum*, *conscius quid fecerit*).

    **CN-3.** A relative clause without an antecedent that complements an adjective (*dignus qui imperet*, *indignos quos habeas*, *idoneus qui*) is `ccomp:relcl` of the adjective, following [REL-2](relativa.md#rule). The relative keeps its function inside the relative clause ([REL-3](relativa.md#rule)).

    **CN-4.** If the noun or adjective is the predicate of *sum* (expressed or not) and the clause is its subject, the clause is `csubj` of the predicate, not `acl` or `ccomp`. Examples: *tempus est abire*, *mos est*, *necesse est*, *opus est*, *facile est*, *utile est*, *aequum est*, *fas est*, and *mihi uiuere Christus est* ([IMP-1](impersonalia.md#rule), [COP-1](copula.md#rule)). If the predicate adjective has its own nominal subject (*paratus sum pugnare*), CN-2 applies again.

    **CN-5.** A clause that complements an adverb (*apte ad dicendum*, *satis ad uiuendum*) depends on it as `advcl`. A comparative clause falls under [COR-1](correlatiuae.md#rule).

    **CN-6.** *certiorem facere* and *certior fieri* + clause (*certiorem me fecit te uenisse*, *certior factus est quid ageretur*): the clause complements the adjective, `ccomp` of *certiorem* (CN-2). *certiorem* is `xcomp` of the verb ([OC-1](complementum-obiecti.md#rule), [OC-3](complementum-obiecti.md#rule)). With a noun and a support verb (*spem habeo fore ut*, *consilium cepit abire*, *potestatem fecit ut*), the clause is `acl` of the noun (CN-1), not an argument of the verb.

**Tests.**

1. Noun complement or verb complement? If the clause cannot attach to the verb without changing the meaning (*nuntium accepi te…*: *accepi te…* is impossible), it complements the noun (CN-1).
2. `xcomp` or `ccomp`? If the infinitive has no subject of its own and its subject is the adjective's, it is `xcomp`. Otherwise it is `ccomp`.
3. Subject or complement? With *sum*, replace the clause with *hoc*. If *hoc tempus est* or *hoc necesse est* works, the clause is the subject (CN-4).

**Grounds.**

- Pinkster (II, § 17.1) notes that clauses depending on a noun, adjective or adverb are mostly required by the meaning of that word, "comparable with arguments". These words belong to the same classes as the verbs that govern a clause (*nuntius* like *nuntio*, *cupiditas* like *cupio*).
- Hence a treatment parallel to that of verbs, using the relations UD allows under a noun (`acl`) or an adjective (`xcomp`, `ccomp`): CN-1 and CN-2.
- Two-place adjectives (§ 4.99–4.104) take a gerundive, an *ut* clause or a free relative (*dignus*, *indignus*, § 17.21 and § 18.19). Hence CN-3.
- Clauses at the adverb level are described in § 17.35. Hence CN-5.
- CN-6 follows II, § 17.22–17.28, which treats the clause after *certior* at the level of the adjective phrase, and § 17.2–17.16 for nouns with a support verb.

**Compared with adnotationes-latinae.** That standard makes an infinitive or clause that is the subject of a predicate `csubj` (*necesse est* + infinitive), as CN-4 does. It does not cover noun and adjective complements. This page does not depart from it.

## Summary

| Standard | noun + infinitive | noun + finite clause | adjective + infinitive | adjective + finite clause |
|---|---|---|---|---|
| UD (general rule) | `acl` | `acl` | `xcomp` | `ccomp` |
| [CIRCSE](../normes/circse.md) | `xcomp` or `csubj` | `acl` | `xcomp` | — |
| [Perseus](../normes/perseus.md) | `acl` | `acl` | `xcomp` | `ccomp` |
| [PROIEL (UD)](../normes/proiel-ud.md) | `acl` or **`ccomp`** | `acl`; sometimes **`ccomp`** | **`ccomp`** | **`acl`** or `ccomp` |
| [ITTB](../normes/ittb.md) | `acl` | `acl` | `xcomp`; sometimes `ccomp` | **`acl`** |
| [LLCT](../normes/llct.md) | **`xcomp`** or `acl` | `acl` | — | — |
| [UDante](../normes/udante.md) | `ccomp` or `csubj` | `acl` | `ccomp` or `xcomp` | — |
| [adnotationes-latinae](../normes/adnotationes.md) | not specified | not specified | not specified | not specified |

### Points of divergence

- ***ccomp* under a noun.** PROIEL attaches 68 finite clauses and 28 infinitives to a noun as `ccomp`, a relation UD keeps for complements of verbs or adjectives.
- ***xcomp* under a noun.** LLCT attaches the infinitive to *potestas* as `xcomp` (42 cases, *potestatem habeam dare*).
- ***acl* under an adjective.** PROIEL (82 cases) and ITTB (20) attach a finite clause to an adjective as `acl`.
- **Infinitive under an adjective.** PROIEL uses `ccomp` (29 cases); CIRCSE, Perseus and ITTB use `xcomp`.

## Frequencies

Each clause (a verb in the infinitive or a finite mood, excluding participles and relative clauses with an antecedent) that depends on a noun or adjective is counted, except the subject of a copular predicate. Analysis: noun or adjective head, infinitive or finite clause, and relation.

--8<-- "complementa-frequences.en.md"

## Examples

Highlighted words are the noun or adjective and the predicate of the clause. The last three examples show:

- an infinitive as `ccomp` of a noun in PROIEL;
- an infinitive as `xcomp` of *potestas* in LLCT;
- an infinitive as `ccomp` of *dignus* in PROIEL.

--8<-- "complementa-exemples.en.md"
