# Adverbes focalisants

*opus Placentinis quoque*, *etiam cum uxore*, *est et alia obseruatio*, *uel Priamo miseranda*, *paucis modo diebus*, *hoc solum*, *tantum ad rem*, *tum demum*, *saltem*, *praesertim cum*. Ces particules d'emphase portent sur un mot ou un groupe, qui est leur portée : elles l'ajoutent à d'autres, en font le cas extrême, l'isolent ou le mettent en avant. La norme adnotationes-latinae leur donne `advmod:emph`. Les treebanks divergent sur deux points :

- la relation : `advmod:emph`, `advmod` ou `discourse` (PROIEL) ;
- la catégorie de *et* « aussi, même » (`CCONJ` dans ITTB, LLCT et UDante).

## Règle

!!! abstract "Norme"
    **FOC-1.** Les particules d'emphase sont `advmod:emph` et dépendent du mot qui est leur portée. Cela vaut pour les additives et les scalaires (*etiam*, *quoque*, *et* et *uel* « aussi, même », *adeo* « même, justement »), les exclusives (*solum*, *tantum*, *modo*, *tantummodo*, *solummodo*, *dumtaxat*) et les particularisantes (*saltem*, *demum*, *praesertim*, *imprimis*). Si la portée est toute la proposition, ou le prédicat lui-même, elles dépendent du prédicat.

    **FOC-2.** Catégories :

    - *quoque* est `PART` (norme adnotationes-latinae) ;
    - *et* et *uel* « aussi, même » sont `ADV` ([CO-2](coordinatio.md#regle) ne vaut que pour leur emploi coordonnant) ;
    - les autres particules sont `ADV`.

    **FOC-3.** Portée et place. La particule dépend de la tête du constituant qui est sa portée, et sa place permet de le trouver. *quoque*, *solum*, *modo*, *demum*, *dumtaxat* et *adeo* suivent leur portée : ils dépendent de la tête du constituant qui les précède immédiatement. Exception : dans *non solum* et *non modo*, *solum* et *modo* précèdent leur portée (FOC-5). Après *atque*, *ac* ou *et*, *adeo* précède sa portée, le second conjoint, et dépend de sa tête (*hoc consilio atque adeo hac amentia*). *etiam*, *et*, *uel*, *saltem*, *praesertim* et *imprimis* précèdent leur portée : ils dépendent de la tête du constituant qui les suit immédiatement. *tantum*, *tantummodo* et *solummodo* n'ont pas de place fixe : ils dépendent de la tête de celui des deux constituants voisins que le sens oppose à d'autres (*locum tantum… mutarat* « il n'avait changé que le lieu » : *locum* ; *tantummodo gloriae auidus* « avide de gloire seulement » : *gloriae*). Si le sens ne permet pas de choisir, ils dépendent du constituant qui les précède, comme *solum*, et en tête de proposition de celui qui les suit. Si la portée est une proposition subordonnée (*praesertim cum*, *saltem si*), la particule dépend du prédicat de cette subordonnée. *etiam si* écrit en contact n'en relève pas : c'est un subordonnant composé ([CIR-5](circumstantiales.md#regle)).

    **FOC-4.** Ne sont pas des particules d'emphase et gardent leur analyse ordinaire :

    - *quidem* et *equidem* : `PART` `discourse` (norme adnotationes-latinae, [NEG-4](negatio.md#regle)) ;
    - *modo* « tout à l'heure » : `advmod:tmod` ([LT-3](loca-tempora.md#regle)) ;
    - *modo* nom (*hoc modo*) : `NOUN` `obl` ;
    - *modo* « pourvu que » : `SCONJ` `mark` ;
    - *modo… modo* « tantôt… tantôt » : chaque *modo* est `advmod:tmod` de son prédicat ;
    - *tantum* « tant » (*tantum ualet*) : `advmod` ;
    - *tantum* déterminant (*tantum pecuniae*) : `DET` ([DET-1](determinans.md#regle)) ;
    - *solum* « sol » : `NOUN` ;
    - *quoque* forme de *quisque* : `DET` épithète (*quinto quoque sulco*), `PRON` seul (*de quoque*) ([DET-3](determinans.md#regle)) ;
    - *maxime* et *imprimis* adverbes de degré qui modifient un adjectif ou un verbe : `advmod` ;
    - *adeo* « à tel point, tellement » (*adeo… ut*) : `advmod` ([COR-8](correlatiuae.md#regle)).

    **FOC-5.** *non solum… sed etiam* et *non modo… sed etiam* : *solum*, *modo* et *etiam* sont `advmod:emph`, *non* est `advmod:neg`, et *sed* est `cc` ([CO-6](coordinatio.md#regle)). *solum* et *modo* dépendent de la tête du premier terme, qui les suit, et *non* dépend de *solum* ou de *modo*, le mot qu'il nie ([NEG-1](negatio.md#regle)). *etiam* et *sed* dépendent de la tête du second terme (*non solum Romae sed etiam Athenis* : *solum* → *Romae*, *etiam* → *Athenis*).

    **FOC-6.** *praecipue*, *potissimum*, *maxime* « surtout », *utique*, *certe* « du moins » : quand ils portent sur un constituant (*haec potissimum causa*, *hoc certe tempore*), ils sont `ADV` `advmod:emph` de sa tête, comme *praesertim*. *potissimum* suit d'ordinaire sa portée, les autres la précèdent ; le sens décide si les deux sont possibles. Quand ils portent sur le verbe ou sur toute la phrase (*certe scio*, *maxime uolo*), ils sont `advmod` du prédicat ([PAR-4](particulae.md#regle)). *hodieque* « encore aujourd'hui » est un seul mot, `ADV` `advmod:tmod`. Dans *non nisi* « seulement », *non* nie le prédicat, et le terme en *nisi* suit [CIR-6](circumstantiales.md#regle).

**Tests.**

1. Emphase ou degré ? Si la particule peut être supprimée sans changer ce qui est affirmé, et qu'elle indique seulement l'ajout, l'exclusion ou le relief d'un constituant, c'est FOC-1. Si elle répond à « combien ? » ou « à quel point ? », c'est un adverbe de degré (`advmod`).
2. *et* coordonnant ou focalisant ? Si l'on ne trouve pas, avant *et*, de conjoint de même fonction, *et* est focalisant (« aussi », « même ») : FOC-1. Le premier terme d'une paire (*et… et*, *uel… uel*) reste coordonnant ([CO-2](coordinatio.md#regle)) : c'est le conjoint qu'il ouvre qui précède l'autre.
3. Particule d'emphase ou adverbe de proposition ? Les critères formels de Pinkster (§ 22.20) : une particule d'emphase ne peut être coordonnée à un mot semblable (*et*, *-que*, *sed*), ne peut être suivie de *quidem*, et n'ouvre pas la phrase. Un mot qui échappe à ces restrictions, ou qui porte sur toute la proposition comme adverbe de degré (*in primis* « particulièrement », *maxime*), est `advmod` (FOC-4).

**Fondements.** Pinkster (II, § 22.20–22.24) distingue les particules d'emphase des adverbes de proposition. Elles ont un mot ou un groupe dans leur portée, et elles ne se coordonnent pas entre elles (§ 22.20), d'où FOC-1 et le test 1. Pinkster en donne trois critères formels : pas de coordination avec un mot semblable, pas de *quidem* à leur suite, jamais en tête de phrase. *in primis* y échappe, et il est alors un adverbe de degré qui porte sur la proposition (§ 22.20, ex. c ; § 10.68). D'où le test 3. Ces critères valent pour toute la classe : les trois types qu'il distingue ensuite, additives, exclusives et particularisantes, le sont « surtout sur des bases sémantiques larges » (§ 22.20, n. 84). Le sens sépare les sous-classes, la syntaxe les réunit. Une seule relation, `advmod:emph`, rend donc compte de *solum* comme d'*etiam*. Les particularisantes peuvent aussi servir d'adverbes de proposition (§ 22.24) ; elles sont alors `advmod`, selon le test 3. UD emploie d'ailleurs `advmod:emph` pour les particules exclusives dans d'autres langues (tchèque *jen*, *pouze* « seulement »). Il les classe en additives (*quoque*, *et*, *etiam*, § 22.21), additives scalaires (« même » : *et*, *etiam*, *uel*, *adeo*, § 22.22), exclusives (*modo*, *solum*, *tantum*, *tantummodo*, § 22.23) et particularisantes (§ 22.24). La place fonde FOC-3. *quoque* suit le mot de sa portée (§ 22.20). *et* et *etiam* le précèdent (§ 22.21). *adeo* « même, justement » le suit, sauf après *atque*, où il précède le second conjoint (§ 22.22, ex. m : *hoc consilio atque adeo hac amentia*). *modo* et *solum* le suivent d'ordinaire (§ 22.23). *tantum* et *tantummodo* ont le même sens que *solum*, mais leur place est « moins contrainte » (§ 22.23). Pinkster les montre après leur portée (*locum tantum*, *annum tantum modo*, *unum tantum*, *uulneribus tantummodo*) comme avant (*tantummodo commoditatis*, *tantummodo gloriae auidus*, *tantum modo ordinis*). La place ne suffit donc pas, et c'est le sens qui désigne la portée. Les treebanks ne tranchent pas non plus : *tantum* adverbe (`advmod` ou `advmod:emph`) y dépend d'un mot qui le précède dans 523 cas, et d'un mot qui le suit dans 332. *solummodo*, rare et tardif, que Pinkster cite une fois, avant sa portée (*qui uos solummodo occidere possunt*, Tert.), suit *tantummodo*. La règle par défaut reprend celle de *solum*, dont ces mots ont le sens. C'est aussi la pratique d'ITTB, le seul treebank où ces mots sont nombreux : *tantum* y dépend surtout du constituant qui le précède (244 cas, contre 40 pour celui qui le suit). LLCT les rattache au prédicat, ce qui perd la portée. Ce défaut a été validé le 13 décembre 2026. *adeo* « tellement » (*adeo… ut*) est un adverbe de degré, d'où FOC-4. Pinkster traite *quidem* et *equidem* à part, parmi les particularisantes au rôle interactionnel (§ 22.25). La norme les met en `discourse`, d'où FOC-4.

FOC-6 suit II, § 22.21–22.40, qui range *praecipue*, *potissimum* et *maxime* parmi les particularisants avec *praesertim*, et leur donne les deux portées.

**Par rapport à adnotationes-latinae.** La norme met *etiam*, *quoque* et *et* « même » en `advmod:emph`. Elle fait de *quoque* et *quidem* des `PART`, d'*etiam*, *et* et *uel* « même » des `ADV`, et de *quidem* un `discourse`. La présente fiche reprend ces choix. **Écart validé** (12 décembre 2026) : elle étend `advmod:emph` aux autres particules d'emphase de Pinkster, exclusives (*solum*, *tantum*, *modo*) et particularisantes (*saltem*, *demum*, *praesertim*). La norme ne les nomme pas, et sa règle générale les mettrait en `advmod`. Pinkster en fait une seule classe avec *etiam* et *quoque* (§ 22.20). Les treebanks, sauf UDante pour *solum* (48 cas), emploient `advmod` : ITTB pour quelque 550 *solum* et 390 *tantum*, LLCT pour quelque 330 *tantum*. La norme les suit pour *tantum* « tant » et *modo* « tout à l'heure » (FOC-4), non pour l'emploi exclusif. FOC-6 étend cette analyse à *praecipue*, *potissimum*, *maxime*, *utique* et *certe* quand ils portent sur un constituant (22 décembre 2026, d'après Pinkster) ; la norme n'en parle pas et les laisse `advmod`.

## En bref

| Norme | *etiam* | *quoque* | *et* « aussi » | *solum*, *tantum* « seulement » |
|---|---|---|---|---|
| UD (règle générale) | `advmod` | `advmod` | `advmod` | `advmod` |
| [CIRCSE](../normes/circse.md) | `advmod:emph` | `PART` `advmod:emph` ; parfois `discourse` | `ADV` ou **`CCONJ`** `advmod:emph` | `advmod` |
| [Perseus](../normes/perseus.md) | `advmod:emph` | `PART` `advmod:emph` | **`CCONJ`** `advmod:emph` | `advmod` |
| [PROIEL (UD)](../normes/proiel-ud.md) | **`discourse`** | **`ADV` `discourse`** | **`discourse`** | `advmod` |
| [ITTB](../normes/ittb.md) | `advmod:emph` | `PART` `discourse` | **`CCONJ`** `advmod:emph` | `advmod` |
| [LLCT](../normes/llct.md) | `advmod` | — | **`CCONJ`** `advmod:emph` | `advmod` |
| [UDante](../normes/udante.md) | `advmod:emph` | `PART` **`discourse`** | **`CCONJ`** `advmod:emph` | *solum* `advmod:emph`, *tantum* `advmod` |
| [adnotationes-latinae](../normes/adnotationes.md) | `ADV` `advmod:emph` | `PART` `advmod:emph` | `ADV` `advmod:emph` | `advmod` (cas général) |

### Points de divergence

- ***discourse*.** PROIEL rattache *etiam* (403 cas), *et* « aussi » (545) et *quoque* (59) en `discourse`, comme des connecteurs.
- ***et* « aussi ».** ITTB (870 cas), LLCT (486), Perseus (45) et UDante (72) le gardent en `CCONJ`, avec la relation `advmod:emph`. CIRCSE partage à égalité entre `CCONJ` et `ADV`.
- **Exclusives.** Seul UDante met *solum* en `advmod:emph` (48 cas). Les autres treebanks emploient `advmod` pour *solum* et *tantum*.

## Fréquences

Chaque *etiam*, *quoque*, *solum*, *tantum*, *tantummodo*, *solummodo*, *modo*, *dumtaxat*, *saltem*, *demum*, *praesertim* et *imprimis* est compté avec sa catégorie et sa relation. Sont écartés les noms, les déterminants et *modo* conjonction. Chaque *et* ou *uel* qui n'est ni coordonnant ni figé est aussi compté.

--8<-- "focus-frequences.fr.md"

## Exemples

Le mot en couleur est la particule. Les deux derniers exemples montrent *etiam* en `discourse` dans PROIEL et *et* « aussi » en `CCONJ` dans ITTB.

--8<-- "focus-exemples.fr.md"
