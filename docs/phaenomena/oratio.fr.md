# Discours rapporté

*Ante hos sex menses male, ait, dixisti mihi*, *Melibeus ait : « Tu… habebis ? »*, *Regem appellas, inquam* : le latin rapporte des paroles de deux façons. Le discours direct reproduit les mots prononcés. Le discours indirect les met dans la dépendance d'un verbe de parole ou de pensée, le plus souvent sous la forme d'une infinitive. Pinkster (*Oxford Latin Syntax* II, § 14.25) note que le discours direct n'est pas lié syntaxiquement au verbe qui l'introduit, alors que le discours indirect en est l'objet. UD doit pourtant rattacher le discours au reste de la phrase. Le discours dépend-il du verbe de parole (`ccomp`, `ccomp:reported`), ou le verbe du discours (`parataxis`, `parataxis:reporting`) ? Et la réponse dépend-elle de la place du verbe, avant le discours, après lui ou en incise ?

## Règle

!!! abstract "Norme"
    **OR-1.** Le discours direct dépend du verbe de parole en `ccomp:reported`, quelle que soit la place du verbe : avant le discours, après lui ou en incise. Ce verbe peut être *inquam*, *aio*, *dico*, *respondeo*, *clamo*, *exclamo*, *for*, *interrogo*, etc. La tête du discours est le prédicat de sa première proposition. Si le verbe de parole lui-même manque (*Tum Scipio : « Atqui nactus es… »*), le reste promu (*Scipio*) est la racine selon [ELL-1](ellipsis.md#regle), et le discours en dépend en `parataxis` ([CO-5](coordinatio.md#regle)), et non en `orphan`. Si le discours n'a pas de verbe, sa tête est le reste promu selon [ELL-1](ellipsis.md#regle). Exemples : *Ante hos sex menses male, ait, dixisti mihi* (*dixisti* `ccomp:reported` de *ait*), *Melibeus ait : « Tu… habebis ? »*.

    **OR-2.** Avec un verbe de parole passif ou impersonnel (*dictum est*, *scriptum est*, *legitur*, *dicitur*), le discours direct est `csubj:reported`.

    **OR-3.** Le verbe de parole et la première phrase du discours forment un seul arbre, même si un deux-points les sépare. Les phrases suivantes du discours sont des arbres distincts, chacune avec sa racine. Une nouvelle incise (*inquit*) dans l'une d'elles la gouverne à son tour selon OR-1. Dans la première phrase, les propositions qui suivent la première se rattachent à elle selon [CO-1 et CO-5](coordinatio.md#regle).

    **OR-4.** Un verbe d'opinion, de demande ou de perception employé en parenthèse dépend du prédicat de la proposition en `parataxis:reporting`. C'est le cas de *credo*, *opinor*, *puto*, *quaeso*, *precor*, *obsecro*, *oro*, *spero*, *scio*, *uideo* quand ils ne régissent pas de proposition : *parce, precor*, *Perlege, deprecor, Fortuitorum Remedia*.

    **OR-5.** Un mot qui prépare le discours (*hoc*, *haec*, *sic*, *ita*) garde sa relation : `obj` pour *hoc*, `advmod` pour *sic*. Le discours reste `ccomp:reported` du verbe (*sic hoc respondit : « … »*).

    **OR-6.** Discours indirect :

    - l'infinitive est `ccomp` ([ACI-1](accusativus-cum-infinitivo.md#regle)), et les subordonnées qu'elle contient gardent leurs relations ordinaires ;
    - le discours indirect libre, sans verbe introducteur dans la phrase (*quae si fecisset, Pompeium in Hispanias iturum*), a pour racine son infinitif ([ACI-5](accusativus-cum-infinitivo.md#regle)), avec l'accusatif en `nsubj` ;
    - une phrase d'ordre au subjonctif dans le discours indirect (*Caesar in Galliam reverteretur*) a pour racine son verbe.

    **OR-7.** Une citation employée comme un nom (*hoc ipsum « honeste, sapienter, iuste »*) reçoit la relation de sa fonction (`nsubj`, `obj`, `nmod`). *hoc* en est le `det`. Sa structure interne est gardée.

**Tests.**

1. Verbe de parole (OR-1) ou parenthèse (OR-4) ?
    - Un verbe qui introduit des paroles citées, de soi ou d'autrui, est un verbe de parole : *ait*, *inquit*, *inquam*, *dixit*, *respondit*.
    - Un verbe à la première personne du présent qui modalise l'énoncé sans en introduire est une parenthèse (*credo*, *quaeso*, *precor*) : on peut le supprimer sans que l'énoncé cesse d'être une affirmation, une question ou un ordre du locuteur.
    - *inquam* relève toujours d'OR-1.
2. Discours direct ou discours indirect ?
    - Le discours indirect est subordonné : infinitive, ou conjonction (*quod*, *ut*, *ne*), ou subjonctif d'une interrogative indirecte.
    - Le discours direct garde la forme d'une phrase indépendante : indicatif, impératif, vocatif, interjection, première et deuxième personnes du locuteur cité.
    - Une proposition à l'indicatif sans conjonction après *dico* est un discours direct.

**Fondements.** Pinkster (II, § 14.25) distingue le discours direct, qu'il juge « not syntactically related » au verbe de parole, du discours indirect, qui en est l'objet. Le discours n'est donc pas un reste de ce verbe quand il manque (*Tum Scipio : Atqui…*, Cic. *Rep.* 1.14, cité en II, § 19.67), d'où `parataxis`. Il ajoute qu'un *hoc* peut préparer le discours direct (OR-5). Il décrit aussi le discours indirect libre, sans verbe introducteur (OR-6). Il traite à part l'emploi en parenthèse des verbes de perception, de pensée et de communication (*opinor*, *credo*, *quaeso* : II, § 22.46), qui sert à modaliser l'énoncé (OR-4). Il traite enfin les citations employées comme sujet ou objet (I, § 9.8 : OR-7). Il ne range pas *inquit* parmi ces parenthèses.

UD doit faire entrer le discours direct dans l'arbre. Deux pages donnent la règle :

- La page générale d'UD (`ccomp`, « Reported speech ») met le discours en `ccomp` quand le verbe est avant ou après lui. Elle le fait tête, avec le verbe en `parataxis`, quand le verbe l'interrompt.
- La page latine d'UD (`ccomp:reported`, depuis la version 2.10) traite le discours rapporté de façon « cohérente » comme le complément du verbe de parole. Elle réserve `parataxis:reporting` au verbe en incise « qui reste à l'arrière-plan » (*deprecor*).

La norme suit la page latine : le sous-type `:reported` signale que ce complément n'est pas un objet ordinaire, ce qui rejoint la remarque de Pinkster. C'est aussi le seul choix qui ne dépend pas de la place du verbe, qui ne se décide pas toujours (*audior, uates ait, rata uerba fudi* : incise ou verbe qui suit ?). C'est la pratique de CIRCSE (9 sur 9) et d'UDante (77 %).

**Par rapport à adnotationes-latinae.** **Écart validé** (11 décembre 2026) : OR-1 s'écarte de la décision 35. Elle fait d'*inquit* et d'*ait* en incise une `parataxis:reporting` du discours, ce qui n'est pas la pratique de CIRCSE. La décision 36 (verbe qui précède : `ccomp:reported`) est reprise et étendue à toutes les positions. OR-4 donne à `parataxis:reporting` le sens que lui donnent CIRCSE et la page latine d'UD : la parenthèse.

## En bref

| Norme | *dixisti, ait* (verbe en incise ou après) | *ait : « … »* (verbe avant) | *credo*, *precor* en parenthèse |
|---|---|---|---|
| UD (page générale) | discours tête, verbe `parataxis` | discours `ccomp` | `parataxis` |
| UD (page latine, v2.10) | discours `ccomp:reported` du verbe | discours `ccomp:reported` | `parataxis:reporting` |
| [CIRCSE](../normes/circse.md) | **discours `ccomp:reported`** (*audior… ait*) | `ccomp:reported` | `parataxis:reporting` (*parce, precor*) |
| [Perseus](../normes/perseus.md) | **verbe `parataxis`** du discours | discours `ccomp` | `parataxis` |
| [PROIEL (UD)](../normes/proiel-ud.md) | verbe `parataxis` du discours | **discours dans une autre phrase** (*ait illis* seul) | `parataxis` |
| [ITTB](../normes/ittb.md) | rare ; verbe `parataxis` | discours `ccomp` ; `csubj:pass` après *dicitur* | `parataxis` (`parataxis:rep`, ancien nom) |
| [LLCT](../normes/llct.md) | — | (1 cas) | — |
| [UDante](../normes/udante.md) | discours `ccomp:reported` | **`ccomp:reported`** ; `csubj:reported` après *dictum est* | `parataxis:reporting` (*deprecor*) |
| [LDT](../normes/ldt.md) | discours `PRED`, verbe rattaché en `ExD` | verbe `PRED`, discours `OBJ` | |
| [PROIEL](../normes/proiel.md) | verbe `parpred` (prédicat en parenthèse) | **discours sans lien** avec le verbe : deux `pred` | `parpred` |
| [adnotationes-latinae](../normes/adnotationes.md) | discours tête, *inquit* `parataxis:reporting` (décision 35) | discours `ccomp:reported` (décision 36) | non précisé |

### Points de divergence

- **La place du verbe.** La page générale d'UD et Perseus changent d'analyse selon que le verbe interrompt le discours ou non. Dans Perseus, le verbe en incise est `parataxis` du discours dans 49 % des cas (*Ante hos sex menses male, ait, dixisti mihi*), alors que le verbe qui précède ou qui suit le gouverne en `ccomp` (29 %) ou en `obj`. Le LDT faisait déjà ce partage : le discours est `OBJ` d'*inquit* quand le verbe est avant ou après lui, et *inquit* est rattaché au discours en `ExD` quand il est inséré (28 cas). CIRCSE et UDante ne regardent pas la place du verbe : le discours est toujours `ccomp:reported`.
- **Deux phrases au lieu d'une (PROIEL).** Dans le format d'origine de PROIEL, le discours direct n'est pas rattaché au verbe de parole. Il a son propre prédicat (`pred`), et *inquam* en incise est un prédicat en parenthèse (`parpred`, 29 cas). Dans le Nouveau Testament, *ait illis* et la réplique forment même deux phrases distinctes. La conversion garde ce découpage : 62 % des *ait* et *inquit* de PROIEL n'ont pas de discours dans leur phrase (*quos cum videret Iesus indigne tulit et ait illis*). PROIEL suit ainsi à la lettre la remarque de Pinkster : le discours direct n'est pas lié au verbe.
- **Les sous-types.** `ccomp:reported`, `csubj:reported` et `parataxis:reporting` ne sont employés que par CIRCSE et UDante (166 `ccomp:reported` dans UDante). ITTB garde l'ancien nom `parataxis:rep` (2 cas), que la version 2.10 d'UD a remplacé par `ccomp:reported` et `csubj:reported`. Il emploie le plus souvent `ccomp`, et `csubj:pass` après *dicitur* (*dicitur enim prou. 3-19 dominus sapientia fundauit terram*).
- **`parataxis:reporting` n'a pas le même sens partout.** Pour CIRCSE et la page latine d'UD, c'est la parenthèse (*precor*, *deprecor*). Pour la décision 35 d'adnotationes-latinae, c'est *inquit* en incise.

## Fréquences

Chaque occurrence d'*inquam* ou d'*aio*, et de *dico*, *respondeo*, *clamo*, *exclamo*, *conclamo*, *intono*, *for*, *loquor*, *interrogo*, *inclamo* devant une proposition à l'indicatif ou à l'impératif sans conjonction. Un verbe qui régit une infinitive ou une conjonction (discours indirect) est laissé de côté, de même qu'une relative sans antécédent (*quod dicit*). Analyse :

- le discours dépend du verbe, et l'on note sa relation ;
- le verbe dépend du discours, et l'on note la relation du verbe ;
- ou bien, pour *inquam* et *aio* seulement, la phrase ne contient pas de discours.

--8<-- "oratio-frequences.fr.md"

## Exemples

Les mots en couleur sont le verbe de parole et la tête du discours. Les deux derniers exemples montrent deux incises traitées autrement. Dans Perseus, *inquit*, placé après le premier mot du discours, le gouverne pourtant en `ccomp` (*Hominem inquit quaero*). Dans PROIEL, *inquam* en incise est `parataxis` du discours.

--8<-- "oratio-exemples.fr.md"
