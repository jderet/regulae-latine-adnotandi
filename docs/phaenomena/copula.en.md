# Copula: *sum*

*Gallia est omnis diuisa*, *uita breuis est*, *Caesar consul erat*: the verb *sum* links a subject to a predicate (adjective, noun, pronoun, prepositional phrase, adverb). It is also an auxiliary (*amatus est*, *delenda est*) and can have a full meaning (*est deus*, "God exists"). The question is which word heads the copular clause: the verb or the predicate.

## Rule

!!! abstract "Standard"
    **COP-1.** *sum* (UPOS `AUX`, lemma *sum*) is `cop` whenever it has a predicate. The predicate is the head of the clause. It carries the subject (`nsubj`), the negation, the adjuncts and the clause's own relation in the sentence. The predicate may be:

    - a noun or pronoun in the nominative (*Caesar consul erat*);
    - an adjective, an adjectival participle, a quantifier or a numeral;
    - a genitive of quality or of belonging (*haec sunt ingenii*);
    - a predicative dative (*cordi est*);
    - an ablative of quality (*tam firmo pectore est*);
    - an adverb of state or manner (*bene est*);
    - a place expression (*Romae est*, *in conuiuio fuit*);
    - a possessive dative (*est mihi liber*: *mihi* is the head, *liber* `nsubj`).

    **COP-2.** *sum* is the head (still `AUX`) only when it has no predicate at all. This is the existential use: *fuit olim senex*, *est deus*, *sunt qui dicant*. A time adjunct (*olim*) does not count as a predicate.

    **COP-3.** Auxiliary *sum*. It is `aux:pass` in the perfect passive (*laudatus est*) and in the obligative periphrasis (*delenda est*). It is `aux` in the perfect of deponents (*locutus est*) and in the periphrastic future (*facturus est*). The verb form is the head.

    **COP-4.** Only *sum* is a copula. *fio*, *uideor*, *maneo*, *euado*, *nascor*, *appellor* and *dicor* are full verbs: they are heads, and their complement is `xcomp`.

**Tests.**

1. Perfect passive participle with *sum*. Ask whether it can take an agent or a time adjunct of the action (*urbs a Gallis capta est*). If so, it is verbal (COP-3). If not, it is adjectival (COP-1): *doctus est* "he is learned". When in doubt, apply COP-3.
2. An ablative or prepositional phrase with *sum* is a predicate (COP-1). It is an adjunct of existential *sum* only when it answers "when?" or "why?".
3. Inside an infinitive clause (*Orestem se esse*) the same rules apply: *Orestem* is the head, *se* `nsubj`, *esse* `cop`.

**Grounds.**

- Pinkster (*Oxford Latin Syntax* I, § 4.91–4.97) separates these uses of *sum*:
    - the copula, with a subject and a subject complement as arguments (§ 4.92; table 9.6 in § 9.21 lists what can be a subject complement);
    - the auxiliary: perfect passive, perfect of deponents, periphrastic future and the obligative periphrasis (§ 4.93);
    - existential *sum* (§ 4.94);
    - *sum* with an adverb (§ 4.95);
    - the copular verbs *fio* and *maneo* (§ 4.97).
- Pinkster treats *sum* with a place (§ 4.42) and *sum* with a possessive dative (§ 4.26) separately.
- UD requires the predicate to be the head, with *sum* as its `cop` dependent. It allows a single copula per language.
- For place and dative, the standard does not follow Pinkster's distinction of meaning, for two reasons:
    - most treebanks make *sum* `cop` there. For place: ITTB 1,926 against 183, PROIEL 410 against 75, CIRCSE 10 against 0, UDante 50 against 0;
    - above all, a clause must have the same tree whether or not *sum* is written (see [Verbless clauses](sine-verbo.md)).

**Compared with adnotationes-latinae.** The rule is the same. This page only spells out the participle test and the list of predicates.

## Summary

| Standard | Head of *Caesar consul erat* | *sum* | Predicate | Periphrasis *delenda est* |
|---|---|---|---|---|
| UD (all treebanks) | the predicate *consul* | `cop` | head (carries `nsubj`) | see below |
| [CIRCSE](../normes/circse.md), [Perseus](../normes/perseus.md), [ITTB](../normes/ittb.md), [UDante](../normes/udante.md) | predicate | `cop` | head | gerundive is the head, *sum* is `aux:pass` |
| [PROIEL (UD)](../normes/proiel-ud.md) | predicate | `cop` | head | gerundive is the head, *sum* is **`cop`** |
| [LDT](../normes/ldt.md), [IT-TB](../normes/it-tb.md) | ***sum*** (`PRED`) | head | `PNOM` | *sum* is the head, gerundive `PNOM` (measured in LDT 2.1) |
| [PROIEL](../normes/proiel.md) | ***sum*** (`pred`) | head | `xobj`, with a secondary `xsub` edge to the subject | *sum* is the head, gerundive `xobj` |
| [adnotationes-latinae](../normes/adnotationes.md) | predicate | `cop` | head | gerundive is the head, *sum* is `aux:pass` |

UD thus reverses the analysis of the original formats: where the LDT and PROIEL make *sum* the predicate, UD treats it as a function word that depends on the predicate. This choice, shared by all UD languages, aligns Latin with languages that have no overt copula (*omnia praeclara rara*): a clause without *sum* has the same head as a copular clause. See [Verbless clauses](sine-verbo.md).

### What varies between UD treebanks

- **Only *sum* is a copula.** Verbs of state (*fio*, *uideor*, *maneo*, *appellor*) are full verbs, and their predicate is `xcomp`. No treebank uses `cop` for any verb other than *sum*.
- **Obligative periphrasis** (*delenda est*, *seruandum est*): *sum* is `aux:pass` everywhere except PROIEL, where it stays `cop`. LLCT has almost no occurrences.
- **`aux` auxiliary**: PROIEL uses it for the perfect of deponents (*polliciti sunt*) and the future participle (*facturus est*); ITTB and LLCT mostly for the Late and Medieval Latin periphrasis *sum* + present participle (*est habens*).
- ***sum* as head**: when nothing can be the predicate (*est deus*, *sunt qui dicant*), *sum* heads its clause. This accounts for 10 to 20 % of occurrences in PROIEL, ITTB and LLCT, far fewer in CIRCSE and Perseus.

## Frequencies

Analysis of every occurrence of the lemma *sum*: the relation of *sum*, or "head" when it governs its clause.

--8<-- "copula-frequences.en.md"

## Examples

The coloured words are *sum* and its head.

--8<-- "copula-exemples.en.md"
