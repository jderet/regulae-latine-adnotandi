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
    | *domi*, *domum*, *domo* | *domus* (nom, `NOUN`, [LT-1](../phaenomena/loca-tempora.md#regle)) | *ruri*, *rus* | *rus* |

    Si le mot n'est pas `ADV` mais le nom ou l'adjectif lui-même (*tantum argenti* : `DET`), il prend le lemme de l'adjectif (*tantus*). C'est toujours le cas de l'ablatif de mesure *multo*, *paulo*, *tanto*, *quanto* (*multo maior*, *paulo ante* : lemmes *multus*, *paulus*, *tantus*, *quantus* ; [CMP-6](../phaenomena/comparatio.md#regle)), malgré les entrées d'adverbe du Vocabularium.

    **LA-4. Degrés des adverbes.** Le comparatif et le superlatif d'un adverbe ont le lemme de l'adverbe au positif ([LEM-4](../phaenomena/lemmata.md#regle)). Pinkster (1972, p. 70) rattache plutôt *prudentissime* au superlatif *prudentissimus*. La norme suit UD, qui fait du degré une flexion (`Degree`), comme pour l'adjectif (voir [LD-2](subordinata.md#4-regles)). Liste fermée :

    | Formes | Lemme | Formes | Lemme |
    |---|---|---|---|
    | *magis*, *maxime* | *magnopere* | *melius*, *optime* | *bene* |
    | *peius*, *pessime* | *male* | *minus*, *minime* | *parum* |
    | *plus*, *plurimum* | *multum* | *diutius*, *diutissime* | *diu* |
    | *saepius*, *saepissime* | *saepe* | *amplius*, *amplissime* | *ample* |
    | *citius*, *citissime* | *cito* | *facilius*, *facillime* | *facile* |
    | *longius*, *longissime* | *longe* | *propius*, *proxime* | *prope* |
    | *ulterius* | *ultra* | *superius* | *supra* |
    | *inferius* | *infra* | *exterius* | *extra* |
    | *interius*, *intime* | *intra* | *posterius* | *post* |
    | *secius*, *setius* | *secus* | *nequius*, *nequissime* | *nequiter* |

    Gardent leur propre lemme, faute de positif : *potius* (*potissimum*), *prius*, *primum*, *primo*, *ocius* (*ocissime*), *postremo*. Un degré régulier (*fortius*, *fortissime*, *celerius*) a le lemme de l'adverbe au positif (*fortiter*, *celeriter*), trouvé par le `rattache_a` du Vocabularium ; à défaut, par la règle *-ius*, *-issime* ⇒ adverbe en *-e* ou *-ter* du même adjectif.

    **LA-5. Adverbe ou préposition.** *ante*, *post*, *circa*, *circum*, *contra*, *extra*, *infra*, *intra*, *juxta*, *prope*, *propter*, *supra*, *ultra*, *coram*, *clam*, *palam* ont un seul lemme, quel que soit l'emploi ([PRE-4](../phaenomena/praepositiones.md#regle)).

    **LA-6. Adverbes interrogatifs et relatifs.** *cur*, *quare* (un mot, lemme *quare*), *quamobrem*, *quemadmodum*, *quomodo*, *ubi*, *unde*, *quo*, *qua*, *quando*, *quotiens*, *quam* : chacun son lemme. *quare* n'est jamais lemmatisé *qua* (PROIEL : *qua* ⇒ *quare*, erreur).

    **LA-7. Adverbes de négation et d'affirmation.** *non*, *haud*, *ne* (adverbe, [NEG-3](../phaenomena/negatio.md#regle) ; tous trois `PART` par [NEG-1](../phaenomena/negatio.md#regle)), *nequaquam*, *neutiquam*, *minime* (⇒ *parum*, LA-4), *immo*, *etiam*, *sane*, *nae* « certes » (⇒ *ne*, LI-3) et *quidem* (tous deux `PART`, [PAR-2](../phaenomena/particulae.md#regle)).

## Par rapport aux treebanks

| Forme | CIRCSE | Perseus | PROIEL | ITTB | LLCT | UDante | Norme |
|---|---|---|---|---|---|---|---|
| *maxime* | *magis* | *magnus* | *magis* | *magne* | — | *magis* | *magnopere* |
| *minus* | *parum* | *parvus* | *parum* | *parue* | *minus* | *parum* | *parum* |
| *amplius* | *ample* | *ample* | *ample* | *ample* | *amplius* | *ample* | *ample* |
| *tantum* (ADV) | *tantum* | *tantus* | *tantum* | *tantum* | *tantum* | *tantum* | *tantum* |
| *similiter* | — | *similis* | *similiter* | *similiter* | *similiter* | *similiter* | *similiter* |
| *superius* (ADV) | — | — | *superus* | *supra* | *superius* | *supra* | *supra* |
| *potius* | *potius* | *potis* | *potius* | *pote* | — | *potius* | *potius* |
