# État de l'art de la lemmatisation du latin

Cette page rassemble ce que disent les directives UD, ce que font les corpus existants et ce que fournissent les lexiques. Elle sert de base à la [norme de lemmatisation](index.md). Les chiffres viennent des fichiers UD 2.18 et du Vocabularium, et sont recalculés par `scripts/lemmatisatio.py`.

## 1. Ce que fixe Universal Dependencies

### 1.1 Directives générales

Les directives de morphologie d'UD (*Morphology: General Principles*, section *Lemmas*) posent peu de règles :

- **Définition.** LEMMA contient la forme canonique ou de base du mot, celle que donnent d'ordinaire les dictionnaires. Le choix de cette forme est laissé aux dictionnaires et aux lexiques de chaque langue. Pour une langue flexionnelle comme le latin, c'est une « convention propre à la langue ».
- **Un lemme par paradigme.** Les formes d'un verbe, d'un nom, d'un déterminant ou d'un pronom partagent un même lemme. Les directives réservent peut-être le cas de la supplétion.
- **Degrés.** Le lemme d'un adjectif ou d'un adverbe est son positif.
- **Dérivation.** Un dérivé garde son propre lemme (*organizations* → *organization*, non *organize*). En latin, un adverbe en *-e* ou *-ter* et un nom d'action ont donc leur propre lemme.
- **Variation graphique.** La forme canonique neutralise la variation flexionnelle et la « variation orthographique mineure » (casse, diacritiques, fautes de frappe). Un treebank peut aller plus loin et normaliser les graphies dialectales ou propres à un auteur.
- **Abréviations.** Une abréviation reçoit pour lemme le mot complet, avec `Abbr=Yes`, si ce mot complet est un seul mot.
- **Pas d'indice dans le lemme.** Un lemme ne contient ni trait ni numéro de sens (*can-1*). Le numéro va dans MISC (attribut `LId`).
- **Fautes.** `Typo=Yes` signale une faute évidente. Le lemme corrige la graphie et retire la flexion. Quand un mot est coupé à tort, le premier segment porte le lemme du mot entier.
- **Mots multi-tokens.** La ligne de plage (*potesne*) n'a pas de lemme, et chaque mot syntaxique (*potes*, *ne*) a le sien (spécification CoNLL-U).

Les directives reconnaissent elles-mêmes que les treebanks ont « une latitude considérable » pour interpréter « forme canonique ». Elles ne disent rien de la casse des noms propres, des nombres, des mots étrangers, des alternances u/v et i/j, ni du lemme des enclitiques.

### 1.2 Documentation du latin

La documentation UD du latin (<https://universaldependencies.org/la/>) ne contient aucune règle de lemmatisation. Elle se dit elle-même « en cours, lentement ». Elle signale seulement :

- *sum* est le seul lemme étiqueté `AUX` dans ITTB (PROIEL y ajoute *eo*, pour les infinitifs futurs passifs en *-um iri*) ;
- les enclitiques *-que*, *-ve* et *-ne* sont découpés en ITTB, PROIEL et Perseus ;
- le trait `Abbr=Yes`, avec l'exemple *metaph.* pour *metaphysica*.

Les pages des treebanks disent d'où viennent leurs lemmes, sans donner de règles. ITTB, PROIEL, LLCT et UDante ont des lemmes « annotés à la main dans un format non UD, puis convertis automatiquement ». Perseus a été lemmatisé avec l'analyseur Morpheus, puis revu.

### 1.3 L'harmonisation de 2023

Gamba et Zeman (2023a, 2023b) ont harmonisé les relations et les traits des treebanks latins pour UD 2.13. Ils notent que les divergences touchent tous les niveaux, « de la segmentation à la lemmatisation », mais ne traitent que la syntaxe et les traits. Pour les lemmes, un travail comparable « sera nécessaire ». Leur seule intervention sur les lemmes remplace *j* par *i* dans 345 lemmes de Perseus. Pour le reste, ils renvoient à LiLa, qui relie les lemmes entre ressources sans les réécrire. Les écarts mesurés au § 3 subsistent donc dans UD 2.18.

## 2. Les traditions de lemmatisation

### 2.1 Les dictionnaires de référence

Trois dictionnaires servent de référence, directement ou à travers un outil.

| Dictionnaire | Graphie des vedettes | Homonymes | Rôle |
|---|---|---|---|
| Lewis & Short, *A Latin Dictionary* (1879) | *v* et *j* consonantiques (*venio*, *jam*), préfixes assimilés (*affero*, mais *adsum*), quantités | numérotés (*1. labor*, *2. labor*) | référence de Perseus (par Morpheus) et de la norme adnotationes-latinae ; relié à LiLa |
| Gaffiot, *Dictionnaire latin-français* (1934 ; éd. numérique 2016) | *v* et *j*, parfois une graphie de tête double (*adnuō* (*annuō*)) | numérotés (*labor* (1), (2)) | référence en France ; base de Collatinus |
| Georges, *Ausführliches lateinisch-deutsches Handwörterbuch* (1913) | *v*, jamais *j* | numérotés | base de LemLat ; référence en Allemagne et en Italie |

Les trois dictionnaires ne s'accordent ni sur la graphie de référence (*tento* / *tempto*, *exsisto* / *existo*, *cottidie* / *cotidie*), ni sur la frontière entre article et sous-article. Le Lewis & Short traite par exemple *maxime* sous *magnus*, et *coepi* sous *coepio*. Ils ne s'accordent pas non plus sur la séparation des homonymes. Un treebank qui dit suivre « le dictionnaire » sans dire lequel, ni comment il en lit les renvois, n'a pas de norme univoque.

### 2.2 LASLA

Le LASLA (Liège, depuis 1961) lemmatise et analyse les textes classiques à la main. Le lemme est « le mot tel qu'il figure au dictionnaire », et le dictionnaire est le *Lexicon totius latinitatis* de Forcellini, dans l'édition de Corradini (Padoue, 1864) (Denooz 1978, 2004). Ses choix :

- un lemme suivi d'un **indice d'homonyme**, attribué selon des conventions publiées (Denooz 1978, annexe 4) :
    - d'abord l'ordre des catégories du code (*tamen* nom 1, conjonction 2 ; *dico, -are* 1, *dico, -ere* 2) ;
    - puis l'ordre alphabétique des radicaux, puis la quantité (*os, oris* 1, *os, ossis* 2) ;
    - enfin la fréquence (*tempus* 1 « temps », *tempus* 2 « tempe ») ;
- *esse* et *ire* auxiliaires distingués par l'indice 2 ;
- les noms propres marqués `N`, les adjectifs tirés d'un nom propre marqués `A` (*Latinus N* le roi, *Latinus A* l'adjectif) ;
- les degrés au positif, le degré étant noté dans l'analyse (code `A` comparatif, `J` superlatif) ;
- les **adverbes dérivés** sous leur propre lemme : *aliter*, *breviter*, *graviter*, *pariter*, *crudeliter* sont des lemmes de l'*Énéide* (Mellet et Purnelle 2002) ;
- les **participes** sous un lemme propre quand ils ont un emploi d'adjectif (Passarotti et al. 2025). Dans le corpus publié, 17 097 mots `ADJ` ont pour lemme un participe-adjectif, et 73 685 participes `VERB` sont sous le verbe ([mesure](subordinata.md#26-le-forcellini-et-le-lasla-mesures)) ;
- *se* sous *sui* ;
- un code de catégorie et de flexion (`A3`, `B2`…).

