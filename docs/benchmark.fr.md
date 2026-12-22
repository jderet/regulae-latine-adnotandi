# Banc d'essai

Le [vérificateur](verification.md) contrôle ce qu'on peut tester mécaniquement : la forme de l'arbre, les catégories fermées, les mots-outils. Il ne dit pas si `mihi` est `obl:arg` ou `obl`, ni si *maxime* a pour lemme *magis*. Le banc d'essai répond à une autre question : **un annotateur, humain ou automatique, applique-t-il la norme ?** Il se compose d'un corpus d'or de phrases minimales et d'un script qui mesure la conformité règle par règle.

```bash
python3 scripts/benchmark.py valider                       # contrôle l'or et régénère les fichiers
python3 scripts/benchmark.py evaluer systeme.conllu        # note une annotation
python3 scripts/benchmark.py evaluer systeme.conllu --details 3 --regle CO
python3 scripts/benchmark.py fautes                        # banc de fautes du vérificateur et du convertisseur
python3 scripts/benchmark.py couverture                    # règles sondées et sans sonde
python3 scripts/benchmark.py mutations                     # chaque sonde échoue-t-elle sur un champ faux ?
```

La [liste des tests](tests.md) décrit chaque phrase, chaque sonde et chaque faute injectée, règle par règle.

## Ce que contient le banc

| | |
|---|---|
| Phrases | 711, de 1 à 10 mots, classiques et tardives, et 5 arbres alternatifs |
| Mots | 2 271 hors ponctuation |
| Sondes | 1 410, sur les 371 règles, au moins deux par règle |
| Paires contrastives | 35 |
| Fautes injectées | 56, sur 32 règles du vérificateur, plus l'inventaire et les mots-outils |
| Mutations | 2 821 : chaque sonde, faussée sur chacun de ses champs, doit échouer |

Chaque phrase illustre une ou plusieurs règles de la norme ([Règles](regulae.md) et [Lemmatisation](lemmatisatio/index.md)). Les cas sont rédigés dans `tests/benchmark/cas/*.txt`, un fichier par groupe de fiches. `valider` en tire trois fichiers :

