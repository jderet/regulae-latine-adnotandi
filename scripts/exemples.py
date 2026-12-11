"""Tire des treebanks les fréquences et les exemples de chaque fiche, et écrit les fragments
Markdown que les fiches incluent (generes/<fiche>-frequences.<langue>.md, generes/<fiche>-exemples.<langue>.md).

Sources (scripts/telecharger.sh) : les six treebanks UD latins, et, pour montrer la même phrase
avant conversion, le Latin Dependency Treebank 2.1 (format LDT, d'où vient UD_Latin-Perseus) et le
treebank PROIEL natif (d'où vient UD_Latin-PROIEL).

Pour chaque treebank, l'exemple est choisi parmi les phrases qui suivent l'analyse la plus fréquente
du treebank : c'est la pratique ordinaire de la norme qui est montrée, pas une exception.
"""

import collections
import csv
import glob
import html
import os
import re
import xml.etree.ElementTree as ET

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(RACINE, ".cache")
SORTIE = os.path.join(RACINE, "generes")
TRADUCTIONS = os.path.join(RACINE, "scripts", "traductions.tsv")

TREEBANKS = ["CIRCSE", "Perseus", "PROIEL", "ITTB", "LLCT", "UDante"]
LICENCES = {"CIRCSE": "CC BY-SA 4.0", "Perseus": "CC BY-NC-SA 2.5", "PROIEL": "CC BY-NC-SA 3.0",
            "ITTB": "CC BY-NC-SA 3.0", "LLCT": "CC BY-SA 4.0", "UDante": "CC BY-NC-SA 3.0",
            "LDT": "CC BY-SA 3.0", "PROIEL natif": "CC BY-NC-SA 3.0"}
PAGES = {"CIRCSE": "circse", "Perseus": "perseus", "PROIEL": "proiel-ud", "ITTB": "ittb",
         "LLCT": "llct", "UDante": "udante", "LDT": "ldt", "PROIEL natif": "proiel"}

TEXTES = {
    "fr": {"dp": " :", "phrase": "phrase", "freq_tb": "Treebank", "freq_n": "Occurrences", "freq_an": "Analyses les plus fréquentes",
           "source": "Source", "licence": "licence", "conllu": "Lignes CoNLL-U",
           "natif": "La même phrase dans le format d'origine", "natif_lignes": "Lignes du fichier d'origine",
           "aucun": "Aucun exemple trouvé dans ce treebank.", "vide": "nœud vide", "norme": "page de la norme",
           "secondaire": "en pointillés sous la ligne : arêtes secondaires (slash) de PROIEL",
           "@hote": "hôte", "@autre": "autre mot", "@tete": "tête",
           "@part": "part.", "@nom": "nom", "@inf": "inf.", "@acc": "acc.",
           "@premier": "premier membre", "@suivant": "membre suivant", "@seule": "proposition seule",
           "@surnom": "nom", "@surverbe": "verbe", "@liaison": "relatif de liaison",
           "@propre": "lemme propre", "@origine": "lemme d'origine",
           "@cmp": "comparatif", "@gradue": "mot que modifie tam", "@avant": "avant sa tête", "@figee": "figée", "@disj": "groupe nominal disjoint", "@cont": "groupe nominal contigu", "@surnomc": "complément de nom", "@suradj": "complément d'adjectif", "@inf": "infinitif", "@fin": "proposition finie", "@deponent": "déponent", "@vj": "lemme avec v ou j", "@sup1": "supin en -um", "@sup2": "supin en -u", "@libre": "analysée", "@apres": "après sa tête", "@racine": "sur la racine", "@ailleurs2": "sur un autre mot", "@correl": "corrélatif", "@ailleurs": "autre mot", "@prop": "prop.", "@pass": "passif", "@act": "actif",
           "@tempsabl": "Abl. de temps", "@duree": "Acc. de durée", "@locatif": "locatif", "@direction": "Acc. de direction", "@origine2": "Abl. d'origine", "@adn": "déterminant", "@seul2": "seul",
           "@parole": "verbe de parole", "@discours": "discours", "@isole": "discours hors de la phrase", "@predicat": "prédicat", "@soude": "soudé", "@decoupe": "découpé", "@gen": "génitif", "@memecas": "même cas", "@voc": "vocatif", "@compose": "nombre composé", "@cardinal": "cardinal", "@ordinal": "ordinal", "@romain": "chiffre romain", "@autrecas": "autre cas", "@abrege": "abrégé",
           "supplement": "autre analyse"},
    "en": {"dp": ":", "phrase": "sentence", "freq_tb": "Treebank", "freq_n": "Occurrences", "freq_an": "Most frequent analyses",
           "source": "Source", "licence": "licence", "conllu": "CoNLL-U lines",
           "natif": "The same sentence in the original format", "natif_lignes": "Lines of the original file",
           "aucun": "No example found in this treebank.", "vide": "empty node", "norme": "standard page",
           "secondaire": "dotted, below the line: PROIEL secondary edges (slashes)",
           "@hote": "host", "@autre": "other word", "@tete": "head",
           "@part": "part.", "@nom": "noun", "@inf": "inf.", "@acc": "acc.",
           "@premier": "first conjunct", "@suivant": "later conjunct", "@seule": "standalone clause",
           "@surnom": "noun", "@surverbe": "verb", "@liaison": "connecting relative",
           "@propre": "own lemma", "@origine": "source lemma",
           "@cmp": "comparative", "@gradue": "word tam modifies", "@avant": "before its head", "@figee": "fixed", "@disj": "discontinuous noun phrase", "@cont": "contiguous noun phrase", "@surnomc": "noun complement", "@suradj": "adjective complement", "@inf": "infinitive", "@fin": "finite clause", "@deponent": "deponent", "@vj": "lemma with v or j", "@sup1": "supine in -um", "@sup2": "supine in -u", "@libre": "analysed", "@apres": "after its head", "@racine": "on the root", "@ailleurs2": "on another word", "@correl": "correlative", "@ailleurs": "other word", "@prop": "clause", "@pass": "passive", "@act": "active",
           "@tempsabl": "abl. of time", "@duree": "acc. of duration", "@locatif": "locative", "@direction": "acc. of direction", "@origine2": "abl. of origin", "@adn": "determiner", "@seul2": "alone",
           "@parole": "speech verb", "@discours": "speech", "@isole": "speech outside the sentence", "@predicat": "predicate", "@soude": "fused", "@decoupe": "split", "@gen": "genitive", "@memecas": "same case", "@voc": "vocative", "@compose": "compound number", "@cardinal": "cardinal", "@ordinal": "ordinal", "@romain": "Roman numeral", "@autrecas": "different case", "@abrege": "abbreviation",
           "supplement": "another analysis"},
}


# --- Lecture des données -------------------------------------------------------------------------

def lire_conllu(chemin, tb):
    phrases, lignes, meta = [], [], {}
    for l in open(chemin, encoding="utf-8"):
        l = l.rstrip("\n")
        if not l:
            if lignes:
                phrases.append(phrase_ud(tb, lignes, meta))
            lignes, meta = [], {}
            continue
        lignes.append(l)
        if l.startswith("# ") and " = " in l:
            k, v = l[2:].split(" = ", 1)
            meta[k.strip()] = v
    if lignes:
        phrases.append(phrase_ud(tb, lignes, meta))
    return phrases


def phrase_ud(tb, lignes, meta):
    mots, mwt = [], set()
    for l in lignes:
        if l.startswith("#"):
            continue
        c = l.split("\t")
        if "-" in c[0]:
            a, b = c[0].split("-")
            mwt.update(range(int(a), int(b) + 1))
            continue
        if "." in c[0]:
            continue
        feats = dict(x.split("=", 1) for x in c[5].split("|")) if c[5] != "_" else {}
        mots.append({"id": int(c[0]), "forme": c[1], "lemme": c[2], "upos": c[3], "xpos": c[4],
                     "feats": feats, "tete": int(c[6]), "rel": c[7]})
    source = meta.get("source") or meta.get("reference") or meta.get("citation_hierarchy") or ""
    return {"tb": tb, "sent_id": meta.get("sent_id", ""), "texte": meta.get("text", ""),
            "mots": mots, "mwt": mwt, "lignes": lignes, "source": source}


def charger_ud():
    tbs = {}
    for tb in TREEBANKS:
        tbs[tb] = []
        for f in sorted(glob.glob(os.path.join(CACHE, "ud", f"UD_Latin-{tb}", "*.conllu"))):
            tbs[tb] += lire_conllu(f, tb)
    return tbs


def charger_ldt():
    """{(fichier, id de phrase): [mots]} du Latin Dependency Treebank 2.1."""
    ldt = {}
    for f in sorted(glob.glob(os.path.join(CACHE, "ldt", "v2.1", "Latin", "texts", "*.xml"))):
        nom = os.path.basename(f)
        for s in ET.parse(f).getroot().iter("sentence"):
            ldt[(nom, s.get("id"))] = {
                "doc": s.get("document_id", ""), "subdoc": s.get("subdoc", ""),
                "mots": [{"id": w.get("id"), "forme": w.get("form", ""), "lemme": w.get("lemma", ""),
                          "postag": w.get("postag", ""), "tete": w.get("head", ""),
                          "rel": w.get("relation", "")} for w in s.iter("word")]}
    return ldt


def charger_proiel():
    """{id de phrase: phrase} du treebank PROIEL natif, nœuds vides et arêtes secondaires compris."""
    proiel = {}
    for f in sorted(glob.glob(os.path.join(CACHE, "proiel", "*.xml"))):
        for div in ET.parse(f).getroot().iter("div"):
            titre = div.findtext("title", "")
            for s in div.iter("sentence"):
                proiel[s.get("id")] = {"titre": titre, "fichier": os.path.basename(f), "tokens": [
                    {"id": t.get("id"), "forme": t.get("form") or "∅" + t.get("empty-token-sort", ""),
                     "vide": t.get("empty-token-sort") is not None, "lemme": t.get("lemma", ""),
                     "pos": t.get("part-of-speech", ""), "morph": t.get("morphology", ""),
                     "tete": t.get("head-id"), "rel": t.get("relation", ""),
                     "slash": [(x.get("target-id"), x.get("relation")) for x in t.iter("slash")]}
                    for t in s.iter("token")]}
    return proiel


def charger_traductions():
    if not os.path.exists(TRADUCTIONS):
        return {}
    with open(TRADUCTIONS, encoding="utf-8") as f:
        return {(r["treebank"], r["sent_id"]): r for r in csv.DictReader(f, delimiter="\t")}


# --- Phénomènes ----------------------------------------------------------------------------------
# Chaque phénomène donne, pour une phrase UD, ses occurrences : (analyse, mots à mettre en évidence,
# bonus de choix d'exemple). L'analyse est écrite en notation UD, lisible dans les deux langues.

def enfants(p, m):
    return [k for k in p["mots"] if k["tete"] == m["id"]]


def par_id(p, i):
    return next((k for k in p["mots"] if k["id"] == i), None)


def copula(p):
    for m in p["mots"]:
        if m["lemme"] != "sum":
            continue
        if m["rel"].startswith(("cop", "aux")):
            analyse = f"sum : {m['rel']}"
        else:
            analyse = "sum : @tete"
        tete = par_id(p, m["tete"])
        bonus = (m["rel"] == "cop" and tete is not None and tete["upos"] == "ADJ"
                 and any(k["rel"] == "nsubj" for k in enfants(p, tete)))
        yield analyse, [m["id"]] + ([tete["id"]] if tete and m["rel"] == "cop" else []), bonus


