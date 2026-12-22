# Segmentation

Le lemme se donne par mot syntaxique, après la tokenisation. Ce chapitre dit comment découper, et quel lemme reçoit chaque partie.

## Règles

!!! abstract "Norme"
    **SEG-1. Enclitiques.** *-que*, *-ve*, *-ne* (interrogatif) sont des mots à part, dans un mot multi-tokens ([CO-3](../phaenomena/coordinatio.md#regle), [INT-2](../phaenomena/interrogatio.md#regle)) : lemmes *que*, *ve*, *ne*. Le *-ce* des démonstratifs (*huiusce*, *hisce*) n'est pas découpé : il fait partie de la forme ([LP-4](pronomina.md)). Ne sont pas découpés les mots où la finale fait partie du lemme : *itaque*, *namque*, *atque*, *neque*, *quoque*, *quisque*, *uterque*, *ubique*, *undique*, *plerique*, *denique*, *utique*, *quinque*, *usque*, *absque*, *cumque* ; *-ne* de *sine*, *bene*, *pone*, *paene*, *nonne*, *utrumne*, *necne* ; *-ve* de *sive*, *neve*. Le critère : si la forme sans la finale n'est pas un mot du contexte (*ita*, *nam*, *qui*…) employé avec la coordination ou l'interrogation, on ne découpe pas. *itaque* « et ainsi » reste un mot (décision 38, `ItaQue=Yes`).

    **SEG-2. Préposition postposée.** *mecum*, *tecum*, *secum*, *nobiscum*, *vobiscum*, *quocum*, *quacum*, *quicum*, *quibuscum* : deux mots, *ego* / *tu* / *sui* / *nos* / *vos* / *qui* + *cum* (*quis* + *cum* si le pronom est interrogatif ou suit *si*, *ne* : [LP-5](pronomina.md)) ; *quicum* ⇒ *qui* + *cum*, avec l'ancien ablatif *qui*. *quamobrem*, *quapropter*, *quemadmodum*, *quare*, *quomodo*, *postmodum*, *interea*, *praeterea*, *postea*, *antea* ne sont pas découpés : ils ont une entrée propre.

    **SEG-3. Prodélision et aphérèse.** *certumst*, *dictust*, *opust*, *meliust*, *necessest* : deux mots, le second de lemme *sum* (*st*, *s*) (décision 52). *'st* séparé : *sum*.

    **SEG-4. Crase et formes contractées.** *nostin* (*nostine*) ⇒ *nosco* + *ne* ; *satin* ⇒ *satis* + *ne* ; *viden* ⇒ *video* + *ne* ; *ain* ⇒ *aio* + *ne* ; *sis* « si tu veux » (= *si vis*) et *sodes* ne sont pas découpés : `ADV`, lemme *sis* (*si* + *vis* figé) et *sodes* ([MOD-2](../phaenomena/modus.md#regle)). *ilicet*, *scilicet*, *videlicet* : un mot, entrée propre.

    **SEG-5. Composés soudés par l'édition.** Une soudure qui n'est pas un mot du Vocabularium est découpée, et chaque partie a son lemme : *egoipse* ⇒ *ego* + *ipse* ; *seipsum* ⇒ *sui* + *ipse* ; *nosmetipsi* ⇒ *nos* + *ipse* ; *inquantum* ⇒ *in* + *quantus* ([LA-3](aduerbia.md)) ; *idest* ⇒ *is* + *sum*. Un composé que le Vocabularium a (*quamquam*, *etiamsi*, *quantumvis*, *nihilominus*, *respublica* ⇒ voir SEG-7) reste un mot.

    **SEG-6. Mots séparés par l'édition et tmèse.** Un mot que l'édition coupe à tort (*con tra*) a le lemme du mot entier sur la première partie, selon UD. Une tmèse (*per mihi gratum*, *inque ligatus*, *quae me cumque vocant*) : chaque partie garde son propre lemme (*per* = *per* préfixe-adverbe ⇒ *per*), on ne reconstruit pas le composé.

    **SEG-7. *res publica*, *jus jurandum*.** Écrits en deux mots, deux lemmes (*res* + *publicus*, *jus* + *juro*). Écrits en un mot (*respublica*, *jusjurandum*) : un mot, lemme *respublica* (entrée du Vocabularium) ; *jusjurandum* ⇒ *jusjurandum* (entrée du Vocabularium).

    **SEG-8. Mots collés par erreur.** Quand l'édition ou sa numérisation écrit ensemble, sans espace, des mots qui ne forment pas un mot (*iamveterem*, *tamengenio*, *etfiliisconcubinarum*), on les sépare en autant de tokens qu'il y a de mots. Chacun reçoit son lemme, sa catégorie, ses traits, sa tête et sa relation, comme si l'espace était écrite. Ce n'est pas un mot multi-tokens : il n'y a pas de ligne de plage, car cette forme est réservée aux fusions régulières de la langue (SEG-1 à SEG-4). Le mot après lequel l'espace manque porte `SpaceAfter=No|CorrectSpaceAfter=Yes` dans MISC. `# text` garde le texte de l'édition ([GEN-2](../phaenomena/principia.md#regle)), et les formes mises bout à bout le reproduisent exactement. L'espace manquante seule ne donne ni `Typo=Yes` ni `CorrectForm=`. Si l'un des mots est en plus mal écrit, LG-9 s'applique à ce mot. Le cas inverse, un mot coupé à tort, relève de SEG-6.

**Tests.**

1. Soudure régulière ou erreur ? Une soudure qui relève de SEG-1 à SEG-5 ou de SEG-7 (enclitique, préposition postposée, prodélision, crase, composé soudé de la liste, *respublica*) suit sa règle. Toute autre suite de mots écrite sans espace est une erreur (SEG-8).
2. Contrôle : la concaténation des FORM entre deux espaces doit redonner exactement la chaîne du texte. Le mot qui précède l'espace manquante a `SpaceAfter=No` et `CorrectSpaceAfter=Yes`, et lui seul.

**Exemple.** *tamengenio* : deux tokens.

```
# text = … tamengenio …
7	tamen	tamen	ADV	_	_	9	advmod	_	SpaceAfter=No|CorrectSpaceAfter=Yes
8	genio	genius	NOUN	_	Case=Abl|Gender=Masc|Number=Sing	9	obl	_	_
```

**Fondements.** Les guides d'UD sur les fautes ([Typos](https://universaldependencies.org/u/overview/typos.html)) réservent le mot multi-tokens aux fusions qui suivent les règles de la grammaire. Pour une espace omise dans un texte mal édité, ils donnent des tokens séparés avec `SpaceAfter=No` et `CorrectSpaceAfter=Yes` ([MISC](https://universaldependencies.org/misc.html)). Ils excluent `Typo=Yes`, car l'espace manquante est extérieure au mot. Pour un mot coupé à tort, ils prescrivent `goeswith`, avec `Typo=Yes` et `CorrectForm=` sur la première partie (SEG-6).

**Par rapport à adnotationes-latinae.** **Écart validé** (12 décembre 2026) : le corpus garde le bloc collé comme un seul token `X`, avec la chaîne entière pour lemme et `Doute=mots_soudés`. On en compte environ 200 cas, en comptant les variantes `mots_agglutinés`, `est_soudé`, `ne_agglutiné`… Le bloc peut contenir une proposition entière (*Eteiciebatomnesuendentesetementesintemplo*), rattachée comme un seul mot, et l'analyse de chacun de ses mots est perdue. SEG-8 rétablit ces mots.
