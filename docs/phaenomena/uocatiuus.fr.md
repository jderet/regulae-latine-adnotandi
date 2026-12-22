# Vocatif et interjections

*magister, adtuli filium meum*, *uos, patres conscripti*, *o nouercales manus*, *heu*, *ecce homo*, *uae uictis*, *age, dic*, *pro di immortales* : l'apostrophe et l'interjection sont hors de la proposition. Pinkster les range parmi les expressions extra-propositionnelles. UD les rattache pourtant au prédicat, en `vocative` et en `discourse`. Les treebanks s'accordent sur le vocatif. Ils divergent sur *o* (`PART` `advmod:emph` ou `INTJ` `discourse`), sur *ecce*, sur *uae* + datif et sur les verbes figés comme *age*.

## Règle

!!! abstract "Norme"
    **VOC-1.** Un nom (ou un pronom, un adjectif substantivé) en apostrophe dépend en `vocative` du prédicat de la proposition à laquelle il est adressé. Cela vaut quelle que soit sa place : en tête, en incise ou à la fin. Si l'apostrophe est écrite à l'intérieur d'une subordonnée (*si uenies, Marce, gaudebo*), elle dépend quand même du prédicat principal, car elle s'adresse à toute la phrase. Dans un discours direct, ce prédicat principal est celui du discours, non celui du verbe de parole ([OR-1](oratio.md#regle)). Seule, sans proposition (*o Romani !*), elle est la racine.

    **VOC-2.** Le nom en apostrophe porte `Case=Voc`, même quand sa forme se confond avec le nominatif (*patres conscripti*, *stulti*). Ses dépendants ont leur relation habituelle : *mea*, *bone* `amod` ou `det`, *adulescentum* `nmod`. Une seconde apostrophe adressée à la même personne (*mea dulcis Ipsitilla, meae deliciae*) est `appos` de la première ([NOM-3](nomen.md#regle)). Une apostrophe à une autre personne est un second `vocative`.

    **VOC-3.** Les interjections sont `INTJ` : *o*, *heu*, *eheu*, *heus*, *eho*, *ecce*, *en*, *em*, *uae*, *pro*, *hem*, *ehem*, *euge*, *eia*, *ei*, ainsi que les jurons *hercle*, *mehercule*, *pol*, *edepol*, *ecastor*. Une interjection dépend en `discourse` du prédicat de la phrase qu'elle précède ou qu'elle interrompt. *o* et *pro* devant une apostrophe ou une exclamation (*o nouercales manus*, *pro di immortales*, *o fortunatos*) dépendent du nom qui suit. Seule, une interjection est la racine.

    **VOC-4.** *ecce* et *en* + nominatif ou accusatif (*ecce homo*, *en Priamus*, *ecce me*) : la phrase est une phrase sans verbe ([SV-1](sine-verbo.md#regle)). Le nom est la racine, et *ecce* en dépend en `discourse`. Dans *ecce tibi Sebosus !*, *tibi* n'est pas ce que montre *ecce*, mais un datif éthique : il est `obl` du nom, ou du verbe s'il y en a un ([OBQ-3](obliqui.md#regle)). L'accusatif d'exclamation (*me miserum !*) est la racine, de même.

    **VOC-5.** *uae*, *ei*, *heu* + datif (*uae uictis*, *ei mihi*) : l'interjection est la racine, et le datif en dépend en `obl`. S'il y a un verbe dans la phrase, l'interjection reste `discourse` du verbe et le datif `obl` du verbe.

    **VOC-6.** Verbes employés comme interjections ou formules :

    - *age*, *agite* et *agedum* devant un impératif ou un subjonctif (*age, dic*) gardent `VERB` et dépendent du verbe suivant en `discourse` ;
    - *quaeso*, *amabo*, *oro*, *precor* en incise sont `parataxis:reporting` ([OR-4](oratio.md#regle)) ; *sis* et *sodes*, figés, sont `ADV` `discourse` ([MOD-2](modus.md#regle)) ;
    - *salue*, *uale*, *aue* sont des impératifs : racine de leur phrase, avec l'apostrophe en `vocative`.

    **VOC-7.** Vocatif hors de l'apostrophe. Un participe ou un adjectif au vocatif par attraction, qui dit l'état du sujet (*quibus Hector ab oris exspectate uenis ?*), est `advcl:pred` du verbe ([PRD-1](praedicatiuum.md#regle)) et garde `Case=Voc`. Un nom employé comme exclamation, sans s'adresser à quelqu'un, est `discourse` du prédicat et garde sa catégorie : *malum* « diable ! » (*quae, malum, audacia est ?*), *di immortales*.

**Tests.**

1. Apostrophe ou sujet ? Un nom est une apostrophe s'il désigne la personne à qui l'on parle et que le verbe n'est pas à la troisième personne avec lui pour sujet. Dans *uos, patres conscripti, considerate*, *patres* est une apostrophe et *uos* le sujet. Dans *philosophi sumus exorti*, *philosophi* est le sujet ([NOM-5](nomen.md#regle)).
2. Interjection ou adverbe ? *o* et *ecce* ne modifient aucun mot : on peut les supprimer sans rien changer à la structure, et ils ne peuvent pas être niés. Ils sont donc `discourse`, jamais `advmod`.

**Fondements.** Pinkster (I, § 12.22) montre que les mots au vocatif ne sont pas des constituants de la proposition, même quand ils y sont insérés. Leur fonction est l'apostrophe (II, § 22.53–22.56). Leur statut extra-propositionnel était marqué par l'intonation. C'est ce que rend `vocative` : une relation propre, qui ne compte pas parmi les arguments. Pinkster précise que les apostrophes sont « des unités linguistiques syntaxiquement indépendantes », puisqu'elles peuvent s'employer seules, et que, combinées à une phrase, « même quand elles y sont insérées », elles sont liées à cette phrase par la personne à qui elle s'adresse (§ 22.56). C'est la phrase, l'acte de parole, qui est adressée, non une de ses subordonnées : une subordonnée n'a pas de force illocutoire propre. Le § 22.44 le montre pour un autre constituant hors proposition, inséré dans une subordonnée mais portant sur tout l'énoncé : *Si hanc emeris, (di immortales), nullus leno te alter erit opulentior* (Pl. *Per.* 565). D'où VOC-1 : l'apostrophe dépend du prédicat principal, quelle que soit la proposition où l'éditeur l'a écrite. L'apostrophe peut contenir un adjectif, un génitif ou un possessif (§ 22.56). Plusieurs apostrophes peuvent se suivre (*mea dulcis Ipsitilla, meae deliciae*), d'où VOC-2. Les interjections (§ 22.48–22.52) sont des unités indépendantes qui ne jouent aucun rôle dans la structure d'une autre unité et qui peuvent former à elles seules une phrase. Ce sont les deux cas de VOC-3 : `discourse` ou racine. Pinkster distingue les interjections d'appel (*o*, *heus*, *eho*, § 22.50), de présentation (*ecce*, *en*, *em*, § 22.51 ; le datif *tibi* ou *uobis* qui s'ajoute à *ecce* est un datif éthique, ex. h) et d'expression (*heu*, *eheu*, § 22.52). *o* en fait partie, ce n'est pas un adverbe d'insistance : c'est, avec *heus*, *eho* et *st*, l'interjection d'appel la plus fréquente, la seule attestée à toutes les époques. Elle « se combine avec une forme d'apostrophe » (§ 22.50). Employée pour exprimer une émotion, elle est « d'ordinaire le premier mot de la séquence à laquelle elle appartient » (§ 22.52). Devant une apostrophe complexe, elle « peut être prise comme le signal de la fonction d'apostrophe » (§ 22.53). D'où son rattachement au nom qui suit. Pinkster précise encore que l'accusatif exclamatif (*heu me miserum*, *o fortunatos*) n'est pas régi par l'interjection, puisqu'il s'emploie aussi sans elle (§ 22.48) : *o* dépend du nom, et non l'inverse. Rien chez lui ne rapproche *o* des particules d'insistance comme *quidem* ou *uero*, et il ne remplit pas le critère de PAR-7 : une particule ne forme jamais une phrase seule, alors que *o* le peut (*oh! oh! oh!*, Pl. *Capt.* 200). *age* et *fac* employés comme appels sont décrits au § 6.29, et les jurons au § 22.47.

UD définit `vocative` pour le nom de la personne à qui l'on s'adresse, et `discourse` pour les interjections. Les six treebanks emploient `vocative` pour l'apostrophe (CIRCSE 149 noms sur 197, PROIEL 469 sur 516).

VOC-7 suit II, § 22.56 (k) (Verg. *Aen.* 2.282–283) et § 22.47 pour les jurons.

**Par rapport à adnotationes-latinae.** **Écart validé** (12 décembre 2026). (1) La norme rattache l'apostrophe « au prédicat de la proposition qu'elle interrompt ». VOC-1 la rattache au prédicat principal même quand elle est écrite dans une subordonnée, car Pinkster en fait un constituant extérieur à la proposition, adressé à tout l'énoncé (§ 22.43, § 22.56). Les treebanks sont partagés : sur les apostrophes écrites à l'intérieur d'une subordonnée, 33 dépendent du prédicat principal (PROIEL 14 sur 14, Perseus 12, CIRCSE 4, UDante 3), 26 du prédicat subordonné (Perseus 14, UDante 8, CIRCSE 4). **Écart validé** (12 décembre 2026). (2) La norme fait de *o* un `PART` `advmod:emph` rattaché à l'apostrophe, comme CIRCSE (36 cas), Perseus (8), ITTB (4) et UDante (22). VOC-3 garde le rattachement à l'apostrophe, mais en fait un `INTJ` `discourse`, comme PROIEL (29 cas), parce que Pinkster le range parmi les interjections (§ 22.50–22.52). LI-6 est aligné : *o* est `INTJ` dans tous ses emplois.

## En bref

| Norme | apostrophe | *o* | *ecce* | *uae uictis* | *age, dic* |
|---|---|---|---|---|---|
| UD (règle générale) | `vocative` | `discourse` | `discourse` | — | — |
| [CIRCSE](../normes/circse.md) | `vocative` | **`PART` `advmod:emph`** | `INTJ` `discourse` | — | `INTJ` `discourse` |
| [Perseus](../normes/perseus.md) | `vocative` | `PART` `advmod:emph` ou `INTJ` `discourse` | **`PART`** `discourse` | `INTJ` `discourse` | `VERB` racine |
| [PROIEL (UD)](../normes/proiel-ud.md) | `vocative` ; parfois `appos` | `INTJ` `discourse` | `INTJ` `discourse` | **`INTJ` racine** | `VERB` `parataxis` ou `conj` |
| [ITTB](../normes/ittb.md) | `vocative` | `PART` `advmod:emph` | `PART` `discourse` ; **`ADV` racine** | — | — |
| [LLCT](../normes/llct.md) | **rarement `vocative`** (`flat`, `obl:arg`) | — | `PART` `discourse` ou `advmod:emph` | — | `VERB` racine |
| [UDante](../normes/udante.md) | `vocative` | **`PART` `advmod:emph`** | `PART` `advmod:emph` | — | `VERB` `discourse` |
| [adnotationes-latinae](../normes/adnotationes.md) | non précisé | non précisé | non précisé | non précisé | non précisé |

### Points de divergence

- ***o*.** CIRCSE, ITTB et UDante en font une particule d'insistance (`PART` `advmod:emph`, 36 cas sur 36 dans CIRCSE). PROIEL en fait une interjection (`INTJ` `discourse`), et Perseus hésite entre les deux.
- ***ecce*.** C'est une `INTJ` dans CIRCSE et PROIEL, une `PART` dans Perseus, ITTB, LLCT et UDante, parfois en `advmod:emph`. ITTB en fait dix fois la racine.
- ***uae* + datif.** PROIEL fait de *uae* la racine (27 cas), comme VOC-5.
- **Vocatifs de LLCT.** Dans les chartes, le trait `Case=Voc` apparaît sur des noms qui ne sont pas des apostrophes (*testi*, *Alperte clerico*), et la relation `vocative` n'est presque jamais employée.
- **Verbes figés.** *age* est un `VERB` partout, avec une relation variable : racine, `conj`, `parataxis` ou `discourse`. *quaeso* et *amabo* sont `parataxis` dans Perseus et PROIEL.

## Fréquences

Deux cas sont comptés :

- chaque nom ou nom propre au vocatif (`Case=Voc`), ou chaque mot en relation `vocative` ;
- chaque interjection d'une liste fermée : *o*, *heu*, *eheu*, *heus*, *eho*, *ecce*, *en*, *em*, *uae*, *pro* (interjection), *ehem*, *euge*, *eia*, *hercle*, *pol*, *edepol*, *mehercule*, *ecastor*, *age*, *agite*, *agedum*.

Analyse : catégorie et relation.

--8<-- "uocatiuus-frequences.fr.md"

## Exemples

Les mots en couleur sont l'apostrophe ou l'interjection. Les deux derniers exemples montrent *o* `PART` `advmod:emph` dans CIRCSE, et un nom au vocatif sans apostrophe dans LLCT.

--8<-- "uocatiuus-exemples.fr.md"
