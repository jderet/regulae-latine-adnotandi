# Completive *ut* and *ne* clauses

*Rogabat eum ut daemonium eiceret*, *decreuit ne quid res publica detrimenti caperet*, *timui ne… descenderet*: after verbs of asking, ordering, striving and fearing, a clause with *ut* or *ne* and the subjunctive states what is asked, ordered or feared. It stands in place of an object, like the infinitive after *iubeo*; but it has the form of a purpose clause (*ut* + subjunctive), which UD classes among adverbial clauses. Is it `ccomp` or `advcl`?

## Rule

!!! abstract "Standard"
    **UT-1.** A clause in *ut*, *ne*, *ut non* or *quominus* with the subjunctive is `ccomp` of the verb whose argument it is, or `csubj` if it is the subject, and `csubj:pass` if it is the subject of a passive verb (*imperatum est ut*, *persuasum est ut*). *ut* / *ne* is `SCONJ` `mark`. If a pronoun announces it (*id ago ut…*), it depends on that pronoun as `acl` ([QQ-3](quod-quin.md#rule)). This applies to verbs of:

    - asking, ordering, advising and striving (*rogo*, *oro*, *impero*, *hortor*, *curo*, *operam do*, *decerno*);
    - fearing (*timeo ne*, *uereor ut*);
    - hindering (*impedio*, *obsto quominus*);
    - bringing about (*facio*, *efficio*, *committo ut*);
    - and to impersonal verbs of happening (*accidit*, *fit*, *sequitur ut*: `csubj`).

    **UT-2.** An adverbial purpose or result clause is `advcl`. No verb requires it (*uenit ut uideret*; *tanta uis fuit ut…*).

    **UT-3.** An *ut* clause that complements a noun (*spes ut…*, *consilium ne…*) is `acl`.

    **UT-4.** *fore ut* and *futurum esse ut* + subjunctive, standing in for the future infinitive: *fore* or *futurum* (lemma *sum*, `AUX`) is the head, like existential *sum* ([COP-2](copula.md#rule)), and the *ut* clause is its `csubj` ([IMP-1](impersonalia.md#rule)). *esse* is `aux` of *futurum* ([COP-3](copula.md#rule)). The whole takes the relation of the infinitive clause: `ccomp` of *spero*, *puto* ([ACI-1](accusativus-cum-infinitivo.md#rule)).

    **UT-5.** Subjunctive without a subordinator after a verb of asking or wanting (*te oro adiutor sis*, *rogauit uenires*, *sine ueniat*): the clause is `ccomp` of the verb, as with *ut* ([MOD-3](modus.md#rule)), and `csubj` if the verb is impersonal ([IMP-1](impersonalia.md#rule)). *oro*, *quaeso*, *rogo*, *obsecro* in the first person of the present, with no complement or other dependent of their own (*pacem faciatis oro*), are parentheticals ([OR-4](oratio.md#rule)): the command is then the main clause.

    **UT-6.** *tantum abest ut… ut…* (*tantum abest ut nostra miremur, ut…*): the first *ut* clause is the subject, `csubj` of *abest*; the second is a result clause, `advcl` of *abest* ([COR-8](correlatiuae.md#rule)). *tantum* is `ADV` `advmod`.

**Tests.** Replace the clause with *id* or *hoc*. If the verb can take that object (*id rogo*, *id timeo*, *id efficio*), apply UT-1. If the clause answers "in order to do what?" and the verb is complete without it, apply UT-2.

**Grounds.**

- Pinkster (II, § 15.64) calls these "finite imperative argument clauses". He says that the *ne* clause after *dico* "functions as the object of the verb".
- He treats *ne* clauses after verbs of fearing as declarative argument clauses (II, § 15.4 ff.). So are *ut* clauses after *committo*, *efficio* and *accidit*.
- Adverbial purpose and result clauses are satellites (ch. 16).
- UD's distinction (`ccomp` for an argument, `advcl` for an adjunct) matches Pinkster's exactly.
- PROIEL (83 %) and LLCT (76 %) follow it. CIRCSE annotates by form and makes these clauses `advcl`.
- Pinkster describes *fore ut* and *futurum esse ut* + subjunctive as substitutes for the future infinitive, first for verbs without a supine (I, § 7.73); hence UT-4.
- UT-5 follows II, § 15.83: the stereotyped expressions are called paratactic, but *te oro adiutor sis* has every feature of subordination. UT-6 follows II, § 15.31.

**Compared with adnotationes-latinae.** The rule is the same. It settles, against CIRCSE, the question the norm left open.

## At a glance

| Standard | *rogo ut*, *impero ut*, *timeo ne* | Purpose clause (*uenit ut uideret*) |
|---|---|---|
| UD (general rule) | `ccomp`: the clause is an argument of the verb | `advcl` |
| [CIRCSE](../normes/circse.md) | **`advcl`**, like a purpose clause (`ccomp` almost never) | `advcl` |
| [Perseus](../normes/perseus.md) | mostly `advcl`, otherwise `ccomp` | `advcl` |
| [PROIEL (UD)](../normes/proiel-ud.md) | **`ccomp`** (83%) | `advcl` |
| [ITTB](../normes/ittb.md), [UDante](../normes/udante.md) | split (few cases) | `advcl` |
| [LLCT](../normes/llct.md) | `ccomp` (76%) | `advcl` |
| [LDT](../normes/ldt.md) | the conjunction (`AuxC`) is the head; the verb below it bears the function of the clause, `OBJ` or, most often, `ADV` (*timui ne… descenderet*) | `ADV` |
| [PROIEL](../normes/proiel.md) | the conjunction is the head, as `comp` (completive), distinct from `adv`; the verb depends on it as `pred` | `adv` |
| [adnotationes-latinae](../normes/adnotationes.md) | **`ccomp`**, like UD and PROIEL, but against CIRCSE | `advcl` |

### Points of divergence

- **CIRCSE against UD.** The UD guidelines make the completive clause `ccomp`, and PROIEL, which already distinguished `comp` from `adv` in its original format, keeps to this. CIRCSE makes every *ut* or *ne* clause with the subjunctive `advcl`: 75 `advcl` against 1 `ccomp` in the whole treebank, whatever the verb. Form prevails over function.
- **The adnotationes-latinae standard departs from CIRCSE here.** It prescribes `ccomp` for *ut* clauses after verbs of asking, ordering and fearing. The choice is defensible (it is UD's), but it counts as errors, on CIRCSE and on Perseus, analyses that follow these treebanks: 9 differences on Sallust's *Catiline* (*effecerat ut… proderet*, *decreuit… ne quid… caperet*). The question remains open.
- **Perseus.** In the LDT, the verb under the conjunction bears the function of the whole clause: `OBJ` for a completive, `ADV` for an adverbial clause. *ut* clauses are mostly `ADV` there (under *ut*, 287 `ADV` verbs against 28 `OBJ` in LDT 2.1), even after a verb of fearing. The conversion keeps this trace (`advcl` against `ccomp`).
- **Little data.** Outside PROIEL (296 cases), the completive clauses found here are rare: 9 in CIRCSE, 28 in Perseus, fewer than 20 in ITTB, LLCT and UDante. The percentages for these treebanks are therefore fragile.

## Frequencies

Each subjunctive verb whose `mark` is *ut*, *uti* or *ne* and which depends on a verb of asking, ordering, striving or fearing: *rogo*, *oro*, *postulo*, *precor*, *obsecro*, *flagito*, *exoro*, *impetro*, *impero*, *praecipio*, *edico*, *decerno*, *statuo*, *moneo*, *admoneo*, *hortor*, *persuadeo*, *suadeo*, *efficio*, *perficio*, *curo*, *caueo*, *permitto*, *timeo*, *metuo*, *uereor*. The search is lexical: a purpose clause depending on one of these verbs is counted too. Analysis: relation of the clause.

--8<-- "ut-completiva-frequences.en.md"

## Examples

The highlighted words are the main verb, the conjunction and the verb of the completive clause.

--8<-- "ut-completiva-exemples.en.md"
