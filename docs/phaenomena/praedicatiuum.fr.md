# Adjectif prédicatif

*Laetus uenit*, *nudus asto*, *satis uiuus peruenero*, *abeunt securi domum* : l'adjectif s'accorde avec le sujet (ou l'objet), mais il dit dans quel état se trouve celui-ci au moment de l'action. Ce n'est ni une épithète, ni l'attribut d'un verbe d'état (*fio*, *uideor*). UD n'a pas de relation propre pour ce prédicatif libre : faut-il le rattacher au verbe ou au nom, en `xcomp`, en `advcl`, ou avec le sous-type `advcl:pred` ?

## Règle

!!! abstract "Norme"
    **PRD-1.** Un adjectif, un nom ou un quantificateur employé comme prédicat secondaire (libre) dit l'état de son référent pendant l'action du verbe principal. Il dépend de ce verbe en `advcl:pred` : *laetus uenit*, *nudus asto*, *abeunt securi domum*, *quaestorem consul ornaram*, *quos omnes uicit*. Il ne dépend jamais du nom.

    **PRD-2.** L'attribut d'un verbe copulatif autre que *sum* (*fio*, *uideor*, *maneo*, *euado*, *exsisto*, *appareo*, *nascor*, *appellor*, *dicor*, *clueo*, *audio* « passer pour ») est obligatoire. Il dépend du verbe en `xcomp`. Il en va de même du participe parfait avec *fio* (*coctus fieret*, latin tardif), et avec *deuenio* au sens de « devenir » : ni l'un ni l'autre n'est `aux:pass` ([COP-4](copula.md#regle)). Avec *uenio*, verbe de mouvement, le participe est un prédicatif libre (PRD-1).

    **PRD-3.** L'attribut de l'objet est `xcomp` ([OC-1](complementum-obiecti.md#regle)).

    **PRD-4.** Prédicat secondaire à un autre cas. Un génitif de qualité (*annorum octoginta profectus est*) et un datif prédicatif facultatif (*auxilio uenit*, *dono dedit*, *praesidio reliquit*) sont `advcl:pred` du verbe, comme un nom accordé. Le datif de la personne reste `obl:arg` ou `obl`. Si le datif est exigé (*laudi ducere*), il est `xcomp` ([OC-6](complementum-obiecti.md#regle)). Un datif accompagné d'un génitif ou d'un possessif qui dit pour qui l'action se fait (*librum lego meae uoluptati*) est `obl`. L'ablatif et le groupe prépositionnel relèvent de PRD-6.

    **PRD-5.** *idem* et *ipse* rapportés à un sujet ou à un objet déjà exprimé et séparés de lui (*Caesar haec idem fecit* « fit aussi cela ») : *idem* « en même temps, aussi » et *ipse* « en personne » sont `advcl:pred` du verbe, quel que soit leur cas. Contigus au nom ou au pronom (*Caesar ipse*, *ego idem*), ils en sont `det` ([DET-5](determinans.md#regle), [DET-6](determinans.md#regle)). Seuls, sans autre sujet dans la phrase (*ipse uenit*), ils sont `nsubj`.

    **PRD-6.** Prédicat secondaire à l'ablatif ou sous une préposition. Un groupe facultatif qui dit dans quel état, avec quel aspect ou quel équipement se trouve le sujet ou l'objet pendant l'action est `advcl:pred` du verbe. Le nom en est la tête, l'adjectif son `amod`, la préposition son `case`. La classe du nom décide :

    - *animus*, *mens*, *pectus* à l'ablatif avec un modifiant (*infesto animo uenit*, *magno animo pugnat*, *obstinata mente perfer*) ;
    - partie du corps, vêtement ou tenue à l'ablatif avec un modifiant (*turbido uultu stabat*, *ueste famulari se inmisit*), si le test 5 est positif ;
    - les mêmes noms et les armes sous *cum* ou *sine* (*stetit cum telo*, *cum gladio cruento comprensus*, *sine mente iacet*) ;
    - nom de sentiment sous *cum* ou *sine* avec *sum* et un verbe de position, *sto*, *sedeo*, *iaceo* (*cum timore domi esse* : `advcl:pred` de *domi*) ;
    - *pro* et *in* « en qualité de, en guise de » (*pro consule missus est*, *in magno munere dedit*).

    Le participe accordé avec un nom de ces classes est son `acl` ([PTC-1](participium.md#regle)) : *demisso capite discessit*, *crinibus passis ibant* ne sont pas des ablatifs absolus. Ils le sont si le participe a son propre agent ou complément, ou si la partie du corps n'est pas celle du sujet ou de l'objet ([ABS-1](ablativus-absolutus.md#regle)).

    Restent `obl` : la manière, dite par un nom d'action, de qualité ou de sentiment (*magna cura scribit*, *mira celeritate*, *cum dignitate uiuit*, *hoc modo*), l'accompagnement d'une personne (*cum amicis uenit*) et l'instrument (*sua manu scripsit*, *oculis uidit*).

**Tests**, à appliquer dans l'ordre :

1. Prédicat secondaire ou épithète : on met l'adjectif à part, dans une proposition « et il était … à ce moment ». Si l'énoncé garde son sens, c'est un prédicat secondaire (PRD-1). Si l'adjectif identifie le référent, c'est une épithète (`amod`).
2. Prédicat secondaire ou adverbe : un adjectif accordé est un prédicat (PRD-1), même quand le français le traduit par un adverbe (*laetus* « joyeusement »).
3. Prédicat secondaire ou apposition : un nom borné au temps de l'action (*consul*, « quand j'étais consul ») est un prédicat (PRD-1). Un nom qui identifie le référent de façon permanente est une apposition (`appos`).
4. Facultatif ou obligatoire : si on supprime le mot et que le verbe change de sens (*fit*, *uidetur*), on applique PRD-2. Sinon, on applique PRD-1.
5. État ou instrument, pour une partie du corps ou un vêtement : si on peut mettre le groupe à part avec *sum* (*turbido uultu erat*, *demisso capite erat*), on applique PRD-6. Sinon (*sua manu scripsit*), c'est un instrument, `obl`.

**Fondements.** Pinkster (II, ch. 21) définit le prédicat secondaire comme un constituant facultatif, accordé avec un argument, qui n'en est pas l'attribut. Il est valable au temps du verbe principal (§ 21.1 : *maesti… se receperunt*, *quos omnes vicit*, *quaestorem consul ornaram*). Il le distingue de l'adverbe (§ 21.20) et de l'apposition (§ 21.21). Pour Pinkster, le prédicat secondaire n'est relié au verbe par aucune relation de sens. La norme le rattache pourtant au verbe : UD ne connaît pas de double rattachement dans l'arbre de base, et le verbe est la seule tête qui donne le même arbre que le nom soit exprimé ou non. Pinkster oppose ce constituant facultatif aux attributs obligatoires des verbes copulatifs (I, § 4.97) et de l'objet (I, § 4.87). C'est la distinction d'UD entre `advcl` et `xcomp`.

PRD-4 suit II, § 21.10 (génitif) et 21.11, tableau 21.1 (datif prédicatif facultatif). PRD-6 suit II, § 21.12 (ablatif : Pl. *Aul.* 79 ; Cic. *Ver.* 2.149 ; Turp. *com.* 167–168) et 21.13 (préposition : Cic. *Catil.* 1.15 ; Cic. *Att.* 16.6.2). Pinkster y donne les classes de noms, et traite *demisso capite* (Cic. *Clu.* 58) et *crinibus passis* (Verg. *Aen.* 1.480) avec les prédicats seconds, en notant qu'on peut hésiter avec l'ablatif absolu. Les noms d'action, de qualité et de sentiment forment des circonstants de manière (I, § 10.44 et 10.46). PRD-5 suit I, § 11.142–11.146, et II, § 21.24. Les verbes copulatifs ajoutés à PRD-2 viennent de I, § 4.97.

*fio* avec un participe parfait est décrit en I, § 5.17 (Petr. 74.4), avec *uenio* et *deuenio* dans l'appendice. Pinkster y voit un auxiliaire naissant ; la norme s'en écarte, car *fio* n'est pas dans la liste des auxiliaires latins d'UD ([Écarts avec Pinkster](../regulae.md#ecarts-avec-pinkster)).

**Par rapport à adnotationes-latinae.** La norme est la même pour les adjectifs (décisions 25 et 28). Elle ajoute les quantificateurs prédicats et les tests. **Écart validé** (11 décembre 2026 ; le même que [NOM-5](nomen.md#regle)) : la norme fait d'un nom prédiqué d'un pronom ou d'un sujet non exprimé un `xcomp` (*nos consules perferemus*, *ego uideo consul*, *te imperatorem desiderant*). PRD-1 en fait un `advcl:pred` (*quaestorem consul ornaram*), comme l'adjectif, car Pinkster traite ces noms comme des prédicats seconds (ch. 21) et non comme des compléments exigés par le verbe. PRD-4 et PRD-5 règlent des points que la norme ne traite pas. **Écart validé** (22 décembre 2026) : la norme note `obl` tout circonstant à l'ablatif ou sous une préposition ; PRD-6 en retire ceux que Pinkster range parmi les prédicats seconds.

## En bref

| Norme | *nudus asto* | Rattachement | Attribut d'un verbe d'état (*fit nudus*) |
|---|---|---|---|
| UD (règle générale) | `xcomp` ou `advcl` ; sous-type `advcl:pred` permis | le verbe | `xcomp` |
| [CIRCSE](../normes/circse.md) | **`advcl:pred`** (90 %) | le verbe | `xcomp` |
| [Perseus](../normes/perseus.md) | **`xcomp`** | **le verbe ou le nom** (49 % et 45 %), selon le LDT | `xcomp` |
| [PROIEL (UD)](../normes/proiel-ud.md) | `xcomp` ou `advcl` | le verbe le plus souvent ; `acl` sur le nom | `xcomp` |
| [ITTB](../normes/ittb.md) | `xcomp` sur le verbe, ou `advcl:pred` sur le nom | les deux | `xcomp` |
| [LLCT](../normes/llct.md) | `xcomp` | le verbe | `xcomp` |
| [UDante](../normes/udante.md) | `advcl:pred` (60 %), `xcomp` sinon | le verbe | `xcomp` |
| [LDT](../normes/ldt.md) | `ATV` (sur le nom) ou `AtvV` (sur le verbe) | les deux | `PNOM` |
| [PROIEL](../normes/proiel.md) | `xadv` (adverbial) ou `xobj`, avec une arête secondaire `xsub` vers le nom | le verbe | `xobj` |
| [adnotationes-latinae](../normes/adnotationes.md) | `advcl:pred` (décision 25), comme CIRCSE | le verbe | `xcomp` (décision 28) |

### Points de divergence

- **`advcl:pred` ou `xcomp`.** CIRCSE a introduit `advcl:pred` pour le prédicatif libre, et UDante l'a repris. Les treebanks convertis en restent à `xcomp`, la relation que UD donne d'abord aux compléments prédicatifs contrôlés : Perseus (94 % de ses prédicatifs), LLCT (99 %), PROIEL et ITTB (environ la moitié). CIRCSE garde `xcomp` pour l'attribut des verbes d'état (*fit*, *uidetur*) et, le plus souvent, pour l'attribut de l'objet (*facere miserum*), mais pas toujours (*inuiolata reddat* : `advcl:pred` ; voir [Attribut de l'objet](complementum-obiecti.md)).
- **Verbe ou nom (Perseus).** Le LDT distingue l'attribut prédicatif rattaché au nom (`ATV`, *miserae… mihi*) de celui qui est rattaché au verbe (`AtvV`). La conversion garde ces deux têtes et met `xcomp` dans les deux cas : un prédicatif de Perseus sur deux dépend du nom ou du pronom (*forsan et miserae mihi* : *miserae* `xcomp` de *mihi*). Ailleurs, le prédicatif dépend presque toujours du verbe, sauf dans ITTB, qui met en `advcl:pred` sur le nom un tiers de ses prédicatifs.
- **Prédicatif ou épithète.** La frontière est floue, surtout en poésie (*tardas adverterit auris*, *perpetuum deducite carmen*). Une épithète (`amod`) n'est pas comptée ici ; un prédicatif qu'un treebank aurait annoté en `amod` ne l'est donc pas non plus.
- **Participes.** Le participe apposé pose la même question : voir la fiche [Participe](participium.md), où CIRCSE emploie `advcl:pred` pour 22 % de ses participes.

## Fréquences

Chaque adjectif (ADJ) en `advcl:pred`, `xcomp`, `advcl` ou `acl`, sans copule, dont la tête n'est pas un verbe d'état ou à attribut de l'objet (*sum*, *fio*, *uideor*, *uideo*, *maneo*, *appello*, *uoco*, *nomino*, *dico*, *existimo*, *puto*, *iudico*, *reputo*, *aestimo*, *arbitror*, *credo*, *censeo*, *habeo*, *reddo*, *facio*, *efficio*, *creo*, *declaro*, *duco*, *nascor*, *euado*, *exsisto*, *appareo*, *praesto*, *ostendo*, *sentio*, *inuenio*, *relinquo*, *nuncupo*). Analyse : relation de l'adjectif et catégorie de sa tête.

--8<-- "praedicatiuum-frequences.fr.md"

## Exemples

Les mots en couleur sont l'adjectif et sa tête. Le dernier exemple, tiré de Phèdre, montre un prédicatif que Perseus rattache au pronom.

--8<-- "praedicatiuum-exemples.fr.md"