En 2022, la partie publique du corpus (130 œuvres, 1 738 435 mots) a été reliée à LiLa (Fantoli et al. 2022). 19 543 lemmes se sont appariés un à un, et 3 791 ont dû être reliés à la main.

Les lemmes de CIRCSE et les données d'EvaLatin 2020 et 2022 viennent du LASLA. CIRCSE en garde l'indice en MISC (`LASLAVariant=`, 7 030 mots) et la classe flexionnelle LiLa (`LiLaflcat=`, 24 897 mots).

### 2.3 Index Thomisticus (ITTB)

L'Index Thomisticus de R. Busa a été lemmatisé à la main dans les années 1950 à 1970, avec ses propres conventions :

- graphie en u et i ;
- adverbes du comparatif rattachés à des positifs reconstruits (*magne* pour *maxime*, *parue* pour *minus*, *ultere* pour *ulterius*) ;
- pronoms composés de la langue scolastique en un seul lemme (*egoipse*, *nosmetipsi*) ;
- *ly*, article d'origine française, en `DET` ;
- adverbes dérivés d'adjectifs rattachés à l'adjectif dans le corpus d'origine (Passarotti et al. 2020). Dans la version UD, au contraire, ils ont presque tous leur propre lemme (6 219 mots contre 167, [mesure](subordinata.md#25-ce-que-font-les-treebanks-ud)) ;
- participes toujours sous le verbe dans l'Index Thomisticus. Le treebank met sous l'adjectif quelques termes techniques (*efficiens*), et sous le nom les noms lexicalisés (*adventus*) (Passarotti et al. 2025).

### 2.4 PROIEL

PROIEL (Oslo) lemmatise selon ses propres listes, en *v* :

- le réfléchi a pour lemme *se* (757 *se* et 187 *sibi* dans la partie latine) ;
- *aliquis* sert aussi au déterminant ;
- *Germani* reste au pluriel ;
- les chiffres romains sont lemmatisés par le nombre écrit en lettres (*III* → *tres*).

### 2.5 Perseus (LDT)

Le Latin Dependency Treebank a été lemmatisé avec Morpheus, puis revu à la main. Morpheus rattache volontiers un adverbe ou un nom à l'adjectif dont il dérive :

- *tantum* → *tantus*, *similiter* → *similis*, *una* → *unus* ;
- *certe* → *certus*, *prius* → *prior* ;
- *castra* → *castrum*.

Il rattache aussi les pronoms pluriels au singulier : *vos* → *tu*. Le Lewis & Short traite d'ailleurs *vos* dans l'article *tu*.

### 2.6 LLCT et UDante

LLCT (chartes lombardes, VIIIe–IXe s.) suit une norme dérivée du LDT et garde de nombreux lemmes médiévaux absents des dictionnaires classiques : *curtis*, *scabinus*, *libellarius*, *suprascriptus*. LLCT confond aussi des homographes : *ac* → *hic*, *ibi* → *ubi*, *coepit* → *capio*, *generis* → *gener*.

UDante (œuvres latines de Dante) a été converti des lemmes de DanteSearch. Il rattache les pronoms pluriels au singulier (*nos* → *ego*) et garde des graphies médiévales (*intelligo*, *existo*).

### 2.7 LiLa et LemLat

La *Lemma Bank* de LiLa (Passarotti et al. 2020) ne fixe pas de lemme unique. Elle relie les lemmes des ressources entre eux, selon un critère purement flexionnel :

- **graphies** : deux formes de citation de même flexion sont deux « représentations écrites » d'un même lemme (*cludo* / *claudo*) ;
- **variantes de lemme** : deux formes de flexion différente sont deux lemmes, reliés par `lemmaVariant` (*sequor* / *sequo*, *claudeo* / *claudo*) ;
- **homonymes** : ils sont séparés (*occīdo* / *occĭdo*) ;
- **catégories** : un mot de deux catégories a deux lemmes (*ante* préposition et adverbe) ;
- **hypolemmes** : ce sont les formes du paradigme d'un mot qu'une ressource peut prendre pour lemme, avec une autre catégorie ou un autre degré. Ce sont les participes présents, futurs et parfaits, les adjectifs verbaux, les adverbes tirés d'adjectifs (*faciliter* sous *facilis*) et quelques comparatifs (*exterior*, *posterior*). Un participe substantivé et lexicalisé est, lui, un lemme à part (*intellectus*).

En 2020, la collection comptait 130 925 lemmes, 92 947 hypolemmes et 292 657 représentations écrites (environ 200 000 lemmes en 2025). C'est une harmonisation par liaison, non par réannotation : deux treebanks reliés à LiLa peuvent garder des lemmes différents.

LemLat 3.0, l'analyseur morphologique sur lequel la Lemma Bank a été construite, repose sur le Georges, le Gradenwitz et le Glare. Il ajoute un lexique d'onomastique et un lexique médiéval (Du Cange).

### 2.8 Collatinus

Collatinus (Ouvrard et Verkerk) donne, hors contexte, tous les lemmes possibles d'une forme, avec leurs quantités. Son lexique vient du Gaffiot, du Lewis & Short et du Georges. Ce n'est pas une norme, mais il sert d'aide dans la chaîne adnotationes-latinae.

### 2.9 EvaLatin

Les campagnes EvaLatin ont évalué la lemmatisation selon les conventions du LASLA.

- **2020** : textes de Perseus annotés par des modèles UDPipe entraînés sur le LASLA, puis corrigés à la main. Le meilleur système atteint 96,19 % en prose classique, 87,13 % en poésie (Horace) et 91,01 % sur Thomas d'Aquin.
- **2022** : données du LASLA lui-même. Le meilleur système atteint 97,26 %, 95,08 % et 92,15 % sur les mêmes trois sous-tâches. Le lemme y est défini comme la forme de base « selon la catégorie et l'étymologie », qui coïncide d'ordinaire avec une entrée de dictionnaire.

