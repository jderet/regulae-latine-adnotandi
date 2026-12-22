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

La plupart des règles reprennent la norme d'[adnotationes-latinae](normes/adnotationes.md), qui suit CIRCSE, ou en tranchent les questions ouvertes. Elles s'en écartent sur vingt-quatre points (les dates sont dans les fiches). Tous ont été validés un par un, sauf celui de *quisquam*, *quisquis* et *nemo*, tranché le 22 décembre 2026 d'après Pinkster, qui atteste les deux emplois (I, § 11.27 ; II, § 18.33). Vingt suivent Pinkster (*Oxford Latin Syntax* ; *On Latin Adverbs*, 1972), dont un (PAR-2) avec la majorité des treebanks. Un suit la page latine d'UD et CIRCSE (OR-1). Les trois derniers gardent une information que la norme laisse perdre (CO-9, AMB, SEG-8) :

- **Participe apposé** ([PTC-2](phaenomena/participium.md#regle)) : rattaché au verbe en `advcl:pred`, et non au nom en `acl`.
- **Ablatif sans préposition d'une force** et origine après *natus* ([AG-3, AG-4](phaenomena/agens.md#regle)) : `obl`, et non `obl:agent`.
- **Complément d'un adjectif** (*dignus*, *plenus*, *cupidus*) ([OBQ-4](phaenomena/obliqui.md#regle)) : `obl:arg`.
- **Interrogatif, indéfini et relatif épithètes d'un nom** ([DET-3](phaenomena/determinans.md#regle)) : `DET`, et non `PRON` (*qui uir?*, *quis homo?*, *aliqua res*, *quo die*). Le lemme suit le mot, comme dans la norme : *quis*, *aliquis*, relatif *qui*.
- ***quidam*, *quisque*, *unusquisque*, *quilibet*, *quiuis*** ([DET-3](phaenomena/determinans.md#regle)) : `PRON` employés seuls, `DET` épithètes, et non `DET` dans tous les cas (décision 105), comme *aliquis*.
- ***quisquam*, *quisquis*, *nemo*** ([DET-3](phaenomena/determinans.md#regle)) : `DET` épithètes (*cuiquam homini*, *quoquo modo*, *nemo homo*), et non `PRON` dans tous les cas.
- **Attribut de l'objet** ([OC-2](phaenomena/complementum-obiecti.md#regle)) : jamais `advcl:pred`.
- **Discours direct avec *inquit* en incise** ([OR-1](phaenomena/oratio.md#regle)) : le discours dépend du verbe en `ccomp:reported`, quelle que soit la place du verbe.
- ***igitur*, *ergo*, *itaque*** ([PAR-2](phaenomena/particulae.md#regle)) : connecteurs `discourse`, et non `CCONJ` `cc` (décisions 15 et 38), pour suivre Pinkster et tous les treebanks hors CIRCSE.
- **Nom accordé avec un pronom ou un sujet non exprimé** ([NOM-5](phaenomena/nomen.md#regle), [PRD-1](phaenomena/praedicatiuum.md#regle)) : `advcl:pred` s'il est borné au temps de l'action, sinon `appos` du pronom ou `nsubj`, et non `xcomp`.
- **Ablatif et groupe prépositionnel prédicatifs** ([PRD-6](phaenomena/praedicatiuum.md#regle)) : `advcl:pred`, et non `obl`, pour un état d'esprit, le corps, le vêtement, l'arme ou la qualité du sujet ou de l'objet (*infesto animo uenit*, *demisso capite discessit*, *stetit cum telo*, *pro consule*).
- **Participe dominant** ([PTC-3](phaenomena/participium.md#regle), [GER-2](phaenomena/gerundium-gerundivum.md#regle)) : le participe est la tête, et le nom son `nsubj:pass`, au lieu du participe `acl` du nom. Le groupe est une proposition (`advcl`, `csubj`), et sa préposition est `mark` ([GEN-11](phaenomena/principia.md#regle)).
- ***ergo*, *quippe*** ([PAR-2](phaenomena/particulae.md#regle)) : `PART` `discourse`, et non `ADV`.
- ***uero*** ([PAR-2](phaenomena/particulae.md#regle)) : connecteur `PART` `discourse`, adverbe `ADV` `advmod` (réponse, *sed uero*).
- ***ceterum* « mais »** ([PAR-1](phaenomena/particulae.md#regle)) : `CCONJ` `cc`, et non `ADV` `advmod`.
- ***an* coordonnant** ([INT-4](phaenomena/interrogatio.md#regle)) : `CCONJ` `cc`, et non `PART`.
- ***o*** ([VOC-3](phaenomena/uocatiuus.md#regle)) : `INTJ` `discourse`, et non `PART` `advmod:emph` (décision 18), car Pinkster en fait une interjection d'appel et d'expression (§ 22.50, § 22.52).
- **Particule d'une question indirecte** ([INT-5](phaenomena/interrogatio.md#regle)) : `mark`, et non `discourse`, car Pinkster y voit la marque de la subordination, comme *si* (§ 15.49–15.50, § 15.57).
- **Particules exclusives et particularisantes** (*solum*, *tantum*, *saltem*, et *praecipue*, *potissimum* portant sur un constituant) ([FOC-1, FOC-6](phaenomena/focus.md#regle)) : `advmod:emph`, et non `advmod`, car Pinkster en fait une seule classe avec *etiam* et *quoque* (§ 22.20).
- **Proposition juxtaposée explicative** ([CO-5](phaenomena/coordinatio.md#regle)) : `parataxis`, et non `conj`, car Pinkster distingue la coordination asyndétique de la connexion explicative de phrases (§ 19.14, § 24.47).
- **Apostrophe dans une subordonnée** ([VOC-1](phaenomena/uocatiuus.md#regle)) : rattachée au prédicat principal, et non à celui de la subordonnée, car Pinkster en fait une unité indépendante adressée à toute la phrase (§ 22.56).
- **Arguments partagés par des prédicats coordonnés** ([CO-9](phaenomena/coordinatio.md#regle)) : notés dans la couche enrichie (`DEPS`), que la norme laisse vide.
- **Ambiguïté du texte** ([AMB-1 à AMB-7](phaenomena/ambiguitas.md#regle)) : chaque autre lecture est gardée comme arbre alternatif dans un fichier `.alt.conllu`, au lieu d'un simple doute dans NOTE.
- **Mots collés par erreur** ([SEG-8](lemmatisatio/segmentatio.md#regles)) : séparés en tokens, au lieu d'un seul token `X` avec `Doute=mots_soudés`.

Quatre autres écarts viennent de l'audit des lemmes et des catégories du 22 décembre 2026. Ils suivent l'usage mesuré des corpus et la régularité des séries. Ils ont tous été validés le même jour :

- **Lemmes publiés sous une autre forme** ([LEM-2 à LEM-4](phaenomena/lemmata.md#regle)) : *magis* et non *magnopere*, *propior* et non *propinquus* (décision 71), *pudet*, *piget*, *ningo*, *spons*, *noctu*, les multiplicatifs en *-iens*, et le singulier pour tous les peuples.
- **Participe avec *sum*** ([COP-7](phaenomena/copula.md#regle), [LD-4](lemmatisatio/subordinata.md#4-regles)) : la même procédure qu'ailleurs, donc `ADJ` et `cop` pour *notus est*, *porta aperta est*.
- **Noms que le Vocabularium n'a que comme adjectifs** ([SUB-1](phaenomena/substantiuum.md#regle)) : `NOUN` employés seuls (*senex*, *adulescens*, *ueteranus*).
- **Quantitatifs** ([DET-1](phaenomena/determinans.md#regle)) : *aliquantus*, *quotus*, *tantulus*, *eiusmodi* et leurs pareils sont `DET`.

Quatre derniers écarts viennent de la révision d'ensemble du même jour, qui a confronté chaque règle aux pages d'UD et aux treebanks. Ils suivent les principes généraux d'UD, premier fondement de la norme :

- ***quam*, *atque* devant un seul terme** ([CMP-1](phaenomena/comparatio.md#regle)) : `case`, et non `mark` (*melior quam reditus*). Devant une proposition, `mark`.
- **Chiffre romain ordinal** ([NUM-5](phaenomena/numeri.md#regle)) : `ADJ`, comme *decimus*, et non `NUM` (*legio X*).
- ***nec* « pas même »** ([NEG-5](phaenomena/negatio.md#regle)) : `PART` `advmod:neg`, comme *non*, et non `CCONJ`.
- **Attribut propositionnel** ([COP-2](phaenomena/copula.md#regle)) : dans *hoc est quod uolo*, *uolo* est la tête, *hoc* `nsubj:outer` et *est* `cop:outer`. La norme d'adnotationes-latinae ne traite pas ce tour.

## Écarts avec Pinkster

La norme suit Pinkster partout où UD le permet. Elle s'en écarte sciemment sur quatre analyses :

- ***fio* avec un participe parfait** (*coctus fieret*, latin tardif) ([COP-4](phaenomena/copula.md#regle), [PRD-2](phaenomena/praedicatiuum.md#regle)) : *fio* est la tête et le participe son `xcomp`. Pinkster y voit un auxiliaire naissant (I, § 5.17), mais *fio* n'est pas dans la liste des auxiliaires latins d'UD.
- ***sum* avec un lieu ou un datif de possession** (*Romae est*, *mihi liber est*) ([COP-1](phaenomena/copula.md#regle)) : *sum* reste `cop`, et le lieu ou le datif est la tête. Pinkster en fait des emplois distincts de la copule (I, § 4.42 et 4.26). La norme garde un même arbre, que *sum* soit écrit ou non, comme la plupart des treebanks.
- **Queue qui double un pronom** (*eum laudo, Marcum*) ([EX-4](phaenomena/extra.md#regle)) : `dislocated`, comme le thème. Pinkster la compare à une apposition (II, § 22.16), mais UD range ensemble les éléments antéposés et postposés qui doublent un pronom.
- **Apposition de proposition** (*uicit, rem non difficilem*) ([NOM-7](phaenomena/nomen.md#regle)) : `advcl:pred` du prédicat. Pinkster y voit une apposition (I, § 11.90), mais `appos` ne relie en UD que deux groupes nominaux.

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

Most rules restate the [adnotationes-latinae](normes/adnotationes.md) norm, which follows CIRCSE, or settle its open questions. They depart from it on twenty-four points (the dates are given on each page). All were validated one by one except that of *quisquam*, *quisquis* and *nemo*, settled on 22 December 2026 from Pinkster, who attests both uses (I, § 11.27; II, § 18.33). Twenty follow Pinkster (*Oxford Latin Syntax*; *On Latin Adverbs*, 1972), one of them (PAR-2) together with most treebanks. One follows UD's Latin page and CIRCSE (OR-1). The last three keep information that the standard lets drop (CO-9, AMB, SEG-8):

- **Appositive participle** ([PTC-2](phaenomena/participium.md#rule)): attached to the verb as `advcl:pred`, not to the noun as `acl`.
- **Bare ablative of a force** and origin after *natus* ([AG-3, AG-4](phaenomena/agens.md#rule)): `obl`, not `obl:agent`.
- **Complement of an adjective** (*dignus*, *plenus*, *cupidus*) ([OBQ-4](phaenomena/obliqui.md#rule)): `obl:arg`.
- **Attributive interrogative, indefinite and relative** ([DET-3](phaenomena/determinans.md#rule)): `DET`, not `PRON` (*qui uir?*, *quis homo?*, *aliqua res*, *quo die*). The lemma follows the word, as in that standard: *quis*, *aliquis*, relative *qui*.
- ***quidam*, *quisque*, *unusquisque*, *quilibet*, *quiuis*** ([DET-3](phaenomena/determinans.md#rule)): `PRON` standing alone, `DET` when attributive, not `DET` in every case (decision 105), like *aliquis*.
- ***quisquam*, *quisquis*, *nemo*** ([DET-3](phaenomena/determinans.md#rule)): `DET` when attributive (*cuiquam homini*, *quoquo modo*, *nemo homo*), not `PRON` in every case.
- **Object complement** ([OC-2](phaenomena/complementum-obiecti.md#rule)): never `advcl:pred`.
- **Direct speech with inserted *inquit*** ([OR-1](phaenomena/oratio.md#rule)): the speech depends on the verb as `ccomp:reported`, wherever the verb stands.
- ***igitur*, *ergo*, *itaque*** ([PAR-2](phaenomena/particulae.md#rule)): `discourse` connectives, not `CCONJ` `cc` (decisions 15 and 38), to follow Pinkster and every treebank but CIRCSE.
- **Noun agreeing with a pronoun or an unexpressed subject** ([NOM-5](phaenomena/nomen.md#rule), [PRD-1](phaenomena/praedicatiuum.md#rule)): `advcl:pred` if it is limited to the time of the action, otherwise `appos` of the pronoun or `nsubj`, not `xcomp`.
- **Predicative ablative and prepositional phrase** ([PRD-6](phaenomena/praedicatiuum.md#rule)): `advcl:pred`, not `obl`, for the state of mind, body, clothing, weapon or capacity of the subject or object (*infesto animo uenit*, *demisso capite discessit*, *stetit cum telo*, *pro consule*).
- **Dominant participle** ([PTC-3](phaenomena/participium.md#rule), [GER-2](phaenomena/gerundium-gerundivum.md#rule)): the participle is the head and the noun its `nsubj:pass`, instead of the participle as `acl` of the noun. The group is a clause (`advcl`, `csubj`), and its preposition is `mark` ([GEN-11](phaenomena/principia.md#rule)).
- ***ergo*, *quippe*** ([PAR-2](phaenomena/particulae.md#rule)): `PART` `discourse`, not `ADV`.
- ***uero*** ([PAR-2](phaenomena/particulae.md#rule)): connective `PART` `discourse`, adverb `ADV` `advmod` (answers, *sed uero*).
- ***ceterum* "but"** ([PAR-1](phaenomena/particulae.md#rule)): `CCONJ` `cc`, not `ADV` `advmod`.
- ***an* as a coordinator** ([INT-4](phaenomena/interrogatio.md#rule)): `CCONJ` `cc`, not `PART`.
- ***o*** ([VOC-3](phaenomena/uocatiuus.md#rule)): `INTJ` `discourse`, not `PART` `advmod:emph` (decision 18), because Pinkster treats it as a summons and expressive interjection (§ 22.50, § 22.52).
- **Particle of an indirect question** ([INT-5](phaenomena/interrogatio.md#rule)): `mark`, not `discourse`, because Pinkster sees it as the mark of subordination, like *si* (§ 15.49–15.50, § 15.57).
- **Exclusive and particularizing particles** (*solum*, *tantum*, *saltem*, and *praecipue*, *potissimum* bearing on a constituent) ([FOC-1, FOC-6](phaenomena/focus.md#rule)): `advmod:emph`, not `advmod`, because Pinkster puts them in a single class with *etiam* and *quoque* (§ 22.20).
- **Explanatory juxtaposed clause** ([CO-5](phaenomena/coordinatio.md#rule)): `parataxis`, not `conj`, because Pinkster separates asyndetic coordination from explanatory sentence connexion (§ 19.14, § 24.47).
- **Address inside a subordinate clause** ([VOC-1](phaenomena/uocatiuus.md#rule)): attached to the main predicate, not to the subordinate one, because Pinkster treats it as an independent unit addressed to the whole sentence (§ 22.56).
- **Arguments shared by coordinated predicates** ([CO-9](phaenomena/coordinatio.md#rule)): recorded in the enhanced layer (`DEPS`), which that standard leaves empty.
- **Textual ambiguity** ([AMB-1 to AMB-7](phaenomena/ambiguitas.md#rule)): each other reading is kept as an alternative tree in a `.alt.conllu` file, instead of a mere doubt in NOTE.
- **Words run together by mistake** ([SEG-8](lemmatisatio/segmentatio.md#regles)): split into tokens, instead of a single `X` token with `Doute=mots_soudés`.

Four further departures come from the audit of lemmas and categories of 22 December 2026. They follow measured corpus usage and the regularity of the series. All were validated the same day:

- **Lemmas published in another form** ([LEM-2 to LEM-4](phaenomena/lemmata.md#rule)): *magis*, not *magnopere*; *propior*, not *propinquus* (decision 71); *pudet*, *piget*, *ningo*, *spons*, *noctu*, the multiplicatives in *-iens*, and the singular for every people.
- **Participle with *sum*** ([COP-7](phaenomena/copula.md#rule), [LD-4](lemmatisatio/subordinata.md#4-regles)): the same procedure as elsewhere, hence `ADJ` and `cop` in *notus est*, *porta aperta est*.
- **Nouns that the Vocabularium records only as adjectives** ([SUB-1](phaenomena/substantiuum.md#rule)): `NOUN` when they stand alone (*senex*, *adulescens*, *ueteranus*).
- **Quantifiers** ([DET-1](phaenomena/determinans.md#rule)): *aliquantus*, *quotus*, *tantulus*, *eiusmodi* and the like are `DET`.

The last four departures come from the overall revision of the same day, which checked every rule against UD's pages and the treebanks. They follow UD's general principles, the first basis of the standard:

- ***quam*, *atque* before a single term** ([CMP-1](phaenomena/comparatio.md#rule)): `case`, not `mark` (*melior quam reditus*). Before a clause, `mark`.
- **Ordinal Roman numeral** ([NUM-5](phaenomena/numeri.md#rule)): `ADJ`, like *decimus*, not `NUM` (*legio X*).
- ***nec* "not even"** ([NEG-5](phaenomena/negatio.md#rule)): `PART` `advmod:neg`, like *non*, not `CCONJ`.
- **Clausal predicate** ([COP-2](phaenomena/copula.md#rule)): in *hoc est quod uolo*, *uolo* is the head, *hoc* `nsubj:outer` and *est* `cop:outer`. The adnotationes-latinae norm does not cover this construction.

## Departures from Pinkster

The standard follows Pinkster wherever UD allows it. It knowingly departs from him on four analyses:

- ***fio* with a perfect participle** (*coctus fieret*, Late Latin) ([COP-4](phaenomena/copula.md#rule), [PRD-2](phaenomena/praedicatiuum.md#rule)): *fio* is the head and the participle its `xcomp`. Pinkster sees an incipient auxiliary there (I, § 5.17), but *fio* is not in UD's list of Latin auxiliaries.
- ***sum* with a place or a possessive dative** (*Romae est*, *mihi liber est*) ([COP-1](phaenomena/copula.md#rule)): *sum* stays `cop`, and the place or the dative is the head. Pinkster treats these as uses distinct from the copula (I, § 4.42 and 4.26). The standard keeps one and the same tree whether or not *sum* is written, as most treebanks do.
- **Tail that doubles a pronoun** (*eum laudo, Marcum*) ([EX-4](phaenomena/extra.md#rule)): `dislocated`, like the theme. Pinkster compares it to an apposition (II, § 22.16), but UD groups together the preposed and postposed elements that double a pronoun.
- **Clausal apposition** (*uicit, rem non difficilem*) ([NOM-7](phaenomena/nomen.md#rule)): `advcl:pred` of the predicate. Pinkster sees an apposition there (I, § 11.90), but in UD `appos` links two nominals only.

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
