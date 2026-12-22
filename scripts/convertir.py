#!/usr/bin/env python3
"""Applique à un fichier CoNLL-U les corrections mécaniques qu'exige la norme.

Usage : python3 scripts/convertir.py entree.conllu > sortie.conllu

Seules les corrections sûres sont faites : celles qui ne dépendent que du lemme, de la catégorie, de la
relation et de la tête, sans interprétation. Chaque mot modifié reçoit dans MISC la liste des règles appliquées
(`Regula=DET-1,LEM-5`). Les écarts qui demandent une relecture (copule autre que *sum*, `dep`, `nummod` sur un
mot non numéral…) restent en place, et le vérificateur continue de les signaler.
"""
import sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from verifier import RELATIONS, DET, PRON, LEMMES, CONNECTEURS, PARTICULES, PLURIELS_Q, QU, Q_PART, Q_SEULES, EMPHASE, MESURE, ACHAT, COMPARATIFS, PROPOSITION, mesure, propositionnel, sujet_propre, u_i  # noqa: E402

SOUS_TYPES = {"expl": None}
# PRE-4 : mots tantôt préposition, tantôt adverbe ; en case, ils régissent le nom : ADP
PREP_ADV = {"ante", "post", "contra", "circa", "circum", "prope", "iuxta", "supra", "infra", "intra", "extra", "ultra",
            "citra", "coram", "pone", "subter", "super", "propter", "praeter", "secundum", "usque", "clam", "palam",
            "aduersus", "aduersum", "circiter", "subtus", "simul", "procul", "foras", "foris"}
# LA-3 : neutres et ablatifs figés pris comme adverbes, sous l'entrée d'adverbe (DA-9, LD-9 pour multum)
ADV_FIGES = {"multum", "tantum", "quantum"}


