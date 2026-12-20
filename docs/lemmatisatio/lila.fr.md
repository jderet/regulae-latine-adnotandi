# Correspondance avec LiLa

Cette page mesure dans quelle mesure chaque entrée du Vocabularium trouve un nœud dans la *Lemma Bank* de [LiLa](../normes/lila.md). C'est de ce nœud que vient la valeur de `LiLa=` en MISC ([LEM-1](../phaenomena/lemmata.md#regle), [LD-8](subordinata.md#4-regles)). Elle ne fixe aucune règle : elle dit ce que coûterait de prendre LiLa comme identifiant des lemmes, et ce qui reste à trancher.

## Sources

| Source | Version | Licence |
|---|---|---|
| Vocabularium d'adnotationes-latinae | celle de `lemmes.tsv` et `vedettes.tsv` | — |
| *Lemma Bank* de LiLa (dump SQL) | CIRCSE/LiLa_Lemma-Bank, commit `1a1ee92` (20/10/2026) | CC BY-SA 4.0 |
| Correspondance Lewis & Short → LiLa | CIRCSE/LewisShort, commit `04b4c99` (12/06/2023) | CC BY-NC-SA 4.0 |
| Corpus du LASLA relié à LiLa (pondération) | Zenodo 8370759, v1.0.1 | CC BY-NC-SA 4.0 |

La table complète, une ligne par entrée, est écrite dans `.cache/lila/vocabularium-lila.tsv`. Elle n'est pas versionnée : elle dérive de la correspondance du CIRCSE, dont la licence interdit l'usage commercial. Le script la recalcule à partir des sources.

## Méthode

Seules les entrées de type `lemme` sont appariées. Les locutions n'ont pas d'équivalent dans la *Lemma Bank*, qui ne contient pas d'expressions de plusieurs mots.

1. **Graphie.** La vedette de l'entrée est comparée à toutes les représentations écrites des lemmes et des hypolemmes de LiLa, sur la clé de LX-4 (sans quantités, minuscules, *u* et *i* seulement).
2. **Catégorie.** On garde les nœuds de même UPOS. Le Vocabularium n'ayant ni `DET` ni `PART`, un `ADJ` ou un `PRON` accepte un `DET` de LiLa, et un `ADV` accepte un `PART`.
3. **Flexion.** S'il reste plusieurs lemmes, on garde celui dont la flexion est celle de l'entrée : déclinaison et genre du nom, classe de l'adjectif, conjugaison du verbe.
4. **Deux catégories.** Une entrée `ADV` et `ADP` (*super*, *adversus*, *secundum*) reçoit un nœud pour chaque catégorie. `LiLa=` prend celui de l'UPOS du mot (PRE-4).
5. **Choix de la norme.** Pour les homonymes que la flexion ne départage pas, la norme indique la famille de mots de chaque entrée : la base LiLa (`lila:hasBase`). On garde le seul candidat de cette base. *tempus* « temps » appartient à la famille de *tempero* et *temporarius* (base 1028), *tempus* « tempe » à celle d'un *temporalis* « des tempes » (base 3243). De même, *attingo* « toucher » appartient à la famille de *contactus*, et non à celle de *tingo* « teindre ». Le choix se fait à la main, dans la table `LILA_BASES` du script, en lisant les familles. On n'y inscrit que les cas sûrs ; quand la glose ne désigne clairement aucune famille (*cucullus*, *murra*, *patena*), l'entrée reste ambiguë. Le choix n'est pas automatisé : comparer les gloses de l'entrée à celles de la famille donne de faux appariements (*tempus* « tempe » y rejoint la famille de « temps » par *detemporo*). Quand la famille ne suffit pas, le nœud est inscrit directement (`LILA_NOEUDS`) : *oppugno* « attaquer » d'après l'usage du LASLA, *quisque*, que le CIRCSE relie au nœud de *quis*. Ce choix passe avant le Lewis & Short, parce qu'il corrige aussi ses erreurs (étape suivante). La page générée cite chaque famille pour qu'on puisse vérifier.
6. **Lewis & Short.** S'il reste plusieurs candidats, l'article du Lewis & Short qui porte la vedette de l'entrée décide, par la correspondance du CIRCSE. Elle ne sert qu'à choisir parmi les candidats ; un lien vers un mot sans rapport ne peut donc pas entrer dans la table. Un article qui traite le mot sous une autre vedette (*cuprum* dans *Cyprus*) n'est pas utilisé. Le CIRCSE relie parfois un même article à plusieurs lemmes : le Lewis & Short n'a qu'un article *tempus* pour « temps » et « tempe », relié aux deux nœuds. L'article ne décide alors que si un seul de ces lemmes est candidat. Le lien peut aussi viser le mauvais homonyme : la relecture des éliminations a trouvé *frons* « front » relié au nœud de la famille de *frondeo*, *dolium* « jarre » à celui de *doleo*, *feralis* « funèbre » à celui de *ferus*, *canna* « roseau » à celui de *canale*. La base de l'étape 5 les corrige.
7. **Élimination.** Dans un groupe d'homonymes de même graphie et de même catégorie, si une seule entrée reste ambiguë et qu'un seul de ses candidats n'est pris par aucune autre entrée, elle le reçoit. Les 99 cas ont été relus d'après la famille du nœud reçu.
8. **Usage du LASLA.** Si une seule entrée d'un groupe reste ambiguë, elle reçoit le seul de ses candidats que le corpus du LASLA relie à un lemme de même graphie, pourvu qu'aucune autre entrée ne l'ait déjà. Ce sont surtout des nœuds en double dans LiLa (*verisimilis*, *Mutinensis*, *Titan*) : le LASLA n'en emploie qu'un. La condition écarte *scena* « hache des pontifes », que le LASLA aurait envoyé au nœud de *scaena* « scène ». L'élimination est refaite après cette étape.

