#!/usr/bin/env python3
"""Cherche avec le solveur Z3 des contradictions et des trous dans les règles de la norme.

Usage : python3 scripts/coherence.py [FAMILLE…] [--ancienne] [--exemples N]
        (demande le paquet z3-solver : pip install z3-solver)

Familles (toutes par défaut) :
  det-cop  DET-1 à DET-5 et COP-1 à COP-3 ;
  ptc      participe et formes en -nd- : PTC, ABS, GER, SUB-1/2 ;
  dat      datif : OBQ, AG-2, IMP-5, rangs de COP-1, VOC-5 ;
  par      coordonnants, connecteurs et particules : CO-2, CO-6, PAR, NEG-4/5, FOC, SUB-3.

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

--ancienne encode le texte des fiches avant les corrections du 15 décembre 2026 (commit 2ae8497 pour DET et
COP, fa9842a pour les autres familles), lu à la lettre : le solveur y retrouve les contradictions qui ont
motivé les corrections. Code de sortie :
1 si la norme actuelle présente une contradiction, un trou ou un désaccord. La priorité de GEN-1 est
appliquée : l'ablatif absolu et le substantivé ont leur règle propre.
"""
import sys
from itertools import product
from pathlib import Path

try:
    from z3 import EnumSort, Const, Bool, BoolVal, And, Or, Not, Implies, If, Solver, PbLe, PbEq, sat, unsat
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


def un(x, dico, noms):
    return Or([x == dico[n] for n in noms])


# ======================================================================== PTC : participe, forme en -nd-
# Un participe ou une forme en -nd- hors de sum (les périphrases relèvent de COP). Les tests de la fiche
# Participe sont des questions de sens : leurs réponses sont des entrées (t1, t2, dominant).
Forme, FO = enum("Forme", ["PRES", "PPP", "PPP_DEP", "FUT", "GDV", "GER"])
NomP, NO = enum("NomP", ["AUCUN", "SUJET", "OBJET", "ARG_AUTRE", "NON_ARG", "ABL_ABS", "ABL_SANS_NOM"])
Cadre, CA = enum("Cadre", ["CIRC", "NOM", "ADJ", "VERBE"])
UposP, UPP = enum("UposP", ["VERB", "ADJ", "NOUN"])
RelP, RLP = enum("RelP", ["acl", "amod", "advcl_pred", "advcl_abs", "advcl", "xcomp", "nominale", "fonction"])
NomRel, NR = enum("NomRel", ["aucun", "propre", "nsubj", "nsubj_pass"])
PARTICIPES = ["PRES", "PPP", "PPP_DEP", "FUT"]


def ptc_entree():
    # nom : le nom auquel la forme s'accorde, et sa place (argument du verbe principal ou non, ablatif absolu)
    # cadre : ce que complète une forme en -nd- (GER-4)
    return dict(forme=Const("forme", Forme), nom=Const("nom", NomP), cadre=Const("cadre", Cadre),
                t1=Bool("t1_relative"), t2=Bool("t2_circonstancielle"), dom=Bool("dominant"),
                lex=Bool("lexicalise"), subst=Bool("substantive"), subst_nom=Bool("entree_de_nom"))


def ptc_sortie(s=""):
    return dict(upos=Const("upos_p" + s, UposP), rel=Const("rel_p" + s, RelP), nomrel=Const("nomrel" + s, NomRel))


def ptc_domaine(e):
    f, n = e["forme"], e["nom"]
    part = un(f, FO, PARTICIPES)
    return And(
        Implies(f == FO["GER"], And(n == NO["AUCUN"], Not(e["dom"]), Not(e["t1"]), Not(e["t2"]))),
        Implies(f == FO["GDV"], un(n, NO, ["SUJET", "OBJET", "ARG_AUTRE", "NON_ARG"])),   # GER, test : accordé
        Implies(e["cadre"] == CA["VERBE"], Or(f == FO["GER"], n == NO["OBJET"])),        # curo pontem faciendum
        Implies(part, e["cadre"] == CA["CIRC"]),                                          # le cadre ne sert qu'à GER-4
        Implies(e["lex"], un(f, FO, ["PRES", "PPP"])),                                    # doctus, patiens
        Implies(e["subst_nom"], e["subst"]),
        Implies(e["subst"], And(part, n == NO["AUCUN"], Not(e["dom"]), Not(e["t1"]), Not(e["t2"]))),
        Implies(n == NO["AUCUN"], Not(e["t1"])),                                          # pas de nom à restreindre
        Implies(e["dom"], And(part, un(n, NO, ["SUJET", "OBJET", "ARG_AUTRE", "NON_ARG"]))),
        Implies(un(n, NO, ["ABL_ABS", "ABL_SANS_NOM"]), And(part, Not(e["t1"]))),
    )


