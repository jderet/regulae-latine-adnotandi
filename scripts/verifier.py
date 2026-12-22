#!/usr/bin/env python3
"""Vérifie qu'un fichier CoNLL-U applique la norme Regulae Latine adnotandi.

Usage : python3 scripts/verifier.py fichier.conllu [...] [--details N]

Seules les règles qu'on peut contrôler mécaniquement sont vérifiées : inventaire des relations, catégories
fermées, mots-outils sans dépendants, accords entre catégorie et relation, lemmes normalisés. Une phrase qui
passe le vérificateur n'est donc pas forcément correcte. En revanche, chaque écart signalé est une infraction
à une règle numérotée de la norme.
"""
import sys
from collections import Counter, defaultdict

RELATIONS = {
    "root", "nsubj", "nsubj:pass", "nsubj:outer", "csubj", "csubj:pass", "csubj:outer", "csubj:relcl", "csubj:reported", "obj", "obl:arg",
    "ccomp", "ccomp:relcl", "ccomp:reported", "xcomp", "xcomp:relcl", "obl", "obl:lmod", "obl:tmod",
    "obl:agent", "obl:cmp", "advcl", "advcl:cmp", "advcl:pred", "advcl:abs", "advcl:relcl", "advmod",
    "advmod:tmod", "advmod:lmod", "advmod:neg", "advmod:emph", "discourse", "vocative", "dislocated",
    "nmod", "amod", "det", "nummod", "appos", "acl", "acl:relcl", "flat", "flat:name", "flat:redup",
    "fixed", "conj", "conj:expl", "cc", "case", "mark", "cop", "cop:outer", "aux", "aux:pass", "parataxis",
    "parataxis:reporting", "orphan", "reparandum", "punct", "dep",
}
FEUILLES = {"case", "mark", "cc", "cop", "cop:outer", "aux", "aux:pass", "punct"}
# reparandum : une forme abandonnée dépend de celle qui la remplace, même d'un mot-outil (EX-9)
DEP_FEUILLES = {"fixed", "conj", "punct", "reparandum"}
DET = {"hic", "ille", "iste", "ipse", "idem", "is", "omnis", "totus", "cunctus", "solus", "alius", "alter",
       "ceterus", "reliquus", "nullus", "ullus", "uter", "uterque", "neuter", "quicumque",
       "multus", "paucus", "tantus", "talis", "quantus", "qualis", "tot", "quot", "meus", "tuus", "suus",
       "noster", "uester", "nonnullus", "plerusque", "ambo", "alteruter", "uterlibet", "uteruis",
       "uniuersus", "totidem", "aliquot", "complures", "qualiscumque", "quantuscumque", "quotcumque", "quotquot",
       "utercumque", "alteruterque", "quantuluscumque", "quantuslibet", "quantusuis", "quotuscumque", "aliquantus",
       "aliquantulus", "tantulus", "tantusdem", "quantulus", "quotus", "eiusmodi", "huiusmodi", "istiusmodi",
       "illiusmodi", "cuiusmodi", "cuicuimodi"}
PRON = {"ego", "tu", "nos", "uos", "sui", "nihil", "nonnihil"}
# DET-3 : un mot, un lemme ; PRON seul, DET avec un nom
QU = {"qui", "quis", "aliquis", "quispiam", "quidam", "quisque", "unusquisque", "quilibet", "quiuis", "ecquis",
      "numquis", "quisnam", "quisquis", "quisquam", "nemo", "nonnemo"}
LEMMES_QU = {"aliqui": "aliquis", "ecqui": "ecquis"}
# SUB-3 : pluriels substantivés des quantifiants, sous le singulier
PLURIELS_Q = {"omnes": "omnis", "omnia": "omnis", "cuncti": "cunctus", "cuncta": "cunctus", "multi": "multus",
              "pauci": "paucus", "pauca": "paucus", "ceteri": "ceterus", "reliqui": "reliquus", "nonnulli": "nonnullus",
              "plerique": "plerusque"}
