# Déterminants et pronoms : *hic*, *ille*, *is*, *omnis*

*haec omnia comperi*, *ille portus*, *hoc impossibile est*, *curauit eos omnes* : les démonstratifs (*hic*, *iste*, *ille*), l'anaphorique *is*, *idem*, *ipse*, les indéfinis et les quantifieurs (*quidam*, *aliquis*, *omnis*, *nullus*, *alius*, *multus*, *totus*) s'emploient soit avec un nom, soit seuls. Pinkster (*Oxford Latin Syntax*, I, § 3.8) appelle « déterminant » le premier emploi et « pronom » le second, mais il s'agit pour lui des mêmes mots, aux mêmes formes. UD distingue `DET` et `PRON` et laisse chaque langue décider si la catégorie suit le mot ou l'emploi. Les treebanks latins ont fait les deux choix.

## Règle

!!! abstract "Norme"
    **DET-1.** Pour les lexèmes qui s'emploient aussi bien seuls qu'avec un nom, la catégorie dépend du lemme, non de l'emploi : ils sont `DET` dans les deux emplois. L'interrogatif, les indéfinis en *qu-* et le relatif font exception ([DET-3](determinans.md#regle)). Ces lexèmes sont :

    - démonstratifs : *hic*, *iste*, *ille* ;
    - *is*, *idem*, *ipse* ;
    - adjectifs pronominaux : *alius*, *alter*, *uter* (« lequel des deux » ; *uter, utris* « outre » est un nom), *uterque*, *neuter*, *ullus*, *nullus*, *solus*, *totus*, *unusquisque* ;
    - indéfinis : *quidam*, *quisque*, *quicumque*, *quilibet*, *quiuis* ;
    - quantifiants : *omnis*, *cunctus*, *ceterus*, *reliquus*, *multus*, *paucus*, *plerusque* (*plerique*), *nonnullus* ;
    - corrélatifs : *talis*, *tantus*, *qualis*, *quantus*, *tot*, *quot* ;
    - possessifs : *meus*, *tuus*, *suus*, *noster*, *uester*.

    **DET-2.** Les pronoms qui ne s'emploient que seuls sont `PRON` : *ego*, *tu*, *nos*, *uos*, *sui*, *quisquam* / *quicquam* (son déterminant est *ullus*), *nemo*, *nihil*.

    **DET-3.** Interrogatif, indéfinis en *qu-* et relatif. Le paradigme de ces mots oppose une forme autonome à une forme déterminative : *quis* / *qui* (*uir*), *quid* / *quod* (*facinus*), *aliquis* / *aliqui*, *aliquid* / *aliquod*, *quippiam* / *quodpiam*. On les annote ainsi :

    - **Lemme : un mot, un lemme**, quelle que soit la forme. L'interrogatif est *quis* dans tous ses emplois : *quis uenit?*, *quid uis?*, *quis homo?*, *qui uir?*, *quod facinus?*, *quae mater?*, *qui uocat?*, *qui sunt fratres mei?*. L'indéfini après *si*, *nisi*, *ne*, *num* est aussi *quis* : *si quis*, *si qua res*, *ne quis tumultus*. L'indéfini « quelque, quelqu'un » est *aliquis* (*aliquid*, *aliqua res*, *aliquod tempus*), de même *quispiam*. Le relatif est *qui* (*qui uenit*, *quae res*, *quo die*).
    - **Catégorie : selon l'emploi.** Le mot est `PRON` employé seul (*quis uenit?*, *qui uocat?*, *aliquid*, *qui dixit*) et `DET` accordé à un nom (*quis homo?*, *qui uir?*, *aliqua res*, *quo die*), comme UD le fait pour les mots interrogatifs et relatifs.
    - **Interrogatif ou relatif.** La forme ne les distingue pas (*quae*, *quod*, *quo*) : la syntaxe les distingue, et le trait `PronType` le note (`Int`, `Ind`, `Rel`). Une interrogative indirecte et une relative sans antécédent se départagent par [REL-5](relativa.md#regle) et [INT-5](interrogatio.md#regle).
    - *qui* adverbe « comment » (*qui fit ut*, *qui potui*) est `ADV`, lemme *qui* (homonyme 2 du Vocabularium).

    **DET-4.** *unus* est `NUM` (`NumType=Card`), `nummod` avec un nom, quel que soit son sens (« un », « seul »).

    **DET-5.** Relation. Un `DET` accordé à un nom en dépend en `det`. Un `DET` employé seul reçoit la relation de sa fonction : `nsubj`, `obj`, `obl`, `nmod`… Un `DET` attribut est la tête de la proposition ([COP-1](copula.md#regle)).

**Tests.** *qui* ou *quis* : on se demande si le mot pose une question (ou introduit l'indéfini après *si*), ou s'il renvoie à un antécédent. Dans le premier cas, le lemme est *quis*, quelle que soit la forme (*qui uir?* ⇒ *quis*) ; dans le second, *qui* (*qua de causa* relatif de liaison ⇒ *qui*). Pour un lemme absent des listes : s'il peut s'accorder avec un nom et prendre la flexion pronominale (génitif en *-ius*, datif en *-i*), il est `DET`. Sinon, il est `ADJ` (*similis*, *magnus*).

**Fondements.** Pinkster (I, § 3.8) oppose les pronoms personnels, qui ne s'emploient que seuls, aux autres pronoms. Ceux-ci ont « en commun le fait de pouvoir être employés seuls et comme déterminants », avec les mêmes formes à quelques exceptions près : *quis* / *qui*, *quid* / *quod*. Les possessifs se comportent comme des adjectifs (Pinkster, *ibid.*). UD les range parmi les `DET` quand ils déterminent un nom. La catégorie fixe par lemme est celle de CIRCSE (Sénèque), Perseus, ITTB et LLCT pour *hic* et *ille*. Elle est la seule à donner une étiquette constante sans interprétation. Les quantifiants (*omnis*, *multus*) sont `DET` dans tous les treebanks UD sauf PROIEL. Les formes distinctes *quis* / *qui* fondent DET-3 :

- **Un mot, deux formes.** Au § 3.8, Pinkster range *quis* « qui » et *qui* « quel » sous une seule rubrique, celle des pronoms interrogatifs. Il présente *quis* / *qui* (*vir*) et *quid* / *quod* (*facinus*) comme les exceptions à la règle selon laquelle l'emploi autonome et l'emploi déterminatif d'un même pronom ont les mêmes formes. Ce sont donc deux formes d'un même mot, et non deux mots. Il présente de la même façon les paires indéfinies *aliquis* / *aliqui* et *quis* / *qui* (« quelqu'un » / « quelque »).
- **Une alternance instable.** Au § 11.28, il note que les formes du nominatif masculin singulier *qui* et *quis* sont « en pratique mal distinguées » : *quis… orator*, chez Cicéron, a la forme du pronom et l'emploi du déterminant. Au § 11.160, il donne l'inverse : *qui vocat?*, *quae fuit mater tua?*, chez Plaute, ont la forme du déterminant et l'emploi du pronom. Le neutre distingue mieux les deux formes (§ 11.160), même si *quid* sert parfois de déterminant (§ 6.19). Un lemme qui suivrait la forme dépendrait de cette alternance libre. Un lemme qui suivrait l'emploi couperait en deux un mot que Pinkster tient pour un seul. D'où le premier point de DET-3 : un mot, un lemme.
- **Le relatif est un autre mot.** Pinkster le range à part (§ 3.8, « pronoms relatifs »), et il a sa propre syntaxe (ch. 18). Lui donner le lemme de l'interrogatif déterminant, comme on le ferait en lemmatisant selon l'emploi, confondrait deux mots dont seules les formes coïncident.
- **La catégorie suit l'emploi.** Pour *hic*, l'emploi autonome et l'emploi déterminatif ont les mêmes formes, et la catégorie suit le lemme (DET-1). Pour les mots de DET-3, le paradigme lui-même distingue les deux emplois (*quis* / *qui*, *quid* / *quod*, *aliquid* / *aliquod*) : la catégorie suit donc un fait de forme, la présence d'un nom accordé, sans interprétation. C'est aussi la convention d'UD pour les mots interrogatifs et relatifs, déterminants quand ils modifient un nom et pronoms sinon.

**Par rapport à adnotationes-latinae.** La norme est la même (décisions 16 et 17). *unus* est `NUM`, comme dans la norme, qui le range parmi les cardinaux. Pour le lemme, DET-3 suit la norme, qui demande « *quid*, *quis* interrogatifs → *quis* ; relatif → *qui* », comme CIRCSE (71 interrogatifs déterminants lemmatisés *quis*). Pour la catégorie, elle s'en écarte : la norme met *qui*, *quis* et *aliquis* en `PRON` dans tous les cas, DET-3 en fait des `DET` quand ils sont accordés à un nom. Cet écart a été validé pour *qui* le 11 décembre 2026, puis étendu à *quis* et *aliquis* le 12 décembre 2026. La liste de DET-1 reprend celle de la norme, qui range déjà *quicumque* en `DET` ; elle y ajoute *uter* « lequel des deux », que la norme ne cite pas, sur le modèle d'*uterque* et de *neuter*. Ce complément a été validé le 13 décembre 2026.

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
- ***aliquis*, *quisquam*.** `PRON` partout, y compris avec un nom (*aliqua res*), sauf dans PROIEL (`DET` avec un nom). La norme adnotationes-latinae les range aussi parmi les `PRON`. La présente norme garde *quisquam* en `PRON` (DET-2) et traite *aliquis* selon l'emploi (DET-3).
- **Les adjectifs de quantité.** PROIEL met *multus*, *totus*, *solus*, *alter*, *ceterus* en `ADJ` (`amod` avec un nom), comme le faisait son format d'origine (`A-`). Les autres treebanks en font des `DET`. CIRCSE mélange les deux relations : *multus* y est `amod` 16 fois et `det` 7 fois.
- **Ce qui n'est pas compté ici.** Les possessifs (voir [Génitif possessif](possessiuus.md)), le relatif et l'interrogatif *qui*, *quis* et *unus*, que DET-3 et DET-4 règlent. Le *qui* adjectif (*qua de causa*, *quod facinus*) est `DET` dans Perseus et LLCT, `PRON` dans les autres treebanks et dans la norme adnotationes-latinae ; la présente norme en fait un `DET` (DET-3). *unus* est `NUM` dans CIRCSE et PROIEL, `DET` dans ITTB, LLCT et UDante, `ADJ` ou `NUM` dans Perseus ; la présente norme en fait un `NUM` (DET-4). *hic* adverbe (« ici ») est `ADV` partout et laissé de côté.

## Fréquences

Chaque occurrence de *hic*, *ille*, *iste*, *is*, *ipse*, *idem*, *omnis*, *nullus*, *ullus*, *alius*, *alter*, *ceterus*, *reliquus*, *quisque*, *quidam*, *aliquis*, *quisquam*, *totus*, *solus*, *cunctus*, *multus*, *paucus*, *uterque*, *talis*, *tantus*, sauf *hic* adverbe. Elle est comptée comme déterminant si elle est `det`, `amod` ou `nummod` d'un nom de même cas, et comme employée seule sinon : un démonstratif qui détermine un pronom (*eos omnes*) compte donc parmi les mots seuls. Analyse : emploi et catégorie.

--8<-- "determinans-frequences.fr.md"

## Exemples

Les mots en couleur sont le pronom-déterminant et, s'il en détermine un, le nom. Les deux derniers exemples montrent *multi* `ADJ` employé seul dans PROIEL, puis *eius* `PRON` dans ITTB.

--8<-- "determinans-exemples.fr.md"
