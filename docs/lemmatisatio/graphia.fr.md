# Graphie

Le lemme a toujours la graphie du Vocabularium (LX-3). Ce chapitre dit comment reconnaître, sous une graphie du texte, le lemme du Vocabularium. Les 35 530 renvois du Vocabularium sont listés dans [Graphies et formes de renvoi](lexicon/graphiae.md). Les règles qui suivent servent quand une graphie n'y figure pas.

## Règles

!!! abstract "Norme"
    **LG-1. Ordre.** Pour une graphie du texte qui n'est ni un lemme ni une vedette :

    1. on la cherche parmi les renvois du Vocabularium ;
    2. sinon, on applique les équivalences LG-2 à LG-9, une par une puis combinées, jusqu'à trouver un lemme ou une vedette ;
    3. si plusieurs lemmes conviennent, on garde celui qui demande le moins d'équivalences, puis LX-5 ;
    4. si aucun ne convient, LX-8.

    **LG-2. u/v, i/j.** *u* et *v*, *i* et *j* sont équivalents. Le lemme prend le *v* et le *j* du Vocabularium (*uenio* ⇒ *venio*, *iam* ⇒ *jam*, *iuuenis* ⇒ *juvenis*, *uoluo* ⇒ *volvo*). Deux lemmes que seuls u/v ou i/j distinguent n'existent pas dans le Vocabularium (décision 97).

    **LG-3. Préfixes.** Assimilé et non assimilé sont équivalents : *ad-* / *ac-*, *af-*, *ag-*, *al-*, *an-*, *ap-*, *ar-*, *as-*, *at-* ; *con-* / *col-*, *com-*, *cor-*, *co-* ; *in-* / *il-*, *im-*, *ir-* ; *ob-* / *oc-*, *of-*, *op-* ; *sub-* / *suc-*, *suf-*, *sug-*, *sup-*, *sur-* ; *ex-* / *ef-*, *e-* ; *dis-* / *dif-*, *di-* ; *ab-* / *au-*, *as-*. Le lemme est la vedette de référence du Lewis & Short (décision 5) : *adficio* ⇒ *afficio*, *conloco* ⇒ *colloco*, *inlustris* ⇒ *illustris*, *adsum* reste *adsum*.

    **LG-4. *exs-* / *ex-*.** *exsisto* / *existo*, *exspecto* / *expecto*, *exsul* / *exul*, *exsilium* / *exilium*, *exsequor* / *exequor*, *exstinguo* / *extinguo* : vedette du Vocabularium (*exsisto*, *exspecto*…).

    **LG-5. Voyelles.**

    - *ae* / *e* / *ę* / *æ* et *oe* / *e* / *œ* (graphie médiévale : *celum*, *pena*, *que* pour *quae*) : *celum* ⇒ *caelum*, *pena* ⇒ *poena*, *ecclesie* ⇒ *ecclesia* ;
    - *e* / *i* (*intellego* / *intelligo*, *neglego* / *negligo*) : vedette du Vocabularium (*intellego*, *neglego*) ;
    - *u* / *i* au superlatif et dans les dérivés (*maxumus*, *optumus*, *lubet*, *monumentum* / *monimentum*) : forme en *i* si c'est la vedette (*libet*), sinon la vedette ;
    - *o* / *u* archaïque après *u*, *v* (*volt*, *vostro*, *servos*, *quom*) : forme classique ;
    - *ei* / *i* et *ou* / *u* archaïques (*ceivis*, *iouxmenta*) : forme classique ;
    - *y* / *i* (*sylva* / *silva*, *lacrima* / *lacryma*, *ymago*) : vedette.

    **LG-6. Consonnes.**

    - simple / double (*littera* / *litera*, *cottidie* / *cotidie*, *Iuppiter* / *Iupiter*, *querella* / *querela*, *mercennarius* / *mercenarius*) ;
    - *ti* / *ci* devant voyelle (*gratia* / *gracia*, *nuntius* / *nuncius*, *condicio* / *conditio* : ici les deux sont des mots distincts selon le Vocabularium) ;
    - *h* présent ou absent (*humerus* / *umerus*, *hiems* / *hyems*, *michi* / *mihi*, *nichil* / *nihil*, *Hierusalem*) ;
    - *ph* / *f*, *th* / *t*, *ch* / *c* (*Fenix* / *Phoenix*, *triumfus*) ;
    - *mn* / *mpn* (*dampnum* / *damnum*, *sollempnis* / *sollemnis*) ;
    - *x* / *xs* / *cs* ; *qu* / *c* (*quotidie* / *cottidie*, *loquutus* / *locutus*) ; *-nct-* / *-nt-* ;
    - *-iens* / *-ies* des adverbes multiplicatifs et corrélatifs (*deciens* / *decies*, *toties* / *totiens*, *quoties* / *quotiens*) : vedette du Vocabularium ([LN-4](numeralia.md)).

    Toutes ces équivalences sont des graphies du **même** mot : elles ne changent jamais le lemme choisi.

    **LG-7. Graphies médiévales systématiques.** Les équivalences de `graphie-medievale.txt` d'adnotationes-latinae s'appliquent : *-cio* / *-tio*, *e* / *ae*, *ch* / *h* (*michi*), *mpn* / *mn*, *y* / *i*, *-ff-* / *-f-*. Elles ne servent qu'à reconnaître le lemme, jamais à l'écrire.

    **LG-8. Casse et diacritiques.** Majuscules, quantités, trémas et accents de l'édition sont ignorés pour la recherche. La casse du lemme suit LX-3.

    **LG-9. Fautes du texte.** Une faute évidente de l'édition (*mitarentur*) prend le lemme du mot juste, `Typo=Yes` sur la forme, et la forme juste en MISC (`CorrectForm=`), selon UD. Des mots collés par erreur ne sont pas une faute de forme : ils sont séparés en tokens ([SEG-8](segmentatio.md#regles)).

    **LG-10. Graphies qui sont des mots distincts.** Deux graphies proches que le Vocabularium traite comme deux lemmes restent deux lemmes, même si une équivalence LG-2 à LG-6 les rapprocherait : *condicio* « condition » ≠ *conditio* « fondation », *ora* ≠ *hora*, *ostium* ≠ *hostium* (de *hostis*), *os, oris* ≠ *os, ossis*, *aes* ≠ *es*. L'équivalence ne s'applique que si le résultat est un lemme et que la forme du texte n'est pas déjà une forme d'un autre lemme (LH).