def regles_ptc(ancienne):
    corrige = not ancienne   # texte corrigé le 15 décembre 2026
    def part(e):
        return un(e["forme"], FO, PARTICIPES)

    def absolu(e):
        return un(e["nom"], NO, ["ABL_ABS", "ABL_SANS_NOM"])

    def soumis_tests(e):   # GEN-1 : l'ablatif absolu (ABS) et le substantivé (PTC-4, SUB) ont leur règle propre
        base = And(part(e), Not(e["subst"]), Not(absolu(e)))
        return And(base, Not(e["dom"])) if corrige else base       # depuis le 15 décembre 2026 : test 0, le participe dominant

    def epithete(e):       # tests 1 et 3
        return Or(e["t1"], And(Not(e["t2"]), e["nom"] == NO["NON_ARG"]))

    def predicatif(e):     # tests 2 et 4
        # depuis le 15 décembre 2026 : test 4 pour tout nom argument, et pour le sujet non exprimé
        doute = un(e["nom"], NO, ["SUJET", "OBJET", "ARG_AUTRE", "AUCUN"] if corrige else ["SUJET", "OBJET"])
        return And(Not(e["t1"]), Or(e["t2"], And(e["nom"] != NO["NON_ARG"], doute)))

    def r_ptc1(e, s):      # PTC-1 : acl ; « un participe lexicalisé ADJ (PTC-5) est amod » (autrefois « jamais en amod »)
        rel = Or(And(s["upos"] == UPP["VERB"], s["rel"] == RLP["acl"]),
                 And(s["upos"] == UPP["ADJ"], s["rel"] == RLP["amod"])) if corrige else s["rel"] == RLP["acl"]
        return Implies(And(soumis_tests(e), epithete(e)), And(rel, s["nomrel"] == NR["propre"]))

    def r_ptc2(e, s):      # PTC-2 : advcl:pred du verbe principal
        return Implies(And(soumis_tests(e), predicatif(e)), s["rel"] == RLP["advcl_pred"])

    def r_ptc3(e, s):      # PTC-3 : tête du groupe, le nom nsubj:pass, le groupe prend la relation du nom
        # depuis le 15 décembre 2026 : nsubj:pass ou nsubj selon la voix, comme ABS-2
        sujet = un(s["nomrel"], NR, ["nsubj", "nsubj_pass"]) if corrige else s["nomrel"] == NR["nsubj_pass"]
        return Implies(And(part(e), e["dom"], Not(absolu(e))), And(s["rel"] == RLP["nominale"], sujet))

    def r_ptc4(e, s):
        return Implies(e["subst"], s["rel"] == RLP["fonction"])

    def r_ptc5(e, s):      # PTC-5 (le substantivé relève de SUB-1 par le renvoi de PTC-4 : GEN-1)
        return Implies(And(part(e), Not(e["subst"])), And(Implies(e["lex"], s["upos"] == UPP["ADJ"]),
                                                          Implies(Not(e["lex"]), s["upos"] == UPP["VERB"])))

    def r_sub(e, s):       # SUB-1, SUB-2
        return And(Implies(e["subst_nom"], s["upos"] == UPP["NOUN"]),
                   Implies(And(e["subst"], Not(e["subst_nom"])),
                           And(Implies(e["lex"], s["upos"] == UPP["ADJ"]),
                               Implies(Not(e["lex"]), s["upos"] == UPP["VERB"]))))

    def r_abs(e, s):       # ABS-1, ABS-2, ABS-3
        passif = e["forme"] == FO["PPP"]
        return And(Implies(absolu(e), s["rel"] == RLP["advcl_abs"]),
                   Implies(And(e["nom"] == NO["ABL_ABS"], passif), s["nomrel"] == NR["nsubj_pass"]),
                   Implies(And(e["nom"] == NO["ABL_ABS"], Not(passif)), s["nomrel"] == NR["nsubj"]))

    def r_ger1(e, s):
        return Implies(un(e["forme"], FO, ["GDV", "GER"]), s["upos"] == UPP["VERB"])

    def r_ger2(e, s):      # GER-2 : l'adjectif verbal accordé est la tête, le nom nsubj:pass
        cond = e["forme"] == FO["GDV"]
        if corrige:        # depuis le 15 décembre 2026 : sauf argument d'un verbe (GER-4)
            cond = And(cond, e["cadre"] != CA["VERBE"])
        return Implies(cond, s["nomrel"] == NR["nsubj_pass"])

    def r_ger4(e, s):      # GER-4 : relation du groupe
        nd = un(e["forme"], FO, ["GDV", "GER"])
        c = e["cadre"]
        return Implies(nd, And(Implies(c == CA["CIRC"], s["rel"] == RLP["advcl"]),
                               Implies(c == CA["NOM"], s["rel"] == RLP["acl"]),
                               Implies(c == CA["ADJ"], s["rel"] == RLP["xcomp"]),
                               Implies(c == CA["VERBE"], s["rel"] == RLP["xcomp"]),
                               Implies(And(c == CA["VERBE"], e["forme"] == FO["GDV"]), s["nomrel"] == NR["propre"])))

    def r_or(e, s):        # corpus d'or (ptc-05 : doctus ADJ amod) et verifier.py (PTC-1 : un VERB n'est pas amod)
        return And(Implies(s["upos"] == UPP["VERB"], s["rel"] != RLP["amod"]),
                   Implies(And(s["upos"] == UPP["ADJ"], s["rel"] != RLP["fonction"], e["nom"] != NO["AUCUN"],
                               Not(absolu(e)), s["nomrel"] == NR["propre"], s["rel"] != RLP["advcl_pred"]),
                           s["rel"] == RLP["amod"]))

    def r_voix(e, s):      # ABS-2 et COP-3 : le déponent est actif ; nsubj:pass seulement sous une forme passive
        passif = un(e["forme"], FO, ["PPP", "GDV"])
        return And(Implies(s["nomrel"] == NR["nsubj_pass"], passif), Implies(s["nomrel"] == NR["nsubj"], Not(passif)))

    def part_ou_adj(e):
        return Not(un(e["forme"], FO, ["GDV", "GER"]))

    def r_arbre(e, s):
        sans_nom = un(e["nom"], NO, ["AUCUN", "ABL_SANS_NOM"])
        return And(sans_nom == (s["nomrel"] == NR["aucun"]),
                   # un participe épithète ou prédicatif laisse au nom sa fonction ; une forme en -nd- acl
                   # complète un autre nom (pacis petendae causa) et peut avoir son sujet
                   Implies(And(un(s["rel"], RLP, ["acl", "amod", "advcl_pred"]), part_ou_adj(e)),
                           un(s["nomrel"], NR, ["propre", "aucun"])),
                   Implies(s["rel"] == RLP["nominale"], un(s["nomrel"], NR, ["nsubj", "nsubj_pass"])),
                   Implies(s["rel"] == RLP["fonction"], e["subst"]))

    regles = [("PTC-1", r_ptc1), ("PTC-2", r_ptc2), ("PTC-3", r_ptc3), ("PTC-4", r_ptc4), ("PTC-5", r_ptc5),
              ("SUB-1/2", r_sub), ("ABS-1/2/3", r_abs), ("GER-1", r_ger1), ("GER-2", r_ger2), ("GER-4", r_ger4),
              ("or et verifier.py", r_or), ("arbre", r_arbre)]
    return regles + [("voix (ABS-2, COP-3)", r_voix)]


