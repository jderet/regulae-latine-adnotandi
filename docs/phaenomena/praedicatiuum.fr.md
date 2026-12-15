# Adjectif prédicatif

*Laetus uenit*, *nudus asto*, *satis uiuus peruenero*, *abeunt securi domum* : l'adjectif s'accorde avec le sujet (ou l'objet), mais il dit dans quel état se trouve celui-ci au moment de l'action. Ce n'est ni une épithète, ni l'attribut d'un verbe d'état (*fio*, *uideor*). UD n'a pas de relation propre pour ce prédicatif libre : faut-il le rattacher au verbe ou au nom, en `xcomp`, en `advcl`, ou avec le sous-type `advcl:pred` ?

## Règle

!!! abstract "Norme"
    **PRD-1.** Un adjectif, un nom ou un quantificateur employé comme prédicat secondaire (libre) dit l'état de son référent pendant l'action du verbe principal. Il dépend de ce verbe en `advcl:pred` : *laetus uenit*, *nudus asto*, *abeunt securi domum*, *quaestorem consul ornaram*, *quos omnes uicit*. Il ne dépend jamais du nom.

    **PRD-2.** L'attribut d'un verbe copulatif autre que *sum* (*fio*, *uideor*, *maneo*, *euado*, *nascor*, *appellor*, *dicor*) est obligatoire. Il dépend du verbe en `xcomp`.

    **PRD-3.** L'attribut de l'objet est `xcomp` ([OC-1](complementum-obiecti.md#regle)).

**Tests**, à appliquer dans l'ordre :

1. Prédicat secondaire ou épithète : on met l'adjectif à part, dans une proposition « et il était … à ce moment ». Si l'énoncé garde son sens, c'est un prédicat secondaire (PRD-1). Si l'adjectif identifie le référent, c'est une épithète (`amod`).
2. Prédicat secondaire ou adverbe : un adjectif accordé est un prédicat (PRD-1), même quand le français le traduit par un adverbe (*laetus* « joyeusement »).
3. Prédicat secondaire ou apposition : un nom borné au temps de l'action (*consul*, « quand j'étais consul ») est un prédicat (PRD-1). Un nom qui identifie le référent de façon permanente est une apposition (`appos`).
4. Facultatif ou obligatoire : si on supprime le mot et que le verbe change de sens (*fit*, *uidetur*), on applique PRD-2. Sinon, on applique PRD-1.

**Fondements.** Pinkster (II, ch. 21) définit le prédicat secondaire comme un constituant facultatif, accordé avec un argument, qui n'en est pas l'attribut. Il est valable au temps du verbe principal (§ 21.1 : *maesti… se receperunt*, *quos omnes vicit*, *quaestorem consul ornaram*). Il le distingue de l'adverbe (§ 21.20) et de l'apposition (§ 21.19). Pour Pinkster, le prédicat secondaire n'est relié au verbe par aucune relation de sens. La norme le rattache pourtant au verbe : UD ne connaît pas de double rattachement dans l'arbre de base, et le verbe est la seule tête qui donne le même arbre que le nom soit exprimé ou non. Pinkster oppose ce constituant facultatif aux attributs obligatoires des verbes copulatifs (I, § 4.97) et de l'objet (I, § 4.87). C'est la distinction d'UD entre `advcl` et `xcomp`.

**Par rapport à adnotationes-latinae.** La norme est la même pour les adjectifs (décisions 25 et 28). Elle ajoute les quantificateurs prédicats et les tests. **Écart validé** (11 décembre 2026 ; le même que [NOM-5](nomen.md#regle)) : la norme fait d'un nom prédiqué d'un pronom ou d'un sujet non exprimé un `xcomp` (*nos consules perferemus*, *ego uideo consul*, *te imperatorem desiderant*). PRD-1 en fait un `advcl:pred` (*quaestorem consul ornaram*), comme l'adjectif, car Pinkster traite ces noms comme des prédicats seconds (ch. 21) et non comme des compléments exigés par le verbe.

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
