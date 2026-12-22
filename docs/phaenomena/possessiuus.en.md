# Possessive genitive: *eius*, *illius*

*pater eius*, *in synagoga eorum*, *patrimonium illius*: Latin has no non-reflexive possessive of the third person. To say "his, her, their", it uses the genitive of a demonstrative, which does not agree with the noun. *suus*, *meus*, *noster*, by contrast, are agreeing adjectives, which every treebank attaches as `det`. Is the genitive *eius* a possessive determiner (`det`) or a genitive noun modifier (`nmod`)?

## Rule

!!! abstract "Standard"
    **POS-1.** A genitive of *is*, *ille*, *hic*, *ipse* or *idem* that complements a noun and refers to the possessor, not to the thing itself, is `nmod`, even when its form matches the noun's (*patris eius* “of his father”): *pater eius*, *in synagoga eorum*, *patrimonium illius*. Its category stays `DET`, by [DET-1](determinans.md#rule).

    **POS-2.** An attributive possessive (*meus*, *tuus*, *suus*, *noster*, *uester*) is `DET` `det` of its noun. As a predicate, it heads the clause, even when it agrees with the subject ([DET-5](determinans.md#rule)): *liber meus est*: *meus* is the head, *liber* `nsubj`.

    **POS-3.** A genitive demonstrative that refers to the same thing as a genitive noun (*huius rei*, *eius belli* “of that war”) is `det`. Test: put the noun in the nominative. If the pronoun becomes *is*, *hic*… (*ea res*), it is `det`; if it stays genitive (*pater eius*), it is `nmod` (POS-1).

    **POS-4.** A possessive standing alone (*suos*, *meis*: "his people", "my people") keeps its lemma (*suus*, *meus*) and its category (`DET`). It takes the relation of its function.

    **POS-5.** Genitive in apposition to a possessive (*tuum, hominis simplicis, pectus*, *mea unius opera*, *nostra omnium patria*): the possessive is worth the genitive of the personal pronoun. The genitive noun, adjective or numeral that specifies its referent is `appos` of the possessive, not `nmod` of the noun. A reflexive dative reinforcing the possessive (*suo sibi gladio*) is `obl` of the verb.

**Tests.** Look at agreement. If the genitive agrees with the noun in case, gender and number, apply POS-3. Otherwise, apply POS-1. In *eius modi* both words are genitive and agree, so POS-3 applies.

**Grounds.**

- Pinkster (I, § 3.8) separates possessive adjectives, which agree, from pronouns and determiners. The genitive *eius* is not a possessive but the genitive of a pronoun. It works as a genitive complement of the noun, without agreement.
- For UD, a genitive nominal that complements a noun is `nmod`. `det` implies a relation of determination, which Latin signals by agreement.
- CIRCSE (14 of 17), Perseus (79 of 79), ITTB (99 %) and UDante (91 %) all use `nmod`. PROIEL makes *eius* `det`; this is an effect of converting its `atr`.
- POS-5 follows I, § 11.29 and 11.84 (*tuum, hominis simplicis, pectus*, Cic. *Phil.* 2.111), and § 11.30 for *suus sibi*.

**Compared with adnotationes-latinae.** The norm fixed the category (`DET`) but not the relation. POS-1 chooses `nmod`, as CIRCSE does. POS-4 follows decision 101.

## At a glance

| Standard | *pater eius* | Category of *is* | *pater suus* |
|---|---|---|---|
| UD (general rule) | `nmod` (noun or pronoun in the genitive); `det` for agreeing possessives | PRON | `det` |
| [CIRCSE](../normes/circse.md) | **`nmod`** (14 of 17) | DET in Seneca, PRON in Tacitus | `det` |
| [Perseus](../normes/perseus.md) | **`nmod`** (79 of 79) | PRON (*is*), DET (*ille*, *hic*) | `det` |
| [PROIEL (UD)](../normes/proiel-ud.md) | **`det`** (94%); `nmod` for a complement or partitive genitive | PRON | `det` |
| [ITTB](../normes/ittb.md) | `nmod` (99%) | PRON (*is*), DET (*ipse*, *hic*) | `det` |
| [LLCT](../normes/llct.md) | `det` or `nmod` (62% and 38%) | PRON (*is*), DET (*ipse*) | `det` |
| [UDante](../normes/udante.md) | `nmod` (91%) | PRON (*is*), DET (*hic*, *ille*) | `det` |
| [LDT](../normes/ldt.md) | `ATR` | pronoun | `ATR` |
| [PROIEL](../normes/proiel.md) | `atr` (possessor); `narg` or `part` (complement or partitive genitive) | pronoun | `atr` |
| [adnotationes-latinae](../normes/adnotationes.md) | not specified | DET (decisions 16 and 17) | `det` |

### Points of divergence

- **`det` or `nmod`.** For UD, a pronoun in the genitive is still a nominal: `nmod`. This is the choice of CIRCSE, Perseus, ITTB and UDante. PROIEL does otherwise. Its native format separates the possessor genitive (`atr`), the complement genitive (`narg`) and the partitive (`part`). Its conversion turns the first into `det` and the other two into `nmod`: 907 possessive pronoun genitives (*eius*, *eorum*) are `det` of their noun, as *suus* would be. LLCT wavers between the two for *eius* (221 `det`, 201 `nmod`).
- **Agreement.** A demonstrative agreeing in the genitive (*huius rei*, *eius belli*) is `det` everywhere. Only the non-agreeing genitive is counted here; *eius modi* ("of this kind"), where both words are genitive, is left aside.
- **The category does not decide the relation.** CIRCSE (Seneca) and the adnotationes-latinae standard tag *is* as DET, but a DET can be `nmod`: 8 of CIRCSE's 17 genitives are DETs (*huius*, *ipsius*) in `nmod`. The treebanks that tag *is* as PRON (Perseus, ITTB, UDante) often leave *hic*, *ille*, *ipse* as DET, for the same function.
- **adnotationes-latinae.** The standard fixes the category (DET) but not the relation, and the annotations produced are split: in a sample of Perseus *latinLit*, non-agreeing *eius* is `nmod` 1,914 times and `det` 1,086 times. Following CIRCSE would mean `nmod`.
- **Possessive used on its own** (*suos*, *meis*: "his people", "my people"). CIRCSE files it under the personal pronoun (*sui*, *mei*, *tui*) as DET, 15 times out of 17. Perseus and LLCT keep it under *suus*, *meus* (DET), as does PROIEL, but as PRON (145 times). The adnotationes-latinae standard keeps *suus*: CIRCSE's convention appears only 2 times out of 4 outside the test set (decision 101).

## Frequencies

Every genitive of *is*, *ille*, *hic*, *iste*, *ipse* or *idem* that depends on a noun (NOUN, PROPN) which is not itself in the genitive. Analysis: category and relation of the pronoun.

--8<-- "possessiuus-frequences.en.md"

## Examples

The highlighted words are the pronoun and the noun it depends on.

--8<-- "possessiuus-exemples.en.md"
