# Correlatives and comparatives of manner

*estote perfecti sicut pater uester perfectus est*, *mitto uos sicut oues*, *sicut Ecclesia suum habet fundamentum, sic et Imperium*, *tam fortis quam prudens*, *tantus… quantus*, *talis… qualis*, *quo plures, eo melius*, *tam de casis quam de rebus*. A comparison of manner or equality relates two terms, either through a subordinator (*ut*, *sicut*, *uelut*, *tamquam*, *quasi*, *quemadmodum*, *prout*) or through a correlative pair (*ita… ut*, *tam… quam*, *tantus… quantus*). UD Latin gives `advcl:cmp` to comparative clauses. The treebanks diverge on three points:

- `advcl:cmp` or plain `advcl` for manner (ITTB);
- the category of *sicut* (`ADV` in PROIEL);
- whether the clause attaches to the predicate or to the correlative word.

## Rule

!!! abstract "Standard"
    **COR-1.** A clause of manner or comparison introduced by *ut*, *sicut*, *sicuti*, *uelut*, *ueluti*, *tamquam*, *quasi*, *quemadmodum*, *ceu* or *prout* is `advcl:cmp` of the predicate it modifies. The subordinator is `SCONJ` and depends on the predicate of its clause as `mark`. The predicate it modifies can also be a predicative noun or adjective (*perfecti sicut pater*).

    **COR-2.** A verbless comparative of manner (*sicut oues*, *uelut umbra*, *tamquam hostis*, *ut consul*) follows [ELL-3](ellipsis.md#rule). The promoted remnant is `advcl:cmp`, and the subordinator is its `mark`. It is not `obl:cmp`: only one-term comparison of degree ([CMP-2](comparatio.md#rule)) uses that relation.

    **COR-3.** A correlative of manner in the main clause (*ita*, *sic*, *item*, *proinde*, *perinde*, *eodem modo*) depends on the main predicate as `advmod` (or `obl` if it is nominal). The subordinate clause also depends on that predicate, not on the correlative ([CIR-4](circumstantiales.md#rule)). This holds whether the subordinate clause comes first (*sicut… sic*) or second (*ita… ut*).

    **COR-4.** Comparison of equality (*tam… quam*, *aeque… ac*, *non minus… quam*): *tam* is `advmod` of the word it grades. The clause or term introduced by *quam* depends on that same word ([CMP-5](comparatio.md#rule)). It is `advcl:cmp`, with *quam* as `mark`, if it contains a verb, and `obl:cmp`, with *quam* as `case`, if it is a single term ([CMP-2](comparatio.md#rule), [CMP-3](comparatio.md#rule)).

    **COR-5.** *tam… quam* "both… and", with no graded word and between two terms with the same function (*tam de casis quam de rebus*, *tam clerici quam laici*), is a coordination ([CO-6](coordinatio.md#rule)). The second term is `conj` of the first. *tam* and *quam* are `CCONJ`, each `cc` of the term it introduces.

    **COR-6.** *tantus… quantus*, *talis… qualis*, *tot… quot*, *totiens… quotiens*: the clause of *quantus*, *qualis*, *quot* or *quotiens* is comparative. It is `advcl:cmp` of the correlative, which carries the degree or quality ([CMP-5](comparatio.md#rule)). The relative keeps its function in its clause ([REL-3](relativa.md#rule)). The correlative keeps its own: `det` of a noun, subject complement, `obj`… *tantus*, *talis*, *quantus* and *qualis* are `DET` ([DET-1](determinans.md#rule)). Without a correlative (*qualis erat*, *quantum potest*, *quantum scio*, *quantum ad me attinet*), the clause of *quantus*, *qualis* or *quot* is `advcl:cmp` of the predicate it modifies. *quotiens* without *totiens* is a temporal subordinator, "whenever": `SCONJ` `mark`, clause `advcl` ([CIR-2](circumstantiales.md#rule)).

    **COR-7.** Proportional comparison (*quo… eo*, *quanto… tanto*): *quo* and *quanto* are the measure of difference in their clause, as `obl` ([CMP-6](comparatio.md#rule)). Their clause is `advcl:cmp` of the main predicate. *eo* (ablative of *is*, `DET`) and *tanto* are `obl` of the comparative in the main clause.

    **COR-8.** A consecutive clause announced by a correlative (*ita… ut*, *tam… ut*, *tantus… ut*, *adeo… ut*, *talis… ut*) is not comparative. It is `advcl` of the main predicate ([UT-2](ut-completiva.md#rule)); the correlative stays `advmod`, `amod` or `det`.

    **COR-9.** *quasi*, *tamquam* or *uelut* meaning "so to speak" or "about", with no comparison that can be reconstructed (*quasi quidam*, *quasi decem*), are `ADV` `advmod` of the word they modify.

    **COR-10.** Proportion with a superlative or a comparative. *ut quisque… ita* (*ut quisque est optimus, ita minime…*), *quam… tam* (*quam maxime… tam maxime*, *quam magis… tam magis*): the clause in *ut* or *quam* is `advcl:cmp` of the main predicate, as in COR-7, and its introducer is `mark`. *ita* and *tam* are `advmod` of the main predicate, or of the word they grade. *quisque* keeps its function in the first clause.

    **COR-11.** Limiting or explanatory *ut*. With a noun or phrase (*acuti homines, ut Siculi*, *multae, ut in homine Romano, litterae*, "for a Roman"), it follows COR-2: `advcl:cmp` of the qualified word. With a verb (*Clodius, ut erat furiosus*, *ut fit*), the clause is `advcl:cmp` of the predicate it explains. A noun with *ut* "in the capacity of" agreeing with a noun of the clause (*ut consul*) depends on the verb.

**Tests.**

1. Comparison of degree or of manner? If there is a graded word (*tam fortis*, *aeque*, *magis*) or a comparative, it is comparison of degree: the second term depends on that word (COR-4, [CMP-5](comparatio.md#rule)). Otherwise it is manner: the second term depends on the predicate (COR-1, COR-3).
2. Comparative or consecutive? If the clause can be translated "so that" or "to the point that" and makes no comparison, it is consecutive (COR-8).
3. Is *tam… quam* a coordination? Try *et… et*. If the meaning holds and no word is graded, it is COR-5.

**Grounds.**

- Pinkster (II, § 16.33) describes manner clauses, often called "comparative clauses of manner", as satellites. A correlative in the main clause (*sic*, *ita*, *proinde*) can announce them, and they can also serve as subject complement (*sic est ut narro*). Hence COR-1 and COR-3.
- Comparative clauses of degree, by contrast, are constituents required by the comparative element, *tam* included (§ 20.2). They resemble coordination (§ 20.2). Hence COR-4 and test 1.
- Consecutive clauses are distinct satellites (§ 16.54). Hence COR-8.
- UD Latin defines `advcl:cmp` for comparative clauses. Four treebanks out of six (CIRCSE, Perseus, LLCT, UDante) mostly use `advcl:cmp` under *sicut*; UDante does so 113 times.
- The adnotationes-latinae standard explicitly lists *qualis* clauses as `advcl:cmp`. Hence COR-6.
- COR-10 follows II, § 20.29–20.30. COR-11 follows II, § 16.35 and 20.25–20.26, and § 21.17 for *ut* before a secondary predicate.

**Compared with adnotationes-latinae.** That standard gives `advcl:cmp` to comparatives with *ut*, *sicut*, *quam*, *tamquam* and *qualis*, and `advcl` to consecutives with *tam… ut*. This page keeps those choices and does not depart from it. It settles the attachment, verbless comparatives and coordinating *tam… quam*.

## Summary

| Standard | *sicut pater perfectus est* | *sicut oues* | *tam fortis quam…* | *tam X quam Y* "both… and" |
|---|---|---|---|---|
| UD Latin | `advcl:cmp` | `advcl:cmp` | `advcl:cmp` | `conj` |
| [CIRCSE](../normes/circse.md) | `advcl:cmp`; *prout* `advcl` | `advcl:cmp` | — | — |
| [Perseus](../normes/perseus.md) | `advcl:cmp` | `advcl:cmp` | `conj` | — |
| [PROIEL (UD)](../normes/proiel-ud.md) | ***sicut* `ADV` `advcl`** | ***sicut* `ADV` `mark`**, `advcl:cmp` | `advmod` | — |
| [ITTB](../normes/ittb.md) | **`advcl`** | **`advcl`** | — | — |
| [LLCT](../normes/llct.md) | `advcl:cmp` | `advcl:cmp` | `advcl:cmp` | **`advcl:cmp`** |
| [UDante](../normes/udante.md) | `advcl:cmp` | `advcl:cmp` | `advcl:cmp` | — |
| [adnotationes-latinae](../normes/adnotationes.md) | not specified | not specified | not specified | not specified |

### Points of divergence

- ***advcl* or *advcl:cmp*.** ITTB attaches almost every *sicut* clause as plain `advcl` (1,426 with a verb, 820 without), and only 76 as `advcl:cmp`.
- **Category of *sicut*.** PROIEL makes it `ADV`. When the clause has a verb, *sicut* is its head as `advcl` (113 cases) and the verb depends on it. Without a verb, PROIEL uses it as `mark` (96 cases).
- **Coordinating *tam… quam*.** LLCT analyses the charter formula *tam… quam* "both… and" as `advcl:cmp` (120 cases where the clause does not depend on a graded word).
- ***prout*.** CIRCSE and UDante attach it as plain `advcl`.

## Frequencies

Three cases are counted:

- each manner subordinator (*sicut*, *sicuti*, *uelut*, *ueluti*, *tamquam*, *quasi*, *quemadmodum*, *ceu*, *prout*), with its category and relation, the relation of its clause, and whether the clause head is a verb;
- each *tam* followed by *quam*, with the relation of the second term and where it attaches (to the word *tam* modifies, to the correlative, or elsewhere);
- each *tantus*, *talis*, *tot*, *totiens* followed by the matching relative, with the relation of the relative clause and where it attaches.

--8<-- "correlatiuae-frequences.en.md"

## Examples

Highlighted words are the subordinator (or correlative) and the head of the second term. The last two examples show a *sicut* clause as plain `advcl` in ITTB, and *sicut* as `ADV` `mark` in PROIEL.

--8<-- "correlatiuae-exemples.en.md"