def ablativus_absolutus(p):
    for m in p["mots"]:
        if m["feats"].get("VerbForm") != "Part" or m["feats"].get("Case") != "Abl":
            continue
        sujets = [k for k in enfants(p, m) if k["rel"].startswith("nsubj") and k["feats"].get("Case") == "Abl"]
        if sujets:
            yield (f"@part : {m['rel']} · @nom : {sujets[0]['rel']}", [m["id"], sujets[0]["id"]],
                   m["feats"].get("Aspect") == "Perf")


def accusativus_cum_infinitivo(p):
    for m in p["mots"]:
        if m["feats"].get("VerbForm") != "Inf":
            continue
        sujets = [k for k in enfants(p, m) if k["rel"].startswith("nsubj") and k["feats"].get("Case") == "Acc"]
        if sujets:
            tete = par_id(p, m["tete"])
            yield (f"@inf : {m['rel']} · @acc : {sujets[0]['rel']}", [m["id"], sujets[0]["id"]],
                   tete is not None and tete["upos"] == "VERB")


def gerundium_gerundivum(p):
    for m in p["mots"]:
        f = m["feats"]
        if f.get("VerbForm") in ("Ger", "Gdv"):
            forme = f"VerbForm={f['VerbForm']}"
        elif f.get("VerbForm") == "Part" and f.get("Aspect") == "Prosp" and f.get("Voice") == "Pass":
            forme = "VerbForm=Part + Aspect=Prosp"
        else:
            continue
        cas = [k for k in enfants(p, m) if k["upos"] == "ADP" and k["rel"] in ("case", "mark")]
        yield f"{m['upos']} {forme} : {m['rel']}", [m["id"]] + [k["id"] for k in cas], bool(cas)


def coordinatio(p):
    """L'enclitique -que : découpage (mot multi-token ou token séparé) et rattachement de cc, à son
    hôte (le mot qui le porte) ou à un autre mot. neque découpé en ne + que est laissé de côté."""
    for m in p["mots"]:
        if m["rel"] != "cc" or m["lemme"] != "que":
            continue
        tete, hote = par_id(p, m["tete"]), par_id(p, m["id"] - 1)
        if tete is None or (hote and hote["forme"].lower() in ("ne", "ni")):
            continue
        decoupe = "MWT" if m["id"] in p["mwt"] else "token"
        cote = "conj" if tete["rel"].startswith("conj") else tete["rel"]
        sur = "@hote" if hote and hote["id"] == tete["id"] else "@autre"
        yield (f"que ({decoupe}) : cc → {sur} ({cote})",
               [m["id"], tete["id"]] + ([hote["id"]] if hote and hote["id"] != tete["id"] else []),
               tete["rel"].startswith("conj"))


PROPOSITIONS = ("root", "conj", "parataxis", "ccomp", "csubj", "advcl", "acl")


def sine_verbo(p):
    """Proposition sans verbe ni sum (omnia praeclara rara) : un mot qui n'est ni verbe ni auxiliaire,
    sans cop ni aux, a un sujet nsubj et occupe une place de proposition. L'ablatif absolu nominal
    (Caesare duce) est laissé de côté. L'analyse est la catégorie de la tête, et son cas s'il n'est
    pas le nominatif."""
    for m in p["mots"]:
        if m["upos"] in ("VERB", "AUX") or m["rel"] == "advcl:abs" or m["rel"].split(":")[0] not in PROPOSITIONS:
            continue
        ch = enfants(p, m)
        if any(k["rel"] == "cop" or k["rel"].startswith("aux") for k in ch):
            continue
        sujets = [k for k in ch if k["rel"] == "nsubj"]
        if not sujets:
            continue
        # Verbe écrit dans un membre suivant qui partage le sujet (robustius sed minus refundet) :
        # c'est l'ellipse d'un verbe plein, non une proposition sans verbe.
        if any(k["rel"].startswith("conj") and k["upos"] == "VERB"
               and not any(x["rel"].startswith("nsubj") for x in enfants(p, k)) for k in ch):
            continue
        cas = m["feats"].get("Case", "Nom")
        tete = m["upos"] + (f" {cas}" if m["upos"] != "ADV" and cas != "Nom" else "")
        yield (f"@tete : {tete}", [m["id"], sujets[0]["id"]],
               m["rel"] == "root" and m["upos"] == "ADJ" and sujets[0]["upos"] == "NOUN")


def ellipsis(p):
    """Ellipse du verbe : chaque mot qui porte des orphan (le reste promu tête de la proposition
    elliptique), avec la place de cette proposition : premier membre d'une coordination dont un membre
    suivant a le verbe, membre suivant (conj), proposition seule (racine sans conj), ou autre relation."""
    for h in p["mots"]:
        orphelins = [k for k in enfants(p, h) if k["rel"] == "orphan"]
        if not orphelins:
            continue
        if h["rel"] == "root":
            place = "root (@premier)" if any(k["rel"].startswith("conj") for k in enfants(p, h)) else "root (@seule)"
        elif h["rel"].startswith("conj"):
            place = "conj (@suivant)"
        else:
            place = h["rel"]
        yield f"orphan → {place}", [h["id"]] + [k["id"] for k in orphelins], h["upos"] in ("NOUN", "PROPN")


# Verbes qui régissent un cas autre que l'accusatif, lemmes ramenés en minuscules et en u/i.
REGIMES = {
    "Abl": {"utor", "abutor", "fruor", "fungor", "potior", "uescor", "careo", "egeo", "indigeo"},
    "Gen": {"obliuiscor", "memini", "reminiscor", "misereor"},
    "Dat": {"parco", "impero", "noceo", "faueo", "pareo", "resisto", "obsequor", "studeo", "inuideo",
            "ignosco", "persuadeo", "obtempero", "subuenio", "medeor"},
}


def u_i(lemme):
    return lemme.lower().replace("v", "u").replace("j", "i")


def obliqui(p):
    """Complément sans préposition d'un verbe qui régit l'ablatif, le génitif ou le datif (REGIMES) :
    relation donnée à ce complément."""
    for m in p["mots"]:
        cas = m["feats"].get("Case")
        if cas not in REGIMES or m["upos"] not in ("NOUN", "PROPN", "PRON", "DET", "ADJ"):
            continue
        h = par_id(p, m["tete"]) if m["tete"] else None
        if h is None or h["upos"] != "VERB" or u_i(h["lemme"]) not in REGIMES[cas]:
            continue
        if any(k["upos"] == "ADP" for k in enfants(p, m)):
            continue
        yield f"{cas} : {m['rel']}", [h["id"], m["id"]], h["feats"].get("VerbForm") == "Fin" and m["upos"] == "NOUN"


NOMINAUX = ("NOUN", "PROPN", "PRON", "DET", "ADJ", "NUM")


def participium(p):
    """Participe employé seul, hors périphrases (avec aux ou cop), ablatif absolu, racine et conjoint ;
    l'adjectif verbal et le gérondif (que ITTB et Perseus codent Part + Aspect=Prosp) sont laissés de
    côté. Analyse : relation du participe et catégorie de sa tête."""
    for m in p["mots"]:
        f = m["feats"]
        if f.get("VerbForm") != "Part" or (f.get("Aspect") == "Prosp" and f.get("Voice") != "Act"):
            continue
        if m["rel"] in ("root", "advcl:abs") or m["rel"].startswith("conj"):
            continue
        if any(k["rel"] == "cop" or k["rel"].startswith("aux") for k in enfants(p, m)):
            continue
        h = par_id(p, m["tete"])
        sur = "@surnom" if h["upos"] in NOMINAUX else "@surverbe" if h["upos"] in ("VERB", "AUX") else h["upos"]
        yield f"{m['rel']} → {sur}", [m["id"], h["id"]], m["rel"] in ("acl", "amod", "advcl", "advcl:pred")


def predicat(p, m):
    """Le prédicat de la proposition qui contient m : le premier mot, en remontant depuis la tête de m,
    qui est un verbe ou porte une copule."""
    x = par_id(p, m["tete"]) if m["tete"] else None
    while x is not None:
        if x["upos"] in ("VERB", "AUX") or any(k["rel"] == "cop" for k in enfants(p, x)):
            return x
        x = par_id(p, x["tete"]) if x["tete"] else None
    return None


def relativa(p):
    """Proposition relative : pour chaque relatif (qui, quicumque, PronType=Rel), le prédicat de sa
    proposition, sa relation et la catégorie de sa tête (nom : relative à antécédent ; verbe : relative
    sans antécédent, le plus souvent). Une relative coordonnée (conj) est laissée de côté ; une relative
    racine de la phrase est un relatif de liaison (Quae cum ita sint)."""
    for r in p["mots"]:
        if u_i(r["lemme"]) not in ("qui", "quicumque") or r["feats"].get("PronType") != "Rel":
            continue
        c = predicat(p, r)
        if c is None or c["rel"].startswith("conj"):
            continue
        if c["rel"] == "root":
            yield "root (@liaison)", [r["id"], c["id"]], False
            continue
        h = par_id(p, c["tete"])
        sur = "@surnom" if h["upos"] in NOMINAUX else "@surverbe" if h["upos"] in ("VERB", "AUX") else h["upos"]
        yield f"{c['rel']} → {sur}", [r["id"], c["id"]], h["upos"] == "NOUN" and c["rel"].startswith("acl")


# Verbes de demande, d'ordre, d'effort et de crainte, construits avec ut ou ne + subjonctif.
VERBA_UT = {"rogo", "oro", "postulo", "precor", "obsecro", "flagito", "exoro", "impetro", "impero",
            "praecipio", "edico", "decerno", "statuo", "moneo", "admoneo", "hortor", "persuadeo",
            "suadeo", "efficio", "perficio", "curo", "caueo", "permitto", "timeo", "metuo", "uereor"}


def ut_completiva(p):
    """Proposition en ut, uti ou ne au subjonctif qui dépend d'un verbe de VERBA_UT : sa relation."""
    for m in p["mots"]:
        if m["upos"] not in ("VERB", "AUX") or m["feats"].get("Mood") != "Sub" or not m["tete"]:
            continue
        mk = [k for k in enfants(p, m) if k["rel"] == "mark" and u_i(k["lemme"]) in ("ut", "uti", "ne")]
        h = par_id(p, m["tete"])
        if mk and h["upos"] == "VERB" and u_i(h["lemme"]) in VERBA_UT:
            yield m["rel"], [h["id"], mk[0]["id"], m["id"]], h["feats"].get("VerbForm") == "Fin"


# Verbes dont l'adjectif attribut (du sujet ou de l'objet) n'est pas un prédicatif libre.
ATTRIBUTIFS = {"sum", "fio", "uideor", "maneo", "appello", "uoco", "nomino", "dico", "existimo", "puto", "iudico",
               "habeo", "reddo", "facio", "efficio", "creo", "declaro", "duco", "nascor", "euado", "exsisto",
               "praesto", "ostendo", "sentio", "inuenio", "relinquo", "reputo", "aestimo", "arbitror", "credo",
               "nuncupo", "censeo", "appareo", "uideo"}


def praedicatiuum(p):
    """Adjectif prédicatif libre (laetus uenit, abeunt securi) : un ADJ en advcl:pred, xcomp, advcl ou acl
    (amod, l'épithète, est laissé de côté), sans copule, dont la tête n'est pas un verbe attributif
    (ATTRIBUTIFS). Analyse : relation et catégorie de la tête."""
    for m in p["mots"]:
        if m["upos"] != "ADJ" or m["rel"] not in ("advcl:pred", "xcomp", "advcl", "acl"):
            continue
        h = par_id(p, m["tete"])
        if u_i(h["lemme"]) in ATTRIBUTIFS or any(k["rel"] == "cop" for k in enfants(p, m)):
            continue
        sur = "@surnom" if h["upos"] in NOMINAUX else "@surverbe" if h["upos"] in ("VERB", "AUX") else h["upos"]
        yield f"{m['rel']} → {sur}", [m["id"], h["id"]], h["upos"] == "VERB" and m["feats"].get("Case") == "Nom"


