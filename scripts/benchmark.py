#!/usr/bin/env python3
"""Banc d'essai de la norme Regulae Latine adnotandi.

Le banc mesure à quel point une annotation suit la norme, règle par règle. Il a quatre volets.

1. Un corpus d'or de phrases minimales (tests/benchmark/cas/*.txt), annotées selon la norme. Chaque mot qui
   illustre une règle porte une sonde : `@PTC-2` (tête et relation), `@DET-1:U` (catégorie)…
2. L'évaluation d'une annotation produite par un système, un annotateur ou un convertisseur : score par règle,
   par fiche, par paire contrastive, et scores globaux (UAS, LAS, UPOS, lemme).
3. Le contrôle du corpus d'or lui-même : arbres bien formés, aucune règle de la norme sans sonde, aucun écart
   signalé par scripts/verifier.py, lemmes présents dans le Vocabularium.
4. Le banc du vérificateur et du convertisseur (tests/benchmark/fautes.txt) : on introduit une faute dans
   une phrase d'or. Le vérificateur doit la signaler sous la bonne règle, et le convertisseur doit la réparer
   s'il prétend la traiter.

Usage :
    python3 scripts/benchmark.py construire           écrit or.conllu, or.alt.conllu, entree.conllu, entree.txt et la page
    python3 scripts/benchmark.py valider              contrôle le corpus d'or (code de sortie 1 en cas d'erreur)
    python3 scripts/benchmark.py evaluer SYSTEME.conllu [--details N] [--json FICHIER] [--regle PREFIXE]
    python3 scripts/benchmark.py fautes               banc du vérificateur et du convertisseur
    python3 scripts/benchmark.py couverture           liste des règles et nombre de sondes
    python3 scripts/benchmark.py mutations            vérifie que chaque sonde échoue sur un champ faux
    python3 scripts/benchmark.py page                 écrit la page de référence docs/tests.{fr,en}.md

Format des cas (une phrase par bloc, séparés par une ligne vide) :

    § ptc-02 PTC-2                      identifiant de la phrase, puis règles illustrées
    # paire = ptc-1/2                   (facultatif) phrases à réussir ensemble
    # note = …                          (facultatif) commentaire repris dans le CoNLL-U
    flens fleo VERB 2 advcl:pred VerbForm=Part|Case=Nom @PTC-2 @PTC-5:UL
    abiit abeo VERB 0 root

Un mot : FORME LEMME UPOS TÊTE RELATION [TRAITS] [MISC] [@sondes]. `_` pour un champ vide. Un mot précédé de
`~` est soudé au précédent dans un mot multi-tokens (`uirum … ` puis `~que …` donne `uirumque`). Une ligne
`+ 2-3 nostin` impose la forme d'un mot multi-tokens qui n'est pas la simple concaténation de ses mots.

Une sonde `@RÈGLE[:CHAMPS]` vérifie les champs indiqués du mot (H tête, D relation, U catégorie, L lemme,
F traits notés dans l'or, M clés MISC notées dans l'or, S segmentation). Sans champs : HD.

Arbres alternatifs (AMB-2 à AMB-6) : une phrase ambiguë porte `# alt = b` ; chaque autre lecture est un bloc
`§ id~b …` avec `# alt_desc = …` et `# alt_source = …`. Les alternatives vont dans or.alt.conllu ; l'évaluation
retient, pour chaque phrase, la lecture (référence ou alternative) la mieux réussie par le système.
"""
import json
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
BANC = RACINE / "tests" / "benchmark"
CAS = BANC / "cas"
OR = BANC / "or.conllu"
OR_ALT = BANC / "or.alt.conllu"
ENTREE = BANC / "entree.conllu"
TEXTE = BANC / "entree.txt"
FAUTES = BANC / "fautes.txt"
VOCAB = RACINE.parent / "adnotationes-latinae" / "scripts" / "annotation" / "lemmes.tsv"

sys.path.insert(0, str(RACINE / "scripts"))
from verifier import RELATIONS, verifier as verifier_phrase  # noqa: E402
from convertir import corriger  # noqa: E402

# Règles dont l'écart avec adnotationes-latinae attend la validation de l'auteur : leurs sondes sont
# évaluées à part, sans entrer dans le taux de conformité.
EN_ATTENTE = set()  # règles en attente de validation : aucune depuis le 12 décembre 2026
# Règles qu'on ne peut pas sonder sur une phrase isolée (procédure, choix d'une source, ordre de priorité).
# Elles sont exclues du contrôle de couverture, avec la raison.
# Règles qu'aucune phrase isolée ne peut vérifier, avec la raison. Toutes les règles de procédure (GEN-1, LX-1,
# LX-2, LX-4, LX-5, LX-9, LH-5, LE-7) sont sondées par leur effet sur un mot : elle est vide.
NON_SONDABLES = {}
# Lemmes imposés par une règle alors que le Vocabularium n'a pas d'entrée de ce nom : fio (LV-4, LEM-2),
# multum (LA-3, LA-4 : plus, plurimum ⇒ multum, que le Vocabularium traite en renvoi vers multus).
# Formes que la norme publie à la place de celles du Vocabularium (LV-1, LS-3, LS-4, LS-10, LA-3, LN-4, LP-7).
LEMMES_IMPOSES = {"fio", "multum", "pudet", "piget", "ningo", "advesperasco", "spons", "noctu", "superi", "deciens",
                  "hujusmodi", "Abellanus"}
UPOS = set("NOUN PROPN PRON DET ADJ NUM VERB AUX ADV ADP SCONJ CCONJ PART INTJ PUNCT X".split())
CHAMPS = {"H": "tête", "D": "relation", "U": "catégorie", "L": "lemme", "F": "traits", "M": "MISC",
          "S": "segmentation", "E": "DEPS"}
PONCT_COLLEE = set(",.;:?!)»”")


# ---------------------------------------------------------------- lecture des cas

class ErreurCas(Exception):
    pass


def lire_cas(chemins=None):
    """Renvoie la liste des phrases d'or : dict(id, regles, meta, mots, mwt, fichier, ligne)."""
    phrases = []
    for chemin in chemins or sorted(CAS.glob("*.txt")):
        bloc, debut = [], 0
        lignes = chemin.read_text(encoding="utf-8").split("\n") + [""]
        for n, l in enumerate(lignes, 1):
            if l.strip() == "" or l.startswith("//"):
                if l.strip() == "" and bloc:
                    phrases.append(lire_bloc(bloc, chemin, debut))
                    bloc = []
                continue
            if not bloc:
                debut = n
            bloc.append(l.rstrip())
    return phrases


def references(phrases):
    return [p for p in phrases if "~" not in p["id"]]


def alternatives(phrases):
    """{id de la référence: [phrases alternatives]}"""
    alts = defaultdict(list)
    for p in phrases:
        if "~" in p["id"]:
            alts[p["id"].split("~")[0]].append(p)
    return alts


def meta(p, cle):
    for l in p["meta"]:
        if l.startswith(f"# {cle} = "):
            return l.split(" = ", 1)[1].strip()
    return None


