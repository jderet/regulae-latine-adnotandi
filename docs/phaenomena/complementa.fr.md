# Propositions compléments de nom et d'adjectif

*nuntium accepi te quaestorem obtigisse*, *cupiditas ut nomen illustretur*, *potestatem habeam dare*, *rationem pro quid eas habere uoletis*, *dignus aperire librum*, *nauem facilis pati*, *dignus qui imperet*, *mihi uiuere Christus est*. Une proposition peut compléter un nom ou un adjectif comme elle complète un verbe : infinitive, proposition en *ut*, interrogative indirecte, relative autonome. UD rattache le complément propositionnel d'un nom en `acl`, et celui d'un adjectif en `xcomp` ou `ccomp`. Les treebanks emploient aussi `ccomp` pour les noms (PROIEL), `xcomp` pour les noms (LLCT) et `acl` pour les adjectifs (PROIEL, ITTB).

## Règle

!!! abstract "Norme"
    **CN-1.** Une proposition qui complète un nom est `acl` de ce nom, quel que soit son type. Cela vaut pour l'infinitive avec ou sans accusatif (*nuntium te quaestorem obtigisse*, *potestatem dare*, *tempus abeundi* relevant de [GER-4](gerundium-gerundivum.md#regle)), la proposition en *ut* ou *ne* (*spes ut*, *timor ne*), l'interrogative indirecte (*quaestio utrum*, *ratio pro quid*) et la proposition en *quod* ([QQ-3](quod-quin.md#regle)). Sa structure interne ne change pas : l'accusatif d'une infinitive reste son `nsubj` ([ACI-1](accusativus-cum-infinitivo.md#regle)).

    **CN-2.** Une proposition qui complète un adjectif dépend de lui :

    - en `xcomp` si c'est un infinitif sans sujet propre, dont le sujet est celui de l'adjectif (*dignus aperire*, *paratus pugnare*, *facilis pati*, *nescius cedere*), comme pour les verbes de [ACI-2](accusativus-cum-infinitivo.md#regle) ;
    - en `ccomp` si elle a son propre sujet ou un subordonnant (*dignus ut figam*, *certus eum uenturum*, *conscius quid fecerit*).

    **CN-3.** Une relative sans antécédent qui complète un adjectif (*dignus qui imperet*, *indignos quos habeas*, *idoneus qui*) est `ccomp:relcl` de l'adjectif, selon [REL-2](relativa.md#regle). Le relatif garde sa fonction dans la relative ([REL-3](relativa.md#regle)).

    **CN-4.** Si le nom ou l'adjectif est le prédicat de *sum* (exprimé ou non) et que la proposition en est le sujet, la proposition est `csubj` du prédicat, et non `acl` ou `ccomp`. C'est le cas de *tempus est abire*, *mos est*, *necesse est*, *opus est*, *facile est*, *utile est*, *aequum est*, *fas est*, et de *mihi uiuere Christus est* ([IMP-1](impersonalia.md#regle), [COP-1](copula.md#regle)). Si l'adjectif prédicat a son propre sujet nominal (*paratus sum pugnare*), on revient à CN-2.

    **CN-5.** Une proposition qui complète un adverbe (*apte ad dicendum*, *satis ad uiuendum*) en dépend en `advcl`. Une comparative relève de [COR-1](correlatiuae.md#regle).

    **CN-6.** *certiorem facere* et *certior fieri* + proposition (*certiorem me fecit te uenisse*, *certior factus est quid ageretur*) : la proposition complète l'adjectif, `ccomp` de *certiorem* (CN-2). *certiorem* est `xcomp` du verbe ([OC-1](complementum-obiecti.md#regle), [OC-3](complementum-obiecti.md#regle)). Avec un nom et un verbe support (*spem habeo fore ut*, *consilium cepit abire*, *potestatem fecit ut*), la proposition est `acl` du nom (CN-1), et non un argument du verbe.

**Tests.**

1. Complément du nom ou du verbe ? Si la proposition ne peut pas se rattacher au verbe sans changer de sens (*nuntium accepi te…* : *accepi te…* est impossible), elle complète le nom (CN-1).
2. `xcomp` ou `ccomp` ? Si l'infinitif n'a pas de sujet propre et que son sujet est celui de l'adjectif, c'est `xcomp`. Sinon, c'est `ccomp`.
3. Sujet ou complément ? Avec *sum*, on remplace la proposition par *hoc*. Si *hoc tempus est*, *hoc necesse est* conviennent, la proposition est le sujet (CN-4).

**Fondements.** Pinkster (II, § 17.1) note que les propositions qui dépendent d'un nom, d'un adjectif ou d'un adverbe sont pour la plupart exigées par le sens de ce mot, « comparables à des arguments ». Ces mots appartiennent aux mêmes classes que les verbes qui régissent une proposition (*nuntius* comme *nuntio*, *cupiditas* comme *cupio*). D'où un traitement parallèle à celui des verbes, avec les relations qu'UD permet sous un nom (`acl`) ou un adjectif (`xcomp`, `ccomp`) : CN-1 et CN-2. Les adjectifs à deux places (§ 4.99–4.104) se construisent avec un adjectif verbal, une proposition en *ut* ou une relative autonome (*dignus*, *indignus*, § 17.21 et § 18.19), d'où CN-3. Les propositions au niveau de l'adverbe sont décrites au § 17.35, d'où CN-5.

CN-6 suit II, § 17.22–17.28, qui traite la proposition après *certior* au niveau du groupe adjectival, et § 17.2–17.16 pour les noms avec verbe support.

**Par rapport à adnotationes-latinae.** La norme fait de l'infinitif ou de la proposition sujet d'un prédicat un `csubj` (*necesse est* + infinitif), comme CN-4. Elle ne traite pas les compléments de nom et d'adjectif. La présente fiche ne s'en écarte pas.

## En bref

| Norme | nom + infinitif | nom + proposition finie | adjectif + infinitif | adjectif + proposition finie |
|---|---|---|---|---|
| UD (règle générale) | `acl` | `acl` | `xcomp` | `ccomp` |
| [CIRCSE](../normes/circse.md) | `xcomp` ou `csubj` | `acl` | `xcomp` | — |
| [Perseus](../normes/perseus.md) | `acl` | `acl` | `xcomp` | `ccomp` |
| [PROIEL (UD)](../normes/proiel-ud.md) | `acl` ou **`ccomp`** | `acl` ; parfois **`ccomp`** | **`ccomp`** | **`acl`** ou `ccomp` |
| [ITTB](../normes/ittb.md) | `acl` | `acl` | `xcomp` ; parfois `ccomp` | **`acl`** |
| [LLCT](../normes/llct.md) | **`xcomp`** ou `acl` | `acl` | — | — |
| [UDante](../normes/udante.md) | `ccomp` ou `csubj` | `acl` | `ccomp` ou `xcomp` | — |
| [adnotationes-latinae](../normes/adnotationes.md) | non précisé | non précisé | non précisé | non précisé |

### Points de divergence

- ***ccomp* sous un nom.** PROIEL rattache à un nom 68 propositions finies et 28 infinitifs en `ccomp`, relation qu'UD réserve aux compléments de verbe ou d'adjectif.
- ***xcomp* sous un nom.** LLCT rattache l'infinitif à *potestas* en `xcomp` (42 cas, *potestatem habeam dare*).
- ***acl* sous un adjectif.** PROIEL (82 cas) et ITTB (20) rattachent une proposition finie à un adjectif en `acl`.
- **Infinitif sous un adjectif.** PROIEL emploie `ccomp` (29 cas), CIRCSE, Perseus et ITTB `xcomp`.

## Fréquences

Chaque proposition (verbe à l'infinitif ou à un mode personnel, hors participes et relatives à antécédent) qui dépend d'un nom ou d'un adjectif est comptée, sauf le sujet d'un prédicat à copule. Analyse : tête nom ou adjectif, infinitif ou proposition finie, et relation.

--8<-- "complementa-frequences.fr.md"

## Exemples

Les mots en couleur sont le nom ou l'adjectif et le prédicat de la proposition. Les trois derniers exemples montrent :

- un infinitif en `ccomp` d'un nom dans PROIEL ;
- un infinitif en `xcomp` de *potestas* dans LLCT ;
- un infinitif en `ccomp` de *dignus* dans PROIEL.

--8<-- "complementa-exemples.fr.md"