LEMMES = {"se": "sui", "sibi": "sui", "sese": "sui", "ac": "atque", "nec": "neque", "e": "ex", "abs": "ab",
          "nil": "nihil"}
CONNECTEURS = {"igitur", "ergo", "itaque"}
# FOC-1 : particules exclusives et particularisantes sans autre emploi, toujours advmod:emph
EMPHASE = {"solum", "solummodo", "tantummodo", "dumtaxat", "saltem"}
# INT-3, INT-5 : particules interrogatives
Q_PART = {"ne", "num", "utrum", "an", "anne", "nonne", "numquid", "ecquid", "utrumne"}
# INT-3 : particules qui n'ont pas d'autre emploi, toujours PART
Q_SEULES = {"num", "utrum", "nonne", "numquid", "ecquid", "utrumne"}
# PAR-2, PAR-7 : connecteurs et particules d'interaction, toujours PART
PARTICULES = {"nam", "namque", "enim", "etenim", "autem", "igitur", "itaque", "ergo", "quippe", "nempe", "quidem",
              "equidem"}
# NEG-7 : dépendants possibles d'une négation promue (si non, an non ?, non ego)
# Couche facultative Usus (fiche usus) : valeur -> cas admis sans préposition (US-4)
USUS = {"Loc": {"Abl", "Loc"}, "Dir": {"Acc", "Dat"}, "Src": {"Abl"}, "Path": {"Abl"}, "ExtL": {"Acc", "Abl"},
        "Temp": {"Abl"}, "Dur": {"Acc", "Abl"}, "Intra": {"Abl"}, "Mann": {"Abl", "Acc"}, "Norm": {"Abl"},
        "Instr": {"Abl"}, "Pret": {"Abl", "Gen"}, "Quant": {"Acc", "Abl"}, "Mens": {"Abl"}, "Benef": {"Dat"},
        "Assoc": set(), "Circ": {"Abl"}, "Caus": {"Abl", "Gen"}, "Rat": {"Abl"}, "Fin": {"Dat", "Gen"},
        "Resp": {"Acc", "Abl", "Gen"}, "Symp": {"Dat"}, "Iud": {"Dat"}, "Poss": {"Gen", "Dat"},
        "Desc": {"Gen", "Abl"}, "Part": {"Gen"}, "Def": {"Gen"}, "ArgObj": {"Gen"}, "ArgSubj": {"Gen"},
        "Crim": {"Gen", "Abl"}, "Poena": {"Gen", "Abl"}, "Int": {"Acc"}, "Excl": {"Acc", "Nom"}}
USUS_VOIX = {"Decaus", "Autocaus"}
USUS_LIEU = {"Loc", "Dir", "Src", "Path", "ExtL"}
USUS_TEMPS = {"Temp", "Dur", "Intra"}
USUS_REL = {"advcl:pred", "obl", "obl:arg", "obl:lmod", "obl:tmod", "nmod", "advmod", "advmod:lmod", "advmod:tmod", "root",
            "xcomp", "conj", "appos", "orphan", "dislocated"}
NOMINAUX = {"NOUN", "PROPN", "PRON", "DET", "ADJ", "NUM"}


# US-6 : valeurs que la forme suffit à fixer. scripts/usus.py les remplit, et le vérificateur contrôle qu'une valeur
# notée ne les contredit pas.
USUS_PREP_LIEU = {("in", "Acc"): "Dir", ("sub", "Acc"): "Dir", ("in", "Abl"): "Loc", ("sub", "Abl"): "Loc",
                  ("apud", None): "Loc", ("ab", None): "Src", ("ex", None): "Src", ("de", None): "Src",
                  ("uersus", None): "Dir"}