def lire_bloc(bloc, chemin, debut):
    ou = f"{chemin.name}:{debut}"
    if not bloc[0].startswith("§ "):
        raise ErreurCas(f"{ou} : un bloc doit commencer par « § id règles »")
    tete = bloc[0][2:].split()
    p = {"id": tete[0], "regles": [r.strip(",") for r in tete[1:]], "meta": [], "mots": [], "mwt": {},
         "fichier": chemin.name, "ligne": debut}
    forcees = {}
    for l in bloc[1:]:
        if l.startswith("#"):
            p["meta"].append(l)
            continue
        if l.startswith("+ "):
            _, plage, forme = l.split(maxsplit=2)
            forcees[plage] = forme
            continue
        champs = l.split()
        sondes = [c[1:] for c in champs if c.startswith("@")]
        deps = [c[5:] for c in champs if c.startswith("deps=")]
        champs = [c for c in champs if not c.startswith("@") and not c.startswith("deps=")]
        if len(champs) < 5:
            raise ErreurCas(f"{ou} : mot incomplet « {l} »")
        forme = champs[0]
        soude = forme.startswith("~") and len(forme) > 1
        if soude:
            forme = forme[1:]
        traits = champs[5] if len(champs) > 5 else "_"
        misc = champs[6] if len(champs) > 6 else "_"
        if len(champs) > 7:
            raise ErreurCas(f"{ou} : trop de champs « {l} »")
        try:
            tete_mot = int(champs[3])
        except ValueError:
            raise ErreurCas(f"{ou} : tête non numérique « {l} »")
        mot = {"id": len(p["mots"]) + 1, "forme": forme, "lemme": champs[1], "upos": champs[2],
               "tete": tete_mot, "rel": champs[4], "traits": traits, "misc": misc, "soude": soude,
               "deps": deps[0] if deps else "_", "sondes": []}
        for s in sondes:
            regle, _, ch = s.partition(":")
            ch = ch or "HD"
            if any(c not in CHAMPS for c in ch):
                raise ErreurCas(f"{ou} : champs de sonde inconnus « @{s} »")
            mot["sondes"].append((regle, ch))
        p["mots"].append(mot)
    # mots multi-tokens
    groupes, courant = [], None
    for m in p["mots"]:
        if m["soude"]:
            if courant is None:
                courant = [p["mots"][m["id"] - 2]] if m["id"] > 1 else []
                groupes.append(courant)
            courant.append(m)
        else:
            courant = None
    for g in groupes:
        plage = f"{g[0]['id']}-{g[-1]['id']}"
        p["mwt"][g[0]["id"]] = (g[-1]["id"], forcees.pop(plage, "".join(m["forme"] for m in g)))
    if forcees:
        raise ErreurCas(f"{ou} : forme imposée sans mot multi-tokens ({', '.join(forcees)})")
    return p


def texte(p):
    morceaux, i, colle = [], 1, False
    while i <= len(p["mots"]):
        if i in p["mwt"]:
            fin, forme = p["mwt"][i]
            dernier = p["mots"][fin - 1]
            i = fin + 1
        else:
            dernier = p["mots"][i - 1]
            forme = dernier["forme"]
            i += 1
        if morceaux and (colle or forme in PONCT_COLLEE or morceaux[-1] in ("(", "«", "“")):
            morceaux[-1] += forme
        else:
            morceaux.append(forme)
        colle = dico(dernier["misc"]).get("SpaceAfter") == "No"   # SEG-8 : mots collés par erreur
    return " ".join(morceaux)


def conllu(p, vide=False):
    lignes = [f"# sent_id = {p['id']}"]
    if "~" in p["id"]:
        lignes.append(f"# alt_of = {p['id'].split('~')[0]}")
    lignes.append(f"# text = {texte(p)}")
    if not vide:
        sondees = [r for m in p["mots"] for r, _ in m["sondes"]]
        lignes.append(f"# regles = {', '.join(dict.fromkeys(p['regles'] + sondees))}")
        lignes += [l for l in p["meta"]]
    for m in p["mots"]:
        if m["id"] in p["mwt"]:
            fin, forme = p["mwt"][m["id"]]
            lignes.append(f"{m['id']}-{fin}\t{forme}\t_\t_\t_\t_\t_\t_\t_\t_")
        if vide:
            espace = "SpaceAfter=No" if dico(m["misc"]).get("SpaceAfter") == "No" else "_"
            c = [m["id"], m["forme"], "_", "_", "_", "_", "_", "_", "_", espace]
        else:
            misc = m["misc"]
            if m["sondes"]:
                s = "Proba=" + ",".join(r + ("" if ch == "HD" else ":" + ch) for r, ch in m["sondes"])
                misc = s if misc == "_" else misc + "|" + s
            c = [m["id"], m["forme"], m["lemme"], m["upos"], "_", m["traits"], m["tete"], m["rel"], m["deps"], misc]
        lignes.append("\t".join(str(x) for x in c))
    return "\n".join(lignes) + "\n"


# ---------------------------------------------------------------- lecture d'un CoNLL-U quelconque

def lire_conllu(chemin):
    phrases, meta, mots, mwt = [], {}, [], {}
    for l in Path(chemin).read_text(encoding="utf-8").split("\n") + [""]:
        l = l.rstrip("\n")
        if not l.strip():
            if mots:
                phrases.append({"meta": meta, "mots": mots, "mwt": mwt})
            meta, mots, mwt = {}, [], {}
            continue
        if l.startswith("#"):
            if " = " in l:
                k, v = l[1:].split(" = ", 1)
                meta[k.strip()] = v
            continue
        c = l.split("\t")
        if len(c) != 10:
            continue
        if "-" in c[0]:
            a, b = c[0].split("-")
            mwt[int(a)] = (int(b), c[1])
            continue
        if "." in c[0]:
            continue
        mots.append({"id": int(c[0]), "forme": c[1], "lemme": c[2], "upos": c[3], "traits": c[5],
                     "tete": int(c[6]) if c[6].isdigit() else -1, "rel": c[7], "deps": c[8], "misc": c[9]})
    return phrases


def dico(s):
    return dict(x.split("=", 1) for x in s.split("|") if "=" in x) if s and s != "_" else {}


# ---------------------------------------------------------------- construction

def construire(phrases=None, bavard=True):
    phrases = phrases or lire_cas()
    refs = references(phrases)
    alts = [p for p in phrases if "~" in p["id"]]
    OR.write_text("\n".join(conllu(p) for p in refs), encoding="utf-8")
    OR_ALT.write_text("\n".join(conllu(p) for p in alts), encoding="utf-8")
    ENTREE.write_text("\n".join(conllu(p, vide=True) for p in refs), encoding="utf-8")
    TEXTE.write_text("".join(f"{p['id']}\t{texte(p)}\n" for p in refs), encoding="utf-8")
    if FAUTES.exists():
        page(bavard=False)
    if bavard:
        n = sum(len(m["sondes"]) for p in phrases for m in p["mots"])
        print(f"{len(refs)} phrases et {len(alts)} arbres alternatifs, {sum(len(p['mots']) for p in refs)} mots, "
              f"{n} sondes → {OR.relative_to(RACINE)}, {OR_ALT.relative_to(RACINE)}, {ENTREE.relative_to(RACINE)}, "
              f"{TEXTE.relative_to(RACINE)}")
    return phrases


# ---------------------------------------------------------------- inventaire des règles

def regles_norme():
    """Renvoie {règle: fiche} pour toutes les règles de la norme (syntaxe et lemmatisation)."""
    out = {}
    fiche = ""
    for l in (RACINE / "docs" / "regulae.fr.md").read_text(encoding="utf-8").split("\n"):
        m = re.match(r"^### \[(.+?)\]\(", l)
        if m:
            fiche = re.sub(r"[*:]", "", m.group(1)).strip()
        r = re.match(r"^\| \[([A-Z]+-\d+)\]\(", l)
        if r and fiche:
            out[r.group(1)] = fiche
    for f in sorted((RACINE / "docs" / "lemmatisatio").glob("*.fr.md")):
        src = f.read_text(encoding="utf-8")
        titre = (re.search(r"^# (.+)$", src, re.M) or [None, f.stem])[1]
        for r in re.finditer(r"^\s*\*\*((?:L[A-Z]|SEG)-\d+)\.", src, re.M):
            out.setdefault(r.group(1), "Lemmatisation · " + titre)
    return out