# Adjectifs et participes employés comme noms, avec le nom que donne le dictionnaire : {nom: mot d'origine}.
SUBSTANTIVES = {"malum": "malus", "bonum": "bonus", "fera": "ferus", "superi": "superus", "planum": "planus", "cauum": "cauus", "penetrale": "penetralis",
                "natus": "nascor", "monitum": "moneo", "iussum": "iubeo", "mandatum": "mando", "debitum": "debeo"}
ORIGINES = {v: [n for n in SUBSTANTIVES if SUBSTANTIVES[n] == v] for v in SUBSTANTIVES.values()}


def substantiuum(p):
    """Adjectif ou participe substantivé (mali « le mal », ferae « les bêtes », iussa, natus « fils ») : un
    mot de SUBSTANTIVES, employé comme nom (argument, nmod ou conj, non amod, det ni acl), dont la forme
    convient au nom. Analyse : catégorie, et lemme du nom (propre) ou du mot d'origine."""
    for m in p["mots"]:
        l = u_i(m["lemme"])
        if m["upos"] == "ADV" or m["rel"].split(":")[0] not in ("nsubj", "obj", "obl", "iobj", "nmod", "conj", "vocative",
                                                                "appos"):
            continue
        if l in SUBSTANTIVES:
            nom, cle = l, "@propre"
        elif l in ORIGINES:
            cle = "@origine"
            nom = next((n for n in ORIGINES[l] if u_i(m["forme"]).startswith(n[:-2])), None)
            if nom is None:
                continue
        else:
            continue
        if any(k["rel"] in ("amod", "det") and k["upos"] == "NOUN" for k in enfants(p, m)):
            continue
        yield f"{m['upos']} @{cle[1:]}", [m["id"]], m["upos"] != "VERB"


DEMONSTRATIFS = {"is", "ille", "hic", "iste", "ipse", "idem"}


def possessiuus(p):
    """Génitif d'un démonstratif qui dépend d'un nom sans s'accorder avec lui (eius, illius, huius
    « son, sa ») : catégorie et relation. Les génitifs accordés (huius rei) sont laissés de côté."""
    for m in p["mots"]:
        if u_i(m["lemme"]) not in DEMONSTRATIFS or m["feats"].get("Case") != "Gen" or not m["tete"]:
            continue
        h = par_id(p, m["tete"])
        if h["upos"] in ("NOUN", "PROPN") and h["feats"].get("Case") != "Gen":
            yield f"{m['upos']} {m['rel']}", [m["id"], h["id"]], u_i(m["lemme"]) in ("is", "ille")


def passif(p, h):
    return h["feats"].get("Voice") == "Pass" or any(k["rel"].startswith("aux:pass") for k in enfants(p, h))


def adjectif_verbal(h):
    f = h["feats"]
    return f.get("VerbForm") == "Gdv" or (f.get("VerbForm") == "Part" and f.get("Aspect") == "Prosp"
                                          and f.get("Voice") != "Act")


def agens(p):
    """Complément d'un verbe au passif introduit par a/ab ; datif d'un adjectif verbal construit avec sum
    (mihi faciendum est) ; ablatif sans préposition que le treebank marque obl:agent (uentis agitata).
    Analyse : construction et relation."""
    for m in p["mots"]:
        h = par_id(p, m["tete"]) if m["tete"] else None
        if h is None or h["upos"] != "VERB" or m["upos"] not in NOMINAUX:
            continue
        preps = [u_i(k["lemme"]) for k in enfants(p, m) if k["upos"] == "ADP"]
        cas = m["feats"].get("Case")
        if preps in (["ab"], ["a"]) and cas in ("Abl", None) and passif(p, h) and not adjectif_verbal(h):
            yield f"a/ab : {m['rel']}", [m["id"], h["id"]], m["upos"] == "PRON"
        elif (not preps and cas == "Dat" and adjectif_verbal(h)
              and any(u_i(k["lemme"]) == "sum" for k in enfants(p, h))):
            yield f"Dat : {m['rel']}", [m["id"], h["id"]], True
        elif not preps and cas == "Abl" and m["rel"] == "obl:agent":
            yield "Abl : obl:agent", [m["id"], h["id"]], m["upos"] == "NOUN"


# Comparatifs analytiques (magis doctus, plus quam) ; ablatifs de mesure de la différence (multo maior).
COMPARATIFS = {"magis", "plus", "potius", "prius", "malo", "minus", "amplius"}
MESURES = {"multus", "paulus", "is", "qui", "tantus", "quantus", "aliquantus", "nihil", "hic", "nimius"}


def comparatio(p):
    """Second terme d'une comparaison d'inégalité : quam après un comparatif (forme en Degree=Cmp ou mot
    de COMPARATIFS, au plus six mots avant ; quam suivi d'un superlatif est laissé de côté) ; ablatif sans
    préposition d'un adjectif ou d'un adverbe au comparatif, hors mesure de la différence (multo, eo,
    quo). Analyse : forme du second terme (nom ou proposition), relation de quam, relation du terme et
    mot auquel il est rattaché (le comparatif, quam, ou un autre mot, le plus souvent le verbe)."""
    for m in p["mots"]:
        if u_i(m["lemme"]) == "quam":
            suiv = par_id(p, m["id"] + 1)
            if suiv is not None and suiv["feats"].get("Degree") == "Sup":
                continue
            avant = [k for k in p["mots"] if 0 < m["id"] - k["id"] <= 6
                     and (k["feats"].get("Degree") == "Cmp" or u_i(k["lemme"]) in COMPARATIFS)]
            if not avant:
                continue
            c = avant[-1]
            sous = [k for k in enfants(p, m) if k["upos"] != "PUNCT"
                    and k["rel"] not in ("cc", "advmod", "fixed", "discourse", "mark")]
            t = sous[0] if sous else (par_id(p, m["tete"]) if m["tete"] else None)
            if t is None or t["id"] == c["id"]:
                continue
            prop = t["upos"] in ("VERB", "AUX") or any(k["rel"] in ("cop", "aux") for k in enfants(p, t))
            sur = "@cmp" if t["tete"] == c["id"] else "quam" if t["tete"] == m["id"] else "@ailleurs"
            yield (f"quam + {'@prop' if prop else '@nom'} : {m['rel']} · {t['rel']} → {sur}", [m["id"], t["id"], c["id"]],
                   not prop and c["upos"] == "ADJ")
        elif m["feats"].get("Case") == "Abl" and m["upos"] in NOMINAUX and m["tete"]:
            h = par_id(p, m["tete"])
            if (h["feats"].get("Degree") != "Cmp" or h["upos"] not in ("ADJ", "ADV", "DET")
                    or u_i(m["lemme"]) in MESURES or any(k["upos"] == "ADP" for k in enfants(p, m))):
                continue
            yield f"Abl : {m['rel']}", [m["id"], h["id"]], m["upos"] in ("NOUN", "PROPN")


# Verbes à attribut de l'objet (Pinkster, § 4.87) : faire, rendre, élire ; estimer, tenir pour ; appeler ;
# se montrer.
VERBA_OBIECTI = {"facio", "efficio", "reddo", "creo", "declaro", "designo", "eligo", "constituo",
                 "puto", "existimo", "duco", "iudico", "arbitror", "habeo", "credo", "numero", "aestimo",
                 "appello", "uoco", "nomino", "nuncupo", "dico", "praesto", "praebeo"}


def complementum_obiecti(p):
    """Attribut de l'objet (consulem creant, te felicem puto) après un verbe de VERBA_OBIECTI à l'actif :
    deux accusatifs nominaux sans préposition sur le verbe, hors sujet (d'une infinitive) et objet disloqué
    (analyse : leurs deux relations), ou un
    adjectif ou nom à l'accusatif en ccomp, sans copule ni infinitif, qui porte lui-même un sujet à
    l'accusatif (lu comme une infinitive sans esse). Au passif (consul creatur, sapiens appellatur) :
    deux nominatifs sur le verbe. Un attribut qui porte esse (dicitur esse infinitum) est laissé de côté."""
    for v in p["mots"]:
        if v["upos"] != "VERB" or u_i(v["lemme"]) not in VERBA_OBIECTI:
            continue
        ks = [k for k in enfants(p, v) if k["upos"] in NOMINAUX and not k["rel"].startswith("conj")
              and k["feats"].get("VerbForm") not in ("Inf", "Ger", "Sup")
              and not any(x["upos"] == "ADP" or x["rel"] in ("cop", "aux") for x in enfants(p, k))]
        if passif(p, v):
            nom = [k for k in ks if k["feats"].get("Case") == "Nom"]
            if len(nom) >= 2:
                yield (f"@pass : {' + '.join(sorted(k['rel'] for k in nom[:2]))}", [v["id"]] + [k["id"] for k in nom[:2]],
                       nom[0]["upos"] != "PRON")
            continue
        acc = [k for k in ks if k["feats"].get("Case") == "Acc"
               and not k["rel"].startswith(("nsubj", "csubj", "dislocated"))]
        if len(acc) >= 2:
            yield (f"@act : {' + '.join(sorted(k['rel'] for k in acc[:2]))}", [v["id"]] + [k["id"] for k in acc[:2]],
                   any(k["upos"] == "ADJ" for k in acc[:2]))
            continue
        for k in acc:
            sujet = [x for x in enfants(p, k) if x["rel"].startswith("nsubj") and x["feats"].get("Case") == "Acc"]
            if (k["rel"] == "ccomp" and k["upos"] in ("ADJ", "NOUN", "PROPN") and sujet
                    and not any(x["rel"] in ("cop", "aux") for x in enfants(p, k))):
                yield f"@act : ccomp ({sujet[0]['rel']})", [v["id"], k["id"], sujet[0]["id"]], k["upos"] == "ADJ"


# Noms de temps ; quantifieurs qui font d'un accusatif de temps une durée (multos annos, totam noctem).
TEMPORA = {"dies", "nox", "annus", "hora", "mensis", "tempus", "aetas", "saeculum", "aestas", "hiems", "uer",
           "autumnus", "lux", "uesper", "meridies", "uigilia", "biduum", "triduum", "momentum", "hebdomas"}
DATES = {"kalendae", "nonae", "idus"}
QUANTA = {"multus", "totus", "paucus", "aliquot", "tot", "complures", "unus", "plures", "plurimus", "tantus",
          "quot", "perpetuus", "integer", "omnis", "longus"}
# Noms de lieu qui se construisent sans préposition : domus, rus, humus, militia et les villes.
LOCA = {"domus", "rus", "humus", "militia", "roma", "athenae", "carthago", "corinthus", "capua", "syracusae",
        "delos", "rhodus", "alexandria", "brundisium", "tarentum", "hierosolyma", "ierusalem", "hierusalem",
        "antiochia", "ephesus", "babylon", "troia", "argi", "thebae", "mycenae", "lacedaemon", "sparta",
        "ithaca", "neapolis", "mediolanum", "rauenna", "constantinopolis", "damascus", "tyrus", "sidon",
        "utica", "ueii", "gades", "massilia"}
