# Participles

*Possidens paelex domum*, *terribilem picea tectus caligine uultum*, *comminatus eiecit*: a participle agrees with a noun, expressed or not, and at the same time describes a circumstance of the action. Does it depend on the noun (attributive, `acl`) or on the verb (appositive, predicative, `advcl`)? Latin treebanks answer in very different ways, and the point weighs heavily on scores: participles are frequent, and each disagreement is a head error.

## Rule

!!! abstract "Standard"
    **PTC-1.** An attributive participle restricts or characterizes its noun independently of the time of the main action (*possidens paelex*, *res gestae*, *tela fabricata*). It depends on the noun as `acl`. A `VERB` participle is never `amod`; a lexicalized `ADJ` participle (PTC-5) is `amod`, like an adjective (*uir doctus*).

    **PTC-2.** A predicative (appositive) participle states the condition or action of its referent during the action of the main verb (*terribilem picea tectus caligine uultum*, *comminatus eiecit*, *quae hinc modo flens abiit*). It depends on the main verb as `advcl:pred`, whether or not the noun is expressed.

    **PTC-3.** A dominant participle carries the main content of the group and cannot be removed without changing what is said (*ab urbe condita*, *post Christum natum*, *occisus dictator*). It heads the group, and the noun is its subject: `nsubj:pass` if the participle is passive (*ab urbe condita*), `nsubj` if it is active or deponent (*post Christum natum*), as in the ablative absolute ([ABS-2](ablativus-absolutus.md#rule)). The group is a clause ([GEN-11](principia.md#rule)) and takes clause relations: `advcl` as an adjunct, `csubj` as subject (*occisus dictator facinus uidebatur*), `ccomp` when the verb requires it, `acl` when it complements a noun. The preposition that introduces it is its `mark` ([PRE-7](praepositiones.md#rule)), as before a gerundive ([GER-3](gerundium-gerundivum.md#rule)). The subject of the participle can itself be a clause, `csubj:pass` of a neuter participle (*auditum Philippum uenire terruit eos*: *auditum* `csubj` of *terruit*, *uenire* `csubj:pass` of *auditum*).

    **PTC-4.** A substantivized participle takes the relation of its function (`obj`, `nsubj`…). For its category and lemma, see [SUB-1](substantiuum.md#rule).

    **PTC-5.** Participles are `VERB`, with the verb's lemma. The exception is a lexicalized participle that the seven formal tests of [LD-4](../lemmatisatio/subordinata.md#4-regles) classify as `ADJ` ([LJ-5](../lemmatisatio/adiectiua.md)). It is then `ADJ`, under its own lemma. In the comparative or superlative (*doctior*), a participle is always `ADJ`. Coordinated with an adjective (*doctus et prudens*), or, for a present participle, followed by a genitive that its verb does not admit (*amans patriae*), it is `ADJ` if it has an adjective entry in the Vocabularium. With an object, a complement clause or an *ab* agent, it is always `VERB`. Otherwise, only the participle-adjectives that are `ADJ` by default in the closed list drawn from LASLA are (*doctus*, *notus*, *tacitus*, *apertus*, *paratus*, *sapiens*, *patiens*…): see the [full list](../lemmatisatio/subordinata.md#7-liste-fermee-des-participes-adjectifs) (277 `ADJ` by default out of 617). A substantivized participle falls under [SUB-1](substantiuum.md#rule) (PTC-4).

    **PTC-6.** A dominant noun or adjective under a preposition, without a participle (*ante me censorem* "before I was censor", *post liberam ciuitatem* "after the freeing of the state") has the same analysis as PTC-3. The predicate (*censorem*, *liberam*) is the head, `advcl`; the other term is its `nsubj`; the preposition is `mark` of the predicate. When the noun alone names an age or a state (*a puero*, *ab adulescentia*), it is an ordinary complement, `obl:tmod`, and the preposition is `case`. Without a preposition, a group of this kind can be a subject (*augebat metum gnarus seditionis hostis* "the fact that the enemy knew"): *gnarus* is `csubj` of *augebat*, and *hostis* `nsubj` of *gnarus*. Accept this only if the noun alone cannot be the subject.

    **PTC-7.** Accusative and participle after a verb of perception or representation (*tibicinam cantantem audio*, *uidi eum uenientem*, *Homerus Laertam facit colentem agrum*): the accusative is `obj` of the verb and the participle `advcl:pred` of the verb, like any predicative participle (PTC-2). It is neither `xcomp` nor `ccomp`. With an infinitive (*audio eam cantare*), it is an infinitive clause, `ccomp` ([ACI-1](accusativus-cum-infinitivo.md#rule)).

**Tests**, applied in order:

0. Does the participle carry the main content of the group, so that it translates as an action noun (*ab urbe condita* "since the founding of the city")? If so, apply PTC-3.
1. Can the participle be replaced by a restrictive relative clause ("the … who …") without changing who is meant, and does it hold outside the time of the main action? If so, apply PTC-1.
2. Can it be replaced by an adverbial clause ("while / after / because he …") whose subject is the noun? If so, apply PTC-2.
3. If the participle agrees with a noun that is not an argument of its verb (a genitive dependent of a noun, the object of a preposition), apply PTC-1.
4. If doubt remains for a participle agreeing with an argument of the main verb (subject, object, dative…) or with an unexpressed subject, apply PTC-2.

**Grounds.**

- Pinkster (II, ch. 21) counts the appositive participle among secondary predicates (§ 21.1, ex. *flens abiit*). It is an optional constituent, related to an argument it agrees with, but "it is not an attribute of that constituent". It holds at the time of the main verb.
- He also notes that an adverbial analysis does not always fit (§ 21.1).
- UD classes optional depictives as `advcl`.
- The subtype `advcl:pred` is the one used by CIRCSE and UDante.
- Attachment to the verb follows PROIEL, whose native format already separated the predicative (`xadv`) from the attribute (`atr`).
- The dominant participle is described by Pinkster in II, § 15.132 and § 14.14. He sees it as a clause, used as subject, argument or satellite (§ 14.14). In UD a clause takes only clause relations, and the word that introduces it is `mark`: hence `advcl`, `csubj`, `ccomp`, not `obl` or `nsubj`. LLCT and UDante already annotate a participle after a preposition this way (`mark` · `advcl`); PROIEL keeps `case` · `advcl`.
- The clausal subject of a dominant participle is described in II, § 15.133. PTC-6 follows II, § 16.98 and 16.119 (*ante me censorem*, Cic. *Sen.* 19), and II, § 15.144 for the subject without a preposition (Tac. *Ann.* 1.36.2), a rare pattern. PTC-7 follows II, § 21.8: Pinkster places this participle among the secondary predicates, related to the object, and distinguishes it from the infinitive clause (§ 15.98).

**Compared with adnotationes-latinae.** This is the main departure. CIRCSE and the adnotationes-latinae norm attach to the noun, as `acl`, any participle agreeing with an expressed noun, even in hyperbaton. The proposed standard attaches the predicative participle to the verb (PTC-2), following Pinkster and UD. `advcl:pred` therefore no longer depends on whether the noun is expressed. The same participle gets the same analysis whether its noun is written or not. This departure has been validated.

**Validated departure** (11 December 2026): PTC-3 also makes the dominant participle (*ab urbe condita*, *post Christum natum*) the head of the group, with the noun as `nsubj:pass`. That standard attaches every agreeing participle to the noun as `acl`. Pinkster (II, § 15) shows that in this construction the participle carries the main meaning: *ab urbe condita* means "since the founding of the city", not "since the founded city". Since 22 December 2026 this group is also treated as a clause: `advcl` or `csubj`, with the preposition as `mark` ([GEN-11](principia.md#rule)). [GER-2](gerundium-gerundivum.md#rule) applies the same analysis to the agreeing gerundive (*ad pacem petendam*), which that standard does not settle.

## At a glance

| Standard | Participle agreeing with an expressed noun | Participle with no expressed noun (*laetus uenit*) | Substantivised participle |
|---|---|---|---|
| [CIRCSE](../normes/circse.md) | **`acl` on the noun**, even in hyperbaton | `advcl:pred` on the verb | by its function (`obj`, `nsubj`…) |
| [Perseus](../normes/perseus.md) | **`amod` or `nmod`** on the noun, or `advcl` on the verb, depending on the LDT analysis (`ATR` or `ADV`) | `advcl` | by its function |
| [PROIEL (UD)](../normes/proiel-ud.md) | **`advcl` on the verb** most of the time; `acl` on the noun when attributive | `advcl` | by its function |
| [ITTB](../normes/ittb.md), [LLCT](../normes/llct.md) | `acl` on the noun | `advcl` | by its function, often `obl` in ITTB |
| [UDante](../normes/udante.md) | `acl` on the noun | `advcl:pred` | by its function |
| [LDT](../normes/ldt.md) | `ATR` (attribute) or `ADV` (adverbial), sometimes `ATV` / `AtvV` (predicative) | `ADV` | by its function |
| [PROIEL](../normes/proiel.md) | `xadv` on the verb, with a secondary `xsub` edge to the noun; `atr` when attributive | `xadv` | by its function |
| [adnotationes-latinae](../normes/adnotationes.md) | `acl` on the noun, even in hyperbaton (as in CIRCSE) | `advcl:pred` (decision 25) | by its function |

In CIRCSE and in the adnotationes-latinae standard, `amod` is reserved for adjectives: an attributive participle is `acl`. Perseus, which inherits the single `ATR` relation of the LDT, makes it `amod` or `nmod`.

### Points of divergence

- **Noun or verb.** The appositive participle, which describes the subject at the time of the action (*tectus caligine uultum*), depends on the noun in CIRCSE (`acl`, 61% of participles) and on the verb in PROIEL (`advcl`, 69%). The choice comes from the original formats. PROIEL has a relation of its own for predicatives, `xadv`, attached to the verb with a secondary edge to the noun (2,907 participles in the original treebank); the conversion makes it `advcl`. The LDT wavers between `ATR` (1,222 participles in LDT 2.1) and `ADV` (1,134); Perseus inherits the split between `amod` or `nmod` on one side and `advcl` on the other.
- **`advcl:pred`.** CIRCSE reserves this subtype for a participle whose noun is not expressed (*laetus uenit*, *sedens digerit*). It uses it for 22% of its participles, and rarely for a participle agreeing with an expressed noun.
- **`nmod` for an attribute.** Perseus makes 24% of its participles `nmod`, almost as many as `amod` (23%). For the most part these are not substantivised participles depending on a noun (*oculi sequentum*), but attributes agreeing with their noun: *antro aperto*, *ora indignantia*, *tela fabricata*. Both relations render the same LDT `ATR`.
- **Part of speech.** Almost all participles are VERB, in Perseus as in CIRCSE (Perseus: 1,277 out of 1,298; CIRCSE: 1,331 out of 1,363). The adnotationes-latinae standard makes lexicalised participles that have an entry in Lewis & Short ADJ, under their own lemma (*doctus*, *notus*, *perditus*, *tacitus*), which neither CIRCSE nor Perseus does.

## Frequencies

Each participle (`VerbForm=Part`), excluding gerundives and gerunds, periphrases (a participle with `aux` or `cop`), ablative absolutes (`advcl:abs`), roots and conjuncts. Analysis: relation of the participle, and part of speech of its head (a noun in the broad sense, or a verb).

--8<-- "participium-frequences.en.md"

## Examples

The highlighted words are the participle and its head. The last example, from the *Catilinarians*, shows a participle as `amod` in Perseus, where CIRCSE would have `acl`.

--8<-- "participium-exemples.en.md"