# ---------------------------------------------------------------- validation du corpus d'or

def cycle(mots):
    tetes = {m["id"]: m["tete"] for m in mots}
    for i in tetes:
        vus, j = set(), i
        while j != 0:
            if j in vus or j not in tetes:
                return True
            vus.add(j)
            j = tetes[j]
    return False


def vocabulaire():
    if not VOCAB.exists():
        return None
    v = set()
    for l in VOCAB.read_text(encoding="utf-8").split("\n"):
        c = l.split("\t")
        if len(c) > 4 and c[0].startswith("L") and c[4] in ("lemme", "locution"):
            v.add(c[1])
    return v


DUCANGE = Path(os.environ.get("DUCANGE")
               or "~/Documents/dictionnaires/DuCange_-_Glossarium_mediae_et_infimae_latinitatis_2.fdb").expanduser()


def du_cange():
    """Vedettes du Du Cange (LE-7), par scripts/lemmatisatio.py ; None si la base est absente."""
    if not DUCANGE.exists():
        return None
    from lemmatisatio import DuCange
    return DuCange(str(DUCANGE))


def valider():
    try:
        phrases = lire_cas()
    except ErreurCas as e:
        print(f"ERREUR DE FORMAT : {e}")
        return 1
    construire(phrases)
    pb, avert = [], []
    ids = Counter(p["id"] for p in phrases)
    pb += [f"identifiant en double : {i}" for i, k in ids.items() if k > 1]
    textes = defaultdict(list)
    norme = regles_norme()
    sondes = Counter()
    vocab = vocabulaire()
    absents = defaultdict(list)
    faux_positifs, faux_conv = [], []
    for p in phrases:
        ou = f"{p['id']} ({p['fichier']}:{p['ligne']})"
        if "~" not in p["id"]:
            textes[texte(p)].append(p["id"])
        mots = p["mots"]
        racines = [m for m in mots if m["tete"] == 0]
        if len(racines) != 1:
            pb.append(f"{ou} : {len(racines)} racines")
        if cycle(mots):
            pb.append(f"{ou} : cycle ou tête hors de la phrase")
        for m in mots:
            q = f"{ou} #{m['id']} {m['forme']}"
            if m["upos"] not in UPOS:
                pb.append(f"{q} : UPOS {m['upos']}")
            if m["rel"] not in RELATIONS:
                pb.append(f"{q} : relation {m['rel']} hors norme")
            if (m["tete"] == 0) != (m["rel"] == "root"):
                pb.append(f"{q} : root et tête 0 incohérents")
            if m["deps"] != "_" and f"{m['tete']}:{m['rel']}" not in m["deps"].split("|"):
                pb.append(f"{q} : DEPS sans l'arc de base {m['tete']}:{m['rel']}")
            if m["tete"] == m["id"]:
                pb.append(f"{q} : mot tête de lui-même")
            for t in (m["traits"], m["misc"]):
                if t != "_" and any("=" not in x for x in t.split("|")):
                    pb.append(f"{q} : champ mal formé {t}")
            for r, ch in m["sondes"]:
                sondes[r] += 1
                if r not in norme:
                    pb.append(f"{q} : sonde sur une règle inconnue {r}")
                if "F" in ch and m["traits"] == "_":
                    pb.append(f"{q} : sonde F sans traits dans l'or")
                if "E" in ch and m["deps"] == "_":
                    pb.append(f"{q} : sonde E sans DEPS dans l'or")
                if "M" in ch and m["misc"] == "_":
                    pb.append(f"{q} : sonde M sans MISC dans l'or")
            if vocab is not None and m["upos"] not in ("PUNCT", "X", "NUM") and "NumForm=Roman" not in m["traits"] and m["lemme"] not in vocab and m["lemme"] not in LEMMES_IMPOSES \
                    and "Doute=" not in m["misc"] and "DuCange=" not in m["misc"] \
                    and "Foreign=Yes" not in m["traits"]:
                absents[m["lemme"]].append(p["id"])
        regles_sondees = {r for m in mots for r, _ in m["sondes"]}
        for r in p["regles"]:
            if r not in norme:
                pb.append(f"{ou} : règle d'en-tête inconnue {r}")
        attendus = {x.strip() for l in p["meta"] if l.startswith("# verifier = ")
                    for x in l.split(" = ", 1)[1].split(",")}
        for regle, i, msg in verifier_phrase([{"id": m["id"], "forme": m["forme"], "lemme": m["lemme"],
                                               "upos": m["upos"], "feats": dico(m["traits"]),
                                               "tete": m["tete"], "rel": m["rel"], "misc": m["misc"]}
                                              for m in mots]):
            if regle in attendus:
                faux_positifs.append(f"{ou} : {regle} sur #{i} ({msg})")
            else:
                pb.append(f"{ou} : verifier.py signale {regle} sur #{i} ({msg})")
        # Le convertisseur ne doit rien changer à une phrase déjà conforme.
        conv_attendus = {x.strip() for l in p["meta"] if l.startswith("# convertir = ")
                         for x in l.split(" = ", 1)[1].split(",")}
        copie = [{"id": m["id"], "forme": m["forme"], "lemme": m["lemme"], "upos": m["upos"],
                  "feats": dico(m["traits"]), "tete": m["tete"], "rel": m["rel"], "misc": m["misc"]} for m in mots]
        corriger(copie)
        for a, c in zip(mots, copie):
            for k in ("lemme", "upos", "tete", "rel"):
                if a[k] != c[k]:
                    regles_c = set(c.get("regles", []))
                    msg = f"{ou} #{a['id']} {a['forme']} : {k} {a[k]} → {c[k]} ({','.join(sorted(regles_c))})"
                    if regles_c & conv_attendus:
                        faux_conv.append(msg)
                    else:
                        pb.append("convertir.py modifie l'or : " + msg)
    pb += controler_alternatives(phrases)
    for t, l in textes.items():
        if len(l) > 1:
            avert.append(f"même texte dans {', '.join(l)} : « {t} »")
    manquantes = [r for r in norme if r not in sondes and r not in NON_SONDABLES]
    for r in manquantes:
        pb.append(f"règle sans sonde : {r} ({norme[r]})")
    print(f"{len(norme)} règles dans la norme, {len([r for r in norme if r in sondes])} sondées, "
          f"{len(NON_SONDABLES)} non sondables, {len(manquantes)} sans sonde")
    print(f"{sum(sondes.values())} sondes ; règles les moins sondées : "
          + ", ".join(f"{r} ({sondes[r]})" for r in sorted(norme, key=lambda r: sondes[r])
                      if r in sondes)[:400])
    # LE-7 : un lemme hors Vocabularium attesté par le Du Cange porte DuCange=, non Doute=lemme_hors_vocabularium
    dc = du_cange()
    if dc is not None:
        for p in phrases:
            for m in p["mots"]:
                misc = dico(m["misc"])
                vedette = dc.chercher(m["lemme"], m["upos"]) if m["lemme"] not in (vocab or ()) else None
                if misc.get("Doute") == "lemme_hors_vocabularium" and vedette:
                    pb.append(f"{p['id']} #{m['id']} {m['forme']} : lemme attesté par le Du Cange ({vedette}) : "
                              f"DuCange= au lieu de Doute= (LE-7)")
                if "DuCange" in misc and misc["DuCange"] != (vedette or "").replace(" ", ""):
                    pb.append(f"{p['id']} #{m['id']} {m['forme']} : DuCange={misc['DuCange']} au lieu de "
                              f"{(vedette or 'aucune vedette').replace(' ', '')} (LE-7)")
    else:
        avert.append(f"Du Cange introuvable ({DUCANGE}) : LE-7 non contrôlée")
    if vocab is None:
        avert.append(f"Vocabularium introuvable ({VOCAB}) : lemmes non contrôlés")
    elif absents:
        avert.append(f"{len(absents)} lemme(s) absent(s) du Vocabularium : "
                     + ", ".join(f"{l} ({v[0]})" for l, v in sorted(absents.items())))
    if faux_positifs:
        print(f"\n{len(faux_positifs)} faux positif(s) connu(s) de verifier.py (phrases d'or conformes que le "
              f"vérificateur signale ; « # verifier = » dans le cas)\n  " + "\n  ".join(faux_positifs))
    if faux_conv:
        print(f"\n{len(faux_conv)} modification(s) connue(s) de l'or par convertir.py (« # convertir = » dans le "
              f"cas)\n  " + "\n  ".join(faux_conv))
    if avert:
        print(f"\n{len(avert)} avertissement(s)\n  " + "\n  ".join(avert))
    if pb:
        print(f"\n{len(pb)} PROBLÈME(S)\n  " + "\n  ".join(pb))
        return 1
    print("\nCorpus d'or valide : aucun problème, verifier.py n'y signale aucun écart.")
    return 0


