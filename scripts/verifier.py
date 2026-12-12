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
    "root", "nsubj", "nsubj:pass", "csubj", "csubj:pass", "csubj:relcl", "csubj:reported", "obj", "obl:arg",
    "ccomp", "ccomp:relcl", "ccomp:reported", "xcomp", "xcomp:relcl", "obl", "obl:lmod", "obl:tmod",
    "obl:agent", "obl:cmp", "advcl", "advcl:cmp", "advcl:pred", "advcl:abs", "advcl:relcl", "advmod",
    "advmod:tmod", "advmod:lmod", "advmod:neg", "advmod:emph", "discourse", "vocative", "dislocated",
    "nmod", "amod", "det", "nummod", "appos", "acl", "acl:relcl", "flat", "flat:name", "flat:redup",
    "fixed", "conj", "conj:expl", "cc", "case", "mark", "cop", "aux", "aux:pass", "parataxis",
    "parataxis:reporting", "orphan", "reparandum", "punct", "dep",
}
FEUILLES = {"case", "mark", "cc", "cop", "aux", "aux:pass", "punct"}
DEP_FEUILLES = {"fixed", "conj", "punct"}
DET = {"hic", "ille", "iste", "ipse", "idem", "is", "omnis", "totus", "cunctus", "solus", "alius", "alter",
       "ceterus", "reliquus", "nullus", "ullus", "uterque", "neuter", "quisque", "quidam", "quicumque",
       "multus", "paucus", "tantus", "talis", "quantus", "qualis", "tot", "quot", "meus", "tuus", "suus",
       "noster", "uester", "aliqui", "quilibet", "quiuis", "unusquisque", "plerique"}
PRON = {"ego", "tu", "nos", "uos", "sui", "aliquis", "quisquam", "nemo", "nihil", "quispiam"}
LEMMES = {"se": "sui", "sibi": "sui", "sese": "sui", "ac": "atque", "nec": "neque", "e": "ex", "abs": "ab",
          "nil": "nihil"}
CONNECTEURS = {"igitur", "ergo", "itaque"}
# NEG-7 : dépendants possibles d'une négation promue (si non, an non ?, non ego)
RESTES_NEG = {"mark", "cc", "orphan", "discourse", "punct"}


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
                         "tete": int(c[6]), "rel": c[7]})
    if mots:
        yield meta, mots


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
        if (up == "PUNCT") != (r == "punct"):
            E.append(("EX-6", m["id"], f"{up} {r}"))
        if r == "dep" and up != "X":
            E.append(("EX-8", m["id"], "dep sur un mot non endommagé"))
        if r == "cop" and lem != "sum":
            E.append(("COP-4", m["id"], f"copule {lem}"))
        if lem == "sum" and up != "AUX":
            E.append(("COP-1", m["id"], f"sum {up}"))
        if up == "AUX" and lem != "sum":
            E.append(("COP-4", m["id"], f"AUX {lem}"))
        if r.startswith("aux") and lem != "sum":
            E.append(("COP-3", m["id"], f"{r} {lem}"))
        if r == "amod" and up == "VERB":
            E.append(("PTC-1", m["id"], "participe amod"))
        if lem in DET and up != "DET" and r != "fixed" and not (lem == "hic" and up == "ADV"):
            E.append(("DET-1", m["id"], f"{lem} {up}"))
        if lem in PRON and up != "PRON" and r != "fixed":
            E.append(("DET-2", m["id"], f"{lem} {up}"))
        if r == "det" and up != "DET" and not (lem == "nescio" and any(e["rel"] == "fixed" for e in enfants[m["id"]])):
            E.append(("DET-3" if lem == "qui" else "DET-5", m["id"], f"{lem} det {up}"))
        if r == "nummod" and up != "NUM":
            E.append(("NUM-1", m["id"], f"nummod {up}"))
        if r == "flat:name" and (up != "PROPN" or (h and h["upos"] != "PROPN")):
            E.append(("NP-1", m["id"], "flat:name hors PROPN"))
        if forme in ("que", "ue") and lem in ("que", "ue") and r not in ("cc", "fixed"):
            E.append(("CO-2", m["id"], f"{forme} {r}"))
        if lem in CONNECTEURS and r == "cc":
            E.append(("PAR-2", m["id"], f"{lem} cc"))
        # NEG-7 : la négation promue (si non, an non, non ego) porte des dépendants et la relation de la proposition absente
        promue = enfants[m["id"]] and all(e["rel"].split(":")[0] in RESTES_NEG for e in enfants[m["id"]])
        if lem in ("non", "haud") and (up != "PART" or (r not in ("advmod:neg", "fixed", "conj") and not promue)):
            E.append(("NEG-1", m["id"], f"{lem} {up} {r}"))
        if forme in LEMMES and lem != LEMMES[forme] and not (forme == "e" and up != "ADP"):
            E.append(("LEM-5", m["id"], f"{forme} lemmatisé {lem}"))
        if up == "ADP" and r not in ("case", "mark", "fixed", "conj"):
            E.append(("PRE-1", m["id"], f"ADP {r}"))
        if up == "ADP" and r == "case" and h and h["feats"].get("VerbForm") in ("Ger", "Gdv"):
            E.append(("GER-3", m["id"], "préposition case d'un gérondif"))
        if up == "SCONJ" and r not in ("mark", "fixed", "conj"):
            E.append(("CIR-1", m["id"], f"SCONJ {r}"))
        # NEG-5 : nec « pas même », sans conjoint, est CCONJ advmod:neg
        if up == "CCONJ" and r not in ("cc", "fixed", "conj") and not (r == "advmod:neg" and lem in ("neque", "neue")):
            E.append(("FOC-2" if r.startswith("advmod") else "CO-2", m["id"], f"{lem} CCONJ {r}"))
        if r == "case" and up != "ADP":
            E.append(("PRE-1", m["id"], f"case {up}"))
        if r == "obl:agent":
            prep = [e for e in enfants[m["id"]] if e["rel"] == "case"]
            if not prep and m["feats"].get("Case") != "Dat":
                E.append(("AG-3", m["id"], "obl:agent sans a/ab ni datif"))
        if r == "fixed" and h and abs(m["id"] - h["id"]) > 1 and forme not in ("cumque", "libet", "uis"):
            entre = range(min(m["id"], h["id"]) + 1, max(m["id"], h["id"]))
            if any(par[i]["rel"] != "fixed" or par[i]["tete"] != h["id"] for i in entre if i in par):
                E.append(("FIX-1", m["id"], "fixed non contigu"))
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
