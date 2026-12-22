# Lemmes et traits morphologiques

Deux treebanks peuvent avoir le même arbre et des colonnes LEMMA et FEATS différentes. Les écarts relevés :

- *se* → *sui* ou *se* ;
- *ac* → *ac* ou *atque* ;
- *maxime* → *magis*, *magne* ou *magnus* ;
- *uenio* ou *venio* ;
- déponents en `Voice=Act` ou `Pass` ;
- `Tense` présent ou absent aux participes.

La présente fiche fixe le lemme et le jeu de traits. Les règles de lemme sont détaillées, mot par mot et avec le lexique de référence, dans la [norme de lemmatisation](../lemmatisatio/index.md). Elle reprend les conventions de la norme adnotationes-latinae, qui renvoie au Lewis & Short, et le jeu de traits harmonisé que partagent CIRCSE, ITTB, LLCT et UDante.

## Règle

!!! abstract "Norme"
    **LEM-1.** Référence. Le lemme est la graphie d'une entrée du Vocabularium d'adnotationes-latinae ([LX-1](../lemmatisatio/principia.md)), qui réunit les vedettes du Lewis & Short, puis du Gaffiot et du Georges. Il est sans quantités, en minuscules sauf pour les noms propres, avec *v* et *j* consonantiques comme le Lewis & Short (*venio*, *jam*). La colonne MISC donne l'identifiant de l'entrée (`Lemme=`), l'article du Lewis & Short (`LS=`) ou à défaut du Gaffiot (`Gaffiot=`), et le lemme de la *Lemma Bank* LiLa (`LiLa=`). Un mot absent du Vocabularium suit [LX-8](../lemmatisatio/principia.md).

    **LEM-2.** Verbes :

    - lemme à la première personne du singulier de l'indicatif présent, à l'actif (*dico*) ou à la forme passive pour les déponents (*sequor*) ; un impersonnel sans emploi personnel courant a pour lemme la troisième personne (*oportet*, *licet*, *pudet*, liste fermée de [LV-1](../lemmatisatio/verba.md)), les autres la première (*pluo*, *accido*) ;
    - toutes les formes d'« être » ont pour lemme *sum*, y compris *st* détaché de *certumst* ;
    - *possum*, *fio*, *nolo* et *malo* ont leur propre lemme ; *videor* « sembler » aussi (norme adnotationes-latinae ; Pinkster en fait un verbe copulatif et un quasi-auxiliaire, I, § 4.97–4.98), mais « être vu », vrai passif, est *video* ;
    - participes, gérondifs, adjectifs verbaux et supins ont le lemme du verbe, sauf les participes lexicalisés ([PTC-5](participium.md#regle)).

    **LEM-3.** Noms :

    - lemme au nominatif singulier, au pluriel pour les *pluralia tantum* (*arma*, *castra*, *tenebrae*) ;
    - les peuples prennent le singulier (*Germanus*, non *Germani* ; *Quiris*, non *Quirites* ; [LS-4](../lemmatisatio/substantiua.md)) ;
    - un nom propre garde le nominatif de sa propre déclinaison, grecque comprise (*Dido*, *Giton*) ; un nom de femme est son propre lemme (*Iulia*, non *Iulius*) ;
    - un adjectif substantivé suit [SUB-1](substantiuum.md#regle).

    **LEM-4.** Adjectifs, pronoms et déterminants :

    - lemme au masculin nominatif singulier ;
    - le comparatif et le superlatif ont le lemme du positif s'il existe : *maior*, *maximus* → *magnus* ; *melior*, *optimus* → *bonus* ; *summus*, *superior* → *superus* ; *extremus* → *exter* ; *infimus*, *imus* → *inferus* ; *plurimus* → *multus* ; sans positif adjectif, le comparatif est le lemme : *propior*, *proximus* → *propior* ; *interior*, *intimus* → *interior* ; *prior*, *primus*, *ulterior* et *ultimus* gardent leur lemme ([LJ-3](../lemmatisatio/adiectiua.md)) ;
    - de même pour les adverbes : *magis*, *maxime* → *magis* ; *melius*, *optime* → *bene* ; *minus*, *minime* → *parum* ; *diutius* → *diu* ;
    - les adverbes dérivés gardent leur lemme (*fortiter*, *valde*).

    **LEM-5.** Lemmes normalisés :

    - *se*, *sibi*, *sese* → *sui* ;
    - *ac* → *atque* ; *nec* → *neque* ;
    - *e* → *ex* ; *a*, *abs* → *ab* ;
    - *nil* → *nihil* ;
    - *quis*, *quid* interrogatifs → *quis* ; le relatif → *qui* ;
    - graphies archaïques ou tardives → lemme classique (*voltis* → *volo*, *quoi* → *qui* relatif, *quis* interrogatif, *quom* → *cum*, *seo* → *sive*).

    **LEM-6.** Découpage et formes spéciales :

    - les enclitiques sont des mots à part, chacun avec son lemme (*que*, *ne*, *ve*, *cum* de *mecum*) ;
    - la prodélision est découpée (*certumst* → *certum* + *st*) ;
    - les abréviations prennent le lemme du mot complet ([NP-5](nomina.md#regle)) ;
    - un chiffre romain a sa forme pour lemme ([NUM-5](numeri.md#regle)) ;
    - un mot en écriture grecque a sa forme pour lemme et est `X` avec `Foreign=Yes`. Le premier mot d'un groupe grec prend la fonction du groupe, et les suivants en dépendent en `flat`.

    **LEM-7.** Traits (FEATS). On n'emploie que les traits suivants, avec ces valeurs :

    - `NOUN`, `PROPN` : `Case` (Nom, Gen, Dat, Acc, Abl, Voc, Loc), `Gender` (Masc, Fem, Neut), `Number` (Sing, Plur) ;
    - `ADJ` : en plus, `Degree` (Pos, Cmp, Sup) et, pour les nombres, `NumType` ([NUM-4](numeri.md#regle), [NUM-6](numeri.md#regle)) ;
    - `DET`, `PRON` : `Case`, `Gender`, `Number` et `PronType` (Prs, Dem, Rel, Int, Ind, Tot, Neg, Emp pour *ipse*). On ajoute `Degree` aux quantifiants qui ont un degré (*plures*, *plurimi*, lemme *multus*), `Person` aux pronoms personnels, `Poss=Yes` aux possessifs, et `Reflex=Yes` à *sui* et à *suus* ;
    - `VERB`, `AUX` : `VerbForm` (Fin, Inf, Part, Ger, Gdv, Sup) ;
        - aux formes personnelles, `Mood` (Ind, Sub, Imp), `Tense`, `Aspect`, `Voice` (Act, Pass), `Person` et `Number` ;
        - aux participes et infinitifs, `Aspect` et `Voice` sans `Tense`, et en plus `Case`, `Gender` et `Number` pour les participes ;
        - à l'adjectif verbal, les traits du participe (`Aspect=Prosp`) ; au gérondif et au supin, `Case` (et `Voice`, [LEM-9](#regle)) ;
    - `ADP` : `AdpType` (Prep, Post) ([PRE-1](praepositiones.md#regle), [PRE-2](praepositiones.md#regle)) ;
    - `ADV` : `Degree` quand il y a degré, `NumType=Mult` ([NUM-6](numeri.md#regle)), `PronType=Neg` pour les adverbes négatifs ([NEG-6](negatio.md#regle)) ;
    - tous : `Polarity=Neg` pour les négateurs ([NEG-1](negatio.md#regle)), `Abbr=Yes`, `NumForm=Roman`, `Foreign=Yes`, `Typo=Yes` ([LG-9](../lemmatisatio/graphia.md)).

    Les traits `InflClass`, `Form`, `Variant` (sauf `Variant=Greek`, [LS-9](../lemmatisatio/substantiua.md)), `Compound`, `NameType`, `Proper`, `AdvType`, `PartType` et `ExtPos` ne sont pas employés.

    **LEM-8.** Temps et aspect :

    | Forme | `Tense` | `Aspect` |
    |---|---|---|
    | présent | Pres | Imp |
    | imparfait | Past | Imp |
    | futur | Fut | Imp |
    | parfait | Past | Perf |
    | plus-que-parfait | Pqp | Perf |
    | futur antérieur | Fut | Perf |
    | participe présent, infinitif présent | — | Imp |
    | participe parfait, infinitif parfait | — | Perf |
    | participe futur, infinitif futur *fore*, adjectif verbal | — | Prosp |

    Les formes composées (*amatus est*) portent leurs traits sur chaque mot : le participe a `Aspect=Perf`, et *sum* a le temps de sa forme.

    **LEM-9.** Les déponents ont `Voice=Pass` à toutes les formes de forme passive, et `Voice=Act` à leurs participes présent et futur et à leur gérondif. Cela suit la forme, comme le code `p` de la norme adnotationes-latinae.

**Tests.**

1. Lemme propre ou lemme de base ? On cherche la forme comme entrée du Vocabularium. Un adjectif ou un participe n'a son propre lemme que s'il y a une entrée d'adjectif ou de nom (PTC-5, SUB-1). Un comparatif ou un superlatif n'a son propre lemme que s'il n'y a pas de positif (*prior*, *ultimus*).
2. `Voice` d'un déponent ? On regarde la désinence, non le sens : *-tur*, *-ri*, *-tus est* donnent Pass, et *-ns* ou *-turus* donnent Act.

**Fondements.** Pinkster (I, ch. 3) décrit les classes de mots et leurs catégories flexionnelles : nombre, cas et genre des nominaux (§ 3.2–3.9), catégories du verbe fini (§ 3.12) et formes non finies (§ 3.13–3.21). Il appelle déponents les verbes de forme passive et de sens actif, qui ont pourtant des participes présent et futur actifs (§ 3.12), d'où LEM-9 et le test 2. Le système temporel latin oppose les formes de l'*infectum* et celles du *perfectum* (§ 7.4), que le trait `Aspect` exprime (Imp, Perf), d'où LEM-8.

Les conventions de lemme sont celles de la norme adnotationes-latinae. Le jeu de traits est le jeu harmonisé d'UD Latin (CIRCSE, ITTB, LLCT, UDante), sans les traits propres à quelques treebanks.

**Par rapport à adnotationes-latinae.** La norme fixe les lemmes (LEM-1 à LEM-6) et code la morphologie en étiquettes positionnelles de neuf caractères. La présente fiche reprend ses lemmes et traduit ses étiquettes en traits UD.

**Écarts** (22 décembre 2026) : quelques lemmes publiés par le Vocabularium changent, parce que l'usage des corpus et la régularité des séries les contredisent. Ce sont *magis* (et non *magnopere*), *propior* (et non *propinquus*), *pudet* et *piget* (et non *pudeo*, *pigeo*), *spons* (et non *sponte*), *noctu* (et non *nocte*), les multiplicatifs en *-iens*, et le singulier pour tous les peuples. L'identifiant `Lemme=` reste celui du Vocabularium. Les raisons sont dans les [décisions du 22/12/2026](../lemmatisatio/index.md#decisions-du-22122026).

## En bref

| Norme | *se* | *ac* | *maxime* | graphie | déponent fini | participe |
|---|---|---|---|---|---|---|
| UD Latin (harmonisé) | *sui* | *atque* | — | u/i | Pass | `Aspect` sans `Tense` |
| [CIRCSE](../normes/circse.md) | *sui* | *ac* ou *atque* | *magis* | u/i | Pass | `Aspect` |
| [Perseus](../normes/perseus.md) | *sui* | *atque* | *magnus* | **v/j** | **Act** ou Pass | `Aspect` |
| [PROIEL (UD)](../normes/proiel-ud.md) | ***se*** | *atque* | *magis* | **v/j** | Pass | **`Tense`** |
| [ITTB](../normes/ittb.md) | *sui* | *atque* | ***magne*** | u/i | Pass | `Aspect` |
| [LLCT](../normes/llct.md) | *sui* | ***hic*** ou *atque* | — | u/i | — | `Aspect` |
| [UDante](../normes/udante.md) | *sui* | *atque* | *magis* | u/i | Pass | `Aspect` |
| [adnotationes-latinae](../normes/adnotationes.md) | *sui* | *atque* | *magnopere* (la fiche : *magis*) | v/j (Lewis & Short) | `p` (Pass) | — |

### Points de divergence

- **Réfléchi.** PROIEL lemmatise *se* et *sibi* en *se* (757 et 187 cas). Les autres treebanks emploient *sui*.
- ***ac*, *nec*.** CIRCSE garde *ac* et *nec* comme lemmes dans la moitié des cas, et ITTB *nec* (812 cas). LLCT confond *ac* et *hac* (49 cas lemmatisés *hic*).
- **Degrés des adverbes.** *maxime* a pour lemme *magis* (PROIEL, UDante), *magne* (ITTB) ou *magnus* (Perseus).
- **Graphie.** Perseus et PROIEL écrivent *v* et *j* dans les lemmes, les autres treebanks *u* et *i* seulement.
- **Déponents.** Perseus met 36 formes personnelles de déponents en `Voice=Act`, contre 31 en Pass.
- **Participes.** PROIEL marque `Tense` aux participes et infinitifs, mais pas `Aspect` au futur.

## Fréquences

Trois choses sont comptées :

- le lemme donné à quelques formes (*se*, *sibi*, *ac*, *nec*, *maior*, *maxime*, *magis*, *e*, *nil*…) ;
- la `Voice` des déponents à un mode personnel ;
- les lemmes de verbes, de noms et d'adjectifs qui contiennent *v* ou *j*.

--8<-- "lemmata-frequences.fr.md"

## Exemples

Le mot en couleur est la forme comptée. Les deux derniers exemples montrent *se* lemmatisé *se* dans PROIEL et un déponent en `Voice=Act` dans Perseus.

--8<-- "lemmata-exemples.fr.md"
