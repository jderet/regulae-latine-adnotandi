# LiLa: Linking Latin

| | |
|---|---|
| Producer | ERC project *LiLa: Linking Latin* (no. 769994), CIRCSE, Università Cattolica del Sacro Cuore, Milan (M. Passarotti) |
| Content | a linked-data (RDF) knowledge base that connects Latin corpora, treebanks and lexicons through their lemmas |
| Core component | the *Lemma Bank*: an inventory of lemmas, each with its part of speech, inflectional class and spellings |
| Licence | Lemma Bank: CC BY-SA 4.0 |
| Website | <https://lila-erc.eu>; data: <https://github.com/CIRCSE/LiLa_Lemma-Bank> |

## Principles

- **One lemma, several spellings**: each lemma in the *Lemma Bank* has a canonical form and alternative written representations (*tempto* / *tento*). A resource links to LiLa through the lemma identifier, whatever its own spelling.
- **Part of speech and inflectional class**: the class (`n3`: third declension, `v2`: second conjugation) is the one [CIRCSE](circse.md) gives in MISC (`LiLaflcat`), and that the Milan UD treebanks express with the `InflClass` feature (`IndEurX`, `LatE`…).
- **Homonyms**: each homonym has its own identifier. Part of speech or inflection is often enough to tell them apart: *appello* of the first conjugation (`lemma/89580`) and of the third (`lemma/89581`). But two homonyms can share part of speech, gender and inflection: *ius* "law" (`lemma/109252`) and *ius* "sauce" (`lemma/109285`) are both `n3n` neuters. Nothing in their description then says which is which. A linked resource has to decide: here Lewis & Short, whose two entries each point to their own node. Such a resource is not always available. Lewis & Short covers *tempus* "time" and *tempus* "temple (of the head)" in a single entry, which it links to both nodes (`lemma/127522` and `lemma/127796`). What remains is the base, that is, the word family: the family of *tempus* "time" contains *tempero* and *temporarius*.
- The [ITTB](ittb.md), [UDante](udante.md) and [CIRCSE](circse.md) treebanks, the [LASLA](lasla.md) corpus and several dictionaries (including Lewis & Short) are linked to LiLa.