# ============================================================================================== DAT
# Un datif et son contexte. Les sens (agent, argument, possession…) sont des entrées : la norme les
# distingue par ses tests (AG, OBQ), et le modèle vérifie ce qu'elle fait de chacun.
CtxD, CD = enum("CtxD", ["COPULE", "LIEU_SUM", "SUM_SEUL", "GDV_SUM", "PPP_SUM", "IMPERS", "VERBE", "INTERJ"])
SensD, SD = enum("SensD", ["AGENT", "ARG_VERBE", "ARG_ADJ", "POSSESSION", "PREDICATIF", "LIBRE"])
RelD, RD = enum("RelD", ["tete", "obl", "obl_arg", "obl_agent", "iobj"])


def dat_entree():
    return dict(ctx=Const("contexte", CtxD), sens=Const("sens", SensD))


def dat_sortie(s=""):
    return dict(rel=Const("rel_d" + s, RelD))


def dat_domaine(e):
    c, s = e["ctx"], e["sens"]
    return And(
        Implies(s == SD["AGENT"], un(c, CD, ["GDV_SUM", "PPP_SUM", "IMPERS"])),   # mihi deliberatum est
        Implies(s == SD["ARG_VERBE"], un(c, CD, ["VERBE", "PPP_SUM", "IMPERS"])),  # mihi persuasum est
        Implies(s == SD["ARG_ADJ"], c == CD["COPULE"]),                            # mihi carus est
        Implies(s == SD["POSSESSION"], un(c, CD, ["COPULE", "LIEU_SUM", "SUM_SEUL"])),
        Implies(s == SD["PREDICATIF"], un(c, CD, ["SUM_SEUL", "LIEU_SUM"])),       # le datif est l'attribut
        Implies(c == CD["INTERJ"], s == SD["LIBRE"]),                              # uae uictis
    )


