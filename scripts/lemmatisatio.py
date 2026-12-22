#!/usr/bin/env python3
"""Tables de la norme de lemmatisation (docs/lemmatisatio/).

Lit le Vocabularium d'adnotationes-latinae (lemmes.tsv et vedettes.tsv : liste commune des lemmes du Lewis & Short,
du Gaffiot et du Georges) et les six treebanks UD latins de .cache/ud, puis écrit dans generes/ :

  lemmatisatio-mensurae.fr.md        comptes par treebank (état de l'art)
  lemmatisatio-dissensus.fr.md       formes que les treebanks lemmatisent différemment, avec le lemme normatif
  lemmatisatio-lexicon-X.fr.md       tous les lemmes des treebanks, ramenés au lemme normatif (une page par lettre)
  lemmatisatio-graphiae-X.fr.md      graphies et formes de renvoi du Vocabularium → lemme (une page par lettre)
  lemmatisatio-homonyma-X.fr.md      groupes d'homonymes du Vocabularium (une page par lettre)
  lemmatisatio-subordinata-*.fr.md   mots définis dans l'article d'un autre (chapitre LD)
  lemmatisatio-categoriae-*.fr.md    UPOS des connecteurs, particules et interrogatifs, et de ne selon l'emploi
  lemmatisatio-lila.fr.md            correspondance des entrées du Vocabularium avec la Lemma Bank de LiLa

Le chapitre LD ajoute une ligne pour le corpus du LASLA relié à LiLa, s'il est présent dans .cache/lasla
(ou la variable LASLA) : fichiers conllup/*.conllup de https://zenodo.org/records/8370759 (CC BY-NC-SA).

La correspondance avec LiLa demande .cache/lila (scripts/telecharger.sh) ; la table complète y est écrite
(vocabularium-lila.tsv), hors dépôt, parce qu'elle dérive de la correspondance du CIRCSE (CC BY-NC-SA).

La résolution suit la procédure de docs/lemmatisatio/principia.fr.md (LX-1 à LX-8).

Usage : scripts/lemmatisatio.py [chemin du dossier scripts/annotation d'adnotationes-latinae]
        (défaut : ../adnotationes-latinae/scripts/annotation, ou la variable VOCABULARIUM)
"""
import collections
import csv
import glob
import os
import re
import sys
import unicodedata

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
GENERES = os.path.join(RACINE, "generes")
UD = os.path.join(RACINE, ".cache", "ud")
VOC = (sys.argv[1] if len(sys.argv) > 1 else os.environ.get("VOCABULARIUM")
       or os.path.join(os.path.dirname(RACINE), "adnotationes-latinae", "scripts", "annotation"))
DUCANGE = os.environ.get("DUCANGE") or os.path.expanduser(
    "~/Documents/dictionnaires/DuCange_-_Glossarium_mediae_et_infimae_latinitatis_2.fdb")
ORDRE_TB = ["CIRCSE", "Perseus", "PROIEL", "ITTB", "LLCT", "UDante"]
csv.field_size_limit(10**8)


def sans_quantites(s):
    s = unicodedata.normalize("NFD", s)
    return unicodedata.normalize("NFC", "".join(c for c in s if not unicodedata.combining(c)))


def cle(s):
    """Clé de comparaison : sans quantités, minuscules, u/i seulement, sans numéro ni tiret."""
    s = sans_quantites(s).lower().replace("v", "u").replace("j", "i")
    return re.sub(r"[^a-zæœë]", "", s).replace("æ", "ae").replace("œ", "oe").replace("ë", "e")


# --- Listes fermées (LP, LA, LD : docs/lemmatisatio) -------------------------------------------------------------
# Elles l'emportent sur le dictionnaire (principe LX-2). Clé : (clé du lemme ou de la forme, groupe d'UPOS).
DEGRES_ADV = {  # LA-4 : adverbe au comparatif ou au superlatif → adverbe du positif
    "magis": "magis", "maxime": "magis", "maxume": "magis", "satius": "satis",
    "melius": "bene", "optime": "bene", "optume": "bene",
    "peius": "male", "pessime": "male", "pessume": "male",
    "minus": "parum", "minime": "parum", "minume": "parum",
    "plus": "multum", "plurimum": "multum",
    "diutius": "diu", "diutissime": "diu",
    "saepius": "saepe", "saepissime": "saepe",
    "amplius": "ample", "amplissime": "ample",
    "citius": "cito", "citissime": "cito",
    "facilius": "facile", "facillime": "facile",
    "longius": "longe", "longissime": "longe",
    "propius": "prope", "proxime": "prope",
    "ulterius": "ultra",
    "superius": "supra",
    "inferius": "infra",
    "exterius": "extra",
    "interius": "intra", "intime": "intra",
    "posterius": "post", "postremo": "postremo",
    "potius": "potius", "potissimum": "potius",
    "prius": "prius", "primum": "primum", "primo": "primo",
    "ocius": "ocius", "ocissime": "ocius",
    "secius": "secus", "setius": "secus",
    "nequius": "nequiter", "nequissime": "nequiter",
}
DEGRES_ADJ = {  # LJ-3 : degrés supplétifs ou à positif rare
    "maior": "magnus", "maximus": "magnus", "maxumus": "magnus",
    "melior": "bonus", "optimus": "bonus", "optumus": "bonus",
    "peior": "malus", "pessimus": "malus", "pessumus": "malus",
    "minor": "parvus", "minimus": "parvus", "minumus": "parvus",
    "plus": "multus", "plures": "multus", "plurimus": "multus", "plurumus": "multus", "complures": "complures",
    "superior": "superus", "summus": "superus", "supremus": "superus",
    "inferior": "inferus", "infimus": "inferus", "imus": "inferus",
    "exterior": "exter", "extremus": "exter", "extimus": "exter",
    "posterior": "posterus", "postremus": "posterus",
    "senior": "senex", "iunior": "iuvenis",
    "prior": "prior", "primus": "primus", "ulterior": "ulterior", "ultimus": "ultimus",
    # comparatif sans positif adjectif : il est le lemme, et son superlatif le suit
    "propior": "propior", "proximus": "propior", "proxumus": "propior", "satius": "satis",
    "interior": "interior", "intimus": "interior", "intumus": "interior", "citerior": "citerior", "citimus": "citerior",
    "deterior": "deterior", "deterrimus": "deterior", "ocior": "ocior", "ocissimus": "ocior", "potior": "potior", "potissimus": "potior",
    "nequior": "nequam", "nequissimus": "nequam", "divitior": "dives", "divitissimus": "dives",
    "ditior": "dives", "ditissimus": "dives", "anterior": "anterior",
}


def positif_adj(V, k):
    """LJ-3 : positif d'un comparatif ou d'un superlatif régulier (-ior, -issimus, -errimus, -illimus),
    s'il est au Vocabularium comme adjectif."""
    m = re.fullmatch(r"(.+?)(ior|issimus|issumus|errimus|illimus)", k)
    if not m:
        return None
    st, fin = m.groups()
    if fin == "errimus":
        st += "er"
    elif fin == "illimus":
        st += "il"
    cands = [st + "us", st + "is", st, st + "er", st + "e"]
    if st.endswith("nt"):
        cands.append(st[:-1] + "s")
    if st.endswith("c"):
        cands.append(st[:-1] + "x")
    if st.endswith("g"):
        cands.append(st[:-1] + "x")
    for c in cands:
        for _, j in V.par_cle.get(c, []):
            r = V.L[j]
            if (r["upos"] or "").split(",")[0] == "ADJ" and r["entree"] == "lemme":
                return j
    return None


# Entrées que la norme publie sous une autre forme que le Vocabularium (LV-1, LS-3, LS-10, LA-3) ; l'identifiant reste
# celui de l'entrée.
PUBLIES = {
    "pudeo": "pudet", "pigeo": "piget", "ningit": "ningo", "advesperascit": "advesperasco",
    "sponte": "spons", "Superi": "superi",
    "hujuscemodi": "hujusmodi",      # le -ce des démonstratifs ne change pas le lemme (SEG-1, LP-4)
}
# LN-4 : adverbes en -ies qui ne viennent ni d'un cardinal ni de quot, tot, aliquot
HORS_IENS = {"pluries", "multoties", "paucies", "bifaries"}


def multiplicatif(lem):
    """LN-4 : finale -iens des adverbes multiplicatifs (decies ⇒ deciens, octiesdecies ⇒ octiensdeciens)."""
    return lem if lem in HORS_IENS else re.sub(r"ies(?=$|dec)", "iens", lem)


GLOSE_PEUPLE = re.compile(r"peupl|habitant|tribu\b|citoyen|^les [A-ZÀ-ÝŒ]\w+s$")
# Pluriels que cette glose prend à tort pour un peuple : lieux, divinités, groupes de femmes
NON_PEUPLES = {"Thermopylae", "Harpyiae", "Dirae", "Furiae", "Gemoniae", "Germaniae", "Gratiae", "Pieriae", "Mnemosynae",
               "Calydoniae", "Sabinae", "Mimallones", "Siredones", "Saces", "Hesperides", "Thebaides", "Mimallonides"}
FINS_PEUPLE = (("enses", "ensis"), ("ates", "as"), ("ites", "is"), ("ones", "o"), ("ces", "x"), ("ges", "x"),
               ("ae", "a"), ("i", "us"))


def singulier_peuple(V, r):
    """LS-4 : singulier d'un peuple publié au pluriel et absent de la liste ; None si l'entrée n'est pas un peuple
    ou si rien ne donne son singulier."""
    pl = r["lemme"]
    if r["upos"] != "PROPN" or not (" pl" in (r["nature"] or "") or pl == "Quirites") or " " in pl or pl in NON_PEUPLES or not GLOSE_PEUPLE.search(r["glose_fr"] or ""):
        return None
    regulier = next((pl[:-len(f)] + s for f, s in FINS_PEUPLE if pl.endswith(f)
                    and not (s == "x" and pl[-4] not in "aeiou")), None)
    essais = [regulier] if regulier else []
    if pl.endswith("ri"):
        essais.insert(0, pl[:-2] + "er")
    racine = re.search(r"[A-ZÀ-ÝŒ]\w{4}", r["glose_fr"] or "")
    if pl.endswith("es") and not regulier:   # Aethiopes ⇒ Aethiops : même nom de peuple dans les deux gloses
        essais += [pl[:-2] if pl.endswith("res") else pl[:-3] + "s" if pl[-3] in "td" else pl[:-2] + "s"]
    for e in essais:         # le singulier que le Vocabularium publie, nom propre ou adjectif
        for rang, j in V.par_cle.get(cle(e), []):
            if rang == 0 and V.L[j]["lemme"] == e and V.L[j]["entree"] == "lemme" and (V.L[j]["upos"] or "").split(",")[0] in ("PROPN", "ADJ") and (
                    regulier or racine and racine.group().lower() in V.L[j]["glose_fr"].lower() and "ville" not in V.L[j]["glose_fr"]):
                return e
    return regulier


