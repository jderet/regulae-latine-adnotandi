# Subordonnées circonstancielles

*ubi dominus odit*, *si ante non fiat repetitio*, *quia me colitis*, *quamquam fessus* : une proposition introduite par un subordonnant dit le temps, la cause, la condition ou la concession de l'action principale. UD la rattache au prédicat qu'elle modifie en `advcl`, et le subordonnant à son propre prédicat en `mark`. Les treebanks s'accordent sur ce principe. Ils divergent sur les mots qui sont à la fois subordonnants et adverbes relatifs ou interrogatifs (*ubi*, *quando*, *quotiens*), sur *nisi* « sauf », sur les subordonnants composés (*simul ac*, *pro eo quod*) et sur les propositions sans verbe (*quamquam fessus*).

## Règle

!!! abstract "Norme"
    **CIR-1.** Une proposition circonstancielle dépend du prédicat qu'elle modifie en `advcl`, sans sous-type de sens. Ce prédicat peut être celui de la principale ou celui d'une autre subordonnée. Le subordonnant est `SCONJ` et dépend du prédicat de sa proposition en `mark`. Les seuls sous-types sont ceux des autres fiches : `advcl:cmp` ([CMP-3](comparatio.md#regle)), `advcl:abs` ([ABS-1](ablativus-absolutus.md#regle)), `advcl:pred` ([PRD-1](praedicatiuum.md#regle)), `advcl:relcl` ([REL-2](relativa.md#regle)).

    **CIR-2.** Sont `SCONJ` :

    - temps : *cum*, *ubi*, *ut*, *quando*, *quotiens*, *postquam*, *posteaquam*, *antequam*, *priusquam*, *dum*, *donec*, *quoad*, *simul* (*ac*), *quandoque*, *quandocumque*, et, au sens de « dès que », *mox*, *statim*, *primum* devant un verbe fini subordonné (latin tardif) ;
    - cause : *quia*, *quoniam*, *quod*, *quandoquidem*, *siquidem*, *quatenus*, et *cum* ;
    - condition : *si*, *nisi*, *ni*, *sin*, *siue*, *seu*, et *dum*, *modo*, *dummodo* « pourvu que » ([FOC-4](focus.md#regle)) ;
    - concession : *etsi*, *etiamsi*, *tametsi*, *quamquam*, *quamuis* (sauf l'adverbe de degré, [CMP-7](comparatio.md#regle)), et *licet* employé comme conjonction ;
    - but et conséquence : *ut*, *ne*, *quo*, *quominus*, *quin* ([UT-2](ut-completiva.md#regle)), *qui* au sens d'*ut* en latin archaïque (*efficite qui detur tibi*, [UT-1](ut-completiva.md#regle)) et *quatenus* au même sens en latin tardif.

    **CIR-3.** Au sens de lieu, *ubi*, *unde*, *quo* et *qua* sont des adverbes relatifs, non des subordonnants. Ils sont `ADV`, avec la relation `advmod:lmod` dans leur propre proposition. Leur proposition est `acl:relcl` de l'antécédent (*locus ubi…*), ou `advcl:relcl` s'il n'y en a pas (*ubi me recondam* interrogatif : voir REL-5). Au sens de temps (« quand », « dès que »), *ubi* relève de CIR-2.

    **CIR-4.** La place de la proposition n'y change rien : avant, après ou à l'intérieur de la principale, elle dépend du même prédicat. Un corrélatif de la principale dépend du prédicat principal, et la subordonnée ne se rattache pas à lui. Ces corrélatifs sont *tum*, *ita*, *sic*, *eo* (l'adverbe « pour cela », non l'ablatif de *is*), *ideo*, *idcirco*, *propterea* et *tamen*. Ils sont `advmod`, ou `advmod:tmod` pour *tum*. Dans *tum demum*, *demum* est `advmod:emph` de *tum* ([FOC-1](focus.md#regle)).

    **CIR-5.** Subordonnants composés :

    - Écrits en deux mots contigus (*simul ac*, *ut primum*, *postea quam*, *ante quam*, *prius quam*, *etiam si*, *tam etsi*) : le premier mot est `mark` et garde sa catégorie ([FIX-1](fixed.md#regle) : *simul*, *postea*, *prius*, *etiam*, *tam* `ADV`, *ante* `ADV` selon [PRE-4](praepositiones.md#regle), *ut* `SCONJ`), et les suivants en dépendent en `fixed`.
    - Séparés (*prius… quam*, *ante… quam*) : le premier mot est `advmod:tmod` du prédicat principal ([LT-3](loca-tempora.md#regle)), et *quam* est `mark` de la subordonnée.
    - Préposition + pronom + *quod* (*pro eo quod*, *ex eo quod*, *in eo quod*) : *eo* garde sa relation (`obl`), et la proposition en *quod* est `acl` de *eo*.

    **CIR-6.** Une subordonnée sans verbe (*si quis*, *si forte*, *quamquam fessus*, *etsi iratus*, *nemo nisi Petrus*) prend pour tête le reste promu selon [ELL-1](ellipsis.md#regle). Ce reste est `advcl`, et le subordonnant est son `mark`. *nisi* « sauf », après une négation ou une interrogation (*non… nisi*, *nemo nisi*, *nihil nisi*), relève de cette règle : `advcl`, et non `advcl:cmp`, car ce n'est pas une comparaison de degré.

    **CIR-7.** *quamquam*, *etsi* ou *tametsi* en tête d'une phrase indépendante, au sens de « et pourtant » (*quamquam quid loquor ?*), restent `SCONJ` `mark`. Leur proposition est la racine.

    **CIR-8.** Deux subordonnées coordonnées : la seconde dépend de la première en `conj` ([CO-1](coordinatio.md#regle)). Chacune garde son propre subordonnant (*siue… siue*, *si… sin*). Un subordonnant qui n'est pas répété ne se rattache qu'au premier conjoint.

    **CIR-9.** Subordination « inversée » : quand *cum*, *donec* ou *ni* introduisent l'événement principal (*uix agmen processerat, cum Galli…* ; *labebar longius, ni me retinuissem*), la forme décide, non le sens. La proposition introduite par le subordonnant est `advcl` du prédicat de l'autre.

    **CIR-10.** Subordonnants accumulés (*nisi si*, *nisi quod*, *praeterquam quod*, *praeterquam si*, *quasi si*, *tamquam si*, *ut si*, *ac si*, *ut ne*) : ils ne forment pas une expression figée ([FIX-2](fixed.md#regle)). Chacun est `mark` du prédicat de la subordonnée. La relation de celle-ci est `advcl:cmp` si le premier est un comparatif (*quasi*, *tamquam*, *ut*, *ac* : [COR-1](correlatiuae.md#regle), [CMP-3](comparatio.md#regle)), `advcl` sinon. Un adverbe de renfort garde sa relation : *praesertim cum* et *maxime cum* ([FOC-3](focus.md#regle)), *quippe cum* ([PAR-2](particulae.md#regle)), *utpote cum* (`ADV` `advmod` du prédicat de la subordonnée).

    **CIR-11.** Cause niée puis cause vraie (*non quo… sed quia*, *non quod… sed*, *non quin… sed quia*) : les deux propositions sont coordonnées. La première est `advcl` du prédicat principal, *non* en est `advmod:neg`, et la seconde est `conj` de la première (CIR-8), avec *sed* pour `cc`. *quo*, *quod*, *quin* et *quia* sont `mark`.

    **CIR-12.** Mot de liaison en tête d'une principale qui suit sa subordonnée (*si…, at…*, *cum…, et…*, *si…, ergo…*, *ubi…, tum…*) : il n'y a pas de coordination entre la subordonnée et la principale. Le mot dépend du prédicat principal selon sa catégorie : *at*, *et*, *atque*, *sed* `cc` ([PAR-1](particulae.md#regle)), *ergo*, *igitur*, *itaque* `discourse` ([PAR-2](particulae.md#regle)), *tum*, *iam* `advmod:tmod`, *tamen*, *certe* `advmod` ([PAR-4](particulae.md#regle)).

    **CIR-13.** Subordonnée qui commente l'énoncé et non le fait (*ut ita dicam*, *ne multa dicam*, *nisi fallor*, *si quaeris*, *si me amas*) : elle garde la relation que lui donne son subordonnant, `advcl` du prédicat principal, et `advcl` du mot commenté si elle ne porte que sur lui. Elle n'est pas `parataxis` : seule une incise sans subordonnant l'est ([EX-5](extra.md#regle)). *ut opinor*, *ut ait*, *ut uidetur* sont `advcl:cmp` ([COR-1](correlatiuae.md#regle)), de même que *quantum scio* ([COR-6](correlatiuae.md#regle)), et *quod sciam* `advcl:relcl` ([REL-2](relativa.md#regle)).

    **CIR-14.** Condition sans subordonnant. Avec *et* (*dic… et eris magnus*), l'arbre suit la conjonction : le second verbe est `conj` du premier ([CO-1](coordinatio.md#regle)). Sans aucun mot de liaison, les deux propositions suivent [CO-5](coordinatio.md#regle). Le tour figé *absque te esset* « sans toi » est la seule exception : *esset* est la tête, `advcl` du prédicat principal, et *te* est son `obl`, avec *absque* pour `case`.

**Tests.**

1. *ubi* temps ou lieu ? Si on peut le remplacer par *cum* ou *postquam*, on applique CIR-2. Si on peut le remplacer par *in quo loco*, on applique CIR-3.
2. *cum* conjonction ou préposition ? *cum* + verbe fini est `SCONJ` (CIR-2). *cum* + ablatif est `ADP` `case`. *cum* X *tum* Y « non seulement X, mais surtout Y », entre deux termes de même fonction, est une coordination ([CO-6](coordinatio.md#regle)) ; *cum* + verbe fini… *tum* « quand…, alors » est une temporelle reprise par son corrélatif (CIR-2, CIR-4). Si *cum* peut être remplacé par *et*, c'est CO-6.
3. *quod*, *quia* ou *quoniam* circonstanciels ou complétifs ? Si la proposition répond à « pourquoi ? » et que le verbe principal est complet sans elle, on applique CIR-1. Si elle est l'objet ou le sujet du verbe (*dico quia…*, *accedit quod…*), voir la fiche des complétives en *quod*.
4. *si* conditionnel ou interrogatif ? Après un verbe de question ou d'attente (*quaero si*, *exspecto si*), *si* introduit une interrogative indirecte (`ccomp`). Ailleurs, on applique CIR-1.

**Fondements.** Pinkster (II, ch. 16) classe les propositions satellites selon leur sens : lieu (§ 16.6), temps (§ 16.7–16.18), manière (§ 16.33), cause (§ 16.39), but (§ 16.49), conséquence (§ 16.54), condition (§ 16.55), concession (§ 16.68–16.80). Le subordonnant y indique la relation de sens avec la principale, relation qu'un corrélatif de la principale peut rendre explicite : *ideo quia* (§ 16.2). Dans les propositions de lieu, le subordonnant a en outre une fonction dans sa propre proposition. *unde* est alors un adverbe relatif, comme les pronoms relatifs (§ 16.2). D'où CIR-3. Les subordonnants composés en préposition + *quod* sont décrits au § 16.84 : le groupe prépositionnel ne peut pas être supprimé, ce qui en fait le constituant de la principale, que la proposition en *quod* précise. Les propositions satellites sans verbe sont décrites aux § 16.114–16.119.

UD rattache toute proposition circonstancielle en `advcl` et son subordonnant en `mark`. Les sous-types de sens (temps, cause) ne sont pas prévus pour le latin. Tous les treebanks suivent ce principe : `SCONJ` `mark` · `advcl` est l'analyse la plus fréquente partout (de 45 % dans LLCT à 87 % dans Perseus).

Pour les règles suivantes, Pinkster (II) : § 16.10 et 16.62, *cum* inversé et *ni* de rupture (CIR-9) ; § 14.18 et 16.66, subordonnants renforcés, et § 16.84, *nisi quod*, *praeterquam quod* (CIR-10) ; § 16.46–16.47, cause niée (CIR-11) ; § 16.57, 19.24, 24.43 et 24.45, mots de liaison dans l'apodose (CIR-12) ; § 16.35–16.36, 16.49 et 16.63, propositions disjointes, qu'il tient pour des subordonnées (CIR-13) ; § 19.27, *et* de sens conditionnel, et I, § 4.15, *absque te esset* (CIR-14). Les subordonnants ajoutés à CIR-2 viennent des § 16.12–16.13, 16.25 et 16.37.

*qui* et *quatenus* au sens d'*ut* sont décrits en II, § 15.88 et 16.52 (Ter. *An.* 334–335).

**Par rapport à adnotationes-latinae.** La norme est la même pour le principe (`advcl`, `mark`). Elle précise *ubi* au sens de lieu (CIR-3), les subordonnants composés (CIR-5), *nisi* « sauf » (CIR-6) et *quamquam* en tête de phrase (CIR-7).

## En bref

| Norme | *si*, *cum*, *quia* + verbe | *ubi* « quand » | *ubi* « où » | *quando* | *nemo nisi Petrus* |
|---|---|---|---|---|---|
| UD (règle générale) | `SCONJ` `mark`, proposition `advcl` | `mark` | adverbe relatif | `mark` ou adverbe | — |
| [CIRCSE](../normes/circse.md) | `mark` · `advcl` | `SCONJ` `mark` | `ADV` `advmod:lmod` | **`ADV` `advmod:tmod`** | `mark` · `advcl` |
| [Perseus](../normes/perseus.md) | `mark` · `advcl` | `SCONJ` `mark` (parfois `ADV` `mark`) | `ADV` `advmod:lmod` | `ADV` `advmod` | `mark` ; `obl` ou `nmod` |
| [PROIEL (UD)](../normes/proiel-ud.md) | `mark` · `advcl` | **`ADV` `advcl`** | `ADV` `advcl` ou `advmod` | `ADV` `advcl` | **`ADV` `mark` · `advcl:cmp`** |
| [ITTB](../normes/ittb.md) | `mark` · `advcl` | `SCONJ` `mark` | `ADV` `advmod:lmod` | **`SCONJ` `mark`** | `mark` · `advcl` |
| [LLCT](../normes/llct.md) | `mark` · `advcl` | — | `ADV` `advmod:lmod` (*ubi dicitur*) | `SCONJ` `mark` | **`CCONJ` `mark`**, racine |
| [UDante](../normes/udante.md) | `mark` · `advcl` | `SCONJ` `mark` | `ADV` `advmod:lmod` | `ADV` `advmod:tmod` | `mark` · `advcl` |
| [LDT](../normes/ldt.md) | conjonction `AuxC` tête ; verbe `ADV` en dessous | `AuxC` | | | |
| [PROIEL](../normes/proiel.md) | conjonction tête (`adv`) ; verbe `pred` en dessous | `adv` | `adv` | `adv` | |
| [adnotationes-latinae](../normes/adnotationes.md) | `mark` · `advcl` | non précisé | `advmod:lmod` (liste fermée) | non précisé | non précisé |

### Points de divergence

- ***ubi* et *quando*.** Ce sont, à l'origine, des adverbes relatifs et interrogatifs. CIRCSE, UDante et LLCT laissent *quando* adverbe (`advmod:tmod`) et n'emploient *ubi* `SCONJ` qu'au sens de temps. ITTB et LLCT font de *quando* un `SCONJ` (185 et 45 cas). PROIEL laisse les deux adverbes, avec la relation `advcl` (138 *ubi*, 26 *quando*). Le LDT et PROIEL font de la conjonction la tête de la proposition. La conversion vers UD la fait descendre en `mark`.
- ***nisi* « sauf ».** Après une négation (*non eicit daemones nisi in Beelzebub*), PROIEL fait de *nisi* un `ADV` `mark` d'une proposition `advcl:cmp` (111 cas), comme une comparaison. LLCT met en `CCONJ` le *nisi* initial des clauses de chartes (*nisi tantum… reddere debeamus*), dont la proposition devient racine (117 cas). Les autres treebanks gardent `SCONJ` `mark` · `advcl`.
- ***quia* complétif.** Dans le Nouveau Testament, *quia* et *quoniam* introduisent souvent une complétive après un verbe de parole (*dico uobis quia…*). PROIEL l'annote `ccomp` (303 *quia*). Voir la fiche des complétives en *quod*.
- **Proposition coordonnée ou racine.** Une part des subordonnées est `conj` d'une autre (CIRCSE 6 %) ou racine de la phrase (ITTB 6 %, LLCT 10 %). Ce dernier cas survient quand l'édition coupe la phrase avant la principale, ou dans les clauses de chartes.

## Fréquences

Chaque occurrence d'un subordonnant d'une liste fermée : *cum*, *ubi*, *quando*, *postquam*, *posteaquam*, *antequam*, *priusquam*, *dum*, *donec*, *quoad*, *quia*, *quoniam*, *si*, *nisi*, *ni*, *sin*, *etsi*, *etiamsi*, *tametsi*, *quamquam*, *quamuis*, *quotiens*. *cum* préposition est laissé de côté. *quod* l'est aussi, car il introduit surtout des complétives. Analyse : catégorie et relation du subordonnant, puis, s'il est `mark`, relation de la proposition qu'il introduit.

--8<-- "circumstantiales-frequences.fr.md"

## Exemples

Les mots en couleur sont le subordonnant et le prédicat de sa proposition. Le choix favorise *ubi* et *quando*, qui sont les mots les plus discutés. Les trois derniers exemples montrent *ubi* adverbe interrogatif dans CIRCSE, *nisi* « sauf » en `advcl:cmp` dans PROIEL, et *nisi* `CCONJ` racine dans LLCT.

--8<-- "circumstantiales-exemples.fr.md"