def regles_dat(ancienne):
    corrige = not ancienne
    def r_obq1(e, s):      # OBQ-1, OBQ-2 : datif exigé par le verbe, destinataire : obl:arg ; jamais iobj
        return And(Implies(e["sens"] == SD["ARG_VERBE"], s["rel"] == RD["obl_arg"]), s["rel"] != RD["iobj"])

    def r_obq3(e, s):      # OBQ-3 : datif libre obl ; datif de possession avec sum : le prédicat
        poss = e["sens"] == SD["POSSESSION"]
        if corrige:        # depuis le 15 décembre 2026 : prédicat s'il n'y a pas de candidat de rang supérieur (COP-1), sinon obl
            poss_rel = If(e["ctx"] == CD["SUM_SEUL"], RD["tete"], RD["obl"])
            return And(Implies(e["sens"] == SD["LIBRE"], s["rel"] == RD["obl"]), Implies(poss, s["rel"] == poss_rel))
        return And(Implies(e["sens"] == SD["LIBRE"], s["rel"] == RD["obl"]), Implies(poss, s["rel"] == RD["tete"]))

    def r_obq4(e, s):
        return Implies(e["sens"] == SD["ARG_ADJ"], s["rel"] == RD["obl_arg"])

    def r_ag2(e, s):       # AG-2 : datif d'agent avec l'adjectif verbal et avec le parfait passif
        return Implies(e["sens"] == SD["AGENT"], s["rel"] == RD["obl_agent"])

    def r_imp5(e, s):      # IMP-5 : « Le datif est obl:arg » ; depuis le 15 décembre 2026 : le datif exigé par le verbe
        cond = e["ctx"] == CD["IMPERS"]
        if corrige:
            cond = And(cond, e["sens"] == SD["ARG_VERBE"])
        return Implies(cond, s["rel"] == RD["obl_arg"])

    def r_cop1(e, s):      # COP-1, plusieurs candidats : rang 1 (dont le datif prédicatif) > lieu > possession
        poss = e["sens"] == SD["POSSESSION"]
        return And(Implies(e["sens"] == SD["PREDICATIF"], s["rel"] == RD["tete"]),
                   Implies(And(poss, e["ctx"] == CD["SUM_SEUL"]), s["rel"] == RD["tete"]),
                   Implies(And(poss, un(e["ctx"], CD, ["COPULE", "LIEU_SUM"])), s["rel"] != RD["tete"]),
                   Implies(s["rel"] == RD["tete"], Or(e["sens"] == SD["PREDICATIF"], poss)))

    def r_cop3(e, s):      # COP-3 : sum auxiliaire ; un datif dépend de la forme verbale et n'est pas prédicat
        return Implies(un(e["ctx"], CD, ["GDV_SUM", "PPP_SUM", "IMPERS"]), s["rel"] != RD["tete"])

    def r_voc5(e, s):
        return Implies(e["ctx"] == CD["INTERJ"], s["rel"] == RD["obl"])

    return [("OBQ-1/2", r_obq1), ("OBQ-3", r_obq3), ("OBQ-4", r_obq4), ("AG-2", r_ag2), ("IMP-5", r_imp5),
            ("COP-1 rangs", r_cop1), ("COP-3", r_cop3), ("VOC-5", r_voc5)]


