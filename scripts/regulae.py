"""Rassemble les règles des fiches dans docs/regulae.{fr,en}.md.

Chaque fiche contient une section « Règle » / « Rule » dont le bloc
`!!! abstract` énumère des règles numérotées (**COP-1.** …). Ce script
en reprend l'énoncé, dans l'ordre de la navigation, et écrit
la page qui sert de référence d'ensemble. Usage : python3 scripts/regulae.py
"""

import pathlib
import re

RACINE = pathlib.Path(__file__).resolve().parent.parent
DOCS = RACINE / "docs"

TEXTES = {
    "fr": {
        "section": "## Règle",
        "ancre": "regle",
        "entete": """# Règles d'annotation

Cette page rassemble les règles de la norme proposée par ce site. Chaque règle est rédigée, avec ses tests et ses fondements, dans la section « Règle » de sa fiche. On en reprend ici l'énoncé, sans les listes, les tests ni les fondements, avec un lien vers la fiche.

## Principes

La norme cherche à donner **une seule analyse** à chaque construction, sans laisser de choix à l'annotateur. Ses règles sont fixées dans cet ordre :

1. **Les guides généraux d'UD.** Ils fixent le cadre : la tête est le mot plein, la copule et les mots grammaticaux sont des dépendants, un argument propositionnel est `ccomp`/`xcomp` et un circonstant `advcl`. La norme ne s'en écarte jamais.
2. **L'analyse de Pinkster** (*The Oxford Latin Syntax*, 2015 et 2021). Quand UD laisse un choix, la règle suit la description que Pinkster donne de la construction, en particulier sa distinction entre argument et satellite, entre attribut obligatoire et prédicat secondaire, entre relative adnominale et autonome. La fiche cite chaque fois la section.
3. **La pratique majoritaire des treebanks.** Quand Pinkster ne tranche pas pour l'annotation, ou quand sa distinction ne peut pas être rendue en UD, la règle suit la majorité des six treebanks UD. Les chiffres sont donnés dans la fiche.
4. **Un critère formel.** Si une distinction ne peut se faire que par le sens, la règle la remplace par un test de forme : cas, voix, accord, ponctuation de l'édition, article du dictionnaire. Le test est indiqué sous la règle.

## Écarts avec la norme adnotationes-latinae

La plupart des règles reprennent la norme d'[adnotationes-latinae](normes/adnotationes.md), qui suit CIRCSE, ou en tranchent les questions ouvertes. Elles s'en écartent sur dix-sept points, validés : cinq pour suivre Pinkster, un pour suivre la page latine d'UD et CIRCSE, un pour suivre Pinkster et la majorité des treebanks, deux (validés le 11 décembre 2026) pour suivre Pinkster, et les huit derniers (validés le 12 décembre 2026) pour suivre Pinkster (*On Latin Adverbs*, 1972 ; *Oxford Latin Syntax*, § 3.22–3.27 et § 24.15) :

- **Participe apposé** ([PTC-2](phaenomena/participium.md#regle)) : rattaché au verbe en `advcl:pred`, et non au nom en `acl`.
- **Ablatif sans préposition d'une force** et origine après *natus* ([AG-3, AG-4](phaenomena/agens.md#regle)) : `obl`, et non `obl:agent`.
- **Complément d'un adjectif** (*dignus*, *plenus*, *cupidus*) ([OBQ-4](phaenomena/obliqui.md#regle)) : `obl:arg`.
- **Interrogatif, indéfini et relatif accordés à un nom** ([DET-3](phaenomena/determinans.md#regle)) : `DET`, et non `PRON` (*qui uir?*, *quis homo?*, *aliqua res*, *quo die*). Le lemme suit le mot, comme dans la norme : *quis*, *aliquis*, relatif *qui*.
- **Attribut de l'objet** ([OC-2](phaenomena/complementum-obiecti.md#regle)) : jamais `advcl:pred`.
- **Discours direct avec *inquit* en incise** ([OR-1](phaenomena/oratio.md#regle)) : le discours dépend du verbe en `ccomp:reported`, quelle que soit la place du verbe.
- ***igitur*, *ergo*, *itaque*** ([PAR-2](phaenomena/particulae.md#regle)) : connecteurs `discourse`, et non `CCONJ` `cc` (décisions 15 et 38), pour suivre Pinkster et tous les treebanks hors CIRCSE.
- **Nom accordé avec un pronom ou un sujet non exprimé** ([NOM-5](phaenomena/nomen.md#regle), [PRD-1](phaenomena/praedicatiuum.md#regle)) : `advcl:pred` ou `appos`, et non `xcomp`.
- **Participe dominant** ([PTC-3](phaenomena/participium.md#regle), [GER-2](phaenomena/gerundium-gerundivum.md#regle)) : le participe est la tête, et le nom son `nsubj:pass`, au lieu du participe `acl` du nom.
- ***ergo*, *quippe*** ([PAR-2](phaenomena/particulae.md#regle)) : `PART` `discourse`, et non `ADV`.
- ***uero*** ([PAR-2](phaenomena/particulae.md#regle)) : connecteur `PART` `discourse`, adverbe `ADV` `advmod` (réponse, *sed uero*).
- ***ceterum* « mais »** ([PAR-1](phaenomena/particulae.md#regle)) : `CCONJ` `cc`, et non `ADV` `advmod`.
- ***an* coordonnant** ([INT-4](phaenomena/interrogatio.md#regle)) : `CCONJ` `cc`, et non `PART`.
- ***o*** ([VOC-3](phaenomena/uocatiuus.md#regle)) : `INTJ` `discourse`, et non `PART` `advmod:emph` (décision 18), car Pinkster en fait une interjection d'appel et d'expression (§ 22.50, § 22.52).
- **Particule d'une question indirecte** ([INT-5](phaenomena/interrogatio.md#regle)) : `mark`, et non `discourse`, car Pinkster y voit la marque de la subordination, comme *si* (§ 15.49–15.50, § 15.57).
- **Particules exclusives et particularisantes** (*solum*, *tantum*, *saltem*) ([FOC-1](phaenomena/focus.md#regle)) : `advmod:emph`, et non `advmod`, car Pinkster en fait une seule classe avec *etiam* et *quoque* (§ 22.20).
- **Proposition juxtaposée explicative** ([CO-5](phaenomena/coordinatio.md#regle)) : `parataxis`, et non `conj`, car Pinkster distingue la coordination asyndétique de la connexion explicative de phrases (§ 19.14, § 24.47).

### Écarts proposés, en attente de validation

Une relecture de la norme complète d'adnotationes-latinae (le texte d'instructions de la chaîne d'annotation) a fait apparaître d'autres écarts. Six ont été validés (ci-dessus). Le suivant reste en attente, et les fiches les signalent :

- **Apostrophe dans une subordonnée** ([VOC-1](phaenomena/uocatiuus.md#regle)) : rattachée au prédicat principal, et non à celui de la subordonnée.

## Règles par fiche
""",
        "colonnes": "| Règle | Énoncé |\n|---|---|",
    },
    "en": {
        "section": "## Rule",
        "ancre": "rule",
        "entete": """# Annotation rules

This page gathers the rules of the standard proposed by this site. Each rule is written out, with its tests and its grounds, in the "Rule" section of its page. Only the statement is repeated here, without the lists, tests and grounds, with a link to the page.

## Principles

The standard aims to give **a single analysis** to every construction, leaving the annotator no choice. Its rules are set in this order:

1. **UD's general guidelines.** They set the frame: the content word is the head, the copula and function words are dependents, a clausal argument is `ccomp`/`xcomp` and an adjunct clause `advcl`. The standard never departs from them.
2. **Pinkster's analysis** (*The Oxford Latin Syntax*, 2015 and 2021). Where UD leaves a choice, the rule follows Pinkster's description of the construction, in particular his distinctions between argument and satellite, between obligatory complement and secondary predicate, and between adnominal and autonomous relative clauses. Each page cites the section.
3. **Majority treebank practice.** Where Pinkster does not settle the annotation, or where his distinction cannot be expressed in UD, the rule follows the majority of the six UD treebanks. The figures are given on each page.
4. **A formal criterion.** Where a distinction could only be drawn on meaning, the rule replaces it with a formal test: case, voice, agreement, the edition's punctuation, the dictionary entry. The test is given under the rule.

## Departures from the adnotationes-latinae norm

Most rules restate the [adnotationes-latinae](normes/adnotationes.md) norm, which follows CIRCSE, or settle its open questions. They depart from it on seventeen validated points: five to follow Pinkster, one to follow UD's Latin page and CIRCSE, one to follow Pinkster and most treebanks, two (validated on 11 December 2026) to follow Pinkster, and the last eight (validated on 12 December 2026) to follow Pinkster (*On Latin Adverbs*, 1972; *Oxford Latin Syntax*, § 3.22–3.27 and § 24.15):

- **Appositive participle** ([PTC-2](phaenomena/participium.md#rule)): attached to the verb as `advcl:pred`, not to the noun as `acl`.
- **Bare ablative of a force** and origin after *natus* ([AG-3, AG-4](phaenomena/agens.md#rule)): `obl`, not `obl:agent`.
- **Complement of an adjective** (*dignus*, *plenus*, *cupidus*) ([OBQ-4](phaenomena/obliqui.md#rule)): `obl:arg`.
- **Interrogative, indefinite and relative agreeing with a noun** ([DET-3](phaenomena/determinans.md#rule)): `DET`, not `PRON` (*qui uir?*, *quis homo?*, *aliqua res*, *quo die*). The lemma follows the word, as in that standard: *quis*, *aliquis*, relative *qui*.
- **Object complement** ([OC-2](phaenomena/complementum-obiecti.md#rule)): never `advcl:pred`.
- **Direct speech with inserted *inquit*** ([OR-1](phaenomena/oratio.md#rule)): the speech depends on the verb as `ccomp:reported`, wherever the verb stands.
- ***igitur*, *ergo*, *itaque*** ([PAR-2](phaenomena/particulae.md#rule)): `discourse` connectives, not `CCONJ` `cc` (decisions 15 and 38), to follow Pinkster and every treebank but CIRCSE.
- **Noun agreeing with a pronoun or an unexpressed subject** ([NOM-5](phaenomena/nomen.md#rule), [PRD-1](phaenomena/praedicatiuum.md#rule)): `advcl:pred` or `appos`, not `xcomp`.
- **Dominant participle** ([PTC-3](phaenomena/participium.md#rule), [GER-2](phaenomena/gerundium-gerundivum.md#rule)): the participle is the head and the noun its `nsubj:pass`, instead of the participle as `acl` of the noun.
- ***ergo*, *quippe*** ([PAR-2](phaenomena/particulae.md#rule)): `PART` `discourse`, not `ADV`.
- ***uero*** ([PAR-2](phaenomena/particulae.md#rule)): connective `PART` `discourse`, adverb `ADV` `advmod` (answers, *sed uero*).
- ***ceterum* "but"** ([PAR-1](phaenomena/particulae.md#rule)): `CCONJ` `cc`, not `ADV` `advmod`.
- ***an* as a coordinator** ([INT-4](phaenomena/interrogatio.md#rule)): `CCONJ` `cc`, not `PART`.
- ***o*** ([VOC-3](phaenomena/uocatiuus.md#rule)): `INTJ` `discourse`, not `PART` `advmod:emph` (decision 18), because Pinkster treats it as a summons and expressive interjection (§ 22.50, § 22.52).
- **Particle of an indirect question** ([INT-5](phaenomena/interrogatio.md#rule)): `mark`, not `discourse`, because Pinkster sees it as the mark of subordination, like *si* (§ 15.49–15.50, § 15.57).
- **Exclusive and particularizing particles** (*solum*, *tantum*, *saltem*) ([FOC-1](phaenomena/focus.md#rule)): `advmod:emph`, not `advmod`, because Pinkster puts them in a single class with *etiam* and *quoque* (§ 22.20).
- **Explanatory juxtaposed clause** ([CO-5](phaenomena/coordinatio.md#rule)): `parataxis`, not `conj`, because Pinkster separates asyndetic coordination from explanatory sentence connexion (§ 19.14, § 24.47).

### Proposed departures, awaiting validation

A review of the full adnotationes-latinae standard (the instruction text of its annotation pipeline) brought out further departures. Six have been validated (above). The next one is still pending, and the pages flag them:

- **Address inside a subordinate clause** ([VOC-1](phaenomena/uocatiuus.md#rule)): attached to the main predicate, not to the subordinate one.

## Rules by page
""",
        "colonnes": "| Rule | Statement |\n|---|---|",
    },
}

