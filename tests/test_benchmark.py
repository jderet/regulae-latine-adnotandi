"""Tests de scripts/benchmark.py : le banc d'essai doit noter juste.

    python3 -m unittest tests/test_benchmark.py
"""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "scripts"))

import benchmark as b  # noqa: E402


def muet(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()) as out:
        code = f(*a, **k)
    return code, out.getvalue()


def ecrire_systeme(chemin, phrases, modifier=None):
    """Écrit les phrases d'or (références seules) en CoNLL-U ; modifier(p, m) peut altérer chaque mot."""
    blocs = []
    for p in b.references(phrases):
        lignes = [f"# sent_id = {p['id']}", f"# text = {b.texte(p)}"]
        for m in p["mots"]:
            if m["id"] in p["mwt"]:
                fin, forme = p["mwt"][m["id"]]
                lignes.append(f"{m['id']}-{fin}\t{forme}\t_\t_\t_\t_\t_\t_\t_\t_")
            m = dict(m)
            if modifier:
                modifier(p, m)
            lignes.append("\t".join(str(x) for x in (m["id"], m["forme"], m["lemme"], m["upos"], "_", m["traits"],
                                                       m["tete"], m["rel"], m["deps"], m["misc"])))
        blocs.append("\n".join(lignes) + "\n")
    Path(chemin).write_text("\n".join(blocs), encoding="utf-8")


def conformite(sortie):
    ligne = next(l for l in sortie.split("\n") if l.startswith("Conformité"))
    return ligne.split(":", 1)[1].split("%")[0].strip()


