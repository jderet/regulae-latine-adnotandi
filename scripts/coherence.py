#!/usr/bin/env python3
"""Cherche avec le solveur Z3 des contradictions et des trous dans les règles COP et DET.

Usage : python3 scripts/coherence.py [--ancienne] [--exemples N]
        (demande le paquet z3-solver : pip install z3-solver)

Le modèle ne représente pas des phrases entières mais des configurations : pour DET, un mot (lexème, emploi,
fonction, accord) et ce que la norme doit lui donner (catégorie, relation, lemme) ; pour COP, une proposition
avec *sum* (prédicats candidats présents, participe éventuel) et ce que la norme doit en faire (tête, relation
de *sum*). Ces configurations sont en nombre fini. Quand le solveur répond « aucun cas », c'est donc une preuve
pour tout le modèle, et non un test jusqu'à une certaine taille. Ce qui reste à juger, c'est la fidélité du
modèle au texte des fiches : chaque règle est encodée ci-dessous avec le passage qu'elle traduit.

Contrôles :
  1. contradictions : une configuration pour laquelle aucune analyse ne satisfait toutes les règles. Le
     noyau insatisfiable nomme les règles en cause ;
  2. trous : une configuration pour laquelle deux analyses différentes satisfont toutes les règles
     (catégorie pour DET, tête pour COP) ;
  3. accord avec scripts/verifier.py : une analyse conforme aux règles que le vérificateur rejetterait ;
  4. accord entre la liste fermée de DET-3 et son fondement (le paradigme oppose quid à quod).

Les listes de lexèmes de DET-1, DET-2 et DET-3 sont lues dans scripts/verifier.py. Les propriétés
linguistiques des lexèmes (interrogatif, relatif, opposition quid / quod) sont fixées dans LEXEMES.

--ancienne encode le texte des fiches avant le 15 décembre 2026 (commit 2ae8497), lu à la lettre : le
solveur y retrouve les contradictions qui ont motivé les corrections. Code de sortie : 1 si la norme
actuelle présente une contradiction, un trou ou un désaccord.
"""
import sys
from itertools import product
from pathlib import Path

try:
    from z3 import EnumSort, Const, Bool, BoolVal, And, Or, Not, Implies, Solver, PbLe, PbEq, sat, unsat
except ImportError:
    sys.exit("Ce script demande le solveur Z3 : pip install z3-solver")

sys.path.insert(0, str(Path(__file__).resolve().parent))
import verifier  # noqa: E402


def enum(nom, valeurs):
    sorte, cs = EnumSort(nom, valeurs)
    return sorte, dict(zip(valeurs, cs))


# ============================================================================================== DET
# Propriétés linguistiques des lexèmes modélisés. it : peut être interrogatif ; re : peut être relatif ;
# iq : indéfini formé sur qu- ; op : le paradigme oppose une forme autonome à une forme déterminative.
# « quis_qui » représente la famille quis / qui : le lemme (quis ou qui) est une sortie du modèle.
LEXEMES = {
    "hic": "", "ipse": "",
    "uter": "it",                     # « lequel des deux » (INT-1)
    "qualis": "it re", "quantus": "it re",
    "quicumque": "iq re",             # quodcumque seul au neutre : pas d'opposition
    "quidam": "iq op",                # quiddam / quoddam (Pinkster, § 11.153, § 11.112)
    "quisque": "iq op",               # quidque / quodque (§ 11.158, § 11.36)
    "unusquisque": "iq op",           # unum quidque / unum quodque
    "quilibet": "iq op",              # quidlibet / quodlibet
    "quiuis": "iq op",                # quiduis / quoduis
    "ego": "", "nihil": "",
    "quisquam": "iq",                 # quicquam, sans forme déterminative (ullus)
    "quis_qui": "it re iq op",        # quis / qui, quid / quod
    "aliquis": "iq op",               # aliquid / aliquod
    "quispiam": "iq op",              # quippiam / quodpiam
    "unus": "",
}
# Listes de la norme avant le 15 décembre 2026, pour --ancienne
ANCIENNES = {"DET": {"hic", "ipse", "uter", "qualis", "quantus", "quicumque", "quidam", "quisque", "unusquisque",
                     "quilibet", "quiuis"},
             "PRON": {"ego", "nihil", "quisquam"},
             "QU": {"qui", "quis", "aliquis", "quispiam"}}

