# Noms propres et abréviations

*Pontio Pilato*, *Clodii Macri*, *Iesu Christi*, *Dantes Alagherii*, *Marcus Marci filius*, *Forum Iulii*, *M. Tullius*, *a. d. III Kal. Apr.*, *M. Messala M. Pisone consulibus* : un nom propre peut tenir en plusieurs mots, et les textes abrègent prénoms, mois et formules. UD rattache les éléments d'un nom propre sans structure interne en `flat:name`, la tête à gauche. Les treebanks qui ont beaucoup de noms (Perseus, PROIEL, UDante) suivent ce principe. ITTB et LLCT emploient `nmod`, et CIRCSE coordonne parfois. Les abréviations ne sont marquées (`Abbr=Yes`) que dans ITTB et UDante.

## Règle

!!! abstract "Norme"
    **NP-1.** Un nom propre composé de plusieurs noms propres au même cas, sans structure syntaxique interne, a pour tête son premier mot. Les mots suivants en dépendent en `flat:name`, et tous sont `PROPN`. C'est le cas du prénom, du gentilice et du surnom (*Gaius Iulius Caesar*, *Clodius Macer*, *Pontius Pilatus*) et du nom et surnom (*Simon Petrus*, *Iesus Christus*, *Ugolinus Bucciola*). La tête porte la relation du nom entier.

    **NP-2.** Un élément au génitif qui dit la filiation ou l'appartenance (*Dantes Alagherii*, *Hannibal Gisgonis*, *Caecilia Metelli*) n'est pas une partie du nom au même cas. Il est `nmod` du nom ([NOM-1](nomen.md#regle)). *filius*, *filia*, *uxor* dans *Marcus Marci filius* sont `appos` du nom ([NOM-3](nomen.md#regle)), et le génitif est `nmod` de *filius*.

    **NP-3.** Un nom propre qui a une structure interne garde cette structure, avec `PROPN` sur ses mots propres : *Forum Iulii* (*Iulii* `nmod`), *Aquae Sextiae* (*Sextiae* `amod`, `ADJ`), *Sanctus Petrus* (*Sanctus* `amod`). Un surnom écrit avec une majuscule par l'édition (*Alexander Magnus*, *Scipio Africanus*) est un `PROPN` `flat:name`. Un adjectif écrit en minuscule (*Alexander magnus*) est `amod`.

    **NP-4.** Un nom commun joint à un nom propre (*Pontio Pilato praesidi*, *Andrea clerico*, *rex Ptolemaeus*) relève de l'apposition ([NOM-3](nomen.md#regle)). Deux personnes nommées à la suite, avec ou sans conjonction (*Castorem Pollucemque*), sont coordonnées : `conj` ([CO-1](coordinatio.md#regle)).

    **NP-5.** Un mot abrégé (*M.*, *C.*, *Cn.*, *Kal.*, *Id.*, *Non.*, *a. d.*, *cos.*, *cap.*, *S.P.Q.R.*) garde dans FORM la forme écrite, point compris. Il reçoit le lemme, la catégorie et les traits du mot complet, plus `Abbr=Yes`, et la relation que recevrait ce mot. Un sigle de plusieurs mots écrit en un token (*S.P.Q.R.*) est un seul token, sans découpage : `PROPN` s'il nomme une entité (*S.P.Q.R.*), `NOUN` sinon (*S.C.* « sénatus-consulte »).

    **NP-6.** Dates :

    - *Kalendis Ianuariis*, *Idibus Martiis* : le nom du jour est `obl:tmod` du verbe, et le nom du mois, un adjectif, en est `amod` ;
    - *ante diem tertium Kalendas Apriles* (*a. d. III Kal. Apr.*) : *diem* est `obl:tmod` du verbe, *ante* est son `case`, *tertium* (ou *III*) son `amod` ([NUM-5](numeri.md#regle)), *Kalendas* son `nmod`, et *Apriles* `amod` de *Kalendas*. La date ainsi formée peut être régie par une autre préposition (*in ante diem V Kalendas Nouembris*, *ex ante diem*) : elle est aussi `case` de *diem*, et *ante* reste `case` ;
    - *pridie Kalendas Ianuarias*, *postridie Idus* : *pridie* est un adverbe, `ADV` `advmod:tmod` du verbe ([LT-3](loca-tempora.md#regle)), et le nom du jour, qu'il régit, en est `obl` ;
    - la date consulaire (*M. Messala M. Pisone consulibus*) est un ablatif absolu ([ABS-1](ablativus-absolutus.md#regle)) : *consulibus* est la tête `advcl:abs`, et les noms des consuls sont ses `nsubj`, coordonnés entre eux.

**Tests.**

1. `flat:name` ou `nmod` ? Si les deux noms propres sont au même cas et désignent ensemble une seule personne ou un seul lieu, c'est `flat:name`. S'ils sont à des cas différents, c'est `nmod`.
2. Une personne ou deux ? Si l'on peut insérer *et* sans changer le sens, ce sont deux personnes (`conj`). Dans *Castor Pollux*, ce sont deux dieux, et le test l'indique.

**Fondements.** Pinkster décrit les noms propres dans le groupe nominal (I, ch. 11) et les combinaisons de noms qui ressemblent à des appositions (§ 11.81, § 11.89). Le nom propre et le nom de fonction forment une apposition restrictive (§ 11.81), d'où NP-4. *pridie* dans *pridie Kalendas Ianuarias* est pour lui un adverbe qui régit un groupe nominal, et non une préposition, puisqu'il s'emploie normalement sans forme casuelle ; il juge l'accusatif de *Kalendas* difficile à expliquer, là comme dans *ante diem tertium Kalendas* (I, § 12.24). UD prévoit `flat:name` pour les noms de personne en plusieurs mots, la tête à gauche, et l'analyse syntaxique ordinaire pour les noms qui ont une structure interne. Il prévoit `Abbr=Yes` pour les abréviations, dont la forme écrite est conservée. Les treebanks qui annotent le plus de noms composés emploient `flat:name` : PROIEL 452 cas au même cas sur 480, Perseus 17 sur 17.

La date régie par une seconde préposition est décrite en II, § 23.6 (Cic. *Catil.* 1.7), et I, § 10.29.

**Par rapport à adnotationes-latinae.** La norme ne traite pas les noms composés ni les abréviations. La présente fiche ne s'en écarte pas.

## En bref

| Norme | *Pontius Pilatus* | *Iesu Christi* | *Dantes Alagherii* | *Castorem Pollucemque* | abréviation |
|---|---|---|---|---|---|
| UD (règle générale) | `flat:name` | `flat:name` | `nmod` | `conj` | `Abbr=Yes` |
| [CIRCSE](../normes/circse.md) | `flat:name` | — | `nmod` | `conj` | — |
| [Perseus](../normes/perseus.md) | `flat:name` | `flat:name` | **`flat:name`** | — | — |
| [PROIEL (UD)](../normes/proiel-ud.md) | `flat:name` | `flat:name` ; parfois `nmod` | `nmod` | `conj` | **`ADV` `fixed`**, sans `Abbr` |
| [ITTB](../normes/ittb.md) | — | **`nmod`** | — | — | `Abbr=Yes` |
| [LLCT](../normes/llct.md) | **`nmod`** ou `flat` | **`nmod`** | `nmod` | — | — |
| [UDante](../normes/udante.md) | `flat:name` ou `flat` | `flat:name` | `nmod` | `conj` | `Abbr=Yes` ; parfois **`X`** |
| [adnotationes-latinae](../normes/adnotationes.md) | non précisé | non précisé | non précisé | non précisé | non précisé |

### Points de divergence

- **Relation interne.** Perseus, PROIEL et UDante emploient `flat:name`. LLCT emploie `nmod` (65 cas au même cas) ou `flat` sans sous-type, et ITTB `nmod` (*iesu christi*).
- **Filiation.** Perseus rattache le génitif de filiation en `flat:name` (7 cas), comme une partie du nom. Les autres treebanks emploient `nmod`.
- **Abréviations.** ITTB marque `Abbr=Yes` sur les références (*cap.*, *nom.*) et leur donne la catégorie du mot complet. UDante en fait parfois des `X`. PROIEL met les abréviations des dates en `ADV` `fixed`.

## Fréquences

Deux cas sont comptés :

- deux noms propres voisins dont l'un dépend de l'autre, au même cas (nom composé) ou à des cas différents (filiation) ;
- les mots abrégés (`Abbr=Yes`, ou forme d'une à quatre lettres avec majuscule et point).

Analyse : relation, et catégorie pour les abréviations.

--8<-- "nomina-frequences.fr.md"

## Exemples

Les mots en couleur sont les deux noms (ou l'abréviation). Les trois derniers exemples montrent *iesu christi* en `nmod` dans ITTB, *Castorem Pollucemque* coordonnés dans CIRCSE, et la filiation *Dantes Alagherii* en `nmod` dans UDante.

--8<-- "nomina-exemples.fr.md"