Les organisateurs relèvent eux-mêmes des incohérences entre données d'entraînement et de test sur les participes. *scriptis* est le nom *scriptum* dans le test, alors qu'un système le ramène à *scribo*. *in occulto* est *occulo* dans le test, *occultum* pour un système. Ils notent que le LASLA privilégie une analyse « fonctionnelle » : un adjectif en contexte nominal y devient un nom. La page de la campagne 2022 signale aussi une erreur de conversion qui a mal écrit 72 types (1 109 mots). Les pertes d'exactitude d'une époque à l'autre tiennent donc en partie à des conventions différentes, et pas seulement à des erreurs.

### 2.10 adnotationes-latinae et le Vocabularium

La [norme adnotationes-latinae](../normes/adnotationes.md) est la seule à avoir explicité ses choix un par un : 113 décisions, dont une quarantaine sur les lemmes. Elle prend pour graphie la vedette de référence du Lewis & Short. Elle a construit pour cela le **Vocabularium** (`lemmes.tsv`, `vedettes.tsv`), une liste commune des lemmes du Lewis & Short, du Gaffiot et du Georges :

- 73 031 entrées, dont 71 488 lemmes et 1 172 locutions ;
- chacune avec un identifiant stable (`L000001`…), jamais réutilisé ;
- la graphie publiée, en *v* et *j*, sans quantités, et un numéro d'homonyme ;
- la nature, l'UPOS, le genre, la déclinaison ou la conjugaison, et un énoncé ;
- 220 700 vedettes rattachées, dont 35 530 renvois de graphie, de genre ou nombre, de forme ou de doublon.

Le Vocabularium départage tous les homonymes par l'identifiant (`Lemme=` en MISC). Il réunit en un seul lemme les graphies que les dictionnaires séparent, et publie les degrés sous leur positif. C'est la seule ressource disponible qui donne à chaque mot un lemme et un seul.

### 2.11 Autres normes d'annotation

- **PaLaFra** (latin mérovingien, Reichle 2017) :
    - deux niveaux, un lemme qui garde la graphie médiévale (*aecclesia*) et un « lemme classique » tiré du Georges (*ecclesia*) ;
    - les degrés vont au positif, les participes au verbe, même ceux que le Georges marque comme participes-adjectifs (*doctus*, *sapiens*, *patiens*) ;
    - les adverbes « gardent leur forme ».
- **Collex.LA** (Eger, vor der Brück et Mehler 2015, Francfort) :
    - lexique de 8,3 millions de formes et 119 595 lemmes, compilé de LemLat, Perseus, Whitaker, l'Index Thomisticus et Ramminger ;
    - un niveau de « superlemme » réunit les variantes graphiques d'un même mot (104 905 superlemmes) ;
    - c'est l'équivalent du regroupement des graphies que fait le Vocabularium.

## 3. Mesure des désaccords dans UD 2.18

