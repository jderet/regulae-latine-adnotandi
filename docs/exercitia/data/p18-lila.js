/* Partie 18 : comprendre LiLa (Linking Latin).
 * Données vérifiées sur le point d'accès SPARQL de LiLa
 * (https://lila-erc.eu/sparql/lila_knowledge_base/sparql) le 16 décembre 2026. */
EXERCITIA.part({
  id: 'lila', num: 18, titre: 'Comprendre LiLa',
  resume: 'Comment la base de connaissances LiLa relie corpus et lexiques latins : données liées, OntoLex-Lemon, lemmes et hypolemmes, morphologie, SPARQL.',
  regles: ['LD-8'],
  horsNorme: true,
  intro: `Cette partie n'apprend pas à annoter : elle explique **LiLa** (*Linking Latin*), la base de connaissances à laquelle la norme relie ses lemmes (\`LiLa=\` en MISC). On part de l'idée générale, puis on lit les données elles-mêmes : triplets RDF, modèle OntoLex-Lemon, lemmes, hypolemmes, morphologie, et enfin quelques requêtes SPARQL.

Tous les exemples sont de vraies données de LiLa, autour du verbe *doceo* (\`lemma/99971\`). Vous pouvez les retrouver sur le site de LiLa, lila-erc.eu.`,
  sections: [
    {
      titre: 'Une base de connaissances, pas un corpus',
      lecon: `**Le problème.** Le latin a beaucoup de ressources : corpus (LASLA, treebanks ITTB et UDante…) et lexiques (Lewis & Short, Latin WordNet, dictionnaire étymologique…). Chacune lemmatise à sa façon. Il est donc difficile de passer de l'une à l'autre.

**La solution de LiLa** (projet ERC du CIRCSE, Milan) : publier ces ressources en **données liées** (RDF) et relier chacune de leurs unités à un même inventaire de lemmes, la **Lemma Bank**.

- Un **mot de corpus** pointe vers son lemme par \`lila:hasLemma\`.
- Une **entrée de lexique** pointe vers son lemme par \`ontolex:canonicalForm\`.

La Lemma Bank est donc le centre d'une étoile. Elle compte environ **168 800 lemmes** et **95 800 hypolemmes**, tirés de la base lexicale de l'analyseur **Lemlat 3** (lexique classique, onomastique, et une part du Du Cange médiéval). Toutes les ressources reliées s'interrogent ensemble par un seul point d'accès **SPARQL**.`,
      ex: [
        { t: 'qcm', q: 'Quel problème LiLa cherche-t-il d\'abord à résoudre ?', o: ['Des ressources latines qui lemmatisent chacune à leur façon et ne communiquent pas', 'L\'absence de corpus latin annoté', 'Le manque de dictionnaires numérisés', 'L\'absence d\'analyseur morphologique pour le latin'], a: 0, e: 'Corpus et lexiques existent déjà, souvent en grand nombre. LiLa les relie par un lemme commun au lieu d\'en créer de nouveaux.' },
        { t: 'vf', q: 'LiLa est un nouveau corpus annoté, destiné à remplacer le LASLA et les treebanks.', a: false, e: 'LiLa ne remplace rien : le LASLA, l\'ITTB, UDante, etc. gardent leur annotation. Ils sont **reliés** à la Lemma Bank.' },
        { t: 'tri', q: 'Chaque ressource reliée à LiLa est-elle un corpus (des mots en contexte) ou un lexique (des entrées) ?', cats: ['corpus', 'lexique'], l: [['LASLA (textes classiques lemmatisés)', 0], ['Lewis & Short', 1], ['ITTB (Thomas d\'Aquin)', 0], ['Latin WordNet', 1], ['UDante (œuvres latines de Dante)', 0], ['Word Formation Latin (WFL)', 1], ['LatinAffectus (polarité des mots)', 1], ['*Confessions* d\'Augustin', 0], ['Dictionnaire latin-portugais de Velez', 1]], e: 'Les corpus relient chaque **mot** à son lemme (`lila:hasLemma`). Les lexiques relient chaque **entrée** à son lemme (`ontolex:canonicalForm`).' },
        { t: 'qcm', q: 'Pourquoi le **lemme** sert-il de point de jonction, plutôt que la forme fléchie ou le sens ?', o: ['C\'est la seule unité que corpus et lexiques ont en commun', 'Parce que les lemmes n\'ont pas d\'homonymes', 'Parce que le sens est inconnu pour la plupart des mots', 'Parce que les formes fléchies ne sont pas codables en RDF'], a: 0, e: 'Un corpus lemmatise ses mots, un dictionnaire range ses articles sous une forme de citation : le lemme est leur terrain commun. Les homonymes existent bien, et LiLa leur donne des nœuds distincts (section 4).' },
        { t: 'ordre', q: 'Remettez dans l\'ordre le chemin qui mène d\'un mot lu chez Cicéron à une définition du Lewis & Short.', l: ['le mot *docuisses* du *Pro Quinctio* (corpus du LASLA)', 'le lemme *doceo* de la Lemma Bank (`lemma/99971`)', 'l\'entrée lexicale `n14602` du Lewis & Short', 'un sens de cette entrée : « In gen., with double et saep. »'], e: 'Le mot pointe vers le lemme (`lila:hasLemma`). L\'entrée du dictionnaire pointe vers le même lemme (`ontolex:canonicalForm`). On remonte de l\'entrée à ses sens (`ontolex:sense`).' },
        { t: 'saisie', q: 'De quel analyseur morphologique vient l\'inventaire des lemmes de la Lemma Bank ?', a: ['Lemlat', 'Lemlat 3', 'Lemlat3'], ph: 'nom de l\'outil…', e: 'La Lemma Bank part de la base lexicale de **Lemlat 3**, développé au CIRCSE. C\'est pourquoi on y trouve aussi l\'onomastique et des mots médiévaux du Du Cange.' },
        { t: 'vf', q: 'Pour se relier à LiLa, une ressource doit adopter les graphies de LiLa.', a: false, e: 'La ressource garde sa graphie et pointe vers l\'**identifiant** du lemme. Le lien ne dépend pas de l\'orthographe.' },
        { t: 'qcm', q: 'Comment interroger d\'un coup le LASLA, le Lewis & Short et le Latin WordNet ?', o: ['Par une seule requête SPARQL sur le point d\'accès de LiLa', 'En téléchargeant chaque ressource et en croisant les fichiers à la main', 'Par la recherche plein texte du site', 'C\'est impossible : chaque ressource a son propre format'], a: 0, e: 'Toutes les ressources sont chargées dans un même entrepôt RDF, chacune dans son graphe. Une requête SPARQL peut les traverser toutes (section 7).' },
      ]
    },
    {
      titre: 'RDF : des triplets et des URI',
      lecon: `En RDF, toute information est un **triplet** : *sujet – prédicat – objet*. Le sujet et le prédicat sont des **URI** (des adresses web qui servent de noms). L'objet est une URI ou un **littéral** (une chaîne, un nombre).

Dans LiLa, les **données** sont sous \`http://lila-erc.eu/data/id/\` (\`lemma/\`, \`hypolemma/\`, \`base/\`, \`prefix/\`, \`suffix/\`). Les **termes de l'ontologie** (classes, propriétés, valeurs) sont sous \`http://lila-erc.eu/ontologies/lila/\`.

Voici *doceo* en Turtle, la syntaxe la plus lisible de RDF :

\`\`\`
@prefix lila:    <http://lila-erc.eu/ontologies/lila/> .
@prefix ontolex: <http://www.w3.org/ns/lemon/ontolex#> .
@prefix lemma:   <http://lila-erc.eu/data/id/lemma/> .

lemma:99971 a lila:Lemma ;
    rdfs:label "doceo" ;
    ontolex:writtenRep "doceo"@la ;
    lila:hasPOS lila:verb ;
    lila:hasInflectionType lila:v2r ;
    lila:hasBase <http://lila-erc.eu/data/id/base/974> .
\`\`\`

- Un **préfixe** abrège une URI : \`lemma:99971\` vaut \`<http://lila-erc.eu/data/id/lemma/99971>\`.
- \`a\` abrège \`rdf:type\` : « est une instance de la classe ».
- \`;\` répète le sujet, \`,\` répète le sujet et le prédicat, \`.\` termine.
- \`"doceo"@la\` est un littéral avec une étiquette de langue.`,
      ex: [
        { t: 'saisie', q: `Combien de triplets ce bloc contient-il ?

\`\`\`
lemma:99971 a lila:Lemma ;
    rdfs:label "doceo" ;
    ontolex:writtenRep "doceo"@la ;
    lila:hasPOS lila:verb ;
    lila:hasInflectionType lila:v2r ;
    lila:hasBase <http://lila-erc.eu/data/id/base/974> .
\`\`\``, a: ['6', 'six'], ph: 'nombre…', e: 'Un triplet par ligne : `a lila:Lemma`, `rdfs:label`, `ontolex:writtenRep`, `lila:hasPOS`, `lila:hasInflectionType`, `lila:hasBase`. Le `;` répète simplement le sujet `lemma:99971`.' },
        { t: 'saisie', q: 'Écrivez l\'URI complète du lemme *doceo*, sans abréviation.', a: ['http://lila-erc.eu/data/id/lemma/99971'], ph: 'http://…', e: 'Le préfixe `lemma:` vaut `http://lila-erc.eu/data/id/lemma/` ; on lui ajoute l\'identifiant `99971`.' },
        { t: 'qcm', q: 'Dans le triplet `lemma:99971 lila:hasPOS lila:verb .`, quel est le **prédicat** ?', o: ['`lila:hasPOS`', '`lemma:99971`', '`lila:verb`', 'le point final'], a: 0, e: 'Sujet `lemma:99971`, prédicat `lila:hasPOS`, objet `lila:verb`.' },
        { t: 'qcm', q: 'Que veut dire `a` dans `lemma:99971 a lila:Lemma` ?', o: ['« est une instance de la classe » (`rdf:type`)', '« a pour lemme »', 'l\'article indéfini anglais, sans valeur technique', '« a pour graphie »'], a: 0, e: '`a` est l\'abréviation Turtle de `rdf:type`. Le triplet dit que ce nœud appartient à la classe `lila:Lemma`.' },
        { t: 'vf', q: '`"doceo"@la` est une URI.', a: false, e: 'C\'est un **littéral** : une chaîne de caractères, ici avec l\'étiquette de langue `la`. Un littéral peut être objet d\'un triplet, jamais sujet.' },
        { t: 'tri', q: 'Ressource nommée par une URI, ou littéral ?', cats: ['URI', 'littéral'], l: [['`lemma:99971`', 0], ['`"doceo"@la`', 1], ['`lila:verb`', 0], ['`"Base of doceo"`', 1], ['`<http://lila-erc.eu/data/id/base/974>`', 0], ['`lila:v2r`', 0]], e: 'Les valeurs comme la catégorie (`lila:verb`) ou la classe flexionnelle (`lila:v2r`) sont elles aussi des ressources de l\'ontologie, pas des chaînes. On peut donc les décrire et les interroger.' },
        { t: 'qcm', q: 'En Turtle, que fait le point-virgule `;` en fin de ligne ?', o: ['Il annonce un nouveau triplet avec le même sujet', 'Il termine la description du sujet', 'Il annonce un autre objet pour le même prédicat', 'Il sépare deux graphes'], a: 0, e: '`;` répète le sujet. `,` répète le sujet **et** le prédicat. `.` termine.' },
        { t: 'qcm', q: 'À quoi renvoie l\'URI `http://lila-erc.eu/ontologies/lila/verb` ?', o: ['À un terme de l\'ontologie : la valeur « verbe » de la catégorie', 'Au lemme *uerbum*', 'À la liste de tous les verbes, sous forme de fichier', 'À une page d\'aide sur les verbes latins'], a: 0, e: 'L\'espace `ontologies/lila/` contient le **vocabulaire** (classes, propriétés, valeurs). L\'espace `data/id/` contient les **données** (lemmes, bases, affixes).' },
      ]
    },
    {
      titre: 'OntoLex-Lemon : le modèle des lexiques',
      lecon: `LiLa décrit ses données avec **OntoLex-Lemon**, le modèle du W3C pour les lexiques en RDF. Ses quatre classes principales :

- \`ontolex:LexicalEntry\` : le mot comme unité d'un lexique (un article, en gros) ;
- \`ontolex:Form\` : une forme du mot, avec sa graphie (\`ontolex:writtenRep\`) ;
- \`ontolex:LexicalSense\` : un sens de l'entrée ;
- \`ontolex:LexicalConcept\` : un concept que l'entrée peut évoquer.

On les relie ainsi : entrée \`ontolex:canonicalForm\` forme ; entrée \`ontolex:sense\` sens ; sens \`ontolex:isLexicalizedSenseOf\` concept ; entrée \`ontolex:evokes\` concept.

**Le choix central de LiLa** : \`lila:Lemma\` est une sous-classe de \`ontolex:Form\`, **pas** de \`LexicalEntry\`. Un lemme est la forme qui sert à citer le mot. Chaque dictionnaire garde ses propres entrées, avec son découpage et ses sens, et les rattache à cette forme par \`ontolex:canonicalForm\`. Le Lewis & Short le fait ainsi pour *doceo* :

\`\`\`
ls_lexical_entry:n14602 a ontolex:LexicalEntry ;
    rdfs:label "LS lexical entry for 'doceo'" ;
    ontolex:canonicalForm <http://lila-erc.eu/data/id/lemma/99971> ;
    ontolex:sense ls_lexical_sense:n14602.1 .
\`\`\`

Douze entrées de lexiques pointent ainsi vers *doceo*. Lexicala en a même deux à lui seul : \`doceo_vb\` et \`docui_vb\`.`,
      ex: [
        { t: 'tri', q: 'À quelle classe OntoLex appartient chaque élément ?', cats: ['`LexicalEntry`', '`Form`', '`LexicalSense`', '`LexicalConcept`'], l: [['l\'entrée `n14602` du Lewis & Short', 0], ['le lemme *doceo* de LiLa', 1], ['« In gen., with double et saep. » (Lewis & Short)', 2], ['le concept `n14602.1` du Lewis & Short', 3], ['l\'hypolemme *doctus* de LiLa', 1], ['l\'entrée `li_99971` de Word Formation Latin', 0], ['l\'entrée `docui_vb` de Lexicala', 0]], e: 'Lemmes et hypolemmes de LiLa sont des **formes** (`lila:Hypolemma` ⊂ `lila:Lemma` ⊂ `ontolex:Form`). Les entrées, les sens et les concepts appartiennent aux lexiques.' },
        { t: 'qcm', q: 'Pourquoi LiLa fait-il du lemme une `Form` plutôt qu\'une `LexicalEntry` ?', o: ['Pour que chaque lexique garde ses propres entrées et les rattache à une forme commune', 'Parce qu\'OntoLex interdit les entrées sans sens', 'Parce que les lemmes n\'ont pas de graphie', 'Pour économiser de la place'], a: 0, e: 'Si le lemme était une entrée, LiLa imposerait son découpage des mots et ses sens. En restant une forme, il laisse les entrées, les sens et les découpages aux dictionnaires.' },
        { t: 'trous', q: 'Complétez la description du Lewis & Short.', code: `ls_lexical_entry:n14602 a {{0}} ;
    ontolex:{{1}} <http://lila-erc.eu/data/id/lemma/99971> ;
    ontolex:{{2}} ls_lexical_sense:n14602.1 .

ls_lexical_sense:n14602.1 a ontolex:LexicalSense ;
    skos:definition "In gen., with double et saep." ;
    ontolex:{{3}} ls_lexical_concept:n14602.1 .`, b: [['ontolex:LexicalEntry', 'lila:Lemma', 'ontolex:Form'], ['canonicalForm', 'writtenRep', 'sense', 'evokes'], ['sense', 'canonicalForm', 'evokes'], ['isLexicalizedSenseOf', 'sense', 'canonicalForm']], e: 'L\'entrée a une forme canonique (le lemme LiLa) et des sens. Chaque sens lexicalise un concept.' },
        { t: 'vf', q: 'Le Lewis & Short et le Latin WordNet ont chacun leur propre entrée pour *doceo*.', a: true, e: 'Chaque lexique a son entrée (`n14602` dans le Lewis & Short, `l_99971` dans le Latin WordNet). Les deux pointent vers le même lemme `lemma/99971`.' },
        { t: 'qcm', q: 'Lexicala a deux entrées, `doceo_vb` et `docui_vb`, qui pointent toutes deux vers le lemme *doceo*. Que montre cet exemple ?', o: ['Chaque lexique découpe les mots à sa façon, et LiLa ne l\'en empêche pas', 'Il y a une erreur dans LiLa', '*docui* est un hypolemme de *doceo*', 'Lexicala est un corpus'], a: 0, e: 'Plusieurs entrées d\'un même lexique peuvent partager une forme canonique. C\'est l\'intérêt du lemme-forme : il n\'impose pas un découpage unique.' },
        { t: 'ordre', q: 'Remettez dans l\'ordre le chemin qui va du lemme au concept.', l: ['le lemme *doceo* (`ontolex:Form`)', 'l\'entrée `n14602` du Lewis & Short (`ontolex:LexicalEntry`)', 'le sens `n14602.1` (`ontolex:LexicalSense`)', 'le concept `n14602.1` (`ontolex:LexicalConcept`)'], e: 'Forme ← `canonicalForm` ← entrée → `sense` → sens → `isLexicalizedSenseOf` → concept.' },
        { t: 'qcm', q: 'Quelle propriété relie une forme à sa graphie ?', o: ['`ontolex:writtenRep`', '`ontolex:canonicalForm`', '`rdfs:label`', '`lila:hasLemma`'], a: 0, e: '`writtenRep` donne les graphies d\'une forme. `rdfs:label` est une étiquette lisible, générique en RDF. Dans la Lemma Bank, il donne la graphie principale.' },
      ]
    },
    {
      titre: 'Lemmes, graphies et homonymes',
      lecon: `Un \`lila:Lemma\` a **exactement une catégorie** (\`lila:hasPOS\`) : c'est une contrainte de l'ontologie.

**Graphies.** \`rdfs:label\` donne la graphie principale. \`ontolex:writtenRep\` les donne toutes : *lacrima* en a huit (*lacrima*, *lacryma*, *lachryma*, *dacruma*…), *caelum* en a cinq (*caelum*, *coelum*, *celum*…). LiLa écrit le *v* consonantique **u** : *uoco*, *uita*, *iuuenis*.

**Variantes.** \`lila:lemmaVariant\` relie deux **lemmes** distincts qui sont des variantes du même mot, chacun avec sa propre morphologie : *doctrina* (1re décl.) et *doctrinum* (2e décl. neutre), *indignor* et *indigno*, *arcesso* et *accersio*.

**Homonymes.** Deux mots de même graphie ont deux nœuds. Parfois la catégorie les distingue : *aeger* adjectif (\`n6\`) et *aeger* nom (\`n2\`). Parfois rien ne les distingue dans la Lemma Bank elle-même : *tempus* « temps » (\`lemma/127522\`) et *tempus* « tempe » (\`lemma/127796\`) sont deux noms neutres \`n3n\`. Seuls leur **base** (leur famille de mots) et les ressources qui pointent vers eux permettent de savoir lequel est lequel.`,
      ex: [
        { t: 'saisie', q: 'Sous quelle étiquette (`rdfs:label`) LiLa enregistre-t-il le verbe *voco* ?', a: ['uoco'], ph: 'étiquette…', e: 'LiLa écrit *u* pour le *v* consonantique : `uoco`, `uita`, `iuuenis`. Notre norme écrit *voco* : le lien passe par l\'identifiant, pas par la graphie.' },
        { t: 'vf', q: 'Un lemme de LiLa a toujours une et une seule catégorie (`lila:hasPOS`).', a: true, e: 'L\'ontologie le dit en toutes lettres : « A Lemma must have a POS, but it cannot have more than 1 ». Un mot à deux catégories a donc deux lemmes (*aeger* adjectif et *aeger* nom).' },
        { t: 'vf', q: 'Un lemme de LiLa n\'a qu\'une seule valeur de `ontolex:writtenRep`.', a: false, e: '*lacrima* en a huit, *caelum* cinq. C\'est ce qui permet de retrouver un lemme depuis une graphie ancienne ou médiévale.' },
        { t: 'qcm', q: 'Combien de nœuds la Lemma Bank a-t-elle pour l\'étiquette *tempus* ?', o: ['3 : deux noms communs et un nom propre', '1', '2 : un nom et un verbe', '4'], a: 0, e: '`lemma/127522` (« temps »), `lemma/127796` (« tempe ») et `lemma/23098`, un nom propre. Les trois sont des neutres `n3n`.' },
        { t: 'qcm', q: 'Comment savoir que `lemma/127522` est *tempus* « temps », et non « tempe » ?', o: ['Par sa base : il partage sa famille de mots avec *tempero*, *temporarius*, *extempero*', 'Par son genre neutre', 'Par sa classe flexionnelle `n3n`', 'Par son étiquette'], a: 0, e: 'Genre, flexion et étiquette sont identiques pour les deux. La base (`lila:hasBase`) les distingue, comme les ressources qui pointent vers chacun.' },
        { t: 'vf', q: 'Deux homonymes de LiLa diffèrent toujours par leur catégorie ou leur classe flexionnelle.', a: false, e: 'Les deux *tempus* sont des noms neutres `n3n`. C\'est pourquoi relier un mot à LiLa par sa seule graphie et sa morphologie peut rester ambigu.' },
        { t: 'qcm', q: 'Le lemme *annus* porte aussi la graphie `anus`. Quel risque cela crée-t-il pour un outil qui cherche les lemmes par `writtenRep` ?', o: ['Il confondra *annus* avec les lemmes *anus* (« anneau », « vieille femme »)', 'Aucun : `writtenRep` est unique', 'Il ne trouvera plus *annus*', '*annus* deviendra un hypolemme'], a: 0, e: 'La Lemma Bank a d\'autres nœuds d\'étiquette *anus* : un nom `n2` masculin, un nom `n4` féminin, un nom propre. Mieux vaut chercher d\'abord par l\'étiquette (`rdfs:label`), puis par les autres graphies.' },
        { t: 'tri', q: 'Est-ce deux graphies d\'un même lemme (`writtenRep`), ou deux lemmes variantes (`lemmaVariant`) ?', cats: ['`writtenRep`', '`lemmaVariant`'], l: [['*lacrima* / *lacryma*', 0], ['*doctrina* / *doctrinum*', 1], ['*caelum* / *coelum*', 0], ['*indignor* / *indigno*', 1], ['*aegre* / *egre*', 0], ['*arcesso* / *accersio*', 1]], e: 'Une simple graphie reste dans le même nœud. Une variante a son propre nœud, avec sa morphologie : *doctrinum* est neutre de la 2e déclinaison, *indigno* est actif et *indignor* déponent.' },
      ]
    },
    {
      titre: 'Les hypolemmes',
      lecon: `\`lila:Hypolemma\` est une sous-classe de \`lila:Lemma\`. L'ontologie en donne cette définition : c'est une forme qu'un lemmatiseur peut prendre pour lemme, mais qu'on peut aussi analyser comme une forme fléchie ou dérivée d'un autre lemme. Ses cas typiques sont les **adverbes tirés d'adjectifs** (*uehementer*) et les **participes employés comme adjectifs** (*mortuus*).

- \`lila:isHypolemma\` va de l'hypolemme au lemme. \`lila:hasHypolemma\` fait le chemin inverse.
- Les hypolemmes ont leurs propres URI : \`http://lila-erc.eu/data/id/hypolemma/…\` (environ 95 800).
- Les participes ont la catégorie \`lila:adjective\`.
- Un hypolemme peut dépendre d'un autre hypolemme.

\`\`\`
hypolemma:13090  rdfs:label "doctus" ;   lila:hasPOS lila:adjective ;
                 lila:isHypolemma lemma:99971 .        # doceo
hypolemma:13091  rdfs:label "docens" ;   lila:isHypolemma lemma:99971 .
hypolemma:13092  rdfs:label "docturus" ; lila:isHypolemma lemma:99971 .
hypolemma:112916 rdfs:label "docte" ;    lila:hasPOS lila:adverb ;
                 lila:isHypolemma hypolemma:13090 .    # doctus
\`\`\`

Comme l'hypolemme est un lemme, un corpus peut pointer vers lui. Le LASLA lie ainsi *aegre* à \`hypolemma/1101\`, qui dépend de *aeger*. La norme dit quand \`LiLa=\` prend l'hypolemme (LD-8) : pour un adverbe dérivé, et pour un participe-adjectif employé \`ADJ\`. Pour un participe en emploi verbal, elle remonte au verbe.`,
      ex: [
        { t: 'tri', q: 'Dans LiLa, chacun de ces mots est-il un lemme ou un hypolemme ?', cats: ['lemme', 'hypolemme'], l: [['*doceo*', 0], ['*doctus*', 1], ['*docte*', 1], ['*doctor*', 0], ['*aegre*', 1], ['*aeger*', 0], ['*docens*', 1], ['*doctrina*', 0], ['*docturus*', 1]], e: 'Participes (*doctus*, *docens*, *docturus*) et adverbes dérivés (*docte*, *aegre*) sont des hypolemmes. Les dérivés par suffixe (*doctor*, *doctrina*) sont des lemmes à part entière, rattachés à la même **base** (section 6).' },
        { t: 'ordre', q: 'Remettez la chaîne dans l\'ordre, de l\'hypolemme le plus dérivé jusqu\'au lemme.', l: ['*docte* (`hypolemma/112916`, adverbe)', '*doctus* (`hypolemma/13090`, adjectif)', '*doceo* (`lemma/99971`, verbe)'], e: '*docte* `isHypolemma` *doctus*, qui `isHypolemma` *doceo*. Il faut deux sauts pour remonter de l\'adverbe au verbe.' },
        { t: 'qcm', q: 'Quelle catégorie (`lila:hasPOS`) LiLa donne-t-il au participe *doctus* ?', o: ['`lila:adjective`', '`lila:verb`', '`lila:participle`', 'aucune : les hypolemmes n\'ont pas de catégorie'], a: 0, e: 'Les participes-hypolemmes sont classés adjectifs (`n6` pour *doctus*). La catégorie `participle` n\'existe pas dans LiLa.' },
        { t: 'vf', q: 'Un corpus peut relier un mot à un hypolemme avec `lila:hasLemma`.', a: true, e: '`lila:Hypolemma` étant une sous-classe de `lila:Lemma`, tout hypolemme est un lemme. Le LASLA relie *aegre* à `hypolemma/1101`.' },
        { t: 'trous', q: 'Complétez la description de *docte*.', code: `hypolemma:112916 a lila:{{0}} ;
    rdfs:label "docte" ;
    lila:hasPOS lila:{{1}} ;
    lila:{{2}} hypolemma:13090 .`, b: [['Hypolemma', 'Lemma', 'Base'], ['adverb', 'adjective', 'verb'], ['isHypolemma', 'hasHypolemma', 'lemmaVariant']], e: '*docte* est un hypolemme adverbe qui dépend de *doctus*. `hasHypolemma` irait dans l\'autre sens, de *doctus* vers *docte*.' },
        { t: 'tri', q: 'Selon la norme, vers quel nœud `LiLa=` pointe-t-il ? (LD-8)', cats: ['`hypolemma/13090` (*doctus*)', '`hypolemma/112916` (*docte*)', '`lemma/99971` (*doceo*)'], l: [['*uir doctus* « un homme savant » (`ADJ`)', 0], ['*a magistro doctus* « instruit par le maître » (`VERB`)', 2], ['*docte dicit* « il parle savamment » (`ADV`)', 1], ['*docens pueros* « enseignant les enfants » (`VERB`)', 2]], e: 'L\'hypolemme sert quand le lemme normatif est lui-même l\'adjectif ou l\'adverbe. Un participe en emploi verbal a pour lemme le verbe : `LiLa=` remonte alors au lemme dont l\'hypolemme dépend.', r: 'LD-8' },
        { t: 'saisie', q: 'Quelle propriété de l\'ontologie mène d\'un lemme à ses hypolemmes ?', a: ['lila:hasHypolemma', 'hasHypolemma'], ph: 'lila:…', e: '`lila:hasHypolemma` va du lemme à l\'hypolemme. Son inverse, `lila:isHypolemma`, va de l\'hypolemme au lemme.' },
      ]
    },
    {
      titre: 'Morphologie et formation des mots',
      lecon: `La Lemma Bank décrit la morphologie de chaque lemme par des propriétés dont les valeurs sont des termes de l'ontologie :

- \`lila:hasPOS\` : \`noun\`, \`proper_noun\`, \`adjective\`, \`verb\`, \`adverb\`… (sur le modèle d'UD) ;
- \`lila:hasInflectionType\` : \`n1\` à \`n5\` (déclinaisons), \`n2n\`, \`n3n\` (neutres), \`n6\` (adjectif de 1re classe), \`n7\` (2e classe), \`v1r\` à \`v6r\` (conjugaisons), \`i\` (invariable) ;
- \`lila:hasGender\` : \`masculine\`, \`feminine\`, \`neuter\` ;
- \`lila:hasDegree\` : \`positive\`, \`comparative\`, \`superlative\`.

Pour les verbes, la lettre finale précise : \`r\` pour régulier (*doceo* \`v2r\`), \`d\` pour déponent (*hortor* \`v1d\`), \`e\` pour impersonnel.

**Formation des mots** (venue du lexique *Word Formation Latin*) :

- \`lila:hasBase\` rattache le lemme à une **base**, c'est-à-dire une famille de mots. La « Base of doceo » regroupe 43 lemmes : *doctor*, *doctrina*, *docilis*, *edoceo*, *indoctus*, *campidoctor*…
- \`lila:hasPrefix\` et \`lila:hasSuffix\` nomment les affixes : *edoceo* a le préfixe \`e(x)-\`, *indoctus* le préfixe \`in (negation)-\`, *doctor* le suffixe \`-(t)or\`.

La Lemma Bank compte 4 776 bases, 40 préfixes et 124 suffixes.`,
      ex: [
        { t: 'tri', q: 'Classe flexionnelle (`lila:hasInflectionType`) de chaque lemme.', cats: ['`n1`', '`n3`', '`n3n`', '`n6`', '`n7`', '`v2r`', '`i`'], l: [['*doceo*', 5], ['*doctrina*', 0], ['*doctor*', 1], ['*tempus*', 2], ['*indoctus*', 3], ['*docilis*', 4], ['*aegre*', 6]], e: 'Les adjectifs ont leurs propres classes : `n6` (*-us, -a, -um*), `n7` (*-is, -e*). Les neutres ont un `n` final (`n3n`). Les invariables sont `i`.' },
        { t: 'qcm', q: 'Lequel de ces verbes LiLa classe-t-il `v1d` ?', o: ['*hortor*', '*uoco*', '*doceo*', '*capio*'], a: 0, e: '`v1d` : 1re conjugaison, déponent. *uoco* est `v1r`, *doceo* `v2r`, *capio* `v5r` (conjugaison mixte en *-io*).' },
        { t: 'saisie', q: 'Quel lemme a à la fois la base de *doceo* (`base/974`) et le préfixe `in (negation)-` (`prefix/20`) ?', a: ['indoctus'], ph: 'lemme…', e: '*indoctus* « ignorant » : `hasBase base/974`, `hasPrefix prefix/20`. On y trouve aussi *indocilis*, *indocibilis*, etc.' },
        { t: 'vf', q: 'La « Base of doceo » ne regroupe que des verbes.', a: false, e: 'Une base est une famille de dérivation, toutes catégories confondues : *doctor* (nom), *docilis* (adjectif), *edoceo* (verbe), *doctiuscule* (adverbe).' },
        { t: 'tri', q: 'Par quelle propriété chaque dérivé est-il rattaché à son affixe ?', cats: ['`lila:hasPrefix`', '`lila:hasSuffix`'], l: [['*edoceo* — `e(x)-`', 0], ['*doctor* — `-(t)or`', 1], ['*indoctus* — `in (negation)-`', 0], ['*doctrina* — `-trin`', 1]], e: 'Préfixes et suffixes sont des nœuds de la Lemma Bank (`prefix/7`, `suffix/4`…). On peut donc demander tous les lemmes formés avec `-(t)or` : il y en a plus de 2 000.' },
        { t: 'qcm', q: 'Les deux *tempus* ont des bases différentes. Qu\'est-ce que `lila:hasBase` décrit ?', o: ['La famille de dérivation du mot', 'Son thème de flexion (*tempor-*)', 'Sa racine indo-européenne', 'Le dictionnaire d\'où vient le lemme'], a: 0, e: 'La base regroupe les mots dérivés les uns des autres : *tempus* « temps » avec *tempero*, *temporarius*… et *tempus* « tempe » avec un autre *temporalis*. Ce n\'est ni la flexion ni l\'étymologie lointaine.' },
        { t: 'qcm', q: 'Que signifie le `d` final de `v3d` ?', o: ['déponent', 'défectif', 'dérivé', 'deuxième variante'], a: 0, e: '`r` régulier, `d` déponent, `e` impersonnel. Un `v` seul suivi du chiffre (`v3`) marque une forme isolée.' },
      ]
    },
    {
      titre: 'Interroger LiLa en SPARQL',
      lecon: `**SPARQL** est le langage de requête de RDF. Une requête décrit des triplets où certaines places sont des **variables** (\`?x\`). Le serveur renvoie toutes les valeurs qui rendent ces triplets vrais. Le point d'accès de LiLa est \`https://lila-erc.eu/sparql/lila_knowledge_base/sparql\`.

\`\`\`
PREFIX lila: <http://lila-erc.eu/ontologies/lila/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?l ?etiquette WHERE {
  ?l lila:hasBase <http://lila-erc.eu/data/id/base/974> ;
     rdfs:label ?etiquette .
}
\`\`\`

Le \`;\` fonctionne comme en Turtle. Chaque ressource est chargée dans son propre **graphe** (lemmaBank, corpora/CIRCSE/Lasla, lexicalResources/CIRCSE/LewisShort…), et \`GRAPH <…> { … }\` restreint la recherche à l'un d'eux.

Les mots de corpus sont décrits avec le vocabulaire POWLA : un mot est un \`powla:Terminal\`, et sa forme est donnée par \`powla:hasStringValue\`.`,
      ex: [
        { t: 'qcm', q: `Que renvoie cette requête ?

\`\`\`
SELECT ?l ?etiquette WHERE {
  ?l lila:hasBase <http://lila-erc.eu/data/id/base/974> ;
     rdfs:label ?etiquette .
}
\`\`\``, o: ['Les 43 lemmes de la famille de *doceo*, avec leur étiquette', 'Toutes les graphies de *doceo*', 'Les mots du LASLA lemmatisés *doceo*', 'Les hypolemmes de *doceo*'], a: 0, e: 'La requête cherche tout `?l` qui a la base 974 (« Base of doceo »), et renvoie son étiquette.' },
        { t: 'trous', q: 'Complétez la requête : les hypolemmes de *doceo* et leur catégorie.', code: `SELECT ?h ?pos WHERE {
  ?h {{0}} lemma:99971 ;
     lila:{{1}} ?pos .
}`, b: [['lila:isHypolemma', 'lila:hasHypolemma', 'ontolex:canonicalForm'], ['hasPOS', 'hasInflectionType', 'hasBase']], e: 'L\'hypolemme est **sujet** de `isHypolemma`. Résultat : *doctus*, *docens* et *docturus*, tous trois `lila:adjective`.' },
        { t: 'trous', q: 'Complétez la requête : les mots du corpus lemmatisés *doceo*, avec leur forme.', code: `SELECT ?mot WHERE {
  ?tok {{0}} lemma:99971 ;
       powla:hasStringValue ?mot .
}`, b: [['lila:hasLemma', 'ontolex:canonicalForm', 'lila:isHypolemma']], e: 'Un mot de corpus pointe vers son lemme par `lila:hasLemma`. On trouve par exemple *docuisses* dans le *Pro Quinctio*.' },
        { t: 'trous', q: 'Complétez la requête : toutes les entrées de lexique qui ont *doceo* pour lemme.', code: `SELECT ?g ?entree WHERE {
  GRAPH ?g { ?entree {{0}} lemma:99971 }
}`, b: [['ontolex:canonicalForm', 'lila:hasLemma', 'ontolex:writtenRep']], e: 'Le résultat donne 12 entrées, une par ligne, avec le graphe de chacune : Lewis & Short, Latin WordNet, WFL, Lexicala (deux fois), le dictionnaire étymologique de Brill…' },
        { t: 'qcm', q: 'On compte les triplets qui ont `lemma:99971` pour objet, par prédicat : 4 638 pour `lila:hasLemma`, 12 pour `ontolex:canonicalForm`, 3 pour `lila:isHypolemma`. Que représentent les 4 638 ?', o: ['Des mots de corpus lemmatisés *doceo*', 'Des entrées de dictionnaire', 'Des formes fléchies générées par LiLa', 'Des hypolemmes'], a: 0, e: '`hasLemma` vient des corpus. Les 12 `canonicalForm` sont les entrées de lexiques. Les 3 `isHypolemma` sont *doctus*, *docens* et *docturus*.' },
        { t: 'ordre', q: 'Vous lisez *docuisses* dans le LASLA et voulez ses définitions dans le Lewis & Short. Remettez les étapes de la requête dans l\'ordre.', l: ['suivre `lila:hasLemma` depuis le mot jusqu\'au lemme', 'chercher les entrées dont ce lemme est l\'`ontolex:canonicalForm`', 'garder l\'entrée du graphe du Lewis & Short', 'suivre `ontolex:sense` jusqu\'aux sens', 'lire leur `skos:definition`'], e: 'On passe toujours par le lemme : corpus → lemme → entrée → sens.' },
        { t: 'vf', q: 'Dans une requête SPARQL, l\'ordre des triplets du `WHERE` change le résultat.', a: false, e: 'Les triplets du `WHERE` forment un motif à satisfaire en entier. Leur ordre peut jouer sur la vitesse, pas sur le résultat.' },
      ]
    },
    {
      titre: 'LiLa et la norme : usages et limites',
      lecon: `La norme relie chaque lemme du Vocabularium à un nœud de LiLa et l'écrit en MISC (\`LiLa=\`). La page *Lemmatisation › Correspondance avec LiLa* mesure cette correspondance. La grande majorité des mots du LASLA se rattache directement à un lemme ou à un hypolemme. Il reste deux difficultés :

- **Les homonymes que rien ne distingue** dans la Lemma Bank (*ius*, *genus*, *os*, *tempus*…). On les départage d'ordinaire par la correspondance que le CIRCSE a établie entre le Lewis & Short et LiLa : le Vocabularium connaît les identifiants du Lewis & Short. Elle ne suffit pas toujours : le Lewis & Short n'a qu'un article *tempus*, relié aux deux nœuds. La norme indique alors la famille de mots (la base) de chaque entrée.
- **Les hypolemmes** (LD-8) : il faut choisir entre l'hypolemme et le lemme dont il dépend, selon l'emploi.

**Licences.** La Lemma Bank est sous **CC BY-SA 4.0** : on peut la réutiliser, même commercialement, en citant la source et en diffusant les données dérivées sous la même licence. La correspondance Lewis & Short → LiLa et le corpus LASLA relié sont sous **CC BY-NC-SA 4.0**, qui exclut l'usage commercial.`,
      ex: [
        { t: 'qcm', q: 'Sous quelle licence la Lemma Bank est-elle diffusée ?', o: ['CC BY-SA 4.0', 'CC BY-NC-SA 4.0', 'domaine public (CC0)', 'licence propriétaire du CIRCSE'], a: 0, e: 'BY : citer la source. SA : partager les données dérivées sous la même licence. Rien n\'interdit l\'usage commercial.' },
        { t: 'vf', q: 'La correspondance Lewis & Short → LiLa du CIRCSE a la même licence que la Lemma Bank.', a: false, e: 'Elle est sous CC BY-NC-SA 4.0 : la clause NC exclut l\'usage commercial. C\'est elle qui départage les homonymes comme *ius*.' },
        { t: 'qcm', q: 'Pourquoi la correspondance Lewis & Short → LiLa aide-t-elle à relier le Vocabularium à LiLa ?', o: ['Le Vocabularium connaît l\'identifiant Lewis & Short de ses entrées, et la correspondance mène de cet identifiant au bon nœud', 'Le Lewis & Short a les mêmes graphies que LiLa', 'Elle donne les fréquences des mots', 'Elle traduit les lemmes en français'], a: 0, e: 'Les deux *ius* sont des neutres `n3n` : l\'étiquette et la morphologie ne suffisent pas. Mais le Lewis & Short a deux articles, et chacun mène à son nœud : « sauce » (`n25394`) et « droit » (`n25395`).' },
        { t: 'qcm', q: 'Quelles informations trouve-t-on dans la **Lemma Bank** elle-même ?', o: ['la catégorie', 'la classe flexionnelle', 'les graphies', 'la famille de mots (base)', 'les définitions', 'les traductions'], a: [0, 1, 2, 3], e: 'Définitions et traductions viennent des lexiques reliés (Lewis & Short, Latin WordNet, dictionnaires latin-portugais…), pas de la Lemma Bank.' },
        { t: 'vf', q: 'Dans la norme, *tempus* « temps » et *tempus* « tempe » ont le même LEMMA mais deux identifiants `Lemme=`. C\'est ce qui permet à `LiLa=` de pointer vers deux nœuds différents.', a: true, e: 'Le LEMMA est la graphie commune ; l\'identifiant du Vocabularium distingue les homonymes (LH-1), et le sens du passage choisit entre eux (LH-4). Chaque identifiant peut alors correspondre à son propre nœud LiLa.', r: 'LH-1 LH-4' },
      ]
    }
  ]
});
