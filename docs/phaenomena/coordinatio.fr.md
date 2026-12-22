# Coordination par *-que*

*Senatus populusque Romanus*, *Lauiniaque uenit litora* : l'enclitique *-que* coordonne en se collant au premier mot du second conjoint. Pour *et*, les treebanks UD s'accordent : le premier conjoint est tête, les suivants sont `conj`, et la conjonction est `cc` sur le conjoint qu'elle introduit. *-que* pose en plus deux questions. Faut-il le séparer de son hôte, et comment ? Faut-il le rattacher à son hôte, ou à la tête du conjoint, qui n'est pas toujours le même mot ?

## Règle

!!! abstract "Norme"
    **CO-1.** Le premier conjoint est la tête de la coordination. Chacun des suivants dépend de lui en `conj`.

    **CO-2.** Une conjonction de coordination (`CCONJ`, `cc`) dépend de la tête du conjoint qu'elle introduit, et non du mot auquel elle est attachée. C'est le cas de *et*, *atque*, *ac*, *-que*, *aut*, *uel*, *-ue*, *sed*, *nec*, *neque*. Dans *studiisque ardentibus ausum talia deposcunt*, *que* est rattaché à *deposcunt*. Dans une coordination à deux termes (*et… et*, *neque… neque*, *aut… aut*), chaque conjonction dépend de la tête de son propre conjoint, le premier compris.

    **CO-3.** *-que*, *-ue* et *-ne* forment avec leur hôte un mot multi-token (`4-5 uirumque` → `uirum` + `que`). *neque*, *nec* et *atque* restent un seul mot.

    **CO-4.** Un dépendant commun à tous les conjoints dépend du premier conjoint, quelle que soit sa place, même s'il suit le dernier conjoint (*nutrit et fouet eam* : *eam* → *nutrit*). Un dépendant propre à un conjoint dépend de ce conjoint. Le partage est noté selon CO-9.

    **CO-5.** Les conjoints juxtaposés sans conjonction sont aussi `conj`, à condition d'avoir la même fonction, d'être sur le même plan et de ne pas désigner la même chose (*ueni, uidi, uici*). Deux noms au même cas qui désignent la même entité sont une apposition ([NOM-3](nomen.md#regle)). Deux propositions indépendantes juxtaposées sans rapport de série sont `parataxis` : incise, explication ou justification (le lien se rendrait par *nam* ou *enim*, non par *et*), discours direct introduit sans verbe. La relation adversative (*nolo uictimas; agninis placari uolo*), qu'on rendrait par *sed* ou *at*, reste `conj`.

    **CO-6.** Les couples *non solum… sed etiam*, *cum… tum* et *et… et* sont des coordinations. *non* est `advmod:neg`, *solum* et *etiam* sont `advmod:emph` ([FOC-1](focus.md#regle)), *sed* est `cc`, *cum* et *tum* `cc`. *cum… tum* n'est une coordination qu'entre deux termes de même fonction (*cum in pace tum in bello*) ; *cum* + verbe fini… *tum* est une temporelle avec corrélatif ([CIR-4](circumstantiales.md#regle)).

    **CO-7.** Coordination épitactique, c'est-à-dire une précision ajoutée par un coordonnant sans conjoint correspondant dans ce qui précède (*multa euenient, et merito meo* ; *prohibiti estis, et prohibiti summa cum iniuria* ; *ueteranos tueri debeo, sed eos quibus sanitas est* ; *idque*, *et quidem*). La précision dépend de la tête de ce qu'elle précise en `conj:expl`, et le coordonnant est son `cc` (norme adnotationes-latinae). Si la précision n'a pas de verbe, son premier reste est la tête selon [ELL-1](ellipsis.md#regle). Sans coordonnant, il n'y a pas de coordination épitactique : la précision est `appos` si elle est nominale ([NOM-3](nomen.md#regle)), `parataxis` si c'est une proposition (CO-5). La reformulation par *id est*, *scilicet*, *uidelicet* relève de [PAR-5](particulae.md#regle).

    **CO-8.** Un mot répété à la suite sans coordonnant pour l'insistance (*iam iam*, *ego ego*, *i i*) : la répétition dépend du premier mot en `flat:redup`. Avec un coordonnant (*iam iamque*, *magis magisque*, *etiam atque etiam*), c'est une coordination ordinaire (CO-1, CO-2).

    **CO-9.** Un argument partagé par des prédicats coordonnés est noté dans la couche enrichie (colonne `DEPS`). Cela concerne `nsubj`, `nsubj:pass`, `csubj`, `csubj:pass`, `obj`, `ccomp`, `xcomp` et `obl:arg`. L'arbre de base reste celui de CO-4. Dans `DEPS`, l'argument reçoit sa relation à chacun des conjoints qui le partagent (*bellum indixit aut intulit* : *bellum* a `obj` vers *indixit* et `obj` vers *intulit*). Un dépendant sans cette propagation est propre au premier conjoint. Dans une phrase où l'on propage, la colonne `DEPS` de chaque mot reprend sa tête et sa relation de base (`HEAD:DEPREL`), et les relations propagées s'y ajoutent. Dans les autres phrases, `DEPS` vaut `_`. Si le partage dépend de l'interprétation (*accepit panem et benedixit* : bénir le pain, ou bénir Dieu), c'est une ambiguïté du texte ([AMB-1 à AMB-7](ambiguitas.md#regle)). L'arbre de référence suit la lecture que choisit [GEN-3](principia.md#regle), et à défaut ne propage pas. L'autre lecture est un arbre alternatif qui ne diffère de la référence que par la colonne `DEPS`. L'argument partagé porte `Doubt=Yes` dans les deux arbres. Les circonstants (`obl`, `advmod`, `advcl`) ne sont pas propagés.

    **CO-10.** Les conjoints n'ont pas à être de même catégorie. Il suffit qu'ils aient la même fonction au même niveau : adverbe et nom (*recte atque ordine*), groupe prépositionnel et adverbe (*ex animo ac uere*), adverbe et proposition (*nunc et dum nocte premuntur*), nom et proposition (*consanguinitate et quod…*). Chaque conjoint garde sa catégorie et ses dépendants (`case`, `mark`), et le second est `conj` du premier (CO-1). Une préposition employée sans régime après un groupe prépositionnel (*in urbe et extra*) est un adverbe ([PRE-4](praepositiones.md#regle)), `conj` du nom. En revanche, deux mots juxtaposés à des niveaux différents (*ibi tum*, *multi ciues boni*) ne sont pas coordonnés : chacun dépend de sa tête.

**Tests.** Juxtaposition sans conjonction : si on peut ajouter un coordonnant (*et*, *sed*, *aut*) entre les deux sans changer le sens, on applique CO-5 (`conj`). Si le lien ne peut se rendre que par un connecteur explicatif (*nam*, *enim*), ou si la seconde proposition commente la première, c'est une `parataxis`. Partage (CO-9) : on répète l'argument auprès du second conjoint (*bellum indixit aut bellum intulit*). Si la phrase garde son sens et que le cas convient à la construction du second verbe, on propage. Si le second verbe s'entend aussi bien sans complément (*Da veniam fassae; non patienter amo*), on ne propage pas. Si les deux lectures sont plausibles, on ouvre un arbre alternatif (CO-9).

**Fondements.** Pinkster (II, ch. 19) distingue la coordination avec conjonction (§ 19.2) et sans conjonction (§ 19.14), les conjonctions copulatives et disjonctives (§ 19.23, § 19.43), l'adversative (§ 19.61) et les quasi-coordinations (§ 19.71). Pour l'asyndète, il sépare deux phénomènes (§ 19.14). La coordination asyndétique unit des conjoints, et « il est toujours possible d'y suppléer un des coordonnants explicites » : c'est le test de CO-5. La connexion asyndétique de phrases enchaîne des phrases indépendantes, qui ne peuvent former une seule phrase composée. Parmi ses relations, Pinkster isole l'explicative et justificative (§ 24.47 : *Miser sum. ° Argentum nusquam invenio mutuom*, Pl. *Ps.* 80, où la seconde phrase explique la première). Ce lien se rendrait par *nam* ou *enim*, que la norme analyse comme des connecteurs `discourse` et non comme des coordonnants (PAR-2). Si l'éditeur unit ces deux phrases par un deux-points ou un point-virgule, elles ne deviennent pas pour autant des conjoints : `parataxis`, la relation UD des propositions « placées côte à côte sans coordination ». L'adversative (§ 24.47, ex. f–g) se rendrait au contraire par *sed* ou *at*, des coordonnants (§ 19.61) : elle reste `conj`. Tous les treebanks réservent `parataxis` à une partie des juxtapositions (PROIEL 356, LLCT 168, ITTB 107, CIRCSE 58, Perseus 44, UDante 11), à côté de milliers de conjoints sans coordonnant. UD analyse la coordination en mettant le premier conjoint en tête et en rattachant la conjonction au conjoint qui la suit. C'est sa règle générale. Elle est appliquée par CIRCSE, PROIEL, ITTB, LLCT et UDante (de 0 à 7 % d'écarts). Perseus est le seul à rattacher la conjonction à son hôte, dans 65 % des cas. Cela vient de la conversion du LDT. Dans *On Latin Adverbs* (1972, § 7.3.1.1–7.3.1.2), Pinkster montre que la coordination ne demande pas l'équivalence de catégorie (*recte atque ordine*, *ex animo ac vere*, *nunc et dum nocte premuntur*), mais l'équivalence de fonction au même niveau (*multi et boni cives* contre *multi cives boni*). Il range aussi *in urbe et extra* parmi les coordinations d'une préposition employée sans régime (§ 9.1) et coordonne un nom à l'ablatif et une proposition causale (§ 11.3 : *consanguinitate et … quod*). D'où CO-10. Les treebanks coordonnent ainsi adverbe et nom (ITTB 275 fois, PROIEL 50, UDante 36).

L'arbre de base ne distingue pas un dépendant partagé par tous les conjoints d'un dépendant propre au premier (CO-4). Les guides UD le reconnaissent, et la couche enrichie est faite pour rétablir la distinction. La page [Dépendants partagés par des conjoints](coordinatio-communia.md) mesure cette perte et fait l'état de l'art.

CO-9 applique la propagation des dépendances sortantes d'UD enrichi, réservée aux arguments centraux comme dans le système à règles de Nivre et al. (2018). C'est la méthode du finnois TDT, du suédois Talbanken et de l'italien ISDT. Le LDT (dépendant partagé rattaché à la conjonction) et PROIEL (arêtes secondaires) notaient déjà le partage, et la conversion vers UD l'a perdu. Voir [Dépendants partagés par des conjoints](coordinatio-communia.md).

La coordination épitactique (§ 19.67), qui ajoute une précision sans conjoint correspondant, justifie le sous-type `conj:expl` (CO-7). Pinkster juge douteux les exemples sans coordonnant, qu'on peut prendre pour des appositions ou des épithètes (§ 19.70) : CO-7 demande donc un coordonnant. Des conjoints se distinguent d'une apposition par le référent : les deux termes d'une apposition désignent la même entité (I, § 11.80).

**Par rapport à adnotationes-latinae.** **Écart validé** (12 décembre 2026) : adnotationes-latinae laisse la colonne `DEPS` vide, alors que CO-9 y note les arguments partagés. La norme est la même pour les conjoints (CO-1 à CO-4), pour `conj:expl` (CO-7) et pour `flat:redup` (CO-8) et pour l'asyndète en série (*ueni, uidi, uici* : `conj`). **Écart validé** (12 décembre 2026) : la norme réserve `parataxis` à la parenthèse et à la proposition insérée, et fait `conj` de toutes les propositions principales juxtaposées. CO-5 met aussi en `parataxis` la proposition juxtaposée qui explique ou justifie la précédente sans être sur le même plan. Pinkster distingue la coordination asyndétique de la connexion asyndétique de phrases (§ 19.14, § 24.47), et UD réserve `conj` aux éléments de même rang.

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
