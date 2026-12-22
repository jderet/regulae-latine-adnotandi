# Négation

*non metuens*, *haud dubie*, *ne feceris*, *ne epistula quidem*, *nec… nec*, *nemo*, *nihil*, *numquam* : le latin nie une proposition ou un seul constituant. Il le fait par un adverbe de négation (*non*, *haud*, *ne*), par une conjonction négative (*nec*, *neque*, *neue*), par un mot négatif (*nemo*, *nihil*, *nullus*, *numquam*) ou par un subordonnant négatif (*ne*, *quin*, *quominus*). UD donne aux négateurs le trait `Polarity=Neg`, et la plupart des treebanks latins emploient la relation `advmod:neg`. Ils s'accordent sur *non*. Ils divergent sur la catégorie (`PART` ou `ADV`), sur le rattachement de la négation locale, et sur *ne* et *nec*.

## Règle

!!! abstract "Norme"
    **NEG-1.** *non*, *haud* et l'adverbe *nē* (prohibitif, et premier élément de *ne… quidem*) sont `PART`, avec le trait `Polarity=Neg`, et dépendent du mot qu'ils nient en `advmod:neg`.

    **NEG-2.** Négation de proposition : quand la négation porte sur l'ensemble de la proposition, le négateur dépend du prédicat. C'est le verbe, ou le prédicat nominal dans une phrase à copule ([COP-1](copula.md#regle)). Ainsi, dans *in deo non sunt accidentia*, *non* dépend de *sunt*. Négation locale : quand la négation porte sur un seul constituant, le négateur dépend de ce constituant (*non magnum modum agri*, *non omnino*, *haud dubie*, *non uxor marito sed uxori maritus*). On ne déplace pas la négation selon le sens. Dans *non puto esse uenales*, la négation qui « monte » de l'infinitive reste sur *puto*, où elle est écrite.

    **NEG-3.** *nē* adverbe et *nē* conjonction sont deux mots, avec le même lemme *ne*. Dans une proposition indépendante ou principale de volonté (*ne feceris*, *ne timete*, *tu ne cede malis*), *ne* est l'adverbe `PART` `advmod:neg` du prédicat (NEG-1). Dans une proposition subordonnée qu'il introduit (*timeo ne*, *ne uideretur*), *ne* est `SCONJ` `mark` ([UT-1](ut-completiva.md#regle), [CIR-2](circumstantiales.md#regle)). L'enclitique *-ne* relève de [INT-2](interrogatio.md#regle).

    **NEG-4.** *ne… quidem* : *ne* (`PART` `advmod:neg`) et *quidem* (`PART` `discourse`) dépendent tous deux du mot qu'ils encadrent, qui est le mot mis en relief (*ne epistula quidem* : *epistula*). Si ce mot est le prédicat, ils dépendent du prédicat. *ne quidem* écrit en contact, sans mot entre les deux, est une expression figée : *quidem* dépend de *ne* en `fixed`, et *ne* dépend du mot mis en relief en `advmod:neg` (norme adnotationes-latinae).

    **NEG-5.** *nec*, *neque*, *neue* et *neu* sont `CCONJ` avec `Polarity=Neg`, et ne sont jamais découpés ([CO-3](coordinatio.md#regle)). Coordonnants, ils sont `cc` du conjoint qu'ils introduisent ([CO-2](coordinatio.md#regle)). *nec… nec* : chaque *nec* est `cc` de son conjoint, y compris le premier. *nec* au sens de « pas même » (= *ne… quidem*), sans conjoint, ne coordonne plus : il est `PART` `advmod:neg` du mot qu'il met en relief, comme les autres négations (NEG-1).

    **NEG-6.** Les mots négatifs gardent leur catégorie et leur fonction, avec le trait `PronType=Neg` :

    - *nihil* est `PRON` ([DET-2](determinans.md#regle)) ; *nemo* est `PRON` seul et `DET` devant un nom (*nemo homo*, [DET-3](determinans.md#regle) ; Pinkster I, § 11.27) ;
    - *nullus* est `DET` ([DET-1](determinans.md#regle)) ;
    - *numquam* et *nondum* sont `ADV` `advmod:tmod` ;
    - *nusquam* est `ADV` `advmod:lmod` ;
    - *nequaquam*, *neutiquam* et *minime* sont `ADV` `advmod`.

    *nihil* adverbial (« en rien » : *nihil moror*, *nihil profecit*) est `obl` du verbe, comme les autres accusatifs adverbiaux ([DA-9](accusatiuus-duplex.md#regle)). *nonnulli*, *nonnumquam*, *nonnihil*, *nihilominus* et *nondum* sont des mots simples. *non nemo* et *non nulli*, écrits en deux mots, sont des négations locales (NEG-2).

    **NEG-7.** Une négation reste seule quand le reste de la proposition est sous-entendu : *an non ?*, *si non*, *uel non*, *non ego*. Seul reste, le négateur est promu : il prend la relation de la proposition absente (`conj`, `advcl`…). S'il reste d'autres constituants (*non ego*), le reste promu est choisi selon l'ordre d'[ELL-1](ellipsis.md#regle) (*ego*), et le négateur en dépend en `orphan`, comme les autres restes. *necne* relève de [INT-4](interrogatio.md#regle).

    **NEG-8.** Plusieurs négations dans une proposition (*non nihil*, *nemo non*, *non nescio*, *neque… non*) : chaque négateur reçoit sa propre analyse selon NEG-1 à NEG-6. On n'en fusionne aucun, même quand le sens est positif.

    **NEG-9.** *nolo* est un verbe (`VERB`) : *noli* + infinitif suit la règle des verbes de volonté (infinitif `xcomp`, [ACI-2](accusativus-cum-infinitivo.md#regle)). *caue* + subjonctif sans subordonnant (*caue facias*) : la proposition au subjonctif est `ccomp` de *caue*. *haud scio an* : *haud* nie *scio*, et *an* est `mark` de la question ([INT-5](interrogatio.md#regle)).

    **NEG-10.** *minus* employé comme négation atténuée (*minus probari* « ne pas être approuvé ») reste l'adverbe *minus* (lemme *parum*, `ADV`) en `advmod` du mot qu'il modifie, sans `Polarity=Neg` : seuls les négateurs de NEG-1 (*non*, *haud*, *ne* adverbe) et *nec* « pas même » (NEG-5) sont `advmod:neg`. Dans *si minus* « sinon », *minus* est le reste promu (NEG-7) : `advcl`, avec *si* pour `mark`. *quominus* relève de [UT-1](ut-completiva.md#regle).

    **NEG-11.** *nullus* « pas du tout » accordé avec un sujet ou un objet déterminé (*is nullus uenit*, *tu nullus affueris*) ne quantifie pas le nom : il nie l'action. Il est `DET` `advcl:pred` du verbe, comme les autres quantificateurs prédicatifs ([PRD-1](praedicatiuum.md#regle)). Épithète d'un nom (*nullus homo uenit*), il est `det` ; seul sans autre sujet, `nsubj`.

    **NEG-12.** Négation détaillée : après un mot négatif, *neque… neque*, *nec… nec* ou *aut… aut* énumèrent ce qu'il nie (*neminem, neque amicum neque cognatum*). Le premier terme est `appos` du mot négatif ([NOM-3](nomen.md#regle)), les suivants `conj` du premier, et chaque *neque* est `cc` de son terme (NEG-5). Si les termes détaillent une proposition niée par *non*, le premier est `conj:expl` du mot qu'il précise ([CO-7](coordinatio.md#regle)).

**Tests.**

1. Négation de proposition ou négation locale ? On cherche une antonyme simple ou un contraste explicite. Si le mot nié peut être remplacé par un antonyme (*non magnum* → *paruum*, *haud dubie* → *certe*) ou si un *sed* oppose ce seul constituant à un autre (*non uxor… sed maritus*), la négation est locale. Sinon, elle porte sur la proposition.
2. Prédicat nominal : dans *non est bonus*, *bonus* est le prédicat (COP-1). La négation de la proposition dépend donc de *bonus*, où qu'elle soit écrite.
3. *ne* adverbe ou conjonction ? Si la proposition peut être une phrase indépendante (ordre ou défense : impératif ou subjonctif de défense), *ne* est l'adverbe. Si la proposition dépend d'un verbe ou exprime un but, *ne* est la conjonction.
4. *nec* coordonnant ou « pas même » ? Si l'on peut remplacer *nec* par *et non* ou *neque… neque*, c'est un coordonnant. Si l'on peut le remplacer par *ne… quidem*, c'est « pas même ».

**Fondements.** Pinkster (I, ch. 8) distingue la négation de la proposition (§ 8.2–8.5) et la négation locale (§ 8.7). Dans la seconde, le négateur forme une unité syntaxique avec le mot qu'il modifie, qu'il précède d'ordinaire immédiatement. Un adjectif simple peut remplacer *non magnum* : *paruum*. C'est le fondement de NEG-2 et du test 1. La « montée » de la négation (§ 8.6) est un phénomène de sens : la négation écrite dans la principale porte sur l'infinitive. La syntaxe la laisse où elle est. *haud* et *non* sont décrits au § 8.11. *nec* et *neque*, avec leur emploi « pas même », au § 8.12. Cet emploi n'a pas de conjoint : `CCONJ` ne conviendrait pas, et NEG-5 le traite comme les autres négateurs, de même que *et* « aussi » est `ADV` (FOC-2). *ne* adverbe au § 8.13, distinct du subordonnant *ne* (§ 8.23–8.25). *ne… quidem* au § 8.14 : un « focus subjunct » qui porte sur le mot mis en relief, d'où NEG-4. *nihil* adverbial au § 8.18. Pinkster décrit les négations multiples aux § 8.41–8.47. Chaque négateur y garde sa portée propre, d'où NEG-8. *minus* est pour Pinkster une négation atténuée, employée au niveau de la proposition, avec un adjectif ou un adverbe, et dans les conditionnelles et les propositions elliptiques (§ 8.20 : *si minus*). Ce n'est pas un négateur au sens de NEG-1 : son lemme reste *parum* (LA-4), d'où NEG-10. Les treebanks en font un `ADV` `advmod` (ITTB 81 fois, PROIEL 63 fois).

UD prévoit le trait `Polarity=Neg` pour les particules de négation, et `PronType=Neg` pour les pronoms, déterminants et adverbes négatifs. Cinq treebanks latins sur six emploient `PART` et `advmod:neg` pour *non* (de 99 % dans CIRCSE à 100 % dans LLCT).

NEG-11 suit I, § 8.33 (*is nullus uenit*, Pl. *As.* 408), et II, § 21.23. NEG-12 suit I, § 8.46 (négation épexégétique ; *neminem neque amicum neque cognatum*, Ter. *Eu.* 147–148).

**Par rapport à adnotationes-latinae.** La norme met *non*, *haud* et *ne* adverbe en `PART` `advmod:neg`, et *quidem* en `PART` `discourse`. Elle fait de *ne quidem* une expression `fixed`, ce que NEG-4 reprend pour *ne quidem* écrit en contact. La présente fiche ne s'en écarte que pour *nec* « pas même » : `PART`, et non `CCONJ` (NEG-5, 22 décembre 2026). Elle règle le reste.

## En bref

| Norme | *non* (proposition) | *non* local | *ne* prohibitif | *ne… quidem* | *nec* « pas même » |
|---|---|---|---|---|---|
| UD (règle générale) | `advmod`, `Polarity=Neg` | sur le mot nié | `advmod` | — | — |
| [CIRCSE](../normes/circse.md) | `PART` `advmod:neg` sur le prédicat | sur le nom ou l'adjectif | `PART` `advmod:neg` | sur le mot encadré | `cc` |
| [Perseus](../normes/perseus.md) | `PART` `advmod:neg` | sur le mot nié | **`ADV` `advmod`** | ***ne* `mark`** | **`CCONJ` `advmod:emph`** |
| [PROIEL (UD)](../normes/proiel-ud.md) | **`ADV` `advmod`** | sur le mot nié | `ADV` `advmod` | sur le mot encadré | **`ADV` `advmod`** ; *neque* découpé en *ne* + *que* |
| [ITTB](../normes/ittb.md) | `PART` `advmod:neg` | sur le mot nié | — | — | **`CCONJ` `advmod:emph`** |
| [LLCT](../normes/llct.md) | `PART` `advmod:neg` | (rare) | — | — | `cc` |
| [UDante](../normes/udante.md) | `PART` `advmod:neg` | sur le mot nié | — | — | `cc` |
| [adnotationes-latinae](../normes/adnotationes.md) | non précisé | non précisé | non précisé | non précisé | non précisé |

### Points de divergence

- **Catégorie.** PROIEL fait de *non*, *haud* et *ne* des `ADV` `advmod`, sans sous-type. Ce sont les seules différences sur *non* : tous les autres treebanks donnent `PART` `advmod:neg`.
- **Négation locale.** Tous les treebanks rattachent parfois *non* à un mot qui n'est pas le prédicat : un adverbe (*non solum*, *non ita* : 664 cas dans ITTB), un nom ou un adjectif (CIRCSE 72 cas sur 278). LLCT ne le fait presque jamais (6 cas sur 631), même dans les contrastes.
- ***ne* prohibitif.** CIRCSE en fait un `PART` `advmod:neg`, Perseus et PROIEL un `ADV` `advmod`. Il est parfois `SCONJ` `mark` d'une proposition racine, comme dans une subordonnée.
- ***nec* « pas même ».** Perseus et ITTB emploient `advmod:emph` (ITTB 105 cas), ce qui en fait un focalisant et non un négateur. PROIEL découpe *neque* en *ne* + *que* et fait de *ne* un `ADV` `advmod` (506 cas sur un `conj`).
- **Négation seule.** ITTB fait de *non* le conjoint d'une question double ou d'une alternative (*an non*, *uel non* : `conj`, 61 cas). UDante emploie `orphan`.
- **Mots négatifs.** *numquam* et *nondum* sont `advmod:tmod` dans CIRCSE, `advmod:emph` dans ITTB et `advmod` ailleurs. *nemo* est `NOUN` dans Perseus.

## Fréquences

Chaque négateur *non*, *haud* ou *ne* adverbe. Sont écartés *ne* conjonction (`mark`), *-ne* enclitique et le *ne* de *neque* découpé. Analyse : catégorie et relation du négateur, puis nature de sa tête. On compte comme « prédicat » un verbe ou un mot qui a une copule ou un sujet. Une autre catégorie signale une négation locale ou une proposition sans verbe.

--8<-- "negatio-frequences.fr.md"

## Exemples

Les mots en couleur sont le négateur et sa tête. Les trois derniers exemples montrent une négation locale de contraste dans CIRCSE (*non uxor… sed maritus*), *ne* `ADV` dans Perseus, et *non* conjoint d'une alternative dans ITTB.

--8<-- "negatio-exemples.fr.md"
