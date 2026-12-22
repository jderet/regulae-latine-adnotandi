# Ablatif absolu

*Caesare duce*, *urbe capta*, *regnante Hludouuico* : un nom à l'ablatif et un prédicat accordé avec lui forment une proposition circonstancielle sans conjonction. Ce prédicat est le plus souvent un participe, parfois un nom ou un adjectif. Toutes les normes font du prédicat la tête du groupe et du nom son sujet. Elles diffèrent par le nom de la relation qui rattache le groupe au verbe principal.

## Règle

!!! abstract "Norme"
    **ABS-1.** Le prédicat de l'ablatif absolu est la tête du groupe. Il dépend du prédicat de la proposition principale en `advcl:abs`. Ce prédicat est un participe (*urbe capta*), un nom (*Caesare duce*, *me consule*) ou un adjectif (*Hannibale uiuo*). Un nom de l'esprit, du corps ou du vêtement du sujet avec un participe (*demisso capite discessit*) relève de [PRD-6](praedicatiuum.md#regle).

    **ABS-2.** Le nom à l'ablatif est le sujet de ce prédicat. Il est `nsubj:pass` si le prédicat est un participe passif (*urbe capta*). Il est `nsubj` dans tous les autres cas : participe actif ou déponent (*regnante Hludouuico*, *duce profecto*), nom ou adjectif prédicat.

    **ABS-3.** Un participe à l'ablatif sans nom (*audito*, *comperto*, *cognito quod…*) est encore `advcl:abs`. La proposition qui en dépend est son sujet (`csubj:pass`).

    **ABS-4.** Le nominatif absolu et l'accusatif absolu (Pinkster II, § 16.95 et § 16.97) suivent les mêmes règles, avec `advcl:abs`. Le génitif absolu (§ 16.96) aussi.

    **ABS-5.** Le relatif de liaison dans un ablatif absolu (*quibus rebus cognitis*) garde sa fonction de sujet (`nsubj:pass` de *cognitis*). Sa proposition est la racine de la phrase ([REL-4](relativa.md#regle)).

    **ABS-6.** Subordonnant dans l'ablatif absolu (*quasi re bene gesta*, *nisi munitis castris*, *quamuis repugnante populo*) : il est `mark` du prédicat, comme devant un verbe fini, et le groupe reste `advcl:abs`, puisque ce sous-type dépend de la forme ([GEN-6](principia.md#regle)). Devant un participe ou un adjectif accordé avec un nom de la principale (*quamquam fessus*, *quasi praeteriens*), il n'y a pas d'ablatif absolu : [CIR-6](circumstantiales.md#regle) ou [COR-2](correlatiuae.md#regle).

**Tests.** Ablatif absolu ou ablatif complément : si on peut supprimer le groupe sans rendre la phrase agrammaticale, et si le nom n'est pas un argument du verbe principal, on applique ABS-1. Dans *urbe potitus*, *urbe* est l'objet ablatif de *potior* (`obl:arg`). Ce n'est pas un ablatif absolu.

**Fondements.** Pinkster (II, § 16.85–16.119) fait de l'ablatif absolu une proposition circonstancielle non finie. Il y distingue le participe (§ 16.89–16.93), le prédicat nominal (§ 16.115) et les autres cas (§ 16.95–16.97, § 16.118). Le nom est le sujet de cette proposition, non un complément du verbe principal (§ 16.90). Le sous-type `advcl:abs` est celui de CIRCSE, Perseus, ITTB, UDante et LLCT. PROIEL ne le distingue pas, et la norme retient la majorité.

ABS-6 suit II, § 14.18 et 16.88–16.93 : un subordonnant précise le rapport de l'ablatif absolu à la principale sans en changer la construction.

**Par rapport à adnotationes-latinae.** La norme est la même. Elle étend la règle au participe sans nom et aux autres cas.

## En bref

| Norme | Participe → verbe principal | Nom → participe |
|---|---|---|
| [CIRCSE](../normes/circse.md), [Perseus](../normes/perseus.md), [ITTB](../normes/ittb.md), [UDante](../normes/udante.md) | `advcl:abs` | `nsubj:pass` (participe passif) ou `nsubj` (participe actif) |
| [LLCT](../normes/llct.md) | `advcl:abs` ; mais la formule de datation (*regnante domno nostro…*) est la racine d'une phrase sans verbe | idem |
| [PROIEL (UD)](../normes/proiel-ud.md) | `advcl`, sans sous-type : l'ablatif absolu ne se distingue pas des autres participes circonstanciels | idem |
| [LDT](../normes/ldt.md) | `ADV` | `SBJ` |
| [PROIEL](../normes/proiel.md) | `adv` | `sub` |
| [adnotationes-latinae](../normes/adnotationes.md) | `advcl:abs`, comme CIRCSE ; aussi pour un prédicat nominal (*Caesare duce* : *duce* tête) | `nsubj:pass` ou `nsubj` |

Le sous-type `advcl:abs` rend repérable une construction que les formats d'origine ne marquaient que par le cas : dans le LDT comme dans PROIEL, un ablatif absolu est un `ADV` / `adv` comme un autre, et on ne le reconnaît qu'à son sujet à l'ablatif.

### Points de divergence

- **Le choix de `nsubj` ou `nsubj:pass`** dépend de la voix du participe. Les participes passifs (*urbe capta*) dominent dans CIRCSE, Perseus et PROIEL (70 à 80 %). Dans ITTB et UDante, les deux sont à parts égales, car le latin scolastique et médiéval emploie beaucoup de participes présents (*mediante*, *existente*, *manente*).
- **LLCT** : 70 % des ablatifs absolus repérés sont la formule de datation *regnante* (avec le nom du souverain), annotée comme racine de la phrase. Le profil du treebank tient au genre documentaire, non à un désaccord sur l'analyse.
- **Prédicat nominal** (*me consule*, *Caesare duce*) : dans la norme CIRCSE, le nom ou l'adjectif prédicat est tête. Les fréquences ci-dessous ne comptent que les participes.

## Fréquences

Participes à l'ablatif qui ont un sujet à l'ablatif : relation du participe et relation du nom.

--8<-- "ablativus-absolutus-frequences.fr.md"

## Exemples

Les mots en couleur sont le participe et son sujet.

--8<-- "ablativus-absolutus-exemples.fr.md"