LOCATIFS = {"domi", "humi", "ruri", "militiae", "romae", "athenis", "carthagini", "corinthi", "capuae",
            "syracusis", "rhodi", "alexandriae", "brundisii", "tarenti", "ephesi", "babylone", "troiae",
            "thebis", "mycenis", "lacedaemone", "spartae", "neapoli", "mediolani", "rauennae",
            "constantinopoli", "damasci", "tyri", "uticae", "gadibus", "massiliae", "hierosolymis"}
# Verbes de mouvement, pour l'accusatif de direction (Romam uenit, domum redit) et l'ablatif d'origine ;
# fugio et peto, transitifs (domum fugias, Romam petit : obj), n'y sont pas.
MOTUS = {"eo", "abeo", "adeo", "redeo", "exeo", "transeo", "ineo", "uenio", "aduenio", "peruenio", "reuenio",
         "conuenio", "mitto", "remitto", "dimitto", "emitto", "praemitto", "duco", "reduco", "deduco", "adduco",
         "perduco", "fero", "refero", "defero", "perfero", "aufero", "reuertor", "reuerto", "proficiscor",
         "confugio", "curro", "recurro", "concurro", "accurro", "propero",
         "festino", "contendo", "pergo", "nauigo", "migro", "remeo", "meo", "ueho", "reueho", "cedo",
         "discedo", "accedo", "recedo", "decedo", "regredior", "ingredior", "progredior", "egredior",
         "gradior", "porto", "reporto", "deporto", "uoco", "reuoco", "redigo", "pello",
         "expello", "fugo", "cado", "concedo", "demigro", "commigro", "reduco", "nuntio", "scribo"}
GARDEES = ("obj", "obl", "advmod", "nmod", "iobj", "xcomp", "dislocated", "orphan")


def loca_tempora(p):
    """Nom de temps ou de lieu à un cas seul, sans préposition : ablatif de temps (eo die), accusatif de
    durée (multos annos, totam noctem : nom de temps, sauf tempus, avec un nombre ou un quantifieur) ; locatif (Romae, domi, ruri), accusatif de
    direction et ablatif d'origine d'un nom de LOCA auprès d'un verbe de mouvement (Romam uenit, domo
    profugit). Une forme de locatif (Romae, Troiae) n'est comptée qu'auprès d'un verbe, pour écarter le
    génitif (Troiae litora). Seuls les mots en fonction de complément sont comptés (pas les sujets ni les conjoints).
    Analyse : construction et relation."""
    for m in p["mots"]:
        if (m["upos"] not in ("NOUN", "PROPN") or not m["rel"].startswith(GARDEES)
                or any(k["upos"] == "ADP" for k in enfants(p, m))):
            continue
        l, f, cas = u_i(m["lemme"]), u_i(m["forme"]), m["feats"].get("Case")
        h = par_id(p, m["tete"]) if m["tete"] else None
        if l in TEMPORA or l in DATES:
            if cas == "Abl" and not (h is not None and u_i(h["lemme"]) in REGIMES["Abl"]):
                yield f"@tempsabl : {m['rel']}", [m["id"]] + ([h["id"]] if h else []), l in TEMPORA
            elif cas == "Acc" and l in TEMPORA - {"tempus"} and any(
                    k["upos"] == "NUM" or u_i(k["lemme"]) in QUANTA for k in enfants(p, m)):
                yield f"@duree : {m['rel']}", [m["id"]] + ([h["id"]] if h else []), True
        elif l in LOCA:
            if cas == "Loc" or (f in LOCATIFS and h is not None and h["upos"] in ("VERB", "AUX")):
                yield f"@locatif : {m['rel']}", [m["id"]] + ([h["id"]] if h else []), True
            elif h is not None and u_i(h["lemme"]) in MOTUS and cas in ("Acc", "Abl"):
                yield (f"{'@direction' if cas == 'Acc' else '@origine2'} : {m['rel']}", [m["id"], h["id"]],
                       m["upos"] == "PROPN" or l == "domus")


# Pronoms-déterminants (Pinkster, § 3.8) : démonstratifs, anaphorique, identifiants, intensif, indéfinis et
# quantifieurs, employés comme déterminant ou seuls. Possessifs, relatifs, interrogatifs et unus à part.
PRONOMINAUX = {"hic", "ille", "iste", "is", "ipse", "idem", "omnis", "nullus", "ullus", "alius", "alter",
               "ceterus", "reliquus", "quisque", "quidam", "aliquis", "quisquam", "totus", "solus", "cunctus",
               "multus", "paucus", "uterque", "talis", "tantus"}


def determinans(p):
    """Pronom-déterminant de PRONOMINAUX (hic, ille, is, omnis, alius, multus…) : employé comme déterminant
    (det, amod ou nummod d'un nom de même cas) ou seul (tout autre emploi). Un hic adverbe (« ici ») est
    laissé de côté. Analyse : emploi et catégorie."""
    for m in p["mots"]:
        l = u_i(m["lemme"])
        if l not in PRONOMINAUX or m["upos"] == "ADV" or not m["tete"]:
            continue
        h = par_id(p, m["tete"])
        adn = (h["upos"] in ("NOUN", "PROPN") and m["rel"] in ("det", "amod", "nummod")
               and m["feats"].get("Case") == h["feats"].get("Case"))
        cibles = [m["id"], h["id"]] if adn else [m["id"]]
        yield f"{'@adn' if adn else '@seul2'} : {m['upos']}", cibles, l in ("hic", "ille", "is")


# Discours direct (Pinkster, II, § 14.25) : verbes qui ne servent qu'à l'introduire, et verbes de parole qui
# l'introduisent aussi (dico, respondeo…), comptés seulement devant une proposition finie sans conjonction.
PAROLE = {"inquam", "aio"}
PAROLE2 = {"dico", "respondeo", "clamo", "exclamo", "conclamo", "intono", "for", "loquor", "interrogo", "inclamo"}
DISCOURS = ("ccomp", "parataxis", "obj", "dep", "xcomp", "csubj")


def oratio(p):
    """Discours direct introduit par inquam, aio ou un verbe de parole. Le verbe est laissé de côté s'il
    régit une infinitive ou une conjonction (aiunt nos dicere, ait quod… : discours indirect). Pour dico,
    respondeo, clamo…, le discours doit être une proposition à l'indicatif ou à l'impératif, sans conjonction.
    Analyse : le discours dépend du verbe (relation du discours), le verbe dépend du discours (relation du
    verbe), ou le discours n'est pas dans la phrase (PROIEL découpe souvent ait illi et la réplique en deux
    phrases ; ne vaut que pour inquam et aio)."""
    for m in p["mots"]:
        l = u_i(m["lemme"])
        if l not in PAROLE and l not in PAROLE2:
            continue
        ks = enfants(p, m)
        if any(k["rel"] == "mark" or k["feats"].get("VerbForm") == "Inf" for k in ks):
            continue
        d = [k for k in ks if k["rel"].startswith(DISCOURS) and "relcl" not in k["rel"]
             and k["upos"] not in ("PUNCT", "ADP", "CCONJ") and k["feats"].get("VerbForm") != "Inf"
             and not any(g["rel"] == "mark" for g in enfants(p, k))]
        if l in PAROLE2:
            d = [k for k in d if k["feats"].get("Mood") in ("Ind", "Imp")
                 and u_i(k["lemme"]) not in ("capio", "incipio", "coepi")]
        h = par_id(p, m["tete"]) if m["tete"] else None
        if d:
            yield f"@discours : {d[0]['rel']} → @parole", [m["id"], d[0]["id"]], l in PAROLE
        elif m["rel"].startswith("parataxis") and (l in PAROLE or h["feats"].get("Mood") in ("Ind", "Imp")):
            yield f"@parole : {m['rel']} → @discours", [m["id"], m["tete"]], l in PAROLE
        elif l in PAROLE and not any(k["upos"] in ("VERB", "AUX", "NOUN", "ADJ", "PRON")
                                     and k["rel"] in ("conj", "advcl") for k in ks):
            yield "@isole", [m["id"]], True

# Subordonnants des propositions circonstancielles (Pinkster, II, ch. 16).
SUBORDINANTS = {"cum", "ubi", "quando", "postquam", "posteaquam", "antequam", "priusquam", "dum", "donec", "quoad",
                "quia", "quoniam", "si", "nisi", "ni", "sin", "etsi", "etiamsi", "tametsi", "quamquam",
                "quamuis", "quotiens"}


def circumstantiales(p):
    """Subordonnant d'une liste fermée (cum, ubi, quando, postquam, dum, quia, quoniam, quod, si, nisi,
    quamquam…). cum préposition (ADP ou case) est laissé de côté ; quod est traité avec les complétives. Analyse :
    catégorie et relation du subordonnant ; s'il est mark, relation de la proposition qu'il introduit."""
    for m in p["mots"]:
        f = u_i(m["forme"].lower())
        if f not in SUBORDINANTS or not m["tete"]:
            continue
        if f == "cum" and (m["upos"] == "ADP" or m["rel"] == "case"):
            continue
        h = par_id(p, m["tete"])
        if m["rel"] == "mark":
            yield f"{m['upos']} mark · {h['rel']}", [m["id"], h["id"]], f in ("ubi", "quando")
        else:
            yield f"{m['upos']} {m['rel']}", [m["id"]], f in ("ubi", "quando")


# Particules interrogatives (Pinkster, I, § 6.x ; II, § 15.50–15.55).
INTERROGATIVES = {"num", "nonne", "an", "utrum", "numquid", "ecquid", "necne"}


def enclitique_ne(p, i):
    """-ne découpé de son hôte (estne → est + ne) : le texte porte l'hôte suivi de ne, sans espace ; ne pas
    confondre avec ne + que / ne + c (neque, nec découpés)."""
    m = p["mots"][i]
    if m["forme"].lower() != "ne" or i == 0:
        return False
    suivant = p["mots"][i + 1]["forme"].lower() if i + 1 < len(p["mots"]) else ""
    if suivant in ("que", "c", "u", "ue"):
        return False
    hote = p["mots"][i - 1]["forme"]
    return re.search(r"(?<![\w])" + re.escape(hote) + r"ne(?![\w])", p["texte"], re.I) is not None


def interrogatio(p):
    """Particule interrogative : -ne enclitique découpé, num, nonne, an, utrum, numquid, ecquid, necne (an
    déterminant ou préposition, abréviation des chartes, est laissé de côté). Analyse : catégorie et relation
    de la particule, puis relation de la proposition dont elle dépend (root : question directe ; ccomp :
    question indirecte)."""
    for i, m in enumerate(p["mots"]):
        f = u_i(m["forme"].lower())
        if not m["tete"] or not (f in INTERROGATIVES or enclitique_ne(p, i)):
            continue
        if m["upos"] in ("DET", "ADP", "NOUN"):
            continue
        h = par_id(p, m["tete"])
        mot = "-ne" if f == "ne" else f
        yield f"{mot} : {m['upos']} {m['rel']} · {h['rel']}", [m["id"], h["id"]], f in ("ne", "num", "utrum")


def tete_categorie(p, h):
    """« prédicat » si la tête est un verbe ou porte une copule ou un sujet ; sinon sa catégorie."""
    if h["upos"] in ("VERB", "AUX") or any(x["tete"] == h["id"] and x["rel"] in ("cop", "nsubj", "nsubj:pass", "csubj")
                                          for x in p["mots"]):
        return "@predicat"
    return h["upos"]