USUS_POSITION = {"frons", "tergum", "latus", "dexter", "dextera", "sinister", "sinistra", "pars", "regio"}
USUS_PREP_TEMPS = {("per", "Acc"): "Dur", ("intra", "Acc"): "Intra", ("ante", "Acc"): "Temp",
                   ("post", "Acc"): "Temp"}
USUS_ADV = {**dict.fromkeys(("huc", "illuc", "istuc", "intro", "foras", "quo", "aliquo", "quoquo", "eo",
                             "eodem"), "Dir"),
            **dict.fromkeys(("hinc", "illinc", "istinc", "inde", "unde", "aliunde", "alicunde", "undique",
                             "utrimque", "indidem"), "Src"),
            **dict.fromkeys(("ibi", "hic", "illic", "istic", "ubi", "ubique", "alibi", "ibidem", "intus", "foris",
                             "usquam", "nusquam"), "Loc"),
            **dict.fromkeys(("qua", "hac", "illac", "istac"), "Path")}
USUS_PART = {"nemo", "quis", "quisque", "aliquis", "quisquam", "quidam", "nihil", "uter", "uterque", "neuter",
             "alter", "alteruter", "unus", "nullus", "ullus", "pars", "satis", "nimis", "parum", "plus", "multum",
             "minus", "tantum", "quantum", "multus", "paucus", "plerusque", "plerique", "primus", "mille"}
USUS_PRET = {"magnus", "paruus", "tantus", "quantus", "multus", "plurimus", "nihilum", "nihil", "floccus", "pilus",
             "as", "hilum", "naucum", "teruncius"}
USUS_MENS = {"multus", "paulus", "tantus", "quantus", "aliquantus", "nihilum", "nihil"}
USUS_MENS_ADV = {"multo", "paulo", "tanto", "quanto", "aliquanto", "nihilo"}
# CMP-6 : ablatif de mesure, forme : (lemme, catégorie)
MESURE = {"multo": ("multus", "DET"), "tanto": ("tantus", "DET"), "quanto": ("quantus", "DET"),
          "paulo": ("paulus", "ADJ"), "aliquanto": ("aliquantus", "DET"), "nimio": ("nimius", "ADJ"),
          "nihilo": ("nihilum", "NOUN")}
ACHAT = {"emo", "uendo", "ueneo", "loco", "conduco"}      # OBQ-5 : le prix y est un satellite
USUS_EMOTION = {"misereor", "miseret", "miseresco", "piget", "pudet", "paenitet", "taedet"}
USUS_JUDICIAIRE = {"accuso", "arguo", "insimulo", "damno", "condemno", "absoluo", "postulo", "coarguo", "conuinco",
                   "multo"}


