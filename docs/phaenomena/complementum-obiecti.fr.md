# Attribut de l'objet

*consulem eum creant*, *te felicem puto*, *irritum facitis praeceptum*, *quod ipsi glesum uocant* : avec les verbes qui signifient faire, rendre, élire, estimer, appeler, un second accusatif dit ce que devient ou ce qu'est l'objet. Pinkster (*Oxford Latin Syntax*, I, § 4.87) en fait un troisième argument du verbe, l'« object complement », et non un prédicatif libre. Au passif, l'objet devient sujet et l'attribut passe au nominatif (*consul creatur*, *dicitur deus optimus*). UD donne ici une règle nette : l'attribut obligatoire est `xcomp` du verbe, l'objet `obj`. Les treebanks la suivent presque tous ; reste à savoir où passe la frontière avec le prédicatif libre et avec l'infinitive sans *esse*.

## Règle

!!! abstract "Norme"
    **OC-1.** Avec les verbes qui signifient faire, rendre, élire, désigner, estimer, tenir pour, appeler, l'objet est `obj`. Le second accusatif, qui dit ce qu'est ou ce que devient l'objet, est `xcomp` du verbe. C'est le cas pour *facio*, *efficio*, *reddo*, *creo*, *declaro*, *eligo*, *puto*, *existimo*, *duco*, *iudico*, *habeo*, *appello*, *uoco*, *nomino*, *dico*, *praesto*, *praebeo*. Exemples : *consulem eum creant*, *te felicem puto*, *irritum facitis praeceptum*.

    **OC-2.** L'attribut de l'objet n'est jamais `advcl:pred`, même avec *reddo*, *praesto* et *habeo*.

    **OC-3.** Au passif, l'ancien objet est `nsubj:pass` et l'attribut est `xcomp` (*consul creatur*, *dicitur deus optimus*).

    **OC-4.** Avec les verbes d'opinion :

    - sans *esse* (*te felicem puto*), on a `obj` + `xcomp` ;
    - avec *esse* (*te felicem esse puto*), c'est une infinitive : *felicem* est tête et `ccomp`, *te* `nsubj`, *esse* `cop` ;
    - avec un participe parfait passif sans *esse* (*urbem captam puto*), on applique encore `obj` + `xcomp`.

    **OC-5.** Un attribut introduit par *pro* ou *tamquam* (*pro hoste habere*, *tamquam patrem colit*) est encore `xcomp`. *pro* est son `case`, *tamquam* son `mark`, comme en [COR-2](correlatiuae.md#regle).

    **OC-6.** Un attribut de l'objet qui n'est pas à l'accusatif est aussi `xcomp` du verbe : datif prédicatif (*laudi ducere*, *uitio dare*, *ludibrio habere*, *odio habere*), génitif (*aliquid sui iuris facere*), adverbe (*tepide habere*, *ita habere*) ou ablatif avec *utor* (*eo amico utebatur* : *eo* `obl:arg`, *amico* `xcomp`). Le datif de la personne (*mihi*, *tibi*) garde sa relation (`obl:arg` ou `obl`, [OBQ-2](obliqui.md#regle), [OBQ-3](obliqui.md#regle)).

    **OC-7.** *se habere* « être dans tel état, se comporter » + adverbe de manière (*bene se habet*, *res sic se habet*, *parce ac duriter se habere*) n'est pas un attribut de l'objet : l'adverbe est `advmod` du verbe, même s'il est exigé, et *se* est `obj` ([IMP-7](impersonalia.md#regle)). OC-6 ne s'applique que si l'adverbe qualifie un objet autre que le sujet (*aliquem tepide habere* « traiter froidement »).

    **OC-8.** *lucri facere* « gagner », *compendi facere* « épargner », *sumpti facere* « dépenser » (*aliquid lucri facere*) : le génitif est figé et ne dit pas ce que devient l'objet. Il n'est pas attribut (OC-6), mais `obl:arg` du verbe. Au passif (*pecunia lucri facta est*), il garde cette relation.

    **OC-9.** *habeo*, *teneo* + objet + participe parfait passif (*compertum habeo*, *exploratum habeo*, *uinctum habere aliquem*) : le verbe reste la tête, l'objet est `obj` et le participe `xcomp`, comme tout attribut de l'objet (OC-1). *habeo* n'est jamais `aux` ([COP-4](copula.md#regle)). Si l'objet est une proposition (*compertum habeo te errare*), elle est `ccomp` de *habeo*.

**Tests.** Attribut de l'objet ou prédicatif libre : si on supprime le second accusatif et que le verbe change de sens (*reddo* « rendre » → « restituer » ; *facio* « rendre » → « faire »), on applique OC-1. Si le sens reste le même, c'est un prédicatif libre ([PRD-1](praedicatiuum.md#regle)).

**Fondements.** Pinkster (I, § 4.87–4.89) fait de l'attribut de l'objet un troisième argument du verbe (« object complement »). Il note l'ambiguïté avec l'infinitive sans *esse* après *puto* (§ 4.87). La catégorie qui peut être attribut de l'objet est donnée au tableau 9.7 (§ 9.20). UD rend l'attribut obligatoire par `xcomp` (page `xcomp` : *I consider her honest*). C'est l'analyse de tous les treebanks UD, CIRCSE compris dans 17 cas sur 21. La présence de *esse* est le critère formel qui sépare l'attribut de l'objet de l'infinitive (OC-4). Pinkster compte aussi parmi les attributs de l'objet le génitif (§ 9.42), le datif prédicatif (§ 9.43 : *ludibrio … me habuisti*, *vitio dabis*), l'ablatif (§ 9.44), l'adverbe (§ 9.45 : *tepide habeantur*) et le groupe prépositionnel (§ 9.46), d'où OC-5 et OC-6. Avec *se habere*, l'adverbe de manière est obligatoire (*parce ac duriter se habere*, Ter. *Ad.* 45–6), mais c'est un satellite exigé par le verbe, non un attribut : Pinkster le compare à l'objet qu'exigent les verbes transitifs (*On Latin Adverbs*, 1972, § 6.1.2.2), d'où OC-7. C'est l'analyse des treebanks : `advmod` dans ITTB (60 fois), UDante (20) et PROIEL (7 contre 6 `xcomp`).

OC-8 suit I, § 4.67 : ces génitifs sont des tours figés, hors du système des cas. OC-9 suit I, § 4.88 et 7.37, où le participe est attribut de l'objet et non partie d'un parfait. *utor* avec un second ablatif est décrit au § 4.89.

**Par rapport à adnotationes-latinae.** La norme est la même (décision 28). **Écart validé** (11 décembre 2026) : elle exclut en plus `advcl:pred`, que CIRCSE emploie 4 fois avec *reddo*, *praesto* et *habeo*.

## En bref

| Norme | *me desomnem facere* | Au passif (*Casa noua dicitur*) | *te felicem puto* |
|---|---|---|---|
| UD (règle générale) | objet `obj`, attribut `xcomp` du verbe | sujet `nsubj:pass`, attribut `xcomp` | `obj` + `xcomp` |
| [CIRCSE](../normes/circse.md) | `obj` + `xcomp` (17) ; **`advcl:pred`** pour 4 adjectifs (*reddo*, *praesto*, *habeo*) | `nsubj:pass` + `xcomp` | `obj` + `xcomp` (`ccomp` 1 fois) |
| [Perseus](../normes/perseus.md) | `obj` + `xcomp` | `nsubj:pass` + `xcomp` | `obj` + `xcomp` |
| [PROIEL (UD)](../normes/proiel-ud.md) | `obj` + `xcomp` | `nsubj:pass` + `xcomp` | `obj` + `xcomp` (48) ; `ccomp` 4 fois |
| [ITTB](../normes/ittb.md) | `obj` + `xcomp` | `nsubj:pass` + `xcomp` (le plus fréquent du treebank) | `obj` + `xcomp` |
| [LLCT](../normes/llct.md) | `obj` + `xcomp` | `nsubj:pass` + `xcomp` (*qui dicitur*, *qui uocatur*) | — |
| [UDante](../normes/udante.md) | `obj` + `xcomp` ; `advcl:pred` 5 fois | `nsubj:pass` + `xcomp` | `obj` + `xcomp` ; `ccomp` 3 fois |
| [LDT](../normes/ldt.md) | objet `OBJ`, attribut **`OCOMP`** | `SBJ` + `PNOM` | `OBJ` + `OCOMP` |
| [PROIEL](../normes/proiel.md) | objet `obj`, attribut **`xobj`**, avec une arête secondaire `xsub` vers l'objet | `sub` + `xobj` | `obj` + `xobj` |
| [adnotationes-latinae](../normes/adnotationes.md) | `obj` + `xcomp` (attribut des verbes à attribut, décision 28 ; *te imperatorem desiderant*) | `nsubj:pass` + `xcomp` (*appellor*) | non précisé |

### Points de divergence

- **Accord général.** C'est l'un des rares phénomènes où les six treebanks UD concordent : l'objet est `obj`, l'attribut `xcomp` du verbe, jamais de l'objet. Les formats d'origine avaient une relation propre (`OCOMP` dans le LDT, `xobj` dans PROIEL), et les conversions l'ont rendue par `xcomp`.
- **`advcl:pred` pour certains adjectifs.** CIRCSE, qui réserve en principe `advcl:pred` au prédicatif libre (voir [Adjectif prédicatif](praedicatiuum.md)), l'emploie aussi pour 4 adjectifs attributs de l'objet sur 21 : après *praesto* (*te … praestare … insontem*, *securum … cultorem praestat*), *reddo* (*quae … inuiolata ac digna reddat*) et *habeo* (*quod habet proprium furor*), alors que *facio miserum*, *facere innocentes* sont `xcomp`. UDante fait de même 5 fois. Rien ne distingue ces verbes des autres : l'attribut y est aussi obligatoire.
- **Attribut ou infinitive sans *esse*.** Après les verbes d'opinion (*puto*, *existimo*, *credo*, *duco*, *iudico*), on hésite entre l'objet suivi de son attribut et une proposition infinitive dont *esse* serait sous-entendu (Pinkster, § 4.87 : *Afros Romanam crederes aciem*). Les treebanks lisent presque toujours un attribut (`obj` + `xcomp`) ; quelques phrases seulement ont l'adjectif ou le nom en `ccomp`, avec l'accusatif pour sujet (CIRCSE 1, Perseus 1, PROIEL 4, UDante 3). Quand *esse* est écrit, c'est une infinitive (voir [Proposition infinitive](accusativus-cum-infinitivo.md)).
- **Attribut non accordé.** Pinkster compte aussi parmi les attributs de l'objet un groupe prépositionnel (*pro castris habete*), un adverbe (*sic habent*) et le datif prédicatif (*odio habeo*). Ils ne sont pas comptés ici. UD rattache de même un attribut introduit par *comme* (*regard her as honest*) en `xcomp`.
- **Le passif.** Le sujet du passif est `nsubj:pass` et l'attribut au nominatif `xcomp`, partout. CIRCSE a une fois `nsubj` (*scelus uirtus uocatur*). Le passif de ces verbes ressemble à la copule : *dicitur*, *uocatur*, *appellatur* sont des verbes pleins, et seul *sum* est `cop` (voir [Copule](copula.md)).

## Fréquences

Après un verbe qui signifie faire, rendre, élire (*facio*, *efficio*, *reddo*, *creo*, *declaro*, *designo*, *eligo*, *constituo*), estimer (*puto*, *existimo*, *duco*, *iudico*, *arbitror*, *habeo*, *credo*, *numero*, *aestimo*), appeler (*appello*, *uoco*, *nomino*, *nuncupo*, *dico*) ou montrer (*praesto*, *praebeo*) : à l'actif, deux accusatifs nominaux sans préposition dépendant du verbe, hors sujet d'infinitive et objet disloqué, ou un adjectif ou nom en `ccomp` qui porte un sujet à l'accusatif sans *esse* ; au passif, deux nominatifs dépendant du verbe. Les attributs qui portent *esse* sont laissés de côté. Analyse : voix, et relations des deux mots.

--8<-- "complementum-obiecti-frequences.fr.md"

## Exemples

Les mots en couleur sont le verbe, l'objet (ou le sujet) et l'attribut. Le dernier exemple montre un attribut de l'objet en `advcl:pred` dans CIRCSE.

--8<-- "complementum-obiecti-exemples.fr.md"
