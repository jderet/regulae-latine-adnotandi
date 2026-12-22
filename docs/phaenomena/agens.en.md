# Agent complement

*a nemine iudicatur*, *uentis agitata*, *mihi faciendum est*: whoever or whatever performs the action of a passive verb is expressed by *a/ab* with the ablative, by the bare ablative for a force or a thing, and by the dative with the gerundive. UD offers the `obl:agent` subtype, which not every treebank uses. The question is which of these three constructions it covers.

## Rule

!!! abstract "Standard"
    **AG-1.** An *a/ab* + ablative complement of a passive verb or of a gerundive (*a te faciendum*) is `obl:agent` if it names the entity that would be the subject of the active verb (*a me factum*, *a Caesare uictus*). *a/ab* is `case`.

    **AG-2.** The dative of agent is `obl:agent`, with the gerundive (*mihi faciendum est*) and with the perfect passive (*mihi consilium captum est*).

    **AG-3.** The bare ablative of a thing that acts, whether cause or means, is `obl`, even under a passive: *uentis agitata*, *iugo premitur*, *fame interierunt*.

    **AG-4.** Origin after *natus*, *ortus* or *genitus* (*Ioue natus*, *ab Hercule ortus*) is `obl`. Separation in *a/ab* under a passive (*a Sarmatis separatur*) is `obl` or `obl:lmod` ([LT-1](loca-tempora.md#rule)).

    **AG-5.** *per* + accusative of a person, naming the intermediary through whom the action is done, is `obl`, never `obl:agent`, even under a passive (*per exploratores Caesar certior factus est*, *quod dictum est a Domino per prophetam*). This also holds when the *per* phrase names the party responsible for the action (*factae per Caesarem*). *per* is `case`.

    **AG-6.** *a/ab* + ablative outside the passive. With an active or deponent verb of passive meaning (*pereo*, *intereo*, *occido*, *cado*, *morior*, *uapulo*, *ueneo*, *fio*), a phrase naming a person is `obl:agent` (*perire ab hoste*), one naming a thing `obl` (*interire ab ardore*, AG-3). With an adjective (*a me pudica est*) the phrase is `obl`. With a verbal noun (*declaratio a populo*) it is `nmod` ([NOM-1](nomen.md#rule)).

**Tests.** Turn the sentence into the active. If the complement becomes the subject (*Caesar uicit*), apply AG-1 or AG-2. Otherwise, apply AG-3 or AG-4. A bare ablative is never `obl:agent`, even when it names a person. Neither is a *per* phrase, even if the test would make it the subject of the active (*exploratores Caesarem certiorem fecerunt*): only *a/ab* and the dative mark the agent (AG-5).

**Grounds.**

- Pinkster (I, § 5.8) contrasts two markings:
    - the agent, marked by *ab* + ablative and, with restrictions, by the dative;
    - the cause, marked by the bare ablative: *ventisque fluctibusque iactatae*, *interierint fame*.
- For him, origin (*natus*) belongs with verbs of descent (I, § 4.45).
- A *per* + accusative phrase naming a person usually denotes an "intermediate agent" (I, § 5.9: *per monitorem appellandi sunt*); Pinkster files it with instruments, *per* "through the agency of" (I, § 10.53: *seu qui ipse ambissit seu per internuntium*). He notes that it sometimes names the responsible party itself (*factae per Caesarem*, Caes. *Civ.* 2.5.1), and that this use becomes common in Late Latin. The standard does not follow this shade of meaning. It keeps to the marking: *a Domino per prophetam* (Matt. 1:22) shows both roles in one clause, and the agent is then the *a/ab* phrase alone.
- UD offers the subtype `obl:agent` for the agent of a passive.
- PROIEL and ITTB reserve it for *a/ab* (and the dative), and so follow Pinkster's distinction.
- AG-6 follows I, § 5.8, which extends *ab* to non-passive processes and states (*Alii a latronibus… dicebant*, with *mortuum* understood, Cic. *Fam.* 15.17.2), to an adjective (*tam a me pudica est*, Pl. *Cur.* 51) and, rarely, to a verbal noun (Cic. *Sest.* 122).

**Compared with adnotationes-latinae.** The rule is the same for AG-1 and AG-2 (decision 34). AG-5 does not depart from it: decision 105 leaves instrument and means as `obl`, and does not mention *per*. **Validated departure** (11 December 2026): it departs from the norm for AG-3 and AG-4. CIRCSE and decision 105 give `obl:agent` to the ablative of a force and to the parent after *natus*. The present standard follows Pinkster: the bare ablative is a cause (`obl`). This is also a formal criterion, whereas the line between force and instrument depended on meaning.

## At a glance

| Standard | *a me factum* | *uentis agitata* (force) | *mihi faciendum est* |
|---|---|---|---|
| UD (general rule) | `obl:agent` (optional subtype) or `obl` | `obl` | `obl` or `obl:agent` |
| [CIRCSE](../normes/circse.md) | `obl:agent` | **`obl:agent`** (106), `obl` for the instrument (236) | `obl:agent` |
| [Perseus](../normes/perseus.md) | `obl` (no subtype) | `obl` or `obj` | `obl` |
| [PROIEL (UD)](../normes/proiel-ud.md) | **`obl:agent`** (from `ag`) | `obl` (`obl:agent` 27 times) | `obl:agent` (43) or `obl:arg` |
| [ITTB](../normes/ittb.md) | **`obl:agent`** (85%) | `obl` (`obl:agent` 15 times) | `obl:arg` |
| [LLCT](../normes/llct.md) | **`obl:arg`** (99%) | `obl` | `obl:arg` |
| [UDante](../normes/udante.md) | `obl:agent`, `obl` or `obl:arg` | `obl:agent` (83) or `obl` (115) | `obl:arg` or `obl` |
| [LDT](../normes/ldt.md) | `OBJ` under `AuxP` (44 of 50) | `ADV` or `OBJ` | `OBJ` |
| [PROIEL](../normes/proiel.md) | `ag` on the preposition | `ag` (rare) | `ag` |
| [adnotationes-latinae](../normes/adnotationes.md) | `obl:agent` | `obl:agent` (decision 105) | `obl:agent` (decision 34) |

### Points of divergence

- **Subtype or not.** Perseus has no `obl:agent`: its agent is a plain `obl`, which the LDT annotated `OBJ` (44 *a/ab* complements out of 50 under a passive). LLCT, which has the subtype, uses it only twice. It files the agent with governed complements (`obl:arg`), including in charter formulas (*a me factum*, *rogatus a*). In PROIEL and ITTB the distinction is clear: the native `ag` becomes `obl:agent`.
- ***a/ab* is not always the agent.** Under a passive, *a/ab* also marks separation or origin (*a Sarmatis separatur*, *ab inferis reuersus*). In CIRCSE, 10 of 23 *a/ab* complements are agents; the others are `obl:lmod`, `obl:arg` or `obl`. In PROIEL, 28% remain `obl` (`obl` or `adv` in the native format).
- **The ablative of a force.** CIRCSE also gives `obl:agent` to the bare ablative of an acting thing (*deserta uento*, *iugo premitur*, *manu* 10 times) and to the parent after *natus* (*Ioue natus*, 8 times out of 12). This is the bulk of its agents: 112 of its 138 `obl:agent` are bare ablatives. Instrument and means stay `obl`, twice as many (236). UDante goes the same way (83 `obl:agent`, 115 `obl`). PROIEL and ITTB almost always keep the subtype for the *a/ab* complement and leave the bare ablative as `obl`.
- ***per* + person.** Under a passive, the *per* phrase stays `obl` almost everywhere. PROIEL makes it `obl:agent` 14 times (*quod dictum est per prophetas*), UDante 4 times and ITTB once, against 91, 66 and 855 `obl` for *per* + proper noun or pronoun.
- **The dative of agent.** CIRCSE and PROIEL make it `obl:agent`; ITTB, LLCT and UDante `obl:arg`, like a governed dative; Perseus `obl`.
- **adnotationes-latinae** follows CIRCSE on all three points (decisions 34 and 105). For the bare ablative, the line between force and instrument is a matter of meaning: the pipeline does not draw it by rule.

## Frequencies

Every nominal complement of a passive verb introduced by *a* or *ab* (`a/ab`); every bare dative of a gerundive construed with *sum* (`Dat`); every bare ablative that the treebank marks `obl:agent` (`Abl`). Analysis: construction and relation of the complement.

--8<-- "agens-frequences.en.md"

## Examples

The highlighted words are the complement and the verb. The last example shows an *a/ab* agent in CIRCSE, where most agents are bare ablatives.

--8<-- "agens-exemples.en.md"
