# Focus adverbs

*opus Placentinis quoque*, *etiam cum uxore*, *est et alia obseruatio*, *uel Priamo miseranda*, *paucis modo diebus*, *hoc solum*, *tantum ad rem*, *tum demum*, *saltem*, *praesertim cum*. These emphasizing particles bear on a word or phrase, their scope. They add it to others, mark it as the extreme case, single it out, or put it forward. The adnotationes-latinae standard gives them `advmod:emph`. The treebanks diverge on two points:

- the relation: `advmod:emph`, `advmod` or `discourse` (PROIEL);
- the category of *et* "also, even" (`CCONJ` in ITTB, LLCT and UDante).

## Rule

!!! abstract "Standard"
    **FOC-1.** Emphasizing particles are `advmod:emph` and depend on the word that is their scope. This covers additive and scalar particles (*etiam*, *quoque*, *et* and *uel* "also, even", *adeo* "even, indeed"), exclusive particles (*solum*, *tantum*, *modo*, *tantummodo*, *solummodo*, *dumtaxat*) and particularizing particles (*saltem*, *demum*, *praesertim*, *imprimis*). If the scope is the whole clause, or the predicate itself, they depend on the predicate.

    **FOC-2.** Categories:

    - *quoque* is `PART` (adnotationes-latinae standard);
    - *et* and *uel* "also, even" are `ADV` ([CO-2](coordinatio.md#rule) applies only to their coordinating use);
    - the other particles are `ADV`.

    **FOC-3.** Scope and position. The particle depends on the head of the constituent that is its scope, and its position shows which one. *quoque*, *solum*, *modo*, *demum*, *dumtaxat* and *adeo* follow their scope: they depend on the head of the constituent immediately before them. Exception: in *non solum* and *non modo*, *solum* and *modo* precede their scope (FOC-5). After *atque*, *ac* or *et*, *adeo* precedes its scope, the second conjunct, and depends on its head (*hoc consilio atque adeo hac amentia*). *etiam*, *et*, *uel*, *saltem*, *praesertim* and *imprimis* precede their scope: they depend on the head of the constituent immediately after them. *tantum*, *tantummodo* and *solummodo* have no fixed position: they depend on the head of whichever neighbouring constituent the meaning contrasts with others (*locum tantum… mutarat* "had changed only the place": *locum*; *tantummodo gloriae auidus* "greedy only for glory": *gloriae*). If the meaning does not decide, they depend on the constituent before them, as *solum* does, and at the start of a clause on the one after them. If the scope is a subordinate clause (*praesertim cum*, *saltem si*), the particle depends on the predicate of that clause. *etiam si* written as adjacent words is not covered: it is a compound subordinator ([CIR-5](circumstantiales.md#rule)).

    **FOC-4.** The following are not emphasizing particles and keep their ordinary analysis:

    - *quidem* and *equidem*: `PART` `discourse` (adnotationes-latinae standard, [NEG-4](negatio.md#rule));
    - *modo* "just now": `advmod:tmod` ([LT-3](loca-tempora.md#rule));
    - *modo* as a noun (*hoc modo*): `NOUN` `obl`;
    - *modo* "provided that": `SCONJ` `mark`;
    - *modo… modo* "now… now": each *modo* is `advmod:tmod` of its predicate;
    - *tantum* "so much" (*tantum ualet*): `advmod`;
    - *tantum* as a determiner (*tantum pecuniae*): `DET` ([DET-1](determinans.md#rule));
    - *solum* "ground": `NOUN`;
    - *quoque* as a form of *quisque*: attributive `DET` (*quinto quoque sulco*), `PRON` alone (*de quoque*) ([DET-3](determinans.md#rule));
    - *maxime* and *imprimis* as degree adverbs modifying an adjective or a verb: `advmod`;
    - *adeo* "so much, to such a degree" (*adeo… ut*): `advmod` ([COR-8](correlatiuae.md#rule)).

    **FOC-5.** *non solum… sed etiam* and *non modo… sed etiam*: *solum*, *modo* and *etiam* are `advmod:emph`, *non* is `advmod:neg`, and *sed* is `cc` ([CO-6](coordinatio.md#rule)). *solum* and *modo* depend on the head of the first term, which follows them, and *non* depends on *solum* or *modo*, the word it negates ([NEG-1](negatio.md#rule)). *etiam* and *sed* depend on the head of the second term (*non solum Romae sed etiam Athenis*: *solum* → *Romae*, *etiam* → *Athenis*).

    **FOC-6.** *praecipue*, *potissimum*, *maxime* "especially", *utique*, *certe* "at least": when they bear on a constituent (*haec potissimum causa*, *hoc certe tempore*), they are `ADV` `advmod:emph` of its head, like *praesertim*. *potissimum* usually follows its scope, the others precede it; meaning decides if both are possible. When they bear on the verb or the whole sentence (*certe scio*, *maxime uolo*), they are `advmod` of the predicate ([PAR-4](particulae.md#rule)). *hodieque* "to this day" is one word, `ADV` `advmod:tmod`. In *non nisi* "only", *non* negates the predicate, and the term with *nisi* follows [CIR-6](circumstantiales.md#rule).

**Tests.**

1. Emphasis or degree? If the particle can be removed without changing what is asserted, and it only marks a constituent as added, excluded or highlighted, it is FOC-1. If it answers "how much?" or "to what extent?", it is a degree adverb (`advmod`).
2. Coordinating or focusing *et*? If there is no conjunct with the same function before *et*, *et* is focusing ("also", "even"): FOC-1. The first member of a pair (*et… et*, *uel… uel*) remains a coordinator ([CO-2](coordinatio.md#rule)): the conjunct it opens precedes the other one.
3. Emphasizing particle or clause adverb? Pinkster's formal criteria (§ 22.20): an emphasizing particle cannot be coordinated with a similar word (*et*, *-que*, *sed*), cannot be followed by *quidem*, and does not open the sentence. A word free of these restrictions, or one that bears on the whole clause as a degree adverb (*in primis* "particularly", *maxime*), is `advmod` (FOC-4).

**Grounds.**

- Pinkster (II, § 22.20–22.24) distinguishes emphasizing particles from clause adverbs. They have a word or phrase in their scope, and they cannot be coordinated with one another (§ 22.20). Hence FOC-1 and test 1.
- He gives three formal criteria: no coordination with a similar word, no following *quidem*, never sentence-initial. *in primis* escapes them, and it is then a degree adverb bearing on the clause (§ 22.20, ex. c; § 10.68). Hence test 3.
- These criteria hold for the whole class. The three types he then distinguishes, additive, exclusive and particularizing, are separated "mainly on broad semantic grounds" (§ 22.20, n. 84). Meaning separates the subclasses, syntax unites them. A single relation, `advmod:emph`, therefore covers *solum* as well as *etiam*.
- Particularizing particles can also serve as clause adverbs (§ 22.24); they are then `advmod`, by test 3.
- UD uses `advmod:emph` for exclusive particles in other languages too (Czech *jen*, *pouze* "only").
- He classifies them as:
    - additive (*quoque*, *et*, *etiam*, § 22.21);
    - scalar additive ("even": *et*, *etiam*, *uel*, *adeo*, § 22.22);
    - exclusive (*modo*, *solum*, *tantum*, *tantummodo*, § 22.23);
    - particularizing (§ 22.24).
- Position is the basis of FOC-3:
    - *quoque* follows the word in its scope (§ 22.20);
    - *et* and *etiam* precede it (§ 22.21);
    - *adeo* "even, indeed" follows it, except after *atque*, where it precedes the second conjunct (§ 22.22, ex. m: *hoc consilio atque adeo hac amentia*);
    - *modo* and *solum* usually follow it (§ 22.23);
    - *tantum* and *tantummodo* mean the same as *solum*, but their position is "less restricted" (§ 22.23). Pinkster shows them after their scope (*locum tantum*, *annum tantum modo*, *unum tantum*, *uulneribus tantummodo*) as well as before it (*tantummodo commoditatis*, *tantummodo gloriae auidus*, *tantum modo ordinis*). Position is not enough, so the meaning identifies the scope. The treebanks do not settle it either: adverbial *tantum* (`advmod` or `advmod:emph`) depends on a preceding word in 523 cases and on a following one in 332;
    - *solummodo*, rare and late, which Pinkster cites once, before its scope (*qui uos solummodo occidere possunt*, Tert.), goes with *tantummodo*. The default is that of *solum*, whose meaning these words share. It is also the practice of ITTB, the only treebank where these words are frequent: *tantum* there mostly depends on the constituent before it (244 cases, against 40 for the one after it). LLCT attaches them to the predicate, which loses the scope. This default was validated on 13 December 2026;
    - *adeo* "so much" (*adeo… ut*) is a degree adverb, hence FOC-4.
- Pinkster treats *quidem* and *equidem* separately, among particularizing particles with an interactional role (§ 22.25). The adnotationes-latinae standard makes them `discourse`. Hence FOC-4.
- FOC-6 follows II, § 22.21–22.40, which places *praecipue*, *potissimum* and *maxime* among the particularizers with *praesertim*, and gives them both scopes.

**Compared with adnotationes-latinae.** That standard makes *etiam*, *quoque* and *et* "even" `advmod:emph`. It makes *quoque* and *quidem* `PART`, *etiam*, *et* and *uel* "even" `ADV`, and *quidem* `discourse`. This page keeps those choices. **Validated departure** (12 December 2026): it extends `advmod:emph` to Pinkster's other emphasizing particles, exclusive (*solum*, *tantum*, *modo*) and particularizing (*saltem*, *demum*, *praesertim*). That standard does not name them, and its general rule would make them `advmod`. Pinkster puts them in a single class with *etiam* and *quoque* (§ 22.20). The treebanks, except UDante for *solum* (48 cases), use `advmod`: ITTB for some 550 *solum* and 390 *tantum*, LLCT for some 330 *tantum*. The standard follows them for *tantum* "so much" and *modo* "just now" (FOC-4), not for the exclusive use. FOC-6 extends this analysis to *praecipue*, *potissimum*, *maxime*, *utique* and *certe* when they bear on a constituent (22 December 2026, after Pinkster); the standard does not mention them and leaves them `advmod`.

## Summary

| Standard | *etiam* | *quoque* | *et* "also" | *solum*, *tantum* "only" |
|---|---|---|---|---|
| UD (general rule) | `advmod` | `advmod` | `advmod` | `advmod` |
| [CIRCSE](../normes/circse.md) | `advmod:emph` | `PART` `advmod:emph`; sometimes `discourse` | `ADV` or **`CCONJ`** `advmod:emph` | `advmod` |
| [Perseus](../normes/perseus.md) | `advmod:emph` | `PART` `advmod:emph` | **`CCONJ`** `advmod:emph` | `advmod` |
| [PROIEL (UD)](../normes/proiel-ud.md) | **`discourse`** | **`ADV` `discourse`** | **`discourse`** | `advmod` |
| [ITTB](../normes/ittb.md) | `advmod:emph` | `PART` `discourse` | **`CCONJ`** `advmod:emph` | `advmod` |
| [LLCT](../normes/llct.md) | `advmod` | — | **`CCONJ`** `advmod:emph` | `advmod` |
| [UDante](../normes/udante.md) | `advmod:emph` | `PART` **`discourse`** | **`CCONJ`** `advmod:emph` | *solum* `advmod:emph`, *tantum* `advmod` |
| [adnotationes-latinae](../normes/adnotationes.md) | `ADV` `advmod:emph` | `PART` `advmod:emph` | `ADV` `advmod:emph` | `advmod` (general case) |

### Points of divergence

- ***discourse*.** PROIEL attaches *etiam* (403 cases), *et* "also" (545) and *quoque* (59) as `discourse`, like connectives.
- ***et* "also".** ITTB (870 cases), LLCT (486), Perseus (45) and UDante (72) keep it as `CCONJ` with the relation `advmod:emph`. CIRCSE splits evenly between `CCONJ` and `ADV`.
- **Exclusive particles.** Only UDante makes *solum* `advmod:emph` (48 cases). The other treebanks use `advmod` for *solum* and *tantum*.

## Frequencies

Each *etiam*, *quoque*, *solum*, *tantum*, *tantummodo*, *solummodo*, *modo*, *dumtaxat*, *saltem*, *demum*, *praesertim* and *imprimis* is counted with its category and relation. Nouns, determiners and *modo* as a conjunction are left out. Each *et* or *uel* that is neither coordinating nor fixed is also counted.

--8<-- "focus-frequences.en.md"

## Examples

The highlighted word is the particle. The last two examples show *etiam* as `discourse` in PROIEL and *et* "also" as `CCONJ` in ITTB.

--8<-- "focus-exemples.en.md"
