# Complétive en *ut* et *ne*

*Rogabat eum ut daemonium eiceret*, *decreuit ne quid res publica detrimenti caperet*, *timui ne… descenderet* : après les verbes de demande, d'ordre, d'effort et de crainte, la proposition en *ut* ou *ne* au subjonctif dit ce qui est demandé, ordonné ou craint. Elle tient la place d'un objet, comme l'infinitive après *iubeo* ; mais elle a la forme d'une finale (*ut* + subjonctif), que UD range parmi les circonstancielles. Est-elle `ccomp` ou `advcl` ?

## Règle

!!! abstract "Norme"
    **UT-1.** Une proposition en *ut*, *ne*, *ut non* ou *quominus* au subjonctif est `ccomp` du verbe dont elle est l'argument, ou `csubj` si elle est sujet, et `csubj:pass` si elle est sujet d'un verbe passif (*imperatum est ut*, *persuasum est ut*). *ut* / *ne* est `SCONJ` `mark`. Si un pronom l'annonce (*id ago ut…*), elle dépend du pronom en `acl` ([QQ-3](quod-quin.md#regle)). Cela vaut pour les verbes de :

    - demande, ordre, conseil, effort (*rogo*, *oro*, *impero*, *hortor*, *curo*, *operam do*, *decerno*) ;
    - crainte (*timeo ne*, *uereor ut*) ;
    - empêchement (*impedio*, *obsto quominus*) ;
    - réalisation (*facio*, *efficio*, *committo ut*) ;
    - et pour les impersonnels qui expriment un événement (*accidit*, *fit*, *sequitur ut* : `csubj`).

    **UT-2.** Une proposition finale ou consécutive circonstancielle est `advcl`. Elle n'est requise par aucun verbe (*uenit ut uideret* ; *tanta uis fuit ut…*).

    **UT-3.** Une proposition en *ut* qui complète un nom (*spes ut…*, *consilium ne…*) est `acl`.

    **UT-4.** *fore ut* et *futurum esse ut* + subjonctif, qui remplacent l'infinitif futur : *fore* ou *futurum* (lemme *sum*, `AUX`) est la tête, comme *sum* existentiel ([COP-2](copula.md#regle)), et la proposition en *ut* est son `csubj` ([IMP-1](impersonalia.md#regle)). *esse* est `aux` de *futurum* ([COP-3](copula.md#regle)). L'ensemble prend la relation de l'infinitive : `ccomp` de *spero*, *puto* ([ACI-1](accusativus-cum-infinitivo.md#regle)).

    **UT-5.** Subjonctif sans subordonnant après un verbe de demande ou de volonté (*te oro adiutor sis*, *rogauit uenires*, *sine ueniat*) : la proposition est `ccomp` du verbe, comme avec *ut* ([MOD-3](modus.md#regle)), et `csubj` si le verbe est impersonnel ([IMP-1](impersonalia.md#regle)). *oro*, *quaeso*, *rogo*, *obsecro* à la première personne du présent, sans complément propre ni autre dépendant (*pacem faciatis oro*), sont des incises ([OR-4](oratio.md#regle)) : l'ordre est alors la principale.

    **UT-6.** *tantum abest ut… ut…* (*tantum abest ut nostra miremur, ut…*) : la première proposition en *ut* est le sujet, `csubj` de *abest* ; la seconde est consécutive, `advcl` de *abest* ([COR-8](correlatiuae.md#regle)). *tantum* est `ADV` `advmod`.

**Tests.** On remplace la proposition par *id* ou *hoc*. Si le verbe peut prendre cet objet (*id rogo*, *id timeo*, *id efficio*), on applique UT-1. Si la proposition répond à « pour quoi faire ? » et que le verbe est complet sans elle, on applique UT-2.

**Fondements.** Pinkster (II, § 15.64) appelle ces propositions « finite imperative argument clauses ». Il dit de la proposition en *ne* après *dico* qu'elle « functions as the object of the verb ». Les propositions en *ne* après les verbes de crainte sont pour lui des propositions arguments déclaratives (II, § 15.4 et suivants). Il en va de même des propositions en *ut* après *committo*, *efficio* et *accidit*. Les finales et les consécutives circonstancielles sont des satellites (ch. 16). La distinction d'UD (`ccomp` pour l'argument, `advcl` pour le circonstant) recouvre exactement celle de Pinkster. PROIEL (83 %) et LLCT (76 %) la suivent. CIRCSE annote d'après la forme et met ces propositions en `advcl`. Pinkster décrit *fore ut* et *futurum esse ut* + subjonctif comme des substituts de l'infinitif futur, d'abord pour les verbes sans supin (I, § 7.73), d'où UT-4.

UT-5 suit II, § 15.83 : les tours figés sont dits paratactiques, mais *te oro adiutor sis* a tous les caractères d'une subordination. UT-6 suit II, § 15.31.

**Par rapport à adnotationes-latinae.** La norme est la même. Elle tranche contre CIRCSE la question que la norme laissait ouverte.

## En bref

| Norme | *rogo ut*, *impero ut*, *timeo ne* | Finale (*uenit ut uideret*) |
|---|---|---|
| UD (règle générale) | `ccomp` : la proposition est un argument du verbe | `advcl` |
| [CIRCSE](../normes/circse.md) | **`advcl`**, comme la finale (`ccomp` presque jamais) | `advcl` |
| [Perseus](../normes/perseus.md) | `advcl` le plus souvent, `ccomp` sinon | `advcl` |
| [PROIEL (UD)](../normes/proiel-ud.md) | **`ccomp`** (83 %) | `advcl` |
| [ITTB](../normes/ittb.md), [UDante](../normes/udante.md) | partagés (peu de cas) | `advcl` |
| [LLCT](../normes/llct.md) | `ccomp` (76 %) | `advcl` |
| [LDT](../normes/ldt.md) | la conjonction (`AuxC`) est tête ; le verbe qui en dépend porte la fonction de la proposition, `OBJ` ou, le plus souvent, `ADV` (*timui ne… descenderet*) | `ADV` |
| [PROIEL](../normes/proiel.md) | la conjonction est tête, en `comp` (complétive), distinct d'`adv` ; le verbe en dépend en `pred` | `adv` |
| [adnotationes-latinae](../normes/adnotationes.md) | **`ccomp`**, comme UD et PROIEL, mais contre CIRCSE | `advcl` |

### Points de divergence

- **CIRCSE contre UD.** Les guides d'UD font de la complétive un `ccomp`, et PROIEL, qui distinguait déjà `comp` d'`adv` dans son format d'origine, s'y tient. CIRCSE met en `advcl` toutes les propositions en *ut* ou *ne* au subjonctif : 75 `advcl` contre 1 `ccomp` dans tout le treebank, quel que soit le verbe. La forme l'emporte sur la fonction.
- **La norme adnotationes-latinae s'écarte ici de CIRCSE.** Elle écrit `ccomp` pour les propositions en *ut* des verbes de demande, d'ordre et de crainte. Le choix est défendable (c'est celui d'UD), mais il fait compter comme erreurs, sur CIRCSE et sur Perseus, des analyses conformes à ces treebanks : 9 écarts sur le *Catilina* de Salluste (*effecerat ut… proderet*, *decreuit… ne quid… caperet*). La question reste ouverte.
- **Perseus.** Dans le LDT, le verbe placé sous la conjonction porte la fonction de toute la proposition : `OBJ` pour une complétive, `ADV` pour une circonstancielle. Les propositions en *ut* y sont surtout `ADV` (sous *ut*, 287 verbes `ADV` contre 28 `OBJ` dans le LDT 2.1), même après un verbe de crainte. La conversion en garde la trace (`advcl` contre `ccomp`).
- **Peu de données.** En dehors de PROIEL (296 cas), les complétives repérées ici sont rares : 9 dans CIRCSE, 28 dans Perseus, moins de 20 dans ITTB, LLCT et UDante. Les pourcentages de ces treebanks sont donc fragiles.

## Fréquences

Chaque verbe au subjonctif qui a pour `mark` *ut*, *uti* ou *ne* et dépend d'un verbe de demande, d'ordre, d'effort ou de crainte : *rogo*, *oro*, *postulo*, *precor*, *obsecro*, *flagito*, *exoro*, *impetro*, *impero*, *praecipio*, *edico*, *decerno*, *statuo*, *moneo*, *admoneo*, *hortor*, *persuadeo*, *suadeo*, *efficio*, *perficio*, *curo*, *caueo*, *permitto*, *timeo*, *metuo*, *uereor*. Le repérage est lexical : une finale qui dépend de l'un de ces verbes est comptée aussi. Analyse : relation de la proposition.

--8<-- "ut-completiva-frequences.fr.md"

## Exemples

Les mots en couleur sont le verbe principal, la conjonction et le verbe de la complétive.

--8<-- "ut-completiva-exemples.fr.md"
