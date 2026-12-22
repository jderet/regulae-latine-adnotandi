# Norme adnotationes-latinae

Le projet *adnotationes-latinae* annote automatiquement l'ensemble du corpus latin de Perseus (*canonical-latinLit*, environ 8,5 millions de mots), à l'aide d'un grand modèle de langue guidé par une norme écrite et par des aides (analyse proposée par UDPipe, lemmes admis par [Collatinus](collatinus.md), valences verbales). Sa norme part de [CIRCSE](circse.md), choisie pour être celle d'[EvaLatin 2024](evalatin.md) et la plus détaillée pour le latin classique. Elle s'en écarte sur les points ci-dessous, chaque fois par une décision motivée.

## Ce qui est repris de CIRCSE

- Les catégories : *sum* toujours AUX ; démonstratifs, possessifs et quantifieurs toujours DET, y compris *paucus*, *cunctus*, *reliquus*, *quidam* et *quicumque* (décision 105), que PROIEL met en ADJ ou PRON ; *nam*, *enim*, *autem* PART en `discourse`.
- Les relations : `advcl:abs` pour l'ablatif absolu (le participe tête, le nom `nsubj` ou `nsubj:pass`), `advcl:pred` pour le prédicatif, `obl:arg` pour tout oblique régi (le datif de *parco* comme le destinataire de *do*), `obl:agent` (y compris le datif d'agent, l'ablatif d'une force qui agit et le parent après *natus* : voir [Complément d'agent](../phaenomena/agens.md)), les relatives sans antécédent en `:relcl`, `ccomp:reported` et `parataxis:reporting`.
- La copule : seul *sum* est `cop`. *fio*, *uideor*, *appellor* sont des verbes pleins, et leur attribut est `xcomp`. Dans la périphrase obligative (*delenda est*), *sum* est `aux:pass`.
- La coordination : *-que* est `cc` sur la tête du conjoint qui le porte ; les enclitiques sont des mots multi-tokens.
- L'ellipse : la [proposition sans verbe](../phaenomena/sine-verbo.md) est analysée comme si *sum* était écrit, l'attribut tête, même au datif, au génitif ou adverbe (*hic Suebiae finis* : *hic*) ; dans l'[ellipse du verbe](../phaenomena/ellipsis.md), le reste le plus central est tête et les autres `orphan`, y compris quand le verbe manque dans le premier membre (*raro armis nostris, saepius pecunia iuuantur* : *armis* racine, *iuuantur* `conj`). Ces deux règles, suivies par CIRCSE dans la *Germanie*, ont été écrites dans la norme après un essai sur Tacite.

## Ce qui s'en écarte

| Point | CIRCSE | adnotationes-latinae |
|---|---|---|
| Graphie des lemmes | u, i (*uenio*, *iam*) | v, j consonantiques, comme le Lewis & Short (*venio*, *jam*) ; la chaîne travaille en u/i et ne convertit qu'à la publication |
| Noms propres | minuscule (*cocytus*) | majuscule (*Cocytus*), comme le dictionnaire |
| Peuples | pluriel (*chatti*) ; PROPN chez Sénèque, NOUN chez Tacite | singulier (*Chattus*), avec `LS=` vers l'article du pluriel ; toujours PROPN |
| Référence lexicale | lexique du LASLA | vedettes du Lewis & Short, avec `LS=` (identifiant d'article) et `LiLa=` (lemme de la *Lemma Bank*) en MISC ; `Gaffiot=` pour les mots absents du L&S |
| Participes lexicalisés (*doctus*, *perditus*, *tacitus*) | VERB, lemme du verbe (1 331 participes VERB, 20 ADJ) | ADJ sous leur propre lemme s'ils ont un article dans le Lewis & Short (décision 10) |
| *propior*, *proximus* | lemme *propior* pour les deux | positif *propinquus*, comme les autres degrés (décision 6) |
| Comparatifs, superlatifs | positif | positif aussi (*maior* → *magnus*) ; le Gaffiot nomme en MISC les degrés qui ont une vedette à part |
| Ponctuation | absente | présente (`punct`), règles UD écrites dans la norme |
| Chiffres romains | — | NUM, `NumForm=Roman`, valeur en MISC ; ordinaux (*legio X*) `amod` et `NumType=Ord` (`ADJ` dans la présente norme, [NUM-5](../phaenomena/numeri.md#regle)) |
| Abréviations | — | point collé au mot ; lemme développé (*M.* → *Marcus*), `Abbr=Yes` |
| Lieu figuré | — | `obl`, avec `LocFig=Yes` en MISC (*in animo*) |
| Prodélision | — | *certumst* découpé en *certum* + *st* (lemme *sum*) |

## Les deux conventions de CIRCSE

CIRCSE n'annote pas la *Germanie* de Tacite comme les tragédies de Sénèque (voir [CIRCSE](circse.md#deux-conventions-seneque-et-tacite)). La norme suit partout celle de Sénèque, qui couvre 80 % du treebank :

| Point | Sénèque et adnotationes-latinae | Tacite |
|---|---|---|
| Traits | `AdpType=Prep`, `Degree=Pos` marqué, pas d'`AdvType` | ni `AdpType` ni, le plus souvent, `Degree` ; `AdvType` fréquent |
| Peuples, *Oceanus*, *Penates* | PROPN | NOUN |
| *is, ea, id* | DET, comme les autres démonstratifs (Sénèque n'en a que 4, partagés) | PRON |
| *et* « aussi, même » | ADV | CCONJ |
| *ceterus*, *unus* | ADJ, NUM | DET |

Les scores calculés sur la partie de Tacite comptent donc comme erreurs des écarts de convention : la chaîne ne peut y dépasser 79 % d'accord sur les traits (98 % sur Sénèque).

## Questions ouvertes

Les [règles](../regulae.md) de ce site tranchent chacune de ces questions.

L'évaluation sur les *Catilinaires*, le *Catilina*, des poètes et Pétrone (UD Perseus), puis sur le test de CIRCSE, a fait apparaître des cas que la norme ne tranche pas encore, ou tranche autrement que CIRCSE :

- **nom attribut d'un pronom** (*nos consules perferemus*, *ego video consul*) : `xcomp` dans Perseus, et dans CIRCSE pour des noms après *videor* et *fio* ; `appos` est l'autre lecture ;
- ***iam pridem*, *iam diu*** : chaîne d'adverbes (Perseus) ou expression figée (`fixed`) ;
- **rattachement des adverbes** : au verbe, ou à l'adverbe, la préposition ou le nom qu'ils modifient, comme le fait souvent Perseus ;
- **complétive en *ut* et *ne*** après un verbe de demande, d'ordre ou de crainte : la norme écrit `ccomp`, comme UD et PROIEL ; CIRCSE et Perseus ont `advcl` (voir [Complétive en *ut*](../phaenomena/ut-completiva.md)) ;
- ***videor*** : la norme le nomme parmi les verbes pleins et lui donne son propre lemme ; CIRCSE et Perseus n'ont que *video* ;
- ***igitur*, *ergo*** : CCONJ `cc` dans la norme (décision 15, « comme CIRCSE »), mais CIRCSE n'a que 4 *igitur* et 6 *ergo*, partagés à égalité entre `cc` et `discourse` ; Perseus, ITTB, LLCT et UDante mettent *igitur* en PART `discourse`, PROIEL en ADV `discourse`, et Perseus *ergo* en ADV `discourse` (25 sur 25). *itaque* (décision 38) est dans le même cas ;
- ***domum*, *rus* de direction** : `obl:lmod` pour la norme ; `obj` dans CIRCSE (16 contre 3) comme dans Perseus, ITTB, UDante et le LDT (`OBJ`), `obl:arg` dans PROIEL ; même question pour les noms de villes (*Romam*, *Ephesum*) et pour l'accusatif de durée (*multos annos*), que la norme ne nomme pas (voir [Lieu et temps](../phaenomena/loca-tempora.md)) ;
- **adjectifs substantivés à article de renvoi** (*malum*, *fera*, *bonum*) : NOUN sous le nom pour la norme et pour CIRCSE, ADJ sous l'adjectif pour Perseus et PROIEL (voir [Substantivés](../phaenomena/substantiuum.md)) ;
- **génitif possessif non accordé** (*pater eius*, *patrimonium illius*) : la norme met *is* en DET mais ne dit pas si son génitif est `det` ou `nmod`, et les annotations produites sont partagées (`nmod` 64 % du temps sur un échantillon de Perseus, 45 % sur le CSEL) ; CIRCSE, Perseus, ITTB et UDante ont `nmod`, PROIEL `det` (voir [Génitif possessif](../phaenomena/possessiuus.md)) ;
- **possessif employé seul** (*suos*, *meis* « les siens », « les miens ») : sous *sui*, *mei* dans CIRCSE (15 fois sur 17 dans UD 2.18, mais 2 sur 4 hors du test), sous *suus*, *meus* dans la norme comme dans Perseus et PROIEL ;
- **ablatif sans préposition sous un passif** : `obl:agent` pour une force qui agit, `obl` pour l'instrument ; CIRCSE en fait 106 `obl:agent` et 236 `obl`, et la frontière tient au sens (voir [Complément d'agent](../phaenomena/agens.md)) ;
- **second terme nominal après *quam*** (*melius exilium quam reditus*) : `obl:cmp` pour la norme (décision 33), `advcl:cmp` pour CIRCSE (16 fois sur 18), Perseus, ITTB et UDante ; la norme ne dit pas non plus si, après un comparatif adverbe (*magis*, *potius*), le terme se rattache à l'adverbe (Perseus, ITTB) ou au verbe (CIRCSE, UDante) (voir [Comparaison](../phaenomena/comparatio.md)) ;
- ***unus*** : la norme ne le range ni parmi les DET ni parmi les NUM ; il est `NUM` dans CIRCSE et PROIEL, `DET` dans ITTB, LLCT et UDante ; et le ***qui* adjectif** (*qua de causa*, *quod facinus*) : `PRON` pour la norme, `DET` dans Perseus et LLCT ; la présente norme en fait un `DET` et garde le lemme de la norme, *quis* pour l'interrogatif, *qui* pour le relatif (voir [DET-3](../phaenomena/determinans.md#regle)) ;
- **double accusatif après un verbe d'opinion** (*te felicem puto*) : objet et attribut (`obj` + `xcomp`), comme presque partout dans les treebanks, ou infinitive sans *esse* (`ccomp`), lecture que Pinkster laisse ouverte ; et l'adjectif attribut de l'objet après *reddo*, *praesto*, *habeo*, que CIRCSE met parfois en `advcl:pred` (voir [Attribut de l'objet](../phaenomena/complementum-obiecti.md)).

Sur ces textes, Perseus suit en outre des conventions propres (catégories, traits, `obj` à l'ablatif, participes, relatives), décrites sur la [page de Perseus](perseus.md#conventions-comparees-a-circse).

## Statut

La norme est documentée dans le dépôt du projet. Ses annotations n'étant pas encore publiées, les fiches de ce site ne donnent pas d'exemple pour cette norme. Chaque fiche indique toutefois en quoi elle suit CIRCSE ou s'en écarte.
