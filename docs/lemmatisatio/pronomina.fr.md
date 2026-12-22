# Pronoms et déterminants

Le lemme des pronoms et des déterminants est fixé par des listes fermées (LX-2). Ce sont eux qui ont le plus de désaccords dans UD.

## Règles

!!! abstract "Norme"
    **LP-1. Forme de citation.** Un pronom ou un déterminant fléchi a pour lemme le masculin nominatif singulier, sauf dans les listes qui suivent.

    **LP-2. Pronoms personnels et réfléchi.**

    | Formes | Lemme |
    |---|---|
    | *ego*, *mei*, *mihi*, *mi*, *me*, *med*, *egomet*, *memet* | *ego* |
    | *nos*, *nostri*, *nostrum*, *nobis*, *nosmet* | *nos* |
    | *tu*, *tui*, *tibi*, *te*, *ted*, *tute*, *tutemet*, *temet* | *tu* |
    | *vos*, *vestri*, *vestrum*, *vobis*, *voster* (archaïque, possessif : *vester*) | *vos* |
    | *sui*, *sibi*, *se*, *sese*, *semet*, *sed* (archaïque) | *sui* |

    *nos* et *vos* sont des lemmes distincts de *ego* et *tu* : le Vocabularium leur donne une entrée (le Lewis & Short a un article *nos*, et définit *vos* dans l'article *tu*, ce qui en fait un lemme par [LD-1](subordinata.md#4-regles)), et [DET-2](../phaenomena/determinans.md#regle) les cite comme pronoms. Les particules *-met*, *-te*, *-pte* ne sont pas découpées ; elles ne changent pas le lemme. *mecum*, *tecum*, *secum*, *nobiscum*, *vobiscum*, *quocum*, *quibuscum* sont découpés en deux mots ([SEG-2](segmentatio.md)) : *me* + *cum*.

    **LP-3. Possessifs.** Tous sont `DET` ([DET-1](../phaenomena/determinans.md#regle)). *meus* (aussi *mi* vocatif), *tuus*, *suus*, *noster*, *vester* (*voster*), *cuius, a, um* adjectif possessif archaïque ⇒ *cujus* 1 s'il est interrogatif (*cuium pecus ?* « à qui ce troupeau ? »), *cujus* 2 s'il est relatif ; *cuius* génitif de *qui* ou *quis* ⇒ *qui* ou *quis* (LP-5). *nostri* génitif du pronom (« de nous ») ⇒ *nos* ; *nostri* nominatif pluriel de l'adjectif ⇒ *noster*. Un possessif seul (*sui* « les siens ») garde *suus* ([POS-4](../phaenomena/possessiuus.md#regle)).

    **LP-4. Démonstratifs, anaphoriques, identité.** *hic* (*hice*, *haec*, *hoc*, *huiusce*), *iste*, *ille* (*olle*), *is*, *idem*, *ipse* (*ipsus*, *ipsissimus*), *talis*, *tantus*, *tot* (indéclinable : lemme *tot*), *totidem*. Les formes à particule *-ce*, *-c*, *-met* gardent le lemme du démonstratif : *huiusce* ⇒ *hic*, *istic*, *istaec*, *istuc* ⇒ *iste*, *illic*, *illaec*, *illuc* pronoms ⇒ *ille* (Pinkster appelle *istuc* un déterminant, I, § 3.4 ; les adverbes *istic*, *illic* « là » gardent leur lemme), *eccum*, *eccam*, *eccillum* ⇒ *ecce* (un mot ; le Vocabularium en fait des formes d'*ecce*). Les composés scolastiques écrits en un mot (*egoipse*, *seipsum*, *nosmetipsi*) sont découpés (SEG-5) : *seipsum* ⇒ *sui* + *ipse*.

    **LP-5. Interrogatif, indéfinis en *qu-*, relatif : un mot, un lemme.** Le lemme est celui du mot, et non de l'emploi ni de la forme ([DET-3](../phaenomena/determinans.md#regle)). La catégorie, elle, suit l'emploi : `PRON` seul, `DET` accordé à un nom.

    | Mot | Lemme | `PRON` (seul) | `DET` (avec un nom) |
    |---|---|---|---|
    | relatif | *qui* | *qui venit*, *quod dixi* | *quae res*, *quo die* |
    | interrogatif | *quis* | *quis venit?*, *quid vis?*, *qui vocat?*, *qui sunt?* | *quis homo?*, *qui vir?*, *quod facinus?*, *quae mater?* |
    | indéfini après *si*, *nisi*, *ne*, *num* | *quis* | *si quis*, *ne quid* | *si qua res*, *ne quis tumultus* |
    | indéfini « quelque, quelqu'un » | *aliquis* | *aliquis*, *aliquid* | *aliqua res*, *aliquod tempus* |
    | « quelqu'un » | *quisquam*, *quispiam* | *quisquam*, *quispiam* | *quisquam* (*cuiquam homini*), *quispiam* (*quodpiam*) |
    | « chacun » | *quisque* | *quisque* | *quisque* (*unusquisque* ⇒ *unusquisque*) |
    | « un certain » | *quidam* | *quidam* | *quidam* |
    | « quiconque » | *quisquis* | *quisquis* | *quisquis* (*quoquo modo*) |
    | « quiconque » | *quicumque* | — (`DET` même seul, [DET-1](../phaenomena/determinans.md#regle)) | *quicumque* |
    | « qui donc ? » | *quisnam* (*quinam*) | *quisnam* | *quisnam* |
    | « personne » | *nemo* | *nemo* | *nemo* (*nemo homo*) |
    | « n'importe lequel » | *quivis*, *quilibet* | *quivis*, *quilibet* | *quivis*, *quilibet* |
    | « lequel des deux » | *uter* | — (`DET` même seul, [DET-1](../phaenomena/determinans.md#regle)) | *uter* |

    Les formes communes (*quae*, *quod*, *quo*, *cui*, *quem*…) prennent le lemme du mot : *quis* si elles posent une question ou forment l'indéfini après *si*, *qui* si elles sont relatives. Le trait `PronType` (`Int`, `Ind`, `Rel`) note ce choix. *quid* adverbe « pourquoi » (`ADV`) ⇒ *quis*. *qui* adverbe « comment » (`ADV`, *qui fit ut*) ⇒ *qui* 2. *quod* conjonction (`SCONJ`) et *quod* connecteur (`PART`, *quod si*, [FIX-4](../phaenomena/fixed.md#regle)) ⇒ *quod* 1 (entrée de conjonction). *quo*, *qua*, *quam* adverbes ou conjonctions ont leur propre entrée (LI-3).

    *Fondements.* Pinkster (I, § 3.8) range *quis* et *qui* (*vir*) sous les mêmes pronoms interrogatifs. Il les présente, avec *quid* / *quod* (*facinus*), comme les seules formes qui distinguent l'emploi autonome de l'emploi déterminatif d'un même mot, et il présente de même *aliquis* / *aliqui*. Le choix entre *quis* et *qui* au nominatif masculin est d'ailleurs « en pratique mal distingué » (§ 11.28 : *quis orator* ; § 11.160 : *qui vocat?*). Un lemme par forme dépendrait de cette alternance, un lemme par emploi couperait le mot en deux et le confondrait avec le relatif, que Pinkster traite à part (§ 3.8, ch. 18). Le LASLA, lemmatisé d'après le Forcellini, fait ce choix : *aliqua*, *aliquod* ⇒ *aliquis* (614 occurrences), *qui*, *quae*, *quod* interrogatifs ou indéfinis ⇒ *quis* (2 043), relatifs ⇒ *qui*. C'est aussi la décision d'adnotationes-latinae (« *quid*, *quis* interrogatifs → *quis* ; relatif → *qui* ») et l'usage de CIRCSE.

    **LP-6. Formes archaïques et tardives.** *quoi*, *quoius* (= *cui*, *cuius*) et *queis*, *quis* (dat./abl. pl.) ⇒ *qui* s'ils sont relatifs, *quis* s'ils sont interrogatifs ou indéfinis (LP-5) ; *quoiquoi* ⇒ *quisquis* ; *quicquid*, *quidquid* ⇒ *quisquis* ; *quicquam*, *quidquam* ⇒ *quisquam* ; *hisce*, *hice* ⇒ *hic* ; *eapse* ⇒ *ipse* (*ea* + *pse*) ; *ollus* ⇒ *ille*.

    **LP-7. Quantifieurs.** *omnis*, *cunctus*, *totus*, *universus*, *multus*, *paucus*, *nullus*, *ceterus* (*ceteri* ⇒ *ceterus*), *reliquus*, *alius*, *alter*, *uterque*, *ambo* ⇒ lemme du Vocabularium au masculin singulier, ou au pluriel s'il est publié au pluriel (*ambo* 1 est un lemme). Il en va de même des autres quantitatifs de [DET-1](../phaenomena/determinans.md#regle) : *aliquantus*, *tantulus*, *quantulus*, *quantuluscumque*, *tantusdem*, *quantuslibet*, *quantusvis*, *quotus*, *quotuscumque*. *ejusmodi*, *hujusmodi* (aussi *hujuscemodi* : le *-ce* ne change pas le lemme, LP-4), *istiusmodi*, *illiusmodi*, *cujusmodi*, *cuicuimodi* écrits en un mot sont des lemmes, `DET` ; écrits en deux mots (*eius modi*), chaque mot a le sien (*is* + *modus*).

    **LP-8. Négatifs.** *nemo*, *neminis*, *nemini*, *neminem* ⇒ *nemo* ; *nullius*, *nullo*, qui servent de génitif et d'ablatif à *nemo*, ⇒ *nullus*. *nihil* et *nil* (indéclinables) ⇒ *nihil* ; *nihilum*, *nihili*, *nihilo* (*nihilo minus*, *nihili facere*) ⇒ *nihilum*, entrée distincte. *nullus*, *neuter* : leur propre lemme.

## Par rapport aux treebanks

| Forme | CIRCSE | Perseus | PROIEL | ITTB | LLCT | UDante | Norme |
|---|---|---|---|---|---|---|---|
| *se* | *sui* | *sui* | *se* | *sui* | *sui* | *sui* | *sui* |
| *nos* | *nos* | *nos* | *nos* | *nos* | *nos* | *ego* | *nos* |
| *vobis* | *uos* | *tu* | *vos* | *uos* | *uos* | *tu* | *vos* |
| *aliqua* (DET) | — | *aliqui* | *aliquis* | *aliqui* | *aliqui* | *aliqui* | *aliquis* |
| *qui* (DET) | — | — | *quis* | — | *qui* | — | *qui* (relatif), *quis* (interrogatif) |
| *cui* (PRON) | *quis* | *qui* | *qui* | *qui* | *qui* | *qui* | *qui* (relatif), *quis* (interrogatif) |