def corriger(mots):
    par = {m["id"]: m for m in mots}
    enfants = defaultdict(list)
    for m in mots:
        enfants[m["tete"]].append(m)
    for m in mots:
        regles = []
        lem, forme, r = u_i(m["lemme"]), u_i(m["forme"]), m["rel"]
        h = par.get(m["tete"])

        def fixer(champ, val, regle):
            if m[champ] != val:
                m[champ] = val
                regles.append(regle)

        if forme in LEMMES and not (forme == "e" and m["upos"] != "ADP") and lem != LEMMES[forme]:
            fixer("lemme", LEMMES[forme], "LEM-5")
            lem = LEMMES[forme]
        if lem in PLURIELS_Q:
            fixer("lemme", PLURIELS_Q[lem], "SUB-3")
            fixer("upos", "DET", "SUB-3")
            lem = PLURIELS_Q[lem]
        if lem == "sum":
            fixer("upos", "AUX", "COP-1")
        elif m["upos"] == "AUX":
            fixer("upos", "VERB", "COP-4")
        if mesure(m, h) and (m["upos"] == "ADV" or r not in ("obl", "conj")):     # CMP-6 : ablatif de mesure
            fixer("lemme", MESURE[forme][0], "CMP-6")
            fixer("upos", MESURE[forme][1], "CMP-6")
            fixer("rel", "obl", "CMP-6")
            lem, r = u_i(m["lemme"]), "obl"
        if not any(e["rel"] == "case" for e in enfants[m["id"]]) and h:
            if r == "obl:arg" and u_i(h["lemme"]) in ACHAT and m["feats"].get("Case") in ("Abl", "Gen"):
                fixer("rel", "obl", "OBQ-5")
            if r == "obl:lmod" and u_i(h["lemme"]) == "peto" and m["feats"].get("Case", "Acc") == "Acc":
                fixer("rel", "obj", "LT-7")
        if r != "fixed":
            if lem in DET and m["upos"] == "ADV" and lem != "hic":
                if forme in ADV_FIGES:                  # multum ADV sous multus : le lemme est l'adverbe (LA-3)
                    fixer("lemme", forme, "LA-3")
                    lem = forme
            elif lem in DET and not (lem == "hic" and m["upos"] == "ADV") and not (lem == "uter" and m["upos"] == "NOUN"):
                fixer("upos", "DET", "DET-1")
            elif lem in PRON:
                fixer("upos", "PRON", "DET-2")
            elif lem == "qui" and r == "det":
                fixer("upos", "DET", "DET-3")
        if lem in ("non", "haud"):
            fixer("upos", "PART", "NEG-1")
            if r.startswith("advmod") or r == "discourse":
                fixer("rel", "advmod:neg", "NEG-1")
        if m["upos"] == "CCONJ" and r.startswith("advmod"):
            if lem in ("et", "uel"):                    # FOC-2 : « aussi, même »
                fixer("upos", "ADV", "FOC-2")
                fixer("rel", "advmod:emph", "FOC-2")
            elif lem in ("neque", "neue"):              # NEG-5 : nec « pas même »
                fixer("upos", "PART", "NEG-5")
                fixer("rel", "advmod:neg", "NEG-5")
            elif lem == "tum":                          # LT-3 : adverbe de temps (GEN-8)
                fixer("upos", "ADV", "LT-3")
                fixer("rel", "advmod:tmod", "LT-3")
        if m["upos"] == "CCONJ" and r == "case" and lem in COMPARATIFS and h and h["rel"] == "obl:cmp":
            fixer("upos", "SCONJ", "GEN-8")
        if m["upos"] == "CCONJ" and r == "mark" and lem not in CONNECTEURS:
            # GEN-8 : subordonnants dans cet emploi (CMP-1, CIR-2), quand leur tête est une subordonnée ou un second
            # terme de comparaison ; sinon coordonnants mal rattachés (ac entre deux conjoints)
            if lem in ("atque", "cum", "quam", "ut") and h and (
                    h["rel"].split(":")[0] in ("advcl", "ccomp", "csubj", "acl") or h["rel"].endswith(":cmp")):
                fixer("upos", "SCONJ", "GEN-8")
            else:
                fixer("rel", "cc", "CO-2")
        if lem in CONNECTEURS and r == "cc":
            fixer("upos", "PART", "PAR-2")
            fixer("rel", "discourse", "PAR-2")
        if lem in PARTICULES and m["upos"] == "PART" and m["rel"].startswith("advmod"):
            fixer("rel", "discourse", "PAR-2")
        if lem in PARTICULES and m["upos"] != "PART" and not (lem == "ergo" and m["rel"] in ("case", "fixed")):
            fixer("upos", "PART", "PAR-2")
            if m["rel"].startswith("advmod") or m["rel"] in ("cc", "mark"):
                fixer("rel", "discourse", "PAR-2")
        if lem == "uero" and m["upos"] == "ADV" and m["rel"] == "discourse":
            # PAR-2 : après un coordonnant ou un connecteur de la même proposition, adverbe ; sinon connecteur
            avant = [e for e in enfants[m["tete"]] if e["id"] < m["id"] and e is not m]
            if any(e["upos"] == "CCONJ" or u_i(e["lemme"]) in PARTICULES for e in avant):
                fixer("rel", "advmod", "PAR-2")
            else:
                fixer("upos", "PART", "PAR-2")
        if lem in QU and m["upos"] == "DET" and m["rel"] not in ("det", "fixed", "conj", "reparandum") \
                and not any(e["rel"] == "fixed" for e in enfants[m["id"]]):     # FIX-1 : quam ob rem garde DET
            fixer("upos", "PRON", "DET-3")
        if lem == "ceterum" and m["rel"] in ("advmod", "discourse", "cc"):
            fixer("upos", "CCONJ", "PAR-1")
            fixer("rel", "cc", "PAR-1")
        if lem == "o" and m["upos"] in ("PART", "ADV") and m["forme"].lower() in ("o", "oh"):
            fixer("upos", "INTJ", "VOC-3")
            if m["rel"].startswith("advmod"):
                fixer("rel", "discourse", "VOC-3")
        if lem in EMPHASE and m["upos"] == "ADV" and m["rel"] in ("advmod", "discourse"):
            fixer("rel", "advmod:emph", "FOC-1")
        if lem in Q_SEULES and m["upos"] == "ADV":
            fixer("upos", "PART", "INT-3")
        if lem in Q_PART and m["upos"] == "PART" and m["rel"] == "discourse" and h \
                and h["rel"].split(":")[0] in ("ccomp", "csubj") and not h["rel"].endswith(":reported"):
            fixer("rel", "mark", "INT-5")
        if lem == "an" and m["rel"] == "cc":
            fixer("upos", "CCONJ", "INT-4")
        if m["rel"] == "case" and m["upos"] == "ADP" and h and propositionnel(h, enfants):
            fixer("rel", "mark", "GER-3" if h["feats"].get("VerbForm") in ("Ger", "Gdv") else "PRE-7")
        if m["rel"] == "mark" and m["upos"] == "SCONJ" and lem in COMPARATIFS and h and h["rel"] == "obl:cmp":
            fixer("rel", "case", "CMP-1")
        if m["upos"] == "NUM" and m["feats"].get("NumForm") == "Roman" and m["feats"].get("NumType") == "Ord":
            fixer("upos", "ADJ", "NUM-5")
        if lem == "aliqui":
            fixer("lemme", "aliquis", "DET-3")
            lem = "aliquis"
        if lem == "qui" and m["upos"] in ("PRON", "DET") and m["feats"].get("PronType") in ("Int", "Ind"):
            fixer("lemme", "quis", "DET-3")
            lem = "quis"
        if m["upos"] == "PRON" and m["rel"] == "det" and lem in ("qui", "quis", "aliquis", "quispiam"):
            fixer("upos", "DET", "DET-3")
        if m["rel"] == "det" and m["upos"] == "ADV" and lem == "iam":
            fixer("rel", "advmod:tmod", "LT-3")
        if m["rel"] == "case" and m["upos"] == "ADV":
            if lem in PREP_ADV and not any(e["rel"] == "case" and e is not m for e in enfants[m["tete"]]):
                fixer("upos", "ADP", "PRE-5" if lem == "usque" else "PRE-4")
            else:
                fixer("rel", "advmod", "PRE-5" if lem == "usque" else "FIX-3")
        if m["rel"] == "iobj":
            fixer("rel", "obl:arg", "OBQ-2")
        if m["rel"] == "amod" and m["upos"] == "VERB" and m["feats"].get("VerbForm") != "Gdv":
            fixer("rel", "acl", "PTC-1")        # l'adjectif verbal est tête de son groupe (GER-2) : à reprendre
        if m["rel"] == "obl:agent" and m["feats"].get("Case") != "Dat" \
                and not any(e["rel"] == "case" for e in enfants[m["id"]]):
            fixer("rel", "obl", "AG-3")
        if m["rel"] == "obl:agent" and any(e["rel"] == "case" and u_i(e["lemme"]) == "per" for e in enfants[m["id"]]):
            fixer("rel", "obl", "AG-5")
        if m["upos"] == "PUNCT" and m["rel"] != "punct" and not enfants[m["id"]]:
            fixer("rel", "punct", "EX-6")
        if m["rel"] not in RELATIONS and m["rel"].split(":")[0] in RELATIONS:
            fixer("rel", m["rel"].split(":")[0], "inventaire")
        if regles:
            m["regles"] = regles
    # GEN-11 : une proposition qui a son propre sujet prend une relation de proposition
    for m in mots:
        if sujet_propre(m, enfants) and m["upos"] == "VERB" and (m["rel"] == "xcomp" or m["rel"] in PROPOSITION):
            m["rel"] = PROPOSITION.get(m["rel"], "ccomp")
            m.setdefault("regles", []).append("GEN-11")
    # VOC-1 : apostrophe rattachée à un prédicat subordonné -> prédicat principal
    for m in mots:
        h = par.get(m["tete"])
        if m["rel"] == "vocative" and h and h["rel"].split(":")[0] in ("advcl", "acl", "csubj") \
                and not h["rel"].endswith(":reported"):
            while h and h["rel"].split(":")[0] in ("advcl", "acl", "csubj") and not h["rel"].endswith(":reported"):
                h = par.get(h["tete"])
            if h:
                m["tete"] = h["id"]
                m.setdefault("regles", []).append("VOC-1")
    # NOM-5 : pronom personnel rattaché en det à un nom (ego Lupus) -> le nom est appos du pronom
    for m in mots:
        h = par.get(m["tete"])
        if m["rel"] == "det" and m["upos"] == "PRON" and u_i(m["lemme"]) in ("ego", "tu", "nos", "uos") \
                and h and h["upos"] in ("NOUN", "PROPN"):
            m["tete"], m["rel"] = h["tete"], h["rel"]
            h["tete"], h["rel"] = m["id"], "appos"
            for e in enfants[h["id"]]:
                if e is not m and e["rel"] in ("cc", "case", "mark"):
                    e["tete"] = m["id"]
            m.setdefault("regles", []).append("NOM-5")
            h.setdefault("regles", []).append("NOM-5")
    # GER-2 : adjectif verbal accordé (amod) -> tête de son groupe, le nom nsubj:pass. Deux cas seulement, où la
    # relation du groupe est sûre (GER-4) : préposition ad, in, de, ob (advcl, la préposition mark, GER-3) ; génitif
    # sous causa ou gratia (acl). Ailleurs (objet d'un verbe, GER-4) le vérificateur signale et l'annotateur reprend.
    for g in mots:
        n = par.get(g["tete"])
        if not (g["rel"] == "amod" and g["upos"] == "VERB" and g["feats"].get("VerbForm") == "Gdv"
                and n and n["upos"] in ("NOUN", "PROPN", "PRON")):
            continue
        prep = [e for e in enfants[n["id"]] if e["rel"] == "case" and u_i(e["lemme"]) in ("ad", "in", "de", "ob")]
        h = par.get(n["tete"])
        if prep and n["rel"].split(":")[0] in ("obl", "advcl"):
            g["tete"], g["rel"] = n["tete"], "advcl"
            prep[0]["tete"], prep[0]["rel"] = g["id"], "mark"
            prep[0].setdefault("regles", []).append("GER-3")
        elif h and u_i(h["lemme"]) in ("causa", "gratia") and n["rel"].split(":")[0] == "nmod" and not prep:
            g["tete"], g["rel"] = h["id"], "acl"
        else:
            continue
        n["tete"], n["rel"] = g["id"], "nsubj:pass"
        g.setdefault("regles", []).append("GER-2")
        n.setdefault("regles", []).append("GER-2")