Lex, LX = enum("Lex", list(LEXEMES))
Fsem, FS = enum("Fsem", ["EPITHETE", "ATTRIBUT", "AUTONOME"])
Emploi, EM = enum("Emploi", ["INT", "IND", "REL", "AUTRE"])
Upos, UP = enum("Upos", ["DET", "PRON", "ADV", "NUM"])
Rel, RL = enum("Rel", ["det", "fonction", "tete", "nummod", "advmod"])
Lem, LM = enum("Lem", ["quis", "qui", "autre"])


def listes(ancienne):
    """d1, d2, d3 : lexèmes nommés par DET-1, DET-2, DET-3, lus dans le vérificateur (ou l'ancienne norme)."""
    src = ANCIENNES if ancienne else {"DET": verifier.DET, "PRON": verifier.PRON, "QU": verifier.QU}

    def nom(lemme):
        return "quis_qui" if lemme in ("quis", "qui") else lemme

    return {"d1": {nom(l) for l in src["DET"]} & set(LEXEMES),
            "d2": {nom(l) for l in src["PRON"]} & set(LEXEMES),
            "d3": {nom(l) for l in src["QU"]} & set(LEXEMES)}


def est(lex, noms):
    return Or([lex == LX[n] for n in noms] or [BoolVal(False)])


def prop(lex, p):
    return est(lex, [n for n, ps in LEXEMES.items() if p in ps.split()])


def det_entree():
    return dict(lex=Const("lex", Lex), fsem=Const("fsem", Fsem), accord=Bool("accord"),
                emploi=Const("emploi", Emploi), adv=Bool("adv_comment"))


def det_sortie(suffixe=""):
    return dict(upos=Const("upos" + suffixe, Upos), rel=Const("rel" + suffixe, Rel),
                lem=Const("lem" + suffixe, Lem))


def det_domaine(L):
    """Ce que le latin permet : contraintes sur les entrées, non des règles de la norme."""
    def f(e):
        l = e["lex"]
        return And(
            Implies(e["fsem"] == FS["EPITHETE"], e["accord"]),              # une épithète s'accorde
            Implies(est(l, L["d2"]), e["fsem"] != FS["EPITHETE"]),          # DET-2 : « ne s'emploient que seuls »
            Implies(e["emploi"] == EM["INT"], prop(l, "it")),
            Implies(e["emploi"] == EM["REL"], prop(l, "re")),
            Implies(e["emploi"] == EM["IND"], prop(l, "iq")),
            Implies(And(prop(l, "iq"), Not(prop(l, "it")), Not(prop(l, "re"))), e["emploi"] == EM["IND"]),
            Implies(Not(Or(prop(l, "it"), prop(l, "re"), prop(l, "iq"))), e["emploi"] == EM["AUTRE"]),
            Implies(l == LX["quis_qui"], e["emploi"] != EM["AUTRE"]),
            # qui « comment » : adverbe interrogatif (INT-1, DET-3)
            Implies(e["adv"], And(l == LX["quis_qui"], e["emploi"] == EM["INT"], e["fsem"] == FS["AUTONOME"],
                                  Not(e["accord"]))),
        )
    return f


