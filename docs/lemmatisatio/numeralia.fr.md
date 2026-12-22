# Nombres

## Règles

!!! abstract "Norme"
    **LN-1. Cardinaux.** Un cardinal écrit en lettres a pour lemme sa forme de citation : *unus*, *duo*, *tres*, *quattuor*… *decem*, *viginti*, *centum*, *ducenti*, *mille*. *milia*, *millia* (pluriel, `NUM` : [NUM-2](../phaenomena/numeri.md#regle)) ⇒ *mille* (liste fermée : le Vocabularium n'a que *mille*). *duo*, *duae*, *duorum*, *duum* ⇒ *duo* ; *tres*, *tria* ⇒ *tres* ; *ambo* ⇒ *ambo* 1 (LP-7).

    **LN-2. Ordinaux.** *primus*, *secundus*, *tertius*… chacun son lemme au masculin singulier ([NUM-4](../phaenomena/numeri.md#regle)). *primus* n'est pas rattaché à *prior* (LJ-3).

    **LN-3. Distributifs.** *singuli*, *bini*, *terni*, *quaterni*… : lemme publié par le Vocabularium, au pluriel (LJ-2).

    **LN-4. Adverbes multiplicatifs.** *semel*, *bis*, *ter*, *quater*, puis toujours la finale *-iens* : *quinquiens*, *sexiens*, *deciens*, *viciens*, *centiens*, *milliens* (`ADV`, `NumType=Mult`). Les adverbes tirés de *tot*, *quot* et *aliquot* font de même : *totiens*, *quotiens*, *aliquotiens*. *-ies* et *-iens* sont deux graphies d'un même mot ([LG-6](graphia.md)) : *decies* ⇒ *deciens*, *millies*, *milies* ⇒ *milliens*, *quoties* ⇒ *quotiens*.

    Le Vocabularium n'a qu'une entrée par adverbe, mais il y publie tantôt une graphie, tantôt l'autre (*quinquiens*, *viciens*, *centiens*, mais *decies*, *septies*, *millies*). La norme garde l'identifiant de l'entrée et rend la série régulière. *-iens* est la finale du LASLA et de presque tous les treebanks de textes classiques. *pluries*, *multoties*, *paucies* et *bifaries*, qui ne viennent pas d'un nombre, gardent la graphie du Vocabularium.

    **LN-5. Chiffres.** Un nombre écrit en chiffres romains (*XII*, *III*, *iii*) ou arabes (*12*) a sa forme pour lemme, telle qu'écrite, avec `NumForm=Roman` pour les chiffres romains et la valeur en MISC (`NumValue=12`) (décision 53). Un chiffre romain est `NUM` s'il se lit comme un cardinal, `ADJ` s'il se lit comme un ordinal ([NUM-5](../phaenomena/numeri.md#regle)). On ne le remplace jamais par le nombre en lettres (PROIEL : *III* ⇒ *tres*). Un chiffre romain suivi d'une abréviation ordinale reste un seul mot.

    **LN-6. Composés.** Un nombre composé écrit en plusieurs mots (*viginti quinque*) : chaque mot a son lemme ; écrit en un mot (*duodeviginti*, *undeviginti*), lemme = la vedette du Vocabularium.

    **LN-7. Fractions et nombres nominaux.** *dimidium*, *tertia* « le tiers » (sans *pars* ; *tertia pars* : `ADJ`, [NUM-4](../phaenomena/numeri.md#regle)), *as*, *semis*, *bes*, *triens*, *quadrans* : noms, lemme du Vocabularium.
