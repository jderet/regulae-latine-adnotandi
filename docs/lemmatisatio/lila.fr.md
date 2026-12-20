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
4. **Lewis & Short.** S'il en reste encore plusieurs, l'article du Lewis & Short qui porte la vedette de l'entrée décide, par la correspondance du CIRCSE. Elle ne sert qu'à choisir parmi les candidats ; ses erreurs ne peuvent donc pas entrer dans la table. Un article qui traite le mot sous une autre vedette (*cuprum* dans *Cyprus*) n'est pas utilisé. Le CIRCSE relie parfois un même article à plusieurs lemmes : le Lewis & Short n'a qu'un article *tempus* pour « temps » et « tempe », relié aux deux nœuds. L'article ne décide alors que si un seul de ces lemmes est candidat.
5. **Base.** Pour les homonymes que rien de ce qui précède ne départage, la norme indique la famille de mots de chaque entrée : la base LiLa (`lila:hasBase`). On garde le seul candidat de cette base. *tempus* « temps » appartient à la famille de *tempero* et *temporarius* (base 1028), *tempus* « tempe » à celle d'un *temporalis* « des tempes » (base 3243). De même, *attingo* « toucher » appartient à la famille de *contactus*, et non à celle de *tingo* « teindre ». Le choix se fait à la main, dans la table `LILA_BASES` du script, en lisant les familles. On n'y inscrit que les cas sûrs ; quand la glose ne désigne clairement aucune famille (*cucullus*, *murra*, *patena*), l'entrée reste ambiguë. Le choix n'est pas automatisé : comparer les gloses de l'entrée à celles de la famille donne de faux appariements (*tempus* « tempe » y rejoint la famille de « temps » par *detemporo*). La page générée cite chaque famille pour qu'on puisse vérifier.
6. **Élimination.** Dans un groupe d'homonymes de même graphie et de même catégorie, si une seule entrée reste ambiguë et qu'un seul de ses candidats n'est pris par aucune autre entrée, elle le reçoit. Ces cas sont à relire.

Une entrée sans lemme de même catégorie, mais avec un hypolemme, reçoit cet hypolemme. C'est le cas que règle LD-8. La pondération attribue à chaque entrée les mots du LASLA qui ont son lemme et sa catégorie, partagés à égalité entre homographes.

## Résultats

--8<-- "lemmatisatio-lila.fr.md"

## Lecture

- **Les absences ne touchent pas l'usage.** Les entrées sans nœud LiLa sont des hapax, des toponymes rares ou des graphies douteuses du Gaffiot et du Georges. Elles pèsent 0,0 % des mots du LASLA. Les règles des mots hors lexique (LX-8, LE) restent nécessaires, mais pour très peu de mots.
- **L'identité d'un lemme dépend parfois de la catégorie du mot.** Une entrée de deux catégories (*super*, *adversus*, *secundum*, `ADV` et `ADP`) a deux nœuds dans LiLa. `LiLa=` se calcule donc pour le mot du texte, d'après son UPOS (PRE-4), et non une fois pour toutes pour l'entrée.
- **LiLa réunit des variantes que le Vocabularium sépare.** Plusieurs entrées tombent sur le même nœud : des variantes de graphie (*quadripartitus* / *quadripertitus*) et des doublons du Vocabularium. Si `LiLa=` devient l'identifiant, ces entrées fusionnent.
- **Le Lewis & Short ne départage pas tous les homonymes.** Son article *tempus* est relié aux deux nœuds *tempus*. Seule la base de LiLa les distingue : la famille de *tempus* « temps » contient *tempero* et *temporarius*. C'est le rôle de l'étape 5, qui reste manuelle.
- **Les écarts de catégorie sont des conventions.** Les noms d'habitants sont `PROPN` dans la norme (LD-6) et des adjectifs dans LiLa (*Oricini*, *Tricastini*). Les ethniques et les démonstratifs n'empêchent pas la liaison, puisque la catégorie de LiLa est celle du lemme, et celle de la norme celle du mot.

## Régénérer

```bash
sh scripts/telecharger.sh
```

```bash
.venv/bin/python scripts/lemmatisatio.py ../adnotationes-latinae/scripts/annotation
```