Chaque mot des six treebanks (hors ponctuation) a été ramené au lemme normatif par la procédure de la [norme](principia.md#procedure). Le tableau donne la part des mots dont le lemme est déjà normatif, et la nature de l'écart pour les autres.

--8<-- "lemmatisatio-mensurae.fr.md"

Il y a 726 formes dont le lemme majoritaire diffère entre au moins deux treebanks. Elles sont listées, avec le lemme normatif, dans [Désaccords entre treebanks](dissensus.md). Les écarts se rangent en dix classes :

1. **Graphie.**
    - u/v et i/j : CIRCSE, ITTB, LLCT et UDante n'écrivent que *u* et *i* ; Perseus et PROIEL écrivent *v*, PROIEL aussi quelques *j*.
    - Graphie de référence : *intellego* / *intelligo*, *exsisto* / *existo*, *cottidie* / *cotidie*, *sive* / *seu*.
2. **Casse des noms propres.** CIRCSE, ITTB et UDante les écrivent en minuscules (0 lemme `PROPN` à majuscule sur 970, 1 454 et 1 076). Perseus, PROIEL et LLCT les écrivent avec une majuscule (737 sur 737, 7 268 sur 7 273, 19 757 sur 20 252).
3. **Doublets.** *ac* / *atque*, *nec* / *neque*, *e* / *ex*, *a* / *ab* (UDante garde *a* : 5 797 occurrences).
4. **Réfléchi et pronoms personnels.**
    - Réfléchi : *se* (PROIEL) ou *sui* (les autres).
    - Pluriels : *nos* et *vos* (CIRCSE, ITTB, LLCT, PROIEL) ou *ego* et *tu* (UDante, Perseus pour *vos*).
5. **Pronom et déterminant.** *aliqui* ou *aliquis* pour le déterminant, *qui* ou *quis* pour l'interrogatif adjectif.
6. **Degrés.**
    - Comparatifs et superlatifs d'adjectif : *summus* → *superus* ou *summus*, *superior* → *superus* ou *superior*.
    - Adverbes : *maxime* → *magis*, *magnus*, *magne* ou *magnopere* ; *minus* → *parum*, *parvus*, *parue* ou *minus* ; *amplius* → *ample* ou *amplius*.
7. **Adverbes et dérivés.** Perseus rattache l'adverbe à l'adjectif (*similiter* → *similis*, *certe* → *certus*), les autres lui donnent son propre lemme. Il en va de même pour les neutres pris comme adverbes : *tantum*, *quantum*, *multum*, *primum*.
8. **Nombre du lemme.**
    - *Pluralia tantum* : *castra* / *castrum*, *litterae* / *littera*.
    - Distributifs : *singuli* / *singulus*.
    - Peuples : *Germanus* / *Germani*.
9. **Homographes mal départagés.** *hostium* → *ostium* (UDante), *maris* → *mas* (ITTB), *generis* → *gener*, *ibi* → *ubi*, *coepit* → *capio* (LLCT), *uenire* → *ueneo* (CIRCSE), *modo* → *modus* (ITTB).
10. **Vocabulaire hors dictionnaire.** Latin médiéval et scolastique (*suprascriptus*, *petia*, *intelligibilis*, *causo*), noms propres germaniques (*Hludowicus*, *Adalpertus*). Ils font 8,8 % des mots de LLCT et 3,0 % de ceux d'UDante.

Les classes 1 à 8 sont des **conventions** : chaque choix est cohérent, mais aucun n'est partagé. La classe 9 regroupe des **erreurs** qu'une norme univoque doit rendre détectables. La classe 10 est une **lacune** de la référence : la norme doit dire quoi faire d'un mot qu'aucun dictionnaire n'a.

## 4. Ce qui manque pour une norme univoque

1. **Une référence lexicale unique et close.** « Le dictionnaire » ne suffit pas : il faut une liste où chaque lemme a une seule graphie et un identifiant. Le Vocabularium en tient lieu.
2. **Un ordre de priorité des sources.** Une liste fermée de la norme passe avant le Vocabularium, qui passe avant tout le reste.
3. **Des règles de rattachement explicites.** Degrés, adverbes, participes, substantivations, pronoms : chaque classe de forme doit avoir une règle qui ne dépend pas du jugement de l'annotateur.
4. **Une procédure pour les homographes.** Des tests ordonnés (catégorie, flexion, radical, sens) avec une issue unique.
5. **Une règle pour ce qui est hors lexique.** Graphie, forme de citation, signalement en MISC.
6. **Un critère pour les mots définis dans l'article d'un autre.** Les dictionnaires ne s'accordent pas sur ce qu'ils regroupent : un mot sur sept du Vocabularium est un sous-lemme du Lewis & Short. Le critère doit être morphologique (flexion ou dérivation), non lexicographique. Voir [Lemmes traités dans l'article d'un autre](subordinata.md).
7. **La séparation du lemme et de la catégorie.** Le lemme dit quel mot du lexique est employé, et l'UPOS quelle est sa catégorie dans la norme syntaxique. Le Vocabularium hérite parfois d'une nature fausse ou discutable (*aio* noté participe-adjectif, *nemo* et *necesse* notés noms). La norme ne la reprend pas comme UPOS.

## 5. Les travaux, un par un

Pour chaque travail : ce qu'il contient, puis ce qu'il apporte à la norme. La mention entre crochets dit ce qui en a été lu.

### 5.1 Directives et documentation

**Universal Dependencies, *Morphology: General Principles* (section *Lemmas*), *CoNLL-U Format*, page `VerbForm`** [lu en entier].
Le lemme est la forme canonique que donnent les dictionnaires ; il neutralise la flexion et la variation orthographique mineure. Un dérivé garde son lemme. Le positif est le lemme des degrés. Les numéros de sens vont en MISC. Le participe est une forme du verbe, mais il occupe une « zone grise » entre verbe et adjectif.
*Apport* : les principes LX-1, LX-3, LH-1. Le critère flexion ou dérivation fonde le [chapitre sur les sous-lemmes](subordinata.md).

**Universal Dependencies, documentation du latin et pages des six treebanks** [lu en entier].
Aucune règle de lemme propre au latin ; seulement l'origine des lemmes de chaque treebank.
*Apport* : il montre l'absence de norme commune.

**Haug, D. (2010). *PROIEL Guidelines for Annotation*** [vérifié : le document ne contient aucune règle de lemmatisation].
114 pages, consacrées à la syntaxe. Le lemme y est supposé donné par les listes du projet.
*Apport* : confirme que les choix de PROIEL ne sont documentés que par les données.

**Reichle, E. (2017). *Annotation guidelines for substandard Latin* (PaLaFra)** [section Lemmatisation lue].
Voir § 2.11 : deux niveaux de lemme (graphie médiévale et graphie classique du Georges). Degrés au positif, participes (même lexicalisés) au verbe, adverbes sous leur forme.
*Apport* : modèle d'un lemme qui garde la graphie du texte à côté de la graphie de référence. La norme ne garde que la seconde, et met la graphie du texte dans FORM.

### 5.2 Ressources lexicales et LiLa

**Passarotti, M., Budassi, M., Litta, E. et Ruffolo, P. (2017). « The Lemlat 3.0 Package for Morphological Analysis of Latin ». NoDaLiDa Workshop on Processing Historical Language, p. 24–31** [sections 2 à 4 lues].
LemLat repose sur le Georges, le Glare (OLD) et le Gradenwitz : 40 014 entrées et 43 432 lemmes, une entrée pouvant contenir plusieurs lemmes. Il y ajoute 26 415 noms de l'Onomasticon de Forcellini et le Du Cange. Le Georges a été préféré au Forcellini pour la qualité des entrées (Lomanto 1980). L'analyse segmente la forme en segments lexicaux et désinences, et donne la famille dérivationnelle tirée de WFL (*amabilis* < *amo*).
*Apport* : il montre qu'une entrée de dictionnaire n'est pas un lemme (40 014 entrées pour 43 432 lemmes). La norme suit le même chemin pour le Du Cange (LE-7).

**Mambrini, F. et Passarotti, M. (2019). « Harmonizing Different Lemmatization Strategies for Building a Knowledge Base of Linguistic Resources for Latin ». LAW XIII, p. 71–80** [lu en entier].
L'article classe les divergences en quatre types :
1. formes de citation différentes pour un même mot (graphie, orthographe, désinence, case du paradigme : *sequor* / *sequo*) ;
2. homographes (*occīdo* / *occĭdo*) ;
3. ambiguïté du choix pour les participes et les adverbes tirés d'adjectifs ;
4. mots polythématiques (*melior* / *bonus*).

Il relie PROIEL à LiLa : 81,5 % des mots par simple égalité de chaînes, 84,6 % avec l'UPOS. Les écarts viennent de *-que*, des adverbes (LemLat ramène *vehementer* à *vehemens*, environ 1 300 mots), des noms absents de l'Onomasticon, des diacritiques de PROIEL et des pseudo-lemmes (« Greek expression »). L'article annonce l'ajout des adverbes comme lemmes.
*Apport* : la typologie fonde les chapitres de la norme. Le cas des adverbes montre qu'un lexique sans adverbes produit une lemmatisation sous l'adjectif. C'est un artefact, pas une doctrine.

**Passarotti, M., Cecchini, F. M., Franzini, G., Litta, E., Mambrini, F. et Ruffolo, P. (2019). « LiLa: Linking Latin. A Knowledge Base of Linguistic Resources and NLP Tools for Latin ». LDK 2019** [lu en partie].
Il présente l'architecture : le lemme est une forme (classe `Form` d'Ontolex), les hypolemmes sont les participes. La typologie des divergences est la même que dans l'article de 2019 à LAW.
*Apport* : il définit le lemme comme une forme conventionnelle, pas comme une entrée de dictionnaire.

