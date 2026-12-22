# Prépositions

*in urbem*, *mecum*, *magna cum laude*, *Tauro tenus*, *honoris causa*, *multis post annis*, *ante et post brumam*, *usque ad mortem* : en UD, la préposition est un mot grammatical. Elle dépend en `case` du nom qu'elle régit, et c'est ce nom qui porte la relation du groupe (`obl`, `nmod`, `obl:lmod`…). Les treebanks latins appliquent tous ce principe devant un groupe nominal. Ils divergent sur *mecum* (soudé ou découpé), sur *causa* et *gratia*, sur les prépositions employées sans régime (*ante*, *post*, *contra*, *supra*) et sur *usque*.

## Règle

!!! abstract "Norme"
    **PRE-1.** Une préposition est `ADP`, avec le trait `AdpType=Prep`. Elle dépend en `case` de la tête du groupe nominal qu'elle régit, c'est-à-dire du nom, du pronom ou du mot substantivé, jamais d'un adjectif ou d'un déterminant de ce groupe. Devant une proposition, elle est `mark` (PRE-7). C'est la tête qui porte la relation du groupe. La place de la préposition n'y change rien : dans *magna cum laude*, *cum* est `case` de *laude* ; dans *qua de causa*, *de* est `case` de *causa*.

    **PRE-2.** Une postposition reçoit la même analyse, avec `AdpType=Post` : *tenus* (*Tauro tenus*), *uersus* (*Romam uersus*), et une préposition placée après son régime (*quem contra*, *his de rebus* restent `Prep`). *cum* soudé à un pronom (*mecum*, *tecum*, *secum*, *nobiscum*, *uobiscum*, *quocum*, *quacum*, *quicum*, *quibuscum*) forme un mot multi-tokens, comme les enclitiques ([CO-3](coordinatio.md#regle)) : *me* + *cum*. Le pronom porte la relation du groupe, et *cum* est son `case` (`AdpType=Post`).

    **PRE-3.** *causa*, *gratia* et *fine* / *fini* (« pour », « jusqu'à ») avec un génitif restent des `NOUN`. Ils prennent la relation du groupe, `obl` en général, et le génitif en dépend en `nmod` : *honoris causa*, *huius rei gratia*. *mea causa*, *tua gratia* : le possessif est `det` ([POS-2](possessiuus.md#regle)). *ergo* (+ génitif, « à cause de ») est `ADP` `case` (`AdpType=Post`).

    **PRE-4.** Le même mot peut être préposition ou adverbe : *ante*, *post*, *contra*, *circa*, *circum*, *prope*, *iuxta*, *supra*, *infra*, *intra*, *extra*, *ultra*, *citra*, *coram*, *pone*, *subter*, *super*, *propter*, *praeter*, *secundum*, *usque*, *clam*, *palam*, *aduersus* (*aduersum*), *circiter*, *subtus*, *simul*, *procul*, *foras*, *foris*. On tranche par l'emploi. S'il régit une forme casuelle, il est `ADP` `case`. Sinon il est `ADV`, avec la relation des adverbes :

    - `advmod:tmod` au sens de temps (*paulo ante*, *post* « ensuite ») ;
    - `advmod:lmod` au sens de lieu (*circa*, *supra*, *infra*, *prope* « auprès ») ;
    - `advmod` dans les autres cas (*contra* « en retour », *iuxta* « de même »).

    *multis post annis* et *paucis ante diebus* : l'ablatif de mesure dépend de l'adverbe *post* / *ante* en `obl`, et l'adverbe est `advmod:tmod` du verbe. *ad* et *circiter* devant un nombre (*ad quadraginta*, *occisis ad hominum milibus quattuor*) sont des adverbes de degré : `ADV` `advmod` du nombre. Il en va de même pour *plus*, *amplius*, *minus*, *longius* et *propius* devant un nombre sans *quam* (*cum equis plus quingentis*) : ils ne régissent pas de cas, et le nombre garde celui de sa fonction.

    **PRE-5.** *usque* ou *inde* devant une préposition (*usque ad mortem*, *usque in finem*, *inde a principio*) est `ADV` `advmod` du nom régi par cette préposition. Devant un nom sans préposition (*usque Romam*, et en latin tardif *inde* + ablatif), il relève de PRE-4 et il est `ADP` `case`. *usque quaque*, *usquequo*, *adusque* : voir la fiche des expressions figées.

    **PRE-6.** Une préposition devant un adverbe (*ex inde*, *de repente*, *a foris*, *in perpetuum*, *de improuiso*) dépend de ce mot en `case`. Le mot garde sa catégorie, et le groupe prend la relation du mot (`advmod`, `advmod:lmod`, `obl` pour un adjectif substantivé). Les adverbes écrits en un mot (*abhinc*, *deinde*, *interea*, *postea*, *quamobrem*) ne sont pas découpés.

    **PRE-7.** Une préposition qui introduit une proposition est `mark` du prédicat de celle-ci, et non `case` ([GEN-11](principia.md#regle)). Elle reste `ADP`. C'est le cas devant :

    - un infinitif (*inter ualere et aegrotare*) ;
    - une relative autonome (*praeter quos nominaui*) ou une proposition en *quod* (*praeter quod*) ;
    - un participe ou un prédicat dominant (*ab urbe condita*, *ante me censorem*, [PTC-3](participium.md#regle), [PTC-6](participium.md#regle)), et le participe de date du latin tardif (*post traditam*) ;
    - un gérondif ou un adjectif verbal ([GER-3](gerundium-gerundivum.md#regle)).

    Le groupe est `advcl` s'il est circonstant, `acl` s'il complète un nom. Si le verbe ou l'adjectif l'exige, il est `ccomp`, ou `xcomp` au gérondif et à l'infinitif sans sujet propre ([GER-4](gerundium-gerundivum.md#regle)). Quand un pronom porte la proposition (*pro eo quod*), la préposition est `case` du pronom, qui est `obl`, et la proposition en est l'`acl` ([QQ-3](quod-quin.md#regle)). Une préposition suivie de *quam* (*antequam*, *postquam*, *priusquam*) est un subordonnant composé ([CIR-5](circumstantiales.md#regle)), même écrit en deux mots.

    **PRE-8.** Deux prépositions coordonnées qui régissent un seul nom (*ante et post brumam*) : la première est `case` du nom, la seconde est `conj` de la première, et la conjonction est `cc` de la seconde. Une préposition non répétée devant des noms coordonnés (*in urbe et agris*) ne dépend que du premier conjoint ([CO-4](coordinatio.md#regle)).

    **PRE-9.** Mesure auprès d'un groupe prépositionnel (*milibus duobus ultra eum*, *citra Veliam milia passuum III*, *paucis diebus ante Kalendas*) : elle dit la distance entre la chose et le repère. Elle dépend en `obl` du nom que régit la préposition, qui ne peut pas avoir de dépendant propre. Avec *ante* et *post* adverbes, elle dépend de l'adverbe (PRE-4).

**Tests.**

1. Préposition ou adverbe ? Si l'on peut supprimer le mot qui suit sans rendre la phrase agrammaticale, et que le mot ne régit aucune forme casuelle, c'est un adverbe. Sinon c'est une préposition.
2. *causa* nom ou postposition ? *causa* garde l'accord du possessif (*mea causa*, *sua causa*), d'où `NOUN`, quelle que soit la place.
3. *cum* soudé ? Dans *mecum*, *quibuscum*, on découpe. Dans *cum* écrit séparément (*cum quibus*), on ne fusionne pas.

**Fondements.** Pinkster (I, § 12.23) définit le groupe prépositionnel comme une unité dont aucun des deux éléments ne peut être omis. C'est ce que rend `case`, qui fait du nom la tête. Il emploie « préposition » pour les prépositions, les postpositions et les mots qui peuvent occuper les deux places. Il montre aussi que beaucoup de prépositions ont un homonyme adverbe (§ 12.24). *clam* « à l'insu de » et *palam* « en présence de » en sont (§ 3.23), d'où leur place dans PRE-4, comme dans [LA-5](../lemmatisatio/aduerbia.md#regles). Le critère qu'il retient est l'emploi avec ou sans forme casuelle, d'où PRE-4. *ad* et *circa* « environ » devant un nombre y sont des adverbes de degré. Deux prépositions peuvent régir un même nom (*ante et post brumam*, § 12.23), d'où PRE-8. *causa* et *gratia* (§ 12.24, § 12.27) sont des ablatifs grammaticalisés, où le génitif s'explique comme le complément d'un nom. Ils gardent l'accord du possessif, ce qui fonde PRE-3. *ergo* + génitif est la seule vraie préposition à génitif (§ 12.27). Dans *On Latin Adverbs* (1972, § 9.1), Pinkster fait de la rection d'un cas le seul critère qui sépare la préposition de l'adverbe. *ad* « environ » (*occisis ad hominum milibus quattuor*, où l'ablatif est celui de l'ablatif absolu), *praeter*, *prope* et *iuxta* sont donc des adverbes quand ils ne régissent rien. *plus* dans *cum equis plus quingentis* est aussi un adverbe, comparable à *fere* (n. 6).

UD rattache les prépositions et postpositions en `case` à la tête du groupe nominal, et en `mark` au prédicat de la proposition qu'elles introduisent (PRE-7). Devant un infinitif, ITTB et LLCT emploient `mark`. Le trait `AdpType` distingue `Prep` et `Post`. La norme [adnotationes-latinae](../normes/adnotationes.md) donne `AdpType=Prep` et découpe les mots multi-tokens.

*usque* et *inde* devant une préposition sont décrits en I, § 10.35 (*inde a principio*, Pl. *Bac.* 1006). PRE-9 suit I, § 10.3 (appendice) : l'étendue précise un complément qui indique une position relative.

**Par rapport à adnotationes-latinae.** La présente fiche reprend la norme (`case`, `AdpType`, mots multi-tokens) et en précise les cas limites (PRE-3 à PRE-8). Elle ne s'en écarte pas.

## En bref

| Norme | *mecum* | *honoris causa* | *ante* sans régime | *usque ad* | *post* + participe de date |
|---|---|---|---|---|---|
| UD (règle générale) | mot multi-tokens, `case` | — | `ADV` | `advmod` ou `fixed` | `case` |
| [CIRCSE](../normes/circse.md) | découpé, `case` | — | `ADV` `advmod:tmod` | `ADP` `case` | `case` |
| [Perseus](../normes/perseus.md) | découpé, `case` | `NOUN` `obl` | `ADV` `advmod:tmod` | `ADV` `advmod` | `case` |
| [PROIEL (UD)](../normes/proiel-ud.md) | découpé, `case` | `NOUN` `obl` | `ADV` `advmod` | **`ADV` `advmod`** | `case` |
| [ITTB](../normes/ittb.md) | **soudé, `PRON` `obl`** | `NOUN` `obl` | — | **`ADP` `case`** (deux `case`) | `case` |
| [LLCT](../normes/llct.md) | **soudé, `NOUN`** | `NOUN` `nmod` (*Dei gratia*) | — | **`ADV` `case`** | **`ADP` `mark`** |
| [UDante](../normes/udante.md) | découpé, `case` | `NOUN` `obl` | `ADV` `advmod:tmod` | `ADP` `case` | `case` |
| [adnotationes-latinae](../normes/adnotationes.md) | découpé | non précisé | non précisé | non précisé | non précisé |

### Points de divergence

- ***mecum*.** CIRCSE, Perseus, PROIEL et UDante découpent (*me* + *cum*). ITTB laisse le mot entier et en fait un `PRON` `obl` (38 cas), LLCT un `NOUN` (79 cas).
- ***causa*, *gratia*.** Tous les treebanks les laissent `NOUN`, ce que suit PRE-3. Pinkster les range parmi les prépositions, mais l'accord du possessif s'y oppose.
- **Prépositions sans régime.** Tous les treebanks font de *ante* et *post* sans régime des adverbes. ITTB met *supra* « ci-dessus » en `ADV` `advmod` (633 cas), et LLCT en `ADV` `fixed` dans *supra scriptus* (968 cas).
- ***usque*.** PROIEL et Perseus en font un adverbe (`ADV` `advmod`, 141 cas dans PROIEL). ITTB et UDante en font une seconde préposition (`ADP` `case`), si bien que le nom a deux `case`. LLCT mélange `ADV` `case` et `ADP` `case`.
- ***post* + participe.** LLCT fait de *post* le `mark` d'un participe de date (*post traditam completa*, 412 cas), parce que *traditam* a la valeur d'une proposition (« après qu'elle a été remise »). La norme fait de même (PRE-7). PROIEL garde `case`.

## Fréquences

Trois cas sont comptés :

- *cum* soudé à un pronom (*mecum*) ou découpé (*me* + *cum*) ;
- *causa* et *gratia* à l'ablatif avec un génitif, sans préposition ;
- les prépositions qui ont un homonyme adverbe (*ante*, *post*, *contra*, *circa*, *circum*, *prope*, *supra*, *infra*, *intra*, *extra*, *iuxta*, *ultra*, *citra*, *coram*, *pone*, *subter*, *usque*, *tenus*, *propter*, *secundum*).

Analyse : catégorie et relation.

--8<-- "praepositiones-frequences.fr.md"

## Exemples

Les mots en couleur sont la préposition (et, pour *mecum*, le pronom). Le choix favorise les emplois adverbiaux. Les trois derniers exemples montrent *nobiscum* soudé dans ITTB, *huius rei gratia* dans PROIEL et *post* `mark` d'un participe dans LLCT.

--8<-- "praepositiones-exemples.fr.md"
