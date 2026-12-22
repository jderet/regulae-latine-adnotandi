# Expressions figées et subordonnants composés

*quam ob rem*, *quem ad modum*, *nihilo minus*, *me hercule*, *id est*, *simul ac*, *postea quam*, *etiam si*, *ne quidem*, mais aussi *una cum*, *res publica*, *ita quod*, *eo quod*, *quod si*, *usque ad*, *qui supra* : certaines suites de mots fonctionnent comme un seul mot grammatical. UD les relie par `fixed`. Le premier mot est la tête, et les suivants en dépendent sans structure interne. La relation n'est juste que si la suite est vraiment figée. Les treebanks en font un usage très inégal :

- Perseus et UDante n'en ont aucun ;
- CIRCSE en a un seul ;
- PROIEL en a 462 ;
- LLCT en a 2 460, surtout dans des formules de charte (*qui supra*, *una cum*, *id est*).

La présente fiche donne le critère et la liste fermée.

## Règle

!!! abstract "Norme"
    **FIX-1.** `fixed` ne s'emploie que pour une suite de mots contigus qui remplit le rôle d'un seul mot grammatical (adverbe, subordonnant, préposition, connecteur, interjection), dont on ne peut ni fléchir, ni modifier, ni séparer les éléments. Seule exception à l'absence de flexion : *nescio quis* et ses variantes, où *quis* se décline (*nescio quem*, [INT-7](interrogatio.md#regle)). Le premier mot est la tête : il prend la relation de toute l'expression, et chacun des suivants en dépend directement en `fixed`, sans autre dépendant. Chaque mot garde sa catégorie et son lemme. Seule exception à la contiguïté : *-cumque*, *-libet* et *-uis* séparés de leur pronom ([ORD-5](ordo.md#regle)).

    **FIX-2.** Liste fermée des expressions `fixed` :

    - adverbes relatifs ou interrogatifs écrits en plusieurs mots : *quam ob rem*, *qua re*, *qua propter*, *quo modo*, *quem ad modum*, avec la relation du mot unique correspondant (*quare* `advmod`, *quemadmodum* `mark` selon [COR-1](correlatiuae.md#regle)) ;
    - adverbes et connecteurs : *nihilo minus*, *nihilo setius*, *id est*, *hoc est* « c'est-à-dire » ([PAR-5](particulae.md#regle)), *ut puta*, *uerbi gratia*, *exempli gratia*, *exempli causa* « par exemple », *usque quaque*, *ad usque* ([PRE-5](praepositiones.md#regle)), *mirum quam*, *mirum quantum*, *nimium quantum*, *incredibile quantum*, *immane quantum*, *sane quam*, *admodum quam*, *nimis quam*, *mire quam* « extrêmement » ([CMP-7](comparatio.md#regle)) ;
    - jurons écrits en deux mots : *me hercule*, *me hercle*, *me dius fidius* (relation `discourse`, [VOC-3](uocatiuus.md#regle)) ;
    - subordonnants composés écrits en plusieurs mots : *simul ac*, *simul atque*, *ut primum*, *postea quam*, *ante quam*, *prius quam*, *etiam si*, *tam etsi* ([CIR-5](circumstantiales.md#regle)) ;
    - *ne quidem* écrit en contact ([NEG-4](negatio.md#regle)) ;
    - *nescio quis* et ses variantes employés comme indéfinis ([INT-7](interrogatio.md#regle)) ;
    - doubles prépositions du latin tardif (*de inter*, *de sub*, *de post*, *in ante*) : la première préposition est la tête et `case` du nom, la seconde est `fixed`. *in ante diem* dans une date n'en est pas une ([NP-6](nomina.md#regle)) ;
    - *-cumque*, *-libet* et *-uis* séparés de leur pronom ou adverbe (*quae me cumque*) : [ORD-5](ordo.md#regle).

    **FIX-3.** Ne sont pas `fixed` les suites dont un élément fléchit ou se laisse modifier (sauf *nescio quis*, FIX-1). Elles reçoivent leur analyse ordinaire :

    - noms composés (*res publica*, *rei publicae*, *ius iurandum*, *pater familias*, *senatus consultum*) : `amod` ou `nmod` ([NOM-1](nomen.md#regle)), et `acl` pour *iurandum*, qui est un adjectif verbal ([GER-6](gerundium-gerundivum.md#regle)) ;
    - corrélatif + subordonnant (*ita ut*, *ita quod*, *sic quod*, *eo quod*, *propterea quod*, *simul cum*, *tunc cum*, *statim ut*) : le corrélatif est `advmod` du prédicat principal, ou `advmod:tmod` si c'est un adverbe de temps (*simul*, *tunc*, *statim* : [LT-3](loca-tempora.md#regle)), le subordonnant `mark` de sa proposition ([CIR-4](circumstantiales.md#regle), [COR-8](correlatiuae.md#regle)) ;
    - préposition + pronom + *quod* (*in eo quod*, *pro eo quod*, *in tantum quod*) : *eo* (*tantum*) est `obl` et la proposition est `acl` de *eo* ([CIR-5](circumstantiales.md#regle), [QQ-3](quod-quin.md#regle)) ;
    - *usque ad*, *usque in* : [PRE-5](praepositiones.md#regle) ;
    - *una cum* « avec » : *una* est `ADV` `advmod` du nom régi par *cum* ;
    - *non nulli*, *non numquam* écrits séparément : *non* est `advmod:neg` ([NEG-8](negatio.md#regle)) ;
    - *magno opere*, *tanto opere*, *quanto opere*, *summo opere*, *maximo opere* en deux mots, qu'un autre mot peut séparer (*magno se opere*) : *opere* est `NOUN` `obl`, l'adjectif `amod` ou `det` (*magnopere* en un mot est `ADV` `advmod`) ;
    - *sicut et*, *siue et*, *simul et*, *necnon et* : *et* « aussi » est `ADV` `advmod:emph` du mot qui suit.

    **FIX-4.** *quod* devant *si*, *nisi*, *ubi*, *cum*, *ut* ou *utinam* en tête de phrase (*quod si…*, *quod ubi…*) est un connecteur. Il est `PART` (lemme *quod*) et dépend en `discourse` du prédicat principal ([PAR-3](particulae.md#regle)). Ce n'est ni un pronom ni un subordonnant, et il ne forme pas d'expression figée avec *si*.

    **FIX-5.** Formules des chartes :

    - *qui supra* « susdit » est une relative sans verbe ([ELL-1](ellipsis.md#regle)) : *qui* en est la tête, *supra* en dépend en `orphan`, et le groupe est `acl:relcl` du nom ;
    - *iam dictus*, *supra dictus*, *praedictus*, *suprascriptus* : le participe est `VERB`, sous le lemme du verbe (*dico*, *praedico*, *suprascribo*), et `acl` du nom ([PTC-1](participium.md#regle)) : aucun n'est `ADJ` par défaut dans la liste de [PTC-5](participium.md#regle). L'adverbe écrit à part est `advmod` du participe ;
    - *qui fuit*, *qui uocatur* + nom : relative ordinaire.

**Tests.**

1. Figé ou analysable ? On fléchit le premier mot (*res publica* → *rei publicae*), on insère un mot (*quam ob causam rem*), ou on remplace un élément par un synonyme (*qua de re*). Si l'opération est possible, la suite n'est pas figée.
2. Un mot ou deux ? Si la même expression s'écrit aussi en un seul mot dans les éditions (*quare*, *quemadmodum*, *postquam*, *etsi*, *nihilominus*, *mehercule*), elle est `fixed` quand elle est écrite en plusieurs mots.

**Fondements.** Pinkster refuse de décrire *nescio quis* comme une question indirecte : c'est une expression indéfinie, souvent imprimée en un mot, qui n'agit pas sur le mode (I, § 7.135), d'où l'exception de FIX-1. Il traite *quam ob rem* comme un adverbe relatif de cause, au même titre que *quare* et *cur* (II, § 18.39), d'où la première ligne de FIX-2 et le test 2. Les subordonnants composés en deux mots (*postea quam*, *simul ac*) sont décrits avec leur forme en un mot (§ 16.7–16.18). Les combinaisons nom + génitif ou nom + adjectif plus ou moins figées (*res publica*, *pater familias*) restent des groupes nominaux dont l'ordre et la flexion sont réguliers (§ 23.79 et tableau 23.11), d'où FIX-3. *quod* devant *si* ou *ubi* est un connecteur, issu du relatif de liaison : il ne peut pas se combiner avec *nam* ou *igitur* (§ 24.22), d'où FIX-4.

UD réserve `fixed` aux expressions grammaticalisées, à la tête toujours en premier et sans dépendant interne. La norme adnotationes-latinae cite *quam ob rem* et *ne quidem*.

*magno opere* est donné comme groupe séparable au § 10.67 (I).

**Par rapport à adnotationes-latinae.** La norme donne *quam ob rem* et *ne quidem* comme exemples de `fixed`. La présente fiche dresse la liste complète sans s'en écarter.

## En bref

| Norme | *quam ob rem*, *quo modo* | *postea quam*, *simul atque* | *res publica* | *ita quod* | *una cum* | *qui supra* |
|---|---|---|---|---|---|---|
| UD (règle générale) | `fixed` | `fixed` | `amod` | — | — | — |
| [CIRCSE](../normes/circse.md) | analysés | **analysés** | — | — | — | — |
| [Perseus](../normes/perseus.md) | **analysés** | — | analysé | — | — | — |
| [PROIEL (UD)](../normes/proiel-ud.md) | `fixed` | `fixed` | analysé | — | — | — |
| [ITTB](../normes/ittb.md) | — | — | — | **`fixed`** | — | — |
| [LLCT](../normes/llct.md) | — | — | — | — | **`fixed`** | **`fixed`** |
| [UDante](../normes/udante.md) | ***qua re* analysé** | — | — | analysé | — | — |
| [adnotationes-latinae](../normes/adnotationes.md) | `fixed` | non précisé | non précisé | non précisé | non précisé | non précisé |

### Points de divergence

- **Expressions écrites en plusieurs mots.** CIRCSE, Perseus et UDante analysent *quam ob rem*, *qua re*, *simul atque* ou *ut primum* mot à mot. UDante le fait pour *qua re* 38 fois.
- **Corrélatif + subordonnant.** ITTB fige *ita quod* (60 cas), *sic quod*, *simul cum*, *simul dum*.
- **Formules des chartes.** LLCT fige *qui supra* (956 cas), *una cum* (539), *id est* (431), *usque in* et *iam dictus*. Pour *id est*, la règle est la même ; pour les autres, elle les analyse.
- **Nombres composés.** PROIEL fige *uiginti quattuor*, que [NUM-3](numeri.md#regle) relie par `flat`.

## Fréquences

Chaque occurrence contiguë d'une expression des listes de FIX-2 et FIX-3 est comptée. L'expression est dite « figée » si tous les mots après le premier en dépendent en `fixed`, et « analysée » sinon.

--8<-- "fixed-frequences.fr.md"

## Exemples

Les mots en couleur forment l'expression. Les trois derniers exemples montrent *una cum* figé dans LLCT, *quo modo* figé dans PROIEL et *ita quod* figé dans ITTB.

--8<-- "fixed-exemples.fr.md"