# ============================================================================================== PAR
# Coordonnants, connecteurs et particules d'emphase : un mot et son emploi.
USAGES = {   # emplois possibles de chaque mot
    "et": "COORD PAIRE_1 PHRASE FOCAL", "uel": "COORD PAIRE_1 PHRASE FOCAL", "aut": "COORD PAIRE_1 PHRASE",
    "nec": "COORD PAIRE_1 PHRASE PAS_MEME", "sed": "COORD PHRASE", "uerum": "COORD PHRASE", "ceterum": "PHRASE",
    "quidem": "POSTPOSE NE_QUIDEM_SEPARE NE_QUIDEM_CONTIGU", "uero": "POSTPOSE APRES_COORD REPONSE",
    "enim": "POSTPOSE APRES_COORD", "igitur": "POSTPOSE PHRASE", "tamen": "ADVERBE APRES_COORD",
    "etiam": "FOCAL APRES_COORD", "quoque": "FOCAL", "solum": "FOCAL",
}
# COORD : un conjoint de même fonction précède ; PAIRE_1 : premier terme de et… et, uel… uel, aut… aut,
# nec… nec ; PHRASE : ouvre une phrase reliée à la précédente ; FOCAL : « aussi, même », « seulement » ;
# POSTPOSE : en deuxième position ; APRES_COORD : après un coordonnant (sed uero, sed etiam, sed tamen) ;
# REPONSE : uero seul ; PAS_MEME : nec « pas même » ; NE_QUIDEM_* : quidem de ne… quidem
LexQ, LQ = enum("LexQ", list(USAGES))
Usage, US = enum("Usage", sorted({u for v in USAGES.values() for u in v.split()}))
UposQ, UQ = enum("UposQ", ["CCONJ", "PART", "ADV"])
RelQ, RQ = enum("RelQ", ["cc", "discourse", "advmod", "advmod_emph", "advmod_neg", "fixed"])


def par_entree():
    return dict(lex=Const("mot", LexQ), usage=Const("emploi", Usage))


def par_sortie(s=""):
    return dict(upos=Const("upos_q" + s, UposQ), rel=Const("rel_q" + s, RelQ))


def par_domaine(e):
    return Or([And(e["lex"] == LQ[l], un(e["usage"], US, u.split())) for l, u in USAGES.items()])


