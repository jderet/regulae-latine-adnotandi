# Gerund and gerundive

*ars amandi*, *ad pacem petendam*, *Carthago delenda est*: the gerund (a verbal noun: *amandi*) and the gerundive in *-ndus* (a verbal adjective: *petendam*, *delenda*) share the same form. They raise three questions for the standards. Should they be distinguished in the morphology? In *ad pacem petendam*, which word is the head, the noun or the gerundive? And is the preposition `case`, as before a noun, or `mark`, as before a clause?

## Rule

!!! abstract "Standard"
    **GER-1.** The gerund and the gerundive are `VERB`, with the verb's lemma. The gerund has `VerbForm=Ger`, the gerundive `VerbForm=Gdv`.

    **GER-2.** A gerundive agreeing with a noun forms a "dominant" clause headed by the gerundive (*ad pacem petendam*: *petendam* is the head). The noun is its subject, `nsubj:pass`. The same holds in the genitive (*pacis petendae causa*) and in the dative. It is otherwise when the noun is itself the object of the verb (*curo pontem faciendum*: GER-4), and when the gerundive is attributive or predicative (*uir laudandus*, *libros legendos misit*: GER-6). *ab urbe condita* is treated alike for the participle ([PTC-3](participium.md#rule)).

    **GER-3.** A preposition introducing a gerund or gerundive (*ad*, *in*, *de*, *ob*) is `mark` of the *-nd-* form. The gerund keeps its verbal dependents (*ad pugnandum*; *cupiditas agros uastandi*: *agros* `obj`).

    **GER-4.** The relation of the group in the sentence:

    - adjunct of a verb (purpose, means): `advcl`;
    - complement of a noun (*ars dicendi*, *causa*): `acl`;
    - complement of an adjective: `xcomp` for a gerund, which has no subject of its own (*cupidus uidendi*), `ccomp` for a gerundive, whose noun is its subject (*cupidus urbis uidendae*), as in [CN-2](complementa.md#rule);
    - object of *curo*, *loco*, or *do* "give to be done" (*curo pontem faciendum*): `xcomp`, with the noun as `obj` of the verb;
    - another argument of a verb, in the genitive, dative or ablative or with a preposition (*agris colendis praeest*, *studet armis componendis*): `ccomp`, because the noun is not the verb's object: it is `nsubj:pass` of the gerundive (GER-2), which thus has its own subject. With a gerund (*studet scribendo*), `xcomp`;
    - genitive or dative predicate with *sum* (*quae res euertendae rei publicae solent esse*, *soluendo non erat*, *oneri ferendo est*): the gerundive is the head, like any predicate ([COP-1](copula.md#rule)), and *rei publicae* is its `nsubj:pass`.

    **GER-5.** In the obligative periphrasis (*delenda est Carthago*), the gerundive is the head and *sum* is `aux:pass` ([COP-3](copula.md#rule)). The dative of agent is `obl:agent` ([AG-2](agens.md#rule)).

    **GER-6.** In two uses the agreeing gerundive is not the head of the group: the noun keeps its relation in the sentence.

    - Attribute, meaning "worthy of, that must be" (*facta miranda*, *uir laudandus*, *pudendis uulneribus*, *ius iurandum*): `acl` of the noun, like the attributive participle ([PTC-1](participium.md#rule)). It stays `VERB`, never `amod`.
    - Predicative, with the object of a verb such as *do*, *trado*, *mitto*, *relinquo*, *accipio*, *suscipio*, *conduco*, *rogo*, *habeo* (*libros legendos misit*, *filium adoptandum dedit*, *agrum colendum habebat*), or with the subject in the passive (*res publica mihi traditur sustinenda*): `advcl:pred` of the verb, like any secondary predicate ([PRD-1](praedicatiuum.md#rule)).

    **GER-7.** Impersonal *-ndum est* with an accusative object (*agitandum est uigilias*, *aeternas poenas timendum est*): the form in *-ndum* is the head, *est* is `aux:pass` (GER-5), and the accusative is `obj`. There is no subject. *habeo* + gerund (*pugnandum habebam* "I had to fight"): the gerund is `xcomp` of *habeo*.

    **GER-8.** A genitive noun with a genitive gerund that does not agree with it (*lucis tuendi copia*, *eius uidendi cupidus*): the gerund follows GER-4 (`acl` of the noun, `xcomp` of the adjective), and the genitive depends on the same noun or adjective, as `nmod` or `obl:arg`. It is not `obj` of the gerund, which would require the accusative.

**Tests.** Gerund or gerundive? A neuter singular form with no agreeing noun is a gerund. A form agreeing with a noun is a gerundive.

Attribute or dominant? If the gerundive can be replaced by an adjective in *-bilis* (*laudandus* → *laudabilis*), it is an attribute (GER-6). If it translates as an action noun (*ad pacem petendam* "for the seeking of peace"), it is dominant (GER-2).

Object of *curo* or predicative? If the thing results from the action of the gerundive, or the verb means "have done" (*pontem faciendum curat*: the bridge does not exist yet), it is `xcomp` (GER-4). If the thing already exists and the verb gives, sends or receives it (*filium adoptandum dedit*), it is `advcl:pred` (GER-6).

**Grounds.**

- Pinkster (II, § 14.14; § 15.135–15.142) describes "dominant" gerundial and gerundival clauses. In these clauses the gerundive is the predicate and the noun its subject, like *ab urbe condita* for the participle (§ 15.132). He sets them apart from a noun phrase with an attribute.
- A clause with its own subject is `ccomp`, not `xcomp` ([GEN-11](principia.md#rule)), hence GER-4.
- In § 15.141 he gives the gerundival clause as a dative argument (*bello gerendo M. Catonem praefecisti*, Cic. *Dom.* 20) and as a genitive predicate (ex. i, Cic. *Ver.* 2.132). He limits its use as object to *curo*, *do* and *loco*, whose object is mostly the result of the action ("effected"), and contrasts it with the secondary predicate, whose object exists beforehand ("affected").
- That secondary predicate is described in § 21.9: *do*, *mitto*, *rogo*, *suscipio*, and *habeo* (*agrum colendum habebat*, Ter. *Ph.* 364–365). It agrees with the object, or with the subject in the passive (Cic. *Mur.* 3). A secondary predicate depends on the verb (PRD-1), hence `advcl:pred`.
- The attributive use is described in I, § 11.44: the gerundive almost always comes from a verb of evaluation (*contemnendus*, *laudandus*, *mirandus*, but not *aedificandus*) and means the same as an adjective in *-bilis*. The set phrase *ius iurandum* follows the same analysis.
- He lists *laudandus sum* among the auxiliary uses of *sum* (I, § 4.93).
- UD attaches a word that introduces a clause as `mark`, even when it is a preposition.
- The `Ger` / `Gdv` distinction is that of both native formats, CIRCSE and PROIEL.
- GER-7 follows I, § 5.39 and 5.41. GER-8 follows II, § 17.18: *tuendi* depends on *copia*, and *lucis* completes the whole. The dative predicate is described in II, § 15.137.

**Compared with adnotationes-latinae.** The morphology and the periphrasis follow the norm. That standard does not settle the agreeing gerundive outside the periphrasis. GER-2 makes it the head, like the dominant participle of [PTC-3](participium.md#rule): a **validated departure** (11 December 2026). The written norm did not settle the prepositional group. GER-3 chooses `mark`, like CIRCSE, LLCT and UDante, against PROIEL and ITTB (`case`).

## Summary

| Standard | Morphology | *ad (pacem) petendam* | *delenda est* |
|---|---|---|---|
| [CIRCSE](../normes/circse.md) | `VerbForm=Ger` / `VerbForm=Gdv` (mostly) | *-nd-* form is the head, preposition `mark` (only 3 cases) | gerundive is the head, *sum* is `aux:pass` |
| [PROIEL (UD)](../normes/proiel-ud.md) | `VerbForm=Ger` / `VerbForm=Gdv` | *-nd-* form is the head, preposition **`case`**, noun as `nsubj` | gerundive is the head, *sum* is `cop` |
| [ITTB](../normes/ittb.md) | `VerbForm=Part`, `Aspect=Prosp`, `Voice=Pass`: no distinction | *-nd-* form is the head, preposition **`case`**, noun as `obj` or `nsubj:pass` | gerundive is the head, *sum* is `aux:pass` |
| [LLCT](../normes/llct.md), [UDante](../normes/udante.md) | `VerbForm=Part`, `Aspect=Prosp`, `Voice=Pass` | *-nd-* form is the head, preposition **`mark`**; but in a quarter (UDante) to a third (LLCT) of cases the noun is the head and the gerundive is `acl` | gerundive is the head, *sum* is `aux:pass` (UDante) |
| [Perseus](../normes/perseus.md) | `VerbForm=Part`, `Aspect=Prosp`, `Voice=Pass` | varies (few examples) | gerundive is the head, *sum* is `aux:pass` |
| [LDT](../normes/ldt.md) | mood `d` (gerund) / `g` (gerundive) in the tag | the preposition is the head (`AuxP`); under it, usually the *-nd-* form, sometimes the noun with the gerundive as `ATR` | *sum* is the head, gerundive `PNOM` |
| [PROIEL](../normes/proiel.md) | mood `d` / `g` in the tag | the preposition is the head; the *-nd-* form depends on it (`obl`) | *sum* is the head, gerundive `xobj` |
| [adnotationes-latinae](../normes/adnotationes.md) | as in CIRCSE: `Ger` / `Gdv`; UPOS VERB, lemma of the verb | not settled by the written standard | gerundive is the head, *sum* is `aux:pass` |

### Points of divergence

- **The morphological distinction** exists in both original formats (LDT and PROIEL), and in UD in CIRCSE and PROIEL. It is lost in Perseus, ITTB, LLCT and UDante, which render both forms as a passive "prospective" participle (`Aspect=Prosp`, like the future participle, but with `Voice=Pass`). Finding a gerund there requires context as well (neuter singular with no agreeing noun).
- **The prepositional phrase**: all UD treebanks usually make the *-nd-* form the head of the phrase. They differ in the relation of the preposition. PROIEL and ITTB treat it as before a noun (`case`). LLCT, UDante, CIRCSE and Perseus treat it as a conjunction introducing a clause (`mark`). LLCT also often keeps the nominal structure (*pacem* as head, *petendam* as `acl`). Prepositional phrases with a gerund or gerundive in the UD 2.18 data:

  | Structure | CIRCSE | Perseus | PROIEL | ITTB | LLCT | UDante |
  |---|---:|---:|---:|---:|---:|---:|
  | *-nd-* form as head, preposition `case` | 0 | 5 | 262 | 833 | 0 | 0 |
  | *-nd-* form as head, preposition `mark` | 3 | 11 | 0 | 23 | 359 | 68 |
  | noun as head, preposition on the noun | 0 | 3 | 30 | 74 | 233 | 21 |

- **The obligative periphrasis**: see the [Copula](copula.md) page.

## Frequencies

All *-nd-* forms identified by their features: part of speech, features and relation.

--8<-- "gerundium-gerundivum-frequences.en.md"

## Examples

The coloured word is the gerund or gerundive, with its preposition if it has one.

--8<-- "gerundium-gerundivum-exemples.en.md"
