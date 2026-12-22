# Ellipse du verbe

*Libera patriam metu, luctu parentes* ; *lamenta ac lacrimas cito, dolorem et tristitiam tarde ponunt* : dans une coordination, le verbe n'est souvent écrit qu'une fois. Le membre qui l'a perdu (le *gapping* de la grammaire anglaise) garde des restes, ici *luctu* et *parentes*, qui n'ont plus de tête. Le latin, qui place volontiers le verbe en fin de phrase, l'omet aussi **dans le premier membre**, et non seulement dans les suivants.

## Règle

!!! abstract "Norme"
    **ELL-1.** Quand un verbe plein manque, on promeut l'un des restes au rang de tête. On choisit le premier disponible dans cet ordre : `nsubj` > `obj` > `obl:arg` > `obl` > `advmod` > `csubj` > `xcomp` > `ccomp` > `advcl` > `dislocated` > `vocative`. C'est l'ordre d'UD. À rang égal, on prend le reste le plus à gauche. Les autres restes dépendent du reste promu en `orphan`. Les mots-outils et les marges (`cc`, `mark`, `discourse`, `punct`) en dépendent avec leur relation ordinaire. Le reste promu prend la relation qu'aurait eue le verbe (`conj`, `advcl`, racine…).

    **ELL-2.** L'ordre des membres décide de la structure, non la présence du verbe. Si le verbe n'est écrit que dans le second membre (*partem tributorum Sarmatae, partem Quadi… imponunt*), le premier membre, sans verbe, est la tête de la coordination. Le membre qui contient le verbe en dépend en `conj`.

    **ELL-3.** ELL-1 s'applique aussi hors de la coordination : réponse, phrase isolée, subordonnée de manière (*sicut…*, *ut…*). Seule exception : la comparaison de degré à un seul terme (*melior quam reditus*) n'est pas une ellipse, voir [CMP-2](comparatio.md#regle).

    **ELL-4.** Si le verbe absent est *sum*, on applique la règle de la proposition sans verbe ([SV-1](sine-verbo.md#regle)), et non ELL-1.

    **ELL-5.** Génitif d'un nom de divinité sans nom tête (*ad Dianae*, *a Vestae*, « au temple de ») ou de propriétaire (*in Quintiliorum*, « dans le domaine de ») : on ne restitue pas *aedem* ([GEN-7](principia.md#regle)). Le génitif est la tête du groupe et garde `Case=Gen`. Il prend la relation qu'aurait le nom absent (`obl:lmod` pour un lieu, [LT-1](loca-tempora.md#regle)), et la préposition est son `case`.

**Tests.** Un mot n'est un reste que s'il dépendrait du verbe absent. Un discours direct n'en est pas un : il est `parataxis` du reste promu ([OR-1](oratio.md#regle)). Un dépendant d'un reste garde sa tête : dans *partem tributorum*, *tributorum* reste `nmod` de *partem*. Une conjonction de coordination (`cc`) se rattache au reste promu de son membre.

**Fondements.** Ce sont les règles d'UD pour l'ellipse : promotion selon l'ordre de la hiérarchie des fonctions (avec `obl:arg` à la place d'`iobj`), `orphan` pour les autres restes. Pinkster (II, ch. 19) décrit la coordination comme la jonction de constituants de même niveau, dont le second peut être réduit. La norme ne recrée pas le verbe, comme le fait PROIEL dans son format d'origine. Elle ne garde pas non plus sa trace dans une étiquette, comme le suffixe `ExD` du LDT. UD exige un arbre sans nœud vide. Pinkster décrit les génitifs de noms de dieux employés sans le nom du temple, le plus souvent après une préposition (I, § 11.20 : *ubi ad Dianae veneris*), d'où ELL-5.

**Par rapport à adnotationes-latinae.** La norme est la même (décision 50). Elle y ajoute l'ordre complet de promotion et l'exception de la comparaison.

## En bref

| Norme | Membre elliptique | Restes | Verbe absent du premier membre |
|---|---|---|---|
| UD (règle générale) | le reste le plus central (sujet > objet > oblique) est promu tête | les autres restes en `orphan` de ce reste | le premier membre, tête promue, porte la coordination ; le membre qui a le verbe en dépend en `conj` |
| [CIRCSE](../normes/circse.md) | règle UD | `orphan` | règle UD (Tacite) |
| [Perseus](../normes/perseus.md) | presque jamais `orphan` (8 cas) : les restes sont rattachés en `conj`, `parataxis`… | | |
| [PROIEL (UD)](../normes/proiel-ud.md) | règle UD, appliquée aussi **hors coordination** (*non in die festo* : verbe sous-entendu d'après le contexte) | `orphan` | règle UD |
| [ITTB](../normes/ittb.md) | règle UD, très employée aussi dans les comparatives (*sicut…*) en `advcl` | `orphan` | presque jamais |
| [LLCT](../normes/llct.md) | rare (14 cas) | `orphan` | — |
| [UDante](../normes/udante.md) | règle UD | `orphan` | règle UD |
| [LDT](../normes/ldt.md) | pas de nœud vide : les restes sont rattachés au nœud supérieur (coordination, racine) avec le suffixe `ExD` | `SBJ_ExD_PRED`, `OBJ_ExD_PRED`… | même traitement |
| [PROIEL](../normes/proiel.md) | un **nœud vide ∅V**, tête du membre ; les restes en dépendent avec leur vraie relation (`sub`, `obj`, `adv`) | relation ordinaire | même traitement |
| [adnotationes-latinae](../normes/adnotationes.md) | règle UD (décision 50) | `orphan` | règle UD, comme CIRCSE (décision 50 précisée) |

UD n'ajoute pas de nœud pour le verbe absent dans l'arbre de base : il élit l'un des restes, et `orphan` signale que les autres ne dépendent pas vraiment de lui. PROIEL, à l'inverse, rétablit le verbe, et le LDT garde sa trace dans le suffixe `ExD` (*external dependency*).

### Points de divergence

- **Verbe absent du premier membre.** Dans *partem tributorum Sarmatae, partem Quadi… imponunt*, seul le second membre a son verbe. UD et CIRCSE font du premier membre, privé de verbe, la tête de toute la phrase : *Sarmatae* est racine, le premier *partem* son `orphan`, et *imponunt* est `conj` de *Sarmatae*. La structure suit l'ordre des membres, non la présence du verbe. Ce cas est propre à la prose : dans CIRCSE, 18 des 54 propositions elliptiques de Tacite sont des premiers membres, contre une seule des 54 de Sénèque, où le verbe manque presque toujours dans un membre suivant.

  | Phrase (Tacite) | Racine | `orphan` | Verbe |
  |---|---|---|---|
  | *raro armis nostris, saepius pecunia iuuantur* | *armis* | *raro* | *iuuantur* `conj` |
  | *iuxta Hermunduros Naristi ac deinde Marcomani et Quadi agunt* | *Naristi* | *Hermunduros* | *agunt* `conj` |
  | *ita sede finibusque in sua ripa, mente animoque nobiscum agunt* | *ripa* | *ita*, *sede* | *agunt* `conj` |

- **Fréquence.** `orphan` est rare dans les treebanks convertis du LDT (Perseus, LLCT), dont le format ne distinguait pas l'ellipse par un nœud. Il est courant dans PROIEL, dont les nœuds vides ∅V (3 007 dans le treebank d'origine) deviennent des restes promus, et dans UDante (7,2 propositions elliptiques pour 1 000 mots). Dans CIRCSE, il est quatre fois plus fréquent chez Tacite que chez Sénèque (9,5 contre 2,3 propositions elliptiques pour 1 000 mots).

- **Ellipse hors coordination.** PROIEL rétablit un verbe chaque fois que la phrase en suppose un, y compris dans une réponse ou une phrase isolée (*Petrus autem ad eam* ; *non in die festo, ne…*). La conversion en fait un reste promu racine sans membre coordonné : c'est l'analyse la plus fréquente de PROIEL (39 %), rare ailleurs.

- **Comparatives.** Dans ITTB, près d'une proposition elliptique sur trois est une subordonnée (`advcl`, `advcl:cmp`), introduite surtout par *sicut* (234 cas sur 368), puis *ut* et *quam*.

## Fréquences

Chaque mot qui a au moins un dépendant `orphan`, c'est-à-dire chaque proposition elliptique, avec sa place : premier membre (racine qui a un `conj`), membre suivant (`conj`), proposition seule (racine sans `conj`) ou autre relation.

--8<-- "ellipsis-frequences.fr.md"

## Exemples

Les mots en couleur sont le reste promu tête et ses `orphan`. Le dernier exemple, tiré de la *Germanie*, montre un verbe absent du premier membre.

--8<-- "ellipsis-exemples.fr.md"
