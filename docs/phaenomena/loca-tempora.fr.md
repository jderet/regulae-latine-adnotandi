# Lieu et temps

*in Italia*, *Romam uenit*, *domi manet*, *eo die*, *multos annos regnauit*, *ibi*, *tum* : le lieu et le temps s'expriment par un groupe prépositionnel, par un cas seul (locatif, accusatif de direction, ablatif de temps, accusatif de durée) ou par un adverbe. Pinkster (*Oxford Latin Syntax*, I, ch. 10) les range parmi les circonstants (*adjuncts*), en notant qu'après un verbe de mouvement on ne sait pas toujours si la direction est circonstant ou argument (§ 10.7). UD offre pour le latin quatre sous-types : `obl:lmod` et `obl:tmod` pour les noms, `advmod:lmod` et `advmod:tmod` pour les adverbes. Les treebanks les emploient très inégalement, et ne s'accordent pas sur la relation de l'accusatif de direction.

## Règle

!!! abstract "Norme"
    **LT-1.** Un complément de lieu au sens propre est `obl:lmod`, avec ou sans préposition : situation (*in Italia*), direction (*in urbem*, *Romam*, *domum*, *rus*), origine (*ex urbe*, *Roma*, *domo*), passage (*per agros*, *ea uia*), étendue (*mille passus ambulat*, *duo milia passuum abest*). Le locatif (*Romae*, *domi*, *ruri*, *humi*) est aussi `obl:lmod`, avec `Case=Loc`.

    **LT-2.** Un complément de temps est `obl:tmod`, avec ou sans préposition : date (*eo die*, *hieme*, *in tempore*), durée (*tres annos*, *per triennium*), délai (*paucis diebus*). L'âge est une durée : *annos uiginti natus*, *annos* `obl:tmod` de *natus*.

    **LT-3.** Un adverbe de lieu (*ibi*, *hic*, *illuc*, *inde*, *ubi*) est `advmod:lmod`. Un adverbe de temps est `advmod:tmod` : tout adverbe qui situe l'action dans le temps, en mesure la durée ou en dit la fréquence, au positif comme au comparatif (*tum*, *nunc*, *iam*, *mox*, *postea*, *antea*, *prius*, *ante*, *post*, *deinde*, *olim*, *hodie*, *semper*, *cotidie*, *saepe*, *diu*, *diutius*, *saepius*). *primum*, *primo* « premièrement », qui marquent un ordre, restent `advmod` ([NUM-4](numeri.md#regle)).

    **LT-4.** Un lieu figuré (*in eo errore*, *ex eo*, « de là » au sens de « par suite ») est `obl`, avec `LocFig=Yes` dans MISC. S'il est exigé par le verbe (*pertinere ad*), il est `obl:arg` ([OBQ-6](obliqui.md#regle)), avec le même trait.

    **LT-5.** Ces sous-types s'appliquent aussi quand le lieu est exigé par le verbe (*eo Romam*, *habito Romae*, *uenio ex urbe*, *duo milia passuum abest*) ou par un adjectif de dimension (*fossa pedes decem lata* : *pedes* `obl:lmod` de *lata*). La mesure d'une différence auprès d'un comparatif reste `obl` (*pede altior*, *paulo ante* : [CMP-6](comparatio.md#regle)). La direction n'est jamais `obj`, même sans préposition, sauf après un composé de mouvement ou *peto* (LT-7).

    **LT-6.** Un lieu ou un temps prédicat de *sum* est la tête de la proposition ([COP-1](copula.md#regle)). Il n'a donc pas de relation `obl`.

    **LT-7.** Un verbe de mouvement composé d'un préverbe qui régit l'accusatif du lieu sans préposition (*adeo*, *aggredior*, *circumeo*, *exeo*, *ineo*, *ingredior*, *obeo*, *praetereo*, *subeo*, *transeo*, *transgredior*) a cet accusatif pour objet, `obj` : *domum adire*, *flumen transire*, *limen exire*. L'accusatif devient en effet le sujet du passif (*flumen transitur*). Il en va de même de *peto* « gagner, chercher à atteindre », transitif : *Romam petiit*, *caelum petunt*. Si le verbe a aussi un objet déplacé (*milites flumen traducit*), on applique [DA-3](accusatiuus-duplex.md#regle).

    **LT-8.** Accusatif de direction figé (*infitias ire* « nier », *suppetias uenire* « venir au secours », *malam crucem ire*, *uenum dare*) : le nom ne désigne pas un lieu réel. Il est `obl:arg` du verbe, avec `LocFig=Yes` (LT-4), jamais `obj` : il ne devient pas sujet au passif. L'objet, s'il y en a un, est `obj` (*aliquem uenum dare*). *pessum* (*pessum dare*, *pessum ire*) est `ADV` `advmod`.

    **LT-9.** Plusieurs compléments de lieu ou de temps dont l'un précise l'autre (*apud Heium Messanae*, *hic in urbe*, *postero die mane*, *cras hora sexta*) : chacun dépend du verbe, avec sa propre relation. Ils ne dépendent pas l'un de l'autre et ne sont ni coordonnés ni apposés ([CO-10](coordinatio.md#regle)). Seuls deux noms au même cas qui désignent le même lieu sont en apposition ([NOM-3](nomen.md#regle)).

    **LT-10.** *abhinc* + accusatif ou ablatif (*abhinc annos trecentos*, *abhinc triennium*) : *abhinc* est `ADV` `advmod:tmod` du verbe, et la durée écoulée dépend de lui en `obl`, comme la mesure avec *ante* et *post* adverbes ([PRE-4](praepositiones.md#regle)).

    **LT-11.** Temps qu'il fait et conditions du moment : *caelum*, *aer*, *mare*, *uentus*, *aestus*, *annona*, *uilitas*, *caritas*, *otium*, *tumultus* à l'ablatif, seuls ou avec *in* (*mari tranquillo*, *caelo sereno*, *hac annona*, *in otio*). Le groupe est `obl` du verbe, sans sous-type, et l'adjectif `amod` du nom : ce n'est ni un complément de temps (LT-2), ni un ablatif absolu. Avec un autre nom ou un pronom dont l'adjectif est le prédicat (*me uiuo*, *patre inuito*), [ABS-1](ablativus-absolutus.md#regle) s'applique.

**Tests.**

1. Lieu propre ou figuré : on remplace par *ibi* / *eo* / *inde*. Si le sens spatial est gardé, on applique LT-1. Sinon, on applique LT-4.
2. Temps ou autre ablatif : l'ablatif d'un nom de temps (*die*, *nocte*, *anno*, *hora*, *aetate*, *bello* au sens de « en temps de guerre ») répond à « quand ? ». Il est `obl:tmod`, sauf s'il est régi par le verbe ([OBQ-1](obliqui.md#regle)).
3. Accusatif de durée ou objet : un accusatif de temps accompagné d'un numéral ou d'un quantifiant (*tres annos*, *multos dies*) est `obl:tmod`. Sans eux, et après un verbe transitif, c'est un objet (*noctes exercet*).

**Fondements.** Pinkster (I, ch. 10) traite ensemble les compléments de lieu et de temps, qu'ils soient arguments ou satellites. La direction et l'origine peuvent être des arguments (§ 10.7 ; I, § 4.41–4.45). L'accusatif sans préposition de *domus*, *rus* et des noms de ville marque la direction (§ 10.8, § 10.17), et le locatif la situation (§ 10.4). L'ablatif marque le temps (§ 10.28), l'accusatif l'étendue (§ 10.32). L'étendue d'espace répond à *quam longe ?* et compte parmi les compléments de lieu (§ 10.18–10.19) ; *absum* et *disto* l'exigent (§ 4.84), les adjectifs *altus*, *latus*, *longus*, *crassus* aussi « normalement », avec les mêmes moyens qu'auprès du verbe (§ 4.104). Pinkster hésite à en faire un argument de l'adjectif (« peut-être », § 11.92) : comme LT-5 donne le sous-type de lieu à un complément exigé ou non, la question n'a pas à être tranchée. L'étendue de temps répond à *quam diu ?* et mesure une durée ou l'écart entre deux événements (§ 10.31) : l'âge, écart depuis la naissance, en relève. Rien chez Pinkster ne fait de *Romam* un objet : la direction sans préposition a la même fonction que *in urbem*. Il en va autrement des composés de mouvement qui régissent l'accusatif (*quam urbem adisti*, *limen exirem*) : ils sont passivables (I, § 4.22), et l'accusatif est donc leur objet, d'où LT-7. *peto* « aller vers, chercher à atteindre » a de même un objet (I, § 4.3), et se met au passif (*consulatus petebatur*). Il prend l'accusatif seul de n'importe quel nom (*orientem petit*), alors que la direction sans préposition se limite pour l'essentiel aux noms de ville, à *domus* et à *rus* (§ 10.8). Les treebanks le traitent ainsi : l'accusatif sans préposition de *transeo*, *adeo*, *praetereo*, *ineo* ou *exeo* est `obj` 83 fois dans PROIEL, 54 fois dans ITTB, 27 fois dans CIRCSE et 24 fois dans Perseus et dans UDante ; seul LLCT le met en `obl` (13 fois). Les sous-types `obl:lmod`, `obl:tmod`, `advmod:lmod` et `advmod:tmod` sont ceux d'UD pour le latin, employés par CIRCSE, UDante et ITTB.

LT-8 suit I, § 10.8 (accusatif de direction sans préposition). LT-9 suit I, § 10.3 et 10.27 : plusieurs circonstants de lieu ou de temps peuvent coexister, l'un restreignant l'autre, chacun au niveau de la proposition. LT-10 suit I, § 10.27 (*Demosthenes, qui abhinc annos prope trecentos fuit*, Cic. *Div.* 2.118).

LT-11 suit I, § 10.40, qui sépare ces circonstants des compléments de temps. II, § 16.117 reconnaît qu'on les distingue mal des ablatifs absolus adjectivaux : la liste de noms remplace donc le sens par un critère formel ([GEN-5](principia.md#regle)).

**Par rapport à adnotationes-latinae.** La norme est la même (décision 37). Elle étend `obl:lmod` aux noms de ville, à l'origine et au passage. Elle étend `obl:tmod` à l'accusatif de durée. Ces points étaient ouverts dans la norme. Elle définit enfin l'adverbe de temps par le sens (LT-3) : la norme renvoyait à des listes fermées qu'elle ne donne pas, et ne cite que six adverbes.

## En bref

| Norme | *in Italia*, *Romae* (lieu) | *eo die* (temps) | *Romam*, *domum* (direction) | *ibi*, *tum* (adverbes) |
|---|---|---|---|---|
| UD (règle générale) | `obl` ; sous-type `obl:lmod` propre au latin | `obl` ; `obl:tmod` | `obl` | `advmod` ; `advmod:lmod`, `advmod:tmod` |
| [CIRCSE](../normes/circse.md) | **`obl:lmod`** (486), au sens propre seulement | **`obl:tmod`** (57) | **`obj`** | `advmod:lmod` (193), `advmod:tmod` (459) |
| [Perseus](../normes/perseus.md) | `obl` | `obl` | `obj` | `advmod:lmod` (56), `advmod:tmod` (231), `advmod` sinon |
| [PROIEL (UD)](../normes/proiel-ud.md) | `obl` | `obl` | **`obl:arg`** (73) | `advmod` : aucun sous-type |
| [ITTB](../normes/ittb.md) | `obl` (`obl:lmod` 6 fois) | `obl` | `obj` | `advmod:lmod` (1 464), `advmod:tmod` (967) |
| [LLCT](../normes/llct.md) | `obl` (`obl:lmod` 3 fois) | `obl` (*anno*, *die* des datations) | — | `advmod:lmod` (1 222), `advmod:tmod` (412) |
| [UDante](../normes/udante.md) | `obl` ; `obl:lmod` 63 fois | `obl` ; `obl:tmod` 15 fois | `obj` | `advmod:lmod` (215), `advmod:tmod` (319) |
| [LDT](../normes/ldt.md) | `ADV` (sous `AuxP` pour une préposition) | `ADV` | **`OBJ`** (11 fois sur 12) | `ADV` |
| [PROIEL](../normes/proiel.md) | `adv` ou `obl` | `adv` | `obl` | `adv` |
| [adnotationes-latinae](../normes/adnotationes.md) | `obl:lmod` au sens propre, `obl` et `LocFig=Yes` au sens figuré (décision 37) | `obl:tmod` | **`obl:lmod`** (*Romam*) | `advmod:lmod`, `advmod:tmod`, listes fermées |

### Points de divergence

- **Les sous-types des noms.** `obl:lmod` et `obl:tmod` n'ont été vraiment employés que par CIRCSE (486 et 57) et, beaucoup moins, par UDante (63 et 15). Perseus et PROIEL n'en ont aucun ; ITTB et LLCT, une poignée. Les sous-types des adverbes sont mieux partagés : seul PROIEL n'en a pas.
- **Sens propre et sens figuré (CIRCSE).** CIRCSE ne met `obl:lmod` qu'au lieu concret : *in* + ablatif est `obl:lmod` 136 fois et `obl` 126 fois, *ex* `obl:lmod` 20 fois et `obl` 32 fois. La frontière tient au sens, comme dans la norme adnotationes-latinae (décision 37 : *in animo* est `obl`, avec `LocFig=Yes`). CIRCSE donne aussi `obl:lmod` à l'ablatif sans préposition des poètes (*terris*, *caelo* : 140 fois) et au datif de direction (*it clamor caelo* : 17 fois).
- **L'accusatif de direction.** *domum*, *rus* et les noms de villes à l'accusatif, après un verbe de mouvement (*domum uenit*, *Ephesum mittens*), sont `obj` dans CIRCSE, Perseus, ITTB et UDante, comme un complément d’objet ; le LDT les annotait déjà `OBJ`. PROIEL les met en `obl:arg`, d'après l'`obl` de son format d'origine. La norme adnotationes-latinae choisit `obl:lmod` (*Romam*), et se sépare donc de CIRCSE. C'est l'un de ses écarts déjà relevés (*domum*, *rus* : 16 `obj` contre 3 dans CIRCSE).
- **L'ablatif de temps.** Partout `obl`, sauf dans CIRCSE (16 `obl:tmod`, 8 `obl`, dont certains vrais compléments de temps : *qua luce*, *serenis noctibus*) et UDante (3 `obl:tmod`).
- **L'accusatif de durée** (*dies multos moraretur*, *triginta et octo annos habens*) : `obl` dans PROIEL, `obj` ou `obl` dans Perseus. Il est rare dans les autres treebanks, où les accusatifs de temps repérés sont presque tous de vrais objets (*noctes exercet*). Dans les chartes de LLCT, *dies duo* (journées de corvée dues) est `dislocated:obj`.
- **Le locatif** (*domi*, *humi*, *Romae*, *Thebis*) : `obl:lmod` ou `obl` dans CIRCSE (5 et 3), `obl` ailleurs ; PROIEL en fait parfois un `obl:arg` (14 fois).

## Fréquences

Seuls les noms à un cas seul, sans préposition, sont comptés ici ; les groupes prépositionnels et les adverbes sont décrits plus haut. Un nom de temps (*dies*, *nox*, *annus*, *hora*, *mensis*, *tempus*…) à l'ablatif (ablatif de temps), ou à l'accusatif avec un nombre ou un quantifieur (*multos*, *totam*, *paucos* : accusatif de durée) ; *domus*, *rus*, *humus*, *militia* ou un nom de ville, au locatif auprès d'un verbe, ou à l'accusatif (direction) ou à l'ablatif (origine) auprès d'un verbe de mouvement (*uenio*, *eo*, *redeo*, *mitto*… ; *fugio* et *peto*, transitifs, en sont exclus). Les sujets, les conjoints et l'ablatif régi (*tempore indigere*) sont laissés de côté. Analyse : construction et relation.

--8<-- "loca-tempora-frequences.fr.md"

## Exemples

Les mots en couleur sont le nom et sa tête. Les deux derniers exemples montrent un accusatif de direction : `obj` dans CIRCSE, `obl:arg` dans PROIEL.

--8<-- "loca-tempora-exemples.fr.md"