def regles_par(ancienne):
    corrige = not ancienne
    def mot(e, *ls):
        return un(e["lex"], LQ, ls)

    def emploi(e, *us):
        return un(e["usage"], US, us)

    def cc(s):
        return And(s["upos"] == UQ["CCONJ"], s["rel"] == RQ["cc"])

    def r_co2(e, s):       # CO-2, CO-6 : coordonnant, le premier terme d'une paire compris
        return Implies(And(mot(e, "et", "aut", "uel", "sed", "nec"), emploi(e, "COORD", "PAIRE_1")), cc(s))

    def r_par1(e, s):      # PAR-1 : coordonnants entre deux phrases, uerum et ceterum compris
        return Implies(And(mot(e, "et", "aut", "uel", "sed", "nec", "uerum", "ceterum"), emploi(e, "PHRASE", "COORD")),
                       cc(s))

    def r_neg5(e, s):      # NEG-5 : nec CCONJ ; « pas même » : advmod:neg
        return Implies(mot(e, "nec"), And(s["upos"] == UQ["CCONJ"],
                                          Implies(emploi(e, "PAS_MEME"), s["rel"] == RQ["advmod_neg"])))

    def r_par2(e, s):      # PAR-2 : connecteurs PART discourse, jamais cc ni advmod ; uero ADV advmod hors connecteur
        disc = And(s["upos"] == UQ["PART"], s["rel"] == RQ["discourse"])
        return And(Implies(And(mot(e, "enim", "igitur"), emploi(e, "POSTPOSE", "APRES_COORD", "PHRASE")), disc),
                   Implies(And(mot(e, "quidem"), emploi(e, "POSTPOSE", "NE_QUIDEM_SEPARE")), disc),
                   Implies(And(mot(e, "uero"), emploi(e, "POSTPOSE")), disc),
                   Implies(And(mot(e, "uero"), emploi(e, "REPONSE", "APRES_COORD")),
                           And(s["upos"] == UQ["ADV"], s["rel"] == RQ["advmod"])))

    def r_neg4(e, s):      # NEG-4 : ne quidem en contact : quidem fixed
        return Implies(And(mot(e, "quidem"), emploi(e, "NE_QUIDEM_CONTIGU")),
                       And(s["upos"] == UQ["PART"], s["rel"] == RQ["fixed"]))

    def r_par4(e, s):
        return Implies(mot(e, "tamen"), And(s["upos"] == UQ["ADV"], s["rel"] == RQ["advmod"]))

    def r_foc(e, s):       # FOC-1, FOC-2, FOC-5, test 2 : et, uel sans conjoint avant eux : focalisants
        sans_conjoint = emploi(e, "FOCAL") if corrige else emploi(e, "FOCAL", "PAIRE_1")
        foc = Or(And(mot(e, "et", "uel"), sans_conjoint), And(mot(e, "etiam", "solum"), emploi(e, "FOCAL", "APRES_COORD")))
        return And(Implies(foc, And(s["upos"] == UQ["ADV"], s["rel"] == RQ["advmod_emph"])),
                   Implies(mot(e, "quoque"), And(s["upos"] == UQ["PART"], s["rel"] == RQ["advmod_emph"])))

    def r_sub3(e, s):      # SUB-3 : « ceterum « du reste » (ADV) » ; depuis le 15 décembre 2026 : renvoi à PAR-1
        return BoolVal(True) if corrige else Implies(mot(e, "ceterum"), s["upos"] == UQ["ADV"])

    def r_par7(e, s):      # PAR-7 : liste fermée des PART
        return Implies(s["upos"] == UQ["PART"], mot(e, "quidem", "uero", "enim", "igitur", "quoque"))

    return [("CO-2/CO-6", r_co2), ("PAR-1", r_par1), ("NEG-5", r_neg5), ("PAR-2", r_par2), ("NEG-4", r_neg4),
            ("PAR-4", r_par4), ("FOC (test 2)", r_foc), ("SUB-3", r_sub3), ("PAR-7", r_par7)]


def verificateur_par(e, s):
    """Les contrôles de scripts/verifier.py sur ces mots."""
    def mot(*ls):
        return un(e["lex"], LQ, [l for l in ls if l in USAGES])
    return And(
        Implies(And(mot(*verifier.CONNECTEURS), s["rel"] == RQ["cc"]), BoolVal(False)),
        Implies(mot(*verifier.PARTICULES), Or(s["upos"] == UQ["PART"])),
        Implies(mot("uero"), Or(And(s["upos"] == UQ["PART"], s["rel"] == RQ["discourse"]),
                                And(s["upos"] == UQ["ADV"], s["rel"] == RQ["advmod"]), s["rel"] == RQ["fixed"])),
        Implies(mot("ceterum"), And(s["upos"] == UQ["CCONJ"], s["rel"] == RQ["cc"])),
        Implies(And(mot(*verifier.EMPHASE), s["upos"] == UQ["ADV"]), Not(un(s["rel"], RQ, ["advmod", "discourse"]))),
    )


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


def desaccords_verificateur(domaine, regles, verif, entree=det_entree, sortie=det_sortie):
    """Analyses conformes aux règles que scripts/verifier.py rejetterait."""
    e, o, s, trouves = entree(), sortie(), Solver(), []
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


def decrire_ptc(v):
    traits = [k for k in ("t1", "t2", "dom", "lex", "subst", "subst_nom") if vrai(v[k])]
    cadre = f", cadre {v['cadre']}" if str(v["forme"]) in ("GDV", "GER") else ""
    return f"{v['forme']}, nom {v['nom']}{cadre}" + (f" [{' '.join(traits)}]" if traits else "")


def decrire_dat(v):
    return f"datif {v['sens']} dans {v['ctx']}"


def decrire_par(v):
    return f"{v['lex']} {v['usage']}"