def negatio(p):
    """Négateur : non, haud, et ne qui n'introduit pas de proposition (ne prohibitif, ne… quidem) : ne qui
    est mark, -ne enclitique, ne de neque découpé (ne + que) sont écartés. Analyse : catégorie et relation du
    négateur, puis nature de sa tête (prédicat de la proposition, ou mot qu'il nie localement)."""
    for i, m in enumerate(p["mots"]):
        f = u_i(m["forme"].lower())
        if f not in ("non", "haud", "ne") or not m["tete"]:
            continue
        if f == "ne":
            suivant = p["mots"][i + 1]["forme"].lower() if i + 1 < len(p["mots"]) else ""
            if m["rel"] == "mark" or suivant in ("que", "c") or enclitique_ne(p, i):
                continue
        h = par_id(p, m["tete"])
        yield f"{f} : {m['upos']} {m['rel']} → {tete_categorie(p, h)}", [m["id"], h["id"]], f != "non"


# Connecteurs et particules de phrase (Pinkster, II, ch. 24).
CONNECTEURS = ("nam", "namque", "enim", "etenim", "autem", "igitur", "itaque", "ergo", "uero", "tamen", "at",
               "ceterum", "quippe", "nempe")


def particulae(p):
    """Connecteur de phrase d'une liste fermée (nam, namque, enim, etenim, autem, igitur, itaque, ergo, uero,
    tamen, at, ceterum, quippe, nempe ; at préposition des chartes écarté). Analyse : catégorie et relation."""
    for m in p["mots"]:
        f = u_i(m["forme"].lower())
        if f not in CONNECTEURS or not m["tete"] or m["upos"] in ("ADP", "ADJ", "NOUN"):
            continue
        yield f"{f} : {m['upos']} {m['rel']}", [m["id"]], f in ("itaque", "uero", "tamen", "at", "ergo")


# Prépositions (Pinkster, I, § 12.23–12.29).
PREP_ADV = {"ante", "post", "contra", "circa", "circum", "prope", "supra", "infra", "intra", "extra", "iuxta",
            "ultra", "citra", "coram", "pone", "subter", "usque", "tenus", "propter", "secundum"}
PRON_CUM = {"me", "te", "se", "nobis", "uobis", "quo", "qua", "quibus"}
SOUDES_CUM = {"mecum", "tecum", "secum", "nobiscum", "uobiscum", "quocum", "quacum", "quibuscum"}


def praepositiones(p):
    """Trois cas : (1) mecum, tecum, quibuscum… soudé ou découpé ; (2) causa, gratia avec un génitif dépendant ;
    (3) mot d'une liste de prépositions qui sont aussi adverbes (ante, post, contra, circa, prope, usque…).
    Analyse : catégorie et relation, et pour (3) la présence d'un régime (mot qu'il marque en case)."""
    M = p["mots"]
    for i, m in enumerate(M):
        f = u_i(m["forme"].lower())
        if not m["tete"]:
            continue
        if f in SOUDES_CUM:
            yield f"mecum : @soude {m['upos']} {m['rel']}", [m["id"]], True
        elif f == "cum" and i > 0 and u_i(M[i - 1]["forme"].lower()) in PRON_CUM and m["upos"] != "SCONJ" \
                and m["rel"] != "mark":
            yield f"mecum : @decoupe cum {m['upos']} {m['rel']}", [M[i - 1]["id"], m["id"]], False
        elif u_i(m["lemme"]) in ("causa", "gratia") and m["feats"].get("Case") == "Abl" and any(
                x["tete"] == m["id"] and x["feats"].get("Case") == "Gen" and x["rel"] in ("nmod", "obl", "case")
                for x in M) and not any(x["tete"] == m["id"] and x["rel"] == "case" for x in M):
            yield f"causa, gratia + @gen : {m['upos']} {m['rel']}", [m["id"]], u_i(m["lemme"]) == "gratia"
        elif f in PREP_ADV:
            yield f"{f} : {m['upos']} {m['rel']}", [m["id"]], m["upos"] != "ADP"


def nomen(p):
    """Dépendant nominal (NOUN, PROPN, PRON) d'un nom, sans préposition : (1) au même cas que sa tête et à deux
    mots au plus, sans conjonction (apposition : urbs Roma, Petrus apostolus) ; (2) au génitif ; (3) à
    l'ablatif ou au datif. Analyse : relation."""
    M = p["mots"]
    pos = {m["id"]: i for i, m in enumerate(M)}
    for m in M:
        if not m["tete"] or m["upos"] not in ("NOUN", "PROPN", "PRON"):
            continue
        h = par_id(p, m["tete"])
        if h["upos"] not in ("NOUN", "PROPN"):
            continue
        enfants = [x for x in M if x["tete"] == m["id"]]
        if any(x["rel"] in ("case", "cc", "mark") for x in enfants):
            continue
        cas, cas_h = m["feats"].get("Case"), h["feats"].get("Case")
        if cas and cas == cas_h and abs(pos[m["id"]] - pos[h["id"]]) <= 2 and m["rel"] in (
                "appos", "flat", "flat:name", "nmod", "compound", "advcl:pred", "acl", "amod", "dep"):
            yield f"@memecas : {m['rel']}", [m["id"], h["id"]], True
        elif cas == cas_h and m["rel"] in ("nsubj", "nsubj:pass", "det", "conj", "orphan"):
            continue
        elif cas == "Gen":
            yield f"@gen : {m['rel']}", [m["id"], h["id"]], False
        elif cas in ("Abl", "Dat"):
            yield f"{cas} : {m['rel']}", [m["id"], h["id"]], False


INTERJECTIONS = {"o", "heu", "eheu", "heus", "eho", "ecce", "en", "em", "uae", "pro", "ehem", "euge", "eia", "hercle",
                 "pol", "edepol", "mehercule", "mehercle", "ecastor", "age", "agite", "agedum"}


def uocatiuus(p):
    """(1) Nom, nom propre ou adjectif au vocatif, ou mot en relation vocative ; (2) interjection d'une liste
    fermée (o, heu, eheu, heus, ecce, en, uae, pro, hercle, pol, age…). Analyse : catégorie et relation."""
    for m in p["mots"]:
        if not m["tete"]:
            continue
        f = u_i(m["forme"].lower())
        if f in INTERJECTIONS and m["upos"] in ("INTJ", "PART", "ADV", "VERB"):
            if f == "pro" and m["upos"] != "INTJ":
                continue
            yield f"{f} : {m['upos']} {m['rel']}", [m["id"]], f in ("o", "ecce", "age")
        elif m["rel"] == "vocative" or (m["feats"].get("Case") == "Voc" and m["upos"] in ("NOUN", "PROPN")):
            yield f"@voc : {m['upos']} {m['rel']}", [m["id"]], m["rel"] != "vocative"


CARDINAUX = {"duo", "tres", "quattuor", "quinque", "sex", "septem", "octo", "nouem", "decem", "undecim", "duodecim",
             "uiginti", "triginta", "quadraginta", "quinquaginta", "sexaginta", "septuaginta", "octoginta",
             "nonaginta", "centum", "ducenti", "trecenti", "quadringenti", "quingenti", "mille"}
ORDINAUX = {"primus", "secundus", "tertius", "quartus", "quintus", "sextus", "septimus", "octauus", "nonus",
            "decimus", "uicesimus", "centesimus", "millesimus"}
ROMAIN = re.compile(r"[IVXLCDM]{2,}\.?|[VX]\.?")


def numeri(p):
    """Nombre cardinal (duo… mille, milia), ordinal (primus…), ou chiffre romain d'au moins deux lettres (ou V,
    X). Analyse : catégorie et relation ; pour un cardinal qui dépend d'un autre nombre, « nombre composé »."""
    for m in p["mots"]:
        if not m["tete"]:
            continue
        l = u_i(m["lemme"]).lower()
        h = par_id(p, m["tete"])
        if l in CARDINAUX or m["forme"].lower() in ("milia", "millia"):
            if h["upos"] == "NUM" or u_i(h["lemme"]).lower() in CARDINAUX:
                yield f"@compose : {m['upos']} {m['rel']}", [m["id"], h["id"]], True
            else:
                yield f"@cardinal : {m['upos']} {m['rel']}", [m["id"]], False
        elif l in ORDINAUX:
            yield f"@ordinal : {m['upos']} {m['rel']}", [m["id"]], False
        elif ROMAIN.fullmatch(m["forme"]) and m["upos"] not in ("PROPN",):
            yield f"@romain : {m['upos']} {m['rel']}", [m["id"]], True


def nomina(p):
    """Deux noms propres voisins dont l'un dépend de l'autre : même cas (nom composé : Simon Petrus, Iesu Christi)
    ou cas différent (filiation : Dantes Alagherii). Plus : mot abrégé (Abbr=Yes, ou forme d'une à quatre lettres
    avec majuscule et point). Analyse : relation."""
    M = p["mots"]
    pos = {m["id"]: i for i, m in enumerate(M)}
    for m in M:
        if not m["tete"]:
            continue
        h = par_id(p, m["tete"])
        if m["upos"] == "PROPN" and h["upos"] == "PROPN" and abs(pos[m["id"]] - pos[h["id"]]) == 1:
            cle = "@memecas" if m["feats"].get("Case") == h["feats"].get("Case") else "@autrecas"
            yield f"{cle} : {m['rel']}", [m["id"], h["id"]], cle == "@memecas"
        elif m["feats"].get("Abbr") == "Yes" or re.fullmatch(r"[A-Z][a-z]{0,3}\.", m["forme"]):
            yield f"@abrege : {m['upos']} {m['rel']}", [m["id"]], False


IMPERSONNELS = {"oportet", "licet", "libet", "decet", "dedecet", "placet", "constat", "apparet", "accidit",
                "contingit", "interest", "refert", "pudet", "piget", "paenitet", "taedet", "miseret"}


def impersonalia(p):
    """(1) Verbe impersonnel d'une liste fermée : relation de son infinitif ou de sa proposition (« - » s'il
    n'en a pas) ; (2) pronom réfléchi sui / se : catégorie et relation."""
    M = p["mots"]
    for m in M:
        l = u_i(m["lemme"]).lower()
        if l in IMPERSONNELS and m["upos"] in ("VERB", "AUX") and m["feats"].get("Person", "3") == "3":
            prop = [x for x in M if x["tete"] == m["id"] and (x["feats"].get("VerbForm") == "Inf"
                    or any(y["tete"] == x["id"] and y["rel"] == "mark" for y in M))]
            rel = prop[0]["rel"] if prop else "-"
            yield f"{l} : @prop {rel}", [m["id"]] + ([prop[0]["id"]] if prop else []), rel != "csubj"
        elif l in ("sui", "se") and m["tete"]:
            yield f"se : {m['upos']} {m['rel']}", [m["id"]], False


DOUBLE_ACC = {"doceo", "edoceo", "dedoceo", "rogo", "interrogo", "oro", "posco", "reposco", "flagito", "postulo",
              "celo", "moneo", "admoneo", "traduco", "traicio", "transporto", "circumduco"}


def accusatiuus_duplex(p):
    """Verbe à double accusatif (doceo, rogo, posco, celo, moneo, traduco…) qui a deux dépendants nominaux à
    l'accusatif sans préposition. Analyse : relations des deux accusatifs, la personne (pronom personnel ou nom
    animé difficile à reconnaître) n'étant pas distinguée."""
    M = p["mots"]
    for m in M:
        if u_i(m["lemme"]).lower() not in DOUBLE_ACC or m["upos"] != "VERB":
            continue
        acc = [x for x in M if x["tete"] == m["id"] and x["feats"].get("Case") == "Acc"
               and x["upos"] in ("NOUN", "PRON", "PROPN", "DET")
               and not any(y["tete"] == x["id"] and y["rel"] == "case" for y in M)]
        if len(acc) >= 2:
            rels = " + ".join(sorted(x["rel"] for x in acc[:2]))
            yield rels, [m["id"]] + [x["id"] for x in acc[:2]], "iobj" in rels


