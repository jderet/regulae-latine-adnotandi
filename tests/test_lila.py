"""Correspondance du Vocabularium avec LiLa (scripts/lemmatisatio.py, fonction lila) : cas tranchés à garder.

    python3 -m unittest tests/test_lila.py

Demande le Vocabularium d'adnotationes-latinae et les sources de .cache/lila (scripts/telecharger.sh) ; sinon le
test est sauté. L'usage du LASLA (.cache/lasla) est lu s'il est présent. La table est récrite dans .cache/lila,
la page générée n'est pas touchée.
"""
import csv
import os
import sys
import unittest
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "scripts"))
sys.argv = sys.argv[:1]          # lemmatisatio lit le chemin du Vocabularium dans sys.argv[1]

import lemmatisatio as M  # noqa: E402

SOURCES = all(os.path.exists(p) for p in (os.path.join(M.VOC, "lemmes.tsv"), os.path.join(M.LILA, "lila_db.sql.gz"),
                                          os.path.join(M.LILA, "LewisShort.tar.gz")))


@unittest.skipUnless(SOURCES, "Vocabularium ou sources LiLa absents")
class Lila(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        ecrire, M.ecrire = M.ecrire, lambda nom, texte: None
        try:
            V = M.Vocabularium(M.VOC)
            M.lila(V, M.lire_lasla() if os.path.isdir(M.LASLA) else {})
        finally:
            M.ecrire = ecrire
        with open(os.path.join(M.LILA, "vocabularium-lila.tsv"), encoding="utf8") as f:
            cls.T = {r["id"]: r for r in csv.DictReader(f, delimiter="\t")}
        cls.par_lemme = {}
        for r in cls.T.values():
            cls.par_lemme.setdefault(r["lemme"], []).append(r)

    def noeud(self, lemme, glose):
        """Nœud retenu pour l'entrée dont la glose française contient glose."""
        for r in self.par_lemme[lemme]:
            if glose in GLOSES[r["id"]]:
                return r["noeud"]
        self.fail(f"{lemme} « {glose} » introuvable")

    def test_homonymes_par_la_base(self):
        self.assertEqual(self.noeud("tempus", "temps"), "lemma/127522")
        self.assertEqual(self.noeud("tempus", "tempe"), "lemma/127796")
        self.assertEqual(self.noeud("claudo", "fermer"), "lemma/97555")

    def test_base_contre_le_circse(self):
        # Le CIRCSE relie l'article au mauvais homonyme ; la famille de mots l'emporte.
        self.assertEqual(self.noeud("frons", "front"), "lemma/103845")
        self.assertEqual(self.noeud("frons", "feuillage"), "lemma/103844")
        self.assertEqual(self.noeud("dolium", "jarre"), "lemma/100030")
        self.assertEqual(self.noeud("quisque", "chacun"), "lemma/121320")

    def test_lewis_short(self):
        # ius « droit » et ius « sauce », deux neutres n3n : seul l'article du Lewis & Short les départage.
        droit = next(r for r in self.par_lemme["jus"] if "droit" in GLOSES[r["id"]])
        self.assertEqual(droit["classe"], "circse")
        self.assertNotEqual(droit["noeud"], self.noeud("jus", "sauce"))

    def test_deux_categories(self):
        r = next(r for r in self.par_lemme["super"] if "," in r["upos"])
        self.assertEqual(r["classe"], "double")
        self.assertEqual(dict(x.split(":") for x in r["noeud"].split()),
                         {"ADP": "lemma/126718", "ADV": "lemma/126719"})

    def test_hypolemme(self):
        r = next(r for r in self.par_lemme["docte"] if r["upos"] == "ADV")
        self.assertEqual(r["classe"], "hypolemme")

    def test_variantes_fondues(self):
        # Décision 119 d'adnotationes-latinae : une seule entrée pour les graphies d'un même mot.
        self.assertNotIn("quadripertitus", self.par_lemme)
        self.assertNotIn("aggarrio", self.par_lemme)


GLOSES = {}
if SOURCES:
    with open(os.path.join(M.VOC, "lemmes.tsv"), encoding="utf8") as f:
        lignes = [l for l in f if not l.startswith("#")]
    GLOSES = {r["id"]: r["glose_fr"] for r in csv.DictReader(lignes, delimiter="\t")}

if __name__ == "__main__":
    unittest.main()