class Corpus(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.phrases = b.lire_cas()
        cls.tmp = tempfile.TemporaryDirectory()

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_or_valide(self):
        code, out = muet(b.valider)
        self.assertEqual(code, 0, out[-2000:])

    def test_toutes_les_regles_sondees(self):
        sondees = {r for p in self.phrases for m in p["mots"] for r, _ in m["sondes"]}
        manquantes = [r for r in b.regles_norme() if r not in sondees and r not in b.NON_SONDABLES]
        self.assertEqual(manquantes, [])

    def test_fautes_detectees(self):
        code, out = muet(b.fautes)
        self.assertEqual(code, 0, out[-2000:])

    def test_chaque_sonde_a_des_dents(self):
        code, out = muet(b.mutations)
        self.assertEqual(code, 0, out[-2000:])

    def test_aucune_regle_non_sondable(self):
        self.assertEqual(b.NON_SONDABLES, {})

    def test_or_note_100(self):
        chemin = Path(self.tmp.name) / "or.conllu"
        ecrire_systeme(chemin, self.phrases)
        _, out = muet(b.evaluer, chemin)
        self.assertEqual(conformite(out), "100.0")

    def test_systeme_vide_echoue(self):
        _, out = muet(b.evaluer, b.ENTREE)
        self.assertLess(float(conformite(out)), 5)

    def test_une_faute_fait_echouer_sa_regle(self):
        def fausser(p, m):
            if p["id"] == "imp-03a" and m["forme"] == "stultitiae":
                m["rel"] = "obl"
        chemin = Path(self.tmp.name) / "faux.conllu"
        ecrire_systeme(chemin, self.phrases, fausser)
        _, out = muet(b.evaluer, chemin, 1, None, "IMP-3")
        self.assertIn("IMP-3", out.split("Par règle")[1])
        self.assertIn("obl au lieu de obl:arg", out)

    def test_paire_echoue_si_une_moitie_echoue(self):
        def fausser(p, m):
            if p["id"] == "lj-06b" and m["forme"] == "maiores":
                m["lemme"] = "majores"
        chemin = Path(self.tmp.name) / "paire.conllu"
        ecrire_systeme(chemin, self.phrases, fausser)
        _, out = muet(b.evaluer, chemin)
        ligne = next(l for l in out.split("\n") if l.startswith("Paires"))
        self.assertNotIn("100.0 %", ligne)

    def test_alternative_notee_comme_reussie(self):
        alts = {a["id"].split("~")[0]: a for liste in b.alternatives(self.phrases).values() for a in liste}
        par_id = {a["id"]: a for a in self.phrases}

        def lire_alt(p, m):
            if p["id"] == "amb-01":
                m.update({k: par_id["amb-01~b"]["mots"][m["id"] - 1][k] for k in ("upos", "tete", "rel", "misc")})
        self.assertIn("amb-01", alts)
        chemin = Path(self.tmp.name) / "alt.conllu"
        ecrire_systeme(chemin, self.phrases, lire_alt)
        _, out = muet(b.evaluer, chemin, 0, None, "AMB")
        self.assertEqual(conformite(out), "100.0")
        self.assertIn("amb-01~b", out)

    def test_segmentation_collee_echoue(self):
        """Un système qui ne sépare pas iamueterem (SEG-8) perd les sondes des deux mots."""
        chemin = Path(self.tmp.name) / "colle.conllu"
        ecrire_systeme(chemin, self.phrases)
        texte = chemin.read_text(encoding="utf-8")
        avant = texte.split("# sent_id = seg-08\n")[1].split("\n\n")[0]
        lignes = avant.split("\n")
        apres = "\n".join([lignes[0], "1\tiamueterem\tjam\tADV\t_\t_\t3\tadvmod:tmod\t_\t_",
                           "2\tamicum\tamicus\tNOUN\t_\t_\t3\tobj\t_\t_", "3\tuidi\tvideo\tVERB\t_\t_\t0\troot\t_\t_"])
        chemin.write_text(texte.replace(avant, apres), encoding="utf-8")
        _, out = muet(b.evaluer, chemin, 5, None, "SEG-8")
        self.assertIn("seg-08 #1 iam : mot absent ou mal segmenté", out)
        self.assertIn("seg-08 #2 ueterem : mot absent ou mal segmenté", out)
        self.assertNotIn("seg-08b", out)


class Format(unittest.TestCase):
    def lire(self, source):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "cas.txt"
            f.write_text(source, encoding="utf-8")
            return b.lire_cas([f])

    def test_mot_multitokens(self):
        p = self.lire("§ t-1 CO-3\nuirum vir NOUN 0 root\n~que que CCONJ 1 cc\n")[0]
        self.assertEqual(b.texte(p), "uirumque")
        self.assertEqual(p["mwt"], {1: (2, "uirumque")})

    def test_forme_imposee(self):
        p = self.lire("§ t-1 SEG-4\nnosti nosco VERB 0 root\n~n ne PART 1 discourse\n+ 1-2 nostin\n")[0]
        self.assertEqual(b.texte(p), "nostin")

    def test_ponctuation_collee(self):
        p = self.lire("§ t-1 EX-6\nuenit venio VERB 0 root\n. . PUNCT 1 punct\n")[0]
        self.assertEqual(b.texte(p), "uenit.")

    def test_sondes(self):
        p = self.lire("§ t-1 X-1\nuenit venio VERB 0 root @LV-1:L @EX-7\n")[0]
        self.assertEqual(p["mots"][0]["sondes"], [("LV-1", "L"), ("EX-7", "HD")])

    def test_trop_de_champs(self):
        with self.assertRaises(b.ErreurCas):
            self.lire("§ t-1 X-1\nuenit venio VERB 0 root _ _ _\n")

    def test_alternatives_mal_formees(self):
        phrases = self.lire(
            "§ x-01 AMB-2\n# alt = b c\nhic hic DET 2 det _ Doubt=Yes\npuer puer NOUN 3 nsubj _ Doubt=Yes\n"
            "currit curro VERB 0 root\n\n"
            "§ x-01~b AMB-3\n# alt_desc = hic adverbe\nhic hic ADV 3 advmod:lmod _ Doubt=Yes\n"
            "puer puer NOUN 3 nsubj _ Doubt=Yes\ncurrit curro VERB 0 root\n\n"
            "§ x-02~b AMB-3\n# alt_desc = d\n# alt_source = forme\nuenit venio VERB 0 root\n")
        pb = "\n".join(b.controler_alternatives(phrases))
        self.assertIn("« # alt = b c » mais arbres alternatifs ['b']", pb)
        self.assertIn("alt_source", pb)
        self.assertIn("Doubt=Yes sur un mot qu'aucune lecture ne change", pb)
        self.assertIn("référence x-02 introuvable", pb)

    def test_ancre(self):
        self.assertEqual(b.ancre_md("Ambiguïté du texte : arbres alternatifs"), "ambiguite-du-texte-arbres-alternatifs")
        self.assertEqual(b.ancre_md("Copule : *sum*"), "copule-sum")


if __name__ == "__main__":
    unittest.main()