def quod_quin(p):
    """Subordonnant quod, quin ou quominus employé comme mark (quod relatif, pronom, est écarté). Analyse :
    catégorie du subordonnant et relation de la proposition qu'il introduit."""
    for m in p["mots"]:
        f = u_i(m["forme"].lower())
        if f in ("quod", "quin", "quominus") and m["rel"] == "mark" and m["tete"]:
            h = par_id(p, m["tete"])
            yield f"{f} : {m['upos']} · {h['rel']}", [m["id"], h["id"]], h["rel"] not in ("advcl", "ccomp", "csubj")


MANIERE = {"sicut", "sicuti", "uelut", "ueluti", "tamquam", "quasi", "quemadmodum", "ceu", "prout"}
CORREL = {"tantus": "quantus", "talis": "qualis", "tot": "quot", "totiens": "quotiens"}
PROPOSITIONNELLES = ("advcl", "acl", "ccomp", "csubj", "xcomp", "obl:cmp", "root", "conj", "parataxis")


def correlatiuae(p):
    """(1) Subordonnant de manière (sicut, uelut, tamquam, quasi, quemadmodum…) : relation de sa proposition,
    selon que sa tête est verbale ou non ; (2) tam… quam : la proposition de quam se rattache-t-elle au mot que
    modifie tam ? (3) tantus… quantus, talis… qualis, tot… quot : la proposition du relatif se rattache-t-elle au
    corrélatif ?"""
    M = p["mots"]
    for m in M:
        f = u_i(m["forme"].lower())
        if f in MANIERE and m["tete"] and m["rel"] in ("mark", "advmod", "advcl", "cc"):
            h = par_id(p, m["tete"])
            verbe = h["upos"] in ("VERB", "AUX") or any(x["tete"] == h["id"] and x["rel"] in ("cop", "aux") for x in M)
            yield (f"{f} : {m['upos']} {m['rel']} · {h['rel']} ({'@surverbe' if verbe else '@surnom'})",
                   [m["id"], h["id"]], h["rel"] not in ("advcl:cmp",))
        elif f == "tam" and m["tete"]:
            q = [x for x in M if x["id"] > m["id"] and u_i(x["forme"].lower()) == "quam" and x["tete"]]
            if q:
                h = par_id(p, q[0]["tete"])
                ou = "@gradue" if h["tete"] == m["tete"] else ("@correl" if h["tete"] == m["id"] else "@ailleurs")
                yield f"tam… quam : {h['rel']} · {ou}", [m["id"], q[0]["id"], h["id"]], ou != "@gradue"
        elif u_i(m["lemme"]).lower() in CORREL and m["tete"]:
            rel = CORREL[u_i(m["lemme"]).lower()]
            q = [x for x in M if x["id"] > m["id"] and u_i(x["lemme"]).lower() == rel]
            if q:
                x = q[0]
                while x["tete"] and not x["rel"].startswith(PROPOSITIONNELLES):
                    x = par_id(p, x["tete"])
                ou = "@correl" if x["tete"] == m["id"] else ("@tete" if x["tete"] == m["tete"] else "@ailleurs")
                yield f"{u_i(m['lemme']).lower()}… {rel} : {x['rel']} · {ou}", [m["id"], q[0]["id"], x["id"]], ou != "@correl"


def extra(p):
    """Éléments extérieurs à la proposition et signes : relations dislocated, parataxis, reparandum, dep (avec
    leur position par rapport à la tête), et ponctuation finale (rattachée à la racine ou non)."""
    M = p["mots"]
    for m in M:
        r = m["rel"]
        if r.startswith(("dislocated", "parataxis", "reparandum")) or r == "dep":
            yield f"{r} · {'@avant' if m['id'] < m['tete'] else '@apres'}", [m["id"], m["tete"]], r not in ("dislocated", "parataxis")
    ponct = [m for m in M if m["upos"] == "PUNCT"]
    if ponct and ponct[-1]["id"] == M[-1]["id"] and ponct[-1]["tete"]:
        h = par_id(p, ponct[-1]["tete"])
        yield f"punct final · {'@racine' if h['rel'] == 'root' else '@ailleurs2'}", [ponct[-1]["id"], h["id"]], h["rel"] != "root"


FIGEES_OUI = ["quam ob rem", "qua re", "qua propter", "quo modo", "quem ad modum", "nihilo minus", "nihilo setius",
              "me hercule", "me hercle", "id est", "ut puta", "simul ac", "simul atque", "ut primum",
              "postea quam", "ante quam", "prius quam", "etiam si", "tam etsi", "ne quidem", "usque quaque",
              "ad usque", "de inter", "de sub"]
FIGEES_NON = ["una cum", "res publica", "rei publicae", "rem publicam", "re publica", "ius iurandum",
              "pater familias", "patres familias", "ita ut", "ita quod", "eo quod", "quod si", "quod nisi",
              "non nulli", "usque ad", "usque in", "qui supra", "simul cum", "sicut et", "necnon et"]


def fixed(p):
    """Suites de mots d'une liste : expressions que la règle tient pour figées (fixed) ou non. Pour chaque
    occurrence contiguë, la suite est « figée » si tous les mots après le premier en dépendent en fixed,
    sinon « analysée »."""
    M = p["mots"]
    formes = [u_i(m["forme"].lower()) for m in M]
    for liste, oui in ((FIGEES_OUI, True), (FIGEES_NON, False)):
        for e in liste:
            mots = e.split()
            n = len(mots)
            for i in range(len(M) - n + 1):
                if formes[i:i + n] == mots:
                    grp = M[i:i + n]
                    fig = all(x["rel"] == "fixed" and x["tete"] == grp[0]["id"] for x in grp[1:])
                    yield f"{e} : {'@figee' if fig else '@libre'}", [x["id"] for x in grp], fig != oui


ADJ_SUPIN = {"facilis", "difficilis", "dignus", "indignus", "mirabilis", "incredibilis", "optimus", "bonus",
             "horribilis", "turpis", "honestus", "iucundus", "utilis", "nefas", "fas", "opus", "memorabilis"}
VERBES_MOUV = {"eo", "uenio", "mitto", "proficiscor", "abeo", "redeo", "exeo", "uado", "curro", "pergo", "transeo",
               "duco", "uoco", "ambulo", "accedo", "concurro", "egredior", "reuertor", "remitto", "dimitto"}


def supinum(p):
    """Supin : forme portant VerbForm=Sup, ou forme en -u dépendant d'un adjectif d'une liste (facilis, dignus,
    mirabilis…), ou forme en -um d'un verbe dépendant d'un verbe de mouvement. Analyse : catégorie et relation."""
    M = p["mots"]
    for m in M:
        if not m["tete"]:
            continue
        h = par_id(p, m["tete"])
        f = u_i(m["forme"].lower())
        sup = m["feats"].get("VerbForm") == "Sup"
        u = f.endswith("tu") or f.endswith("su")
        um = f.endswith("tum") or f.endswith("sum")
        if sup or (u and u_i(h["lemme"]).lower() in ADJ_SUPIN and m["upos"] in ("NOUN", "VERB")) or \
                (um and m["upos"] == "VERB" and m["feats"].get("VerbForm") not in ("Part", "Inf", "Fin")
                 and u_i(h["lemme"]).lower() in VERBES_MOUV and m["feats"].get("Case") in (None, "Acc")):
            k = "@sup1" if f.endswith("m") else "@sup2"
            yield f"{k} : {m['upos']} {m['rel']}", [m["id"], h["id"]], m["rel"] not in ("advcl",)


FOCALISANTS = ["etiam", "quoque", "solum", "tantum", "tantummodo", "solummodo", "modo", "dumtaxat", "saltem",
               "demum", "praesertim", "imprimis"]


def focus(p):
    """Particules d'emphase (Pinkster § 22.20-22.24) : etiam, quoque, solum, tantum, modo, saltem, demum,
    praesertim… et et / uel quand ils ne sont pas coordonnants. Analyse : catégorie et relation. Sont écartés
    modo et solum noms, tantum et solum déterminants, quoque forme de quisque."""
    M = p["mots"]
    for m in M:
        f = u_i(m["forme"].lower())
        if not m["tete"]:
            continue
        if f in FOCALISANTS:
            if m["upos"] in ("NOUN", "DET", "ADJ", "PRON") or (f == "modo" and m["upos"] == "SCONJ"):
                continue
            yield f"{f} : {m['upos']} {m['rel']}", [m["id"]], m["rel"] != "advmod:emph"
        elif f in ("et", "uel") and m["rel"] not in ("cc", "conj", "fixed", "reparandum", "mark", "case"):
            yield f"{f} « même » : {m['upos']} {m['rel']}", [m["id"]], m["rel"] != "advmod:emph"


FORMES_LEMME = {"se", "sibi", "sese", "ac", "nec", "maior", "maiorem", "melior", "optimus", "maxime", "magis",
                "proximus", "proxime", "e", "nil", "summus", "plurimi", "minus", "melius"}
DEPONENTS = {"sequor", "loquor", "utor", "fruor", "hortor", "conor", "arbitror", "proficiscor", "nascor", "morior",
             "patior", "orior", "uereor", "polliceor", "mereor", "uideor"}


def lemmata(p):
    """Conventions de lemme et de traits : lemme donné à quelques formes (se, ac, nec, maior, maxime…), Voice
    des verbes déponents à un mode personnel, et présence de v ou j consonantiques dans les lemmes."""
    for m in p["mots"]:
        f = u_i(m["forme"].lower())
        l = m["lemme"]
        if f in FORMES_LEMME and m["upos"] not in ("PUNCT", "X"):
            yield f"{f} → {l}", [m["id"]], False
        if u_i(l).lower() in DEPONENTS and m["feats"].get("VerbForm") == "Fin":
            v = m["feats"].get("Voice", "-")
            yield f"@deponent : Voice={v}", [m["id"]], v != "Pass"
        if m["upos"] in ("VERB", "NOUN", "ADJ") and ("v" in l or "j" in l):
            yield "@vj", [m["id"]], False


def complementa(p):
    """Proposition (verbe à l'infinitif ou à un mode personnel, hors participes et relatives) qui dépend d'un nom
    ou d'un adjectif sans copule. Analyse : tête nom ou adjectif, infinitif ou proposition finie, relation."""
    M = p["mots"]
    for m in M:
        if not m["tete"] or m["upos"] not in ("VERB", "AUX") or m["feats"].get("VerbForm") in ("Part", "Gdv", "Ger", "Sup"):
            continue
        if not m["rel"].split(":")[0] in ("acl", "ccomp", "xcomp", "csubj") or m["rel"] == "acl:relcl":
            continue
        h = par_id(p, m["tete"])
        if h["upos"] not in ("NOUN", "ADJ"):
            continue
        cop = any(x["tete"] == h["id"] and x["rel"] == "cop" for x in M)
        if cop and m["rel"].startswith("csubj"):
            continue
        t = "@inf" if m["feats"].get("VerbForm") == "Inf" else "@fin"
        k = "@surnomc" if h["upos"] == "NOUN" else "@suradj"
        attendu = "acl" if h["upos"] == "NOUN" else ("xcomp" if t == "@inf" else "ccomp")
        yield f"{k} · {t} : {m['rel']}", [h["id"], m["id"]], m["rel"] != attendu


