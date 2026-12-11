# Particules et connecteurs

*nam*, *enim*, *autem*, *igitur*, *ergo*, *itaque*, *uero*, *tamen*, *at*, *scilicet* : ces mots relient une phrase à ce qui précède ou disent l'attitude du locuteur. Pinkster en distingue trois sortes. Les coordonnants (*et*, *sed*, *at*) relient aussi des phrases. Les connecteurs (*autem*, *nam*, *igitur*, *itaque*) et les particules d'interaction (*enim*, *ergo*, *nempe*) ne coordonnent rien. Les adverbes (*tamen*, *ceterum*, *certe*) gardent un emploi adverbial. UD donne `cc` aux coordonnants, `discourse` aux particules qui n'ont pas de rôle dans la proposition, et `advmod` aux adverbes. Les treebanks s'accordent sur l'essentiel. Ils divergent sur la catégorie (`PART` ou `ADV`), sur *at*, *tamen*, *igitur* et *ergo*, et sur la place du rattachement quand la particule est écrite dans une subordonnée.

## Règle

!!! abstract "Norme"
    **PAR-1.** Les coordonnants gardent leur analyse quand ils relient deux phrases : *et*, *-que*, *atque*, *ac*, *nec*, *neque*, *aut*, *uel*, *sed*, *at*, *ast*, *atqui*, *uerum* (« mais »). Ils sont `CCONJ` et dépendent en `cc` du prédicat de la proposition qu'ils introduisent ([CO-2](coordinatio.md#regle)). En tête de phrase, ce prédicat est la racine.

    **PAR-2.** Les connecteurs et les particules d'interaction dépendent en `discourse` (PAR-3) :

    - `PART` : *nam*, *namque*, *enim*, *etenim*, *autem*, *igitur*, *itaque*, *quidem*, *equidem*, *nempe* ;
    - `ADV` : *ergo*, *uero*, *quippe*, qui ont aussi un emploi d'adverbe ou de postposition (*uero* « vraiment », *illius ergo*).

    Ils ne sont jamais `cc` ni `advmod`. *uerum* « mais » est un coordonnant (PAR-1) ; *uero* est un connecteur.

    **PAR-3.** Un connecteur de phrase dépend du prédicat de la phrase qu'il relie à la précédente, c'est-à-dire du prédicat principal. Cela vaut même quand il est écrit en deuxième position dans une subordonnée initiale ou dans un constituant (*cum autem uenisset*, *si enim*, *in eo autem*). Dans une proposition coordonnée, il dépend du prédicat de ce conjoint. Dans une subordonnée placée après sa principale, il dépend du prédicat de la subordonnée. Dans une proposition sans verbe, il dépend de la tête promue ([ELL-1](ellipsis.md#regle)).

    **PAR-4.** Les adverbes de liaison sont `ADV` `advmod` du prédicat : *tamen*, *ceterum*, *contra*, *nihilominus*, *porro*, *praeterea*, *proinde*, *item*, *itidem*, *ideo*, *idcirco*, *propterea*, *ita*, *sic*. Il en va de même des adverbes d'attitude : *certe*, *profecto*, *sane*, *scilicet* « naturellement », *uidelicet*, *fortasse*, *forsitan*, *immo*. Les adverbes de temps et de lieu suivent [LT-3](loca-tempora.md#regle) (*tum*, *deinde*, *postea* : `advmod:tmod`).

    **PAR-5.** Une reformulation introduite par *id est*, *hoc est*, *scilicet*, *uidelicet* ou *nempe* (« c'est-à-dire », « à savoir ») dépend de ce qu'elle reformule : en `appos` si elle est nominale, en `parataxis` si c'est une proposition. Le marqueur dépend de la reformulation. *scilicet*, *uidelicet* et *nempe* y sont `ADV` `advmod`. *id est* et *hoc est* forment une expression figée : *id* (ou *hoc*) en est la tête, *est* en dépend en `fixed`, et l'ensemble est `advmod`.

    **PAR-6.** Plusieurs particules dans une même phrase (*sed tamen*, *at enim*, *et quidem*, *nam et*) reçoivent chacune leur analyse et dépendent toutes du même prédicat. Elles ne dépendent pas les unes des autres.

**Tests.**

1. Coordonnant ou connecteur ? Un coordonnant ouvre sa proposition. Un connecteur est postposé, en deuxième position (*autem*, *enim*, *igitur*, *uero*, *quidem*), ou peut suivre un coordonnant dans la même proposition (*sed autem*, *et enim*, *at uero*). Un mot qui passe l'un de ces deux tests n'est pas `cc`.
2. `discourse` ou `advmod` ? On regarde si le mot peut être nié ou mis en question avec le reste de la proposition. *tamen* peut l'être : *non tamen*, d'où `advmod`. *autem*, *enim* et *igitur* ne le peuvent pas, d'où `discourse`.
3. Reformulation ou coordination ? Si le second élément désigne la même chose que le premier, en plus précis, c'est une reformulation (PAR-5). S'il ajoute une autre chose, c'est une coordination ([CO-1](coordinatio.md#regle)).

**Fondements.** Pinkster (II, ch. 24) étudie les moyens qui relient une phrase à la précédente (§ 24.14). Il distingue les coordonnants employés entre phrases, ou connexion syndétique (*-que*, *atque*, *et*, *nec* : § 24.15–24.20 ; *ast*, *at*, *atqui*, *sed*, *uerum* : § 24.23–24.29), des connecteurs. Ces derniers sont *autem* (§ 24.26), *ceterum* (§ 24.27), *uero* (§ 24.33), *nam* (§ 24.36), *namque* (§ 24.37), *etenim* (§ 24.38), *quippe* (§ 24.39), *igitur* (§ 24.43) et *itaque* (§ 24.44). Il distingue aussi les particules d'interaction : *enim* (§ 24.40), *nempe* (§ 24.41), *ergo* (§ 24.45). *tamen* (§ 24.31), *nihilominus* (§ 24.32) et *contra* (§ 24.30) sont décrits comme adverbes. *autem* peut suivre *sed* dans la même proposition (§ 24.26). La portée d'un connecteur est la phrase entière, d'où PAR-3. Les ajouts épexégétiques, qui précisent un mot sans conjoint correspondant, sont décrits au § 19.67.

UD définit `discourse` pour les mots qui ne jouent aucun rôle syntaxique dans la proposition, et `cc` pour les coordonnants. Les treebanks emploient `discourse` pour *nam*, *enim*, *autem* et *igitur* (de 95 % à 100 % des cas, CIRCSE mis à part) et rattachent le connecteur au prédicat principal quand il suit un subordonnant initial (PROIEL 188 contre 21, ITTB 1 238 contre 63, UDante 47 contre 19).

**Par rapport à adnotationes-latinae.** *nam*, *enim* et *autem* sont `PART` `discourse`, comme dans la norme. **Écart, à valider** : la norme fait d'*igitur*, d'*ergo* (décision 15) et d'*itaque* (décision 38) des `CCONJ` `cc`, « comme CIRCSE ». La présente fiche en fait des connecteurs `discourse` (PAR-2). Pinkster les range parmi les connecteurs, non parmi les coordonnants (§ 24.43–24.45). Ils sont postposés (test 1). CIRCSE n'en a que dix, partagés à égalité. Tous les autres treebanks emploient `discourse` (ITTB : 3 304 *igitur* sur 3 384).

## En bref

| Norme | *nam*, *enim*, *autem* | *igitur*, *itaque* | *ergo*, *uero* | *tamen* | *at* | *scilicet* « à savoir » |
|---|---|---|---|---|---|---|
| UD (règle générale) | `discourse` | `discourse` | `discourse` | `advmod` | `cc` | — |
| [CIRCSE](../normes/circse.md) | `PART` `discourse` | `discourse` ou **`CCONJ` `cc`** | `discourse` ou **`cc`** | `ADV` `advmod` | `CCONJ` `cc` | `ADV` `advmod` |
| [Perseus](../normes/perseus.md) | `PART` `discourse` | *igitur* `PART` `discourse` ; *itaque* **`ADV` `advmod`** | `ADV` `discourse` | `ADV` `advmod` | `CCONJ` `cc` | `ADV` `advmod` |
| [PROIEL (UD)](../normes/proiel-ud.md) | **`ADV`** `discourse` | `ADV` `discourse` | `ADV` `discourse` | **`ADV` `discourse`** | **`ADV` `discourse`** | `ADV` `advmod` |
| [ITTB](../normes/ittb.md) | `PART` `discourse` | `PART` `discourse` | `ADV` `discourse` ; parfois `advcl` | `ADV` `advmod` | `CCONJ` `cc` | **`CCONJ` `cc`** d'un `conj:expl` |
| [LLCT](../normes/llct.md) | `PART` `discourse` | `PART` `discourse` | `ADV` `discourse` | `ADV` `advmod` | (préposition *ad*) | — |
| [UDante](../normes/udante.md) | `PART` `discourse` | `PART` `discourse` | `ADV` `discourse` | `ADV` `advmod` | `CCONJ` `cc` | **`CCONJ` `cc`** d'un `conj:expl` |
| [adnotationes-latinae](../normes/adnotationes.md) | `PART` `discourse` | **`CCONJ` `cc`** | *ergo* **`CCONJ` `cc`** | non précisé | non précisé | non précisé |

### Points de divergence

- **Catégorie.** PROIEL met tous les connecteurs en `ADV`. Les autres treebanks réservent `PART` à *nam*, *enim*, *autem*, *igitur*, *namque*, *quidem*, et laissent *ergo* et *uero* en `ADV`.
- ***tamen*.** C'est un `advmod` partout sauf dans PROIEL, qui en fait un `discourse` (191 cas sur la racine).
- ***at*.** C'est un coordonnant partout sauf dans PROIEL (`ADV` `discourse`, 172 cas). Dans LLCT, *at* est la forme de la préposition *ad* (`ADP` `case`).
- ***igitur*, *ergo*, *itaque*.** CIRCSE en met la moitié en `CCONJ` `cc`, et ITTB fait parfois de *ergo* et *uero* la tête d'une proposition elliptique (`advcl`, 80 et 59 cas).
- ***scilicet*.** ITTB et UDante font de la reformulation un conjoint `conj:expl` et de *scilicet* son `cc` (537 et 57 cas). Les autres treebanks laissent *scilicet* adverbe.
- **Rattachement.** Quand le connecteur suit un subordonnant initial (*cum autem*), la majorité le rattache au prédicat principal. Perseus et LLCT le rattachent plutôt à la subordonnée (5 cas sur 7, 1 sur 1).

## Fréquences

Chaque connecteur d'une liste fermée : *nam*, *namque*, *enim*, *etenim*, *autem*, *igitur*, *itaque*, *ergo*, *uero*, *tamen*, *at*, *ceterum*, *quippe*, *nempe*. *at* préposition des chartes est écarté. Analyse : catégorie et relation.

--8<-- "particulae-frequences.fr.md"

## Exemples

Le mot en couleur est le connecteur. Le choix favorise *tamen*, *uero*, *ergo*, *itaque* et *at*, sur lesquels les treebanks divergent. Les trois derniers exemples montrent *at* `ADV` `discourse` dans PROIEL, *ergo* `CCONJ` `cc` dans CIRCSE, et *uero* tête d'une proposition elliptique dans ITTB.

--8<-- "particulae-exemples.fr.md"