def regles_det(ancienne):
    L = listes(ancienne)

    def portee3(e):
        if ancienne:   # « L'interrogatif, les indéfinis en qu- et le relatif font exception »
            return Or(And(prop(e["lex"], "it"), e["emploi"] == EM["INT"]),
                      And(prop(e["lex"], "re"), e["emploi"] == EM["REL"]), prop(e["lex"], "iq"))
        return est(e["lex"], L["d3"])   # DET-3 : « La liste est fermée »

    def epithete(e):   # « épithète d'un nom » ; autrefois « accordé à un nom »
        return e["accord"] if ancienne else e["fsem"] == FS["EPITHETE"]

    def r_det1(e, s):  # DET-1 : « ils sont DET dans les deux emplois »
        return Implies(est(e["lex"], L["d1"]), s["upos"] == UP["DET"])

    def r_det2(e, s):  # DET-2 : « Les pronoms qui ne s'emploient que seuls sont PRON »
        return Implies(est(e["lex"], L["d2"]), s["upos"] == UP["PRON"])

    def r_det3_cat(e, s):  # DET-3 : « DET quand il est épithète d'un nom », PRON seul ou attribut
        return Implies(And(portee3(e), Not(e["adv"])),
                       And(Implies(epithete(e), s["upos"] == UP["DET"]),
                           Implies(Not(epithete(e)), s["upos"] == UP["PRON"])))

    def r_det3_lemme(e, s):  # DET-3 : « Le pronom et le déterminant interrogatifs sont quis » ; relatif qui
        famille = e["lex"] == LX["quis_qui"]
        cond = famille if ancienne else And(famille, Not(e["adv"]))
        return Implies(cond, And(Implies(Or(e["emploi"] == EM["INT"], e["emploi"] == EM["IND"]),
                                         s["lem"] == LM["quis"]),
                                 Implies(e["emploi"] == EM["REL"], s["lem"] == LM["qui"])))

    def r_det3_adv(e, s):  # DET-3 : « qui adverbe « comment » est ADV, lemme qui »
        return Implies(e["adv"], And(s["upos"] == UP["ADV"], s["lem"] == LM["qui"], s["rel"] == RL["advmod"]))

    def r_det4(e, s):  # DET-4 : « unus est NUM, nummod avec un nom »
        return Implies(e["lex"] == LX["unus"],
                       And(s["upos"] == UP["NUM"], Implies(e["fsem"] == FS["EPITHETE"], s["rel"] == RL["nummod"])))

    def r_det5(e, s):  # DET-5 : épithète det ; seul, relation de sa fonction ; attribut, tête
        return Implies(s["upos"] == UP["DET"], And(
            Implies(epithete(e), s["rel"] == RL["det"]),
            Implies(And(Not(epithete(e)), e["fsem"] == FS["AUTONOME"]), s["rel"] == RL["fonction"]),
            Implies(e["fsem"] == FS["ATTRIBUT"], s["rel"] == RL["tete"])))

    def r_cop1(e, s):  # COP-1 : « Le prédicat est la tête de la proposition »
        return Implies(e["fsem"] == FS["ATTRIBUT"], s["rel"] == RL["tete"])

    def r_arbre(e, s):  # faits d'arbre généraux : une épithète dépend de son nom, un mot seul a sa fonction
        famille = e["lex"] == LX["quis_qui"]
        return And((e["fsem"] == FS["EPITHETE"]) == Or(s["rel"] == RL["det"], s["rel"] == RL["nummod"]),
                   Implies(And(e["fsem"] == FS["AUTONOME"], Not(e["adv"])), s["rel"] == RL["fonction"]),
                   Implies(e["adv"], s["rel"] == RL["advmod"]),
                   famille == (s["lem"] != LM["autre"]))

    return [("arbre", r_arbre), ("DET-1", r_det1), ("DET-2", r_det2), ("DET-3 catégorie", r_det3_cat),
            ("DET-3 lemme", r_det3_lemme), ("DET-3 qui adverbe", r_det3_adv), ("DET-4", r_det4),
            ("DET-5", r_det5), ("COP-1 prédicat tête", r_cop1)]


def regles_verificateur(L):
    """Les contrôles de scripts/verifier.py qui portent sur ces mots."""
    def f(e, s):
        l = e["lex"]
        return And(
            Implies(est(l, L["d1"]), s["upos"] == UP["DET"]),
            Implies(est(l, L["d2"]), s["upos"] == UP["PRON"]),
            Implies(And(est(l, L["d3"]), s["upos"] == UP["DET"]), s["rel"] == RL["det"]),
            Implies(s["rel"] == RL["det"], s["upos"] == UP["DET"]),
            Implies(s["rel"] == RL["nummod"], s["upos"] == UP["NUM"]),
            # qui avec PronType=Int ou Ind ; un ADV n'a pas de PronType (lemmata)
            Implies(And(l == LX["quis_qui"], s["lem"] == LM["qui"],
                        Or(s["upos"] == UP["PRON"], s["upos"] == UP["DET"])), e["emploi"] == EM["REL"]),
        )
    return f


