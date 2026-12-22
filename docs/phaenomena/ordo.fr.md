# Ordre des mots, hyperbate et tmèse

*magnum nobis attulit dolorem*, *collo dare bracchia circum*, *per mihi gratum est*, *quae me cumque uocant terrae*. En latin, les mots d'un même constituant ne sont pas forcément contigus. Un adjectif peut être séparé de son nom (hyperbate), un préverbe de son verbe (tmèse), et *-cumque* du relatif. L'analyse en dépendances suit la grammaire et non la place des mots : les arbres non projectifs sont donc fréquents. Selon le treebank, 4 à 25 % des adjectifs, déterminants et numéraux sont séparés de leur nom par un mot extérieur au groupe nominal. Ce taux est le plus élevé dans la poésie de CIRCSE.

## Règle

!!! abstract "Norme"
    **ORD-1.** La place d'un mot ne change jamais sa relation. Un même constituant reçoit la même analyse quel que soit l'ordre (*Caesar uicit* / *uicit Caesar*). Seules les règles qui le disent expressément tiennent compte de la place. Elle sert à trouver le mot dont on dépend : portée des focalisants ([FOC-3](focus.md#regle)), prédicat d'un connecteur ([PAR-3](particulae.md#regle)) ou d'une interjection ([VOC-3](uocatiuus.md#regle)), ponctuation ([EX-6](extra.md#regle)). Elle sert aussi à choisir la tête entre des mots de même fonction : premier conjoint ([CO-1](coordinatio.md#regle), [ELL-2](ellipsis.md#regle)), premier nom ([NOM-3](nomen.md#regle), [NP-1](nomina.md#regle)), à rang égal, reste le plus à gauche ([ELL-1](ellipsis.md#regle)), tête la plus proche ([GEN-4](principia.md#regle)). Dans aucun de ces cas la place ne change la relation. Seule exception : un groupe hors de la proposition est un thème s'il la précède (`dislocated`, [EX-1](extra.md#regle)), une queue s'il la suit (`appos`, [EX-4](extra.md#regle)). Pinkster les définit par leur place (II, § 22.14 et 22.16).

    **ORD-2.** Hyperbate : un mot séparé de sa tête par d'autres mots dépend de sa tête grammaticale, quelle que soit la distance (*magnum* `amod` de *dolorem* dans *magnum nobis attulit dolorem*). Les arbres non projectifs sont permis. On ne rattache jamais un mot à un voisin pour éviter un croisement de branches, et on n'emploie pour cela ni `dep`, ni `orphan`, ni `reparandum`.

    **ORD-3.** Conjoint disjoint (*Gallos uicit et Belgas*) : le second conjoint dépend du premier en `conj`, et la conjonction du second conjoint en `cc` ([CO-1](coordinatio.md#regle), [CO-2](coordinatio.md#regle)), même si le verbe les sépare.

    **ORD-4.** Tmèse d'un verbe composé (*collo dare bracchia circum*, *inter enim iecta est*, *de me hortatur*) : on segmente selon le texte. Le préverbe isolé est `ADV`, lemmatisé sous sa forme (*circum*, *inter*, *de*), et dépend du verbe en `advmod`. Le verbe garde le lemme de sa forme écrite (*do*, *iacio*, *hortor*). Le préfixe intensif *per* séparé de son adjectif ou adverbe (*per mihi gratum*) est aussi `ADV` `advmod` de ce mot. Le préfixe négatif *in-* séparé par *-que* (*inque salutatam*) est de même `ADV` `advmod` du participe. Les coupures poétiques qui ne séparent pas un préverbe (*cere comminuit brum*, *conque tubernalem*) suivent la segmentation du texte ([SEG-6](../lemmatisatio/segmentatio.md#regles)).

    **ORD-5.** *-cumque*, *-libet* et *-uis* séparés de leur pronom ou adverbe (*quae me cumque*, *qua te libet*) sont `PART`, lemmatisés *cumque*, *libet*, *uis*, et dépendent du pronom ou de l'adverbe en `fixed`. C'est la seule exception à l'exigence de contiguïté de [FIX-1](fixed.md#regle).

    **ORD-6.** Les enclitiques de deuxième position (*-que*, *-ue*, *-ne*, *enim*, *autem*, *uero*, *quidem*) dépendent selon leur fonction, et non de leur hôte : [CO-2](coordinatio.md#regle), [INT-2](interrogatio.md#regle), [PAR-3](particulae.md#regle), [FOC-4](focus.md#regle).

    **ORD-7.** Constituant écrit hors de sa proposition, ou à la limite de deux propositions.

    - Il est écrit avant le subordonnant ou dans la principale, mais n'a de fonction que dans la subordonnée (*unam rem uereor ne non probes*) : il dépend du prédicat de la subordonnée.
    - Il ouvre la phrase, est suivi d'une subordonnée, et convient aux deux propositions (*Agamemnon, cum deuouisset Dianae filiam, immolauit*) : il dépend du prédicat principal.
    - Un datif ou un accusatif initial demandé par la seule subordonnée (*Caesari cum id nuntiatum esset, maturat*) dépend de celle-ci.
    - *quisque* ou *ipse* au nominatif écrits dans un ablatif absolu (*relictis suis quisque stationibus concurrerunt*) dépendent du prédicat principal, en `advcl:pred` ou `nsubj` ([NOM-9](nomen.md#regle)).

**Tests.**

1. Quel est le nom d'un adjectif disjoint ? C'est celui avec lequel il s'accorde et dont il restreint le sens, même s'il en est éloigné. En cas d'ambiguïté d'accord, on choisit l'interprétation de la traduction de référence.
2. Tmèse ou adverbe ? Si le verbe simple n'a pas le sens voulu et que le composé l'a (*de… hortatur* = *dehortatur*), c'est une tmèse : on applique ORD-4. L'annotation est la même dans les deux cas, seul le lemme du verbe en dépend.

**Fondements.** Pinkster (II, § 23.1) note que les mots d'un constituant n'ont pas à être adjacents : la discontinuité (« hyperbate ») est très fréquente en poésie et n'est pas rare en prose. Une analyse fondée sur les constituants doit donc ignorer l'adjacence, d'où ORD-1 et ORD-2. La disjonction des constituants coordonnés est décrite au § 23.101, d'où ORD-3. La tmèse au sens strict (séparation du préverbe et du verbe), puis celle de *per-* et de *-cumque*, *-libet*, *-uis*, sont décrites au § 23.102, d'où ORD-4 et ORD-5. La position des enclitiques (*-que*, *-ue*, *-ne*) est décrite aux § 23.36–23.37, d'où ORD-6.

ORD-7 suit II, § 23.65 et 23.67 (*Agamemnon, cum deuouisset…*, Cic. *Off.* 3.95 ; *relictis suis quisque stationibus*, Liv. 32.24.4). La tmèse de *in-* négatif est décrite au § 23.102–23.103.

**Par rapport à adnotationes-latinae.** La norme ne traite pas de l'ordre des mots. Elle ne fixe ni la projectivité ni la tmèse. La présente fiche ne s'en écarte pas.

## En bref

| Norme | hyperbate | arbres non projectifs | *-cumque* séparé |
|---|---|---|---|
| UD (règle générale) | tête grammaticale | permis | — |
| [CIRCSE](../normes/circse.md) | tête grammaticale | 59 % des phrases | — |
| [Perseus](../normes/perseus.md) | tête grammaticale | 41 % des phrases | **`ADP` `case`** ou **`SCONJ` `mark`** |
| [PROIEL (UD)](../normes/proiel-ud.md) | tête grammaticale | 25 % des phrases | **`SCONJ` `mark`** (9 cas) |
| [ITTB](../normes/ittb.md) | tête grammaticale | 36 % des phrases | — |
| [LLCT](../normes/llct.md) | tête grammaticale | 29 % des phrases | — |
| [UDante](../normes/udante.md) | tête grammaticale | 50 % des phrases | — |
| [adnotationes-latinae](../normes/adnotationes.md) | non précisé | non précisé | non précisé |

### Points de divergence

- **Hyperbate.** Les treebanks ne divergent pas : tous rattachent le mot disjoint à sa tête grammaticale.
- ***-cumque* séparé.** PROIEL en fait un subordonnant (`SCONJ` `mark`) de la relative. Perseus emploie `mark` une fois et `case` une fois.

## Fréquences

Chaque adjectif, déterminant ou numéral (`amod`, `det`, `nummod`) est compté comme disjoint s'il est séparé de son nom par au moins un mot (hors ponctuation) qui n'appartient pas au groupe nominal.

--8<-- "ordo-frequences.fr.md"

## Exemples

Les mots en couleur sont l'adjectif ou le déterminant et son nom. Le dernier exemple montre un adjectif disjoint dans CIRCSE.

--8<-- "ordo-exemples.fr.md"
