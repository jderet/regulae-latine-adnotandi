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

Gamba et Zeman (2023a, 2023b) ont harmonisé les relations et les traits des treebanks latins pour UD 2.13. Pour les lemmes, ils renvoient surtout à LiLa, qui les relie entre ressources sans les réécrire. Les écarts mesurés au § 3 subsistent donc dans UD 2.18.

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

Le LASLA (Liège, depuis 1961) lemmatise et analyse les textes classiques à la main, sur la base du Forcellini et du Gaffiot. Ses choix :

- un lemme suivi d'un **indice d'homonyme** ;
- des degrés rattachés au positif, sauf exceptions lexicalisées ;
- *se* sous *sui* ;
- un code de catégorie et de flexion (`A3`, `B2`…).

Les lemmes de CIRCSE et les données d'EvaLatin 2020 et 2022 viennent du LASLA. CIRCSE en garde l'indice en MISC (`LASLAVariant=`, 7 030 mots) et la classe flexionnelle LiLa (`LiLaflcat=`, 24 897 mots).

### 2.3 Index Thomisticus (ITTB)

L'Index Thomisticus de R. Busa a été lemmatisé à la main dans les années 1950 à 1970, avec ses propres conventions :

- graphie en u et i ;
- adverbes du comparatif rattachés à des positifs reconstruits (*magne* pour *maxime*, *parue* pour *minus*, *ultere* pour *ulterius*) ;
- pronoms composés de la langue scolastique en un seul lemme (*egoipse*, *nosmetipsi*) ;
- *ly*, article d'origine française, en `DET`.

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

Il rattache aussi les pronoms pluriels au singulier : *vos* → *tu*.

### 2.6 LLCT et UDante

LLCT (chartes lombardes, VIIIe–IXe s.) suit une norme dérivée du LDT et garde de nombreux lemmes médiévaux absents des dictionnaires classiques : *curtis*, *scabinus*, *libellarius*, *suprascriptus*. LLCT confond aussi des homographes : *ac* → *hic*, *ibi* → *ubi*, *coepit* → *capio*, *generis* → *gener*.

UDante (œuvres latines de Dante) a été converti des lemmes de DanteSearch. Il rattache les pronoms pluriels au singulier (*nos* → *ego*) et garde des graphies médiévales (*intelligo*, *existo*).

### 2.7 LiLa et LemLat

La *Lemma Bank* de LiLa (Passarotti et al. 2020) ne fixe pas de lemme unique. Elle relie les lemmes des ressources entre eux :

- un lemme canonique reçoit ses graphies alternatives (*tempto* / *tento*) ;
- des **hypolemmes** couvrent les formes qu'une ressource lemmatise à part : comparatifs et superlatifs, participes, adverbes.

C'est une harmonisation par liaison, non par réannotation : deux treebanks reliés à LiLa peuvent garder des lemmes différents.

LemLat 3.0, l'analyseur morphologique sur lequel la Lemma Bank a été construite, repose sur le Georges, le Gradenwitz et le Glare. Il ajoute un lexique d'onomastique et un lexique médiéval (Du Cange).

### 2.8 Collatinus

Collatinus (Ouvrard et Verkerk) donne, hors contexte, tous les lemmes possibles d'une forme, avec leurs quantités. Son lexique vient du Gaffiot, du Lewis & Short et du Georges. Ce n'est pas une norme, mais il sert d'aide dans la chaîne adnotationes-latinae.

### 2.9 EvaLatin

Les campagnes EvaLatin 2020 et 2022 ont évalué la lemmatisation sur des données du LASLA converties en CoNLL-U. La page de la campagne 2022 ne décrit pas les conventions de lemme, et renvoie à un guide qui suit le LASLA. Elle signale une erreur de conversion qui a mal écrit 72 types (1 109 mots). Les systèmes y dépassaient 95 % d'exactitude sur les lemmes en prose classique, mais perdaient plusieurs points sur les textes d'autres époques. C'est en partie l'effet de conventions différentes, et pas seulement d'erreurs.

### 2.10 adnotationes-latinae et le Vocabularium

La [norme adnotationes-latinae](../normes/adnotationes.md) est la seule à avoir explicité ses choix un par un : 113 décisions, dont une quarantaine sur les lemmes. Elle prend pour graphie la vedette de référence du Lewis & Short. Elle a construit pour cela le **Vocabularium** (`lemmes.tsv`, `vedettes.tsv`), une liste commune des lemmes du Lewis & Short, du Gaffiot et du Georges :

- 73 031 entrées, dont 71 488 lemmes et 1 172 locutions ;
- chacune avec un identifiant stable (`L000001`…), jamais réutilisé ;
- la graphie publiée, en *v* et *j*, sans quantités, et un numéro d'homonyme ;
- la nature, l'UPOS, le genre, la déclinaison ou la conjugaison, et un énoncé ;
- 220 700 vedettes rattachées, dont 35 530 renvois de graphie, de genre ou nombre, de forme ou de doublon.

Le Vocabularium départage tous les homonymes par l'identifiant (`Lemme=` en MISC). Il réunit en un seul lemme les graphies que les dictionnaires séparent, et publie les degrés sous leur positif. C'est la seule ressource disponible qui donne à chaque mot un lemme et un seul.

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
6. **La séparation du lemme et de la catégorie.** Le lemme dit quel mot du lexique est employé, et l'UPOS quelle est sa catégorie dans la norme syntaxique. Le Vocabularium hérite parfois d'une nature fausse ou discutable (*aio* noté participe-adjectif, *nemo* et *necesse* notés noms). La norme ne la reprend pas comme UPOS.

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
- adnotationes-latinae : `scripts/annotation/norme.md`, `decisions.md`, `lemmes.tsv`, `vedettes.tsv`.
