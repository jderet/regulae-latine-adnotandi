#!/usr/bin/env python3
"""Cherche avec le solveur Z3 des contradictions et des trous dans les règles de la norme.

Usage : python3 scripts/coherence.py [FAMILLE…] [--ancienne] [--exemples N]
        (demande le paquet z3-solver : pip install z3-solver)

Familles (toutes par défaut) :
  det-cop  DET-1 à DET-5 et COP-1 à COP-3 ;
  ptc      participe et formes en -nd- : PTC, ABS, GER, SUB-1/2 ;
  dat      datif : OBQ, AG-2, IMP-5, rangs de COP-1, VOC-5 ;
  par      coordonnants, connecteurs et particules : CO-2, CO-6, PAR, NEG-4/5, FOC, SUB-3 ;
  prop     propositions subordonnées : ACI, UT, QQ, INT-5, REL-2/5, CN, IMP-1/5, MOD-3, OR ;
  acc      accusatif : OBQ-1/7, LT, DA, OC, IMP-3, ACI, INT-10 ;
  mots     subordonnants et mots à plusieurs emplois : quam, ut, cum, quo, ubi, quod, ne, si, licet… ;
  cmp      comparaison : CMP, COR, CIR-5 ;
  pred     prédicat secondaire, attribut, apposition : PRD, NOM-3 à 5, OC ;
  adv      adverbes de temps et de lieu : LT-3, PRE-4, CIR-2 à 5, CO-6, INT-1, COR-6 ;
  neg      négation : NEG-1 à 6, NEG-10 ;
  ell      ellipse : ELL, CMP-2/3, COR-2, CIR-6, NEG-7 ;
  intj     interjections et formules : VOC-3 à 6, MOD-1 à 3, OR-4 ;
  num      nombres : NUM, DET-4, PRE-4, NOM-6 ;
  ag       agent et compléments voisins : AG, OBQ, IMP-5 ;
  mes      étendue d'espace et de temps : LT-1/2/5, NUM-7, IMP-8, OBQ-4, CMP-6 ;
  rc       fonction de la relative : REL-1/2, PRD-1, NOM-7, CN-3 ;
  reg      verbes d'enseignement et de demande : DA-1/2/4, OBQ-1 ;
  met      verbes météorologiques : IMP-6 ;
  quin     quin après une principale niée : QQ-5, IMP-1 ;
  jux      termes juxtaposés ou coordonnés : CO-1/2/5/7/8, NOM-3, PAR-5.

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
COP, fa9842a pour ptc, dat et par), du 20 décembre 2026 (prop, cmp, adv, neg, ell, num, ag, usus) et du 21 décembre 2026 (fix,
punct, pos, foc, sup, cat) et du 22 décembre 2026 (mes, rc, reg, met, quin, jux ; verif juge verifier.py, qui n'a pas de version ancienne), lu à la lettre (acc, mots, pred et intj n'ont pas changé) : le solveur y retrouve les contradictions qui ont
motivé les corrections. Code de sortie :
1 si la norme actuelle présente une contradiction, un trou ou un désaccord. La priorité de GEN-1 est
appliquée : l'ablatif absolu et le substantivé ont leur règle propre.
"""
import sys
from itertools import product
from pathlib import Path