CHAMPS_LECTURE = ("lemme", "upos", "tete", "rel", "traits")


def arcs_propages(m):
    """Arcs de DEPS autres que l'arc de base (CO-9) : ce qu'une lecture peut changer par DEPS seule."""
    return set() if m["deps"] == "_" else set(m["deps"].split("|")) - {f"{m['tete']}:{m['rel']}"}


def meme_lecture(m, n):
    """Même analyse pour un mot dans deux arbres : champs, lemme du Vocabularium et arcs propagés."""
    return all(m[k] == n[k] for k in CHAMPS_LECTURE) and arcs_propages(m) == arcs_propages(n) \
        and dico(m["misc"]).get("Lemme") == dico(n["misc"]).get("Lemme")


def controler_alternatives(phrases):
    """AMB-2 à AMB-4 : liste des problèmes de forme des arbres alternatifs."""
    pb = []
    par_id = {p["id"]: p for p in phrases}
    alts = alternatives(phrases)
    for p in references(phrases):
        annonce = (meta(p, "alt") or "").split()
        if annonce or alts.get(p["id"]):
            ecrits = sorted(a["id"].split("~", 1)[1] for a in alts.get(p["id"], []))
            if sorted(annonce) != ecrits:
                pb.append(f"{p['id']} : « # alt = {' '.join(annonce)} » mais arbres alternatifs {ecrits or 'aucun'} (AMB-2)")
            if not any(dico(m["misc"]).get("Doubt") == "Yes" for m in p["mots"]):
                pb.append(f"{p['id']} : phrase à alternatives sans aucun mot Doubt=Yes (AMB-2)")
    for base, liste in alts.items():
        ref = par_id.get(base)
        for a in liste:
            ou = f"{a['id']} ({a['fichier']}:{a['ligne']})"
            if ref is None:
                pb.append(f"{ou} : référence {base} introuvable (AMB-3)")
                continue
            for cle in ("alt_desc", "alt_source"):
                if not meta(a, cle):
                    pb.append(f"{ou} : « # {cle} = » manquant (AMB-3)")
            if texte(a) != texte(ref):
                pb.append(f"{ou} : texte différent de la référence (AMB-3)")
                continue
            if [m["forme"] for m in a["mots"]] != [m["forme"] for m in ref["mots"]]:
                continue  # ambiguïté de découpage : les mots peuvent différer (AMB-3)
            for mr, ma in zip(ref["mots"], a["mots"]):
                diff = [k for k in CHAMPS_LECTURE if mr[k] != ma[k]]
                if dico(mr["misc"]).get("Lemme") != dico(ma["misc"]).get("Lemme"):
                    diff.append("Lemme=")
                if arcs_propages(mr) != arcs_propages(ma):
                    diff.append("DEPS")
                doute = dico(mr["misc"]).get("Doubt") == "Yes" and dico(ma["misc"]).get("Doubt") == "Yes"
                if diff and not doute:
                    pb.append(f"{ou} #{mr['id']} {mr['forme']} : {', '.join(diff)} change sans Doubt=Yes "
                              f"dans les deux arbres (AMB-2, AMB-4)")
        if ref is None:
            continue
        # un mot Doubt=Yes doit changer dans au moins une lecture (AMB-4)
        for m in ref["mots"]:
            if dico(m["misc"]).get("Doubt") == "Yes" and all(
                    meme_lecture(m, a["mots"][m["id"] - 1])
                    for a in liste if len(a["mots"]) == len(ref["mots"])):
                pb.append(f"{base} #{m['id']} {m['forme']} : Doubt=Yes sur un mot qu'aucune lecture ne change (AMB-4)")
        for a in liste:
            ou = f"{a['id']} ({a['fichier']}:{a['ligne']})"
            if texte(a) != texte(ref):
                continue
            if all(meme_lecture(mr, ma) for mr, ma in zip(ref["mots"], a["mots"])):
                pb.append(f"{ou} : identique à la référence (AMB-3)")
    return pb


def couverture():
    norme = regles_norme()
    phrases = lire_cas()
    sondes, ph = Counter(), defaultdict(set)
    for p in phrases:
        for m in p["mots"]:
            for r, _ in m["sondes"]:
                sondes[r] += 1
                ph[r].add(p["id"])
    fiche = None
    for r, f in norme.items():
        if f != fiche:
            print(f"\n{f}")
            fiche = f
        etat = "non sondable : " + NON_SONDABLES[r] if r in NON_SONDABLES else \
            f"{sondes[r]} sondes, {len(ph[r])} phrases" if sondes[r] else "AUCUNE SONDE"
        print(f"  {r:8} {etat}{'  (en attente)' if r in EN_ATTENTE else ''}")


# ---------------------------------------------------------------- évaluation

def aligner(gold, sys_):
    """Aligne les mots par leur position dans la suite des caractères (sans espaces). Renvoie {id or: id sys}."""
    def bornes(mots):
        pos, out = 0, {}
        for m in mots:
            out[(pos, pos + len(m["forme"]))] = m["id"]
            pos += len(m["forme"])
        return out
    if [m["forme"] for m in gold] == [m["forme"] for m in sys_]:
        return {m["id"]: m["id"] for m in gold}
    bs = bornes(sys_)
    return {i: bs[b] for b, i in bornes(gold).items() if b in bs}


def segmentation(p_or, p_sys, i_or, i_sys):
    """Vrai si le mot appartient au même mot multi-tokens (même étendue, même forme) dans les deux phrases."""
    def groupe(mwt, i):
        for debut, (fin, forme) in mwt.items():
            if debut <= i <= fin:
                return (i - debut, fin - debut, forme)
        return None
    return groupe(p_or["mwt"], i_or) == groupe(p_sys["mwt"], i_sys)


