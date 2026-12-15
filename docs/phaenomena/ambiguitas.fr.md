# Ambiguïté du texte : arbres alternatifs

*Hic puer currit* se lit « ce garçon court » (*hic* déterminant de *puer*) ou « ici, le garçon court » (*hic* adverbe de lieu). Ce n'est pas un défaut de la norme : c'est le texte qui a deux lectures. La norme doit supprimer les désaccords qui viennent d'elle, mais elle ne doit pas effacer ceux qui viennent du texte. Cette fiche fixe comment garder toutes les lectures sans perdre l'unicité de l'analyse : un arbre de référence par phrase, et des arbres alternatifs complets, rangés à part.

## Règle

!!! abstract "Norme"
    **AMB-1.** Ambiguïté ou hésitation. On distingue deux cas.

    - **Hésitation de l'annotateur.** Les analyses possibles donnent la même traduction, ou bien un test formel de la norme les départage. La norme tranche, et on n'ouvre jamais d'arbre alternatif.
    - **Ambiguïté du texte.** Les analyses donnent des traductions différentes, et aucun test formel ne les départage. C'est la seule situation où l'on ouvre un arbre alternatif.

    C'est le test 1 de [GEN-3](principia.md#regle).

    **AMB-2.** Arbre de référence. Le fichier principal contient exactement un arbre par phrase. En cas d'ambiguïté, c'est l'arbre de la lecture que choisit [GEN-3](principia.md#regle) : la traduction de référence, puis les commentaires usuels, puis le choix par défaut de la fiche ou du lemme concernés. Les mots dont l'analyse change d'une lecture à l'autre, y compris par la seule colonne `DEPS` ([CO-9](coordinatio.md#regle)), portent `Doubt=Yes` dans MISC. `Doute=…` (lemme hors Vocabularium, homonyme indécidable, lacune) marque au contraire un doute sans arbre alternatif. La phrase porte en commentaire la liste de ses alternatives : `# alt = b`, ou `# alt = b c` s'il y en a plusieurs.

    **AMB-3.** Arbre alternatif. Chaque autre lecture est un arbre complet et valide en UD. Il a les mêmes mots, sauf si l'ambiguïté porte sur le découpage lui-même (*quin* ou *qui ne*). Il porte toutes les colonnes, et il est écrit dans un fichier compagnon qui a le même nom que le fichier principal, avec l'extension `.alt.conllu`. Ses commentaires :

    - `# sent_id` : l'identifiant de la phrase de référence suivi de `~b`, `~c`… ;
    - `# alt_of` : l'identifiant de la phrase de référence ;
    - `# alt_desc` : la lecture en une ligne, avec sa traduction (`hic adverbe de lieu : « ici, le garçon court »`) ;
    - `# alt_source` : ce qui fonde la lecture, c'est-à-dire la traduction ou le commentaire qui la donne, ou `forme` si elle ne repose que sur l'analyse de la forme (AMB-5) ;
    - `# text` : identique à celui de la référence.

    **AMB-4.** Un arbre par ambiguïté. Un arbre alternatif diffère de la référence sur une seule ambiguïté. Tout le reste est identique, au mot près. Deux ambiguïtés indépendantes dans une phrase donnent deux arbres (`~b`, `~c`), et non les quatre combinaisons. Celles-ci se calculent par script si l'on en a besoin. Si les ambiguïtés dépendent l'une de l'autre, parce que le choix de l'une change l'analyse de l'autre, on écrit un arbre par combinaison possible.

    **AMB-5.** Seuil d'ouverture. On ouvre une lecture alternative si elle remplit l'une de ces conditions :

    - elle est donnée par une traduction publiée ou un commentaire usuel ;
    - elle respecte tous les tests formels de la norme (accord, cas, construction du verbe, ponctuation de l'édition, quantités) et donne une phrase complète au sens cohérent avec le contexte immédiat.

    On ne l'ouvre pas si elle suppose une correction du texte ([GEN-2](principia.md#regle)), une ellipse que la norme n'admet pas ([GEN-7](principia.md#regle)) ou un sens absent du Lewis & Short. Une lecture marginale n'est ouverte que sur un indice de forme. Par exemple, *hic* pronom sujet avec *puer* en apposition demande une ponctuation d'apposition.

    **AMB-6.** Usage. Les comptages, les fréquences et les entraînements se font sur les arbres de référence seuls, et la phrase compte une fois. On évalue un analyseur ou un annotateur contre la meilleure des analyses de la phrase. Son analyse est comparée à la référence et à chacun des arbres alternatifs, et l'on retient le score le plus haut. Une recherche dans le corpus peut porter sur les deux fichiers.

    **AMB-7.** Lemme seul. Une ambiguïté qui ne porte que sur le lemme, à catégorie et à syntaxe égales (*malum* « mal » ou « pomme », *populus* « peuple » ou « peuplier » sans accord), suit la même règle. L'arbre alternatif ne diffère alors que par LEMMA et par l'identifiant `Lemme=` en MISC. Si le sens reste indécidable faute de contexte (fragment, texte corrompu), on n'ouvre pas d'alternative, et [LH-6](../lemmatisatio/homonyma.md#regles) s'applique : le plus bas numéro, avec `Doute=homonyme`.

**Tests.**

1. Traduire les deux analyses. Si les deux traductions sont les mêmes, c'est une hésitation (AMB-1) : appliquer la norme sans alternative.
2. Chercher le test formel de la fiche qui exclut l'une des lectures (accord, cas, ponctuation, quantité, corrélatif). S'il existe, la lecture exclue n'est pas ouverte.
3. Vérifier que l'arbre alternatif ne diffère de la référence que sur les mots de l'ambiguïté (AMB-4).

**Exemple : *hic puer currit*.** La catégorie de *hic* départage les deux homonymes du Vocabularium ([LH-2](../lemmatisatio/homonyma.md#regles)), et la catégorie se lit d'après la syntaxe. Sans traduction ni commentaire, le défaut est le déterminant, selon le tableau de [LH-4](../lemmatisatio/homonyma.md#regles). L'adverbe est ouvert par AMB-5 : aucun test formel ne l'exclut (l'accord de *hic* avec *puer* est possible, mais il n'est pas obligatoire), et « ici, le garçon court » a un sens complet.

Fichier principal :

```
# sent_id = ex:1
# text = hic puer currit
# alt = b
1	hic	hic	DET	_	Case=Nom|Gender=Masc|Number=Sing|PronType=Dem	2	det	_	Lemme=L032208|Doubt=Yes
2	puer	puer	NOUN	_	Case=Nom|Gender=Masc|Number=Sing	3	nsubj	_	_
3	currit	curro	VERB	_	Mood=Ind|Number=Sing|Person=3|Tense=Pres|Aspect=Imp|VerbForm=Fin|Voice=Act	0	root	_	_
```

Fichier compagnon (`.alt.conllu`) :

```
# sent_id = ex:1~b
# alt_of = ex:1
# alt_desc = hic adverbe de lieu : « ici, le garçon court »
# alt_source = forme
# text = hic puer currit
1	hic	hic	ADV	_	_	3	advmod:lmod	_	Lemme=L032209|Doubt=Yes
2	puer	puer	NOUN	_	Case=Nom|Gender=Masc|Number=Sing	3	nsubj	_	_
3	currit	curro	VERB	_	Mood=Ind|Number=Sing|Person=3|Tense=Pres|Aspect=Imp|VerbForm=Fin|Voice=Act	0	root	_	_
```

Dans les treebanks UD latins, *hic* suivi d'un nom au nominatif masculin singulier est DET 96 fois, ADV 6 fois et PRON 6 fois. Les cas en ADV montrent les indices qui imposent l'adverbe. Il peut s'agir d'un corrélatif de lieu (*ecce hic Christus aut illic*, *hic uultur illic luctifer bubo*) ou d'un nom qui ne peut pas recevoir le démonstratif (*si fuisses hic, frater meus non fuisset mortuus*). Dans ces phrases, l'adverbe est la référence, et le déterminant n'est pas ouvert.

**Fondements.**

- UD donne un arbre par phrase, et l'identifiant de phrase doit être unique dans tout le treebank ([format CoNLL-U Plus](https://universaldependencies.org/ext-format.html)). Le fichier principal reste donc du CoNLL-U ordinaire. Les arbres alternatifs sont dans un fichier à part, avec des identifiants suffixés, et passent eux aussi le validateur.
- La couche enrichie (`DEPS`, [CO-9](coordinatio.md#regle)) ne convient pas : elle ajoute des relations, qui valent toutes en même temps. Elle dirait que *hic* est à la fois `det` et `advmod`, et non l'un ou l'autre.
- Un arbre complet, plutôt qu'une liste de différences en MISC, se valide et s'interroge tel quel. Il garde aussi la cohérence quand une lecture change plusieurs mots (ablatif absolu ou `obl`, relative ou interrogative indirecte).
- Le tableau de la section suivante montre comment d'autres projets gardent ou suppriment l'ambiguïté.

**Par rapport à adnotationes-latinae.** **Écart validé** (12 décembre 2026) : adnotationes-latinae choisit « la lecture la plus probable » et note le doute dans NOTE (`doute:`), sans garder l'autre lecture. Sur 173 599 marques `Doute=` du corpus, presque toutes portent sur le lemme (64 521 `lemme_hors_vocabularium`) ou sur l'état du texte (texte corrompu, phrase coupée, abréviation). Les ambiguïtés de lecture ne sont notées qu'en texte libre et rarement : 42 `lecture_incertaine`, 8 `forme_ambiguë`, 4 `construction_ambiguë`, 3 `rattachement_incertain`. La lecture écartée n'est jamais décrite. AMB-2 garde le choix d'adnotationes-latinae comme référence, et AMB-3 y ajoute l'arbre de l'autre lecture.

## État de l'art

| Projet | Ce qui est gardé en cas d'ambiguïté | Ce qu'en tire la norme |
|---|---|---|
| Universal Dependencies (format CoNLL-U) | Un seul arbre ; identifiant de phrase unique dans le treebank. Aucun moyen prévu pour une seconde lecture. | Le fichier principal suit cette contrainte (AMB-2). |
| Penn Treebank (Taylor, Marcus et Santorini 2003) | Plusieurs étiquettes sur un même mot (`JJ\|VBN`) quand la catégorie ne peut être décidée ou que l'annotateur hésite. | L'ambiguïté d'un mot seul, sans arbre : insuffisant quand la tête et la relation changent avec la catégorie, comme pour *hic*. |
| LinGO Redwoods, HPSG (Oepen, Flickinger, Toutanova et Manning 2002 ; Oepen et al. 2004) | Toutes les analyses que la grammaire produit, avec celle que l'annotateur a retenue par des « discriminants ». | C'est le modèle le plus proche : une analyse retenue, les autres conservées. La norme ne garde que les lectures plausibles (AMB-5), pas toute la forêt d'analyses. |
| LDT, PROIEL, IT-TB, LASLA, treebanks UD latins | Une seule analyse, sans marque de l'autre lecture. | Aucun corpus latin ne conserve la lecture écartée. |
| adnotationes-latinae | Une analyse, avec un doute en texte libre (voir ci-dessus). | Point de départ d'AMB-2. |
| Plank, Hovy et Søgaard (2014) | Étude des désaccords entre annotateurs (parties du discours) : la plupart portent sur des cas « linguistiquement discutables », non sur des erreurs, et ils sont systématiques d'un domaine à l'autre. | Un désaccord répété signale souvent une vraie ambiguïté. AMB-1 distingue ces cas des hésitations que la norme doit trancher. |
| Uma, Fornaciari, Hovy, Paun, Plank et Poesio (2021) | Synthèse des méthodes qui apprennent de toutes les annotations au lieu d'une seule réponse « or ». | Justifie AMB-6 : évaluer contre l'ensemble des lectures admises, et non contre une seule. |

## Références

- Oepen, S., Flickinger, D., Toutanova, K. et Manning, C. D. (2002). LinGO Redwoods: A Rich and Dynamic Treebank for HPSG. *TLT 2002*. <https://www-nlp.stanford.edu/pubs/oepen2002tlt.pdf>
- Oepen, S., Flickinger, D., Toutanova, K. et Manning, C. D. (2004). LinGO Redwoods. *Research on Language and Computation* 2, p. 575-596.
- Plank, B., Hovy, D. et Søgaard, A. (2014). Linguistically debatable or just plain wrong? *ACL 2014*, p. 507-511. <https://aclanthology.org/P14-2083>
- Taylor, A., Marcus, M. et Santorini, B. (2003). The Penn Treebank: An Overview. Dans A. Abeillé (dir.), *Treebanks*, Kluwer.
- Uma, A., Fornaciari, T., Hovy, D., Paun, S., Plank, B. et Poesio, M. (2021). Learning from Disagreement: A Survey. *Journal of Artificial Intelligence Research* 72, p. 1385-1470.
- Universal Dependencies, [CoNLL-U Plus Format](https://universaldependencies.org/ext-format.html).

## Voir aussi

- [Principes de décision](principia.md) : GEN-3 choisit la lecture de référence.
- [Homonymes](../lemmatisatio/homonyma.md) : le tableau de LH-4, avec la ligne *hic*.
