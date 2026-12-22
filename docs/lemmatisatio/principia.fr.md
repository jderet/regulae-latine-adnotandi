# Principes et procédure

## Objet

La norme donne à chaque mot syntaxique d'un texte latin un lemme et un seul. Elle remplit trois champs :

- **LEMMA** : la graphie publiée du lemme ;
- **MISC `Lemme=`** : l'identifiant du lemme dans le Vocabularium (`L041964`), qui départage les homonymes ;
- **MISC `LS=`, `Gaffiot=`, `LiLa=`** : les liens vers les dictionnaires et vers LiLa, quand ils existent ([LEM-1](../phaenomena/lemmata.md#regle)).

La catégorie (UPOS) et les traits relèvent des [fiches](../phaenomena/index.md). Le lemme ne dépend de la catégorie que là où la norme le dit : préposition ou adverbe ([PRE-4](../phaenomena/praepositiones.md#regle)), participe lexicalisé (LJ-5), adjectif substantivé (LJ-6).

## Règles

!!! abstract "Norme"
    **LX-1. Référence.** Le lexique de référence est le **Vocabularium** d'adnotationes-latinae (`lemmes.tsv`, `vedettes.tsv`), dans la version citée en tête des tables générées. Le lemme d'un mot est la colonne `lemme` d'une entrée du Vocabularium, et `Lemme=` est son identifiant. Une entrée de type `fausse leçon`, `lettre` ou `douteux` n'est jamais choisie.

    **LX-2. Priorité.** On applique la première règle qui s'applique, dans cet ordre :

    1. les listes fermées de la présente norme (pronoms LP, degrés LJ-3 et LA-4, impersonnels LV-1, peuples LS-4, doublets LI-2, nombres LN, formes hors lexique LE) ;
    2. le Vocabularium (LX-4 à LX-6) ;
    3. le Du Cange, pour attester un mot hors Vocabularium (LE-7) ;
    4. la règle des mots hors lexique (LX-8).

    Une liste fermée l'emporte sur le Vocabularium, même quand celui-ci a une entrée pour la forme. Ainsi *maxime* a une entrée (degré de *magnus*), mais la norme le publie sous *magis* (LA-4). La liste peut aussi changer la forme publiée d'une entrée sans changer d'entrée : *pudet* a l'identifiant de *pudeo* (LV-1), *deciens* celui de *decies* (LN-4). `Lemme=` garde alors l'identifiant du Vocabularium, qui n'est pas en cause.

    **LX-3. Graphie du lemme.** Le lemme publié a la graphie du Vocabularium :

    - pas de quantités ni de tréma ;
    - *v* et *j* consonantiques comme le Lewis & Short (*venio*, *jam*, *juvenis*, *volvo*), mais *i* et *u* voyelles dans les mots grecs (*Iason*, *iambus*, *Euander*) ;
    - *J* à l'initiale des noms hébreux (*Joseph*) et des noms propres latins que le Vocabularium écrit ainsi (*Julius*), et *-ejus* dans les gentilices (*Pompejus*) : pour un nom propre aussi, c'est la graphie du Vocabularium qui fait foi (LX-1) ;
    - la casse du Vocabularium : majuscule initiale pour un nom propre, un adjectif de nom propre et les quelques noms que le Lewis & Short écrit avec majuscule (*Roma*, *Romanus*, *Kalendae*, *Nonae*, *Idus*), minuscules sinon. *superi* « les dieux d'en haut » s'écrit sans majuscule, comme *inferi* et *posteri*, bien que le Vocabularium la lui donne ;
    - préfixes assimilés ou non selon la vedette de référence du Lewis & Short (*affero*, *adsum*, *impono*, *inlustris* ⇒ voir [Graphie](graphia.md)).

    La graphie du texte n'entre jamais dans le lemme : *uoltis*, *quom* et *intelligit* donnent *volo*, *cum* et *intellego*.

    **LX-4. Recherche.** On cherche la forme de citation du mot (nominatif singulier, première personne de l'indicatif présent, masculin singulier, selon LV, LS, LJ) dans le Vocabularium. On la compare sur sa clé : sans quantités, en minuscules, *v* → *u*, *j* → *i*, sans ponctuation. Les candidats sont :

    1. les entrées dont le `lemme` a cette clé ;
    2. les entrées dont une vedette **principale** a cette clé ;
    3. les entrées dont un **renvoi** de type `graphie`, `genre-nombre`, `forme` ou `doublon` a cette clé (*cotidie* → *cottidie*, *coepi* → *coepio*, *intelligo* → *intellego*).

    Une entrée de degré (`entree = degré`) est remplacée par l'entrée de son positif (`rattache_a`).

    **LX-5. Choix entre candidats.** On garde, dans cet ordre :

    1. l'entrée dont la nature convient à la catégorie du mot. Il y a quatre groupes : nom (`NOUN`, `PROPN`) ; adjectif, pronom, déterminant, nombre (`ADJ`, `DET`, `PRON`, `NUM`) ; verbe (`VERB`, `AUX`) ; mots invariables (`ADV`, `ADP`, `CCONJ`, `SCONJ`, `PART`, `INTJ`) ;
    2. la recherche la plus directe (lemme, puis vedette principale, puis renvoi) ;
    3. le nom propre pour `PROPN`, le nom commun pour le reste ;
    4. la même UPOS exacte ;
    5. si rien ne départage encore, les tests de [Homonymes](homonyma.md) (LH-2 à LH-6), qui finissent par le plus bas numéro.

    Une entrée d'un autre groupe reste acceptable si la forme de citation est son lemme ou sa vedette principale : la nature notée par le Vocabularium peut être fausse (LX-7). Un simple renvoi d'un autre groupe ne l'est pas : *quid* « pourquoi » n'est pas *quidni*.

    **LX-6. Un mot, une entrée.** Toutes les formes d'un paradigme reçoivent le même lemme et le même `Lemme=`, y compris les formes supplétives, archaïques, syncopées ou fautives : *tuli*, *latus* → *fero* ; *siet* → *sum* ; *amasti* → *amo* ; *duim* → *do*. Deux mots qui ne diffèrent que par la graphie ont un seul lemme (*tento* / *tempto*). Deux mots qui diffèrent par le sens ou par la flexion en ont deux, même si les dictionnaires les impriment dans le même article (*tempus* « temps » et *tempus* « tempe »).

    **LX-7. Lemme et catégorie.** Le lemme est déterminé par le Vocabularium, l'UPOS par les fiches. Quand la nature notée par le Vocabularium contredit la catégorie que les fiches imposent (*nemo*, noté nom, est `PRON` ou `DET` par [DET-3](../phaenomena/determinans.md#regle) ; *mane*, noté nom, est `ADV` ([LS-10](substantiua.md)) ; *aio*, noté participe-adjectif, est `VERB`), on garde le lemme et l'identifiant du Vocabularium et l'UPOS des fiches. L'écart est un défaut du Vocabularium, à signaler à ses mainteneurs, et non une raison de changer de lemme.

    **LX-8. Mots hors lexique.** Un mot qu'aucune règle ne rattache à une entrée reçoit :

    - pour lemme, sa forme de citation construite selon LV, LS ou LJ, dans la graphie de LX-3 (*sensitivus*, *scabinus*, *Hludowicus*) ;
    - pas de `Lemme=` ;
    - `Doute=lemme_hors_vocabularium` en MISC.

    La forme de citation se construit ainsi :

    - nom : le nominatif singulier, attesté ou reconstruit par la déclinaison. Le genre est celui du contexte, et le pluriel est gardé pour un mot qui n'en a pas d'autre (LS-3) ;
    - adjectif : le masculin nominatif singulier du positif ;
    - verbe : la première personne de l'indicatif présent actif, passive pour un verbe qui n'a que des formes passives.

    La graphie se construit mécaniquement, sans jugement :

    - on retire quantités, accents et tout signe qui n'est pas une lettre (*in+quantum* ⇒ découpé par SEG-5 s'il s'agit d'une soudure, sinon *inquantum*) ;
    - minuscules, avec une majuscule initiale pour un nom propre ;
    - *u* consonne ⇒ *v*, à l'initiale devant voyelle (*uirgareum* ⇒ *virgareum*) ou entre deux voyelles, sauf après *q* et *g* ;
    - *i* ⇒ *j* à l'initiale devant une autre voyelle que *i*, sauf dans un nom propre (décision 98) ;
    - rien d'autre : pas de restitution de *ae*, de *h* ni de consonne double, ce qui relève de LG quand le mot existe.

    `scripts/lemmatisatio.py` applique cette construction (fonction `construire`) : chaque mot des treebanks reçoit donc un lemme déterminé, et il n'y a plus de cas « à trancher ».

    Avant d'écrire `Doute=`, on cherche le mot dans le Du Cange (LE-7). S'il y est, il garde le lemme construit ci-dessus, et reçoit `DuCange=` au lieu de `Doute=`. Aucun autre dictionnaire n'est consulté.

    **LX-9. Unicité.** Une même forme, dans un même emploi, reçoit toujours le même lemme dans tout le corpus. Deux annotateurs qui appliquent LX-1 à LX-8 au même mot, avec la même catégorie et le même sens, obtiennent le même LEMMA et le même `Lemme=`. Si ce n'est pas le cas, c'est un défaut de la norme, qu'il faut corriger par une règle, et non par un choix local.

## Procédure {#procedure}

Pour chaque mot syntaxique, après la tokenisation ([Segmentation](segmentatio.md)) et le choix de l'UPOS :

1. **Ponctuation, chiffres, mots étrangers.** Un signe de ponctuation a sa forme pour lemme ([EX-6](../phaenomena/extra.md#regle)). Un nombre en chiffres arabes ou romains a sa forme pour lemme (LN-5). Un mot en écriture grecque a sa forme pour lemme (LE-1).
2. **Abréviation.** On développe le mot (LE-3), puis on continue avec le mot complet.
3. **Listes fermées.** On regarde si la forme ou sa forme de citation figure dans une liste fermée de la norme : pronoms et déterminants (LP), degrés (LJ-3, LA-4), doublets et invariables (LI-2), nombres (LN). Si oui, on prend son lemme.
4. **Forme de citation.** On construit la forme de citation selon la catégorie (LV-1, LS-1, LJ-1, LP-1, LA-1).
5. **Vocabularium.** On cherche les candidats (LX-4) et on choisit (LX-5). On remplace un degré par son positif.
6. **Homographes.** Si plusieurs candidats restent, on applique les tests LH-2 à LH-6.
7. **Hors lexique.** Si aucun candidat ne reste, on construit le lemme par LX-8 et on cherche le mot dans le Du Cange (LE-7).
8. **MISC.** On écrit `Lemme=`, puis `LS=` (vedette principale de l'entrée au Lewis & Short, article ou sous-lemme), puis `Gaffiot=` et `LiLa=` s'il y a lieu ; pour un mot hors Vocabularium, `DuCange=` ou, à défaut, `Doute=`.

`scripts/lemmatisatio.py` applique les étapes 1, 3 et 5 aux six treebanks UD. Ses résultats forment les tables du [lexique](lexicon/index.md) et des [désaccords](dissensus.md).

## Tests

1. **Est-ce le même mot ?** Deux formes ont le même lemme si elles appartiennent au même paradigme et ont le même sens de base. *fero* et *tuli* : oui. *uenio* et *ueneo* : non, ce sont deux paradigmes. *tempus* « temps » et *tempus* « tempe » : non, ce sont deux sens.
2. **Est-ce seulement une graphie ?** Deux graphies sont un même lemme si le Vocabularium les relie par un renvoi `graphie`, ou si elles ne diffèrent que par u/v, i/j, une assimilation de préfixe, ae/e, une consonne simple ou double, ou ti/ci ([Graphie](graphia.md)).
3. **Le mot est-il dérivé ?** Un adverbe en *-e*, *-ter* ou *-im*, un nom d'action ou un adjectif en *-bilis* a son propre lemme ([UD](status-quaestionis.md#11-directives-generales)) : *fortiter* ≠ *fortis*, *lectio* ≠ *lego*. Une forme fléchie, même figée, ne l'a pas (*rogatu*, supin ⇒ *rogo*), sauf si le Vocabularium lui donne une entrée et qu'elle est employée dans ce sens (LA-2, LJ-5, LJ-6). Que le dictionnaire définisse le mot dans l'article d'un autre ne change rien ([LD-1](subordinata.md#4-regles)).

## Rapport aux autres normes

| Point | Présente norme | adnotationes-latinae | UD Latin (usage majoritaire) |
|---|---|---|---|
| Référence | Vocabularium, identifiant `Lemme=` | Vocabularium (décisions 87, 89, 94) | dictionnaire propre à chaque treebank |
| Graphie | Lewis & Short, *v*, *j* | idem (décision 13) | *u*, *i* (4 treebanks sur 6) |
| Noms propres | majuscule | majuscule (décision 44) | minuscule (CIRCSE, ITTB, UDante), majuscule (Perseus, PROIEL, LLCT) |
| Homonymes | même lemme, `Lemme=` différent | idem (décision 45) | même lemme ; `LASLAVariant=` dans CIRCSE |
| Degrés | positif, listes fermées ; à défaut de positif, le comparatif | positif (décision 6), *magnopere* et *propinquus* compris | variable |
| Hors lexique | forme de citation, `Doute=` | idem (décision 104) | lemme du treebank |

La norme reprend les décisions de lemme d'adnotationes-latinae. Elle s'en écarte sur deux points. Elle ajoute des listes fermées (degrés d'adverbes, LA-4 ; pronoms en *qu-*, LP-5) qui tranchent des cas que la chaîne d'adnotationes laisse au modèle. Et elle corrige quelques lemmes du Vocabularium que l'usage des corpus et la cohérence des séries contredisent : la liste est dans les [décisions du 22/12/2026](index.md#decisions-du-22122026). LP-5 applique la décision d'adnotationes (« *quid*, *quis* interrogatifs → *quis* ; relatif → *qui* ») à toutes les formes et l'étend à *aliquis*.
