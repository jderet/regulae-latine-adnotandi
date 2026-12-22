# Compléments régis à l'ablatif, au génitif et au datif

*Abutere patientia nostra*, *obliuiscere caedis*, *parcere subiectis* : certains verbes régissent un autre cas que l'accusatif. Leur complément est un argument, au même titre qu'un objet direct, mais il n'en a pas la forme. UD réserve `obj` à l'objet direct (en latin, l'accusatif) et range les autres compléments parmi les obliques (`obl`), en les distinguant parfois par le sous-type `obl:arg`. Faut-il appeler ces compléments `obj`, `obl:arg` ou simplement `obl` ?

## Règle

!!! abstract "Norme"
    **OBQ-1.** Seul l'objet à l'accusatif est `obj`. Un complément exigé par le verbe à un autre cas est `obl:arg`, qu'il soit à l'ablatif (*utor*, *fruor*, *potior*, *careo*, *egeo*, *abundo*), au génitif (*obliuiscor*, *memini*, *misereor*) ou au datif (*parco*, *noceo*, *impero*, *pareo*, *faueo*, *studeo*, *credo*, et les composés : *praesum*, *insto*). Il en va de même du troisième argument d'un verbe qui a déjà un objet : à l'ablatif, avec les verbes qui signifient fournir, remplir, priver ou délivrer (*onero*, *compleo*, *afficio*, *priuo*, *spolio*, *libero* : *nauem mercibus onerat*) ; au génitif, avec les verbes judiciaires et ceux d'avertissement (*accuso*, *damno*, *absoluo*, *insimulo*, *admoneo* : *furti accusat*, *capitis damnat*).

    **OBQ-2.** Le datif du destinataire des verbes à trois places (*do*, *dico*, *mitto*, *promitto*, *ostendo*, *affero*) est `obl:arg`. Il le reste quand le verbe sert de verbe support (*magnum nobis attulit dolorem*, *spem alicui dare*) : le datif est le troisième argument du verbe, et non un datif libre. `iobj` n'est pas employé en latin.

    **OBQ-3.** Le datif libre (intérêt, éthique, jugement) est `obl`. Le rare génitif de but, sans *causa* (*commodi* « pour sa commodité »), l'est aussi. Le datif de possession avec *sum* est le prédicat ([COP-1](copula.md#regle)), sauf si un attribut ou un lieu est présent : il est alors `obl` de ce prédicat (*mihi domus Romae est* : *Romae* tête, *mihi* `obl`).

    **OBQ-4.** Le complément exigé par un adjectif à deux places est aussi `obl:arg` : *dignus*, *plenus*, *cupidus*, *similis*, *carus*, *aptus*, *memor*, *peritus*. Il en va de même du génitif d'un participe présent employé comme adjectif (*amans patriae*, *appetens gloriae*) et du complément de l'adverbe tiré d'un de ces adjectifs (*dignius cruce*). Le génitif de quantité (*satis pecuniae*) est `nmod`.

    **OBQ-5.** Le prix ou la valeur est `obl:arg` des verbes qui signifient coûter, valoir ou estimer (*magni aestimo*, *magno constat*, *minimo ualet*) : le verbe l'exige. Il est `obl` des verbes d'achat, de vente et de location (*emo*, *uendo*, *ueneo*, *loco*, *conduco* : *uendo decem denariis*, *magno emit*), qui ont un sens complet sans lui.

    **OBQ-6.** Un groupe prépositionnel exigé par le verbe est `obl:arg`, selon le même test qu'OBQ-1. C'est le cas du *cum* associatif des verbes qui supposent deux participants (*coire cum*, *coniurare cum*, *communicare aliquid cum aliquo*), de l'*ab* des verbes de différence (*differre ab*, *dissentire ab*, *abhorrere ab*), de la personne à qui l'on demande ou de qui l'on apprend (*quaerere ex*, *petere ab*, *audire ex*), et des autres constructions que le Lewis & Short ou Latin-VALLEX donnent au verbe (*pertinere ad*, *temperare a*). Cela vaut aussi pour un lieu figuré exigé (*pertinere ad*). Un lieu au sens propre, même exigé, reste `obl:lmod` ([LT-5](loca-tempora.md#regle)).

    **OBQ-7.** L'accusatif d'un verbe intransitif employé transitivement est `obj`. C'est le cas de l'objet interne, de même racine que le verbe ou de même sens (*turbas turbare*, *fraudem frausus sit*, *uitam uiuere*), et de l'emploi étendu d'un verbe intransitif (*flere aliquem*, *olere unguenta*, *nauigare aequor*, *longam uiam currere*), même si le passif n'est pas attesté. L'accusatif de durée relève de [LT-2](loca-tempora.md#regle), et le neutre adverbial de [DA-9](accusatiuus-duplex.md#regle).

    **OBQ-8.** Verbes d'émotion. Avec *gaudeo*, *laetor*, *doleo*, *maereo*, *glorior*, *ardeo*, *laboro*, l'ablatif sans préposition ou le groupe en *de*, *ex*, *in* qui dit la cause (*gaudeo uictoria*, *de uita glorior*) est circonstant : `obl`, et non `obl:arg`. L'accusatif est `obj` (*meum casum doluerunt*, OBQ-7), la proposition `ccomp` ([QQ-1](quod-quin.md#regle), [ACI-1](accusativus-cum-infinitivo.md#regle)).

    **OBQ-9.** Verbes à deux constructions : *caueo*, *consulo*, *conuenio*, *cupio*, *maneo*, *metuo*, *prospicio*, *prouideo*, *tempero*, *timeo*, *uereor*, *uolo* (*bene*). Le datif (« veiller sur, craindre pour, vouloir du bien à ») est `obl:arg`, l'accusatif (« prendre garde à, consulter, craindre ») est `obj` : *consulo tibi*, *consulo te*. La relation suit donc le cas, non le sens. Le groupe en *ab*, *pro* ou *de* est `obl:arg` si le Lewis & Short le donne au verbe (*cauere ab*), `obl` sinon.

    **OBQ-10.** Datif et ablatif ensemble. Avec *interdico* (*interdicere alicui aqua et igni*) et *inuideo* (*inuidere laude alicui*), le verbe exige les deux : chacun est `obl:arg`. Avec *facio* et *fio* « faire de, advenir de » (*quid me fiet ?*, *quid hoc homine facias ?*), l'ablatif seul, l'ablatif avec *de* et le datif de la personne sont des circonstants : `obl`.

**Tests.** Un complément est exigé s'il remplit l'une de ces conditions :

- le Lewis & Short ou Latin-VALLEX donne au verbe ou à l'adjectif cette construction, dans ce sens ;
- ou, sans lui, le verbe change de sens ou devient incomplet (*utor* seul, *parco* seul).

Sinon, le complément est `obl`. Un doute entre `obl:arg` et `obl` se règle par la liste de valence, et non par l'intuition.

**Fondements.** Pinkster (I, § 4.23–4.36) traite ces compléments comme les objets de verbes à deux places qui régissent un autre cas que l'accusatif : datif (§ 4.24–4.25), ablatif (§ 4.28–4.32), génitif (§ 4.34–4.36). Il traite le destinataire comme le troisième argument des verbes à trois places (§ 4.52 ; pour *affero*, § 4.52 : *nisi mi huc argenti affert*, et § 4.82 : *affer mihi arma*). Parmi les verbes supports, dont l'objet désigne l'événement, il cite *affero* avec ce même datif (§ 4.4 : *suspicionem multis attulit*). Il traite enfin le complément de l'adjectif comme un argument (§ 4.92 : *dignus verberibus*). Les groupes prépositionnels sont pour lui des arguments au même titre que les cas : *cum* associatif (§ 4.38, tableau 4.8 ; avec trois places, § 4.69 : *cum periculis nostris sua communicare*), *ab* des verbes de différence (§ 4.39 : *ab hac consuetudine differunt*), et d'autres prépositions (§ 4.40, § 4.68–4.70), d'où OBQ-6. Il appelle « objets internes » (*cognate objects*) les accusatifs de *turbas turbare* ou *fraudem frausus sit* (§ 4.21), et décrit l'emploi transitif des verbes à une place (§ 4.10 : *fleo* + accusatif), d'où OBQ-7. Le prix est pour lui un argument des verbes de coût, de valeur et d'estimation (§ 4.32, § 4.65), mais un satellite des verbes d'achat, de vente et de location (§ 10.56 : *emi uirginem triginta minis*), d'où OBQ-5. UD réserve `obj` à l'objet direct et range les autres arguments parmi les obliques. Le sous-type `obl:arg` est celui de CIRCSE, PROIEL, ITTB et UDante. Perseus met `obj` sur les ablatifs et les génitifs. C'est un reste de la relation `OBJ` du LDT, qui ne distinguait pas les cas, et la norme ne le suit pas.

OBQ-8 suit I, § 4.11 et 10.79 : on peut hésiter entre argument et circonstant de cause, et Pinkster tranche pour le circonstant. OBQ-9 suit I, § 4.46, tableau 4.9. Les verbes à trois places d'OBQ-1 sont décrits en I, § 4.53–4.58 (ablatif : *oneravit navim… mercibus*, Pl. *Men.* 25) et 4.61–4.66 (génitif : *insontem probri… accusat*, Pl. *Am.* 869–870). Pour l'ablatif, Pinkster distingue cet argument de l'instrument, car les deux peuvent se trouver dans la même proposition. Le génitif de but d'OBQ-3 est décrit en I, § 10.83 (Caes. *Gal.* 5.8.6). OBQ-10 suit I, § 4.86 (*interdico*, *inuideo*) et § 4.60 (*quid me fiet*, ablatif proche de l'instrument). Les ajouts à OBQ-4 viennent de I, § 4.99 et 4.102, ceux à OBQ-6 de I, § 4.73, ceux à OBQ-7 de I, § 4.11 et 10.23.

**Par rapport à adnotationes-latinae.** La norme est la même (décision 21). Elle donne déjà `obl:arg` aux arguments prépositionnels (*pertineo ad*), comme OBQ-6. **Écart validé** (11 décembre 2026) sur un point : les compléments des adjectifs, que la norme laissait en `obl` ou en `nmod`, sont ici `obl:arg` (OBQ-4).

## En bref

| Norme | *utor*, *careo* + abl. | *obliuiscor* + gén. | *parco*, *impero* + dat. | Destinataire de *do*, *dico* |
|---|---|---|---|---|
| UD (règle générale) | `obl` (sous-type `obl:arg` permis) | `obl` | `obl` ou `iobj` | `iobj` ou `obl` |
| [CIRCSE](../normes/circse.md) | `obl:arg` | `obl:arg` | `obl:arg` | `obl:arg` |
| [Perseus](../normes/perseus.md) | **`obj`** | **`obj`** | `obl` | `obl:arg` le plus souvent, `obl` sinon |
| [PROIEL (UD)](../normes/proiel-ud.md), [ITTB](../normes/ittb.md), [UDante](../normes/udante.md) | `obl:arg` | `obl:arg` | `obl:arg` | `obl:arg` |
| [LLCT](../normes/llct.md) | rare (`obl`) | — | `obl:arg` | `obl:arg` |
| [LDT](../normes/ldt.md) | `OBJ`, comme l'accusatif | `OBJ` | `OBJ` | `OBJ` |
| [PROIEL](../normes/proiel.md) | `obl` (argument oblique, distinct de `adv`) | `obl` | `obl` | `obl` |
| [adnotationes-latinae](../normes/adnotationes.md) | `obl:arg` si la liste de valence donne ce cas au verbe, `obl` sinon | `obl:arg` | `obl:arg` | `obl:arg` (décision 21) |

`iobj` est presque absent des treebanks latins : 8 dans CIRCSE, 4 dans Perseus, 6 dans ITTB, 28 dans LLCT, 1 dans UDante, aucun dans PROIEL. Le datif du destinataire y est un oblique comme les autres.

### Points de divergence

- **`obj` hors de l'accusatif (Perseus).** Le LDT ne distingue pas les cas dans sa relation `OBJ`, qui couvre aussi 1 301 ablatifs et 101 génitifs dans le LDT 2.1. La conversion vers UD garde `obj` pour l'ablatif et le génitif : UD Perseus compte 198 `obj` à l'ablatif et 34 au génitif sur 2 501, contre 2 et 2 sur 2 772 dans CIRCSE. Dans les *Catilinaires* : *abutere patientia nostra*, *obliuiscere caedis*, et même *meis praesidiis circumclusum*, qui n'est pas un complément régi.
- **Datif des verbes intransitifs.** Perseus met en `obl` le datif de *parco*, *impero*, *noceo*, mais en `obl:arg` la plupart des destinataires de *do* et *dico* (50 sur 72). Les autres treebanks UD mettent le plus souvent les deux en `obl:arg`.
- **Argument ou circonstant.** `obl:arg` suppose de savoir quels cas le verbe régit. PROIEL le tire de son format d'origine, qui sépare l'oblique régi (`obl`) du circonstant (`adv`). La norme adnotationes-latinae s'appuie sur une liste de valence (Latin-VALLEX, CIRCSE, Lewis & Short) et ne met `obl:arg` que si le verbe y a ce cas : un datif ou un ablatif qui dépend d'un adjectif (*carus*, *dignus*) reste `obl` ou `nmod`.

## Fréquences

Chaque nom, pronom, déterminant ou adjectif sans préposition, à l'ablatif, au génitif ou au datif, qui dépend d'un verbe régissant ce cas : *utor*, *abutor*, *fruor*, *fungor*, *potior*, *uescor*, *careo*, *egeo*, *indigeo* (ablatif) ; *obliuiscor*, *memini*, *reminiscor*, *misereor* (génitif) ; *parco*, *impero*, *noceo*, *faueo*, *pareo*, *resisto*, *obsequor*, *studeo*, *inuideo*, *ignosco*, *persuadeo*, *obtempero*, *subuenio*, *medeor* (datif). Analyse : cas et relation.

--8<-- "obliqui-frequences.fr.md"

## Exemples

Les mots en couleur sont le verbe et son complément.

--8<-- "obliqui-exemples.fr.md"