def noter(p, ps, prefixe=None):
    """Note une lecture d'or p contre la phrase du système ps : ([(règle, champs, nom, échecs)], Counter)."""
    sondes_p, glob = [], Counter()
    al = aligner(p["mots"], ps["mots"]) if ps else {}
    sm = {m["id"]: m for m in ps["mots"]} if ps else {}
    inv = {v: k for k, v in al.items()}
    for m in p["mots"]:
        s = sm.get(al.get(m["id"]))
        if m["upos"] != "PUNCT":
            glob["mots"] += 1
            if s:
                glob["alignés"] += 1
                tete_s = 0 if s["tete"] == 0 else inv.get(s["tete"], -1)
                glob["UAS"] += tete_s == m["tete"]
                glob["LAS"] += tete_s == m["tete"] and s["rel"] == m["rel"]
                glob["UPOS"] += s["upos"] == m["upos"]
                glob["LEMME"] += s["lemme"] == m["lemme"]
        if s and dico(m["misc"]).get("Doubt") == "Yes":
            # accord du système avec cette lecture sur les mots ambigus (AMB-6)
            tete_s = 0 if s["tete"] == 0 else inv.get(s["tete"], -1)
            glob["DOUTE"] += (tete_s == m["tete"]) + (s["rel"] == m["rel"]) + (s["upos"] == m["upos"]) \
                + (s["lemme"] == m["lemme"]) + (dico(s["misc"]).get("Lemme") == dico(m["misc"]).get("Lemme"))
        for regle, ch in m["sondes"]:
            if prefixe and not regle.startswith(prefixe):
                continue
            ko = []
            if s is None:
                ko = ["mot absent ou mal segmenté"]
            else:
                tete_s = 0 if s["tete"] == 0 else inv.get(s["tete"], -1)
                if "H" in ch and tete_s != m["tete"]:
                    ko.append(f"tête {tete_s} au lieu de {m['tete']}")
                if "D" in ch and s["rel"] != m["rel"]:
                    ko.append(f"{s['rel']} au lieu de {m['rel']}")
                if "U" in ch and s["upos"] != m["upos"]:
                    ko.append(f"{s['upos']} au lieu de {m['upos']}")
                if "L" in ch and s["lemme"] != m["lemme"]:
                    ko.append(f"lemme {s['lemme']} au lieu de {m['lemme']}")
                for lettre, champ in (("F", "traits"), ("M", "misc")):
                    if lettre in ch:
                        attendu, obtenu = dico(m[champ]), dico(s[champ])
                        diff = [f"{k}={v}" for k, v in attendu.items() if obtenu.get(k) != v and k != "Proba"]
                        if diff:
                            ko.append(f"{champ} sans {'|'.join(diff)}")
                if "E" in ch:
                    def arcs(d, table):
                        return {(table.get(int(h), -1) if h != "0" else 0, r) for h, _, r in
                                (x.partition(":") for x in d.split("|"))} if d not in ("_", "") else set()
                    if arcs(s["deps"], inv) != arcs(m["deps"], {i: i for i in range(len(p["mots"]) + 1)}):
                        ko.append(f"DEPS {s['deps']} au lieu de {m['deps']}")
                if "S" in ch and not segmentation(p, ps, m["id"], s["id"]):
                    ko.append("segmentation")
            sondes_p.append((regle, ch, f"{p['id']} #{m['id']} {m['forme']}", ko))
    return sondes_p, glob