FERMES = {  # LP, LI : lemmes normalisés (clé → lemme publié)
    "se": "sui", "sese": "sui", "sibi": "sui", "sui": "sui",
    "ac": "atque", "nec": "neque", "neque": "neque", "atque": "atque",
    "e": "ex", "a": "ab", "abs": "ab",
    "nil": "nihil", "nihil": "nihil", "nihilum": "nihilum",
    "seu": "sive", "siue": "sive",
    "quom": "cum", "quoi": "qui", "uti": "ut", "utei": "ut",
    "ego": "ego", "nos": "nos", "tu": "tu", "uos": "vos",
    "namque": "namque", "itaque": "itaque", "etenim": "etenim",
}
PRONOMS_DET = {  # LP-5 : un mot, un lemme (aliqua, aliquod ⇒ aliquis ; quid adverbe ⇒ quis)
    ("aliqui", "DET"): "aliquis", ("aliqui", "PRON"): "aliquis", ("aliquis", "DET"): "aliquis",
    ("nostri", "PRON"): "nos", ("vestri", "PRON"): "vos", ("uestri", "PRON"): "vos",
    ("milia", "NUM"): "mille", ("millia", "NUM"): "mille", ("milia", "NOUN"): "mille",
    ("quis", "DET"): "quis", ("quid", "ADV"): "quis", ("quis", "ADV"): "quis",
}
GROUPES = {
    "NOUN": "N", "PROPN": "N",
    "ADJ": "A", "DET": "A", "PRON": "A", "NUM": "A",
    "VERB": "V", "AUX": "V",
    "ADV": "I", "PART": "I", "CCONJ": "I", "SCONJ": "I", "ADP": "I", "INTJ": "I",
}


def groupe(upos):
    return GROUPES.get((upos or "").split(",")[0], "X")


class Vocabularium:
    def __init__(self, dossier):
        self.L = {}
        with open(os.path.join(dossier, "lemmes.tsv"), encoding="utf8") as f:
            lignes = [l for l in f if not l.startswith("#")]
        for r in csv.DictReader(lignes, delimiter="\t"):
            self.L[r["id"]] = r
        self.par_cle = collections.defaultdict(list)       # clé → [(rang, id)]
        for i, r in self.L.items():
            self.par_cle[cle(r["lemme"])].append((0, i))
        self.renvois = []
        with open(os.path.join(dossier, "vedettes.tsv"), encoding="utf8") as f:
            lignes = [l for l in f if not l.startswith("#")]
        for r in csv.DictReader(lignes, delimiter="\t"):
            if r["id"] not in self.L:
                continue
            rang = 1 if r["role"] == "principale" else 2
            self.par_cle[cle(r["vedette"])].append((rang, r["id"]))
            if r["role"] == "renvoi" and r["type"] in ("graphie", "genre-nombre", "forme", "doublon"):
                self.renvois.append(r)
        self.peuples = {}   # LS-4 : vedette plurielle d'un peuple → singulier (renvois.tsv, type peuple, gardé)
        chemin = os.path.join(dossier, "renvois.tsv")
        if os.path.exists(chemin):
            with open(chemin, encoding="utf8") as f:
                for r in csv.DictReader(f, delimiter="\t"):
                    if r["type"] == "peuple" and r["garder"] == "oui":
                        self.peuples[r["vedette"]] = r["graphie"]
        self.cles_peuples = {}
        for pl, sg in self.peuples.items():
            self.cles_peuples[cle(pl)] = pl
            self.cles_peuples[cle(sg)] = pl
        self.par_lemme = {}
        for i, r in self.L.items():
            self.par_lemme.setdefault(r["lemme"], []).append(i)

    def publie(self, i):
        """Lemme publié d'une entrée : le positif d'un degré (LJ-3), sinon la graphie de l'entrée."""
        r = self.L[i]
        if r["entree"] == "degré" and r["rattache_a"]:
            cible = self.par_lemme.get(r["rattache_a"])
            if cible:
                return cible[0]
        return i

    def chercher(self, lemme, upos, genre=None):
        """Entrée du Vocabularium pour un lemme de treebank et son UPOS (LX-4 à LX-6) ;
        entre homonymes, le genre du mot (LH-3) passe avant le numéro."""
        cands = self.par_cle.get(cle(lemme), [])
        if not cands:
            return None
        g = groupe(upos)
        vus = {}
        for rang, i in cands:
            r = self.L[i]
            if r["entree"] in ("fausse leçon", "lettre", "douteux"):
                continue
            compat = 0 if groupe(r["upos"]) == g else (1 if not r["upos"] else 2)
            propre = (r["propre"] == "oui") != (upos == "PROPN")
            exact = 0 if r["upos"].split(",")[0] == upos else 1
            h = int(r["homonyme"] or 0)
            g_ok = 0 if not genre or not r["genre"] or genre in r["genre"].split() else 1
            cle_tri = (compat, rang, propre, exact, g_ok, h)
            if i not in vus or cle_tri < vus[i]:
                vus[i] = cle_tri
        if not vus:
            return None
        meilleur = min(vus, key=lambda i: vus[i])
        if vus[meilleur][0] == 2 and g == "N" and groupe(self.L[meilleur]["upos"]) == "I":
            # LD-5 : un nom n'est jamais lemmatisé sous un adverbe ; l'adjectif substantivé occasionnel
            # garde l'adjectif (multum « beaucoup de choses » ⇒ multus, et non plurimum)
            adj = [i for i in vus if groupe(self.L[i]["upos"]) == "A"]
            if adj:
                return self.publie(min(adj, key=lambda i: vus[i]))
        if vus[meilleur][0] == 2 and vus[meilleur][1] == 2:
            return None  # seulement un renvoi, d'une autre catégorie : pas le même mot
        return self.publie(meilleur)


class DuCange:
    """Vedettes du Glossarium de Du Cange (base SQLite, table words) : clé u/i → vedettes (LE-7)."""
    EXPOSANTS = str.maketrans("¹²³⁴⁵⁶⁷⁸⁹", "123456789")

    def __init__(self, chemin):
        import sqlite3
        self.par_cle = collections.defaultdict(list)
        self.n = 0
        if not os.path.exists(chemin):
            return
        con = sqlite3.connect(f"file:{chemin}?mode=ro", uri=True)
        for (w,) in con.execute("select word from words order by word_id"):
            v = w.translate(self.EXPOSANTS).strip()
            m = re.match(r"^(.*?),?\s*(\d*)$", v)
            tete, num = m.group(1).strip().rstrip(","), m.group(2)
            if " " in tete or not tete:
                continue
            self.par_cle[cle(tete)].append(tete + (f" {num}" if num else ""))
            self.n += 1
        con.close()

    def chercher(self, lemme, upos):
        k = cle(lemme)
        cles = [k]
        if groupe(upos) == "V":   # Du Cange donne les verbes à l'infinitif
            if k.endswith("eo"):
                cles += [k[:-2] + "ere", k[:-2] + "eri"]
            elif k.endswith("io"):
                cles += [k[:-2] + "ire", k[:-2] + "ere", k[:-2] + "iri"]
            elif k.endswith("or"):
                cles += [k[:-2] + "ari", k[:-2] + "i", k[:-2] + "eri"]
            elif k.endswith("o"):
                cles += [k[:-1] + "are", k[:-1] + "ere", k[:-1] + "ari"]
        for c in cles:
            if self.par_cle.get(c):
                return self.par_cle[c][0]
        return None


DC = None


DEGRE_ADV_FIN = ("issime", "issume", "errime", "illime", "ius")


def adverbe(V, i, kf):
    """LA-2 : adverbe propre d'un mot ADV que le treebank rattache à un adjectif ou à un verbe :
    l'entrée d'adverbe de même graphie ; pour un degré (-ius, -issime), l'adverbe au positif
    tiré de la base (-e, -ter, -iter, -nter, -o), pris au Vocabularium."""
    def adv(k):
        for _, j in V.par_cle.get(k, []):
            r = V.L[j]
            if (r["upos"] or "").split(",")[0] == "ADV" and r["entree"] in ("lemme", "locution"):
                return j
        return None
    j = adv(kf)
    if j:
        return j
    if not kf.endswith(DEGRE_ADV_FIN):
        return None
    for k in positifs_adv(kf, cle(V.L[i]["lemme"]) if i else None):
        if adv(k):
            return adv(k)
    return None


def positifs_adv(kf, base=None):
    """Positifs candidats d'un adverbe au comparatif ou au superlatif (LA-4) : radical du degré,
    puis base adjectivale, avec -e, -iter, -ter, -er (radical en -nt), -o."""
    st = re.sub(r"(issime|issume|errime|illime|ius)$", "", kf)
    if kf.endswith(("errime",)):
        st += "er"
    if kf.endswith("illime"):
        st += "il"
    c = [st + "e", st + "iter", st + "ter", st + "er" if st.endswith("nt") else None, st + "o"]
    if base:
        b = re.sub(r"(us|um|is|e|o)$", "", base)
        c += [b + "e", b + "iter", b + "ter", base + "iter", base[:-1] + "ter" if base.endswith("ns") else None,
              base[:-1] + "citer" if base.endswith("x") else None, b + "o"]
    vus = []
    for k in c:
        if k and k not in vus:
            vus.append(k)
    return vus


