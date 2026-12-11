# Coordination par *-que*

*Senatus populusque Romanus*, *Lauiniaque uenit litora* : l'enclitique *-que* coordonne en se collant au premier mot du second conjoint. Pour *et*, les treebanks UD s'accordent : le premier conjoint est tête, les suivants sont `conj`, et la conjonction est `cc` sur le conjoint qu'elle introduit. *-que* pose en plus deux questions. Faut-il le séparer de son hôte, et comment ? Faut-il le rattacher à son hôte, ou à la tête du conjoint, qui n'est pas toujours le même mot ?

## Règle

!!! abstract "Norme"
    **CO-1.** Le premier conjoint est la tête de la coordination. Chacun des suivants dépend de lui en `conj`.

    **CO-2.** Une conjonction de coordination (`CCONJ`, `cc`) dépend de la tête du conjoint qu'elle introduit, et non du mot auquel elle est attachée. C'est le cas de *et*, *atque*, *ac*, *-que*, *aut*, *uel*, *-ue*, *sed*, *nec*, *neque*. Dans *studiisque ardentibus ausum talia deposcunt*, *que* est rattaché à *deposcunt*. Dans une coordination à deux termes (*et… et*, *neque… neque*, *aut… aut*), chaque conjonction dépend de la tête de son propre conjoint, le premier compris.

    **CO-3.** *-que*, *-ue* et *-ne* forment avec leur hôte un mot multi-token (`4-5 uirumque` → `uirum` + `que`). *neque*, *nec* et *atque* restent un seul mot.

    **CO-4.** Un dépendant commun à tous les conjoints dépend du premier conjoint. Un dépendant propre à un conjoint dépend de ce conjoint.

    **CO-5.** Les conjoints juxtaposés sans conjonction sont aussi `conj`, à condition d'avoir la même fonction et d'être sur le même plan (*ueni, uidi, uici*). Deux propositions indépendantes juxtaposées sans rapport de série sont `parataxis` : incise, explication, discours direct introduit sans verbe.

    **CO-6.** Les couples *non solum… sed etiam*, *cum… tum* et *et… et* sont des coordinations. *non* est `advmod:neg`, *solum* et *etiam* sont `advmod:emph` ([FOC-1](focus.md#regle)), *sed* est `cc`, *cum* et *tum* `cc`.

    **CO-7.** Coordination épitactique, c'est-à-dire une précision ajoutée par un coordonnant sans conjoint correspondant dans ce qui précède (*multa euenient, et merito meo* ; *prohibiti estis, et prohibiti summa cum iniuria* ; *ueteranos tueri debeo, sed eos quibus sanitas est* ; *idque*, *et quidem*). La précision dépend de la tête de ce qu'elle précise en `conj:expl`, et le coordonnant est son `cc` (norme adnotationes-latinae). Si la précision n'a pas de verbe, son premier reste est la tête selon [ELL-1](ellipsis.md#regle). La reformulation par *id est*, *scilicet*, *uidelicet* relève de [PAR-5](particulae.md#regle).

    **CO-8.** Un mot répété à la suite sans coordonnant pour l'insistance (*iam iam*, *ego ego*, *i i*) : la répétition dépend du premier mot en `flat:redup`. Avec un coordonnant (*iam iamque*, *magis magisque*, *etiam atque etiam*), c'est une coordination ordinaire (CO-1, CO-2).

**Tests.** Juxtaposition sans conjonction : si on peut ajouter *et* entre les deux sans changer le sens, on applique CO-5 (`conj`). Sinon, c'est une `parataxis`.

**Fondements.** Pinkster (II, ch. 19) distingue la coordination avec conjonction (§ 19.2) et sans conjonction (§ 19.14), les conjonctions copulatives et disjonctives (§ 19.23, § 19.43), l'adversative (§ 19.61) et les quasi-coordinations (§ 19.71). UD analyse la coordination en mettant le premier conjoint en tête et en rattachant la conjonction au conjoint qui la suit. C'est sa règle générale. Elle est appliquée par CIRCSE, PROIEL, ITTB, LLCT et UDante (de 0 à 7 % d'écarts). Perseus est le seul à rattacher la conjonction à son hôte, dans 65 % des cas. Cela vient de la conversion du LDT.

La coordination épitactique (§ 19.67), qui ajoute une précision sans conjoint correspondant, justifie le sous-type `conj:expl` (CO-7).

**Par rapport à adnotationes-latinae.** La norme est la même pour les conjoints (CO-1 à CO-4), pour `conj:expl` (CO-7) et pour `flat:redup` (CO-8) et pour l'asyndète en série (*ueni, uidi, uici* : `conj`). **Écart proposé, à valider** : la norme réserve `parataxis` à la parenthèse et à la proposition insérée, et fait `conj` de toutes les propositions principales juxtaposées. CO-5 met aussi en `parataxis` la proposition juxtaposée qui explique ou justifie la précédente sans être sur le même plan. Pinkster distingue la coordination asyndétique (§ 19.14) de la simple juxtaposition de phrases, et UD réserve `conj` aux éléments de même rang.

## En bref

| Norme | Découpage de *-que* | *-que* rattaché à | *neque*, *nec* |
|---|---|---|---|
| [CIRCSE](../normes/circse.md), [ITTB](../normes/ittb.md), [UDante](../normes/udante.md) | mot multi-token (`4-5 uirumque` → `uirum` + `que`) | la tête du conjoint (*Lauiniaque uenit* : *que* → *uenit*) | un seul mot |
| [Perseus](../normes/perseus.md) | mot multi-token | **son hôte**, même quand l'hôte n'est pas la tête du conjoint | découpé (*nec* → *ne* + *c*) |
| [PROIEL (UD)](../normes/proiel-ud.md) | token séparé, sans ligne de plage | la tête du conjoint | découpé (*ne* + *que*) |
| [LLCT](../normes/llct.md) | token séparé, *que* étant souvent écrit à part dans les chartes ; mot multi-token sinon | la tête du conjoint | parfois découpé |
| [LDT](../normes/ldt.md) | mot séparé, écrit `-que` | *-que* est **tête de la coordination** (`COORD`), et les conjoints en dépendent avec le suffixe `_CO` | |
| [PROIEL](../normes/proiel.md) | mot séparé | *que* est **tête de la coordination**, et les conjoints portent la relation du groupe | découpé |
| [adnotationes-latinae](../normes/adnotationes.md) | mot multi-token | la tête du conjoint, comme CIRCSE | un seul mot |

Les formats d'origine font de la conjonction la tête de la coordination. UD en fait un dépendant du conjoint qui suit. La conversion doit donc choisir à quel mot du second conjoint rattacher *-que*. La règle UD est de rattacher la conjonction à la tête du conjoint.

### Points de divergence

- **Hôte ou tête du conjoint.** Dans *Confremuere omnes studiisque ardentibus ausum talia deposcunt* (Perseus), le second conjoint est *studiis … deposcunt*, dont la tête est *deposcunt*. Perseus rattache pourtant *que* à *studiis*, son hôte, et la coordination ne se lit plus que par la relation `conj` de *deposcunt*. Part des *-que* rattachés à un hôte qui n'est pas la tête de son conjoint :

  | CIRCSE | Perseus | PROIEL | ITTB | LLCT | UDante |
  |---:|---:|---:|---:|---:|---:|
  | 3 % | 65 % | 2 % | 0 % | 0 % | 7 % |

- **Découpage.** C'est une différence de tokenisation, non de syntaxe. Elle compte toutefois pour l'évaluation : un analyseur entraîné sur PROIEL produit un token *que* là où le texte de référence de CIRCSE attend un mot multi-token.
- ***neque* découpé.** PROIEL coupe *neque* en *ne* + *que* (754 cas), et Perseus *nec* en *ne* + *c* (100 cas). CIRCSE, ITTB et UDante gardent un seul mot (CCONJ). Ces cas sont exclus des fréquences ci-dessous.

## Fréquences

Chaque *-que* en `cc` (hors *neque*) : découpage (MWT : mot multi-token ; token : mot séparé), puis mot de rattachement (hôte ou autre mot) et relation de ce mot.

--8<-- "coordinatio-frequences.fr.md"

## Exemples

Les mots en couleur sont *que*, le mot auquel il est rattaché et, s'il est différent, son hôte.

--8<-- "coordinatio-exemples.fr.md"
