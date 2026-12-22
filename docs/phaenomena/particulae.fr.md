# Particules et connecteurs

*nam*, *enim*, *autem*, *igitur*, *ergo*, *itaque*, *uero*, *tamen*, *at*, *scilicet* : ces mots relient une phrase à ce qui précède ou disent l'attitude du locuteur. Pinkster en distingue trois sortes. Les coordonnants (*et*, *sed*, *at*) relient aussi des phrases. Les connecteurs (*autem*, *nam*, *igitur*, *itaque*) et les particules d'interaction (*enim*, *ergo*, *nempe*) ne coordonnent rien. Les adverbes (*tamen*, *ceterum*, *certe*) gardent un emploi adverbial. UD donne `cc` aux coordonnants, `discourse` aux particules qui n'ont pas de rôle dans la proposition, et `advmod` aux adverbes. Les treebanks s'accordent sur l'essentiel. Ils divergent sur la catégorie (`PART` ou `ADV`), sur *at*, *tamen*, *igitur* et *ergo*, et sur la place du rattachement quand la particule est écrite dans une subordonnée.

## Règle

!!! abstract "Norme"
    **PAR-1.** Les coordonnants gardent leur analyse quand ils relient deux phrases : *et*, *-que*, *atque*, *ac*, *nec*, *neque*, *aut*, *uel*, *sed*, *at*, *ast*, *atqui*, *uerum* et *ceterum* (« mais », « du reste »). Ils sont `CCONJ` et dépendent en `cc` du prédicat de la proposition qu'ils introduisent ([CO-2](coordinatio.md#regle)). En tête de phrase, ce prédicat est la racine.

    **PAR-2.** Les connecteurs et les particules d'interaction sont `PART` et dépendent en `discourse` (PAR-3) : *nam*, *namque*, *enim*, *etenim*, *autem*, *igitur*, *itaque*, *ergo*, *quippe*, *nempe*, *quidem*, *equidem*, *ne* (*nae*) « certes », et *uero* connecteur. Ils ne sont jamais `cc` ni `advmod`. *uerum* « mais » est un coordonnant (PAR-1). Trois mots ont aussi un autre emploi :

    - *uero* est l'adverbe `ADV` `advmod` « vraiment » quand il n'est pas connecteur : quand il forme seul une réponse ou une affirmation, avec ou sans *immo*, *ita*, *hercle* (*uero*, *immo uero*, *ita uero*), et chaque fois qu'il suit, dans la même proposition, un coordonnant ou un connecteur (*sed uero*, *at uero*, *et uero*, *an uero*). Ailleurs, postposé, il est le connecteur `PART` `discourse` ;
    - *ergo* + génitif « à cause de » (*illius ergo*) est la postposition `ADP` `case` du génitif ;
    - *quippe* devant *qui* ou *cum* (*quippe qui*, *quippe cum*) reste `PART` `discourse` et dépend du prédicat de la subordonnée qu'il précède (PAR-3).

    **PAR-3.** Un connecteur de phrase dépend du prédicat de la phrase qu'il relie à la précédente, c'est-à-dire du prédicat principal. Cela vaut même quand il est écrit en deuxième position dans une subordonnée initiale ou dans un constituant (*cum autem uenisset*, *si enim*, *in eo autem*). Dans une proposition coordonnée, il dépend du prédicat de ce conjoint. Dans une subordonnée placée après sa principale, il dépend du prédicat de la subordonnée. Dans une proposition sans verbe, il dépend de la tête promue ([ELL-1](ellipsis.md#regle)).

    **PAR-4.** Les adverbes de liaison sont `ADV` `advmod` du prédicat : *tamen*, *contra*, *nihilominus*, *porro*, *praeterea*, *proinde*, *item*, *itidem*, *ideo*, *idcirco*, *propterea*, *ita*, *sic*. Il en va de même des adverbes d'attitude : *certe*, *profecto*, *sane*, *scilicet* « naturellement », *uidelicet*, *fortasse*, *forsitan*, *immo*. Les adverbes de temps et de lieu suivent [LT-3](loca-tempora.md#regle) (*tum*, *deinde*, *postea* : `advmod:tmod`).

    **PAR-5.** Une reformulation introduite par *id est*, *hoc est*, *scilicet*, *uidelicet* ou *nempe* (« c'est-à-dire », « à savoir ») dépend de ce qu'elle reformule : en `appos` si elle est nominale, en `parataxis` si c'est une proposition. Le marqueur dépend de la reformulation. *scilicet* et *uidelicet* y sont `ADV` `advmod` ; *nempe* y est `PART` `discourse` (PAR-2). *id est* et *hoc est* forment une expression figée : *id* (ou *hoc*) en est la tête, *est* en dépend en `fixed`, et l'ensemble est `advmod`.

    **PAR-6.** Plusieurs particules dans une même phrase (*sed tamen*, *at enim*, *et quidem*) reçoivent chacune leur analyse et dépendent toutes du même prédicat. Dans *nam et*, *et* « aussi » n'est pas une particule de liaison, mais une particule d'emphase : il est `ADV` `advmod:emph` du mot qui est sa portée ([FOC-1](focus.md#regle)). Elles ne dépendent pas les unes des autres.

    **PAR-7.** Particules (`PART`). Un mot invariable qui n'est ni préposition (`ADP`), ni coordonnant (`CCONJ`), ni subordonnant (`SCONJ`), ni interjection (`INTJ`) est `PART` s'il n'appartient pas au contenu de sa proposition : il a une place fixe (en tête, en deuxième position ou juste après sa portée), il ne porte jamais d'enclitique (*-ne*, *-que*), il ne forme jamais seul une réponse, et il ne peut être ni nié ni mis en question. Sinon il est `ADV` (*tamen*, *contra*, *ideo*, *certe*, *profecto*, *etiam*, *solum*). Cette règle n'ajoute aucun mot au-delà des listes fermées des fiches, qui sont, pour toute la norme :

    - négation : *non*, *haud*, *ne* adverbe ([NEG-1](negatio.md#regle)), *nec* « pas même » ([NEG-5](negatio.md#regle)) ;
    - interrogation : *-ne* ([INT-2](interrogatio.md#regle)), *num*, *nonne*, *numquid*, *ecquid*, *utrum*, *utrumne*, et *an* quand il ouvre une question simple ([INT-3](interrogatio.md#regle)) ;
    - connecteurs et particules d'interaction : la liste de PAR-2 ;
    - emphase : *quoque* ([FOC-2](focus.md#regle)) ;
    - *quod* connecteur (*quod si*, [FIX-4](fixed.md#regle)) ;
    - *cumque*, *libet*, *uis* séparés par tmèse ([ORD-5](ordo.md#regle)).

    Les négations sont `PART` par convention d'UD (`Polarity=Neg`), bien que *non* puisse former une réponse.

**Tests.**

1. Coordonnant ou connecteur ? Un coordonnant ouvre sa proposition. Un connecteur est postposé, en deuxième position (*autem*, *enim*, *igitur*, *uero*, *quidem*), ou peut suivre un coordonnant dans la même proposition (*sed autem*, *et enim*, *at uero*). Un mot qui passe l'un de ces deux tests n'est pas `cc`.
2. `discourse` ou `advmod` ? On regarde si le mot peut être nié ou mis en question avec le reste de la proposition. *tamen* peut l'être : *non tamen*, d'où `advmod`. *autem*, *enim* et *igitur* ne le peuvent pas, d'où `discourse`.
3. `PART` ou `ADV` ? On essaie d'attacher *-ne* au mot (*tamenne*), de le déplacer en fin de proposition, ou de le faire suivre d'un autre connecteur (*sed tamen*, *itaque ideo*). Si l'un de ces essais est possible, c'est un adverbe (PAR-4). Un mot qui n'en accepte aucun est une particule (PAR-2, PAR-7).
4. Reformulation ou coordination ? Si le second élément désigne la même chose que le premier, en plus précis, c'est une reformulation (PAR-5). S'il ajoute une autre chose, c'est une coordination ([CO-1](coordinatio.md#regle)).

**Fondements.** Pinkster (II, ch. 24) étudie les moyens qui relient une phrase à la précédente (§ 24.14). Il distingue les coordonnants employés entre phrases, ou connexion syndétique (*-que*, *atque*, *et*, *nec* : § 24.15–24.20 ; *ast*, *at*, *atqui*, *sed*, *uerum* : § 24.23–24.29), des connecteurs. Ces derniers sont *autem* (§ 24.26), *ceterum* (§ 24.27), *uero* (§ 24.33), *nam* (§ 24.36), *namque* (§ 24.37), *etenim* (§ 24.38), *quippe* (§ 24.39), *igitur* (§ 24.43) et *itaque* (§ 24.44). Il distingue aussi les particules d'interaction : *enim* (§ 24.40), *nempe* (§ 24.41), *ergo* (§ 24.45). *tamen* (§ 24.31), *nihilominus* (§ 24.32) et *contra* (§ 24.30) sont décrits comme adverbes. *autem* peut suivre *sed* dans la même proposition (§ 24.26). La portée d'un connecteur est la phrase entière, d'où PAR-3. Les ajouts épexégétiques, qui précisent un mot sans conjoint correspondant, sont décrits au § 19.67. Il signale aussi *et* au sens d'*etiam* comme particule d'emphase additive, distincte du connecteur (§ 19.1, § 22.21).

La frontière entre `PART` et `ADV` (PAR-2, PAR-4, PAR-7) suit les critères de Pinkster :

- **Adverbe et particule.** Pinkster (I, § 3.22) réserve le nom de « particules » aux invariables autres que les adverbes. Les adverbes ont une « valence de phrase » : ils peuvent répondre seuls à une question. Ils ont aussi une place libre. Les connecteurs (§ 3.25), les particules d'interaction (§ 3.26 : *enim*, *ergo*, *nempe*) et les particules de focalisation (§ 3.27) n'ont ni l'une ni l'autre. Dans *On Latin Adverbs* (1972, ch. 8), il montre que *nam* et *enim* ne forment jamais une phrase à eux seuls, pas plus que *quidem*, *equidem*, *haud* et *ne* (p. 137, 141). Les particules interrogatives (*num*, *nonne*, *-ne*, *utrum*, *an*) « ne partagent aucune propriété avec la plupart des autres adverbes » (p. 138, n. 9).
- **Quatre critères.** Au § 24.15, Pinkster sépare les adverbes de liaison des connecteurs et des particules d'interaction par quatre critères. L'adverbe fait partie de sa proposition et y apporte son sens lexical. Il peut porter un enclitique. Il est mobile. Il peut figurer dans une subordonnée placée après la principale et se combiner avec un connecteur. D'où le test 3, et PAR-4 pour *tamen* (*tamenne*, *sed tamen*, place finale : § 24.22), *contra* et *nihilominus*.
- ***ergo*, *igitur*, *itaque*.** *On Latin Adverbs* (ch. 10) leur consacre une démonstration en cinq critères. Ils s'opposent ensemble aux adverbes de cause *eo*, *ideo*, *idcirco*, *propterea* : pas de corrélatif, emploi dans les questions en *cur*, cooccurrence avec *ideo*, absence des subordonnées postposées et du second membre d'une coordination (p. 155–161). Pinkster reprend le classement : *igitur* et *itaque* sont des connecteurs (§ 24.43–24.44), *ergo* une particule d'interaction comme *enim* (§ 3.26, § 24.45). Mettre *igitur* en `PART` et *ergo* en `ADV`, comme le font les treebanks, sépare deux mots que la démonstration réunit. D'où *ergo* `PART`.
- ***ne* (*nae*) « certes ».** Pinkster réunit *ne* et *equidem* sous le nom de « particules affirmatives » : tous deux renforcent l'assertion et ne se trouvent que dans des phrases déclaratives, *ne* presque toujours en tête (I, § 6.2). *ne* suit donc *equidem*, bien que le Vocabularium le note interjection ([LX-7](../lemmatisatio/principia.md)).
- ***quippe*** est un connecteur proche de *nam* (§ 3.25, § 24.39), d'où `PART`.
- ***ceterum*.** Comme connecteur, il occupe la première place, ne se combine avec aucun autre connecteur et « n'a pas les propriétés caractéristiques des adverbes », bien que les dictionnaires l'appellent adverbe (§ 24.27). Il sert aussi de coordonnant adversatif, comme *sed* et *uerum* (§ 19.61). D'où PAR-1.
- ***uero*** a deux emplois (§ 24.33, « *The adverb/connector vero* »). L'adverbe affirme la vérité du contenu (« vraiment ») : il est fréquent dans les réponses (*vero, inquam, Brute*, Cic. Brut. 300, cité dans *On Latin Adverbs*, p. 140) et avec *immo* et *hercle*. À côté de lui existe un connecteur adversatif postposé. Le premier a la valence de phrase et se combine avec *sed* (*sed vero*, § 24.33, ex. c ; § 24.22, ex. b) : c'est un adverbe. D'où les deux cas de PAR-2.
- ***nempe*** est une particule d'interaction (§ 3.26, § 24.41), d'où `PART` aussi dans la reformulation (PAR-5).

UD définit `discourse` pour les mots qui ne jouent aucun rôle syntaxique dans la proposition, et `cc` pour les coordonnants. Les treebanks emploient `discourse` pour *nam*, *enim*, *autem* et *igitur* (de 95 % à 100 % des cas, CIRCSE mis à part) et rattachent le connecteur au prédicat principal quand il suit un subordonnant initial (PROIEL 188 contre 21, ITTB 1 238 contre 63, UDante 47 contre 19).

**Par rapport à adnotationes-latinae.** *nam*, *enim* et *autem* sont `PART` `discourse`, comme dans la norme. **Écart validé** (11 décembre 2026) : la norme fait d'*igitur*, d'*ergo* (décision 15) et d'*itaque* (décision 38) des `CCONJ` `cc`, « comme CIRCSE ». La présente fiche en fait des connecteurs `discourse` (PAR-2). Pinkster les range parmi les connecteurs, non parmi les coordonnants (§ 24.43–24.45). Ils sont postposés (test 1). CIRCSE n'en a que dix, partagés à égalité. Tous les autres treebanks emploient `discourse` (ITTB : 3 304 *igitur* sur 3 384).

**Écarts validés** (12 décembre 2026). La norme ne nomme ni *ergo* `ADV`, ni *quippe*, ni *uero*, ni *ceterum*. Mais la chaîne d'adnotationes et tous les treebanks font de ces quatre mots des `ADV`. Les changements :

- *ergo* et *quippe* deviennent `PART` (PAR-2). Le premier va contre tous les treebanks (*ergo* `ADV` : ITTB 1 053, PROIEL 419, UDante 157). Le second va contre ITTB, PROIEL, Perseus et UDante. La raison est la démonstration de Pinkster (1972, ch. 10 ; § 24.39, § 24.45).
- *uero* est `PART` comme connecteur, `ADV` comme adverbe (PAR-2). Les treebanks le mettent en `ADV` dans tous les cas.
- *ceterum* « mais » devient `CCONJ` `cc` (PAR-1). Les treebanks le mettent en `ADV` `advmod` (CIRCSE 7, Perseus 6, ITTB 1).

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
