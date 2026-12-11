# Segmentation

Le lemme se donne par mot syntaxique, après la tokenisation. Ce chapitre dit comment découper, et quel lemme reçoit chaque partie.

## Règles

!!! abstract "Norme"
    **LT-1. Enclitiques.** *-que*, *-ve*, *-ne* (interrogatif), *-ce* démonstratif non lexicalisé sont des mots à part, dans un mot multi-tokens ([CO-3](../phaenomena/coordinatio.md#regle), [INT-2](../phaenomena/interrogatio.md#regle)) : lemmes *que*, *ve*, *ne*. Ne sont pas découpés les mots où la finale fait partie du lemme : *itaque*, *namque*, *atque*, *neque*, *quoque*, *quisque*, *uterque*, *ubique*, *undique*, *plerique*, *denique*, *utique*, *quinque*, *usque*, *absque*, *cumque* ; *-ne* de *sine*, *bene*, *pone*, *paene*, *nonne*, *utrumne*, *necne* ; *-ve* de *sive*, *neve*. Le critère : si la forme sans la finale n'est pas un mot du contexte (*ita*, *nam*, *qui*…) employé avec la coordination ou l'interrogation, on ne découpe pas. *itaque* « et ainsi » reste un mot (décision 38, `ItaQue=Yes`).

    **LT-2. Préposition postposée.** *mecum*, *tecum*, *secum*, *nobiscum*, *vobiscum*, *quocum*, *quacum*, *quibuscum* : deux mots, *ego* / *tu* / *sui* / *nos* / *vos* / *qui* + *cum*. *quamobrem*, *quapropter*, *quemadmodum*, *quare*, *quomodo*, *postmodum*, *interea*, *praeterea*, *postea*, *antea* ne sont pas découpés : ils ont une entrée propre.

    **LT-3. Prodélision et aphérèse.** *certumst*, *dictust*, *opust*, *meliust*, *necessest* : deux mots, le second de lemme *sum* (*st*, *s*) (décision 52). *'st* séparé : *sum*.

    **LT-4. Crase et formes contractées.** *nostin* (*nostine*) ⇒ *nosco* + *ne* ; *satin* ⇒ *satis* + *ne* ; *viden* ⇒ *video* + *ne* ; *ain* ⇒ *aio* + *ne* ; *sis* « si tu veux » (= *si vis*) et *sodes* ne sont pas découpés : `ADV`, lemme *sis* (*si* + *vis* figé) et *sodes* ([MOD-2](../phaenomena/modus.md#regle)). *ilicet*, *scilicet*, *videlicet* : un mot, entrée propre.

    **LT-5. Composés soudés par l'édition.** Une soudure qui n'est pas un mot du Vocabularium est découpée, et chaque partie a son lemme : *egoipse* ⇒ *ego* + *ipse* ; *seipsum* ⇒ *se* + *ipse* ; *nosmetipsi* ⇒ *nos* + *ipse* ; *inquantum* ⇒ *in* + *quantum* ; *idest* ⇒ *id* + *est*. Un composé que le Vocabularium a (*quamquam*, *etiamsi*, *quantumvis*, *nihilominus*, *respublica* ⇒ voir LT-7) reste un mot.

    **LT-6. Mots séparés par l'édition et tmèse.** Un mot que l'édition coupe à tort (*con tra*) a le lemme du mot entier sur la première partie, selon UD. Une tmèse (*per mihi gratum*, *inque ligatus*, *quae me cumque vocant*) : chaque partie garde son propre lemme (*per* = *per* préfixe-adverbe ⇒ *per*), on ne reconstruit pas le composé.

    **LT-7. *res publica*, *jus jurandum*.** Écrits en deux mots, deux lemmes (*res* + *publicus*, *jus* + *juro*). Écrits en un mot (*respublica*, *jusjurandum*) : un mot, lemme *respublica* (entrée du Vocabularium) ; *jusjurandum* ⇒ vedette du Vocabularium, sinon découpé.
