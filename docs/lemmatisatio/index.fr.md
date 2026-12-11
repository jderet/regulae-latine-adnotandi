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
| [Segmentation](segmentatio.md) | LT-1 à LT-7 | enclitiques, prodélision, soudures, tmèse |
| [Homonymes](homonyma.md) | LH-1 à LH-6 | catégorie, flexion, sens |
| [Hors lexique](extra.md) | LE-1 à LE-8 | grec, abréviations, latin tardif, Du Cange |
| [Désaccords entre treebanks](dissensus.md) | — | 726 formes tranchées |
| [Lexique de référence](lexicon/index.md) | — | lemmes des treebanks, graphies, homonymes (tables générées) |

## Rapport avec les fiches

La fiche [Lemmes et traits](../phaenomena/lemmata.md) résume les règles LEM-1 à LEM-6 ; la présente section les détaille. Elles disent la même chose ; en cas d'écart, la règle la plus spécifique l'emporte ([GEN-1](../phaenomena/principia.md#regle)), c'est-à-dire celle de cette section.

## Régénérer les tables

```bash
.venv/bin/python scripts/lemmatisatio.py ../adnotationes-latinae/scripts/annotation
```

Le script lit `lemmes.tsv`, `vedettes.tsv` et `renvois.tsv` d'adnotationes-latinae, la base du Du Cange (`~/Documents/dictionnaires/`, ou la variable `DUCANGE`), et les treebanks de `.cache/ud`.

## Décisions du 11/12/2026

Points que les décisions d'adnotationes-latinae ne tranchaient pas, arrêtés pour cette norme :

1. **Degrés des adverbes** : liste fermée étendue (LA-4), validée par Jules Deret.
2. **Pronom ou déterminant** : *aliqui* et *qui* avec un nom, *aliquis* et *quis* seuls (LP-5), selon l'usage majoritaire des treebanks.
3. **Du Cange** : consulté pour les mots absents du Vocabularium (LE-7), à la demande de Jules Deret ; il atteste le mot (`DuCange=`) sans changer la forme de citation.
4. **Homonymes indécidables** : plus bas numéro du Vocabularium, avec `Doute=homonyme` (LH-6).
5. ***nos*, *vos*** : lemmes distincts de *ego* et *tu* (LP-2), tranché selon l'état de l'art : cinq treebanks sur six et le Lewis & Short, contre UDante seul.
6. **Peuples** : singulier de la liste `renvois.tsv` (LS-4), tranché selon l'état de l'art : usage de CIRCSE et de LLCT, et décision 67 d'adnotationes-latinae, contre PROIEL seul.