try:
    from z3 import String, StringVal, EnumSort, Const, Bool, BoolVal, And, Or, Not, Implies, If, Sum, Solver, PbLe, PbEq, sat, unsat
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
    "quisquam": "iq op",              # cuiquam homini (§ 11.27)
    "quisquis": "iq re op",           # quoquo modo (II, § 18.33)
    "nemo": "op",                     # nemo homo (§ 11.27)
    "aliquot": "", "complures": "", "qualiscumque": "iq re",
    "quis_qui": "it re iq op",        # quis / qui, quid / quod
    "aliquis": "iq op",               # aliquid / aliquod
    "quispiam": "iq op",              # quippiam / quodpiam
    "unus": "",
}
# Listes de la norme avant le 15 décembre 2026, pour --ancienne
ANCIENNES = {"DET": {"hic", "ipse", "uter", "qualis", "quantus", "quicumque", "quidam", "quisque", "unusquisque",
                     "quilibet", "quiuis"},
             "PRON": {"ego", "nihil", "quisquam", "nemo"},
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

    def cas_aux(e):  # COP-3 et LD-4, test 2 : déponent, futur, toujours verbaux avec sum (22 décembre 2026)
        return Or(e["part"] == PT["PPP_DEPONENT"], e["part"] == PT["PART_FUTUR"])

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
RelP, RLP = enum("RelP", ["acl", "amod", "advcl_pred", "advcl_abs", "advcl", "xcomp", "ccomp", "nominale", "proposition",
                             "fonction"])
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
        # depuis le 22 décembre 2026 : une proposition (advcl, csubj, ccomp, acl), et non la relation du nom (GEN-11)
        rel = RLP["proposition"] if corrige else RLP["nominale"]
        return Implies(And(part(e), e["dom"], Not(absolu(e))), And(s["rel"] == rel, sujet))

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
                               # depuis le 22 décembre 2026 : ccomp de l'adjectif si l'adjectif verbal a son sujet (CN-2)
                               Implies(c == CA["ADJ"], s["rel"] == (If(e["forme"] == FO["GDV"], RLP["ccomp"], RLP["xcomp"])
                                                                    if corrige else RLP["xcomp"])),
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
                   Implies(un(s["rel"], RLP, ["nominale", "proposition"]), un(s["nomrel"], NR, ["nsubj", "nsubj_pass"])),
                   Implies(s["rel"] == RLP["fonction"], e["subst"]))

    def r_gen11(e, s):     # GEN-11 : un sujet propre exclut xcomp et les relations nominales ; xcomp n'en a pas
        if ancienne:
            return BoolVal(True)
        return Implies(un(s["nomrel"], NR, ["nsubj", "nsubj_pass"]), Not(un(s["rel"], RLP, ["xcomp", "nominale", "fonction"])))

    regles = [("PTC-1", r_ptc1), ("PTC-2", r_ptc2), ("PTC-3", r_ptc3), ("PTC-4", r_ptc4), ("PTC-5", r_ptc5),
              ("SUB-1/2", r_sub), ("ABS-1/2/3", r_abs), ("GER-1", r_ger1), ("GER-2", r_ger2), ("GER-4", r_ger4),
              ("or et verifier.py", r_or), ("arbre", r_arbre), ("GEN-11", r_gen11)]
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

    def r_neg5(e, s):      # NEG-5 : nec CCONJ ; « pas même » : advmod:neg, PART depuis le 22 décembre 2026
        pas_meme = UQ["CCONJ"] if ancienne else UQ["PART"]
        return Implies(mot(e, "nec"), And(s["upos"] == If(emploi(e, "PAS_MEME"), pas_meme, UQ["CCONJ"]),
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
        return Implies(s["upos"] == UQ["PART"], Or(mot(e, "quidem", "uero", "enim", "igitur", "quoque"),
                                                   And(mot(e, "nec"), emploi(e, "PAS_MEME"))))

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


# ============================================================================================= PROP
# Une proposition subordonnée, ce qui la régit et sa fonction : quelle relation reçoit-elle ?
TypeP, TP = enum("TypeP", ["INF", "ACI", "NOM_INF", "UT", "QUOD", "INTERR", "REL_AUTONOME", "SUBJ_NU", "DIRECT"])
# INF : infinitif sans accusatif ; SUBJ_NU : subjonctif sans subordonnant (fac uenias) ; DIRECT : discours direct
TeteP, TE = enum("TeteP", ["VERBE", "VERBE_PASSIF", "IMPERSONNEL", "SUM_PRED", "SUM_SEUL", "COPULATIF", "NOM",
                           "ADJ", "ADVERBE"])
# SUM_PRED : nom ou adjectif prédicat de sum sans sujet propre (facile est, tempus est) ; SUM_SEUL : sum sans
# prédicat (hoc est quod uolo : le sujet est hoc) ; COPULATIF : fio, uideor, maneo
FonctionP, FP = enum("FonctionP", ["ARG", "SUJET", "CIRC", "ATTRIBUT"])
ClasseV, CV = enum("ClasseV", ["ORDINAIRE", "VOLONTE", "PAROLE"])   # VOLONTE : patior, uolo, nolo, malo, cupio
RelPr, RP = enum("RelPr", ["ccomp", "csubj", "csubj_pass", "xcomp", "acl", "advcl", "ccomp_relcl", "csubj_relcl",
                           "advcl_relcl", "xcomp_relcl", "acl_relcl", "ccomp_reported", "csubj_reported", "tete"])


def prop_entree():
    # meme_sujet : l'infinitif a pour sujet celui du verbe principal (ou de l'adjectif) ;
    # annonce : un pronom de la principale annonce la proposition (hoc… quod, id… ut)
    return dict(type=Const("type", TypeP), tete=Const("tete", TeteP), fonction=Const("fonction", FonctionP),
                classe=Const("classe", ClasseV), meme_sujet=Bool("meme_sujet"), annonce=Bool("annonce"))


def prop_sortie(s=""):
    return dict(rel=Const("rel_pr" + s, RelPr))


def prop_domaine(e):
    t, h, f = e["type"], e["tete"], e["fonction"]
    return And(
        Implies(h == TE["IMPERSONNEL"], f == FP["SUJET"]),
        Implies(h == TE["SUM_PRED"], f == FP["SUJET"]),                      # CN-4 : sans sujet propre
        Implies(un(h, TE, ["NOM", "ADJ", "ADVERBE"]), f == FP["ARG"]),       # complément du nom, de l'adjectif
        Implies(h == TE["ADVERBE"], un(t, TP, ["INF", "UT"])),                # CN-5 : apte ad dicendum, satis ut
        Implies(f == FP["ATTRIBUT"], un(h, TE, ["SUM_SEUL", "COPULATIF"])),
        Implies(h == TE["SUM_SEUL"], And(f == FP["ATTRIBUT"], t == TP["REL_AUTONOME"])),
        Implies(h == TE["COPULATIF"], And(f == FP["ATTRIBUT"], t == TP["REL_AUTONOME"])),
        Implies(e["meme_sujet"], And(t == TP["INF"], un(h, TE, ["VERBE", "ADJ"]))),
        Implies(t == TP["NOM_INF"], And(h == TE["VERBE_PASSIF"], f == FP["SUJET"])),   # dicitur esse
        Implies(t == TP["DIRECT"], And(un(h, TE, ["VERBE", "VERBE_PASSIF"]), e["classe"] == CV["PAROLE"],
                                       f != FP["CIRC"])),
        Implies(e["classe"] == CV["PAROLE"], un(h, TE, ["VERBE", "VERBE_PASSIF"])),
        Implies(e["classe"] == CV["VOLONTE"], And(h == TE["VERBE"], f == FP["ARG"])),
        Implies(t == TP["SUBJ_NU"], f == FP["ARG"]),
        Implies(f == FP["CIRC"], And(un(t, TP, ["UT", "QUOD", "REL_AUTONOME"]), un(h, TE, ["VERBE", "VERBE_PASSIF"]))),
        Implies(un(t, TP, ["INF", "ACI"]), f != FP["CIRC"]),
        Implies(e["annonce"], And(un(t, TP, ["UT", "QUOD", "ACI"]), un(f, FP, ["ARG", "SUJET"]),
                                  un(h, TE, ["VERBE", "VERBE_PASSIF", "SUM_PRED"]))),
        Implies(And(h == TE["VERBE_PASSIF"], f == FP["ARG"]), BoolVal(False)),    # le passif n'a pas d'objet
    )


def regles_prop(ancienne):
    corrige = not ancienne     # texte du 20 décembre 2026 : ACI-1, ACI-3, REL-2, REL-5, QQ-3
    def ty(e, *ts):
        return un(e["type"], TP, ts)

    def te(e, *hs):
        return un(e["tete"], TE, hs)

    def fo(e, *fs):
        return un(e["fonction"], FP, fs)

    def sujet(e, s):       # ccomp objet ; csubj sujet ; csubj:pass sujet d'un passif
        return And(Implies(fo(e, "ARG"), s["rel"] == RP["ccomp"]),
                   Implies(And(fo(e, "SUJET"), Not(te(e, "VERBE_PASSIF"))), s["rel"] == RP["csubj"]),
                   Implies(And(fo(e, "SUJET"), te(e, "VERBE_PASSIF")), s["rel"] == RP["csubj_pass"]))

    def verbal(e):
        return te(e, "VERBE", "VERBE_PASSIF", "IMPERSONNEL")

    def annoncee(e):       # QQ-3 : proposition en quod (depuis le 20 décembre : ou ut, ne, infinitive) annoncée
        return And(e["annonce"], BoolVal(True) if corrige else ty(e, "QUOD"))

    def r_aci1(e, s):      # ACI-1 : infinitive ccomp, csubj, csubj:pass
        return Implies(And(ty(e, "ACI"), verbal(e), Not(annoncee(e))), sujet(e, s))

    def r_aci2(e, s):      # ACI-2 : infinitif dont le sujet est celui du verbe principal : xcomp
        return Implies(And(ty(e, "INF"), e["meme_sujet"], te(e, "VERBE")), s["rel"] == RP["xcomp"])

    def r_aci3(e, s):      # ACI-3 : patior, uolo, nolo, malo, cupio (+ infinitif) : « toujours » ccomp ;
        cond = And(e["classe"] == CV["VOLONTE"], ty(e, "INF", "ACI"))
        if corrige:        # depuis le 20 décembre : avec accusatif ; sans, xcomp si même sujet (ACI-2), sinon ccomp
            cond = And(cond, Not(e["meme_sujet"]), Not(annoncee(e)))   # « toujours » retiré : QQ-3 s'applique
        return Implies(cond, s["rel"] == RP["ccomp"])

    def r_aci4(e, s):
        return Implies(ty(e, "NOM_INF"), s["rel"] == RP["xcomp"])

    def r_ut(e, s):        # UT-1 argument ; UT-2 circonstant ; UT-3 complément du nom
        return And(Implies(And(ty(e, "UT"), verbal(e), fo(e, "ARG", "SUJET"), Not(annoncee(e))), sujet(e, s)),
                   Implies(And(ty(e, "UT"), fo(e, "CIRC")), s["rel"] == RP["advcl"]))

    def r_qq(e, s):        # QQ-1, QQ-2, QQ-3, QQ-4
        q = ty(e, "QUOD")
        return And(Implies(And(q, verbal(e), fo(e, "ARG", "SUJET"), Not(e["annonce"])), sujet(e, s)),
                   Implies(annoncee(e), s["rel"] == RP["acl"]),
                   Implies(And(q, fo(e, "CIRC")), s["rel"] == RP["advcl"]))

    def r_int5(e, s):      # INT-5 : question indirecte ccomp, csubj, csubj:pass du verbe
        return Implies(And(ty(e, "INTERR"), verbal(e)), sujet(e, s))

    def r_rel5(e, s):      # REL-5 : « Une interrogative indirecte est ccomp (ou csubj) » ;
        # depuis le 20 décembre : ou csubj:pass (INT-5), ou acl d'un nom (CN-1)
        permis = ["ccomp", "csubj"] + (["csubj_pass", "acl"] if corrige else [])
        return Implies(ty(e, "INTERR"), un(s["rel"], RP, permis))

    def r_rel2(e, s):      # REL-2 : relative autonome, relation de sa fonction + :relcl
        r = ty(e, "REL_AUTONOME")
        attr_sum = s["rel"] == RP["tete"]   # depuis le 22 décembre : attribut de sum, donc tête (COP-1, COP-2)
        return And(Implies(And(r, fo(e, "SUJET")), s["rel"] == RP["csubj_relcl"]),
                   Implies(And(r, fo(e, "ARG"), verbal(e)), s["rel"] == RP["ccomp_relcl"]),
                   Implies(And(r, fo(e, "CIRC")), s["rel"] == RP["advcl_relcl"]),
                   Implies(And(r, te(e, "COPULATIF")), s["rel"] == RP["xcomp_relcl"]),
                   Implies(And(r, te(e, "SUM_SEUL"), corrige), attr_sum),
                   Implies(And(r, te(e, "NOM")), s["rel"] == RP["acl_relcl"]),
                   Implies(And(r, te(e, "ADJ")), s["rel"] == RP["ccomp_relcl"]))

    def r_cn(e, s):        # CN-1 nom ; CN-2 adjectif ; CN-3 relative et adjectif ; CN-4 prédicat de sum ; CN-5
        return And(Implies(And(te(e, "NOM"), Not(ty(e, "REL_AUTONOME"))), s["rel"] == RP["acl"]),
                   Implies(And(te(e, "ADJ"), ty(e, "INF"), e["meme_sujet"]), s["rel"] == RP["xcomp"]),
                   Implies(And(te(e, "ADJ"), Not(ty(e, "REL_AUTONOME")), Not(And(ty(e, "INF"), e["meme_sujet"]))),
                           s["rel"] == RP["ccomp"]),
                   # CN-4 : « la proposition en est le sujet » : non si un pronom l'annonce (il est alors le sujet,
                   # QQ-3) ; la relative autonome garde son sous-type csubj:relcl (REL-2, GEN-1)
                   Implies(And(te(e, "SUM_PRED"), fo(e, "SUJET"), Not(e["annonce"]), Not(ty(e, "REL_AUTONOME"))),
                           s["rel"] == RP["csubj"]),
                   Implies(te(e, "ADVERBE"), s["rel"] == RP["advcl"]))

    def r_imp1(e, s):      # IMP-1 : la proposition d'un impersonnel est csubj
        return Implies(And(te(e, "IMPERSONNEL"), ty(e, "INF", "ACI", "UT", "QUOD", "SUBJ_NU"), Not(annoncee(e))),
                       s["rel"] == RP["csubj"])

    def r_mod3(e, s):
        return Implies(And(ty(e, "SUBJ_NU"), te(e, "VERBE")), s["rel"] == RP["ccomp"])

    def r_imp5(e, s):      # IMP-5 : la proposition qui dépend d'un passif impersonnel (sans sujet) est csubj:pass
        return Implies(And(te(e, "VERBE_PASSIF"), fo(e, "SUJET"), Not(e["annonce"]),
                           ty(e, "INF", "ACI", "UT", "QUOD", "SUBJ_NU")),
                       s["rel"] == RP["csubj_pass"])

    def r_inf(e, s):       # ACI-1, depuis le 20 décembre : sans accusatif, sujet autre que celui du verbe principal
        return (Implies(And(ty(e, "INF"), Not(e["meme_sujet"]), verbal(e), Not(annoncee(e))), sujet(e, s))
                if corrige else BoolVal(True))

    def r_or(e, s):        # OR-1, OR-2
        return And(Implies(And(ty(e, "DIRECT"), te(e, "VERBE")), s["rel"] == RP["ccomp_reported"]),
                   Implies(And(ty(e, "DIRECT"), te(e, "VERBE_PASSIF")), s["rel"] == RP["csubj_reported"]))

    return [("ACI-1", r_aci1), ("ACI-2", r_aci2), ("ACI-3", r_aci3), ("ACI-4", r_aci4), ("UT-1/2", r_ut),
            ("QQ-1 à 4", r_qq), ("INT-5", r_int5), ("REL-5", r_rel5), ("REL-2", r_rel2),
            ("CN-1 à 5", r_cn), ("IMP-1", r_imp1), ("MOD-3", r_mod3), ("IMP-5", r_imp5), ("ACI-1 étendue", r_inf),
            ("OR-1/2", r_or)]


# ============================================================================================== ACC
# Un accusatif sans préposition, le verbe qui le régit et son rôle.
ClasseA, CLA = enum("ClasseA", ["TRANSITIF", "INTRANSITIF", "MOUV_SIMPLE", "MOUV_COMPOSE", "DOCEO", "MONEO",
                                "TRANS_CAUSATIF", "FACTITIF", "HABILLEMENT", "SENTIMENT", "ORDRE", "VOLONTE",
                                "ADJECTIF", "PETO"])
RoleA, RA = enum("RoleA", ["PATIENT", "PERSONNE", "CHOSE", "DIRECTION", "FRANCHI", "DUREE", "TEMPS_SANS_NUM",
                           "PARTIE", "VETEMENT", "NEUTRE_ADV", "OBJET_INTERNE", "ATTRIBUT", "SUJET_INF",
                           "EPROUVEUR", "PROLEPTIQUE"])
RelA, RLA = enum("RelA", ["obj", "obl_arg", "obl_lmod", "obl_tmod", "obl", "xcomp", "nsubj", "nsubj_pass", "advmod"])


def acc_entree():
    # passif : le verbe est au passif (l'accusatif est alors conservé, ou devient sujet) ;
    # inf_passif : l'infinitif dont l'accusatif est le sujet est passif ; entree_adv : DA-9
    return dict(classe=Const("classe_a", ClasseA), role=Const("role", RoleA), passif=Bool("passif"),
                inf_passif=Bool("inf_passif"), entree_adv=Bool("entree_adverbe"), devient_sujet=Bool("sujet_au_passif"))


def acc_sortie(s=""):
    return dict(rel=Const("rel_a" + s, RelA))


ROLES = {   # rôles possibles pour chaque classe de verbes
    "TRANSITIF": "PATIENT TEMPS_SANS_NUM DUREE PARTIE NEUTRE_ADV SUJET_INF PROLEPTIQUE",
    "INTRANSITIF": "OBJET_INTERNE TEMPS_SANS_NUM DUREE PARTIE NEUTRE_ADV",
    "MOUV_SIMPLE": "DIRECTION DUREE NEUTRE_ADV", "MOUV_COMPOSE": "DIRECTION FRANCHI DUREE",
    "DOCEO": "PERSONNE CHOSE", "MONEO": "PERSONNE CHOSE", "TRANS_CAUSATIF": "PATIENT FRANCHI",
    "FACTITIF": "PATIENT ATTRIBUT", "HABILLEMENT": "VETEMENT PARTIE", "SENTIMENT": "EPROUVEUR",
    "ORDRE": "PATIENT SUJET_INF", "VOLONTE": "SUJET_INF", "ADJECTIF": "PARTIE NEUTRE_ADV",
    "PETO": "DIRECTION",                       # Romam petiit, passivable
}


def acc_domaine(e):
    c, r = e["classe"], e["role"]
    return And(
        Or([And(c == CLA[k], un(r, RA, v.split())) for k, v in ROLES.items()]),
        Implies(e["entree_adv"], r == RA["NEUTRE_ADV"]),
        Implies(e["inf_passif"], r == RA["SUJET_INF"]),
        Implies(c == CLA["HABILLEMENT"], e["passif"]),                        # DA-8 : passif autocausatif
        Implies(c == CLA["ADJECTIF"], Not(e["passif"])),
        Implies(r == RA["SUJET_INF"], Not(e["passif"])),
        Implies(c == CLA["SENTIMENT"], Not(e["passif"])),
        # au passif, l'accusatif qui était objet devient sujet ; les autres sont conservés (DA, test 1)
        e["devient_sujet"] == And(e["passif"], c != CLA["HABILLEMENT"],
                                  Or(r == RA["PATIENT"], And(c == CLA["DOCEO"], r == RA["PERSONNE"]),
                                     And(c == CLA["MONEO"], r == RA["PERSONNE"]),
                                     And(un(c, CLA, ["MOUV_COMPOSE", "PETO"]), un(r, RA, ["DIRECTION", "FRANCHI"])))),
    )


def regles_acc(corrige):
    def cl(e, *cs):
        return un(e["classe"], CLA, cs)

    def ro(e, *rs):
        return un(e["role"], RA, rs)

    def actif(e):
        return Not(e["passif"])

    def r_obq1(e, s):      # OBQ-1 : seul l'objet à l'accusatif est obj
        return Implies(And(ro(e, "PATIENT"), actif(e), cl(e, "TRANSITIF", "TRANS_CAUSATIF", "FACTITIF", "ORDRE")),
                       s["rel"] == RLA["obj"])

    def r_obq7(e, s):
        return Implies(ro(e, "OBJET_INTERNE"), s["rel"] == RLA["obj"])

    composes = ["MOUV_COMPOSE"] + (["PETO"] if corrige else [])      # LT-7 nomme peto depuis le 22 décembre

    def r_lt(e, s):        # LT-1, LT-5 : la direction n'est jamais obj, sauf après un composé (LT-7) ; LT-2, test 3
        return And(Implies(And(ro(e, "DIRECTION"), Not(cl(e, *composes))), s["rel"] == RLA["obl_lmod"]),
                   Implies(ro(e, "DUREE"), s["rel"] == RLA["obl_tmod"]),
                   Implies(And(ro(e, "TEMPS_SANS_NUM"), cl(e, "TRANSITIF")), s["rel"] == RLA["obj"]),
                   Implies(And(ro(e, "TEMPS_SANS_NUM"), cl(e, "INTRANSITIF")), s["rel"] == RLA["obl_tmod"]))

    def r_lt7(e, s):       # LT-7 : composé de mouvement : obj, sujet au passif
        c = And(cl(e, *composes), ro(e, "DIRECTION", "FRANCHI"))
        return And(Implies(And(c, actif(e)), s["rel"] == RLA["obj"]), Implies(And(c, e["passif"]),
                                                                              s["rel"] == RLA["nsubj_pass"]))

    def r_da(e, s):        # DA-1 à DA-4, DA-6 (OC-1, OC-3), DA-7, DA-8, DA-9
        return And(
            Implies(And(cl(e, "DOCEO", "MONEO"), ro(e, "PERSONNE"), actif(e)), s["rel"] == RLA["obj"]),
            Implies(And(cl(e, "DOCEO", "MONEO"), ro(e, "CHOSE")), s["rel"] == RLA["obl_arg"]),
            Implies(And(cl(e, "TRANS_CAUSATIF"), ro(e, "FRANCHI")), s["rel"] == RLA["obl_lmod"]),
            Implies(e["devient_sujet"], s["rel"] == RLA["nsubj_pass"]),
            Implies(ro(e, "ATTRIBUT"), s["rel"] == RLA["xcomp"]),
            Implies(ro(e, "PARTIE"), s["rel"] == RLA["obl"]),
            Implies(ro(e, "VETEMENT"), s["rel"] == RLA["obj"]),
            Implies(And(ro(e, "NEUTRE_ADV"), e["entree_adv"]), s["rel"] == RLA["advmod"]),
            Implies(And(ro(e, "NEUTRE_ADV"), Not(e["entree_adv"])), s["rel"] == RLA["obl"]))

    def r_imp3(e, s):
        return Implies(ro(e, "EPROUVEUR"), s["rel"] == RLA["obj"])

    def r_aci(e, s):       # ACI-1 sujet de l'infinitive ; ACI-3 : iubeo + infinitif actif : obj
        sujet = If(e["inf_passif"], RLA["nsubj_pass"], RLA["nsubj"])
        return And(Implies(And(ro(e, "SUJET_INF"), Not(cl(e, "ORDRE"))), s["rel"] == sujet),
                   Implies(And(ro(e, "SUJET_INF"), cl(e, "ORDRE"), Not(e["inf_passif"])), s["rel"] == RLA["obj"]),
                   Implies(And(ro(e, "SUJET_INF"), cl(e, "ORDRE"), e["inf_passif"]), s["rel"] == RLA["nsubj_pass"]))

    def r_int10(e, s):
        return Implies(ro(e, "PROLEPTIQUE"), s["rel"] == RLA["obj"])

    def r_obl_arg_passif(e, s):   # DA-4 : l'accusatif conservé garde sa relation
        return Implies(And(e["passif"], Not(e["devient_sujet"]), ro(e, "PATIENT")), BoolVal(False))

    return [("OBQ-1", r_obq1), ("OBQ-7", r_obq7), ("LT-1/2/5", r_lt), ("LT-7", r_lt7), ("DA", r_da),
            ("IMP-3", r_imp3), ("ACI-1/3", r_aci), ("INT-10", r_int10), ("DA-4", r_obl_arg_passif)]


# ============================================================================================= MOTS
# Mots qui changent de catégorie selon l'emploi : quam, ut, cum, quo, ubi, quod, ne, si, licet, atque, quin,
# tam, quamuis. Chaque emploi est une entrée ; la norme doit en donner la catégorie et la relation.
EMPLOIS = {
    "quam": "SECOND_TERME SUPERLATIF EXCLAMATIF INTERROGATIF COORD_TAM PRIUS_QUAM RELATIF FIGE",
    "ut": "COMPLETIVE FINALE COMPARATIVE TEMPOREL EXCLAMATIF QUESTION_INDIGNEE",
    "cum": "TEMPOREL CAUSAL PREPOSITION CUM_TUM", "quo": "FINALE LIEU_RELATIF INTERROGATIF PROPORTIONNEL RELATIF",
    "ubi": "TEMPOREL LIEU_RELATIF INTERROGATIF", "quod": "COMPLETIVE CAUSAL RELATIF CONNECTEUR",
    "ne": "ADVERBE COMPLETIVE FINALE ENCLITIQUE_DIRECT ENCLITIQUE_INDIRECT", "si": "CONDITION INTERROGATIF SOUHAIT",
    "licet": "VERBE CONCESSIF", "atque": "COORD COMPARATIF", "quin": "COMPLETIVE SANS_QUE POURQUOI_PAS",
    "tam": "DEGRE COORD_TAM", "quamuis": "CONCESSIF DEGRE",
}
LexM, LXM = enum("LexM", list(EMPLOIS))
EmploiM, EMM = enum("EmploiM", sorted({u for v in EMPLOIS.values() for u in v.split()}))
UposM, UPM = enum("UposM", ["SCONJ", "ADV", "CCONJ", "ADP", "PRON", "PART", "VERB"])
RelM, RLM = enum("RelM", ["mark", "advmod", "advmod_lmod", "cc", "case", "fonction", "advmod_neg", "discourse",
                          "fixed", "tete"])


def mots_entree():
    return dict(lex=Const("lex_m", LexM), emploi=Const("emploi_m", EmploiM))


def mots_sortie(s=""):
    return dict(upos=Const("upos_m" + s, UposM), rel=Const("rel_m" + s, RelM))


def mots_domaine(e):
    return Or([And(e["lex"] == LXM[l], un(e["emploi"], EMM, u.split())) for l, u in EMPLOIS.items()])


def regles_mots(corrige):
    def m(e, *ls):
        return un(e["lex"], LXM, ls)

    def em(e, *us):
        return un(e["emploi"], EMM, us)

    def a(s, up, rel):
        return And(s["upos"] == UPM[up], s["rel"] == RLM[rel])

    sub = ["TEMPOREL", "CAUSAL", "CONDITION", "CONCESSIF", "FINALE", "COMPLETIVE"]

    def r_cir2(e, s):      # CIR-2 : SCONJ ; UT-1, QQ-1, QQ-5, NEG-3, INT-6, COR-1, MOD-7 : mark
        return And(Implies(And(m(e, "cum", "ubi", "ut", "quod", "si", "licet", "quo", "ne", "quin", "quamuis"),
                               em(e, *sub)), a(s, "SCONJ", "mark")),
                   Implies(And(m(e, "si"), em(e, "INTERROGATIF", "SOUHAIT")), a(s, "SCONJ", "mark")),
                   Implies(And(m(e, "ut"), em(e, "COMPARATIVE", "QUESTION_INDIGNEE")), a(s, "SCONJ", "mark")),
                   Implies(And(m(e, "quin"), em(e, "SANS_QUE")), a(s, "SCONJ", "mark")))

    def r_cmp(e, s):       # CMP-1, CMP-7, INT-1, INT-9, COR-4, COR-5, CIR-5
        return And(Implies(And(m(e, "quam"), em(e, "SECOND_TERME", "PRIUS_QUAM")), a(s, "SCONJ", "mark")),
                   Implies(And(m(e, "atque"), em(e, "COMPARATIF")), a(s, "SCONJ", "mark")),
                   Implies(And(m(e, "quam"), em(e, "SUPERLATIF", "EXCLAMATIF", "INTERROGATIF")), a(s, "ADV", "advmod")),
                   Implies(And(m(e, "quam"), em(e, "FIGE")), a(s, "ADV", "fixed")),   # CMP-7 : ADV ; FIX-2
                   Implies(And(m(e, "quamuis"), em(e, "DEGRE")), a(s, "ADV", "advmod")),
                   Implies(And(m(e, "tam", "quam"), em(e, "COORD_TAM")), a(s, "CCONJ", "cc")),
                   Implies(And(m(e, "tam"), em(e, "DEGRE")), a(s, "ADV", "advmod")),
                   Implies(And(m(e, "ut"), em(e, "EXCLAMATIF")), a(s, "ADV", "advmod")))

    def r_lieu(e, s):      # CIR-3, INT-1 : ubi, quo de lieu : ADV advmod:lmod
        return Implies(And(m(e, "ubi", "quo"), em(e, "LIEU_RELATIF", "INTERROGATIF")), a(s, "ADV", "advmod_lmod"))

    def r_rel(e, s):       # REL-3, QQ-6, COR-7 : relatif PRON, garde sa fonction
        return Implies(em(e, "RELATIF", "PROPORTIONNEL"), a(s, "PRON", "fonction"))

    def r_co(e, s):        # CO-2, CO-6, CIR, test 2 : cum… tum cc ; cum + ablatif ADP case
        return And(Implies(And(m(e, "atque"), em(e, "COORD")), a(s, "CCONJ", "cc")),
                   Implies(And(m(e, "cum"), em(e, "CUM_TUM")), a(s, "CCONJ", "cc")),
                   Implies(And(m(e, "cum"), em(e, "PREPOSITION")), a(s, "ADP", "case")))

    def r_neg(e, s):       # NEG-3, INT-2 ; FIX-4, PAR-7 : quod connecteur PART ; QQ-5 quin « pourquoi ne… pas » ADV
        return And(Implies(And(m(e, "ne"), em(e, "ADVERBE")), a(s, "PART", "advmod_neg")),
                   Implies(And(m(e, "ne"), em(e, "ENCLITIQUE_DIRECT")), a(s, "PART", "discourse")),
                   Implies(And(m(e, "ne"), em(e, "ENCLITIQUE_INDIRECT")), a(s, "PART", "mark")),
                   Implies(And(m(e, "quod"), em(e, "CONNECTEUR")), a(s, "PART", "discourse")),
                   Implies(And(m(e, "quin"), em(e, "POURQUOI_PAS")), a(s, "ADV", "advmod")))

    def r_licet(e, s):     # IMP-1 : licet verbe impersonnel
        return Implies(And(m(e, "licet"), em(e, "VERBE")), And(s["upos"] == UPM["VERB"], s["rel"] == RLM["tete"]))

    return [("CIR-2 et subordonnants", r_cir2), ("CMP/COR/INT-9", r_cmp), ("CIR-3/INT-1", r_lieu),
            ("REL-3/QQ-6/COR-7", r_rel), ("CO-2/CO-6/CIR", r_co), ("NEG-3/INT-2/FIX-4/QQ-5", r_neg), ("IMP-1", r_licet)]


# ============================================================================================== CMP
# Une comparaison : ce qui porte le degré ou la manière, la forme du second terme ; la norme doit dire où se
# rattache le second terme, avec quelle relation, et ce qu'est le mot qui l'introduit.
TypeC, TC = enum("TypeC", ["SYNTH", "ANALYT", "VERBE_PREF", "TEMPS", "EGAL", "IDENTITE", "CORREL", "SANS_CORREL",
                           "MANIERE", "PROPORTION", "CONSEC", "TAM_QUAM_COORD"])
# SYNTH melior ; ANALYT magis, plus, minus, potius + mot ; VERBE_PREF malo, praestat ; TEMPS prius, ante ;
# EGAL tam, aeque + mot ; IDENTITE alius, aliter, idem, similis, par, contra + atque / quam ; CORREL tantus… quantus ;
# SANS_CORREL quantum potest ; MANIERE ut, sicut ; PROPORTION quo… eo ; CONSEC ita… ut ; TAM_QUAM_COORD COR-5
TermeC, TMC = enum("TermeC", ["ABL", "NOMINAL", "PREP", "VERBE", "DEUX"])
RelC, RC = enum("RelC", ["obl_cmp", "advcl_cmp", "advcl", "conj"])
TeteC, TTC = enum("TeteC", ["DEGRE", "MODIFIE", "PREDICAT", "CORRELATIF", "PREMIER_TERME"])
# DEGRE : le mot qui porte le degré (comparatif, malo, prius, alius…) ; MODIFIE : le mot gradué par magis, tam
IntroC, IC = enum("IntroC", ["SCONJ_mark", "SCONJ_case", "CCONJ_cc", "relatif", "aucun"])


def cmp_entree():
    # separe : prius… quam séparés (CIR-5) ; correlatif : ita, sic dans la principale (COR-3)
    return dict(type=Const("type_c", TypeC), terme=Const("terme_c", TermeC), separe=Bool("separe"),
                correlatif=Bool("correlatif"))


def cmp_sortie(s=""):
    return dict(rel=Const("rel_c" + s, RelC), tete=Const("tete_c" + s, TeteC), intro=Const("intro_c" + s, IntroC))


def cmp_domaine(e):
    ty, te = e["type"], e["terme"]
    return And(
        Implies(te == TMC["ABL"], ty == TC["SYNTH"]),                      # CMP-4 : ablatif après un comparatif
        Implies(un(ty, TC, ["CORREL", "SANS_CORREL", "PROPORTION", "CONSEC"]), te == TMC["VERBE"]),
        Implies(ty == TC["TAM_QUAM_COORD"], un(te, TMC, ["NOMINAL", "PREP"])),
        Implies(ty == TC["MANIERE"], te != TMC["DEUX"]),                    # COR-2 renvoie à ELL-3
        e["separe"] == And(ty == TC["TEMPS"], e["separe"]),
        Implies(And(ty == TC["TEMPS"], Not(e["separe"])), te == TMC["VERBE"]),   # prius quam contigus
        Implies(e["correlatif"], ty == TC["MANIERE"]),
    )


def regles_cmp(ancienne):
    corrige = not ancienne     # texte du 20 décembre 2026 : CMP-5 (prius, ante → CIR-5 ; alius, idem…)

    def ty(e, *ts):
        return un(e["type"], TC, ts)

    def tm(e, *ts):
        return un(e["terme"], TMC, ts)

    degre = ["SYNTH", "ANALYT", "VERBE_PREF", "EGAL", "IDENTITE"] + ([] if corrige else ["TEMPS"])

    def r_cmp1(e, s):      # CMP-1 : quam (atque après alius, idem…) qui introduit le second terme : SCONJ mark
        # depuis le 22 décembre 2026 : case devant un seul terme, mark devant une proposition (GEN-11)
        intro = If(tm(e, "NOMINAL", "PREP"), IC["SCONJ_case"], IC["SCONJ_mark"]) if corrige else IC["SCONJ_mark"]
        return Implies(And(ty(e, *degre), Not(tm(e, "ABL"))), s["intro"] == intro)

    def r_gen11(e, s):     # GEN-11 : l'introducteur d'une proposition est mark, celui d'un seul terme est case
        if ancienne:
            return BoolVal(True)
        return And(Implies(s["intro"] == IC["SCONJ_case"], s["rel"] == RC["obl_cmp"]),
                   Implies(s["intro"] == IC["SCONJ_mark"], s["rel"] != RC["obl_cmp"]))

    def r_cmp23(e, s):     # CMP-2 : terme sans verbe obl:cmp ; CMP-3 : verbe ou deux constituants advcl:cmp
        return And(Implies(And(ty(e, *degre), tm(e, "NOMINAL", "PREP")), s["rel"] == RC["obl_cmp"]),
                   Implies(And(ty(e, *degre), tm(e, "VERBE", "DEUX")), s["rel"] == RC["advcl_cmp"]))

    def r_cmp4(e, s):
        return Implies(tm(e, "ABL"), And(s["rel"] == RC["obl_cmp"], s["tete"] == TTC["DEGRE"],
                                         s["intro"] == IC["aucun"]))

    def r_cmp5(e, s):      # CMP-5 : comparatif synthétique ; magis… : le mot modifié ; malo, praestat, prius, ante
        temps = ["VERBE_PREF"] if corrige else ["VERBE_PREF", "TEMPS"]   # 20 décembre : prius, ante → CIR-5
        return And(Implies(ty(e, "SYNTH"), s["tete"] == TTC["DEGRE"]),
                   Implies(ty(e, "ANALYT"), s["tete"] == TTC["MODIFIE"]),
                   Implies(ty(e, *temps), s["tete"] == TTC["DEGRE"]))

    def r_cir5(e, s):      # CIR-5, CIR-2 : prius… quam : prius advmod du prédicat, quam mark ; la temporelle advcl ;
        c = ty(e, "TEMPS")  # sans verbe, CIR-6 : le reste promu advcl
        if not corrige:
            c = And(c, tm(e, "VERBE"))
        return Implies(c, And(s["tete"] == TTC["PREDICAT"], s["rel"] == RC["advcl"],
                              s["intro"] == IC["SCONJ_mark"]))

    def r_identite(e, s):  # 20 décembre : alius, idem, similis, par, contra : le terme dépend de ce mot (CMP-5)
        return Implies(ty(e, "IDENTITE"), s["tete"] == TTC["DEGRE"]) if corrige else BoolVal(True)

    def r_cor1(e, s):      # COR-1, COR-2 : manière : advcl:cmp du prédicat, subordonnant mark ; COR-3 corrélatif
        return Implies(ty(e, "MANIERE"), And(s["rel"] == RC["advcl_cmp"], s["tete"] == TTC["PREDICAT"],
                                            s["intro"] == IC["SCONJ_mark"]))

    def r_cor4(e, s):      # COR-4 : tam… quam : terme sous le mot gradué, advcl:cmp ou obl:cmp
        return Implies(ty(e, "EGAL"), s["tete"] == TTC["MODIFIE"])

    def r_cor5(e, s):
        return Implies(ty(e, "TAM_QUAM_COORD"), And(s["rel"] == RC["conj"], s["tete"] == TTC["PREMIER_TERME"],
                                                   s["intro"] == IC["CCONJ_cc"]))

    def r_cor6(e, s):      # COR-6 : advcl:cmp du corrélatif ; sans corrélatif, du prédicat ; le relatif garde sa fonction
        return And(Implies(ty(e, "CORREL"), And(s["rel"] == RC["advcl_cmp"], s["tete"] == TTC["CORRELATIF"])),
                   Implies(ty(e, "SANS_CORREL"), And(s["rel"] == RC["advcl_cmp"], s["tete"] == TTC["PREDICAT"])),
                   Implies(ty(e, "CORREL", "SANS_CORREL", "PROPORTION"), s["intro"] == IC["relatif"]))

    def r_cor7(e, s):
        return Implies(ty(e, "PROPORTION"), And(s["rel"] == RC["advcl_cmp"], s["tete"] == TTC["PREDICAT"]))

    def r_cor8(e, s):
        return Implies(ty(e, "CONSEC"), And(s["rel"] == RC["advcl"], s["tete"] == TTC["PREDICAT"],
                                           s["intro"] == IC["SCONJ_mark"]))

    return [("CMP-1", r_cmp1), ("CMP-2/3", r_cmp23), ("CMP-4", r_cmp4), ("CMP-5", r_cmp5), ("CIR-5", r_cir5),
            ("CMP-5 identité", r_identite), ("COR-1/2/3", r_cor1), ("COR-4", r_cor4), ("COR-5", r_cor5),
            ("COR-6", r_cor6), ("COR-7", r_cor7), ("COR-8", r_cor8), ("GEN-11", r_gen11)]


# ============================================================================================= PRED
# Un adjectif, un nom ou un adverbe qui se rapporte à un autre constituant : prédicat secondaire, attribut,
# apposition, épithète ? Les tests de PRD et NOM sont des questions de sens : leurs réponses sont des entrées.
CatR, CR = enum("CatR", ["ADJ", "NOM", "QUANT", "ADV"])
PorteurR, PR = enum("PorteurR", ["SUJET_EXPR", "SUJET_NON_EXPR", "OBJET", "PRONOM_PERS", "NOM_AUTRE"])
VerbeR, VR = enum("VerbeR", ["ORDINAIRE", "COPULATIF", "FACTITIF", "FACTITIF_PASSIF", "OPINION", "SE_HABERE"])
FormeR, FR = enum("FormeR", ["ACCORDE", "DAT_PRED", "GEN", "ADVERBE", "PRO_ABL", "MESURE"])
SensR, SR = enum("SensR", ["BORNE", "IDENTIFIE", "OBLIGATOIRE"])
RelR, RR = enum("RelR", ["advcl_pred", "xcomp", "appos", "amod", "nsubj", "advmod", "nmod", "ccomp"])
TeteR, TR = enum("TeteR", ["VERBE", "PORTEUR"])


def pred_entree():
    return dict(cat=Const("cat_r", CatR), porteur=Const("porteur", PorteurR), verbe=Const("verbe_r", VerbeR),
                forme=Const("forme_r", FormeR), sens=Const("sens_r", SensR), esse=Bool("esse"))


def pred_sortie(s=""):
    return dict(rel=Const("rel_r" + s, RelR), tete=Const("tete_r" + s, TeteR))


def pred_domaine(e):
    c, p, v, f, s = e["cat"], e["porteur"], e["verbe"], e["forme"], e["sens"]
    attr_verbe = un(v, VR, ["COPULATIF", "FACTITIF", "FACTITIF_PASSIF", "OPINION", "SE_HABERE"])
    return And(
        (s == SR["OBLIGATOIRE"]) == attr_verbe,          # le verbe exige l'attribut, et seul lui
        Implies(un(v, VR, ["COPULATIF", "FACTITIF_PASSIF"]), un(p, PR, ["SUJET_EXPR", "SUJET_NON_EXPR",
                                                                         "PRONOM_PERS"])),
        Implies(un(v, VR, ["FACTITIF", "OPINION", "SE_HABERE"]), p == PR["OBJET"]),
        Implies(v == VR["SE_HABERE"], f == FR["ADVERBE"]),
        Implies(f == FR["ADVERBE"], And(c == CR["ADV"], un(v, VR, ["FACTITIF", "SE_HABERE"]))),
        Implies(c == CR["ADV"], f == FR["ADVERBE"]),
        Implies(un(f, FR, ["DAT_PRED", "GEN", "PRO_ABL"]), And(c == CR["NOM"], s == SR["OBLIGATOIRE"])),
        Implies(f == FR["MESURE"], And(c == CR["NOM"], p == PR["NOM_AUTRE"], s == SR["IDENTIFIE"])),
        Implies(e["esse"], v == VR["OPINION"]),
        Implies(p == PR["NOM_AUTRE"], s != SR["OBLIGATOIRE"]),
        # un adjectif ou un quantificateur qui identifie sans porteur exprimé est substantivé (SUB-1, hors modèle) ;
        # un quantificateur qui identifie relève de DET
        Implies(s == SR["IDENTIFIE"], And(c != CR["QUANT"], Implies(c == CR["ADJ"], p != PR["SUJET_NON_EXPR"]))),
    )


def regles_pred(ancienne):
    def ca(e, *xs):
        return un(e["cat"], CR, xs)

    def po(e, *xs):
        return un(e["porteur"], PR, xs)

    def ve(e, *xs):
        return un(e["verbe"], VR, xs)

    def fo(e, *xs):
        return un(e["forme"], FR, xs)

    def se(e, *xs):
        return un(e["sens"], SR, xs)

    def a(s, rel, tete):
        return And(s["rel"] == RR[rel], s["tete"] == TR[tete])

    def r_prd1(e, s):      # PRD-1 : prédicat secondaire advcl:pred du verbe, jamais du nom ; NOM-4, NOM-5
        return Implies(And(se(e, "BORNE"), fo(e, "ACCORDE")), a(s, "advcl_pred", "VERBE"))

    def r_test1(e, s):     # PRD, test 1 : un adjectif qui identifie le référent est épithète
        return Implies(And(ca(e, "ADJ"), se(e, "IDENTIFIE")), a(s, "amod", "PORTEUR"))

    def r_nom3(e, s):      # NOM-3, NOM-5 : nom qui identifie : appos ; sujet non exprimé : nsubj ; NOM-4 mesure nmod
        nom = And(ca(e, "NOM"), se(e, "IDENTIFIE"), fo(e, "ACCORDE"))
        return And(Implies(And(nom, Not(po(e, "SUJET_NON_EXPR"))), a(s, "appos", "PORTEUR")),
                   Implies(And(nom, po(e, "SUJET_NON_EXPR")), a(s, "nsubj", "VERBE")),
                   Implies(fo(e, "MESURE"), a(s, "nmod", "PORTEUR")))

    def r_prd2(e, s):      # PRD-2 : attribut d'un verbe copulatif ; PRD-3, OC-1, OC-3, OC-5, OC-6 : xcomp
        return Implies(And(se(e, "OBLIGATOIRE"), ve(e, "COPULATIF", "FACTITIF", "FACTITIF_PASSIF")),
                       a(s, "xcomp", "VERBE"))

    def r_oc2(e, s):       # OC-2 : l'attribut de l'objet n'est jamais advcl:pred
        return Implies(And(po(e, "OBJET"), se(e, "OBLIGATOIRE")), s["rel"] != RR["advcl_pred"])

    def r_oc4(e, s):       # OC-4 : sans esse obj + xcomp ; avec esse, infinitive : l'attribut est ccomp
        return And(Implies(And(ve(e, "OPINION"), Not(e["esse"])), a(s, "xcomp", "VERBE")),
                   Implies(And(ve(e, "OPINION"), e["esse"]), a(s, "ccomp", "VERBE")))

    def r_oc7(e, s):       # OC-7 : se habere + adverbe : advmod ; OC-6 sinon
        return Implies(ve(e, "SE_HABERE"), a(s, "advmod", "VERBE"))

    return [("PRD-1/NOM-4/5", r_prd1), ("PRD test 1", r_test1), ("NOM-3/4/5", r_nom3), ("PRD-2/OC-1/3/5/6", r_prd2),
            ("OC-2", r_oc2), ("OC-4", r_oc4), ("OC-7", r_oc7)]


# ============================================================================================== ADV
# Adverbes de temps et de lieu, et mots qui sont tour à tour adverbe, préposition, subordonnant ou coordonnant.
EMPLOIS_ADV = {
    "tum": "TEMPS CORREL_CIR4 CUM_TUM", "iam": "TEMPS", "postea": "TEMPS SEPARE_QUAM", "diu": "TEMPS COMPARATIF",
    "saepe": "TEMPS COMPARATIF", "olim": "TEMPS", "deinde": "TEMPS", "prius": "TEMPS SEPARE_QUAM",
    "ante": "TEMPS LIEU REGIT_CAS SEPARE_QUAM CONTIGU_QUAM MESURE", "post": "TEMPS REGIT_CAS MESURE",
    "circa": "LIEU REGIT_CAS", "ibi": "LIEU", "ubi": "LIEU_RELATIF INTERR SUBORD",
    "quando": "INTERR SUBORD", "quotiens": "INTERR SUBORD AVEC_TOTIENS", "numquam": "TEMPS",
    "cum": "SUBORD SUBORD_TUM CUM_TUM REGIT_CAS",
}
# cum SUBORD_TUM : cum + verbe fini… tum « quand… alors » (EX-3, CIR-4) ; CUM_TUM : cum X tum Y « non seulement…
# mais surtout » (CO-6)
LexA, LXA = enum("LexA", list(EMPLOIS_ADV))
EmploiA, EMA = enum("EmploiA", sorted({u for v in EMPLOIS_ADV.values() for u in v.split()}))
UposA, UPA = enum("UposA", ["ADV", "ADP", "SCONJ", "CCONJ"])
RelA2, RA2 = enum("RelA2", ["advmod", "advmod_tmod", "advmod_lmod", "case", "mark", "cc", "fixed"])
PropA, PRA = enum("PropA", ["aucune", "advcl", "advcl_cmp"])      # relation de la proposition qu'il introduit


def adv_entree():
    return dict(lex=Const("lex_a", LexA), emploi=Const("emploi_a", EmploiA))


def adv_sortie(s=""):
    return dict(upos=Const("upos_a" + s, UposA), rel=Const("rel_a2" + s, RelA2), prop=Const("prop_a" + s, PropA))


def adv_domaine(e):
    return Or([And(e["lex"] == LXA[l], un(e["emploi"], EMA, u.split())) for l, u in EMPLOIS_ADV.items()])


def regles_adv(ancienne):
    corrige = not ancienne

    def m(e, *ls):
        return un(e["lex"], LXA, ls)

    def em(e, *us):
        return un(e["emploi"], EMA, us)

    def a(s, up, rel, prop="aucune"):
        return And(s["upos"] == UPA[up], s["rel"] == RA2[rel], s["prop"] == PRA[prop])

    # LT-3 : « Un adverbe de temps (tum, nunc, iam, postea, semper, cotidie) est advmod:tmod. Les listes sont
    # fermées, voir la norme adnotationes-latinae » (qui donne iam, nunc, tum, semper, diu, mox) ; depuis le
    # 20 décembre 2026, tout adverbe qui situe dans le temps, au positif comme au comparatif
    liste_temps = ["tum", "iam", "postea", "diu"]
    temps = list(EMPLOIS_ADV) if corrige else liste_temps       # 20 décembre : tout adverbe de temps

    def r_lt3(e, s):
        c = And(m(e, *temps), em(e, "TEMPS", "CORREL_CIR4", "COMPARATIF" if corrige else "TEMPS"))
        return And(Implies(c, a(s, "ADV", "advmod_tmod")),
                   Implies(And(m(e, "ibi"), em(e, "LIEU")), a(s, "ADV", "advmod_lmod")),
                   Implies(em(e, "TEMPS", "LIEU", "COMPARATIF", "CORREL_CIR4"), s["upos"] == UPA["ADV"]),
                   Implies(em(e, "TEMPS", "LIEU", "COMPARATIF", "CORREL_CIR4"), s["prop"] == PRA["aucune"]),
                   Implies(em(e, "TEMPS", "COMPARATIF"), un(s["rel"], RA2, ["advmod", "advmod_tmod"])))

    def r_pre4(e, s):      # PRE-4 : régit un cas : ADP case ; sinon ADV, advmod:tmod (temps), advmod:lmod (lieu)
        p = m(e, "ante", "post", "circa")
        return And(Implies(And(p, em(e, "REGIT_CAS")), a(s, "ADP", "case")),
                   Implies(And(p, em(e, "TEMPS", "MESURE", "SEPARE_QUAM")), a(s, "ADV", "advmod_tmod")),
                   Implies(And(p, em(e, "LIEU")), a(s, "ADV", "advmod_lmod")))

    def r_cir5(e, s):      # CIR-5 : séparés, le premier mot advmod du prédicat ; contigus, SCONJ mark + fixed
        sep = "advmod_tmod" if corrige else "advmod"            # 20 décembre : advmod:tmod (LT-3)
        return And(Implies(em(e, "SEPARE_QUAM"), a(s, "ADV", sep)),
                   Implies(em(e, "CONTIGU_QUAM"), a(s, "SCONJ", "mark", "advcl")))

    def r_cir4(e, s):      # CIR-4 : tum corrélatif advmod:tmod ; CO-6 : cum… tum, tum cc
        return And(Implies(em(e, "CORREL_CIR4"), a(s, "ADV", "advmod_tmod")),
                   Implies(em(e, "CUM_TUM"), a(s, "CCONJ", "cc")))

    def r_neg(e, s):       # NEG : numquam advmod:tmod
        return Implies(m(e, "numquam"), a(s, "ADV", "advmod_tmod"))

    def r_int1(e, s):      # INT-1 : quando, quotiens advmod:tmod ; ubi advmod:lmod
        return And(Implies(And(m(e, "quando", "quotiens"), em(e, "INTERR")), a(s, "ADV", "advmod_tmod")),
                   Implies(And(m(e, "ubi"), em(e, "INTERR")), a(s, "ADV", "advmod_lmod")))

    def r_cir23(e, s):     # CIR-2 : temps : cum, ubi, quando, quotiens… SCONJ mark ; CIR-3 : ubi de lieu ADV
        return And(Implies(em(e, "SUBORD"), a(s, "SCONJ", "mark", "advcl")),
                   # la relation de la relative (acl:relcl, advcl:relcl) relève de REL-2, hors de ce modèle
                   Implies(em(e, "LIEU_RELATIF"), a(s, "ADV", "advmod_lmod")))

    def r_cum(e, s):       # CIR, test 2 : « cum + verbe fini est SCONJ. cum + ablatif est ADP case. cum… tum est une
        # coordination (CO-6) » ; depuis le 20 décembre : la coordination seulement entre deux termes de même fonction
        coord = em(e, "CUM_TUM") if corrige else em(e, "CUM_TUM", "SUBORD_TUM")
        return And(Implies(And(m(e, "cum"), em(e, "SUBORD", "SUBORD_TUM")), a(s, "SCONJ", "mark", "advcl")),
                   Implies(And(m(e, "cum"), em(e, "REGIT_CAS")), a(s, "ADP", "case")),
                   Implies(And(m(e, "cum"), coord), a(s, "CCONJ", "cc")))

    def r_cor6(e, s):      # COR-6 : totiens… quotiens : la proposition est comparative, advcl:cmp ; le relatif garde
        # sa fonction (REL-3) ; « sans corrélatif », advcl:cmp du prédicat (20 décembre : quantus, qualis, quot)
        cond = And(m(e, "quotiens"), em(e, "AVEC_TOTIENS") if corrige else em(e, "AVEC_TOTIENS", "SUBORD"))
        return Implies(cond, And(s["upos"] == UPA["ADV"], s["rel"] == RA2["advmod_tmod"],
                                 s["prop"] == PRA["advcl_cmp"]))

    return [("LT-3", r_lt3), ("PRE-4", r_pre4), ("CIR-5", r_cir5), ("CIR-4/CO-6", r_cir4), ("NEG", r_neg),
            ("INT-1", r_int1), ("CIR-2/3", r_cir23), ("COR-6", r_cor6),
            ("CIR test 2/CO-6", r_cum)]


# ============================================================================================== NEG
# Négateurs et mots négatifs (NEG-1 à NEG-6, NEG-10) ; la négation seule (NEG-7) relève de la famille ell.
EMPLOIS_NEG = {
    "non": "PROP LOCAL", "haud": "PROP LOCAL", "ne": "PROHIB NE_QUIDEM SUBORD", "nec": "COORD PAS_MEME",
    "minus": "ATTENUE", "nihil": "PRONOM ADVERBIAL", "nemo": "PRONOM", "nullus": "DETERMINANT",
    "numquam": "TEMPS", "nusquam": "LIEU", "nequaquam": "ADVERBE",
}
LexN, LXN = enum("LexN", list(EMPLOIS_NEG))
EmploiN, EMN = enum("EmploiN", sorted({u for v in EMPLOIS_NEG.values() for u in v.split()}))
UposN, UPN = enum("UposN", ["PART", "ADV", "CCONJ", "SCONJ", "PRON", "DET"])
RelN, RLN = enum("RelN", ["advmod_neg", "advmod", "advmod_tmod", "advmod_lmod", "cc", "mark", "fonction", "obl",
                          "det"])
TeteN, TN = enum("TeteN", ["PREDICAT", "MOT", "CONJOINT", "PREDICAT_SUBORDONNEE"])


def neg_entree():
    return dict(lex=Const("lex_n", LexN), emploi=Const("emploi_n", EmploiN))


def neg_sortie(s=""):
    return dict(upos=Const("upos_n" + s, UposN), rel=Const("rel_n" + s, RelN), tete=Const("tete_n" + s, TeteN))


def neg_domaine(e):
    return Or([And(e["lex"] == LXN[l], un(e["emploi"], EMN, u.split())) for l, u in EMPLOIS_NEG.items()])


def regles_neg(ancienne):
    corrige = not ancienne

    def m(e, *ls):
        return un(e["lex"], LXN, ls)

    def em(e, *us):
        return un(e["emploi"], EMN, us)

    def a(s, up, rel, tete):
        return And(s["upos"] == UPN[up], s["rel"] == RLN[rel], s["tete"] == TN[tete])

    def r_neg12(e, s):     # NEG-1 : non, haud, ne adverbe : PART advmod:neg ; NEG-2 : proposition ou constituant
        return And(Implies(And(m(e, "non", "haud"), em(e, "PROP")), a(s, "PART", "advmod_neg", "PREDICAT")),
                   Implies(And(m(e, "non", "haud"), em(e, "LOCAL")), a(s, "PART", "advmod_neg", "MOT")))

    def r_neg34(e, s):     # NEG-3 : ne prohibitif PART advmod:neg, ne subordonnant SCONJ mark ; NEG-4 : ne… quidem
        return And(Implies(em(e, "PROHIB"), a(s, "PART", "advmod_neg", "PREDICAT")),
                   Implies(em(e, "SUBORD"), a(s, "SCONJ", "mark", "PREDICAT_SUBORDONNEE")),
                   Implies(em(e, "NE_QUIDEM"), a(s, "PART", "advmod_neg", "MOT")))

    def r_neg5(e, s):      # NEG-5 : nec CCONJ cc du conjoint ; « pas même » PART (depuis le 22 décembre 2026) advmod:neg
        return And(Implies(em(e, "COORD"), a(s, "CCONJ", "cc", "CONJOINT")),
                   Implies(em(e, "PAS_MEME"), a(s, "PART" if corrige else "CCONJ", "advmod_neg", "MOT")))

    def r_neg6(e, s):      # NEG-6 : nemo, nihil PRON ; nullus DET ; numquam, nusquam, nequaquam ADV ; nihil adverbial obl
        # (ces mots gardent leur fonction : leur tête est celle de la fonction, notée PREDICAT par convention)
        return And(Implies(em(e, "PRONOM", "TEMPS", "LIEU", "ADVERBE"), s["tete"] == TN["PREDICAT"]),Implies(em(e, "PRONOM"), And(s["upos"] == UPN["PRON"], s["rel"] == RLN["fonction"])),
                   Implies(em(e, "ADVERBIAL"), a(s, "PRON", "obl", "PREDICAT")),
                   Implies(em(e, "DETERMINANT"), a(s, "DET", "det", "MOT")),
                   Implies(em(e, "TEMPS"), And(s["upos"] == UPN["ADV"], s["rel"] == RLN["advmod_tmod"])),
                   Implies(em(e, "LIEU"), And(s["upos"] == UPN["ADV"], s["rel"] == RLN["advmod_lmod"])),
                   Implies(em(e, "ADVERBE"), And(s["upos"] == UPN["ADV"], s["rel"] == RLN["advmod"])))

    def r_neg10(e, s):     # NEG-10 : minus ADV advmod ; « seuls non, haud et ne adverbe sont advmod:neg (NEG-1) »
        seuls = And(Not(m(e, "non", "haud", "ne")), Not(And(m(e, "nec"), em(e, "PAS_MEME"))) if corrige  # 20 déc.
                    else BoolVal(True))
        return And(Implies(em(e, "ATTENUE"), a(s, "ADV", "advmod", "MOT")),
                   Implies(And(Not(m(e, "non", "haud", "ne")), seuls), s["rel"] != RLN["advmod_neg"]))

    return [("NEG-1/2", r_neg12), ("NEG-3/4", r_neg34), ("NEG-5", r_neg5), ("NEG-6", r_neg6), ("NEG-10", r_neg10)]


# ============================================================================================== ELL
# Ellipse : quel reste est promu quand le verbe manque ? Rangs d'ELL-1 : nsubj > obj > obl > advmod.
ContexteE, CE = enum("ContexteE", ["COORD", "REPONSE", "MANIERE", "DEGRE_UN", "DEGRE_DEUX", "SUBORD", "NEG_SEULE",
                                   "SUM_ABSENT"])
ResteE, RE = enum("ResteE", ["NSUBJ", "OBJ", "OBL", "NEG", "ADVMOD", "AUCUN"])   # NEG : non, haud ; AUCUN : rien promu
RANGS = ["NSUBJ", "OBJ", "OBL", "NEG", "ADVMOD"]   # NEG et ADVMOD sont tous deux advmod : la gauche décide


def ell_entree():
    d = {r: Bool("reste_" + r.lower()) for r in RANGS}
    d.update(contexte=Const("contexte_e", ContexteE), premier=Const("premier_e", ResteE))
    return d


def ell_sortie(s=""):
    return dict(promu=Const("promu_e" + s, ResteE))


def ell_domaine(e):
    c = e["contexte"]
    n = Sum([If(e[r], 1, 0) for r in RANGS])
    return And(
        n >= 1, n <= 2,
        Or([And(e["premier"] == RE[r], e[r]) for r in RANGS]),           # le reste le plus à gauche est présent
        Implies(c == CE["DEGRE_UN"], n == 1), Implies(c == CE["DEGRE_DEUX"], n == 2),
        Implies(c == CE["NEG_SEULE"], e["NEG"]),
        Implies(c != CE["NEG_SEULE"], Not(e["NEG"])),
    )


def regles_ell(ancienne):
    corrige = not ancienne

    def co(e, *cs):
        return un(e["contexte"], CE, cs)

    def rang_elle1(e, s):  # le premier disponible dans l'ordre ; à rang égal (NEG, ADVMOD), le plus à gauche
        conds, deja = [], []
        for r in RANGS:
            if r in ("NEG", "ADVMOD"):
                break
            conds.append(Implies(And(e[r], *[Not(e[d]) for d in deja]), s["promu"] == RE[r]))
            deja.append(r)
        aucun_haut = And(*[Not(e[d]) for d in deja])
        conds.append(Implies(aucun_haut, s["promu"] == e["premier"]))
        return And(conds)

    def r_ell1(e, s):      # ELL-1, ELL-3, CIR-6, COR-2 : promotion selon l'ordre des relations
        return Implies(co(e, "COORD", "REPONSE", "MANIERE", "SUBORD"), rang_elle1(e, s))

    def r_cmp(e, s):       # CMP-2 : un seul terme, pas d'ellipse ; CMP-3 : « avec le premier reste promu » (ELL-1)
        # avant le 20 décembre : « le premier reste promu » et le renvoi à ELL-1, lus ensemble ; depuis : l'ordre d'ELL-1
        deux = rang_elle1(e, s) if corrige else And(s["promu"] == e["premier"], rang_elle1(e, s))
        return And(Implies(co(e, "DEGRE_UN"), s["promu"] == RE["AUCUN"]), Implies(co(e, "DEGRE_DEUX"), deux))

    def r_neg7(e, s):      # NEG-7 : « Le négateur est alors le reste promu selon ELL-1 » ; ses autres restes orphan
        # avant le 20 décembre : le négateur est promu, « selon ELL-1 » ; depuis : seul, il est promu ; avec un autre reste
        # (non ego), ELL-1 choisit, et le négateur est orphan
        if corrige:
            return Implies(co(e, "NEG_SEULE"), rang_elle1(e, s))
        return Implies(co(e, "NEG_SEULE"), And(s["promu"] == RE["NEG"], rang_elle1(e, s)))

    def r_ell4(e, s):      # ELL-4 : sum absent : SV-1, pas de promotion
        return Implies(co(e, "SUM_ABSENT"), s["promu"] == RE["AUCUN"])

    return [("ELL-1/3, CIR-6, COR-2", r_ell1), ("CMP-2/3", r_cmp), ("NEG-7", r_neg7), ("ELL-4", r_ell4)]


# ============================================================================================= INTJ
# Interjections, formules et verbes en incise (VOC-3 à VOC-6, MOD-1 à MOD-3, OR-4).
EMPLOIS_INTJ = {
    "o": "DEVANT_NOM SEULE INCISE O_SI", "heu": "INCISE SEULE DATIF_SANS_VERBE DATIF_AVEC_VERBE",
    "uae": "DATIF_SANS_VERBE DATIF_AVEC_VERBE", "ecce": "NOM_SANS_VERBE INCISE", "hercle": "INCISE",
    "age": "DEVANT_IMPER", "sis": "FORMULE", "quaeso": "PARENTHESE", "amabo": "PARENTHESE",
    "credo": "PARENTHESE REGIT_PROP", "uide": "PARENTHESE REGIT_SUBJ", "fac": "REGIT_SUBJ",
    "utinam": "SOUHAIT", "salue": "IMPERATIF",
}
LexI, LXI = enum("LexI", list(EMPLOIS_INTJ))
EmploiI, EMI = enum("EmploiI", sorted({u for v in EMPLOIS_INTJ.values() for u in v.split()}))
UposI, UPI = enum("UposI", ["INTJ", "VERB", "ADV"])
RelI, RLI = enum("RelI", ["discourse", "root", "parataxis_reporting", "advmod", "tete_ccomp"])
TeteI, TI = enum("TeteI", ["NOM_SUIVANT", "PREDICAT", "AUCUNE"])


def intj_entree():
    return dict(lex=Const("lex_i", LexI), emploi=Const("emploi_i", EmploiI))


def intj_sortie(s=""):
    return dict(upos=Const("upos_i" + s, UposI), rel=Const("rel_i" + s, RelI), tete=Const("tete_i" + s, TeteI))


def intj_domaine(e):
    return Or([And(e["lex"] == LXI[l], un(e["emploi"], EMI, u.split())) for l, u in EMPLOIS_INTJ.items()])


def regles_intj(ancienne):
    def m(e, *ls):
        return un(e["lex"], LXI, ls)

    def em(e, *us):
        return un(e["emploi"], EMI, us)

    def a(s, up, rel, tete):
        return And(s["upos"] == UPI[up], s["rel"] == RLI[rel], s["tete"] == TI[tete])

    interj = ["o", "heu", "uae", "ecce", "hercle"]

    def r_voc3(e, s):      # VOC-3 : INTJ ; discourse du prédicat ; o devant le nom : du nom ; seule : racine
        i = m(e, *interj)
        return And(Implies(i, s["upos"] == UPI["INTJ"]),
                   Implies(And(i, em(e, "INCISE", "O_SI")), a(s, "INTJ", "discourse", "PREDICAT")),
                   Implies(And(i, em(e, "DEVANT_NOM")), a(s, "INTJ", "discourse", "NOM_SUIVANT")),
                   Implies(And(i, em(e, "SEULE")), a(s, "INTJ", "root", "AUCUNE")))

    def r_voc4(e, s):      # VOC-4 : ecce + nom : le nom est la racine, ecce discourse du nom
        return Implies(em(e, "NOM_SANS_VERBE"), a(s, "INTJ", "discourse", "NOM_SUIVANT"))

    def r_voc5(e, s):      # VOC-5 : uae uictis : l'interjection racine ; avec un verbe, discourse du verbe
        return And(Implies(em(e, "DATIF_SANS_VERBE"), a(s, "INTJ", "root", "AUCUNE")),
                   Implies(em(e, "DATIF_AVEC_VERBE"), a(s, "INTJ", "discourse", "PREDICAT")))

    def r_voc6_mod2(e, s):  # VOC-6, MOD-2 : age VERB discourse ; sis ADV discourse ; quaeso, amabo : OR-4 ; salue
        return And(Implies(em(e, "DEVANT_IMPER"), a(s, "VERB", "discourse", "PREDICAT")),
                   Implies(em(e, "FORMULE"), a(s, "ADV", "discourse", "PREDICAT")),
                   Implies(And(m(e, "quaeso", "amabo"), em(e, "PARENTHESE")),
                           a(s, "VERB", "parataxis_reporting", "PREDICAT")),
                   Implies(em(e, "IMPERATIF"), a(s, "VERB", "root", "AUCUNE")))

    def r_or4(e, s):       # OR-4 : credo, uideo… en parenthèse, sans proposition régie : parataxis:reporting
        return Implies(And(m(e, "credo", "uide"), em(e, "PARENTHESE")),
                       a(s, "VERB", "parataxis_reporting", "PREDICAT"))

    def r_mod13(e, s):     # MOD-1 : utinam ADV advmod ; MOD-3 : fac, uide + subjonctif : ccomp ; ACI : credo + prop
        # (un verbe qui régit une proposition est un prédicat : sa tête n'est pas en cause, notée AUCUNE)
        return And(Implies(em(e, "SOUHAIT"), a(s, "ADV", "advmod", "PREDICAT")),
                   Implies(em(e, "REGIT_SUBJ", "REGIT_PROP"), a(s, "VERB", "tete_ccomp", "AUCUNE")))

    return [("VOC-3", r_voc3), ("VOC-4", r_voc4), ("VOC-5", r_voc5), ("VOC-6/MOD-2", r_voc6_mod2), ("OR-4", r_or4),
            ("MOD-1/3", r_mod13)]


# ============================================================================================== NUM
EMPLOIS_NUM = {
    "unus": "AVEC_NOM SEUL", "duo": "AVEC_NOM SEUL MULTIPLICATEUR COMPOSE_SUITE", "uiginti": "COMPOSE_TETE COMPOSE_ET",
    "mille": "AVEC_NOM AVEC_GENITIF", "milia": "AVEC_GENITIF", "primus": "ORD_AVEC_NOM ORD_SEUL",
    "primum": "ORDRE", "romain": "ROMAIN_CARD ROMAIN_ORD", "singuli": "AVEC_NOM", "bis": "MULT_NOMBRE MULT_VERBE",
    "circiter": "DEVANT_NOMBRE", "ad": "DEVANT_NOMBRE", "plus": "DEVANT_NOMBRE",
}
LexU, LXU = enum("LexU", list(EMPLOIS_NUM))
EmploiU, EMU = enum("EmploiU", sorted({u for v in EMPLOIS_NUM.values() for u in v.split()}))
UposU, UPU = enum("UposU", ["NUM", "ADJ", "ADV"])
RelU, RLU = enum("RelU", ["nummod", "fonction", "amod", "flat", "conj", "advmod"])
TeteU, TU = enum("TeteU", ["NOM", "NOMBRE", "VERBE", "PREMIER", "PROPRE"])   # PROPRE : tête de son groupe


def num_entree():
    return dict(lex=Const("lex_u", LexU), emploi=Const("emploi_u", EmploiU))


def num_sortie(s=""):
    return dict(upos=Const("upos_u" + s, UposU), rel=Const("rel_u" + s, RelU), tete=Const("tete_u" + s, TeteU))


def num_domaine(e):
    return Or([And(e["lex"] == LXU[l], un(e["emploi"], EMU, u.split())) for l, u in EMPLOIS_NUM.items()])


def regles_num(ancienne):
    corrige = not ancienne

    def m(e, *ls):
        return un(e["lex"], LXU, ls)

    def em(e, *us):
        return un(e["emploi"], EMU, us)

    def a(s, up, rel, tete):
        return And(s["upos"] == UPU[up], s["rel"] == RLU[rel], s["tete"] == TU[tete])

    cardinaux = ["unus", "duo", "uiginti", "mille", "milia"]

    def r_num1(e, s):      # NUM-1, DET-4 : cardinal NUM ; avec un nom nummod ; seul, sa fonction
        c = m(e, *cardinaux)
        return And(Implies(c, s["upos"] == UPU["NUM"]),
                   Implies(And(c, em(e, "AVEC_NOM")), a(s, "NUM", "nummod", "NOM")),
                   Implies(And(c, em(e, "SEUL")), a(s, "NUM", "fonction", "PROPRE")))

    def r_num2(e, s):      # NUM-2 : milia tête, multiplicateur nummod ; « mille au singulier, accordé ou
        # indéclinable, est nummod du nom (mille passus) » ; test 1 : s'il régit un génitif, c'est la tête ;
        # depuis le 20 décembre, NUM-2 le dit : mille passuum, mille tête
        mille_nummod = em(e, "AVEC_NOM") if corrige else em(e, "AVEC_NOM", "AVEC_GENITIF")
        return And(Implies(m(e, "milia"), a(s, "NUM", "fonction", "PROPRE")),
                   Implies(em(e, "MULTIPLICATEUR"), a(s, "NUM", "nummod", "NOMBRE")),
                   Implies(And(m(e, "mille"), mille_nummod), a(s, "NUM", "nummod", "NOM")))

    def r_test1(e, s):
        return Implies(em(e, "AVEC_GENITIF"), a(s, "NUM", "fonction", "PROPRE"))

    def r_num3(e, s):      # NUM-3 : composé sans conjonction : premier tête, suivants flat ; avec et : conj
        return And(Implies(em(e, "COMPOSE_TETE"), And(s["upos"] == UPU["NUM"], s["tete"] == TU["NOM"],
                                                      s["rel"] == RLU["nummod"])),
                   Implies(em(e, "COMPOSE_SUITE"), a(s, "NUM", "flat", "PREMIER")),
                   Implies(em(e, "COMPOSE_ET"), a(s, "NUM", "conj", "PREMIER")))

    def r_num4(e, s):      # NUM-4 : ordinaux ADJ amod ; seuls, leur fonction ; primum ADV advmod
        return And(Implies(em(e, "ORD_AVEC_NOM"), a(s, "ADJ", "amod", "NOM")),
                   Implies(em(e, "ORD_SEUL"), a(s, "ADJ", "fonction", "PROPRE")),
                   Implies(em(e, "ORDRE"), a(s, "ADV", "advmod", "VERBE")))

    def r_num56(e, s):     # NUM-5 : chiffre romain NUM nummod ou ADJ amod ; NUM-6 : distributifs ADJ amod, bis ADV
        return And(Implies(em(e, "ROMAIN_CARD"), a(s, "NUM", "nummod", "NOM")),
                   Implies(em(e, "ROMAIN_ORD"), a(s, "ADJ" if corrige else "NUM", "amod", "NOM")),   # 22 déc.
                   Implies(m(e, "singuli"), a(s, "ADJ", "amod", "NOM")),
                   Implies(em(e, "MULT_NOMBRE"), a(s, "ADV", "advmod", "NOMBRE")),
                   Implies(em(e, "MULT_VERBE"), a(s, "ADV", "advmod", "VERBE")))

    def r_pre4(e, s):      # PRE-4 : ad, circiter, plus devant un nombre : ADV advmod du nombre
        return Implies(em(e, "DEVANT_NOMBRE"), a(s, "ADV", "advmod", "NOMBRE"))

    def r_nom6(e, s):      # NOM-6 : un adverbe qui modifie « un nom ou un groupe nominal (circiter mille) » en dépend ;
        # depuis le 20 décembre : du mot qu'il modifie, le nombre dans circiter mille (PRE-4)
        return (BoolVal(True) if corrige else
                Implies(And(m(e, "circiter"), em(e, "DEVANT_NOMBRE")), a(s, "ADV", "advmod", "NOM")))

    return [("NUM-1/DET-4", r_num1), ("NUM-2", r_num2), ("NUM test 1", r_test1), ("NUM-3", r_num3),
            ("NUM-4", r_num4), ("NUM-5/6", r_num56), ("PRE-4", r_pre4), ("NOM-6", r_nom6)]


# =============================================================================================== AG
# Complément d'un verbe passif ou d'une forme en -nd- : agent, cause, origine, intermédiaire.
MarqueG, MG = enum("MarqueG", ["AB_ABL", "DAT", "ABL_SEUL", "PER_ACC"])
VerbeG, VG = enum("VerbeG", ["PASSIF", "PARFAIT_PASSIF", "IMPERS_PASSIF", "GDV_SUM", "GDV_ACCORDE", "NATUS",
                             "ACTIF"])
SensG, SG = enum("SensG", ["AGENT", "CHOSE", "ORIGINE", "SEPARATION_LIEU", "SEPARATION_AUTRE", "INTERMEDIAIRE",
                           "ARG_VERBE", "LIBRE"])
RelG, RG = enum("RelG", ["obl_agent", "obl", "obl_lmod", "obl_arg"])


def ag_entree():
    return dict(marque=Const("marque_g", MarqueG), verbe=Const("verbe_g", VerbeG), sens=Const("sens_g", SensG))


def ag_sortie(s=""):
    return dict(rel=Const("rel_g" + s, RelG))


def ag_domaine(e):
    mq, v, se = e["marque"], e["verbe"], e["sens"]
    return And(
        Implies(se == SG["AGENT"], And(v != VG["ACTIF"], v != VG["NATUS"])),
        Implies(se == SG["INTERMEDIAIRE"], mq == MG["PER_ACC"]),
        Implies(mq == MG["PER_ACC"], se == SG["INTERMEDIAIRE"]),
        Implies(se == SG["ORIGINE"], And(v == VG["NATUS"], un(mq, MG, ["AB_ABL", "ABL_SEUL"]))),
        Implies(v == VG["NATUS"], se == SG["ORIGINE"]),
        Implies(un(se, SG, ["SEPARATION_LIEU", "SEPARATION_AUTRE"]), mq == MG["AB_ABL"]),
        Implies(se == SG["CHOSE"], mq == MG["ABL_SEUL"]),
        Implies(mq == MG["DAT"], un(se, SG, ["AGENT", "ARG_VERBE", "LIBRE"])),
        Implies(un(se, SG, ["ARG_VERBE", "LIBRE"]), mq == MG["DAT"]),
        # AG-2 : le datif d'agent accompagne l'adjectif verbal et le parfait passif (IMP-5 : mihi deliberatum est)
        Implies(And(mq == MG["DAT"], se == SG["AGENT"]), un(v, VG, ["GDV_SUM", "GDV_ACCORDE", "PARFAIT_PASSIF",
                                                                    "IMPERS_PASSIF"])),
    )


def regles_ag(ancienne):
    corrige = not ancienne

    def mq(e, *xs):
        return un(e["marque"], MG, xs)

    def ve(e, *xs):
        return un(e["verbe"], VG, xs)

    def se(e, *xs):
        return un(e["sens"], SG, xs)

    passifs = ["PASSIF", "PARFAIT_PASSIF", "IMPERS_PASSIF"] + (["GDV_SUM", "GDV_ACCORDE"] if corrige else [])  # 20 déc. : adjectif verbal

    def r_ag1(e, s):       # AG-1 : a/ab + ablatif d'un verbe passif, celui qui serait sujet : obl:agent
        return Implies(And(mq(e, "AB_ABL"), se(e, "AGENT"), ve(e, *passifs)), s["rel"] == RG["obl_agent"])

    def r_ag2(e, s):       # AG-2 : datif d'agent avec l'adjectif verbal et le parfait passif ; IMP-5
        return Implies(And(mq(e, "DAT"), se(e, "AGENT")), s["rel"] == RG["obl_agent"])

    def r_ag345(e, s):     # AG-3 chose obl ; AG-4 origine obl, séparation obl ou obl:lmod ; AG-5 per obl ; test
        return And(Implies(se(e, "CHOSE"), s["rel"] == RG["obl"]),
                   Implies(se(e, "ORIGINE"), s["rel"] == RG["obl"]),
                   Implies(se(e, "SEPARATION_LIEU"), s["rel"] == RG["obl_lmod"]),
                   Implies(se(e, "SEPARATION_AUTRE"), s["rel"] == RG["obl"]),
                   Implies(se(e, "INTERMEDIAIRE"), s["rel"] == RG["obl"]),
                   Implies(mq(e, "ABL_SEUL", "PER_ACC"), s["rel"] != RG["obl_agent"]),
                   # test : l'ablatif seul d'une personne n'est jamais obl:agent ; il reste obl (AG-3)
                   Implies(mq(e, "ABL_SEUL"), s["rel"] == RG["obl"]))

    def r_obq(e, s):       # OBQ-1/2/3, IMP-5 : datif exigé obl:arg, libre obl
        return And(Implies(se(e, "ARG_VERBE"), s["rel"] == RG["obl_arg"]), Implies(se(e, "LIBRE"), s["rel"] == RG["obl"]))

    return [("AG-1", r_ag1), ("AG-2", r_ag2), ("AG-3/4/5", r_ag345), ("OBQ", r_obq)]


# ============================================================================================ USUS
# Couche Usus : la valeur que US-6 impose (ou que US-3 prévoit), la relation que donnent les autres fiches, et les
# relations que US-3 admet ; puis ce que verifier.py déduit et admet.
ConstU, CU = enum("ConstU", ["GEN_QUANT", "GEN_SUPERLATIF", "GEN_PRIX_SUM", "GEN_POSS_SUM", "OBJ_INTERNE",
                             "ABL_MESURE"])
# GEN_PRIX_SUM : magni est ; GEN_POSS_SUM : hoc regis est
PlaceU, PLU = enum("PlaceU", ["PRINCIPALE", "ENCHASSEE"])      # la proposition avec sum est principale ou non
RelUs, RU = enum("RelUs", ["nmod", "obl", "obj", "root", "ccomp", "xcomp"])
UsusU, UU = enum("UsusU", ["Part", "Pret", "Poss", "Int", "Mens", "aucune"])
# Ce que fait verifier.py (usus_deduit, verifier_usus) : Part déduit sur un nmod et sur le obl d'un superlatif,
# Pret sur un attribut tête avec cop quelle que soit sa relation ; US-3 admet obj pour Int et l'attribut tête
VERIF_PART_RELS = ["nmod", "obl"]
VERIF_PRET_RELS = ["root", "xcomp", "ccomp"]       # ccomp : attribut tête avec cop
VERIF_ADMISES = ["nmod", "obl", "root", "xcomp", "ccomp"]


def usus_entree():
    return dict(const=Const("const_u", ConstU), place=Const("place_u", PlaceU))


def usus_sortie(s=""):
    return dict(rel=Const("rel_us" + s, RelUs), usus=Const("usus_u" + s, UsusU))


def usus_domaine(e):
    return Implies(e["place"] == PLU["ENCHASSEE"], un(e["const"], CU, ["GEN_PRIX_SUM", "GEN_POSS_SUM"]))


def regles_usus(ancienne):
    corrige = not ancienne

    def co(e, *xs):
        return un(e["const"], CU, xs)

    def r_relations(e, s):  # NOM-2 : quantificateur nmod, superlatif obl ; COP-1 : attribut tête ; OBQ-7 ; CMP-6
        attr = co(e, "GEN_PRIX_SUM", "GEN_POSS_SUM")
        return And(Implies(co(e, "GEN_QUANT"), s["rel"] == RU["nmod"]),
                   Implies(co(e, "GEN_SUPERLATIF"), s["rel"] == RU["obl"]),
                   Implies(And(attr, e["place"] == PLU["PRINCIPALE"]), s["rel"] == RU["root"]),
                   Implies(And(attr, e["place"] == PLU["ENCHASSEE"]), s["rel"] == RU["ccomp"]),
                   Implies(co(e, "OBJ_INTERNE"), s["rel"] == RU["obj"]),
                   Implies(co(e, "ABL_MESURE"), s["rel"] == RU["obl"]))

    def r_us6(e, s):       # US-6 : Part, Pret, Mens imposés ; US-3 : Int pour l'objet interne, Poss pour l'attribut
        return And(Implies(co(e, "GEN_QUANT", "GEN_SUPERLATIF"), s["usus"] == UU["Part"]),
                   Implies(co(e, "GEN_PRIX_SUM"), s["usus"] == UU["Pret"]),
                   Implies(co(e, "GEN_POSS_SUM"), s["usus"] == UU["Poss"]),
                   Implies(co(e, "OBJ_INTERNE"), s["usus"] == UU["Int"]),
                   Implies(co(e, "ABL_MESURE"), s["usus"] == UU["Mens"]))

    def r_us3(e, s):       # US-3 : « Les relations admises sont donc obl, …, root, xcomp » ; depuis le 20 décembre :
        # obj pour Int, et la relation de sa proposition pour un attribut tête avec sum
        admises = ["nmod", "obl", "root", "xcomp"] + (["obj", "ccomp"] if corrige else [])
        return Implies(s["usus"] != UU["aucune"], un(s["rel"], RU, admises))

    return [("NOM-2/COP-1/OBQ-7/CMP-6", r_relations), ("US-6", r_us6), ("US-3", r_us3)]


# ============================================================================================ FIX
# Expressions figées : FIX-1 (contiguïté, catégorie gardée), FIX-2 (liste fermée), CIR-5 (subordonnants composés),
# FOC-3 (etiam si), ORD-5 (-cumque séparé). Sortie : l'expression est-elle fixed, et quelle catégorie a son premier mot.
ExprF, XF = enum("ExprF", ["SUBORD_ADV", "ETIAM_SI", "NE_QUIDEM", "QUAM_OB_REM", "NESCIO_QUIS", "CUMQUE"])
# SUBORD_ADV : simul ac, postea quam, ante quam, prius quam, tam etsi (premier mot adverbe hors de l'expression)
StructF, SF = enum("StructF", ["FIXED", "LIBRE"])
Upos1F, U1F = enum("Upos1F", ["PROPRE", "SCONJ"])


def fix_entree():
    return dict(expr=Const("expr_f", ExprF), contigu=Bool("contigu_f"))


def fix_sortie(s=""):
    return dict(struct=Const("struct_f" + s, StructF), upos1=Const("upos1_f" + s, Upos1F))


def fix_domaine(e):
    # -cumque contigu s'écrit en un mot (quicumque) ; les autres sont étudiés écrits en contact
    return If(e["expr"] == XF["CUMQUE"], Not(e["contigu"]), e["contigu"])


def regles_fix(ancienne):
    corrige = not ancienne

    def x(e, *ns):
        return un(e["expr"], XF, ns)

    def r_fix1(e, s):      # FIX-1 : suite de mots contigus ; chaque mot garde sa catégorie
        contig = Or(e["contigu"], x(e, "CUMQUE")) if corrige else e["contigu"]
        return Implies(s["struct"] == SF["FIXED"], And(contig, s["upos1"] == U1F["PROPRE"]))

    def r_fix2(e, s):      # FIX-2 : liste fermée ; depuis le 21 décembre, avec -cumque séparé (ORD-5)
        liste = ["SUBORD_ADV", "ETIAM_SI", "NE_QUIDEM", "QUAM_OB_REM", "NESCIO_QUIS"] + (["CUMQUE"] if corrige else [])
        return (s["struct"] == SF["FIXED"]) == x(e, *liste)

    def r_cir5(e, s):      # CIR-5 : contigus, « le premier mot est SCONJ mark, les suivants fixed » ; depuis le 21
        # décembre : le premier mot garde sa catégorie (FIX-1)
        sortie = (s["struct"] == SF["FIXED"]) if corrige else And(s["struct"] == SF["FIXED"],
                                                                   s["upos1"] == U1F["SCONJ"])
        return Implies(And(x(e, "SUBORD_ADV", "ETIAM_SI"), e["contigu"]), sortie)

    def r_foc3(e, s):      # FOC-3 : « Si la portée est une proposition subordonnée (etiam si, praesertim cum), la
        # particule dépend du prédicat de cette subordonnée » ; depuis le 21 décembre : sauf etiam si (CIR-5)
        return BoolVal(True) if corrige else Implies(x(e, "ETIAM_SI"), s["struct"] == SF["LIBRE"])

    def r_ord5(e, s):      # ORD-5 : -cumque séparé dépend du pronom en fixed
        return Implies(x(e, "CUMQUE"), s["struct"] == SF["FIXED"])

    return [("FIX-1", r_fix1), ("FIX-2", r_fix2), ("CIR-5", r_cir5), ("FOC-3", r_foc3), ("ORD-5", r_ord5)]


# ============================================================================================ PUNCT
# EX-6 : rattachement d'un signe de ponctuation. Entrée : le signe, et les cas qu'il remplit à la fois.
SigneP, SGP = enum("SigneP", ["FINAL", "VIRGULE"])
AttP, AP = enum("AttP", ["RACINE", "TETE_UNITE", "CONJOINT_SUIVANT", "PLUS_HAUT"])


def punct_entree():
    return dict(signe=Const("signe_p", SigneP), apres=Bool("apres_unite_p"), avant=Bool("avant_unite_p"),
                conj=Bool("entre_conjoints_p"))


def punct_sortie(s=""):
    return dict(att=Const("att_p" + s, AttP))


def punct_domaine(e):
    # un signe final n'ouvre rien et ne sépare pas de conjoints
    return Implies(e["signe"] == SGP["FINAL"], And(Not(e["avant"]), Not(e["conj"])))


def regles_punct(ancienne):
    corrige = not ancienne

    def r_ex6(e, s):
        final, apres, avant, conj = e["signe"] == SGP["FINAL"], e["apres"], e["avant"], e["conj"]
        if corrige:        # depuis le 21 décembre : les cas sont pris dans l'ordre
            return s["att"] == If(final, AP["RACINE"], If(apres, AP["TETE_UNITE"],
                                  If(conj, AP["CONJOINT_SUIVANT"], If(avant, AP["TETE_UNITE"], AP["PLUS_HAUT"]))))
        return And(Implies(conj, s["att"] == AP["CONJOINT_SUIVANT"]),
                   Implies(Or(apres, avant), s["att"] == AP["TETE_UNITE"]),
                   Implies(final, s["att"] == AP["RACINE"]),
                   Implies(Not(Or(final, apres, avant, conj)), s["att"] == AP["PLUS_HAUT"]))

    return [("EX-6", r_ex6)]


# ============================================================================================ POS
# POS-1 / POS-3 / NOM-1 : génitif de is, ille, hic… auprès d'un nom au génitif. La forme est la même (patris eius
# « de son père », eius rei « de cette chose ») ; le sens dit si le pronom désigne le possesseur ou la chose même.
SensP, SNP = enum("SensP", ["POSSESSEUR", "MEME_REFERENT"])
RelPo, RPO = enum("RelPo", ["nmod", "det"])


def pos_entree():
    return dict(sens=Const("sens_po", SensP), accord=Bool("accord_formel_po"))


def pos_sortie(s=""):
    return dict(rel=Const("rel_po" + s, RelPo))


def pos_domaine(e):
    return Implies(e["sens"] == SNP["MEME_REFERENT"], e["accord"])


def regles_pos(ancienne):
    corrige = not ancienne

    def r_nom1(e, s):      # NOM-1 : le génitif complément d'un nom est nmod
        return Implies(e["sens"] == SNP["POSSESSEUR"], s["rel"] == RPO["nmod"])

    def r_pos1(e, s):      # POS-1 : « génitif non accordé … complément d'un nom est nmod »
        cond = e["sens"] == SNP["POSSESSEUR"] if corrige else Not(e["accord"])
        return Implies(cond, s["rel"] == RPO["nmod"])

    def r_pos3(e, s):      # POS-3 : « démonstratif accordé au génitif avec un nom au génitif est det » ; depuis le
        # 21 décembre : qui désigne la même chose que le nom
        cond = e["sens"] == SNP["MEME_REFERENT"] if corrige else e["accord"]
        return Implies(cond, s["rel"] == RPO["det"])

    return [("NOM-1", r_nom1), ("POS-1", r_pos1), ("POS-3", r_pos3)]


# ============================================================================================ FOC
# Particules d'emphase : FOC-1 (elles dépendent de leur portée), FOC-3 (la place dit où est la portée), FOC-5
# (non solum / non modo… sed etiam). Sortie : la particule dépend-elle de sa portée, du mot qui la précède ou de
# celui qui la suit.
ClasseF, CLF = enum("ClasseF", ["SUIT", "PRECEDE"])     # SUIT : quoque, solum, modo… ; PRECEDE : etiam, saltem…
CtxF, CXF = enum("CtxF", ["ORDINAIRE", "NON_SOLUM"])     # NON_SOLUM : solum / modo dans non solum… sed etiam
PosF, PSF = enum("PosF", ["AVANT", "APRES"])             # place de la portée par rapport à la particule
TeteF, TF = enum("TeteF", ["MOT_PRECEDENT", "MOT_SUIVANT"])


def foc_entree():
    return dict(classe=Const("classe_fo", ClasseF), ctx=Const("ctx_fo", CtxF), portee=Const("portee_fo", PosF))


def foc_sortie(s=""):
    return dict(tete=Const("tete_fo" + s, TeteF))


def foc_domaine(e):
    # hors de non solum, la particule est à sa place ; dans non solum X, solum est avant X (le sens le dit)
    return If(e["ctx"] == CXF["NON_SOLUM"],
              And(e["classe"] == CLF["SUIT"], e["portee"] == PSF["APRES"]),
              (e["portee"] == PSF["AVANT"]) == (e["classe"] == CLF["SUIT"]))


def regles_foc(ancienne):
    corrige = not ancienne

    def r_foc1(e, s):      # FOC-1 : la particule dépend du mot qui est sa portée
        return s["tete"] == If(e["portee"] == PSF["AVANT"], TF["MOT_PRECEDENT"], TF["MOT_SUIVANT"])

    def r_foc3(e, s):      # FOC-3 : « quoque, solum, modo… suivent leur portée : ils dépendent de la tête du
        # constituant qui les précède immédiatement » ; depuis le 21 décembre : sauf dans non solum / non modo (FOC-5)
        cond = And(e["classe"] == CLF["SUIT"], e["ctx"] == CXF["ORDINAIRE"]) if corrige \
            else e["classe"] == CLF["SUIT"]
        return And(Implies(cond, s["tete"] == TF["MOT_PRECEDENT"]),
                   Implies(e["classe"] == CLF["PRECEDE"], s["tete"] == TF["MOT_SUIVANT"]))

    def r_foc5(e, s):      # FOC-5 : ne dit que les relations ; depuis le 21 décembre : solum et modo dépendent de la
        # tête du premier terme, qui les suit
        return Implies(e["ctx"] == CXF["NON_SOLUM"], s["tete"] == TF["MOT_SUIVANT"]) if corrige else BoolVal(True)

    return [("FOC-1", r_foc1), ("FOC-3", r_foc3), ("FOC-5", r_foc5)]


# ============================================================================================ SUP
# Formes en -um / -u : supin (VERB, SUP-1 à SUP-4) ou nom verbal de la 4e déclinaison (NOUN, SUP-5).
FormeS, FMS = enum("FormeS", ["UM", "U"])
CtxS, CXS = enum("CtxS", ["VERBE_MOUVEMENT", "ADJ_EVALUATION", "ADJ_AUTRE", "VERBE_CIRCONSTANT", "VERBE_OBJET",
                           "SUJET", "COMPL_NOM", "PREPOSITION"])
# ADJ_AUTRE : maior natu ; VERBE_CIRCONSTANT : auditu percipere, intellectu ; VERBE_OBJET : objet d'un verbe
# qui n'est pas de mouvement
UposS, UPS = enum("UposS", ["VERB", "NOUN"])


def sup_entree():
    return dict(forme=Const("forme_s", FormeS), ctx=Const("ctx_s", CtxS))


def sup_sortie(s=""):
    return dict(upos=Const("upos_s" + s, UposS))


def sup_domaine(e):
    # le supin en -u ne vient qu'avec un adjectif ou un verbe, et l'accusatif en -um n'est pas circonstant sans
    # préposition ailleurs qu'après un verbe de mouvement
    return And(Implies(e["forme"] == FMS["U"], Not(un(e["ctx"], CXS, ["VERBE_MOUVEMENT", "VERBE_OBJET"]))),
               Implies(e["forme"] == FMS["UM"], Not(un(e["ctx"], CXS, ["ADJ_EVALUATION", "ADJ_AUTRE",
                                                                         "VERBE_CIRCONSTANT"]))))


def regles_sup(ancienne):
    corrige = not ancienne

    def r_sup2(e, s):      # SUP-2 : -um après un verbe de mouvement : supin, advcl
        return Implies(And(e["forme"] == FMS["UM"], e["ctx"] == CXS["VERBE_MOUVEMENT"]), s["upos"] == UPS["VERB"])

    def r_sup3(e, s):      # SUP-3 : -u qui précise un adjectif ou une expression d'évaluation : supin, advcl
        return Implies(And(e["forme"] == FMS["U"], e["ctx"] == CXS["ADJ_EVALUATION"]), s["upos"] == UPS["VERB"])

    def r_sup5(e, s):      # SUP-5 : « déterminant, adjectif, préposition, ou fonction de nom (sujet, objet d'un verbe
        # qui n'est pas de mouvement, complément du nom) » : NOUN ; depuis le 21 décembre : toute forme hors de
        # SUP-2 et SUP-3
        if corrige:
            supin = Or(And(e["forme"] == FMS["UM"], e["ctx"] == CXS["VERBE_MOUVEMENT"]),
                       And(e["forme"] == FMS["U"], e["ctx"] == CXS["ADJ_EVALUATION"]))
            return Implies(Not(supin), s["upos"] == UPS["NOUN"])
        return Implies(un(e["ctx"], CXS, ["PREPOSITION", "SUJET", "VERBE_OBJET", "COMPL_NOM"]),
                       s["upos"] == UPS["NOUN"])

    return [("SUP-2", r_sup2), ("SUP-3", r_sup3), ("SUP-5", r_sup5)]


# ============================================================================================ MES
# Une étendue sans préposition, d'espace ou de temps, et le mot dont elle dépend.
NatM_N, NMS_N = enum("NatM_N", ["ESPACE", "TEMPS"])
TeteM_N, TMS_N = enum("TeteM_N", ["VERBE", "VERBE_EXIGE", "HABET", "ADJ_DIMENSION", "NATUS", "COMPARATIF"])
RelM_N, RMS_N = enum("RelM_N", ["obl", "obl_arg", "obl_lmod", "obl_tmod"])


def mes_entree():
    return dict(nature=Const("nature_m", NatM_N), tete=Const("tete_m", TeteM_N))


def mes_sortie(s=""):
    return dict(rel=Const("rel_m" + s, RelM_N))


def mes_domaine(e):
    return And(Implies(e["tete"] == TMS_N["ADJ_DIMENSION"], e["nature"] == NMS_N["ESPACE"]),   # altus, latus, longus
               Implies(e["tete"] == TMS_N["NATUS"], e["nature"] == NMS_N["TEMPS"]))            # annos natus


def regles_mes(ancienne):
    corrige = not ancienne

    def te(e, *ts):
        return un(e["tete"], TMS_N, ts)

    def esp(e):
        return e["nature"] == NMS_N["ESPACE"]

    def r_lt2(e, s):       # LT-2, test 3 : l'accusatif de temps avec un numéral est obl:tmod ; ancien texte lu avec
        # GEN-1 : la mesure d'une différence a sa règle (CMP-6), le nouveau texte le dit
        return Implies(And(Not(esp(e)), Not(te(e, "COMPARATIF"))), s["rel"] == RMS_N["obl_tmod"])

    def r_lt1(e, s):       # LT-1, depuis le 22 décembre : l'étendue d'espace, exigée ou non, est obl:lmod
        return (Implies(And(esp(e), Not(te(e, "COMPARATIF"))), s["rel"] == RMS_N["obl_lmod"]) if corrige
                else BoolVal(True))

    def r_lt5(e, s):       # LT-5 : ces sous-types valent aussi quand le lieu est exigé par le verbe
        return Implies(And(esp(e), te(e, "VERBE_EXIGE")), s["rel"] == RMS_N["obl_lmod"])

    def r_imp8(e, s):      # IMP-8 : habet « il y a » + étendue de lieu ou de temps
        return Implies(te(e, "HABET"), s["rel"] == If(esp(e), RMS_N["obl_lmod"], RMS_N["obl_tmod"]))

    def r_num7(e, s):      # NUM-7 : « distance (duo milia passuum abest : obl) », « âge : annos obl de natus » ;
        # depuis le 22 décembre, renvoie à LT-1 et LT-2
        if corrige:
            return BoolVal(True)
        return And(Implies(te(e, "NATUS"), s["rel"] == RMS_N["obl"]),
                   Implies(And(esp(e), te(e, "VERBE", "VERBE_EXIGE")), s["rel"] == RMS_N["obl"]))

    def r_obq4(e, s):      # OBQ-4 : le complément exigé par un adjectif est obl:arg ; un lieu garde obl:lmod
        return Implies(And(te(e, "ADJ_DIMENSION"), BoolVal(not corrige)), s["rel"] == RMS_N["obl_arg"])

    def r_cmp6(e, s):
        return Implies(te(e, "COMPARATIF"), s["rel"] == RMS_N["obl"])

    return [("LT-1", r_lt1), ("LT-2", r_lt2), ("LT-5", r_lt5), ("IMP-8", r_imp8), ("NUM-7", r_num7),
            ("OBQ-4", r_obq4), ("CMP-6", r_cmp6)]


# ============================================================================================ REL
# Une relative : ce qu'elle fait dans la phrase, et si un nom ou un pronom la porte.
FoncR_N, FRR_N = enum("FoncR_N", ["SUJET", "OBJET", "ARG_OBLIQUE", "CIRCONSTANT", "ATTRIBUT", "PRED_SECOND",
                            "APPOS_PROPOSITION", "COMPL_NOM", "COMPL_ADJ", "RESTREINT_NOM"])
RelRc_N, RRC_N = enum("RelRc_N", ["csubj_relcl", "ccomp_relcl", "advcl_relcl", "xcomp_relcl", "acl_relcl"])


def rc_entree():
    # nom : un nom ou un pronom exprimé auquel le relatif renvoie (legatos qui peterent, id quod non spero)
    return dict(fonction=Const("fonction_r", FoncR_N), nom=Bool("nom_exprime"))


def rc_sortie(s=""):
    return dict(rel=Const("rel_r" + s, RelRc_N))


def rc_domaine(e):
    return And(Implies(e["nom"], un(e["fonction"], FRR_N, ["PRED_SECOND", "APPOS_PROPOSITION", "RESTREINT_NOM"])),
               Implies(e["fonction"] == FRR_N["RESTREINT_NOM"], e["nom"]))


def regles_rc(ancienne):
    corrige = not ancienne

    def fo(e, *fs):
        return un(e["fonction"], FRR_N, fs)

    def r_rel1(e, s):      # REL-1 : a un antécédent : acl:relcl ; depuis le 22 décembre, sauf la relative finale
        cond = And(e["nom"], Not(fo(e, "PRED_SECOND"))) if corrige else e["nom"]
        return Implies(cond, s["rel"] == RRC_N["acl_relcl"])

    def r_rel2(e, s):      # REL-2 : sans antécédent, relation de la fonction
        libre = Not(e["nom"])
        r = And(Implies(fo(e, "SUJET"), s["rel"] == RRC_N["csubj_relcl"]),
                Implies(fo(e, "OBJET", "COMPL_ADJ"), s["rel"] == RRC_N["ccomp_relcl"]),
                Implies(fo(e, "CIRCONSTANT"), s["rel"] == RRC_N["advcl_relcl"]),
                Implies(fo(e, "ATTRIBUT"), s["rel"] == RRC_N["xcomp_relcl"]),
                Implies(fo(e, "COMPL_NOM"), s["rel"] == RRC_N["acl_relcl"]))
        if corrige:
            r = And(r, Implies(fo(e, "ARG_OBLIQUE"), s["rel"] == RRC_N["ccomp_relcl"]),
                    Implies(And(libre, fo(e, "APPOS_PROPOSITION")), s["rel"] == RRC_N["advcl_relcl"]),
                    Implies(fo(e, "PRED_SECOND"), s["rel"] == RRC_N["advcl_relcl"]))
        return r

    def r_prd1(e, s):      # PRD-1 : le prédicat secondaire dépend du verbe, « jamais du nom »
        return Implies(fo(e, "PRED_SECOND"), s["rel"] == RRC_N["advcl_relcl"] if corrige
                       else s["rel"] != RRC_N["acl_relcl"])

    return [("REL-1", r_rel1), ("REL-2", r_rel2), ("PRD-1", r_prd1)]


# ============================================================================================ REG
# Verbes à deux accusatifs : la chose et la personne, exprimées ou non, à l'actif et au passif.
ClasseG_N, CLG_N = enum("ClasseG_N", ["DOCEO_ROGO", "MONEO_COGO"])
PersG_N, PG_N = enum("PersG_N", ["ACC", "AB_ABLATIF", "ABSENTE"])
RelG_N, RG_N = enum("RelG_N", ["obj", "obl_arg", "nsubj_pass"])


def reg_entree():
    # passif_chose : consulatus petitur, l'accusatif de chose est devenu sujet
    return dict(classe=Const("classe_g", ClasseG_N), personne=Const("personne_g", PersG_N), passif=Bool("passif_g"))


def reg_sortie(s=""):
    return dict(chose=Const("chose_g" + s, RelG_N))


def reg_domaine(e):
    return Implies(e["personne"] == PG_N["AB_ABLATIF"], e["classe"] == CLG_N["DOCEO_ROGO"])


def regles_reg(ancienne):
    corrige = not ancienne

    def r_da(e, s):        # DA-1, DA-2 : la chose est obl:arg ; depuis le 22 décembre : à côté de la personne à
        # l'accusatif, ou devenue sujet du passif (DA-4)
        cond = e["personne"] == PG_N["ACC"] if corrige else BoolVal(True)
        return Implies(cond, s["chose"] == RG_N["obl_arg"])

    def r_obq1(e, s):      # OBQ-1 : l'accusatif seul du verbe est son objet
        return Implies(And(e["personne"] != PG_N["ACC"], Not(e["passif"])), s["chose"] == RG_N["obj"])

    def r_da4(e, s):       # l'ancien objet est sujet du passif
        return Implies(And(e["personne"] != PG_N["ACC"], e["passif"]), s["chose"] == RG_N["nsubj_pass"])

    return [("DA-1/2", r_da), ("OBQ-1", r_obq1), ("DA-4", r_da4)]


# ============================================================================================ MET
# Verbes météorologiques : ce qui tombe, au nominatif, à l'accusatif ou à l'ablatif.
CasT_N, CT_N = enum("CasT_N", ["NOM", "ACC", "ABL"])
RelT_N, RT_N = enum("RelT_N", ["nsubj", "obj", "obl"])


def met_entree():
    return dict(cas=Const("cas_t", CasT_N))


def met_sortie(s=""):
    return dict(rel=Const("rel_t" + s, RelT_N))


def regles_met(ancienne):
    def r_imp6(e, s):      # IMP-6 : « n'ont pas de sujet » ; depuis le 22 décembre, sujet, objet et ablatif possibles
        if ancienne:
            return s["rel"] != RT_N["nsubj"]
        return And(Implies(e["cas"] == CT_N["NOM"], s["rel"] == RT_N["nsubj"]),
                   Implies(e["cas"] == CT_N["ABL"], s["rel"] == RT_N["obl"]))

    def r_nom(e, s):       # le nominatif accordé avec le verbe en est le sujet
        return Implies(e["cas"] == CT_N["NOM"], s["rel"] == RT_N["nsubj"])

    def r_obq1(e, s):
        return And(Implies(e["cas"] == CT_N["ACC"], s["rel"] == RT_N["obj"]),
                   Implies(e["cas"] == CT_N["ABL"], s["rel"] == RT_N["obl"]))

    return [("IMP-6", r_imp6), ("sujet au nominatif", r_nom), ("OBQ-1", r_obq1)]


# ============================================================================================ QUI
# quin après une principale niée.
CtxQ_N, CQ_N = enum("CtxQ_N", ["DOUTE_VERBE", "DOUTE_IMPERSONNEL", "EMPECHEMENT", "EMPECHEMENT_PRON_OBJET",
                         "EMPECHEMENT_IMPERSONNEL", "ABEST", "PRON_NIE_EST", "SANS_QUE"])
RelQ_N, RQ_N = enum("RelQ_N", ["ccomp", "csubj", "acl", "advcl"])


def qui_entree():
    return dict(ctx=Const("ctx_q", CtxQ_N))


def qui_sortie(s=""):
    return dict(rel=Const("rel_q" + s, RelQ_N))


def regles_qui(ancienne):
    corrige = not ancienne

    def c(e, *cs):
        return un(e["ctx"], CQ_N, cs)

    def r_doute(e, s):
        return And(Implies(c(e, "DOUTE_VERBE"), s["rel"] == RQ_N["ccomp"]),
                   Implies(c(e, "DOUTE_IMPERSONNEL"), s["rel"] == RQ_N["csubj"]))

    def r_emp(e, s):       # « après un verbe nié d'empêchement ou d'abstention » : ccomp, sans l'impersonnel
        perso = ["EMPECHEMENT", "EMPECHEMENT_PRON_OBJET"] + ([] if corrige else ["EMPECHEMENT_IMPERSONNEL"])
        r = Implies(c(e, *perso), s["rel"] == RQ_N["ccomp"])
        return And(r, Implies(c(e, "EMPECHEMENT_IMPERSONNEL", "ABEST"), s["rel"] == RQ_N["csubj"])) if corrige else r

    def r_imp1(e, s):      # IMP-1 : la proposition d'un impersonnel est csubj (fieri non potest quin)
        return Implies(c(e, "EMPECHEMENT_IMPERSONNEL"), s["rel"] == RQ_N["csubj"])

    def r_pron(e, s):      # « après un pronom nié » : acl ; depuis le 22 décembre, sujet de sum (nemo est quin)
        cs = ["PRON_NIE_EST"] + ([] if corrige else ["EMPECHEMENT_PRON_OBJET"])
        return Implies(c(e, *cs), s["rel"] == RQ_N["acl"])

    def r_sans(e, s):
        return Implies(c(e, "SANS_QUE"), s["rel"] == RQ_N["advcl"])

    return [("QQ-5 doute", r_doute), ("QQ-5 empêchement", r_emp), ("IMP-1", r_imp1), ("QQ-5 pronom", r_pron),
            ("QQ-5 sans que", r_sans)]


# ============================================================================================ JUX
# Deux termes qui se suivent : coordination, apposition, reformulation, répétition, parenthèse.
RelJ_N, RJ_N = enum("RelJ_N", ["conj", "conj_expl", "appos", "parataxis", "flat_redup"])


def jux_entree():
    # proposition : les deux termes sont des propositions, sinon des groupes nominaux de même fonction et de même cas ;
    # repete : le même mot, à la suite, sans rien d'autre ; precise : ajoute une précision au premier terme, sans en
    # être le pendant ; explique : le lien se rendrait par nam ou enim
    return dict(coord=Bool("coordonnant"), proposition=Bool("proposition"), meme_referent=Bool("meme_referent"),
                repete=Bool("repete"), precise=Bool("precise"), explique=Bool("explique"),
                marqueur=Bool("id_est_scilicet"))


def jux_sortie(s=""):
    return dict(rel=Const("rel_j" + s, RelJ_N))


def jux_domaine(e):
    return And(Implies(e["marqueur"], And(Not(e["coord"]), e["meme_referent"], Not(e["repete"]))),
               Implies(e["repete"], And(e["meme_referent"], Not(e["precise"]), Not(e["explique"]))),
               Implies(e["explique"], And(e["proposition"], Not(e["coord"]), Not(e["precise"]))),
               Implies(And(e["proposition"], e["meme_referent"]), Or(e["marqueur"], e["repete"], e["precise"])),
               Implies(And(e["precise"], Not(e["coord"])), e["meme_referent"]),
               # deux noms coordonnés désignent deux choses, sauf s'ils sont une précision (sed eos) ou une répétition
               Implies(And(e["coord"], e["meme_referent"]), Or(e["precise"], e["repete"])))


def regles_jux(ancienne):
    corrige = not ancienne

    def r_co2(e, s):       # CO-1, CO-2 : avec un coordonnant, conj ; CO-7 est la règle propre de la précision (GEN-1)
        return Implies(And(e["coord"], Not(e["precise"])), s["rel"] == RJ_N["conj"])

    def r_co5(e, s):       # CO-5 : juxtaposés « de même fonction et sur le même plan » : conj ; depuis le 22 décembre,
        # s'ils ne désignent pas la même chose ; proposition explicative : parataxis
        jux = And(Not(e["coord"]), Not(e["explique"]), Not(e["marqueur"]), Not(e["repete"]))
        if corrige:
            jux = And(jux, Not(e["meme_referent"]))
        return And(Implies(jux, s["rel"] == RJ_N["conj"]), Implies(e["explique"], s["rel"] == RJ_N["parataxis"]))

    def r_co7(e, s):       # CO-7 : précision ajoutée par un coordonnant ; depuis le 22 décembre : sans coordonnant, la
        # précision nominale est appos (NOM-3), la proposition parataxis (EX-5)
        r = Implies(And(e["precise"], e["coord"]), s["rel"] == RJ_N["conj_expl"])
        if corrige:
            r = And(r, Implies(And(e["precise"], Not(e["coord"]), e["proposition"]), s["rel"] == RJ_N["parataxis"]))
        return r

    def r_co8(e, s):
        return Implies(And(e["repete"], Not(e["coord"])), s["rel"] == RJ_N["flat_redup"])

    def r_nom3(e, s):      # NOM-3, VOC-2, EX-4 : deux noms au même cas qui désignent la même entité, sans conjonction
        return Implies(And(Not(e["proposition"]), e["meme_referent"], Not(e["coord"]), Not(e["repete"])),
                       s["rel"] == RJ_N["appos"])

    def r_par5(e, s):
        return Implies(e["marqueur"], s["rel"] == If(e["proposition"], RJ_N["parataxis"], RJ_N["appos"]))

    return [("CO-1/2", r_co2), ("CO-5", r_co5), ("CO-7", r_co7), ("CO-8", r_co8), ("NOM-3", r_nom3),
            ("PAR-5", r_par5)]


# ============================================================================================ CAT
# GEN-8 : « En règle générale, la catégorie dépend du lemme, et non de l'emploi. Les fiches nomment elles-mêmes les
# mots dont la catégorie suit l'emploi » (PRE-4, DET-3, INT-4, PAR-2, COR-5, PTC-5). Pour chaque mot qui n'a
# qu'une entrée au Vocabularium, la catégorie que chaque fiche donne à chaque emploi ; GEN-8 exige une seule
# catégorie, sauf pour les mots qu'il nomme.
UposCat, UCT = enum("UposCat", ["ADV", "CCONJ", "SCONJ", "ADP", "PART", "VERB"])
CATEGORIES = {   # mot : [(emploi, catégorie, règle)]
    "et": [("coordonnant", "CCONJ", "CO-2"), ("« aussi, même »", "ADV", "FOC-2")],
    "uel": [("coordonnant", "CCONJ", "CO-2"), ("« même »", "ADV", "FOC-2")],
    "tum": [("adverbe de temps", "ADV", "LT-3"), ("cum… tum", "CCONJ", "CO-6")],
    "cum": [("+ verbe fini", "SCONJ", "CIR-2"), ("cum… tum", "CCONJ", "CO-6")],   # cum conjonction (cum
    # préposition a son entrée)
    "ut": [("subordonnant", "SCONJ", "UT-1/CIR-2"), ("exclamatif", "ADV", "INT-9")],
    "modo": [("« seulement »", "ADV", "FOC-2"), ("« pourvu que »", "SCONJ", "FOC-4")],
    "atque": [("coordonnant", "CCONJ", "CO-2"), ("après alius, idem…", "SCONJ", "CMP-1")],
    "licet": [("impersonnel", "VERB", "IMP-1"), ("« bien que »", "SCONJ", "CIR-2")],
    "uero": [("connecteur", "PART", "PAR-2"), ("« vraiment »", "ADV", "PAR-2")],
    "ergo": [("connecteur", "PART", "PAR-2"), ("+ génitif", "ADP", "PAR-2")],
    "quam": [("second terme", "SCONJ", "CMP-1"), ("+ superlatif", "ADV", "CMP-7")],
    "ante": [("+ accusatif", "ADP", "PRE-4"), ("« auparavant »", "ADV", "PRE-4")],
    "neque": [("coordonnant", "CCONJ", "NEG-5"), ("« pas même »", "PART", "NEG-5")],
    "ubi": [("de lieu", "ADV", "CIR-3"), ("de temps", "SCONJ", "CIR-2")],
    "quo": [("de lieu", "ADV", "CIR-3"), ("but", "SCONJ", "CIR-2")],
    "quando": [("interrogatif", "ADV", "INT-1"), ("de temps", "SCONJ", "CIR-2")],
    "quotiens": [("interrogatif", "ADV", "INT-1"), ("de temps", "SCONJ", "CIR-2")],
    "quod": [("conjonction", "SCONJ", "QQ-1"), ("quod si", "PART", "FIX-4")],
    "quin": [("subordonnant", "SCONJ", "QQ-5"), ("« pourquoi ne pas »", "ADV", "QQ-5")],
    "quamuis": [("« bien que »", "SCONJ", "CIR-2"), ("de degré", "ADV", "CMP-7")],
    "inter": [("+ accusatif", "ADP", "PRE-1"), ("tmèse", "ADV", "ORD-4")],
    "etiam": [("« aussi »", "ADV", "FOC-2"), ("après un coordonnant", "ADV", "PAR-7")],
}
CAT_NOMMES_GEN8 = ["uero", "ergo", "quam", "ante"]          # PAR-2, COR-5, PRE-4
# depuis le 21 décembre : GEN-8 nomme aussi les coordonnants et subordonnants à plusieurs emplois
CAT_NOMMES_CORRIGE = ["et", "uel", "tum", "cum", "ut", "modo", "atque", "licet"]
# depuis le 22 décembre : et ceux que CIR-2, CIR-3, INT-1, CMP-7, QQ-5, FIX-4 et ORD-4 traitent selon l'emploi
CAT_NOMMES_CORRIGE += ["ubi", "quo", "quando", "quotiens", "quamuis", "quin", "quod", "inter", "neque"]


def famille_cat(ancienne, n):
    nommes = CAT_NOMMES_GEN8 + ([] if ancienne else CAT_NOMMES_CORRIGE)
    trouves = []
    for mot, emplois in CATEGORIES.items():
        s = Solver()
        s.set(unsat_core=True)
        cat = Const(f"cat_{mot}", UposCat)               # la catégorie du lemme, si GEN-8 s'applique
        xs = [Const(f"cat_{mot}_{i}", UposCat) for i in range(len(emplois))]
        for x, (emploi, upos, regle) in zip(xs, emplois):
            s.assert_and_track(x == UCT[upos], Bool(f"{regle} ({emploi})"))
        if mot not in nommes:
            s.assert_and_track(And(*[x == cat for x in xs]), Bool("GEN-8"))
        if s.check() == unsat:
            trouves.append((mot, sorted(str(x) for x in s.unsat_core())))
    print(f"\nCAT, contradictions : {len(trouves)} mot(s)")
    for mot, noyau in trouves:
        print(f"  - {mot} : {' + '.join(noyau)}")
    return len(trouves)


# ============================================================================================ VERIF
# Des phrases minimales dont les fiches fixent l'analyse, soumises à scripts/verifier.py : Z3 tire l'analyse des
# règles, puis le vérificateur la juge. Désaccord : une analyse conforme aux fiches que verifier.py rejette.
ConfigVF, CVF = enum("ConfigVF", ["QU_FIXE", "QUESTION_OR_ACTIF", "QUESTION_OR_PASSIF", "VOC_OR_ACTIF",
                               "VOC_OR_PASSIF"])
# QU_FIXE : quam ob rem abiit ; QUESTION_OR_ : ait (dictum est) : uenisne ? ; VOC_OR_ : ait (dictum est) : ueni, Marce
UposVF, UVF = enum("UposVF", ["DET", "PRON", "PART", "PROPN"])
RelVF, RVF = enum("RelVF", ["advmod", "det", "discourse", "mark", "vocative"])


def verif_entree():
    return dict(config=Const("config_v", ConfigVF))


def verif_sortie(s=""):
    return dict(upos=Const("upos_v" + s, UposVF), rel=Const("rel_v" + s, RelVF))


def regles_verif(ancienne):
    def c(e, *xs):
        return un(e["config"], CVF, xs)

    def r_det3(e, s):      # DET-3 : DET quand il est épithète d'un nom (rem) ; FIX-1 : chaque mot garde sa catégorie,
        # le premier prend la relation de l'expression (quare : advmod, FIX-2)
        return Implies(c(e, "QU_FIXE"), And(s["upos"] == UVF["DET"], s["rel"] == RVF["advmod"]))

    def r_int2(e, s):      # INT-2 : -ne discourse dans une question directe ; OR-1, OR-2 : le discours direct reste
        # une phrase directe, ccomp:reported ou csubj:reported du verbe de parole
        return Implies(c(e, "QUESTION_OR_ACTIF", "QUESTION_OR_PASSIF"),
                       And(s["upos"] == UVF["PART"], s["rel"] == RVF["discourse"]))

    def r_voc1(e, s):      # VOC-1 : vocative du prédicat du discours direct
        return Implies(c(e, "VOC_OR_ACTIF", "VOC_OR_PASSIF"), And(s["upos"] == UVF["PROPN"], s["rel"] == RVF["vocative"]))

    return [("DET-3/FIX-1", r_det3), ("INT-2/OR-1/OR-2", r_int2), ("VOC-1/OR-1/OR-2", r_voc1)]


def phrase_verif(config, upos, rel):
    """La phrase minimale de chaque configuration, au format de verifier.phrases."""
    def mot(i, forme, lemme, up, tete, r, feats=None):
        return {"id": i, "forme": forme, "lemme": lemme, "upos": up, "feats": feats or {}, "tete": tete, "rel": r,
                "misc": "_"}
    passif = config.endswith("PASSIF")
    verbe = ([mot(1, "dictum", "dico", "VERB", 0, "root", {"VerbForm": "Part", "Voice": "Pass"}),
              mot(2, "est", "sum", "AUX", 1, "aux:pass")] if passif else [mot(1, "ait", "aio", "VERB", 0, "root"),
                                                                       mot(2, ":", ":", "PUNCT", 3, "punct")])
    discours = "csubj:reported" if passif else "ccomp:reported"
    if config == "QU_FIXE":
        return [mot(1, "quam", "qui", upos, 4, rel), mot(2, "ob", "ob", "ADP", 1, "fixed"),
                mot(3, "rem", "res", "NOUN", 1, "fixed"), mot(4, "abiit", "abeo", "VERB", 0, "root")]
    if config.startswith("QUESTION"):
        return verbe + [mot(3, "uenis", "venio", "VERB", 1, discours), mot(4, "ne", "ne", upos, 3, rel)]
    return verbe + [mot(3, "ueni", "venio", "VERB", 1, discours, {"Mood": "Imp"}),
                    mot(4, "Marce", "Marcus", upos, 3, rel)]


def famille_verif(ancienne, n):
    regles = regles_verif(ancienne)
    total = famille("VERIF", verif_entree, lambda e: BoolVal(True), regles, dict(upos=UVF, rel=RVF), verif_sortie,
                    ["upos", "rel"], lambda v: str(v["config"]), n)
    desacc = []
    for c in ["QU_FIXE", "QUESTION_OR_ACTIF", "QUESTION_OR_PASSIF", "VOC_OR_ACTIF", "VOC_OR_PASSIF"]:
        s, e, o = Solver(), verif_entree(), verif_sortie()
        s.add(e["config"] == CVF[c], *[f(e, o) for _, f in regles])
        if s.check() != sat:
            continue
        mo = s.model()
        up, rel = str(mo.eval(o["upos"])), str(mo.eval(o["rel"]))
        ecarts = verifier.verifier(phrase_verif(c, up, rel))
        if ecarts:
            desacc.append(f"{c} ({up} {rel}) : " + " ; ".join(f"{r} {msg}" for r, _, msg in ecarts))
    return total + rapport_liste("VERIF, analyses conformes aux fiches que verifier.py rejette", desacc, n)


# ============================================================================================ CONV
# Le convertisseur (scripts/convertir.py) ne doit faire que des corrections sûres : quand il change un champ, la
# valeur qu'il met doit être celle que les fiches donnent. On lui soumet des annotations presque conformes, telles
# que les produisent d'autres treebanks, et on compare sa sortie à l'analyse que Z3 tire des fiches.
ConfigC, CCF = enum("ConfigC", ["ATQUE_COMPARATIF", "ATQUE_COORD", "CUM_TEMPOREL", "QUAM_SECOND_TERME", "SED_COORD",
                                "TUM_TEMPS", "NEC_PAS_MEME", "ET_AUSSI", "PROPE_REGIT", "USQUE_REGIT", "UNA_CUM",
                                "GDV_ACCORDE", "MULTUM_ADVERBE", "TANTUM_ADVERBE", "GDV_AD", "GDV_CAUSA", "GDV_OBJET",
                                "CLAM_REGIT", "PALAM_REGIT", "QUI_ADVERBE"])
UposCF, UCF = enum("UposCF", ["CCONJ", "SCONJ", "ADV", "ADP", "VERB", "DET", "PART"])
RelCF, RCF = enum("RelCF", ["cc", "mark", "advmod_emph", "advmod_tmod", "advmod_neg", "advmod", "case", "advcl",
                            "acl", "xcomp", "amod"])
TeteCF, TCF = enum("TeteCF", ["GARDE", "MONTE"])     # le mot garde sa tête, ou prend celle de sa tête (GER-2)
LemCF, LCF = enum("LemCF", ["DONNE", "FORME"])       # le lemme donné, ou la forme (entrée d'adverbe, LA-3)


def mot_c(i, f, l, up, tete, r, feats=None):
    return {"id": i, "forme": f, "lemme": l, "upos": up, "feats": feats or {}, "tete": tete, "rel": r}


# l'annotation soumise : la phrase, et le mot étudié (1er) ; le reste de la phrase est conforme
PHRASES_CONV = {
    "ATQUE_COMPARATIF": [mot_c(1, "ac", "atque", "CCONJ", 2, "mark"), mot_c(2, "putabam", "puto", "VERB", 3, "advcl"),
                         mot_c(3, "euenit", "evenio", "VERB", 0, "root")],          # aliter ac putabam (CMP-1)
    "ATQUE_COORD": [mot_c(1, "ac", "atque", "CCONJ", 2, "mark"), mot_c(2, "abiit", "abeo", "VERB", 3, "conj"),
                    mot_c(3, "uenit", "venio", "VERB", 0, "root")],                 # uenit ac abiit (CO-2)
    "CUM_TEMPOREL": [mot_c(1, "cum", "cum", "CCONJ", 2, "mark"), mot_c(2, "uenit", "venio", "VERB", 3, "advcl"),
                     mot_c(3, "abiit", "abeo", "VERB", 0, "root")],                 # CIR-2
    "QUAM_SECOND_TERME": [mot_c(1, "quam", "quam", "CCONJ", 2, "mark"),
                          mot_c(2, "ille", "ille", "DET", 3, "obl:cmp"),
                          mot_c(3, "melior", "bonus", "ADJ", 0, "root")],           # CMP-1
    "SED_COORD": [mot_c(1, "sed", "sed", "CCONJ", 2, "mark"), mot_c(2, "abiit", "abeo", "VERB", 3, "conj"),
                  mot_c(3, "uenit", "venio", "VERB", 0, "root")],                   # CO-2
    "TUM_TEMPS": [mot_c(1, "tum", "tum", "CCONJ", 2, "advmod:tmod"), mot_c(2, "abiit", "abeo", "VERB", 0, "root")],
    "NEC_PAS_MEME": [mot_c(1, "nec", "neque", "CCONJ", 2, "advmod"), mot_c(2, "Caesar", "Caesar", "PROPN", 3, "nsubj"),
                     mot_c(3, "uenit", "venio", "VERB", 0, "root")],                # NEG-5
    "ET_AUSSI": [mot_c(1, "et", "et", "CCONJ", 2, "advmod"), mot_c(2, "Caesar", "Caesar", "PROPN", 3, "nsubj"),
                 mot_c(3, "uenit", "venio", "VERB", 0, "root")],                    # FOC-2
    "PROPE_REGIT": [mot_c(1, "prope", "prope", "ADV", 2, "case"), mot_c(2, "urbem", "urbs", "NOUN", 3, "obl:lmod"),
                    mot_c(3, "habitat", "habito", "VERB", 0, "root")],              # PRE-4 : régit l'accusatif
    "USQUE_REGIT": [mot_c(1, "usque", "usque", "ADV", 2, "case"), mot_c(2, "Romam", "Roma", "PROPN", 3, "obl:lmod"),
                    mot_c(3, "uenit", "venio", "VERB", 0, "root")],                 # PRE-5
    "UNA_CUM": [mot_c(1, "una", "una", "ADV", 3, "case"), mot_c(2, "cum", "cum", "ADP", 3, "case"),
                mot_c(3, "fratre", "frater", "NOUN", 4, "obl"), mot_c(4, "uenit", "venio", "VERB", 0, "root")],  # FIX-3
    "GDV_ACCORDE": [mot_c(1, "petendam", "peto", "VERB", 3, "amod", {"VerbForm": "Gdv"}),
                    mot_c(2, "ad", "ad", "ADP", 3, "case"), mot_c(3, "pacem", "pax", "NOUN", 4, "obl"),
                    mot_c(4, "uenit", "venio", "VERB", 0, "root")],                 # GER-2 : petendam est la tête
    # GER-2 : le 1er mot est l'adjectif verbal, en amod du nom comme dans d'autres treebanks
    "GDV_AD": [mot_c(1, "petendam", "peto", "VERB", 3, "amod", {"VerbForm": "Gdv"}),
               mot_c(2, "ad", "ad", "ADP", 3, "case"), mot_c(3, "pacem", "pax", "NOUN", 4, "obl"),
               mot_c(4, "uenerunt", "venio", "VERB", 0, "root")],                  # advcl, tête du groupe
    "GDV_CAUSA": [mot_c(1, "petendae", "peto", "VERB", 2, "amod", {"VerbForm": "Gdv"}),
                  mot_c(2, "pacis", "pax", "NOUN", 3, "nmod"), mot_c(3, "causa", "causa", "NOUN", 4, "obl"),
                  mot_c(4, "uenerunt", "venio", "VERB", 0, "root")],               # acl de causa
    "GDV_OBJET": [mot_c(1, "faciendum", "facio", "VERB", 2, "amod", {"VerbForm": "Gdv"}),
                  mot_c(2, "pontem", "pons", "NOUN", 3, "obj"), mot_c(3, "curat", "curo", "VERB", 0, "root")],
    # LA-5 range clam et palam parmi les mots de PRE-4 ; régissant un cas, ils sont prépositions
    "CLAM_REGIT": [mot_c(1, "clam", "clam", "ADV", 2, "case"), mot_c(2, "patrem", "pater", "NOUN", 3, "obl"),
                   mot_c(3, "abiit", "abeo", "VERB", 0, "root")],
    "PALAM_REGIT": [mot_c(1, "palam", "palam", "ADV", 2, "case"), mot_c(2, "populo", "populus", "NOUN", 3, "obl"),
                    mot_c(3, "dixit", "dico", "VERB", 0, "root")],
    # DET-3 : qui « comment » est ADV, lemme qui (homonyme 2), bien qu'interrogatif
    "QUI_ADVERBE": [mot_c(1, "qui", "qui", "ADV", 2, "advmod", {"PronType": "Int"}),
                    mot_c(2, "fit", "fio", "VERB", 0, "root")],
    "MULTUM_ADVERBE": [mot_c(1, "multum", "multus", "ADV", 2, "advmod"), mot_c(2, "ualet", "valeo", "VERB", 0, "root")],
    "TANTUM_ADVERBE": [mot_c(1, "tantum", "tantus", "ADV", 2, "advmod"), mot_c(2, "ualet", "valeo", "VERB", 0, "root")],
}


def conv_entree():
    return dict(config=Const("config_cf", ConfigC))


def conv_sortie(s=""):
    return dict(upos=Const("upos_cf" + s, UposCF), rel=Const("rel_cf" + s, RelCF), lemme=Const("lem_cf" + s, LemCF),
                tete=Const("tete_cf" + s, TeteCF))


def regles_conv(ancienne):
    def c(e, *xs):
        return un(e["config"], CCF, xs)

    # correction proposée : PRE-4 nomme clam et palam, que LA-5 range déjà parmi ses mots
    pre4_ajouts = [] if ancienne else ["CLAM_REGIT", "PALAM_REGIT"]

    def a(s, up, rel, lem="DONNE", tete="GARDE"):
        return And(s["upos"] == UCF[up], s["rel"] == RCF[rel], s["lemme"] == LCF[lem], s["tete"] == TCF[tete])

    return [("CO-2", lambda e, s: Implies(c(e, "ATQUE_COORD", "SED_COORD"), a(s, "CCONJ", "cc"))),
            ("CMP-1/CIR-2 (GEN-8)", lambda e, s: Implies(c(e, "ATQUE_COMPARATIF", "CUM_TEMPOREL"), a(s, "SCONJ", "mark"))),
            ("CMP-1/CMP-2", lambda e, s: Implies(c(e, "QUAM_SECOND_TERME"), a(s, "SCONJ", "case"))),
            ("LT-3 (GEN-8)", lambda e, s: Implies(c(e, "TUM_TEMPS"), a(s, "ADV", "advmod_tmod"))),
            ("NEG-5", lambda e, s: Implies(c(e, "NEC_PAS_MEME"), a(s, "PART", "advmod_neg"))),
            ("FOC-2", lambda e, s: Implies(c(e, "ET_AUSSI"), a(s, "ADV", "advmod_emph"))),
            ("PRE-4/PRE-5", lambda e, s: Implies(c(e, "PROPE_REGIT", "USQUE_REGIT", *pre4_ajouts),
                                                 a(s, "ADP", "case"))),
            ("DET-3 (qui adverbe)", lambda e, s: Implies(c(e, "QUI_ADVERBE"), a(s, "ADV", "advmod"))),
            ("FIX-3", lambda e, s: Implies(c(e, "UNA_CUM"), a(s, "ADV", "advmod"))),
            ("GER-2/GER-4", lambda e, s: Implies(c(e, "GDV_ACCORDE", "GDV_AD"), a(s, "VERB", "advcl", tete="MONTE"))),
            ("GER-2/GER-4 (causa)", lambda e, s: Implies(c(e, "GDV_CAUSA"), a(s, "VERB", "acl", tete="MONTE"))),
            ("GER-4 (argument)", lambda e, s: Implies(c(e, "GDV_OBJET"), a(s, "VERB", "xcomp", tete="MONTE"))),
            ("DA-9/LA-3/LD-9", lambda e, s: Implies(c(e, "MULTUM_ADVERBE", "TANTUM_ADVERBE"),
                                                    a(s, "ADV", "advmod", "FORME")))]


def famille_conv(ancienne, n):
    import convertir
    regles = regles_conv(ancienne)
    total = famille("CONV", conv_entree, lambda e: BoolVal(True), regles,
                    dict(upos=UCF, rel=RCF, lemme=LCF, tete=TCF), conv_sortie, ["upos", "rel", "lemme", "tete"],
                    lambda v: str(v["config"]), n)
    fautes = []
    for c, phrase in PHRASES_CONV.items():
        s, e, o = Solver(), conv_entree(), conv_sortie()
        s.add(e["config"] == CCF[c], *[f(e, o) for _, f in regles])
        if s.check() != sat:
            continue
        mo = s.model()
        s.add(Or(*[o[k] != mo.eval(o[k], model_completion=True) for k in o]))
        if s.check() == sat:                    # analyse non déterminée par les fiches : lacune déjà signalée
            continue
        donne = phrase[0]
        tete_donnee = next(m for m in phrase if m["id"] == donne["tete"])["tete"] if donne["tete"] else 0
        attendu = {"upos": str(mo.eval(o["upos"])), "rel": str(mo.eval(o["rel"])).replace("_", ":"),
                   "lemme": donne["forme"] if str(mo.eval(o["lemme"])) == "FORME" else donne["lemme"],
                   "tete": tete_donnee if str(mo.eval(o["tete"])) == "MONTE" else donne["tete"]}
        mots = [dict(m) for m in phrase]
        convertir.corriger(mots)
        # un changement doit donner la valeur des fiches ; le mot laissé tel quel est signalé par le vérificateur
        faux = [f"{k} {donne[k]} → {mots[0][k]} (fiches : {attendu[k]})" for k in ("lemme", "upos", "rel", "tete")
                if mots[0][k] != donne[k] and mots[0][k] != attendu[k]]
        if faux:
            fautes.append(f"{c} : " + " ; ".join(faux))
    return total + rapport_liste("CONV, corrections de convertir.py contraires aux fiches", fautes, n)


# ============================================================================================ LISTES
# Accord des listes de mots : une fiche nomme un mot qu'une autre liste devrait contenir (PRE-4 et LA-5 divergeaient
# ainsi sur clam). Z3 cherche les mots que deux fiches traitent autrement, ou qu'aucune ne tranche. Les listes lues
# dans le texte des fiches sont ensuite soumises à verifier.py, mot par mot.
ConfigLS, CLS = enum("ConfigLS", ["ADV_TUM_CUM", "ADV_TUNC_CUM", "ADV_STATIM_UT", "ADV_SIMUL_CUM", "ADV_ITA_UT",
                                  "AC_ALITER", "AC_PERINDE", "AC_PROINDE", "AC_PARITER", "AC_SECUS",
                                  "TOTUS", "TOT", "VNIVERSVS", "TOTIDEM"])
UposLS, ULS = enum("UposLS", ["ADV", "SCONJ", "CCONJ", "DET", "ADJ", "NUM"])
RelLS, RLS = enum("RelLS", ["advmod", "advmod_tmod", "mark", "cc", "det", "amod", "nummod"])


def listes_entree():
    return dict(config=Const("config_ls", ConfigLS))


def listes_sortie(s=""):
    return dict(upos=Const("upos_ls" + s, UposLS), rel=Const("rel_ls" + s, RelLS))


def regles_listes(ancienne):
    corrige = not ancienne

    def r(nom, configs, up, rel):
        return nom, lambda e, s: Implies(un(e["config"], CLS, configs), And(s["upos"] == ULS[up], s["rel"] == RLS[rel]))

    temps = ["ADV_TUNC_CUM", "ADV_STATIM_UT", "ADV_SIMUL_CUM"]
    # FIX-3 : « le corrélatif est advmod du prédicat principal » ; corrigé : advmod:tmod s'il est de temps (LT-3)
    fix3 = [r("FIX-3", ["ADV_ITA_UT"] + ([] if corrige else temps), "ADV", "advmod")]
    # CMP-1 : alius, aliter, idem, aeque, par, similis, contra ; ajoutés : perinde, proinde, pariter, secus
    cmp1 = ["AC_ALITER"] + (["AC_PERINDE", "AC_PROINDE", "AC_PARITER", "AC_SECUS"] if corrige else [])
    # DET-1 ; ajoutés par choix : uniuersus, totidem, que LP-7 et LP-4 rangent avec totus et tot (GEN-8 en faisait
    # ADJ et NUM, d'après le Vocabularium)
    det1 = ["TOTUS", "TOT"] + (["VNIVERSVS", "TOTIDEM"] if corrige else [])
    return fix3 + [r("CIR-4", ["ADV_TUM_CUM"], "ADV", "advmod_tmod"), r("LT-3", ["ADV_TUM_CUM"] + temps, "ADV",
                   "advmod_tmod"), r("CMP-1", cmp1, "SCONJ", "mark"), r("DET-1", det1, "DET", "det")] + (
        [] if corrige else [r("GEN-8", ["VNIVERSVS"], "ADJ", "amod"), r("GEN-8 (nombre)", ["TOTIDEM"], "NUM", "nummod")])


def liste_de_regle(fiche, regle):
    """Formes en italique du texte d'une règle, telles que la fiche les écrit."""
    import re
    texte = (Path(__file__).resolve().parent.parent / "docs" / "phaenomena" / f"{fiche}.fr.md").read_text("utf-8")
    bloc = re.search(rf"\*\*{regle}\.\*\*(.*?)(?=\n    \*\*[A-Z]+-\d+\.|\n\S)", texte, re.S).group(1)
    return bloc


def mots_listes():
    """(règle, catégorie imposée, catégorie fautive, mots) : listes fermées que verifier.py contrôle."""
    import re

    def ital(t):
        return [m for m in re.findall(r"\*([a-zē]+)\*", t)]
    det1 = liste_de_regle("determinans", "DET-1").split("Ces lexèmes sont :")[1]
    det1 = re.sub(r"\([^)]*\)", "", det1)               # « uter, utris » outre, plerique
    det3 = re.sub(r"\([^)]*\)", "", liste_de_regle("determinans", "DET-3").split("La liste est fermée")[0])
    return [("DET-1", "ADJ", "amod", ital(det1)),
            ("DET-2", "NOUN", "nsubj", [x for x in ital(re.sub(r"\([^)]*\)", "", liste_de_regle("determinans", "DET-2"))) if x != "quicquam"]),
            ("DET-3", "DET", "nsubj", ital(det3)),
            ("INT-3", "ADV", "advmod", ital(liste_de_regle("interrogatio", "INT-3").split(" et *an*")[0])),
            ("PAR-2", "ADV", "advmod", [x for x in ital(liste_de_regle("particulae", "PAR-2").split(", et *uero*")[0])
                                         if x not in ("ne", "nae")])]      # ne : homonymes ; nae est contrôlé sur la forme


def lemmes_cites():
    """Lemmes que les fiches de lemmatisation donnent après une flèche, contre la forme de citation qu'une autre règle
    impose à la même forme : *seipsum* => *se* + *ipse* contredit LP-2, qui donne *sui* à *se*."""
    import re
    ital = lambda t: re.findall(r"\*([a-zA-Z]+)\*", t)
    simples, decoupes = {}, []
    for f in sorted((Path(__file__).resolve().parent.parent / "docs" / "lemmatisatio").glob("*.fr.md")):
        if f.stem.split(".")[0] in ("status-quaestionis", "dissensus", "index", "lila"):
            continue
        regle = "?"
        for l in f.read_text(encoding="utf-8").split("\n"):
            m = re.match(r"\s*\*\*([A-Z]+-\d+)", l)
            regle = m[1] if m else regle
            m = re.match(r"\s*\| (\*.*?) \| (\*[a-z]+\*) *(\(.*?\))? *\|$", l)     # tables de LP-2 et de LI-2
            if m and regle in ("LP-2", "LI-2"):
                for x in ital(re.sub(r"\([^)]*\)", "", m[1])):
                    simples.setdefault(verifier.u_i(x), {}).setdefault(verifier.u_i(ital(m[2])[0]), regle)
            for m in re.finditer(r"\*([a-zA-Z]+)\*(?: \([^)]*\))? ⇒ (\*[a-zA-Z]+\*(?: \+ \*[a-zA-Z]+\*)+)", l):
                decoupes.append((regle, m[1], ital(m[2])))
    faux = [f"{r} : {forme} ⇒ … {x} …, mais {r2} donne à {x} le lemme {lem}"
            for r, forme, xs in decoupes for x in xs for lem, r2 in simples.get(verifier.u_i(x), {}).items()
            if lem != verifier.u_i(x)]
    faux += [f"{x} : {' et '.join(f'{lem} ({r})' for lem, r in d.items())}" for x, d in simples.items() if len(d) > 1]
    return faux, len(decoupes)


def famille_listes(ancienne, n):
    total = famille("LISTES", listes_entree, lambda e: BoolVal(True), regles_listes(ancienne), dict(upos=ULS, rel=RLS),
                    listes_sortie, ["upos", "rel"], lambda v: str(v["config"]), n)
    if ancienne:                                        # le vérificateur n'a pas d'ancienne version
        return total
    muets = []
    for regle, upos, rel, mots in mots_listes():
        for mot in mots:
            phrase = [mot_c(1, mot, mot, upos, 2, rel), mot_c(2, "homo", "homo", "NOUN", 0, "root")]
            if not any(i == 1 for r, i, _ in verifier.verifier(phrase) if r == regle):
                muets.append(f"{regle} : {mot} {upos} {rel}")
    total += rapport_liste("LISTES, lemmes cités après une flèche", lemmes_cites()[0], n)
    return total + rapport_liste("LISTES, mots d'une liste que verifier.py ne contrôle pas", muets, n)


# ============================================================================================ OR
# Le corpus d'or contre GEN-8 et PAR-2. Pour chaque mot de l'or, Z3 cherche une catégorie permise : celle d'une fiche
# qui nomme le mot, sinon celle du Vocabularium (GEN-8 ; LS-6 pour les adjectifs employés comme noms).
VOCAB = Path(__file__).resolve().parent.parent.parent / "adnotationes-latinae" / "scripts" / "annotation" / "lemmes.tsv"
OR_CONLLU = Path(__file__).resolve().parent.parent / "tests" / "benchmark" / "or.conllu"
# LS-6, SUB-1 : noms que le Vocabularium n'a que comme adjectifs ou participes, lus dans le chapitre des noms
def noms_ls6():
    import re
    t = (Path(__file__).resolve().parent.parent / "docs" / "lemmatisatio" / "substantiua.fr.md").read_text("utf-8")
    liste = t.split("noms très courants : ")[1].split(". Ils sont `NOUN`")[0]
    return " ".join(verifier.u_i(x) for x in re.findall(r"\*(\w+)\*", liste))


# catégorie qu'une fiche donne au mot en le nommant, à côté ou à la place de celle du Vocabularium
NOMMES_OR = {
    "ADV": {"ORD-4": "inter per", "PRE-4": "ad ante", "FOC-2": "et", "PAR-7": "etiam", "LA-3": "multum mane", "QQ-5": "quin",
            "MOD-2": "sodes", "LD-9": "occulte", "REL-12": "cum"},
    "ADP": {"PRE-4": "contra clam post praeter ultra usque", "PRE-1": "inter", "PAR-2": "ergo"},
    "CCONJ": {"PAR-1": "ceterum", "CO-6": "cum tum", "NEG-5": "neque", "COR-5": "quam tam", "CO-2": "ue uel", "CO-12": "nedum",
              "CO-14": "ut ita"},
    "SCONJ": {"CMP-1": "atque quam", "CIR-2": "licet ni qui quo quotiens ubi", "FOC-4": "modo", "COR-1": "quasi sicut tamquam uelut ut",
              "NEG-3": "ne"},
    "PART": {"ORD-5": "cumque", "NEG-1": "non haud ne", "FIX-4": "quod", "FOC-2": "quoque", "PAR-2": "uero",
             "INT-3": "an", "NEG-5": "neque"},
    "NOUN": {"LS-6": noms_ls6(), "LS-3": "superi"}, "PROPN": {"LS-4": "atheniensis"},
    "INTJ": {"VOC-3": "ecce hercle"}, "NUM": {"DET-4": "unus", "NUM-1": "quingenti trecenti"}, "ADJ": {"NP-6": "aprilis", "GEN-8": "necesse", "NUM-5": "x iii"},
    "VERB": {"COP-4": "fio", "LX-7": "aio"}, "AUX": {"COP-1": "sum"},
}


def categories_vocabularium():
    cat = {}
    if VOCAB.exists():
        for l in VOCAB.read_text(encoding="utf-8").split("\n"):
            c = l.split("\t")
            if len(c) > 8 and not l.startswith("#"):
                cat.setdefault(verifier.u_i(c[1]), set()).update(x.strip() for x in c[7].split(",") if x.strip())
    return cat


def famille_or(ancienne, n):
    if ancienne:                                        # l'or n'a pas d'ancienne version
        return 0
    vocab = categories_vocabularium()
    UposOr, UOR = enum("UposOr", ["NOUN", "PROPN", "PRON", "DET", "ADJ", "NUM", "VERB", "AUX", "ADV", "ADP", "SCONJ",
                                  "CCONJ", "PART", "INTJ", "X", "PUNCT"])
    listes = [("DET", "DET-1", verifier.DET), ("PRON", "DET-2", verifier.PRON), ("PRON", "DET-3", verifier.QU),
              ("DET", "DET-3", verifier.QU), ("PART", "PAR-2", verifier.PARTICULES), ("PART", "INT-3", verifier.Q_PART)]
    faux, muets, vus = [], [], set()
    for meta, mots in verifier.phrases(OR_CONLLU):
        for m in mots:
            lem, up, rel = verifier.u_i(m["lemme"]), m["upos"], m["rel"]
            sid = f"{meta['sent_id']} #{m['id']} {m['forme']}"
            if lem in verifier.PARTICULES and up == "PART" and rel.startswith("advmod"):    # PAR-2 : jamais advmod
                faux.append(f"{sid} : {up} {rel}, PAR-2 donne discourse")
            permis = {(u, r) for u, d in NOMMES_OR.items() for r, ws in d.items() if lem in ws.split()}
            permis |= {(u, r) for u, r, ws in listes if lem in ws}
            permis |= {(u, "GEN-8") for u in vocab.get(lem, ())}
            if lem not in vocab or not vocab[lem] or (lem, up) in vus:      # LX-8 : mot absent du Vocabularium
                continue
            vus.add((lem, up))
            s, x = Solver(), Const("upos_or", UposOr)
            s.set(unsat_core=True)
            s.assert_and_track(Or(*[x == UOR[u] for u, _ in permis if u in UOR]),
                               Bool("/".join(sorted({r for _, r in permis})) + " : " + ", ".join(sorted({u for u, _ in permis}))))
            s.assert_and_track(x == UOR[up], Bool("or"))
            if s.check() == unsat:
                faux.append(f"{sid} : {up}, " + " ".join(str(c) for c in s.unsat_core() if str(c) != "or"))
    if not vocab:
        print("\nOR : Vocabularium introuvable, catégories non contrôlées")
    for mot in sorted(verifier.PARTICULES):
        phrase = [mot_c(1, mot, mot, "PART", 2, "advmod:emph"), mot_c(2, "uenit", "venio", "VERB", 0, "root")]
        if not any(i == 1 for _, i, _ in verifier.verifier(phrase)):
            muets.append(f"{mot} PART advmod:emph")
    return (rapport_liste("OR, mots de l'or contraires à GEN-8 ou PAR-2", faux, n)
            + rapport_liste("OR, PAR-2 (« jamais advmod ») que verifier.py ne contrôle pas", muets, n))


# ============================================================================================ EXEMPLES
# Les phrases analysées de l'or et des exercices, contre les listes fermées des fiches de lemmatisation et contre les
# règles qui nomment la construction. Chaque règle applicable et l'analyse écrite sont données à Z3 ensemble.
RACINE = Path(__file__).resolve().parent.parent


def phrases_exemples():
    """(identifiant, mots) pour l'or, puis pour les analyses des exercices (champ s de docs/exercitia/data)."""
    import re
    for meta, mots in verifier.phrases(OR_CONLLU):
        yield "or " + meta["sent_id"], mots
    for f in sorted((RACINE / "docs" / "exercitia" / "data").glob("p*.js")):
        for no, ligne in enumerate(f.read_text("utf-8").split("\n"), 1):
            for m in re.finditer(r"\bs: '((?:[^'\\]|\\.)*)'", ligne):
                champs = [x.split() for x in m[1].replace("\\'", "'").split(";")]
                if all(len(c) >= 5 and c[3].isdigit() for c in champs):
                    yield f"exercice {f.name[:3]}:{no}", [mot_c(i, c[0], c[1], c[2], int(c[3]), c[4])
                                                         for i, c in enumerate(champs, 1)]


def lemmes_fermes():
    """{(catégorie, forme): (règle, lemme)} : tableau de LA-4 et impersonnels de LV-1, lus dans les fiches."""
    import re
    fermes = {}
    adv = (RACINE / "docs" / "lemmatisatio" / "aduerbia.fr.md").read_text("utf-8")
    bloc = adv.split("**LA-4.")[1].split("**LA-5.")[0]
    for formes, lemme in re.findall(r"\| (\*[^|]+\*) \| \*(\w+)\* (?=\|)", bloc.replace(" | *", " | *")):
        for f in re.findall(r"\*(\w+)\*", formes):
            fermes["ADV", verifier.u_i(f)] = ("LA-4", verifier.u_i(lemme))
    verba = (RACINE / "docs" / "lemmatisatio" / "verba.fr.md").read_text("utf-8")
    imp = re.search(r"c'est la liste fermée ([^.;]*)\.", verba)[1]
    for f in re.findall(r"\*(\w+)\*", imp):
        fermes["VERB", verifier.u_i(f)] = ("LV-1", verifier.u_i(f))
    return fermes


SENTIMENT = set("gaudeo doleo laetor miror queror laudo uitupero accuso obiurgo excuso gratulor".split())       # QQ-1
PRIX = {"obl": verifier.ACHAT, "obl:arg": set("aestimo consto sto ualeo".split())}        # OBQ-5
TEMPS_ADV = set(("tum nunc iam mox postea antea prius deinde olim hodie semper cotidie saepe diu simul tunc statim"
                 ).split())                                                              # LT-3, FIX-6


def regles_exemple(m, mots):
    """(règle, champ, valeurs permises) que les fiches donnent à ce mot dans cette phrase."""
    lem, forme = verifier.u_i(m["lemme"]), verifier.u_i(m["forme"])
    tete = next((x for x in mots if x["id"] == m["tete"]), None)
    lt = verifier.u_i(tete["lemme"]) if tete else ""
    ferme = lemmes_fermes.cache.get((m["upos"], forme))
    if ferme:
        yield ferme[0], "lemme", [ferme[1]]
    if m["upos"] == "ADV" and lem in TEMPS_ADV and m["rel"].startswith("advmod"):
        yield "LT-3 / FIX-6", "rel", ["advmod:tmod"]
    for rel, verbes in PRIX.items():
        if lt in verbes and m["rel"].startswith("obl") and lem in ("magnus", "paruus", "tantus", "quantus", "denarius"):
            yield "OBQ-5", "rel", [rel]
    if lt == "peto" and lem in ("roma", "caelum", "urbs"):
        yield "LT-7", "rel", ["obj"]
    if lt == "mitto" and m["rel"].startswith("nsubj") and forme.endswith("os"):
        yield "OBQ-1", "rel", ["obj"]
    quod = [x for x in mots if x["tete"] == m["id"] and verifier.u_i(x["lemme"]) == "quod" and x["rel"] == "mark"]
    if quod and lt in SENTIMENT:      # la personne louée ou blâmée n'y change rien (Pinkster II, § 15.10)
        yield "QQ-1", "rel", ["ccomp"]
    if quod and lt in ("damno", "condemno"):
        yield "QQ-4", "rel", ["advcl"]
    if tete and verifier.mesure(m, tete) or forme in verifier.MESURE and m["rel"] == "obl":
        yield "CMP-6", "upos", [verifier.MESURE[forme][1]]


def famille_exemples(ancienne, n):
    if ancienne:
        return 0
    lemmes_fermes.cache = lemmes_fermes()
    faux, incomp, usques = [], [], {}
    for sid, mots in phrases_exemples():
        texte = " ".join(x["forme"] for x in mots)
        for m in mots:
            regles = list(regles_exemple(m, mots))
            for champ in {c for _, c, _ in regles}:
                ecrit = verifier.u_i(m["lemme"]) if champ == "lemme" else m[champ]
                s, x = Solver(), String(champ)
                s.set(unsat_core=True)
                for r, c, permis in regles:
                    if c == champ:
                        s.assert_and_track(Or(*[x == StringVal(p) for p in permis]), Bool(f"{r} : {'/'.join(permis)}"))
                if s.check() == unsat:              # les règles se contredisent entre elles
                    incomp.append(f"{sid} {m['forme']} ({texte}) : " + " ; ".join(sorted(map(str, s.unsat_core()))))
                    continue
                s.assert_and_track(x == StringVal(ecrit), Bool("écrit"))
                if s.check() == unsat:
                    faux.append(f"{sid} {m['forme']} ({texte}) : {ecrit}, "
                                + " ; ".join(str(c) for c in s.unsat_core() if str(c) != "écrit"))
            if any(verifier.u_i(x["lemme"]) == "usque" and x["tete"] == m["id"] for x in mots) and m["upos"] == "NOUN":
                usques.setdefault(m["rel"], []).append(f"{sid} {m['forme']}")
    div = [f"{nom} : " + " ; ".join(f"{k} ({', '.join(v)})" for k, v in d.items()) for nom, d in
           (("usque ad + nom", usques),) if len(d) > 1]
    return (rapport_liste("EXEMPLES, règles qui se contredisent", incomp, n)
            + rapport_liste("EXEMPLES, analyses contraires à une règle", faux, max(n, 12))
            + rapport_liste("EXEMPLES, même construction analysée de deux façons", div, n))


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


def decrire_prop(v):
    traits = [k for k in ("meme_sujet", "annonce") if vrai(v[k])]
    classe = "" if str(v["classe"]) == "ORDINAIRE" else f" ({v['classe']})"
    return f"{v['type']} {v['fonction']} de {v['tete']}{classe}" + (f" [{' '.join(traits)}]" if traits else "")


def decrire_acc(v):
    traits = [k for k in ("passif", "inf_passif", "entree_adv") if vrai(v[k])]
    return f"accusatif {v['role']} de {v['classe']}" + (f" [{' '.join(traits)}]" if traits else "")


def decrire_mots(v):
    return f"{v['lex']} {v['emploi']}"


def famille_prop(ancienne, n):
    return famille("PROP", prop_entree, prop_domaine, regles_prop(ancienne), dict(rel=RP), prop_sortie, ["rel"],
                   decrire_prop, n)


def famille_acc(ancienne, n):
    return famille("ACC", acc_entree, acc_domaine, regles_acc(not ancienne), dict(rel=RLA), acc_sortie, ["rel"],
                   decrire_acc, n)


def decrire_cmp(v):
    traits = [k for k in ("separe", "correlatif") if vrai(v[k])]
    return f"{v['type']}, second terme {v['terme']}" + (f" [{' '.join(traits)}]" if traits else "")


def decrire_pred(v):
    esse = " avec esse" if vrai(v["esse"]) else ""
    return f"{v['cat']} {v['forme']} {v['sens']}, porteur {v['porteur']}, verbe {v['verbe']}{esse}"


def famille_cmp(ancienne, n):
    return famille("CMP", cmp_entree, cmp_domaine, regles_cmp(ancienne), dict(rel=RC, tete=TTC, intro=IC),
                   cmp_sortie, ["rel", "tete", "intro"], decrire_cmp, n)


def famille_pred(ancienne, n):
    return famille("PRED", pred_entree, pred_domaine, regles_pred(ancienne), dict(rel=RR, tete=TR), pred_sortie,
                   ["rel", "tete"], decrire_pred, n)


def decrire_adv(v):
    return f"{v['lex']} {v['emploi']}"


def famille_adv(ancienne, n):
    return famille("ADV", adv_entree, adv_domaine, regles_adv(ancienne),
                   dict(upos=UPA, rel=RA2, prop=PRA), adv_sortie, ["upos", "rel", "prop"], decrire_adv, n)


def decrire_lex(v):
    return f"{v['lex']} {v['emploi']}"


def decrire_ell(v):
    restes = [r.lower() for r in RANGS if vrai(v[r])]
    return f"{v['contexte']}, restes {' '.join(restes)}, à gauche {str(v['premier']).lower()}"


def decrire_ag(v):
    return f"{v['marque']} {v['sens']} avec {v['verbe']}"


def famille_neg(ancienne, n):
    return famille("NEG", neg_entree, neg_domaine, regles_neg(ancienne), dict(upos=UPN, rel=RLN, tete=TN),
                   neg_sortie, ["upos", "rel", "tete"], decrire_lex, n)


def famille_ell(ancienne, n):
    return famille("ELL", ell_entree, ell_domaine, regles_ell(ancienne), dict(promu=RE), ell_sortie, ["promu"],
                   decrire_ell, n)


def famille_intj(ancienne, n):
    return famille("INTJ", intj_entree, intj_domaine, regles_intj(ancienne), dict(upos=UPI, rel=RLI, tete=TI),
                   intj_sortie, ["upos", "rel", "tete"], decrire_lex, n)


def famille_num(ancienne, n):
    return famille("NUM", num_entree, num_domaine, regles_num(ancienne), dict(upos=UPU, rel=RLU, tete=TU),
                   num_sortie, ["upos", "rel", "tete"], decrire_lex, n)


def famille_ag(ancienne, n):
    return famille("AG", ag_entree, ag_domaine, regles_ag(ancienne), dict(rel=RG), ag_sortie, ["rel"], decrire_ag, n)


def decrire_usus(v):
    return f"{v['const']} ({v['place']})"


def famille_usus(ancienne, n):
    regles = regles_usus(ancienne)
    total = famille("USUS", usus_entree, usus_domaine, regles, dict(rel=RU, usus=UU), usus_sortie, ["rel", "usus"],
                    decrire_usus, n)
    desacc = []            # ce que verifier.py fait d'une analyse conforme aux règles
    for c in ConstU_noms():
        for p in ("PRINCIPALE", "ENCHASSEE"):
            s, e, o = Solver(), usus_entree(), usus_sortie()
            s.add(e["const"] == CU[c], e["place"] == PLU[p], usus_domaine(e), *[f(e, o) for _, f in regles])
            if s.check() != sat:
                continue
            mo = s.model()
            rel, us = str(mo.eval(o["rel"])), str(mo.eval(o["usus"]))
            if us != "aucune" and rel not in VERIF_ADMISES and not (rel == "obj" and us == "Int"):
                desacc.append(f"{c} ({p}) : {rel} avec Usus={us}, refusé par verifier.py (US-3)")
            if us == "Part" and rel not in VERIF_PART_RELS:
                desacc.append(f"{c} ({p}) : US-6 impose Part, verifier.py ne le déduit que sur un nmod (ici {rel})")
            if us == "Pret" and rel not in VERIF_PRET_RELS:
                desacc.append(f"{c} ({p}) : US-6 impose Pret, verifier.py ne le déduit que sur root ou xcomp "
                              f"(ici {rel})")
    return total + rapport_liste("USUS, désaccords avec verifier.py", desacc, n)


def ConstU_noms():
    return ["GEN_QUANT", "GEN_SUPERLATIF", "GEN_PRIX_SUM", "GEN_POSS_SUM", "OBJ_INTERNE", "ABL_MESURE"]


def famille_fix(ancienne, n):
    return famille("FIX", fix_entree, fix_domaine, regles_fix(ancienne),
                   dict(struct=SF, upos1=U1F), fix_sortie, ["struct", "upos1"],
                   lambda v: f"{v['expr']}" + (" contigu" if vrai(v["contigu"]) else " séparé"), n)


def famille_punct(ancienne, n):
    def decrire(v):
        cas = [k for k, nom in (("apres", "après une unité"), ("avant", "avant une unité"),
                                ("conj", "entre conjoints")) if vrai(v[k])]
        return f"{v['signe']}" + (f" ({', '.join(cas)})" if cas else "")
    return famille("PUNCT", punct_entree, punct_domaine, regles_punct(ancienne),
                   dict(att=AP), punct_sortie, ["att"], decrire, n)


def famille_pos(ancienne, n):
    return famille("POS", pos_entree, pos_domaine, regles_pos(ancienne),
                   dict(rel=RPO), pos_sortie, ["rel"],
                   lambda v: f"{v['sens']}" + (" accord formel" if vrai(v["accord"]) else ""), n)


def famille_foc(ancienne, n):
    return famille("FOC", foc_entree, foc_domaine, regles_foc(ancienne),
                   dict(tete=TF), foc_sortie, ["tete"],
                   lambda v: f"{v['classe']} {v['ctx']}, portée {v['portee']}", n)


def famille_sup(ancienne, n):
    return famille("SUP", sup_entree, sup_domaine, regles_sup(ancienne),
                   dict(upos=UPS), sup_sortie, ["upos"], lambda v: f"-{str(v['forme']).lower()} {v['ctx']}", n)


def famille_mots(ancienne, n):
    return famille("MOTS", mots_entree, mots_domaine, regles_mots(not ancienne), dict(upos=UPM, rel=RLM), mots_sortie,
                   ["upos", "rel"], decrire_mots, n)


# ============================================================================================ GDV
# L'adjectif verbal accordé à un nom, d'après Pinkster (I, § 11.44 ; II, § 14.14, 15.141, 21.9). La sortie dit la
# relation de l'adjectif verbal et si le nom est son sujet ou garde sa place dans la phrase.
CtxV_N, CV_N = enum("CtxV_N", ["AD_PACEM_PETENDAM", "PACIS_PETENDAE_CAUSA", "CUPIDUS_VRBIS_VIDENDAE",
                               "PONTEM_FACIENDVM_CVRAT", "AGRIS_COLENDIS_PRAEEST", "LIBROS_LEGENDOS_MISIT",
                               "VIR_LAVDANDVS", "IVS_IVRANDVM", "EVERTENDAE_REI_PVBLICAE_EST"])
RelV_N, RV_N = enum("RelV_N", ["advcl", "acl", "xcomp", "ccomp", "advcl_pred", "amod", "tete"])
NomV_N, NV_N = enum("NomV_N", ["nsubj_pass", "obj_du_verbe", "sa_place"])
# relation et place se décident ensemble : une seule sortie, le couple
CoupleV_N, KV_N = enum("CoupleV_N", [f"{a}__{b}" for a in RV_N for b in NV_N])


def gdv_entree():
    return dict(ctx=Const("ctx_v", CtxV_N))


def gdv_sortie(s=""):
    return dict(analyse=Const("analyse_v" + s, CoupleV_N))


def regles_gdv(ancienne):
    def c(e, *cs):
        return un(e["ctx"], CV_N, cs)

    def rel(s, *rs):
        return un(s["analyse"], KV_N, [f"{a}__{b}" for a in rs for b in NV_N])

    def nom(s, *ns):
        return un(s["analyse"], KV_N, [f"{a}__{b}" for a in RV_N for b in ns])

    def r_ger2(e, s):      # « accordé à un nom » : tête, sauf argument d'un verbe ; depuis le 22 décembre, sauf GER-6
        hors = ["PONTEM_FACIENDVM_CVRAT"] + (["AGRIS_COLENDIS_PRAEEST"] if ancienne
                                             else ["LIBROS_LEGENDOS_MISIT", "VIR_LAVDANDVS", "IVS_IVRANDVM"])
        return Implies(Not(c(e, *hors)), nom(s, "nsubj_pass"))

    def r_ger4(e, s):
        arg = c(e, "PONTEM_FACIENDVM_CVRAT", "AGRIS_COLENDIS_PRAEEST")
        r = And(Implies(c(e, "AD_PACEM_PETENDAM"), rel(s, "advcl")), Implies(c(e, "PACIS_PETENDAE_CAUSA"), rel(s, "acl")),
                Implies(c(e, "PONTEM_FACIENDVM_CVRAT"), rel(s, "xcomp")),
                # depuis le 22 décembre 2026 : le nom reste sujet de l'adjectif verbal, donc ccomp (GEN-11, CN-2)
                Implies(c(e, "AGRIS_COLENDIS_PRAEEST", "CUPIDUS_VRBIS_VIDENDAE"), rel(s, "xcomp" if ancienne else "ccomp")))
        if ancienne:       # « argument d'un verbe : xcomp, avec l'objet du verbe en obj », quel que soit le cas
            return And(r, Implies(arg, nom(s, "obj_du_verbe")))
        return And(r, Implies(c(e, "PONTEM_FACIENDVM_CVRAT"), nom(s, "obj_du_verbe")))

    def r_ger6(e, s):
        return And(Implies(c(e, "VIR_LAVDANDVS", "IVS_IVRANDVM"), And(rel(s, "acl"), nom(s, "sa_place"))),
                   Implies(c(e, "LIBROS_LEGENDOS_MISIT"), And(rel(s, "advcl_pred"), nom(s, "sa_place"))))

    def r_obl(e, s):       # GEN-5, OBQ-1 : obj est à l'accusatif ; agris n'est pas l'objet de praeest
        return Implies(c(e, "AGRIS_COLENDIS_PRAEEST"), Not(nom(s, "obj_du_verbe")))

    def r_prd1(e, s):      # PRD-1 : le prédicat secondaire dépend du verbe en advcl:pred
        return Implies(c(e, "LIBROS_LEGENDOS_MISIT"), rel(s, "advcl_pred"))

    def r_gen11(e, s):     # GEN-11 : xcomp n'a pas de sujet propre
        return BoolVal(True) if ancienne else Implies(rel(s, "xcomp"), Not(nom(s, "nsubj_pass")))

    def r_ptc1(e, s):      # PTC-1, GER-1 : un VERB n'est jamais amod
        return Not(rel(s, "amod"))

    def r_fix3(e, s):      # FIX-3 : ius iurandum, amod ou nmod ; depuis le 22 décembre, acl
        return Implies(c(e, "IVS_IVRANDVM"), rel(s, "amod") if ancienne else rel(s, "acl"))

    def r_cop1(e, s):      # COP-1 : l'attribut est la tête
        return Implies(c(e, "EVERTENDAE_REI_PVBLICAE_EST"), rel(s, "tete"))

    return [("GER-2", r_ger2), ("GER-4", r_ger4), ("OBQ-1", r_obl), ("PRD-1", r_prd1), ("PTC-1", r_ptc1),
            ("FIX-3", r_fix3), ("COP-1", r_cop1), ("GEN-11", r_gen11)] + ([] if ancienne else [("GER-6", r_ger6)])


# ============================================================================================ LIA
# Relatif de liaison selon la ponctuation, quod ad me attinet, nam et : d'après Pinkster (II, § 16.38, 18.28, 22.21).
CtxL_N, CL_N = enum("CtxL_N", ["QUEM_APRES_POINT", "QUEM_APRES_POINT_VIRGULE_ET_IS", "QUEM_APRES_POINT_VIRGULE_IS_ENIM",
                               "QUEM_APRES_VIRGULE", "QUOD_AD_ME_ATTINET", "QUAE_AD_ME_ATTINENT", "QUOD_SCRIBIS",
                               "ET_DANS_NAM_ET", "TAMEN_DANS_SED_TAMEN"])
AnL_N, AL_N = enum("AnL_N", ["racine", "conj", "parataxis", "acl_relcl", "advcl", "advcl_relcl",
                             "depend_du_predicat", "depend_du_mot_suivant"])


def lia_entree():
    return dict(ctx=Const("ctx_l", CtxL_N))


def lia_sortie(s=""):
    return dict(analyse=Const("analyse_l" + s, AnL_N))


def regles_lia(ancienne):
    def c(e, *cs):
        return un(e["ctx"], CL_N, cs)

    def a(s, *xs):
        return un(s["analyse"], AL_N, xs)

    pv = ["QUEM_APRES_POINT_VIRGULE_ET_IS", "QUEM_APRES_POINT_VIRGULE_IS_ENIM"]

    def r_rel4(e, s):      # « après un point ou un point-virgule » : racine ; depuis le 22 décembre, après un point
        return Implies(c(e, "QUEM_APRES_POINT", *(pv if ancienne else [])), a(s, "racine"))

    def r_rel1(e, s):
        return Implies(c(e, "QUEM_APRES_VIRGULE"), a(s, "acl_relcl"))

    def r_ex7(e, s):       # EX-7 : une seule racine, le point-virgule ne coupe pas la phrase
        return Implies(c(e, *pv), Not(a(s, "racine")))

    def r_co5(e, s):       # CO-5 : conj, ou parataxis si le lien se rendrait par enim
        return And(Implies(c(e, pv[0]), a(s, "conj")), Implies(c(e, pv[1]), a(s, "parataxis")))

    def r_ex2(e, s):       # EX-2 : « obl (ou advcl) »
        return Implies(c(e, "QUOD_AD_ME_ATTINET"), a(s, "advcl") if ancienne else a(s, "advcl_relcl"))

    def r_rel2(e, s):      # REL-2 : relative autonome circonstant (quae ad... attinent)
        return Implies(c(e, "QUAE_AD_ME_ATTINENT"), a(s, "advcl_relcl"))

    def r_pinkster(e, s):  # II, § 16.38 : quod attinet et quae attinent sont le même mot, au singulier et au pluriel
        return Implies(c(e, "QUOD_AD_ME_ATTINET"), a(s, "advcl_relcl"))

    def r_qq4(e, s):
        return Implies(c(e, "QUOD_SCRIBIS"), a(s, "advcl"))

    def r_par6(e, s):      # « dépendent toutes du même prédicat », nam et compris
        return Implies(c(e, "TAMEN_DANS_SED_TAMEN", *(["ET_DANS_NAM_ET"] if ancienne else [])),
                       a(s, "depend_du_predicat"))

    def r_foc(e, s):       # FOC-1, FOC-2, FIX-3 : et « aussi » dépend du mot qui est sa portée
        return Implies(c(e, "ET_DANS_NAM_ET"), a(s, "depend_du_mot_suivant"))

    return [("REL-4", r_rel4), ("REL-1", r_rel1), ("EX-7", r_ex7), ("CO-5", r_co5), ("EX-2", r_ex2), ("REL-2", r_rel2),
            ("Pinkster II § 16.38", r_pinkster), ("QQ-4", r_qq4), ("PAR-6", r_par6), ("FOC-1", r_foc)]


# ============================================================================================ MAR
# Règles des marges, croisées avec les règles générales qui nomment les mêmes mots : interjection et datif, tmèse,
# prépositions coordonnées, réfléchi, partim, quasi, quamquam en tête de phrase. La sortie est la relation du mot.
CtxM_N, CM_N = enum("CtxM_N", ["TIBI_DANS_ECCE_TIBI_SEBOSVS", "VICTIS_DANS_VAE_VICTIS", "ME_DANS_ME_MISERVM",
                               "CIRCVM_DANS_DARE_BRACCHIA_CIRCVM", "POST_DANS_ANTE_ET_POST_BRVMAM", "SIBI_EXIGE",
                               "SIBI_LIBRE", "SE_DANS_DICIT_SE_VENTVRVM", "PARTIM_SEVL", "PARTIM_AVEC_GENITIF",
                               "QVASI_DECEM", "QVASI_COMPARATIF", "QVAMQVAM_EN_TETE", "NON_DANS_NEMO_NON",
                               "NOLI_INFINITIF", "CAVE_FACIAS"])
AnM_N, AM_N = enum("AnM_N", ["root", "obl", "obl_arg", "obj", "nsubj", "advmod", "advmod_lmod", "advmod_neg", "case",
                             "conj", "mark", "xcomp", "ccomp"])


def mar_entree():
    return dict(ctx=Const("ctx_mar", CtxM_N))


def mar_sortie(s=""):
    return dict(rel=Const("rel_mar" + s, AnM_N))


def regles_mar(ancienne):
    def regle(*paires):
        return lambda e, s: And([Implies(e["ctx"] == CM_N[c], s["rel"] == AM_N[r]) for c, r in paires])

    ecce = [("TIBI_DANS_ECCE_TIBI_SEBOSVS", "root" if ancienne else "obl")]     # « ecce tibi : le nom est la racine »
    return [("VOC-4", regle(*ecce, ("ME_DANS_ME_MISERVM", "root"))),
            ("OBQ-3", regle(("TIBI_DANS_ECCE_TIBI_SEBOSVS", "obl"), ("SIBI_LIBRE", "obl"))),
            ("VOC-5", regle(("VICTIS_DANS_VAE_VICTIS", "obl"))), ("SV-3", regle(("ME_DANS_ME_MISERVM", "root"))),
            ("ORD-4", regle(("CIRCVM_DANS_DARE_BRACCHIA_CIRCVM", "advmod"))),
            ("PRE-8", regle(("POST_DANS_ANTE_ET_POST_BRVMAM", "conj"))),
            ("CO-1", regle(("POST_DANS_ANTE_ET_POST_BRVMAM", "conj"))),
            ("OBQ-1", regle(("SIBI_EXIGE", "obl_arg"))),
            ("IMP-7", regle(("SIBI_EXIGE", "obl_arg"), ("SE_DANS_DICIT_SE_VENTVRVM", "nsubj"))),
            ("ACI-1", regle(("SE_DANS_DICIT_SE_VENTVRVM", "nsubj"))),
            ("NOM-8", regle(("PARTIM_SEVL", "advmod"), ("PARTIM_AVEC_GENITIF", "nsubj"))),
            ("NOM-2", regle(("PARTIM_AVEC_GENITIF", "nsubj"))), ("COR-9", regle(("QVASI_DECEM", "advmod"))),
            ("COR-1", regle(("QVASI_COMPARATIF", "mark"))), ("CIR-7", regle(("QVAMQVAM_EN_TETE", "mark"))),
            ("NEG-1/8", regle(("NON_DANS_NEMO_NON", "advmod_neg"))),
            ("NEG-9", regle(("NOLI_INFINITIF", "xcomp"), ("CAVE_FACIAS", "ccomp"))),
            ("MOD-3", regle(("CAVE_FACIAS", "ccomp"))), ("ACI-2", regle(("NOLI_INFINITIF", "xcomp")))]


# ============================================================================================ LEX
# Mots que plusieurs fiches classent : listes de DET, lemmatisation, nombres, abréviations, lecture par défaut. La
# sortie est « catégorie et lemme » en une étiquette. Le Vocabularium n'est suivi (GEN-8) que si aucune fiche ne nomme
# le mot ; ses catégories sont recopiées ici.
LEX_CONFIGS = ["NEMO_HOMO", "CVIQVAM_HOMINI", "QVOQVO_MODO", "QVISNAM_MODVS", "ALIQVOT_NAVES", "COMPLVRES_SEVL",
               "ISTVC_VERBVM", "HVIVSCE", "SVA_SPONTE", "MANE_VENIT", "NAE_STVLTVS", "TERTIA_PARS", "TERTIA_SEVL",
               "HIC_SEVL", "VTER_SEVL", "MVLTVM_SEVL", "SC", "QVIRITES", "OPORTET", "LEVIS_SANS_INDICE",
               "QVANTVSCVMQVE_SEVL", "VIDETVR_LAETVS", "VIDETVR_A_MILITE"]
CtxX_N, CX_N = enum("CtxX_N", LEX_CONFIGS)
AnX_N, AX_N = enum("AnX_N", ["DET", "PRON", "ADJ", "NUM", "NOUN", "PROPN", "ADV", "PART", "INTJ", "decoupe",
                             "un_mot", "singulier", "pluriel", "pers_1", "pers_3", "defaut_du_lemme", "plus_basse", "videor", "video"])


def lex_entree():
    return dict(ctx=Const("ctx_lex", CtxX_N))


def lex_sortie(s=""):
    return dict(analyse=Const("an_lex" + s, AnX_N))


def regles_lex(ancienne):
    def regle(nom, *paires):
        return nom, lambda e, s: And([Implies(e["ctx"] == CX_N[c], s["analyse"] == AX_N[a]) for c, a in paires])

    communes = [regle("LX-1", ("HVIVSCE", "un_mot")), regle("LV-1", ("OPORTET", "pers_3")), regle("LEM-2 (uideor)", ("VIDETVR_LAETVS", "videor")), regle("NUM-4", ("TERTIA_PARS", "ADJ")),
                regle("SUB-1", ("TERTIA_SEVL", "NOUN")), regle("AMB-2", ("LEVIS_SANS_INDICE", "defaut_du_lemme")),
                regle("LP-4", ("HVIVSCE", "un_mot")), regle("DET-5 (une épithète det est DET)", ("NEMO_HOMO", "DET"),
                      ("CVIQVAM_HOMINI", "DET"), ("QVOQVO_MODO", "DET"), ("SVA_SPONTE", "NOUN"))]
    if ancienne:
        return communes + [
            regle("DET-2", ("NEMO_HOMO", "PRON"), ("CVIQVAM_HOMINI", "PRON")),
            regle("GEN-8", ("QVOQVO_MODO", "PRON"), ("QVISNAM_MODVS", "PRON"), ("ALIQVOT_NAVES", "NUM"),
                  ("ISTVC_VERBVM", "PRON"), ("QVANTVSCVMQVE_SEVL", "ADJ"), ("MANE_VENIT", "NOUN"),
                  ("NAE_STVLTVS", "INTJ")),
            regle("DET, test des lemmes hors liste", ("ALIQVOT_NAVES", "ADJ"), ("ISTVC_VERBVM", "DET"),
                  ("QVANTVSCVMQVE_SEVL", "ADJ")),
            regle("DET-1", ("HIC_SEVL", "DET"), ("VTER_SEVL", "DET"), ("MVLTVM_SEVL", "DET")),
            regle("SUB-3 (pluriels des quantifiants)", ("COMPLVRES_SEVL", "DET")), regle("LS-6", ("COMPLVRES_SEVL", "NOUN")),
            regle("LH-4", ("HIC_SEVL", "PRON")), regle("LP-5", ("VTER_SEVL", "PRON")), regle("LD-9", ("MVLTVM_SEVL", "NOUN")),
            regle("SEG-1", ("HVIVSCE", "decoupe")), regle("LA-3", ("SVA_SPONTE", "ADV")), regle("LA-7", ("NAE_STVLTVS", "ADV")),
            regle("LN-7", ("TERTIA_PARS", "NOUN")), regle("NP-5", ("SC", "PROPN")), regle("LE-3", ("SC", "NOUN")),
            regle("LEM-3", ("QVIRITES", "singulier")), regle("LS-4", ("QVIRITES", "pluriel")),
            regle("LEM-2", ("OPORTET", "pers_1")),
            regle("GEN-3", ("LEVIS_SANS_INDICE", "plus_basse")),
            regle("LV-8", ("VIDETVR_LAETVS", "video"), ("VIDETVR_A_MILITE", "video"))]
    return communes + [
        regle("DET-3", ("NEMO_HOMO", "DET"), ("CVIQVAM_HOMINI", "DET"), ("QVOQVO_MODO", "DET"), ("QVISNAM_MODVS", "DET")),
        regle("DET-1", ("ALIQVOT_NAVES", "DET"), ("COMPLVRES_SEVL", "DET"), ("ISTVC_VERBVM", "DET"), ("HIC_SEVL", "DET"),
              ("VTER_SEVL", "DET"), ("MVLTVM_SEVL", "DET"), ("QVANTVSCVMQVE_SEVL", "DET")),
        regle("SUB-3", ("COMPLVRES_SEVL", "DET"), ("MVLTVM_SEVL", "DET")), regle("LH-4", ("HIC_SEVL", "DET")),
        regle("LP-5", ("NEMO_HOMO", "DET"), ("CVIQVAM_HOMINI", "DET"), ("QVOQVO_MODO", "DET"), ("VTER_SEVL", "DET"),
              ("QVISNAM_MODVS", "DET")), regle("LD-9", ("MVLTVM_SEVL", "DET")), regle("SEG-1", ("HVIVSCE", "un_mot")),
        regle("LS-10", ("SVA_SPONTE", "NOUN"), ("MANE_VENIT", "ADV")), regle("LA-3", ("MANE_VENIT", "ADV")),
        regle("GEN-8", ("MANE_VENIT", "ADV")), regle("PAR-2", ("NAE_STVLTVS", "PART")), regle("LA-7", ("NAE_STVLTVS", "PART")),
        regle("LN-7", ("TERTIA_PARS", "ADJ"), ("TERTIA_SEVL", "NOUN")), regle("NP-5", ("SC", "NOUN")),
        regle("LE-3", ("SC", "NOUN")), regle("LEM-3", ("QVIRITES", "singulier")), regle("LS-4", ("QVIRITES", "singulier")),
        regle("LEM-2", ("OPORTET", "pers_3")),
        regle("GEN-3", ("LEVIS_SANS_INDICE", "defaut_du_lemme")),
        regle("LV-8", ("VIDETVR_LAETVS", "videor"), ("VIDETVR_A_MILITE", "video"))]


# Règles voisines (22 décembre 2026) : toutes les règles que les autres familles ne nomment pas. Chaque ligne est une
# construction ; chaque règle qui la vise y donne son verdict, transcrit de la fiche. Un verdict « a > b » est celui
# du texte d'avant (a) puis d'après (b) la correction ; « - » : la règle ne disait rien. GEN-1 n'arbitre pas : deux
# verdicts différents pour une même construction sont une contradiction, et une construction sans verdict est un trou.
VOISINES = {
    # lecture suivie de Pinkster (cas 22)
    "molem et montes (montes)": {"CO-15": "conj", "CO-1": "conj"},
    "Alexandri Phrygio sub pectore (Phrygio)": {"NOM-12": "amod de pectore", "ORD-2": "amod de pectore"},
    "leges quibus parent, quas obseruant (obseruant)": {"REL-14": "conj", "CO-5": "conj"},
    "mari tranquillo (mari)": {"LT-11": "obl", "GEN-6": "obl"},
    "nomen mihi Phronesium est (nom donné)": {"COP-5": "tête", "COP-1": "tête"},
    "nomen indidit Gelasimo (nom donné)": {"COP-5": "xcomp", "OC-6": "xcomp"},
    "Charilaus fuit qui uenit (relative)": {"COP-6": "xcomp:relcl > tête", "COP-2": "xcomp:relcl > tête",
                                            "REL-2": "xcomp:relcl > tête", "COP-1": "tête"},
    # révision du 22 décembre 2026 (cas 23)
    "hoc est quod uolo (hoc)": {"COP-2": "nsubj > nsubj:outer", "REL-2": "nsubj > nsubj:outer"},
    "uiuere est cogitare (uiuere)": {"COP-2": "csubj:outer", "COP-1": "csubj:outer"},
    "quis est qui uocat (quis)": {"COP-6": "nsubj > tête", "COP-1": "nsubj > tête", "DET-3": "tête"},
    "quis est qui uocat (relative)": {"COP-6": "xcomp:relcl > csubj:relcl", "REL-2": "csubj:relcl", "CN-4": "csubj:relcl"},
    "ab urbe condita (ab)": {"PTC-3": "case > mark", "PRE-7": "mark", "GEN-11": "mark"},
    "ab urbe condita (condita)": {"PTC-3": "obl > advcl", "GEN-11": "advcl", "PRE-7": "advcl"},
    "ante me censorem (censorem)": {"PTC-6": "obl:tmod > advcl", "GEN-11": "advcl", "PTC-3": "advcl"},
    "praeter quos nominaui (praeter)": {"REL-13": "case > mark", "PRE-7": "case > mark", "GEN-11": "mark"},
    "parati ad pugnandum (pugnandum)": {"PRE-7": "ccomp > xcomp", "GER-4": "xcomp", "GEN-11": "xcomp", "CN-2": "xcomp"},
    "cupidus urbis uidendae (uidendae)": {"GER-4": "xcomp > ccomp", "CN-2": "ccomp", "GEN-11": "ccomp"},
    "opus est istuc exquisito (exquisito)": {"IMP-11": "obl:arg > ccomp", "GEN-11": "ccomp"},
    "melior quam reditus (quam)": {"CMP-1": "mark > case", "CMP-2": "mark > case", "GEN-11": "case"},
    "maior quam putabam (quam)": {"CMP-1": "mark", "CMP-3": "mark", "GEN-11": "mark"},
    "tamquam patrem colit (tamquam)": {"OC-5": "mark", "COR-2": "mark"},
    "quantum scio (proposition)": {"CIR-13": "advcl:relcl > advcl:cmp", "COR-6": "advcl:cmp"},
    "quantum ad me attinet (proposition)": {"QQ-4": "advcl:relcl > advcl:cmp", "COR-6": "advcl:cmp"},
    "legio X (X)": {"NUM-5": "NUM amod > ADJ amod", "NUM-4": "ADJ amod", "NP-5": "ADJ amod"},
    "uicit, rem non difficilem (rem)": {"NOM-7": "appos > advcl:pred", "PRD-1": "advcl:pred"},
    "bibentes sunt (sunt)": {"COP-7": "aux", "PTC-5": "aux"},
    "uenit in mentem (in mentem)": {"IMP-9": "obl:arg", "LT-4": "obl:arg", "OBQ-6": "obl:arg"},
    "coepta est oppugnari (oppugnari)": {"IMP-10": "xcomp", "ACI-2": "xcomp"},
    "dux nobis opus est (nobis)": {"IMP-11": "obl", "OBQ-3": "obl"},
    "gaudeo uictoria (uictoria)": {"OBQ-8": "obl", "GEN-5": "obl"},
    "consulo tibi (tibi)": {"OBQ-9": "obl:arg", "OBQ-1": "obl:arg"},
    "interdicere aqua (aqua)": {"OBQ-10": "obl:arg", "OBQ-1": "obl:arg"},
    "lucri facere (lucri)": {"OC-8": "obl:arg", "OBQ-1": "obl:arg"},
    "compertam habeo rem (compertam)": {"OC-9": "xcomp", "OC-1": "xcomp"},
    "animum aduertere rem (animum)": {"DA-10": "obl:arg", "DA-1": "obl:arg"},
    "infitias ire (infitias)": {"LT-8": "obl:arg", "LT-4": "obl:arg"},
    "apud Heium Messanae (Messanae)": {"LT-9": "obl:lmod", "LT-1": "obl:lmod"},
    "abhinc annos (annos)": {"LT-10": "obl", "PRE-4": "obl"},
    "milibus duobus ultra eum (milibus)": {"PRE-9": "obl", "CMP-6": "obl"},
    "perire ab hoste (hoste)": {"AG-6": "obl:agent", "AG-1": "obl:agent"},
    "abiit uisere (uisere)": {"ACI-6": "advcl", "SUP-2": "advcl"},
    "ut te di perdant (ut)": {"MOD-8": "mark", "UT-1": "mark"},
    "ita me di ament, gaudeo (ament)": {"MOD-9": "parataxis", "EX-5": "parataxis"},
    "aperite aliquis (aliquis)": {"MOD-10": "nsubj", "GEN-10": "nsubj"},
    "te oro adiutor sis (adiutor)": {"UT-5": "ccomp", "MOD-3": "ccomp"},
    "tantum abest ut… ut (seconde)": {"UT-6": "advcl", "COR-8": "advcl"},
    "cum inversé (proposition)": {"CIR-9": "advcl", "CIR-2": "advcl"},
    "nisi si (si)": {"CIR-10": "mark", "CIR-2": "mark"},
    "non quo… sed quia (seconde)": {"CIR-11": "conj", "CIR-8": "conj"},
    "si… at (at)": {"CIR-12": "cc", "PAR-1": "cc"},
    "ut ita dicam (dicam)": {"CIR-13": "advcl", "CIR-2": "advcl"},
    "dic et eris (eris)": {"CIR-14": "conj", "CO-1": "conj"},
    "circumfunduntur, si reperiant": {"INT-11": "advcl", "CIR-2": "advcl"},
    "quasi re gesta (gesta)": {"ABS-6": "advcl:abs", "ABS-1": "advcl:abs"},
    "ante me censorem (me)": {"PTC-6": "nsubj", "PTC-3": "nsubj"},
    "tibicinam cantantem audio (cantantem)": {"PTC-7": "advcl:pred", "PTC-2": "advcl:pred"},
    "agitandum est uigilias (est)": {"GER-7": "aux:pass", "GER-5": "aux:pass"},
    "lucis tuendi copia (tuendi)": {"GER-8": "acl", "GER-4": "acl"},
    "certiorem fecit te uenisse (uenisse)": {"CN-6": "ccomp", "CN-2": "ccomp"},
    "quem qui audiunt mirantur (mirantur)": {"REL-6": "acl:relcl", "REL-1": "acl:relcl"},
    "urbem quam statuo uestra est (statuo)": {"REL-7": "acl:relcl", "REL-1": "acl:relcl"},
    "quae tua prudentia est (relative)": {"REL-8": "advcl:relcl", "REL-2": "advcl:relcl"},
    "uasa quae pulcherrima uiderat (pulcherrima)": {"REL-9": "advcl:pred", "PRD-1": "advcl:pred"},
    "quos adduxerat neque adfuerant (adfuerant)": {"REL-10": "conj", "CO-1": "conj"},
    "quidquid id est (relative)": {"REL-11": "advcl:relcl", "REL-2": "advcl:relcl"},
    "tempus cum (relative)": {"REL-12": "acl:relcl", "CIR-3": "acl:relcl", "REL-1": "acl:relcl"},
    "o qui regis (regis)": {"REL-13": "vocative", "VOC-1": "vocative"},
    "Caesar ipse (ipse)": {"DET-6": "det", "PRD-5": "det", "DET-5": "det"},
    "tuum hominis simplicis pectus (hominis)": {"POS-5": "appos", "NOM-3": "appos"},
    "alius alium percontamur (alius)": {"NOM-9": "advcl:pred", "PRD-1": "advcl:pred"},
    "domum reditus (domum)": {"NOM-10": "nmod", "NOM-1": "nmod"},
    "hoc noctis (noctis)": {"NOM-11": "nmod", "NOM-2": "nmod"},
    "illum cum armis aureis (armis)": {"SUB-4": "nmod", "NOM-1": "nmod"},
    "auxilio misit (auxilio)": {"PRD-4": "advcl:pred", "US-3": "advcl:pred"},
    "infesto animo uenit (animo)": {"PRD-6": "advcl:pred", "PRD-1": "advcl:pred", "US-3": "advcl:pred"},
    "demisso capite discessit (demisso)": {"PRD-6": "acl", "PTC-1": "acl", "ABS-1": "acl"},
    "magna cura scribit (cura)": {"PRD-6": "obl", "GEN-5": "obl"},
    "is nullus uenit (nullus)": {"NEG-11": "advcl:pred", "PRD-1": "advcl:pred"},
    "neminem neque amicum (amicum)": {"NEG-12": "appos", "NOM-3": "appos"},
    "Minime. (réponse)": {"SV-4": "root", "SV-3": "root"},
    "Cicero Attico salutem (Attico)": {"SV-5": "orphan", "ELL-1": "orphan"},
    "alter ab illo (illo)": {"CMP-9": "obl:cmp", "CMP-4": "obl:cmp"},
    "maior annos sexaginta (annos)": {"CMP-8": "obl:cmp", "CMP-2": "obl:cmp"},
    "longior quam latior (latior)": {"CMP-10": "obl:cmp", "CMP-2": "obl:cmp"},
    "etiam maior (etiam)": {"CMP-11": "advmod:emph", "FOC-1": "advmod:emph"},
    "quam maximas potest (potest)": {"CMP-12": "advcl:cmp", "CMP-3": "advcl:cmp"},
    "ut quisque… ita (ita)": {"COR-10": "advmod", "COR-3": "advmod"},
    "ut erat furiosus (furiosus)": {"COR-11": "advcl:cmp", "COR-1": "advcl:cmp"},
    "ferro ignique uel fame (fame)": {"CO-11": "conj", "CO-1": "conj"},
    "nedum tu possis (nedum)": {"CO-12": "cc", "CO-2": "cc"},
    "quo tempore aut qua in re (re)": {"CO-13": "conj", "CO-1": "conj"},
    "ut Tarsenses ita Laodiceni (ita)": {"CO-14": "cc", "COR-5": "cc"},
    "haec potissimum causa (potissimum)": {"FOC-6": "advmod:emph", "FOC-1": "advmod:emph"},
    "exspectate uenis (exspectate)": {"VOC-7": "advcl:pred", "PRD-1": "advcl:pred"},
    "rem uereor ne probes (rem)": {"ORD-7": "dépend de probes", "ORD-2": "dépend de probes"},
    "hoc scio : non redibit (redibit)": {"EX-10": "parataxis", "CO-5": "parataxis"},
    # propositions, discours
    "Tum Scipio : « Atqui… » (discours)": {"ELL-1": "orphan > parataxis", "CO-5": "parataxis", "OR-1": "- > parataxis"},
    "hoc respondit : « … » (discours)": {"OR-1": "ccomp:reported", "OR-5": "ccomp:reported"},
    "dictum est : « … » (discours)": {"OR-2": "csubj:reported"},
    "quae si fecisset, Pompeium iturum (infinitif)": {"OR-6": "racine", "ACI-5": "racine"},
    "me miserum esse ! (infinitif)": {"MOD-4": "racine", "ACI-5": "racine"},
    "Caesar reuerteretur (ordre, discours indirect)": {"OR-6": "racine", "MOD-6": "racine"},
    "hoc ipsum « honeste » (citation sujet)": {"OR-7": "nsubj"},
    "spero fore ut uincas (fore)": {"UT-4": "ccomp", "ACI-1": "ccomp"},
    "spero fore ut uincas (uincas)": {"UT-4": "csubj", "IMP-1": "csubj"},
    "rogo te quid facias (facias)": {"DA-5": "ccomp", "INT-5": "ccomp"},
    "rogo te ut uenias (uenias)": {"DA-5": "ccomp", "UT-1": "ccomp"},
    "te oportet ire (te)": {"IMP-2": "nsubj d'ire", "ACI-1": "nsubj d'ire"},
    "licet mihi (mihi)": {"IMP-2": "obl:arg", "OBQ-1": "obl:arg"},
    "aratoris interest (aratoris)": {"IMP-4": "obl:arg"},
    "si… sin (seconde circonstancielle)": {"CIR-8": "conj", "CO-1": "conj"},
    "cum uenisset (circonstancielle)": {"CIR-1": "advcl"},
    "quid tum ? (quid)": {"INT-8": "racine", "ELL-1": "racine"},
    "Petrus autem ad eam (Petrus)": {"SV-2": "racine", "ELL-1": "racine"},
    "partem Sarmatae, partem Quadi imponunt (imponunt)": {"ELL-2": "conj", "CO-1": "conj"},
    "ad Dianae uenit (Dianae)": {"ELL-5": "obl:lmod", "LT-1": "obl:lmod", "GEN-7": "obl:lmod"},
    # expressions figées, ordre
    "nescio quem uideo (quem)": {"INT-7": "fixed", "FIX-2": "fixed", "FIX-1": "non fixed > fixed", "FIX-3": "non fixed > fixed"},
    "cancer ater, is olet (cancer)": {"EX-1": "dislocated", "ORD-1": "appos > dislocated"},
    "is olet, cancer (cancer)": {"EX-4": "appos > dislocated", "ORD-1": "appos > dislocated"},
    "Gallos uicit et Belgas (Belgas)": {"ORD-3": "conj", "CO-1": "conj"},
    "magnum nobis attulit dolorem (magnum)": {"ORD-2": "amod"},
    "inter enim iecta est (inter)": {"ORD-4": "ADV advmod", "SEG-6": "ADV advmod", "GEN-8": "ADV advmod"},
    "quae me cumque uocant (cumque)": {"ORD-5": "PART fixed", "FIX-2": "PART fixed"},
    "eum pater, eum mater (dittographie)": {"EX-9": "reparandum"},
    "[...]us (mot mutilé)": {"EX-8": "X dep", "LE-8": "X dep"},
    "cum autem uenisset, abiit (tête d'autem)": {"PAR-3": "abiit", "ORD-6": "abiit"},
    # cas, prépositions, lieu
    "milites flumen traducit (flumen)": {"DA-3": "obl:lmod", "LT-5": "obl:lmod"},
    "in eo errore est (errore)": {"LT-6": "racine", "COP-1": "racine"},
    "ex eo « par suite » (eo)": {"LT-4": "obl", "GEN-6": "obl"},
    "pertinet ad rem (rem)": {"LT-4": "obl:arg", "OBQ-6": "obl:arg"},
    "honoris causa uenit (causa)": {"PRE-3": "NOUN obl"},
    "ad pugnandum uenit (ad)": {"GER-3": "mark"},
    "post traditam epistulam (post)": {"PRE-7": "case > mark", "PTC-3": "case > mark"},
    "inter ualere et aegrotare (inter)": {"PRE-7": "case > mark", "GEN-11": "mark"},
    "de repente uenit (repente)": {"PRE-6": "ADV advmod:tmod", "LT-3": "ADV advmod:tmod"},
    "delenda est Carthago (est)": {"GER-5": "aux:pass", "COP-3": "aux:pass"},
    "quibus rebus cognitis (rebus)": {"ABS-5": "nsubj:pass", "ABS-2": "nsubj:pass"},
    "solem ortum, abiit (accusatif absolu)": {"ABS-4": "advcl:abs", "ABS-1": "advcl:abs"},
    "lauatur puer (puer)": {"MOD-5": "nsubj:pass", "LEM-9": "nsubj:pass"},
    # noms
    "Marcus Tullius (Tullius)": {"NP-1": "PROPN flat:name", "LR-4": "PROPN flat:name"},
    "Marcus Marci filius (filius)": {"NP-2": "appos", "NOM-3": "appos"},
    "rex Ptolemaeus (Ptolemaeus)": {"NP-4": "appos", "NOM-3": "appos"},
    "Forum Iulii (Iulii)": {"NP-3": "nmod", "NOM-1": "nmod"},
    "liber meus est (meus)": {"POS-2": "DET racine", "DET-5": "DET racine", "COP-1": "DET racine"},
    "suos uidet (suos)": {"POS-4": "DET obj sous suus", "LP-3": "DET obj sous suus"},
    # participes : catégorie, lemme
    "praedicta causa (susdite)": {"FIX-5": "VERB praedico", "LD-4": "ADJ praedictus > VERB praedico",
                                  "PTC-5": "VERB praedico", "LJ-5": "VERB praedico"},
    "suprascriptus locus": {"LE-5": "ADJ suprascriptus > VERB suprascribo", "LD-4": "VERB suprascribo",
                            "LX-8": "ADJ suprascriptus > -", "FIX-5": "- > VERB suprascribo"},
    "res futurae": {"LV-2": "AUX sum", "LD-4": "VERB futurus > AUX sum", "COP-2": "AUX sum"},
    "aperta porta (épithète)": {"LD-4": "ADJ apertus", "LJ-5": "ADJ apertus", "LD-8": "ADJ apertus"},
    "porta aperta est": {"LD-4": "VERB aperio > ADJ apertus", "LJ-5": "VERB aperio > ADJ apertus",
                         "PTC-5": "ADJ apertus", "COP-1": "VERB aperio > ADJ apertus", "COP-7": "- > ADJ apertus"},
    "amaturus sum (amaturus)": {"LV-9": "VERB amo", "LV-5": "VERB amo", "LD-4": "VERB amo"},
    "porta a seruo aperta est": {"LD-4": "VERB aperio", "LV-5": "VERB aperio", "LJ-5": "VERB aperio", "COP-3": "VERB aperio"},
    "inuisus deis (inuisus)": {"LD-4": "VERB inuideo > ADJ invisus", "OBQ-4": "ADJ invisus"},
    "amans patriae (amans)": {"LD-4": "VERB amo > ADJ amans", "PTC-5": "VERB amo > ADJ amans"},
    "senex uenit (senex)": {"LS-6": "ADJ > NOUN", "SUB-1": "ADJ > NOUN", "LJ-6": "ADJ > NOUN"},
    "senex miles (senex)": {"LS-6": "ADJ", "SUB-1": "ADJ"},
    "eiusmodi homo (eiusmodi)": {"DET-1": "- > DET", "LP-7": "- > DET"},
    "aliquanto maior (aliquanto)": {"CMP-6": "ADJ > DET", "DET-1": "- > DET", "LP-7": "- > DET"},
    "noctu": {"LA-3": "nocte > noctu", "LD-9": "nocte > noctu"},
    "pudet": {"LV-1": "pudeo > pudet", "LEM-2": "pudeo > pudet"},
    "pluit": {"LV-1": "pluo", "LEM-2": "pluo"},
    "proximus": {"LJ-3": "propinquus > propior", "LEM-4": "propinquus > propior"},
    "sponte": {"LS-10": "sponte > spons"},
    # lemmes
    "quoi dedisti ? (interrogatif)": {"LP-6": "qui > quis", "LEM-5": "qui > quis", "LP-5": "quis", "LX-3": "qui > -"},
    "quocum uenis ? (interrogatif)": {"SEG-2": "qui > quis", "LP-5": "quis"},
    "secum (se)": {"SEG-2": "sui", "LP-2": "sui", "LEM-5": "sui"},
    "nemo homo (nemo)": {"NEG-6": "PRON > DET", "DET-3": "DET", "LP-5": "DET"},
    "nemo uenit (nemo)": {"NEG-6": "PRON", "DET-3": "PRON", "LP-5": "PRON"},
    "nemo": {"LP-8": "nemo", "LP-5": "nemo"},
    "certumst (st)": {"SEG-3": "sum", "LEM-2": "sum", "LEM-6": "sum", "LV-2": "sum"},
    "respublica en un mot": {"SEG-7": "respublica", "SEG-5": "respublica"},
    "res publica (publica)": {"SEG-7": "publicus", "FIX-3": "publicus"},
    "maxime": {"LEM-4": "magnopere > magis", "LA-4": "magnopere > magis", "LX-2": "magnopere > magis"},
    "maior": {"LEM-4": "magnus", "LJ-3": "magnus", "LD-2": "magnus"},
    "primus": {"LEM-4": "primus", "LN-2": "primus", "LJ-3": "primus"},
    "certe": {"LA-2": "certe", "LD-3": "certe", "LEM-4": "certe"},
    "similiter": {"LA-2": "similiter", "LD-3": "similiter"},
    "XII": {"LEM-6": "XII", "LN-5": "XII", "NUM-5": "XII"},
    "λόγος": {"LEM-6": "λόγος X", "LE-1": "λόγος X"},
    "M.": {"LE-3": "Marcus", "LR-4": "Marcus", "LEM-6": "Marcus"},
    "Germani": {"LEM-3": "Germanus", "LS-4": "Germanus", "LD-6": "Germanus", "LR-3": "Germanus"},
    "Abellani": {"LS-4": "Abellani > Abellanus", "LEM-3": "Abellani > Abellanus", "LD-6": "Abellani > Abellanus"},
    "Didonis": {"LEM-3": "Dido", "LR-2": "Dido"},
    "arma": {"LEM-3": "arma", "LS-3": "arma"},
    "pauci uenerunt": {"LS-3": "paucus DET", "LJ-2": "paucus DET", "LP-7": "paucus DET"},
    "singuli": {"LN-3": "singuli", "LJ-1": "singuli", "LJ-2": "singuli"},
    "deciens": {"LN-4": "decies > deciens", "LG-6": "decies > deciens", "NUM-6": "decies > deciens"},
    "maiores « ancêtres »": {"LJ-6": "majores", "LS-3": "majores"},
    "uenio": {"LG-2": "venio", "LEM-1": "venio", "LX-3": "venio"},
    "adficio": {"LG-3": "afficio", "LV-10": "afficio", "LX-3": "afficio"},
    "ostium « porte »": {"LG-10": "ostium", "LH-4": "ostium"},
    "michi": {"LG-6": "ego", "LG-7": "ego", "LE-5": "ego"},
    "ac": {"LI-2": "atque", "LEM-5": "atque"},
    "nil": {"LI-2": "nihil", "LP-8": "nihil", "LEM-5": "nihil"},
    "itaque": {"LI-4": "itaque", "SEG-1": "itaque"},
    "ossa": {"LH-3": "os (ossis)", "LG-10": "os (ossis)"},
    "homonyme indécidable (fragment)": {"LH-6": "plus bas numéro", "AMB-7": "plus bas numéro", "LX-5": "plus bas numéro"},
    "petia (Du Cange)": {"LE-6": "petia DuCange", "LE-7": "petia DuCange", "LX-8": "petia DuCange"},
    "fit": {"LV-4": "fio", "LEM-2": "fio"},
    "oditur, osurus": {"LV-6": "odi", "LV-1": "odi"},
    "auditu percipere (auditu)": {"LS-7": "NOUN auditus", "SUP-5": "NOUN auditus", "LV-5": "NOUN auditus"},
    # traits
    "fore (Aspect)": {"LEM-8": "- > Prosp"},
    "plures (Degree)": {"LEM-7": "interdit > Cmp", "LJ-3": "Cmp"},
    "seuerissime (Degree)": {"LEM-7": "Sup", "LA-4": "Sup", "LD-3": "Sup"},
    "csubj:pass partagé (DEPS)": {"CO-9": "- > propagé"},
    # suite : lemmes, format et couches
    "humana (« les choses humaines »)": {"LJ-4": "humanus", "LEM-4": "humanus"},
    "Romanus (adjectif)": {"LJ-7": "Romanus", "LR-3": "Romanus", "LD-6": "Romanus"},
    "uter": {"LJ-8": "uter DET", "DET-1": "uter DET", "LP-1": "uter DET"},
    "cotidie": {"LA-1": "cottidie", "LG-6": "cottidie", "LX-4": "cottidie"},
    "quare": {"LA-6": "quare", "SEG-2": "quare", "INT-1": "quare"},
    "Sabaoth": {"LE-2": "Sabaoth X", "LS-10": "Sabaoth X"},
    "ihs": {"LE-4": "Iesus", "LR-5": "Iesus"},
    "expecto": {"LG-4": "exspecto", "LV-10": "exspecto", "LG-1": "exspecto"},
    "celum": {"LG-5": "caelum", "LG-7": "caelum"},
    "maxumus": {"LG-5": "magnus", "LJ-3": "magnus"},
    "UENIT (casse)": {"LG-8": "venio", "LX-3": "venio"},
    "mitarentur (faute)": {"LG-9": "Typo=Yes", "LEM-7": "Typo=Yes"},
    "lemme de deux homonymes": {"LH-1": "même LEMMA", "AMB-7": "même LEMMA"},
    "labor « travail »": {"LH-2": "labor 2", "LV-7": "labor 2", "LX-5": "labor 2"},
    "malum, sens indécidable": {"LH-4": "malum mal > malum pomme", "LH-6": "malum pomme", "LH-5": "malum pomme"},
    "nae « certes » (entrée)": {"LI-3": "4e entrée > ne 3", "LH-5": "ne 3"},
    "Venus « charme »": {"LR-7": "venus > Venus", "LH-5": "Venus"},
    "aduersum": {"LI-5": "adversus", "LI-1": "adversus"},
    "mehercule": {"LI-6": "mehercle", "VOC-3": "mehercle"},
    "uiginti quinque": {"LN-6": "deux lemmes", "NUM-3": "deux lemmes"},
    "milia": {"LN-1": "mille", "LX-2": "mille"},
    "tuli": {"LX-6": "fero", "LV-3": "fero"},
    "même forme, même emploi": {"LX-9": "même lemme"},
    "Iulia": {"LEM-3": "Iulia", "LR-2": "Iulia"},
    "Caesar": {"LR-1": "Caesar", "LX-3": "Caesar"},
    "Hludowicus": {"LR-6": "Hludowicus Doute", "LX-8": "Hludowicus Doute"},
    "sis « s'il te plaît »": {"SEG-4": "ADV sis", "MOD-2": "ADV sis"},
    "iamueterem (mots collés)": {"SEG-8": "deux tokens", "GEN-2": "deux tokens", "LG-9": "deux tokens"},
    "docte": {"LD-1": "docte", "LD-3": "docte"},
    "doctus (article et sous-lemme)": {"LD-7": "doctus", "LX-9": "doctus"},
    "bona « les biens »": {"LD-5": "bonum NOUN", "LS-6": "bonum NOUN"},
    "deum (génitif pluriel)": {"LS-1": "deus"},
    "balteum": {"LS-2": "vedette du Vocabularium", "LX-1": "vedette du Vocabularium"},
    "fili (vocatif)": {"LS-5": "filius", "LS-1": "filius"},
    "puella": {"LS-8": "puella", "LD-2": "puella"},
    "poesin": {"LS-9": "Variant=Greek", "LEM-7": "Variant=Greek"},
    "dictito": {"LV-11": "dictito", "LV-10": "dictito"},
    "uenit « est vendu »": {"LV-7": "veneo", "LV-3": "veneo", "LH-4": "veneo"},
    "arbre alternatif": {"AMB-3": "fichier compagnon", "GEN-3": "fichier compagnon"},
    "deux ambiguïtés indépendantes": {"AMB-4": "deux arbres"},
    "seconde lecture de hic, plausible": {"AMB-5": "ouverte", "LH-4": "ouverte"},
    "comptages": {"AMB-6": "référence seule"},
    "uirumque (que)": {"CO-3": "découpé", "SEG-1": "découpé", "LEM-6": "découpé"},
    "nutrit et fouet eam (tête d'eam)": {"CO-4": "nutrit", "GEN-4": "nutrit", "CO-9": "nutrit"},
    "in urbe et extra (extra)": {"CO-10": "ADV conj", "PRE-4": "ADV conj"},
    "deux-points avant le discours": {"OR-3": "un seul arbre", "EX-7": "un seul arbre"},
    "mecum (cum)": {"PRE-2": "ADP case", "LEM-6": "ADP case", "LI-3": "ADP case"},
    "thème (saillance)": {"GEN-9": "dislocated", "EX-1": "dislocated"},
    "Romam (Usus)": {"US-2": "Dir", "US-4": "Dir"},
    "mot-outil (Usus)": {"US-1": "rien"},
    "lauor (Usus)": {"US-5": "Autocaus", "US-2": "Autocaus"},
    # lecture
    "circonstant entre principale et infinitive": {"GEN-4": "verbe subordonné"},
    "argument douteux": {"GEN-5": "circonstant"},
    "sous-type douteux": {"GEN-6": "relation de base"},
    "lecture alternative (référence)": {"AMB-1": "GEN-3", "AMB-2": "GEN-3", "LH-4": "GEN-3", "CO-9": "GEN-3"},
}


def verdict_voi(v, ancienne):
    avant, _, apres = v.partition(" > ")
    v = avant if ancienne or not apres else apres
    return None if v == "-" else v


CtxVoi_N, CVOI_N = enum("CtxVoi_N", list(VOISINES))
AnVoi_N, AVOI_N = enum("AnVoi_N", ["(sans autre règle)"] + sorted({verdict_voi(v, a) for d in VOISINES.values() for v in d.values() for a in (True, False)} - {None}))


def voi_entree():
    return dict(ctx=Const("ctx_voi", CtxVoi_N))


def voi_sortie(s=""):
    return dict(analyse=Const("an_voi" + s, AnVoi_N))


def regles_voi(ancienne):
    par_regle = {}
    for c, d in VOISINES.items():
        for nom, v in d.items():
            v = verdict_voi(v, ancienne)
            if v:
                par_regle.setdefault(nom, []).append((c, v))

    def regle(nom, paires):
        return nom, lambda e, s: And([Implies(e["ctx"] == CVOI_N[c], s["analyse"] == AVOI_N[v]) for c, v in paires])
    return [regle(n, p) for n, p in par_regle.items()]


# familles du 22 décembre 2026 : nom, entrée, domaine, règles, sorties, clés non déterminées à signaler
def famille_simple(nom, entree, domaine, regles, sorte, sortie, cle):
    def f(ancienne, n):
        return famille(nom, entree, domaine, regles(ancienne), {cle: sorte}, sortie, [cle],
                       lambda v: " ".join(f"{k}={x}" for k, x in v.items()), n)
    return f


famille_mes = famille_simple("MES", mes_entree, mes_domaine, regles_mes, RMS_N, mes_sortie, "rel")
famille_rc = famille_simple("REL", rc_entree, rc_domaine, regles_rc, RRC_N, rc_sortie, "rel")
famille_reg = famille_simple("REG", reg_entree, reg_domaine, regles_reg, RG_N, reg_sortie, "chose")
famille_met = famille_simple("MET", met_entree, lambda e: BoolVal(True), regles_met, RT_N, met_sortie, "rel")
famille_qui = famille_simple("QUIN", qui_entree, lambda e: BoolVal(True), regles_qui, RQ_N, qui_sortie, "rel")
famille_gdv = famille_simple("GDV", gdv_entree, lambda e: BoolVal(True), regles_gdv, KV_N, gdv_sortie, "analyse")
famille_lia = famille_simple("LIA", lia_entree, lambda e: BoolVal(True), regles_lia, AL_N, lia_sortie, "analyse")
famille_mar = famille_simple("MAR", mar_entree, lambda e: BoolVal(True), regles_mar, AM_N, mar_sortie, "rel")
famille_voi = famille_simple("VOI", voi_entree, lambda e: BoolVal(True), regles_voi, AVOI_N, voi_sortie, "analyse")
famille_lex = famille_simple("LEX", lex_entree, lambda e: BoolVal(True), regles_lex, AX_N, lex_sortie, "analyse")
famille_jux = famille_simple("JUX", jux_entree, jux_domaine, regles_jux, RJ_N, jux_sortie, "rel")


FAMILLES = {"det-cop": "DET et COP", "ptc": "participe et formes en -nd- (PTC, ABS, GER, SUB)",
            "dat": "datif (OBQ, AG-2, IMP-5, COP-1, VOC-5)", "par": "coordonnants et particules (CO, PAR, NEG, FOC)",
            "prop": "propositions subordonnées (ACI, UT, QQ, INT-5, REL-2/5, CN, IMP-1, MOD-3, OR)",
            "acc": "accusatif (OBQ-1/7, LT, DA, OC, IMP-3, ACI, INT-10)",
            "mots": "subordonnants et mots à plusieurs emplois (quam, ut, cum, quo, ubi, quod, ne, si…)",
            "cmp": "comparaison (CMP, COR, CIR-5)",
            "pred": "prédicat secondaire, attribut, apposition (PRD, NOM-3 à 5, OC)",
            "adv": "adverbes de temps et de lieu (LT-3, PRE-4, CIR-2 à 5, CO-6, INT-1, COR-6)",
            "neg": "négation (NEG-1 à 6, NEG-10)", "ell": "ellipse (ELL, CMP-2/3, COR-2, CIR-6, NEG-7)",
            "intj": "interjections et formules (VOC-3 à 6, MOD-1 à 3, OR-4)", "num": "nombres (NUM, DET-4, PRE-4, NOM-6)",
            "ag": "agent et compléments voisins (AG, OBQ, IMP-5)",
            "usus": "couche Usus (US-3, US-6) et verifier.py",
            "fix": "expressions figées (FIX-1, FIX-2, CIR-5, FOC-3, ORD-5)",
            "punct": "rattachement de la ponctuation (EX-6)",
            "pos": "génitif de is, ille, hic auprès d'un nom (POS-1, POS-3, NOM-1)",
            "foc": "place des particules d'emphase (FOC-1, FOC-3, FOC-5)",
            "sup": "supin ou nom verbal en -um / -u (SUP-2, SUP-3, SUP-5)",
            "cat": "une catégorie par lemme (GEN-8)",
            "verif": "phrases minimales soumises à verifier.py (DET-3, INT-2, VOC-1, OR-1, OR-2)",
            "conv": "corrections de convertir.py sur des annotations presque conformes",
            "listes": "accord des listes de mots d'une fiche à l'autre, et de verifier.py avec elles",
            "or": "catégories du corpus d'or contre GEN-8, LS-6 et PAR-2",
            "mes": "étendue d'espace et de temps (LT-1/2/5, NUM-7, IMP-8, OBQ-4, CMP-6)",
            "rc": "fonction de la relative (REL-1/2, PRD-1, NOM-7, CN-3)",
            "reg": "verbes d'enseignement et de demande (DA-1/2/4, OBQ-1)",
            "met": "verbes météorologiques (IMP-6, OBQ-1)",
            "quin": "quin après une principale niée (QQ-5, IMP-1)",
            "jux": "termes juxtaposés ou coordonnés (CO-1/2/5/7/8, NOM-3, PAR-5, EX-4, VOC-2)",
            "gdv": "adjectif verbal accordé : dominant, épithète, prédicatif, argument (GER-2/4/6, FIX-3, PRD-1)",
            "lia": "relatif de liaison, quod attinet, nam et (REL-4, EX-2/7, CO-5, QQ-4, PAR-6, FOC-1)",
            "mar": "marges (VOC-4/5, SV-3, ORD-4, PRE-8, IMP-7, NOM-8, COR-9, CIR-7, NEG-8/9)",
            "voi": "règles voisines : toutes celles que les autres familles ne nomment pas",
            "lex": "mots classés par plusieurs fiches (DET, SUB-3, LEM, LP, LS, LA, LN, NP-5, SEG-1, PAR-2, GEN-3)",
            "exemples": "phrases analysées de l'or et des exercices contre les listes et les règles"}


def couverture():
    """Règles des fiches qu'aucune famille ne nomme, et règles nommées qui n'existent pas dans VOISINES. Une règle
    nommée a au moins un cas modélisé ; cela ne prouve pas que tous ses cas le sont."""
    import re
    racine = Path(__file__).resolve().parent.parent / "docs"
    fiches = set()
    for d in ("phaenomena", "lemmatisatio"):
        for f in (racine / d).glob("*.fr.md"):
            fiches |= set(re.findall(r"^    \*\*([A-Z]+-\d+)\.", f.read_text("utf-8"), re.M))
    nommees = set()
    for m in re.finditer(r"\b([A-Z]{2,4})-(\d+)((?:/\d+)*)(?: à (\d+))?", Path(__file__).read_text("utf-8")):
        a = int(m[2])
        nommees |= {f"{m[1]}-{a}"} | {f"{m[1]}-{x}" for x in m[3].split("/")[1:]}
        nommees |= {f"{m[1]}-{k}" for k in range(a, int(m[4] or a) + 1)}
    return sorted(fiches - nommees), sorted({r for d in VOISINES.values() for r in d} - fiches), len(fiches)


def main():
    ancienne = "--ancienne" in sys.argv
    n = int(sys.argv[sys.argv.index("--exemples") + 1]) if "--exemples" in sys.argv else 5
    noms = [a for a in sys.argv[1:] if a in FAMILLES] or list(FAMILLES)
    print("Norme avant les corrections du 15 et du 20 décembre 2026, lue à la lettre" if ancienne else "Norme actuelle")
    total = 0
    for f in noms:
        print(f"\n=== {FAMILLES[f]}")
        if f == "det-cop":
            total += famille_det_cop(ancienne, n)
        elif f in ("prop", "acc", "mots", "cmp", "pred", "adv", "neg", "ell", "intj", "num", "ag", "usus", "fix", "punct", "pos", "foc", "sup", "cat", "verif", "conv", "listes", "or", "exemples", "mes", "rc", "reg", "met", "quin", "jux", "gdv", "lia", "mar", "lex", "voi"):
            total += {"prop": famille_prop, "acc": famille_acc, "mots": famille_mots, "cmp": famille_cmp,
                      "pred": famille_pred, "adv": famille_adv, "neg": famille_neg, "ell": famille_ell,
                      "intj": famille_intj, "num": famille_num, "ag": famille_ag,
                      "usus": famille_usus, "fix": famille_fix, "punct": famille_punct,
                      "pos": famille_pos, "foc": famille_foc, "sup": famille_sup,
                      "cat": famille_cat, "verif": famille_verif,
                      "conv": famille_conv, "listes": famille_listes, "or": famille_or, "exemples": famille_exemples,
                      "mes": famille_mes, "rc": famille_rc, "reg": famille_reg, "met": famille_met,
                      "quin": famille_qui, "jux": famille_jux, "gdv": famille_gdv,
                      "lia": famille_lia, "mar": famille_mar, "lex": famille_lex, "voi": famille_voi}[f](ancienne, n)
        else:
            total += {"ptc": famille_ptc, "dat": famille_dat, "par": famille_par}[f](ancienne, n)
    if len(noms) == len(FAMILLES):
        absentes, inconnues, tout = couverture()
        print(f"\nCouverture : {tout - len(absentes)}/{tout} règles nommées par au moins un modèle")
        if absentes or inconnues:
            print("  sans modèle :", ", ".join(absentes) or "-", "; inconnues :", ", ".join(inconnues) or "-")
            total += len(absentes) + len(inconnues)
    print(f"\nTotal : {total}")
    return 1 if total and not ancienne else 0


if __name__ == "__main__":
    sys.exit(main())
