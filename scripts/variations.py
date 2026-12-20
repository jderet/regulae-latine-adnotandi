#!/usr/bin/env python3
"""Repère les incohérences d'un corpus annoté : les variation n-grams (Dickinson et Meurers).

Usage : python3 scripts/variations.py fichier.conllu [...] [--mode categories|relations|tous]
        [--contexte K] [--portee D] [--champs upos,lemme] [--sans-sous-type] [--details N]
        [--json FICHIER] [--strict]

Principe. Une même suite de mots, dans le même contexte, devrait recevoir la même annotation. Le script
cherche les endroits où le corpus se contredit : un même noyau (un mot, ou une paire de mots), entouré des
mêmes mots, annoté de deux façons différentes. Il ne connaît aucune règle de la norme et ne dit pas quelle
annotation est la bonne. Il signale seulement les contradictions ; l'annotation minoritaire est la suspecte
la plus probable, mais c'est à un relecteur de trancher. Une variation n'est pas toujours une erreur : une
ambiguïté réelle (AMB) peut donner deux analyses justes d'une même suite de mots.

Deux modes :
  categories  le noyau est un mot ; on compare les champs choisis (par défaut UPOS et lemme). Méthode de
              Dickinson et Meurers (2003), « Detecting errors in part-of-speech annotation » ;
  relations   le noyau est une paire de mots distants d'au plus D (--portee, 6 par défaut) ; on compare la
              relation qui les unit : relation et sens de la flèche, ou « aucune » quand les deux mots ne
              sont pas reliés. Méthode de Boyd, Dickinson et Meurers (2008), « On detecting errors in
              dependency treebanks ».

Contexte. Le noyau n'est comparé qu'avec au moins K mots identiques de chaque côté (--contexte, 1 par
défaut ; les bords de phrase comptent comme des mots). C'est l'heuristique « hors de la frange » de
Dickinson et Meurers : une variation au bord d'un n-gram s'explique souvent par le contexte qu'on ne voit
pas, une variation au cœur du n-gram est presque toujours une erreur. Plus K est grand, moins il y a
d'alertes, et plus elles sont sûres.

Les formes sont comparées en minuscules, u/v et i/j confondus. Le résultat est trié par longueur du
n-gram (le plus long d'abord), puis par nombre d'occurrences. En mode relations, les variations d'étiquette
(deux relations différentes entre les mêmes mots) passent avant les variations de rattachement (reliés ici,
non reliés là), moins sûres.

Avec --strict, le code de sortie est 1 dès qu'une variation est trouvée : pour un corpus qui doit rester
cohérent, comme le corpus d'or du banc d'essai.
"""
import json
import sys
from collections import Counter, defaultdict

from verifier import phrases, u_i

DEBUT, FIN = "⟨s⟩", "⟨/s⟩"
VIDE = "aucune"


def lire(chemins):
    """Liste de (fichier, sent_id, mots) ; les formes sont normalisées une fois pour toutes."""
    corpus = []
    for chemin in chemins:
        for n, (meta, mots) in enumerate(phrases(chemin), 1):
            sid = meta.get("sent_id", f"{chemin}:{n}")
            for m in mots:
                m["norme"] = u_i(m["forme"])
            corpus.append((chemin, sid, mots))
    return corpus


def formes(mots, k):
    return [DEBUT] * k + [m["norme"] for m in mots] + [FIN] * k


def etiquette_mot(m, champs, sans_sous_type):
    valeurs = []
    for c in champs:
        if c == "rel":
            valeurs.append(m["rel"].split(":")[0] if sans_sous_type else m["rel"])
        elif c == "feats":
            valeurs.append("|".join(f"{a}={b}" for a, b in sorted(m["feats"].items())) or "_")
        elif c == "lemme":
            valeurs.append(u_i(m["lemme"]))
        else:
            valeurs.append(m[c])
    return " ".join(valeurs)


def etiquette_paire(a, b, sans_sous_type):
    """Relation entre les mots a (à gauche) et b (à droite) : « rel → » si a gouverne b, « ← rel » sinon."""
    def r(m):
        return m["rel"].split(":")[0] if sans_sous_type else m["rel"]
    if b["tete"] == a["id"]:
        return f"{r(b)} →"
    if a["tete"] == b["id"]:
        return f"← {r(a)}"
    return VIDE


def categories(corpus, k, champs, sans_sous_type):
    """Noyau : un mot. Clé : les k mots de gauche, le mot, les k mots de droite."""
    groupes = defaultdict(list)
    for chemin, sid, mots in corpus:
        f = formes(mots, k)
        for i, m in enumerate(mots):
            cle = tuple(f[i:i + 2 * k + 1])
            groupes[cle].append((etiquette_mot(m, champs, sans_sous_type), chemin, sid, (m["id"],)))
    return [(cle, (k,), occ) for cle, occ in groupes.items() if len({e for e, *_ in occ}) > 1]


