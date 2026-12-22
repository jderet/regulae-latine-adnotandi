# Norme de lemmatisation

Cette section fixe le lemme de chaque mot d'un texte latin, de façon univoque : deux annotateurs qui appliquent la norme au même mot, dans le même sens, donnent le même lemme et le même identifiant (LX-9).

Elle repose sur trois choses :

1. **un lexique clos** : le Vocabularium d'adnotationes-latinae (73 031 entrées tirées du Lewis & Short, du Gaffiot et du Georges, chacune avec un identifiant stable) ;
2. **des listes fermées** pour les classes où les treebanks divergent (pronoms, degrés, doublets, nombres) ;
3. **une procédure ordonnée** pour les homographes et les mots hors lexique.

## Plan

| Chapitre | Règles | Contenu |
|---|---|---|
| [État de l'art](status-quaestionis.md) | — | directives UD, traditions, mesure des désaccords dans UD 2.18 |
| [Principes et procédure](principia.md) | LX-1 à LX-9 | référence, priorité, graphie, recherche, choix, hors lexique |
| [Verbes](verba.md) | LV-1 à LV-11 | forme de citation, *sum*, irréguliers, formes non finies, homonymes |
| [Noms communs](substantiua.md) | LS-1 à LS-10 | *pluralia tantum*, peuples, substantivation, noms grecs |
| [Adjectifs et participes](adiectiua.md) | LJ-1 à LJ-8 | degrés, participes lexicalisés |
| [Pronoms et déterminants](pronomina.md) | LP-1 à LP-8 | personnels, réfléchi, relatifs, interrogatifs, indéfinis |
| [Adverbes](aduerbia.md) | LA-1 à LA-7 | dérivés, cas figés, degrés |
| [Mots invariables](inuariabilia.md) | LI-1 à LI-6 | doublets, homonymes, connecteurs, interjections |
| [Nombres](numeralia.md) | LN-1 à LN-7 | cardinaux, ordinaux, chiffres |
| [Noms propres](propria.md) | LR-1 à LR-7 | casse, déclinaison, noms bibliques, noms absents |
| [Graphie](graphia.md) | LG-1 à LG-10 | équivalences graphiques, latin médiéval |
| [Segmentation](segmentatio.md) | SEG-1 à SEG-8 | enclitiques, prodélision, soudures, tmèse, mots collés par erreur |
| [Homonymes](homonyma.md) | LH-1 à LH-6 | catégorie, flexion, sens |
| [Hors lexique](extra.md) | LE-1 à LE-8 | grec, abréviations, latin tardif, Du Cange |
| [Lemmes traités dans l'article d'un autre](subordinata.md) | LD-1 à LD-9 | sous-lemmes des dictionnaires : adverbes, participes, substantivés, dérivés de noms propres |
| [Désaccords entre treebanks](dissensus.md) | — | 726 formes tranchées |
| [Correspondance avec LiLa](lila.md) | — | entrées du Vocabularium et nœuds de la *Lemma Bank* (table générée) |
| [Lexique de référence](lexicon/index.md) | — | lemmes des treebanks, graphies, homonymes (tables générées) |

## Rapport avec les fiches

La fiche [Lemmes et traits](../phaenomena/lemmata.md) résume les règles LEM-1 à LEM-6 ; la présente section les détaille. Elles disent la même chose ; en cas d'écart, la règle la plus spécifique l'emporte ([GEN-1](../phaenomena/principia.md#regle)), c'est-à-dire celle de cette section.

## Régénérer les tables

```bash
.venv/bin/python scripts/lemmatisatio.py ../adnotationes-latinae/scripts/annotation
```

Le script lit `lemmes.tsv`, `vedettes.tsv` et `renvois.tsv` d'adnotationes-latinae, la base du Du Cange (`~/Documents/dictionnaires/`, ou la variable `DUCANGE`), et les treebanks de `.cache/ud`, ainsi que la *Lemma Bank* de LiLa et la correspondance Lewis & Short → LiLa du CIRCSE dans `.cache/lila` (`scripts/telecharger.sh`).

## Décisions du 11/12/2026

Points que les décisions d'adnotationes-latinae ne tranchaient pas, arrêtés pour cette norme :

1. **Degrés des adverbes** : liste fermée étendue (LA-4), validée par Jules Deret.
2. **Pronom ou déterminant** : un mot, un lemme (LP-5). L'interrogatif et l'indéfini sont *quis*, *aliquis* et le relatif *qui*, qu'ils soient employés seuls ou avec un nom (*quis homo?*, *qui vir?* ⇒ *quis* ; *aliqua res* ⇒ *aliquis*). Le choix du 11 décembre (*aliqui* et *qui* avec un nom, selon l'usage majoritaire des treebanks) a été remplacé le 12 décembre 2026, à la demande de Jules Deret, pour suivre Pinkster (I, § 3.8 ; § 11.28 ; § 11.160) et le LASLA.
3. **Du Cange** : consulté pour les mots absents du Vocabularium (LE-7), à la demande de Jules Deret ; il atteste le mot (`DuCange=`) sans changer la forme de citation.
4. **Homonymes indécidables** : plus bas numéro du Vocabularium, avec `Doute=homonyme` (LH-6).
5. ***nos*, *vos*** : lemmes distincts de *ego* et *tu* (LP-2), tranché selon l'état de l'art : cinq treebanks sur six et le Vocabularium, contre UDante seul. Le Lewis & Short a un article *nos*, mais traite *vos* dans l'article *tu* (« v. tu »). *vos* est un lemme par LD-1, comme tout mot défini dans l'article d'un autre.
6. **Peuples** : singulier de la liste `renvois.tsv` (LS-4), tranché selon l'état de l'art : usage de CIRCSE et de LLCT, et décision 67 d'adnotationes-latinae, contre PROIEL seul.
7. **Mots définis dans l'article d'un autre** : lemmes à part entière s'ils sont un autre mot que celui de l'article, formes de ce mot sinon (LD-1 à LD-9). La question a été instruite par l'état de l'art et des mesures sur le Vocabularium et les treebanks ([chapitre](subordinata.md)). Six défauts du générateur ont été corrigés, et une procédure a été fixée en chemin :
    - un adverbe que le treebank rattache à son adjectif reçoit son propre lemme (LA-2, 295 mots) ;
    - entre homonymes, le genre du mot passe avant le numéro (LH-3 : *generis* ⇒ *genus* « race », et non « genou ») ;
    - un superlatif que le Vocabularium donne en lemme est rattaché à son positif (LJ-3 : *novissimus* ⇒ *novus*) ;
    - un adverbe que le Vocabularium fond dans un nom garde sa forme (LD-9 : *occulte*, et non *occultum*) ;
    - un adverbe publié au superlatif est cité au positif (LD-9 : *multum*, et non *plurimum*) ;
    - un nom ou un déterminant n'est jamais lemmatisé sous un adverbe (LD-9 : *multum* « beaucoup de choses », `DET` ⇒ *multus*) ;
    - le participe se tranche sans jugement de sens : sept tests formels, puis une liste fermée de 617 participes-adjectifs tirée de l'usage du LASLA (LD-4).
