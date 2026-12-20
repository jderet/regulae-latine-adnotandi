#!/usr/bin/env python3
"""Pré-annote la couche Usus (fiche usus, US-6) d'un fichier CoNLL-U.

Seules les valeurs que la forme suffit à fixer sont ajoutées : préposition et cas d'un `obl:lmod` ou d'un
`obl:tmod`, adverbe de lieu, génitif partitif après un quantifieur, génitif de prix, ablatif de mesure de la
différence, génitif des verbes d'émotion et des verbes judiciaires. Les autres
emplois (moyen, cause, manière, relation…) demandent le sens : ils restent à l'annotateur. Une valeur déjà
notée n'est jamais modifiée. L'arbre n'est pas touché.

Usage :
    python3 scripts/usus.py entree.conllu [...] -o sortie.conllu   écrit le fichier pré-annoté (un seul fichier)
    python3 scripts/usus.py entree.conllu [...] --stats            compte les valeurs, sans rien écrire
"""
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verifier import misc_dico, usus_deduit  # noqa: E402

OBLIQUES = {"obl", "obl:arg", "obl:lmod", "obl:tmod", "advmod:lmod", "nmod"}


def mot(c):
    feats = dict(x.split("=", 1) for x in c[5].split("|")) if c[5] != "_" else {}
    return {"id": int(c[0]), "forme": c[1], "lemme": c[2], "upos": c[3], "feats": feats,
            "tete": int(c[6]) if c[6].isdigit() else -1, "rel": c[7], "misc": c[9]}


def ajouter(misc, valeur):
    cles = [x for x in misc.split("|") if x and x != "_"] if misc != "_" else []
    return "|".join(sorted(cles + [f"Usus={valeur}"], key=lambda x: x.split("=")[0].lower()))


def phrase(lignes, stats):
    """Renvoie les lignes de la phrase, avec Usus ajouté là où la forme le fixe."""
    idx = {}
    for i, l in enumerate(lignes):
        c = l.split("\t")
        if len(c) == 10 and c[0].isdigit():
            idx[int(c[0])] = (i, c)
    mots = {k: mot(c) for k, (_, c) in idx.items()}
    enfants = defaultdict(list)
    for m in mots.values():
        enfants[m["tete"]].append(m)
    sortie = list(lignes)
    for k, m in mots.items():
        if m["rel"] in OBLIQUES:
            stats["obliques"] += 1
        if "Usus" in misc_dico(m):
            stats["déjà notés"] += 1
            continue
        v = usus_deduit(m, mots, enfants)
        if v is None:
            continue
        stats[v] += 1
        if m["rel"] in OBLIQUES:
            stats["obliques remplis"] += 1
        i, c = idx[k]
        c = list(c)
        c[9] = ajouter(c[9], v)
        sortie[i] = "\t".join(c)
    return sortie


def traiter(chemin, stats):
    bloc = []
    for l in open(chemin, encoding="utf-8"):
        l = l.rstrip("\n")
        if l:
            bloc.append(l)
            continue
        if bloc:
            yield from phrase(bloc, stats)
            bloc = []
        yield ""
    if bloc:
        yield from phrase(bloc, stats)
        yield ""


def main():
    args = sys.argv[1:]
    sortie = args[args.index("-o") + 1] if "-o" in args else None
    entrees = [a for i, a in enumerate(args) if not a.startswith("-") and (i == 0 or args[i - 1] != "-o")]
    if not entrees or (sortie is None and "--stats" not in args):
        sys.exit(__doc__)
    stats = Counter()
    if sortie:
        with open(sortie, "w", encoding="utf-8") as f:
            for e in entrees:
                for l in traiter(e, stats):
                    f.write(l + "\n")
    else:
        for e in entrees:
            for _ in traiter(e, stats):
                pass
    valeurs = {k: v for k, v in stats.items() if k not in ("obliques", "obliques remplis", "déjà notés")}
    total = sum(valeurs.values())
    part = 100 * stats["obliques remplis"] / stats["obliques"] if stats["obliques"] else 0
    print(f"{total} valeurs ajoutées ; {stats['obliques remplis']} des {stats['obliques']} obliques "
          f"({part:.1f} %) ; {stats['déjà notés']} déjà notées", file=sys.stderr)
    for k, v in sorted(valeurs.items(), key=lambda x: -x[1]):
        print(f"{k}\t{v}", file=sys.stderr)


if __name__ == "__main__":
    main()
