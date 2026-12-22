# Nombres

*quattuor animalium*, *denariis ducentis*, *septuaginta duos*, *duo milia passuum*, *pars secunda*, *anno uicesimo sexto*, *legio X*, *bis*, *bini* : les cardinaux sont `NUM` et dépendent du nom compté en `nummod`. Les ordinaux sont des adjectifs. Les adverbes multiplicatifs sont des adverbes. Les treebanks s'accordent sur le cardinal simple (`NUM` `nummod`). Ils divergent sur les nombres composés (`flat`, `fixed`, `nummod`, `compound`), sur *milia*, sur la relation des ordinaux (`amod`, `nmod`, `flat`) et sur les chiffres romains.

## Règle

!!! abstract "Norme"
    **NUM-1.** Les cardinaux (*unus* à *nongenti*, *mille* au singulier) sont `NUM`, avec le trait `NumType=Card`. Avec un nom, ils en dépendent en `nummod`. Employés seuls, ils prennent la relation de leur fonction (`nsubj`, `obj`, `obl`…). *unus* relève de [DET-4](determinans.md#regle).

    **NUM-2.** *milia* (pluriel) est un nom de nombre : `NUM` (`NumType=Card`), tête de son groupe. Le multiplicateur en dépend en `nummod` (*duo milia*), et la chose comptée, au génitif, en `nmod` ([NOM-2](nomen.md#regle)) : *duo milia passuum*. *mille* au singulier, accordé ou indéclinable, est `nummod` du nom (*mille passus*). Avec un génitif (*mille passuum*), il est la tête de son groupe, comme *milia* (test 1), et le génitif est son `nmod`.

    **NUM-3.** Un nombre composé écrit en plusieurs mots est une unité. Sans conjonction (*uiginti tres*, *septuaginta duo*, *centum quinquaginta*), le premier mot est la tête et les suivants en dépendent en `flat`. Avec *et* (*tres et uiginti*), les nombres sont coordonnés : `conj` et `cc` ([CO-1](coordinatio.md#regle)). La tête du nombre porte la relation du groupe (`nummod` du nom compté, ou la fonction).

    **NUM-4.** Les ordinaux (*primus*, *secundus*… *millesimus*) sont `ADJ`, avec le trait `NumType=Ord`. Ils dépendent du nom en `amod`, ou prennent leur fonction quand ils sont seuls ([SUB-2](substantiuum.md#regle)) : *ad sextum dicendum*, *sextum* est `obl`. Seule exception : la fraction ou l'impôt nommés sans *pars* (*tertia* « le tiers », *decuma* « la dîme »), qui ont une entrée de nom, sont `NOUN` ([SUB-1](substantiuum.md#regle)) ; dans *tertia pars*, *tertia* est `ADJ` `amod`. Un ordinal composé (*uicesimus sextus*) suit NUM-3 : le premier mot est la tête, les suivants sont `flat`. Les formes adverbiales *primum*, *primo*, *secundo*, *tertio*, *postremo* (« premièrement ») sont `ADV` `advmod`.

    **NUM-5.** Un chiffre romain a la catégorie et la relation du mot qu'on lirait, avec `NumForm=Roman`, et sa valeur dans MISC (`NumValue=10`). Lu comme cardinal (*milia passuum XX*), il est `NUM` `nummod`. Lu comme ordinal (*legio X*, *anno XII*, *Kal. Ian. III*), il est `ADJ` `amod`, avec `NumType=Ord`, comme *decimus* (NUM-4). On prend l'ordinal quand le latin lirait un ordinal (*legio decima*, *anno duodecimo*).

    **NUM-6.** Les distributifs (*singuli*, *bini*, *terni*) sont `ADJ` avec `NumType=Dist`, et `amod` du nom. Les adverbes multiplicatifs (*semel*, *bis*, *ter*, *quater*, *deciens*, *milliens*, lemme toujours en *-iens*, [LN-4](../lemmatisatio/numeralia.md)) sont `ADV` avec `NumType=Mult`, et `advmod` du verbe ou du nombre qu'ils multiplient (*bis mille*).

    **NUM-7.** Un nombre dans une mesure garde sa règle, et la mesure prend la relation que lui donne la fiche concernée : âge (*annos natus uiginti* : *annos* `obl:tmod` de *natus*, [LT-2](loca-tempora.md#regle)), distance (*duo milia passuum abest* : *milia* `obl:lmod`, [LT-1](loca-tempora.md#regle)), prix (*denariis ducentis* : `obl` des verbes d'achat, `obl:arg` des verbes de coût, [OBQ-5](obliqui.md#regle)).

**Tests.**

1. Cardinal ou nom de nombre ? Si le mot régit un génitif ou porte un multiplicateur (*milia*, *centena milia*), c'est la tête (NUM-2). Sinon c'est un `nummod`.
2. Chiffre romain cardinal ou ordinal ? On le lit à voix haute. Si le latin dirait *decem*, il est `NUM` `nummod`. S'il dirait *decimus*, il est `ADJ` `amod`.

**Fondements.** Pinkster décrit les numéraux parmi les classes de mots (I, ch. 3) et parmi les modificateurs du groupe nominal (I, ch. 11). Il traite *milia* + génitif comme une construction partitive, à côté de l'apposition partitive des noms de mesure (§ 11.88), d'où NUM-2. UD définit `nummod` pour un nombre qui modifie un nom, et `NumType` (`Card`, `Ord`, `Dist`, `Mult`) et `NumForm` pour la classe et la graphie du nombre. Pour les nombres composés, UD emploie `flat` dans les langues où aucun des éléments n'est clairement la tête, ou `compound`. Les treebanks latins qui annotent le plus de nombres composés emploient `flat` (Perseus, LLCT), d'où NUM-3. La norme [adnotationes-latinae](../normes/adnotationes.md) fixe le chiffre romain : `NUM`, `NumForm=Roman`, valeur dans MISC, ordinaux en `amod` avec `NumType=Ord`. NUM-5 la suit, sauf pour la catégorie de l'ordinal : UD range les ordinaux parmi les `ADJ`, quelle que soit leur graphie, et *legio X* a ainsi le même arbre que *legio decima*.

**Par rapport à adnotationes-latinae.** La présente fiche reprend la norme pour les chiffres romains, sauf l'ordinal, `ADJ` et non `NUM` (NUM-5, 22 décembre 2026). Elle tranche les autres cas sans s'en écarter.

## En bref

| Norme | *quattuor animalium* | *septuaginta duo* | *duo milia passuum* | *anno uicesimo* | *legio X* |
|---|---|---|---|---|---|
| UD (règle générale) | `NUM` `nummod` | `flat` ou `compound` | — | `ADJ` `amod` | `NumForm=Roman` |
| [CIRCSE](../normes/circse.md) | `NUM` `nummod` | `flat` | *milia* `NUM` `flat` | `ADJ` `amod` | — |
| [Perseus](../normes/perseus.md) | `NUM` `nummod` | `flat` ou **`nummod`** | *milia* `obj`, `obl` | `ADJ` `amod` ; parfois `ADV` | `NUM` `nummod`, `NumForm=Roman` |
| [PROIEL (UD)](../normes/proiel-ud.md) | `NUM` `nummod` | **`fixed`** ou **`nummod`** | *milia* tête (`obl`, `nmod`) | **`ADJ` `nmod`** | **`ADV`**, sans `NumForm` |
| [ITTB](../normes/ittb.md) | `NUM` `nummod` | **`compound`** | — | `ADJ` `amod` ; *ad sextum* **`NOUN` `advcl`** | — |
| [LLCT](../normes/llct.md) | `NUM` `nummod` | `flat` ou `conj` | — | `ADJ` `amod` ; **`flat`** dans les dates | `NUM` `nummod`, `NumForm=Roman` |
| [UDante](../normes/udante.md) | `NUM` `nummod` | — | — | `ADJ` `amod` | `NUM` `nummod`, `NumForm=Roman` |
| [adnotationes-latinae](../normes/adnotationes.md) | non précisé | non précisé | non précisé | non précisé | `NUM`, `NumForm=Roman`, ordinal `amod` |

### Points de divergence

- **Nombres composés.** PROIEL les annote en `fixed` (53 cas) ou en `nummod` d'un nombre sur l'autre (101). ITTB emploie `compound`, Perseus et LLCT `flat`. LLCT coordonne aussi les nombres (`conj`, 71 cas).
- **Ordinaux.** PROIEL rattache les ordinaux en `nmod` (270 cas), comme des noms. ITTB fait de l'ordinal seul des réponses aux objections (*ad sextum dicendum*) un `NOUN` `advcl` (285 cas). Dans les dates des chartes, LLCT met en `flat` l'ordinal qui suit *anno* ou *indictione* (600 cas).
- **Chiffres romains.** Ils sont rares hors de PROIEL, qui les met en `ADV`, souvent `fixed`, sans `NumForm`.
- ***milia*.** Perseus et PROIEL en font la tête du groupe, comme NUM-2. CIRCSE le rattache une fois en `flat` à un autre nombre.

## Fréquences

Trois sortes de nombres sont comptées :

- les cardinaux, de *duo* à *mille*, plus *milia* (*unus* est traité dans la fiche des déterminants) ;
- les ordinaux, de *primus* à *millesimus* ;
- les chiffres romains d'au moins deux lettres, et *V* et *X*.

Analyse : catégorie et relation. Un cardinal qui dépend d'un autre nombre est compté comme « nombre composé ».

--8<-- "numeri-frequences.fr.md"

## Exemples

Les mots en couleur sont le nombre (et, pour un nombre composé, le nombre dont il dépend). Les trois derniers exemples montrent un nombre composé en `fixed` dans PROIEL, *ad sextum dicendum* en `NOUN` `advcl` dans ITTB, et un ordinal de date en `flat` dans LLCT.

--8<-- "numeri-exemples.fr.md"