Une entrée sans lemme de même catégorie, mais avec un hypolemme, reçoit cet hypolemme. C'est le cas que règle LD-8. La pondération attribue à chaque entrée les mots du LASLA qui ont son lemme et sa catégorie, partagés à égalité entre homographes.

## Résultats

--8<-- "lemmatisatio-lila.fr.md"

## Lecture

- **Les absences ne touchent pas l'usage.** Les entrées sans nœud LiLa sont des hapax, des toponymes rares ou des graphies douteuses du Gaffiot et du Georges. Elles pèsent 0,0 % des mots du LASLA. Les règles des mots hors lexique (LX-8, LE) restent nécessaires, mais pour très peu de mots.
- **L'identité d'un lemme dépend parfois de la catégorie du mot.** Une entrée de deux catégories (*super*, *adversus*, *secundum*, `ADV` et `ADP`) a deux nœuds dans LiLa. `LiLa=` se calcule donc pour le mot du texte, d'après son UPOS (PRE-4), et non une fois pour toutes pour l'entrée.
- **Les graphies d'un même mot ont été fondues au Vocabularium.** 1 257 nœuds de LiLa étaient pris par plusieurs entrées. Quand c'était le même mot, les entrées ont été fondues : graphies (*quadripartitus* / *quadripertitus*, *adgarrio* / *aggarrio*), formes anciennes (*duonus* → *bonus*), formes grecques (*grammatice* → *grammatica*), doublons. S'y ajoutent 15 graphies classées dans une autre catégorie (*arrhabo* → *arrabo*, *endo* → *in*) et 45 formes fléchies prises pour des lemmes (*decultarunt* → *deculto*), qui n'avaient pas de nœud à elles. En tout, 563 entrées (décision 119 d'adnotationes-latinae).
- **LiLa confond des homonymes que le Vocabularium distingue.** Restent 771 nœuds pris par plusieurs entrées : *aboleo* « détruire » et « exhaler », *Aegyptus* le pays et le roi, *imminutus* « diminué » et « non diminué », *Augustus* et *augustus*. Ces entrées ne sont pas le même mot et restent séparées. Pour elles, `LiLa=` ne distingue pas ce que `Lemme=` distingue ; la liste est dans la page générée (« Homonymes que LiLa confond »).
- **Le Lewis & Short ne départage pas tous les homonymes, et le CIRCSE se trompe parfois.** Son article *tempus* est relié aux deux nœuds *tempus* ; seule la base de LiLa les distingue. Quatre paires d'homonymes étaient reliées à l'envers (étape 6). C'est le rôle de l'étape 5, qui reste manuelle.
- **Les écarts de catégorie sont des conventions.** Les noms d'habitants sont `PROPN` dans la norme (LD-6) et des adjectifs dans LiLa (*Oricini*, *Tricastini*). Les ethniques et les démonstratifs n'empêchent pas la liaison, puisque la catégorie de LiLa est celle du lemme, et celle de la norme celle du mot.

## Accord avec la chaîne d'annotation

adnotationes-latinae écrit déjà `LiLa=` dans ses éditions, par sa propre méthode : le CIRCSE d'abord, puis la graphie, la catégorie, le genre et la conjugaison. On a comparé les deux sur les 13,8 millions de mots exportés au 20/12/2026, en suivant le `Lemme=` de chaque mot.

| Mots | Part |
|---|---:|
| même nœud | 87,3 % |
| UPOS du mot différente de celle de l'entrée (*ut* `ADV`, *inter* `ADV`) : la chaîne choisit d'après le mot | 7,0 % |
| hypolemme dans la table (LD-8), rien ou un lemme dans la chaîne | 2,8 % |
| nœud dans la chaîne seulement | 2,0 % |
| nœuds différents | 0,4 % |
| nœud dans la table seulement | 0,3 % |
| aucun nœud | 0,2 % |

Là où les deux donnent un lemme, ils s'accordent à 99,5 %. Les 55 000 mots en désaccord sont de deux sortes :

- **la chaîne se trompe** : *incido* « tomber » relié au nœud de *caedo* (2 263 mots), *frons*, *dolium*, *feralis* et *canna* reliés à l'autre homonyme, *respublica* relié à *res* ;
- **LiLa range le mot sous un autre lemme** et la chaîne le suit : *pessimus* et *pejor* sous *malus*, *vires* sous *vis*, *unusquisque* sous *unus*, *quidni* sous *quis*. La table, qui part de l'entrée, garde le nœud propre au mot quand il existe.

La chaîne devrait donc prendre le nœud de la table quand l'UPOS du mot est celle de l'entrée, et garder sa méthode sinon.

## Régénérer

```bash
sh scripts/telecharger.sh
```

```bash
.venv/bin/python scripts/lemmatisatio.py ../adnotationes-latinae/scripts/annotation
```
