# Benchmark

The [checker](verification.md) tests what can be tested mechanically: tree shape, closed classes, function words. It cannot tell whether `mihi` is `obl:arg` or `obl`, or whether *maxime* is lemmatised *magnopere*. The benchmark answers another question: **does an annotator, human or automatic, apply the standard?** It consists of a gold corpus of minimal sentences and a script that measures conformity rule by rule.

```bash
python3 scripts/benchmark.py valider                       # check the gold and regenerate the files
python3 scripts/benchmark.py evaluer system.conllu         # score an annotation
python3 scripts/benchmark.py evaluer system.conllu --details 3 --regle CO
python3 scripts/benchmark.py fautes                        # fault bench for the checker and the converter
python3 scripts/benchmark.py couverture                    # probed and unprobed rules
python3 scripts/benchmark.py mutations                     # does each probe fail on a wrong field?
```

The [list of tests](tests.md) describes every sentence, probe and injected fault, rule by rule.

## Contents

| | |
|---|---|
| Sentences | 711, 1 to 10 words, Classical and Late Latin, plus 5 alternative trees |
| Words | 2,271 excluding punctuation |
| Probes | 1,410, on all 371 rules, at least two per rule |
| Contrastive pairs | 35 |
| Injected faults | 56, on 32 of the checker's rules, plus the inventory and function words |
| Mutations | 2,821: each probe, falsified on each of its fields, must fail |

Each sentence illustrates one or more rules ([Rules](regulae.md) and [Lemmatisation](lemmatisatio/index.md)). Cases are written in `tests/benchmark/cas/*.txt`, one file per group of phenomena. `valider` derives three files from them:

- `tests/benchmark/or.conllu`: the gold annotation, with the illustrated rules in `# regles` and each word's probes in MISC `Proba=`;
- `tests/benchmark/or.alt.conllu`: the alternative trees of ambiguous sentences ([AMB-3](phaenomena/ambiguitas.md#rule));
- `tests/benchmark/entree.conllu`: the same sentences, forms only, as input for the system under test;
- `tests/benchmark/entree.txt`: the raw text (`id<TAB>text`), for a system that tokenises by itself.

## Probes

A gold sentence does not score everything it contains: only what the rule decides counts. A **probe** `@RULE:FIELDS` bears on one word and on the fields the rule fixes: H head, D relation, U UPOS, L lemma, F features (those of the gold only), M MISC (gold keys only: `Doute=`, `CorrectForm=`…), S segmentation, E enhanced layer (DEPS, [CO-9](phaenomena/coordinatio.md#rule)). Without letters a probe means `HD`. A rule passes when all its probes pass.

Word format: `FORM LEMMA UPOS HEAD RELATION [FEATS] [MISC] [deps=…] [@probes]`. A `~` before a form joins it to the previous word (multiword token); `+ 1-2 form` sets the surface form of a multiword token. A block `§ id~b` is alternative tree `b` of sentence `id`, which carries `# alt = b`; it has its own `# alt_desc` and `# alt_source`. `# paire = x` links two sentences that differ only in the point the rule decides: the pair passes only if both do.

## What `evaluer` reports

1. **Conformity**: share of probes passed, and rules passed in full.
2. **By phenomenon**: the same measure grouped by rule sheet.
3. **Contrastive pairs**: does the system tell the two analyses apart?
4. **Global scores**: UAS, LAS, UPOS and lemma over all non-punctuation words.

An ambiguous sentence has a reference tree and one or more alternative trees ([AMB-6](phaenomena/ambiguitas.md#rule)). The system is scored against the reading it is closest to on the words marked `Doubt=Yes` (head, relation, UPOS, lemma, `Lemme=`), then on its probes; on a tie, the reference. The report names the sentences scored against an alternative.

If the system tokenises differently, words are aligned by character offsets; an unaligned word fails its probes. `--json` writes the details.

Every rule has been validated by the author and counts toward the conformity rate. A rule awaiting validation would be scored separately. Procedural rules (GEN-1, LX-1, LX-2, LX-4, LX-5, LX-9, LH-5, LE-7: priorities, lookup in the Vocabularium and Du Cange, choice between homonyms) are probed through their effect on a word: the lemma and `Lemme=` identifier chosen, the `DuCange=` headword, the analysis the prevailing rule imposes. LX-9 (uniqueness) is a pair: two spellings of the same word must receive the same lemma.

## Gold validation

`valider` rejects a gold corpus that does not follow the standard itself. It checks tree shape and inventories; that every probe names an existing rule and every probeable rule has a probe; that `verifier.py` flags nothing (known false positives are declared with `# verifier = RULE`); that `convertir.py` leaves the gold unchanged (known changes: `# convertir = RULE`); that every lemma is in the adnotationes-latinae Vocabularium, carries `Doute=lemme_hors_vocabularium` or `DuCange=` (checked against Du Cange: LE-7), is imposed by a rule (*fio*, *multum*) or is foreign (`Foreign=Yes`); that no sentence is duplicated; and the form of alternative trees (`# alt =` matches the blocks written, `Doubt=Yes` in the reference, `# alt_desc` and `# alt_source` present, same text, no word changed without `Doubt=Yes` in both trees, no `Doubt=Yes` on a word no reading changes, no alternative identical to the reference: AMB-2 to AMB-4).

## Fault bench

`tests/benchmark/fautes.txt` alters gold sentences, one fault per line, and names the rule the checker must report (`la-07 1 upos=ADV -> NEG-1 conv`). `fautes` checks that each fault is detected under the right rule and, for `conv` lines, that `convertir.py` restores the gold exactly. This measures the recall of both tools; gold validation measures their precision.

## Mutation bench

`mutations` checks that every probe has teeth: for each probe and each field it checks, it builds a system wrong on that field only (head attached elsewhere, relation `dep`, UPOS `X`, altered lemma, empty features or MISC, merged or split word, empty DEPS) and checks that the probe fails. The fault bench measures the checker; the mutation bench measures the benchmark itself.

## Tool tests

`tests/test_benchmark.py` checks that the benchmark scores correctly: the gold is valid and scores 100 %, an empty system fails, a fault fails its rule and its pair, an alternative reading is accepted, a glued word fails SEG-8, and the case format is read as intended. Continuous integration (`.github/workflows/benchmark.yml`) runs these tests, `valider` and `fautes` on every push and checks that generated files are up to date.

```bash
python3 -m unittest -v tests/test_benchmark.py
```