- `tests/benchmark/or.conllu` : l'annotation de référence, avec en `# regles` les règles illustrées et en MISC `Proba=` les sondes de chaque mot ;
- `tests/benchmark/or.alt.conllu` : les arbres alternatifs des phrases ambiguës ([AMB-3](phaenomena/ambiguitas.md#regle)) ;
- `tests/benchmark/entree.conllu` : les mêmes phrases, formes seules, à donner au système évalué ;
- `tests/benchmark/entree.txt` : le texte brut (`id<TAB>texte`), pour un système qui segmente lui-même.

## Sondes

Une phrase d'or n'évalue pas tout ce qu'elle contient : seul compte ce que la règle tranche. Une **sonde** `@RÈGLE:CHAMPS` porte sur un mot et sur les champs que la règle fixe :

| Lettre | Champ |
|---|---|
| H | tête |
| D | relation |
| U | UPOS |
| L | lemme |
| F | traits (ceux de l'or seulement) |
| M | MISC (ceux de l'or seulement : `Doute=`, `CorrectForm=`…) |
| S | segmentation : le mot est découpé comme dans l'or |
| E | couche enrichie (DEPS, [CO-9](phaenomena/coordinatio.md#regle)) |

Sans lettres, la sonde vaut `HD`. Une règle est réussie quand toutes ses sondes le sont. Exemple, pour [IMP-3](phaenomena/impersonalia.md#regle) :

```text
§ imp-03a IMP-3
# note = verbe de sentiment : personne obj, cause au génitif obl:arg
me ego PRON 2 obj Case=Acc @IMP-3
pudet pudet VERB 0 root @LV-1:L
stultitiae stultitia NOUN 2 obl:arg Case=Gen @IMP-3
```

Format d'un mot : `FORME LEMME UPOS TÊTE RELATION [TRAITS] [MISC] [deps=…] [@sondes]`. `~` devant une forme la soude au mot précédent (mot multi-tokens : *uirum~que*) ; `+ 1-2 forme` impose la forme de surface d'un mot multi-tokens. Un bloc `§ id~b` est l'arbre alternatif `b` de la phrase `id`, qui porte `# alt = b` ; il a ses propres `# alt_desc` et `# alt_source`. `# paire = x` relie deux phrases qui ne diffèrent que par le point que la règle tranche : la paire n'est réussie que si les deux le sont.

## Ce que mesure `evaluer`

1. **Conformité** : part des sondes réussies, et règles entièrement réussies.
2. **Par fiche** : la même mesure regroupée par phénomène, pour voir où un système s'écarte de la norme.
3. **Paires contrastives** : le système distingue-t-il les deux analyses ?
4. **Scores globaux** : UAS, LAS, UPOS et lemme sur tous les mots, hors ponctuation.

Une phrase ambiguë a un arbre de référence et un ou plusieurs arbres alternatifs ([AMB-6](phaenomena/ambiguitas.md#regle)). Le système est noté contre la lecture dont il est le plus proche sur les mots marqués `Doubt=Yes` (tête, relation, UPOS, lemme, `Lemme=`), puis sur ses sondes ; à égalité, la référence. Le rapport nomme les phrases notées contre une alternative.

Si le système segmente autrement que l'or, les mots sont alignés par position de caractères ; un mot non aligné fait échouer ses sondes. `--json` écrit le détail pour un traitement ultérieur.

Toutes les règles entrent dans le taux de conformité. Elles sont toutes validées par l'auteur. Une règle en attente de validation serait notée à part. Les règles de procédure (GEN-1, LX-1, LX-2, LX-4, LX-5, LX-9, LH-5, LE-7 : priorités, recherche dans le Vocabularium et le Du Cange, choix entre homonymes) sont sondées par leur effet sur un mot : le lemme et l'identifiant `Lemme=` retenus, la vedette `DuCange=`, l'analyse qu'impose la règle prioritaire. LX-9 (unicité) est une paire : deux graphies du même mot doivent recevoir le même lemme.

## Validation de l'or

`valider` refuse un or qui ne respecte pas lui-même la norme. Il contrôle :

- la forme des arbres (une racine, pas de cycle), l'inventaire des UPOS et des relations ;
- que chaque sonde vise une règle existante et que chaque règle sondable a au moins une sonde ;
- que `verifier.py` ne signale rien sur l'or. Un écart connu du vérificateur est déclaré dans le cas (`# verifier = RÈGLE`) et listé comme faux positif ;
- que `convertir.py` laisse l'or inchangé. Une modification connue est déclarée (`# convertir = RÈGLE`) ;
- que chaque lemme est dans le Vocabularium d'adnotationes-latinae, ou porte `Doute=lemme_hors_vocabularium` ou `DuCange=` (vérifié contre le Du Cange : [LE-7](lemmatisatio/extra.md)), ou est imposé par une règle (*fio*, *multum*), ou est un mot étranger (`Foreign=Yes`, [LE-1](lemmatisatio/extra.md)) ;
- qu'aucune phrase n'est en double ;
- la forme des arbres alternatifs : `# alt =` conforme aux blocs écrits, `Doubt=Yes` dans la référence, `# alt_desc` et `# alt_source` présents, même texte, aucun mot changé sans `Doubt=Yes` dans les deux arbres, aucun `Doubt=Yes` sur un mot qu'aucune lecture ne change, aucune alternative identique à la référence (AMB-2 à AMB-4).

## Banc de fautes

`tests/benchmark/fautes.txt` altère des phrases d'or, une faute par ligne, et nomme la règle que le vérificateur doit signaler :

```text
la-07 1 upos=ADV            -> NEG-1 conv
cn-05 2 rel=case            -> GER-3 conv
fix-01a 2 rel=case,tete=3   -> FIX-1
```

`fautes` vérifie que chaque faute est détectée sous la bonne règle et, pour les lignes `conv`, que `convertir.py` rend l'or à l'identique. Il mesure ainsi le rappel des deux outils ; la validation de l'or en mesure la précision.

## Tests de l'outil

`tests/test_benchmark.py` vérifie que le banc note juste : l'or est valide et noté 100 %, un système vide échoue, une faute fait échouer sa règle et sa paire, une lecture alternative est acceptée, un mot collé fait échouer SEG-8, et le format des cas est lu comme prévu. Le contrôle continu (`.github/workflows/benchmark.yml`) lance ces tests, `valider` et `fautes` à chaque envoi, et vérifie que les fichiers générés sont à jour.

```bash
python3 -m unittest -v tests/test_benchmark.py
```

## Banc de mutations

`mutations` vérifie que chaque sonde a des dents : pour chaque sonde et chaque champ qu'elle vérifie, il fabrique un système faux sur ce seul champ (tête rattachée ailleurs, relation `dep`, UPOS `X`, lemme altéré, traits ou MISC vides, mot fusionné ou coupé, DEPS vide) et contrôle que la sonde échoue. Le banc de fautes mesure le vérificateur ; le banc de mutations mesure le banc d'essai lui-même.

## Ajouter un cas

1. Écrire la phrase dans le fichier de cas de la fiche, avec une `# note` qui cite la règle.
2. Mettre une sonde sur chaque mot que la règle tranche, et seulement sur les champs qu'elle fixe.
3. Lancer `valider`, qui doit finir sans problème.