def usus_deduit(m, par, enfants):
    """Valeur Usus imposée par la forme (US-6), ou None si la forme ne suffit pas."""
    r, up, f, lem = m["rel"], m["upos"], m["feats"], u_i(m["lemme"]).lower()
    cas = f.get("Case")
    preps = [u_i(e["lemme"]).lower() for e in enfants[m["id"]] if e["rel"] == "case"]
    h = par.get(m["tete"])
    hl = u_i(h["lemme"]).lower() if h else ""
    if up == "ADV":
        if r == "advmod:lmod":
            return USUS_ADV.get(lem)
        if r == "advmod" and lem in USUS_MENS_ADV and h and h["feats"].get("Degree") == "Cmp":
            return "Mens"
        return None
    if up not in NOMINAUX or not cas:
        return None
    if r == "obl:lmod":
        if len(preps) == 1:
            v = USUS_PREP_LIEU.get((preps[0], cas)) or USUS_PREP_LIEU.get((preps[0], None))
            if v == "Src" and lem in USUS_POSITION:
                return None
            return v
        if not preps:
            if cas == "Loc":
                return "Loc"
            if cas == "Acc" and (up == "PROPN" or lem in ("domus", "rus")):
                return "Dir"
            if cas == "Abl" and lem in ("domus", "rus"):
                return "Src"
        return None
    if r == "obl:tmod":
        if len(preps) == 1:
            return USUS_PREP_TEMPS.get((preps[0], cas))
        return "Dur" if not preps and cas == "Acc" else None
    if preps:
        if h and hl in USUS_JUDICIAIRE and preps == ["de"] and cas == "Abl" and r in ("obl", "obl:arg"):
            return "Crim"
        return None
    if cas == "Gen":
        if h and ((r == "nmod" and (hl in USUS_PART or h["upos"] == "NUM"))
                  or (r in ("nmod", "obl") and h["feats"].get("Degree") == "Sup" and f.get("Number") == "Plur")):
            return "Part"       # le génitif d'un superlatif est obl de l'adjectif (NOM-2)
        if lem in USUS_PRET and up in ("ADJ", "DET", "NOUN", "PRON") and (
                (r in ("obl", "obl:arg") and h and h["upos"] in ("VERB", "AUX"))
                or any(e["rel"] == "cop" for e in enfants[m["id"]])):     # attribut tête, toute relation
            return "Pret"
        if r in ("obl", "obl:arg") and h:
            if lem == "animus" and h["upos"] in ("ADJ", "VERB"):
                return "Resp"
            if hl in USUS_EMOTION:
                return "Caus"
            if hl in USUS_JUDICIAIRE and h["upos"] == "VERB":
                return "Poena" if lem == "caput" else "Crim"
        return None
    if cas == "Abl" and r in ("obl", "obl:arg", "nmod") and h:
        if lem in USUS_MENS and (h["feats"].get("Degree") == "Cmp" or hl in ("ante", "post")):
            return "Mens"
        if h["upos"] == "ADV" and hl in ("ante", "post"):
            return "Mens"
        if hl in USUS_JUDICIAIRE and h["upos"] == "VERB" and lem == "caput":
            return "Poena"
    return None


def misc_dico(m):
    v = m.get("misc", "_")
    if isinstance(v, dict):
        return v
    return dict(x.split("=", 1) if "=" in x else (x, "") for x in v.split("|")) if v and v != "_" else {}


def verifier_usus(m, par, enfants, E):
    """US-1 à US-6 : la clé Usus de MISC, si elle est présente."""
    u = misc_dico(m).get("Usus")
    if u is None:
        return
    d = usus_deduit(m, par, enfants)
    if d is not None and d != u:
        E.append(("US-6", m["id"], f"Usus={u} au lieu de {d}"))
    r, up, f = m["rel"], m["upos"], m["feats"]
    if u in USUS_VOIX:
        if up not in ("VERB", "AUX") or f.get("Voice") != "Pass":
            E.append(("US-5", m["id"], f"Usus={u} sur un mot qui n'est pas un verbe passif"))
        return
    if u not in USUS:
        E.append(("US-2", m["id"], f"Usus={u} hors liste"))
        return
    attribut = any(e["rel"] == "cop" for e in enfants[m["id"]])   # US-3 : attribut tête, quelle que soit sa relation
    if up not in NOMINAUX | {"ADV", "VERB"} or (r not in USUS_REL and not (r == "obj" and u == "Int")
                                                 and not attribut):
        E.append(("US-3", m["id"], f"Usus={u} sur un {up} {r}"))
        return
    if (u in USUS_LIEU and r.endswith(":tmod")) or (u in USUS_TEMPS and r.endswith(":lmod")):
        E.append(("US-4", m["id"], f"Usus={u} sur un {r}"))
    elif up in NOMINAUX and "Case" in f and not any(e["rel"] == "case" for e in enfants[m["id"]]) \
            and f["Case"] not in USUS[u]:
        E.append(("US-4", m["id"], f"Usus={u} avec Case={f['Case']} sans préposition"))


