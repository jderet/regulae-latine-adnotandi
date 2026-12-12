# Dépendants partagés par des conjoints

*Bellum indixit aut intulit* : *bellum* est l'objet des deux verbes. Dans l'arbre UD de base, il ne dépend pourtant que du premier ([CO-4](coordinatio.md#regle)). *Intulit* y paraît sans objet, comme un verbe employé absolument. Cette page examine si c'est une perte d'information, en donne des exemples tirés du corpus, la mesure, et fait l'état de l'art de la question, pour le latin et pour les autres langues. Elle fonde la règle [CO-9](coordinatio.md#regle).

## 1. Réponse courte

**Oui, c'est une perte d'information, et UD le reconnaît.** Selon la page `conj` des guides UD, le schéma de base « ne peut pas distinguer » un dépendant du premier conjoint d'un dépendant partagé par toute la coordination. Trois informations disparaissent :

1. **Partagé ou propre.** *Bellum indixit aut intulit* (partagé) et *Da veniam … amo* (*amo* sans objet) ont la même forme d'arbre : un objet sous le premier verbe, un second verbe en `conj` sans objet.
2. **La valence du second verbe.** Dans l'arbre, *intulit*, *respuunt*, *fouet* n'ont pas d'objet. Un dictionnaire de valence ou un relevé de constructions tiré du corpus les compte comme intransitifs.
3. **Le choix d'interprétation.** Quand le partage est discutable (*accepit panem et benedixit* : bénit-il le pain ?), l'annotateur ne peut pas consigner sa décision.

Les deux traditions latines d'origine, le LDT et PROIEL, notaient le partage. La conversion vers UD l'a perdu, et aucun treebank UD latin ne remplit la couche enrichie (`DEPS`) qui permettrait de le rétablir. **Aucune langue ancienne n'applique ce mécanisme dans UD** : ni le latin, ni le grec ancien, ni le gotique, ni le vieux slave. Pourtant, les sources de PROIEL ont déjà les arêtes secondaires qui permettraient de remplir `DEPS` sans rien annoter de nouveau. Il en va de même pour le LDT, et pour l'AGDT en grec (§ 5.4).

## 2. Ce que disent les guides UD

- **Arbre de base.** Les gouverneurs et les dépendants d'une coordination sont tous rattachés au premier conjoint ([syntaxe enrichie](https://universaldependencies.org/u/overview/enhanced-syntax.html)). Un dépendant partagé est toujours lié au premier conjoint ([`conj`](https://universaldependencies.org/u/dep/conj.html), section *Shared Dependents and Effective Parents in Coordination*).
- **Couche enrichie.** La « propagation des dépendances sortantes » rattache un dépendant partagé à chacun des conjoints. Un dépendant propre au premier conjoint ne l'est pas. La même page précise que cette distinction ne peut pas être déduite automatiquement de l'arbre de base.
- **Ce qui est automatique.** Le chemin inverse l'est : le parent de la coordination peut être propagé à tous les conjoints sans ambiguïté (*Senatus populusque … decreuit* : *populus* est sujet de *decreuit*).

## 3. Phrases du corpus

Les phrases suivantes viennent du corpus d'adnotationes-latinae, tel qu'il est annoté aujourd'hui (lecture seule). La colonne « Arbre » donne le verbe auquel l'objet est rattaché.

| Phrase (sent_id) | Arbre | Ce qui se perd |
|---|---|---|
| *nec ideo populus Romanus his **bellum** indixit aut intulit* (phi0914.phi001.perseus-lat5:4297) | *bellum* → *indixit* | *intulit* paraît sans objet. Partage certain. |
| *aegri enim … **cibos** suos recusant et respuunt* (stoa0040.stoa034.opp-lat1:114) | *cibos* → *recusant* | *respuunt* paraît sans objet. |
| *sed nutrit et fouet **eam*** (stoa0040.stoa037a.opp-lat1:263) | *eam* → *nutrit* | L'objet suit *fouet*, il est rattaché par-dessus lui, et *fouet* paraît sans objet. UD_Latin-PROIEL fait l'inverse pour la même phrase de saint Paul (*eam* → *fovet*) : *nutrit* y paraît sans objet. |
| *itaque **illos** quos baptizant sanant a uulnere idolatriae …, sed grauius feriunt uulnere schismatis* (stoa0119.stoa003.opp-lat1:5932) | *illos* → *sanant* | Partage certain, mais *feriunt* paraît sans objet. |
| *Da **veniam** fassae; non patienter amo!* (phi0959.phi002.perseus-lat2:1640) | *veniam* → *Da* | Rien : *amo* est absolu. Mais l'arbre a la même forme que les lignes précédentes. |
| *accepit Iesus **panem** et benedixit ac fregit deditque discipulis suis* (stoa0040.stoa037.opp-lat1:2063) | *panem* → *accepit* | Partage certain pour *fregit* et *dedit*. Pour *benedixit*, c'est une question d'exégèse (bénir le pain, ou bénir Dieu, emploi absolu). L'arbre ne peut consigner aucune de ces lectures. |
| *ecce uirgo in utero accipiet et pariet **filium*** (stoa0104a.stoa014.opp-lat1:454) | *filium* → *pariet* | Si *filium* est aussi l'objet d'*accipiet* (concevoir un fils), la règle UD voulait *filium* → *accipiet*. Le rattachement au plus proche dit le contraire : objet propre au second verbe. |
| *ecce uirgo in utero habebit et pariet **filium*** (stoa0040.stoa037.opp-lat1:661) | *filium* → *pariet* | Même cas. |

Les cinq premières lignes montrent la perte simple : le second verbe perd son objet. Les deux dernières montrent une perte double. L'objet est rattaché au verbe le plus proche, contre CO-4, si bien que l'arbre affirme qu'il n'est pas partagé.

## 4. Mesures

### 4.1 Combien de cas indécidables dans le corpus

Le corpus d'adnotationes-latinae compte 730 089 phrases. On y trouve 196 961 couples formés d'un verbe qui a un objet et d'un verbe qui lui est coordonné (`conj`).

- Dans 119 082 couples, le second verbe a son propre complément (`obj`, `ccomp` ou `xcomp`). Il n'y a pas de doute.
- Dans les 77 879 autres, l'arbre ne dit pas si l'objet du premier verbe est partagé.
- Parmi ces derniers, environ 14 000 ont un second verbe ordinairement transitif (il a un objet dans plus de la moitié de ses occurrences du corpus). Ce sont les cas où le partage est le plus probable et où la perte est la plus grave.

### 4.2 Où l'objet placé après le second verbe est rattaché

CO-4 et la règle UD placent un objet partagé sous le premier conjoint, même quand il suit le second (*nutrit et fouet eam*). On compte ici les objets placés après le second verbe quand l'autre verbe n'a pas de complément.

| Corpus | Objet → 1er verbe | Objet → 2e verbe |
|---|---:|---:|
| CIRCSE | 14 | 192 |
| ITTB | 39 | 158 |
| LLCT | 124 | 25 |
| PROIEL | 17 | 506 |
| Perseus | 2 | 68 |
| UDante | 6 | 51 |
| adnotationes-latinae | 2 752 | 22 381 |
| adnotationes-latinae, 1er verbe transitif | 912 | 1 591 |

Une partie des rattachements au second verbe est juste, car le premier verbe est intransitif (*uenit et uidit urbem*). Mais la dernière ligne ne garde que les cas où le premier verbe est ordinairement transitif, c'est-à-dire ceux où le partage est probable. Même là, le second verbe l'emporte. La règle « au premier conjoint » n'est donc appliquée ni par les treebanks (sauf LLCT), ni par le corpus. Le rattachement au plus proche ajoute une seconde ambiguïté à la première : un objet sous le second verbe peut être propre à ce verbe, ou partagé et mal placé.

### 4.3 Ce que notaient les formats d'origine

- **PROIEL natif** (environ 225 000 mots). L'objet partagé est rattaché au conjoint le plus proche, et l'autre conjoint reçoit une arête secondaire (`slash`) vers lui. On compte 286 arêtes `obj` portées par un conjoint, dont 243 vers l'objet d'un conjoint frère. Elles se répartissent ainsi : objet placé avant les deux verbes et tenu par le premier, 123 cas ; objet placé entre les deux, tenu par le premier, 79 cas ; objet placé après les deux, tenu par le second, 23 cas. Les conjoints portent aussi 1 490 arêtes `sub` (sujet partagé) et 522 arêtes `adv`. La conversion UD supprime toutes ces arêtes ([PROIEL (UD)](../normes/proiel-ud.md)).
- **LDT** (79 670 mots). Le style de Prague rattache le dépendant partagé au nœud de la conjonction (`COORD`), et les dépendants propres à leur conjoint. Sur 1 885 coordinations de verbes, on relève 412 sujets partagés, 149 adverbiaux, 69 objets, 59 groupes prépositionnels et 186 subordonnants. La conversion UD de Perseus les remonte au premier conjoint, où ils se confondent avec ses dépendants propres.

## 5. État de l'art

### 5.1 Le latin

- **Guides du LDT et de l'IT-TB** (Bamman, Passarotti, Crane et Raynaud 2007). Ils reprennent la couche analytique de Prague : la conjonction est tête de la coordination, les conjoints portent le suffixe `_CO`, et un dépendant partagé est rattaché à la conjonction. Popel et al. (2013, tableau 1) classent le treebank latin parmi ceux qui marquent à la fois les conjoints et les dépendants partagés (code `m11`). C'est aussi le treebank qui en a la plus forte proportion parmi ceux qu'ils étudient : 0,41 dépendant partagé par coordination. *Apport* : la distinction a existé pour le latin, dans un format qui la rend explicite, et sa fréquence y est élevée.
- **PROIEL** (Haug et Jøhndal 2008). PROIEL encode le partage par les arêtes secondaires (`slash`), en plus de l'arbre. Le dépendant partagé va au conjoint le plus proche (§ 4.3). *Apport* : c'est l'équivalent de la propagation d'UD enrichi, faite à la main.
- **Conversions vers UD.** Aucun des six treebanks UD latins (CIRCSE, ITTB, LLCT, PROIEL, Perseus, UDante) ne remplit la colonne `DEPS` (vérifié sur la version en cache). La conversion de PROIEL supprime les arêtes secondaires. Celle du LDT remonte les dépendants partagés au premier conjoint. *Apport* : la perte n'est pas inhérente aux données latines. Elle a été introduite par la conversion.
- **Je n'ai trouvé aucune étude consacrée aux dépendants partagés dans les treebanks latins.** Les travaux sur l'harmonisation (Gamba et Zeman 2023) et sur EvaLatin évaluent l'arbre de base seulement.

### 5.2 Les autres langues

- **Popel, Mareček, Štěpánek, Zeman et Žabokrtský (2013)**, *Coordination Structures in Dependency Treebanks*, ACL. Typologie des représentations de la coordination dans 26 treebanks. Dans le style de Prague, le dépendant partagé se rattache à la conjonction, et un seul attribut suffit à le distinguer. Dans le style de Stanford ou de Moscou (celui d'UD), on ne peut pas le distinguer par la forme de l'arbre : il faut une étiquette de plus. Elle doit même indiquer quels conjoints partagent le dépendant, si les coordinations s'emboîtent (p. 520-521). *Apport* : c'est le fondement théorique du problème. La perte est structurelle, et le style de Prague l'évitait.
- **Nyblom, Kohonen, Haverinen, Salakoski et Ginter (2013)**, *Predicting Conjunct Propagation and Other Extended Stanford Dependencies*, DepLing. Le Turku Dependency Treebank (finnois) contient une seconde couche annotée à la main : propagation des conjoints, sujets externes, fonction des relatifs. Elle représente environ 9 % de toutes les dépendances. Un système mixte, à apprentissage et à règles, la prédit avec un F1 de 93,1. *Apport* : c'est la première langue où le partage est annoté à la main à grande échelle. La prédiction automatique est possible si l'on dispose de données d'entraînement annotées.
- **Schuster et Manning (2016)**, *Enhanced English Universal Dependencies*, LREC. Ils définissent la propagation des conjoints pour l'anglais. Pour les verbes coordonnés, leur convertisseur ne propage pas l'objet, car *she was reading or watching a movie* ne le partage pas, et aucun indice syntaxique ne départage les deux cas. Ils signalent aussi un piège sémantique : *Everybody sleeps or is awake* ne se laisse pas paraphraser par la propagation. *Apport* : même en anglais, la distinction ne se déduit pas des règles. C'est exactement le cas de *Da veniam … amo*.
- **Nivre, Marongiu, Ginter, Kanerva, Montemagni, Schuster et Simi (2018)**, *Enhancing Universal Dependency Treebanks: A Case Study*, UDW. Ils comparent trois systèmes qui ajoutent la couche enrichie en suédois et en italien.
    - Le système à règles ne propage que les arguments centraux. Sa précision est de 0,94 en suédois et de 0,89 en italien.
    - Le système appris propose tout dépendant du premier conjoint. Son rappel est de 0,97 en suédois et de 0,91 en italien.
    - L'erreur la plus fréquente est de croire partagé un dépendant placé à gauche du premier conjoint.

  *Apport* : une procédure semi-automatique est réaliste. Le latin, où l'objet précède souvent les deux verbes (§ 4.2, 49 092 cas dans le corpus), tombe pourtant dans le cas d'erreur le plus fréquent.
- **Droganova et Zeman (2019)**, *Towards Deep Universal Dependencies*, DepLing. Pour construire une couche « profonde » à partir d'UD, ils notent que tous les dépendants du premier conjoint ne sont pas partagés. Ils ajoutent que la distinction est disponible directement dans les treebanks convertis du style de Prague (arabe, tchèque, lituanien, slovaque, tamoul). *Apport* : là où la source la contient, on la convertit. C'est le cas du LDT et de PROIEL.
- **Bouma, Seddah et Zeman (2020)**, *Overview of the IWPT 2020 Shared Task on Parsing into Enhanced Universal Dependencies*. Les organisateurs ont complété eux-mêmes la couche enrichie de plusieurs treebanks. Ils ont renoncé pour les dépendants partagés, qu'on ne peut pas ajouter de manière fiable, « parfois difficile même pour un annotateur humain » (traduction libre). Les treebanks qui ont cette information l'ont donc reçue de leur source ou d'une annotation manuelle. *Apport* : il n'existe pas de solution automatique reconnue. Le latin n'y figure pas.
- **Gerdes et Kahane (2015)**, *Non-constituent coordination and other coordinative constructions as Dependency Graphs*, DepLing.
    - Ils reprennent l'analyse de Tesnière (ch. 143-145) : un dépendant partagé est gouverné par chacun des conjoints.
    - Une seule de ces dépendances est une dépendance pure, celle qui va au **conjoint le plus proche**, avec qui le dépendant forme une unité prosodique. Les autres sont des dépendances « héritées ».
    - Ils rejettent le rattachement à la conjonction (style de Prague), car la conjonction et le dépendant ne forment pas une unité.

  *Apport* : c'est une justification théorique du rattachement au plus proche, celui de PROIEL et, de fait, de la plupart des treebanks UD latins (§ 4.2). Elle s'accompagne toujours d'une marque d'héritage, qui manque en UD.
- **Kahane (1997)**, *Bubble trees and syntactic representations* ; **Shi et Lee (2021)**, *Transition-based Bubble Parsing*. La coordination y est une « bulle » qui contient les conjoints. Un dépendant partagé dépend de la bulle, un dépendant propre de son conjoint. *Apport* : la distinction est rendue par la structure, sans arête de plus. Mais c'est un autre formalisme que celui d'UD.

### 5.3 Les équivalents de CO-9 dans d'autres langues

CO-9 garde l'arbre de base et note le partage dans la couche enrichie. C'est exactement ce que font les treebanks UD qui ont une colonne `DEPS` avec les dépendants partagés (« S » dans le tableau 1 de Bouma, Seddah et Zeman 2020). Dans UD 2.5, 24 treebanks seulement avaient une couche enrichie. Parmi eux, ceux qui notent les dépendants partagés sont les suivants. La colonne « Origine » dit d'où vient l'information.

| Treebank | Origine du partage |
|---|---|
| Tchèque PDT, CAC, FicTree ; arabe PADT ; lituanien ALKSNIS ; slovaque SNK ; tamoul TTB | Repris de la source en style de Prague, où le dépendant partagé dépend de la conjonction (Droganova et Zeman 2019). C'est le cas du LDT latin. |
| Finnois TDT | Seconde couche annotée à la main, environ 9 % des dépendances (Nyblom et al. 2013). C'est l'équivalent le plus proche de CO-9 : arbre de base et partage annoté séparément. |
| Suédois Talbanken, PUD ; italien ISDT | Ajouté par des systèmes automatiques, puis validé à la main (Nivre et al. 2018). C'est le modèle de la mise en œuvre proposée ici : proposition automatique, puis décision de l'annotateur. |
| Néerlandais Alpino, LassySmall | Converti de l'annotation d'origine d'Alpino, plus riche que l'arbre UD (Bouma 2018, cité par Droganova et Zeman 2019). |
| Polonais LFG | Converti d'un treebank LFG (Patejuk et Przepiórkowski 2018, cités par Droganova et Zeman 2019). |
| Anglais EWT, PUD | Couche enrichie de Schuster et Manning (2016). Leur convertisseur ne propage pas l'objet de verbes coordonnés : l'origine des objets partagés de la version publiée n'est pas documentée dans les sources lues. |
| Bulgare BTB, estonien EDT, français Sequoia et FQB, letton LVTB, polonais PDB et PUD, ukrainien IU | Origine non vérifiée ici. |

Les treebanks de langues anciennes n'en font pas partie : voir le § 5.4.

Deux treebanks montrent qu'on peut annoter le partage sans réécrire l'arbre : le finnois TDT, entièrement à la main, et le suédois et l'italien, par proposition automatique et validation. Les deux treebanks d'origine latins (LDT, PROIEL) montrent que l'information peut être récupérée sans nouvelle annotation.

### 5.4 Les langues anciennes : une information disponible, non convertie

**Aucun treebank UD de langue ancienne ne note les dépendants partagés.** La colonne `DEPS` est vide dans tous les fichiers vérifiés sur la branche `master` des dépôts UD (décembre 2026). C'est le cas pour :

- le latin : CIRCSE, ITTB, LLCT, PROIEL, Perseus, UDante ;
- le grec ancien : PROIEL, Perseus, PTNK ;
- le gotique et le vieux slave : PROIEL ;
- le vieux russe : TOROT.

**Or les sources de la plupart de ces treebanks contiennent déjà l'information.** Pour remplir `DEPS`, il suffirait de la convertir, sans rien annoter de nouveau.

| Treebank UD | Source | Comment la source note le partage | Ce qu'il faudrait faire |
|---|---|---|---|
| Latin PROIEL, grec ancien PROIEL, gotique PROIEL, vieux slave PROIEL, vieux russe TOROT | Format PROIEL (XML), même schéma pour toutes ces langues | Le dépendant partagé dépend d'un conjoint, et l'autre conjoint a une arête secondaire (`slash`) vers lui, avec sa relation. En latin : 286 arêtes `obj`, 1 490 `sub`, 522 `adv` sur des conjoints (§ 4.3). | Convertir chaque arête secondaire entre conjoints en relation de `DEPS`. |
| Latin Perseus | LDT (Perseus), style de Prague | Le dépendant partagé dépend de la conjonction (`COORD`), les conjoints portent `_CO`. En latin : 412 sujets, 69 objets, 149 adverbiaux partagés sur 1 885 coordinations de verbes (§ 4.3). | Relier chaque dépendant de la conjonction à tous ses conjoints dans `DEPS`. |
| Grec ancien Perseus | AGDT (Perseus), même schéma que le LDT | Même encodage, par le nœud de la conjonction. Non compté ici. | Même conversion que pour le LDT. |
| Latin ITTB | IT-TB, style de Prague (guides communs avec le LDT) | Même encodage dans la source d'origine. Non vérifié ici. | Même conversion, si la source est accessible. |
| Latin CIRCSE, LLCT, UDante ; grec ancien PTNK | Annotés directement en UD, ou source non vérifiée | Pas d'information à reprendre. | Annotation nouvelle, selon CO-9. |

Pour le latin, cela vaut pour quatre des six treebanks UD : PROIEL et Perseus (vérifié sur les données d'origine), ITTB (à vérifier), et pas CIRCSE, LLCT ni UDante. Les autres langues citées au § 5.3 (tchèque, arabe, slovaque, lituanien, tamoul) ont fait cette conversion à partir d'une source en style de Prague (Droganova et Zeman 2019). Les langues anciennes ne l'ont jamais faite, alors que leurs sources s'y prêtent tout autant.

**Conséquence pour la norme.** Pour PROIEL et le LDT, CO-9 peut s'appliquer sans annotation : la conversion rétablit l'information que les annotateurs d'origine avaient déjà notée. Seuls les corpus annotés directement en UD, dont adnotationes-latinae, demandent une annotation nouvelle.

### 5.5 Ce qui en ressort

1. Tout le monde s'accorde : l'arbre UD de base perd l'information, et elle ne se déduit pas automatiquement.
2. Les sources latines (LDT, PROIEL) notaient le partage, et la conversion vers UD l'a perdu. Il en va de même pour le grec ancien, le gotique, le vieux slave et le vieux russe (§ 5.4).
3. Trois solutions existent :
    - la structure, avec la conjonction en tête (Prague) ou des bulles ;
    - une arête de plus, par les arêtes secondaires de PROIEL ou la couche enrichie d'UD ;
    - une étiquette de plus (Popel et al.).

   Dans le cadre UD, seule la couche enrichie (`DEPS`) est standard.
4. Là où la distinction existe, elle vient d'une annotation manuelle ou d'une source en style de Prague. Les systèmes automatiques atteignent environ 0,9 de précision sur les arguments centraux.
5. Le rattachement du dépendant partagé hésite entre le premier conjoint (règle UD) et le plus proche (PROIEL, Gerdes et Kahane, pratique réelle des treebanks UD latins).

## 6. La règle adoptée

La norme garde l'arbre de base d'UD et note le partage dans la couche enrichie. L'énoncé est celui de [CO-9](coordinatio.md#regle), et [CO-4](coordinatio.md#regle) précise que le dépendant partagé va au premier conjoint quelle que soit sa place (*nutrit et fouet eam* : *eam* → *nutrit*).

**Mise en œuvre.** Pour le modèle qui annote le corpus, le plus simple est une valeur `commun:ID,ID` dans la colonne NOTE, posée sur l'argument partagé, avec la liste des autres conjoints qui le partagent. Exemple : `commun:13` sur *bellum* si *intulit* est le mot 13. Un script la convertit ensuite en `DEPS`. Pour le LDT et PROIEL, la propagation peut être reprise des données d'origine (§ 4.3) au lieu d'être refaite. C'est aussi vrai pour le grec ancien, le gotique, le vieux slave et le vieux russe (§ 5.4).

**Pourquoi pas le rattachement au plus proche.** Il est plus naturel (Gerdes et Kahane), et c'est la pratique majoritaire. Mais il contredit la règle UD, il ferait diverger le corpus de CIRCSE en principe, et il ne lève pas l'ambiguïté : sans marque d'héritage, un objet sous le second verbe resterait ambigu. Le partage doit être marqué de toute façon, et la règle UD est univoque. On la garde donc pour l'arbre.

**Pourquoi seulement les arguments centraux.** Les circonstants placés devant le premier conjoint sont la première source d'erreur des systèmes de propagation (Nivre et al. 2018). Leur portée (*tum uenit et uidit*) relève souvent de l'interprétation, et la couche enrichie d'UD ne l'exige pas.

## Références

- Bamman, D., Passarotti, M., Crane, G. et Raynaud, S. (2007). *Guidelines for the Syntactic Annotation of Latin Treebanks*, v. 1.3.
- Bouma, G., Seddah, D. et Zeman, D. (2020). Overview of the IWPT 2020 Shared Task on Parsing into Enhanced Universal Dependencies. *IWPT 2020*, p. 151-161. <https://aclanthology.org/2020.iwpt-1.16>
- Droganova, K. et Zeman, D. (2019). Towards Deep Universal Dependencies. *DepLing 2019*. <https://aclanthology.org/W19-7717>
- Gerdes, K. et Kahane, S. (2015). Non-constituent coordination and other coordinative constructions as Dependency Graphs. *DepLing 2015*, p. 101-110. <https://aclanthology.org/W15-2113>
- Bouma, G. (2018). Comparing two methods for adding Enhanced Dependencies to UD treebanks. *TLT 17* (cité d'après Droganova et Zeman 2019, non lu).
- Haug, D. et Jøhndal, M. (2008). Creating a Parallel Treebank of the Old Indo-European Bible Translations. *LaTeCH 2008*.
- Kahane, S. (1997). Bubble trees and syntactic representations. *MOL 5*.
- Nivre, J., Marongiu, P., Ginter, F., Kanerva, J., Montemagni, S., Schuster, S. et Simi, M. (2018). Enhancing Universal Dependency Treebanks: A Case Study. *UDW 2018*, p. 102-107. <https://aclanthology.org/W18-6012>
- Nyblom, J., Kohonen, S., Haverinen, K., Salakoski, T. et Ginter, F. (2013). Predicting Conjunct Propagation and Other Extended Stanford Dependencies. *DepLing 2013*, p. 252-261. <https://aclanthology.org/W13-3728>
- Patejuk, A. et Przepiórkowski, A. (2018). From Lexical Functional Grammar to Enhanced Universal Dependencies. *UDW 2018* (cité d'après Droganova et Zeman 2019, non lu).
- Popel, M., Mareček, D., Štěpánek, J., Zeman, D. et Žabokrtský, Z. (2013). Coordination Structures in Dependency Treebanks. *ACL 2013*, p. 517-527. <https://aclanthology.org/P13-1051>
- Schuster, S. et Manning, C. D. (2016). Enhanced English Universal Dependencies: An Improved Representation for Natural Language Understanding Tasks. *LREC 2016*. <https://aclanthology.org/L16-1376>
- Shi, T. et Lee, L. (2021). Transition-based Bubble Parsing: Improvements on Coordination Structure Prediction. *ACL 2021*. <https://arxiv.org/abs/2107.06905>
- Tesnière, L. (1959). *Éléments de syntaxe structurale*, ch. 143-145.
- Universal Dependencies, [conj](https://universaldependencies.org/u/dep/conj.html) et [Enhanced Dependencies](https://universaldependencies.org/u/overview/enhanced-syntax.html).