def modus(p):
    """Souhaits et injonctions : utinam et o si ; age, agite, sis, sodes ; facio, uolo, nolo, malo, uideo, caueo
    (à l'impératif ou au subjonctif, hors 3e personne) avec un subjonctif sans subordonnant. Analyse : catégorie
    et relation, ou relation du subjonctif."""
    M = p["mots"]
    for m in M:
        if not m["tete"]:
            continue
        f = u_i(m["forme"].lower())
        if f in ("utinam", "age", "agite", "agedum", "sis", "sodes") and m["upos"] != "AUX":
            yield f"{f} : {m['upos']} {m['rel']}", [m["id"]], False
        elif f == "o" and any(x["id"] == m["id"] + 1 and u_i(x["forme"].lower()) == "si" for x in M):
            yield f"o si : {m['upos']} {m['rel']}", [m["id"], m["id"] + 1], False
        l = u_i(m["lemme"]).lower()
        if l in ("facio", "uolo", "nolo", "malo", "uideo", "caueo") and m["feats"].get("Mood") in ("Imp", "Sub") \
                and m["feats"].get("Person") != "3":
            for x in M:
                if x["tete"] == m["id"] and x["feats"].get("Mood") == "Sub" and \
                        not any(y["tete"] == x["id"] and y["rel"] in ("mark", "cc") for y in M) and x["id"] > m["id"] - 3:
                    yield f"{l} + subj. : {x['rel']}", [m["id"], x["id"]], x["rel"] != "ccomp"


def ordo(p):
    """Hyperbate : un adjectif ou déterminant (amod, det, nummod) séparé de son nom par au moins un mot qui ne
    dépend pas du groupe. Analyse : disjoint ou contigu, et relation."""
    M = p["mots"]
    tete = {m["id"]: m["tete"] for m in M}

    def sous(x, h):
        while x and x != h:
            x = tete.get(x)
        return x == h
    for m in M:
        if m["rel"] not in ("amod", "det", "nummod") or not m["tete"]:
            continue
        a, b = sorted((m["id"], m["tete"]))
        disj = any(not sous(x, m["tete"]) for x in range(a + 1, b) if x in tete and par_id(p, x)["upos"] != "PUNCT")
        yield f"{'@disj' if disj else '@cont'} : {m['rel']}", [m["id"], m["tete"]], False


PHENOMENES = {
    "copula": copula,
    "ablativus-absolutus": ablativus_absolutus,
    "accusativus-cum-infinitivo": accusativus_cum_infinitivo,
    "gerundium-gerundivum": gerundium_gerundivum,
    "coordinatio": coordinatio,
    "sine-verbo": sine_verbo,
    "ellipsis": ellipsis,
    "obliqui": obliqui,
    "participium": participium,
    "relativa": relativa,
    "ut-completiva": ut_completiva,
    "praedicatiuum": praedicatiuum,
    "substantiuum": substantiuum,
    "possessiuus": possessiuus,
    "agens": agens,
    "comparatio": comparatio,
    "complementum-obiecti": complementum_obiecti,
    "loca-tempora": loca_tempora,
    "determinans": determinans,
    "oratio": oratio,
    "circumstantiales": circumstantiales,
    "interrogatio": interrogatio,
    "negatio": negatio,
    "particulae": particulae,
    "praepositiones": praepositiones,
    "nomen": nomen,
    "uocatiuus": uocatiuus,
    "numeri": numeri,
    "nomina": nomina,
    "impersonalia": impersonalia,
    "accusatiuus-duplex": accusatiuus_duplex,
    "quod-quin": quod_quin,
    "correlatiuae": correlatiuae,
    "extra": extra,
    "fixed": fixed,
    "supinum": supinum,
    "focus": focus,
    "lemmata": lemmata,
    "complementa": complementa,
    "modus": modus,
    "ordo": ordo,
}

# Exemples supplémentaires, pour une analyse qui n'est pas la plus fréquente du treebank mais que la
# fiche discute : (treebank, analyse, filtre sur la phrase).
SUPPLEMENTS = {
    "sine-verbo": [("CIRCSE", "@tete : NOUN Dat", lambda p: "Tacitus" in p["sent_id"])],
    "ellipsis": [("CIRCSE", "orphan → root (@premier)", lambda p: "Tacitus" in p["sent_id"])],
    "participium": [("Perseus", "amod → @surnom", lambda p: p["sent_id"].startswith("phi0474.phi013"))],
    "relativa": [("Perseus", "acl:relcl → @surverbe", lambda p: p["sent_id"].startswith("phi0631.phi001"))],
    "praedicatiuum": [("Perseus", "xcomp → @surnom", lambda p: p["sent_id"].startswith("phi0975.phi001"))],
    "agens": [("CIRCSE", "a/ab : obl:agent", lambda p: True)],
    "comparatio": [("CIRCSE", "quam + @nom : mark · advcl:cmp → @ailleurs", lambda p: True),
                   ("CIRCSE", "quam + @nom : mark · obl:cmp → @cmp", lambda p: True)],
    "complementum-obiecti": [("CIRCSE", "@act : advcl:pred + obj", lambda p: True)],
    "loca-tempora": [("CIRCSE", "@direction : obj", lambda p: True),
                     ("PROIEL", "@direction : obl:arg", lambda p: True)],
    "determinans": [("PROIEL", "@seul2 : ADJ", lambda p: True),
                    ("ITTB", "@seul2 : PRON", lambda p: True)],
    "oratio": [("Perseus", "@discours : ccomp → @parole", lambda p: True),
               ("PROIEL", "@parole : parataxis → @discours", lambda p: True)],
    "circumstantiales": [("CIRCSE", "ADV advmod:lmod", lambda p: True),
                         ("PROIEL", "ADV mark · advcl:cmp", lambda p: True),
                         ("LLCT", "CCONJ mark · root", lambda p: True)],
    "interrogatio": [("CIRCSE", "an : PART cc · conj", lambda p: True),
                     ("PROIEL", "numquid : ADV advmod · root", lambda p: True),
                     ("UDante", "utrum : SCONJ mark · ccomp", lambda p: True)],
    "negatio": [("CIRCSE", "non : PART advmod:neg → NOUN", lambda p: True),
                ("Perseus", "ne : ADV advmod → @predicat", lambda p: True),
                ("ITTB", "non : PART conj → @predicat", lambda p: True)],
    "particulae": [("PROIEL", "at : ADV discourse", lambda p: True),
                   ("CIRCSE", "ergo : CCONJ cc", lambda p: True),
                   ("ITTB", "uero : ADV advcl", lambda p: True)],
    "praepositiones": [("ITTB", "mecum : @soude PRON obl", lambda p: True),
                       ("PROIEL", "causa, gratia + @gen : NOUN obl", lambda p: True),
                       ("LLCT", "post : ADP mark", lambda p: True)],
    "nomen": [("ITTB", "@memecas : nmod", lambda p: True),
              ("PROIEL", "@gen : det", lambda p: True),
              ("LLCT", "@memecas : flat", lambda p: True)],
    "uocatiuus": [("CIRCSE", "o : PART advmod:emph", lambda p: True),
                  ("PROIEL", "uae : INTJ root", lambda p: True),
                  ("LLCT", "@voc : PROPN obl:arg", lambda p: True)],
    "numeri": [("PROIEL", "@compose : NUM fixed", lambda p: True),
               ("ITTB", "@ordinal : NOUN advcl", lambda p: True),
               ("LLCT", "@ordinal : ADJ flat", lambda p: True)],
    "nomina": [("ITTB", "@memecas : nmod", lambda p: True),
               ("CIRCSE", "@memecas : conj", lambda p: True),
               ("UDante", "@autrecas : nmod", lambda p: True)],
    "impersonalia": [("PROIEL", "oportet : @prop ccomp", lambda p: True),
                     ("ITTB", "oportet : @prop -", lambda p: True),
                     ("UDante", "licet : @prop xcomp", lambda p: True)],
    "accusatiuus-duplex": [("PROIEL", "obj + obj", lambda p: True)],
    "quod-quin": [("ITTB", "quod : SCONJ · acl", lambda p: True),
                  ("UDante", "quin : SCONJ · advcl:cmp", lambda p: True),
                  ("ITTB", "quod : SCONJ · root", lambda p: True)],
    "correlatiuae": [("ITTB", "sicut : SCONJ mark · advcl (@surverbe)", lambda p: True),
                     ("PROIEL", "sicut : ADV mark · advcl:cmp (@surnom)", lambda p: True)],
    "extra": [("LLCT", "dislocated:obj · @apres", lambda p: True),
              ("PROIEL", "dislocated · @avant", lambda p: True),
              ("LLCT", "dep · @apres", lambda p: True),
              ("LLCT", "reparandum · @avant", lambda p: True)],
    "modus": [("PROIEL", "uideo + subj. : conj", lambda p: True)],
    "ordo": [("CIRCSE", "@disj : amod", lambda p: True)],
    "complementa": [("PROIEL", "@surnomc · @inf : ccomp", lambda p: True),
                    ("LLCT", "@surnomc · @inf : xcomp", lambda p: True),
                    ("PROIEL", "@suradj · @inf : ccomp", lambda p: True)],
    "lemmata": [("PROIEL", "se → se", lambda p: True),
                ("Perseus", "@deponent : Voice=Act", lambda p: True)],
    "focus": [("PROIEL", "etiam : ADV discourse", lambda p: True),
              ("ITTB", "et « même » : CCONJ advmod:emph", lambda p: True)],
    "fixed": [("LLCT", "una cum : @figee", lambda p: True),
              ("PROIEL", "quo modo : @figee", lambda p: True),
              ("ITTB", "ita quod : @figee", lambda p: True)],
}


# --- Choix des exemples --------------------------------------------------------------------------

def propre(p):
    return all(not re.search(r"\d", m["forme"]) for m in p["mots"])


def formulaire(p):
    """Formules et anonymisations des chartes (LLCT) : gardées en dernier recours."""
    return (p["texte"].lstrip().startswith(("+", "signum")) or "[" in p["texte"]
            or "supra legitur" in p["texte"] or "super legitur" in p["texte"])


def choisir(phrases, fonction, analyse_cible, existe=lambda p: True):
    candidats = []
    for p in phrases:
        n = sum(1 for m in p["mots"] if m["upos"] != "PUNCT")
        if not propre(p) or not existe(p):
            continue
        for analyse, cibles, bonus in fonction(p):
            if analyse == analyse_cible:
                ecart = 0 if 6 <= n <= 14 else min(abs(n - 6), abs(n - 14))
                candidats.append(((ecart, formulaire(p), not bonus, abs(n - 9), p["sent_id"]), p, cibles))
                break
    if not candidats:
        return None, []
    _, p, cibles = min(candidats, key=lambda c: c[0])
    return p, cibles


# --- Dessin des arbres en SVG --------------------------------------------------------------------

def niveaux(arcs):
    """Hauteur de chaque arc : un de plus que le plus haut des arcs qu'il couvre."""
    ordre = sorted(range(len(arcs)), key=lambda i: abs(arcs[i][1] - arcs[i][0]))
    niv = [0] * len(arcs)
    for i in ordre:
        a, b = sorted(arcs[i][:2])
        dedans = [niv[j] for j in ordre if j != i and niv[j] and a <= min(arcs[j][:2]) and max(arcs[j][:2]) <= b]
        niv[i] = 1 + max(dedans, default=0)
    return niv