**Passarotti, M. et al. (2020). « Interlinking through Lemmas. The Lexical Collection of the LiLa Knowledge Base of Linguistic Resources for Latin ». *Studi e Saggi Linguistici* 58(1), p. 177–212** [sections 3 et 4 lues].
L'article donne le modèle complet : représentations écrites, variantes de lemme, hypolemmes (participes et adverbes tirés d'adjectifs), et le critère qui les sépare, la flexion (*claudeo* / *claudo* / *cludo*). Il rappelle les conventions d'homonymes de l'Index Thomisticus (*occido^caedo*) et du LDT (*occido1*). Il relie l'ITTB : 778 lemmes ambigus, dont 650 levés par la conjugaison ; 223 lemmes absents (*actualitas*) ; des pseudo-lemmes (*num. rom.*).
*Apport* : le critère flexionnel des graphies et des variantes est repris par LG et LX-4. L'hypolemme nomme exactement la classe de mots que la norme doit trancher.

**Litta, E., Passarotti, M. et Mambrini, F. (2020). « Derivations and Connections: Word Formation in the LiLa Knowledge Base ». *PBML* 115, p. 163–186** [sections 2 à 4 lues].
Le lexique dérivationnel WFL relie les lemmes par des règles de formation, un affixe ou une conversion à la fois. La conversion (changement de catégorie sans affixe) est une règle à part entière (*fuga* ⇒ *fugo*). Les adverbes en *-ter* sont des sorties de règles (*imperabiliter*, par un adjectif fictif *\*imperabilis*). Le sens de dérivation est fixé par l'OLD en cas de doute.
*Apport* : les adverbes et les mots convertis (*malum* < *malus*) y sont des lexèmes. C'est l'argument morphologique de LD-2.

**Pellegrini, M. et al. (2022). « Enhancing Derivational Information on Latin Lemmas in the LiLa Knowledge Base ». *PBML* 119, p. 67–92** [sections 1 et 2 lues].
L'article ajoute à LiLa la hiérarchie des dérivations de WFL. Les règles sont classées par catégorie d'entrée et de sortie (A-To-N : *felix* ⇒ *felicitas* ; conversion *malus* ⇒ *malum*). Les participes (*retrusus*) servent d'hypolemmes pour retrouver les conversions faites sur le thème du supin (*displicitus* < *displiceo*).
*Apport* : l'adjectif substantivé est un dérivé par conversion (LD-5).

**Fantoli, M., Passarotti, M., Mambrini, F., Moretti, G. et Ruffolo, P. (2022). « Linking the LASLA Corpus in the LiLa Knowledge Base ». LDL 2022, p. 26–34** [lu en entier].
Le lemme du LASLA suit le Forcellini. Ses indices d'homonymes (*populus1*, *populus2*, *N*, *A*) ont dû être levés à la main (2 118 lemmes). Les peuples sont `PROPN` au LASLA et `ADJ` dans LiLa. La frontière entre pronom et déterminant est floue : le LASLA a une seule catégorie « pronom », LiLa met `DET` quand les deux emplois sont possibles (*is*), `PRON` sinon (*aliquis*).
*Apport* : le LASLA lemmatise *aliqua*, *aliquod* sous *aliquis* et les *qui*, *quae*, *quod* interrogatifs sous *quis*, ce qui fonde LP-5 (un mot, un lemme) et la nécessité d'identifiants plutôt que d'indices dans le lemme (LH-1).

**Fantoli, M., Passarotti, M. et Longrée, D. (2024). « Lemmas in Dialogue: Linking the L.A.S.L.A. Corpus to the LiLa Knowledge Base ». *Recent Trends and Findings in Latin Linguistics* II, De Gruyter, p. 297–314** [non lu : accès payant].
Version longue du précédent. Les données qu'il décrit sont publiques et ont été dépouillées (entrée suivante).

**Fantoli, M. (s. d., vers 2023). « Disclosing LASLA: linking LASLA lemmas to the LiLa Knowledge Base ». Diapositives, journée de clôture du projet LiLa, KU Leuven / ULiège, 21 p.** [lu en entier].
Présentation du même travail que le chapitre de 2024. Le LASLA compte 2,5 millions de mots, et son schéma d'annotation a été élaboré en interne à partir des catégories des grammaires traditionnelles. Sa lemmatisation est « fondée sur le Forcellini », et son analyse morphologique sur le contexte. Trois points concernent la norme.
- **Homonymes** : quand la morphologie ne suffit pas, le LASLA les distingue par son propre dictionnaire. LiLa les distingue par les ressources qui lui sont reliées : la formation des mots de WFL (*contingo* tiré de *tingo* ou de *tango*), le Lewis & Short (*sero* « planter » ou « joindre »), et les quantités inscrites dans la graphie du lemme. 2 118 lemmes homographes ont été départagés ainsi.
- **Appariements multiples** (932 lemmes) : ils viennent surtout de la diachronie (*conditor*) et des variantes de lemme. On les a restreints par la classe de flexion.
- **Absences** (3 369 lemmes sans correspondant) : elles viennent surtout de la frontière entre `PROPN` et `NOUN`.

*Apport* : la méthode de LiLa pour départager les homonymes est celle de la norme. La catégorie et la flexion viennent d'abord, puis le sens d'après le dictionnaire de référence et la formation du mot (LH-2 à LH-4). La frontière entre `PROPN` et `NOUN` est la principale source d'écart entre le LASLA et LiLa, ce que tranchent LR-7 et LS-4.

**CIRCSE/LASLA v1.0.1 (2023). *Linking LASLA corpus – LiLa LemmaBank*. Zenodo, doi:10.5281/zenodo.8370759, CC BY-NC-SA** [données dépouillées en entier].
Le corpus du LASLA (1 839 371 mots, 242 fichiers CoNLL-U étendus) donne pour chaque mot :
- le lemme LASLA et son indice d'homonyme (`LASLAVariant`, `N` pour les noms propres) ;
- la catégorie UD et les traits ;
- le lien vers un lemme (`lilaLemma`) ou vers un hypolemme (`lilaIpoLemma`) de LiLa.

Les liens vers un hypolemme se répartissent ainsi :
- 28 792 adverbes : le LASLA a un lemme *facile*, *certe*, *longe*, que LiLa range sous l'adjectif ;
- 17 097 adjectifs : le LASLA a un lemme *altus*, *notus*, *doctus*, que LiLa range sous le verbe ;
- quelques conjonctions et pronoms.