# ============================================================================================== COP
PRED = ["NOM", "ADJ", "GEN", "DAT_PRED", "ABL_QUAL", "ADV_ETAT", "LIEU", "DAT_POSS", "ADV_MANIERE"]
# COP-1, « Plusieurs candidats » : 1 attribut, 2 lieu, 3 datif de possession, 4 adverbe de manière
RANG = {"NOM": 1, "ADJ": 1, "GEN": 1, "DAT_PRED": 1, "ABL_QUAL": 1, "ADV_ETAT": 1, "LIEU": 2, "DAT_POSS": 3,
        "ADV_MANIERE": 4}
Part, PT = enum("Part", ["AUCUN", "PPP", "PPP_DEPONENT", "GERONDIF", "PART_FUTUR"])
Lecture, LC = enum("Lecture", ["VERBALE", "ADJECTIVALE", "DOUTE"])
Tete, TT = enum("Tete", ["SUM", "PARTICIPE"] + PRED)
RelSum, RS = enum("RelSum", ["cop", "aux", "aux_pass", "tete"])


def cop_entree():
    e = {k: Bool("p_" + k) for k in PRED}
    e.update(part=Const("part", Part), lecture=Const("lecture", Lecture), oblig=Bool("obligatif"))
    return e


def cop_sortie(suffixe=""):
    return dict(tete=Const("tete" + suffixe, Tete), rel=Const("relsum" + suffixe, RelSum))


def part_adj(e):
    return And(e["part"] != PT["AUCUN"], e["lecture"] == LC["ADJECTIVALE"])


def cop_domaine(e):
    return And(
        Implies(e["part"] == PT["AUCUN"], And(e["lecture"] == LC["VERBALE"], Not(e["oblig"]))),
        Implies(e["oblig"], And(e["part"] == PT["GERONDIF"], e["lecture"] != LC["ADJECTIVALE"])),
        Implies(And(e["part"] == PT["GERONDIF"], Not(e["oblig"])), e["lecture"] == LC["ADJECTIVALE"]),
    )


def cop_domaine_minimal(e):
    """Pour les contradictions : au plus un prédicat candidat en plus du participe."""
    return And(cop_domaine(e), PbLe([(e[k], 1) for k in PRED], 1))


def cop_domaine_candidats(e):
    """Pour les trous : des candidats indépendants. Un génitif ou un ablatif complément d'un nom, un datif
    exigé par un adjectif ne sont pas candidats (COP-1) ; deux attributs de rang 1 indépendants ne se
    rencontrent donc qu'en adjectif (ou participe adjectival) et nom."""
    r1 = [e[k] for k in PRED if RANG[k] == 1] + [part_adj(e)]
    return And(cop_domaine(e),
               Or(PbLe([(x, 1) for x in r1], 1),
                  And(Or(e["ADJ"], part_adj(e)), e["NOM"], PbEq([(x, 1) for x in r1], 2))))


