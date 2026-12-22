# Complément d'agent

*a nemine iudicatur*, *uentis agitata*, *mihi faciendum est* : celui ou ce qui fait l'action d'un verbe passif s'exprime par *a/ab* et l'ablatif, par l'ablatif seul pour une force ou une chose, et par le datif auprès de l'adjectif verbal. UD offre le sous-type `obl:agent`, que tous les treebanks n'emploient pas. Reste à savoir lesquelles de ces trois constructions il couvre.

## Règle

!!! abstract "Norme"
    **AG-1.** Le complément en *a/ab* + ablatif d'un verbe passif ou d'un adjectif verbal (*a te faciendum*) est `obl:agent` s'il désigne celui qui serait le sujet du verbe actif (*a me factum*, *a Caesare uictus*). *a/ab* est `case`.

    **AG-2.** Le datif d'agent est `obl:agent`, avec l'adjectif verbal (*mihi faciendum est*) et avec le parfait passif (*mihi consilium captum est*).

    **AG-3.** L'ablatif sans préposition d'une chose qui agit, cause ou moyen, est `obl`, même sous un passif : *uentis agitata*, *iugo premitur*, *fame interierunt*.

    **AG-4.** L'origine après *natus*, *ortus* ou *genitus* (*Ioue natus*, *ab Hercule ortus*) est `obl`. L'éloignement ou la séparation en *a/ab* sous un passif (*a Sarmatis separatur*) est `obl` ou `obl:lmod` ([LT-1](loca-tempora.md#regle)).

    **AG-5.** *per* + accusatif d'une personne, qui désigne l'intermédiaire par lequel l'action se fait, est `obl`, jamais `obl:agent`, même sous un passif (*per exploratores Caesar certior factus est*, *quod dictum est a Domino per prophetam*). Cela vaut aussi quand le groupe en *per* désigne le responsable de l'action (*factae per Caesarem*). *per* est `case`.

    **AG-6.** *a/ab* + ablatif hors du passif. Avec un verbe actif ou déponent de sens passif (*pereo*, *intereo*, *occido*, *cado*, *morior*, *uapulo*, *ueneo*, *fio*), le nom d'une personne est `obl:agent` (*perire ab hoste*), celui d'une chose `obl` (*interire ab ardore*, AG-3). Avec un adjectif (*a me pudica est*), le groupe est `obl`. Avec un nom verbal (*declaratio a populo*), il est `nmod` ([NOM-1](nomen.md#regle)).

**Tests.** On met la phrase à l'actif. Si le complément devient le sujet (*Caesar uicit*), on applique AG-1 ou AG-2. Sinon, on applique AG-3 ou AG-4. Un ablatif sans préposition n'est jamais `obl:agent`, même s'il désigne une personne. Un groupe en *per* ne l'est jamais non plus, même si le test le ferait sujet de l'actif (*exploratores Caesarem certiorem fecerunt*) : seuls *a/ab* et le datif marquent l'agent (AG-5).

**Fondements.** Pinkster (I, § 5.8) oppose l'agent, marqué par *ab* + ablatif et, avec des restrictions, par le datif, à la cause, marquée par l'ablatif sans préposition : *ventisque fluctibusque iactatae*, *interierint fame*. L'origine (*natus*) relève pour lui des verbes de descendance (I, § 4.45). Le groupe en *per* + accusatif d'une personne désigne d'ordinaire un « agent intermédiaire » (I, § 5.9 : *per monitorem appellandi sunt*) ; Pinkster le range avec les instruments, *per* « par l'entremise de » (I, § 10.53 : *seu qui ipse ambissit seu per internuntium*). Il note qu'il désigne parfois le responsable lui-même (*factae per Caesarem*, Caes. *Civ.* 2.5.1), et que cet emploi devient courant en latin tardif. La norme ne suit pas cette nuance de sens. Elle s'en tient au marquage : *a Domino per prophetam* (Mt 1.22) montre les deux rôles dans une même proposition, et l'agent est alors le seul groupe en *a/ab*. UD propose le sous-type `obl:agent` pour l'agent du passif. PROIEL et ITTB le réservent à *a/ab* (et au datif) : ils suivent ainsi la distinction de Pinkster.

AG-6 suit I, § 5.8, qui étend *ab* aux procès et états non passifs (*Alii a latronibus… dicebant*, sous-entendu *mortuum*, Cic. *Fam.* 15.17.2), à l'adjectif (*tam a me pudica est*, Pl. *Cur.* 51) et, rarement, au nom verbal (Cic. *Sest.* 122).

**Par rapport à adnotationes-latinae.** La norme est la même pour AG-1 et AG-2 (décision 34). AG-5 ne s'en écarte pas : la décision 105 laisse l'instrument et le moyen en `obl`, et ne nomme pas *per*. **Écart validé** (11 décembre 2026) : elle s'en écarte pour AG-3 et AG-4. CIRCSE et la décision 105 donnent `obl:agent` à l'ablatif d'une force et au parent après *natus*. La présente norme suit Pinkster : l'ablatif sans préposition est une cause (`obl`). C'est aussi un critère formel, alors que la frontière entre force et instrument dépendait du sens.

## En bref

| Norme | *a me factum* | *uentis agitata* (force) | *mihi faciendum est* |
|---|---|---|---|
| UD (règle générale) | `obl:agent` (sous-type facultatif) ou `obl` | `obl` | `obl` ou `obl:agent` |
| [CIRCSE](../normes/circse.md) | `obl:agent` | **`obl:agent`** (106), `obl` pour l'instrument (236) | `obl:agent` |
| [Perseus](../normes/perseus.md) | `obl` (pas de sous-type) | `obl` ou `obj` | `obl` |
| [PROIEL (UD)](../normes/proiel-ud.md) | **`obl:agent`** (de `ag`) | `obl` (`obl:agent` 27 fois) | `obl:agent` (43) ou `obl:arg` |
| [ITTB](../normes/ittb.md) | **`obl:agent`** (85 %) | `obl` (`obl:agent` 15 fois) | `obl:arg` |
| [LLCT](../normes/llct.md) | **`obl:arg`** (99 %) | `obl` | `obl:arg` |
| [UDante](../normes/udante.md) | `obl:agent`, `obl` ou `obl:arg` | `obl:agent` (83) ou `obl` (115) | `obl:arg` ou `obl` |
| [LDT](../normes/ldt.md) | `OBJ` sous `AuxP` (44 sur 50) | `ADV` ou `OBJ` | `OBJ` |
| [PROIEL](../normes/proiel.md) | `ag` sur la préposition | `ag` (rare) | `ag` |
| [adnotationes-latinae](../normes/adnotationes.md) | `obl:agent` | `obl:agent` (décision 105) | `obl:agent` (décision 34) |

### Points de divergence

- **Sous-type ou non.** Perseus n'a pas d'`obl:agent` : son agent est un simple `obl`, que le LDT annotait `OBJ` (44 compléments en *a/ab* sur 50 sous un passif). LLCT, qui a le sous-type, ne l'emploie que 2 fois. Il range l'agent avec les compléments régis (`obl:arg`), y compris dans les formules des chartes (*a me factum*, *rogatus a*). Avec PROIEL et ITTB, la distinction est nette : l'`ag` du format d'origine devient `obl:agent`.
- ***a/ab* n'est pas toujours l'agent.** Sous un passif, *a/ab* marque aussi la séparation ou l'origine (*a Sarmatis separatur*, *ab inferis reuersus*). Dans CIRCSE, 10 compléments en *a/ab* sur 23 sont des agents ; les autres sont `obl:lmod`, `obl:arg` ou `obl`. Dans PROIEL, 28 % restent `obl` (`obl` ou `adv` dans le format d'origine).
- **L'ablatif d'une force.** CIRCSE donne aussi `obl:agent` à l'ablatif sans préposition d'une chose qui agit (*deserta uento*, *iugo premitur*, *manu* 10 fois) et au parent après *natus* (*Ioue natus*, 8 fois sur 12). C'est le gros de ses agents : 112 de ses 138 `obl:agent` sont des ablatifs sans préposition. L'instrument et le moyen restent `obl`, deux fois plus nombreux (236). UDante suit la même voie (83 `obl:agent`, 115 `obl`). PROIEL et ITTB réservent presque toujours le sous-type au complément en *a/ab* et laissent l'ablatif seul en `obl`.
- ***per* + personne.** Sous un passif, le groupe en *per* reste presque partout `obl`. PROIEL le met 14 fois en `obl:agent` (*quod dictum est per prophetas*), UDante 4 fois et ITTB une fois, contre 91, 66 et 855 `obl` pour *per* + nom propre ou pronom.
- **Le datif d'agent.** CIRCSE et PROIEL le mettent en `obl:agent` ; ITTB, LLCT et UDante en `obl:arg`, comme un datif régi ; Perseus en `obl`.
- **adnotationes-latinae** suit CIRCSE sur les trois points (décisions 34 et 105). Pour l'ablatif sans préposition, la frontière entre la force et l'instrument est une question de sens : la chaîne ne la tranche pas par une règle.

## Fréquences

Chaque complément nominal d'un verbe au passif introduit par *a* ou *ab* (`a/ab`) ; chaque datif sans préposition d'un adjectif verbal construit avec *sum* (`Dat`) ; chaque ablatif sans préposition que le treebank marque `obl:agent` (`Abl`). Analyse : construction et relation du complément.

--8<-- "agens-frequences.fr.md"

## Exemples

Les mots en couleur sont le complément et le verbe. Le dernier exemple montre un agent en *a/ab* dans CIRCSE, dont la plupart des agents sont des ablatifs seuls.

--8<-- "agens-exemples.fr.md"