RESTES_NEG = {"mark", "cc", "orphan", "discourse", "punct"}
# CMP-1 : introducteurs d'un second terme de comparaison, case devant un seul terme, mark devant une proposition
COMPARATIFS = {"quam", "atque", "et"}
# GEN-11 : relation d'une proposition qui occupe la place d'un groupe nominal
PROPOSITION = {"nsubj": "csubj", "nsubj:pass": "csubj:pass", "obj": "ccomp", "obl:arg": "ccomp", "obl": "advcl",
               "obl:tmod": "advcl", "nmod": "acl"}


def propositionnel(m, enfants):
    """GEN-11 : le mot est-il à coup sûr la tête d'une proposition ? Verbe à l'infinitif, au gérondif ou à l'adjectif
    verbal, verbe d'une relative, ou verbe qui a son propre sujet (participe dominant)."""
    return m["upos"] == "VERB" and (
        m["feats"].get("VerbForm") in ("Inf", "Ger", "Gdv") or m["rel"].endswith(":relcl")
        or any(e["rel"].split(":")[0] in ("nsubj", "csubj") for e in enfants[m["id"]]))


def sujet_propre(m, enfants):
    return any(e["rel"].split(":")[0] in ("nsubj", "csubj") for e in enfants[m["id"]])


def u_i(s):
    return s.lower().replace("v", "u").replace("j", "i")


def phrases(chemin):
    meta, mots = {}, []
    for l in open(chemin, encoding="utf-8"):
        l = l.rstrip("\n")
        if not l:
            if mots:
                yield meta, mots
            meta, mots = {}, []
        elif l.startswith("#"):
            if " = " in l:
                k, v = l[2:].split(" = ", 1)
                meta[k.strip()] = v
        else:
            c = l.split("\t")
            if "-" in c[0] or "." in c[0]:
                continue
            feats = dict(x.split("=", 1) for x in c[5].split("|")) if c[5] != "_" else {}
            mots.append({"id": int(c[0]), "forme": c[1], "lemme": c[2], "upos": c[3], "feats": feats,
                         "tete": int(c[6]), "rel": c[7], "misc": c[9] if len(c) > 9 else "_"})
    if mots:
        yield meta, mots


def mesure(m, h):
    """CMP-6 : multo, paulo, tanto… auprès d'un comparatif, de malo et praesto, ou de ante et post adverbes."""
    return bool(h) and u_i(m["forme"]) in MESURE and m["rel"].split(":")[0] in ("obl", "advmod") \
        and (h["feats"].get("Degree") == "Cmp" or u_i(h["lemme"]) in ("malo", "praesto") and h["upos"] == "VERB" or (u_i(h["lemme"]) in ("ante", "post") and h["upos"] == "ADV"))


