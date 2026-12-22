# Corrélatives et comparatives de manière

*estote perfecti sicut pater uester perfectus est*, *mitto uos sicut oues*, *sicut Ecclesia suum habet fundamentum, sic et Imperium*, *tam fortis quam prudens*, *tantus… quantus*, *talis… qualis*, *quo plures, eo melius*, *tam de casis quam de rebus*. La comparaison de manière ou d'égalité met en relation deux termes au moyen d'un subordonnant (*ut*, *sicut*, *uelut*, *tamquam*, *quasi*, *quemadmodum*, *prout*) ou d'une paire corrélative (*ita… ut*, *tam… quam*, *tantus… quantus*). UD Latin donne `advcl:cmp` aux propositions comparatives. Les treebanks divergent sur trois points :

- `advcl:cmp` ou simple `advcl` pour la manière (ITTB) ;
- la catégorie de *sicut* (`ADV` dans PROIEL) ;
- le rattachement de la proposition au prédicat ou au mot corrélatif.

## Règle

!!! abstract "Norme"
    **COR-1.** Une proposition de manière ou de comparaison introduite par *ut*, *sicut*, *sicuti*, *uelut*, *ueluti*, *tamquam*, *quasi*, *quemadmodum*, *ceu*, *prout* est `advcl:cmp` du prédicat qu'elle modifie. Le subordonnant est `SCONJ` et dépend du prédicat de sa proposition en `mark`. Le prédicat qu'elle modifie peut aussi être un nom ou un adjectif prédicatif (*perfecti sicut pater*).

    **COR-2.** Une comparative de manière sans verbe (*sicut oues*, *uelut umbra*, *tamquam hostis*, *ut consul*) suit [ELL-3](ellipsis.md#regle). Le reste promu est `advcl:cmp`, et le subordonnant est son `mark`. Ce n'est pas `obl:cmp` : seule la comparaison de degré à un terme ([CMP-2](comparatio.md#regle)) l'emploie.

    **COR-3.** Un corrélatif de manière dans la principale (*ita*, *sic*, *item*, *proinde*, *perinde*, *eodem modo*) dépend du prédicat principal en `advmod` (ou `obl` s'il est nominal). La subordonnée dépend aussi de ce prédicat, et non du corrélatif ([CIR-4](circumstantiales.md#regle)). Cela vaut que la subordonnée précède (*sicut… sic*) ou suive (*ita… ut*).

    **COR-4.** Comparaison d'égalité (*tam… quam*, *aeque… ac*, *non minus… quam*) : *tam* est `advmod` du mot qu'il gradue. La proposition ou le terme introduit par *quam* dépend de ce même mot ([CMP-5](comparatio.md#regle)), en `advcl:cmp`, avec *quam* pour `mark`, s'il contient un verbe, et en `obl:cmp`, avec *quam* pour `case`, s'il n'est qu'un terme ([CMP-2](comparatio.md#regle), [CMP-3](comparatio.md#regle)).

    **COR-5.** *tam… quam* « aussi bien… que », sans mot gradué et entre deux termes de même fonction (*tam de casis quam de rebus*, *tam clerici quam laici*), est une coordination ([CO-6](coordinatio.md#regle)). Le second terme est `conj` du premier. *tam* et *quam* sont `CCONJ`, et chacun est `cc` du terme qu'il introduit.

    **COR-6.** *tantus… quantus*, *talis… qualis*, *tot… quot*, *totiens… quotiens* : la proposition de *quantus*, *qualis*, *quot* ou *quotiens* est comparative. Elle est `advcl:cmp` du corrélatif, qui porte le degré ou la qualité ([CMP-5](comparatio.md#regle)). Le relatif garde sa fonction dans sa proposition ([REL-3](relativa.md#regle)). Le corrélatif garde la sienne : `det` d'un nom, attribut, `obj`… *tantus*, *talis*, *quantus* et *qualis* sont `DET` ([DET-1](determinans.md#regle)). Sans corrélatif (*qualis erat*, *quantum potest*, *quantum scio*, *quantum ad me attinet*), la proposition de *quantus*, *qualis* ou *quot* est `advcl:cmp` du prédicat qu'elle modifie. *quotiens* sans *totiens* est un subordonnant temporel « chaque fois que » : `SCONJ` `mark`, proposition `advcl` ([CIR-2](circumstantiales.md#regle)).

    **COR-7.** Comparaison proportionnelle (*quo… eo*, *quanto… tanto*) : *quo* et *quanto* sont la mesure de la différence dans leur proposition, en `obl` ([CMP-6](comparatio.md#regle)). Leur proposition est `advcl:cmp` du prédicat principal. *eo* (ablatif de *is*, `DET`) et *tanto* sont `obl` du comparatif de la principale.

    **COR-8.** Une proposition consécutive annoncée par un corrélatif (*ita… ut*, *tam… ut*, *tantus… ut*, *adeo… ut*, *talis… ut*) n'est pas comparative. Elle est `advcl` du prédicat principal ([UT-2](ut-completiva.md#regle)), le corrélatif restant `advmod`, `amod` ou `det`.

    **COR-9.** *quasi*, *tamquam* ou *uelut* au sens de « pour ainsi dire » ou « environ », sans comparaison reconstructible (*quasi quidam*, *quasi decem*), sont `ADV` `advmod` du mot qu'ils modifient.

    **COR-10.** Proportion avec un superlatif ou un comparatif. *ut quisque… ita* (*ut quisque est optimus, ita minime…*), *quam… tam* (*quam maxime… tam maxime*, *quam magis… tam magis*) : la proposition en *ut* ou *quam* est `advcl:cmp` du prédicat principal, comme en COR-7, et son introducteur est `mark`. *ita* et *tam* sont `advmod` du prédicat principal, ou du mot qu'ils graduent. *quisque* garde sa fonction dans la première proposition.

    **COR-11.** *ut* restrictif ou explicatif. Avec un nom ou un groupe (*acuti homines, ut Siculi*, *multae, ut in homine Romano, litterae*, « pour un Romain »), il suit COR-2 : `advcl:cmp` du mot qualifié. Avec un verbe (*Clodius, ut erat furiosus*, *ut fit*, *ut temporibus illis*), la proposition est `advcl:cmp` du prédicat qu'elle explique. Un nom en *ut* « en qualité de » accordé avec un nom de la proposition (*ut consul*) dépend du verbe.

**Tests.**

1. Comparaison de degré ou de manière ? S'il y a un mot gradué (*tam fortis*, *aeque*, *magis*) ou un comparatif, c'est la comparaison de degré : le second terme dépend de ce mot (COR-4, [CMP-5](comparatio.md#regle)). Sinon, c'est la manière : le second terme dépend du prédicat (COR-1, COR-3).
2. Comparative ou consécutive ? Si la proposition peut se traduire par « que » au sens de « au point que » et ne fait pas de comparaison, c'est une consécutive (COR-8).
3. *tam… quam* coordination ? On essaie *et… et*. Si le sens est conservé et qu'aucun mot n'est gradué, c'est COR-5.

**Fondements.** Pinkster (II, § 16.33) décrit les propositions de manière, souvent appelées « comparatives de manière », comme des satellites. Un corrélatif de la principale (*sic*, *ita*, *proinde*) peut les annoncer, et elles peuvent aussi servir d'attribut (*sic est ut narro*). D'où COR-1 et COR-3. Les comparatives de degré, elles, sont des constituants exigés par l'élément comparatif, *tam* compris (§ 20.2). Elles ressemblent à la coordination (§ 20.2), d'où COR-4 et le test 1. Les consécutives sont des satellites distincts (§ 16.54), d'où COR-8.

UD Latin définit `advcl:cmp` pour les propositions comparatives. Quatre treebanks sur six (CIRCSE, Perseus, LLCT, UDante) emploient majoritairement `advcl:cmp` sous *sicut*, et UDante 113 fois. La norme adnotationes-latinae range expressément les propositions en *qualis* parmi les `advcl:cmp`, d'où COR-6.

COR-10 suit II, § 20.29–20.30. COR-11 suit II, § 16.35 et 20.25–20.26, et § 21.17 pour *ut* devant un prédicat secondaire.

**Par rapport à adnotationes-latinae.** La norme donne `advcl:cmp` aux comparatives en *ut*, *sicut*, *quam*, *tamquam* et *qualis*, et `advcl` aux consécutives en *tam… ut*. La présente fiche reprend ces choix et ne s'en écarte pas. Elle précise le rattachement, les comparatives sans verbe et *tam… quam* coordinatif.

## En bref

| Norme | *sicut pater perfectus est* | *sicut oues* | *tam fortis quam…* | *tam X quam Y* « et… et » |
|---|---|---|---|---|
| UD Latin | `advcl:cmp` | `advcl:cmp` | `advcl:cmp` | `conj` |
| [CIRCSE](../normes/circse.md) | `advcl:cmp` ; *prout* `advcl` | `advcl:cmp` | — | — |
| [Perseus](../normes/perseus.md) | `advcl:cmp` | `advcl:cmp` | `conj` | — |
| [PROIEL (UD)](../normes/proiel-ud.md) | ***sicut* `ADV` `advcl`** | ***sicut* `ADV` `mark`**, `advcl:cmp` | `advmod` | — |
| [ITTB](../normes/ittb.md) | **`advcl`** | **`advcl`** | — | — |
| [LLCT](../normes/llct.md) | `advcl:cmp` | `advcl:cmp` | `advcl:cmp` | **`advcl:cmp`** |
| [UDante](../normes/udante.md) | `advcl:cmp` | `advcl:cmp` | `advcl:cmp` | — |
| [adnotationes-latinae](../normes/adnotationes.md) | non précisé | non précisé | non précisé | non précisé |

### Points de divergence

- ***advcl* ou *advcl:cmp*.** ITTB rattache presque toutes les propositions en *sicut* en simple `advcl` (1 426 avec verbe, 820 sans verbe), et seulement 76 en `advcl:cmp`.
- **Catégorie de *sicut*.** PROIEL en fait un `ADV`. Quand la proposition a un verbe, *sicut* en est la tête en `advcl` (113 cas), et le verbe en dépend. Sans verbe, PROIEL l'emploie comme `mark` (96 cas).
- ***tam… quam* coordinatif.** LLCT analyse en `advcl:cmp` la formule des chartes *tam… quam* « aussi bien… que » (120 cas où la proposition ne dépend pas du mot gradué).
- ***prout*.** CIRCSE et UDante le rattachent en simple `advcl`.

## Fréquences

Trois cas sont comptés :

- chaque subordonnant de manière (*sicut*, *sicuti*, *uelut*, *ueluti*, *tamquam*, *quasi*, *quemadmodum*, *ceu*, *prout*), avec sa catégorie, sa relation et celle de sa proposition, selon que la tête de celle-ci est un verbe ou non ;
- chaque *tam* suivi de *quam*, avec la relation du second terme et son rattachement : au mot que modifie *tam*, au corrélatif ou ailleurs ;
- chaque *tantus*, *talis*, *tot*, *totiens* suivi du relatif correspondant, avec la relation de la proposition relative et son rattachement.

--8<-- "correlatiuae-frequences.fr.md"

## Exemples

Les mots en couleur sont le subordonnant, ou le corrélatif, et la tête du second terme. Les deux derniers exemples montrent une proposition en *sicut* en simple `advcl` dans ITTB, et *sicut* `ADV` `mark` dans PROIEL.

--8<-- "correlatiuae-exemples.fr.md"
