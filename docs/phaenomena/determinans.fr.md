# Déterminants et pronoms : *hic*, *ille*, *is*, *omnis*

*haec omnia comperi*, *ille portus*, *hoc impossibile est*, *curauit eos omnes* : les démonstratifs (*hic*, *iste*, *ille*), l'anaphorique *is*, *idem*, *ipse*, les indéfinis et les quantifieurs (*quidam*, *aliquis*, *omnis*, *nullus*, *alius*, *multus*, *totus*) s'emploient soit avec un nom, soit seuls. Pinkster (*Oxford Latin Syntax*, I, § 3.8) appelle « déterminant » le premier emploi et « pronom » le second, mais il s'agit pour lui des mêmes mots, aux mêmes formes. UD distingue `DET` et `PRON` et laisse chaque langue décider si la catégorie suit le mot ou l'emploi. Les treebanks latins ont fait les deux choix.

## Règle

!!! abstract "Norme"
    **DET-1.** Pour les lexèmes qui s'emploient aussi bien seuls qu'avec un nom, la catégorie dépend du lemme, non de l'emploi : ils sont `DET` dans les deux emplois. Seuls les mots de DET-3 font exception (*quis*, *qui*, *aliquis*, *quispiam*, *quidam*, *quisque*, *unusquisque*, *quilibet*, *quiuis*, *ecquis*, *numquis*, *quisnam*, *quisquis*, *quisquam*, *nemo*, *nonnemo*) : les autres interrogatifs, relatifs et indéfinis de la liste (*uter*, *qualis*, *quantus*, *quot*, *quicumque*) suivent DET-1. Ces lexèmes sont :

    - démonstratifs : *hic*, *iste*, *ille* ;
    - *is*, *idem*, *ipse* ;
    - adjectifs pronominaux : *alius*, *alter*, *uter* (« lequel des deux » ; *uter, utris* « outre » est un nom), *uterque*, *neuter*, *alteruter*, *uterlibet*, *utervis*, *ullus*, *nullus*, *solus*, *totus*, *ambo* ;
    - indéfinis relatifs : *quicumque*, *qualiscumque*, *quantuscumque*, *quotcumque*, *quotquot*, *utercumque* ;
    - quantifiants : *omnis*, *cunctus*, *uniuersus*, *ceterus*, *reliquus*, *multus*, *paucus*, *plerusque* (*plerique*), *nonnullus*, *aliquot*, *complures* ;
    - corrélatifs : *talis*, *tantus*, *qualis*, *quantus*, *tot*, *totidem*, *quot* ;
    - possessifs : *meus*, *tuus*, *suus*, *noster*, *uester*.

    **DET-2.** Les pronoms qui ne s'emploient que seuls sont `PRON` : *ego*, *tu*, *nos*, *uos*, *sui*, *nihil*, *nonnihil*.

    **DET-3.** L'interrogatif, le relatif et les indéfinis en *qu-* : *quis*, *qui*, *aliquis*, *quispiam*, *quidam*, *quisque*, *unusquisque*, *quilibet* et *quiuis*, ainsi que les interrogatifs indéfinis *ecquis* (*ecqui*) et *numquis* ([INT-3](interrogatio.md#regle)), l'interrogatif renforcé *quisnam* (*quinam*), le relatif indéfini *quisquis*, *quisquam* (*quicquam*), *nemo* et *nonnemo*, qui gardent leur lemme. La liste est fermée. Le paradigme de la plupart de ces mots oppose une forme autonome à une forme déterminative : *quis* / *qui* (*uir*), *quid* / *quod* (*facinus*), *aliquis* / *aliqui*, *aliquid* / *aliquod*, *quippiam* / *quodpiam*, *quiddam* / *quoddam*, *quidque* / *quodque*, *quidlibet* / *quodlibet*, *quiduis* / *quoduis*. On les annote ainsi :

    - **Lemme : un mot, un lemme**, quelle que soit la forme. Le pronom et le déterminant interrogatifs sont *quis* dans tous leurs emplois : *quis uenit?*, *quid uis?*, *quis homo?*, *qui uir?*, *quod facinus?*, *quae mater?*, *qui uocat?*, *qui sunt fratres mei?*. L'indéfini après *si*, *nisi*, *ne*, *num* est aussi *quis* : *si quis*, *si qua res*, *ne quis tumultus*. L'indéfini « quelque, quelqu'un » est *aliquis* (*aliquid*, *aliqua res*, *aliquod tempus*), de même *quispiam*. Le relatif est *qui* (*qui uenit*, *quae res*, *quo die*). *quidam*, *quisque*, *unusquisque*, *quilibet* et *quiuis* gardent leur lemme dans les deux emplois (*quiddam* ⇒ *quidam*, *quodque* ⇒ *quisque*).
    - **Catégorie : selon l'emploi.** Le mot est `DET` quand il est épithète d'un nom, c'est-à-dire accordé à un nom qu'il détermine dans le même groupe (*quis homo?*, *qui uir?*, *aliqua res*, *quo die*, *quidam homo*, *quinto quoque sulco*, *quoquo modo*, *cuiquam homini*, *nemo homo*). Il est `PRON` employé seul (*quis uenit?*, *qui uocat?*, *aliquid*, *qui dixit*, *quiddam dixit*, *suum quisque*) ou attribut, même s'il s'accorde avec le sujet (*qui sunt fratres mei?*, *quae fuit mater tua?*). C'est la convention d'UD pour les mots interrogatifs et relatifs.
    - **Interrogatif ou relatif.** La forme ne les distingue pas (*quae*, *quod*, *quo*) : la syntaxe les distingue, et le trait `PronType` le note (`Int`, `Ind`, `Rel`). Une interrogative indirecte et une relative sans antécédent se départagent par [REL-5](relativa.md#regle) et [INT-5](interrogatio.md#regle).
    - *qui* adverbe « comment » (*qui fit ut*, *qui potui*) est `ADV`, lemme *qui* (homonyme 2 du Vocabularium), bien qu'il soit interrogatif ([INT-1](interrogatio.md#regle)).

    **DET-4.** *unus* est `NUM` (`NumType=Card`), `nummod` avec un nom, quel que soit son sens (« un », « seul »).

    **DET-5.** Relation. Un `DET` épithète d'un nom en dépend en `det`. Un `DET` employé seul reçoit la relation de sa fonction : `nsubj`, `obj`, `obl`, `nmod`… Un `DET` attribut est la tête de la proposition ([COP-1](copula.md#regle)), même s'il s'accorde avec le sujet (*haec res mea est* : *mea* tête, *res* `nsubj`).

    **DET-6.** Plusieurs déterminants ou pronoms ensemble. Avec un nom, chacun dépend du nom (*hi omnes milites*, *quinto quoque anno*, *unum aliquod uerbum*). Sans nom, la tête est le premier présent dans l'ordre suivant, et les autres en dépendent (`det`, *unus* `nummod`, un adjectif `amod`) :

    1. un pronom personnel (*ego ipse*, *nos omnes*) ;
    2. un adjectif substantivé (*optimus quisque*, *omnes boni*) ;
    3. un mot `PRON` de DET-2 ou DET-3 (*nemo quisquam*, *unus quisque*, *quid aliud*, *alius quis*) ;
    4. un démonstratif (*hi omnes*, *ille alter*) ;
    5. à rang égal, le premier écrit.

**Tests.** *qui* ou *quis*, pour un pronom ou un déterminant : on se demande si le mot pose une question (ou introduit l'indéfini après *si*), ou s'il renvoie à un antécédent. Dans le premier cas, le lemme est *quis*, quelle que soit la forme (*qui uir?* ⇒ *quis*) ; dans le second, *qui* (*qua de causa* relatif de liaison ⇒ *qui*). Pour un lemme absent des listes, on suit la catégorie du Vocabularium ([GEN-8](principia.md#regle)) : *similis*, *magnus*, *quotus*, *aliquantus* sont `ADJ`. *istic* et *illic* pronoms ne sont pas d'autres lemmes : ce sont des formes d'*iste* et d'*ille* ([LP-4](../lemmatisatio/pronomina.md)), donc `DET`.

**Fondements.** Pinkster (I, § 3.8) oppose les pronoms personnels, qui ne s'emploient que seuls, aux autres pronoms. Ceux-ci ont « en commun le fait de pouvoir être employés seuls et comme déterminants », avec les mêmes formes à quelques exceptions près : *quis* / *qui*, *quid* / *quod*. Les possessifs se comportent comme des adjectifs (Pinkster, *ibid.*). Il traite *ecquis* et *numquis* comme des déterminants ou pronoms indéfinis (§ 11.149), et rapproche *uniuersus*, comme *omnis* et *cunctus*, de *totus* au sens d'« entier » (§ 11.34). UD les range parmi les `DET` quand ils déterminent un nom. La catégorie fixe par lemme est celle de CIRCSE (Sénèque), Perseus, ITTB et LLCT pour *hic* et *ille*. Elle est la seule à donner une étiquette constante sans interprétation. Les quantifiants (*omnis*, *multus*) sont `DET` dans tous les treebanks UD sauf PROIEL. Les formes distinctes *quis* / *qui* fondent DET-3 : *ambo* n'est pas pour lui un vrai numéral : il exprime la totalité de *duo* et s'emploie comme déterminant ou comme prédicat secondaire (I, § 11.35). Il rejoint donc *uterque* dans la liste de DET-1, comme dans CIRCSE, Perseus, ITTB, LLCT et UDante (PROIEL : `ADJ`). *alteruter*, *uterlibet* et *utervis* s'emploient comme *uter*, en déterminant et en pronom (§ 11.116). *aliquot* et *complures* sont pour lui des quantifiants, cités avec *cuncti*, *nonnulli*, *omnes* et *plerique* (I, § 9.24) ; *aliquot* est le contraire de *nullus* et de *nemo* (§ 11.27). Ils suivent donc *nonnullus*, et non le `NUM` et l'`ADJ` du Vocabularium. *quicumque* et *quisquis* sont des « pronoms et déterminants » relatifs indéfinis (II, § 18.31–18.33). Les relatifs de qualité, de quantité et de nombre (*qualis*, *quantus*, *quot*) et les indéfinis qui leur correspondent ont tous les deux emplois (II, § 18.35), d'où *qualiscumque*, *quantuscumque* et *quotquot* dans DET-1.

- **Un mot, deux formes.** Au § 3.8, Pinkster range *quis* « qui » et *qui* « quel » sous une seule rubrique, celle des pronoms interrogatifs. Il présente *quis* / *qui* (*vir*) et *quid* / *quod* (*facinus*) comme les exceptions à la règle selon laquelle l'emploi autonome et l'emploi déterminatif d'un même pronom ont les mêmes formes. Ce sont donc deux formes d'un même mot, et non deux mots. Il présente de la même façon les paires indéfinies *aliquis* / *aliqui* et *quis* / *qui* (« quelqu'un » / « quelque »).
- **Une alternance instable.** Au § 11.28, il note que les formes du nominatif masculin singulier *qui* et *quis* sont « en pratique mal distinguées » : *quis… orator*, chez Cicéron, a la forme du pronom et l'emploi du déterminant. Au § 11.160, il donne l'inverse : *qui vocat?*, *quae fuit mater tua?*, chez Plaute, ont la forme du déterminant et l'emploi du pronom. Le neutre distingue mieux les deux formes (§ 11.160), même si *quid* sert parfois de déterminant (§ 6.19). Un lemme qui suivrait la forme dépendrait de cette alternance libre. Un lemme qui suivrait l'emploi couperait en deux un mot que Pinkster tient pour un seul. D'où le premier point de DET-3 : un mot, un lemme.
- **Le relatif est un autre mot.** Pinkster le range à part (§ 3.8, « pronoms relatifs »), et il a sa propre syntaxe (ch. 18). Lui donner le lemme de l'interrogatif déterminant, comme on le ferait en lemmatisant selon l'emploi, confondrait deux mots dont seules les formes coïncident.
- **La catégorie suit l'emploi.** Pour *hic*, l'emploi autonome et l'emploi déterminatif ont les mêmes formes, et la catégorie suit le lemme (DET-1). Pour les mots de DET-3, le paradigme lui-même distingue les deux emplois (*quis* / *qui*, *quid* / *quod*, *aliquid* / *aliquod*) : la catégorie suit donc un fait de forme, la présence d'un nom que le mot détermine, sans interprétation. C'est aussi la convention d'UD pour les mots interrogatifs et relatifs, déterminants quand ils modifient un nom et pronoms sinon.
- **Les autres indéfinis en *qu-*.** Pinkster traite *quidam*, *quisque*, *quilibet* et *quiuis* comme *quis* et *aliquis* : chacun a un paragraphe comme déterminant (§ 11.114, § 11.36, § 11.115) et un autre comme pronom (§ 11.153, § 11.158, § 11.154). Le neutre y oppose les deux formes : *quiddam* seul (§ 11.153), *conclaue quoddam* (§ 11.112) ; *unum quidque agamus* (§ 11.158), *unum quodque istorum uerbum* (§ 11.36). La raison qui fonde DET-3 vaut donc pour eux, et pour *unusquisque*. *quicumque* n'a guère que *quodcumque* au neutre : il reste dans DET-1.
- ***quisquis*, *quisquam*, *nemo*.** Pinkster donne *quisquis* seul (*quisquis praetereat*) et comme déterminant (*quisquis homo*, *quemquem hominem* : II, § 18.33, ex. a à c ; *quoquo modo*). Il compte *quisquam* parmi les déterminants indéfinis (*quoiquam homini*, *cum homine quoquam* : I, § 11.27), et dit que *nemo* sert aussi de déterminant (*nemo tam rusticanus homo*, Cic. *Ver.* 5.34, *ibid.*). On ne peut donc pas dire qu'ils ne s'emploient que seuls : ils quittent DET-2. *nihil*, neutre sans accord avec un nom, y reste. *nonnemo* suit *nemo* (§ 8.42).
- DET-6 suit I, § 11.25–11.36 (déterminants combinés, *optimus quisque*, *unus quisque*), et § 8.33 (*nemo quisquam*).

**Par rapport à adnotationes-latinae.** La norme est la même (décisions 16 et 17). *unus* est `NUM`, comme dans la norme, qui le range parmi les cardinaux. Pour le lemme, DET-3 suit la norme, qui demande « *quid*, *quis* interrogatifs → *quis* ; relatif → *qui* », comme CIRCSE (71 interrogatifs déterminants lemmatisés *quis*). Pour la catégorie, elle s'en écarte : la norme met *qui*, *quis* et *aliquis* en `PRON` dans tous les cas, DET-3 en fait des `DET` quand ils sont accordés à un nom. Cet écart a été validé pour *qui* le 11 décembre 2026, puis étendu à *quis* et *aliquis* le 12 décembre 2026. **Écart validé** (15 décembre 2026) : *quidam*, *quisque*, *unusquisque*, *quilibet* et *quiuis* passent de DET-1 à DET-3. Ils sont `PRON` employés seuls et `DET` épithètes, alors que la norme les met en `DET` dans tous les cas (décision 105 pour *quidam*). La liste de DET-1 reprend pour le reste celle de la norme, qui range déjà *quicumque* en `DET` ; elle y ajoute *uter* « lequel des deux », que la norme ne cite pas, sur le modèle d'*uterque* et de *neuter*. Ce complément a été validé le 13 décembre 2026. Tiré de Pinkster le 22 décembre 2026 : *quisquam*, *quisquis* et *nemo* passent de `PRON` dans tous les cas à DET-3, et *aliquot* et *complures* entrent dans DET-1.

## En bref

| Norme | *ille portus* (avec un nom) | *hoc impossibile est* (seul) | *is* seul (*nomen eius*) | *multus*, *totus* |
|---|---|---|---|---|
| UD (règle générale) | `DET`, relation `det` | `DET` ou `PRON`, selon la langue | — | — |
| [CIRCSE](../normes/circse.md) | `DET` `det` | **`DET`** (catégorie fixe) | `PRON` (Tacite), `DET` (Sénèque) | `DET` ; *multus* souvent `amod` |
| [Perseus](../normes/perseus.md) | `DET` `det` | **`DET`** | **`PRON`** (190), `DET` avec un nom (38) | `DET` |
| [PROIEL (UD)](../normes/proiel-ud.md) | `DET` `det` | **`PRON`** (catégorie selon l'emploi) | `PRON` | **`ADJ`** `amod` |
| [ITTB](../normes/ittb.md) | `DET` `det` | `DET` | `PRON`, même avec un nom | `DET` |
| [LLCT](../normes/llct.md) | `DET` `det` | `DET` | `PRON`, même avec un nom | `DET` |
| [UDante](../normes/udante.md) | `DET` `det` | `DET` | `PRON` | `DET` |
| [LDT](../normes/ldt.md) | pronom (`p`) `ATR` ; *omnis*, *multus*, *totus* adjectifs (`a`) | pronom (`p`) | pronom (`p`) | adjectif (`a`) |
| [PROIEL](../normes/proiel.md) | `Pd` (démonstratif), `Px` (indéfini, *omnis*, *alius*) | les mêmes | **`Pp`** (pronom personnel) | `A-` (adjectif) |
| [adnotationes-latinae](../normes/adnotationes.md) | `DET` | **`DET`** (décision 16) | **`DET`** | `DET` (*multus*, *paucus*, *totus*, *cunctus*) |

### Points de divergence

- **Catégorie fixe ou catégorie selon l'emploi.** CIRCSE, Perseus, ITTB, LLCT et UDante gardent `DET` à un démonstratif ou à un quantifieur employé seul : *hoc impossibile est*, *haec omnia comperi* (*omnia* `DET` `obj`). L'emploi pronominal ne se lit alors que dans la relation (`nsubj`, `obj`…). PROIEL donne `PRON` au même mot employé seul (61 % des occurrences comptées) et `DET` avec un nom. C'est la seule différence de taille, mais elle touche des milliers de mots : dans PROIEL, *hic* est `PRON` 1 421 fois et `DET` 778 fois.
- ***is*, toujours à part.** Le seul pronom-déterminant que presque tous les treebanks mettent en `PRON`, même avec un nom dans ITTB et LLCT : ITTB a 4 668 *is* `PRON` employés seuls, LLCT 2 281. PROIEL le range dès son format d'origine parmi les pronoms personnels (`Pp`). Perseus le met en `DET` avec un nom et en `PRON` seul. CIRCSE suit deux conventions : `PRON` chez Tacite (44), `DET` chez Sénèque (2 sur 4) (voir [CIRCSE](../normes/circse.md#deux-conventions-seneque-et-tacite)). La norme adnotationes-latinae suit Sénèque et met *is* en `DET` partout, comme les autres démonstratifs.
- ***aliquis*, *quisquam*.** `PRON` partout, y compris avec un nom (*aliqua res*), sauf dans PROIEL (`DET` avec un nom). La norme adnotationes-latinae les range aussi parmi les `PRON`. La présente norme traite les deux selon l'emploi (DET-3).
- **Les adjectifs de quantité.** PROIEL met *multus*, *totus*, *solus*, *alter*, *ceterus* en `ADJ` (`amod` avec un nom), comme le faisait son format d'origine (`A-`). Les autres treebanks en font des `DET`. CIRCSE mélange les deux relations : *multus* y est `amod` 16 fois et `det` 7 fois.
- **Ce qui n'est pas compté ici.** Les possessifs (voir [Génitif possessif](possessiuus.md)), le relatif et l'interrogatif *qui*, *quis* et *unus*, que DET-3 et DET-4 règlent. Le *qui* adjectif (*qua de causa*, *quod facinus*) est `DET` dans Perseus et LLCT, `PRON` dans les autres treebanks et dans la norme adnotationes-latinae ; la présente norme en fait un `DET` (DET-3). *unus* est `NUM` dans CIRCSE et PROIEL, `DET` dans ITTB, LLCT et UDante, `ADJ` ou `NUM` dans Perseus ; la présente norme en fait un `NUM` (DET-4). *hic* adverbe (« ici ») est `ADV` partout et laissé de côté.

## Fréquences

Chaque occurrence de *hic*, *ille*, *iste*, *is*, *ipse*, *idem*, *omnis*, *nullus*, *ullus*, *alius*, *alter*, *ceterus*, *reliquus*, *quisque*, *quidam*, *aliquis*, *quisquam*, *totus*, *solus*, *cunctus*, *multus*, *paucus*, *uterque*, *talis*, *tantus*, sauf *hic* adverbe. Elle est comptée comme déterminant si elle est `det`, `amod` ou `nummod` d'un nom de même cas, et comme employée seule sinon : un démonstratif qui détermine un pronom (*eos omnes*) compte donc parmi les mots seuls. Analyse : emploi et catégorie.

--8<-- "determinans-frequences.fr.md"

## Exemples

Les mots en couleur sont le pronom-déterminant et, s'il en détermine un, le nom. Les deux derniers exemples montrent *multi* `ADJ` employé seul dans PROIEL, puis *eius* `PRON` dans ITTB.

--8<-- "determinans-exemples.fr.md"