def verifier(mots):
    """Renvoie la liste (règle, id du mot, message) des écarts de la phrase."""
    E = []
    par = {m["id"]: m for m in mots}
    enfants = defaultdict(list)
    for m in mots:
        enfants[m["tete"]].append(m)
    racines = [m for m in mots if m["tete"] == 0]
    if len(racines) != 1 or racines[0]["rel"] != "root":
        E.append(("EX-7", racines[0]["id"] if racines else 0, f"{len(racines)} racine(s)"))
    for m in mots:
        r, up, lem = m["rel"], m["upos"], u_i(m["lemme"])
        forme = u_i(m["forme"])
        h = par.get(m["tete"])
        if r not in RELATIONS:
            regle = {"iobj": "OBQ-2", "expl": "IMP-6"}.get(r.split(":")[0], "inventaire")
            E.append((regle, m["id"], f"relation {r} hors norme"))
        if r in FEUILLES:
            for e in enfants[m["id"]]:
                if e["rel"] not in DEP_FEUILLES:
                    E.append(("mots-outils", e["id"], f"dépend d'un {r} en {e['rel']}"))
        if mesure(m, h) and (up == "ADV" or r not in ("obl", "conj")):
            E.append(("CMP-6", m["id"], f"mesure {forme} {up} {r}"))
        sans_prep = not any(e["rel"] == "case" for e in enfants[m["id"]])
        if r == "obl:arg" and h and u_i(h["lemme"]) in ACHAT and m["feats"].get("Case") in ("Abl", "Gen") and sans_prep:
            E.append(("OBQ-5", m["id"], f"prix {r} de {h['lemme']}"))
        if r == "obl:lmod" and h and u_i(h["lemme"]) == "peto" and m["feats"].get("Case", "Acc") == "Acc" and sans_prep:
            E.append(("LT-7", m["id"], f"{forme} {r} de peto"))
        if (up == "PUNCT") != (r == "punct"):
            E.append(("EX-6", m["id"], f"{up} {r}"))
        if r == "dep" and up != "X":
            E.append(("EX-8", m["id"], "dep sur un mot non endommagé"))
        if r in ("cop", "cop:outer") and lem != "sum":
            E.append(("COP-4", m["id"], f"copule {lem}"))
        if lem == "sum" and up != "AUX":
            E.append(("COP-1", m["id"], f"sum {up}"))
        if up == "AUX" and lem != "sum":
            E.append(("COP-4", m["id"], f"AUX {lem}"))
        if r.startswith("aux") and lem != "sum":
            E.append(("COP-3", m["id"], f"{r} {lem}"))
        if r == "amod" and up == "VERB":
            E.append(("PTC-1", m["id"], "participe amod"))
        if lem in DET and up != "DET" and r != "fixed" and not (lem == "hic" and up == "ADV") \
                and not (lem == "uter" and up == "NOUN"):   # uter, utris « outre »
            E.append(("DET-1", m["id"], f"{lem} {up}"))
        if lem in PRON and up != "PRON" and r != "fixed":
            E.append(("DET-2", m["id"], f"{lem} {up}"))
        if lem in PLURIELS_Q:
            E.append(("SUB-3", m["id"], f"lemme {lem} ⇒ {PLURIELS_Q[lem]}"))
        if lem in LEMMES_QU:
            E.append(("DET-3", m["id"], f"lemme {lem} ⇒ {LEMMES_QU[lem]}"))
        # FIX-1 : en tête d'une expression figée (quam ob rem), il garde sa catégorie et prend la relation de l'ensemble
        if lem in QU and up == "DET" and r != "det" and r != "fixed" \
                and not any(e["rel"] == "fixed" for e in enfants[m["id"]]):
            E.append(("DET-3", m["id"], f"{lem} DET sans nom ({r})"))
        if lem == "qui" and m["upos"] in ("PRON", "DET") and m["feats"].get("PronType") in ("Int", "Ind"):
            E.append(("DET-3", m["id"], "qui interrogatif ou indéfini ⇒ quis"))   # qui « comment » ADV garde qui
        if r == "det" and up != "DET" and not (lem == "nescio" and any(e["rel"] == "fixed" for e in enfants[m["id"]])):
            E.append(("DET-3" if lem in QU else "DET-5", m["id"], f"{lem} det {up}"))
        # NUM-5 : le chiffre romain a la catégorie du mot qu'on lirait
        if m["feats"].get("NumForm") == "Roman" and (m["feats"].get("NumType") == "Ord") != (up == "ADJ"):
            E.append(("NUM-5", m["id"], f"chiffre romain {m['feats'].get('NumType')} {up}"))
        if r == "nummod" and up != "NUM":
            E.append(("NUM-1", m["id"], f"nummod {up}"))
        if r == "flat:name" and (up != "PROPN" or (h and h["upos"] != "PROPN")):
            E.append(("NP-1", m["id"], "flat:name hors PROPN"))
        if forme in ("que", "ue") and lem in ("que", "ue") and r not in ("cc", "fixed"):
            E.append(("CO-2", m["id"], f"{forme} {r}"))
        if lem in CONNECTEURS and r == "cc":
            E.append(("PAR-2", m["id"], f"{lem} cc"))
        elif lem in PARTICULES and up != "PART" and not (lem == "ergo" and up == "ADP" and r == "case"):
            E.append(("PAR-2", m["id"], f"{lem} {up}"))
        elif lem in PARTICULES and r.startswith("advmod"):
            E.append(("PAR-2", m["id"], f"{lem} {r}"))
        if forme.lower() == "nae" and up not in ("PART", "X"):            # nae « certes », comme equidem
            E.append(("PAR-2", m["id"], f"nae {up}"))
        if lem == "uero" and (up, r) not in (("PART", "discourse"), ("ADV", "advmod"), ("ADV", "root")) and r != "fixed":
            E.append(("PAR-2", m["id"], f"uero {up} {r}"))
        if lem == "ceterum" and (up != "CCONJ" or r != "cc") and r not in ("fixed", "conj"):
            E.append(("PAR-1", m["id"], f"ceterum {up} {r}"))
        if lem == "o" and up != "INTJ" and forme.lower() in ("o", "oh"):
            E.append(("VOC-3", m["id"], f"o {up} {r}"))
        if lem in EMPHASE and up == "ADV" and r in ("advmod", "discourse"):
            E.append(("FOC-1", m["id"], f"{lem} {r}"))
        # VOC-1 : l'apostrophe dépend du prédicat principal, jamais d'un prédicat subordonné
        # (le discours direct, ccomp:reported ou csubj:reported, garde son apostrophe : VOC-1, OR-2)
        if r == "vocative" and h and h["rel"].split(":")[0] in ("advcl", "acl", "csubj") \
                and not h["rel"].endswith(":reported"):
            E.append(("VOC-1", m["id"], f"vocative d'un {h['rel']}"))
        # INT-5 : particule interrogative en tête d'une question indirecte (ccomp, csubj) : mark
        # (le discours direct, ccomp:reported ou csubj:reported, reste une question directe : INT-2, OR-1)
        if lem in Q_SEULES and up != "PART":
            E.append(("INT-3", m["id"], f"{lem} {up} (attendu PART)"))
        if lem in Q_PART and up == "PART" and r == "discourse" and h and h["rel"].split(":")[0] in ("ccomp", "csubj") \
                and not h["rel"].endswith(":reported"):
            E.append(("INT-5", m["id"], f"{lem} discourse dans une question indirecte"))
        if lem == "an" and (r == "cc") != (up == "CCONJ"):
            E.append(("INT-4", m["id"], f"an {up} {r}"))
        # NEG-7 : la négation seule promue (si non, an non) prend la relation de la proposition absente ; avec un
        # autre reste (non ego), ce reste est promu selon ELL-1 et la négation en dépend en orphan
        promue = enfants[m["id"]] and all(e["rel"].split(":")[0] in RESTES_NEG for e in enfants[m["id"]])
        if lem in ("non", "haud") and (up != "PART" or (r not in ("advmod:neg", "fixed", "conj", "orphan") and not promue)):
            E.append(("NEG-1", m["id"], f"{lem} {up} {r}"))
        if forme in LEMMES and lem != LEMMES[forme] and not (forme == "e" and up != "ADP"):
            E.append(("LEM-5", m["id"], f"{forme} lemmatisé {lem}"))
        if up == "ADP" and r not in ("case", "mark", "fixed", "conj", "reparandum"):
            E.append(("PRE-1", m["id"], f"ADP {r}"))
        # PRE-7, GER-3 : la préposition qui introduit une proposition est mark
        if up == "ADP" and r == "case" and h and propositionnel(h, enfants):
            E.append(("GER-3" if h["feats"].get("VerbForm") in ("Ger", "Gdv") else "PRE-7", m["id"],
                      "préposition case d'une proposition"))
        # CMP-1 : quam, atque : case d'un seul terme (obl:cmp), mark d'une proposition (advcl:cmp)
        second = h and h["rel"] == "obl:cmp" and lem in COMPARATIFS and up == "SCONJ"
        if second and r == "mark":
            E.append(("CMP-1", m["id"], f"{lem} mark d'un seul terme"))
        if up == "SCONJ" and r not in ("mark", "fixed", "conj", "reparandum") and not (second and r == "case"):
            E.append(("CMP-1" if r == "case" and lem in COMPARATIFS else "CIR-1", m["id"], f"SCONJ {r}"))
        # NEG-5 : nec « pas même », sans conjoint, est PART advmod:neg ; coordonnant, il est CCONJ
        if lem in ("neque", "neue") and r != "fixed" and (up == "PART" or r.startswith("advmod")) \
                and (up, r) != ("PART", "advmod:neg"):
            E.append(("NEG-5", m["id"], f"{lem} {up} {r}"))
        elif up == "CCONJ" and r not in ("cc", "fixed", "conj", "reparandum"):
            E.append(("FOC-2" if r.startswith("advmod") else "CO-2", m["id"], f"{lem} CCONJ {r}"))
        if r == "case" and up not in ("ADP", "SCONJ"):
            E.append(("PRE-1", m["id"], f"case {up}"))
        # GEN-11 : une proposition n'a pas de relation nominale, et xcomp n'a pas de sujet propre
        if sujet_propre(m, enfants) and (r == "xcomp" or r in PROPOSITION):
            E.append(("GEN-11", m["id"], f"{r} avec un sujet propre"))
        # NOM-7 : appos ne relie que deux groupes nominaux (une relative autonome vaut un nom : quem misisti, Christum)
        if r == "appos" and h and h["upos"] in ("VERB", "AUX") and h["feats"].get("VerbForm") != "Part" \
                and (not h["rel"].endswith(":relcl") or h["rel"] == "acl:relcl"):
            E.append(("NOM-7", m["id"], "appos d'un prédicat"))
        # COP-2 : le sum du niveau supérieur est cop:outer
        if r == "cop" and any(e is not m and e["rel"] == "cop" for e in enfants[m["tete"]]) \
                and m["id"] == min(e["id"] for e in enfants[m["tete"]] if e["rel"] == "cop"):
            E.append(("COP-2", m["id"], "deux cop pour un prédicat"))
        if r == "obl:agent":
            prep = [e for e in enfants[m["id"]] if e["rel"] == "case"]
            if not prep and m["feats"].get("Case") != "Dat":
                E.append(("AG-3", m["id"], "obl:agent sans a/ab ni datif"))
            elif any(u_i(e["lemme"]) == "per" for e in prep):
                E.append(("AG-5", m["id"], "obl:agent en per"))
        if r == "fixed" and h and abs(m["id"] - h["id"]) > 1 and forme not in ("cumque", "libet", "uis"):
            entre = range(min(m["id"], h["id"]) + 1, max(m["id"], h["id"]))
            if any(par[i]["rel"] != "fixed" or par[i]["tete"] != h["id"] for i in entre if i in par):
                E.append(("FIX-1", m["id"], "fixed non contigu"))
    for m in mots:
        verifier_usus(m, par, enfants, E)
    return E


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    n = int(sys.argv[sys.argv.index("--details") + 1]) if "--details" in sys.argv else 0
    if n:
        args = args[:-1] if args and args[-1] == str(n) else args
    total, mots_total, phr = Counter(), 0, 0
    exemples = defaultdict(list)
    for chemin in args:
        for meta, mots in phrases(chemin):
            phr += 1
            mots_total += len(mots)
            for regle, i, msg in verifier(mots):
                total[regle] += 1
                if len(exemples[regle]) < n:
                    exemples[regle].append(f"{meta.get('sent_id', '?')} #{i} : {msg}")
    print(f"{phr} phrases, {mots_total} mots, {sum(total.values())} écarts")
    for regle, k in total.most_common():
        print(f"{regle}\t{k}")
        for e in exemples[regle]:
            print(f"\t{e}")


if __name__ == "__main__":
    main()