def famille_det_cop(ancienne, n):
    L = listes(ancienne)
    print("DET-1 :", ", ".join(sorted(L["d1"])))
    print("DET-2 :", ", ".join(sorted(L["d2"])))
    print("DET-3 :", ", ".join(sorted(L["d3"])).replace("quis_qui", "quis, qui"))
    det_dom, det_reg = det_domaine(L), regles_det(ancienne)
    cop_reg = regles_cop(ancienne)
    total = 0
    total += rapport_contradictions(
        "DET, contradictions",
        contradictions(det_entree, det_dom, det_reg, dict(upos=UP, rel=RL, lem=LM), det_sortie), decrire_det, n)
    total += rapport_liste(
        "DET, catégorie non déterminée",
        [f"{decrire_det(v)} : {a} ou {b}" for v, a, b in trous(det_entree, det_dom, det_reg, det_sortie, "upos")], n)
    total += rapport_liste(
        "DET, analyses conformes aux règles que verifier.py rejette",
        [f"{decrire_det(v)} ⇒ {v['upos']} {v['rel']}" for v in
         desaccords_verificateur(det_dom, det_reg, regles_verificateur(L))], n)
    fondement = sorted(x for x in LEXEMES if ("op" in LEXEMES[x].split()) != (x in L["d3"]))
    total += rapport_liste("DET-3, liste fermée et opposition quid / quod en désaccord", fondement, n)
    total += rapport_contradictions(
        "COP, contradictions",
        contradictions(cop_entree, cop_domaine_minimal, cop_reg, dict(tete=TT, rel=RS), cop_sortie), decrire_cop, n)
    total += rapport_liste(
        "COP, tête non déterminée",
        [f"{decrire_cop(v)} : {a} ou {b}" for v, a, b in trous(cop_entree, cop_domaine_candidats, cop_reg, cop_sortie,
                                                              "tete")], n)
    return total


def famille(nom, entree, domaine, regles, valeurs, sortie, cles, decrire, n, verif=None):
    total = rapport_contradictions(f"{nom}, contradictions",
                                   contradictions(entree, domaine, regles, valeurs, sortie), decrire, n)
    for cle in cles:
        total += rapport_liste(f"{nom}, {cle} non déterminé",
                               [f"{decrire(v)} : {a} ou {b}" for v, a, b in trous(entree, domaine, regles, sortie, cle)],
                               n)
    if verif is not None:
        total += rapport_liste(f"{nom}, analyses conformes aux règles que verifier.py rejette",
                               [f"{decrire(v)} ⇒ " + " ".join(str(v[k]) for k in valeurs) for v in
                                desaccords_verificateur(domaine, regles, verif, entree, sortie)], n)
    return total


def famille_ptc(ancienne, n):
    return famille("PTC", ptc_entree, ptc_domaine, regles_ptc(ancienne), dict(upos=UPP, rel=RLP, nomrel=NR),
                   ptc_sortie, ["upos", "rel", "nomrel"], decrire_ptc, n)


def famille_dat(ancienne, n):
    return famille("DAT", dat_entree, dat_domaine, regles_dat(ancienne), dict(rel=RD), dat_sortie, ["rel"],
                   decrire_dat, n)


def famille_par(ancienne, n):
    return famille("PAR", par_entree, par_domaine, regles_par(ancienne), dict(upos=UQ, rel=RQ), par_sortie,
                   ["upos", "rel"], decrire_par, n, verif=verificateur_par)


FAMILLES = {"det-cop": "DET et COP", "ptc": "participe et formes en -nd- (PTC, ABS, GER, SUB)",
            "dat": "datif (OBQ, AG-2, IMP-5, COP-1, VOC-5)", "par": "coordonnants et particules (CO, PAR, NEG, FOC)"}


def main():
    ancienne = "--ancienne" in sys.argv
    n = int(sys.argv[sys.argv.index("--exemples") + 1]) if "--exemples" in sys.argv else 5
    noms = [a for a in sys.argv[1:] if a in FAMILLES] or list(FAMILLES)
    print("Norme avant les corrections du 15 décembre 2026, lue à la lettre" if ancienne else "Norme actuelle")
    total = 0
    for f in noms:
        print(f"\n=== {FAMILLES[f]}")
        if f == "det-cop":
            total += famille_det_cop(ancienne, n)
        else:
            total += {"ptc": famille_ptc, "dat": famille_dat, "par": famille_par}[f](ancienne, n)
    print(f"\nTotal : {total}")
    return 1 if total and not ancienne else 0


if __name__ == "__main__":
    sys.exit(main())