*Apport* : la preuve, sur 1,8 million de mots, que le LASLA donne leur lemme aux adverbes dérivés et aux participes-adjectifs, même quand le Forcellini les traite dans l'article d'un autre mot ([§ 2.6](subordinata.md#26-le-forcellini-et-le-lasla-mesures)). Les hypolemmes de LiLa sont exactement les lemmes du LASLA qu'une autre ressource range sous leur base. C'est la correspondance que fixe LD-8.

**Passarotti, M., Iurescia, F. et Ruffolo, P. (2025). « Harmonizing Divergent Lemmatization and Part-of-Speech Tagging Practices for Latin Participles through the LiLa Knowledge Base ». LAW XIX, p. 103–114** [lu en entier].
L'étude mesure les participes dans six corpus reliés à LiLa (LASLA, ITTB, UDante, CIRCSE, CLaSSES, Fibonacci) :
- 154 487 mots en tout, dont 128 325 sous le verbe et 26 162 sous un hypolemme adjectival ;
- 2 202 types de participes tantôt `VERB`, tantôt `ADJ` (41 173 mots), avec une entropie moyenne de 0,76 (de 0,70 dans l'ITTB à 0,94 dans CLaSSES).

L'Index Thomisticus met toujours le participe sous le verbe. Le LASLA et le Corpus Corporum lui donnent un lemme propre quand il a un emploi d'adjectif. Les participes substantivés et lexicalisés sont des lemmes (*intellectus*). Un emploi substantivé non lexicalisé (*mendicantem* « mendiant ») va à l'hypolemme du participe. L'article refuse d'imposer une seule solution.
*Apport* : l'état exact de la divergence sur les participes, et la preuve qu'aucun corpus n'est cohérent sans règle explicite. La norme tranche par l'UPOS et le Vocabularium (LJ-5, LD-4).

### 5.3 LASLA

**Denooz, J. (1978). « L'ordinateur et le latin. Techniques et méthodes ». *Revue de l'organisation internationale pour l'étude des langues anciennes par ordinateur* 14, p. 1–36** [sections sur le lemme et annexe 4 lues].
L'article décrit la fiche du LASLA (forme, lemme, référence, analyse) et la définition du lemme, « le mot tel qu'il figure au dictionnaire », celui de Forcellini. Le code morphologique note le degré de l'adjectif et de l'adverbe, la voix, et pour les mots subordonnants le mode du verbe régi. Les conventions d'indices d'homonymes sont détaillées en annexe (§ 2.2).
*Apport* : c'est la première norme explicite de départage des homonymes. LH-2 (la catégorie d'abord) et LH-3 (la flexion ensuite) en reprennent l'ordre. Le dernier recours du LASLA, la fréquence, est remplacé ici par le sens (LH-4).

**Forcellini, Ae. (1864–1871). *Lexicon totius Latinitatis*, éd. F. Corradini et J. Perin, Padoue, préfaces de Forcellini, Furlanetto et Corradini** [passages des préfaces sur les dérivés, les participes et les degrés lus ; volumes A à S consultés par l'océrisation d'archive.org].
D'après la préface de Furlanetto, reprise par Corradini, les participes et les degrés des noms et des adverbes sont donnés dans l'article du mot de base, et répétés à la fin de l'article (*in calce vocabuli*). Le lexique comprend les noms propres et « tous les adjectifs qui en sont tirés ». Dans les volumes, les adverbes dérivés ont leur propre article (DOCTE, ABSURDE, ACERBE), alors que les participes-adjectifs sont souvent traités à la fin de l'article du verbe (*Abditus … est etiam adject.* dans ABDO ; *Abundans, v. abundo*).
*Apport* : le dictionnaire de référence du LASLA ne range pas les mots comme le Lewis & Short. Le LASLA lui-même ne suit pas cette mise en page pour ses lemmes ([§ 2.6](subordinata.md#26-le-forcellini-et-le-lasla-mesures)). La place dans un dictionnaire n'est donc pas un critère de lemme.

**Denooz, J. (2004). « Opera latina : une base de données sur internet ». *Euphrosyne* 32, p. 79–88** [lu en partie].
L'article présente le site d'interrogation : environ 1,8 million de mots, recherche par lemme et indice, par code morphologique ou par subordination. Il précise l'édition de référence : Forcellini, éd. de Corradini, Padoue, 1864.
*Apport* : l'édition exacte du dictionnaire de référence du LASLA.

**Mellet, S. et Purnelle, G. (2002). « Les atouts multiples de la lemmatisation : l'exemple du latin ». JADT 2002, p. 529–538** [lu en partie].
L'article montre l'utilité de la lemmatisation pour la recherche d'occurrences et la statistique lexicale. Exemple : les 45 lemmes en *-ter* de l'*Énéide* (993 mots), dont 13 adverbes lemmatisés pour eux-mêmes (*aliter*, *breviter*, *crudeliter*, *graviter*, *pariter*…).
*Apport* : la preuve directe que le LASLA donne leur lemme aux adverbes dérivés (LA-2, LD-3).

**Longrée, D. (2019). « Lemmatising and tagging Latin literary classical texts for more than 50 years: The LASLA experience ». Atelier LiLa, Milan** [résumé lu].
Le corpus compte plus de 2,5 millions de mots, vérifiés par un philologue. Les outils sont l'interface LEI et Collatinus-LASLA, et le lexique est partagé par accord de transfert.
*Apport* : la taille et le statut du corpus de référence d'EvaLatin et de CIRCSE.

### 5.4 Évaluation et outils

**Marongiu, P. et Sassolini, E. (2026). « From Lemmatization to Legal Terminology: Assessing an Hybrid Pipeline on Justinian's Digest ». LT4HALA 2026, p. 418–428** [lu en partie].
L'article lemmatise le Digeste avec LatinPipe (F1 95,05), puis fait corriger les lemmes par un grand modèle de langue (GPT-4o-mini). Le meilleur réglage, avec quelques exemples, atteint 96,49. Le gain porte surtout sur les lemmes fréquents et sur les verbes. Le grec reste un problème : LatinPipe écrit le pseudo-lemme *greek.expression*, et le modèle traduit καί en *et*. Le corpus du LASLA y sert de référence générale « pour l'excellente qualité de sa lemmatisation ».
*Apport* : aucune convention nouvelle. Les lemmatiseurs les plus récents reproduisent les conventions de leurs données d'entraînement, d'où la nécessité d'une norme écrite (LE-1 pour le grec).

**Eger, S., vor der Brück, T. et Mehler, A. (2015). « Lexicon-assisted tagging and lemmatization in Latin: A comparison of six taggers and two lemmatization methods ». LaTeCH 2015, p. 105–113** [sections 1, 2 et 6 lues].
Sur un corpus du latin médiéval (Monumenta Germaniae Historica), la lemmatisation par lexique atteint 93 à 94 % et les lemmatiseurs appris 94 à 95 % (jusqu'à 95,30 %). Le lexique souffre des « variations libres de lemme » (*honos* / *honor*) et des nombres.
*Apport* : une part des « erreurs » mesurées vient de l'absence de convention sur la graphie du lemme. C'est la raison d'être de LX-3 et LG.

**Sprugnoli, R., Passarotti, M., Cecchini, F. M. et Pellegrini, M. (2020). « Overview of the EvaLatin 2020 Evaluation Campaign ». LT4HALA 2020, p. 105–110** [sections 2 à 5 lues].
Le lemme y est défini comme une forme de base « conventionnellement définie ». Les données sont des textes de Perseus annotés par des modèles entraînés sur le LASLA, puis corrigés. Le meilleur système atteint 96,19 % en prose, 87,13 % en poésie et 91,01 % sur Thomas d'Aquin (26 % de lemmes hors vocabulaire).
*Apport* : la lemmatisation automatique est bonne dans le domaine d'entraînement, mais fragile ailleurs. Une norme explicite est la condition pour évaluer.

**Sprugnoli, R., Passarotti, M., Cecchini, F. M., Fantoli, M. et Moretti, G. (2022). « Overview of the EvaLatin 2022 Evaluation Campaign ». LT4HALA 2022, p. 183–188** [sections 2 à 5 lues].
Les données viennent du LASLA. Le lemme est défini « selon la catégorie et l'étymologie ». Le meilleur système atteint 97,26 %, 95,08 % et 92,15 %. Les erreurs analysées portent sur les participes (*scriptis* : *scriptum* ou *scribo*) et sur la frontière entre nom et adjectif, que le LASLA traite de façon « fonctionnelle ».
*Apport* : les participes et les adjectifs substantivés sont les classes où les systèmes et les données divergent. Ce sont celles que LD-4 et LD-5 tranchent.

**Gamba, F. et Zeman, D. (2023a). « Universalising Latin Universal Dependencies ». UDW 2023, p. 7–16** [sections 1 à 4 lues].
Harmonisation syntaxique des cinq treebanks. Le seul changement de lemme est *j* ⇒ *i* dans 345 lemmes de Perseus. Les lemmes des dates (*a.d.*, *Kal.*) de PROIEL sont des pseudo-lemmes (*calendar expression*).
*Apport* : les écarts de lemme restent à traiter ; c'est l'objet de la présente norme.

**Gamba, F. et Zeman, D. (2023b). « Latin Morphology through the Centuries ». ALP 2023, p. 59–67** [lu en partie].
Harmonisation des traits morphologiques, en trois temps : repérer les incohérences, les mesurer, les corriger. Le lemme n'y est pas traité.
*Apport* : aucun pour le lemme, ce qui confirme qu'il n'a pas encore été harmonisé.

**Hudspeth, M., O'Connor, B. et Thompson, L. (2024). « Latin Treebanks in Review: An Evaluation of Morphological Tagging Across Time ». arXiv:2408.06675** [lu en entier].
L'article harmonise les traits des cinq treebanks UD et du LASLA pour évaluer l'étiquetage morphologique par époque. Le lemme n'est pas évalué. La normalisation u/v (CLTK) ne sert qu'à détecter les doublons.
*Apport* : aucun pour le lemme, sinon le constat qu'il reste hors des harmonisations récentes.

### 5.5 Linguistique et lexicographie

**Pinkster, H. (1972). *On Latin Adverbs*. Amsterdam, North-Holland (réimpr. Amsterdam University Press, 2005–2006), ch. 5, « Adverbs as Derived Forms », p. 63–70** [lu en entier].
Pinkster examine les deux analyses possibles de l'adverbe apparenté à un adjectif, un nom, un pronom ou un verbe : forme fléchie de ce mot, ou mot dérivé et invariable. Il discute les trois versions de la thèse flexionnelle.
1. **Adverbe et adjectif, formes d'un même lexème** (Matthews 1967 ; *prudens homo* / *prudenter fecit*). La thèse laisse inexpliqués les adverbes « primaires » sans adjectif (*clam*, *tam*, *sic*). Elle oublie aussi que l'adverbe ne se construit pas seulement avec un verbe.
2. **Adjectif marqué par un morphème vide** (Kuryłowicz 1936, 1954). Le suffixe *-ter* signale seulement la fonction, comme l'accusatif signale l'objet.
3. **Cas adverbial** (Bergsland 1940, après Hjelmslev 1935). Les quatre types d'adverbes (*prudenter*, *articulatim*, *recessim*, *hic*) seraient des cas d'un adjectif, d'un nom, d'un verbe ou d'un pronom.

Pinkster écarte la troisième version :
- un vrai cas porte aussi le nombre et le genre ;
- *articulatim* ne peut pas recevoir d'adjectif, donc n'a rien d'un nom ;
- *recessim* n'a ni objet ni rien de verbal ;
- *crudeliter inimicus* et *crudelis inimicus* ne s'expliquent pas par le même relateur ;
- il faudrait des cas ad hoc, qu'on ne trouve nulle part ailleurs.

Il ajoute un argument de sens : l'adverbe évolue souvent autrement que l'adjectif (*sane* « certes » / *sanus* « sain »). Il conclut pour la dérivation, avec Kühner et Holzweissig (1912), O'Brien (1965) et Robins (1967), qui l'illustre justement par *docte*. Les adverbes sont des particules secondaires, tirées de certains radicaux par des procédés morphologiques, et leur syntaxe diffère de celle de leur base.

Il en tire une conséquence pour les degrés. « Comparatif et superlatif d'un adverbe » n'est pas exact : *prudentissime* est un adverbe apparenté au superlatif *prudentissimus*, lui-même apparenté au lexème PRUDENS. Il le maintient malgré *diutius* et *diutissime*, qui n'ont pas d'adjectif (n. 14 : les degrés ne s'expliquent guère par la construction).
*Apport* : la position de la linguistique latine de référence sur la question centrale du chapitre LD. L'adverbe dérivé est un autre mot que l'adjectif, donc un autre lemme (LA-2, LD-3). Sur les degrés, la norme s'écarte sciemment de la conclusion stricte de Pinkster. Elle suit UD, qui traite le degré comme une flexion (trait `Degree`), et la pratique de tous les corpus, LASLA compris, qui codent le degré dans l'analyse. *prudentissime* reste donc sous *prudenter* avec `Degree=Abs` (LA-4, [LD-2](subordinata.md#4-regles)).

**Hummel, M. (2014). « The Adjective-Adverb Interface in Romance and English »** [introduction lue].
L'article rappelle que le statut de *-iter*, de l'anglais *-ly* et du roman *-ment(e)* est discuté (Pinkster 1972 ; Haspelmath 1996 ; Ricca 1998). Les uns y voient une flexion, les autres un suffixe.
*Apport* : il confirme que le choix de LA-2 est une convention, alignée sur UD et sur la pratique majoritaire.

**Lexème, flexion et dérivation** [notions générales de morphologie, prises dans la documentation d'UD et dans les articles de LiLa et de WFL cités ici].
Le lexème réunit les formes fléchies, et la dérivation relie deux lexèmes. Les manuels de lexicographie n'ont pas été consultés. Le fait qu'un dictionnaire range ses mots pour des raisons de rédaction est établi ici directement, en comparant le Lewis & Short, le Gaffiot et le Forcellini ([§ 1 et 2.6](subordinata.md)).
*Apport* : le cadre de LD-1 et LD-2.

**Le Vocabularium d'adnotationes-latinae, décisions 6, 10, 11, 87 et 89** [lu en entier].
Il fait un lemme de chaque article et de chaque sous-lemme du Lewis & Short qui définit un mot. Les degrés vont au positif, et les participes-adjectifs et adjectifs substantivés sont des lemmes dès qu'un dictionnaire leur donne une vedette.
*Apport* : c'est le lexique clos de la norme. Le [chapitre sur les sous-lemmes](subordinata.md) en mesure le contenu.

## Références

- Universal Dependencies. *Morphology: General Principles* (section *Lemmas*) ; *CoNLL-U Format*. <https://universaldependencies.org/u/overview/morphology.html>, <https://universaldependencies.org/format.html>.
- Universal Dependencies. *Latin* (documentation et pages des treebanks). <https://universaldependencies.org/la/>.
- Gamba, F. et Zeman, D. (2023a). *Universalising Latin Universal Dependencies: a harmonisation of Latin treebanks in UD*. UDW 2023.
- Gamba, F. et Zeman, D. (2023b). *Latin Morphology through the Centuries: Ensuring Consistency for Better Language Processing*. ALP 2023.
- Passarotti, M. et al. (2020). « Interlinking through Lemmas. The Lexical Collection of the LiLa Knowledge Base of Linguistic Resources for Latin ». *Studi e Saggi Linguistici* 58(1), p. 177–212.
- Passarotti, M., Budassi, M., Litta, E. et Ruffolo, P. (2017). « The Lemlat 3.0 Package for Morphological Analysis of Latin ». NoDaLiDa Workshop on Processing Historical Language.
- Sprugnoli, R. et al. (2020, 2022). *Overview of the EvaLatin Evaluation Campaign*. LT4HALA 2020, 2022.
- Bamman, D. et Crane, G. (2006). « The Design and Use of a Latin Dependency Treebank ». TLT 5.
- Haug, D. et Jøhndal, M. (2008). « Creating a Parallel Treebank of the Old Indo-European Bible Translations ». LaTeCH.
- Passarotti, M. (2011). « Language Resources. The State of the Art of Latin and the Index Thomisticus Treebank Project ». *Corpus anciens et Bases de données*, p. 301–320.
- Cecchini, F. M. et al. (2020). « UDante: First Steps Towards the Universal Dependencies Treebank of Dante's Latin Works ». CLiC-it 2020.
- Korkiakangas, T. (2021). « Late Latin Charter Treebank: contents and annotation ». *Corpora* 16(2).
- Lewis, C. T. et Short, C. (1879). *A Latin Dictionary*. Oxford. — Gaffiot, F. (1934). *Dictionnaire illustré latin-français*. Paris (éd. numérique Gaffiot 2016). — Georges, K. E. (1913). *Ausführliches lateinisch-deutsches Handwörterbuch*. Hanovre.
- Denooz, J. (1978). « L'ordinateur et le latin. Techniques et méthodes ». *RELO* 14, p. 1–36. — Denooz, J. (2004). « Opera latina : une base de données sur internet ». *Euphrosyne* 32, p. 79–88.
- Eger, S., vor der Brück, T. et Mehler, A. (2015). « Lexicon-assisted tagging and lemmatization in Latin ». LaTeCH 2015, p. 105–113.
- Fantoli, M., Passarotti, M., Mambrini, F., Moretti, G. et Ruffolo, P. (2022). « Linking the LASLA Corpus in the LiLa Knowledge Base ». LDL 2022, p. 26–34. — Fantoli, M., Passarotti, M. et Longrée, D. (2024). « Lemmas in Dialogue ». De Gruyter, p. 297–314.
- Haug, D. (2010). *PROIEL Guidelines for Annotation*.
- Hudspeth, M., O'Connor, B. et Thompson, L. (2024). « Latin Treebanks in Review ». arXiv:2408.06675.
- Hummel, M. (2014). « The Adjective-Adverb Interface in Romance and English ».
- Litta, E., Passarotti, M. et Mambrini, F. (2020). « Derivations and Connections ». *PBML* 115, p. 163–186.
- Longrée, D. (2019). « Lemmatising and tagging Latin literary classical texts for more than 50 years ». Atelier LiLa.
- Mambrini, F. et Passarotti, M. (2019). « Harmonizing Different Lemmatization Strategies ». LAW XIII, p. 71–80.
- Mellet, S. et Purnelle, G. (2002). « Les atouts multiples de la lemmatisation : l'exemple du latin ». JADT 2002, p. 529–538.
- Passarotti, M. et al. (2019). « LiLa: Linking Latin ». LDK 2019. — Passarotti, M., Iurescia, F. et Ruffolo, P. (2025). « Harmonizing Divergent Lemmatization and Part-of-Speech Tagging Practices for Latin Participles ». LAW XIX, p. 103–114.
- Pellegrini, M. et al. (2022). « Enhancing Derivational Information on Latin Lemmas in the LiLa Knowledge Base ». *PBML* 119, p. 67–92.
- Pinkster, H. (1972). *On Latin Adverbs*. Amsterdam.
- Reichle, E. (2017). *Annotation guidelines for substandard Latin* (PaLaFra).
- Marongiu, P. et Sassolini, E. (2026). « From Lemmatization to Legal Terminology ». LT4HALA 2026, p. 418–428.
- Forcellini, Ae. (1864–1871). *Lexicon totius Latinitatis*, éd. Corradini et Perin, Padoue. Archive.org : forcellini1 à forcellini4, 5forcellini.
- Fantoli, M. (s. d.). « Disclosing LASLA: linking LASLA lemmas to the LiLa Knowledge Base ». Diapositives, KU Leuven / ULiège.
- CIRCSE/LASLA v1.0.1 (2023). *Linking LASLA corpus – LiLa LemmaBank*. Zenodo, doi:10.5281/zenodo.8370759.
- adnotationes-latinae : `scripts/annotation/norme.md`, `decisions.md`, `lemmes.tsv`, `vedettes.tsv`.