def normatif(V, lemme, forme, upos, genre=None):
    """Lemme normatif et identifiant pour un mot de treebank. Rend (lemme, id ou '', règle)."""
    k, kf, g = cle(lemme), cle(forme), groupe(upos)
    if upos == "PUNCT":
        return forme, "", "EX-6"
    if "greek" in lemme.lower() or re.search(r"[\u0370-\u03ff\u1f00-\u1fff]", forme):
        return forme, "", "LE-1"
    if re.search(r"[0-9]", forme):
        return forme, "", "LN-5"
    if k in ("esse", "fore"):
        return "sum", V.chercher("sum", "AUX") or "", "LV-2"
    if upos == "NUM" and re.fullmatch(r"[ivxlcdm]+", kf):
        return forme, "", "LN-5"
    if (k, upos) in PRONOMS_DET or (kf, upos) in PRONOMS_DET:
        lem = PRONOMS_DET.get((kf, upos)) or PRONOMS_DET[(k, upos)]
        i = V.chercher(lem, "PRON" if lem in ("aliquis", "quis") else ("ADJ" if upos == "DET" else "PRON"))
        return lem, i or "", "LP-5"
    if g == "I" and (kf in DEGRES_ADV or k in DEGRES_ADV):
        lem = DEGRES_ADV.get(kf) or DEGRES_ADV[k]
        i = V.chercher(lem, "ADV")
        if i and cle(V.L[i]["lemme"]) != cle(lem) and DEGRES_ADV.get(cle(V.L[i]["lemme"])) == lem:
            return lem, i, "LA-4"   # LD-2 : l'entrée publiée au superlatif (plurimum) est citée au positif
        return (V.L[i]["lemme"] if i else lem), i or "", "LA-4"
    if "satis" in (k, DEGRES_ADJ.get(k)):   # LJ-3, LA-4 : satius est un degré de satis, malgré son entrée
        return "satis", V.chercher("satis", "ADV") or "", "LJ-3" if g == "A" else "LA-4" if k != "satis" else "LX-4"
    if g == "A" and k in DEGRES_ADJ:
        lem = DEGRES_ADJ[k]
        i = V.chercher(lem, "ADJ")
        return (V.L[i]["lemme"] if i else lem), i or "", "LJ-3"
    if g == "A" and upos != "DET" and k not in DEGRES_ADJ:
        j = positif_adj(V, k)
        if j:
            return V.L[j]["lemme"], j, "LJ-3"
    if kf == "noctu" and g == "I":
        return "noctu", V.chercher("nocte", "ADV") or "", "LA-3"
    if kf == "nocte" and g == "I":
        return "nox", V.chercher("nox", "NOUN") or "", "LA-3"   # nocte est toujours le nom nox
    if k in FERMES or (g == "I" and kf in FERMES):
        lem = FERMES[k] if k in FERMES else FERMES[kf]
        i = V.chercher(lem, upos)
        return lem, i or "", "LI-2" if g == "I" else "LP-2"
    if upos == "NOUN" and forme[:1].isupper() and cle(lemme) in V.cles_peuples:
        upos = "PROPN"   # LS-4 : un peuple est PROPN, même si le treebank le met en NOUN (CIRCSE)
        lemme = V.cles_peuples[cle(lemme)]
    i = V.chercher(lemme, upos, genre)
    if (upos == "ADV" and kf != k and kf.endswith(DEGRE_ADV_FIN) and k in positifs_adv(kf)
            and not any((V.L[j]["upos"] or "").startswith("ADV") for _, j in V.par_cle.get(k, []))):
        propre = [j for _, j in V.par_cle.get(k, []) if cle(V.L[j]["lemme"]) == k]
        if propre:   # entrée du positif mal catégorisée (audacter noté VERB) : lemme du Vocabularium (LX-7)
            return V.L[propre[0]]["lemme"], propre[0], "LA-4"
        return construire(lemme, upos), "", "LD-3"   # occultius ⇒ occulte, même absent du Vocabularium
    if i and upos == "ADV" and kf != k and groupe(V.L[i]["upos"]) in ("A", "V", "N"):
        j = adverbe(V, i, kf)      # LA-2 : l'adverbe n'est jamais rattaché à sa base
        if j:
            return multiplicatif(V.L[j]["lemme"]), j, "LA-2"
    if i and upos == "ADV":
        ki = cle(V.L[i]["lemme"])
        if DEGRES_ADV.get(ki) and cle(DEGRES_ADV[ki]) == k:
            return DEGRES_ADV[ki], i, "LA-4"   # multum ⇒ entrée publiée plurimum, citée au positif
        if ki != k and groupe(V.L[i]["upos"]) in ("A", "V", "N") and not adverbe(V, i, kf):
            # LD-3 : adverbe que le Vocabularium fond dans un nom ou un adjectif (occulte ⇒ occultum) :
            # il garde sa propre forme de citation
            return construire(lemme, upos), "", "LD-3"
    if i:
        lem = V.L[i]["lemme"]
        if lem in V.peuples:
            return V.peuples[lem], i, "LS-4"
        sg = singulier_peuple(V, V.L[i])
        if sg:
            return sg, i, "LS-4"
        if lem in PUBLIES:
            return PUBLIES[lem], i, {"spons": "LS-10", "superi": "LS-3", "hujusmodi": "LP-7"}.get(PUBLIES[lem], "LV-1")
        if upos == "ADV" and multiplicatif(lem) != lem and V.L[i]["upos"] == "ADV":
            return multiplicatif(lem), i, "LN-4"
        return lem, i, "LX-4"
    if upos == "ADV" and kf.endswith(DEGRE_ADV_FIN):
        for kk in positifs_adv(kf):
            for _, j in V.par_cle.get(kk, []):
                if (V.L[j]["upos"] or "").split(",")[0] == "ADV" and V.L[j]["entree"] in ("lemme", "locution"):
                    return V.L[j]["lemme"], j, "LA-4"
    construit = construire(lemme, upos)
    if DC is not None:
        dc = DC.chercher(construit, upos)
        if dc:
            return construit, "DuCange=" + dc.replace(" ", ""), "LE-7"
    return construit, "", "LX-8"


VOYELLES = "aeiouy"


def construire(lemme, upos):
    """LX-8 : lemme d'un mot hors Vocabularium, construit mécaniquement à partir de sa forme de citation.

    Minuscules (majuscule initiale pour PROPN) ; v pour u consonne : à l'initiale devant voyelle, ou entre deux voyelles ;
    j pour i consonne : à l'initiale devant voyelle, sauf devant i et dans les noms propres en I- (grecs, hébreux :
    décision 98 d'adnotationes) ; aucun autre changement."""
    s = re.sub(r"[^a-z]", "", sans_quantites(lemme).lower().replace("v", "u").replace("j", "i"))
    out = []
    for n, c in enumerate(s):
        av = s[n - 1] if n else ""
        ap = s[n + 1] if n + 1 < len(s) else ""
        if c == "u" and ap in VOYELLES and ap and (n == 0 or (av in VOYELLES and av)) and not (av == "q" or av == "g"):
            out.append("v")
        elif c == "i" and n == 0 and ap in VOYELLES and ap and ap != "i" and upos != "PROPN":
            out.append("j")
        else:
            out.append(c)
    r = "".join(out)
    return r[:1].upper() + r[1:] if upos == "PROPN" else r


GENRES = collections.defaultdict(collections.Counter)   # (forme, upos, lemme) -> Gender
PARTICIPES = collections.defaultdict(collections.Counter)  # tb -> (forme, upos, lemme) -> mots VerbForm=Part


def lire_treebanks():
    data = collections.defaultdict(collections.Counter)
    for d in sorted(glob.glob(os.path.join(UD, "UD_Latin-*"))):
        tb = d.rsplit("-", 1)[1]
        for f in sorted(glob.glob(os.path.join(d, "*.conllu"))):
            with open(f, encoding="utf8") as fh:
                for l in fh:
                    if not l[:1].isdigit():
                        continue
                    t = l.rstrip("\n").split("\t")
                    if "-" in t[0] or "." in t[0] or t[3] == "PUNCT" or t[2] == "_":
                        continue
                    data[tb][(t[1], t[3], t[2])] += 1
                    g = re.search(r"Gender=([A-Za-z]+)(?:\||$)", t[5])
                    if g:
                        GENRES[(t[1], t[3], t[2])][g.group(1)] += 1
                    if "VerbForm=Part" in t[5]:
                        PARTICIPES[tb][(t[1], t[3], t[2])] += 1
    return data


LASLA = os.environ.get("LASLA") or os.path.join(RACINE, ".cache", "lasla")
# Corpus du LASLA relié à LiLa (Zenodo 8370759, CC BY-NC-SA) : facultatif, sert seulement aux mesures du chapitre LD.


def lire_lasla():
    data = collections.Counter()
    for f in sorted(glob.glob(os.path.join(LASLA, "*.conllup"))):
        with open(f, encoding="utf8") as fh:
            for l in fh:
                if not l[:1].isdigit():
                    continue
                t = l.rstrip("\n").split("\t")
                if len(t) < 10 or t[3] in ("PUNCT", "X") or t[2] in ("_", ""):
                    continue
                data[(t[1], t[3], t[2])] += 1
                g = re.search(r"Gender=([A-Za-z]+)(?:\||$)", t[5])
                if g:
                    GENRES[(t[1], t[3], t[2])][g.group(1)] += 1
                if "VerbForm=Part" in t[5]:
                    PARTICIPES["LASLA"][(t[1], t[3], t[2])] += 1
                if t[3] == "ADJ" and len(t) > 13 and "IpoLemma" in t[13]:
                    LASLA_HYPO[cle(t[2])] += 1     # participe-adjectif (hypolemme de LiLa)
                if len(t) > 13:
                    for p in t[13].split("|"):
                        if p.startswith("lilaLemma:"):
                            LASLA_LILA[cle(t[2])]["lemma/" + p[10:]] += 1
    return data


LASLA_HYPO = collections.Counter()
LASLA_LILA = collections.defaultdict(collections.Counter)   # clé du lemme LASLA -> lemmes LiLa auxquels il est relié
FINS_PART = {"us": ("us", "a", "um", "i", "ae", "o", "am", "os", "as", "is", "e", "orum", "arum"),
             "ns": ("ns", "ntis", "nti", "ntem", "nte", "ntes", "ntium", "ntibus", "ntia", "ntum")}


def participia(V, lasla):
    """LD-4 : liste fermée des participes-adjectifs, par l'usage du LASLA. Pour chaque lemme de participe-adjectif
    (adjectif relié à un hypolemme de LiLa), on compte ses mots ADJ et les participes VERB de même graphie."""
    def nb(n):
        return f"{n:,}".replace(",", "\u202f")
    adj = collections.Counter()
    for (forme, upos, lemme), n in lasla.items():
        if upos == "ADJ" and cle(lemme) in LASLA_HYPO:
            adj[cle(lemme)] += n
    cands = {}
    for a in adj:
        if a.endswith("us") and len(a) > 4:
            cands[a] = (a[:-2], FINS_PART["us"])
        elif a.endswith("ns") and len(a) > 4:
            cands[a] = (a[:-2], FINS_PART["ns"])
    par_prefixe = collections.defaultdict(list)
    for a, (p, fins) in cands.items():
        par_prefixe[p].append(a)
    verbe = collections.defaultdict(collections.Counter)
    vb = collections.Counter()
    for (forme, upos, lemme), n in PARTICIPES["LASLA"].items():
        if upos != "VERB":
            continue
        kf = cle(forme)
        for cut in range(1, 7):
            p = kf[:-cut] if len(kf) > cut else None
            if p and p in par_prefixe:
                for a in par_prefixe[p]:
                    if kf[len(p):] in cands[a][1]:
                        vb[a] += n
                        verbe[a][cle(lemme)] += n
    agr = {}   # graphies LASLA d'un même lemme du Vocabularium réunies
    for a in sorted(cands):
        if adj[a] + vb[a] == 0:
            continue
        i = V.chercher(a, "ADJ")
        k = i or a
        x = agr.setdefault(k, [a, i, collections.Counter(), 0, 0])
        x[2].update(verbe[a])
        x[3] += adj[a]
        x[4] += vb[a]
    lignes = []
    for a, i, vbs, n_adj, n_vb in agr.values():
        lignes.append((a, i, vbs.most_common(1)[0][0] if vbs else "", n_adj, n_vb, n_adj / (n_adj + n_vb)))
    lignes.sort(key=lambda l: cle(V.L[l[1]]["lemme"] if l[1] else l[0]))
    n_a = sum(1 for l in lignes if l[5] > 0.5 and l[1])
    n_sans = sum(1 for l in lignes if not l[1])
    out = [f"{nb(len(lignes))} participes-adjectifs du LASLA (lemmes `ADJ` reliés à un hypolemme de LiLa). "
           f"{nb(n_a)} sont `ADJ` par défaut (plus de la moitié de leurs mots sont `ADJ` dans le LASLA), "
           f"{nb(len(lignes) - n_a)} sont `VERB` par défaut, dont {nb(n_sans)} parce que le Vocabularium n'a pas d'entrée d'adjectif "
           f"pour cette graphie (test 4).", "",
           "| Participe-adjectif | Identifiant | Verbe | Mots `ADJ` | Participes `VERB` | Part `ADJ` | Par défaut |",
           "|---|---|---|---:|---:|---:|---|"]
    for a, i, v, n_adj, n_vb, part in lignes:
        lem = V.L[i]["lemme"] if i else a
        out.append(f"| *{lem}* | {lien_id(i) if i else '—'} | *{v}* | {nb(n_adj)} | {nb(n_vb)} | "
                   f"{100*part:.0f} % | {'`VERB` (test 4)' if not i else '`ADJ`' if part > 0.5 else '`VERB`'} |")
    ecrire("lemmatisatio-participia.fr.md", "\n".join(out))
    print("participes-adjectifs", len(lignes), "ADJ par défaut", n_a)