def evaluer(chemin, details=0, sortie_json=None, prefixe=None):
    phrases = lire_cas()
    systeme = {p["meta"].get("sent_id"): p for p in lire_conllu(chemin)}
    norme = regles_norme()
    res = defaultdict(lambda: [0, 0])          # règle -> [réussies, total]
    champs_ko = defaultdict(Counter)           # règle -> champ -> échecs
    echecs = defaultdict(list)
    glob = Counter()
    paires = defaultdict(lambda: [True, set()])
    absentes = []
    alts = alternatives(phrases)
    choix_alt = []
    for p in references(phrases):
        ps = systeme.get(p["id"])
        if ps is None:
            absentes.append(p["id"])
        # AMB-6 : le système est noté contre la meilleure des lectures admises
        lectures = [noter(v, ps, prefixe) for v in [p] + alts.get(p["id"], [])]
        def score(k):
            sp, gp = lectures[k]
            return (gp["DOUTE"], sum(1 for x in sp if not x[3]) / len(sp) if sp else 1, -k)
        meilleure = max(range(len(lectures)), key=score)
        if meilleure:
            choix_alt.append(alts[p["id"]][meilleure - 1]["id"])
        sondes_p, glob_p = lectures[meilleure]
        glob.update(glob_p)
        reussie = all(not x[3] for x in sondes_p)
        for regle, ch, nom, ko in sondes_p:
            res[regle][1] += 1
            if ko:
                for c in ch:
                    champs_ko[regle][c] += 1
                echecs[regle].append(f"{nom} : " + " ; ".join(ko))
            else:
                res[regle][0] += 1
        for l in p["meta"]:
            if l.startswith("# paire = "):
                pa = paires[l.split(" = ", 1)[1].strip()]
                pa[0] = pa[0] and reussie
                pa[1].add(p["id"])
    regles_eval = {r: v for r, v in res.items() if r not in EN_ATTENTE}
    ok = sum(v[0] for v in regles_eval.values())
    tot = sum(v[1] for v in regles_eval.values())
    att = [res[r] for r in EN_ATTENTE if r in res]
    print(f"Évaluation de {chemin} sur {len(references(phrases))} phrases du banc")
    if absentes:
        print(f"  {len(absentes)} phrase(s) absente(s) du fichier évalué : {', '.join(absentes[:10])}"
              + (" …" if len(absentes) > 10 else ""))
    pct = lambda a, b: f"{100 * a / b:5.1f} %" if b else "    —"  # noqa: E731
    print(f"\nConformité à la norme : {pct(ok, tot)} des sondes ({ok}/{tot}), "
          f"{sum(1 for v in regles_eval.values() if v[0] == v[1])}/{len(regles_eval)} règles entièrement réussies")
    if att:
        a_ok, a_tot = sum(v[0] for v in att), sum(v[1] for v in att)
        print(f"Règles en attente de validation ({', '.join(sorted(EN_ATTENTE))}) : {pct(a_ok, a_tot)} ({a_ok}/{a_tot})")
    if alts:
        print(f"Arbres alternatifs (AMB-6) : {len(choix_alt)} phrase(s) sur {len(alts)} notée(s) contre une "
              f"alternative{' : ' + ', '.join(choix_alt) if choix_alt else ''}")
    if paires:
        pr = sum(1 for v in paires.values() if v[0])
        print(f"Paires contrastives réussies en entier : {pct(pr, len(paires))} ({pr}/{len(paires)})")
    n = glob["mots"]
    print(f"Scores globaux (hors ponctuation, {n} mots, {glob['alignés']} alignés) : UAS {pct(glob['UAS'], n)}, "
          f"LAS {pct(glob['LAS'], n)}, UPOS {pct(glob['UPOS'], n)}, lemme {pct(glob['LEMME'], n)}")
    par_fiche = defaultdict(lambda: [0, 0])
    for r, (a, b) in regles_eval.items():
        f = norme.get(r, "?")
        par_fiche[f][0] += a
        par_fiche[f][1] += b
    print("\nPar fiche :")
    for f, (a, b) in sorted(par_fiche.items(), key=lambda x: x[1][0] / x[1][1]):
        print(f"  {pct(a, b)}  {a:4}/{b:<4} {f}")
    print("\nPar règle (échecs seulement) :")
    for r in sorted(res, key=lambda r: (res[r][0] / res[r][1], r)):
        a, b = res[r]
        if a == b:
            continue
        print(f"  {r:8} {pct(a, b)}  {a}/{b}  champs : "
              + ", ".join(f"{CHAMPS[c]} {k}" for c, k in champs_ko[r].most_common())
              + ("  (en attente)" if r in EN_ATTENTE else ""))
        for e in echecs[r][:details]:
            print(f"           {e}")
    if sortie_json:
        Path(sortie_json).write_text(json.dumps({
            "conformite": ok / tot if tot else None, "sondes": tot, "reussies": ok,
            "regles": {r: {"reussies": a, "total": b, "echecs": echecs[r]} for r, (a, b) in res.items()},
            "paires": {k: v[0] for k, v in paires.items()},
            "globaux": {k: glob[k] / n for k in ("UAS", "LAS", "UPOS", "LEMME")} if n else {},
        }, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


# ---------------------------------------------------------------- banc du vérificateur et du convertisseur

def lire_fautes():
    """Chaque ligne : id_phrase  mot  champ=valeur[,champ=valeur]  [mot champ=valeur…]  -> RÈGLE [conv]

    champ : lemme, upos, tete, rel, traits, misc. `conv` : le convertisseur doit restaurer l'or."""
    fautes = []
    for n, l in enumerate(FAUTES.read_text(encoding="utf-8").split("\n"), 1):
        l = l.split("//")[0].strip()
        if not l:
            continue
        gauche, _, droite = l.partition("->")
        g, d = gauche.split(), droite.split()
        if len(g) < 3 or len(g) % 2 == 0 or not d:
            raise ErreurCas(f"fautes.txt:{n} : ligne mal formée")
        # d'autres paires « mot champ=valeur » peuvent suivre : une faute de structure touche plusieurs mots
        autres = [(int(g[i]), dict(x.split("=", 1) for x in g[i + 1].split(","))) for i in range(3, len(g), 2)]
        modifs = dict(x.split("=", 1) for x in g[2].split(","))
        fautes.append({"ligne": n, "phrase": g[0], "mot": int(g[1]), "modifs": modifs, "autres": autres,
                       "regle": d[0], "conv": "conv" in d[1:]})
    return fautes


def fautes():
    phrases = {p["id"]: p for p in lire_cas()}
    liste = lire_fautes()
    detect, rep = Counter(), Counter()
    tot, tot_conv = Counter(), Counter()
    pb = []
    for f in liste:
        p = phrases.get(f["phrase"])
        if p is None or not 1 <= f["mot"] <= len(p["mots"]):
            pb.append(f"fautes.txt:{f['ligne']} : phrase ou mot introuvable")
            continue
        mots = [{"id": m["id"], "forme": m["forme"], "lemme": m["lemme"], "upos": m["upos"],
                 "feats": dico(m["traits"]), "tete": m["tete"], "rel": m["rel"], "misc": m["misc"]} for m in p["mots"]]
        for no, modifs in [(f["mot"], f["modifs"])] + f["autres"]:
            cible = mots[no - 1]
            for k, v in modifs.items():
                k = {"traits": "feats"}.get(k, k)
                if k == "feats":
                    cible[k] = dico(v)
                elif k == "tete":
                    cible[k] = int(v)
                else:
                    cible[k] = v
        r = f["regle"]
        tot[r] += 1
        signales = verifier_phrase([dict(m) for m in mots])
        if any(reg == r for reg, _, _ in signales):
            detect[r] += 1
        else:
            pb.append(f"vérificateur : {r} non signalé ({f['phrase']} #{f['mot']} {f['modifs']}) ; "
                      f"signalé : {sorted({x[0] for x in signales}) or 'rien'}")
        if f["conv"]:
            tot_conv[r] += 1
            copie = [dict(m) for m in mots]
            corriger(copie)
            attendu = p["mots"]
            ecarts = [f"#{a['id']} {k}" for a, c in zip(attendu, copie)
                      for k, ka in (("lemme", "lemme"), ("upos", "upos"), ("tete", "tete"), ("rel", "rel"))
                      if a[ka] != c[k]]
            if ecarts:
                pb.append(f"convertisseur : {r} non réparé ({f['phrase']} #{f['mot']}) : {', '.join(ecarts)}")
            else:
                rep[r] += 1
    print(f"{len(liste)} fautes injectées dans {len({f['phrase'] for f in liste})} phrases d'or\n")
    print(f"{'règle':10} {'détectées':>10} {'réparées':>10}")
    for r in sorted(tot):
        conv = f"{rep[r]}/{tot_conv[r]}" if tot_conv[r] else "—"
        print(f"{r:10} {detect[r]:>5}/{tot[r]:<4} {conv:>10}")
    print(f"\nVérificateur : {sum(detect.values())}/{sum(tot.values())} fautes détectées sous la bonne règle")
    if sum(tot_conv.values()):
        print(f"Convertisseur : {sum(rep.values())}/{sum(tot_conv.values())} fautes réparées à l'identique")
    if pb:
        print(f"\n{len(pb)} échec(s)\n  " + "\n  ".join(pb))
        return 1
    return 0


# ---------------------------------------------------------------- page de référence du site

PAGE = {"fr": RACINE / "docs" / "tests.fr.md", "en": RACINE / "docs" / "tests.en.md"}

TXT = {
    "fr": {
        "titre": "Liste des tests",
        "intro": "Cette page décrit chaque test du [banc d'essai](benchmark.md) : pour chaque règle de la norme, les "
                 "phrases d'or qui la vérifient, les mots sondés et la valeur que la règle impose. Elle est générée "
                 "à partir de `tests/benchmark/` par `python3 scripts/benchmark.py page` : ne pas la modifier à la main.",
        "vue": "Vue d'ensemble", "fiche": "Fiche", "regles": "Règles", "phrases": "Phrases", "sondes": "Sondes",
        "total": "Total",
        "compte": "Les phrases comptent les {} phrases d'or et leurs {} arbres alternatifs ; une phrase qui sonde plusieurs règles figure sous chacune.",
        "lire": "Lire une entrée",
        "lire_txt": "Chaque test est une phrase minimale, avec son identifiant. Sous elle, chaque mot sondé est suivi de "
                    "ce que la règle impose et que le système doit reproduire : sa tête (le mot dont il dépend), sa "
                    "relation, sa catégorie, son lemme, ses traits, ses clés MISC, son découpage ou sa couche enrichie. "
                    "Un champ non cité n'est pas évalué pour cette règle. La note du cas explique l'analyse.",
        "par_regle": "Tests par règle",
        "attente": "en attente de validation : notée à part, hors du taux de conformité",
        "non_sondable": "non sondable par une phrase isolée",
        "alt_de": "arbre alternatif de", "racine": "racine", "tete": "tête", "rel": "relation",
        "upos": "catégorie", "lemme": "lemme", "traits": "traits", "misc": "MISC", "seg_mwt": "découpé dans",
        "seg_non": "non découpé", "deps": "DEPS",
        "alts": "Arbres alternatifs",
        "alts_txt": "Phrases ambiguës ([AMB-2](phaenomena/ambiguitas.md#regle)) : l'arbre de référence est dans "
                    "`or.conllu`, chaque autre lecture dans `or.alt.conllu`. Le système est noté contre la lecture "
                    "dont il est le plus proche ([AMB-6](phaenomena/ambiguitas.md#regle)).",
        "lecture": "Lecture", "source": "Source",
        "fautes": "Banc de fautes",
        "fautes_txt": "Chaque ligne altère un mot d'une phrase d'or. `verifier.py` doit signaler la règle attendue ; "
                      "quand la colonne Réparation est cochée, `convertir.py` doit rendre l'or à l'identique.",
        "phrase": "Phrase", "mot": "Mot", "alteration": "Altération", "attendu": "Règle attendue",
        "reparation": "Réparation",
        "controles": "Contrôles du corpus d'or",
        "controles_txt": "Avant toute évaluation, `python3 scripts/benchmark.py valider` vérifie que l'or suit lui-même "
                         "la norme : arbres bien formés, aucune règle sans sonde, aucun écart de `verifier.py`, "
                         "`convertir.py` sans effet, lemmes présents dans le Vocabularium, forme des arbres "
                         "alternatifs. Le détail est sur la page [Banc d'essai](benchmark.md#validation-de-lor).",
        "notes": "",
        "ancre_lem": "#regles",
    },
    "en": {
        "titre": "List of tests",
        "intro": "This page describes every test of the [benchmark](benchmark.md): for each rule of the standard, "
                 "the gold sentences that check it, the words probed and the value the rule imposes. It is generated "
                 "from `tests/benchmark/` by `python3 scripts/benchmark.py page`: do not edit it by hand.",
        "vue": "Overview", "fiche": "Rule sheet", "regles": "Rules", "phrases": "Sentences", "sondes": "Probes",
        "total": "Total",
        "compte": "Sentences count the {} gold sentences and their {} alternative trees; a sentence that probes several rules is listed under each.",
        "lire": "Reading an entry",
        "lire_txt": "Each test is a minimal sentence with its identifier. Below it, each probed word is followed by "
                    "what the rule imposes and the system must reproduce: its head (the word it depends on), its "
                    "relation, its category, its lemma, its features, its MISC keys, its tokenisation or its "
                    "enhanced layer. A field not listed is not scored for that rule. The case note explains the "
                    "analysis.",
        "par_regle": "Tests by rule",
        "attente": "awaiting validation: scored separately, outside the conformity rate",
        "non_sondable": "cannot be probed by an isolated sentence",
        "alt_de": "alternative tree of", "racine": "root", "tete": "head", "rel": "relation",
        "upos": "category", "lemme": "lemma", "traits": "features", "misc": "MISC", "seg_mwt": "split in",
        "seg_non": "not split", "deps": "DEPS",
        "alts": "Alternative trees",
        "alts_txt": "Ambiguous sentences ([AMB-2](phaenomena/ambiguitas.md#rule)): the reference tree is in "
                    "`or.conllu`, each other reading in `or.alt.conllu`. The system is scored against the reading "
                    "it is closest to ([AMB-6](phaenomena/ambiguitas.md#rule)).",
        "lecture": "Reading", "source": "Source",
        "fautes": "Fault bench",
        "fautes_txt": "Each line alters one word of a gold sentence. `verifier.py` must report the expected rule; "
                      "when the Repair column is ticked, `convertir.py` must restore the gold exactly.",
        "phrase": "Sentence", "mot": "Word", "alteration": "Alteration", "attendu": "Expected rule",
        "reparation": "Repair",
        "controles": "Checks on the gold corpus",
        "controles_txt": "Before any evaluation, `python3 scripts/benchmark.py valider` checks that the gold itself "
                         "follows the standard: well-formed trees, no rule without a probe, no `verifier.py` "
                         "deviation, no `convertir.py` change, lemmas present in the Vocabularium, form of the "
                         "alternative trees. Details are on the [Benchmark](benchmark.md#gold-validation) page.",
        "notes": "Rule summaries of the lemmatisation chapters, case notes and alternative readings are in French.",
        "ancre_lem": "#regles",
    },
}


def regles_site(langue):
    """[(fiche, lien de la fiche, [(règle, lien, résumé)])] dans l'ordre de la norme."""
    fiches, courante = [], None
    src = (RACINE / "docs" / f"regulae.{langue}.md").read_text(encoding="utf-8")
    for l in src.split("\n"):
        m = re.match(r"^### \[(.+?)\]\((.+?)\)", l)
        if m:
            courante = (m.group(1), m.group(2), [])
            fiches.append(courante)
            continue
        r = re.match(r"^\| \[([A-Z]+-\d+)\]\((.+?)\) \| (.+) \|$", l)
        if r and courante:
            courante[2].append((r.group(1), r.group(2), resume(r.group(3))))
    for f in sorted((RACINE / "docs" / "lemmatisatio").glob("*.fr.md")):
        texte_f = f.read_text(encoding="utf-8")
        titre = (re.search(r"^# (.+)$", texte_f, re.M) or [None, f.stem])[1]
        # Ancre de la section « Règles » (« 4. Règles » dans subordinata : #4-regles).
        sec = re.search(r"^## (\d+)\. Règles$", texte_f, re.M)
        ancre = f"#{sec[1]}-regles" if sec else TXT[langue]['ancre_lem']
        lien = f"lemmatisatio/{f.name[:-6]}.md{ancre}"
        regles = []
        for r in re.finditer(r"^\s*\*\*((?:L[A-Z]|SEG)-\d+)\.\s*(.*?)\*\*", texte_f, re.M):
            id_ = r.group(1)
            if id_ not in {x[0] for x in regles}:
                regles.append((id_, lien, r.group(2).strip().rstrip(".") or ""))
        if regles:
            fiches.append(("Lemmatisation · " + titre, lien, regles))
    return fiches


def ancre_md(titre):
    """Ancre d'un titre, comme la calcule l'extension toc de Python-Markdown (slugify par défaut)."""
    import unicodedata
    v = re.sub(r"[*`]", "", titre)
    v = unicodedata.normalize("NFKD", v).encode("ascii", "ignore").decode("ascii")
    v = re.sub(r"[^\w\s-]", "", v).strip().lower()
    return re.sub(r"[-\s]+", "-", v)


def resume(cellule):
    """Première phrase d'un énoncé de règle."""
    m = re.match(r"(.+?[.!?])(\s|$)", cellule)
    return (m.group(1) if m else cellule).strip()


def expliquer_sonde(p, m, ch, t):
    par = {x["id"]: x for x in p["mots"]}
    out = []
    if "H" in ch:
        out.append(t["racine"] if m["tete"] == 0 else f"{t['tete']} *{par[m['tete']]['forme']}*")
    if "D" in ch and not ("H" in ch and m["tete"] == 0):
        out.append(f"`{m['rel']}`")
    if "U" in ch:
        out.append(f"`{m['upos']}`")
    if "L" in ch:
        out.append(f"{t['lemme']} *{m['lemme']}*")
    if "F" in ch:
        out.append(f"{t['traits']} `{m['traits']}`")
    if "M" in ch:
        out.append(f"{t['misc']} `{m['misc']}`")
    if "S" in ch:
        groupe = next(((d, f, forme) for d, (f, forme) in p["mwt"].items() if d <= m["id"] <= f), None)
        out.append(f"{t['seg_mwt']} *{groupe[2]}*" if groupe else t["seg_non"])
    if "E" in ch:
        out.append(f"{t['deps']} `{m['deps']}`")
    return ", ".join(out)


def page(bavard=True):
    phrases = lire_cas()
    fautes_l = lire_fautes()
    par_id = {p["id"]: p for p in phrases}
    tests = defaultdict(list)          # règle -> [(phrase, [(mot, champs)])]
    for p in phrases:
        par_regle = defaultdict(list)
        for m in p["mots"]:
            for r, ch in m["sondes"]:
                par_regle[r].append((m, ch))
        for r, liste in par_regle.items():
            tests[r].append((p, liste))
    for langue, chemin in PAGE.items():
        t = TXT[langue]
        fiches = regles_site(langue)
        L = [f"# {t['titre']}", "", t["intro"], ""]
        if t["notes"]:
            L += [t["notes"], ""]
        L += [f"## {t['vue']}", "", f"| {t['fiche']} | {t['regles']} | {t['phrases']} | {t['sondes']} |",
              "|---|---:|---:|---:|"]
        tot = [0, 0, 0]
        for nom, lien, regles in fiches:
            ids = {r for r, _, _ in regles}
            ph = {p["id"] for r in ids for p, _ in tests[r]}
            so = sum(len(l) for r in ids for _, l in tests[r])
            ancre = ancre_md(nom)
            L.append(f"| [{nom}](#{ancre}) | {len(ids)} | {len(ph)} | {so} |")
            tot[0] += len(ids)
            tot[1] += len(ph)
            tot[2] += so
        L += [f"| **{t['total']}** | **{tot[0]}** | **{len({p['id'] for p in phrases})}** | **{tot[2]}** |", "",
              t["compte"].format(len(references(phrases)), len(phrases) - len(references(phrases))), ""]
        L += [f"## {t['lire']}", "", t["lire_txt"], "", f"## {t['par_regle']}", ""]
        for nom, lien, regles in fiches:
            L += [f"### {nom}", "", f"[{nom}]({lien})", ""]
            for r, lien_r, res in regles:
                L.append(f"#### {r}")
                L.append("")
                if res:
                    L += [f"[{r}]({lien_r}) : {res}" if langue == "fr" else f"[{r}]({lien_r}): {res}", ""]
                if r in EN_ATTENTE:
                    L += [f"*{t['attente']}.*", ""]
                if r in NON_SONDABLES:
                    L += [f"*{t['non_sondable']}* : {NON_SONDABLES[r]}.", ""]
                    continue
                for p, liste in tests[r]:
                    alt = f" — {t['alt_de']} `{p['id'].split('~')[0]}`" if "~" in p["id"] else ""
                    L.append(f"- `{p['id']}` *{texte(p)}*{alt}")
                    for m, ch in liste:
                        L.append(f"    - *{m['forme']}* : {expliquer_sonde(p, m, ch, t)}")
                    note = meta(p, "note")
                    if note:
                        L.append(f"    - *{note}*")
                L.append("")
        alts = alternatives(phrases)
        L += [f"## {t['alts']}", "", t["alts_txt"], "",
              f"| {t['phrase']} | {t['lecture']} | {t['source']} |", "|---|---|---|"]
        for base, liste in alts.items():
            ref = par_id[base]
            L.append(f"| `{base}` *{texte(ref)}* | {meta(ref, 'note') or ''} | |")
            for a in liste:
                L.append(f"| `{a['id']}` | {meta(a, 'alt_desc')} | {meta(a, 'alt_source')} |")
        L += ["", f"## {t['fautes']}", "", t["fautes_txt"], "",
              f"| {t['phrase']} | {t['mot']} | {t['alteration']} | {t['attendu']} | {t['reparation']} |",
              "|---|---|---|---|:-:|"]
        for f in fautes_l:
            p = par_id.get(f["phrase"])
            mot = p["mots"][f["mot"] - 1] if p else None
            alteration = ", ".join(
                f"{k} {mot[{'traits': 'traits'}.get(k, k)] if mot else '?'} → {v}" for k, v in f["modifs"].items())
            for no, modifs in f["autres"]:              # faute de structure : les autres mots touchés
                m2 = p["mots"][no - 1] if p else None
                alteration += "; " + f"#{no} *{m2['forme'] if m2 else ''}* " + ", ".join(
                    f"{k} {m2[k] if m2 else '?'} → {v}" for k, v in modifs.items())
            L.append(f"| `{f['phrase']}` *{texte(p) if p else ''}* | {f['mot']} *{mot['forme'] if mot else ''}* | "
                     f"{alteration} | {f['regle']} | {'✓' if f['conv'] else ''} |")
        L += ["", f"## {t['controles']}", "", t["controles_txt"], ""]
        chemin.write_text("\n".join(L), encoding="utf-8")
        if bavard:
            print(f"{chemin.relative_to(RACINE)} : {len(L)} lignes")
    return 0


# ---------------------------------------------------------------- banc de mutations : chaque sonde a-t-elle des dents ?

def muter(p, m, champ):
    """Copie de la phrase p (comme sortie de système) où le mot m est faux sur le champ indiqué ; None si impossible."""
    mots = [dict(x) for x in p["mots"]]
    cible = mots[m["id"] - 1]
    mwt = dict(p["mwt"])
    if champ == "H":
        if m["tete"] != 0:
            cible["tete"] = 0                 # le système en fait une racine
        else:
            autres = [x["id"] for x in mots if x["id"] != m["id"]]
            if not autres:
                return None
            cible["tete"] = autres[0]
    elif champ == "D":
        cible["rel"] = "dep" if m["rel"] != "dep" else "obj"
    elif champ == "U":
        cible["upos"] = "X" if m["upos"] != "X" else "NOUN"
    elif champ == "L":
        cible["lemme"] = m["lemme"] + "x"
    elif champ == "F":
        cible["traits"] = "_"
    elif champ == "M":
        cible["misc"] = "_"
    elif champ == "E":
        cible["deps"] = "_"
    elif champ == "S":
        groupe = next(((d, f) for d, (f, _) in mwt.items() if d <= m["id"] <= f), None)
        if groupe:                       # le système ne découpe pas : un seul mot pour le groupe
            d, f = groupe
            forme = mwt.pop(d)[1]
            fusion = dict(mots[d - 1], forme=forme)
            mots = mots[:d - 1] + [fusion] + mots[f:]
        else:                            # le système découpe à tort : le mot est coupé en deux
            if len(m["forme"]) < 2:
                return None
            a, b = dict(cible, forme=m["forme"][:1]), dict(cible, forme=m["forme"][1:])
            i = m["id"] - 1
            mots = mots[:i] + [a, b] + mots[i + 1:]
            mwt = {}
        for k, x in enumerate(mots, 1):
            x["id"] = k
    return {"meta": {"sent_id": p["id"]}, "mots": mots, "mwt": mwt}


def mutations(bavard=True):
    """Pour chaque sonde et chaque champ sondé, un système faux sur ce seul champ doit faire échouer la sonde."""
    phrases = lire_cas()
    tot, sans_dents = Counter(), []
    for p in phrases:
        for m in p["mots"]:
            for regle, ch in m["sondes"]:
                for c in ch:
                    ps = muter(p, m, c)
                    if ps is None:
                        continue
                    tot[c] += 1
                    sondes_p, _ = noter(p, ps)
                    vise = [x for x in sondes_p if x[0] == regle and x[2].startswith(f"{p['id']} #{m['id']} ")]
                    if not vise or not any(x[3] for x in vise):
                        sans_dents.append(f"{p['id']} #{m['id']} {m['forme']} @{regle}:{ch} : un {CHAMPS[c]} faux "
                                          f"n'est pas détecté")
    if bavard:
        print(f"{sum(tot.values())} mutations ({', '.join(f'{CHAMPS[c]} {k}' for c, k in tot.most_common())})")
        if sans_dents:
            print(f"\n{len(sans_dents)} sonde(s) sans effet\n  " + "\n  ".join(sans_dents))
        else:
            print("Chaque sonde échoue quand le système se trompe sur le champ qu'elle vérifie.")
    return 1 if sans_dents else 0


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd = a[0]
    try:
        if cmd == "construire":
            construire()
            return 0
        if cmd == "valider":
            return valider()
        if cmd == "couverture":
            couverture()
            return 0
        if cmd == "fautes":
            return fautes()
        if cmd == "page":
            return page()
        if cmd == "mutations":
            return mutations()
        if cmd == "evaluer":
            opt = lambda n, d=None: a[a.index(n) + 1] if n in a else d  # noqa: E731
            fichiers = [x for i, x in enumerate(a[1:], 1) if not x.startswith("--")
                        and a[i - 1] not in ("--details", "--json", "--regle")]
            return evaluer(fichiers[0], int(opt("--details", 0)), opt("--json"), opt("--regle"))
    except ErreurCas as e:
        print(f"ERREUR DE FORMAT : {e}")
        return 1
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main())
