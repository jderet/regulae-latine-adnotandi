"""Tests du pré-annotateur de la couche Usus (scripts/usus.py, US-6)."""
import os
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "scripts"))
from verifier import phrases, verifier, misc_dico  # noqa: E402

PHRASE = """# text = ex agris in urbem huc multo melior
1\tex\tex\tADP\t_\t_\t2\tcase\t_\t_
2\tagris\tager\tNOUN\t_\tCase=Abl\t5\tobl:lmod\t_\t_
3\tin\tin\tADP\t_\t_\t4\tcase\t_\t_
4\turbem\turbs\tNOUN\t_\tCase=Acc\t5\tobl:lmod\t_\t_
5\tuenit\tvenio\tVERB\t_\t_\t0\troot\t_\tSpaceAfter=No
6\thuc\thuc\tADV\t_\t_\t5\tadvmod:lmod\t_\tUsus=Loc
7\tgladio\tgladius\tNOUN\t_\tCase=Abl\t5\tobl\t_\t_
"""


def pre_annoter(texte):
    with tempfile.TemporaryDirectory() as d:
        e, s = os.path.join(d, "e.conllu"), os.path.join(d, "s.conllu")
        Path(e).write_text(texte, encoding="utf-8")
        subprocess.run([sys.executable, str(RACINE / "scripts" / "usus.py"), e, "-o", s], check=True,
                       capture_output=True)
        return [m for _, mots in phrases(s) for m in mots]


class Usus(unittest.TestCase):
    def test_valeurs(self):
        mots = pre_annoter(PHRASE)
        valeurs = {m["forme"]: misc_dico(m).get("Usus") for m in mots}
        self.assertEqual(valeurs["agris"], "Src")
        self.assertEqual(valeurs["urbem"], "Dir")
        self.assertIsNone(valeurs["gladio"])           # moyen : dépend du sens, rien n'est ajouté

    def test_valeur_existante_gardee(self):
        mots = pre_annoter(PHRASE)
        huc = next(m for m in mots if m["forme"] == "huc")
        self.assertEqual(misc_dico(huc)["Usus"], "Loc")  # jamais modifiée, même fausse
        self.assertIn("US-6", {r for r, _, _ in verifier(mots)})

    def test_misc_conserve(self):
        mots = pre_annoter(PHRASE)
        uenit = next(m for m in mots if m["forme"] == "uenit")
        self.assertEqual(misc_dico(uenit), {"SpaceAfter": "No"})

    def test_or(self):
        """Sur le corpus d'or : les valeurs ajoutées respectent US-1 à US-6, et retrouvent celles de l'or."""
        texte = (RACINE / "tests" / "benchmark" / "or.conllu").read_text(encoding="utf-8")
        nu = "\n".join(l if l.startswith("#") or l.count("\t") != 9 else
                       "\t".join(l.split("\t")[:9] + ["|".join(x for x in l.split("\t")[9].split("|")
                                                              if not x.startswith("Usus=")) or "_"])
                       for l in texte.split("\n"))
        mots_or = [m for _, mots in phrases(RACINE / "tests" / "benchmark" / "or.conllu") for m in mots]
        mots = pre_annoter(nu)
        ecarts = Counter()
        for _, ph in phrases_de(mots):
            for r, _, _ in verifier(ph):
                if r.startswith("US-"):
                    ecarts[r] += 1
        self.assertEqual(ecarts, Counter())
        for a, b in zip(mots_or, mots):
            ua, ub = misc_dico(a).get("Usus"), misc_dico(b).get("Usus")
            if ua and ub:
                self.assertEqual(ua, ub, f"{a['forme']}")


def phrases_de(mots):
    """Regroupe une liste de mots en phrases (un id 1 ouvre une phrase)."""
    ph = []
    for m in mots:
        if m["id"] == 1 and ph:
            yield None, ph
            ph = []
        ph.append(m)
    if ph:
        yield None, ph


if __name__ == "__main__":
    unittest.main()