# --- Correspondance avec LiLa (docs/lemmatisatio/lila.fr.md) ----------------------------------------------------
LILA = os.environ.get("LILA") or os.path.join(RACINE, ".cache", "lila")
# Lemma Bank (lila_db.sql.gz, CC BY-SA 4.0) et correspondance L&S → LiLa du CIRCSE (LewisShort.tar.gz,
# CC BY-NC-SA 4.0), téléchargées par scripts/telecharger.sh. La table complète reste dans .cache/lila.


def lignes_sql(chemin, tables):
    """(table, tuple) des INSERT d'un dump MariaDB gzippé, pour les tables demandées."""
    import gzip
    prefixes = {t: f"INSERT INTO `{t}` VALUES " for t in tables}
    with gzip.open(chemin, "rt", encoding="utf8") as f:
        for ligne in f:
            for t, p in prefixes.items():
                if ligne.startswith(p):
                    for r in tuples_sql(ligne[len(p):]):
                        yield t, r


def tuples_sql(s):
    i, n = 0, len(s)
    while i < n:
        if s[i] != "(":
            i += 1
            continue
        i += 1
        row = []
        while True:
            if s[i] == "'":
                j, buf = i + 1, []
                while True:
                    c = s[j]
                    if c == "\\":
                        buf.append(s[j + 1])
                        j += 2
                    elif c == "'" and s[j + 1] == "'":
                        buf.append("'")
                        j += 2
                    elif c == "'":
                        break
                    else:
                        buf.append(c)
                        j += 1
                row.append("".join(buf))
                i = j + 1
            else:
                j = i
                while s[j] not in ",)":
                    j += 1
                v = s[i:j]
                row.append(None if v == "NULL" else v)
                i = j
            if s[i] == ",":
                i += 1
                continue
            i += 1
            yield tuple(row)
            break


class LemmaBank:
    """Lemmes et hypolemmes de LiLa, indexés par clé de graphie."""
    TYPE_UPOS = {"POS_ADV": "ADV", "COMP_ADV": "ADV", "SUP_ADV": "ADV", "PRON": "PRON"}

    def __init__(self, chemin):
        self.L, self.H, self.depr = {}, {}, {}
        wr_l, wr_h = collections.defaultdict(set), collections.defaultdict(set)
        self.lemme_de = collections.defaultdict(set)      # hypolemme -> lemmes (lila:isHypolemma)
        self.bases = collections.defaultdict(set)          # lemme -> bases (lila:hasBase)
        self.membres = collections.defaultdict(set)        # base -> lemmes
        for t, r in lignes_sql(chemin, ["lemma", "ipolemma", "lemma_wr", "ipolemma_wr", "lemma_ipolemma",
                                        "deprecatedLemma", "lemma_base"]):
            if t == "lemma_base":
                self.bases[r[0]].add(r[1])
                self.membres[r[1]].add(r[0])
            elif t == "lemma":
                self.L[r[0]] = dict(fl=r[1] or "", gen=r[2] or "", label=r[5], upos=r[7])
            elif t == "ipolemma":
                self.H[r[0]] = dict(label=r[1], type=r[2], upos=self.TYPE_UPOS.get(r[2], "ADJ"))
            elif t == "lemma_wr":
                wr_l[r[0]].add(r[1])
            elif t == "ipolemma_wr":
                wr_h[r[0]].add(r[1])
            elif t == "lemma_ipolemma":
                self.lemme_de[r[1]].add(r[0])
            else:
                self.depr[r[0]] = (r[9], r[10])          # lemme déprécié -> (byLemma, byHypolemma)
        self.par_cle = collections.defaultdict(set)
        for i, d in self.L.items():
            for w in wr_l[i] | {d["label"]}:
                self.par_cle[cle(w)].add("lemma/" + i)
        for i, d in self.H.items():
            for w in wr_h[i] | {d["label"]}:
                self.par_cle[cle(w)].add("hypolemma/" + i)

    def noeud(self, n):
        g, i = n.split("/")
        return self.L[i] if g == "lemma" else self.H[i]

    def actuel(self, i):
        """Nœud actuel d'un identifiant de lemme de 2023 (un lemme déprécié renvoie à son remplaçant)."""
        if i in self.L:
            return "lemma/" + i
        bl, bh = self.depr.get(i, (None, None))
        return "lemma/" + bl if bl else ("hypolemma/" + bh if bh else None)

    def famille(self, base, sauf=(), nombre=6):
        """Quelques lemmes d'une base, pour qu'on puisse vérifier de quelle famille il s'agit."""
        noms = sorted({self.L[i]["label"] for i in self.membres.get(base, ()) if "lemma/" + i not in sauf})
        return ", ".join(f"*{x}*" for x in noms[:nombre]) + (" …" if len(noms) > nombre else "")

    def decrire(self, n):
        d = self.noeud(n)
        return f"{n} *{d['label']}* {d['upos']}" + (f" {d['fl']}" if d.get("fl") else "")


def ls_vers_lila(archive):
    """Article du Lewis & Short → tous les lemmes LiLa de sa forme canonique (correspondance du CIRCSE).

    Un article peut être relié à plusieurs lemmes : le Lewis & Short traite *tempus* « temps » et
    *tempus* « tempe » dans un seul article, que le CIRCSE relie aux deux nœuds."""
    import json
    import tarfile
    chemin = os.path.join(os.path.dirname(archive), "ls-lila.json")
    if os.path.exists(chemin) and os.path.getmtime(chemin) >= os.path.getmtime(archive):
        with open(chemin) as f:
            donnees = json.load(f)
        if donnees.get("version") == 2:
            return donnees["liens"]
    with tarfile.open(archive) as t:
        membre = next(m for m in t.getmembers() if m.name.endswith(".ttl") and "Lexicon" not in m.name)
        texte = t.extractfile(membre).read().decode("utf-8")
    out = {}
    for bloc in texte.split("\n\n"):
        m = re.match(r"\s*ls_lexical_entry:(n\d+)\b", bloc)
        if m:
            # Objets de ontolex:canonicalForm, jusqu'au « ; » ou au « . » qui clôt la propriété.
            objets = re.search(r"ontolex:canonicalForm\s+((?:<[^>]+>\s*,?\s*)+)", bloc)
            lemmes = re.findall(r"<http://lila-erc\.eu/data/id/lemma/(\d+)>", objets.group(1)) if objets else []
            if lemmes:
                out[m.group(1)] = lemmes
    with open(chemin, "w") as f:
        json.dump({"version": 2, "liens": out}, f)
    return out


