# Adverbes

## Règles

!!! abstract "Norme"
    **LA-1. Forme de citation.** Un adverbe est invariable : son lemme est sa forme au positif, dans la graphie du Vocabularium (*cotidie* ⇒ *cottidie*, *quotidie* ⇒ *cottidie*, *setius* ⇒ *secus*).

    **LA-2. Adverbes dérivés.** Un adverbe dérivé d'un adjectif, d'un nom ou d'un pronom a son propre lemme (décision 47, UD ; Pinkster 1972, ch. 5, qui conclut à la dérivation) : *bene*, *male*, *fortiter*, *facile*, *certe*, *vere*, *longe*, *recte*, *sane*, *valde*, *similiter*, *praecipue*, *subito*, *forte*, *statim*, *partim*, *ibi*, *hinc*, *huc*, *inde*, *unde*, *ubi*, *quo*, *qua*, *quomodo*. On ne le rattache jamais à l'adjectif (Perseus : *similiter* ⇒ *similis*, *certe* ⇒ *certus*). Peu importe que le dictionnaire le définisse dans l'article de l'adjectif (*similiter* dans *similis*, *absurde* dans *absurdus*) ou n'en ait aucune entrée : voir [LD-3](subordinata.md#4-regles).

    **LA-3. Cas figés pris comme adverbes.** Un neutre, un ablatif ou un accusatif figé employé comme adverbe (`ADV`) a pour lemme l'entrée d'adverbe du Vocabularium, s'il en a une. Liste fermée des cas fréquents :

    | Forme `ADV` | Lemme | Forme `ADV` | Lemme |
    |---|---|---|---|
    | *tantum* | *tantum* | *quantum* | *quantum* |
    | *multum* | *multum* | *paulum* | *paulum* |
    | *primum* | *primum* | *primo* | *primo* |
    | *postremo* | *postremo* | *modo* | *modo* |
    | *una* | *una* | *aliquantum* | *aliquantum* |
    | *verum*, *vero* | *verum*, *vero* | *facile* | *facile* |
    | *recens* | *recens* 2 (adverbe) | *forte* | *forte* |
    | *mane* | *mane* | *gratis* | *gratis* |
    | *noctu* | *noctu* | *diu* | *diu* |
    | *domi*, *domum*, *domo* | *domus* (nom, `NOUN`, [LT-1](../phaenomena/loca-tempora.md#regle)) | *ruri*, *rus* | *rus* |

    Si le mot n'est pas `ADV` mais le nom ou l'adjectif lui-même (*tantum argenti* : `DET`), il prend le lemme de l'adjectif (*tantus*). C'est toujours le cas de l'ablatif de mesure *multo*, *paulo*, *tanto*, *quanto* (*multo maior*, *paulo ante* : lemmes *multus*, *paulus*, *tantus*, *quantus* ; [CMP-6](../phaenomena/comparatio.md#regle)), malgré les entrées d'adverbe du Vocabularium.

    *noctu* est un adverbe (`ADV` `advmod:tmod`), et *nocte* une forme du nom : *nocte* ⇒ *nox*, `NOUN` `obl:tmod`, seul comme avec une épithète (*nocte*, *media nocte*). Le Vocabularium réunit les deux dans une entrée d'adverbe *nocte* (L046897), que `Lemme=` donne pour *noctu*. Le LASLA (112 occurrences) et PROIEL (9) ont le lemme *noctu*, et tous les treebanks font de *nocte* le nom (le LASLA aussi, 346 fois contre 72).

    **LA-4. Degrés des adverbes.** Le comparatif et le superlatif d'un adverbe ont le lemme de l'adverbe au positif ([LEM-4](../phaenomena/lemmata.md#regle)). Pinkster (1972, p. 70) rattache plutôt *prudentissime* au superlatif *prudentissimus*. La norme suit UD, qui fait du degré une flexion (`Degree`), comme pour l'adjectif (voir [LD-2](subordinata.md#4-regles)). Liste fermée :

    | Formes | Lemme | Formes | Lemme |
    |---|---|---|---|
    | *magis*, *maxime* (sans positif) | *magis* | *melius*, *optime* | *bene* |
    | *peius*, *pessime* | *male* | *minus*, *minime* | *parum* |
    | *plus*, *plurimum* | *multum* | *diutius*, *diutissime* | *diu* |
    | *saepius*, *saepissime* | *saepe* | *amplius*, *amplissime* | *ample* |
    | *citius*, *citissime* | *cito* | *facilius*, *facillime* | *facile* |
    | *longius*, *longissime* | *longe* | *propius*, *proxime* | *prope* |
    | *ulterius* | *ultra* | *superius* | *supra* |
    | *inferius* | *infra* | *exterius* | *extra* |
    | *interius*, *intime* | *intra* | *posterius* | *post* |
    | *secius*, *setius* | *secus* | *nequius*, *nequissime* | *nequiter* |
    | *potius*, *potissimum* (sans positif) | *potius* | *ocius*, *ocissime* (sans positif) | *ocius* |
    | *satius* | *satis* | *prius* (sans positif) | *prius* |

    Comme pour l'adjectif (LJ-3), un comparatif sans positif est le lemme, et son superlatif le suit. *primum*, *primo*, *postremo* et *ultime* sont des lemmes : ils nomment un rang.

    *magis* n'est pas le comparatif de *magnopere*. *magnopere* est la soudure de *magno opere* (Pinkster I, § 2.5) ; il a son propre superlatif, *maximopere* (⇒ *magnopere*), et ses pareils *tantopere* et *quantopere*, qui sont des lemmes comme lui. Le LASLA (2 607 occurrences), CIRCSE, PROIEL et UDante ont *magis* pour lemme de *magis* et de *maxime*.

    Un degré régulier (*fortius*, *fortissime*, *celerius*) a le lemme de l'adverbe au positif (*fortiter*, *celeriter*), trouvé par le `rattache_a` du Vocabularium ; à défaut, par la règle *-ius*, *-issime* ⇒ adverbe en *-e* ou *-ter* du même adjectif.

    **LA-5. Adverbe ou préposition.** *ante*, *post*, *circa*, *circum*, *contra*, *extra*, *infra*, *intra*, *juxta*, *prope*, *propter*, *supra*, *ultra*, *citra*, *coram*, *clam*, *palam* et tous les mots de la liste de [PRE-4](../phaenomena/praepositiones.md#regle) ont un seul lemme, quel que soit l'emploi.

    **LA-6. Adverbes interrogatifs et relatifs.** *cur*, *quare* (un mot, lemme *quare*), *quamobrem*, *quemadmodum*, *quomodo*, *ubi*, *unde*, *quo*, *qua*, *quando*, *quotiens*, *quam* : chacun son lemme. *quare* n'est jamais lemmatisé *qua* (PROIEL : *qua* ⇒ *quare*, erreur).

    **LA-7. Adverbes de négation et d'affirmation.** *non*, *haud*, *ne* (adverbe, [NEG-3](../phaenomena/negatio.md#regle) ; tous trois `PART` par [NEG-1](../phaenomena/negatio.md#regle)), *nequaquam*, *neutiquam*, *minime* (⇒ *parum*, LA-4), *immo*, *etiam*, *sane*, *nae* « certes » (⇒ *ne*, LI-3) et *quidem* (tous deux `PART`, [PAR-2](../phaenomena/particulae.md#regle)).

## Par rapport aux treebanks

| Forme | CIRCSE | Perseus | PROIEL | ITTB | LLCT | UDante | Norme |
|---|---|---|---|---|---|---|---|
| *maxime* | *magis* | *magnus* | *magis* | *magne* | — | *magis* | *magis* |
| *noctu* | — | *nox* | *noctu* | — | *nox* | — | *noctu* |
| *minus* | *parum* | *parvus* | *parum* | *parue* | *minus* | *parum* | *parum* |
| *amplius* | *ample* | *ample* | *ample* | *ample* | *amplius* | *ample* | *ample* |
| *tantum* (ADV) | *tantum* | *tantus* | *tantum* | *tantum* | *tantum* | *tantum* | *tantum* |
| *similiter* | — | *similis* | *similiter* | *similiter* | *similiter* | *similiter* | *similiter* |
| *superius* (ADV) | — | — | *superus* | *supra* | *superius* | *supra* | *supra* |
| *potius* | *potius* | *potis* | *potius* | *pote* | — | *potius* | *potius* |