def regles_cop(ancienne):
    def cas_aux_pass(e):  # COP-3 et test 1 : parfait passif verbal ou douteux, périphrase obligative
        return Or(And(e["part"] == PT["PPP"], e["lecture"] != LC["ADJECTIVALE"]),
                  And(e["part"] == PT["GERONDIF"], e["oblig"]))

    def cas_aux(e):  # COP-3 : déponent, futur ; test 1 étendu à ces participes depuis le 15 décembre 2026
        p = Or(e["part"] == PT["PPP_DEPONENT"], e["part"] == PT["PART_FUTUR"])
        return p if ancienne else And(p, e["lecture"] != LC["ADJECTIVALE"])

    def a_predicat(e):  # COP-1 : « dès qu'il a un prédicat et qu'il n'est pas auxiliaire (COP-3) »
        p = Or([e[k] for k in PRED] + [part_adj(e)])
        return p if ancienne else And(p, Not(cas_aux_pass(e)), Not(cas_aux(e)))

    def r_cop1(e, s):
        tetes = Or([And(e[k], s["tete"] == TT[k]) for k in PRED] + [And(part_adj(e), s["tete"] == TT["PARTICIPE"])])
        return Implies(a_predicat(e), And(s["rel"] == RS["cop"], tetes))

    def r_rangs(e, s):  # COP-1, « Plusieurs candidats » : le premier dans l'ordre est le prédicat
        if ancienne:
            return BoolVal(True)
        c = []
        for k in PRED:
            plus_haut = [e[j] for j in PRED if RANG[j] < RANG[k]] + ([part_adj(e)] if RANG[k] > 1 else [])
            c.append(Implies(And(a_predicat(e), s["tete"] == TT[k]), Not(Or(plus_haut or [BoolVal(False)]))))
        return And(c)

    def r_adj_nom(e, s):  # COP-1 : « Entre un adjectif (ou un participe adjectival) et un nom accordés, l'adjectif »
        if ancienne:
            return BoolVal(True)
        return And(Implies(And(e["ADJ"], e["NOM"], a_predicat(e)), s["tete"] == TT["ADJ"]),
                   Implies(And(part_adj(e), e["NOM"], a_predicat(e)), s["tete"] == TT["PARTICIPE"]))

    def r_cop2(e, s):  # COP-2 : « sum n'est tête que s'il n'a aucun prédicat »
        return And(Implies(s["tete"] == TT["SUM"], Not(a_predicat(e))),
                   Implies(And(Not(a_predicat(e)), Not(cas_aux_pass(e)), Not(cas_aux(e))), s["tete"] == TT["SUM"]))

    def r_cop3(e, s):  # COP-3 : aux:pass ou aux, la forme verbale est la tête
        return And(Implies(cas_aux_pass(e), And(s["rel"] == RS["aux_pass"], s["tete"] == TT["PARTICIPE"])),
                   Implies(cas_aux(e), And(s["rel"] == RS["aux"], s["tete"] == TT["PARTICIPE"])))

    def r_arbre(e, s):  # sum est tête si et seulement s'il porte la relation de la proposition
        return (s["tete"] == TT["SUM"]) == (s["rel"] == RS["tete"])

    return [("COP-1", r_cop1), ("COP-1 rangs", r_rangs), ("COP-1 adjectif et nom", r_adj_nom), ("COP-2", r_cop2),
            ("COP-3", r_cop3), ("arbre", r_arbre)]


# ============================================================================================ Recherche
def toutes_sorties(valeurs):
    noms = list(valeurs)
    for combo in product(*[list(valeurs[n].values()) for n in noms]):
        yield dict(zip(noms, combo))


def lire(m, d):
    return {k: m.eval(v, model_completion=True) for k, v in d.items()}


def contradictions(entree, domaine, regles, valeurs_sortie, sortie):
    """Entrées pour lesquelles aucune sortie ne satisfait toutes les règles, avec le noyau des règles en cause."""
    e, s, trouves = entree(), Solver(), []
    s.add(domaine(e))
    for o in toutes_sorties(valeurs_sortie):       # pour toute sortie, une règle au moins est violée
        s.add(Not(And([r(e, o) for _, r in regles])))
    while s.check() == sat:
        v = lire(s.model(), e)
        c, o = Solver(), sortie()
        c.add([x == v[k] for k, x in e.items()])
        for nom, r in regles:
            c.assert_and_track(r(e, o), Bool(nom))
        assert c.check() == unsat
        trouves.append((v, sorted(str(x) for x in c.unsat_core())))
        s.add(Or([x != v[k] for k, x in e.items()]))
    return trouves


def trous(entree, domaine, regles, sortie, cle):
    """Entrées pour lesquelles deux sorties qui diffèrent sur `cle` satisfont toutes les règles."""
    e, o1, o2, s, trouves = entree(), sortie("_1"), sortie("_2"), Solver(), []
    s.add(domaine(e), And([r(e, o1) for _, r in regles]), And([r(e, o2) for _, r in regles]), o1[cle] != o2[cle])
    while s.check() == sat:
        m = s.model()
        v = lire(m, e)
        trouves.append((v, m.eval(o1[cle]), m.eval(o2[cle])))
        s.add(Or([x != v[k] for k, x in e.items()]))
    return trouves