LILA_COMPAT = {"ADJ": {"ADJ", "DET"}, "PRON": {"PRON", "DET"}, "ADV": {"ADV", "PART"}}  # le Vocabularium n'a ni DET ni PART
LILA_GENRE = {"Masc": "m", "Fem": "f", "Neut": "n"}
LILA_CONJ = {"1": "v1", "2": "v2", "3": "v3", "4": "v4", "3m": "v5", "irr": "v6"}
# Homonymes que ni la flexion ni le Lewis & Short ne départagent : base LiLa (famille de mots, lila:hasBase)
# que la norme attribue à l'entrée. Le choix se fait en lisant les familles, que la page générée affiche.
LILA_BASES = {
    "L070129": "1028",    # tempus « temps » : famille de tempero, temporarius, temporaneus
    "L070130": "3243",    # tempus « tempe » : famille réduite à tempus et à temporalis « des tempes »
    "L007430": "453",     # attingo « toucher » : famille de tango (contactus, contagio), non de tingo « teindre »
    "L074421": "3412",    # verum « broche » : famille de veru
    "L074422": "3411",    # verum « le vrai » : famille de verus (verax, veridicus)
    "L051447": "2574",    # pecus « bétail » (= pecus, oris) : famille de pecorinus, pecorosus
    "L015217": "219",     # collegium « collège » : famille de lego « choisir » (allego, collecta)
    "L010880": "629",     # calx « talon » : famille de calco (calcar, calcatio)
    "L010881": "628",     # calx « chaux » : famille de calcaria, calcarius
    "L050814": "2547",    # parma « petit bouclier » : famille de parmatus
    "L041059": "2130",    # Lucanus « de Lucanie » : famille de Lucania
    "L041061": "233",     # lucanus « avant le jour » : famille de antelucanus
    "L063567": "3015",    # scrupulus « petite pierre pointue » : famille de scrupus, scrupulosus
    "L009951": "559",     # bucula « génisse » : famille de bos
    "L036694": "1249",    # insipio « n'être pas dans son bon sens » : famille de desipio, insipiens
    "L015655": "926",     # commeto « aller souvent » : famille de commeo
    "L016532": "972",     # conditum « vin aromatisé » : famille de condio
    "L027203": "1014",    # exsolesco « se désaccoutumer » : famille de soleo (insolens)
    "L029327": "1632",    # frivusculum « petite bagatelle » : famille de frivolus
    "L040294": "156",     # libraria « fileuse en chef » : famille de libra
    "L040295": "2088",    # libraria « copiste ; librairie » : famille de liber « livre »
    "L043339": "2226",    # mellina « hydromel » : famille de mel
    "L044097": "2256",    # miliarium « borne milliaire » : famille de mille
    "L050433": "2519",    # panicula « panicule ; tumeur » : famille de panus
    "L071815": "3291",    # totus « tout entier » : famille de totalis
    "L071816": "3305",    # totus « si grand » : famille de tot
    "L014468": "860",     # claudo « fermer » : famille de clausa, circumcludo (non claudus « boiteux »)
    "L011635": "686",     # cardo « gond, pivot » : famille de cardinalis, cardineus
    "L059668": "2850",    # ratis « radeau » : famille de ratiaria, ratiarius
    "L039479": "2022",    # latex « cachette » : famille de lateo (latebra, delitisco)
    "L029301": "1630",    # frigo « griller » : famille de frixorium, confrigo
    "L040539": "1393",    # limo « limer » : famille de lima (delimo, elimatio)
    "L054373": "2647",    # pistrix « boulangère » : famille de pinso, pinsitor
    "L055038": "2693",    # polygonium « renouée » : famille de polygonos (la plante)
    "L055039": "2694",    # polygonium « polygone » : famille de polygonus, polygona
    "L008161": "496",     # Bacchius « de Bacchus » : famille de baccho, bacchatio
    # Le CIRCSE relie l'article du Lewis & Short au mauvais homonyme : la base l'emporte sur lui.
    "L023265": "1317",    # dolium « jarre » : famille de doliarium, doliolum (le CIRCSE donne le nœud de doleo)
    "L023266": "975",     # dolium « chagrin » (= dolor) : famille de doleo, dolor
    "L028132": "",        # feralis « funèbre » : nœud sans base (le CIRCSE donne celui de ferus)
    "L028133": "1371",    # feralis « sauvage » : famille de ferus, fera, ferinus
    "L029347": "1634",    # frons « feuillage » : famille de frondeo, frondosus (le CIRCSE donne celui de bifrons)
    "L029348": "1635",    # frons « front » : famille de bifrons, frontale
    "L011188": "664",     # canna « roseau » : famille de cannetum, canniciae, cannula (le CIRCSE donne l'autre nœud)
    "L011189": "663",     # canna « bidon, cruche » : famille de canale, cannatus
}
# Nœud choisi à la main, avant le CIRCSE : homonymes de même base, que seul l'usage du LASLA départage, et liens
# du CIRCSE vers un autre mot.
LILA_NOEUDS = {
    "L049208": "lemma/115142",   # oppugno « attaquer, assiéger » : le nœud des 173 mots du LASLA (César, Tite-Live)
    "L059366": "lemma/121320",   # quisque : le CIRCSE relie l'article du Lewis & Short au nœud de quis
}
LILA_CLASSES = [
    ("lemme", "un seul lemme LiLa de même graphie et de même catégorie"),
    ("flexion", "plusieurs lemmes, un seul de même flexion (déclinaison, genre, conjugaison)"),
    ("circse", "plusieurs lemmes, départagés par la correspondance Lewis & Short → LiLa du CIRCSE"),
    ("base", "plusieurs lemmes, départagés par la famille de mots (base LiLa) que la norme attribue à l'entrée"),
    ("elimination", "plusieurs lemmes, départagés par élimination (l'homonyme a pris l'autre nœud)"),
    ("lasla", "plusieurs lemmes, dont un seul est relié par le LASLA au lemme de même graphie"),
    ("manuel", "plusieurs lemmes, nœud choisi à la main (usage du LASLA, lien erroné du CIRCSE)"),
    ("double", "entrée de deux catégories (ADV et ADP) : un lemme LiLa pour chacune"),
    ("hypolemme", "pas de lemme, mais un hypolemme de même catégorie (LD-8)"),
    ("categorie", "même graphie, mais dans une autre catégorie seulement"),
    ("ambigu", "plusieurs lemmes que rien ne départage"),
    ("absent", "aucun nœud de même graphie"),
]


def lila_morpho(e, d):
    """La flexion de l'entrée e est-elle celle du lemme LiLa d ? (None : rien à comparer)"""
    fl, ok = d["fl"], []
    if e["upos"] in ("NOUN", "PROPN") and e["decl"]:
        ok.append(fl.startswith("n" + e["decl"]))
    if e["upos"] in ("NOUN", "PROPN") and e["genre"] in LILA_GENRE and d["gen"] in ("m", "f", "n"):
        ok.append(LILA_GENRE[e["genre"]] == d["gen"])
    if e["upos"] == "ADJ" and e["decl"] in ("1", "2"):
        ok.append(fl.startswith("n6" if e["decl"] == "1" else "n7"))
    if e["upos"] == "VERB" and e["conj"] in LILA_CONJ:
        ok.append(fl.startswith(LILA_CONJ[e["conj"]]))
    return all(ok) if ok else None