REGLE = re.compile(r"^\s*\*\*([A-Z]+-\d+)\.\*\*\s+(.*)$")


def fiches():
    """Les fiches dans l'ordre de la navigation de mkdocs.yml."""
    nav = (RACINE / "mkdocs.yml").read_text(encoding="utf-8")
    return [s for s in re.findall(r"^\s+- phaenomena/([a-z-]+)\.md$", nav, re.M) if s != "index"]


def regles(chemin, section):
    texte = chemin.read_text(encoding="utf-8")
    titre = texte.splitlines()[0].lstrip("# ").strip()
    debut = texte.index("\n" + section + "\n")
    fin = texte.index("\n## ", debut + 1)
    lignes = []
    for ligne in texte[debut:fin].splitlines():
        m = REGLE.match(ligne)
        if m:
            lignes.append((m.group(1), m.group(2)))
    return titre, lignes


def main():
    for langue, t in TEXTES.items():
        sortie = [t["entete"]]
        for slug in fiches():
            chemin = DOCS / "phaenomena" / f"{slug}.{langue}.md"
            # Une page d'étude (sans section « Règle », parfois sans traduction) n'entre pas dans le relevé.
            if not chemin.exists() or "\n" + t["section"] + "\n" not in chemin.read_text(encoding="utf-8"):
                continue
            titre, lignes = regles(chemin, t["section"])
            lien = f"phaenomena/{slug}.md#{t['ancre']}"
            sortie.append(f"### [{titre}]({lien})\n")
            sortie.append(t["colonnes"])
            for ident, phrase in lignes:
                phrase = phrase.replace("|", "\\|")
                phrase = re.sub(r"\]\(\.\./", "](", phrase)
                phrase = re.sub(r"\]\((?![a-z]+/|https?:)", "](phaenomena/", phrase)
                sortie.append(f"| [{ident}]({lien}) | {phrase} |")
            sortie.append("")
        (DOCS / f"regulae.{langue}.md").write_text("\n".join(sortie), encoding="utf-8")


if __name__ == "__main__":
    main()
