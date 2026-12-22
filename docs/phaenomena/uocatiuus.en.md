# Vocatives and interjections

*magister, adtuli filium meum*, *uos, patres conscripti*, *o nouercales manus*, *heu*, *ecce homo*, *uae uictis*, *age, dic*, *pro di immortales*: address and interjections stand outside the clause. Pinkster classes them as extraclausal expressions. UD nonetheless attaches them to the predicate, as `vocative` and `discourse`.

The treebanks agree on the vocative. They diverge on:

- *o* (`PART` `advmod:emph` or `INTJ` `discourse`);
- *ecce*;
- *uae* + dative;
- frozen verb forms such as *age*.

## Rule

!!! abstract "Standard"
    **VOC-1.** A noun (or pronoun, or nominalised adjective) used in address depends as `vocative` on the predicate of the clause it is addressed in. This holds wherever it stands: at the start, inserted, or at the end.

    If the address is written inside a subordinate clause (*si uenies, Marce, gaudebo*), it still depends on the main predicate, because it is addressed to the whole sentence. In direct speech, that main predicate is the predicate of the speech, not the verb of saying ([OR-1](oratio.md#rule)). On its own, with no clause (*o Romani!*), it is the root.

    **VOC-2.** A noun used in address has `Case=Voc`, even when its form is the same as the nominative (*patres conscripti*, *stulti*). Its dependents have their usual relations: *mea*, *bone* as `amod` or `det`, *adulescentum* as `nmod`.

    A second address to the same person (*mea dulcis Ipsitilla, meae deliciae*) is `appos` of the first ([NOM-3](nomen.md#rule)). An address to a different person is a second `vocative`.

    **VOC-3.** Interjections are `INTJ`: *o*, *heu*, *eheu*, *heus*, *eho*, *ecce*, *en*, *em*, *uae*, *pro*, *hem*, *ehem*, *euge*, *eia*, *ei*, and the oaths *hercle*, *mehercule*, *pol*, *edepol*, *ecastor*.

    An interjection depends as `discourse` on the predicate of the sentence it precedes or interrupts. *o* and *pro* before an address or an exclamation (*o nouercales manus*, *pro di immortales*, *o fortunatos*) depend on the following noun. On its own, an interjection is the root.

    **VOC-4.** *ecce* and *en* + nominative or accusative (*ecce homo*, *en Priamus*, *ecce me*) form a verbless sentence ([SV-1](sine-verbo.md#rule)). The noun is the root, and *ecce* depends on it as `discourse`. In *ecce tibi Sebosus!*, *tibi* is not what *ecce* points at but an ethical dative: it is `obl` of the noun, or of the verb if there is one ([OBQ-3](obliqui.md#rule)). The accusative of exclamation (*me miserum!*) is likewise the root.

    **VOC-5.** *uae*, *ei*, *heu* + dative (*uae uictis*, *ei mihi*): the interjection is the root, and the dative depends on it as `obl`. If the sentence has a verb, the interjection stays `discourse` of the verb and the dative is `obl` of the verb.

    **VOC-6.** Verbs used as interjections or formulas:

    - *age*, *agite* and *agedum* before an imperative or subjunctive (*age, dic*) keep `VERB` and depend on the following verb as `discourse`;
    - inserted *quaeso*, *amabo*, *oro*, *precor* are `parataxis:reporting` ([OR-4](oratio.md#rule)); *sis* and *sodes*, which are frozen, are `ADV` `discourse` ([MOD-2](modus.md#rule));
    - *salue*, *uale*, *aue* are imperatives: the root of their sentence, with the address as `vocative`.

    **VOC-7.** Vocative outside address. A participle or adjective put in the vocative by attraction, giving the state of the subject (*quibus Hector ab oris exspectate uenis?*), is `advcl:pred` of the verb ([PRD-1](praedicatiuum.md#rule)) and keeps `Case=Voc`. A noun used as an exclamation, not addressing anyone, is `discourse` of the predicate and keeps its category: *malum* "the devil!" (*quae, malum, audacia est?*), *di immortales*.

**Tests.**

1. Address or subject? A noun is an address if it names the person spoken to and the verb is not in the third person with that noun as subject.
    - In *uos, patres conscripti, considerate*, *patres* is an address and *uos* is the subject.
    - In *philosophi sumus exorti*, *philosophi* is the subject ([NOM-5](nomen.md#rule)).
2. Interjection or adverb? *o* and *ecce* modify no word: they can be removed without changing the structure, and they cannot be negated. They are therefore `discourse`, never `advmod`.

**Grounds.**

- Pinkster (I, § 12.22) shows that vocative words are not constituents of the clause, even when inserted in it. Their function is address (II, § 22.53–22.56), and their extraclausal status was marked by intonation. `vocative` captures this: a relation of its own, not counted among the arguments. Pinkster adds that addresses are "syntactically independent linguistic units", since they can be used alone, and that combined with a sentence, "also when they are inserted in it", they are related to that sentence through its addressee (§ 22.56). It is the sentence, the speech act, that is addressed, not one of its subordinate clauses: a subordinate clause has no illocutionary force of its own. § 22.44 shows this for another extraclausal constituent, inserted in a subordinate clause but bearing on the whole utterance: *Si hanc emeris, (di immortales), nullus leno te alter erit opulentior* (Pl. *Per.* 565). Hence VOC-1: the address depends on the main predicate, whatever clause the editor wrote it in.
- An address can contain an adjective, a genitive or a possessive (§ 22.56). Several addresses can follow one another (*mea dulcis Ipsitilla, meae deliciae*), hence VOC-2.
- Interjections (§ 22.48–22.52) are independent units. They play no role in the structure of another unit and can form a sentence on their own: the two cases of VOC-3, `discourse` or root.
- *o* is one of them, not an emphatic adverb. With *heus*, *eho* and *st* it is the commonest summons, the only one attested in every period, and it "is combined with a form of address" (§ 22.50). In its expressive use it "is usually the first word of the sequence to which it belongs" (§ 22.52). Before a complex address it "can be taken as a signal of the address function" (§ 22.53). Hence its attachment to the following noun. Pinkster also notes that the exclamatory accusative (*heu me miserum*, *o fortunatos*) is not governed by the interjection, since it occurs without it (§ 22.48): *o* depends on the noun, not the reverse. Nothing in Pinkster aligns *o* with emphatic particles such as *quidem* or *uero*, and it fails the PAR-7 criterion: a particle never forms a sentence alone, whereas *o* can (*oh! oh! oh!*, Pl. *Capt.* 200).
- Pinkster distinguishes three kinds of interjection:
    - summonses (*o*, *heus*, *eho*, § 22.50);
    - introductory interjections (*ecce*, *en*, *em*, § 22.51); the dative *tibi* or *uobis* added to *ecce* is an ethical dative (§ 22.51, ex. h);
    - expressive interjections (*heu*, *eheu*, § 22.52).

    *o* is one of them, not an adverb of emphasis.
- *age* and *fac* used as summonses are described in § 6.29, and oaths in § 22.47.
- UD defines `vocative` for the name of the person addressed, and `discourse` for interjections.
- All six treebanks use `vocative` for address (CIRCSE 149 nouns out of 197, PROIEL 469 out of 516).
- VOC-7 follows II, § 22.56 (k) (Verg. *Aen.* 2.282–283), and § 22.47 for swear words.

**Compared with adnotationes-latinae.** **Validated departure** (12 December 2026). (1) That standard attaches the address "to the predicate of the clause it interrupts". VOC-1 attaches it to the main predicate even when it is written inside a subordinate clause, because Pinkster treats it as a constituent outside the clause, addressed to the whole utterance (§ 22.43, § 22.56). The treebanks are divided: of the addresses written inside a subordinate clause, 33 depend on the main predicate (PROIEL 14 of 14, Perseus 12, CIRCSE 4, UDante 3), 26 on the subordinate predicate (Perseus 14, UDante 8, CIRCSE 4). **Validated departure** (12 December 2026). (2) That standard makes *o* `PART` `advmod:emph` attached to the address, like CIRCSE (36 cases), Perseus (8), ITTB (4) and UDante (22). VOC-3 keeps the attachment to the address but makes it `INTJ` `discourse`, like PROIEL (29 cases), because Pinkster classes it among interjections (§ 22.50–22.52). LI-6 is aligned: *o* is `INTJ` in every use.

## Summary

| Standard | address | *o* | *ecce* | *uae uictis* | *age, dic* |
|---|---|---|---|---|---|
| UD (general rule) | `vocative` | `discourse` | `discourse` | — | — |
| [CIRCSE](../normes/circse.md) | `vocative` | **`PART` `advmod:emph`** | `INTJ` `discourse` | — | `INTJ` `discourse` |
| [Perseus](../normes/perseus.md) | `vocative` | `PART` `advmod:emph` or `INTJ` `discourse` | **`PART`** `discourse` | `INTJ` `discourse` | `VERB` root |
| [PROIEL (UD)](../normes/proiel-ud.md) | `vocative`; sometimes `appos` | `INTJ` `discourse` | `INTJ` `discourse` | **`INTJ` root** | `VERB` `parataxis` or `conj` |
| [ITTB](../normes/ittb.md) | `vocative` | `PART` `advmod:emph` | `PART` `discourse`; **`ADV` root** | — | — |
| [LLCT](../normes/llct.md) | **rarely `vocative`** (`flat`, `obl:arg`) | — | `PART` `discourse` or `advmod:emph` | — | `VERB` root |
| [UDante](../normes/udante.md) | `vocative` | **`PART` `advmod:emph`** | `PART` `advmod:emph` | — | `VERB` `discourse` |
| [adnotationes-latinae](../normes/adnotationes.md) | not specified | not specified | not specified | not specified | not specified |

### Points of divergence

- ***o*.** CIRCSE, ITTB and UDante make it an emphasis particle (`PART` `advmod:emph`, 36 cases out of 36 in CIRCSE). PROIEL makes it an interjection (`INTJ` `discourse`), and Perseus wavers between the two.
- ***ecce*.** It is `INTJ` in CIRCSE and PROIEL, and `PART` in Perseus, ITTB, LLCT and UDante, sometimes as `advmod:emph`. ITTB makes it the root ten times.
- ***uae* + dative.** PROIEL makes *uae* the root (27 cases), as VOC-5 does.
- **LLCT vocatives.** In the charters, the feature `Case=Voc` appears on nouns that are not addresses (*testi*, *Alperte clerico*), and the relation `vocative` is almost never used.
- **Frozen verb forms.** *age* is `VERB` everywhere, with a variable relation: root, `conj`, `parataxis` or `discourse`. *quaeso* and *amabo* are `parataxis` in Perseus and PROIEL.

## Frequencies

Two cases are counted:

- each noun or proper noun in the vocative (`Case=Voc`), or each word with the relation `vocative`;
- each interjection from a closed list: *o*, *heu*, *eheu*, *heus*, *eho*, *ecce*, *en*, *em*, *uae*, *pro* (interjection), *ehem*, *euge*, *eia*, *hercle*, *pol*, *edepol*, *mehercule*, *ecastor*, *age*, *agite*, *agedum*.

Analysis: category and relation.

--8<-- "uocatiuus-frequences.en.md"

## Examples

Highlighted words are the address or the interjection. The last two examples show:

- *o* as `PART` `advmod:emph` in CIRCSE;
- a vocative noun that is not an address in LLCT.

--8<-- "uocatiuus-exemples.en.md"