def lila(V, lasla):
    """Apparie chaque entrée « lemme » du Vocabularium avec un nœud de la Lemma Bank de LiLa."""
    sql, archive = os.path.join(LILA, "lila_db.sql.gz"), os.path.join(LILA, "LewisShort.tar.gz")
    if not (os.path.exists(sql) and os.path.exists(archive)):
        print("LiLa absent de", LILA, ": lancer scripts/telecharger.sh")
        return

    def nb(n):
        return f"{n:,}".replace(",", " ")
    B = LemmaBank(sql)
    ls = ls_vers_lila(archive)
    articles = collections.defaultdict(list)    # entrée -> articles entiers du L&S dont la vedette est le mot
    with open(os.path.join(VOC, "vedettes.tsv"), encoding="utf8") as f:
        lignes = [l for l in f if not l.startswith("#")]
    for r in csv.DictReader(lignes, delimiter="\t"):
        if r["dico"] == "ls" and r["id"] in V.L and "." not in r["unite"] and \
                (r["role"] == "principale" or r["type"] == "doublon") and cle(r["vedette"]) == cle(V.L[r["id"]]["lemme"]):
            articles[r["id"]].append(r["unite"])

    res = {}        # entrée -> [classe, nœuds candidats, nœud retenu, nœud du CIRCSE]
    for i, e in V.L.items():
        if e["entree"] != "lemme":
            continue
        cands = B.par_cle.get(cle(e["lemme"]), set())
        ups = {u for u in e["upos"].split(",") if u}
        compat = set().union(*(LILA_COMPAT.get(u, {u}) for u in ups)) if ups else None
        ok = sorted(n for n in cands if compat is None or B.noeud(n)["upos"] in compat)
        lem = [n for n in ok if n.startswith("lemma/")]
        hyp = [n for n in ok if n.startswith("hypolemma/")]
        # Nœuds que le CIRCSE donne aux articles du Lewis & Short de l'entrée (parfois plusieurs : *tempus*).
        circ = sorted({c for a in articles[i] for c in map(B.actuel, ls.get(a, [])) if c})
        if not cands:
            res[i] = ["absent", [], None, circ]
        elif len(lem) == 1:
            res[i] = ["lemme", lem, lem[0], circ]
        elif lem:
            bons = [n for n in lem if lila_morpho(e, B.noeud(n)) is not False]
            if len(bons) == 1:
                res[i] = ["flexion", lem, bons[0], circ]
            elif i in LILA_BASES and len(pris := [n for n in (bons or lem) if n.startswith("lemma/") and (
                    LILA_BASES[i] in B.bases[n.split("/")[1]] if LILA_BASES[i] else not B.bases[n.split("/")[1]])]) == 1:
                # Choix de la norme d'après la famille de mots (« » : le seul candidat sans famille).
                res[i] = ["base", lem, pris[0], circ]
            elif LILA_NOEUDS.get(i) in lem:
                res[i] = ["manuel", lem, LILA_NOEUDS[i], circ]
            elif len(pris := [n for n in (bons or lem) if n in circ]) == 1 and "," not in e["upos"]:
                res[i] = ["circse", lem, pris[0], circ]
            elif "," in e["upos"] and all(len(par := [n for n in lem if B.noeud(n)["upos"] in LILA_COMPAT.get(u, {u})]) == 1
                                          for u in sorted(ups)):
                # Entrée de deux catégories (*super* ADV et ADP) : un nœud par catégorie, choisi d'après l'UPOS du mot.
                res[i] = ["double", lem, " ".join(f"{u}:{[n for n in lem if B.noeud(n)['upos'] in LILA_COMPAT.get(u, {u})][0]}"
                                                  for u in sorted(ups)), circ]
            else:
                res[i] = ["ambigu", bons or lem, None, circ]
        elif hyp:
            res[i] = ["hypolemme", hyp, hyp[0] if len(hyp) == 1 else None, circ]
        else:
            res[i] = ["categorie", sorted(cands), None, circ]
    # Élimination : dans un groupe d'homonymes (même clé, même UPOS), la seule entrée ambiguë reçoit le seul
    # candidat qu'aucune autre entrée du groupe n'a pris.
    groupes = collections.defaultdict(list)
    for i in res:
        groupes[(cle(V.L[i]["lemme"]), V.L[i]["upos"])].append(i)

    def noeuds(r):
        return [x.split(":")[-1] for x in r[2].split()] if r[2] else []

    def eliminer():
        for g in groupes.values():
            reste = [i for i in g if res[i][0] == "ambigu"]
            pris = {n for i in g for n in noeuds(res[i])}
            if len(reste) == 1 and pris:
                libres = [n for n in res[reste[0]][1] if n not in pris]
                if len(libres) == 1:
                    res[reste[0]][0], res[reste[0]][2] = "elimination", libres[0]
    eliminer()
    # Usage du LASLA : la seule entrée ambiguë d'un groupe reçoit le seul candidat que le LASLA relie à un lemme de
    # même graphie, s'il n'est retenu par aucune autre entrée (le *scena* « hache » ne prend pas le nœud de *scaena*).
    retenus = {n for r in res.values() for n in noeuds(r)}
    for g in groupes.values():
        reste = [i for i in g if res[i][0] == "ambigu"]
        if len(reste) == 1:
            i = reste[0]
            usage = LASLA_LILA.get(cle(V.L[i]["lemme"]), {})
            utilises = [n for n in res[i][1] if usage.get(n) and n not in retenus]
            if len(utilises) == 1:
                res[i][0], res[i][2] = "lasla", utilises[0]
                retenus.add(utilises[0])
    eliminer()

    # Pondération par l'usage du LASLA : (clé du lemme, UPOS) → entrées de même clé et de même UPOS.
    par_cle = collections.defaultdict(list)
    for i in res:
        for u in V.L[i]["upos"].split(","):
            par_cle[(cle(V.L[i]["lemme"]), u)].append(i)
    poids, couvert, total = collections.Counter(), 0, 0
    proches = {"AUX": ["VERB"], "DET": ["ADJ", "PRON"], "PART": ["ADV"], "CCONJ": ["CCONJ", "ADV"],
               "SCONJ": ["SCONJ", "ADV"]}
    freq = collections.Counter()
    for (forme, upos, lemme), n in (lasla or {}).items():
        freq[(cle(lemme), upos)] += n
    for (k, u), n in freq.items():
        total += n
        ids = next((par_cle[(k, p)] for p in proches.get(u, [u]) if par_cle.get((k, p))), [])
        if ids:
            couvert += n
            for i in ids:
                poids[i] += n / len(ids)

    with open(os.path.join(LILA, "vocabularium-lila.tsv"), "w", encoding="utf8") as f:
        f.write("id\tlemme\tupos\tclasse\tnoeud\tcandidats\tcircse\tlemme_de_l_hypolemme\n")
        for i, (c, cands, n, circ) in res.items():
            sup = " ".join(sorted("lemma/" + x for x in B.lemme_de.get(n.split("/")[1], ()))) \
                if n and n.startswith("hypolemma/") else ""
            f.write(f"{i}\t{V.L[i]['lemme']}\t{V.L[i]['upos']}\t{c}\t{n or ''}\t{' '.join(cands)}\t{' '.join(circ)}\t{sup}\n")

    par_classe = collections.Counter(c for c, *_ in res.values())
    pond = collections.Counter()
    for i, (c, *_ ) in res.items():
        pond[c] += poids[i]
    out = [f"{nb(len(B.L))} lemmes et {nb(len(B.H))} hypolemmes dans la Lemma Bank ; {nb(len(res))} entrées "
           f"de type `lemme` dans le Vocabularium.", ""]
    if couvert:
        out += [f"Pondération : {nb(total)} mots du LASLA, dont {nb(couvert)} ({100*couvert/total:.1f} %) ont pour "
                "lemme une entrée du Vocabularium de même graphie et de même catégorie.", ""]
    out += ["| Classe | Définition | Entrées | Part | Mots du LASLA |", "|---|---|---:|---:|---:|"]
    for c, d in LILA_CLASSES:
        p = f"{100*pond[c]/couvert:.1f} %" if couvert else "—"
        out.append(f"| {c} | {d} | {nb(par_classe[c])} | {100*par_classe[c]/len(res):.1f} % | {p} |")
    # Contrôle : là où l'appariement par graphie a déjà tranché, la correspondance du CIRCSE dit-elle la même chose ?
    ctrl = [(n, circ[0]) for c, _, n, circ in res.values() if c in ("lemme", "flexion") and len(circ) == 1]
    accord = sum(1 for n, circ in ctrl if n == circ)
    multiples = [i for i, r in res.items() if len(r[3]) > 1]
    if ctrl:
        out += ["", f"Contrôle : là où la graphie et la flexion suffisent et où le CIRCSE relie l'article du Lewis & Short "
                f"à un seul lemme, les deux méthodes donnent le même lemme dans {nb(accord)} cas sur {nb(len(ctrl))} "
                f"({100*accord/len(ctrl):.1f} %)."]
    out += ["", f"Le CIRCSE relie à plusieurs lemmes LiLa les articles du Lewis & Short de {nb(len(multiples))} entrées "
            "(un seul article *tempus* pour « temps » et « tempe ») ; ces liens ne départagent que si un seul "
            "des nœuds est candidat."]
    types = collections.Counter(B.noeud(n)["type"] for c, _, n, _ in res.values() if c == "hypolemme" and n)
    out += ["", "Hypolemmes par type : " + ", ".join(f"`{t}` {nb(v)}" for t, v in types.most_common()) + "."]
    cats = collections.Counter((V.L[i]["upos"], ",".join(sorted({B.noeud(n)["upos"] for n in r[1]})))
                               for i, r in res.items() if r[0] == "categorie")
    out += ["", "Catégories divergentes (Vocabularium → LiLa) : " +
            ", ".join(f"{a} → {b} {nb(v)}" for (a, b), v in cats.most_common(8)) + "."]
    amb = sorted((i for i, r in res.items() if r[0] == "ambigu"), key=lambda i: (-poids[i], cle(V.L[i]["lemme"])))
    out += ["", "### Entrées ambiguës", "",
            f"{nb(len(amb))} entrées, de la plus fréquente dans le LASLA à la moins fréquente.", "",
            "| Entrée | Lemme | UPOS | Mots du LASLA | Candidats LiLa |", "|---|---|---|---:|---|"]
    for i in amb:
        out.append(f"| `{i}` | *{V.L[i]['lemme']}* | {V.L[i]['upos']} | {nb(round(poids[i]))} | "
                   + "<br>".join(B.decrire(n) for n in res[i][1]) + " |")
    for i, b in LILA_BASES.items():
        if i not in res or res[i][0] != "base":
            print(f"LILA_BASES : {i} ({V.L[i]['lemme'] if i in V.L else '?'}) n'est pas départagé par la base {b}")
    par_base = sorted((i for i, r in res.items() if r[0] == "base"), key=lambda i: cle(V.L[i]["lemme"]))
    out += ["", "### Entrées départagées par la base", "",
            "Pour ces homonymes, la norme indique la base LiLa (la famille de mots) de chaque entrée. Les familles "
            "sont citées pour qu'on puisse vérifier le choix.", "",
            "| Entrée | Lemme | Glose | Nœud retenu | Sa famille | Autres candidats |", "|---|---|---|---|---|---|"]
    for i in par_base:
        n = res[i][2]
        out.append(f"| `{i}` | *{V.L[i]['lemme']}* | {echapper(V.L[i].get('glose_fr', ''))} | {n} ({'base ' + LILA_BASES[i] if LILA_BASES[i] else 'sans base'}) | "
                   f"{B.famille(LILA_BASES[i], sauf=res[i][1]) if LILA_BASES[i] else '—'} | "
                   + "<br>".join(f"{c} (base {', '.join(sorted(B.bases[c.split('/')[1]])) or '—'})"
                                 for c in res[i][1] if c != n) + " |")
    # Nœuds pris par plusieurs entrées : les graphies d'un même mot ont été fondues au Vocabularium (décision 119
    # d'adnotationes-latinae) ; il reste des homonymes que LiLa réunit sous un seul lemme.
    par_noeud = collections.defaultdict(list)
    for i, r in res.items():
        for n in noeuds(r):
            par_noeud[n].append(i)
    partages = sorted((n for n, ids in par_noeud.items() if len(ids) > 1), key=lambda n: cle(V.L[par_noeud[n][0]]["lemme"]))
    out += ["", "### Homonymes que LiLa confond", "",
            f"{nb(len(partages))} nœuds de LiLa sont pris par plusieurs entrées du Vocabularium "
            f"({nb(sum(len(par_noeud[n]) for n in partages))} entrées). Les graphies d'un même mot ont été fondues au "
            "Vocabularium (décision 119 d'adnotationes-latinae) ; restent des mots distincts que LiLa réunit : "
            "homonymes, noms propres de référents différents, paires majuscule / minuscule, formations voisines. "
            "Pour eux, `LiLa=` ne distingue pas ce que `Lemme=` distingue.", "",
            "| Nœud | Entrées |", "|---|---|"]
    for n in partages:
        out.append(f"| {B.decrire(n)} | " + "<br>".join(
            f"`{i}` *{V.L[i]['lemme']}* {V.L[i]['upos']} « {echapper(V.L[i].get('glose_fr', ''))} »" for i in par_noeud[n]) + " |")
    abs_circ = [i for i, r in res.items() if r[0] == "absent" and r[3]]
    out += ["", "### Entrées absentes que le CIRCSE relie à LiLa", "",
            f"{nb(len(abs_circ))} entrées n'ont aucun nœud de même graphie, mais l'article du Lewis & Short qui "
            "porte leur vedette est relié à un lemme LiLa. Ce sont des formes fléchies prises pour des lemmes "
            "(*abambulantes* pour *abambulo*), des variantes de graphie, ou des erreurs de la correspondance.", "",
            "| Entrée | Lemme | UPOS | Lemmes LiLa du CIRCSE |", "|---|---|---|---|"]
    for i in sorted(abs_circ, key=lambda i: cle(V.L[i]["lemme"])):
        out.append(f"| `{i}` | *{V.L[i]['lemme']}* | {V.L[i]['upos']} | {'<br>'.join(B.decrire(n) for n in res[i][3])} |")
    ecrire("lemmatisatio-lila.fr.md", "\n".join(out))
    print("LiLa :", dict(par_classe), f"contrôle {accord}/{len(ctrl)}, liens multiples {len(multiples)}")


def echapper(s):
    return s.replace("|", "\\|")


def lettre(s):
    c = cle(s)[:1]
    return c if c and c.isalpha() and c in "abcdefghilmnopqrstuxyz" else ("k" if c == "k" else "autres")


LETTRES = list("abcdefghiklmnopqrstuxyz") + ["autres"]


def ecrire(nom, texte):
    with open(os.path.join(GENERES, nom), "w", encoding="utf8") as f:
        f.write(texte.rstrip() + "\n")


def lien_id(i):
    return f"`{i}`" if i else "—"