def svg(noeuds, cibles=(), secondaires=()):
    """noeuds : [(clé, forme, étiquette sous la forme, clé de la tête ou None, relation)] dans l'ordre ;
    secondaires : [(clé de la tête, clé du dépendant, relation)], dessinées sous la ligne."""
    pos = {}
    x = 10
    largeurs = []
    for cle, forme, sous, _, _ in noeuds:
        l = max(len(forme) * 8.2, len(sous) * 6.4) + 18
        largeurs.append(l)
        pos[cle] = x + l / 2
        x += l
    largeur = x + 10
    arcs = [(pos[t], pos[c], rel) for c, _, _, t, rel in noeuds if t is not None and t in pos]
    racines = [(pos[c], rel) for c, _, _, t, rel in noeuds if t is None or t not in pos]
    sec = [(pos[t], pos[d], rel) for t, d, rel in secondaires if t in pos and d in pos]
    niv, niv_sec = niveaux(arcs), niveaux(sec)
    pas = 26
    haut = (max(niv, default=0) + 1) * pas + 16
    base = haut + 14
    bas = base + 22 + (max(niv_sec, default=0) * pas + 14 if sec else 0)
    out = [f'<svg class="arbre" xmlns="http://www.w3.org/2000/svg" width="{largeur:.0f}" height="{bas:.0f}" '
           f'viewBox="0 0 {largeur:.0f} {bas:.0f}" role="img">']
    for (xt, xd, rel), n in zip(arcs, niv):
        y = base - 14 - n * pas
        dx = 4 if xd > xt else -4
        out.append(f'<path class="arc" d="M{xt + dx:.1f},{base - 14} L{xt + dx:.1f},{y} L{xd:.1f},{y} L{xd:.1f},{base - 16}"/>')
        out.append(f'<path class="pointe" d="M{xd - 3.5:.1f},{base - 22} L{xd:.1f},{base - 15} L{xd + 3.5:.1f},{base - 22} Z"/>')
        out.append(etiquette((xt + xd) / 2, y, rel))
    for xr, rel in racines:
        out.append(f'<path class="arc" d="M{xr:.1f},8 L{xr:.1f},{base - 16}"/>')
        out.append(f'<path class="pointe" d="M{xr - 3.5:.1f},{base - 22} L{xr:.1f},{base - 15} L{xr + 3.5:.1f},{base - 22} Z"/>')
        out.append(etiquette(xr, 12, rel))
    for (xt, xd, rel), n in zip(sec, niv_sec):
        y = base + 22 + n * pas
        out.append(f'<path class="arc secondaire" d="M{xt:.1f},{base + 10} L{xt:.1f},{y} L{xd:.1f},{y} L{xd:.1f},{base + 10}"/>')
        out.append(etiquette((xt + xd) / 2, y, rel))
    for (cle, forme, sous, _, _), l in zip(noeuds, largeurs):
        classe = "forme cible" if cle in cibles else "forme"
        out.append(f'<text class="{classe}" x="{pos[cle]:.1f}" y="{base}" text-anchor="middle">{html.escape(forme)}</text>')
        if sous:
            out.append(f'<text class="sous" x="{pos[cle]:.1f}" y="{base + 13}" text-anchor="middle">{html.escape(sous)}</text>')
    out.append("</svg>")
    return "".join(out)


def etiquette(x, y, texte):
    l = len(texte) * 6.4 + 6
    return (f'<rect class="fond" x="{x - l / 2:.1f}" y="{y - 7}" width="{l:.1f}" height="13" rx="3"/>'
            f'<text class="rel" x="{x:.1f}" y="{y + 3.5}" text-anchor="middle">{html.escape(texte)}</text>')


def svg_ud(p, cibles):
    return svg([(m["id"], m["forme"], m["upos"], m["tete"] or None, m["rel"]) for m in p["mots"]], set(cibles))


def svg_ldt(phrase, cibles):
    return svg([(w["id"], w["forme"], w["postag"], w["tete"] if w["tete"] not in ("", "0") else None, w["rel"])
                for w in phrase["mots"]], set(cibles))


def svg_proiel(phrase, cibles):
    toks = phrase["tokens"]
    noeuds = [(t["id"], t["forme"], t["pos"] if not t["vide"] else "", t["tete"], t["rel"]) for t in toks]
    noeuds = [n for n, t in zip(noeuds, toks) if not t["vide"]] + [n for n, t in zip(noeuds, toks) if t["vide"]]
    sec = [(t["id"], cible, rel) for t in toks for cible, rel in t["slash"]]
    return svg(noeuds, set(cibles), sec)


# --- Écriture des fragments ----------------------------------------------------------------------

def libelle(analyse, t):
    for cle in ("@hote", "@autre", "@tete", "@part", "@nom", "@inf", "@acc", "@premier", "@suivant", "@seule", "@surnom", "@surverbe", "@liaison", "@propre", "@origine", "@cmp", "@ailleurs", "@prop", "@pass", "@act", "@tempsabl", "@duree", "@locatif", "@direction", "@origine2", "@adn", "@seul2", "@parole", "@discours", "@isole", "@predicat", "@soude", "@decoupe", "@gen", "@memecas", "@voc", "@compose", "@cardinal", "@ordinal", "@romain", "@autrecas", "@abrege"):
        analyse = analyse.replace(cle, t[cle])
    return analyse.replace("|", "/")


def bloc(titre, lignes):
    corps = "\n".join("        " + l for l in lignes)
    return f'??? note "{titre}"\n\n    ```text\n{corps}\n    ```\n'


def citation(p):
    return f"`{p['sent_id']}`" + (f" ({p['source']})" if p["source"] and p["source"] != p["sent_id"] else "")


def traduction(tr, tb, sent_id, langue):
    r = tr.get((tb, sent_id))
    if not (r and r.get(langue)):
        return ""
    return f"\n*« {r[langue]} »*\n" if langue == "fr" else f"\n*“{r[langue]}”*\n"


def lignes_ldt(phrase):
    return [f"{w['id']}\t{w['forme']}\t{w['lemme']}\t{w['postag']}\t{w['tete']}\t{w['rel']}" for w in phrase["mots"]]


def lignes_proiel(phrase):
    out = []
    for t in phrase["tokens"]:
        sl = " ".join(f"slash:{r}→{c}" for c, r in t["slash"])
        out.append("\t".join([t["id"], t["forme"], t["lemme"] or "_", t["pos"] or "_", t["morph"] or "_",
                              t["tete"] or "_", t["rel"]] + ([sl] if sl else [])))
    return out


def ecrire(slug, tbs, ldt, proiel, tr):
    fonction = PHENOMENES[slug]
    supplements = SUPPLEMENTS.get(slug, [])
    stats = {}
    for tb in TREEBANKS:
        c = collections.Counter()
        for p in tbs[tb]:
            for analyse, _, _ in fonction(p):
                c[analyse] += 1
        stats[tb] = c

    exemples = {}
    for tb in TREEBANKS:
        if not stats[tb]:
            exemples[tb] = (None, [])
            continue
        existe = lambda p: True
        if tb == "Perseus":
            existe = lambda p: tuple(p["sent_id"].split("@")) in ldt
        elif tb == "PROIEL":
            existe = lambda p: p["sent_id"] in proiel
        exemples[tb] = choisir(tbs[tb], fonction, stats[tb].most_common(1)[0][0], existe)

    for langue, t in TEXTES.items():
        lignes = [f"| {t['freq_tb']} | {t['freq_n']} | {t['freq_an']} |", "|---|---:|---|"]
        for tb in TREEBANKS:
            total = sum(stats[tb].values())
            if not total:
                lignes.append(f"| [{tb}](../normes/{PAGES[tb]}.md) | 0 | — |")
                continue
            top = " ; ".join(f"`{libelle(a, t)}` {100 * n / total:.0f} %" for a, n in stats[tb].most_common(4))
            lignes.append(f"| [{tb}](../normes/{PAGES[tb]}.md) | {total} | {top} |")
        with open(os.path.join(SORTIE, f"{slug}-frequences.{langue}.md"), "w", encoding="utf-8") as f:
            f.write("\n".join(lignes) + "\n")

        out = []
        for tb in TREEBANKS:
            p, cibles = exemples[tb]
            out.append(f"### {tb}\n")
            if p is None:
                out.append(f"{t['aucun']}\n")
                continue
            exemple(out, tb, p, cibles, t, langue, ldt, proiel, tr)
        for tb, analyse, filtre in supplements:
            p, cibles = choisir([q for q in tbs[tb] if filtre(q)], fonction, analyse)
            if p is not None:
                out.append(f"### {tb}{t['dp']} {t['supplement']} (`{libelle(analyse, t)}`)\n")
                exemple(out, tb, p, cibles, t, langue, ldt, proiel, tr)
        with open(os.path.join(SORTIE, f"{slug}-exemples.{langue}.md"), "w", encoding="utf-8") as f:
            f.write("\n".join(out))
    return {tb: (exemples[tb][0] or {}).get("sent_id") for tb in TREEBANKS}


def exemple(out, tb, p, cibles, t, langue, ldt, proiel, tr):
    """Une phrase UD : texte, traduction, source, arbre, lignes CoNLL-U et, pour Perseus et PROIEL, la
    même phrase dans son format d'origine."""
    out.append(f"> {html.escape(p['texte'])}\n")
    out.append(traduction(tr, tb, p["sent_id"], langue))
    out.append(f"{t['source']}{t['dp']} UD_Latin-{tb} r2.18, {citation(p)} — {t['licence']} {LICENCES[tb]} "
               f"— [{t['norme']}](../normes/{PAGES[tb]}.md)\n")
    out.append(f'<div class="arbre-cadre">{svg_ud(p, cibles)}</div>\n')
    out.append(bloc(t["conllu"], p["lignes"]))
    if tb == "Perseus":
        cle = tuple(p["sent_id"].split("@"))
        nat = ldt[cle]
        ids = [str(i) for i in cibles] if len(nat["mots"]) == len(p["mots"]) else []
        out.append(f"#### {t['natif']}{t['dp']} LDT 2.1\n")
        out.append(f"{t['source']}{t['dp']} Latin Dependency Treebank 2.1, `{cle[0]}`, {t['phrase']} {cle[1]}"
                   f" ({nat['subdoc']}) — {t['licence']} {LICENCES['LDT']} — [{t['norme']}](../normes/ldt.md)\n")
        out.append(f'<div class="arbre-cadre">{svg_ldt(nat, ids)}</div>\n')
        out.append(bloc(t["natif_lignes"], lignes_ldt(nat)))
    if tb == "PROIEL":
        nat = proiel[p["sent_id"]]
        reels = [x["id"] for x in nat["tokens"] if not x["vide"]]
        ids = [reels[i - 1] for i in cibles if i <= len(reels)] if len(reels) == len(p["mots"]) else []
        out.append(f"#### {t['natif']}{t['dp']} PROIEL\n")
        out.append(f"{t['source']}{t['dp']} PROIEL treebank, `{nat['fichier']}`, {t['phrase']} {p['sent_id']}"
                   f" ({nat['titre']}) — {t['licence']} {LICENCES['PROIEL natif']} "
                   f"— [{t['norme']}](../normes/proiel.md). ∅ = {t['vide']}{';' if t['dp'] == ':' else ' ;'} {t['secondaire']}.\n")
        out.append(f'<div class="arbre-cadre">{svg_proiel(nat, ids)}</div>\n')
        out.append(bloc(t["natif_lignes"], lignes_proiel(nat)))


def main():
    os.makedirs(SORTIE, exist_ok=True)
    tbs, ldt, proiel, tr = charger_ud(), charger_ldt(), charger_proiel(), charger_traductions()
    for slug in PHENOMENES:
        choix = ecrire(slug, tbs, ldt, proiel, tr)
        print(slug, choix)


if __name__ == "__main__":
    main()
