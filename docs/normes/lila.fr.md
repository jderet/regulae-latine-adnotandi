# LiLa : Linking Latin

| | |
|---|---|
| Producteur | projet ERC *LiLa: Linking Latin* (n° 769994), CIRCSE, Università Cattolica del Sacro Cuore, Milan (M. Passarotti) |
| Contenu | une base de connaissances en données liées (RDF) qui relie corpus, treebanks et lexiques latins par leurs lemmes |
| Pièce centrale | la *Lemma Bank* : un inventaire de lemmes, chacun avec sa catégorie, sa classe flexionnelle et ses graphies |
| Licence | Lemma Bank : CC BY-SA 4.0 |
| Site | <https://lila-erc.eu> ; données : <https://github.com/CIRCSE/LiLa_Lemma-Bank> |

## Principes

- **Un lemme, plusieurs graphies** : chaque lemme de la *Lemma Bank* a une forme canonique et des représentations écrites alternatives (*tempto* / *tento*). Une ressource se relie à LiLa par l'identifiant du lemme, quelle que soit sa propre graphie.
- **Catégorie et classe flexionnelle** : la classe (`n3` : 3e déclinaison, `v2` : 2e conjugaison) est celle que [CIRCSE](circse.md) donne en MISC (`LiLaflcat`) et que les treebanks UD milanais rendent par le trait `InflClass` (`IndEurX`, `LatE`…).
- **Homonymes** : chaque homonyme a son propre identifiant. Souvent, la catégorie ou la flexion suffit à les distinguer : *appello* de la 1re conjugaison (`lemma/89580`) et de la 3e (`lemma/89581`). Mais deux homonymes peuvent avoir la même catégorie, le même genre et la même flexion : *ius* « droit » (`lemma/109252`) et *ius* « sauce » (`lemma/109285`) sont deux neutres `n3n`. Rien dans leur description ne dit alors lequel est lequel. Il faut passer par une ressource reliée : ici, le Lewis & Short, dont chacun des deux articles pointe vers son propre nœud. Ce recours n'existe pas toujours. Le Lewis & Short traite *tempus* « temps » et *tempus* « tempe » dans un seul article, qu'il relie aux deux nœuds (`lemma/127522` et `lemma/127796`). Il reste alors la base, c'est-à-dire la famille de mots : celle de *tempus* « temps » contient *tempero* et *temporarius*.
- Les treebanks [ITTB](ittb.md), [UDante](udante.md) et [CIRCSE](circse.md), le corpus du [LASLA](lasla.md) et plusieurs dictionnaires (dont le Lewis & Short) sont reliés à LiLa.
