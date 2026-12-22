# Ablative absolute

*Caesare duce*, *urbe capta*, *regnante Hludouuico*: a noun in the ablative and a predicate agreeing with it form an adverbial clause with no conjunction. The predicate is usually a participle, sometimes a noun or an adjective. All standards make the predicate the head of the group and the noun its subject. They differ in the name of the relation that attaches the group to the main verb.

## Rule

!!! abstract "Standard"
    **ABS-1.** The predicate of the ablative absolute heads the group. It depends on the predicate of the main clause as `advcl:abs`. The predicate may be a participle (*urbe capta*), a noun (*Caesare duce*, *me consule*) or an adjective (*Hannibale uiuo*). A noun for the subject's mind, body or clothing with a participle (*demisso capite discessit*) comes under [PRD-6](praedicatiuum.md#rule).

    **ABS-2.** The ablative noun is the subject of that predicate:

    - `nsubj:pass` if the predicate is a passive participle (*urbe capta*);
    - `nsubj` in every other case: active or deponent participle (*regnante Hludouuico*, *duce profecto*), nominal or adjectival predicate.

    **ABS-3.** An ablative participle without a noun (*audito*, *comperto*, *cognito quod…*) is still `advcl:abs`. The clause that depends on it is its subject (`csubj:pass`).

    **ABS-4.** The nominative and accusative absolute (Pinkster II, § 16.95 and § 16.97) follow the same rules, with `advcl:abs`. So does the genitive absolute (§ 16.96).

    **ABS-5.** A connective relative inside an ablative absolute (*quibus rebus cognitis*) keeps its subject function (`nsubj:pass` of *cognitis*). Its clause is the root of the sentence ([REL-4](relativa.md#rule)).

    **ABS-6.** A subordinator inside the ablative absolute (*quasi re bene gesta*, *nisi munitis castris*, *quamuis repugnante populo*) is `mark` of the predicate, as before a finite verb, and the group stays `advcl:abs`, since this subtype depends on form ([GEN-6](principia.md#rule)). Before a participle or adjective agreeing with a noun of the main clause (*quamquam fessus*, *quasi praeteriens*) there is no ablative absolute: [CIR-6](circumstantiales.md#rule) or [COR-2](correlatiuae.md#rule).

**Tests.** Ablative absolute or ablative complement? Apply ABS-1 if two conditions hold: the group can be removed without making the sentence ungrammatical, and the noun is not an argument of the main verb. In *urbe potitus*, *urbe* is the ablative object of *potior* (`obl:arg`). It is not an ablative absolute.

**Grounds.**

- Pinkster (II, § 16.85–16.119) treats the ablative absolute as a non-finite satellite clause. He distinguishes:
    - the participial type (§ 16.89–16.93);
    - the nominal type (§ 16.115);
    - absolutes in other cases (§ 16.95–16.97, § 16.118).
- The noun is the subject of that clause, not a complement of the main verb (§ 16.90).
- The subtype `advcl:abs` is used by CIRCSE, Perseus, ITTB, UDante and LLCT. PROIEL does not distinguish it. The standard follows the majority.
- ABS-6 follows II, § 14.18 and 16.88–16.93: a subordinator specifies the relation of the ablative absolute to the main clause without changing the construction.

**Compared with adnotationes-latinae.** The rule is the same. This page extends it to participles without a noun and to the other cases.

## Summary

| Standard | Participle → main verb | Noun → participle |
|---|---|---|
| [CIRCSE](../normes/circse.md), [Perseus](../normes/perseus.md), [ITTB](../normes/ittb.md), [UDante](../normes/udante.md) | `advcl:abs` | `nsubj:pass` (passive participle) or `nsubj` (active participle) |
| [LLCT](../normes/llct.md) | `advcl:abs`; but the dating formula (*regnante domno nostro…*) is the root of a verbless sentence | same |
| [PROIEL (UD)](../normes/proiel-ud.md) | `advcl`, without a subtype: the ablative absolute is not distinguished from other adverbial participles | same |
| [LDT](../normes/ldt.md) | `ADV` | `SBJ` |
| [PROIEL](../normes/proiel.md) | `adv` | `sub` |
| [adnotationes-latinae](../normes/adnotationes.md) | `advcl:abs`, as in CIRCSE; also for a nominal predicate (*Caesare duce*: *duce* is the head) | `nsubj:pass` or `nsubj` |

The `advcl:abs` subtype makes visible a construction that the original formats marked only by case: in the LDT as in PROIEL, an ablative absolute is an `ADV` / `adv` like any other, recognisable only by its ablative subject.

### Points of divergence

- **The choice between `nsubj` and `nsubj:pass`** depends on the voice of the participle. Passive participles (*urbe capta*) dominate in CIRCSE, Perseus and PROIEL (70 to 80 %). In ITTB and UDante the two are evenly split, because scholastic and medieval Latin uses many present participles (*mediante*, *existente*, *manente*).
- **LLCT**: 70 % of the ablative absolutes found are the dating formula *regnante* (with the ruler's name), annotated as the root of the sentence. The treebank's profile reflects its documentary genre, not a disagreement on the analysis.
- **Nominal predicate** (*me consule*, *Caesare duce*): in the CIRCSE standard, the predicate noun or adjective is the head. The frequencies below count participles only.

## Frequencies

Ablative participles with an ablative subject: relation of the participle and relation of the noun.

--8<-- "ablativus-absolutus-frequences.en.md"

## Examples

The coloured words are the participle and its subject.

--8<-- "ablativus-absolutus-exemples.en.md"
