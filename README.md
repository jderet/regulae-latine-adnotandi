# Regulae Latine adnotandi

Un wiki comparatif des normes d'annotation du latin (lemmatisation, morphologie, syntaxe en dépendances), avec des exemples tirés des treebanks.
*A comparative wiki of Latin annotation standards, with examples drawn from the treebanks.*

Site : <https://julesderet.fr/regulae-latine-adnotandi/> (français et anglais)

## Contenu

- `docs/` : les pages du site, en français (`*.fr.md`) et en anglais (`*.en.md`) ;
  - `docs/normes/` : une page par norme (treebanks UD, formats LDT, PROIEL et IT-TB, LASLA, LiLa, Collatinus, EvaLatin, adnotationes-latinae) ;
  - `docs/phaenomena/` : une fiche par phénomène, qui compare les normes ;
- `scripts/telecharger.sh` : télécharge les treebanks à des versions figées (UD 2.18, LDT 2.1, PROIEL) dans `.cache/` ;
- `scripts/exemples.py` : compte les analyses de chaque phénomène, choisit les exemples, dessine les arbres en SVG et écrit les fragments de `generes/`, inclus dans les fiches ;
- `scripts/coherence.py` : vérifie avec le solveur Z3 que les règles ne se contredisent pas, ne laissent aucun cas sans réponse et s'accordent avec `scripts/verifier.py`, pour vingt-sept familles : DET et COP, participes et formes en *-nd-*, datif, coordonnants et particules, propositions subordonnées, accusatif, subordonnants et mots à plusieurs emplois, comparaison, prédicats seconds, adverbes de temps et de lieu, négation, ellipse, interjections, nombres, agent, couche Usus, expressions figées, ponctuation, génitif de is, particules d'emphase, supin, catégorie par lemme, phrases minimales soumises au vérificateur et au convertisseur, prépositions-adverbes, accord des listes de mots, catégories du corpus d'or, phrases analysées de l'or et des exercices (demande `pip install z3-solver`) ;
- `scripts/usus.py` : pré-annote la couche facultative `Usus` (emplois des cas et des constructions, fiche [usus](docs/phaenomena/usus.fr.md)) là où la forme suffit à fixer la valeur ;
- `scripts/variations.py` : repère les incohérences d'un corpus annoté (*variation n-grams*) : une même suite de mots annotée de deux façons dans le même contexte ;
- `generes/` : fragments produits par le script, versionnés.

## Construire

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
./scripts/telecharger.sh            # seulement pour régénérer les exemples
.venv/bin/python scripts/exemples.py
.venv/bin/mkdocs serve
```

Le site est publié sur GitHub Pages par `.github/workflows/pages.yml` à chaque push sur `main`.

## Ajouter une fiche

1. Écrire dans `scripts/exemples.py` la fonction qui repère le phénomène dans une phrase UD et donne son analyse, puis l'ajouter à `PHENOMENES`.
2. Lancer le script.
3. Écrire `docs/phaenomena/<nom>.fr.md` et `.en.md` sur le modèle des fiches existantes, en incluant les fragments `--8<-- "<nom>-frequences.<langue>.md"` et `--8<-- "<nom>-exemples.<langue>.md"`.
4. Ajouter la fiche à `nav` dans `mkdocs.yml`.

## Licence

Textes et exemples : [CC BY-NC-SA 4.0](LICENSE). C'est la licence compatible avec tous les treebanks cités, dont PROIEL, ITTB, UDante et UD Perseus, qui sont sous clause non commerciale.
Code (`scripts/`, configuration) : [MIT](LICENSE-CODE).

Les exemples restent soumis à la licence de leur treebank d'origine, indiquée sous chacun d'eux.
