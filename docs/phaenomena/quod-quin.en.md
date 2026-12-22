# *quod* and *quin* complement clauses

*accedit quod*, *praetereo quod*, *gaudeo quod*, *dixit quod per testes adprobare non poterat*, *apparet quod*, *hoc leue est quod sum nocens*, *ex hoc quod est appetibile*, *non dubito quin*, *nemo est quin sciat*: besides its causal use, *quod* (and in Late Latin *quia*, *quoniam*) introduces argument clauses. *quin* introduces argument clauses after a negated verb of doubting or hindering.

UD attaches an argument clause as `ccomp` or `csubj`, and a clause that explains a noun or pronoun as `acl`. The treebanks diverge mainly on two points:

- the boundary between `advcl` and an argument;
- the clause that develops a preparatory pronoun (*hoc… quod*).

## Rule

!!! abstract "Standard"
    **QQ-1.** A clause with *quod*, *quia* or *quoniam* that is the object of the verb is `ccomp`, and its subordinator is `SCONJ` `mark`. This covers:

    - verbs of saying, knowing and seeing (Late Latin: *dico quod*, *scio quia*, and likewise *quomodo* and *quemadmodum* "that", when they no longer express manner);
    - *praetereo*, *mitto*, *omitto* ("I pass over the fact that");
    - verbs of feeling (*gaudeo*, *doleo*, *laetor*, *miror*, *queror*);
    - verbs of praising, blaming, congratulating and thanking (*laudo*, *uitupero*, *accuso*, *obiurgo*, *excuso*, *gratulor*, *gratias ago*).

    The position of the clause makes no difference (*quod scribis, gaudeo*: `ccomp`). Nor does the person praised or blamed, whether object, dative or subject of the passive: in *laudo te quod uenisti*, *gratulor tibi quod uenisti* and *laudor quod ueni* the clause is `ccomp`, because it gives the content of the praise. After *damno* and *condemno*, the clause gives the reason: `advcl` (QQ-4).

    **QQ-2.** A *quod* clause that is the subject is `csubj`: *accedit quod*, *fit quod*, *bene accidit quod*, *apparet quod*, *constat quod*. After a passive verb (*dicitur quod*, *non dicitur quod*), it is `csubj:pass`.

    **QQ-3.** A *quod* clause that develops a preparatory pronoun or a noun of fact (*hoc… quod*, *illud… quod*, *ex eo quod*, *in hoc quod*, *ea res quod*) depends on that pronoun or noun as `acl`. The pronoun keeps its function: `nsubj`, `obj`, `obl`… The same holds for an *ut* or *ne* clause or an infinitive clause that develops a preparatory pronoun (*hoc utile est, ut…*, *id ago ut…*, *illud scio, te errare*): it depends on the pronoun as `acl`, not on the verb as `ccomp` or `csubj` ([UT-1](ut-completiva.md#rule), [ACI-1](accusativus-cum-infinitivo.md#rule)).

    So in *hoc leue est quod sum nocens*, *hoc* is `nsubj` of *leue*, and the clause is `acl` of *hoc*. This also applies to the compound subordinators of [CIR-5](circumstantiales.md#rule).

    **QQ-4.** Causal *quod* ("because") is `advcl` ([CIR-1](circumstantiales.md#rule)), including after *damno* and *condemno* (*damnatus est quod…*). *quod* of respect at the start of a sentence ("as to the fact that") is also `advcl` of the main predicate, when that predicate has no slot for the clause (*quod scribis…, mihi mens integra est*). In *quod ad me attinet* "as far as I am concerned" (and with *pertinet*), *quod* is not a subordinator: it is the relative (`PRON`, lemma *qui*), `nsubj` of *attinet*, and the clause is a free relative, `advcl:relcl` ([REL-2](relativa.md#rule)). The same holds for *quae ad… attinent*. *quantum ad… attinet* follows [COR-6](correlatiuae.md#rule), `advcl:cmp`. *quod* at the start of a sentence with no main clause (*quod nihil… praedicatur*, a heading or thesis) makes its clause the root.

    **QQ-5.** *quin*:

    - after a negated verb of doubting (*non dubito*, *quis dubitat*, *non est dubium*), its clause is `ccomp` (or `csubj` if the verb is impersonal);
    - after a negated verb of hindering or refraining (*non possum quin*, *non me teneo quin*, *nihil praetermisi quin*), it is also `ccomp`, even if a negated pronoun is the object of the verb;
    - after a negated impersonal (*fieri non potest quin*, *haud multum abest quin*), it is `csubj` ([IMP-1](impersonalia.md#rule));
    - after a negated main clause meaning "without" (*numquam… quin*), it is `advcl`;
    - after a negated pronoun that is the subject of *sum* (*nemo est quin sciat*, *nihil est quin*), it is `acl` of the pronoun.

    *quin* "why not" and *quin etiam* "what is more" are adverbs (`ADV` `advmod`), not subordinators. *quominus* falls under [UT-1](ut-completiva.md#rule).

    **QQ-6.** Relative or conjunction *quod*? If *quod* has a function in its clause (subject, object), it is the relative pronoun ([REL-3](relativa.md#rule)). Otherwise it is the conjunction `SCONJ`.

**Tests.**

1. Argument or adjunct? Replace the clause with *hoc*. If *gaudeo hoc*, *accedit hoc*, *praetereo hoc* work, it is an argument (QQ-1, QQ-2). If only *ideo* ("for that reason") works, it is causal (QQ-4). With a verb of praising or blaming, the person does not fill the slot of the clause: *laudo te quod uenisti* is still `ccomp` (QQ-1).
2. `acl` or argument? If a pronoun or noun in the main clause announces the clause (*hoc*, *illud*, *eo*, *res*), the clause depends on it (QQ-3). Otherwise it depends on the verb.
3. Conjunction or relative? Look for a missing subject or object in the clause. If one is missing and *quod* can fill it, it is a relative.

**Grounds.**

- Pinkster (II, § 15.4–15.44) studies finite declarative argument clauses. His Table 15.1 gives *quod* as an argument subordinator with:
    - *accedit*;
    - verbs meaning "to pass over";
    - verbs of feeling, praising and blaming;
    - verbs of perception and communication (Late Latin);
    - preparatory pronouns (*hoc*, *illud*).

    Hence QQ-1 to QQ-3.
- The same table gives *quin* after a negated main clause (*non dubito*). Hence QQ-5. § 15.38 counts among these arguments the *quin* clause of *abest* (*haud procul afuit quin*) and that of *non possum*, *facere non possum* and *fieri non potest*; the two impersonals have the clause as their subject (IMP-1). *numquam accedo quin* is a result clause, a satellite (§ 16.54), hence `advcl`. Pinkster adds *nemo est quin sciat* to it, but notes a case where this *quin* is coordinated with a relative clause (Var. *R.* 2.4.2); the standard keeps `acl` of the pronoun, as for *nemo est qui*.
- With *attinet* and *pertinet*, Pinkster separates *quod* from the plain linking *quod*: it is "the subject of a relative clause", with a plural *quae* (*quae ad custodiam religionis attinent*, V. Max. 1.1.14) (§ 16.38). He gives this clause the function of a theme (§ 22.14), but the standard keeps `dislocated` for an unmarked noun phrase ([EX-1](extra.md#rule)).
- *quod* of respect ("as to", § 16.38) and causal *quod* (§ 16.41) are satellites, and compound subordinators with *eo quod* are described in § 16.84. Hence QQ-4. An argument is recognised by what the verb requires, not by its position (I, § 4.3). In *Nam quod scribis te audire…, mihi uero mens integra est* (I, § 10.78), the main clause is complete.
- Verbs of praising, blaming, congratulating and thanking can have three arguments, including the person and the content (II, § 15.10: *Accusat eos quod eius modi de se sermones habuerint*). Pinkster grants that content and reason are sometimes hard to tell apart, and notes that *gratias ago quod* is debated; this standard keeps `ccomp` for the whole class. After *damno* and *condemno* he prefers the reason.
- The preparatory pronoun announces the clause (§ 14.16): it is the pronoun that has the function in the main clause. Hence `acl`.
- UD gives `ccomp` and `csubj` to argument clauses, and `acl` to a clause that modifies a noun or pronoun.
- ITTB, the treebank with the most *quod* complement clauses, uses `csubj` (2,499), `acl` (1,214), `csubj:pass` (1,057) and `ccomp` (840).
- *quomodo* and *quemadmodum* "that" are described in II, § 15.24: from the fourth century on, some uses are no longer interrogative.

**Compared with adnotationes-latinae.** That standard does not cover *quod* and *quin* complement clauses. This page does not depart from it.

## Summary

| Standard | *dixit quod* | *accedit quod* | *hoc… quod* | *non dubito quin* |
|---|---|---|---|---|
| UD (general rule) | `ccomp` | `csubj` | `acl` | `ccomp` |
| [CIRCSE](../normes/circse.md) | — | — | **`advcl`** | — |
| [Perseus](../normes/perseus.md) | `ccomp` | `csubj` | **`advcl`** | `ccomp`; sometimes **root** |
| [PROIEL (UD)](../normes/proiel-ud.md) | `ccomp` | `csubj` | `acl`; often **`advcl`** | `ccomp` |
| [ITTB](../normes/ittb.md) | `ccomp` | `csubj` | `acl` | `ccomp` or `advcl` |
| [LLCT](../normes/llct.md) | `ccomp` | — | — | — |
| [UDante](../normes/udante.md) | `ccomp` | `csubj` | `acl` or `conj:expl` | **`advcl:cmp`** |
| [adnotationes-latinae](../normes/adnotationes.md) | not specified | not specified | not specified | not specified |

### Points of divergence

- ***advcl* or argument.** CIRCSE and Perseus attach almost every *quod* clause as `advcl` (17 out of 24, and 33 out of 46), even after a preparatory pronoun (*hoc leue est quod sum nocens*). PROIEL does the same in half the cases.
- **Preparatory pronoun.** ITTB attaches the clause to the pronoun as `acl` (1,214 cases). CIRCSE and UDante sometimes make it an explanatory conjunct (`conj:expl`).
- **Root.** ITTB makes the *quod* clause the root when it opens a thesis or a heading (373 cases).
- ***quin*.** UDante makes it the subordinator of a comparative clause (`advcl:cmp`, 15 cases). Perseus makes its clause a root (3 cases).

## Frequencies

Each *quod*, *quin* or *quominus* used as `mark` is counted (the relative pronoun *quod* is left out). Analysis: the category of the subordinator and the relation of the clause it introduces.

--8<-- "quod-quin-frequences.en.md"

## Examples

Highlighted words are the subordinator and the predicate of its clause. The last three examples show:

- a clause as `acl` of a pronoun (*ex hoc quod*) in ITTB;
- *quin* as `advcl:cmp` in UDante;
- a *quod* clause as root in ITTB.

--8<-- "quod-quin-exemples.en.md"