def main():
    if not os.path.exists(os.path.join(VOC, "lemmes.tsv")):
        sys.exit(f"Vocabularium introuvable dans {VOC}")
    V = Vocabularium(VOC)
    global DC
    DC = DuCange(DUCANGE)
    data = lire_treebanks()
    tbs = [t for t in ORDRE_TB if t in data]

    # 1. Résolution de chaque (forme, UPOS, lemme) ; agrégats.
    cache = {}
    par_lemme = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))  # (norm,upos)->tb->lemme
    par_forme = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))  # (cle forme,upos)->tb->cle lemme
    mesures = {tb: collections.Counter() for tb in tbs}
    regles = collections.Counter()
    exemple = {}
    ids = collections.defaultdict(collections.Counter)   # lemme publié autrement que son entrée → identifiants
    for tb in tbs:
        for (forme, upos, lemme), n in data[tb].items():
            cle_c = (lemme, forme if forme[:1].isupper() else forme.lower(), upos)
            if cle_c not in cache:
                gs = GENRES.get((forme, upos, lemme))
                cache[cle_c] = normatif(V, lemme, forme, upos, gs.most_common(1)[0][0] if gs else None)
            lem, i, regle = cache[cle_c]
            m = mesures[tb]
            m["mots"] += n
            if i in V.L and lem != V.L[i]["lemme"] and regle in ("LS-3", "LS-4", "LS-10", "LP-7", "LV-1", "LN-4", "LA-2", "LA-3"):
                ids[(lem, upos)][i] += n
            m["lemmes"] += 0
            if regle in ("LX-8", "LE-7"):
                m["hors"] += n
                lem_aff = None
            else:
                lem_aff = lem
                if lemme == lem:
                    m["identique"] += n
                elif cle(lemme) == cle(lem):
                    m["graphie"] += n          # écart de u/v, i/j, casse seulement
                else:
                    m["autre"] += n
            regles[regle] += n
            par_lemme[(lem_aff or ("∅ " + lem + ("\t" + i if i else "")), upos)][tb][lemme] += n
            par_forme[(cle(forme), upos)][tb][cle(lemme)] += n
            exemple.setdefault((tb, cle(forme), upos, cle(lemme)), cle_c)
    for tb in tbs:
        m = mesures[tb]
        m["types"] = len({l for (_, _, l) in data[tb]})

    # 2. Mesures.
    out = ["| Treebank | Mots (hors ponctuation) | Lemmes distincts | Lemme déjà normatif | Écart de graphie seule "
           "(u/v, i/j, casse) | Autre lemme | Hors Vocabularium |", "|---|---:|---:|---:|---:|---:|---:|"]
    for tb in tbs:
        m = mesures[tb]
        tot = m["mots"] or 1
        out.append(f"| {tb} | {m['mots']:,} | {m['types']:,} | {100*m['identique']/tot:.1f} % | "
                   f"{100*m['graphie']/tot:.1f} % | {100*m['autre']/tot:.1f} % | {100*m['hors']/tot:.1f} % |"
                   .replace(",", " "))
    ecrire("lemmatisatio-mensurae.fr.md", "\n".join(out))

    # 3. Dissensus : formes (clé, UPOS) que deux treebanks au moins lemmatisent différemment (lemme majoritaire).
    lignes = []
    for (kf, upos), v in par_forme.items():
        if len(v) < 2:
            continue
        tops = {tb: c.most_common(1)[0][0] for tb, c in v.items()}
        if len(set(tops.values())) < 2:
            continue
        n = sum(sum(c.values()) for c in v.values())
        if n < 3:
            continue
        # lemme normatif de la forme : celui du premier lemme rencontré qui se résout
        votes = collections.Counter()   # une voix par treebank (son lemme majoritaire), puis les occurrences
        occ = collections.Counter()
        for tb, c in v.items():
            r = cache[exemple[(tb, kf, upos, c.most_common(1)[0][0])]]
            if r[0]:
                votes[r] += 1
            for lk, nn in c.items():
                r = cache[exemple[(tb, kf, upos, lk)]]
                if r[0]:
                    occ[r] += nn
        norm = max(votes, key=lambda r: (votes[r], occ[r])) if votes else None
        lignes.append((n, kf, upos, tops, norm))
    lignes.sort(key=lambda x: (-x[0], x[1]))
    out = ["| Forme | UPOS | Occ. | " + " | ".join(tbs) + " | Lemme normatif |",
           "|---|---|---:|" + "---|" * len(tbs) + "---|"]
    for n, kf, upos, tops, norm in lignes:
        cells = []
        for tb in tbs:
            cells.append(f"*{echapper(tops[tb])}*" if tb in tops else "")
        nl = f"**{echapper(norm[0])}** {lien_id(norm[1])} ({norm[2]})" if norm and norm[0] else "à trancher (LX-8)"
        out.append(f"| *{kf}* | {upos} | {n} | " + " | ".join(cells) + f" | {nl} |")
    ecrire("lemmatisatio-dissensus.fr.md",
           f"{len(lignes)} formes (clé u/i, en minuscules) dont le lemme majoritaire diffère entre au moins deux "
           "treebanks, sur au moins 3 occurrences. Les lemmes des treebanks sont donnés ramenés en u/i.\n\n"
           + "\n".join(out))

    # 4. Lexique : chaque lemme normatif (ou hors Vocabularium) avec les lemmes des treebanks.
    pages = collections.defaultdict(list)
    for (lem, upos), v in par_lemme.items():
        hors = lem.startswith("∅ ")
        tot = sum(sum(c.values()) for c in v.values())
        cells = []
        for tb in tbs:
            if tb in v:
                cells.append(", ".join(f"{echapper(l)} {c}" for l, c in v[tb].most_common(3)))
            else:
                cells.append("")
        i = ""
        if not hors:
            cand = V.par_lemme.get(lem, [])
            cand = [c for c in cand if groupe(V.L[c]["upos"]) == groupe(upos)] or cand
            i = cand[0] if len(cand) == 1 else (",".join(cand[:3]) if cand else "")
            if (lem, upos) in ids:
                i = ids[(lem, upos)].most_common(1)[0][0]
        if hors:
            l, _, dc = lem[2:].partition("\t")
            nom = (f"**{echapper(l)}** (LE-7, Du Cange : {dc[8:]})" if dc
                   else f"**{echapper(l)}** (LX-8, hors Vocabularium)")
        else:
            nom = f"**{echapper(lem)}**"
        pages[lettre(lem[2:].split("\t")[0] if hors else lem)].append(
            (cle(lem), lem, f"| {nom} | {upos} | {('`'+i+'`') if i else '—'} | {tot} | " + " | ".join(cells) + " |"))
    for L in LETTRES:
        rows = sorted(pages.get(L, []))
        tete = ["| Lemme normatif | UPOS | Lemme= | Occ. | " + " | ".join(tbs) + " |",
                "|---|---|---|---:|" + "---|" * len(tbs)]
        ecrire(f"lemmatisatio-lexicon-{L}.fr.md",
               f"{len(rows)} entrées.\n\n" + "\n".join(tete + [r[2] for r in rows]) if rows else "Aucune entrée.")

    # 5. Graphies et formes de renvoi.
    pages = collections.defaultdict(dict)
    for r in V.renvois:
        i = V.publie(r["id"])
        e = V.L[i]
        g = sans_quantites(r["vedette"])
        if cle(g) == cle(e["lemme"]) and r["type"] == "graphie" and g.lower() == e["lemme"].lower():
            continue
        k = (cle(g), g, e["lemme"], i)
        pages[lettre(g)].setdefault(k, set()).add((r["type"], r["dico"]))
    for L in LETTRES:
        rows = sorted(pages.get(L, {}).items())
        out = ["| Graphie ou forme du texte | Lemme normatif | Lemme= | Nature | Type de renvoi (dictionnaire) |",
               "|---|---|---|---|---|"]
        for (k, g, lem, i), types in rows:
            t = ", ".join(sorted(f"{a} ({b})" for a, b in types))
            out.append(f"| *{echapper(g)}* | **{echapper(lem)}** | `{i}` | {echapper(V.L[i]['nature'])} | {t} |")
        ecrire(f"lemmatisatio-graphiae-{L}.fr.md", f"{len(rows)} renvois.\n\n" + "\n".join(out))

    # 6. Homonymes.
    groupes = collections.defaultdict(list)
    for i, r in V.L.items():
        if r["homonyme"] and r["entree"] in ("lemme", "locution", "degré"):
            groupes[r["lemme"]].append(r)
    pages = collections.defaultdict(list)
    for lem, rs in groupes.items():
        if len(rs) < 2:
            continue
        rs.sort(key=lambda r: int(r["homonyme"]))
        for r in rs:
            pages[lettre(lem)].append((cle(lem), lem, int(r["homonyme"]),
                                       f"| **{echapper(lem)}** | {r['homonyme']} | `{r['id']}` | {r['upos'] or '—'} | "
                                       f"{echapper(r['nature'])} | {echapper(r['enonce'])} | {echapper(r['glose_fr'])} |"))
    n_groupes = sum(1 for rs in groupes.values() if len(rs) > 1)
    for L in LETTRES:
        rows = sorted(pages.get(L, []))
        out = ["| Lemme | N° | Lemme= | UPOS | Nature | Énoncé | Sens |", "|---|---:|---|---|---|---|---|"]
        ecrire(f"lemmatisatio-homonyma-{L}.fr.md", f"{len(rows)} lemmes.\n\n" + "\n".join(out + [r[3] for r in rows]))

    # 7. Lemmes traités dans l'article d'un autre (sous-lemmes du Lewis & Short).
    lasla = subordinata(V, data, tbs, cache)

    # 8. Correspondance avec la Lemma Bank de LiLa (docs/lemmatisatio/lila.fr.md).
    lila(V, lasla)

    # 9. Catégorie des mots invariables (docs/lemmatisatio/categoriae.fr.md).
    categoriae(tbs)

    print(f"Du Cange : {DC.n} vedettes")
    print(f"Vocabularium : {len(V.L)} lemmes, {len(V.renvois)} renvois, {n_groupes} groupes d'homonymes")
    print("Règles appliquées :", dict(regles.most_common()))
    for tb in tbs:
        print(tb, dict(mesures[tb]))


EX_LASLA = collections.defaultdict(collections.Counter)  # (classe, lemme propre ?) -> (lemme LASLA, normatif) -> n

CLASSES_SUB = [  # (UPOS du sous-lemme, UPOS de l'article) -> classe
    (("ADV", "ADJ"), "adverbe tiré d'un adjectif", "*acerbe* < *acerbus*, *absurde* < *absurdus*, *similiter* < *similis*"),
    (("ADV", "VERB"), "adverbe tiré d'un participe", "*docte* < *doceo*, *absolute* < *absolvo*"),
    (("ADJ", "VERB"), "participe-adjectif", "*abditus* < *abdo*, *praedictus* < *praedico*"),
    (("NOUN", "ADJ"), "adjectif substantivé", "*bonum* < *bonus*, *abortivum* < *abortivus*"),
    (("NOUN", "VERB"), "participe ou gérondif substantivé", "*acceptum* < *accipio*"),
    (("NOUN", "NOUN"), "nom dérivé d'un nom", "*abbatissa* < *abbas*"),
    (("ADJp", "PROPNp"), "adjectif tiré d'un nom propre", "*Romanus* < *Roma*"),
    (("PROPNp", "PROPNp"), "nom propre tiré d'un nom propre", "*Abantiades* < *Abas*"),
]


