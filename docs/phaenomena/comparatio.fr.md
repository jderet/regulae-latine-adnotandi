# Comparaison : *quam* et ablatif de comparaison

*maior quam frater*, *maior fratre*, *magis amat quam timet* : le second terme d'une comparaison d'inégalité s'introduit par *quam* ou se met à l'ablatif. Pinkster (*Oxford Latin Syntax*, II, § 14.1 et ch. 20) souligne que ce second terme n'est presque jamais une proposition complète : la comparaison porte sur deux constituants d'une même proposition, à la manière d'une coordination. UD laisse le latin choisir. Les sous-types latins `obl:cmp` et `advcl:cmp` existent, mais les treebanks ne s'accordent ni sur leur emploi, ni sur la catégorie de *quam*, ni sur le mot auquel le second terme se rattache.

## Règle

!!! abstract "Norme"
    **CMP-1.** *quam* qui introduit le second terme d'une comparaison est `SCONJ` et dépend de ce second terme : en `case` si c'est un seul terme (CMP-2), en `mark` si c'est une proposition (CMP-3), comme tout introducteur ([GEN-11](principia.md#regle)). Il en va de même d'*atque* / *ac* après *alius*, *aliter*, *idem*, *aeque*, *par*, *similis*, *contra*, *perinde*, *proinde*, *pariter*, *secus*, *iuxta*, et d'*et* après les mêmes mots (*aeque et tu*). Dans *ac si* et *quam si*, les deux mots sont `mark` ([CIR-10](circumstantiales.md#regle)).

    **CMP-2.** Un second terme sans verbe est `obl:cmp`, qu'il soit un nominal (nom, pronom, adjectif substantivé) ou un groupe prépositionnel : *melior quam reditus*, *plus quam semel*. *quam* en est le `case`. Le terme garde le cas qu'il aurait dans la proposition. Les mots qui en dépendent lui restent rattachés. Pas d'`orphan`.

    **CMP-3.** Un second terme qui contient un verbe (fini, infinitif ou participe) est `advcl:cmp` : *maior quam putabam*. Il en va de même d'un second terme sans verbe qui garde deux constituants qui seraient chacun dépendants du verbe : *plus Caesar equitibus quam Pompeius peditibus ualebat* donne `advcl:cmp`, avec le reste promu selon l'ordre d'[ELL-1](ellipsis.md#regle) et les autres en `orphan`.

    **CMP-4.** L'ablatif de comparaison (*bove latior*, *luce clarius*) est `obl:cmp` du comparatif.

    **CMP-5.** Le second terme se rattache au mot qui porte le degré ou la comparaison :

    - le comparatif synthétique (*melior*, *latius*) ;
    - avec *magis*, *plus*, *minus*, *potius*, le mot que cet adverbe modifie (*magis idoneus quam…* : terme sous *idoneus*) ;
    - avec *malo*, *praestat*, le verbe lui-même ;
    - avec *alius*, *aliter*, *idem*, *par*, *similis*, *contra*, *pariter*, *secus* + *atque* / *quam*, le mot qui exprime l'identité ou la différence (*aliter ac putabam*, *idem sentio atque tu*). Après *perinde* et *proinde*, le second terme dépend du prédicat principal ([COR-3](correlatiuae.md#regle)).

    *prius… quam* et *ante… quam* ne relèvent pas de CMP-5 : ils introduisent une temporelle, `advcl` du prédicat principal, même séparés ([CIR-5](circumstantiales.md#regle)). Sans verbe, elle suit [CIR-6](circumstantiales.md#regle).

    **CMP-6.** La mesure de la différence (*multo maior*, *paulo ante*, *eo magis*) est `obl` du comparatif. Elle n'est pas `obl:cmp`. C'est un neutre à l'ablatif, et non un adverbe : *multo*, *tanto*, *quanto* et *aliquanto* sont `DET` (*multus*, *tantus*, *quantus*, *aliquantus*, [DET-1](determinans.md#regle)), *paulo* et *nimio* `ADJ` (*paulus*, *nimius*), *nihilo* `NOUN` (*nihilum*), comme *eo* et *quo* sont des formes de *is* et de *qui* ([COR-7](correlatiuae.md#regle)). Elle peut aussi dépendre de *malo* et de *praesto* (*multo malo*, *multo praestat*). Mais *longe* et l'accusatif figé *multum*, *aliquantum*, *paulum* sont des adverbes, `ADV` `advmod` (*longe melior*, *multum maior*, [LA-3](../lemmatisatio/aduerbia.md#regles)).

    **CMP-7.** *quam* qui n'introduit pas de second terme est `ADV` `advmod` du mot qu'il gradue : *quam* + superlatif (*quam maximas copias*, *quam primum*, *quam celerrime*), comme *quam* exclamatif ([INT-9](interrogatio.md#regle)). *quamuis* et *quamlibet* « aussi … qu'on voudra » devant un adjectif ou un adverbe (*quamuis multi*) sont aussi `ADV` `advmod`, quand on ne peut pas les remplacer par *quamquam* « bien que » ; sinon ils sont subordonnants ([CIR-2](circumstantiales.md#regle)). *mirum quam*, *mirum quantum*, *nimium quantum*, *incredibile quantum*, *immane quantum*, *sane quam*, *admodum quam*, *nimis quam*, *mire quam* « extrêmement » sont `fixed` ([FIX-2](fixed.md#regle)), et `advmod` du mot gradué.

    **CMP-8.** Nombre auprès d'un comparatif sans *quam*. Avec *maior*, *minor* (*maior annos sexaginta*, *minor annis uiginti*), le nom de mesure, à l'accusatif, à l'ablatif ou au génitif, est `obl:cmp` du comparatif : il dit la limite, comme le ferait *quam*, et non la différence (CMP-6). Avec *plus*, *amplius*, *minus*, *longius*, *propius*, c'est l'adverbe qui dépend du nombre ([PRE-4](praepositiones.md#regle)).

    **CMP-9.** Second terme sous une autre forme : datif (*nulli inferior*), génitif (latin tardif), groupe en *ab* (*alter ab illo*, *alius ab*), *prae* (*minoris prae illo*), *praeter*, *supra*, *ultra* (*praeter ceteros*, avec un degré). Il est `obl:cmp` du mot qui porte le degré ou la différence, comme l'ablatif (CMP-4), sauf le datif des adjectifs qui exigent ce cas au positif (*par*, *similis* : `obl:arg`, [OBQ-4](obliqui.md#regle)). Sans degré exprimé, le groupe prépositionnel est `obl`.

    **CMP-10.** Autres emplois de *quam*. Sans comparatif (*tacita bona est mulier quam loquens* « plutôt que »), le second terme dépend du mot auquel il s'oppose, avec les relations de CMP-2 et CMP-3. Deux comparatifs (*longior quam latior*) : le second est `obl:cmp` du premier. *potius quam ut*, *maior quam ut*, *maior quam qui* : la proposition est `advcl:cmp` du mot gradué, *quam* et *ut* en sont tous deux `mark`, et le relatif garde sa fonction.

    **CMP-11.** Mots qui renforcent un comparatif. *magis* superflu (*magis aptior*), *adhuc* et *iam* « encore » (*adhuc melior*) sont `ADV` `advmod` du comparatif ; *etiam* (*etiam maior*) est `advmod:emph` ([FOC-1](focus.md#regle)). *magis* et *potius* « plutôt » qui opposent deux termes sont `advmod` du terme préféré.

    **CMP-12.** Superlatif renforcé. Avec un verbe de possibilité (*quam maximas potest copias*), *quam* introduit une proposition : il est `SCONJ` `mark` de *potest*, qui est `advcl:cmp` du superlatif. Sans verbe, CMP-7 s'applique. *uel*, *etiam* devant un superlatif sont `advmod:emph`, *longe*, *multo* suivent CMP-6. *unus* « entre tous » (*iustissimus unus*) est `nummod` du superlatif. Le terme de référence est `obl` au génitif ([NOM-2](nomen.md#regle)), comme avec *ex*, *inter*, *ante*.

**Tests.** Un second terme sans verbe qui pourrait être un sujet ou un objet (*quam Pompeius*) reste un seul terme, donc CMP-2. On ne recrée pas de proposition. CMP-3 ne s'applique que si au moins deux constituants subsistent.

**Fondements.** Pinkster (II, ch. 20 ; § 14.1 (iii)) décrit la comparaison de degré comme une relation « entre deux constituants à l'intérieur de la même proposition ». Elle ressemble à la coordination, et le verbe est rarement exprimé après *quam* (§ 20.5). *atque* sert après les expressions d'identité et de différence (§ 20.6). L'ablatif de comparaison est réservé, pour l'essentiel, aux adjectifs et aux adverbes comparatifs (§ 20.7). Un terme seul n'est donc pas une proposition réduite : `obl:cmp`, et non `advcl:cmp`. UD dit la même chose : l'introducteur du second terme est `case` devant un groupe nominal et `mark` devant une proposition, d'où CMP-1. Les treebanks latins, eux, gardent `mark` et `advcl:cmp` dans les deux cas. UD rattache le second terme au mot qui porte le degré (en anglais, *than John* dépend de *taller*, et non de *more*). Le sous-type `obl:cmp` est celui de CIRCSE et d'UDante pour l'ablatif. *quam* + superlatif, *quamuis* et *quamlibet* « si … que ce soit » et les expressions comme *mirum quam* sont pour Pinkster des modificateurs de degré de l'adjectif (I, § 11.97–11.98 : *admodum quam saevos*, *mirum quam inimicus*). L'emploi concessif de *quamuis* en dérive (§ 11.97). D'où CMP-7. Pour Pinkster, *multo*, *paulo*, *tanto*, *quanto*, *aliquanto*, *nimio* et *nihilo* auprès d'un comparatif sont des adjectifs de quantité à l'ablatif de mesure, qui s'emploient aussi avec *malo*, *praesto* et *ante* (II, § 20.10 ; *On Latin Adverbs*, p. 14, sur *multo maius*). D'où CMP-6. *longe* y est un adverbe. *multum* (*multum maius*) est un adverbe dans *On Latin Adverbs* (p. 14) et un accusatif neutre dans II, § 20.10 ; la norme suit LA-3. PROIEL met *quam* + superlatif en `ADV` `advmod` (29 fois sur 37).

Pour les règles suivantes, Pinkster (II) : § 20.9, limite numérique (CMP-8) ; § 20.8, second terme au datif, au génitif ou sous préposition (CMP-9) ; § 20.5, 20.10–20.14 et 16.53, *quam* sans comparatif, double comparatif et *quam ut* (CMP-10) ; § 19.61 et 20.10, *magis* « plutôt » et *magis* superflu (CMP-11) ; § 20.31–20.32, superlatif renforcé (CMP-12). *mirum quantum* et ses variantes sont décrits en I, § 7.135, 10.65 et 11.98.

**Par rapport à adnotationes-latinae.** La norme est la même pour la relation du second terme (décision 33). Elle s'en écarte sur *quam* devant un seul terme : `case`, et non `mark` (22 décembre 2026), pour suivre UD. Elle précise le rattachement après *magis* (CMP-5), sur lequel CIRCSE (sur le verbe) et Perseus (sur le comparatif) divergent, et le seuil de la proposition elliptique (CMP-3).

## En bref

| Norme | *bove latior* (ablatif) | *melior quam reditus* (nom) | *magis … quam* (adverbe) |
|---|---|---|---|
| UD (règle générale) | `obl` ; sous-type `obl:cmp` propre au latin | `obl`, introducteur `case` ; la page latine a aussi `advcl:cmp` | — |
| [CIRCSE](../normes/circse.md) | **`obl:cmp`** | `advcl:cmp` (16), `obl:cmp` (2) ; *quam* SCONJ `mark` | terme sur **le verbe** |
| [Perseus](../normes/perseus.md) | `obl` | `advcl:cmp` ; *quam* SCONJ `mark` | terme sur le comparatif |
| [PROIEL (UD)](../normes/proiel-ud.md) | `obl` ou `obl:arg` | **terme sous *quam***, avec la relation de son cas (`nsubj`, `obj`, `obl`) ; *quam* ADV `advmod` du comparatif | terme sous *quam* |
| [ITTB](../normes/ittb.md) | `obl` | `advcl:cmp` ; *quam* SCONJ `mark` | terme sur le comparatif |
| [LLCT](../normes/llct.md) | (2 occurrences) | (1 occurrence, `nmod`) | — |
| [UDante](../normes/udante.md) | **`obl:cmp`** (22 contre 6 `obl`) | `advcl:cmp` ; *quam* SCONJ `mark` | terme sur le verbe |
| [LDT](../normes/ldt.md) | `ADV` | *quam* `AuxC` sous le comparatif, terme `ADV` (ou `SBJ`, `OBJ`) sous *quam* | sous *quam* |
| [PROIEL](../normes/proiel.md) | `obl` | *quam* `obl` du comparatif, terme `comp` (proposition) ou de la fonction de son cas | sous *quam* |
| [adnotationes-latinae](../normes/adnotationes.md) | `obl:cmp` | **`obl:cmp`** (décision 33) ; proposition `advcl:cmp` ; *quam* SCONJ `mark` | non précisé |

### Points de divergence

- **Le second terme nominal : `advcl:cmp` ou `obl:cmp`.** Après *quam*, le nom s'accorde en cas avec le premier terme (*melius exilium est quam reditus*) : on peut y voir une proposition elliptique (*quam reditus [est]*) ou un simple constituant. Les quatre treebanks UD qui ont le sous-type choisissent la proposition : `advcl:cmp`, même sans verbe (CIRCSE 16 fois sur 18, Perseus, ITTB, UDante). CIRCSE ne réserve `obl:cmp` qu'à l'ablatif. La norme adnotationes-latinae fait l'inverse pour le nom (décision 33 : `obl:cmp`), ce qui la sépare de CIRCSE ; c'est aussi la lecture de Pinkster, pour qui le verbe est « très rarement » exprimé après *quam*.
- **L'ablatif de comparaison.** CIRCSE et UDante le marquent `obl:cmp` ; Perseus, ITTB et PROIEL le laissent en `obl` (le LDT l'annotait `ADV`), et PROIEL en fait souvent un complément régi (`obl:arg`, 56 fois). L'ablatif de comparaison se distingue d'un ablatif ordinaire par la seule présence du comparatif : la mesure de la différence (*multo maior*, *eo magis*) n'est pas un second terme et reste `obl`.
- **Le rattachement.** Quand le comparatif est un adjectif (*latior*, *nobiliori*), tous rattachent le second terme à l'adjectif. Quand c'est un adverbe (*magis*, *potius*, *patientius*), CIRCSE et UDante rattachent le terme au verbe que l'adverbe modifie (CIRCSE 13 fois sur 17, UDante 18 sur 29), Perseus et ITTB à l'adverbe lui-même.
- **PROIEL.** Le format d'origine fait de *quam* la tête du second terme, lui-même analysé comme une proposition (`comp`) ou selon son cas. La conversion garde cette structure : *quam* est un adverbe (`advmod`) du comparatif et le terme dépend de lui en `nsubj`, `obj`, `obl` ou `ccomp`. Le second terme n'y est donc jamais marqué comme tel.
- ***quam* dans les autres emplois.** *quam* exclamatif ou interrogatif (*quam pulcher !*), *quam* + superlatif (*quam primum*), *tam … quam* (égalité) et *priusquam*, *postquam* ne sont pas comptés ici. *tam … quam* soulève la même question que l'inégalité.

## Fréquences

Chaque *quam* qui suit, à six mots au plus, un comparatif (forme en `Degree=Cmp`, ou *magis*, *plus*, *potius*, *prius*, *malo*, *minus*, *amplius*), sauf s'il précède un superlatif ; chaque ablatif sans préposition qui dépend d'un adjectif ou d'un adverbe au comparatif, hors ablatifs de mesure (*multo*, *paulo*, *eo*, *quo*, *tanto*, *quanto*, *nihilo*). Analyse : pour *quam*, forme du second terme (nom ou proposition), relation de *quam*, relation du terme et mot auquel il est rattaché ; pour l'ablatif, sa relation.

--8<-- "comparatio-frequences.fr.md"

## Exemples

Les mots en couleur sont le second terme et le comparatif (et *quam*). Les deux derniers exemples montrent, dans CIRCSE, un second terme nominal en `advcl:cmp` rattaché au verbe, puis l'un des deux seconds termes en `obl:cmp`.

--8<-- "comparatio-exemples.fr.md"