def desaccords_verificateur(domaine, regles, verif):
    """Analyses conformes aux règles que scripts/verifier.py rejetterait."""
    e, o, s, trouves = det_entree(), det_sortie(), Solver(), []
    s.add(domaine(e), And([r(e, o) for _, r in regles]), Not(verif(e, o)))
    while s.check() == sat:
        m = s.model()
        trouves.append({**lire(m, e), **lire(m, o)})
        s.add(Or([x != m.eval(x, model_completion=True) for x in e.values()]))
    return trouves


# ============================================================================================ Affichage
def vrai(x):
    return str(x) == "True"


def decrire_det(v):
    adv = ", qui « comment »" if vrai(v["adv"]) else ""
    return f"{v['lex']} ({v['emploi']}, {v['fsem']}, accord={v['accord']}{adv})"


def decrire_cop(v):
    preds = [k for k in PRED if vrai(v[k])]
    part = "" if str(v["part"]) == "AUCUN" else f" + {v['part']} ({v['lecture']})"
    return "sum avec " + (", ".join(preds) or "aucun autre prédicat") + part


def rapport_contradictions(titre, trouves, decrire, n):
    print(f"\n{titre} : {len(trouves)} configuration(s)")
    groupes = {}
    for v, noyau in trouves:
        groupes.setdefault(tuple(noyau), []).append(decrire(v))
    for noyau, cas in groupes.items():
        print(f"  - {' + '.join(noyau)} ({len(cas)})")
        for c in sorted(set(cas))[:n]:
            print(f"      {c}")
    return len(trouves)


def rapport_liste(titre, cas, n):
    print(f"\n{titre} : {len(cas)} configuration(s)")
    for c in cas[:n]:
        print(f"      {c}")
    return len(cas)


def main():
    ancienne = "--ancienne" in sys.argv
    n = int(sys.argv[sys.argv.index("--exemples") + 1]) if "--exemples" in sys.argv else 5
    L = listes(ancienne)
    print("Norme avant le 15 décembre 2026, lue à la lettre" if ancienne else "Norme actuelle")
    print("DET-1 :", ", ".join(sorted(L["d1"])))
    print("DET-2 :", ", ".join(sorted(L["d2"])))
    print("DET-3 :", ", ".join(sorted(L["d3"]).__iter__()).replace("quis_qui", "quis, qui"))

    det_dom, det_reg = det_domaine(L), regles_det(ancienne)
    cop_reg = regles_cop(ancienne)
    total = 0
    total += rapport_contradictions(
        "DET, contradictions",
        contradictions(det_entree, det_dom, det_reg, dict(upos=UP, rel=RL, lem=LM), det_sortie), decrire_det, n)
    total += rapport_liste(
        "DET, catégorie non déterminée",
        [f"{decrire_det(v)} : {a} ou {b}" for v, a, b in trous(det_entree, det_dom, det_reg, det_sortie, "upos")], n)
    total += rapport_contradictions(
        "COP, contradictions",
        contradictions(cop_entree, cop_domaine_minimal, cop_reg, dict(tete=TT, rel=RS), cop_sortie), decrire_cop, n)
    total += rapport_liste(
        "COP, tête non déterminée",
        [f"{decrire_cop(v)} : {a} ou {b}" for v, a, b in trous(cop_entree, cop_domaine_candidats, cop_reg, cop_sortie,
                                                              "tete")], n)
    total += rapport_liste(
        "DET, analyses conformes aux règles que verifier.py rejette",
        [f"{decrire_det(v)} ⇒ {v['upos']} {v['rel']}" for v in
         desaccords_verificateur(det_dom, det_reg, regles_verificateur(L))], n)
    fondement = sorted(x for x in LEXEMES if ("op" in LEXEMES[x].split()) != (x in L["d3"]))
    total += rapport_liste("DET-3, liste fermée et opposition quid / quod en désaccord", fondement, n)

    print(f"\nTotal : {total}")
    return 1 if total and not ancienne else 0


if __name__ == "__main__":
    sys.exit(main())
