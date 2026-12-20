"""Tests de scripts/variations.py : le détecteur doit trouver les contradictions, et rien d'autre.

    python3 -m unittest tests/test_variations.py
"""
import sys
import tempfile
import unittest
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "scripts"))

import variations as v  # noqa: E402


def conllu(*phrases):
    """phrases : (sent_id, [(forme, lemme, upos, tete, rel), …])"""
    blocs = []
    for sid, mots in phrases:
        lignes = [f"# sent_id = {sid}"]
        for i, (f, l, u, t, r) in enumerate(mots, 1):
            lignes.append(f"{i}\t{f}\t{l}\t{u}\t_\t_\t{t}\t{r}\t_\t_")
        blocs.append("\n".join(lignes) + "\n")
    return "\n".join(blocs)


ATTULIT = [("magnum", "magnus", "ADJ", 4, "amod"), ("nobis", "nos", "PRON", 3, "obl"),
           ("attulit", "affero", "VERB", 0, "root"), ("dolorem", "dolor", "NOUN", 3, "obj")]


def remplacer(mots, i, **champs):
    mots = list(mots)
    f, l, u, t, r = mots[i]
    d = {"forme": f, "lemme": l, "upos": u, "tete": t, "rel": r} | champs
    mots[i] = (d["forme"], d["lemme"], d["upos"], d["tete"], d["rel"])
    return mots


class Variations(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()

    def tearDown(self):
        self.tmp.cleanup()

    def corpus(self, *phrases):
        chemin = Path(self.tmp.name) / "c.conllu"
        chemin.write_text(conllu(*phrases), encoding="utf-8")
        return v.lire([str(chemin)])

    def test_corpus_coherent(self):
        c = self.corpus(("a", ATTULIT), ("b", ATTULIT))
        self.assertEqual(v.categories(c, 1, ["upos", "lemme"], False), [])
        self.assertEqual(v.relations(c, 1, 6, False), [])

    def test_etiquette(self):
        c = self.corpus(("a", ATTULIT), ("b", remplacer(ATTULIT, 1, rel="obl:arg")))
        r = v.relations(c, 1, 6, False)
        self.assertEqual(len(r), 1)
        cle, noyau, occ = r[0]
        self.assertEqual(cle, ("magnum", "nobis", "attulit", "dolorem"))
        self.assertEqual(noyau, (1, 2))
        self.assertEqual({e for e, *_ in occ}, {"← obl", "← obl:arg"})
        self.assertEqual(v.nature(occ), "étiquette")
        # sans sous-type, obl et obl:arg se confondent
        self.assertEqual(v.relations(c, 1, 6, True), [])

    def test_rattachement(self):
        autre = remplacer(ATTULIT, 1, tete=4, rel="nmod")
        r = v.relations(self.corpus(("a", ATTULIT), ("b", autre)), 1, 6, False)
        natures = {v.nature(o) for _, _, o in r}
        self.assertIn("rattachement", natures)
        self.assertTrue(any(v.VIDE in {e for e, *_ in o} for _, _, o in r))

    def test_categorie(self):
        c = self.corpus(("a", ATTULIT), ("b", remplacer(ATTULIT, 1, upos="DET")))
        r = v.categories(c, 1, ["upos", "lemme"], False)
        self.assertEqual(len(r), 1)
        self.assertEqual(r[0][0], ("magnum", "nobis", "attulit"))

    def test_frange(self):
        """Une variation que le contexte explique n'est pas signalée : les voisins diffèrent."""
        autre = remplacer(remplacer(ATTULIT, 0, forme="magnam"), 1, upos="DET")
        self.assertEqual(v.categories(self.corpus(("a", ATTULIT), ("b", autre)), 1, ["upos"], False), [])

    def test_formes_normalisees(self):
        autre = remplacer(remplacer(ATTULIT, 1, forme="Nobis", rel="obl:arg"), 3, forme="Dolorem")
        self.assertEqual(len(v.relations(self.corpus(("a", ATTULIT), ("b", autre)), 1, 6, False)), 1)

    def test_or_coherent(self):
        """Le corpus d'or du banc d'essai et le corpus de référence ne se contredisent pas."""
        c = v.lire([str(RACINE / "tests/benchmark/or.conllu"), str(RACINE / "tests/reference.conllu")])
        r = v.categories(c, 1, ["upos", "lemme"], False) + v.relations(c, 1, 6, False)
        self.assertEqual(r, [], [" ".join(cle) for cle, *_ in r])


if __name__ == "__main__":
    unittest.main()