def convertir(chemin, sortie):
    bloc = []

    def vider():
        mots, lignes = [], []
        for l in bloc:
            c = l.split("\t")
            if l.startswith("#") or "-" in c[0] or "." in c[0]:
                lignes.append((l, None))
                continue
            m = {"c": c, "id": int(c[0]), "forme": c[1], "lemme": c[2], "upos": c[3],
                 "feats": dict(x.split("=", 1) for x in c[5].split("|")) if c[5] != "_" else {},
                 "tete": int(c[6]), "rel": c[7]}
            mots.append(m)
            lignes.append((None, m))
        corriger(mots)
        for l, m in lignes:
            if m is None:
                sortie.write(l + "\n")
                continue
            c = m["c"]
            c[2], c[3], c[6], c[7] = m["lemme"], m["upos"], str(m["tete"]), m["rel"]
            if m.get("regles"):
                misc = [] if c[9] == "_" else c[9].split("|")
                misc.append("Regula=" + ",".join(m["regles"]))
                c[9] = "|".join(misc)
            sortie.write("\t".join(c) + "\n")
        sortie.write("\n")
        bloc.clear()

    for l in open(chemin, encoding="utf-8"):
        l = l.rstrip("\n")
        if l:
            bloc.append(l)
        elif bloc:
            vider()
    if bloc:
        vider()


if __name__ == "__main__":
    for chemin in sys.argv[1:]:
        convertir(chemin, sys.stdout)
