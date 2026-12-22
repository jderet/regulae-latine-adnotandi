# Homonymes

Le Vocabularium compte 2 565 groupes d'homonymes : des lemmes de même graphie, que le Vocabularium numérote. Ils ont le même LEMMA et un `Lemme=` différent (décision 45). Ils sont tous listés dans [Homonymes du Vocabularium](lexicon/homonyma.md).

## Règles

!!! abstract "Norme"
    **LH-1. Même lemme, identifiant distinct.** Le LEMMA est la graphie commune, sans numéro ([UD](status-quaestionis.md#11-directives-generales)). Le numéro et l'identifiant vont en MISC (`Lemme=`, `LS=`).

    **LH-2. Catégorie.** On garde d'abord l'homonyme dont la nature convient à la catégorie du mot (LX-5) : *labor* verbe ⇒ *labor* 1, nom ⇒ *labor* 2 ; *cum* préposition / conjonction ; *volo* verbe / *volo* nom (« volontaire »).

    **LH-3. Flexion.** Entre deux homonymes de même catégorie, la forme du texte doit appartenir au paradigme :

    - déclinaison et radical du génitif (décision 106) : *ossa* ⇒ *os*, *ossis* ; *ora* ⇒ *os*, *oris* ; *fronde* ⇒ *frons*, *frondis* ; *fronte* ⇒ *frons*, *frontis* ;
    - genre, quand il est marqué par l'accord ;
    - conjugaison et thème du parfait : *legare* ⇒ *lego* 1 ; *legere* ⇒ *lego* 2 ; *volare* ⇒ *volo* 2 ;
    - quantités, quand l'édition les donne ou que le mètre les impose (*lĕvis* / *lēvis*, *pŏpulus* / *pōpulus*, *mălum* / *mālum*).

    **LH-4. Sens.** Si la flexion ne départage pas, le sens du passage décide :

    | Forme | Homonymes | Critère |
    |---|---|---|
    | *malum*, *mali* | *malum* 1 « pomme », *malum* 2 « mal », *malus* 3 « mât » | sens |
    | *levis* | « léger », « lisse » | sens ; défaut « léger » s'il n'y a pas d'indice de surface |
    | *populus* | « peuple », « peuplier » (f.) | genre de l'accord, puis sens |
    | *liber* | « livre », « libre », *Liber* (Bacchus) | catégorie, majuscule, puis sens |
    | *tempus* | « temps », « tempe » | sens |
    | *est*, *esse* | *sum*, *edo* 1 | sens (LV-7) |
    | *venit* | *venio*, *veneo* | sens (LV-7) |
    | *suis* | *suus*, *sus* « porc », *suo* « coudre » | catégorie, puis sens |
    | *vis* | *vis* « force », *volo* « tu veux » | catégorie |
    | *anus* | « vieille », « anneau » | genre, puis sens |
    | *ius* | « droit », « sauce » | sens |
    | *hostium* | *hostis*, *ostium* | graphie du texte : avec *h* ⇒ *hostis* ; sans *h* ⇒ *ostium* (LG-10) |
    | *maris* | *mare*, *mas* | sens ; défaut *mare* |
    | *generis* | *genus*, *gener* | sens ; *gener* seulement « gendre » |
    | *modo* | *modo* adverbe, *modus* | catégorie (LA-3) |
    | *hic* | *hic* 1 (`DET` dans tous ses emplois, [DET-1](../phaenomena/determinans.md#regle)), *hic* 2 adverbe de lieu | catégorie, lue d'après la syntaxe : adverbe s'il y a un corrélatif de lieu (*illic*, *ibi*, *alibi*), une ponctuation qui sépare *hic* du nom, un nom qui ne peut s'accorder, ou la quantité *hīc* dans l'édition ; défaut DET. Si l'autre lecture reste plausible, arbre alternatif ([AMB-5](../phaenomena/ambiguitas.md#regle)) |

    **LH-5. Gloses.** Le sens se lit dans la colonne `glose_fr` du Vocabularium, qui donne le sens de base de chaque homonyme. Le sens du passage doit correspondre à cette glose ou à un sens dérivé de l'article du dictionnaire auquel l'entrée renvoie (`LS=`).

    **LH-6. Indécidable.** Si le sens reste indécidable après LH-2 à LH-5 (fragment, texte corrompu), on choisit l'homonyme de plus bas numéro (l'ordre du Lewis & Short, puis du Gaffiot et du Georges, tel que le Vocabularium le numérote), et on ajoute `Doute=homonyme`. Le choix reste donc unique ; `Doute=` signale seulement qu'il ne repose pas sur le texte. Quand le contexte permet deux lectures réelles, on n'applique pas LH-6 : la référence suit [GEN-3](../phaenomena/principia.md#regle), et l'autre lecture devient un arbre alternatif ([AMB-7](../phaenomena/ambiguitas.md#regle)).
