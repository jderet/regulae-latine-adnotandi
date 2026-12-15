# Regulae Latine adnotandi

This site compares the **annotation standards for Latin**: lemmatisation, morphology and dependency syntax.
There are about ten of them today. Six treebanks in the Universal Dependencies (UD) format do not always agree with each other, and the formats they were converted from (LDT, PROIEL, Index Thomisticus) follow different principles. Lexical resources (LASLA, LiLa, Collatinus) also have their own lemma conventions.

The site is organised along two axes.

<div class="grid cards" markdown>

- **[Standards](normes/index.md)**: one page per standard, covering its origin, texts, format, licence and characteristic choices.
- **[Phenomena](phaenomena/index.md)**: one page per linguistic phenomenon (copula, ablative absolute, accusative and infinitive…), with a comparative table, the frequencies observed in each treebank, and one real example per standard.
- **[Rules](regulae.md)**: the standard proposed by this site, one analysis per construction, grounded in the UD guidelines, Pinkster's syntax and treebank practice.

</div>

## The examples

The examples are not hand-picked. A [script](methode.md) reads the treebanks at a fixed version (UD 2.18) and selects, for each one, a short sentence that follows **that treebank's most frequent analysis**. What you see is the ordinary practice of the standard, not a textbook case. Each sentence comes with its exact source (`sent_id`), its licence, a tree and the CoNLL-U lines.

For UD_Latin-Perseus and UD_Latin-PROIEL, the same sentence is also shown **in its original format** (LDT 2.1, PROIEL XML), so you can see what the conversion to UD changed.

## Status

Forty-four pages so far: [copula](phaenomena/copula.md), [ablative absolute](phaenomena/ablativus-absolutus.md), [accusative and infinitive](phaenomena/accusativus-cum-infinitivo.md), [gerund and gerundive](phaenomena/gerundium-gerundivum.md), [coordination with -que](phaenomena/coordinatio.md), [verbless clauses](phaenomena/sine-verbo.md), [verb ellipsis](phaenomena/ellipsis.md), [governed obliques](phaenomena/obliqui.md), [participles](phaenomena/participium.md), [relative clauses](phaenomena/relativa.md), [completive ut clauses](phaenomena/ut-completiva.md), [predicative adjectives](phaenomena/praedicatiuum.md), [adjectives and participles used as nouns](phaenomena/substantiuum.md), [possessive genitive](phaenomena/possessiuus.md), [agent complement](phaenomena/agens.md), [comparison](phaenomena/comparatio.md), [object complement](phaenomena/complementum-obiecti.md), [place and time](phaenomena/loca-tempora.md) and [determiners and pronouns](phaenomena/determinans.md), [reported speech](phaenomena/oratio.md), [adverbial clauses](phaenomena/circumstantiales.md), [questions](phaenomena/interrogatio.md), [negation](phaenomena/negatio.md), [particles and connectives](phaenomena/particulae.md), [prepositions](phaenomena/praepositiones.md), [the noun phrase](phaenomena/nomen.md), [vocatives and interjections](phaenomena/uocatiuus.md), [numbers](phaenomena/numeri.md), [proper names](phaenomena/nomina.md), [impersonal verbs](phaenomena/impersonalia.md), [the double accusative](phaenomena/accusatiuus-duplex.md), [*quod* clauses](phaenomena/quod-quin.md), [correlatives](phaenomena/correlatiuae.md), [dislocation and punctuation](phaenomena/extra.md), [fixed expressions](phaenomena/fixed.md), [the supine](phaenomena/supinum.md), [focus adverbs](phaenomena/focus.md), [lemmas and features](phaenomena/lemmata.md), [noun complements](phaenomena/complementa.md), [wishes and injunctions](phaenomena/modus.md), [word order](phaenomena/ordo.md), [decision principles](phaenomena/principia.md), [dependents shared by conjuncts](phaenomena/coordinatio-communia.md), [textual ambiguity](phaenomena/ambiguitas.md). The planned pages are listed under [Phenomena](phaenomena/index.md). Corrections and suggestions are welcome as issues or pull requests on [GitHub](https://github.com/jderet/regulae-latine-adnotandi).

## Licence

The texts and examples on this site are published under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). This licence is compatible with all the treebanks quoted, several of which (PROIEL, ITTB, UDante, UD Perseus) forbid commercial use. The code is under the MIT licence.