def relations(corpus, k, portee, sans_sous_type):
    """Noyau : une paire de mots distants d'au plus `portee`. Clé : le n-gram qui va de k mots avant le
    premier à k mots après le second. Seules les paires reliées au moins une fois dans le corpus sont
    candidates ; on relève ensuite toutes leurs occurrences, reliées ou non."""
    candidates = set()
    for _, _, mots in corpus:
        f = formes(mots, k)
        for m in mots:
            if m["tete"] and 0 < abs(m["tete"] - m["id"]) <= portee:
                i, j = sorted((m["id"] - 1, m["tete"] - 1))
                candidates.add(tuple(f[i:j + 2 * k + 1]))
    groupes = defaultdict(list)
    for chemin, sid, mots in corpus:
        f = formes(mots, k)
        for i in range(len(mots)):
            for j in range(i + 1, min(i + portee, len(mots) - 1) + 1):
                cle = tuple(f[i:j + 2 * k + 1])
                if cle in candidates:
                    a, b = mots[i], mots[j]
                    groupes[cle].append((etiquette_paire(a, b, sans_sous_type), chemin, sid, (a["id"], b["id"])))
    return [(cle, (k, len(cle) - k - 1), occ) for cle, occ in groupes.items() if len({e for e, *_ in occ}) > 1]


def afficher_cle(cle, noyau):
    return " ".join(f"[{w}]" if i in noyau else w for i, w in enumerate(cle))


def nature(occurrences):
    """« étiquette » si au moins deux annotations différentes sont présentes hors de « aucune » ; sinon
    « rattachement » (reliés ici, non reliés là). Boyd et al. (2008) trouvent les premières plus sûres."""
    return "étiquette" if len({e for e, *_ in occurrences} - {VIDE}) > 1 else "rattachement"


def rapport(mode, variations, details):
    variations.sort(key=lambda v: (nature(v[2]) != "étiquette", -len(v[0]), -len(v[2]), v[0]))
    occ = sum(len(o) for _, _, o in variations)
    print(f"{mode} : {len(variations)} noyaux variables, {occ} occurrences")
    resultat = []
    for cle, noyau, occurrences in variations:
        compte = Counter(e for e, *_ in occurrences)
        majorite = compte.most_common(1)[0][0]
        genre = f", {nature(occurrences)}" if len(noyau) == 2 else ""
        print(f"\n{afficher_cle(cle, noyau)}  ({len(cle)} mots{genre})")
        for etiquette, n in compte.most_common():
            lieux = [f"{sid} #{'-'.join(map(str, ids))}" for e, _, sid, ids in occurrences if e == etiquette]
            suspect = "" if etiquette == majorite and n * 2 > len(occurrences) else "  ← à relire"
            montres = ", ".join(lieux[:details]) + (" …" if len(lieux) > details else "") if details else ""
            print(f"\t{n}\t{etiquette}{suspect}" + (f"\t{montres}" if montres else ""))
        resultat.append({"ngram": list(cle), "noyau": list(noyau), "nature": nature(occurrences),
                         "annotations": {e: [{"fichier": c, "sent_id": s, "mots": list(i)}
                                             for e2, c, s, i in occurrences if e2 == e] for e in compte}})
    return resultat


def option(nom, defaut):
    if nom in sys.argv:
        return sys.argv[sys.argv.index(nom) + 1]
    return defaut


def main():
    valeurs = {"--mode", "--contexte", "--portee", "--champs", "--details", "--json"}
    fichiers, saute = [], False
    for a in sys.argv[1:]:
        if saute:
            saute = False
        elif a in valeurs:
            saute = True
        elif not a.startswith("--"):
            fichiers.append(a)
    if not fichiers:
        print(__doc__)
        return 2
    mode = option("--mode", "tous")
    k = int(option("--contexte", 1))
    portee = int(option("--portee", 6))
    champs = option("--champs", "upos,lemme").split(",")
    details = int(option("--details", 3))
    sans = "--sans-sous-type" in sys.argv
    if k < 1:
        sys.exit("--contexte doit valoir au moins 1 (heuristique hors de la frange)")
    corpus = lire(fichiers)
    print(f"{len(corpus)} phrases, {sum(len(m) for *_, m in corpus)} mots ; contexte {k} de chaque côté")
    sortie, total = {}, 0
    if mode in ("categories", "tous"):
        v = categories(corpus, k, champs, sans)
        total += len(v)
        print()
        sortie["categories"] = rapport(f"Catégories ({', '.join(champs)})", v, details)
    if mode in ("relations", "tous"):
        v = relations(corpus, k, portee, sans)
        total += len(v)
        print()
        sortie["relations"] = rapport(f"Relations (portée {portee})", v, details)
    if "--json" in sys.argv:
        with open(option("--json", None), "w", encoding="utf-8") as f:
            json.dump(sortie, f, ensure_ascii=False, indent=1)
    return 1 if "--strict" in sys.argv and total else 0


if __name__ == "__main__":
    sys.exit(main())