def subordinata(V, data, tbs, cache):
    """Mesures du chapitre « Lemmes traités dans l'article d'un autre » (LD)."""
    def nb(n):
        return f"{n:,}".replace(",", "\u202f")
    princ, ved, par_unite = {}, {}, collections.defaultdict(list)
    gaff_sub = 0
    with open(os.path.join(VOC, "vedettes.tsv"), encoding="utf8") as f:
        lignes = [l for l in f if not l.startswith("#")]
    for r in csv.DictReader(lignes, delimiter="\t"):
        if r["role"] != "principale" or r["id"] not in V.L:
            continue
        if r["dico"] == "ls":
            princ[r["id"]] = r["unite"]
            ved[r["id"]] = r["vedette"]
            par_unite[r["unite"]].append(r["id"])
        elif r["dico"] == "gaffiot" and "." in r["unite"]:
            gaff_sub += 1
    lemmes = [i for i, r in V.L.items() if r["entree"] in ("lemme", "locution", "degré")]
    def ailleurs(i):
        """Mot défini dans l'article d'un autre sans sous-lemme : la vedette principale est celle d'un autre lemme."""
        kv = cle(ved[i])
        return kv != cle(V.L[i]["lemme"]) and any(cle(V.L[j]["lemme"]) == kv for j in par_unite[princ[i]] if j != i)
    art = [i for i in lemmes if i in princ and "." not in princ[i] and not ailleurs(i)]
    sub_s = [i for i in lemmes if i in princ and "." in princ[i]]
    sub_r = [i for i in lemmes if i in princ and "." not in princ[i] and ailleurs(i)]
    sub = sub_s + sub_r
    hors_ls = [i for i in lemmes if i not in princ]

    def u(r):
        return (r["upos"] or "?").split(",")[0] + ("p" if r["propre"] == "oui" else "")

    def tete(i):
        cands = [j for j in par_unite.get(princ[i].split(".")[0], []) if j != i]
        if not cands:
            return None
        k = cle(V.L[i]["lemme"])
        def pref(j):
            kj = cle(V.L[j]["lemme"])
            n = 0
            while n < min(len(k), len(kj)) and k[n] == kj[n]:
                n += 1
            propre_art = cle(ved[j]) == cle(V.L[j]["lemme"])   # le mot même de l'article
            return (not propre_art, -n, u(V.L[j]) == "INTJ", j)
        return min(cands, key=pref)

    classe = {}
    for i in sub:
        j = tete(i)
        classe[i] = (u(V.L[i]), u(V.L[j]) if j else "-")
    subset = set(sub)
    # treebanks
    tok = collections.defaultdict(collections.Counter)
    attest = collections.Counter()
    def compter(tb, ud=True):
        for (forme, upos, lemme), n in data[tb].items():
            lem, i, regle = cache[(lemme, forme if forme[:1].isupper() else forme.lower(), upos)]
            m = tok[tb]
            m["mots"] += n
            if i in subset:
                m["sub"] += n
                if tb != "LASLA":
                    attest[i] += n
                j = tete(i)
                if j and cle(lemme) == cle(V.L[j]["lemme"]) and cle(lemme) != cle(lem):
                    m["sub_tete"] += n
            if upos == "ADV" and i in subset and classe[i][1] in ("ADJ", "VERB"):
                if cle(lemme) == cle(lem):
                    m["adv_propre"] += n
                else:
                    m["adv_base"] += n
            np_ = PARTICIPES[tb].get((forme, upos, lemme), 0)
            if np_:
                vb = any((V.L[x]["upos"] or "").startswith("VERB") for _, x in V.par_cle.get(cle(lemme), []))
                if vb and cle(lemme) != cle(forme):
                    m["part_verbe"] += np_
                else:
                    m["part_propre"] += np_
            if tb == "LASLA" and i in subset and m is not None:
                EX_LASLA[(classe[i], cle(lemme) == cle(lem))][(lemme, lem)] += n
    for tb in tbs:
        compter(tb)
    out = []
    out.append(f"| Lemmes du Vocabularium | Nombre | Part |\n|---|---:|---:|")
    tot = len(lemmes)
    for lib, n in (("vedette principale du Lewis & Short = un article", len(art)),
                   ("vedette principale du Lewis & Short = un sous-lemme dans l'article d'un autre mot", len(sub_s)),
                   ("vedette principale du Lewis & Short = l'article d'un autre mot, sans sous-lemme (renvoi « v. »)", len(sub_r)),
                   ("absents du Lewis & Short (Gaffiot ou Georges seuls)", len(hors_ls))):
        out.append(f"| {lib} | {nb(n)} | {100*n/tot:.1f} % |")
    out.append(f"| total (lemmes, locutions, degrés) | {nb(tot)} | 100 % |")
    out.append("")
    out.append(f"Le Gaffiot traite de son côté {nb(gaff_sub)} de ces lemmes dans l'article d'un autre (sous-lemme « || »).")
    out.append("")
    out.append("| Classe (sous-lemme < article) | Sous-lemmes | Attestés dans UD | Mots dans UD | Exemples |")
    out.append("|---|---:|---:|---:|---|")
    vus = set()
    for (k, lib, exs) in CLASSES_SUB:
        ids = [i for i in sub if classe[i] == k]
        vus.update(ids)
        at = [i for i in ids if attest[i]]
        out.append(f"| {lib} | {nb(len(ids))} | {nb(len(at))} | {nb(sum(attest[i] for i in at))} | {exs} |")
    reste = [i for i in sub if i not in vus]
    at = [i for i in reste if attest[i]]
    print("Sous-lemmes « autres » les plus fréquents :", ", ".join(
        f"{V.L[i]['lemme']}<{V.L[tete(i)]['lemme'] if tete(i) else '?'} {classe[i]} {attest[i]}"
        for i in sorted(at, key=lambda i: -attest[i])[:25]))
    out.append(f"| autres (noms propres tirés d'un nom commun, variantes, voix…) | {nb(len(reste))} | {nb(len(at))} | "
               f"{nb(sum(attest[i] for i in at))} | *Campus* < *campus*, *adstipulo* < *astipulor* |")
    out.append("")
    plus = ", ".join(f"*{V.L[i]['lemme']}* ({nb(n)})" for i, n in attest.most_common(25))
    out.append(f"Sous-lemmes les plus fréquents dans UD : {plus}.")
    ecrire("lemmatisatio-subordinata-vocabularium.fr.md", "\n".join(out))
    lasla = lire_lasla()
    if lasla:
        data = dict(data)
        data["LASLA"] = lasla
        for (forme, upos, lemme), n in lasla.items():
            c = (lemme, forme if forme[:1].isupper() else forme.lower(), upos)
            if c not in cache:
                gs = GENRES.get((forme, upos, lemme))
                cache[c] = normatif(V, lemme, forme, upos, gs.most_common(1)[0][0] if gs else None)
        compter("LASLA")
        participia(V, lasla)
        for (k, propre), c in sorted(EX_LASLA.items(), key=lambda x: -sum(x[1].values())):
            print("LASLA", k, "lemme propre" if propre else "AUTRE", sum(c.values()), c.most_common(12))
    out = ["| Treebank | Mots | Lemme normatif = sous-lemme du L&S | … dont le treebank donne l'article | "
           "Adverbes dérivés : lemme propre | sous la base | Participes : sous le verbe | lemme propre |",
           "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for tb in tbs + (["LASLA"] if lasla else []):
        m = tok[tb]
        out.append(f"| {tb} | {nb(m['mots'])} | {nb(m['sub'])} ({100*m['sub']/m['mots']:.1f} %) | {nb(m['sub_tete'])} | "
                   f"{nb(m['adv_propre'])} | {nb(m['adv_base'])} | {nb(m['part_verbe'])} | {nb(m['part_propre'])} |")
    ecrire("lemmatisatio-subordinata-treebanks.fr.md", "\n".join(out))
    return lasla


# Catégorie des mots invariables : lemmes suivis, dans l'ordre des tableaux de docs/lemmatisatio/categoriae.fr.md.
CAT_PARTICULAE = ["ergo", "igitur", "itaque", "quippe", "uero", "autem", "enim", "etenim", "nam", "namque", "ceterum",
                  "tamen", "at", "atqui", "sed", "immo", "quidem", "quoque", "etiam", "ue", "nempe", "scilicet",
                  "uidelicet", "nimirum", "quin", "quare", "proinde", "porro", "praeterea", "denique", "ideo"]
CAT_INTERROGATIUA = ["an", "num", "nonne", "utrum"]
CAT_NE = [("encl", "*-ne* enclitique"), ("quidem", "*ne… quidem*"), ("conj", "*ne* conjonction"),
          ("neg", "*ne* prohibitif et autres"), ("nec", "*ne* de *ne-c*, *ne-que*")]


def phrases_ud(tb):
    """Phrases d'un treebank : (mots, tokens multi-mots (début, fin))."""
    for f in sorted(glob.glob(os.path.join(UD, f"UD_Latin-{tb}", "*.conllu"))):
        mots, mwt = [], []
        with open(f, encoding="utf8") as fh:
            for l in fh:
                l = l.rstrip("\n")
                if not l:
                    if mots:
                        yield mots, mwt
                    mots, mwt = [], []
                    continue
                if l[0] == "#":
                    continue
                t = l.split("\t")
                if "-" in t[0]:
                    a, b = t[0].split("-")
                    mwt.append((int(a), int(b)))
                elif "." not in t[0]:
                    mots.append(t)
        if mots:
            yield mots, mwt


def emploi_ne(mots, i, mwt):
    """Emploi d'un ne (lemme et forme ne) : encl, nec, quidem, conj, neg ; None pour un ne étranger (X)."""
    t = mots[i]
    n = int(t[0])
    suiv = cle(mots[i + 1][1]) if i + 1 < len(mots) else ""
    if t[3] == "X":
        return None
    if any(a < n <= b for a, b in mwt):
        return "encl"
    if suiv in ("c", "que") or any(a == n for a, _ in mwt):
        return "nec"
    if any(cle(u[2]).rstrip("0123456789") == "quidem" for u in mots[i + 1:i + 6]):
        return "quidem"
    return "conj" if t[7].startswith("mark") else "neg"


def categoriae(tbs):
    suivis = set(CAT_PARTICULAE + CAT_INTERROGATIUA)
    par_lemme = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))  # lemme -> tb -> UPOS
    par_emploi = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))  # emploi -> tb -> UPOS
    for tb in tbs:
        for mots, mwt in phrases_ud(tb):
            for i, t in enumerate(mots):
                lem = cle(t[2]).rstrip("0123456789")
                if lem in suivis:
                    par_lemme[lem][tb][t[3]] += 1
                elif lem == "ne" and cle(t[1]) == "ne":
                    e = emploi_ne(mots, i, mwt)
                    if e:
                        par_emploi[e][tb][t[3]] += 1

    def case(c):
        n = sum(c.values())
        if not n:
            return "—"
        parts = [(u, round(100 * v / n)) for u, v in c.most_common() if 100 * v / n >= 1]
        s = parts[0][0] if len(parts) == 1 else " / ".join(f"{u} {p}" for u, p in parts)
        return f"{s} ({n:,})".replace(",", "\u202f")

    tete = ["| | " + " | ".join(tbs) + " |", "|---|" + "---|" * len(tbs)]
    for nom, lemmes in (("particulae", CAT_PARTICULAE), ("interrogatiua", CAT_INTERROGATIUA)):
        lignes = [tete[0].replace("| |", "| lemme |", 1), tete[1]]
        for lem in lemmes:
            titre = "*-ue*" if lem == "ue" else f"*{lem}*"
            lignes.append(f"| {titre} | " + " | ".join(case(par_lemme[lem][tb]) for tb in tbs) + " |")
        ecrire(f"lemmatisatio-categoriae-{nom}.fr.md", "\n".join(lignes))
    lignes = [tete[0].replace("| |", "| emploi |", 1), tete[1]]
    for e, titre in CAT_NE:
        lignes.append(f"| {titre} | " + " | ".join(case(par_emploi[e][tb]) for tb in tbs) + " |")
    ecrire("lemmatisatio-categoriae-ne.fr.md", "\n".join(lignes))


if __name__ == "__main__":
    main()
