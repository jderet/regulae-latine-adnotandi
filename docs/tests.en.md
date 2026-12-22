# List of tests

This page describes every test of the [benchmark](benchmark.md): for each rule of the standard, the gold sentences that check it, the words probed and the value the rule imposes. It is generated from `tests/benchmark/` by `python3 scripts/benchmark.py page`: do not edit it by hand.

Rule summaries of the lemmatisation chapters, case notes and alternative readings are in French.

## Overview

| Rule sheet | Rules | Sentences | Probes |
|---|---:|---:|---:|
| [Decision principles](#decision-principles) | 11 | 28 | 33 |
| [Textual ambiguity: alternative trees](#textual-ambiguity-alternative-trees) | 7 | 12 | 40 |
| [Copula: *sum*](#copula-sum) | 7 | 42 | 85 |
| [Ablative absolute](#ablative-absolute) | 6 | 14 | 27 |
| [Accusative and infinitive](#accusative-and-infinitive) | 6 | 20 | 34 |
| [Gerund and gerundive](#gerund-and-gerundive) | 8 | 19 | 41 |
| [Coordination with *-que*](#coordination-with-que) | 15 | 36 | 63 |
| [Verbless clauses](#verbless-clauses) | 5 | 10 | 17 |
| [Verb ellipsis](#verb-ellipsis) | 5 | 14 | 26 |
| [Governed ablative, genitive and dative](#governed-ablative-genitive-and-dative) | 10 | 34 | 36 |
| [Participles](#participles) | 7 | 17 | 27 |
| [Relative clauses](#relative-clauses) | 14 | 33 | 49 |
| [Completive *ut* and *ne* clauses](#completive-ut-and-ne-clauses) | 6 | 16 | 24 |
| [Predicative adjectives](#predicative-adjectives) | 6 | 19 | 21 |
| [Adjectives and participles used as nouns](#adjectives-and-participles-used-as-nouns) | 4 | 13 | 14 |
| [Possessive genitive: *eius*, *illius*](#possessive-genitive-eius-illius) | 5 | 12 | 14 |
| [Agent complement](#agent-complement) | 6 | 14 | 16 |
| [Comparison: *quam* and the ablative of comparison](#comparison-quam-and-the-ablative-of-comparison) | 12 | 28 | 42 |
| [Object complement](#object-complement) | 9 | 18 | 28 |
| [Place and time](#place-and-time) | 11 | 43 | 48 |
| [Uses of cases and constructions](#uses-of-cases-and-constructions) | 6 | 19 | 22 |
| [Determiners and pronouns: *hic*, *ille*, *is*, *omnis*](#determiners-and-pronouns-hic-ille-is-omnis) | 6 | 46 | 65 |
| [Reported speech](#reported-speech) | 7 | 18 | 25 |
| [Adverbial clauses](#adverbial-clauses) | 14 | 30 | 58 |
| [Questions](#questions) | 11 | 37 | 55 |
| [Negation](#negation) | 12 | 35 | 50 |
| [Particles and connectives](#particles-and-connectives) | 7 | 24 | 36 |
| [Prepositions](#prepositions) | 9 | 37 | 48 |
| [The noun phrase](#the-noun-phrase) | 12 | 29 | 37 |
| [Vocatives and interjections](#vocatives-and-interjections) | 7 | 18 | 25 |
| [Numbers](#numbers) | 7 | 17 | 24 |
| [Proper names and abbreviations](#proper-names-and-abbreviations) | 6 | 16 | 28 |
| [Impersonal verbs and the reflexive](#impersonal-verbs-and-the-reflexive) | 11 | 30 | 43 |
| [The double accusative](#the-double-accusative) | 10 | 19 | 30 |
| [*quod* and *quin* complement clauses](#quod-and-quin-complement-clauses) | 6 | 21 | 28 |
| [Correlatives and comparatives of manner](#correlatives-and-comparatives-of-manner) | 11 | 23 | 48 |
| [Dislocation, parenthesis, punctuation and root](#dislocation-parenthesis-punctuation-and-root) | 10 | 31 | 44 |
| [Fixed expressions and compound subordinators](#fixed-expressions-and-compound-subordinators) | 5 | 21 | 35 |
| [The supine](#the-supine) | 5 | 9 | 17 |
| [Focus adverbs](#focus-adverbs) | 6 | 19 | 34 |
| [Lemmas and morphological features](#lemmas-and-morphological-features) | 9 | 32 | 40 |
| [Noun and adjective complement clauses](#noun-and-adjective-complement-clauses) | 6 | 13 | 15 |
| [Wishes, injunctions and the middle voice](#wishes-injunctions-and-the-middle-voice) | 10 | 22 | 30 |
| [Word order, hyperbaton and tmesis](#word-order-hyperbaton-and-tmesis) | 7 | 15 | 18 |
| [Lemmatisation · Adjectifs et participes](#lemmatisation-adjectifs-et-participes) | 8 | 19 | 21 |
| [Lemmatisation · Adverbes](#lemmatisation-adverbes) | 7 | 24 | 28 |
| [Lemmatisation · Hors lexique : mots étrangers, abréviations, latin tardif](#lemmatisation-hors-lexique-mots-etrangers-abreviations-latin-tardif) | 8 | 18 | 20 |
| [Lemmatisation · Graphie](#lemmatisation-graphie) | 10 | 29 | 36 |
| [Lemmatisation · Homonymes](#lemmatisation-homonymes) | 6 | 13 | 13 |
| [Lemmatisation · Prépositions, conjonctions, particules, interjections](#lemmatisation-prepositions-conjonctions-particules-interjections) | 6 | 15 | 18 |
| [Lemmatisation · Nombres](#lemmatisation-nombres) | 7 | 16 | 18 |
| [Lemmatisation · Principes et procédure](#lemmatisation-principes-et-procedure) | 9 | 21 | 22 |
| [Lemmatisation · Pronoms et déterminants](#lemmatisation-pronoms-et-determinants) | 8 | 24 | 28 |
| [Lemmatisation · Noms propres](#lemmatisation-noms-propres) | 7 | 15 | 21 |
| [Lemmatisation · Segmentation](#lemmatisation-segmentation) | 8 | 22 | 30 |
| [Lemmatisation · Lemmes traités dans l'article d'un autre](#lemmatisation-lemmes-traites-dans-larticle-dun-autre) | 9 | 25 | 31 |
| [Lemmatisation · Noms communs](#lemmatisation-noms-communs) | 10 | 33 | 37 |
| [Lemmatisation · Verbes](#lemmatisation-verbes) | 11 | 35 | 38 |
| **Total** | **474** | **971** | **1901** |

Sentences count the 966 gold sentences and their 5 alternative trees; a sentence that probes several rules is listed under each.

## Reading an entry

Each test is a minimal sentence with its identifier. Below it, each probed word is followed by what the rule imposes and the system must reproduce: its head (the word it depends on), its relation, its category, its lemma, its features, its MISC keys, its tokenisation or its enhanced layer. A field not listed is not scored for that rule. The case note explains the analysis.

## Tests by rule

### Decision principles

[Decision principles](phaenomena/principia.md#rule)

#### GEN-1

[GEN-1](phaenomena/principia.md#rule): Rule priority.

- `gen-01a` *auxilii petendi causa uenerunt*
    - *petendi* : head *causa*, `acl`
    - *règle de la construction contre règle générale : GER-4 (acl de causa) l'emporte sur le nmod de PRE-3*
- `gen-01b` *ille quidem uenit*
    - *quidem* : `PART`
    - *règle qui nomme le lemme contre règle de classe : quidem est PART (LA-7), non ADV comme les adverbes*

#### GEN-2

[GEN-2](phaenomena/principia.md#rule): Text.

- `gen-02` *Caesar < in > Galliam uenit*
    - *in* : head *Galliam*, `case`, `ADP`
    - *mot ajouté par l'éditeur entre crochets obliques : annoté comme un mot du texte*
- `gen-02b` *pater < meus > uenit*
    - *meus* : head *pater*, `det`, `DET`
    - *mot ajouté par l'éditeur entre crochets obliques : annoté comme un mot du texte, crochets punct du mot ajouté*

#### GEN-3

[GEN-3](phaenomena/principia.md#rule): Reading.

- `gen-03` *aio te Aeacida Romanos uincere posse*
    - *te* : head *posse*, `nsubj`, MISC `Doubt=Yes`
    - *ambiguïté réelle de l'oracle : la lecture retenue est signalée par Doubt=Yes, l'autre est un arbre alternatif*
- `gen-03~b` *aio te Aeacida Romanos uincere posse* — alternative tree of `gen-03`
    - *te* : head *uincere*, `obj`, MISC `Doubt=Yes`
    - *une seule ambiguïté (sujet / objet de l'infinitive) : te et Romanos changent ensemble, le reste est identique*

#### GEN-4

[GEN-4](phaenomena/principia.md#rule): Attachment.

- `gen-04` *credo eum hic manere*
    - *hic* : head *manere*, `advmod:lmod`
    - *circonstant rattachable à la principale ou à l'infinitive sans changer le sens : la tête la plus basse*
- `gen-04b` *hodie legit et scribit*
    - *hodie* : head *legit*, `advmod:tmod`
    - *dépendant commun à deux conjoints : CO-4, le premier conjoint*

#### GEN-5

[GEN-5](phaenomena/principia.md#rule): Argument or adjunct.

- `gen-05` *cum amicis cenat*
    - *amicis* : head *cenat*, `obl`
    - *complément sans test d'argument positif : circonstant*
- `gen-05b` *gladio pugnat*
    - *gladio* : head *pugnat*, `obl`
    - *instrument : le test d'argument (OBQ-1) est négatif, donc circonstant obl*
- `gen-05c` *hasta utitur*
    - *hasta* : head *utitur*, `obl:arg`
    - *utor régit l'ablatif : argument obl:arg*

#### GEN-6

[GEN-6](phaenomena/principia.md#rule): Subtype.

- `gen-06` *in hac re errauit*
    - *re* : head *errauit*, `obl`
    - *sous-type sans condition remplie (ni lieu propre, ni temps) : relation de base*
- `gen-06b` *magna cum cura scripsit*
    - *cura* : head *scripsit*, `obl`
    - *complément de manière : aucune condition de sous-type, relation de base obl*

#### GEN-7

[GEN-7](phaenomena/principia.md#rule): Reconstruction.

- `gen-07` *nihil est melius quam otium*
    - *otium* : head *melius*, `obl:cmp`
    - *pas d'ellipse quand la phrase s'analyse sans elle : pas d'orphan, pas de nœud vide*
- `gen-07b` *pater est maior quam filius*
    - *filius* : head *maior*, `obl:cmp`
    - *comparaison à un seul terme : pas de verbe restitué, le terme est obl:cmp du comparatif*

#### GEN-8

[GEN-8](phaenomena/principia.md#rule): Category and lemma.

- `gen-08` *illum uidi*
    - *illum* : `DET`
    - *la catégorie dépend du lemme : ille employé seul reste DET*
- `gen-08b` *ante uenit*
    - *ante* : head *uenit*, `advmod:tmod`, `ADV`
    - *préposition ou adverbe selon l'emploi : ante sans régime est ADV*
- `seg-03b` *necessest*
    - *necesse* : `ADJ`
    - *prodélision necessest : necesse + st (sum)*

#### GEN-9

[GEN-9](phaenomena/principia.md#rule): Information structure.

- `gen-09` *Caesarem uidi*
    - *Caesarem* : head *uidi*, `obj`
    - *l'objet mis en tête garde sa relation : la saillance n'est pas encodée*
- `gen-09c` *librum Marcus legit*
    - *librum* : head *legit*, `obj`
    - *objet focalisé en tête : l'ordre n'est pas encodé, obj ordinaire*

#### GEN-10

[GEN-10](phaenomena/principia.md#rule): Agreement.

- `gen-10a` *Syrus cum illo consusurrant*
    - *Syrus* : head *consusurrant*, `nsubj`
    - *illo* : head *consusurrant*, `obl`
    - *cum + ablatif et verbe pluriel : jamais une coordination*

#### GEN-11

[GEN-11](phaenomena/principia.md#rule): Clause or nominal.

- `ptc-03a` *de urbe capta narrat*
    - *de* : head *capta*, `mark`
    - *capta* : head *narrat*, `advcl`
    - *participe dominant sous préposition : tête d'une proposition advcl, nom nsubj:pass, préposition mark*
- `ger-04d` *agris colendis praeest*
    - *colendis* : head *praeest*, `ccomp`
    - *argument au datif : le nom est le sujet propre de l'adjectif verbal, donc ccomp (Cic. Dom. 20 ; II, § 15.141)*
- `ptc-06a` *anno ante me censorem decessit*
    - *ante* : head *censorem*, `mark`
    - *censorem* : head *decessit*, `advcl`
    - *ante me censorem : prédicat nominal dominant sous préposition, proposition advcl*
- `gen-11a` *ab urbe condita multi anni fluxerunt*
    - *ab* : head *condita*, `mark`
    - *condita* : head *fluxerunt*, `advcl`
    - *participe dominant : proposition, donc advcl et mark*
- `gen-11c` *ab urbe uenit*
    - *ab* : head *urbe*, `case`
    - *urbe* : head *uenit*, `obl:lmod`
    - *même préposition devant un nom : obl et case*
- `gen-11b` *cupidus urbis uidendae est*
    - *uidendae* : head *cupidus*, `ccomp`
    - *l'adjectif verbal a son propre sujet : ccomp de l'adjectif, et non xcomp*
- `pre-07g` *parati ad pugnandum erant*
    - *pugnandum* : head *parati*, `xcomp`
    - *gérondif exigé par un adjectif, sous une préposition : sans sujet propre, donc xcomp ; ad mark*

### Textual ambiguity: alternative trees

[Textual ambiguity: alternative trees](phaenomena/ambiguitas.md#rule)

#### AMB-1

[AMB-1](phaenomena/ambiguitas.md#rule): Ambiguity or hesitation.

- `amb-02` *hic et illic pugnant*
    - *hic* : head *pugnant*, `advmod:lmod`, `ADV`, MISC `Lemme=L032209`
    - *corrélatif de lieu : un test formel impose l'adverbe, le déterminant n'est pas ouvert (pas de # alt, pas de Doubt)*
- `amb-03` *populus alta est*
    - *populus* : lemma *populus*, MISC `Lemme=L055272`
    - *l'accord (alta, féminin) départage peuple et peuplier : hésitation tranchée par la forme, pas d'alternative*

#### AMB-2

[AMB-2](phaenomena/ambiguitas.md#rule): Reference tree.

- `gen-03` *aio te Aeacida Romanos uincere posse*
    - *te* : head *posse*, `nsubj`, MISC `Doubt=Yes`
    - *Romanos* : head *uincere*, `obj`, MISC `Doubt=Yes`
    - *ambiguïté réelle de l'oracle : la lecture retenue est signalée par Doubt=Yes, l'autre est un arbre alternatif*
- `gen-03~b` *aio te Aeacida Romanos uincere posse* — alternative tree of `gen-03`
    - *te* : head *uincere*, `obj`, MISC `Doubt=Yes`
    - *Romanos* : head *posse*, `nsubj`, MISC `Doubt=Yes`
    - *une seule ambiguïté (sujet / objet de l'infinitive) : te et Romanos changent ensemble, le reste est identique*
- `co-09b` *accepit panem et benedixit*
    - *panem* : MISC `Doubt=Yes`
    - *partage douteux : la référence ne propage pas (défaut de CO-9), l'autre lecture est un arbre alternatif*
- `amb-01` *hic puer currit*
    - *hic* : head *puer*, `det`, `DET`, MISC `Lemme=L032208|Doubt=Yes`
    - *hic déterminant (référence, défaut de LH-4) ou adverbe de lieu (alternative ouverte par AMB-5) ; pas de lecture pronom, faute de ponctuation d'apposition*
- `amb-01~b` *hic puer currit* — alternative tree of `amb-01`
    - *hic* : head *currit*, `advmod:lmod`, `ADV`, MISC `Lemme=L032209|Doubt=Yes`
- `amb-04` *hic puer populum uidet*
    - *hic* : head *puer*, `det`, `DET`, MISC `Lemme=L032208|Doubt=Yes`
    - *populum* : MISC `Lemme=L055271|Doubt=Yes`
    - *deux ambiguïtés indépendantes (hic ; populum peuple ou peuplier) : deux arbres, ~b et ~c, et non quatre*
- `amb-04~b` *hic puer populum uidet* — alternative tree of `amb-04`
    - *hic* : head *uidet*, `advmod:lmod`, `ADV`, MISC `Lemme=L032209|Doubt=Yes`
    - *populum* : MISC `Lemme=L055271|Doubt=Yes`
    - *seule l'ambiguïté de hic change ; populum garde la lecture de référence*
- `amb-04~c` *hic puer populum uidet* — alternative tree of `amb-04`
    - *hic* : head *puer*, `det`, `DET`, MISC `Lemme=L032208|Doubt=Yes`
    - *populum* : MISC `Lemme=L055272|Doubt=Yes`
    - *ambiguïté de lemme seul : même LEMMA, l'arbre ne diffère que par Lemme= en MISC*

#### AMB-3

[AMB-3](phaenomena/ambiguitas.md#rule): Alternative tree.

- `gen-03~b` *aio te Aeacida Romanos uincere posse* — alternative tree of `gen-03`
    - *te* : head *uincere*, `obj`, MISC `Doubt=Yes`
    - *Romanos* : head *posse*, `nsubj`, MISC `Doubt=Yes`
    - *une seule ambiguïté (sujet / objet de l'infinitive) : te et Romanos changent ensemble, le reste est identique*
- `co-09b~b` *accepit panem et benedixit* — alternative tree of `co-09b`
    - *panem* : MISC `Doubt=Yes`, DEPS `1:obj|4:obj`
    - *l'arbre alternatif ne diffère que par DEPS*
- `amb-01~b` *hic puer currit* — alternative tree of `amb-01`
    - *hic* : head *currit*, `advmod:lmod`, `ADV`, MISC `Lemme=L032209|Doubt=Yes`

#### AMB-4

[AMB-4](phaenomena/ambiguitas.md#rule): One tree per ambiguity.

- `gen-03~b` *aio te Aeacida Romanos uincere posse* — alternative tree of `gen-03`
    - *aio* : root
    - *Aeacida* : head *aio*, `vocative`
    - *uincere* : head *posse*, `xcomp`
    - *posse* : head *aio*, `ccomp`
    - *une seule ambiguïté (sujet / objet de l'infinitive) : te et Romanos changent ensemble, le reste est identique*
- `amb-01~b` *hic puer currit* — alternative tree of `amb-01`
    - *puer* : head *currit*, `nsubj`
    - *currit* : root
- `amb-04~b` *hic puer populum uidet* — alternative tree of `amb-04`
    - *populum* : lemma *populus*, MISC `Lemme=L055271|Doubt=Yes`
    - *seule l'ambiguïté de hic change ; populum garde la lecture de référence*
- `amb-04~c` *hic puer populum uidet* — alternative tree of `amb-04`
    - *hic* : head *puer*, `det`, `DET`, MISC `Lemme=L032208|Doubt=Yes`
    - *ambiguïté de lemme seul : même LEMMA, l'arbre ne diffère que par Lemme= en MISC*

#### AMB-5

[AMB-5](phaenomena/ambiguitas.md#rule): Opening threshold.

- `amb-01` *hic puer currit*
    - *hic* : `DET`
    - *hic déterminant (référence, défaut de LH-4) ou adverbe de lieu (alternative ouverte par AMB-5) ; pas de lecture pronom, faute de ponctuation d'apposition*
- `amb-01~b` *hic puer currit* — alternative tree of `amb-01`
    - *hic* : `ADV`
- `amb-02` *hic et illic pugnant*
    - *hic* : head *pugnant*, `advmod:lmod`, `ADV`
    - *corrélatif de lieu : un test formel impose l'adverbe, le déterminant n'est pas ouvert (pas de # alt, pas de Doubt)*

#### AMB-6

[AMB-6](phaenomena/ambiguitas.md#rule): Use.

- `amb-01` *hic puer currit*
    - *hic* : head *puer*, `det`, `DET`
    - *hic déterminant (référence, défaut de LH-4) ou adverbe de lieu (alternative ouverte par AMB-5) ; pas de lecture pronom, faute de ponctuation d'apposition*
- `amb-01~b` *hic puer currit* — alternative tree of `amb-01`
    - *hic* : head *currit*, `advmod:lmod`, `ADV`
- `amb-04` *hic puer populum uidet*
    - *hic* : head *puer*, `det`, `DET`
    - *deux ambiguïtés indépendantes (hic ; populum peuple ou peuplier) : deux arbres, ~b et ~c, et non quatre*
- `amb-04~b` *hic puer populum uidet* — alternative tree of `amb-04`
    - *hic* : head *uidet*, `advmod:lmod`, `ADV`
    - *seule l'ambiguïté de hic change ; populum garde la lecture de référence*
- `amb-04~c` *hic puer populum uidet* — alternative tree of `amb-04`
    - *hic* : head *puer*, `det`, `DET`
    - *ambiguïté de lemme seul : même LEMMA, l'arbre ne diffère que par Lemme= en MISC*

#### AMB-7

[AMB-7](phaenomena/ambiguitas.md#rule): Lemma only.

- `amb-03` *populus alta est*
    - *populus* : lemma *populus*, MISC `Lemme=L055272`
    - *l'accord (alta, féminin) départage peuple et peuplier : hésitation tranchée par la forme, pas d'alternative*
- `amb-04` *hic puer populum uidet*
    - *populum* : lemma *populus*, MISC `Lemme=L055271|Doubt=Yes`
    - *deux ambiguïtés indépendantes (hic ; populum peuple ou peuplier) : deux arbres, ~b et ~c, et non quatre*
- `amb-04~b` *hic puer populum uidet* — alternative tree of `amb-04`
    - *populum* : lemma *populus*, MISC `Lemme=L055271|Doubt=Yes`
    - *seule l'ambiguïté de hic change ; populum garde la lecture de référence*
- `amb-04~c` *hic puer populum uidet* — alternative tree of `amb-04`
    - *populum* : lemma *populus*, MISC `Lemme=L055272|Doubt=Yes`
    - *ambiguïté de lemme seul : même LEMMA, l'arbre ne diffère que par Lemme= en MISC*
- `amb-05` *populum*
    - *populum* : lemma *populus*, MISC `Lemme=L055271|Doute=homonyme`
    - *fragment : sens indécidable, pas d'alternative ; plus bas numéro et Doute=homonyme*

### Copula: *sum*

[Copula: *sum*](phaenomena/copula.md#rule)

#### COP-1

[COP-1](phaenomena/copula.md#rule): *sum* (UPOS `AUX`, lemma *sum*) is `cop` whenever it has a predicate and is not an auxiliary (COP-3).

- `cop-01a` *Caesar consul erat*
    - *Caesar* : head *consul*, `nsubj`
    - *consul* : root
    - *erat* : head *consul*, `cop`, `AUX`, lemma *sum*
    - *prédicat nominal au nominatif*
- `cop-01b` *uita breuis est*
    - *uita* : head *breuis*, `nsubj`
    - *breuis* : root
    - *est* : head *breuis*, `cop`, `AUX`
    - *prédicat adjectival*
- `cop-01c` *uita non est breuis*
    - *non* : head *breuis*, `advmod:neg`
    - *la négation de la proposition dépend du prédicat nominal, non de la copule*
- `cop-01d` *haec sunt ingenii*
    - *sunt* : head *ingenii*, `cop`
    - *ingenii* : root
    - *génitif d'appartenance prédicat*
- `cop-01e` *id cordi est*
    - *cordi* : root
    - *est* : head *cordi*, `cop`
    - *datif prédicatif*
- `cop-01f` *tam firmo pectore est*
    - *pectore* : root
    - *est* : head *pectore*, `cop`
    - *ablatif de qualité prédicat*
- `cop-01g` *bene est*
    - *bene* : root
    - *est* : head *bene*, `cop`
    - *adverbe prédicat*
- `cop-01h` *Romae est*
    - *Romae* : root
    - *est* : head *Romae*, `cop`
    - *lieu prédicat : le locatif est la tête, sans relation obl*
- `cop-01i` *in conuiuio fuit*
    - *conuiuio* : root
    - *groupe prépositionnel de lieu prédicat*
- `cop-01j` *est mihi liber*
    - *est* : head *mihi*, `cop`
    - *mihi* : root
    - *liber* : head *mihi*, `nsubj`
    - *datif de possession : le datif est le prédicat, le possédé le sujet*
- `cop-01k` *Caesar Romae consul erat*
    - *Romae* : head *consul*, `obl:lmod`
    - *consul* : root
    - *attribut et lieu : l'attribut est le prédicat, le lieu son circonstant*
- `cop-01l` *in conuiuio comiter fuit*
    - *conuiuio* : root
    - *comiter* : head *conuiuio*, `advmod`
    - *lieu et adverbe de comportement : le lieu est le prédicat, l'adverbe advmod*
- `cop-01m` *Samia mihi mater fuit*
    - *Samia* : head *mater*, `amod`
    - *mihi* : root
    - *mater* : head *mihi*, `nsubj`
    - *datif de possession et adjectif épithète du sujet : le datif est le prédicat*
- `cop-01n` *frater mihi carus est*
    - *mihi* : head *carus*, `obl:arg`
    - *carus* : root
    - *datif exigé par l'adjectif : l'adjectif est le prédicat, le datif obl:arg*
- `obq-03b` *mihi domus Romae est*
    - *Romae* : root, `PROPN`
    - *datif de possession avec un lieu : le lieu est prédicat, le datif obl*
- `det-01h` *cuique homini aliqua uirtus est*
    - *homini* : root
    - *quisque et aliquis épithètes : DET ; aliqua sous le lemme aliquis ; datif de possession prédicat*
- `cop-02d` *hoc est quod bonum est*
    - *est* : head *bonum*, `cop`
    - *l'attribut est une relative qui a sa propre copule : deux sum, l'un cop:outer, l'autre cop*
- `cop-06e` *quis est qui me uocat*
    - *quis* : root
    - *terme interrogatif : il est le prédicat, la relative est sujet*
- `cop-01q` *quis est hic*
    - *quis* : root
    - *hic* : head *quis*, `nsubj`
    - *l'interrogatif est toujours le prédicat*

#### COP-2

[COP-2](phaenomena/copula.md#rule): The two limiting cases.

- `cop-02a` *fuit olim senex*
    - *fuit* : root, `AUX`
    - *olim* : head *fuit*, `advmod:tmod`
    - *senex* : head *fuit*, `nsubj`
    - *sum existentiel : tête, toujours AUX ; un circonstant de temps n'est pas un prédicat*
- `cop-02b` *sunt qui dicant*
    - *sunt* : root, `AUX`
    - *sunt qui dicant : sum existentiel, relative sans antécédent sujet*
- `rel-02e` *hoc est quod uolo*
    - *hoc* : head *uolo*, `nsubj:outer`
    - *est* : head *uolo*, `cop:outer`, `AUX`
    - *relative autonome attribut de sum : son prédicat est la tête, le sujet de sum nsubj:outer, sum cop:outer*
- `cop-06a` *Charilaus fuit qui ad Publilium uenit*
    - *fuit* : head *uenit*, `cop:outer`
    - *clivée à terme défini : le prédicat de la relative est la tête, Charilaus nsubj:outer, fuit cop:outer*
- `cop-02d` *hoc est quod bonum est*
    - *hoc* : head *bonum*, `nsubj:outer`
    - *est* : head *bonum*, `cop:outer`
    - *bonum* : root
    - *l'attribut est une relative qui a sa propre copule : deux sum, l'un cop:outer, l'autre cop*
- `cop-02e` *uiuere est cogitare*
    - *uiuere* : head *cogitare*, `csubj:outer`
    - *est* : head *cogitare*, `cop:outer`
    - *cogitare* : root
    - *infinitif sujet, infinitif attribut*

#### COP-3

[COP-3](phaenomena/copula.md#rule): Auxiliary *sum*.

- `cop-03a` *urbs capta est*
    - *est* : head *capta*, `aux:pass`, `AUX`
- `cop-03b` *Cicero locutus est*
    - *est* : head *locutus*, `aux`
    - *parfait d'un déponent : aux, et non aux:pass*
- `cop-03c` *facturus est*
    - *est* : head *facturus*, `aux`
    - *futur périphrastique actif : aux*
- `cop-03d` *Romae occisus est*
    - *Romae* : head *occisus*, `obl:lmod`
    - *occisus* : root, `VERB`
    - *est* : head *occisus*, `aux:pass`, `AUX`
    - *sum auxiliaire avec un lieu : le participe est la tête, le lieu son circonstant*
- `aci-01b` *scio urbem captam esse*
    - *esse* : head *captam*, `aux:pass`
    - *infinitif passif : l'accusatif est nsubj:pass*
- `ger-05` *mihi legendus est liber*
    - *est* : head *legendus*, `aux:pass`
    - *périphrase obligative : l'adjectif verbal tête, sum aux:pass, datif d'agent obl:agent*
- `ld-04b` *porta a seruo aperta est*
    - *aperta* : root
    - *même mot avec un agent (test 3) : lemme du verbe*

#### COP-4

[COP-4](phaenomena/copula.md#rule): Only *sum* is a copula.

- `cop-04a` *consul fit*
    - *consul* : head *fit*, `xcomp`
    - *fit* : root, `VERB`, lemma *fio*
    - *fio n'est pas copule : verbe plein, attribut xcomp*
- `cop-04b` *Marcus uidetur sapiens*
    - *uidetur* : `VERB`
    - *sapiens* : head *uidetur*, `xcomp`
    - *uideor : verbe plein, attribut xcomp*
- `cop-04c` *animus manet tranquillus*
    - *manet* : `VERB`
- `cop-04d` *Romulus appellatur rex*
    - *appellatur* : `VERB`
    - *appellor : verbe plein, attribut xcomp*

#### COP-5

[COP-5](phaenomena/copula.md#rule): A name with *nomen est* (*nomen mihi est Phronesium*, *cui Veterum nomen est*): the name given is the predicate, hence the head, whether it agrees with *nomen* (nominative), agrees with the person (dative) or is in the genitive.

- `cop-05a` *nomen mihi Phronesium est*
    - *nomen* : head *Phronesium*, `nsubj`
    - *Phronesium* : root
    - *le nom donné est le prédicat, même accordé avec la personne au datif*
- `cop-05b` *Gelasimo nomen mi indidit pater*
    - *Gelasimo* : head *indidit*, `xcomp`
    - *nomen* : head *indidit*, `obj`
    - *nomen indo : nomen obj, le nom donné xcomp*

#### COP-6

[COP-6](phaenomena/copula.md#rule): Cleft sentences: *sum* links a term and a clause.

- `cop-06a` *Charilaus fuit qui ad Publilium uenit*
    - *Charilaus* : head *uenit*, `nsubj:outer`
    - *uenit* : root
    - *clivée à terme défini : le prédicat de la relative est la tête, Charilaus nsubj:outer, fuit cop:outer*
- `cop-06b` *non temere est quod coruos cantat*
    - *temere* : root
    - *est* : head *temere*, `cop`
    - *quod* : head *cantat*, `mark`
    - *cantat* : head *temere*, `csubj`
    - *adverbe mis en relief : non temere est quod*
- `cop-06e` *quis est qui me uocat*
    - *quis* : root
    - *est* : head *quis*, `cop`
    - *uocat* : head *quis*, `csubj:relcl`
    - *terme interrogatif : il est le prédicat, la relative est sujet*
- `cop-06f` *quid est quod rides*
    - *quid* : root
    - *quod* : head *rides*, `obl`
    - *rides* : head *quid*, `csubj:relcl`
    - *quid est quod causal : quid prédicat, quod accusatif adverbial*

#### COP-7

[COP-7](phaenomena/copula.md#rule): *sum* + participle.

- `ld-04m` *porta aperta est*
    - *aperta* : root, `ADJ`
    - *est* : head *aperta*, `cop`
    - *sum ne décide pas : le participe ADJ par défaut est attribut (test 6)*
- `cop-07a` *milites bibentes sunt*
    - *bibentes* : root
    - *sunt* : head *bibentes*, `aux`
    - *sum + participe présent verbal : aux*
- `cop-07c` *dices deceptum fore*
    - *fore* : head *deceptum*, `aux:pass`
    - *fore + participe parfait : infinitif futur antérieur (Pl. St. 610 ; I, § 7.75)*

### Ablative absolute

[Ablative absolute](phaenomena/ablativus-absolutus.md#rule)

#### ABS-1

[ABS-1](phaenomena/ablativus-absolutus.md#rule): The predicate of the ablative absolute heads the group.

- `abs-01a` *urbe capta, Caesar ad castra rediit*
    - *capta* : head *rediit*, `advcl:abs`
    - *participe passif : nom nsubj:pass, participe advcl:abs du prédicat principal*
- `abs-01b` *Caesare duce Galli uicti sunt*
    - *duce* : head *uicti*, `advcl:abs`
    - *nom prédicat d'un ablatif absolu : le nom prédicat est tête, l'autre nsubj*
- `abs-01c` *Hannibale uiuo Romani timebant*
    - *uiuo* : head *timebant*, `advcl:abs`
    - *adjectif prédicat d'un ablatif absolu*
- `abs-01d` *me consule res floruit*
    - *consule* : head *floruit*, `advcl:abs`
    - *pronom personnel + nom : me consule*
- `abs-02b` *duce profecto milites fugerunt*
    - *profecto* : head *fugerunt*, `advcl:abs`
    - *participe parfait d'un déponent : nom nsubj*
- `np-06b` *M. Messala M. Pisone consulibus uenit*
    - *consulibus* : head *uenit*, `advcl:abs`
    - *date consulaire : ablatif absolu, consulibus tête, les consuls nsubj coordonnés*

#### ABS-2

[ABS-2](phaenomena/ablativus-absolutus.md#rule): The ablative noun is the subject of that predicate:

- `abs-01a` *urbe capta, Caesar ad castra rediit*
    - *urbe* : head *capta*, `nsubj:pass`
    - *participe passif : nom nsubj:pass, participe advcl:abs du prédicat principal*
- `abs-01b` *Caesare duce Galli uicti sunt*
    - *Caesare* : head *duce*, `nsubj`
    - *nom prédicat d'un ablatif absolu : le nom prédicat est tête, l'autre nsubj*
- `abs-01c` *Hannibale uiuo Romani timebant*
    - *Hannibale* : head *uiuo*, `nsubj`
    - *adjectif prédicat d'un ablatif absolu*
- `abs-01d` *me consule res floruit*
    - *me* : head *consule*, `nsubj`
    - *pronom personnel + nom : me consule*
- `abs-02a` *regnante Augusto natus est*
    - *Augusto* : head *regnante*, `nsubj`
    - *participe présent actif : nom nsubj, non nsubj:pass*
- `abs-02b` *duce profecto milites fugerunt*
    - *duce* : head *profecto*, `nsubj`
    - *participe parfait d'un déponent : nom nsubj*
- `abs-04a` *uisa stella, magi gauisi sunt*
    - *stella* : head *uisa*, `nsubj:pass`
    - *accusatif absolu (latin tardif)*
- `abs-04b` *dicentis eius omnes tacuerunt*
    - *eius* : head *dicentis*, `nsubj`
    - *génitif absolu*

#### ABS-3

[ABS-3](phaenomena/ablativus-absolutus.md#rule): An ablative participle without a noun (*audito*, *comperto*, *cognito quod…*) is still `advcl:abs`.

- `abs-03` *audito eum Romam uenisse, profectus est*
    - *audito* : head *profectus*, `advcl:abs`
    - *uenisse* : head *audito*, `csubj:pass`
    - *participe sans nom : la proposition qui en dépend est son sujet csubj:pass*
- `abs-03b` *cognito quod aberat, redierunt*
    - *cognito* : head *redierunt*, `advcl:abs`
    - *aberat* : head *cognito*, `csubj:pass`
    - *cognito quod : participe à l'ablatif sans nom, advcl:abs ; la proposition en quod est son csubj:pass*

#### ABS-4

[ABS-4](phaenomena/ablativus-absolutus.md#rule): The nominative and accusative absolute (Pinkster II, § 16.95 and § 16.97) follow the same rules, with `advcl:abs`.

- `abs-04a` *uisa stella, magi gauisi sunt*
    - *uisa* : head *gauisi*, `advcl:abs`
    - *accusatif absolu (latin tardif)*
- `abs-04b` *dicentis eius omnes tacuerunt*
    - *dicentis* : head *tacuerunt*, `advcl:abs`
    - *génitif absolu*

#### ABS-5

[ABS-5](phaenomena/ablativus-absolutus.md#rule): A connective relative inside an ablative absolute (*quibus rebus cognitis*) keeps its subject function (`nsubj:pass` of *cognitis*).

- `abs-05` *quibus rebus cognitis Caesar profectus est*
    - *rebus* : head *cognitis*, `nsubj:pass`
    - *cognitis* : head *profectus*, `advcl:abs`
    - *relatif de liaison dans un ablatif absolu : nsubj:pass, la proposition est racine*
- `abs-05b` *qua re audita fugerunt*
    - *re* : head *audita*, `nsubj:pass`
    - *audita* : head *fugerunt*, `advcl:abs`
    - *fugerunt* : root
    - *relatif de liaison au singulier dans un ablatif absolu*

#### ABS-6

[ABS-6](phaenomena/ablativus-absolutus.md#rule): A subordinator inside the ablative absolute (*quasi re bene gesta*, *nisi munitis castris*, *quamuis repugnante populo*) is `mark` of the predicate, as before a finite verb, and the group stays `advcl:abs`, since this subtype depends on form ([GEN-6](phaenomena/principia.md#rule)).

- `abs-06a` *quasi re bene gesta abeunt*
    - *quasi* : head *gesta*, `mark`
    - *gesta* : head *abeunt*, `advcl:abs`
    - *quasi dans un ablatif absolu : advcl:abs, non advcl:cmp*

### Accusative and infinitive

[Accusative and infinitive](phaenomena/accusativus-cum-infinitivo.md#rule)

#### ACI-1

[ACI-1](phaenomena/accusativus-cum-infinitivo.md#rule): The infinitive clause (accusative + infinitive) is headed by the infinitive.

- `aci-01a` *dico Caesarem uenisse*
    - *Caesarem* : head *uenisse*, `nsubj`
    - *uenisse* : head *dico*, `ccomp`
    - *infinitive objet : infinitif ccomp, accusatif nsubj*
- `aci-01b` *scio urbem captam esse*
    - *urbem* : head *captam*, `nsubj:pass`
    - *captam* : head *scio*, `ccomp`
    - *infinitif passif : l'accusatif est nsubj:pass*
- `aci-01c` *necesse est te abire*
    - *abire* : head *necesse*, `csubj`
    - *infinitive sujet de necesse est : csubj*
- `aci-01d` *traditur Romulum urbem condidisse*
    - *Romulum* : head *condidisse*, `nsubj`
    - *condidisse* : head *traditur*, `csubj:pass`
    - *infinitive sujet d'un verbe passif : csubj:pass*
- `aci-03c` *iubet abire*
    - *abire* : head *iubet*, `ccomp`
    - *iubeo sans accusatif : infinitive ccomp*
- `qq-03d` *illud scio, te errare*
    - *te* : head *errare*, `nsubj`
    - *illud… te errare : l'infinitive développe illud, acl de illud*

#### ACI-2

[ACI-2](phaenomena/accusativus-cum-infinitivo.md#rule): An infinitive with no subject of its own, whose subject is the subject of the main verb, is `xcomp`.

- `aci-02a` *uincere possum*
    - *uincere* : head *possum*, `xcomp`
    - *infinitif sans sujet propre : xcomp*
- `aci-02b` *legere incipit*
    - *legere* : head *incipit*, `xcomp`
- `aci-02c` *uolo abire*
    - *abire* : head *uolo*, `xcomp`
    - *uolo sans accusatif : xcomp*
- `neg-09a` *noli abire*
    - *abire* : head *noli*, `xcomp`
    - *noli + infinitif : nolo VERB, l'infinitif xcomp*

#### ACI-3

[ACI-3](phaenomena/accusativus-cum-infinitivo.md#rule): Verbs of ordering and allowing.

- `aci-02c` *uolo abire*
    - *abire* : head *uolo*, `xcomp`
    - *uolo sans accusatif : xcomp*
- `aci-03a` *iubet eos castra munire*
    - *eos* : head *iubet*, `obj`
    - *munire* : head *iubet*, `xcomp`
    - *iubeo + accusatif + infinitif actif : obj + xcomp*
- `aci-03b` *pontem rescindi iubet*
    - *pontem* : head *rescindi*, `nsubj:pass`
    - *rescindi* : head *iubet*, `ccomp`
    - *iubeo + infinitif passif : infinitive ccomp*
- `aci-03c` *iubet abire*
    - *abire* : head *iubet*, `ccomp`
    - *iubeo sans accusatif : infinitive ccomp*
- `aci-03d` *hostes cogit cedere*
    - *hostes* : head *cogit*, `obj`
    - *cedere* : head *cogit*, `xcomp`
    - *cogo : toujours obj + xcomp*
- `aci-03e` *patior te abire*
    - *te* : head *abire*, `nsubj`
    - *abire* : head *patior*, `ccomp`
    - *patior + accusatif : infinitive ccomp*
- `aci-03f` *uolo te uenire*
    - *te* : head *uenire*, `nsubj`
    - *uenire* : head *uolo*, `ccomp`
    - *uolo + accusatif + infinitif : infinitive ccomp*

#### ACI-4

[ACI-4](phaenomena/accusativus-cum-infinitivo.md#rule): Nominative + infinitive (*dicitur esse*, *uidetur fecisse*).

- `aci-04a` *Homerus dicitur caecus fuisse*
    - *Homerus* : head *dicitur*, `nsubj:pass`
    - *caecus* : head *dicitur*, `xcomp`
    - *nominatif + infinitif avec dicitur : nsubj:pass du verbe principal, infinitif xcomp*
- `aci-04b` *Marcus uidetur errasse*
    - *Marcus* : head *uidetur*, `nsubj`
    - *errasse* : head *uidetur*, `xcomp`
    - *uidetur + infinitif : nominatif nsubj, infinitif xcomp*

#### ACI-5

[ACI-5](phaenomena/accusativus-cum-infinitivo.md#rule): A root infinitive stays the root.

- `aci-05` *hostes instare*
    - *hostes* : head *instare*, `nsubj`
    - *instare* : root
    - *infinitif de narration : racine, le sujet reste nsubj*
- `aci-05b` *ego illum sequi*
    - *ego* : head *sequi*, `nsubj`
    - *sequi* : root
    - *infinitif de narration : racine, sujet au nominatif nsubj*

#### ACI-6

[ACI-6](phaenomena/accusativus-cum-infinitivo.md#rule): Infinitive of purpose, after a verb of movement or after *do*, *ministro* (*abiit uisere*, *bibere da*, *aurum arcessere ibit*): it is `advcl` of the verb, like the supine ([SUP-2](phaenomena/supinum.md#rule)), not `xcomp`.

- `aci-06a` *abiit aedem uisere*
    - *uisere* : head *abiit*, `advcl`
    - *infinitif de but*

### Gerund and gerundive

[Gerund and gerundive](phaenomena/gerundium-gerundivum.md#rule)

#### GER-1

[GER-1](phaenomena/gerundium-gerundivum.md#rule): The gerund and the gerundive are `VERB`, with the verb's lemma.

- `ger-01a` *ad pugnandum uenerunt*
    - *pugnandum* : `VERB`, lemma *pugno*, features `VerbForm=Ger|Case=Acc`
    - *gérondif après ad : VERB, VerbForm=Ger, ad mark, groupe advcl*
- `ger-01b` *cupiditas agros uastandi*
    - *uastandi* : `VERB`, lemma *vasto*, features `VerbForm=Ger|Case=Gen`
    - *gérondif complément de nom avec objet : acl, l'objet reste obj*
- `ger-02a` *ad pacem petendam uenerunt*
    - *petendam* : `VERB`, features `VerbForm=Gdv|Case=Acc|Gender=Fem`
    - *adjectif verbal accordé : tête du groupe, le nom nsubj:pass, ad mark*

#### GER-2

[GER-2](phaenomena/gerundium-gerundivum.md#rule): A gerundive agreeing with a noun forms a "dominant" clause headed by the gerundive (*ad pacem petendam*: *petendam* is the head).

- `ger-02a` *ad pacem petendam uenerunt*
    - *pacem* : head *petendam*, `nsubj:pass`
    - *petendam* : head *uenerunt*, `advcl`
    - *adjectif verbal accordé : tête du groupe, le nom nsubj:pass, ad mark*
- `ger-02b` *pacis petendae causa uenerunt*
    - *pacis* : head *petendae*, `nsubj:pass`
    - *petendae* : head *causa*, `acl`
    - *génitif + causa : le groupe est acl de causa (GER-4 l'emporte sur le nmod de PRE-3, GEN-1), le nom nsubj:pass*
- `ger-02c` *decemuiri legibus scribundis*
    - *legibus* : head *scribundis*, `nsubj:pass`
    - *scribundis* : head *decemuiri*, `acl`
    - *datif : l'adjectif verbal est tête*
- `ger-04d` *agris colendis praeest*
    - *agris* : head *colendis*, `nsubj:pass`
    - *argument au datif : le nom est le sujet propre de l'adjectif verbal, donc ccomp (Cic. Dom. 20 ; II, § 15.141)*
- `gen-11b` *cupidus urbis uidendae est*
    - *urbis* : head *uidendae*, `nsubj:pass`
    - *l'adjectif verbal a son propre sujet : ccomp de l'adjectif, et non xcomp*

#### GER-3

[GER-3](phaenomena/gerundium-gerundivum.md#rule): A preposition introducing a gerund or gerundive (*ad*, *in*, *de*, *ob*) is `mark` of the *-nd-* form.

- `ger-01a` *ad pugnandum uenerunt*
    - *ad* : head *pugnandum*, `mark`
    - *gérondif après ad : VERB, VerbForm=Ger, ad mark, groupe advcl*
- `ger-01b` *cupiditas agros uastandi*
    - *agros* : head *uastandi*, `obj`
    - *gérondif complément de nom avec objet : acl, l'objet reste obj*
- `ger-02a` *ad pacem petendam uenerunt*
    - *ad* : head *petendam*, `mark`
    - *adjectif verbal accordé : tête du groupe, le nom nsubj:pass, ad mark*
- `pre-07g` *parati ad pugnandum erant*
    - *ad* : head *pugnandum*, `mark`
    - *gérondif exigé par un adjectif, sous une préposition : sans sujet propre, donc xcomp ; ad mark*

#### GER-4

[GER-4](phaenomena/gerundium-gerundivum.md#rule): The relation of the group in the sentence:

- `ger-01a` *ad pugnandum uenerunt*
    - *pugnandum* : head *uenerunt*, `advcl`
    - *gérondif après ad : VERB, VerbForm=Ger, ad mark, groupe advcl*
- `ger-01b` *cupiditas agros uastandi*
    - *uastandi* : head *cupiditas*, `acl`
    - *gérondif complément de nom avec objet : acl, l'objet reste obj*
- `ger-02a` *ad pacem petendam uenerunt*
    - *petendam* : head *uenerunt*, `advcl`
    - *adjectif verbal accordé : tête du groupe, le nom nsubj:pass, ad mark*
- `ger-02b` *pacis petendae causa uenerunt*
    - *petendae* : head *causa*, `acl`
    - *génitif + causa : le groupe est acl de causa (GER-4 l'emporte sur le nmod de PRE-3, GEN-1), le nom nsubj:pass*
- `ger-04a` *cupidus uidendi*
    - *uidendi* : head *cupidus*, `xcomp`
    - *gérondif complément d'un adjectif : xcomp*
- `ger-04b` *curat pontem faciendum*
    - *pontem* : head *curat*, `obj`
    - *faciendum* : head *curat*, `xcomp`
    - *argument d'un verbe : xcomp, l'objet du verbe en obj*
- `ger-04c` *ars dicendi*
    - *dicendi* : head *ars*, `acl`
    - *gérondif complément de nom sans objet : acl*
- `gen-01a` *auxilii petendi causa uenerunt*
    - *petendi* : head *causa*, `acl`
    - *règle de la construction contre règle générale : GER-4 (acl de causa) l'emporte sur le nmod de PRE-3*
- `ger-04d` *agris colendis praeest*
    - *colendis* : head *praeest*, `ccomp`
    - *argument au datif : le nom est le sujet propre de l'adjectif verbal, donc ccomp (Cic. Dom. 20 ; II, § 15.141)*
- `gen-11b` *cupidus urbis uidendae est*
    - *uidendae* : head *cupidus*, `ccomp`
    - *l'adjectif verbal a son propre sujet : ccomp de l'adjectif, et non xcomp*
- `pre-07g` *parati ad pugnandum erant*
    - *pugnandum* : head *parati*, `xcomp`
    - *gérondif exigé par un adjectif, sous une préposition : sans sujet propre, donc xcomp ; ad mark*

#### GER-5

[GER-5](phaenomena/gerundium-gerundivum.md#rule): In the obligative periphrasis (*delenda est Carthago*), the gerundive is the head and *sum* is `aux:pass` ([COP-3](phaenomena/copula.md#rule)).

- `ger-05` *mihi legendus est liber*
    - *mihi* : head *legendus*, `obl:agent`
    - *legendus* : root
    - *est* : head *legendus*, `aux:pass`
    - *périphrase obligative : l'adjectif verbal tête, sum aux:pass, datif d'agent obl:agent*
- `ger-05b` *eundum est*
    - *eundum* : root, `VERB`
    - *est* : head *eundum*, `aux:pass`
    - *périphrase obligative impersonnelle : l'adjectif verbal tête, sum aux:pass, pas de sujet*

#### GER-6

[GER-6](phaenomena/gerundium-gerundivum.md#rule): In two uses the agreeing gerundive is not the head of the group: the noun keeps its relation in the sentence.

- `ger-06a` *libros legendos misit*
    - *libros* : head *misit*, `obj`
    - *legendos* : head *misit*, `advcl:pred`
    - *adjectif verbal prédicatif : advcl:pred du verbe, le nom reste obj (II, § 21.9)*
- `ger-06b` *uirum laudandum uidi*
    - *uirum* : head *uidi*, `obj`
    - *laudandum* : head *uirum*, `acl`
    - *adjectif verbal épithète, au sens de « digne de » : acl du nom (I, § 11.44)*
- `ger-06c` *res publica mihi traditur sustinenda*
    - *sustinenda* : head *traditur*, `advcl:pred`
    - *au passif, l'adjectif verbal prédicatif s'accorde avec le sujet (Cic. Mur. 3 ; II, § 21.9)*

#### GER-7

[GER-7](phaenomena/gerundium-gerundivum.md#rule): Impersonal *-ndum est* with an accusative object (*agitandum est uigilias*, *aeternas poenas timendum est*): the form in *-ndum* is the head, *est* is `aux:pass` (GER-5), and the accusative is `obj`.

- `ger-07a` *agitandum est uigilias*
    - *est* : head *agitandum*, `aux:pass`
    - *uigilias* : head *agitandum*, `obj`
    - *agitandum est + accusatif*

#### GER-8

[GER-8](phaenomena/gerundium-gerundivum.md#rule): A genitive noun with a genitive gerund that does not agree with it (*lucis tuendi copia*, *eius uidendi cupidus*): the gerund follows GER-4 (`acl` of the noun, `xcomp` of the adjective), and the genitive depends on the same noun or adjective, as `nmod` or `obl:arg`.

- `ger-08a` *lucis das tuendi copiam*
    - *lucis* : head *copiam*, `nmod`
    - *tuendi* : head *copiam*, `acl`
    - *lucis tuendi copia : lucis dépend du nom*

### Coordination with *-que*

[Coordination with *-que*](phaenomena/coordinatio.md#rule)

#### CO-1

[CO-1](phaenomena/coordinatio.md#rule): The first conjunct heads the coordination.

- `co-01` *Caesar et Pompeius uenerunt*
    - *Caesar* : head *uenerunt*, `nsubj`
    - *Pompeius* : head *Caesar*, `conj`
- `co-02a` *pugnant magnoque animo uincunt*
    - *uincunt* : head *pugnant*, `conj`
    - *-que dépend de la tête du conjoint qu'il introduit, non de son hôte*
- `co-05a` *ueni, uidi, uici*
    - *uici* : head *ueni*, `conj`
    - *conjoints juxtaposés sur le même plan : conj (CO-5)*
- `co-06a` *non solum Romae sed etiam Athenis*
    - *Athenis* : head *Romae*, `conj`
    - *non solum… sed etiam : coordination ; solum dépend du premier terme, qui le suit, et non de solum (FOC-5)*

#### CO-2

[CO-2](phaenomena/coordinatio.md#rule): A coordinating conjunction (`CCONJ`, `cc`) depends on the head of the conjunct it introduces, not on the word it is written on.

- `co-01` *Caesar et Pompeius uenerunt*
    - *et* : head *Pompeius*, `cc`, `CCONJ`
- `co-02a` *pugnant magnoque animo uincunt*
    - *que* : head *uincunt*, `cc`, `CCONJ`
    - *-que dépend de la tête du conjoint qu'il introduit, non de son hôte*
- `co-02b` *arma uirumque cano*
    - *que* : head *uirum*, `cc`
    - *uirumque : -que sur l'hôte même du conjoint*
- `co-02c` *et Caesar et Pompeius uenerunt*
    - *et* : head *Caesar*, `cc`
    - *et* : head *Pompeius*, `cc`
    - *et… et : chaque conjonction dépend de son propre conjoint, la première comprise ; la première n'est pas focalisante (FOC, test 2)*
- `co-02d` *nec uenit nec scripsit*
    - *nec* : head *uenit*, `cc`
    - *nec… nec : chaque nec est cc de son conjoint ; nec n'est pas découpé, lemme neque*
- `co-02e` *pater materue ueniet*
    - *ue* : head *mater*, `cc`
    - *-ue : comme -que*

#### CO-3

[CO-3](phaenomena/coordinatio.md#rule): *-que*, *-ue* and *-ne* form a multiword token with their host (`4-5 uirumque` → `uirum` + `que`).

- `co-02a` *pugnant magnoque animo uincunt*
    - *que* : lemma *que*, split in *magnoque*
    - *-que dépend de la tête du conjoint qu'il introduit, non de son hôte*
- `co-02b` *arma uirumque cano*
    - *que* : split in *uirumque*
    - *uirumque : -que sur l'hôte même du conjoint*
- `co-02d` *nec uenit nec scripsit*
    - *nec* : not split
    - *nec… nec : chaque nec est cc de son conjoint ; nec n'est pas découpé, lemme neque*
- `co-02e` *pater materue ueniet*
    - *ue* : lemma *ve*, split in *materue*
    - *-ue : comme -que*
- `co-03` *senatus ac populus Romanus decreuerunt*
    - *ac* : not split
    - *atque reste un seul mot ; ac a pour lemme atque*

#### CO-4

[CO-4](phaenomena/coordinatio.md#rule): A dependent shared by all conjuncts depends on the first conjunct, wherever it stands, even after the last conjunct (*nutrit et fouet eam*: *eam* → *nutrit*).

- `gen-04b` *hodie legit et scribit*
    - *hodie* : head *legit*, `advmod:tmod`
    - *dépendant commun à deux conjoints : CO-4, le premier conjoint*
- `co-04` *Caesar uenit et uicit*
    - *Caesar* : head *uenit*, `nsubj`
    - *sujet commun aux deux conjoints : il dépend du premier*
- `co-04b` *Marcus legit et Gaius scribit*
    - *Gaius* : head *scribit*, `nsubj`
    - *dépendant propre au second conjoint : il dépend de ce conjoint*
- `pre-08b` *in urbe et agris uiuunt*
    - *in* : head *urbe*, `case`
    - *préposition non répétée : elle ne dépend que du premier conjoint*
- `co-09a` *bellum indixit aut intulit*
    - *bellum* : head *indixit*, `obj`
    - *argument partagé : arbre de base CO-4, DEPS avec la relation à chaque conjoint*
- `co-04c` *nutrit et fouet eam*
    - *eam* : head *nutrit*, `obj`
    - *dépendant commun placé après le dernier conjoint : il dépend du premier*

#### CO-5

[CO-5](phaenomena/coordinatio.md#rule): Conjuncts set side by side without a conjunction are also `conj`, provided they have the same function, stand on the same level and do not refer to the same thing (*ueni, uidi, uici*).

- `co-05a` *ueni, uidi, uici*
    - *uidi* : head *ueni*, `conj`
    - *uici* : head *ueni*, `conj`
    - *conjoints juxtaposés sur le même plan : conj (CO-5)*
- `co-05b` *nihil timeo: innocens sum*
    - *innocens* : head *timeo*, `parataxis`
    - *proposition juxtaposée explicative : parataxis (CO-5) ; le lien serait nam, non et (Pinkster § 24.47)*
- `co-05c` *nolo uictimas; agninis extis placari uolo*
    - *uolo* : head *nolo*, `conj`
    - *asyndète adversative : on rétablirait sed, un coordonnant : conj (Pinkster § 24.47, ex. f)*
- `rel-04b` *Caesar uenit; quem uidi.*
    - *uidi* : head *uenit*, `conj`
    - *relatif de liaison après un point-virgule : la phrase continue, conj (qui = et is ; II, § 18.28)*
- `or-01e` *tum Scipio: ueniam*
    - *ueniam* : head *Scipio*, `parataxis`
    - *verbe de parole absent : Scipio promu, le discours en parataxis (Cic. rep. 1.14 ; II, § 14.25, 19.67)*

#### CO-6

[CO-6](phaenomena/coordinatio.md#rule): *non solum… sed etiam*, *cum… tum* and *et… et* are coordinations.

- `co-06a` *non solum Romae sed etiam Athenis*
    - *non* : `advmod:neg`
    - *solum* : `advmod:emph`, `ADV`
    - *sed* : head *Athenis*, `cc`
    - *etiam* : `advmod:emph`, `ADV`
    - *Athenis* : head *Romae*, `conj`
    - *non solum… sed etiam : coordination ; solum dépend du premier terme, qui le suit, et non de solum (FOC-5)*
- `co-06b` *cum in pace tum in bello fortis fuit*
    - *cum* : head *pace*, `cc`, `CCONJ`
    - *tum* : head *bello*, `cc`, `CCONJ`
    - *bello* : head *pace*, `conj`
    - *cum… tum : chaque élément est cc de son conjoint*

#### CO-7

[CO-7](phaenomena/coordinatio.md#rule): Epitactic coordination, i.e.

- `co-07` *multa euenient, et merito meo*
    - *et* : head *merito*, `cc`
    - *merito* : head *euenient*, `conj:expl`
    - *coordination épitactique : la précision est conj:expl de ce qu'elle précise, le coordonnant son cc*
- `co-07b` *ueteranos tueri debeo, sed eos quibus sanitas est*
    - *sed* : head *eos*, `cc`
    - *eos* : head *ueteranos*, `conj:expl`
    - *précision sans verbe introduite par sed : conj:expl de la tête précisée*

#### CO-8

[CO-8](phaenomena/coordinatio.md#rule): A word repeated in sequence without a coordinator for emphasis (*iam iam*, *ego ego*, *i i*): the repetition depends on the first word as `flat:redup`.

- `co-08a` *iam iam uenit*
    - *iam* : head *iam*, `flat:redup`
    - *répétition d'insistance sans coordonnant : flat:redup du premier*
- `co-08b` *magis magisque crescit*
    - *magis* : head *magis*, `conj`
    - *que* : head *magis*, `cc`
    - *répétition avec coordonnant : coordination ordinaire*

#### CO-9

[CO-9](phaenomena/coordinatio.md#rule): An argument shared by coordinated predicates is recorded in the enhanced layer (the `DEPS` column).

- `co-09a` *bellum indixit aut intulit*
    - *bellum* : head *indixit*, `obj`, DEPS `2:obj|4:obj`
    - *indixit* : DEPS `0:root`
    - *argument partagé : arbre de base CO-4, DEPS avec la relation à chaque conjoint*
- `co-09b` *accepit panem et benedixit*
    - *panem* : head *accepit*, `obj`, MISC `Doubt=Yes`
    - *partage douteux : la référence ne propage pas (défaut de CO-9), l'autre lecture est un arbre alternatif*
- `co-09b~b` *accepit panem et benedixit* — alternative tree of `co-09b`
    - *panem* : head *accepit*, `obj`, MISC `Doubt=Yes`, DEPS `1:obj|4:obj`
    - *l'arbre alternatif ne diffère que par DEPS*

#### CO-10

[CO-10](phaenomena/coordinatio.md#rule): Conjuncts need not be of the same category.

- `co-10a` *recte atque ordine fecerunt*
    - *ordine* : head *recte*, `conj`
    - *adverbe et nom coordonnés : même fonction, catégories différentes (Pinkster 1972, § 7.3.1.1)*
- `co-10b` *in urbe et extra sepulti sunt*
    - *extra* : head *urbe*, `conj`
    - *in urbe et extra : extra sans régime est un adverbe, conj du nom (Pinkster 1972, § 9.1)*
- `oc-07` *semper parce ac duriter se habet*
    - *duriter* : head *parce*, `conj`
    - *se habere + adverbe : advmod, pas attribut de l'objet (Pinkster 1972, § 6.1.2.2)*

#### CO-11

[CO-11](phaenomena/coordinatio.md#rule): Layered coordination: a group of conjuncts is itself coordinated with another term (*peditesque equitesque et classis*, *ferro ignique uel fame*, *a et b, aut c et d*).

- `co-11a` *ferro ignique uel fame perit*
    - *igni* : head *ferro*, `conj`
    - *fame* : head *ferro*, `conj`
    - *deux étages : (ferro ignique) uel fame*
- `co-11b` *arma aut equos uirosque quaerit*
    - *equos* : head *arma*, `conj`
    - *uiros* : head *equos*, `conj`
    - *deux étages : arma, puis (equos uirosque)*

#### CO-12

[CO-12](phaenomena/coordinatio.md#rule): *nedum* "let alone" is a coordinator between two terms or two clauses: `CCONJ` `cc` of the second, which is `conj` of the first (*satrapa numquam sufferre queat, nedum tu possis*, *in uestitu, nedum in uita*).

- `co-12a` *satrapa non sufferat nedum tu possis*
    - *nedum* : head *possis*, `cc`, `CCONJ`
    - *possis* : head *sufferat*, `conj`
    - *nedum coordonnant*

#### CO-13

[CO-13](phaenomena/coordinatio.md#rule): Coordination of different functions.

- `co-13a` *quo tempore aut qua in re fecit*
    - *re* : head *tempore*, `conj`
    - *temps et lieu coordonnés*

#### CO-14

[CO-14](phaenomena/coordinatio.md#rule): *ut… ita* (*sic*) between two constituents with the same function, without a verb of its own in the *ut* member (*Dolabellam ut Tarsenses ita Laodiceni arcessierunt*), is a coordination, like *tam… quam* ([COR-5](phaenomena/correlatiuae.md#rule)).

- `co-14a` *ut Tarsenses ita Laodiceni ueniunt*
    - *ut* : head *Tarsenses*, `cc`, `CCONJ`
    - *ita* : head *Laodiceni*, `cc`, `CCONJ`
    - *Laodiceni* : head *Tarsenses*, `conj`
    - *ut… ita entre deux sujets*

#### CO-15

[CO-15](phaenomena/coordinatio.md#rule): Figures of coordination.

- `co-15a` *in urbe et in eadem mente permanent*
    - *mente* : head *urbe*, `conj`
    - *zeugme : un seul verbe pour deux compléments de sens différent*
- `co-15b` *molem et montes imposuit*
    - *montes* : head *molem*, `conj`
    - *hendiadyin : deux noms coordonnés, non nmod*

### Verbless clauses

[Verbless clauses](phaenomena/sine-verbo.md#rule)

#### SV-1

[SV-1](phaenomena/sine-verbo.md#rule): A clause with no verb and no copula is analysed as if *sum* were written.

- `sv-01a` *omnia praeclara rara*
    - *praeclara* : head *rara*, `nsubj`
    - *rara* : root
    - *proposition sans verbe ni copule : le prédicat est tête, sans nœud vide*
- `sv-01b` *Caesar in castris*
    - *Caesar* : head *castris*, `nsubj`
    - *castris* : root
    - *prédicat prépositionnel sans copule*
- `sv-01c` *hic Suebiae finis*
    - *hic* : root, `ADV`
    - *finis* : head *hic*, `nsubj`
    - *prédicat adverbial sans copule : hic tête, finis sujet*

#### SV-2

[SV-2](phaenomena/sine-verbo.md#rule): If the missing verb is a full verb, the ellipsis rule applies (ELL-1).

- `sv-02` *Petrus autem ad eam*
    - *Petrus* : root
    - *eam* : head *Petrus*, `orphan`
    - *verbe plein seulement suggéré (« alla ») : ellipse, le sujet est promu*
- `sv-02b` *Marcus uenit, Petrus Romam*
    - *Petrus* : head *uenit*, `conj`
    - *Romam* : head *Petrus*, `orphan`
    - *verbe plein écrit dans le membre voisin : le reste promu est conj du premier verbe*

#### SV-3

[SV-3](phaenomena/sine-verbo.md#rule): A verbless clause made of a single phrase is the root of its sentence, with its dependents.

- `sv-03a` *De bello Gallico*
    - *bello* : root
    - *titre : un seul syntagme, racine avec ses dépendants*
- `sv-03b` *me miserum*
    - *me* : root
    - *accusatif d'exclamation*
- `sv-03c` *o tempora*
    - *tempora* : root
    - *exclamation introduite par o ; o INTJ dépend du nom qui suit (VOC-3)*

#### SV-4

[SV-4](phaenomena/sine-verbo.md#rule): One-word answer.

- `sv-04a` *minime.*
    - *minime* : root
    - *réponse d'un seul adverbe*

#### SV-5

[SV-5](phaenomena/sine-verbo.md#rule): Letter formulas.

- `sv-05a` *Cicero Bruto salutem*
    - *Cicero* : root
    - *Bruto* : head *Cicero*, `orphan`
    - *salutem* : head *Cicero*, `orphan`
    - *adresse de lettre sans verbe*

### Verb ellipsis

[Verb ellipsis](phaenomena/ellipsis.md#rule)

#### ELL-1

[ELL-1](phaenomena/ellipsis.md#rule): When a full verb is missing, one remnant is promoted to head.

- `sv-02` *Petrus autem ad eam*
    - *Petrus* : root
    - *eam* : head *Petrus*, `orphan`
    - *verbe plein seulement suggéré (« alla ») : ellipse, le sujet est promu*
- `ell-01a` *Caesar Gallos uicit, Pompeius Hispanos*
    - *Pompeius* : head *uicit*, `conj`
    - *Hispanos* : head *Pompeius*, `orphan`
    - *membre elliptique : le sujet est promu, l'objet en dépend en orphan*
- `ell-01b` *librum patri dedi, epistulam matri*
    - *epistulam* : head *dedi*, `conj`
    - *matri* : head *epistulam*, `orphan`
    - *sans sujet, l'objet passe avant le datif exigé*
- `ell-01c` *Romae diu mansit, Athenis breuiter*
    - *Athenis* : head *mansit*, `conj`
    - *breuiter* : head *Athenis*, `orphan`
    - *l'obl passe avant l'advmod*
- `ell-01d` *in urbe cenauit, in uilla cum amicis*
    - *uilla* : head *cenauit*, `conj`
    - *amicis* : head *uilla*, `orphan`
    - *à rang égal, le reste le plus à gauche est promu*
- `sv-02b` *Marcus uenit, Petrus Romam*
    - *Petrus* : head *uenit*, `conj`
    - *verbe plein écrit dans le membre voisin : le reste promu est conj du premier verbe*
- `or-01e` *tum Scipio: ueniam*
    - *tum* : head *Scipio*, `orphan`
    - *Scipio* : root
    - *verbe de parole absent : Scipio promu, le discours en parataxis (Cic. rep. 1.14 ; II, § 14.25, 19.67)*

#### ELL-2

[ELL-2](phaenomena/ellipsis.md#rule): The order of the members decides the structure, not where the verb is.

- `ell-02` *alii Romam, alii Athenas profecti sunt*
    - *alii* : root
    - *Romam* : head *alii*, `orphan`
    - *profecti* : head *alii*, `conj`
    - *le verbe n'est écrit que dans le second membre : le premier membre, sans verbe, est la tête*
- `ell-02b` *alii Romam profecti sunt, alii Athenas*
    - *profecti* : root
    - *alii* : head *profecti*, `conj`
    - *Athenas* : head *alii*, `orphan`
    - *verbe dans le premier membre seulement : ordre ordinaire, le second membre est conj*

#### ELL-3

[ELL-3](phaenomena/ellipsis.md#rule): ELL-1 also applies outside coordination: in answers, in isolated sentences, and in clauses of manner (*sicut…*, *ut…*).

- `ell-03` *fecit sicut pater*
    - *pater* : head *fecit*, `advcl:cmp`
    - *subordonnée de manière sans verbe : ELL-1 hors coordination*
- `ell-03b` *Romam*
    - *Romam* : root, `PROPN`
    - *réponse sans verbe : le reste est la racine*

#### ELL-4

[ELL-4](phaenomena/ellipsis.md#rule): If the missing verb is *sum*, the verbless-clause rule applies ([SV-1](phaenomena/sine-verbo.md#rule)), not ELL-1.

- `ell-04` *Caesar consul erat, Pompeius praetor*
    - *Pompeius* : head *praetor*, `nsubj`
    - *praetor* : head *consul*, `conj`
    - *sum absent dans le second membre : proposition sans verbe, pas d'orphan*
- `ell-04b` *Caesar consul, Pompeius praetor*
    - *consul* : root
    - *praetor* : head *consul*, `conj`
    - *sum absent dans les deux membres : proposition sans verbe, le second prédicat conj du premier*

#### ELL-5

[ELL-5](phaenomena/ellipsis.md#rule): Genitive of a god's name without a head noun (*ad Dianae*, *a Vestae*, "to the temple of") or of an owner (*in Quintiliorum*, "on the estate of"): *aedem* is not restored ([GEN-7](phaenomena/principia.md#rule)).

- `ell-05` *ad Dianae uenit*
    - *Dianae* : head *uenit*, `obl:lmod`, features `Case=Gen`
    - *génitif d'un nom de divinité sans aedem : tête du groupe, obl:lmod (Pinkster I, § 11.20)*

### Governed ablative, genitive and dative

[Governed ablative, genitive and dative](phaenomena/obliqui.md#rule)

#### OBQ-1

[OBQ-1](phaenomena/obliqui.md#rule): Only the accusative object is `obj`.

- `obq-01a` *gladio utitur*
    - *gladio* : head *utitur*, `obl:arg`
    - *ablatif exigé : obl:arg*
- `obq-01b` *hostibus parcit*
    - *hostibus* : head *parcit*, `obl:arg`
    - *datif exigé : obl:arg*
- `obq-01c` *iniuriarum obliuiscitur*
    - *iniuriarum* : head *obliuiscitur*, `obl:arg`
    - *génitif exigé : obl:arg*
- `obq-01d` *exercitui praeest*
    - *exercitui* : head *praeest*, `obl:arg`
    - *composé de sum + datif : obl:arg*
- `obq-01e` *librum legit*
    - *librum* : head *legit*, `obj`
    - *seul l'objet à l'accusatif est obj*
- `sup-02` *legatos mittunt auxilium rogatum*
    - *legatos* : head *mittunt*, `obj`
    - *les compléments du supin dépendent de lui*
- `gen-05c` *hasta utitur*
    - *hasta* : head *utitur*, `obl:arg`
    - *utor régit l'ablatif : argument obl:arg*
- `obq-01w` *nauem mercibus onerat*
    - *mercibus* : head *onerat*, `obl:arg`
    - *troisième argument à l'ablatif (Pl. Men. 25 ; I, § 4.53-4.54)*
- `obq-01x` *furti seruum accusat*
    - *furti* : head *accusat*, `obl:arg`
    - *chef d'accusation au génitif (I, § 4.63)*

#### OBQ-2

[OBQ-2](phaenomena/obliqui.md#rule): The dative recipient of three-place verbs (*do*, *dico*, *mitto*, *promitto*, *ostendo*, *affero*) is `obl:arg`.

- `obq-02` *patri librum dat*
    - *patri* : head *dat*, `obl:arg`
    - *datif du destinataire : obl:arg, jamais iobj*
- `ord-02` *magnum nobis attulit dolorem*
    - *nobis* : head *attulit*, `obl:arg`
    - *hyperbate : le mot dépend de sa tête grammaticale, arbre non projectif*
- `obq-02b` *litteras amico misit*
    - *amico* : head *misit*, `obl:arg`
    - *datif du destinataire de mitto : obl:arg, jamais iobj*
- `ger-06c` *res publica mihi traditur sustinenda*
    - *mihi* : head *traditur*, `obl:arg`
    - *au passif, l'adjectif verbal prédicatif s'accorde avec le sujet (Cic. Mur. 3 ; II, § 21.9)*

#### OBQ-3

[OBQ-3](phaenomena/obliqui.md#rule): A free dative (interest, ethical, judgement) is `obl`.

- `cop-01j` *est mihi liber*
    - *mihi* : root
    - *datif de possession : le datif est le prédicat, le possédé le sujet*
- `obq-03` *non scholae sed uitae discimus*
    - *scholae* : head *discimus*, `obl`
    - *datif d'intérêt : obl ; négation locale sur le constituant*
- `obq-03b` *mihi domus Romae est*
    - *mihi* : head *Romae*, `obl`
    - *datif de possession avec un lieu : le lieu est prédicat, le datif obl*
- `voc-04c` *ecce tibi Sebosus*
    - *tibi* : head *Sebosus*, `obl`
    - *ecce tibi + nominatif : le nom racine, tibi datif éthique obl (Cic. Att. 2.15.3 ; II, § 22.51)*
- `cop-05a` *nomen mihi Phronesium est*
    - *mihi* : head *Phronesium*, `obl`
    - *le nom donné est le prédicat, même accordé avec la personne au datif*

#### OBQ-4

[OBQ-4](phaenomena/obliqui.md#rule): The complement that a two-place adjective requires is also `obl:arg`: *dignus*, *plenus*, *cupidus*, *similis*, *carus*, *aptus*, *memor*, *peritus*.

- `cop-01n` *frater mihi carus est*
    - *mihi* : head *carus*, `obl:arg`
    - *datif exigé par l'adjectif : l'adjectif est le prédicat, le datif obl:arg*
- `obq-04a` *dignus laude est*
    - *laude* : head *dignus*, `obl:arg`
    - *complément exigé par un adjectif : obl:arg*
- `obq-04b` *plena timoris erat*
    - *timoris* : head *plena*, `obl:arg`
- `obq-04c` *filius similis patri est*
    - *patri* : head *similis*, `obl:arg`
- `obq-04d` *satis pecuniae habet*
    - *pecuniae* : head *satis*, `nmod`
    - *génitif de quantité : nmod du mot de quantité*

#### OBQ-5

[OBQ-5](phaenomena/obliqui.md#rule): The price or value is `obl:arg` of verbs meaning to cost, to be worth or to value (*magni aestimo*, *magno constat*, *minimo ualet*): the verb requires it.

- `obq-05a` *magni aestimo*
    - *magni* : head *aestimo*, `obl:arg`
    - *valeur avec un verbe d'estimation : obl:arg*
- `obq-05b` *uendo decem denariis*
    - *denariis* : head *uendo*, `obl`
    - *prix avec un verbe de vente : satellite, obl (Pinkster I, § 10.56)*
- `lv-07` *fundus uenit magno*
    - *magno* : head *uenit*, `obl`
    - *venit « il est vendu » ⇒ veneo*

#### OBQ-6

[OBQ-6](phaenomena/obliqui.md#rule): A prepositional phrase required by the verb is `obl:arg`, by the same test as OBQ-1.

- `obq-06a` *multum ab hac consuetudine differunt*
    - *consuetudine* : head *differunt*, `obl:arg`
    - *ab des verbes de différence : argument prépositionnel, obl:arg (Pinkster I, § 4.39) ; multum adverbe (§ 10.63)*
- `obq-06b` *sua cum sociis communicant*
    - *sociis* : head *communicant*, `obl:arg`
    - *cum associatif d'un verbe à trois places : obl:arg (Pinkster I, § 4.69)*
- `da-01c` *nummos ab eo poscit*
    - *eo* : head *poscit*, `obl:arg`
    - *la personne au tour prépositionnel : la chose est obj (I, § 4.72)*

#### OBQ-7

[OBQ-7](phaenomena/obliqui.md#rule): The accusative of an intransitive verb used transitively is `obj`.

- `obq-07` *beatam uitam uiuit*
    - *uitam* : head *uiuit*, `obj`
    - *objet interne d'un verbe intransitif : obj (Pinkster I, § 4.10, § 4.21)*

#### OBQ-8

[OBQ-8](phaenomena/obliqui.md#rule): Verbs of emotion.

- `obq-08a` *gaudent uictoria*
    - *uictoria* : head *gaudent*, `obl`
    - *cause d'une émotion : circonstant*

#### OBQ-9

[OBQ-9](phaenomena/obliqui.md#rule): Verbs with two constructions: *caueo*, *consulo*, *conuenio*, *cupio*, *maneo*, *metuo*, *prospicio*, *prouideo*, *tempero*, *timeo*, *uereor*, *uolo* (*bene*).

- `obq-09a` *consulo tibi non te consulo*
    - *tibi* : head *consulo*, `obl:arg`
    - *te* : head *consulo*, `obj`
    - *datif et accusatif du même verbe*

#### OBQ-10

[OBQ-10](phaenomena/obliqui.md#rule): Dative and ablative together.

- `obq-10a` *Ciceroni interdixit aqua et igni*
    - *Ciceroni* : head *interdixit*, `obl:arg`
    - *aqua* : head *interdixit*, `obl:arg`
    - *interdico : datif et ablatif exigés*
- `obq-10b` *quid me fiet*
    - *me* : head *fiet*, `obl`
    - *quid me fiet : ablatif circonstant*

### Participles

[Participles](phaenomena/participium.md#rule)

#### PTC-1

[PTC-1](phaenomena/participium.md#rule): An attributive participle restricts or characterizes its noun independently of the time of the main action (*possidens paelex*, *res gestae*, *tela fabricata*).

- `ptc-01` *res gestae memorabiles sunt*
    - *gestae* : head *res*, `acl`
    - *participe épithète : acl du nom, jamais amod ; VERB sous le lemme du verbe*
- `ptc-05` *uir doctus*
    - *doctus* : head *uir*, `amod`, `ADJ`
    - *participe lexicalisé à article d'adjectif, employé dans ce sens : ADJ sous son propre lemme*
- `ptc-01b` *mulier flens abiit*
    - *flens* : head *mulier*, `acl`, `VERB`
    - *participe présent épithète : acl, jamais amod*
- `ld-04d` *signa ostenduntur rerum futurarum*
    - *futurarum* : `acl`
    - *res futurae : participe futur de sum en emploi attributif (Cic. nat. deor. 2.12 ; I, § 7.80, 11.43)*

#### PTC-2

[PTC-2](phaenomena/participium.md#rule): A predicative (appositive) participle states the condition or action of its referent during the action of the main verb (*terribilem picea tectus caligine uultum*, *comminatus eiecit*, *quae hinc modo flens abiit*).

- `ptc-02a` *Marcus flens abiit*
    - *flens* : head *abiit*, `advcl:pred`
    - *participe prédicatif accordé au sujet exprimé : advcl:pred du verbe, non acl du nom*
- `ptc-02b` *comminatus eiecit*
    - *comminatus* : head *eiecit*, `advcl:pred`
    - *participe prédicatif sans nom exprimé*
- `ptc-02c` *hostem fugientem cepit*
    - *fugientem* : head *cepit*, `advcl:pred`
    - *participe prédicatif accordé à l'objet, en hyperbate*

#### PTC-3

[PTC-3](phaenomena/participium.md#rule): A dominant participle carries the main content of the group and cannot be removed without changing what is said (*ab urbe condita*, *post Christum natum*, *occisus dictator*).

- `ptc-03a` *de urbe capta narrat*
    - *urbe* : head *capta*, `nsubj:pass`
    - *capta* : head *narrat*, `advcl`
    - *participe dominant sous préposition : tête d'une proposition advcl, nom nsubj:pass, préposition mark*
- `ptc-03b` *occisus dictator pulcherrimum uidebatur facinus*
    - *occisus* : head *uidebatur*, `csubj`
    - *dictator* : head *occisus*, `nsubj:pass`
    - *participe dominant en fonction de sujet : csubj*
- `ptc-03c` *post Christum natum scripsit*
    - *Christum* : head *natum*, `nsubj`
    - *natum* : head *scripsit*, `advcl`
    - *participe dominant déponent : le nom est nsubj, non nsubj:pass*
- `gen-11a` *ab urbe condita multi anni fluxerunt*
    - *urbe* : head *condita*, `nsubj:pass`
    - *condita* : head *fluxerunt*, `advcl`
    - *participe dominant : proposition, donc advcl et mark*

#### PTC-4

[PTC-4](phaenomena/participium.md#rule): A substantivized participle takes the relation of its function (`obj`, `nsubj`…).

- `ptc-04` *currentes fessi sunt*
    - *currentes* : head *fessi*, `nsubj`
    - *participe substantivé : relation de sa fonction, VERB sous le lemme du verbe*
- `voc-05` *uae uictis*
    - *uictis* : head *uae*, `obl`
    - *uae + datif : l'interjection racine, le datif obl*

#### PTC-5

[PTC-5](phaenomena/participium.md#rule): Participles are `VERB`, with the verb's lemma.

- `ptc-01` *res gestae memorabiles sunt*
    - *gestae* : `VERB`, lemma *gero*
    - *participe épithète : acl du nom, jamais amod ; VERB sous le lemme du verbe*
- `ptc-05` *uir doctus*
    - *doctus* : `ADJ`, lemma *doctus*
    - *participe lexicalisé à article d'adjectif, employé dans ce sens : ADJ sous son propre lemme*
- `ld-04f` *amans patriae est*
    - *amans* : `ADJ`
    - *participe présent et génitif que le verbe n'admet pas (test 5) : ADJ*

#### PTC-6

[PTC-6](phaenomena/participium.md#rule): A dominant noun or adjective under a preposition, without a participle (*ante me censorem* "before I was censor", *post liberam ciuitatem* "after the freeing of the state") has the same analysis as PTC-3.

- `ptc-06a` *anno ante me censorem decessit*
    - *ante* : head *censorem*, `mark`
    - *me* : head *censorem*, `nsubj`
    - *censorem* : head *decessit*, `advcl`
    - *ante me censorem : prédicat nominal dominant sous préposition, proposition advcl*
- `ptc-06b` *augebat metum gnarus seditionis hostis*
    - *gnarus* : head *augebat*, `csubj`
    - *hostis* : head *gnarus*, `nsubj`
    - *prédicat nominal dominant sujet (Tac. Ann. 1.36.2 ; II, § 15.144) : csubj*

#### PTC-7

[PTC-7](phaenomena/participium.md#rule): Accusative and participle after a verb of perception or representation (*tibicinam cantantem audio*, *uidi eum uenientem*, *Homerus Laertam facit colentem agrum*): the accusative is `obj` of the verb and the participle `advcl:pred` of the verb, like any predicative participle (PTC-2).

- `ptc-07a` *tibicinam cantantem audio*
    - *tibicinam* : head *audio*, `obj`
    - *cantantem* : head *audio*, `advcl:pred`
    - *accusatif et participe après un verbe de perception*

### Relative clauses

[Relative clauses](phaenomena/relativa.md#rule)

#### REL-1

[REL-1](phaenomena/relativa.md#rule): A relative clause with an antecedent depends on it as `acl:relcl`.

- `rel-01a` *liber quem legi bonus est*
    - *legi* : head *liber*, `acl:relcl`
    - *relative à antécédent : acl:relcl ; le relatif garde sa fonction*
- `rel-01b` *is qui uenit amicus est*
    - *uenit* : head *is*, `acl:relcl`
    - *démonstratif corrélatif antécédent*
- `rel-03` *diem dicit, qua die conueniant*
    - *conueniant* : head *diem*, `acl:relcl`
    - *relatif déterminant : DET det sous le lemme qui*

#### REL-2

[REL-2](phaenomena/relativa.md#rule): A relative clause without an antecedent (an "autonomous" relative) takes the relation of its function in the sentence, with the subtype `:relcl`:

- `cop-02b` *sunt qui dicant*
    - *dicant* : head *sunt*, `csubj:relcl`
    - *sunt qui dicant : sum existentiel, relative sans antécédent sujet*
- `rel-02a` *qui bene amat bene castigat*
    - *amat* : head *castigat*, `csubj:relcl`
    - *relative autonome sujet : csubj:relcl*
- `rel-02b` *quae mente agitaui audistis*
    - *agitaui* : head *audistis*, `ccomp:relcl`
    - *relative autonome objet : ccomp:relcl*
- `rel-02c` *ibo quo uoles*
    - *uoles* : head *ibo*, `advcl:relcl`
    - *relative autonome circonstancielle, adverbe relatif de lieu : advcl:relcl*
- `rel-02d` *fio quod es*
    - *quod* : head *fio*, `xcomp:relcl`
    - *relative autonome attribut d'un verbe copulatif autre que sum : xcomp:relcl*
- `rel-02e` *hoc est quod uolo*
    - *uolo* : root
    - *relative autonome attribut de sum : son prédicat est la tête, le sujet de sum nsubj:outer, sum cop:outer*
- `rel-05b` *audio quae dicis*
    - *dicis* : head *audio*, `ccomp:relcl`
    - *relative autonome objet à l'indicatif : ccomp:relcl*
- `cn-03` *dignus est qui imperet*
    - *imperet* : head *dignus*, `ccomp:relcl`
    - *relative sans antécédent complément d'un adjectif : ccomp:relcl*
- `rel-02f` *legatos misit qui pacem peterent*
    - *peterent* : head *misit*, `advcl:relcl`
    - *relative finale : advcl:relcl du verbe, même avec un nom exprimé (II, § 18.16)*
- `rel-02g` *argentum resolui cui debeo*
    - *debeo* : head *resolui*, `ccomp:relcl`
    - *relative autonome, argument au datif : ccomp:relcl (Pl. Men. 929 : resolui argentum quoi debeo)*
- `rel-02h` *quod non spero, deseror*
    - *spero* : head *deseror*, `advcl:relcl`
    - *relative qui commente toute la proposition : advcl:relcl de son prédicat (II, § 18.27)*
- `cir-13f` *quod sciam, abiit*
    - *sciam* : head *abiit*, `advcl:relcl`
    - *quod sciam : relative autonome*

#### REL-3

[REL-3](phaenomena/relativa.md#rule): The relative pronoun, determiner or adverb keeps its function inside the relative clause (*quae* `obj` of *agitaui*).

- `cop-02b` *sunt qui dicant*
    - *qui* : head *dicant*, `nsubj`, `PRON`
    - *sunt qui dicant : sum existentiel, relative sans antécédent sujet*
- `rel-01a` *liber quem legi bonus est*
    - *quem* : head *legi*, `obj`, `PRON`, lemma *qui*
    - *relative à antécédent : acl:relcl ; le relatif garde sa fonction*
- `rel-01b` *is qui uenit amicus est*
    - *qui* : head *uenit*, `nsubj`
    - *démonstratif corrélatif antécédent*
- `rel-02b` *quae mente agitaui audistis*
    - *quae* : head *agitaui*, `obj`, `PRON`
    - *relative autonome objet : ccomp:relcl*
- `rel-02e` *hoc est quod uolo*
    - *quod* : head *uolo*, `obj`
    - *relative autonome attribut de sum : son prédicat est la tête, le sujet de sum nsubj:outer, sum cop:outer*
- `rel-03` *diem dicit, qua die conueniant*
    - *qua* : head *die*, `det`, `DET`
    - *relatif déterminant : DET det sous le lemme qui*
- `rel-04` *quem cum uidisset, fugit*
    - *quem* : head *uidisset*, `obj`
    - *relatif de liaison en tête de phrase : sa proposition est la racine, il garde sa fonction*
- `rel-02f` *legatos misit qui pacem peterent*
    - *qui* : head *peterent*, `nsubj`
    - *relative finale : advcl:relcl du verbe, même avec un nom exprimé (II, § 18.16)*
- `rel-02g` *argentum resolui cui debeo*
    - *cui* : head *debeo*, `obl:arg`
    - *relative autonome, argument au datif : ccomp:relcl (Pl. Men. 929 : resolui argentum quoi debeo)*
- `rel-02h` *quod non spero, deseror*
    - *quod* : head *spero*, `obj`
    - *relative qui commente toute la proposition : advcl:relcl de son prédicat (II, § 18.27)*

#### REL-4

[REL-4](phaenomena/relativa.md#rule): A connective relative starts a sentence of the edition (*Quae cum ita sint…*, *Quibus rebus cognitis…*).

- `abs-05` *quibus rebus cognitis Caesar profectus est*
    - *profectus* : root
    - *relatif de liaison dans un ablatif absolu : nsubj:pass, la proposition est racine*
- `rel-04` *quem cum uidisset, fugit*
    - *quem* : head *uidisset*, `obj`
    - *fugit* : root
    - *relatif de liaison en tête de phrase : sa proposition est la racine, il garde sa fonction*
- `rel-04b` *Caesar uenit; quem uidi.*
    - *quem* : head *uidi*, `obj`
    - *uidi* : head *uenit*, `conj`
    - *relatif de liaison après un point-virgule : la phrase continue, conj (qui = et is ; II, § 18.28)*

#### REL-5

[REL-5](phaenomena/relativa.md#rule): An indirect question (*nescio quid dicas*) is `ccomp` of the verb that governs it, `csubj` if it is the subject, and `csubj:pass` after a passive verb ([INT-5](phaenomena/interrogatio.md#rule)).

- `da-05a` *rogo te quid facias*
    - *facias* : head *rogo*, `ccomp`
    - *la chose est une interrogative indirecte : ccomp, la personne reste obj*
- `rel-05` *nescio quid dicas*
    - *dicas* : head *nescio*, `ccomp`
    - *interrogative indirecte : ccomp, pas de :relcl*
- `rel-05c` *quaestionem habeo utrum ueniat*
    - *ueniat* : head *quaestionem*, `acl`
    - *interrogative indirecte complément d'un nom : acl*
- `int-05d` *scio ubi sit*
    - *sit* : head *scio*, `ccomp`
    - *l'adverbe interrogatif garde sa fonction : pas de mark*

#### REL-6

[REL-6](phaenomena/relativa.md#rule): Interlaced relative clause: the relative pronoun belongs to a clause subordinate to the relative clause (*quem qui audiunt mirantur*, *quae ne fieri possent perfecerat*, *quem scio uenisse*).

- `rel-06a` *Orpheus quem qui audiunt mirantur*
    - *quem* : head *audiunt*, `obj`
    - *mirantur* : head *Orpheus*, `acl:relcl`
    - *relative entrelacée : quem dans la proposition la plus basse*

#### REL-7

[REL-7](phaenomena/relativa.md#rule): Attraction.

- `rel-07a` *urbem quam statuo uestra est*
    - *urbem* : head *uestra*, `nsubj`
    - *antécédent attiré au cas du relatif*

#### REL-8

[REL-8](phaenomena/relativa.md#rule): *quae tua prudentia est*, *qua es prudentia* "such is your wisdom": an autonomous relative clause commenting on the utterance, `advcl:relcl` of the main predicate (REL-2).

- `rel-08a` *quae tua prudentia est tacebis*
    - *quae* : head *tacebis*, `advcl:relcl`
    - *prudentia* : head *quae*, `nsubj`
    - *quae tua prudentia est : relative de commentaire*

#### REL-9

[REL-9](phaenomena/relativa.md#rule): A noun or adjective inside the relative clause.

- `rel-09a` *uasa quae pulcherrima uiderat*
    - *pulcherrima* : head *uiderat*, `advcl:pred`
    - *superlatif placé dans la relative*

#### REL-10

[REL-10](phaenomena/relativa.md#rule): Relative pronoun not repeated, or resumed.

- `rel-10a` *milites quos adduxerat neque adfuerant*
    - *adfuerant* : head *adduxerat*, `conj`
    - *relatif non répété : rien n'est restitué*

#### REL-11

[REL-11](phaenomena/relativa.md#rule): *quisquis*, *quicumque*, *utercumque*, *ubicumque*, *quoquo* introduce relative clauses like any other.

- `rel-11a` *quidquid id est, Danaos timeo*
    - *quidquid* : head *timeo*, `advcl:relcl`
    - *quisquis concessif*

#### REL-12

[REL-12](phaenomena/relativa.md#rule): Relative adverbs of time, cause and person.

- `rel-12a` *fuit tempus cum homines uagabantur*
    - *cum* : head *uagabantur*, `advmod:tmod`, `ADV`
    - *uagabantur* : head *tempus*, `acl:relcl`
    - *tempus cum : adverbe relatif*

#### REL-13

[REL-13](phaenomena/relativa.md#rule): Other slots of the autonomous relative clause.

- `rel-13a` *o qui regis terras, audi*
    - *regis* : head *audi*, `vocative`
    - *relative autonome employée pour appeler*
- `rel-13e` *praeter quos nominaui nemo uenit*
    - *praeter* : head *nominaui*, `mark`
    - *nominaui* : head *uenit*, `advcl:relcl`
    - *relative autonome sous préposition : advcl:relcl, préposition mark*

#### REL-14

[REL-14](phaenomena/relativa.md#rule): Several relative clauses.

- `rel-14a` *leges quibus parent, quas obseruant*
    - *obseruant* : head *parent*, `conj`
    - *relatives coordonnées sans conjonction*
- `rel-14b` *qui fruges inuenerunt, a quibus exculti sumus*
    - *exculti* : head *inuenerunt*, `acl:relcl`
    - *relative qui complète une relative autonome*

### Completive *ut* and *ne* clauses

[Completive *ut* and *ne* clauses](phaenomena/ut-completiva.md#rule)

#### UT-1

[UT-1](phaenomena/ut-completiva.md#rule): A clause in *ut*, *ne*, *ut non* or *quominus* with the subjunctive is `ccomp` of the verb whose argument it is, or `csubj` if it is the subject, and `csubj:pass` if it is the subject of a passive verb (*imperatum est ut*, *persuasum est ut*).

- `da-05b` *rogo te ut uenias*
    - *ut* : head *uenias*, `mark`, `SCONJ`
    - *uenias* : head *rogo*, `ccomp`
- `ut-01a` *timeo ne ueniat*
    - *ne* : head *ueniat*, `mark`, `SCONJ`
    - *ueniat* : head *timeo*, `ccomp`
    - *crainte : ne SCONJ mark, la proposition ccomp*
- `ut-01b` *accidit ut Caesar abesset*
    - *abesset* : head *accidit*, `csubj`
    - *impersonnel d'événement : csubj*
- `ut-01c` *imperatum est ut manerent*
    - *manerent* : head *imperatum*, `csubj:pass`
    - *sujet d'un verbe passif : csubj:pass*
- `ut-01d` *impedio quominus abeat*
    - *quominus* : head *abeat*, `mark`, `SCONJ`
    - *abeat* : head *impedio*, `ccomp`
    - *empêchement avec quominus : ccomp*
- `ut-01e` *efficiam ut intellegas*
    - *intellegas* : head *efficiam*, `ccomp`
    - *réalisation : facio ut, ccomp*
- `ut-01f` *efficit ut non timeam*
    - *timeam* : head *efficit*, `ccomp`
    - *ut non : ccomp, non nie le verbe de la complétive*
- `qq-03c` *id ago ut ueniat*
    - *ueniat* : head *id*, `acl`
    - *id… ut : la proposition en ut développe id, acl de id*

#### UT-2

[UT-2](phaenomena/ut-completiva.md#rule): An adverbial purpose or result clause is `advcl`.

- `ut-02a` *uenit ut uideret*
    - *uideret* : head *uenit*, `advcl`
    - *finale circonstancielle : advcl*
- `ut-02b` *tanta uis fuit ut muri omnes caderent*
    - *caderent* : head *fuit*, `advcl`
    - *consécutive annoncée par un corrélatif : advcl du prédicat principal*

#### UT-3

[UT-3](phaenomena/ut-completiva.md#rule): An *ut* clause that complements a noun (*spes ut…*, *consilium ne…*) is `acl`.

- `ut-03` *spem habebat ut hostes cederent*
    - *cederent* : head *spem*, `acl`
    - *proposition en ut complément d'un nom : acl*
- `ut-03b` *timor ne ueniret omnes tenebat*
    - *ueniret* : head *timor*, `acl`
    - *proposition en ne complément d'un nom : acl*

#### UT-4

[UT-4](phaenomena/ut-completiva.md#rule): *fore ut* and *futurum esse ut* + subjunctive, standing in for the future infinitive: *fore* or *futurum* (lemma *sum*, `AUX`) is the head, like existential *sum* ([COP-2](phaenomena/copula.md#rule)), and the *ut* clause is its `csubj` ([IMP-1](phaenomena/impersonalia.md#rule)).

- `ut-04a` *spero fore ut uincas*
    - *fore* : head *spero*, `ccomp`, `AUX`
    - *uincas* : head *fore*, `csubj`
    - *fore ut : fore tête et ccomp, la proposition en ut csubj (Pinkster I, § 7.73)*
- `ut-04b` *puto futurum esse ut uincas*
    - *futurum* : head *puto*, `ccomp`, `AUX`
    - *esse* : head *futurum*, `aux`
    - *futurum esse ut : futurum tête, esse aux*

#### UT-5

[UT-5](phaenomena/ut-completiva.md#rule): Subjunctive without a subordinator after a verb of asking or wanting (*te oro adiutor sis*, *rogauit uenires*, *sine ueniat*): the clause is `ccomp` of the verb, as with *ut* ([MOD-3](phaenomena/modus.md#rule)), and `csubj` if the verb is impersonal ([IMP-1](phaenomena/impersonalia.md#rule)).

- `ut-05a` *te oro adiutor sis*
    - *oro* : root
    - *adiutor* : head *oro*, `ccomp`
    - *subjonctif sans ut après oro, avec son propre complément*

#### UT-6

[UT-6](phaenomena/ut-completiva.md#rule): *tantum abest ut… ut…* (*tantum abest ut nostra miremur, ut…*): the first *ut* clause is the subject, `csubj` of *abest*; the second is a result clause, `advcl` of *abest* ([COR-8](phaenomena/correlatiuae.md#rule)).

- `ut-06a` *tantum abest ut nostra miremur ut nobis non satisfaciat Demosthenes*
    - *tantum* : head *abest*, `advmod`
    - *miremur* : head *abest*, `csubj`
    - *satisfaciat* : head *abest*, `advcl`
    - *tantum abest ut… ut*

### Predicative adjectives

[Predicative adjectives](phaenomena/praedicatiuum.md#rule)

#### PRD-1

[PRD-1](phaenomena/praedicatiuum.md#rule): An adjective, noun or quantifier used as a (free) secondary predicate states the condition of its referent during the action of the main verb.

- `prd-01a` *laetus uenit*
    - *laetus* : head *uenit*, `advcl:pred`
    - *adjectif prédicat secondaire : advcl:pred du verbe*
- `prd-01b` *puer Romam uenit*
    - *puer* : head *uenit*, `advcl:pred`
    - *nom borné au temps de l'action (« quand il était enfant ») : advcl:pred*
- `prd-01c` *abeunt securi domum*
    - *securi* : head *abeunt*, `advcl:pred`
    - *plusieurs prédicats secondaires accordés au sujet non exprimé*
- `nom-05b` *nos consules perferemus*
    - *consules* : head *perferemus*, `advcl:pred`
    - *nom borné au temps de l'action (« en tant que consuls ») : advcl:pred*

#### PRD-2

[PRD-2](phaenomena/praedicatiuum.md#rule): The complement of a copular verb other than *sum* (*fio*, *uideor*, *maneo*, *euado*, *exsisto*, *appareo*, *nascor*, *appellor*, *dicor*, *clueo*, *audio* "be reputed") is obligatory.

- `cop-04a` *consul fit*
    - *consul* : head *fit*, `xcomp`
    - *fio n'est pas copule : verbe plein, attribut xcomp*
- `cop-04b` *Marcus uidetur sapiens*
    - *sapiens* : head *uidetur*, `xcomp`
    - *uideor : verbe plein, attribut xcomp*
- `cop-04c` *animus manet tranquillus*
    - *tranquillus* : head *manet*, `xcomp`
- `cop-04d` *Romulus appellatur rex*
    - *rex* : head *appellatur*, `xcomp`
    - *appellor : verbe plein, attribut xcomp*
- `prd-02` *poeta nascitur*
    - *poeta* : head *nascitur*, `xcomp`
    - *attribut obligatoire d'un verbe copulatif autre que sum : xcomp*
- `prd-02e` *gallus coctus fiat*
    - *coctus* : head *fiat*, `xcomp`
    - *fio + participe parfait : xcomp, fio reste la tête*

#### PRD-3

[PRD-3](phaenomena/praedicatiuum.md#rule): The object complement is `xcomp` ([OC-1](phaenomena/complementum-obiecti.md#rule)).

- `oc-01a` *te felicem puto*
    - *felicem* : head *puto*, `xcomp`
- `prd-03b` *eum sapientem iudico*
    - *sapientem* : head *iudico*, `xcomp`
    - *attribut de l'objet avec un verbe de jugement : xcomp*

#### PRD-4

[PRD-4](phaenomena/praedicatiuum.md#rule): Secondary predicate in another case.

- `prd-04a` *legionem Caesari auxilio misit*
    - *auxilio* : head *misit*, `advcl:pred`
    - *datif prédicatif facultatif*

#### PRD-5

[PRD-5](phaenomena/praedicatiuum.md#rule): *idem* and *ipse* referring to a subject or object already expressed and separated from it (*Caesar haec idem fecit* "also did this"): *idem* "at the same time, also" and *ipse* "in person" are `advcl:pred` of the verb, whatever their case.

- `prd-05a` *Caesar haec idem fecit*
    - *idem* : head *fecit*, `advcl:pred`
    - *idem séparé de son référent*

#### PRD-6

[PRD-6](phaenomena/praedicatiuum.md#rule): Secondary predicate in the ablative or under a preposition.

- `co-02a` *pugnant magnoque animo uincunt*
    - *animo* : head *uincunt*, `advcl:pred`
    - *-que dépend de la tête du conjoint qu'il introduit, non de son hôte*
- `prd-06a` *infesto animo uenerunt*
    - *infesto* : head *animo*, `amod`
    - *animo* : head *uenerunt*, `advcl:pred`
    - *état d'esprit à l'ablatif (Cic. Ver. 2.149 ; II, § 21.12)*
- `prd-06b` *stetit cum telo*
    - *telo* : head *stetit*, `advcl:pred`
    - *arme sous cum (Cic. Catil. 1.15 ; II, § 21.13)*
- `prd-06c` *demisso capite discesserat*
    - *demisso* : head *capite*, `acl`
    - *capite* : head *discesserat*, `advcl:pred`
    - *partie du corps et participe : ni ablatif absolu, ni obl (Cic. Clu. 58)*
- `prd-06d` *magna cura scribit*
    - *cura* : head *scribit*, `obl`
    - *nom de qualité ou d'action : manière, obl (I, § 10.44)*

### Adjectives and participles used as nouns

[Adjectives and participles used as nouns](phaenomena/substantiuum.md#rule)

#### SUB-1

[SUB-1](phaenomena/substantiuum.md#rule): An adjective or participle used as a noun is `NOUN`, under the noun's lemma, if the Vocabularium has a noun entry for that sense ([LS-6](lemmatisatio/substantiua.md)).

- `cop-02a` *fuit olim senex*
    - *senex* : `NOUN`
    - *sum existentiel : tête, toujours AUX ; un circonstant de temps n'est pas un prédicat*
- `rel-01b` *is qui uenit amicus est*
    - *amicus* : `NOUN`, lemma *amicus*
    - *démonstratif corrélatif antécédent*
- `sub-01a` *malum uitat*
    - *malum* : `NOUN`, lemma *malum*
    - *adjectif substantivé à article de nom : NOUN sous le lemme du nom*
- `sub-01b` *amicus uenit*
    - *amicus* : `NOUN`, lemma *amicus*

#### SUB-2

[SUB-2](phaenomena/substantiuum.md#rule): Otherwise it keeps the category (`ADJ`, `VERB` or `DET`) and the lemma of the adjective or verb.

- `ptc-04` *currentes fessi sunt*
    - *currentes* : head *fessi*, `nsubj`, `VERB`, lemma *curro*
    - *participe substantivé : relation de sa fonction, VERB sous le lemme du verbe*
- `sub-02` *fortes fortuna adiuuat*
    - *fortes* : head *adiuuat*, `obj`, `ADJ`, lemma *fortis*
    - *adjectif substantivé sans article de nom : garde ADJ et son lemme*

#### SUB-3

[SUB-3](phaenomena/substantiuum.md#rule): Substantival plurals of the quantifiers of [DET-1](phaenomena/determinans.md#rule) are `DET`, under the lemma of the singular, even when Lewis & Short or the Vocabularium gives them a noun entry (an exception to SUB-1 and to [LS-3](lemmatisatio/substantiua.md)): *omnes*, *omnia* ⇒ *omnis*; *cuncti*, *cuncta* ⇒ *cunctus*; *multi*, *multa* ⇒ *multus*; *pauci*, *pauca* ⇒ *paucus*; *ceteri*, *cetera* ⇒ *ceterus*; *reliqui* ⇒ *reliquus*; *plerique* ⇒ *plerusque*; *nonnulli* ⇒ *nonnullus*; *complures* and *aliquot*, which have no singular, keep their form.

- `sub-03a` *omnia uidit*
    - *omnia* : `DET`, lemma *omnis*
    - *pluriel pronominal : DET sous omnis, jamais NOUN*
- `sub-03b` *multa scripsit*
    - *multa* : `DET`, lemma *multus*
- `sub-03c` *ceteri fugerunt*
    - *ceteri* : `DET`, lemma *ceterus*
    - *ceteri : lemme ceterus*
- `sub-03d` *pauci restiterunt*
    - *pauci* : `DET`, lemma *paucus*
    - *pauci « le petit nombre » : DET sous paucus, malgré l'entrée de nom du Vocabularium*
- `sub-03e` *omnes uenerunt*
    - *omnes* : `DET`, lemma *omnis*
    - *omnes « tout le monde » : DET sous omnis, malgré l'entrée de nom du Vocabularium*
- `det-01m` *complures uenerunt*
    - *complures* : `DET`
    - *complures seul : DET, quantifiant (I, § 9.24), jamais NOUN*

#### SUB-4

[SUB-4](phaenomena/substantiuum.md#rule): An infinitive, adverb, prepositional phrase or quoted word used as a noun.

- `sub-04a` *illum cum armis aureis uideo*
    - *illum* : head *uideo*, `obj`
    - *armis* : head *illum*, `nmod`
    - *groupe prépositionnel qui complète un démonstratif au nom sous-entendu*

### Possessive genitive: *eius*, *illius*

[Possessive genitive: *eius*, *illius*](phaenomena/possessiuus.md#rule)

#### POS-1

[POS-1](phaenomena/possessiuus.md#rule): A genitive of *is*, *ille*, *hic*, *ipse* or *idem* that complements a noun and refers to the possessor, not to the thing itself, is `nmod`, even when its form matches the noun's (*patris eius* “of his father”): *pater eius*, *in synagoga eorum*, *patrimonium illius*.

- `pos-01` *pater eius uenit*
    - *eius* : head *pater*, `nmod`, `DET`
    - *génitif non accordé de is complément d'un nom : nmod, DET*
- `pos-01b` *patrimonium illius*
    - *illius* : head *patrimonium*, `nmod`, `DET`
    - *génitif de ille complément d'un nom : nmod, DET*
- `pos-03d` *nomen patris eius*
    - *eius* : head *patris*, `nmod`, `DET`
    - *même forme qu'un nom au génitif, mais désigne le possesseur (« de son père ») : nmod*
- `pos-03c` *causa eius patet*
    - *eius* : head *causa*, `nmod`, `DET`
    - *génitif non accordé : nmod*

#### POS-2

[POS-2](phaenomena/possessiuus.md#rule): An attributive possessive (*meus*, *tuus*, *suus*, *noster*, *uester*) is `DET` `det` of its noun.

- `pos-02` *pater meus uenit*
    - *meus* : head *pater*, `det`, `DET`, features `Poss=Yes`
- `pre-03a` *mea causa fecit*
    - *mea* : head *causa*, `det`
    - *mea causa : causa NOUN, le possessif det*

#### POS-3

[POS-3](phaenomena/possessiuus.md#rule): A genitive demonstrative that refers to the same thing as a genitive noun (*huius rei*, *eius belli* “of that war”) is `det`.

- `pos-03` *huius rei causa uenit*
    - *huius* : head *rei*, `det`
    - *démonstratif accordé au génitif avec un nom au génitif : det*
- `pos-03b` *eius belli causa patet*
    - *eius* : head *belli*, `det`, `DET`
    - *démonstratif au génitif qui désigne la chose même : det*
- `pos-03d` *nomen patris eius*
    - *eius* : head *patris*, `nmod`, `DET`
    - *même forme qu'un nom au génitif, mais désigne le possesseur (« de son père ») : nmod*
- `pos-03c` *causa eius patet*
    - *eius* : head *causa*, `nmod`, `DET`
    - *génitif non accordé : nmod*

#### POS-4

[POS-4](phaenomena/possessiuus.md#rule): A possessive standing alone (*suos*, *meis*: "his people", "my people") keeps its lemma (*suus*, *meus*) and its category (`DET`).

- `pos-04` *suos laudat*
    - *suos* : head *laudat*, `obj`, `DET`, lemma *suus*
    - *possessif employé seul : garde suus et DET, relation de sa fonction*
- `pos-04b` *meis placet*
    - *meis* : head *placet*, `obl:arg`, `DET`, lemma *meus*
    - *possessif employé seul « les miens » : lemme meus, DET, relation de sa fonction*
- `lp-03c` *nostri uenerunt*
    - *nostri* : lemma *noster*
    - *nostri nominatif pluriel de l'adjectif : noster*

#### POS-5

[POS-5](phaenomena/possessiuus.md#rule): Genitive in apposition to a possessive (*tuum, hominis simplicis, pectus*, *mea unius opera*, *nostra omnium patria*): the possessive is worth the genitive of the personal pronoun.

- `pos-05a` *tuum hominis simplicis pectus uidimus*
    - *hominis* : head *tuum*, `appos`
    - *génitif apposé au possessif*

### Agent complement

[Agent complement](phaenomena/agens.md#rule)

#### AG-1

[AG-1](phaenomena/agens.md#rule): An *a/ab* + ablative complement of a passive verb or of a gerundive (*a te faciendum*) is `obl:agent` if it names the entity that would be the subject of the active verb (*a me factum*, *a Caesare uictus*).

- `ag-01` *a Caesare uicti sunt*
    - *a* : head *Caesare*, `case`, `ADP`
    - *Caesare* : head *uicti*, `obl:agent`
    - *a/ab + ablatif d'un passif désignant le sujet de l'actif : obl:agent*
- `ag-01b` *ab hostibus occisus est*
    - *hostibus* : head *occisus*, `obl:agent`
    - *ab devant voyelle*
- `ag-01c` *hoc a te faciendum est*
    - *te* : head *faciendum*, `obl:agent`
    - *a/ab + ablatif avec l'adjectif verbal : obl:agent*
- `ag-05b` *dictum est a Domino per prophetam*
    - *Domino* : head *dictum*, `obl:agent`
    - *l'agent en a/ab et l'intermédiaire en per dans la même proposition (Mt 1.22) : obl:agent et obl*

#### AG-2

[AG-2](phaenomena/agens.md#rule): The dative of agent is `obl:agent`, with the gerundive (*mihi faciendum est*) and with the perfect passive (*mihi consilium captum est*).

- `ger-05` *mihi legendus est liber*
    - *mihi* : head *legendus*, `obl:agent`
    - *périphrase obligative : l'adjectif verbal tête, sum aux:pass, datif d'agent obl:agent*
- `ag-02` *mihi consilium captum est*
    - *mihi* : head *captum*, `obl:agent`
    - *datif d'agent avec le parfait passif*
- `imp-05d` *mihi deliberatum est*
    - *mihi* : head *deliberatum*, `obl:agent`
    - *passif impersonnel avec datif d'agent : obl:agent, non obl:arg*

#### AG-3

[AG-3](phaenomena/agens.md#rule): The bare ablative of a thing that acts, whether cause or means, is `obl`, even under a passive: *uentis agitata*, *iugo premitur*, *fame interierunt*.

- `ag-03a` *uentis agitata est*
    - *uentis* : head *agitata*, `obl`
    - *ablatif sans préposition d'une force : obl, même sous un passif*
- `ag-03b` *fame interierunt*
    - *fame* : head *interierunt*, `obl`

#### AG-4

[AG-4](phaenomena/agens.md#rule): Origin after *natus*, *ortus* or *genitus* (*Ioue natus*, *ab Hercule ortus*) is `obl`.

- `ag-04a` *Ioue natus*
    - *Ioue* : head *natus*, `obl`
    - *origine après natus : obl*
- `ag-04b` *ab Hercule ortus*
    - *Hercule* : head *ortus*, `obl`
    - *origine en a/ab après ortus : obl*
- `ag-04c` *a Sarmatis separatur*
    - *Sarmatis* : head *separatur*, `obl:lmod`
    - *séparation en a/ab sous un passif : lieu propre, obl:lmod*

#### AG-5

[AG-5](phaenomena/agens.md#rule): *per* + accusative of a person, naming the intermediary through whom the action is done, is `obl`, never `obl:agent`, even under a passive (*per exploratores Caesar certior factus est*, *quod dictum est a Domino per prophetam*).

- `ag-05a` *naues per Caesarem factae sunt*
    - *Caesarem* : head *factae*, `obl`
    - *per + accusatif d'une personne sous un passif : obl, même quand il désigne le responsable (Caes. Civ. 2.5.1)*
- `ag-05b` *dictum est a Domino per prophetam*
    - *prophetam* : head *dictum*, `obl`
    - *l'agent en a/ab et l'intermédiaire en per dans la même proposition (Mt 1.22) : obl:agent et obl*

#### AG-6

[AG-6](phaenomena/agens.md#rule): *a/ab* + ablative outside the passive.

- `ag-06a` *ab hoste perierunt*
    - *hoste* : head *perierunt*, `obl:agent`
    - *ab + personne avec un verbe actif de sens passif*

### Comparison: *quam* and the ablative of comparison

[Comparison: *quam* and the ablative of comparison](phaenomena/comparatio.md#rule)

#### CMP-1

[CMP-1](phaenomena/comparatio.md#rule): *quam* introducing the second term of a comparison is `SCONJ` and depends on that second term: as `case` if it is a single term (CMP-2), as `mark` if it is a clause (CMP-3), like any introducer ([GEN-11](phaenomena/principia.md#rule)).

- `gen-07` *nihil est melius quam otium*
    - *quam* : head *otium*, `case`, `SCONJ`
    - *pas d'ellipse quand la phrase s'analyse sans elle : pas d'orphan, pas de nœud vide*
- `cmp-01` *res aliter euenit ac putabam*
    - *ac* : head *putabam*, `mark`, `SCONJ`, lemma *atque*
    - *ac après un mot de comparaison (aliter) : SCONJ mark, lemme atque*
- `cmp-02a` *hic est melior quam ille*
    - *quam* : head *ille*, `case`, `SCONJ`
    - *second terme nominal sans verbe : obl:cmp, quam case du terme*
- `cmp-05f` *secus euenit ac putabam*
    - *ac* : head *putabam*, `mark`, `SCONJ`, lemma *atque*
    - *secus ac : le second terme se rattache à secus*
- `cmp-05c` *idem sentio atque tu*
    - *atque* : head *tu*, `case`, `SCONJ`, lemma *atque*
    - *idem… atque : le second terme dépend de idem, obl:cmp*
- `cor-03b` *perinde euenit ac putabam*
    - *ac* : head *putabam*, `mark`, `SCONJ`, lemma *atque*
    - *perinde ac : ac SCONJ mark, la subordonnée dépend du prédicat, non de perinde*

#### CMP-2

[CMP-2](phaenomena/comparatio.md#rule): A verbless second term is `obl:cmp`, whether it is a nominal (noun, pronoun, substantivized adjective) or a prepositional phrase: *melior quam reditus*, *plus quam semel*.

- `gen-07` *nihil est melius quam otium*
    - *otium* : head *melius*, `obl:cmp`
    - *pas d'ellipse quand la phrase s'analyse sans elle : pas d'orphan, pas de nœud vide*
- `cmp-02a` *hic est melior quam ille*
    - *ille* : head *melior*, `obl:cmp`
    - *second terme nominal sans verbe : obl:cmp, quam case du terme*
- `cmp-02b` *libentius Romae quam in agris uiuit*
    - *agris* : head *libentius*, `obl:cmp`
    - *second terme prépositionnel sans verbe : obl:cmp, pas d'orphan*
- `cmp-05c` *idem sentio atque tu*
    - *tu* : head *idem*, `obl:cmp`
    - *idem… atque : le second terme dépend de idem, obl:cmp*
- `gen-07b` *pater est maior quam filius*
    - *filius* : head *maior*, `obl:cmp`
    - *comparaison à un seul terme : pas de verbe restitué, le terme est obl:cmp du comparatif*

#### CMP-3

[CMP-3](phaenomena/comparatio.md#rule): A second term that contains a verb (finite, infinitive or participle) is `advcl:cmp`: *maior quam putabam*.

- `cmp-01` *res aliter euenit ac putabam*
    - *putabam* : head *aliter*, `advcl:cmp`
    - *ac après un mot de comparaison (aliter) : SCONJ mark, lemme atque*
- `cmp-03a` *maior est quam putabam*
    - *putabam* : head *maior*, `advcl:cmp`
    - *second terme avec verbe : advcl:cmp*
- `cmp-03b` *plus Caesar Gallis quam Pompeius Hispanis credebat*
    - *Pompeius* : head *credebat*, `advcl:cmp`
    - *Hispanis* : head *Pompeius*, `orphan`
    - *second terme sans verbe à deux constituants : advcl:cmp, premier reste promu, l'autre orphan*
- `cmp-05b` *malo mori quam seruire*
    - *seruire* : head *malo*, `advcl:cmp`
    - *avec malo : le terme se rattache au verbe lui-même*

#### CMP-4

[CMP-4](phaenomena/comparatio.md#rule): The ablative of comparison (*bove latior*, *luce clarius*) is `obl:cmp` of the comparative.

- `cmp-04` *luce clarior est*
    - *luce* : head *clarior*, `obl:cmp`
    - *ablatif de comparaison : obl:cmp du comparatif*
- `cmp-04b` *luce clarius lucet*
    - *luce* : head *clarius*, `obl:cmp`
    - *ablatif de comparaison d'un adverbe comparatif*

#### CMP-5

[CMP-5](phaenomena/comparatio.md#rule): The second term attaches to the word that carries the degree or the comparison:

- `cmp-01` *res aliter euenit ac putabam*
    - *putabam* : head *aliter*, `advcl:cmp`
    - *ac après un mot de comparaison (aliter) : SCONJ mark, lemme atque*
- `cmp-02b` *libentius Romae quam in agris uiuit*
    - *agris* : head *libentius*, `obl:cmp`
    - *second terme prépositionnel sans verbe : obl:cmp, pas d'orphan*
- `cmp-03b` *plus Caesar Gallis quam Pompeius Hispanis credebat*
    - *Pompeius* : head *credebat*, `advcl:cmp`
    - *second terme sans verbe à deux constituants : advcl:cmp, premier reste promu, l'autre orphan*
- `cmp-05a` *Marcus magis idoneus est quam Gaius*
    - *Gaius* : head *idoneus*, `obl:cmp`
    - *avec magis : le terme se rattache au mot que magis modifie*
- `cmp-05b` *malo mori quam seruire*
    - *seruire* : head *malo*, `advcl:cmp`
    - *avec malo : le terme se rattache au verbe lui-même*
- `cmp-05f` *secus euenit ac putabam*
    - *putabam* : head *secus*
    - *secus ac : le second terme se rattache à secus*
- `cmp-05c` *idem sentio atque tu*
    - *tu* : head *idem*, `obl:cmp`
    - *idem… atque : le second terme dépend de idem, obl:cmp*
- `cor-03b` *perinde euenit ac putabam*
    - *putabam* : head *euenit*
    - *perinde ac : ac SCONJ mark, la subordonnée dépend du prédicat, non de perinde*
- `cir-05b` *prius abiit quam uenimus*
    - *uenimus* : head *abiit*, `advcl`
    - *prius… quam séparés : prius advmod:tmod du prédicat principal, quam mark de la subordonnée*

#### CMP-6

[CMP-6](phaenomena/comparatio.md#rule): The measure of difference (*multo maior*, *paulo ante*, *eo magis*) is `obl` of the comparative, not `obl:cmp`.

- `cmp-06a` *multo maior est*
    - *multo* : head *maior*, `obl`, `DET`, lemma *multus*
    - *mesure de la différence : obl du comparatif, non obl:cmp*
- `cmp-06b` *paulo ante uenit*
    - *paulo* : head *ante*, `obl`, `ADJ`, lemma *paulus*
    - *paulo ante : ante adverbe de temps, paulo (paulus, et non l'adverbe) obl de ante*
- `cmp-06c` *multo malo*
    - *multo* : head *malo*, `obl`, `DET`, lemma *multus*
    - *la mesure dépend de malo (Pinkster II, § 20.10)*
- `cmp-06d` *longe melior est*
    - *longe* : head *melior*, `advmod`, `ADV`, lemma *longe*
    - *longe est un adverbe : advmod (Pinkster II, § 20.10)*
- `cmp-06q` *aliquanto maior est*
    - *aliquanto* : `DET`, lemma *aliquantus*
    - *aliquanto, mesure de la différence : DET obl*

#### CMP-7

[CMP-7](phaenomena/comparatio.md#rule): *quam* that introduces no second term is `ADV` `advmod` of the word it grades: *quam* + superlative (*quam maximas copias*, *quam primum*, *quam celerrime*), like exclamatory *quam* ([INT-9](phaenomena/interrogatio.md#rule)).

- `cmp-07a` *quam celerrime uenit*
    - *quam* : head *celerrime*, `advmod`, `ADV`
    - *quam + superlatif : ADV advmod, pas de second terme (Pinkster I, § 11.98)*
- `cmp-07b` *quamuis multi uenerunt*
    - *quamuis* : head *multi*, `advmod`, `ADV`
    - *quamuis adverbe de degré « aussi nombreux qu'on voudra » (Pinkster I, § 11.97)*
- `cmp-07c` *mirum quam inimicus ibat*
    - *mirum* : head *inimicus*, `advmod`
    - *quam* : head *mirum*, `fixed`
    - *mirum quam « extrêmement » : fixed, advmod du mot gradué (Pinkster I, § 11.98)*

#### CMP-8

[CMP-8](phaenomena/comparatio.md#rule): A number with a comparative without *quam*.

- `cmp-08a` *nemo maior annos sexaginta*
    - *annos* : head *maior*, `obl:cmp`
    - *limite numérique sans quam*

#### CMP-9

[CMP-9](phaenomena/comparatio.md#rule): Second term in another form: dative (*nulli inferior*), genitive (Late Latin), phrase in *ab* (*alter ab illo*, *alius ab*), *prae* (*minoris prae illo*), *praeter*, *supra*, *ultra* (*praeter ceteros*, with a degree).

- `cmp-09a` *tu eris alter ab illo*
    - *illo* : head *alter*, `obl:cmp`
    - *second terme en ab*

#### CMP-10

[CMP-10](phaenomena/comparatio.md#rule): Other uses of *quam*.

- `cmp-10a` *longior quam latior acies fuit*
    - *latior* : head *longior*, `obl:cmp`
    - *deux comparatifs*

#### CMP-11

[CMP-11](phaenomena/comparatio.md#rule): Words that reinforce a comparative.

- `cmp-11a` *magis aptior est forma*
    - *magis* : head *aptior*, `advmod`
    - *magis superflu devant un comparatif*

#### CMP-12

[CMP-12](phaenomena/comparatio.md#rule): Reinforced superlative.

- `cmp-12a` *quam maximas potest copias armat*
    - *quam* : head *potest*, `mark`
    - *potest* : head *maximas*, `advcl:cmp`
    - *quam potest + superlatif*

### Object complement

[Object complement](phaenomena/complementum-obiecti.md#rule)

#### OC-1

[OC-1](phaenomena/complementum-obiecti.md#rule): With verbs meaning make, render, elect, appoint, consider, regard as or call, the object is `obj`.

- `da-06` *eum consulem creant*
    - *consulem* : head *creant*, `xcomp`
    - *second accusatif attribut de l'objet : xcomp, pas un double accusatif*
- `oc-01a` *te felicem puto*
    - *te* : head *puto*, `obj`
    - *felicem* : head *puto*, `xcomp`
- `oc-01b` *irritum facitis praeceptum*
    - *irritum* : head *praeceptum*, `xcomp`
    - *praeceptum* : head *facitis*, `obj`
- `prd-03b` *eum sapientem iudico*
    - *sapientem* : head *iudico*, `xcomp`
    - *attribut de l'objet avec un verbe de jugement : xcomp*

#### OC-2

[OC-2](phaenomena/complementum-obiecti.md#rule): The object complement is never `advcl:pred`, not even with *reddo*, *praesto* and *habeo*.

- `oc-02` *urbem tutam reddidit*
    - *tutam* : head *reddidit*, `xcomp`
    - *même avec reddo, l'attribut de l'objet n'est pas advcl:pred*
- `oc-02b` *se fortem praestitit*
    - *fortem* : head *praestitit*, `xcomp`
    - *attribut de l'objet avec praesto : xcomp, jamais advcl:pred*
- `oc-02c` *eum uiuum cepit*
    - *uiuum* : head *cepit*, `advcl:pred`
    - *prédicat secondaire de l'objet, effaçable : advcl:pred*

#### OC-3

[OC-3](phaenomena/complementum-obiecti.md#rule): In the passive, the former object is `nsubj:pass` and the complement is `xcomp` (*consul creatur*, *dicitur deus optimus*).

- `oc-03` *Cicero consul creatur*
    - *Cicero* : head *creatur*, `nsubj:pass`
    - *consul* : head *creatur*, `xcomp`
    - *passif : ancien objet nsubj:pass, attribut xcomp*
- `oc-03b` *deus optimus dicitur*
    - *deus* : head *dicitur*, `nsubj:pass`
    - *optimus* : head *dicitur*, `xcomp`
    - *passif d'un verbe de jugement : nsubj:pass, attribut xcomp*

#### OC-4

[OC-4](phaenomena/complementum-obiecti.md#rule): With verbs of opinion:

- `oc-04a` *te felicem esse puto*
    - *te* : head *felicem*, `nsubj`
    - *felicem* : head *puto*, `ccomp`
    - *esse* : head *felicem*, `cop`
    - *verbe d'opinion avec esse : infinitive, l'adjectif tête et ccomp, esse cop*
- `oc-04b` *urbem captam puto*
    - *urbem* : head *puto*, `obj`
    - *captam* : head *puto*, `xcomp`
    - *participe parfait passif sans esse : obj + xcomp*

#### OC-5

[OC-5](phaenomena/complementum-obiecti.md#rule): A complement introduced by *pro* or *tamquam* (*pro hoste habere*, *tamquam patrem colit*) is still `xcomp`, with *pro* as its `case` and *tamquam* as its `mark`, as in [COR-2](phaenomena/correlatiuae.md#rule).

- `oc-05` *eum pro hoste habuit*
    - *pro* : head *hoste*, `case`
    - *hoste* : head *habuit*, `xcomp`
    - *attribut introduit par pro : xcomp, pro son case*
- `oc-05b` *eum tamquam patrem colit*
    - *patrem* : head *colit*, `xcomp`
    - *tamquam devant l'attribut : xcomp, tamquam mark*

#### OC-6

[OC-6](phaenomena/complementum-obiecti.md#rule): An object complement that is not in the accusative is also `xcomp` of the verb: predicative dative (*laudi ducere*, *uitio dare*, *ludibrio habere*, *odio habere*), genitive (*aliquid sui iuris facere*), adverb (*tepide habere*, *ita habere*) or ablative with *utor* (*eo amico utebatur*: *eo* `obl:arg`, *amico* `xcomp`).

- `oc-06a` *hoc mihi uitio dant*
    - *uitio* : head *dant*, `xcomp`
    - *datif prédicatif, attribut de l'objet : xcomp (Pinkster I, § 9.43)*
- `oc-06b` *me ludibrio habuisti*
    - *ludibrio* : head *habuisti*, `xcomp`
    - *ludibrio habere : datif prédicatif xcomp*

#### OC-7

[OC-7](phaenomena/complementum-obiecti.md#rule): *se habere* "to be in such a state, to behave" + manner adverb (*bene se habet*, *res sic se habet*, *parce ac duriter se habere*) is not an object complement: the adverb is `advmod` of the verb, even though it is required, and *se* is `obj` ([IMP-7](phaenomena/impersonalia.md#rule)).

- `oc-07` *semper parce ac duriter se habet*
    - *parce* : head *habet*, `advmod`
    - *se* : head *habet*, `obj`
    - *se habere + adverbe : advmod, pas attribut de l'objet (Pinkster 1972, § 6.1.2.2)*

#### OC-8

[OC-8](phaenomena/complementum-obiecti.md#rule): *lucri facere* "gain", *compendi facere* "save", *sumpti facere* "spend" (*aliquid lucri facere*): the genitive is frozen and does not say what the object becomes.

- `oc-08a` *talentum lucri fecit*
    - *lucri* : head *fecit*, `obl:arg`
    - *lucri facere : génitif figé, non attribut*

#### OC-9

[OC-9](phaenomena/complementum-obiecti.md#rule): *habeo*, *teneo* + object + perfect passive participle (*compertum habeo*, *exploratum habeo*, *uinctum habere aliquem*): the verb stays the head, the object is `obj` and the participle `xcomp`, like any object complement (OC-1).

- `oc-09a` *rem compertam habeo*
    - *rem* : head *habeo*, `obj`
    - *compertam* : head *habeo*, `xcomp`
    - *compertum habeo + objet*

### Place and time

[Place and time](phaenomena/loca-tempora.md#rule)

#### LT-1

[LT-1](phaenomena/loca-tempora.md#rule): A place expression in the literal sense is `obl:lmod`, with or without a preposition:

- `cop-01k` *Caesar Romae consul erat*
    - *Romae* : head *consul*, `obl:lmod`
    - *attribut et lieu : l'attribut est le prédicat, le lieu son circonstant*
- `cop-03d` *Romae occisus est*
    - *Romae* : head *occisus*, `obl:lmod`
    - *sum auxiliaire avec un lieu : le participe est la tête, le lieu son circonstant*
- `abs-01a` *urbe capta, Caesar ad castra rediit*
    - *castra* : head *rediit*, `obl:lmod`
    - *participe passif : nom nsubj:pass, participe advcl:abs du prédicat principal*
- `prd-01c` *abeunt securi domum*
    - *domum* : head *abeunt*, `obl:lmod`
    - *plusieurs prédicats secondaires accordés au sujet non exprimé*
- `lt-01a` *in Italia uixit*
    - *Italia* : head *uixit*, `obl:lmod`
    - *situation : obl:lmod*
- `lt-01b` *Romam it*
    - *Romam* : head *it*, `obl:lmod`
    - *direction sans préposition, exigée par le verbe : obl:lmod, jamais obj*
- `lt-01c` *domo exiit*
    - *domo* : head *exiit*, `obl:lmod`
    - *origine sans préposition*
- `lt-01d` *per agros errant*
    - *agros* : head *errant*, `obl:lmod`
    - *passage*
- `lt-01e` *domi manet*
    - *domi* : head *manet*, `obl:lmod`, features `Case=Loc`
    - *locatif : obl:lmod avec Case=Loc*
- `lt-01f` *e castris eruperunt*
    - *castris* : head *eruperunt*, `obl:lmod`
    - *ex urbe, e préposition : lemme ex*
- `num-02a` *duo milia passuum abest*
    - *milia* : head *abest*, `obl:lmod`
    - *milia : NUM tête, le multiplicateur nummod, la chose comptée nmod*
- `num-02b` *mille passus ambulauit*
    - *passus* : head *ambulauit*, `obl:lmod`
    - *mille au singulier : nummod du nom*
- `num-02c` *mille passuum ambulauit*
    - *mille* : head *ambulauit*, `obl:lmod`
    - *mille + génitif : mille tête du groupe, le génitif nmod*
- `num-05b` *milia passuum XX abest*
    - *milia* : head *abest*, `obl:lmod`
    - *chiffre romain cardinal : nummod*

#### LT-2

[LT-2](phaenomena/loca-tempora.md#rule): A time expression is `obl:tmod`, with or without a preposition: point in time (*eo die*, *hieme*, *in tempore*), duration (*tres annos*, *per triennium*), time within which (*paucis diebus*).

- `rel-03` *diem dicit, qua die conueniant*
    - *die* : head *conueniant*, `obl:tmod`
    - *relatif déterminant : DET det sous le lemme qui*
- `lt-02a` *eo die uenit*
    - *die* : head *uenit*, `obl:tmod`
    - *date sans préposition*
- `lt-02b` *tres annos regnauit*
    - *annos* : head *regnauit*, `obl:tmod`
    - *durée*
- `lt-02c` *per triennium pugnauit*
    - *triennium* : head *pugnauit*, `obl:tmod`
    - *durée avec préposition*
- `lt-02d` *paucis diebus redibit*
    - *diebus* : head *redibit*, `obl:tmod`
    - *délai*
- `num-07` *annos natus uiginti*
    - *annos* : head *natus*, `obl:tmod`
    - *âge : durée, annos obl:tmod de natus*

#### LT-3

[LT-3](phaenomena/loca-tempora.md#rule): Place adverbs (*ibi*, *hic*, *illuc*, *inde*, *ubi*) are `advmod:lmod`.

- `lt-03a` *ibi mansit*
    - *ibi* : head *mansit*, `advmod:lmod`
- `lt-03b` *nunc scribo*
    - *nunc* : head *scribo*, `advmod:tmod`
- `lt-03c` *cotidie legit*
    - *cotidie* : head *legit*, `advmod:tmod`
    - *cotidie : lemme cottidie*
- `lt-03d` *inde profectus est*
    - *inde* : head *profectus*, `advmod:lmod`
- `cir-05b` *prius abiit quam uenimus*
    - *prius* : head *abiit*, `advmod:tmod`
    - *prius… quam séparés : prius advmod:tmod du prédicat principal, quam mark de la subordonnée*
- `fix-03e` *tunc risit cum uenisti*
    - *tunc* : `advmod:tmod`
    - *tunc cum : corrélatif de temps, advmod:tmod du prédicat principal, cum mark de sa proposition*
- `cor-07b` *quanto diutius manet, tanto magis timet*
    - *diutius* : head *manet*, `advmod:tmod`
    - *quanto… tanto : quanto obl de sa proposition advcl:cmp, tanto obl du comparatif*
- `ls-10b` *mane uenit*
    - *mane* : `advmod:tmod`
    - *mane : adverbe de temps, bien que noté nom au Vocabularium (I, § 3.4)*

#### LT-4

[LT-4](phaenomena/loca-tempora.md#rule): A figurative place (*in eo errore*; *ex eo* meaning "as a result") is `obl`, with `LocFig=Yes` in MISC.

- `lt-04` *in eo errore uersatur*
    - *errore* : head *uersatur*, `obl`, MISC `LocFig=Yes`
    - *lieu figuré : obl, avec LocFig=Yes*
- `lt-04b` *ex eo factum est*
    - *eo* : head *factum*, `obl`, MISC `LocFig=Yes`
    - *ex eo « par suite » : lieu figuré obl, LocFig=Yes*
- `lt-04c` *ex urbe exiit*
    - *urbe* : head *exiit*, `obl:lmod`
    - *lieu réel : obl:lmod, sans LocFig*

#### LT-5

[LT-5](phaenomena/loca-tempora.md#rule): These subtypes also apply when the place is required by the verb (*eo Romam*, *habito Romae*, *uenio ex urbe*, *duo milia passuum abest*) or by an adjective of dimension (*fossa pedes decem lata*: *pedes* `obl:lmod` of *lata*).

- `da-03` *milites flumen traducit*
    - *flumen* : head *traducit*, `obl:lmod`
    - *traduco : objet obj, lieu franchi obl:lmod*
- `prd-01c` *abeunt securi domum*
    - *domum* : head *abeunt*, `obl:lmod`
    - *plusieurs prédicats secondaires accordés au sujet non exprimé*
- `lt-01b` *Romam it*
    - *Romam* : head *it*, `obl:lmod`
    - *direction sans préposition, exigée par le verbe : obl:lmod, jamais obj*
- `lt-01e` *domi manet*
    - *domi* : head *manet*, `obl:lmod`
    - *locatif : obl:lmod avec Case=Loc*
- `lt-05` *Romae habito*
    - *Romae* : head *habito*, `obl:lmod`
    - *lieu exigé (habito) : obl:lmod*
- `lt-05b` *fossa pedes decem lata est*
    - *pedes* : head *lata*, `obl:lmod`
    - *étendue exigée par un adjectif de dimension : obl:lmod (I, § 4.104)*

#### LT-6

[LT-6](phaenomena/loca-tempora.md#rule): A place or time that is the predicate of *sum* heads the clause ([COP-1](phaenomena/copula.md#rule)).

- `cop-01h` *Romae est*
    - *Romae* : root
    - *lieu prédicat : le locatif est la tête, sans relation obl*
- `cop-01i` *in conuiuio fuit*
    - *conuiuio* : root
    - *groupe prépositionnel de lieu prédicat*

#### LT-7

[LT-7](phaenomena/loca-tempora.md#rule): A compound verb of motion whose preverb governs the accusative of the place without a preposition (*adeo*, *aggredior*, *circumeo*, *exeo*, *ineo*, *ingredior*, *obeo*, *praetereo*, *subeo*, *transeo*, *transgredior*) takes that accusative as its object, `obj`: *domum adire*, *flumen transire*, *limen exire*.

- `par-05b` *Romam, scilicet urbem petiit*
    - *Romam* : head *petiit*, `obj`
    - *scilicet : ADV advmod de la reformulation*
- `lt-07a` *flumen transierunt*
    - *flumen* : head *transierunt*, `obj`
    - *composé de mouvement + accusatif du lieu : obj (Pinkster I, § 4.22)*
- `lt-07b` *flumen transitur*
    - *flumen* : head *transitur*, `nsubj:pass`
    - *au passif, l'accusatif devient sujet : c'était bien l'objet*

#### LT-8

[LT-8](phaenomena/loca-tempora.md#rule): Frozen accusative of direction (*infitias ire* "deny", *suppetias uenire* "come to help", *malam crucem ire*, *uenum dare*): the noun does not name a real place.

- `lt-08a` *infitias it*
    - *infitias* : head *it*, `obl:arg`, MISC `LocFig=Yes`
    - *infitias ire*

#### LT-9

[LT-9](phaenomena/loca-tempora.md#rule): Several place or time expressions, one specifying the other (*apud Heium Messanae*, *hic in urbe*, *postero die mane*, *cras hora sexta*): each depends on the verb, with its own relation.

- `lt-09a` *apud Heium Messanae deuersatus est*
    - *Messanae* : head *deuersatus*, `obl:lmod`
    - *deux lieux, chacun dépend du verbe*

#### LT-10

[LT-10](phaenomena/loca-tempora.md#rule): *abhinc* + accusative or ablative (*abhinc annos trecentos*, *abhinc triennium*): *abhinc* is `ADV` `advmod:tmod` of the verb, and the time elapsed depends on it as `obl`, like the measure with the adverbs *ante* and *post* ([PRE-4](phaenomena/praepositiones.md#rule)).

- `lt-10a` *abhinc annos trecentos fuit Demosthenes*
    - *abhinc* : head *fuit*, `advmod:tmod`
    - *annos* : head *abhinc*, `obl`
    - *abhinc + durée écoulée*

#### LT-11

[LT-11](phaenomena/loca-tempora.md#rule): Weather and conditions of the moment: *caelum*, *aer*, *mare*, *uentus*, *aestus*, *annona*, *uilitas*, *caritas*, *otium*, *tumultus* in the ablative, alone or with *in* (*mari tranquillo*, *caelo sereno*, *hac annona*, *in otio*).

- `lt-11a` *aquam sumito mari tranquillo*
    - *mari* : head *sumito*, `obl`
    - *tranquillo* : head *mari*, `amod`
    - *état de la mer : obl, ni temps ni ablatif absolu*

### Uses of cases and constructions

[Uses of cases and constructions](phaenomena/usus.md#rule)

#### US-1

[US-1](phaenomena/usus.md#rule): Optional layer.

- `us-01` *in urbem uenit*
    - *urbem* : MISC `Usus=Dir`
    - *Usus sur le nom régi, non sur la préposition ; direction (Pinkster I, § 10.7–10.9)*

#### US-2

[US-2](phaenomena/usus.md#rule): The value comes from the closed list below.

- `us-01` *in urbem uenit*
    - *urbem* : MISC `Usus=Dir`
    - *Usus sur le nom régi, non sur la préposition ; direction (Pinkster I, § 10.7–10.9)*
- `us-02a` *huc uenit*
    - *huc* : MISC `Usus=Dir`
    - *la valeur nomme la fonction, non le cas : l'adverbe huc est aussi Dir (Pinkster I, § 10.10)*
- `us-02b` *gladio hostem occidit*
    - *gladio* : MISC `Usus=Instr`
    - *ablatif de moyen : obl, Usus=Instr (Pinkster I, § 10.54)*
- `us-02c` *ex agris uenerunt*
    - *agris* : MISC `Usus=Src`
    - *origine avec préposition : Usus=Src (Pinkster I, § 10.15)*
- `us-02d` *pars militum fugit*
    - *militum* : MISC `Usus=Part`
    - *génitif partitif : nmod, Usus=Part (Pinkster I, § 11.55)*

#### US-3

[US-3](phaenomena/usus.md#rule): Nothing is recorded where the tree already says it: subject, object (`obj`), agent (`obl:agent`), standard of comparison (`obl:cmp`), ablative absolute (`advcl:abs`), address (`vocative`), clause.

- `us-03a` *longam uitam uiuit*
    - *uitam* : MISC `Usus=Int`
    - *objet interne : seule valeur admise sur un obj (Pinkster I, § 4.21)*
- `us-03b` *hoc regis est*
    - *regis* : MISC `Usus=Poss`
    - *génitif possessif attribut, tête de la proposition (Pinkster I, § 9.30)*
- `us-03c` *dico hoc regis esse*
    - *regis* : MISC `Usus=Poss`
    - *attribut au génitif tête d'une infinitive : ccomp, et garde sa valeur*

#### US-4

[US-4](phaenomena/usus.md#rule): The value agrees with the rest of the annotation.

- `us-04a` *tres annos regnauit*
    - *annos* : MISC `Usus=Dur`
    - *accusatif de durée : valeur de temps sur obl:tmod (Pinkster I, § 10.32)*
- `us-04b` *tremunt artus*
    - *artus* : MISC `Usus=Resp`
    - *accusatif de relation : Resp admet l'accusatif (Pinkster I, § 10.92)*
- `us-04c` *eo die uenit*
    - *die* : MISC `Usus=Temp`
    - *ablatif de temps : Temp sur obl:tmod (Pinkster I, § 10.28)*

#### US-5

[US-5](phaenomena/usus.md#rule): Voice.

- `us-05a` *galeam induitur*
    - *induitur* : MISC `Usus=Autocaus`
    - *passif autocausatif : Usus sur le verbe ; le vêtement reste obj sans valeur (Pinkster I, § 5.20)*
- `us-05b` *Gallia diuisa est in partes tres*
    - *diuisa* : MISC `Usus=Decaus`
    - *passif décausatif : aucun agent concevable (Pinkster I, § 5.18)*

#### US-6

[US-6](phaenomena/usus.md#rule): Values fixed by form.

- `us-01` *in urbem uenit*
    - *urbem* : MISC `Usus=Dir`
    - *Usus sur le nom régi, non sur la préposition ; direction (Pinkster I, § 10.7–10.9)*
- `us-02d` *pars militum fugit*
    - *militum* : MISC `Usus=Part`
    - *génitif partitif : nmod, Usus=Part (Pinkster I, § 11.55)*
- `us-06f` *fortissimus militum est*
    - *militum* : MISC `Usus=Part`
    - *génitif pluriel après un superlatif : obl de l'adjectif (NOM-2), Usus=Part*
- `us-06a` *magni aestimat*
    - *magni* : MISC `Usus=Pret`
    - *génitif de prix : fixé par la forme (Pinkster I, § 4.65, § 10.59)*
- `us-06b` *multo melior*
    - *multo* : MISC `Usus=Mens`
    - *ablatif de mesure de la différence auprès d'un comparatif (Pinkster I, § 10.61)*
- `us-06c` *misereor tui*
    - *tui* : MISC `Usus=Caus`
    - *génitif d'un verbe d'émotion : cause (Pinkster I, § 4.35)*
- `us-06d` *furti accusat*
    - *furti* : MISC `Usus=Crim`
    - *verbe judiciaire : génitif du chef d'accusation, capitis peine (Pinkster I, § 4.63–4.64)*
- `us-06e` *capitis damnatus est*
    - *capitis* : MISC `Usus=Poena`
    - *capitis après damnare : peine (Pinkster I, § 4.64)*

### Determiners and pronouns: *hic*, *ille*, *is*, *omnis*

[Determiners and pronouns: *hic*, *ille*, *is*, *omnis*](phaenomena/determinans.md#rule)

#### DET-1

[DET-1](phaenomena/determinans.md#rule): For lexemes that can stand alone or go with a noun, the category depends on the lemma, not on the use: they are `DET` in both uses.

- `gen-08` *illum uidi*
    - *illum* : `DET`
    - *la catégorie dépend du lemme : ille employé seul reste DET*
- `ut-02b` *tanta uis fuit ut muri omnes caderent*
    - *tanta* : `DET`
    - *consécutive annoncée par un corrélatif : advcl du prédicat principal*
- `det-01a` *hic liber et illa domus placent*
    - *hic* : `DET`
    - *illa* : `DET`
    - *déterminants accordés à un nom : DET det*
- `det-01i` *istum hominem odi*
    - *istum* : `DET`
- `det-01b` *ipse idem dixit*
    - *ipse* : `DET`
    - *idem* : `DET`
    - *is, idem, ipse*
- `det-01c` *nullus miles, nulla manus alia restabat*
    - *nullus* : `DET`
    - *alia* : `DET`
    - *adjectifs pronominaux et quantifiants*
- `det-01d` *quidam homo omnem pecuniam amisit*
    - *omnem* : `DET`
    - *quidam épithète : DET (DET-3) ; omnis : DET (DET-1)*
- `det-01e` *uterque fugit cum toto exercitu*
    - *uterque* : `DET`
    - *toto* : `DET`
    - *alter, uterque, totus, solus, cunctus, reliquus*
- `det-01f` *cuncti reliquos uicerunt*
    - *cuncti* : `DET`
    - *reliquos* : `DET`
- `det-01l` *uniuersus populus totidem naues uidit*
    - *uniuersus* : `DET`
    - *totidem* : `DET`
    - *uniuersus et totidem : DET, comme totus et tot*
- `det-01g` *plerique fugerunt*
    - *plerique* : `DET`
    - *plerique : DET (DET-1), lemme plerusque (LJ-1, SUB-3)*
- `lp-07h` *huiusmodi rem timeo*
    - *huiusmodi* : `DET`
    - *composé de modus en un mot : DET, comme talis*
- `det-01q` *quota hora est*
    - *quota* : `DET`
    - *quotus interrogatif : DET, comme quot*
- `cmp-06q` *aliquanto maior est*
    - *aliquanto* : `DET`
    - *aliquanto, mesure de la différence : DET obl*
- `lj-02b` *singulos denarios dedit paucis*
    - *paucis* : `DET`
    - *distributif publié au pluriel ; paucus au singulier, quantifiant DET (DET-1, LX-7)*
- `det-01j` *ambo consules uenerunt*
    - *ambo* : `DET`
    - *ambo : DET, comme uterque (Pinkster I, § 11.35)*
- `det-01k` *alterutram partem elige*
    - *alterutram* : `DET`
    - *alteruter : DET, comme uter (Pinkster I, § 11.116)*
- `det-01m` *complures uenerunt*
    - *complures* : `DET`
    - *complures seul : DET, quantifiant (I, § 9.24), jamais NOUN*
- `det-01n` *aliquot naues uenerunt*
    - *aliquot* : `DET`
    - *aliquot : DET, quantifiant (I, § 9.24, 11.27), non NUM*
- `lp-04c` *istuc uerbum audio*
    - *istuc* : `DET`
    - *istuc : forme d'iste, non un autre lemme (I, § 3.4)*

#### DET-2

[DET-2](phaenomena/determinans.md#rule): Pronouns that only stand alone are `PRON`: *ego*, *tu*, *nos*, *uos*, *sui*, *nihil*, *nonnihil*.

- `det-02` *ego nemini quicquam credo*
    - *ego* : `PRON`
    - *pronoms : PRON*
- `det-02b` *nihil uidit*
    - *nihil* : `PRON`
    - *nihil et nemo PRON avec PronType=Neg*

#### DET-3

[DET-3](phaenomena/determinans.md#rule): The interrogative, the relative and the *qu-* indefinites: *quis*, *qui*, *aliquis*, *quispiam*, *quidam*, *quisque*, *unusquisque*, *quilibet* and *quiuis*, along with the interrogative indefinites *ecquis* (*ecqui*) and *numquis* ([INT-3](phaenomena/interrogatio.md#rule)), the reinforced interrogative *quisnam* (*quinam*), the indefinite relative *quisquis*, *quisquam* (*quicquam*), *nemo* and *nonnemo*, which keep their lemma.

- `abs-05` *quibus rebus cognitis Caesar profectus est*
    - *quibus* : head *rebus*, `det`, `DET`
    - *relatif de liaison dans un ablatif absolu : nsubj:pass, la proposition est racine*
- `rel-03` *diem dicit, qua die conueniant*
    - *qua* : head *die*, `det`, `DET`, lemma *qui*
    - *relatif déterminant : DET det sous le lemme qui*
- `rel-05` *nescio quid dicas*
    - *quid* : `PRON`, lemma *quis*
    - *interrogative indirecte : ccomp, pas de :relcl*
- `det-01d` *quidam homo omnem pecuniam amisit*
    - *quidam* : `DET`
    - *quidam épithète : DET (DET-3) ; omnis : DET (DET-1)*
- `det-01h` *cuique homini aliqua uirtus est*
    - *cuique* : `DET`
    - *aliqua* : `DET`, lemma *aliquis*
    - *quisque et aliquis épithètes : DET ; aliqua sous le lemme aliquis ; datif de possession prédicat*
- `det-02` *ego nemini quicquam credo*
    - *nemini* : `PRON`, lemma *nemo*
    - *quicquam* : `PRON`, lemma *quisquam*
    - *pronoms : PRON*
- `det-02c` *aliquis uenit*
    - *aliquis* : `PRON`, lemma *aliquis*
    - *aliquis employé seul : PRON*
- `det-03` *quae res te mouet?*
    - *quae* : head *res*, `det`, `DET`, lemma *quis*
    - *interrogatif accordé à un nom : DET det, lemme quis*
- `det-03e` *quiddam dixit*
    - *quiddam* : `PRON`, lemma *quidam*
    - *quidam employé seul : PRON, lemme quidam (Pinkster, § 11.153)*
- `det-03f` *suum quisque defendit*
    - *quisque* : `PRON`, lemma *quisque*
    - *quisque employé seul : PRON*
- `det-03b` *quis homo uenit?*
    - *quis* : head *homo*, `det`, `DET`, lemma *quis*
    - *quis accordé à un nom : même analyse que qui uir (DET, lemme quis)*
- `det-03c` *qui uir uenit?*
    - *qui* : head *uir*, `det`, `DET`, lemma *quis*
    - *qui interrogatif accordé à un nom : DET, lemme quis*
- `det-03d` *qui uocat?*
    - *qui* : head *uocat*, `nsubj`, `PRON`, lemma *quis*
    - *qui interrogatif employé seul (Ergasilum qui uocat?, Pl. Capt. 833) : PRON, lemme quis*
- `det-03h` *ecquis homo uenit?*
    - *ecquis* : head *homo*, `det`, `DET`, lemma *ecquis*
    - *ecquis épithète d'un nom : DET det, lemme ecquis*
- `det-03i` *ecquis uenit?*
    - *ecquis* : head *uenit*, `nsubj`, `PRON`, lemma *ecquis*
    - *ecquis employé seul : PRON*
- `det-03g` *qui potui?*
    - *qui* : `ADV`, lemma *qui*, features `PronType=Int`
    - *qui adverbe « comment », interrogatif : ADV, lemme qui (homonyme 2), non quis*
- `fix-01a` *quam ob rem abiit*
    - *quam* : `DET`
    - *quam ob rem : expression figée, tête quam avec la relation du mot unique (advmod) ; quam, accordé à rem, reste DET (DET-3, FIX-1)*
- `cor-09b` *quasi quidam uenit*
    - *quidam* : `PRON`
    - *quasi « pour ainsi dire » : ADV advmod du mot modifié ; quidam seul : PRON*
- `det-03j` *nemo homo uenit*
    - *nemo* : `DET`
    - *nemo épithète : DET det, comme quis homo (I, § 11.27)*
- `det-03k` *quoquo modo fecit*
    - *quoquo* : `DET`
    - *quisquis épithète : DET (II, § 18.33)*
- `cop-01q` *quis est hic*
    - *quis* : `PRON`
    - *l'interrogatif est toujours le prédicat*

#### DET-4

[DET-4](phaenomena/determinans.md#rule): *unus* is `NUM` (`NumType=Card`), and `nummod` with a noun, whatever its sense ("one", "alone").

- `det-04` *unus homo uenit*
    - *unus* : head *homo*, `nummod`, `NUM`, features `NumType=Card`
    - *unus : NUM, nummod*
- `det-04b` *uni tibi credo*
    - *uni* : head *tibi*, `nummod`, `NUM`
    - *unus au sens de « seul » : NUM nummod*

#### DET-5

[DET-5](phaenomena/determinans.md#rule): Relations:

- `gen-08` *illum uidi*
    - *illum* : head *uidi*, `obj`
    - *la catégorie dépend du lemme : ille employé seul reste DET*
- `det-01a` *hic liber et illa domus placent*
    - *hic* : head *liber*, `det`
    - *illa* : head *domus*, `det`
    - *déterminants accordés à un nom : DET det*
- `det-01b` *ipse idem dixit*
    - *ipse* : head *dixit*, `nsubj`
    - *idem* : head *dixit*, `obj`
    - *is, idem, ipse*
- `det-01e` *uterque fugit cum toto exercitu*
    - *uterque* : head *fugit*, `nsubj`
    - *alter, uterque, totus, solus, cunctus, reliquus*
- `det-05` *liber meus est*
    - *meus* : root
    - *DET attribut : tête de la proposition*
- `det-03j` *nemo homo uenit*
    - *nemo* : `det`
    - *nemo épithète : DET det, comme quis homo (I, § 11.27)*

#### DET-6

[DET-6](phaenomena/determinans.md#rule): Several determiners or pronouns together.

- `det-06a` *nemo quisquam uenit*
    - *nemo* : head *uenit*, `nsubj`
    - *quisquam* : head *nemo*, `det`
    - *nemo quisquam : nemo tête*
- `det-06b` *optimus quisque tacet*
    - *optimus* : head *tacet*, `nsubj`
    - *quisque* : head *optimus*, `det`
    - *optimus quisque : adjectif substantivé tête*

### Reported speech

[Reported speech](phaenomena/oratio.md#rule)

#### OR-1

[OR-1](phaenomena/oratio.md#rule): Direct speech depends on the verb of saying as `ccomp:reported`, wherever the verb stands: before the speech, after it, or inserted in it.

- `or-01a` *uenio, inquit, Romam*
    - *uenio* : head *inquit*, `ccomp:reported`
    - *inquit* : root, `VERB`, lemma *inquam*
    - *inquit en incise : le discours dépend de lui en ccomp:reported ; inquit est la racine*
- `or-01b` *Marcus dixit: ueni*
    - *ueni* : head *dixit*, `ccomp:reported`
    - *verbe de parole avant le discours, deux-points : un seul arbre*
- `or-01c` *ueni, ait*
    - *ueni* : head *ait*, `ccomp:reported`
    - *verbe de parole après le discours*
- `or-02d` *ait: num uenis?*
    - *uenis* : head *ait*, `ccomp:reported`
    - *question directe dans un discours direct : num reste discourse, la question n'est pas indirecte*
- `or-01e` *tum Scipio: ueniam*
    - *ueniam* : head *Scipio*, `parataxis`
    - *verbe de parole absent : Scipio promu, le discours en parataxis (Cic. rep. 1.14 ; II, § 14.25, 19.67)*

#### OR-2

[OR-2](phaenomena/oratio.md#rule): With a passive or impersonal verb of saying (*dictum est*, *scriptum est*, *legitur*, *dicitur*), direct speech is `csubj:reported`.

- `or-02` *dictum est: ama deum*
    - *ama* : head *dictum*, `csubj:reported`
    - *verbe de parole passif : csubj:reported*
- `or-02b` *legitur: diligite*
    - *diligite* : head *legitur*, `csubj:reported`
    - *verbe de parole passif simple : discours direct csubj:reported*
- `or-02c` *legitur: diligite, fratres*
    - *diligite* : head *legitur*, `csubj:reported`
    - *apostrophe dans un discours direct au passif : vocative du prédicat du discours, même en csubj:reported*

#### OR-3

[OR-3](phaenomena/oratio.md#rule): The verb of saying and the first sentence of the speech form a single tree, even when a colon separates them.

- `or-01b` *Marcus dixit: ueni*
    - *dixit* : root
    - *ueni* : head *dixit*, `ccomp:reported`
    - *verbe de parole avant le discours, deux-points : un seul arbre*
- `or-03b` *respondit: nolo*
    - *nolo* : head *respondit*, `ccomp:reported`
    - *deux-points : le verbe de parole et la première phrase du discours forment un seul arbre*

#### OR-4

[OR-4](phaenomena/oratio.md#rule): A verb of opinion, request or perception used as a parenthesis depends on the predicate of the clause as `parataxis:reporting`.

- `or-04a` *parce, precor, mihi*
    - *precor* : head *parce*, `parataxis:reporting`
    - *verbe de demande en parenthèse : parataxis:reporting*
- `or-04b` *uenit, credo, Marcus*
    - *credo* : head *uenit*, `parataxis:reporting`
    - *verbe d'opinion en parenthèse*
- `voc-06c` *dic, quaeso, quid uelis*
    - *quaeso* : head *dic*, `parataxis:reporting`
    - *quaeso en incise : parataxis:reporting*

#### OR-5

[OR-5](phaenomena/oratio.md#rule): A word that announces the speech (*hoc*, *haec*, *sic*, *ita*) keeps its own relation: `obj` for *hoc*, `advmod` for *sic*.

- `or-05` *sic respondit: nolo*
    - *sic* : head *respondit*, `advmod`
    - *nolo* : head *respondit*, `ccomp:reported`
    - *mot qui prépare le discours : il garde sa relation, le discours reste ccomp:reported*
- `or-05b` *hoc dixit: abi*
    - *hoc* : head *dixit*, `obj`
    - *abi* : head *dixit*, `ccomp:reported`

#### OR-6

[OR-6](phaenomena/oratio.md#rule): Indirect speech:

- `or-06a` *se Romam iturum esse*
    - *se* : head *iturum*, `nsubj`
    - *iturum* : root
    - *discours indirect libre : l'infinitif est racine, l'accusatif nsubj*
- `or-06b` *Caesar in Galliam reuerteretur*
    - *reuerteretur* : root
    - *ordre au subjonctif dans le discours indirect : racine*

#### OR-7

[OR-7](phaenomena/oratio.md#rule): A quotation used as a noun (*hoc ipsum «honeste, sapienter, iuste»*) takes the relation of its function (`nsubj`, `obj`, `nmod`).

- `or-07` *hoc ipsum honeste laudat*
    - *hoc* : head *honeste*, `det`
    - *honeste* : head *laudat*, `obj`
    - *citation employée comme un nom : relation de sa fonction, hoc son det*
- `or-07b` *illud «caue» placet*
    - *caue* : head *placet*, `nsubj`
    - *citation employée comme sujet : nsubj*

### Adverbial clauses

[Adverbial clauses](phaenomena/circumstantiales.md#rule)

#### CIR-1

[CIR-1](phaenomena/circumstantiales.md#rule): An adverbial clause depends on the predicate it modifies as `advcl`, with no semantic subtype.

- `ut-02a` *uenit ut uideret*
    - *ut* : head *uideret*, `mark`, `SCONJ`
    - *finale circonstancielle : advcl*
- `cir-01a` *cum uenisset, abiit*
    - *cum* : head *uenisset*, `mark`, `SCONJ`
    - *uenisset* : head *abiit*, `advcl`
    - *circonstancielle : advcl sans sous-type, subordonnant SCONJ mark*
- `cir-01b` *dixit se abiturum si pluisset*
    - *pluisset* : head *abiturum*, `advcl`
    - *circonstancielle dans une autre subordonnée : advcl du prédicat qu'elle modifie*

#### CIR-2

[CIR-2](phaenomena/circumstantiales.md#rule): The following are `SCONJ`:

- `ut-01d` *impedio quominus abeat*
    - *quominus* : `SCONJ`
    - *empêchement avec quominus : ccomp*
- `cir-01a` *cum uenisset, abiit*
    - *cum* : `SCONJ`
    - *circonstancielle : advcl sans sous-type, subordonnant SCONJ mark*
- `cir-01b` *dixit se abiturum si pluisset*
    - *si* : `SCONJ`
    - *circonstancielle dans une autre subordonnée : advcl du prédicat qu'elle modifie*
- `cir-02` *dum legit, quia fessus, postquam cenauit dormit*
    - *dum* : head *legit*, `mark`, `SCONJ`
    - *quia* : head *fessus*, `mark`, `SCONJ`
    - *postquam* : head *cenauit*, `mark`, `SCONJ`
    - *subordonnants : SCONJ (dum, quia, quamquam, postquam, licet)*
- `cir-02b` *licet fremant, manebo*
    - *licet* : head *fremant*, `mark`, `SCONJ`
    - *licet employé comme conjonction : SCONJ*
- `cir-02c` *ubi uenit, dixit*
    - *ubi* : head *uenit*, `mark`, `SCONJ`
    - *ubi temporel : SCONJ mark*
- `cir-02e` *efficite qui detur tibi*
    - *qui* : head *detur*, `mark`, `SCONJ`
    - *qui archaïque au sens d'ut*

#### CIR-3

[CIR-3](phaenomena/circumstantiales.md#rule): In the sense of place, *ubi*, *unde*, *quo* and *qua* are relative adverbs, not subordinators.

- `rel-02c` *ibo quo uoles*
    - *quo* : head *uoles*, `advmod:lmod`, `ADV`
    - *uoles* : head *ibo*, `advcl:relcl`
    - *relative autonome circonstancielle, adverbe relatif de lieu : advcl:relcl*
- `cir-02c` *ubi uenit, dixit*
    - *ubi* : `SCONJ`
    - *ubi temporel : SCONJ mark*
- `cir-03` *locus ubi pugnatum est*
    - *ubi* : head *pugnatum*, `advmod:lmod`, `ADV`
    - *pugnatum* : head *locus*, `acl:relcl`
    - *ubi de lieu après antécédent : ADV advmod:lmod, proposition acl:relcl*

#### CIR-4

[CIR-4](phaenomena/circumstantiales.md#rule): The position of the clause changes nothing.

- `cor-01` *ut sementem feceris, ita metes*
    - *feceris* : head *metes*, `advcl:cmp`
    - *ita* : head *metes*, `advmod`
    - *ut… ita : la comparative advcl:cmp du prédicat principal, ita advmod du même prédicat*
- `cir-04` *cum uenerit, tum loquar*
    - *uenerit* : head *loquar*, `advcl`
    - *tum* : head *loquar*, `advmod:tmod`
    - *corrélatif tum : advmod:tmod du prédicat principal ; la subordonnée ne s'y rattache pas ; cum + verbe fini… tum n'est pas une coordination (CIR, test 2)*

#### CIR-5

[CIR-5](phaenomena/circumstantiales.md#rule): Compound subordinators:

- `cir-05a` *simul ac uenit, abiit*
    - *simul* : head *uenit*, `mark`, `ADV`
    - *ac* : head *simul*, `fixed`
    - *subordonnant composé contigu : premier mot mark, qui garde sa catégorie (FIX-1), les suivants fixed*
- `cir-05b` *prius abiit quam uenimus*
    - *prius* : head *abiit*, `advmod:tmod`
    - *quam* : head *uenimus*, `mark`
    - *uenimus* : head *abiit*, `advcl`
    - *prius… quam séparés : prius advmod:tmod du prédicat principal, quam mark de la subordonnée*
- `cir-05c` *pro eo quod fecit, laudatur*
    - *eo* : head *laudatur*, `obl`
    - *fecit* : head *eo*, `acl`
    - *pro eo quod : eo obl, la proposition en quod acl de eo*
- `pre-07b` *ante quam uenit, abiit*
    - *ante* : `ADV`
    - *quam* : head *ante*, `fixed`
    - *ante quam écrit en deux mots : subordonnant composé*

#### CIR-6

[CIR-6](phaenomena/circumstantiales.md#rule): A verbless subordinate clause (*si quis*, *si forte*, *quamquam fessus*, *etsi iratus*, *nemo nisi Petrus*) is headed by the remnant promoted by [ELL-1](phaenomena/ellipsis.md#rule).

- `cir-06a` *quamquam fessus pugnauit*
    - *quamquam* : head *fessus*, `mark`
    - *fessus* : head *pugnauit*, `advcl`
    - *subordonnée sans verbe : le reste promu advcl, le subordonnant son mark*
- `cir-06b` *nemo nisi Petrus uenit*
    - *nisi* : head *Petrus*, `mark`, `SCONJ`
    - *Petrus* : `advcl`
    - *nisi « sauf » après une négation : advcl, non advcl:cmp (tête non fixée par la norme : relation seule)*

#### CIR-7

[CIR-7](phaenomena/circumstantiales.md#rule): *quamquam*, *etsi* or *tametsi* at the start of an independent sentence, meaning "and yet" (*quamquam quid loquor?*), stays `SCONJ` `mark`.

- `cir-07` *quamquam quid loquor?*
    - *quamquam* : head *loquor*, `mark`, `SCONJ`
    - *loquor* : root
    - *quamquam en tête d'une indépendante : mark, la proposition reste racine*
- `cir-07b` *etsi quid dicam*
    - *etsi* : head *dicam*, `mark`, `SCONJ`
    - *dicam* : root
    - *etsi « et pourtant » en tête de phrase : SCONJ mark, sa proposition racine*

#### CIR-8

[CIR-8](phaenomena/circumstantiales.md#rule): Two coordinated subordinate clauses: the second depends on the first as `conj` ([CO-1](phaenomena/coordinatio.md#rule)).

- `cir-08a` *si manseris et si abieris, gaudebo*
    - *si* : head *abieris*, `mark`
    - *abieris* : head *manseris*, `conj`
    - *deux subordonnées coordonnées, chacune avec son subordonnant : la seconde conj de la première*
- `cir-08b` *si uenies et manebis, gaudebo*
    - *si* : head *uenies*, `mark`
    - *manebis* : head *uenies*, `conj`
    - *subordonnant non répété : il ne se rattache qu'au premier conjoint*

#### CIR-9

[CIR-9](phaenomena/circumstantiales.md#rule): "Inverted" subordination: when *cum*, *donec* or *ni* introduces the main event (*uix agmen processerat, cum Galli…*; *labebar longius, ni me retinuissem*), form decides, not meaning.

- `cir-09a` *uix agmen processerat cum Galli instant*
    - *processerat* : root
    - *instant* : head *processerat*, `advcl`
    - *cum inversé : la forme décide*

#### CIR-10

[CIR-10](phaenomena/circumstantiales.md#rule): Stacked subordinators (*nisi si*, *nisi quod*, *praeterquam quod*, *praeterquam si*, *quasi si*, *tamquam si*, *ut si*, *ac si*, *ut ne*) are not a fixed expression ([FIX-2](phaenomena/fixed.md#rule)).

- `cir-10a` *non ibo nisi si iusseris*
    - *nisi* : head *iusseris*, `mark`
    - *si* : head *iusseris*, `mark`
    - *nisi si : deux mark*

#### CIR-11

[CIR-11](phaenomena/circumstantiales.md#rule): Rejected cause followed by the true one (*non quo… sed quia*, *non quod… sed*, *non quin… sed quia*): the two clauses are coordinated.

- `cir-11a` *taceo non quo timeam sed quia pudet*
    - *non* : head *timeam*, `advmod:neg`
    - *quo* : head *timeam*, `mark`
    - *timeam* : head *taceo*, `advcl`
    - *pudet* : head *timeam*, `conj`
    - *cause niée, puis cause vraie*

#### CIR-12

[CIR-12](phaenomena/circumstantiales.md#rule): A linking word at the start of a main clause that follows its subordinate clause (*si…, at…*, *cum…, et…*, *si…, ergo…*, *ubi…, tum…*): subordinate and main clause are not coordinated.

- `cir-12a` *si non potes at certe uelis*
    - *potes* : head *uelis*, `advcl`
    - *at* : head *uelis*, `cc`
    - *at en tête de l'apodose : cc sans conj*

#### CIR-13

[CIR-13](phaenomena/circumstantiales.md#rule): A subordinate clause that comments on the utterance rather than the event (*ut ita dicam*, *ne multa dicam*, *nisi fallor*, *si quaeris*, *si me amas*) keeps the relation its subordinator gives it: `advcl` of the main predicate, or `advcl` of the word commented on if it bears on that word alone.

- `cir-13a` *ut ita dicam mors dormit*
    - *dicam* : head *dormit*, `advcl`
    - *ut ita dicam : advcl, non parataxis*
- `cor-06f` *quantum scio, abiit*
    - *scio* : head *abiit*, `advcl:cmp`
    - *quantum scio : comparative, comme quantum potest*
- `cir-13f` *quod sciam, abiit*
    - *sciam* : head *abiit*, `advcl:relcl`
    - *quod sciam : relative autonome*

#### CIR-14

[CIR-14](phaenomena/circumstantiales.md#rule): Condition without a subordinator.

- `cir-14a` *absque te esset perissem*
    - *te* : head *esset*, `obl`
    - *esset* : head *perissem*, `advcl`
    - *absque te esset*

### Questions

[Questions](phaenomena/interrogatio.md#rule)

#### INT-1

[INT-1](phaenomena/interrogatio.md#rule): A direct question has no structure of its own.

- `rel-05` *nescio quid dicas*
    - *quid* : head *dicas*, `obj`
    - *interrogative indirecte : ccomp, pas de :relcl*
- `det-03` *quae res te mouet?*
    - *quae* : head *res*, `det`
    - *interrogatif accordé à un nom : DET det, lemme quis*
- `int-01a` *quis uenit?*
    - *quis* : head *uenit*, `nsubj`, `PRON`, lemma *quis*
    - *uenit* : root
    - *pronom interrogatif : garde sa fonction ; racine = le prédicat*
- `int-01b` *ubi es?*
    - *ubi* : head *es*, `advmod:lmod`, `ADV`
    - *adverbes interrogatifs de lieu, de temps et autres*
- `int-01c` *quando uenies?*
    - *quando* : head *uenies*, `advmod:tmod`, `ADV`
- `int-01d` *quare fugis?*
    - *quare* : head *fugis*, `advmod`, `ADV`, not split
    - *quare : adverbe simple, non découpé*

#### INT-2

[INT-2](phaenomena/interrogatio.md#rule): The enclitic *-ne* is a token separate from its host, within a multiword token (*potesne* → *potes* + *ne*), like *-que* ([CO-3](phaenomena/coordinatio.md#rule)).

- `int-02` *uidesne?*
    - *ne* : head *uides*, `discourse`, `PART`, lemma *ne*, split in *uidesne*
    - *-ne enclitique : token séparé, PART discourse du prédicat*
- `int-02b` *tune uenis?*
    - *ne* : head *uenis*, `discourse`
    - *-ne sur un mot qui n'est pas le prédicat : il dépend du prédicat*
- `int-05e` *quaero ueneritne*
    - *ne* : lemma *ne*, split in *ueneritne*
    - *-ne en question indirecte : marque de subordination, PART mark du prédicat de la question (Pinkster § 15.50)*
- `int-05f` *uenitne?*
    - *ne* : head *uenit*, `discourse`, `PART`
    - *-ne en question directe : PART discourse, la phrase a sa force propre*

#### INT-3

[INT-3](phaenomena/interrogatio.md#rule): The question particles *num*, *nonne*, *numquid*, *ecquid*, *utrum*, *utrumne* ("one particle", Pinkster I, § 6.20) and *an* are `PART`.

- `det-03h` *ecquis homo uenit?*
    - *ecquis* : `DET`
    - *ecquis épithète d'un nom : DET det, lemme ecquis*
- `det-03i` *ecquis uenit?*
    - *ecquis* : `PRON`
    - *ecquis employé seul : PRON*
- `int-03` *num dubitas?*
    - *num* : head *dubitas*, `discourse`, `PART`
    - *num, nonne : PART discourse dans une question directe*
- `int-03b` *nonne uides?*
    - *nonne* : head *uides*, `discourse`, `PART`
- `int-04a` *utrum uenis an manes?*
    - *utrum* : `PART`
    - *utrum… an : le second membre conj du premier, an son coordonnant CCONJ cc, utrum discourse du premier*
- `int-04b` *an amas?*
    - *an* : `PART`
    - *an seul ouvrant une question simple : PART discourse, non CCONJ*
- `or-02d` *ait: num uenis?*
    - *num* : head *uenis*, `discourse`, `PART`
    - *question directe dans un discours direct : num reste discourse, la question n'est pas indirecte*
- `int-03c` *utrumne uirum malis?*
    - *utrumne* : head *malis*, `discourse`, `PART`
    - *utrumne, une seule particule (I, § 6.20 ; Cic. Inv. 1.51)*

#### INT-4

[INT-4](phaenomena/interrogatio.md#rule): In an alternative question (*utrum… an…*, *-ne… an…*, *… an…*), the second member is `conj` of the first ([CO-1](phaenomena/coordinatio.md#rule)), and *an* is its coordinator, `CCONJ` `cc`.

- `int-04a` *utrum uenis an manes?*
    - *utrum* : head *uenis*, `discourse`
    - *an* : head *manes*, `cc`, `CCONJ`
    - *manes* : head *uenis*, `conj`
    - *utrum… an : le second membre conj du premier, an son coordonnant CCONJ cc, utrum discourse du premier*
- `int-04b` *an amas?*
    - *an* : head *amas*, `discourse`, `PART`
    - *an seul ouvrant une question simple : PART discourse, non CCONJ*
- `int-04c` *uenis necne?*
    - *necne* : head *uenis*, `conj`, `ADV`
    - *necne : second membre réduit, conj du premier prédicat*

#### INT-5

[INT-5](phaenomena/interrogatio.md#rule): An indirect question is `ccomp` of the verb that governs it.

- `int-05a` *quaero num ueniat*
    - *num* : head *ueniat*, `mark`, `PART`
    - *ueniat* : head *quaero*, `ccomp`
    - *question indirecte : ccomp ; la particule mark (INT-5)*
- `int-05e` *quaero ueneritne*
    - *ne* : head *uenerit*, `mark`, `PART`
    - *-ne en question indirecte : marque de subordination, PART mark du prédicat de la question (Pinkster § 15.50)*
- `int-05f` *uenitne?*
    - *ne* : `discourse`
    - *-ne en question directe : PART discourse, la phrase a sa force propre*
- `int-05b` *incertum est utrum ueniat*
    - *utrum* : head *ueniat*, `mark`
    - *ueniat* : head *incertum*, `csubj`
    - *question indirecte sujet : csubj*
- `int-05c` *quaeritur utrum mundus aeternus sit*
    - *aeternus* : head *quaeritur*, `csubj:pass`
    - *question indirecte après un passif : csubj:pass*
- `int-05d` *scio ubi sit*
    - *ubi* : head *sit*, `advmod:lmod`
    - *sit* : head *scio*, `ccomp`
    - *l'adverbe interrogatif garde sa fonction : pas de mark*
- `neg-01b` *haud scio an ueniat*
    - *an* : head *ueniat*, `mark`

#### INT-6

[INT-6](phaenomena/interrogatio.md#rule): Interrogative *si* (*quaero si*, *exspecto si*, *uide si*) and the non-enclitic *ne* of "pseudo-questions" (*uide ne*) are `SCONJ` `mark`, as elsewhere.

- `int-06a` *quaero si ueniat*
    - *si* : head *ueniat*, `mark`, `SCONJ`
    - *ueniat* : head *quaero*, `ccomp`
    - *si interrogatif : SCONJ mark, la proposition ccomp*
- `int-06b` *uide ne cadas*
    - *ne* : head *cadas*, `mark`, `SCONJ`
    - *cadas* : head *uide*, `ccomp`
    - *uide ne : ne SCONJ mark, ccomp*

#### INT-7

[INT-7](phaenomena/interrogatio.md#rule): Some expressions are used as indefinites: *nescio quis*, *nescio quid*, *nescio qui* + noun, *nescio quomodo*, *nescio an*.

- `int-07` *grande nescio quid parat*
    - *nescio* : head *parat*, `obj`
    - *quid* : head *nescio*, `fixed`
    - *nescio quid indéfini : nescio tête avec la relation du constituant, quid fixed*
- `int-07b` *nescio quid paret*
    - *quid* : head *paret*, `obj`
    - *paret* : head *nescio*, `ccomp`
    - *l'interrogatif a son propre verbe : interrogative indirecte (INT-5), pas d'expression figée*
- `int-07c` *nescio qua dulcedine capitur*
    - *nescio* : head *dulcedine*, `det`
    - *qua* : head *nescio*, `fixed`
    - *nescio qui + nom : nescio det du nom*
- `int-07d` *nescio quem uideo*
    - *nescio* : head *uideo*, `obj`
    - *quem* : head *nescio*, `fixed`
    - *nescio quem : quis décliné dans l'expression figée (I, § 7.135)*

#### INT-8

[INT-8](phaenomena/interrogatio.md#rule): A verbless question (*quid?*, *quid tum?*, *cur?*, *quo mihi fortunam?*) follows [SV-1](phaenomena/sine-verbo.md#rule) and [ELL-1](phaenomena/ellipsis.md#rule): the promoted remnant is the root.

- `int-08a` *quid tum?*
    - *quid* : root, `PRON`
    - *tum* : head *quid*, `orphan`
    - *question sans verbe : le reste promu est la racine (obj avant advmod)*
- `int-08b` *quid?*
    - *quid* : root, `PRON`
    - *quid ? seul : PRON racine*

#### INT-9

[INT-9](phaenomena/interrogatio.md#rule): An exclamation (*quam magnus!*, *ut…!*, *qualis artifex pereo!*) is treated like a direct question.

- `int-09` *quam magnus est!*
    - *quam* : head *magnus*, `advmod`, `ADV`
    - *quam exclamatif : ADV advmod du mot qu'il modifie*
- `int-09b` *ut fallit!*
    - *ut* : head *fallit*, `advmod`, `ADV`
    - *ut exclamatif : ADV advmod du mot modifié*

#### INT-10

[INT-10](phaenomena/interrogatio.md#rule): Proleptic accusative ("pseudo-object"): an accusative of the main verb that is at the same time the subject of the object clause (*nosti Marcellum quam tardus sit*) is `obj` of the main verb.

- `int-10` *nosti hominem quam tardus sit*
    - *hominem* : head *nosti*, `obj`
    - *tardus* : head *nosti*, `ccomp`
    - *accusatif proleptique : obj du verbe principal, la question indirecte reste ccomp (Pinkster I, § 9.17)*

#### INT-11

[INT-11](phaenomena/interrogatio.md#rule): *si*, *quasi*, *tamquam*: argument or adjunct.

- `int-11a` *circumfunduntur si aditum reperiant*
    - *reperiant* : head *circumfunduntur*, `advcl`
    - *si « pour voir si » après un verbe d'action*
- `int-11b` *simulat quasi eat*
    - *eat* : head *simulat*, `ccomp`
    - *simulo quasi : argument*

### Negation

[Negation](phaenomena/negatio.md#rule)

#### NEG-1

[NEG-1](phaenomena/negatio.md#rule): *non*, *haud* and the adverb *nē* (prohibitive, and the first part of *ne… quidem*) are `PART`, with the feature `Polarity=Neg`.

- `cop-01c` *uita non est breuis*
    - *non* : head *breuis*, `advmod:neg`, `PART`, features `Polarity=Neg`
    - *la négation de la proposition dépend du prédicat nominal, non de la copule*
- `neg-01` *non uenit*
    - *non* : head *uenit*, `advmod:neg`, `PART`, features `Polarity=Neg`
    - *négation de proposition : PART advmod:neg du verbe, Polarity=Neg*
- `neg-01b` *haud scio an ueniat*
    - *haud* : head *scio*, `advmod:neg`, `PART`, features `Polarity=Neg`
- `neg-03a` *ne timete*
    - *ne* : head *timete*, `advmod:neg`, `PART`, features `Polarity=Neg`
    - *ne prohibitif dans une indépendante : PART advmod:neg*

#### NEG-2

[NEG-2](phaenomena/negatio.md#rule): Two kinds of negation are distinguished:

- `cop-01c` *uita non est breuis*
    - *non* : head *breuis*, `advmod:neg`
    - *la négation de la proposition dépend du prédicat nominal, non de la copule*
- `obq-03` *non scholae sed uitae discimus*
    - *non* : head *scholae*, `advmod:neg`
    - *datif d'intérêt : obl ; négation locale sur le constituant*
- `ut-01f` *efficit ut non timeam*
    - *non* : head *timeam*, `advmod:neg`
    - *ut non : ccomp, non nie le verbe de la complétive*
- `neg-01` *non uenit*
    - *non* : head *uenit*, `advmod:neg`
    - *négation de proposition : PART advmod:neg du verbe, Polarity=Neg*
- `neg-02a` *non magnum modum habet*
    - *non* : head *magnum*, `advmod:neg`
    - *négation locale : le négateur dépend du constituant nié*
- `neg-02b` *non puto esse uenales*
    - *non* : head *puto*, `advmod:neg`
    - *la négation reste où elle est écrite, même si elle porte sur l'infinitive*
- `neg-02c` *in deo non sunt accidentia*
    - *non* : head *sunt*, `advmod:neg`
    - *exemple de la fiche : in deo non sunt accidentia, non dépend de sunt*

#### NEG-3

[NEG-3](phaenomena/negatio.md#rule): Adverb *nē* and conjunction *nē* are two words with the same lemma *ne*:

- `ut-01a` *timeo ne ueniat*
    - *ne* : head *ueniat*, `mark`, `SCONJ`
    - *crainte : ne SCONJ mark, la proposition ccomp*
- `int-06b` *uide ne cadas*
    - *ne* : head *cadas*, `mark`, `SCONJ`
    - *uide ne : ne SCONJ mark, ccomp*
- `neg-03a` *ne timete*
    - *ne* : head *timete*, `advmod:neg`, `PART`
    - *ne prohibitif dans une indépendante : PART advmod:neg*
- `neg-03b` *cauebat ne caderet*
    - *ne* : head *caderet*, `mark`, `SCONJ`
    - *ne subordonnant : SCONJ mark*

#### NEG-4

[NEG-4](phaenomena/negatio.md#rule): In *ne… quidem*, *ne* (`PART` `advmod:neg`) and *quidem* (`PART` `discourse`) both depend on the word they enclose, which is the word in focus (in *ne epistula quidem*, it is *epistula*).

- `neg-04a` *ne epistulam quidem misit*
    - *ne* : head *epistulam*, `advmod:neg`, `PART`
    - *quidem* : head *epistulam*, `discourse`, `PART`
    - *ne… quidem : tous deux dépendent du mot mis en relief*
- `neg-04b` *ne quidem uenit*
    - *ne* : head *uenit*, `advmod:neg`
    - *quidem* : head *ne*, `fixed`
    - *ne quidem en contact : quidem fixed de ne*

#### NEG-5

[NEG-5](phaenomena/negatio.md#rule): *nec*, *neque*, *neue* and *neu* are `CCONJ` with `Polarity=Neg`, and are never split ([CO-3](phaenomena/coordinatio.md#rule)).

- `co-02d` *nec uenit nec scripsit*
    - *nec* : head *uenit*, `cc`, `CCONJ`, features `Polarity=Neg`
    - *nec* : head *scripsit*, `cc`
    - *nec… nec : chaque nec est cc de son conjoint ; nec n'est pas découpé, lemme neque*
- `neg-05` *nec Caesar uenit*
    - *nec* : head *Caesar*, `advmod:neg`, `PART`, features `Polarity=Neg`
    - *nec « pas même », sans conjoint : PART advmod:neg du mot mis en relief*

#### NEG-6

[NEG-6](phaenomena/negatio.md#rule): Negative words keep their category and function, with the feature `PronType=Neg`:

- `det-02b` *nihil uidit*
    - *nihil* : `PRON`, features `PronType=Neg`
    - *nihil et nemo PRON avec PronType=Neg*
- `neg-06a` *numquam uenit*
    - *numquam* : head *uenit*, `advmod:tmod`, `ADV`, features `PronType=Neg`
    - *numquam ADV advmod:tmod*
- `neg-06e` *nusquam latet*
    - *nusquam* : head *latet*, `advmod:lmod`, `ADV`
    - *nusquam ADV advmod:lmod*
- `neg-06b` *nihil moror*
    - *nihil* : head *moror*, `obl`
    - *nihil adverbial : obl*
- `neg-06c` *nulla spes erat*
    - *nulla* : `DET`, features `PronType=Neg`
    - *nullus DET*
- `neg-06f` *nequaquam cessit*
    - *nequaquam* : head *cessit*, `advmod`, `ADV`
    - *nequaquam ADV advmod*
- `neg-06d` *nonnulli uenerunt*
    - *nonnulli* : `DET`, not split
    - *nonnulli : un seul mot*
- `neg-08a` *nemo non uenit*
    - *nemo* : `PRON`
    - *deux négations : chacune son analyse, aucune fusion*

#### NEG-7

[NEG-7](phaenomena/negatio.md#rule): A negation can stand alone when the rest of the clause is understood: *an non?*, *si non*, *uel non*, *non ego*.

- `neg-07a` *uenies an non?*
    - *non* : head *uenies*, `conj`
    - *négation seule, reste promu : non conj du premier prédicat, an son cc*
- `neg-07c` *non ego*
    - *non* : head *ego*, `orphan`
    - *ego* : root
    - *non ego : ego promu selon ELL-1, non orphan*
- `neg-07b` *si non, abibo*
    - *non* : head *abibo*, `advcl`
    - *si non : non promu prend la relation advcl de la proposition absente*

#### NEG-8

[NEG-8](phaenomena/negatio.md#rule): When a clause has several negators (*non nihil*, *nemo non*, *non nescio*, *neque… non*), each one gets its own analysis under NEG-1 to NEG-6.

- `neg-08a` *nemo non uenit*
    - *nemo* : head *uenit*, `nsubj`
    - *non* : head *uenit*, `advmod:neg`
    - *deux négations : chacune son analyse, aucune fusion*
- `neg-08b` *non nihil profecit*
    - *non* : head *nihil*, `advmod:neg`
    - *nihil* : head *profecit*, `obl`
    - *non nihil : non nie nihil (négation locale)*

#### NEG-9

[NEG-9](phaenomena/negatio.md#rule): Three further cases:

- `or-05` *sic respondit: nolo*
    - *nolo* : `VERB`
    - *mot qui prépare le discours : il garde sa relation, le discours reste ccomp:reported*
- `neg-01b` *haud scio an ueniat*
    - *an* : head *ueniat*, `mark`
    - *ueniat* : head *scio*, `ccomp`
- `neg-09a` *noli abire*
    - *noli* : `VERB`, lemma *nolo*
    - *abire* : head *noli*, `xcomp`
    - *noli + infinitif : nolo VERB, l'infinitif xcomp*
- `neg-09b` *caue facias*
    - *facias* : head *caue*, `ccomp`
    - *caue + subjonctif sans subordonnant : ccomp*

#### NEG-10

[NEG-10](phaenomena/negatio.md#rule): *minus* used as a mild negation (*minus probari* "not to be approved") remains the adverb *minus* (lemma *parum*, `ADV`), `advmod` of the word it modifies, without `Polarity=Neg`: only the negators of NEG-1 (*non*, *haud*, adverbial *ne*) and *nec* "not even" (NEG-5) are `advmod:neg`.

- `neg-10a` *id minus probatur*
    - *minus* : head *probatur*, `advmod`, `ADV`, lemma *parum*
    - *minus, négation atténuée : ADV advmod sous le lemme parum, non advmod:neg (Pinkster I, § 8.20)*
- `neg-10b` *si minus, scribe*
    - *minus* : head *scribe*, `advcl`
    - *si minus « sinon » : minus reste promu, advcl*

#### NEG-11

[NEG-11](phaenomena/negatio.md#rule): *nullus* "not at all" agreeing with a definite subject or object (*is nullus uenit*, *tu nullus affueris*) does not quantify the noun: it negates the action.

- `neg-11a` *is nullus uenit*
    - *nullus* : head *uenit*, `advcl:pred`
    - *nullus « pas du tout »*

#### NEG-12

[NEG-12](phaenomena/negatio.md#rule): Itemized negation: after a negative word, *neque… neque*, *nec… nec* or *aut… aut* list what it negates (*neminem, neque amicum neque cognatum*).

- `neg-12a` *neminem habeo neque amicum neque cognatum*
    - *neque* : head *amicum*, `cc`
    - *amicum* : head *neminem*, `appos`
    - *cognatum* : head *amicum*, `conj`
    - *négation détaillée par neque… neque*

### Particles and connectives

[Particles and connectives](phaenomena/particulae.md#rule)

#### PAR-1

[PAR-1](phaenomena/particulae.md#rule): Coordinators keep their analysis when they link two sentences: *et*, *-que*, *atque*, *ac*, *nec*, *neque*, *aut*, *uel*, *sed*, *at*, *ast*, *atqui*, *uerum* and *ceterum* ("but", "for the rest").

- `par-01` *sed abiit*
    - *sed* : head *abiit*, `cc`, `CCONJ`
    - *coordonnant en tête de phrase : CCONJ cc de la racine*
- `par-01c` *ceterum uos considerate*
    - *ceterum* : head *considerate*, `cc`, `CCONJ`
    - *ceterum « mais » : coordonnant CCONJ cc, comme sed*
- `par-01b` *at ille negat*
    - *at* : head *negat*, `cc`, `CCONJ`
    - *at en tête de phrase : CCONJ cc de la racine*

#### PAR-2

[PAR-2](phaenomena/particulae.md#rule): Connectives and interactional particles are `PART` and depend as `discourse` (PAR-3): *nam*, *namque*, *enim*, *etenim*, *autem*, *igitur*, *itaque*, *ergo*, *quippe*, *nempe*, *quidem*, *equidem*, *ne* (*nae*) "indeed", and connective *uero*.

- `par-02a` *nam Caesar uenit*
    - *nam* : head *uenit*, `discourse`, `PART`
    - *connecteurs PART discourse : nam, igitur*
- `par-02b` *Caesar igitur uenit*
    - *igitur* : head *uenit*, `discourse`, `PART`
    - *igitur PART discourse, jamais cc*
- `par-02c` *itaque abiit*
    - *itaque* : head *abiit*, `discourse`, `PART`, lemma *itaque*
    - *itaque : PART discourse, un seul mot, lemme itaque*
- `par-02d` *ergo uenit*
    - *ergo* : head *uenit*, `discourse`, `PART`
    - *ergo : particule d'interaction, PART discourse comme igitur*
- `par-02e` *Caesar uero uenit*
    - *uero* : head *uenit*, `discourse`, `PART`
    - *uero postposé, seul connecteur : PART discourse*
- `par-02g` *sed uero Caesar uenit*
    - *uero* : head *uenit*, `advmod`, `ADV`
    - *uero après un coordonnant : adverbe « vraiment », ADV advmod*
- `par-02h` *quippe omnes didicimus*
    - *quippe* : head *didicimus*, `discourse`, `PART`
    - *quippe connecteur : PART discourse*
- `par-02f` *hic enim uenit*
    - *enim* : head *uenit*, `discourse`, `PART`
    - *enim et autem : PART discourse*
- `par-03a` *cum autem uenisset, abiit*
    - *autem* : `PART`
    - *connecteur dans une subordonnée initiale : il dépend du prédicat principal*
- `li-03` *nae stultus es*
    - *nae* : `PART`
    - *nae « certes » ⇒ ne ; PART comme equidem (I, § 6.2)*
- `gen-01b` *ille quidem uenit*
    - *quidem* : `discourse`
    - *règle qui nomme le lemme contre règle de classe : quidem est PART (LA-7), non ADV comme les adverbes*

#### PAR-3

[PAR-3](phaenomena/particulae.md#rule): A sentence connective depends on the predicate of the sentence it links to the previous one, that is, the main predicate.

- `sv-02` *Petrus autem ad eam*
    - *autem* : head *Petrus*, `discourse`
    - *verbe plein seulement suggéré (« alla ») : ellipse, le sujet est promu*
- `par-03a` *cum autem uenisset, abiit*
    - *autem* : head *abiit*, `discourse`
    - *connecteur dans une subordonnée initiale : il dépend du prédicat principal*
- `par-03b` *in eo autem anno obiit*
    - *autem* : head *obiit*, `discourse`
    - *connecteur dans un constituant : il dépend du prédicat principal*
- `par-03c` *uenit, nihil dixit; abiit enim*
    - *enim* : head *abiit*, `discourse`
    - *dans une proposition coordonnée : il dépend du prédicat de ce conjoint*

#### PAR-4

[PAR-4](phaenomena/particulae.md#rule): Linking adverbs are `ADV` `advmod` of the predicate: *tamen*, *contra*, *nihilominus*, *porro*, *praeterea*, *proinde*, *item*, *itidem*, *ideo*, *idcirco*, *propterea*, *ita*, *sic*.

- `par-04` *tamen certe uenit*
    - *tamen* : head *uenit*, `advmod`, `ADV`
    - *certe* : head *uenit*, `advmod`, `ADV`
    - *adverbes de liaison et d'attitude : ADV advmod*
- `par-04b` *praeterea deinde uenit*
    - *praeterea* : head *uenit*, `advmod`, `ADV`
    - *deinde* : head *uenit*, `advmod:tmod`, `ADV`
    - *adverbe de liaison ADV advmod ; adverbe de temps advmod:tmod*

#### PAR-5

[PAR-5](phaenomena/particulae.md#rule): A restatement introduced by *id est*, *hoc est*, *scilicet*, *uidelicet* or *nempe* ("that is", "namely") depends on what it restates: as `appos` if it is nominal, as `parataxis` if it is a clause.

- `par-05a` *Caesarem, id est ducem, uidi*
    - *id* : head *ducem*, `advmod`, `DET`
    - *est* : head *id*, `fixed`
    - *ducem* : head *Caesarem*, `appos`
    - *id est : id tête, est fixed, l'ensemble advmod de la reformulation nominale (appos)*
- `par-05b` *Romam, scilicet urbem petiit*
    - *scilicet* : head *urbem*, `advmod`, `ADV`
    - *urbem* : head *Romam*, `appos`
    - *scilicet : ADV advmod de la reformulation*

#### PAR-6

[PAR-6](phaenomena/particulae.md#rule): When a sentence has several particles (*sed tamen*, *at enim*, *et quidem*), each gets its own analysis, and all depend on the same predicate.

- `par-06` *sed tamen uenit*
    - *sed* : head *uenit*, `cc`
    - *tamen* : head *uenit*, `advmod`
    - *plusieurs particules : chacune son analyse, toutes du même prédicat*
- `par-06b` *at enim uenit*
    - *at* : head *uenit*
    - *enim* : head *uenit*
    - *at enim : chaque particule dépend du prédicat, non l'une de l'autre*
- `par-06c` *nam et Caesar uenit*
    - *nam* : head *uenit*, `discourse`
    - *et* : head *Caesar*, `advmod:emph`
    - *nam et : et « aussi », emphase du mot qui suit, non particule de liaison (II, § 22.21)*

#### PAR-7

[PAR-7](phaenomena/particulae.md#rule): Particles (`PART`).

- `par-02d` *ergo uenit*
    - *ergo* : `PART`
    - *ergo : particule d'interaction, PART discourse comme igitur*
- `par-02f` *hic enim uenit*
    - *enim* : `PART`
    - *enim et autem : PART discourse*
- `par-04` *tamen certe uenit*
    - *tamen* : `ADV`
    - *adverbes de liaison et d'attitude : ADV advmod*

### Prepositions

[Prepositions](phaenomena/praepositiones.md#rule)

#### PRE-1

[PRE-1](phaenomena/praepositiones.md#rule): A preposition is `ADP`, with the feature `AdpType=Prep`.

- `oc-05` *eum pro hoste habuit*
    - *pro* : head *hoste*, `case`, `ADP`, features `AdpType=Prep`
    - *attribut introduit par pro : xcomp, pro son case*
- `pre-01a` *magna cum laude uicit*
    - *cum* : head *laude*, `case`, `ADP`, features `AdpType=Prep`
    - *préposition antéposée à l'adjectif : case du nom, jamais de l'adjectif*
- `pre-01b` *qua de causa abiit*
    - *de* : head *causa*, `case`
    - *qua de causa : de case de causa*
- `gen-11c` *ab urbe uenit*
    - *ab* : head *urbe*, `case`
    - *même préposition devant un nom : obl et case*

#### PRE-2

[PRE-2](phaenomena/praepositiones.md#rule): A postposition gets the same analysis, with `AdpType=Post`: *tenus* (*Tauro tenus*), *uersus* (*Romam uersus*).

- `pre-02a` *Tauro tenus regnauit*
    - *tenus* : head *Tauro*, `case`, `ADP`, features `AdpType=Post`
    - *postposition tenus : AdpType=Post*
- `pre-02b` *mecum uenit*
    - *me* : head *uenit*, `obl`
    - *cum* : head *me*, `case`, `ADP`, features `AdpType=Post`, split in *mecum*
    - *mecum : mot multi-tokens, le pronom porte la relation, cum case (Post)*
- `pre-02c` *quem contra pugnauit*
    - *contra* : head *quem*, `case`, `ADP`, features `AdpType=Prep`
    - *préposition après son régime : case, AdpType=Prep*

#### PRE-3

[PRE-3](phaenomena/praepositiones.md#rule): *causa*, *gratia* and *fine* / *fini* ("for the sake of", "as far as") with a genitive remain `NOUN`.

- `ger-02b` *pacis petendae causa uenerunt*
    - *causa* : head *uenerunt*, `obl`, `NOUN`
    - *génitif + causa : le groupe est acl de causa (GER-4 l'emporte sur le nmod de PRE-3, GEN-1), le nom nsubj:pass*
- `pos-03` *huius rei causa uenit*
    - *causa* : head *uenit*, `obl`
    - *démonstratif accordé au génitif avec un nom au génitif : det*
- `pre-03a` *mea causa fecit*
    - *mea* : head *causa*, `det`
    - *causa* : head *fecit*, `obl`, `NOUN`
    - *mea causa : causa NOUN, le possessif det*
- `pre-03b` *honoris causa dixit*
    - *honoris* : head *causa*, `nmod`
    - *causa* : `NOUN`
    - *honoris causa : le génitif nmod de causa*
- `pre-03c` *illius ergo uenit*
    - *ergo* : head *illius*, `case`, `ADP`, features `AdpType=Post`
    - *ergo + génitif : ADP case postposé*

#### PRE-4

[PRE-4](phaenomena/praepositiones.md#rule): The same word can be a preposition or an adverb: *ante*, *post*, *contra*, *circa*, *circum*, *prope*, *iuxta*, *supra*, *infra*, *intra*, *extra*, *ultra*, *citra*, *coram*, *pone*, *subter*, *super*, *propter*, *praeter*, *secundum*, *usque*, *clam*, *palam*, *aduersus* (*aduersum*), *circiter*, *subtus*, *simul*, *procul*, *foras*, *foris*.

- `cmp-06b` *paulo ante uenit*
    - *ante* : head *uenit*, `advmod:tmod`, `ADV`
    - *paulo ante : ante adverbe de temps, paulo (paulus, et non l'adverbe) obl de ante*
- `pre-04a` *ante lucem surrexit*
    - *ante* : head *lucem*, `case`, `ADP`
    - *ante qui régit un cas : ADP case*
- `pre-04b` *post uenit*
    - *post* : head *uenit*, `advmod:tmod`, `ADV`
    - *post sans régime au sens de temps : ADV advmod:tmod, même lemme*
- `pre-04c` *circa errant*
    - *circa* : head *errant*, `advmod:lmod`, `ADV`
    - *circa adverbe de lieu : advmod:lmod*
- `pre-04d` *multis post annis rediit*
    - *post* : head *rediit*, `advmod:tmod`, `ADV`
    - *annis* : head *post*, `obl`
    - *multis post annis : l'ablatif obl de l'adverbe post, post advmod:tmod du verbe*
- `pre-04e` *ad quadraginta milites ceciderunt*
    - *ad* : head *quadraginta*, `advmod`, `ADV`
    - *ad devant un nombre : ADV advmod du nombre*
- `pre-04f` *clam patrem abiit*
    - *clam* : head *patrem*, `case`, `ADP`
    - *clam « à l'insu de » qui régit l'accusatif : ADP case, même lemme que l'adverbe*
- `gen-08b` *ante uenit*
    - *ante* : head *uenit*, `advmod:tmod`, `ADV`
    - *préposition ou adverbe selon l'emploi : ante sans régime est ADV*
- `co-10b` *in urbe et extra sepulti sunt*
    - *extra* : head *urbe*, `conj`, `ADV`
    - *in urbe et extra : extra sans régime est un adverbe, conj du nom (Pinkster 1972, § 9.1)*
- `pre-04p` *cum equis plus quingentis uenit*
    - *plus* : head *quingentis*, `advmod`, `ADV`, lemma *multum*
    - *plus devant un nombre sans quam : ADV advmod, le nombre garde son cas (Pinkster 1972, § 9.1, n. 6)*

#### PRE-5

[PRE-5](phaenomena/praepositiones.md#rule): *usque* or *inde* before a preposition (*usque ad mortem*, *usque in finem*, *inde a principio*) is `ADV` `advmod` of the noun governed by that preposition.

- `pre-05a` *usque ad mortem pugnauit*
    - *usque* : head *mortem*, `advmod`, `ADV`
    - *usque devant une préposition : ADV advmod du nom régi*
- `pre-05b` *usque Romam uenit*
    - *usque* : head *Romam*, `case`, `ADP`
    - *usque devant un nom sans préposition : ADP case*
- `pre-05d` *inde a principio impudens uidetur*
    - *inde* : head *principio*, `advmod`, `ADV`
    - *inde devant une préposition (Pl. Bac. 1006 ; I, § 10.35)*

#### PRE-6

[PRE-6](phaenomena/praepositiones.md#rule): A preposition before an adverb (*ex inde*, *de repente*, *a foris*, *in perpetuum*, *de improuiso*) depends on that word as `case`.

- `pre-06` *de repente uenit*
    - *de* : head *repente*, `case`, `ADP`
    - *repente* : head *uenit*, `advmod`
    - *préposition devant un adverbe : case de l'adverbe, le groupe prend la relation de l'adverbe*
- `pre-06b` *postea uenit*
    - *postea* : not split
    - *adverbe écrit en un mot : pas de découpage*

#### PRE-7

[PRE-7](phaenomena/praepositiones.md#rule): A preposition that introduces a clause is `mark` of the clause's predicate, not `case` ([GEN-11](phaenomena/principia.md#rule)).

- `cir-05c` *pro eo quod fecit, laudatur*
    - *pro* : head *eo*, `case`
    - *pro eo quod : eo obl, la proposition en quod acl de eo*
- `pre-07a` *inter ualere et aegrotare multum interest*
    - *inter* : head *ualere*, `mark`
    - *ualere* : head *interest*, `advcl`
    - *préposition qui introduit un infinitif : mark de l'infinitif, groupe advcl*
- `pre-07b` *ante quam uenit, abiit*
    - *ante* : head *uenit*, `mark`, `ADV`
    - *quam* : head *ante*, `fixed`
    - *ante quam écrit en deux mots : subordonnant composé*
- `pre-07c` *post urbem conditam regnauit*
    - *post* : head *conditam*, `mark`, `ADP`
    - *conditam* : head *regnauit*, `advcl`
    - *post + participe de date : ADP mark*
- `gen-11a` *ab urbe condita multi anni fluxerunt*
    - *ab* : head *condita*, `mark`
    - *participe dominant : proposition, donc advcl et mark*
- `rel-13e` *praeter quos nominaui nemo uenit*
    - *praeter* : head *nominaui*, `mark`
    - *nominaui* : head *uenit*, `advcl:relcl`
    - *relative autonome sous préposition : advcl:relcl, préposition mark*
- `pre-07g` *parati ad pugnandum erant*
    - *ad* : head *pugnandum*, `mark`
    - *pugnandum* : head *parati*, `xcomp`
    - *gérondif exigé par un adjectif, sous une préposition : sans sujet propre, donc xcomp ; ad mark*

#### PRE-8

[PRE-8](phaenomena/praepositiones.md#rule): When two coordinated prepositions govern a single noun (*ante et post brumam*), the first is `case` of the noun, the second is `conj` of the first, and the conjunction is `cc` of the second.

- `pre-08a` *ante et post brumam pluit*
    - *et* : head *post*, `cc`
    - *post* : head *ante*, `conj`
    - *deux prépositions coordonnées sur un seul nom : la seconde conj de la première*
- `pre-08b` *in urbe et agris uiuunt*
    - *in* : head *urbe*, `case`
    - *préposition non répétée : elle ne dépend que du premier conjoint*

#### PRE-9

[PRE-9](phaenomena/praepositiones.md#rule): A measure with a prepositional phrase (*milibus duobus ultra eum*, *citra Veliam milia passuum III*, *paucis diebus ante Kalendas*) gives the distance from the landmark.

- `pre-09a` *milibus duobus ultra eum constitit*
    - *milibus* : head *eum*, `obl`
    - *mesure auprès d'un groupe prépositionnel*

### The noun phrase

[The noun phrase](phaenomena/nomen.md#rule)

#### NOM-1

[NOM-1](phaenomena/nomen.md#rule): Every nominal dependent of a noun is `nmod`, with no subtype, whatever its meaning.

- `nom-01a` *amor patriae mouet*
    - *patriae* : head *amor*, `nmod`
    - *génitif complément du nom : nmod, sans sous-type*
- `nom-01b` *uir magni ingenii et summa uirtute*
    - *ingenii* : head *uir*, `nmod`
    - *génitif de qualité et ablatif de qualité : nmod*
- `nom-01c` *liber de amicitia*
    - *amicitia* : head *liber*, `nmod`
    - *groupe prépositionnel complément du nom : nmod*

#### NOM-2

[NOM-2](phaenomena/nomen.md#rule): In a partitive phrase, the quantity word is the head: *multi militum*, *pars exercitus*, *nihil noui*, *quis nostrum*, *unus ex illis*, *duo milia passuum*, *satis pecuniae* ([OBQ-4](phaenomena/obliqui.md#rule)).

- `obq-04d` *satis pecuniae habet*
    - *pecuniae* : head *satis*, `nmod`
    - *génitif de quantité : nmod du mot de quantité*
- `nom-02a` *multi militum ceciderunt*
    - *multi* : head *ceciderunt*, `nsubj`
    - *militum* : head *multi*, `nmod`
    - *groupe partitif : le mot de quantité est la tête, le génitif nmod*
- `nom-02b` *unus ex illis uenit*
    - *unus* : head *uenit*, `nsubj`
    - *illis* : head *unus*, `nmod`
    - *unus ex illis : unus tête, le groupe en ex nmod*
- `nom-02c` *fortissimi omnium sunt Belgae*
    - *omnium* : head *fortissimi*, `obl`
    - *génitif partitif après un superlatif : obl de l'adjectif*
- `nom-02d` *nihil noui audiui*
    - *nihil* : head *audiui*, `obj`
    - *noui* : head *nihil*, `nmod`
    - *nihil noui : nihil tête, le génitif nmod*

#### NOM-3

[NOM-3](phaenomena/nomen.md#rule): Two nouns in the same case that refer to the same entity, with no conjunction or copula, form an apposition: *urbs Roma*, *Tarquinius rex*, *flumen Rhenus*, *Petrus apostolus*, *dominus Iesus*.

- `nom-03a` *urbs Roma creuit*
    - *urbs* : head *creuit*, `nsubj`
    - *Roma* : head *urbs*, `appos`
    - *apposition : le premier nom est la tête, le second appos, quel que soit l'ordre*
- `nom-03b` *Tarquinius rex regnauit*
    - *rex* : head *Tarquinius*, `appos`
- `nom-03c` *Chrysopolim cepere, urbem in Arabia*
    - *urbem* : head *Chrysopolim*, `appos`
    - *apposition détachée, même à distance*
- `nom-03d` *in loco Padule uixit*
    - *Padule* : head *loco*, `appos`
    - *in loco Padule : le nom de lieu appos*

#### NOM-4

[NOM-4](phaenomena/nomen.md#rule): Exceptions to NOM-3:

- `prd-01b` *puer Romam uenit*
    - *puer* : head *uenit*, `advcl:pred`
    - *nom borné au temps de l'action (« quand il était enfant ») : advcl:pred*
- `nom-04` *farinam libras quattuor dedit*
    - *libras* : head *farinam*, `nmod`
    - *nom de mesure au même cas : nmod (apposition partitive)*

#### NOM-5

[NOM-5](phaenomena/nomen.md#rule): A noun agreeing with an expressed personal pronoun (*nos consules*, *ego Lemiso*, *uos philosophi*) follows the same choice:

- `nom-05a` *ego Marcus scribo*
    - *Marcus* : head *ego*, `appos`
    - *nom qui identifie le pronom : appos du pronom*
- `nom-05b` *nos consules perferemus*
    - *consules* : head *perferemus*, `advcl:pred`
    - *nom borné au temps de l'action (« en tant que consuls ») : advcl:pred*
- `nom-05c` *Themistocles ueni*
    - *Themistocles* : head *ueni*, `nsubj`
    - *sujet non exprimé : le nominatif est nsubj*

#### NOM-6

[NOM-6](phaenomena/nomen.md#rule): An adverb that modifies a noun, a quantifier or a number in a noun phrase (*non ita multi*, *circiter mille*, *paene omnes*, *sane pauci*) depends as `advmod` on the word it modifies: *multi*, *mille* ([PRE-4](phaenomena/praepositiones.md#rule)), *omnes*, *pauci*.

- `cor-09` *uenerunt quasi decem milites*
    - *quasi* : head *decem*, `advmod`
    - *quasi « environ » : ADV advmod du mot modifié*
- `nom-06` *paene omnes fugerunt*
    - *paene* : head *omnes*, `advmod`
    - *adverbe qui modifie un groupe nominal : advmod*
- `nom-06b` *circiter mille homines uenerunt*
    - *circiter* : head *mille*, `advmod`, `ADV`

#### NOM-7

[NOM-7](phaenomena/nomen.md#rule): A clausal apposition is a noun phrase that comments on a whole clause (*rem non difficilem*, *id quod non spero*).

- `nom-07` *Caesar uicit, rem non difficilem*
    - *rem* : head *uicit*, `advcl:pred`
    - *apposition de proposition : prédicat secondaire du fait, advcl:pred du prédicat*
- `nom-07b` *uicit, id quod decuit*
    - *id* : head *uicit*, `advcl:pred`
    - *id quod… en apposition de proposition : advcl:pred du prédicat*

#### NOM-8

[NOM-8](phaenomena/nomen.md#rule): *partim* is `ADV`, `advmod` of the predicate of each member (*partim in pompa, partim in acie*).

- `nom-08a` *partim manent, partim abeunt*
    - *partim* : head *manent*, `advmod`, `ADV`
    - *partim* : head *abeunt*, `advmod`
    - *partim … partim : ADV advmod du prédicat de chaque membre (Pinkster I, § 13.38)*
- `nom-08b` *eorum partim manent*
    - *partim* : head *manent*, `nsubj`, `ADV`
    - *partim + génitif partitif : partim tête du groupe, le génitif nmod*

#### NOM-9

[NOM-9](phaenomena/nomen.md#rule): Distributive terms.

- `nom-09a` *alius alium percontamur*
    - *alius* : head *percontamur*, `advcl:pred`
    - *alium* : head *percontamur*, `obj`
    - *alius alium avec un verbe pluriel*

#### NOM-10

[NOM-10](phaenomena/nomen.md#rule): Complements of an action noun.

- `nom-10a` *domum reditus Heluetiorum*
    - *domum* : head *reditus*, `nmod`
    - *accusatif de direction auprès d'un nom d'action*

#### NOM-11

[NOM-11](phaenomena/nomen.md#rule): Neuter, adverb of place or of quantity + genitive (*hoc noctis*, *id aetatis*, *quid noui*, *ubi terrarum*, *largiter auri*): the first word is the head, with the relation of its function, and the genitive is `nmod` (NOM-2).

- `nom-11a` *quid hoc uenis noctis*
    - *hoc* : head *uenis*, `obl:tmod`
    - *noctis* : head *hoc*, `nmod`
    - *pronom neutre + génitif, adverbial*
- `nom-11d` *intus aedium latent*
    - *intus* : head *latent*, `advmod:lmod`, `ADV`
    - *aedium* : head *intus*, `nmod`
    - *adverbe + génitif : l'adverbe est tête (Apul. Met. 8.29.6 ; I, § 12.27)*

#### NOM-12

[NOM-12](phaenomena/nomen.md#rule): Enallage.

- `nom-12a` *Alexandri Phrygio sub pectore ardet*
    - *Phrygio* : head *pectore*, `amod`
    - *énallage : l'adjectif dépend du nom avec lequel il s'accorde*

### Vocatives and interjections

[Vocatives and interjections](phaenomena/uocatiuus.md#rule)

#### VOC-1

[VOC-1](phaenomena/uocatiuus.md#rule): A noun (or pronoun, or nominalised adjective) used in address depends as `vocative` on the predicate of the clause it is addressed in.

- `voc-01a` *Marce, ueni*
    - *Marce* : head *ueni*, `vocative`
    - *apostrophe : vocative du prédicat ; les virgules se rattachent à l'apostrophe*
- `voc-01b` *si uenies, Marce, gaudebo*
    - *Marce* : head *gaudebo*, `vocative`
    - *apostrophe dans une subordonnée : vocative du prédicat principal (VOC-1, Pinkster § 22.56)*
- `voc-01c` *o Romani*
    - *Romani* : root
    - *apostrophe seule : racine ; o INTJ discourse de l'apostrophe, jamais PART (VOC-3, LI-6)*
- `or-02c` *legitur: diligite, fratres*
    - *fratres* : head *diligite*, `vocative`
    - *apostrophe dans un discours direct au passif : vocative du prédicat du discours, même en csubj:reported*

#### VOC-2

[VOC-2](phaenomena/uocatiuus.md#rule): A noun used in address has `Case=Voc`, even when its form is the same as the nominative (*patres conscripti*, *stulti*).

- `voc-01a` *Marce, ueni*
    - *Marce* : features `Case=Voc`
    - *apostrophe : vocative du prédicat ; les virgules se rattachent à l'apostrophe*
- `voc-02a` *patres conscripti audite*
    - *patres* : head *audite*, `vocative`, features `Case=Voc`
    - *Case=Voc même quand la forme se confond avec le nominatif*
- `voc-02b` *mea Ipsitilla, meae deliciae, ueni*
    - *deliciae* : head *Ipsitilla*, `appos`
    - *seconde apostrophe à la même personne : appos de la première*

#### VOC-3

[VOC-3](phaenomena/uocatiuus.md#rule): Interjections are `INTJ`: *o*, *heu*, *eheu*, *heus*, *eho*, *ecce*, *en*, *em*, *uae*, *pro*, *hem*, *ehem*, *euge*, *eia*, *ei*, and the oaths *hercle*, *mehercule*, *pol*, *edepol*, *ecastor*.

- `sv-03c` *o tempora*
    - *o* : head *tempora*, `discourse`, `INTJ`
    - *exclamation introduite par o ; o INTJ dépend du nom qui suit (VOC-3)*
- `voc-01c` *o Romani*
    - *o* : head *Romani*, `discourse`, `INTJ`
    - *apostrophe seule : racine ; o INTJ discourse de l'apostrophe, jamais PART (VOC-3, LI-6)*
- `voc-03` *heu quid agam?*
    - *heu* : head *agam*, `discourse`, `INTJ`
    - *interjection : INTJ discourse du prédicat (VOC-3)*
- `voc-03b` *hercle uerum est*
    - *hercle* : head *uerum*, `discourse`, `INTJ`
    - *juron : INTJ discourse*

#### VOC-4

[VOC-4](phaenomena/uocatiuus.md#rule): *ecce* and *en* + nominative or accusative (*ecce homo*, *en Priamus*, *ecce me*) form a verbless sentence ([SV-1](phaenomena/sine-verbo.md#rule)).

- `sv-03b` *me miserum*
    - *me* : root
    - *accusatif d'exclamation*
- `voc-04` *ecce homo*
    - *ecce* : head *homo*, `discourse`, `INTJ`
    - *homo* : root
    - *ecce + nominatif : phrase sans verbe, le nom racine, ecce discourse*
- `voc-04c` *ecce tibi Sebosus*
    - *ecce* : head *Sebosus*, `discourse`
    - *tibi* : head *Sebosus*, `obl`
    - *Sebosus* : root
    - *ecce tibi + nominatif : le nom racine, tibi datif éthique obl (Cic. Att. 2.15.3 ; II, § 22.51)*

#### VOC-5

[VOC-5](phaenomena/uocatiuus.md#rule): *uae*, *ei*, *heu* + dative (*uae uictis*, *ei mihi*): the interjection is the root, and the dative depends on it as `obl`.

- `voc-05` *uae uictis*
    - *uae* : root, `INTJ`
    - *uictis* : head *uae*, `obl`
    - *uae + datif : l'interjection racine, le datif obl*
- `voc-05b` *uae mihi pereo*
    - *uae* : head *pereo*, `discourse`, `INTJ`
    - *mihi* : head *pereo*, `obl`
    - *interjection avec un verbe : discourse du verbe, le datif obl du verbe*

#### VOC-6

[VOC-6](phaenomena/uocatiuus.md#rule): Verbs used as interjections or formulas:

- `voc-06a` *salue, Marce*
    - *salue* : root, `VERB`
    - *salue : impératif racine, l'apostrophe vocative*
- `voc-06b` *age, dic*
    - *age* : head *dic*, `discourse`, `VERB`, lemma *ago*
    - *age devant un impératif : VERB discourse du verbe suivant*
- `voc-06c` *dic, quaeso, quid uelis*
    - *quaeso* : head *dic*, `parataxis:reporting`
    - *quaeso en incise : parataxis:reporting*

#### VOC-7

[VOC-7](phaenomena/uocatiuus.md#rule): Vocative outside address.

- `voc-07a` *exspectate uenis*
    - *exspectate* : head *uenis*, `advcl:pred`
    - *participe au vocatif par attraction*

### Numbers

[Numbers](phaenomena/numeri.md#rule)

#### NUM-1

[NUM-1](phaenomena/numeri.md#rule): Cardinals (*unus* to *nongenti*, singular *mille*) are `NUM`, with the feature `NumType=Card`.

- `num-01a` *tres milites uenerunt*
    - *tres* : head *milites*, `nummod`, `NUM`, features `NumType=Card`
    - *cardinal avec un nom : NUM nummod*
- `num-01b` *tres uenerunt*
    - *tres* : head *uenerunt*, `nsubj`, `NUM`
    - *cardinal seul : relation de sa fonction*

#### NUM-2

[NUM-2](phaenomena/numeri.md#rule): Plural *milia* is a number noun: `NUM` (`NumType=Card`), the head of its phrase.

- `num-02a` *duo milia passuum abest*
    - *duo* : head *milia*, `nummod`
    - *milia* : head *abest*, `obl:lmod`, `NUM`, lemma *mille*
    - *passuum* : head *milia*, `nmod`
    - *milia : NUM tête, le multiplicateur nummod, la chose comptée nmod*
- `num-02b` *mille passus ambulauit*
    - *mille* : head *passus*, `nummod`, `NUM`
    - *mille au singulier : nummod du nom*
- `num-02c` *mille passuum ambulauit*
    - *mille* : head *ambulauit*, `obl:lmod`, `NUM`
    - *passuum* : head *mille*, `nmod`
    - *mille + génitif : mille tête du groupe, le génitif nmod*

#### NUM-3

[NUM-3](phaenomena/numeri.md#rule): A compound number written as several words is a unit:

- `num-03a` *uiginti tres naues uenerunt*
    - *uiginti* : head *naues*, `nummod`
    - *tres* : head *uiginti*, `flat`
    - *nombre composé sans conjonction : premier mot tête, les suivants flat*
- `num-03b` *tres et uiginti naues uidit*
    - *tres* : head *naues*, `nummod`
    - *et* : head *uiginti*, `cc`
    - *uiginti* : head *tres*, `conj`
    - *avec et : coordination*

#### NUM-4

[NUM-4](phaenomena/numeri.md#rule): Ordinals (*primus*, *secundus*… *millesimus*) are `ADJ`, with the feature `NumType=Ord`.

- `num-04a` *primus dies uenit*
    - *primus* : head *dies*, `amod`, `ADJ`, features `NumType=Ord`
    - *ordinal : ADJ NumType=Ord, amod*
- `num-04b` *primum dicam*
    - *primum* : head *dicam*, `advmod`, `ADV`
    - *forme adverbiale « premièrement » : ADV advmod*

#### NUM-5

[NUM-5](phaenomena/numeri.md#rule): A Roman numeral has the category and relation of the word one would read, with `NumForm=Roman` and its value in MISC (`NumValue=10`):

- `num-05a` *legio X uenit*
    - *X* : head *legio*, `amod`, `ADJ`, features `NumForm=Roman|NumType=Ord`, MISC `NumValue=10`
    - *chiffre romain ordinal : ADJ amod, NumType=Ord, NumForm=Roman, valeur en MISC*
- `num-05b` *milia passuum XX abest*
    - *XX* : head *milia*, `nummod`, `NUM`, features `NumForm=Roman|NumType=Card`, MISC `NumValue=20`
    - *chiffre romain cardinal : nummod*
- `np-06c` *a. d. III Kal. Apr. uenit*
    - *III* : head *d.*, `amod`, `ADJ`
    - *a. d. III Kal. Apr. : diem obl:tmod, ante case, III amod, Kalendas nmod, Apriles amod de Kalendas*

#### NUM-6

[NUM-6](phaenomena/numeri.md#rule): Distributives (*singuli*, *bini*, *terni*) are `ADJ` with `NumType=Dist`, and `amod` of the noun.

- `num-06a` *singulos agros dedit*
    - *singulos* : head *agros*, `amod`, `ADJ`, features `NumType=Dist`
    - *distributif : ADJ NumType=Dist, amod*
- `num-06b` *bis uenit*
    - *bis* : head *uenit*, `advmod`, `ADV`, features `NumType=Mult`
    - *adverbe multiplicatif : ADV NumType=Mult, advmod*
- `ln-04i` *decies clamauit*
    - *decies* : `advmod`, `ADV`
    - *adverbe multiplicatif : toujours -iens*

#### NUM-7

[NUM-7](phaenomena/numeri.md#rule): A number inside a measure keeps its own rule, and the measure takes the relation given by the relevant page:

- `obq-05b` *uendo decem denariis*
    - *denariis* : head *uendo*, `obl`
    - *prix avec un verbe de vente : satellite, obl (Pinkster I, § 10.56)*
- `num-02a` *duo milia passuum abest*
    - *milia* : head *abest*, `obl:lmod`
    - *milia : NUM tête, le multiplicateur nummod, la chose comptée nmod*
- `num-07` *annos natus uiginti*
    - *annos* : head *natus*, `obl:tmod`
    - *âge : durée, annos obl:tmod de natus*

### Proper names and abbreviations

[Proper names and abbreviations](phaenomena/nomina.md#rule)

#### NP-1

[NP-1](phaenomena/nomina.md#rule): A proper name made of several proper nouns in the same case, with no internal syntactic structure, is headed by its first word.

- `np-01` *Gaius Iulius Caesar uenit*
    - *Gaius* : head *uenit*, `nsubj`, `PROPN`
    - *Iulius* : head *Gaius*, `flat:name`, `PROPN`
    - *Caesar* : head *Gaius*, `flat:name`, `PROPN`
    - *nom propre composé : premier mot tête, les suivants flat:name, tous PROPN*
- `np-01b` *Simon Petrus uenit*
    - *Simon* : head *uenit*, `nsubj`
    - *Petrus* : head *Simon*, `flat:name`, `PROPN`
    - *nom et surnom : premier mot tête, flat:name*

#### NP-2

[NP-2](phaenomena/nomina.md#rule): A genitive element expressing descent or belonging (*Dantes Alagherii*, *Hannibal Gisgonis*, *Caecilia Metelli*) is not a part of the name in the same case.

- `np-02a` *Hannibal Gisgonis uenit*
    - *Gisgonis* : head *Hannibal*, `nmod`
    - *génitif de filiation : nmod, pas flat:name*
- `np-02b` *Marcus Marci filius uenit*
    - *Marci* : head *filius*, `nmod`
    - *filius* : head *Marcus*, `appos`
    - *Marcus Marci filius : filius appos, le génitif nmod de filius*

#### NP-3

[NP-3](phaenomena/nomina.md#rule): A proper name with internal structure keeps that structure, with `PROPN` on its proper-noun words: *Forum Iulii* (*Iulii* `nmod`), *Aquae Sextiae* (*Sextiae* `amod`, `ADJ`), *Sanctus Petrus* (*Sanctus* `amod`).

- `np-03a` *Forum Iulii uenit*
    - *Iulii* : head *Forum*, `nmod`
    - *nom propre à structure interne : Forum Iulii, Iulii nmod*
- `np-03b` *Scipio Africanus uicit*
    - *Africanus* : head *Scipio*, `flat:name`, `PROPN`
    - *surnom écrit avec une majuscule : PROPN flat:name*
- `np-03c` *Alexander magnus uicit*
    - *magnus* : head *Alexander*, `amod`, `ADJ`
    - *adjectif en minuscule : amod*

#### NP-4

[NP-4](phaenomena/nomina.md#rule): A common noun joined to a proper name (*Pontio Pilato praesidi*, *Andrea clerico*, *rex Ptolemaeus*) falls under apposition ([NOM-3](phaenomena/nomen.md#rule)).

- `nom-03b` *Tarquinius rex regnauit*
    - *rex* : head *Tarquinius*, `appos`
- `np-04` *Castorem Pollucemque colunt*
    - *Pollucem* : head *Castorem*, `conj`
    - *deux personnes nommées à la suite : conj*

#### NP-5

[NP-5](phaenomena/nomina.md#rule): An abbreviated word (*M.*, *C.*, *Cn.*, *Kal.*, *Id.*, *Non.*, *a.

- `np-05` *M. Tullius dixit*
    - *M.* : head *dixit*, `nsubj`, `PROPN`, lemma *Marcus*, features `Abbr=Yes`
    - *abréviation : forme écrite, lemme et traits du mot complet, Abbr=Yes*
- `np-05b` *ante Kal. uenit*
    - *Kal.* : `PROPN`, lemma *Kalendae*, features `Abbr=Yes`
    - *abréviation de date : forme écrite, lemme du mot complet, Abbr=Yes*
- `le-03b` *C. Iulius dixit*
    - *C.* : `PROPN`, lemma *Gaius*
    - *prénom abrégé : lemme du prénom, Abbr=Yes*

#### NP-6

[NP-6](phaenomena/nomina.md#rule): Dates:

- `np-06a` *Kalendis Ianuariis uenit*
    - *Kalendis* : head *uenit*, `obl:tmod`
    - *Ianuariis* : head *Kalendis*, `amod`, `ADJ`
    - *date : le nom du jour obl:tmod, le mois amod*
- `np-06b` *M. Messala M. Pisone consulibus uenit*
    - *M.* : head *M.*, `conj`
    - *consulibus* : head *uenit*, `advcl:abs`
    - *date consulaire : ablatif absolu, consulibus tête, les consuls nsubj coordonnés*
- `np-06c` *a. d. III Kal. Apr. uenit*
    - *a.* : head *d.*, `case`, `ADP`, lemma *ante*
    - *d.* : head *uenit*, `obl:tmod`, `NOUN`, lemma *dies*
    - *III* : head *d.*, `amod`
    - *Kal.* : head *d.*, `nmod`
    - *Apr.* : head *Kal.*, `amod`
    - *a. d. III Kal. Apr. : diem obl:tmod, ante case, III amod, Kalendas nmod, Apriles amod de Kalendas*
- `np-06d` *pridie Kalendas Ianuarias uenit*
    - *pridie* : head *uenit*, `advmod:tmod`
    - *Kalendas* : head *pridie*, `obl`
    - *Ianuarias* : head *Kalendas*, `amod`
    - *pridie : adverbe qui régit le nom du jour (Cic. Catil. 1.15 ; I, § 12.24)*

### Impersonal verbs and the reflexive

[Impersonal verbs and the reflexive](phaenomena/impersonalia.md#rule)

#### IMP-1

[IMP-1](phaenomena/impersonalia.md#rule): The clause that goes with an impersonal verb is its subject: `csubj`.

- `aci-01c` *necesse est te abire*
    - *abire* : head *necesse*, `csubj`
    - *infinitive sujet de necesse est : csubj*
- `ut-01b` *accidit ut Caesar abesset*
    - *abesset* : head *accidit*, `csubj`
    - *impersonnel d'événement : csubj*
- `imp-01` *saluos sis licet*
    - *sis* : head *licet*, `csubj`
    - *subjonctif sans subordonnant sujet de licet : csubj*
- `imp-02a` *te oportet ire*
    - *ire* : head *oportet*, `csubj`
    - *te oportet ire : te nsubj de l'infinitif, l'infinitif csubj d'oportet*
- `imp-02b` *licet mihi abire*
    - *abire* : head *licet*, `csubj`
    - *datif de licet : obl:arg*

#### IMP-2

[IMP-2](phaenomena/impersonalia.md#rule): The accusative with *oportet* + infinitive (*te oportet ire*) is the subject of the infinitive (`nsubj` of *ire*), which is `csubj` of *oportet*.

- `imp-02a` *te oportet ire*
    - *te* : head *ire*, `nsubj`
    - *ire* : head *oportet*, `csubj`
    - *te oportet ire : te nsubj de l'infinitif, l'infinitif csubj d'oportet*
- `imp-02b` *licet mihi abire*
    - *mihi* : head *licet*, `obl:arg`
    - *datif de licet : obl:arg*

#### IMP-3

[IMP-3](phaenomena/impersonalia.md#rule): Verbs of feeling (*pudet*, *piget*, *paenitet*, *taedet*, *miseret*):

- `imp-03a` *me pudet stultitiae*
    - *me* : head *pudet*, `obj`
    - *stultitiae* : head *pudet*, `obl:arg`
    - *verbe de sentiment : personne obj, cause au génitif obl:arg*
- `imp-03b` *hoc me piget*
    - *hoc* : head *piget*, `nsubj`
    - *cause pronom neutre : nsubj*

#### IMP-4

[IMP-4](phaenomena/impersonalia.md#rule): *interest* and *refert*: the person concerned, in the genitive (*aratoris interest*), or the possessive in the feminine ablative (*mea*, *tua*, *sua*), is `obl:arg`; the possessive stays `DET`.

- `imp-04a` *mea interest te uenire*
    - *mea* : head *interest*, `obl:arg`, `DET`
    - *uenire* : head *interest*, `csubj`
    - *interest + possessif à l'ablatif féminin : obl:arg, DET*
- `imp-04b` *aratoris interest*
    - *aratoris* : head *interest*, `obl:arg`
    - *personne au génitif : obl:arg*

#### IMP-5

[IMP-5](phaenomena/impersonalia.md#rule): Impersonal passive (*pugnatum est*, *itur*, *uentum est*, *mihi persuasum est*, *dictum est*): the participle is the head, *est* is `aux:pass`, and there is no subject.

- `ut-01c` *imperatum est ut manerent*
    - *manerent* : head *imperatum*, `csubj:pass`
    - *sujet d'un verbe passif : csubj:pass*
- `cir-03` *locus ubi pugnatum est*
    - *est* : head *pugnatum*, `aux:pass`
    - *ubi de lieu après antécédent : ADV advmod:lmod, proposition acl:relcl*
- `imp-05` *pugnatum est acriter*
    - *pugnatum* : root
    - *est* : head *pugnatum*, `aux:pass`
    - *passif impersonnel : le participe tête, aux:pass, pas de sujet*
- `imp-05b` *in urbem itur*
    - *itur* : root
    - *passif impersonnel à forme simple*
- `imp-05d` *mihi deliberatum est*
    - *mihi* : head *deliberatum*, `obl:agent`
    - *passif impersonnel avec datif d'agent : obl:agent, non obl:arg*
- `imp-05c` *mihi persuasum est*
    - *mihi* : head *persuasum*, `obl:arg`
    - *mihi persuasum est : le datif obl:arg*

#### IMP-6

[IMP-6](phaenomena/impersonalia.md#rule): Weather verbs (*pluit*, *tonat*, *ningit*, *lucescit*, *uesperascit*) normally have no subject.

- `cir-01b` *dixit se abiturum si pluisset*
    - *pluisset* : head *abiturum*, `advcl`
    - *circonstancielle dans une autre subordonnée : advcl du prédicat qu'elle modifie*
- `imp-06` *pluit*
    - *pluit* : root
    - *verbe météorologique : pas de sujet, pas d'expl*
- `imp-06b` *pluit nimbus*
    - *nimbus* : head *pluit*, `nsubj`
    - *sujet au nominatif d'un verbe météorologique : nsubj (I, § 4.90)*
- `imp-06c` *imbri lapidauit*
    - *imbri* : head *lapidauit*, `obl`
    - *ce qui tombe, à l'ablatif : obl (Liv. 43.13.4)*

#### IMP-7

[IMP-7](phaenomena/impersonalia.md#rule): The reflexive *sui* / *sibi* / *se* is `PRON`, with `Reflex=Yes`.

- `or-06a` *se Romam iturum esse*
    - *se* : `PRON`, lemma *sui*, features `Reflex=Yes`
    - *discours indirect libre : l'infinitif est racine, l'accusatif nsubj*
- `imp-07a` *se torquet*
    - *se* : head *torquet*, `obj`, `PRON`, lemma *sui*, features `Reflex=Yes`
    - *réfléchi objet : PRON obj, Reflex=Yes, lemme sui*
- `imp-07b` *inter se amant*
    - *se* : head *amant*, `obl`
    - *inter se « mutuellement » : obl*
- `imp-07c` *sibi placet*
    - *sibi* : head *placet*, `obl:arg`, `PRON`, lemma *sui*
    - *sibi datif exigé : obl:arg*
- `imp-07e` *milites inuicem appellant*
    - *inuicem* : head *appellant*, `advmod`, `ADV`
    - *inuicem réciproque : adverbe (I, § 5.26)*

#### IMP-8

[IMP-8](phaenomena/impersonalia.md#rule): Impersonal *est* ("it is possible, it is allowed, it is the case that") + infinitive or clause (*scire est*, *est ut*): *est* is the head (`AUX`, [COP-2](phaenomena/copula.md#rule)), and the infinitive or clause is its `csubj` (IMP-1).

- `imp-08a` *scire est*
    - *scire* : head *est*, `csubj`
    - *est* : root, `AUX`
    - *est impersonnel + infinitif : est tête, l'infinitif csubj (Pinkster I, § 4.15)*
- `imp-08b` *bene habet*
    - *habet* : root, `VERB`
    - *bene habet : habeo sans sujet (Pinkster I, § 4.16)*

#### IMP-9

[IMP-9](phaenomena/impersonalia.md#rule): *uenit mihi in mentem*: *in mentem* is `obl:arg` of *uenit*, with `LocFig=Yes` ([LT-4](phaenomena/loca-tempora.md#rule)), and the person in the dative is `obl`.

- `imp-09a` *uenit mihi mortis in mentem*
    - *mihi* : head *uenit*, `obl`
    - *mortis* : head *uenit*, `obl:arg`
    - *mentem* : head *uenit*, `obl:arg`, MISC `LocFig=Yes`
    - *uenit in mentem + génitif de la chose*

#### IMP-10

[IMP-10](phaenomena/impersonalia.md#rule): *coeptus sum*, *desitus sum* + passive infinitive (*urbs coepta est oppugnari*, *desitum est disputari*): the participle is the head, *sum* is `aux:pass`, and the infinitive is `xcomp` ([ACI-2](phaenomena/accusativus-cum-infinitivo.md#rule)), never `csubj:pass`.

- `imp-10a` *urbs coepta est oppugnari*
    - *est* : head *coepta*, `aux:pass`
    - *oppugnari* : head *coepta*, `xcomp`
    - *coeptus sum + infinitif passif*

#### IMP-11

[IMP-11](phaenomena/impersonalia.md#rule): *opus est*, *usus est* "there is need of": *opus* (or *usus*), `NOUN`, is the head and *est* is `cop`.

- `imp-11a` *dux nobis opus est*
    - *dux* : head *opus*, `nsubj`
    - *nobis* : head *opus*, `obl`
    - *opus* : root
    - *opus est + nominatif et datif*
- `imp-11b` *opus est istuc exquisito*
    - *istuc* : head *exquisito*, `obj`
    - *exquisito* : head *opus*, `ccomp`
    - *opus est + participe à l'ablatif, qui garde son objet : proposition, ccomp*

### The double accusative

[The double accusative](phaenomena/accusatiuus-duplex.md#rule)

#### DA-1

[DA-1](phaenomena/accusatiuus-duplex.md#rule): With verbs of teaching and asking (*doceo*, *edoceo*, *dedoceo*, *rogo*, *interrogo*, *perrogo*, *consulo*, *percontor*, *oro*, *posco*, *reposco*, *exposco*, *flagito*, *postulo*, *celo*), the person in the accusative is `obj`: it is the accusative that becomes subject in the passive (*doceor*, *rogatus sum*).

- `da-01a` *magister pueros grammaticam docet*
    - *pueros* : head *docet*, `obj`
    - *grammaticam* : head *docet*, `obl:arg`
    - *doceo : personne obj, chose obl:arg*
- `da-01b` *id te rogo*
    - *id* : head *rogo*, `obl:arg`
    - *te* : head *rogo*, `obj`
    - *rogo + pronom neutre : obl:arg*
- `da-01c` *nummos ab eo poscit*
    - *nummos* : head *poscit*, `obj`
    - *la personne au tour prépositionnel : la chose est obj (I, § 4.72)*
- `da-01d` *consulatus petitur*
    - *consulatus* : head *petitur*, `nsubj:pass`
    - *la chose seule, au passif : nsubj:pass (consulatus petebatur, non rogabatur, Cic. Phil. 2.76)*

#### DA-2

[DA-2](phaenomena/accusatiuus-duplex.md#rule): With *moneo*, *admoneo*, *hortor*, *cogo* and a neuter pronoun or adjective (*hoc te moneo*, *id te cogit*, *pauca te hortor*), the person is `obj` and the neuter is `obl:arg`, as in DA-1.

- `da-02` *hoc te moneo*
    - *hoc* : head *moneo*, `obl:arg`
    - *te* : head *moneo*, `obj`
    - *moneo + neutre : personne obj, neutre obl:arg*
- `da-02b` *id nos cogit*
    - *id* : head *cogit*, `obl:arg`
    - *nos* : head *cogit*, `obj`
    - *neutre avec cogo : obl:arg, la personne obj*

#### DA-3

[DA-3](phaenomena/accusatiuus-duplex.md#rule): With compounds of *trans*, *circum*, *praeter* (*traduco*, *traicio*, *transporto*, *circumduco*, *transmitto*), the thing moved is `obj`, and the place crossed or gone round is `obl:lmod` ([LT-1](phaenomena/loca-tempora.md#rule), [LT-5](phaenomena/loca-tempora.md#rule)): *milites flumen traducit*.

- `da-03` *milites flumen traducit*
    - *milites* : head *traducit*, `obj`
    - *flumen* : head *traducit*, `obl:lmod`
    - *traduco : objet obj, lieu franchi obl:lmod*
- `da-03b` *exercitum urbem circumduxit*
    - *exercitum* : head *circumduxit*, `obj`
    - *urbem* : head *circumduxit*, `obl:lmod`
    - *composé de circum : objet déplacé obj, lieu contourné obl:lmod*

#### DA-4

[DA-4](phaenomena/accusatiuus-duplex.md#rule): In the passive, the former object is `nsubj:pass`, and the retained accusative keeps its relation (`obl:arg` or `obl:lmod`): *rogatus sententiam*, *Rhenum traducti*.

- `da-04a` *rogatus sententiam est*
    - *sententiam* : head *rogatus*, `obl:arg`
    - *passif : l'ancien objet nsubj:pass, l'accusatif conservé garde obl:arg*
- `da-04b` *milites Rhenum traducti sunt*
    - *milites* : head *traducti*, `nsubj:pass`
    - *Rhenum* : head *traducti*, `obl:lmod`

#### DA-5

[DA-5](phaenomena/accusatiuus-duplex.md#rule): The thing can be a clause: an indirect question (*rogo te quid facias*) or an *ut* clause (*rogo te ut uenias*).

- `da-05a` *rogo te quid facias*
    - *te* : head *rogo*, `obj`
    - *facias* : head *rogo*, `ccomp`
    - *la chose est une interrogative indirecte : ccomp, la personne reste obj*
- `da-05b` *rogo te ut uenias*
    - *te* : head *rogo*, `obj`
    - *uenias* : head *rogo*, `ccomp`

#### DA-6

[DA-6](phaenomena/accusatiuus-duplex.md#rule): It is not a double accusative when the second accusative is the object complement (*eum consulem creant*, *me miserum facis*).

- `da-06` *eum consulem creant*
    - *eum* : head *creant*, `obj`
    - *consulem* : head *creant*, `xcomp`
    - *second accusatif attribut de l'objet : xcomp, pas un double accusatif*
- `da-06b` *me miserum facis*
    - *miserum* : head *facis*, `xcomp`
    - *second accusatif attribut de l'objet : xcomp, pas un double accusatif*

#### DA-7

[DA-7](phaenomena/accusatiuus-duplex.md#rule): The accusative of respect, naming the body part or aspect concerned, is `obl` of the verb or adjective it specifies, even with a passive participle: *tremit artus*, *os umerosque deo similis*, *nuda pedem*.

- `da-07` *tremit artus*
    - *artus* : head *tremit*, `obl`
    - *accusatif de relation : obl, ce n'est pas un objet (Pinkster I, § 10.92)*

#### DA-8

[DA-8](phaenomena/accusatiuus-duplex.md#rule): With a verb of dressing in the autocausative passive (*induor*, *exuor*, *cingor*, *accingor*, *amicior*), the accusative of the garment is `obj`: *indutus togam*, *galeam induitur*.

- `da-08` *togam indutus est*
    - *togam* : head *indutus*, `obj`
    - *passif autocausatif d'un verbe d'habillement : le vêtement est obj (Pinkster I, § 5.20)*

#### DA-9

[DA-9](phaenomena/accusatiuus-duplex.md#rule): A neuter accusative used as a manner or quantity adjunct ("adverbial accusative"):

- `obq-06a` *multum ab hac consuetudine differunt*
    - *multum* : head *differunt*, `advmod`, `ADV`, lemma *multum*
    - *ab des verbes de différence : argument prépositionnel, obl:arg (Pinkster I, § 4.39) ; multum adverbe (§ 10.63)*
- `da-09` *dulce ridet*
    - *dulce* : head *ridet*, `obl`, `ADJ`, lemma *dulcis*
    - *neutre adverbial sans entrée d'adverbe : ADJ obl (Pinkster I, § 10.45)*

#### DA-10

[DA-10](phaenomena/accusatiuus-duplex.md#rule): An object incorporated into the verb: *animum aduertere rem* "notice something", *ludos facere aliquem* "make fun of someone".

- `da-10a` *rem animum aduertit*
    - *rem* : head *aduertit*, `obj`
    - *animum* : head *aduertit*, `obl:arg`
    - *animum aduertere rem*

### *quod* and *quin* complement clauses

[*quod* and *quin* complement clauses](phaenomena/quod-quin.md#rule)

#### QQ-1

[QQ-1](phaenomena/quod-quin.md#rule): A clause with *quod*, *quia* or *quoniam* that is the object of the verb is `ccomp`, and its subordinator is `SCONJ` `mark`.

- `qq-01a` *gaudeo quod uenisti*
    - *quod* : head *uenisti*, `mark`, `SCONJ`
    - *uenisti* : head *gaudeo*, `ccomp`
    - *quod après un verbe de sentiment : ccomp, quod SCONJ mark*
- `qq-01c` *quod scribis, gaudeo*
    - *scribis* : head *gaudeo*, `ccomp`
    - *proposition en tête, mais exigée par gaudeo : ccomp (Pinkster I, § 4.3, § 4.11)*
- `qq-01d` *laudo te quod uenisti*
    - *uenisti* : head *laudo*, `ccomp`
    - *la personne louée est objet, la proposition dit le contenu de l'éloge : ccomp (Pinkster II, § 15.10)*
- `qq-01b` *scio quia filius uenit*
    - *quia* : head *uenit*, `mark`, `SCONJ`
    - *uenit* : head *scio*, `ccomp`
    - *latin tardif : scio quia, ccomp*

#### QQ-2

[QQ-2](phaenomena/quod-quin.md#rule): A *quod* clause that is the subject is `csubj`: *accedit quod*, *fit quod*, *bene accidit quod*, *apparet quod*, *constat quod*.

- `qq-02a` *accedit quod Caesar abest*
    - *abest* : head *accedit*, `csubj`
    - *proposition en quod sujet : csubj*
- `qq-02b` *dicitur quod uenit*
    - *uenit* : head *dicitur*, `csubj:pass`
    - *après un verbe passif : csubj:pass*

#### QQ-3

[QQ-3](phaenomena/quod-quin.md#rule): A *quod* clause that develops a preparatory pronoun or a noun of fact (*hoc… quod*, *illud… quod*, *ex eo quod*, *in hoc quod*, *ea res quod*) depends on that pronoun or noun as `acl`.

- `cir-05c` *pro eo quod fecit, laudatur*
    - *eo* : head *laudatur*, `obl`
    - *fecit* : head *eo*, `acl`
    - *pro eo quod : eo obl, la proposition en quod acl de eo*
- `qq-03` *hoc leue est quod sum nocens*
    - *hoc* : head *leue*, `nsubj`
    - *nocens* : head *hoc*, `acl`
    - *hoc… quod : hoc garde sa fonction, la proposition acl de hoc*
- `qq-03c` *id ago ut ueniat*
    - *ueniat* : head *id*, `acl`
    - *id… ut : la proposition en ut développe id, acl de id*
- `qq-03d` *illud scio, te errare*
    - *errare* : head *illud*, `acl`
    - *illud… te errare : l'infinitive développe illud, acl de illud*

#### QQ-4

[QQ-4](phaenomena/quod-quin.md#rule): Causal *quod* ("because") is `advcl` ([CIR-1](phaenomena/circumstantiales.md#rule)), including after *damno* and *condemno* (*damnatus est quod…*).

- `qq-04a` *damno te quod uenisti*
    - *uenisti* : head *damno*, `advcl`
    - *après damno, la proposition dit la raison : advcl (Pinkster II, § 15.10)*
- `qq-04b` *quod scribis, mihi mens integra est*
    - *scribis* : head *integra*, `advcl`
    - *quod de relation en tête de phrase : la principale est complète, advcl (d'après Cic. Att. 3.13.2, Pinkster I, § 10.78)*
- `ex-02b` *quod ad me attinet, consentio*
    - *quod* : `nsubj`, `PRON`, lemma *qui*
    - *attinet* : head *consentio*, `advcl:relcl`
    - *quod ad me attinet : quod relatif, nsubj d'attinet ; relative autonome, non dislocated (II, § 16.38)*
- `qq-04g` *quantum ad me attinet, abeat*
    - *attinet* : head *abeat*, `advcl:cmp`
    - *quantum ad me attinet : comparative de quantus*

#### QQ-5

[QQ-5](phaenomena/quod-quin.md#rule): *quin*:

- `qq-05a` *non dubito quin ueniat*
    - *quin* : head *ueniat*, `mark`, `SCONJ`
    - *ueniat* : head *dubito*, `ccomp`
    - *quin après un verbe nié de doute : ccomp*
- `qq-05b` *nemo est quin sciat*
    - *sciat* : head *nemo*, `acl`
    - *quin après un pronom nié : acl du pronom*
- `qq-05c` *numquam exit quin emat*
    - *emat* : head *exit*, `advcl`
    - *principale niée « sans que » : advcl*
- `qq-05d` *quin uenis?*
    - *quin* : head *uenis*, `advmod`, `ADV`
    - *quin « pourquoi ne… pas » : ADV advmod*
- `qq-05e` *fieri non potest quin ueniat*
    - *ueniat* : head *potest*, `csubj`
    - *quin après un impersonnel nié : csubj (II, § 15.38)*
- `qq-05f` *nihil praetermisi quin scribam*
    - *scribam* : head *praetermisi*, `ccomp`
    - *quin après un verbe nié d'omission, pronom nié objet : ccomp*

#### QQ-6

[QQ-6](phaenomena/quod-quin.md#rule): Relative or conjunction *quod*?

- `cir-05c` *pro eo quod fecit, laudatur*
    - *quod* : `SCONJ`
    - *pro eo quod : eo obl, la proposition en quod acl de eo*
- `qq-06` *librum quod scripsisti*
    - *quod* : head *scripsisti*, `obj`, `PRON`, lemma *qui*
    - *quod avec une fonction dans sa proposition : pronom relatif*

### Correlatives and comparatives of manner

[Correlatives and comparatives of manner](phaenomena/correlatiuae.md#rule)

#### COR-1

[COR-1](phaenomena/correlatiuae.md#rule): A clause of manner or comparison introduced by *ut*, *sicut*, *sicuti*, *uelut*, *ueluti*, *tamquam*, *quasi*, *quemadmodum*, *ceu* or *prout* is `advcl:cmp` of the predicate it modifies.

- `ell-03` *fecit sicut pater*
    - *sicut* : head *pater*, `mark`, `SCONJ`
    - *subordonnée de manière sans verbe : ELL-1 hors coordination*
- `cor-01` *ut sementem feceris, ita metes*
    - *ut* : head *feceris*, `mark`, `SCONJ`
    - *feceris* : head *metes*, `advcl:cmp`
    - *ut… ita : la comparative advcl:cmp du prédicat principal, ita advmod du même prédicat*
- `cor-03` *ita fecit ut dixerat*
    - *dixerat* : head *fecit*, `advcl:cmp`
    - *ita… ut comparatif : la subordonnée dépend du prédicat, non de ita*

#### COR-2

[COR-2](phaenomena/correlatiuae.md#rule): A verbless comparative of manner (*sicut oues*, *uelut umbra*, *tamquam hostis*, *ut consul*) follows [ELL-3](phaenomena/ellipsis.md#rule).

- `ell-03` *fecit sicut pater*
    - *pater* : head *fecit*, `advcl:cmp`
    - *subordonnée de manière sans verbe : ELL-1 hors coordination*
- `cor-02` *transit uelut umbra*
    - *umbra* : head *transit*, `advcl:cmp`
    - *comparative de manière sans verbe : reste promu advcl:cmp, jamais obl:cmp*

#### COR-3

[COR-3](phaenomena/correlatiuae.md#rule): A correlative of manner in the main clause (*ita*, *sic*, *item*, *proinde*, *perinde*, *eodem modo*) depends on the main predicate as `advmod` (or `obl` if it is nominal).

- `cor-01` *ut sementem feceris, ita metes*
    - *feceris* : head *metes*, `advcl:cmp`
    - *ita* : head *metes*, `advmod`
    - *ut… ita : la comparative advcl:cmp du prédicat principal, ita advmod du même prédicat*
- `cor-03` *ita fecit ut dixerat*
    - *ita* : head *fecit*, `advmod`
    - *dixerat* : head *fecit*, `advcl:cmp`
    - *ita… ut comparatif : la subordonnée dépend du prédicat, non de ita*
- `cor-03b` *perinde euenit ac putabam*
    - *perinde* : head *euenit*, `advmod`
    - *putabam* : head *euenit*
    - *perinde ac : ac SCONJ mark, la subordonnée dépend du prédicat, non de perinde*

#### COR-4

[COR-4](phaenomena/correlatiuae.md#rule): Comparison of equality (*tam… quam*, *aeque… ac*, *non minus… quam*): *tam* is `advmod` of the word it grades.

- `cor-04` *tam fortis erat quam Caesar*
    - *tam* : head *fortis*, `advmod`
    - *quam* : head *Caesar*, `case`
    - *Caesar* : head *fortis*, `obl:cmp`
    - *tam… quam : tam advmod du mot gradué, le terme obl:cmp de ce mot*
- `cor-04b` *tam celeriter cucurrit quam potuit*
    - *tam* : head *celeriter*, `advmod`
    - *potuit* : head *celeriter*, `advcl:cmp`
    - *égalité avec un verbe dans le second terme : advcl:cmp du mot gradué*
- `cor-05c` *tam doctus est quam frater*
    - *tam* : head *doctus*, `advmod`, `ADV`
    - *frater* : head *doctus*, `obl:cmp`
    - *avec un mot gradué : comparaison d'égalité, tam advmod*

#### COR-5

[COR-5](phaenomena/correlatiuae.md#rule): *tam… quam* "both… and", with no graded word and between two terms with the same function (*tam de casis quam de rebus*, *tam clerici quam laici*), is a coordination ([CO-6](phaenomena/coordinatio.md#rule)).

- `cor-05` *tam clerici quam laici uenerunt*
    - *tam* : head *clerici*, `cc`, `CCONJ`
    - *quam* : head *laici*, `cc`, `CCONJ`
    - *laici* : head *clerici*, `conj`
    - *tam… quam « aussi bien… que » : coordination, tam et quam CCONJ cc*
- `cor-05b` *tam de casis quam de rebus nos loquimur*
    - *tam* : head *casis*, `cc`, `CCONJ`
    - *quam* : head *rebus*, `cc`, `CCONJ`
    - *rebus* : head *casis*, `conj`
    - *tam… quam entre deux groupes prépositionnels de même fonction : coordination*

#### COR-6

[COR-6](phaenomena/correlatiuae.md#rule): *tantus… quantus*, *talis… qualis*, *tot… quot*, *totiens… quotiens*: the clause of *quantus*, *qualis*, *quot* or *quotiens* is comparative.

- `cor-06a` *talis est qualis semper fuit*
    - *talis* : `DET`
    - *qualis* : head *talis*, `advcl:cmp`, `DET`
    - *talis… qualis : la proposition de qualis advcl:cmp du corrélatif*
- `cor-06b` *quantum potest laborat*
    - *quantum* : `DET`
    - *potest* : head *laborat*, `advcl:cmp`
    - *sans corrélatif : advcl:cmp du prédicat*
- `cor-06c` *quotiens uenit gaudeo*
    - *quotiens* : head *uenit*, `mark`, `SCONJ`
    - *uenit* : head *gaudeo*, `advcl`
    - *quotiens sans totiens : subordonnant temporel, SCONJ mark, advcl*
- `cor-06f` *quantum scio, abiit*
    - *scio* : head *abiit*, `advcl:cmp`
    - *quantum scio : comparative, comme quantum potest*
- `qq-04g` *quantum ad me attinet, abeat*
    - *attinet* : head *abeat*, `advcl:cmp`
    - *quantum ad me attinet : comparative de quantus*

#### COR-7

[COR-7](phaenomena/correlatiuae.md#rule): Proportional comparison (*quo… eo*, *quanto… tanto*): *quo* and *quanto* are the measure of difference in their clause, as `obl` ([CMP-6](phaenomena/comparatio.md#rule)).

- `cor-07` *quo plura habent, eo plura cupiunt*
    - *quo* : head *plura*, `obl`
    - *habent* : head *cupiunt*, `advcl:cmp`
    - *eo* : head *plura*, `obl`
    - *quo… eo : mesures de la différence obl ; la proposition de quo advcl:cmp du prédicat principal*
- `cor-07b` *quanto diutius manet, tanto magis timet*
    - *quanto* : head *manet*, `obl`
    - *manet* : head *timet*, `advcl:cmp`
    - *tanto* : head *magis*, `obl`
    - *quanto… tanto : quanto obl de sa proposition advcl:cmp, tanto obl du comparatif*

#### COR-8

[COR-8](phaenomena/correlatiuae.md#rule): A consecutive clause announced by a correlative (*ita… ut*, *tam… ut*, *tantus… ut*, *adeo… ut*, *talis… ut*) is not comparative.

- `ut-02b` *tanta uis fuit ut muri omnes caderent*
    - *tanta* : head *uis*, `det`
    - *caderent* : head *fuit*, `advcl`
    - *consécutive annoncée par un corrélatif : advcl du prédicat principal*
- `cor-08b` *ita pugnauit ut uinceret*
    - *ita* : head *pugnauit*, `advmod`
    - *uinceret* : head *pugnauit*, `advcl`
    - *ita… ut consécutif : advcl, ita advmod*

#### COR-9

[COR-9](phaenomena/correlatiuae.md#rule): *quasi*, *tamquam* or *uelut* meaning "so to speak" or "about", with no comparison that can be reconstructed (*quasi quidam*, *quasi decem*), are `ADV` `advmod` of the word they modify.

- `cor-09` *uenerunt quasi decem milites*
    - *quasi* : head *decem*, `advmod`, `ADV`
    - *quasi « environ » : ADV advmod du mot modifié*
- `cor-09b` *quasi quidam uenit*
    - *quasi* : head *quidam*, `advmod`, `ADV`
    - *quasi « pour ainsi dire » : ADV advmod du mot modifié ; quidam seul : PRON*

#### COR-10

[COR-10](phaenomena/correlatiuae.md#rule): Proportion with a superlative or a comparative.

- `cor-10a` *ut quisque optime dicit ita timet*
    - *optime* : head *timet*, `advcl:cmp`
    - *ita* : head *timet*, `advmod`
    - *ut quisque… ita*

#### COR-11

[COR-11](phaenomena/correlatiuae.md#rule): Limiting or explanatory *ut*.

- `cor-11a` *Clodius ut erat furiosus respondit*
    - *furiosus* : head *respondit*, `advcl:cmp`
    - *ut explicatif avec un verbe*

### Dislocation, parenthesis, punctuation and root

[Dislocation, parenthesis, punctuation and root](phaenomena/extra.md#rule)

#### EX-1

[EX-1](phaenomena/extra.md#rule): A theme is a noun phrase placed first, with no marked function in the clause that follows and often resumed by a pronoun (*cancer ater, is olet*; hanging nominative).

- `ex-01` *cancer ater, is male olet*
    - *cancer* : head *olet*, `dislocated`
    - *is* : head *olet*, `nsubj`
    - *thème suspendu repris par un pronom : dislocated, sans sous-type ; le pronom garde sa fonction*
- `ex-01b` *Marcus, eum uidi*
    - *Marcus* : head *uidi*, `dislocated`
    - *eum* : head *uidi*, `obj`
    - *nominatif suspendu repris par un pronom objet : dislocated*

#### EX-2

[EX-2](phaenomena/extra.md#rule): A fronted constituent that carries a preposition or a case marking it as a complement (*de forma*, *ceterum de…*) is not a theme.

- `ex-02` *de forma, nihil dico*
    - *forma* : head *dico*, `obl`
    - *constituant en tête avec préposition : obl, pas un thème*
- `ex-02b` *quod ad me attinet, consentio*
    - *attinet* : head *consentio*, `advcl:relcl`
    - *quod ad me attinet : quod relatif, nsubj d'attinet ; relative autonome, non dislocated (II, § 16.38)*

#### EX-3

[EX-3](phaenomena/extra.md#rule): A preposed relative clause resumed by a word in the main clause is not `dislocated`:

- `ex-03a` *qui uenit, is laudem meretur*
    - *uenit* : head *is*, `acl:relcl`
    - *relative antéposée reprise par un pronom : acl:relcl du pronom, pas dislocated*
- `ex-03b` *ubi fuit, ibi manet*
    - *fuit* : head *manet*, `advcl:relcl`
    - *ibi* : head *manet*, `advmod:lmod`
    - *relative reprise par un adverbe : dépend du prédicat principal, l'adverbe garde sa relation*

#### EX-4

[EX-4](phaenomena/extra.md#rule): A tail is a phrase added after the clause that refers to the same thing as one of its constituents.

- `ex-04` *eam dedi, urnam sacram*
    - *urnam* : head *dedi*, `dislocated`
    - *queue qui double un pronom : dislocated du prédicat, comme le thème*
- `ex-04b` *pretium recepi, denarios decem*
    - *denarios* : head *pretium*, `appos`
    - *queue après la proposition, référent d'un nom : appos*
- `ord-01d` *is olet, cancer*
    - *cancer* : head *olet*, `dislocated`
    - *queue : dislocated, comme le thème qui précède (II, § 22.16)*

#### EX-5

[EX-5](phaenomena/extra.md#rule): A parenthesis is a sentence or clause inserted with no grammatical link (*balbi non sumus*, *nec quisquam alius affuit*).

- `or-04a` *parce, precor, mihi*
    - *precor* : head *parce*, `parataxis:reporting`
    - *verbe de demande en parenthèse : parataxis:reporting*
- `ex-05` *Caesar (nec quisquam alius affuit) uicit*
    - *affuit* : head *uicit*, `parataxis`
    - *parenthèse : parataxis du prédicat hôte ; parenthèses appariées sur la tête de la parenthèse*

#### EX-6

[EX-6](phaenomena/extra.md#rule): Punctuation (adnotationes-latinae standard): each mark is `PUNCT`, with its form as lemma, attached as `punct`, and never has dependents.

- `ell-01a` *Caesar Gallos uicit, Pompeius Hispanos*
    - *,* : head *Pompeius*, `punct`
    - *membre elliptique : le sujet est promu, l'objet en dépend en orphan*
- `abs-01a` *urbe capta, Caesar ad castra rediit*
    - *,* : head *capta*, `punct`
    - *participe passif : nom nsubj:pass, participe advcl:abs du prédicat principal*
- `co-05a` *ueni, uidi, uici*
    - *,* : head *uidi*, `punct`
    - *conjoints juxtaposés sur le même plan : conj (CO-5)*
- `rel-03` *diem dicit, qua die conueniant*
    - *,* : head *conueniant*, `punct`
    - *relatif déterminant : DET det sous le lemme qui*
- `det-03` *quae res te mouet?*
    - *?* : head *mouet*, `punct`
    - *interrogatif accordé à un nom : DET det, lemme quis*
- `or-01b` *Marcus dixit: ueni*
    - *:* : head *ueni*, `punct`
    - *verbe de parole avant le discours, deux-points : un seul arbre*
- `nom-03c` *Chrysopolim cepere, urbem in Arabia*
    - *,* : head *urbem*, `punct`
    - *apposition détachée, même à distance*
- `voc-01a` *Marce, ueni*
    - *,* : head *Marce*, `punct`
    - *apostrophe : vocative du prédicat ; les virgules se rattachent à l'apostrophe*
- `ex-01` *cancer ater, is male olet*
    - *,* : head *cancer*, `punct`
    - *thème suspendu repris par un pronom : dislocated, sans sous-type ; le pronom garde sa fonction*
- `ex-05` *Caesar (nec quisquam alius affuit) uicit*
    - *(* : head *affuit*, `punct`
    - *)* : head *affuit*, `punct`
    - *parenthèse : parataxis du prédicat hôte ; parenthèses appariées sur la tête de la parenthèse*
- `ex-06` *Caesar uenit.*
    - *.* : head *uenit*, `punct`, `PUNCT`, lemma *.*
    - *signe final rattaché à la racine*
- `ex-06b` *uenisti, Marce.*
    - *,* : head *Marce*, `punct`
    - *.* : head *uenisti*, `punct`
    - *signe final après une apostrophe : il va à la racine, non à l'apostrophe*
- `ex-06c` *Caesar, qui uenit, et Pompeius pugnant*
    - *,* : head *uenit*, `punct`
    - *,* : head *uenit*, `punct`
    - *virgule qui ferme une relative et précède un conjoint : elle va à la tête de la relative*
- `ex-06d` *uenit, cum uidisset, fugit*
    - *,* : head *fugit*, `punct`
    - *,* : head *uidisset*, `punct`
    - *virgule d'asyndète suivie d'une subordonnée antéposée : elle va au conjoint qui suit*
- `ex-07a` *uenit; abiit.*
    - *.* : head *uenit*, `punct`
    - *principales coordonnées : la racine est le premier conjoint ; le point-virgule ne coupe pas la phrase*

#### EX-7

[EX-7](phaenomena/extra.md#rule): Root: each sentence has a single root, the predicate of its main clause.

- `ex-07a` *uenit; abiit.*
    - *uenit* : root
    - *abiit* : head *uenit*, `conj`
    - *principales coordonnées : la racine est le premier conjoint ; le point-virgule ne coupe pas la phrase*
- `ex-07b` *uenit: uicit.*
    - *uenit* : root
    - *deux-points : ne coupe pas la phrase ; un seul arbre, la racine est la première principale*

#### EX-8

[EX-8](phaenomena/extra.md#rule): Lacunae and editorial signs (*[--]*, *†*, *\*\*\**, *+*, *< >*) are `PUNCT` `punct`, attached according to EX-6.

- `gen-02` *Caesar < in > Galliam uenit*
    - *>* : head *in*, `punct`, `PUNCT`
    - *mot ajouté par l'éditeur entre crochets obliques : annoté comme un mot du texte*
- `ex-08` *Caesar [...]us [--] uenit*
    - *[...]us* : head *uenit*, `dep`, `X`
    - *[--]* : head *uenit*, `punct`, `PUNCT`
    - *mot mutilé : X en dep du prédicat ; signe de lacune PUNCT punct*
- `le-08b` *Romam [...]it uenit*
    - *[...]it* : head *uenit*, `dep`, `X`
    - *mot illisible : lemme _, X, Doute=lacune, dep du prédicat*

#### EX-9

[EX-9](phaenomena/extra.md#rule): A scribal repetition or correction kept by the edition (dittography, false start): the abandoned form is `reparandum` of the form that replaces it.

- `ex-09` *uen uenit*
    - *uen* : head *uenit*, `reparandum`
    - *faux départ conservé par l'édition : reparandum de la forme qui le remplace*
- `ex-09b` *et et Marcus uenit*
    - *et* : head *et*, `reparandum`, `CCONJ`
    - *dittographie : le premier mot est reparandum du second, garde sa catégorie*

#### EX-10

[EX-10](phaenomena/extra.md#rule): Word announcing a sentence: *hoc*, *illud*, *ita*, *sic* followed, without a subordinator, by an independent clause that spells them out (*sic est factum: seruus uenit*; *hoc scio: non redibit*).

- `ex-10a` *hoc scio: non redibit*
    - *hoc* : head *scio*, `obj`
    - *redibit* : head *scio*, `parataxis`
    - *hoc annonce une phrase*

### Fixed expressions and compound subordinators

[Fixed expressions and compound subordinators](phaenomena/fixed.md#rule)

#### FIX-1

[FIX-1](phaenomena/fixed.md#rule): `fixed` is used only for a sequence of adjacent words that fills the role of a single grammatical word (adverb, subordinator, preposition, connective, interjection) and whose parts cannot be inflected, modified or separated.

- `cir-05a` *simul ac uenit, abiit*
    - *ac* : head *simul*, `fixed`
    - *subordonnant composé contigu : premier mot mark, qui garde sa catégorie (FIX-1), les suivants fixed*
- `par-05a` *Caesarem, id est ducem, uidi*
    - *est* : head *id*, `fixed`
    - *id est : id tête, est fixed, l'ensemble advmod de la reformulation nominale (appos)*
- `fix-01a` *quam ob rem abiit*
    - *ob* : head *quam*, `fixed`
    - *rem* : head *quam*, `fixed`
    - *quam ob rem : expression figée, tête quam avec la relation du mot unique (advmod) ; quam, accordé à rem, reste DET (DET-3, FIX-1)*
- `int-07d` *nescio quem uideo*
    - *nescio* : `obj`
    - *nescio quem : quis décliné dans l'expression figée (I, § 7.135)*

#### FIX-2

[FIX-2](phaenomena/fixed.md#rule): Closed list of `fixed` expressions:

- `cir-05a` *simul ac uenit, abiit*
    - *simul* : head *uenit*, `mark`
    - *ac* : head *simul*, `fixed`
    - *subordonnant composé contigu : premier mot mark, qui garde sa catégorie (FIX-1), les suivants fixed*
- `int-07` *grande nescio quid parat*
    - *quid* : head *nescio*, `fixed`
    - *nescio quid indéfini : nescio tête avec la relation du constituant, quid fixed*
- `neg-04b` *ne quidem uenit*
    - *quidem* : head *ne*, `fixed`
    - *ne quidem en contact : quidem fixed de ne*
- `par-05a` *Caesarem, id est ducem, uidi*
    - *id* : head *ducem*, `advmod`
    - *id est : id tête, est fixed, l'ensemble advmod de la reformulation nominale (appos)*
- `fix-01a` *quam ob rem abiit*
    - *quam* : head *abiit*, `advmod`
    - *ob* : head *quam*, `fixed`
    - *rem* : head *quam*, `fixed`
    - *quam ob rem : expression figée, tête quam avec la relation du mot unique (advmod) ; quam, accordé à rem, reste DET (DET-3, FIX-1)*
- `fix-01b` *nihilo minus uenit*
    - *nihilo* : head *uenit*, `advmod`
    - *minus* : head *nihilo*, `fixed`
    - *nihilo minus en deux mots : fixed*
- `fix-01c` *uerbi gratia dico*
    - *uerbi* : head *dico*, `advmod`
    - *gratia* : head *uerbi*, `fixed`
    - *uerbi gratia : fixed*
- `fix-02` *de sub terra exiit*
    - *de* : head *terra*, `case`
    - *sub* : head *de*, `fixed`
    - *double préposition tardive : la première tête et case, la seconde fixed*

#### FIX-3

[FIX-3](phaenomena/fixed.md#rule): Sequences with a part that inflects or can be modified are not `fixed` (except *nescio quis*, FIX-1).

- `pre-05a` *usque ad mortem pugnauit*
    - *usque* : head *mortem*, `advmod`
    - *usque devant une préposition : ADV advmod du nom régi*
- `fix-03a` *res publica floret*
    - *publica* : head *res*, `amod`
    - *res publica : analyse ordinaire, publica amod, deux lemmes*
- `fix-03b` *ita egit ut omnes laudarent*
    - *ita* : head *egit*, `advmod`
    - *ut* : head *laudarent*, `mark`
    - *ita ut : ita advmod du prédicat principal, ut mark de sa proposition*
- `fix-03e` *tunc risit cum uenisti*
    - *tunc* : head *risit*, `advmod:tmod`, `ADV`
    - *cum* : head *uenisti*, `mark`
    - *tunc cum : corrélatif de temps, advmod:tmod du prédicat principal, cum mark de sa proposition*
- `fix-03c` *una cum amicis uenit*
    - *una* : head *amicis*, `advmod`, `ADV`
    - *una cum : una ADV advmod du nom régi par cum*
- `fix-03d` *sicut et nos ita faciunt*
    - *et* : head *nos*, `advmod:emph`, `ADV`
    - *sicut et : et « aussi » ADV advmod:emph du mot qui suit*

#### FIX-4

[FIX-4](phaenomena/fixed.md#rule): *quod* before *si*, *nisi*, *ubi*, *cum*, *ut* or *utinam* at the start of a sentence (*quod si…*, *quod ubi…*) is a connective.

- `fix-04` *quod si uenerit, gaudebo*
    - *quod* : head *gaudebo*, `discourse`, `PART`, lemma *quod*
    - *quod si en tête de phrase : quod PART discourse du prédicat principal*
- `fix-04b` *quod ubi uidit abiit*
    - *quod* : head *abiit*, `discourse`, `PART`, lemma *quod*
    - *quod ubi en tête de phrase : quod PART discourse*

#### FIX-5

[FIX-5](phaenomena/fixed.md#rule): Charter formulas:

- `fix-05a` *Petrus qui supra subscripsit*
    - *qui* : head *Petrus*, `acl:relcl`
    - *supra* : head *qui*, `orphan`
    - *qui supra : relative sans verbe, qui tête, supra orphan, le groupe acl:relcl*
- `fix-05b` *locus supra dictus uenditur*
    - *supra* : head *dictus*, `advmod`
    - *dictus* : head *locus*, `acl`
    - *supra dictus : le participe acl du nom, l'adverbe advmod du participe*
- `ld-04c` *praedicta causa ualet*
    - *praedicta* : `acl`, `VERB`
    - *praedictus « susdit » : hors de la liste, VERB, lemme praedico, acl*
- `le-05b` *suprascriptus locus uenditur*
    - *suprascriptus* : `acl`, `VERB`
    - *suprascriptus : le Vocabularium n'a que le verbe suprascribo (test 1)*

### The supine

[The supine](phaenomena/supinum.md#rule)

#### SUP-1

[SUP-1](phaenomena/supinum.md#rule): The supine is `VERB`, with the feature `VerbForm=Sup` and a case: `Case=Acc` for *-um*, `Case=Abl` for *-u*.

- `sup-01` *salutatum uenit*
    - *salutatum* : `VERB`, lemma *saluto*, features `VerbForm=Sup|Case=Acc`
    - *supin en -um après un verbe de mouvement : VERB VerbForm=Sup Case=Acc, advcl*
- `sup-03` *facile dictu est*
    - *dictu* : `VERB`, features `VerbForm=Sup|Case=Abl`
    - *supin en -u d'un adjectif d'évaluation : advcl de l'adjectif*
- `sup-05c` *auditum uenit*
    - *auditum* : `VERB`, lemma *audio*
    - *supin en -um après un verbe de mouvement : VERB, lemme du verbe*

#### SUP-2

[SUP-2](phaenomena/supinum.md#rule): The supine in *-um* after a verb of motion, or a verb implying motion (*eo*, *uenio*, *mitto*, *proficiscor*, *uoco*, *do*), is `advcl` of that verb: it is a purpose clause.

- `sup-01` *salutatum uenit*
    - *salutatum* : head *uenit*, `advcl`
    - *supin en -um après un verbe de mouvement : VERB VerbForm=Sup Case=Acc, advcl*
- `sup-02` *legatos mittunt auxilium rogatum*
    - *auxilium* : head *rogatum*, `obj`
    - *rogatum* : head *mittunt*, `advcl`
    - *les compléments du supin dépendent de lui*

#### SUP-3

[SUP-3](phaenomena/supinum.md#rule): The supine in *-u* that specifies an adjective or an evaluative expression (*facilis*, *difficilis*, *mirabilis*, *incredibilis*, *dignus*, *horribilis*, *optimus*, *fas*, *nefas*, *opus est*) is `advcl` of that adjective or predicate noun.

- `sup-03` *facile dictu est*
    - *dictu* : head *facile*, `advcl`
    - *supin en -u d'un adjectif d'évaluation : advcl de l'adjectif*
- `sup-03b` *nefas est dictu*
    - *dictu* : head *nefas*, `advcl`
    - *supin en -u d'une expression d'évaluation : advcl du nom prédicat*

#### SUP-4

[SUP-4](phaenomena/supinum.md#rule): Future passive infinitive (*urbem captum iri*, *se occisum iri*): *iri* is a `VERB` in the infinitive and heads the clause, taking the clause's relation (`ccomp` in an infinitive clause, [ACI-1](phaenomena/accusativus-cum-infinitivo.md#rule)).

- `sup-04` *puto urbem captum iri*
    - *urbem* : head *captum*, `obj`
    - *captum* : head *iri*, `advcl`
    - *iri* : head *puto*, `ccomp`, `VERB`, lemma *eo*
    - *infinitif futur passif : iri tête VERB, le supin advcl de iri, l'accusatif obj du supin*
- `sup-04b` *dixit se occisum iri*
    - *se* : head *occisum*, `obj`
    - *occisum* : head *iri*, `advcl`
    - *iri* : head *dixit*, `ccomp`, `VERB`
    - *se occisum iri : se obj du supin, iri tête ccomp*

#### SUP-5

[SUP-5](phaenomena/supinum.md#rule): A form in *-um* or *-u* is a supine only in the uses of SUP-2 (*-um* after a verb of motion) and SUP-3 (*-u* with an expression of evaluation).

- `sup-05` *maior natu est*
    - *natu* : `NOUN`, lemma *natus*
    - *forme en -u à fonction de nom : NOUN sous son propre lemme*
- `sup-05b` *auditu percipit*
    - *auditu* : `NOUN`, lemma *auditus*
    - *forme en -u avec un sens de nom : NOUN sous son propre lemme*
- `sup-05c` *auditum uenit*
    - *auditum* : `VERB`, lemma *audio*
    - *supin en -um après un verbe de mouvement : VERB, lemme du verbe*

### Focus adverbs

[Focus adverbs](phaenomena/focus.md#rule)

#### FOC-1

[FOC-1](phaenomena/focus.md#rule): Emphasizing particles are `advmod:emph` and depend on the word that is their scope.

- `co-02c` *et Caesar et Pompeius uenerunt*
    - *et* : `cc`, `CCONJ`
    - *et… et : chaque conjonction dépend de son propre conjoint, la première comprise ; la première n'est pas focalisante (FOC, test 2)*
- `foc-01` *etiam pueri uenerunt*
    - *etiam* : `advmod:emph`
    - *etiam précède sa portée : advmod:emph du mot qui suit (FOC-1)*
- `foc-01b` *tantum tres uenerunt*
    - *tantum* : `advmod:emph`
    - *particule exclusive tantum : advmod:emph (FOC-1)*
- `foc-01c` *sapiens solum uiuit*
    - *solum* : `advmod:emph`, `ADV`
    - *particule exclusive solum : advmod:emph, dépend du mot qui précède (Pinkster § 22.20, § 22.23)*
- `foc-01d` *tantum ualet*
    - *tantum* : `advmod`
    - *tantum « tant », adverbe de degré du verbe : advmod, non advmod:emph*

#### FOC-2

[FOC-2](phaenomena/focus.md#rule): Categories:

- `fix-03d` *sicut et nos ita faciunt*
    - *et* : `ADV`
    - *sicut et : et « aussi » ADV advmod:emph du mot qui suit*
- `foc-01` *etiam pueri uenerunt*
    - *etiam* : `ADV`
    - *etiam précède sa portée : advmod:emph du mot qui suit (FOC-1)*
- `foc-02` *ego quoque uenio*
    - *quoque* : head *ego*, `advmod:emph`, `PART`
    - *quoque PART, suit sa portée*
- `par-06c` *nam et Caesar uenit*
    - *et* : `ADV`
    - *nam et : et « aussi », emphase du mot qui suit, non particule de liaison (II, § 22.21)*

#### FOC-3

[FOC-3](phaenomena/focus.md#rule): Scope and position.

- `co-06a` *non solum Romae sed etiam Athenis*
    - *etiam* : head *Athenis*, `advmod:emph`
    - *non solum… sed etiam : coordination ; solum dépend du premier terme, qui le suit, et non de solum (FOC-5)*
- `foc-01` *etiam pueri uenerunt*
    - *etiam* : head *pueri*
    - *etiam précède sa portée : advmod:emph du mot qui suit (FOC-1)*
- `foc-01b` *tantum tres uenerunt*
    - *tantum* : head *tres*
    - *particule exclusive tantum : advmod:emph (FOC-1)*
- `foc-01c` *sapiens solum uiuit*
    - *solum* : head *sapiens*
    - *particule exclusive solum : advmod:emph, dépend du mot qui précède (Pinkster § 22.20, § 22.23)*
- `foc-02` *ego quoque uenio*
    - *quoque* : head *ego*, `advmod:emph`
    - *quoque PART, suit sa portée*
- `foc-03` *etiam si pluet, ueniam*
    - *etiam* : head *pluet*, `advmod:emph`
    - *etiam si : la particule dépend du prédicat de la subordonnée*
- `foc-05b` *non modo pueri sed etiam senes uenerunt*
    - *etiam* : head *senes*
    - *non modo… sed etiam : modo et etiam advmod:emph, non advmod:neg, sed cc ; modo dépend du premier terme, non de modo*

#### FOC-4

[FOC-4](phaenomena/focus.md#rule): The following are not emphasizing particles and keep their ordinary analysis:

- `neg-04a` *ne epistulam quidem misit*
    - *quidem* : `discourse`, `PART`
    - *ne… quidem : tous deux dépendent du mot mis en relief*
- `foc-01d` *tantum ualet*
    - *tantum* : head *ualet*, `advmod`, `ADV`
    - *tantum « tant », adverbe de degré du verbe : advmod, non advmod:emph*
- `foc-04a` *modo uenit*
    - *modo* : head *uenit*, `advmod:tmod`, `ADV`
    - *modo « tout à l'heure » : advmod:tmod*
- `foc-04b` *hoc modo fecit*
    - *modo* : head *fecit*, `obl`, `NOUN`, lemma *modus*
    - *modo nom : NOUN obl*
- `foc-04c` *ueniam modo liceat*
    - *modo* : head *liceat*, `mark`, `SCONJ`
    - *modo « pourvu que » : SCONJ mark*
- `foc-04d` *tantum pecuniae habet*
    - *tantum* : `DET`, lemma *tantus*
    - *tantum déterminant : DET*
- `foc-04e` *maxime utilis est*
    - *maxime* : head *utilis*, `advmod`
    - *maxime adverbe de degré : advmod*
- `foc-04f` *modo ridet, modo flet*
    - *modo* : head *ridet*, `advmod:tmod`
    - *modo* : head *flet*, `advmod:tmod`
    - *modo… modo : chacun advmod:tmod de son prédicat*

#### FOC-5

[FOC-5](phaenomena/focus.md#rule): *non solum… sed etiam* and *non modo… sed etiam*: *solum*, *modo* and *etiam* are `advmod:emph`, *non* is `advmod:neg`, and *sed* is `cc` ([CO-6](phaenomena/coordinatio.md#rule)).

- `co-06a` *non solum Romae sed etiam Athenis*
    - *non* : head *solum*, `advmod:neg`
    - *solum* : head *Romae*, `advmod:emph`
    - *sed* : head *Athenis*, `cc`
    - *etiam* : head *Athenis*, `advmod:emph`
    - *non solum… sed etiam : coordination ; solum dépend du premier terme, qui le suit, et non de solum (FOC-5)*
- `foc-05b` *non modo pueri sed etiam senes uenerunt*
    - *non* : head *modo*, `advmod:neg`, `PART`
    - *modo* : head *pueri*, `advmod:emph`, `ADV`
    - *sed* : head *senes*, `cc`, `CCONJ`
    - *etiam* : `advmod:emph`, `ADV`
    - *non modo… sed etiam : modo et etiam advmod:emph, non advmod:neg, sed cc ; modo dépend du premier terme, non de modo*

#### FOC-6

[FOC-6](phaenomena/focus.md#rule): *praecipue*, *potissimum*, *maxime* "especially", *utique*, *certe* "at least": when they bear on a constituent (*haec potissimum causa*, *hoc certe tempore*), they are `ADV` `advmod:emph` of its head, like *praesertim*.

- `foc-06a` *hac causa potissimum uenit*
    - *potissimum* : head *causa*, `advmod:emph`
    - *potissimum porte sur le constituant qui précède*

### Lemmas and morphological features

[Lemmas and morphological features](phaenomena/lemmata.md#rule)

#### LEM-1

[LEM-1](phaenomena/lemmata.md#rule): Reference.

- `lem-01` *iuuenis uenit Pompeium*
    - *iuuenis* : lemma *juvenis*
    - *uenit* : lemma *venio*
    - *lemme : vedette sans quantités, v et j consonantiques, minuscule sauf nom propre*
- `lem-01c` *iam uenit*
    - *iam* : lemma *jam*
    - *adverbe : vedette avec j consonantique*

#### LEM-2

[LEM-2](phaenomena/lemmata.md#rule): Verbs:

- `cop-04b` *Marcus uidetur sapiens*
    - *uidetur* : lemma *videor*
    - *uideor : verbe plein, attribut xcomp*
- `or-01a` *uenio, inquit, Romam*
    - *inquit* : lemma *inquam*
    - *inquit en incise : le discours dépend de lui en ccomp:reported ; inquit est la racine*
- `lem-02b` *hortatur nos*
    - *hortatur* : lemma *hortor*
    - *verbe : première personne du présent ; déponent sous sa forme passive*
- `lem-02c` *fert onus*
    - *fert* : lemma *fero*
    - *verbe irrégulier : fero*
- `lv-08d` *hostis a milite uidetur*
    - *uidetur* : lemma *video*
    - *uideor « être vu », avec un agent : vrai passif, lemme video, nsubj:pass*

#### LEM-3

[LEM-3](phaenomena/lemmata.md#rule): Nouns:

- `lem-03a` *Germani pugnant*
    - *Germani* : lemma *Germanus*
    - *peuple : lemme au singulier*
- `lem-03b` *Didonem amauit Iulia*
    - *Didonem* : lemma *Dido*
    - *Iulia* : lemma *Julia*
    - *nom propre grec : nominatif de sa propre déclinaison ; nom de femme : son propre lemme*
- `ls-04c` *Athenienses uicerunt*
    - *Athenienses* : lemma *Atheniensis*
    - *peuple publié au pluriel : singulier que le Vocabularium a comme adjectif de même sens ; Lemme= reste celui du peuple*

#### LEM-4

[LEM-4](phaenomena/lemmata.md#rule): Adjectives, pronouns and determiners:

- `ptc-03b` *occisus dictator pulcherrimum uidebatur facinus*
    - *pulcherrimum* : lemma *pulcher*
    - *participe dominant en fonction de sujet : csubj*
- `cmp-05a` *Marcus magis idoneus est quam Gaius*
    - *magis* : lemma *magis*
    - *avec magis : le terme se rattache au mot que magis modifie*
- `lj-03p` *proximam uillam emit*
    - *proximam* : lemma *propior*
    - *comparatif sans positif : il est le lemme, et son superlatif le suit*

#### LEM-5

[LEM-5](phaenomena/lemmata.md#rule): Normalised lemmas:

- `co-02d` *nec uenit nec scripsit*
    - *nec* : lemma *neque*
    - *nec* : lemma *neque*
    - *nec… nec : chaque nec est cc de son conjoint ; nec n'est pas découpé, lemme neque*
- `co-03` *senatus ac populus Romanus decreuerunt*
    - *ac* : lemma *atque*
    - *atque reste un seul mot ; ac a pour lemme atque*
- `ag-01` *a Caesare uicti sunt*
    - *a* : lemma *ab*
    - *a/ab + ablatif d'un passif désignant le sujet de l'actif : obl:agent*
- `da-05a` *rogo te quid facias*
    - *quid* : lemma *quis*
    - *la chose est une interrogative indirecte : ccomp, la personne reste obj*
- `rel-05b` *audio quae dicis*
    - *quae* : lemma *qui*
    - *relative autonome objet à l'indicatif : ccomp:relcl*
- `lt-01f` *e castris eruperunt*
    - *e* : lemma *ex*
    - *ex urbe, e préposition : lemme ex*
- `or-06a` *se Romam iturum esse*
    - *se* : lemma *sui*
    - *discours indirect libre : l'infinitif est racine, l'accusatif nsubj*

#### LEM-6

[LEM-6](phaenomena/lemmata.md#rule): Splitting and special forms:

- `co-02a` *pugnant magnoque animo uincunt*
    - *que* : lemma *que*, split in *magnoque*
    - *-que dépend de la tête du conjoint qu'il introduit, non de son hôte*
- `pre-02b` *mecum uenit*
    - *cum* : lemma *cum*, split in *mecum*
    - *mecum : mot multi-tokens, le pronom porte la relation, cum case (Post)*
- `np-05` *M. Tullius dixit*
    - *M.* : lemma *Marcus*
    - *abréviation : forme écrite, lemme et traits du mot complet, Abbr=Yes*

#### LEM-7

[LEM-7](phaenomena/lemmata.md#rule): Features (FEATS).

- `lem-07` *rosae florebant*
    - *rosae* : features `Case=Nom|Gender=Fem|Number=Plur`
    - *florebant* : features `Aspect=Imp|Mood=Ind|Number=Plur|Person=3|Tense=Past|VerbForm=Fin|Voice=Act`
    - *traits : inventaire et valeurs de LEM-7 ; temps et aspect selon LEM-8*
- `lem-07b` *fortior est*
    - *fortior* : features `Case=Nom|Degree=Cmp|Gender=Masc|Number=Sing`
    - *est* : features `Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin`
    - *adjectif au comparatif : Case, Gender, Number, Degree*

#### LEM-8

[LEM-8](phaenomena/lemmata.md#rule): Tense and aspect:

- `cop-03c` *facturus est*
    - *facturus* : features `VerbForm=Part|Voice=Act|Aspect=Prosp`
    - *futur périphrastique actif : aux*
- `ptc-02a` *Marcus flens abiit*
    - *flens* : features `VerbForm=Part|Voice=Act|Aspect=Imp`
    - *participe prédicatif accordé au sujet exprimé : advcl:pred du verbe, non acl du nom*
- `lem-07` *rosae florebant*
    - *florebant* : features `Aspect=Imp|Mood=Ind|Number=Plur|Person=3|Tense=Past|VerbForm=Fin|Voice=Act`
    - *traits : inventaire et valeurs de LEM-7 ; temps et aspect selon LEM-8*
- `lem-08` *uenerat cum uenero*
    - *uenerat* : features `Aspect=Perf|Mood=Ind|Tense=Pqp|VerbForm=Fin`
    - *uenero* : features `Aspect=Perf|Mood=Ind|Tense=Fut|VerbForm=Fin`
    - *plus-que-parfait et futur antérieur*
- `ut-04a` *spero fore ut uincas*
    - *fore* : features `VerbForm=Inf|Aspect=Prosp`
    - *fore ut : fore tête et ccomp, la proposition en ut csubj (Pinkster I, § 7.73)*

#### LEM-9

[LEM-9](phaenomena/lemmata.md#rule): Deponents have `Voice=Pass` on every passive-form word, and `Voice=Act` on their present and future participles and their gerund.

- `cop-03b` *Cicero locutus est*
    - *locutus* : lemma *loquor*, features `VerbForm=Part|Voice=Pass|Aspect=Perf`
    - *parfait d'un déponent : aux, et non aux:pass*
- `ptc-02b` *comminatus eiecit*
    - *comminatus* : features `VerbForm=Part|Voice=Pass`
    - *participe prédicatif sans nom exprimé*
- `lem-09` *sequens eum sequitur*
    - *sequens* : lemma *sequor*, features `VerbForm=Part|Voice=Act|Aspect=Imp`
    - *sequitur* : lemma *sequor*, features `Voice=Pass`
    - *déponent : Voice=Pass aux formes passives, Voice=Act au participe présent ; lemme passif*

### Noun and adjective complement clauses

[Noun and adjective complement clauses](phaenomena/complementa.md#rule)

#### CN-1

[CN-1](phaenomena/complementa.md#rule): A clause that complements a noun is `acl` of that noun, whatever its type.

- `rel-05c` *quaestionem habeo utrum ueniat*
    - *ueniat* : head *quaestionem*, `acl`
    - *interrogative indirecte complément d'un nom : acl*
- `ut-03` *spem habebat ut hostes cederent*
    - *cederent* : head *spem*, `acl`
    - *proposition en ut complément d'un nom : acl*
- `ut-03b` *timor ne ueniret omnes tenebat*
    - *ueniret* : head *timor*, `acl`
    - *proposition en ne complément d'un nom : acl*
- `cn-01` *nuntius te quaestorem factum uenit*
    - *te* : head *factum*, `nsubj`
    - *factum* : head *nuntius*, `acl`
    - *infinitive complément d'un nom : acl ; l'accusatif reste nsubj*

#### CN-2

[CN-2](phaenomena/complementa.md#rule): A clause that complements an adjective depends on it:

- `cn-02a` *paratus pugnare est*
    - *pugnare* : head *paratus*, `xcomp`
    - *infinitif sans sujet propre d'un adjectif : xcomp*
- `cn-02b` *dignus est ut laudetur*
    - *laudetur* : head *dignus*, `ccomp`
    - *proposition avec subordonnant complément d'un adjectif : ccomp*

#### CN-3

[CN-3](phaenomena/complementa.md#rule): A relative clause without an antecedent that complements an adjective (*dignus qui imperet*, *indignos quos habeas*, *idoneus qui*) is `ccomp:relcl` of the adjective, following [REL-2](phaenomena/relativa.md#rule).

- `cn-03` *dignus est qui imperet*
    - *qui* : head *imperet*, `nsubj`
    - *imperet* : head *dignus*, `ccomp:relcl`
    - *relative sans antécédent complément d'un adjectif : ccomp:relcl*
- `cn-03b` *idoneus est qui doceat*
    - *doceat* : head *idoneus*, `ccomp:relcl`
    - *relative sans antécédent complément d'un adjectif : ccomp:relcl*

#### CN-4

[CN-4](phaenomena/complementa.md#rule): If the noun or adjective is the predicate of *sum* (expressed or not) and the clause is its subject, the clause is `csubj` of the predicate, not `acl` or `ccomp`.

- `aci-01c` *necesse est te abire*
    - *abire* : head *necesse*, `csubj`
    - *infinitive sujet de necesse est : csubj*
- `cn-04` *tempus est abire*
    - *abire* : head *tempus*, `csubj`
    - *nom prédicat de sum, proposition sujet : csubj*

#### CN-5

[CN-5](phaenomena/complementa.md#rule): A clause that complements an adverb (*apte ad dicendum*, *satis ad uiuendum*) depends on it as `advcl`.

- `cn-05` *satis ad uiuendum habet*
    - *uiuendum* : head *satis*, `advcl`
    - *proposition qui complète un adverbe : advcl*
- `cn-05b` *apte ad dicendum loquitur*
    - *dicendum* : head *apte*, `advcl`
    - *proposition qui complète un adverbe : advcl de l'adverbe*

#### CN-6

[CN-6](phaenomena/complementa.md#rule): *certiorem facere* and *certior fieri* + clause (*certiorem me fecit te uenisse*, *certior factus est quid ageretur*): the clause complements the adjective, `ccomp` of *certiorem* (CN-2).

- `cn-06a` *certiorem me fecit te uenisse*
    - *uenisse* : head *certiorem*, `ccomp`
    - *certiorem facere + infinitive*

### Wishes, injunctions and the middle voice

[Wishes, injunctions and the middle voice](phaenomena/modus.md#rule)

#### MOD-1

[MOD-1](phaenomena/modus.md#rule): *utinam* is `ADV` and depends on the predicate of the wish clause as `advmod`.

- `mod-01a` *utinam ueniat*
    - *utinam* : head *ueniat*, `advmod`, `ADV`
    - *ueniat* : root
    - *utinam : ADV advmod du prédicat, la proposition racine*
- `mod-01b` *o si ueniat*
    - *si* : head *ueniat*, `mark`, `SCONJ`
    - *ueniat* : root
    - *o si + subjonctif : si mark, la proposition reste racine*

#### MOD-2

[MOD-2](phaenomena/modus.md#rule): *age*, *agite*, *agedum* before an imperative or a hortatory subjunctive are `VERB` (lemma *ago*).

- `voc-06b` *age, dic*
    - *age* : head *dic*, `discourse`, `VERB`, lemma *ago*
    - *age devant un impératif : VERB discourse du verbe suivant*
- `mod-02` *dic, sodes*
    - *sodes* : head *dic*, `discourse`, `ADV`, lemma *sodes*
    - *sodes formule de politesse : ADV discourse (MOD-2, VOC-6)*

#### MOD-3

[MOD-3](phaenomena/modus.md#rule): *fac*, *uide*, *caue*, *uelim*, *nolim*, *malim*, *uellem* + subjunctive with no subordinator (*fac uenias*, *uelim scribas*, *uide sis*): the subjunctive clause is `ccomp` of the verb of will ([NEG-9](phaenomena/negatio.md#rule) for *caue*).

- `neg-09b` *caue facias*
    - *facias* : head *caue*, `ccomp`
    - *caue + subjonctif sans subordonnant : ccomp*
- `mod-03a` *fac uenias*
    - *uenias* : head *fac*, `ccomp`
    - *fac + subjonctif sans subordonnant : ccomp*
- `mod-03b` *uelim scribas*
    - *scribas* : head *uelim*, `ccomp`

#### MOD-4

[MOD-4](phaenomena/modus.md#rule): The historical infinitive and the exclamatory infinitive clause (*me miserum esse!*) remain roots ([ACI-5](phaenomena/accusativus-cum-infinitivo.md#rule)).

- `sv-03b` *me miserum*
    - *me* : root
    - *accusatif d'exclamation*
- `aci-05` *hostes instare*
    - *instare* : root
    - *infinitif de narration : racine, le sujet reste nsubj*

#### MOD-5

[MOD-5](phaenomena/modus.md#rule): Middle voice and intransitivisation (*lauor*, *uertor*, *moueor*, *feror* "rush", *exerceor*, *delector*): the verb keeps `Voice=Pass`, and its subject is `nsubj:pass`, since the form is passive ([LEM-9](phaenomena/lemmata.md#rule)).

- `cop-03b` *Cicero locutus est*
    - *Cicero* : head *locutus*, `nsubj`
    - *parfait d'un déponent : aux, et non aux:pass*
- `imp-07a` *se torquet*
    - *se* : head *torquet*, `obj`
    - *réfléchi objet : PRON obj, Reflex=Yes, lemme sui*
- `mod-05a` *puer lauatur*
    - *puer* : head *lauatur*, `nsubj:pass`
    - *lauatur* : features `Voice=Pass`
    - *voix moyenne : Voice=Pass, sujet nsubj:pass*
- `mod-05b` *se mouet*
    - *se* : head *mouet*, `obj`
    - *verbe actif + se : se obj*

#### MOD-6

[MOD-6](phaenomena/modus.md#rule): A subjunctive of wish, exhortation, deliberation or possibility in an independent clause (*eamus*, *quid faciam?*, *dicat aliquis*) has no structure of its own.

- `or-06b` *Caesar in Galliam reuerteretur*
    - *reuerteretur* : root, features `Mood=Sub`
    - *ordre au subjonctif dans le discours indirect : racine*
- `mod-06` *eamus*
    - *eamus* : root, features `Mood=Sub`
    - *subjonctif d'exhortation : racine, Mood=Sub*

#### MOD-7

[MOD-7](phaenomena/modus.md#rule): An *ut* clause used as an indignant question (*tu ut umquam te corrigas?*, *egone ut te interpellem?*) is the root of its sentence.

- `mod-07` *egone ut te interpellem?*
    - *ut* : head *interpellem*, `mark`, `SCONJ`
    - *interpellem* : root
    - *question indignée en ut : la proposition est racine, ut mark (Pinkster I, § 6.26)*

#### MOD-8

[MOD-8](phaenomena/modus.md#rule): An independent clause opened by a subordinator: a wish with *ut* (*ut te di perdant*), a comparison with *quasi* (*quasi tu nescias!*), a condition with *si* on its own, a direct question with *si* (*si licet sabbato curare?*, Late Latin).

- `mod-08a` *ut te di perdant*
    - *ut* : head *perdant*, `mark`
    - *perdant* : root
    - *ut de souhait : mark de la racine*
- `mod-08b` *qui illum di perdant*
    - *qui* : head *perdant*, `advmod`, `ADV`
    - *qui de souhait : adverbe*
- `mod-08c` *si licet sabbato curare*
    - *si* : head *licet*, `mark`
    - *licet* : root
    - *question directe en si, latin tardif (Vulg. Luc. 14.3 ; I, § 6.17)*

#### MOD-9

[MOD-9](phaenomena/modus.md#rule): Oaths and set phrases in the subjunctive.

- `mod-09a` *peream ni piscem eum putaui*
    - *peream* : root
    - *putaui* : head *peream*, `advcl`
    - *serment suivi de ni : la formule est la principale*
- `mod-09b` *ita me di ament, gaudeo*
    - *ita* : head *ament*, `advmod`
    - *ament* : head *gaudeo*, `parataxis`
    - *formule insérée sans lien : parataxis*

#### MOD-10

[MOD-10](phaenomena/modus.md#rule): Subject of an imperative.

- `mod-10a` *aperite aliquis*
    - *aliquis* : head *aperite*, `nsubj`
    - *sujet indéfini d'un impératif de deuxième personne*

### Word order, hyperbaton and tmesis

[Word order, hyperbaton and tmesis](phaenomena/ordo.md#rule)

#### ORD-1

[ORD-1](phaenomena/ordo.md#rule): A word's position never changes its relation.

- `gen-09` *Caesarem uidi*
    - *Caesarem* : head *uidi*, `obj`
    - *l'objet mis en tête garde sa relation : la saillance n'est pas encodée*
- `gen-09b` *uidi Caesarem*
    - *Caesarem* : head *uidi*, `obj`
- `ord-01d` *is olet, cancer*
    - *cancer* : `dislocated`
    - *queue : dislocated, comme le thème qui précède (II, § 22.16)*

#### ORD-2

[ORD-2](phaenomena/ordo.md#rule): Hyperbaton: a word separated from its head by other words depends on its grammatical head, however far away it is (*magnum* `amod` of *dolorem* in *magnum nobis attulit dolorem*).

- `ord-02` *magnum nobis attulit dolorem*
    - *magnum* : head *dolorem*, `amod`
    - *hyperbate : le mot dépend de sa tête grammaticale, arbre non projectif*
- `ord-02b` *summam ille habet gloriam*
    - *summam* : head *gloriam*, `amod`
    - *hyperbate de l'adjectif : amod de son nom malgré la distance*

#### ORD-3

[ORD-3](phaenomena/ordo.md#rule): Discontinuous conjunct (*Gallos uicit et Belgas*): the second conjunct depends on the first as `conj`, and its conjunction is `cc` ([CO-1](phaenomena/coordinatio.md#rule), [CO-2](phaenomena/coordinatio.md#rule)), even if the verb separates them.

- `ord-03` *Gallos uicit et Belgas*
    - *et* : head *Belgas*, `cc`
    - *Belgas* : head *Gallos*, `conj`
    - *conjoint disjoint : conj du premier conjoint, cc du second*
- `ord-03b` *pater uenit et mater*
    - *et* : head *mater*, `cc`
    - *mater* : head *pater*, `conj`
    - *conjoint disjoint sujet après le verbe*

#### ORD-4

[ORD-4](phaenomena/ordo.md#rule): Tmesis of a compound verb (*collo dare bracchia circum*, *inter enim iecta est*, *de me hortatur*): tokens follow the text.

- `ord-04` *inter enim iecta est*
    - *inter* : head *iecta*, `advmod`, `ADV`, lemma *inter*
    - *iecta* : lemma *jacio*
    - *tmèse : le préverbe isolé ADV advmod, lemmatisé sous sa forme ; le verbe garde le lemme de sa forme*
- `ord-04b` *per mihi gratum est*
    - *per* : head *gratum*, `advmod`, `ADV`, lemma *per*
    - *per intensif séparé : ADV advmod de l'adjectif*

#### ORD-5

[ORD-5](phaenomena/ordo.md#rule): *-cumque*, *-libet* and *-uis* separated from their pronoun or adverb (*quae me cumque*, *qua te libet*) are `PART`, lemmatised *cumque*, *libet*, *uis*, and depend on the pronoun or adverb as `fixed`.

- `ord-05` *quae me cumque uocant*
    - *cumque* : head *quae*, `fixed`, `PART`, lemma *cumque*
    - *-cumque séparé : PART fixed du pronom, seule exception à la contiguïté*
- `ord-05b` *ubi me cumque uidebis, saluta*
    - *cumque* : head *ubi*, `fixed`, `PART`, lemma *cumque*
    - *-cumque séparé d'un adverbe : PART fixed de l'adverbe*

#### ORD-6

[ORD-6](phaenomena/ordo.md#rule): Second-position enclitics (*-que*, *-ue*, *-ne*, *enim*, *autem*, *uero*, *quidem*) attach by function, not to their host: [CO-2](phaenomena/coordinatio.md#rule), [INT-2](phaenomena/interrogatio.md#rule), [PAR-3](phaenomena/particulae.md#rule), [FOC-4](phaenomena/focus.md#rule).

- `int-02b` *tune uenis?*
    - *ne* : head *uenis*, `discourse`
    - *-ne sur un mot qui n'est pas le prédicat : il dépend du prédicat*
- `par-03a` *cum autem uenisset, abiit*
    - *autem* : head *abiit*, `discourse`
    - *connecteur dans une subordonnée initiale : il dépend du prédicat principal*

#### ORD-7

[ORD-7](phaenomena/ordo.md#rule): Constituent written outside its clause, or on the boundary of two clauses.

- `ord-07a` *unam rem uereor ne non probes*
    - *rem* : head *probes*, `obj`
    - *constituant écrit avant le subordonnant dont il dépend*
- `ord-07b` *Agamemnon cum filiam deuouisset immolauit*
    - *Agamemnon* : head *immolauit*, `nsubj`
    - *constituant initial commun aux deux propositions*

### Lemmatisation · Adjectifs et participes

[Lemmatisation · Adjectifs et participes](lemmatisatio/adiectiua.md#regles)

#### LJ-1

[LJ-1](lemmatisatio/adiectiua.md#regles): Forme de citation

- `sub-03c` *ceteri fugerunt*
    - *ceteri* : lemma *ceterus*
    - *ceteri : lemme ceterus*
- `det-01g` *plerique fugerunt*
    - *plerique* : lemma *plerusque*
    - *plerique : DET (DET-1), lemme plerusque (LJ-1, SUB-3)*

#### LJ-2

[LJ-2](lemmatisatio/adiectiua.md#regles): Adjectifs pluriels

- `num-06a` *singulos agros dedit*
    - *singulos* : lemma *singuli*
    - *distributif : ADJ NumType=Dist, amod*
- `lj-02b` *singulos denarios dedit paucis*
    - *singulos* : lemma *singuli*
    - *paucis* : lemma *paucus*
    - *distributif publié au pluriel ; paucus au singulier, quantifiant DET (DET-1, LX-7)*

#### LJ-3

[LJ-3](lemmatisatio/adiectiua.md#regles): Degrés

- `ptc-03b` *occisus dictator pulcherrimum uidebatur facinus*
    - *pulcherrimum* : lemma *pulcher*
    - *participe dominant en fonction de sujet : csubj*
- `cmp-02a` *hic est melior quam ille*
    - *melior* : lemma *bonus*
    - *second terme nominal sans verbe : obl:cmp, quam case du terme*
- `cmp-03a` *maior est quam putabam*
    - *maior* : lemma *magnus*
    - *second terme avec verbe : advcl:cmp*
- `nom-01b` *uir magni ingenii et summa uirtute*
    - *summa* : lemma *superus*
    - *génitif de qualité et ablatif de qualité : nmod*
- `lj-03p` *proximam uillam emit*
    - *proximam* : lemma *propior*
    - *comparatif sans positif : il est le lemme, et son superlatif le suit*

#### LJ-4

[LJ-4](lemmatisatio/adiectiua.md#regles): Adjectifs dérivés

- `lj-04` *aureus anulus*
    - *aureus* : lemma *aureus*
    - *adjectif dérivé : son propre lemme ; féminin substantivé ⇒ masculin*
- `lj-04b` *humana curat*
    - *humana* : lemma *humanus*

#### LJ-5

[LJ-5](lemmatisatio/adiectiua.md#regles): Participes lexicalisés

- `ptc-05` *uir doctus*
    - *doctus* : `ADJ`, lemma *doctus*
    - *participe lexicalisé à article d'adjectif, employé dans ce sens : ADJ sous son propre lemme*
- `lj-05b` *homo doctissimus*
    - *doctissimus* : `ADJ`, lemma *doctus*
    - *participe au superlatif : ADJ sous son propre lemme*

#### LJ-6

[LJ-6](lemmatisatio/adiectiua.md#regles): Adjectifs substantivés

- `lj-06` *maiores dixerunt*
    - *maiores* : `NOUN`, lemma *majores*
    - *maiores « ancêtres » : NOUN majores*
- `lj-06b` *maiores sunt*
    - *maiores* : `ADJ`, lemma *magnus*
    - *maiores « plus grands » : magnus*

#### LJ-7

[LJ-7](lemmatisatio/adiectiua.md#regles): Adjectifs de nom propre

- `ld-06` *populus Romanus uincit*
    - *Romanus* : `ADJ`, lemma *Romanus*
    - *adjectif tiré d'un nom propre : son lemme, distinct du nom de lieu*
- `lj-07` *Graeci uenerunt Tulliana*
    - *Graeci* : lemma *Graecus*
    - *Tulliana* : lemma *Tullianus*
    - *adjectif de nom propre employé comme nom : majuscule, son lemme*

#### LJ-8

[LJ-8](lemmatisatio/adiectiua.md#regles): Adjectifs pronominaux

- `lj-08` *totius urbis*
    - *totius* : lemma *totus*
    - *adjectifs pronominaux : masculin singulier*
- `lj-08b` *nullius rei*
    - *nullius* : lemma *nullus*

### Lemmatisation · Adverbes

[Lemmatisation · Adverbes](lemmatisatio/aduerbia.md#regles)

#### LA-1

[LA-1](lemmatisatio/aduerbia.md#regles): Forme de citation

- `lt-03c` *cotidie legit*
    - *cotidie* : lemma *cottidie*
    - *cotidie : lemme cottidie*
- `la-01b` *cotidie uenit*
    - *cotidie* : lemma *cottidie*
    - *adverbe : forme du positif dans la graphie du Vocabularium*
- `la-01c` *setius fit*
    - *setius* : lemma *secus*

#### LA-2

[LA-2](lemmatisatio/aduerbia.md#regles): Adverbes dérivés

- `ld-03` *certe punit seuerissime*
    - *certe* : lemma *certe*
    - *adverbe dérivé et ses degrés : lemme de l'adverbe au positif*
- `la-02c` *ualde fortiter pugnat*
    - *ualde* : lemma *valde*
    - *fortiter* : lemma *fortiter*
    - *adverbes dérivés : leur propre lemme*

#### LA-3

[LA-3](lemmatisatio/aduerbia.md#regles): Cas figés pris comme adverbes

- `fix-03c` *una cum amicis uenit*
    - *una* : lemma *una*
    - *una cum : una ADV advmod du nom régi par cum*
- `foc-01b` *tantum tres uenerunt*
    - *tantum* : lemma *tantum*
    - *particule exclusive tantum : advmod:emph (FOC-1)*
- `la-03n` *noctu uenit*
    - *noctu* : `ADV`, lemma *noctu*, MISC `Lemme=L046897`
    - *noctu adverbe, nocte nom*
- `la-03o` *nocte uenit*
    - *nocte* : `NOUN`, lemma *nox*

#### LA-4

[LA-4](lemmatisatio/aduerbia.md#regles): Degrés des adverbes

- `co-08b` *magis magisque crescit*
    - *magis* : lemma *magis*
    - *répétition avec coordonnant : coordination ordinaire*
- `cmp-02b` *libentius Romae quam in agris uiuit*
    - *libentius* : lemma *libenter*
    - *second terme prépositionnel sans verbe : obl:cmp, pas d'orphan*
- `cmp-03b` *plus Caesar Gallis quam Pompeius Hispanis credebat*
    - *plus* : lemma *multum*
    - *second terme sans verbe à deux constituants : advcl:cmp, premier reste promu, l'autre orphan*
- `cmp-05a` *Marcus magis idoneus est quam Gaius*
    - *magis* : lemma *magis*
    - *avec magis : le terme se rattache au mot que magis modifie*
- `foc-04e` *maxime utilis est*
    - *maxime* : lemma *magis*
    - *maxime adverbe de degré : advmod*
- `cmp-04b` *luce clarius lucet*
    - *clarius* : lemma *clare*
    - *ablatif de comparaison d'un adverbe comparatif*
- `foc-06a` *hac causa potissimum uenit*
    - *potissimum* : lemma *potius*
    - *potissimum porte sur le constituant qui précède*

#### LA-5

[LA-5](lemmatisatio/aduerbia.md#regles): Adverbe ou préposition

- `pre-04a` *ante lucem surrexit*
    - *ante* : lemma *ante*
    - *ante qui régit un cas : ADP case*
- `pre-04b` *post uenit*
    - *post* : lemma *post*
    - *post sans régime au sens de temps : ADV advmod:tmod, même lemme*
- `pre-04f` *clam patrem abiit*
    - *clam* : lemma *clam*
    - *clam « à l'insu de » qui régit l'accusatif : ADP case, même lemme que l'adverbe*

#### LA-6

[LA-6](lemmatisatio/aduerbia.md#regles): Adverbes interrogatifs et relatifs

- `int-01d` *quare fugis?*
    - *quare* : lemma *quare*
    - *quare : adverbe simple, non découpé*
- `la-06b` *quare uenis?*
    - *quare* : lemma *quare*
    - *interrogatifs : quare un mot, lemme quare ; quomodo*
- `la-06c` *quomodo uales?*
    - *quomodo* : lemma *quomodo*

#### LA-7

[LA-7](lemmatisatio/aduerbia.md#regles): Adverbes de négation et d'affirmation

- `la-07` *haud scio immo quidem uidi*
    - *haud* : lemma *haud*
    - *immo* : `ADV`, lemma *immo*
    - *quidem* : `PART`, lemma *quidem*
    - *adverbes de négation et d'affirmation*
- `la-07b` *minime placet nequaquam uenit*
    - *minime* : lemma *parum*
    - *nequaquam* : lemma *nequaquam*
    - *minime ⇒ parum ; nequaquam*

### Lemmatisation · Hors lexique : mots étrangers, abréviations, latin tardif

[Lemmatisation · Hors lexique : mots étrangers, abréviations, latin tardif](lemmatisatio/extra.md#regles)

#### LE-1

[LE-1](lemmatisatio/extra.md#regles): Écriture grecque

- `le-01` *dicitur λόγος*
    - *λόγος* : `X`, lemma *λόγος*, features `Foreign=Yes`
    - *mot en alphabet grec : forme pour lemme, X, Foreign=Yes*
- `le-01b` *theos dicitur*
    - *theos* : `X`, lemma *theos*, features `Foreign=Yes`
    - *mot grec translittéré absent du Vocabularium : forme du texte, X, Foreign=Yes*

#### LE-2

[LE-2](lemmatisatio/extra.md#regles): Autres langues

- `le-02` *ly homo currit*
    - *ly* : `DET`, lemma *ly*, features `Foreign=Yes`
    - *ly scolastique : DET, lemme ly, Foreign=Yes*
- `le-02b` *alleluia cantant*
    - *alleluia* : `INTJ`, lemma *alleluja*
    - *mot hébreu présent dans le Vocabularium : mot latin, lemme alleluja*

#### LE-3

[LE-3](lemmatisatio/extra.md#regles): Abréviations

- `np-05` *M. Tullius dixit*
    - *M.* : lemma *Marcus*, features `Abbr=Yes`
    - *abréviation : forme écrite, lemme et traits du mot complet, Abbr=Yes*
- `le-03b` *C. Iulius dixit*
    - *C.* : lemma *Gaius*, features `Abbr=Yes`
    - *prénom abrégé : lemme du prénom, Abbr=Yes*

#### LE-4

[LE-4](lemmatisatio/extra.md#regles): Abréviations des manuscrits

- `le-04` *dni gratia*
    - *dni* : lemma *dominus*, features `Abbr=Yes`
    - *abréviation des manuscrits : lemme du mot complet, Abbr=Yes*
- `le-04b` *scs Petrus uenit*
    - *scs* : lemma *sanctus*, features `Abbr=Yes`
    - *abréviation de manuscrit : scs ⇒ sanctus*

#### LE-5

[LE-5](lemmatisatio/extra.md#regles): Latin tardif et médiéval : formes nouvelles de mots classiques

- `lg-07` *da michi panem*
    - *michi* : lemma *ego*
    - *graphie médiévale ch / h*
- `le-05` *ipsus uenit nichil dixit*
    - *ipsus* : lemma *ipse*
    - *nichil* : lemma *nihil*
    - *forme tardive d'un mot classique : lemme classique*
- `le-05b` *suprascriptus locus uenditur*
    - *suprascriptus* : `VERB`, lemma *suprascribo*
    - *suprascriptus : le Vocabularium n'a que le verbe suprascribo (test 1)*

#### LE-6

[LE-6](lemmatisatio/extra.md#regles): Mots nouveaux

- `lx-08` *quidditas quaeritur*
    - *quidditas* : lemma *quidditas*, MISC `DuCange=QUIDDITAS`
    - *mot scolastique hors Vocabularium mais attesté par le Du Cange : forme de citation reconstruite, DuCange=, pas de Doute (LE-6, LE-7)*
- `lx-08b` *scabini iudicant*
    - *scabini* : lemma *scabinus*, MISC `Doute=lemme_hors_vocabularium`
    - *nom au pluriel ramené au nominatif singulier reconstruit*

#### LE-7

[LE-7](lemmatisatio/extra.md#regles): Du Cange

- `lx-08` *quidditas quaeritur*
    - *quidditas* : lemma *quidditas*, MISC `DuCange=QUIDDITAS`
    - *mot scolastique hors Vocabularium mais attesté par le Du Cange : forme de citation reconstruite, DuCange=, pas de Doute (LE-6, LE-7)*
- `le-07a` *petiam dedit*
    - *petiam* : lemma *petia*, MISC `DuCange=PETIA`
    - *nom hors Vocabularium attesté par le Du Cange : lemme reconstruit, DuCange=, pas de Doute*
- `le-07b` *causat*
    - *causat* : lemma *causo*, MISC `DuCange=CAUSARE`
    - *verbe : le Du Cange donne l'infinitif (CAUSARE), le lemme reste la première personne causo*
- `le-07c` *scabinus iudicat*
    - *scabinus* : lemma *scabinus*, MISC `Doute=lemme_hors_vocabularium`
    - *mot absent des deux lexiques : Doute=lemme_hors_vocabularium, pas de DuCange*

#### LE-8

[LE-8](lemmatisatio/extra.md#regles): Mot illisible ou lacune

- `ex-08` *Caesar [...]us [--] uenit*
    - *[...]us* : `X`, lemma *_*, MISC `Doute=lacune`
    - *mot mutilé : X en dep du prédicat ; signe de lacune PUNCT punct*
- `le-08b` *Romam [...]it uenit*
    - *[...]it* : `X`, lemma *_*, MISC `Doute=lacune`
    - *mot illisible : lemme _, X, Doute=lacune, dep du prédicat*

### Lemmatisation · Graphie

[Lemmatisation · Graphie](lemmatisatio/graphia.md#regles)

#### LG-1

[LG-1](lemmatisatio/graphia.md#regles): Ordre

- `lg-01` *expectat*
    - *expectat* : lemma *exspecto*
    - *graphie hors Vocabularium ramenée à la vedette par une équivalence (exs- / ex-)*
- `lg-01b` *adtulit munera*
    - *adtulit* : lemma *affero*
    - *graphie hors vedette : équivalence de préfixe ad- / af-*

#### LG-2

[LG-2](lemmatisatio/graphia.md#regles): u/v, i/j

- `aci-02c` *uolo abire*
    - *uolo* : lemma *volo*
    - *uolo sans accusatif : xcomp*
- `aci-03a` *iubet eos castra munire*
    - *iubet* : lemma *jubeo*
    - *iubeo + accusatif + infinitif actif : obj + xcomp*
- `obq-01c` *iniuriarum obliuiscitur*
    - *iniuriarum* : lemma *injuria*
    - *génitif exigé : obl:arg*
- `np-01` *Gaius Iulius Caesar uenit*
    - *Iulius* : lemma *Julius*
    - *nom propre composé : premier mot tête, les suivants flat:name, tous PROPN*
- `lem-01` *iuuenis uenit Pompeium*
    - *iuuenis* : lemma *juvenis*
    - *lemme : vedette sans quantités, v et j consonantiques, minuscule sauf nom propre*
- `lx-08b` *scabini iudicant*
    - *iudicant* : lemma *judico*
    - *nom au pluriel ramené au nominatif singulier reconstruit*
- `lx-03b` *iustus est*
    - *iustus* : lemma *justus*
    - *i consonne initial devant voyelle ⇒ j*

#### LG-3

[LG-3](lemmatisatio/graphia.md#regles): Préfixes

- `ex-05` *Caesar (nec quisquam alius affuit) uicit*
    - *affuit* : lemma *adsum*
    - *parenthèse : parataxis du prédicat hôte ; parenthèses appariées sur la tête de la parenthèse*
- `ord-02` *magnum nobis attulit dolorem*
    - *attulit* : lemma *affero*
    - *hyperbate : le mot dépend de sa tête grammaticale, arbre non projectif*
- `lv-10` *adficit*
    - *adficit* : lemma *afficio*
    - *verbe composé : son propre lemme, préfixe dans la graphie de la vedette*
- `lv-10b` *conlocat*
    - *conlocat* : lemma *colloco*
- `lg-01b` *adtulit munera*
    - *adtulit* : lemma *affero*
    - *graphie hors vedette : équivalence de préfixe ad- / af-*

#### LG-4

[LG-4](lemmatisatio/graphia.md#regles): *exs-* / *ex-*

- `lg-01` *expectat*
    - *expectat* : lemma *exspecto*
    - *graphie hors Vocabularium ramenée à la vedette par une équivalence (exs- / ex-)*
- `lg-04b` *exul errat*
    - *exul* : lemma *exsul*

#### LG-5

[LG-5](lemmatisatio/graphia.md#regles): Voyelles

- `lg-05` *celum intelligo*
    - *celum* : lemma *caelum*
    - *intelligo* : lemma *intellego*
    - *e pour ae, i pour e : vedette du Vocabularium*
- `lg-05b` *pena manet*
    - *pena* : lemma *poena*
    - *oe / e*

#### LG-6

[LG-6](lemmatisatio/graphia.md#regles): Consonnes

- `lg-06` *litera legit nuncius*
    - *litera* : lemma *littera*
    - *nuncius* : lemma *nuntius*
    - *consonne simple / double ; ci / ti*
- `ln-04i` *decies clamauit*
    - *decies* : lemma *deciens*
    - *adverbe multiplicatif : toujours -iens*
- `la-01b` *cotidie uenit*
    - *cotidie* : lemma *cottidie*
    - *adverbe : forme du positif dans la graphie du Vocabularium*
- `lg-06c` *gracia manet*
    - *gracia* : lemma *gratia*
    - *ci / ti devant voyelle*

#### LG-7

[LG-7](lemmatisatio/graphia.md#regles): Graphies médiévales systématiques

- `lg-05` *celum intelligo*
    - *celum* : lemma *caelum*
    - *e pour ae, i pour e : vedette du Vocabularium*
- `lg-07` *da michi panem*
    - *michi* : lemma *ego*
    - *graphie médiévale ch / h*
- `le-05` *ipsus uenit nichil dixit*
    - *nichil* : lemma *nihil*
    - *forme tardive d'un mot classique : lemme classique*

#### LG-8

[LG-8](lemmatisatio/graphia.md#regles): Casse et diacritiques

- `lg-08` *Puer uenít*
    - *Puer* : lemma *puer*
    - *uenít* : lemma *venio*
    - *majuscule d'initiale de phrase et diacritiques ignorés*
- `lg-08b` *Rōmam uēnit*
    - *Rōmam* : lemma *Roma*
    - *uēnit* : lemma *venio*
    - *quantités de l'édition ignorées*

#### LG-9

[LG-9](lemmatisatio/graphia.md#regles): Fautes du texte

- `lg-09` *Caesar uenti*
    - *uenti* : lemma *venio*, features `Typo=Yes`, MISC `CorrectForm=uenit`
    - *faute évidente de l'édition : lemme du mot juste, Typo=Yes, CorrectForm=*
- `lg-09b` *amicuss uenit*
    - *amicuss* : lemma *amicus*, features `Typo=Yes`, MISC `CorrectForm=amicus`
    - *faute évidente : lemme du mot juste, Typo=Yes, CorrectForm=*

#### LG-10

[LG-10](lemmatisatio/graphia.md#regles): Graphies qui sont des mots distincts

- `lg-10` *conditio urbis antiqua est*
    - *conditio* : lemma *conditio*
    - *deux graphies que le Vocabularium distingue restent deux lemmes*
- `lg-10b` *condicio dura est*
    - *condicio* : lemma *condicio*
- `lg-10c` *ora patet*
    - *ora* : lemma *ora*
    - *ora « rivage » ≠ hora*

### Lemmatisation · Homonymes

[Lemmatisation · Homonymes](lemmatisatio/homonyma.md#regles)

#### LH-1

[LH-1](lemmatisatio/homonyma.md#regles): Même lemme, identifiant distinct

- `lg-10c` *ora patet*
    - *ora* : lemma *ora*
    - *ora « rivage » ≠ hora*
- `lh-01` *cum amico uenit*
    - *cum* : lemma *cum*
    - *homonymes : LEMMA sans numéro, cum préposition et cum conjonction ont le même lemme*
- `lh-01b` *cum uenisset, discessit*
    - *cum* : lemma *cum*

#### LH-2

[LH-2](lemmatisatio/homonyma.md#regles): Catégorie

- `lh-02` *labitur*
    - *labitur* : `VERB`, lemma *labor*
    - *labor verbe / labor nom : la catégorie départage*
- `lh-02b` *labor uincit*
    - *labor* : `NOUN`, lemma *labor*

#### LH-3

[LH-3](lemmatisatio/homonyma.md#regles): Flexion

- `lh-03` *ossa iacent*
    - *ossa* : lemma *os*
    - *la flexion départage : ossa ⇒ os, ossis ; ore ⇒ os, oris*
- `lh-03b` *ore loquitur*
    - *ore* : lemma *os*

#### LH-4

[LH-4](lemmatisatio/homonyma.md#regles): Sens

- `lh-04` *puer malum edit*
    - *malum* : `NOUN`, lemma *malum*
    - *le sens départage malum « pomme » et malum « mal » ; même LEMMA*
- `lh-04b` *malum fugit*
    - *malum* : `NOUN`, lemma *malum*
    - *malum « mal » : même LEMMA que « pomme », le sens choisit l'entrée*

#### LH-5

[LH-5](lemmatisatio/homonyma.md#regles): Gloses

- `lh-05a` *ora maritima nauigat*
    - *ora* : lemma *ora*, MISC `Lemme=L049274`
    - *ora « côte » : glose de ora 1*
- `lh-05b` *oram soluit*
    - *oram* : lemma *ora*, MISC `Lemme=L049275`
    - *oram soluere « larguer l'amarre » : glose de ora 2*

#### LH-6

[LH-6](lemmatisatio/homonyma.md#regles): Indécidable

- `lh-06` *legat*
    - *legat* : lemma *lego*, MISC `Doute=homonyme`
    - *fragment indécidable : homonyme de plus bas numéro, Doute=homonyme*
- `amb-05` *populum*
    - *populum* : lemma *populus*, MISC `Lemme=L055271|Doute=homonyme`
    - *fragment : sens indécidable, pas d'alternative ; plus bas numéro et Doute=homonyme*

### Lemmatisation · Prépositions, conjonctions, particules, interjections

[Lemmatisation · Prépositions, conjonctions, particules, interjections](lemmatisatio/inuariabilia.md#regles)

#### LI-1

[LI-1](lemmatisatio/inuariabilia.md#regles): Forme de citation

- `li-01` *apud Caesarem cenat*
    - *apud* : lemma *apud*
    - *mot invariable : sa forme pour lemme*
- `li-01b` *erga patrem pius*
    - *erga* : lemma *erga*
    - *préposition invariable : sa forme*

#### LI-2

[LI-2](lemmatisatio/inuariabilia.md#regles): Doublets

- `li-02` *abs te uenit ac abiit*
    - *abs* : lemma *ab*
    - *ac* : lemma *atque*
    - *doublets : un seul lemme*
- `li-02b` *nil dixit nec uenit*
    - *nil* : lemma *nihil*
    - *nec* : lemma *neque*
- `li-02c` *uti ante dixi*
    - *uti* : lemma *ut*

#### LI-3

[LI-3](lemmatisatio/inuariabilia.md#regles): Homonymes invariables

- `lh-01` *cum amico uenit*
    - *cum* : `ADP`, lemma *cum*
    - *homonymes : LEMMA sans numéro, cum préposition et cum conjonction ont le même lemme*
- `lh-01b` *cum uenisset, discessit*
    - *cum* : `SCONJ`, lemma *cum*
- `li-03` *nae stultus es*
    - *nae* : lemma *ne*
    - *nae « certes » ⇒ ne ; PART comme equidem (I, § 6.2)*

#### LI-4

[LI-4](lemmatisatio/inuariabilia.md#regles): Coordonnants et connecteurs composés

- `par-02c` *itaque abiit*
    - *itaque* : lemma *itaque*
    - *itaque : PART discourse, un seul mot, lemme itaque*
- `foc-02` *ego quoque uenio*
    - *quoque* : lemma *quoque*
    - *quoque PART, suit sa portée*

#### LI-5

[LI-5](lemmatisatio/inuariabilia.md#regles): Prépositions

- `li-01` *apud Caesarem cenat*
    - *apud* : lemma *apud*
    - *mot invariable : sa forme pour lemme*
- `li-05` *aduersum hostes pugnat*
    - *aduersum* : lemma *adversus*
    - *adversum ⇒ adversus*

#### LI-6

[LI-6](lemmatisatio/inuariabilia.md#regles): Interjections

- `voc-01c` *o Romani*
    - *o* : `INTJ`, lemma *o*
    - *apostrophe seule : racine ; o INTJ discourse de l'apostrophe, jamais PART (VOC-3, LI-6)*
- `voc-03` *heu quid agam?*
    - *heu* : lemma *heu*
    - *interjection : INTJ discourse du prédicat (VOC-3)*
- `voc-05` *uae uictis*
    - *uae* : lemma *vae*
    - *uae + datif : l'interjection racine, le datif obl*
- `le-02b` *alleluia cantant*
    - *alleluia* : lemma *alleluja*
    - *mot hébreu présent dans le Vocabularium : mot latin, lemme alleluja*

### Lemmatisation · Nombres

[Lemmatisation · Nombres](lemmatisatio/numeralia.md#regles)

#### LN-1

[LN-1](lemmatisatio/numeralia.md#regles): Cardinaux

- `num-01a` *tres milites uenerunt*
    - *tres* : lemma *tres*
    - *cardinal avec un nom : NUM nummod*
- `num-02a` *duo milia passuum abest*
    - *milia* : lemma *mille*
    - *milia : NUM tête, le multiplicateur nummod, la chose comptée nmod*

#### LN-2

[LN-2](lemmatisatio/numeralia.md#regles): Ordinaux

- `num-04a` *primus dies uenit*
    - *primus* : lemma *primus*
    - *ordinal : ADJ NumType=Ord, amod*
- `ln-02b` *secundo die uenit*
    - *secundo* : lemma *secundus*
    - *ordinal : son propre lemme au masculin*

#### LN-3

[LN-3](lemmatisatio/numeralia.md#regles): Distributifs

- `num-06a` *singulos agros dedit*
    - *singulos* : lemma *singuli*
    - *distributif : ADJ NumType=Dist, amod*
- `lj-02b` *singulos denarios dedit paucis*
    - *singulos* : lemma *singuli*
    - *distributif publié au pluriel ; paucus au singulier, quantifiant DET (DET-1, LX-7)*

#### LN-4

[LN-4](lemmatisatio/numeralia.md#regles): Adverbes multiplicatifs

- `num-06b` *bis uenit*
    - *bis* : lemma *bis*
    - *adverbe multiplicatif : ADV NumType=Mult, advmod*
- `ln-04i` *decies clamauit*
    - *decies* : lemma *deciens*, features `NumType=Mult`, MISC `Lemme=L020194`
    - *adverbe multiplicatif : toujours -iens*
- `ln-04b` *ter uenit*
    - *ter* : `ADV`, lemma *ter*, features `NumType=Mult`
    - *adverbe multiplicatif : lemme = forme, ADV, NumType=Mult*

#### LN-5

[LN-5](lemmatisatio/numeralia.md#regles): Chiffres

- `num-05a` *legio X uenit*
    - *X* : lemma *X*, features `NumForm=Roman|NumType=Ord`, MISC `NumValue=10`
    - *chiffre romain ordinal : ADJ amod, NumType=Ord, NumForm=Roman, valeur en MISC*
- `ln-05b` *XII milites uenerunt*
    - *XII* : `NUM`, lemma *XII*, features `NumForm=Roman`, MISC `NumValue=12`
    - *chiffres romains : forme pour lemme, NumForm=Roman, NumValue=*

#### LN-6

[LN-6](lemmatisatio/numeralia.md#regles): Composés

- `num-03a` *uiginti tres naues uenerunt*
    - *uiginti* : lemma *viginti*
    - *nombre composé sans conjonction : premier mot tête, les suivants flat*
- `ln-06b` *duodeuiginti naues uidit*
    - *duodeuiginti* : lemma *duodeviginti*
    - *nombre composé en un mot : vedette du Vocabularium*
- `ln-06c` *uiginti quinque anni transierunt*
    - *uiginti* : lemma *viginti*
    - *quinque* : lemma *quinque*
    - *nombre composé en deux mots : chaque mot son lemme*

#### LN-7

[LN-7](lemmatisatio/numeralia.md#regles): Fractions et nombres nominaux

- `ln-07` *dimidium dedit trientem*
    - *dimidium* : `NOUN`, lemma *dimidium*
    - *trientem* : `NOUN`, lemma *triens*
    - *fractions : noms, lemme du Vocabularium*
- `ln-07b` *quadrantem soluit*
    - *quadrantem* : `NOUN`, lemma *quadrans*
    - *fraction : nom, lemme du Vocabularium*

### Lemmatisation · Principes et procédure

[Lemmatisation · Principes et procédure](lemmatisatio/principia.md#regles)

#### LX-1

[LX-1](lemmatisatio/principia.md#regles): Référence

- `lx-01a` *intelligit*
    - *intelligit* : lemma *intellego*, MISC `Lemme=L036992`
    - *le lemme est la colonne lemme du Vocabularium, Lemme= son identifiant*
- `lx-01b` *negligit rem*
    - *negligit* : lemma *neglego*, MISC `Lemme=L046308`
    - *référence : lemme et identifiant du Vocabularium, quelle que soit la graphie du texte*

#### LX-2

[LX-2](lemmatisatio/principia.md#regles): Priorité

- `lx-02a` *maxime gaudeo*
    - *maxime* : lemma *magis*, MISC `Lemme=L041894`
    - *une liste fermée l'emporte sur le Vocabularium : maxime a une entrée (degré de magnus), mais le lemme est magis*
- `lx-02b` *minime placet*
    - *minime* : lemma *parum*, MISC `Lemme=L050996`
    - *liste fermée avant le Vocabularium : minime ⇒ parum*

#### LX-3

[LX-3](lemmatisatio/principia.md#regles): Graphie du lemme

- `lem-01` *iuuenis uenit Pompeium*
    - *iuuenis* : lemma *juvenis*
    - *Pompeium* : lemma *Pompejus*
    - *lemme : vedette sans quantités, v et j consonantiques, minuscule sauf nom propre*
- `lem-01c` *iam uenit*
    - *iam* : lemma *jam*
    - *adverbe : vedette avec j consonantique*
- `lx-03b` *iustus est*
    - *iustus* : lemma *justus*
    - *i consonne initial devant voyelle ⇒ j*

#### LX-4

[LX-4](lemmatisatio/principia.md#regles): Recherche

- `lx-04a` *coepit loqui*
    - *coepit* : lemma *coepio*, MISC `Lemme=L014973`
    - *renvoi de type forme : coepi ⇒ coepio*
- `lx-04b` *quotidie orat*
    - *quotidie* : lemma *cottidie*, MISC `Lemme=L018478`
    - *renvoi de type graphie : cotidie ⇒ cottidie*

#### LX-5

[LX-5](lemmatisatio/principia.md#regles): Choix entre candidats

- `lx-05a` *hic manet*
    - *hic* : `ADV`, lemma *hic*, MISC `Lemme=L032209`
    - *hic ADV : l'entrée dont la nature convient à la catégorie (hīc 2 adverbe)*
- `lx-05b` *hic uir manet*
    - *hic* : `DET`, lemma *hic*, MISC `Lemme=L032208`
    - *hic DET : hīc 1*

#### LX-6

[LX-6](lemmatisatio/principia.md#regles): Un mot, une entrée

- `lx-06` *tulit*
    - *tulit* : lemma *fero*
    - *un paradigme, un lemme : formes supplétives, archaïques, syncopées*
- `lx-06c` *amasti*
    - *amasti* : lemma *amo*
- `lx-06b` *utinam saluos siet*
    - *siet* : lemma *sum*
    - *forme archaïque de sum*

#### LX-7

[LX-7](lemmatisatio/principia.md#regles): Lemme et catégorie

- `or-01c` *ueni, ait*
    - *ait* : `VERB`, lemma *aio*
    - *verbe de parole après le discours*
- `lx-07b` *nemo uenit*
    - *nemo* : `PRON`, lemma *nemo*
    - *nemo : lemme du Vocabularium (noté nom), UPOS PRON imposée par la fiche*
- `lx-07c` *aiunt*
    - *aiunt* : `VERB`, lemma *aio*
    - *aio : noté participe-adjectif, VERB*

#### LX-8

[LX-8](lemmatisatio/principia.md#regles): Mots hors lexique

- `lx-08b` *scabini iudicant*
    - *scabini* : lemma *scabinus*, MISC `Doute=lemme_hors_vocabularium`
    - *nom au pluriel ramené au nominatif singulier reconstruit*
- `le-07c` *scabinus iudicat*
    - *scabinus* : lemma *scabinus*, MISC `Doute=lemme_hors_vocabularium`
    - *mot absent des deux lexiques : Doute=lemme_hors_vocabularium, pas de DuCange*

#### LX-9

[LX-9](lemmatisatio/principia.md#regles): Unicité

- `lx-09a` *intellegit rem*
    - *intellegit* : lemma *intellego*, MISC `Lemme=L036992`
    - *unicité : même mot, même emploi, même lemme et même Lemme=, quelle que soit la graphie*
- `lx-09b` *intelligit causam*
    - *intelligit* : lemma *intellego*, MISC `Lemme=L036992`

### Lemmatisation · Pronoms et déterminants

[Lemmatisation · Pronoms et déterminants](lemmatisatio/pronomina.md#regles)

#### LP-1

[LP-1](lemmatisatio/pronomina.md#regles): Forme de citation

- `lp-01` *neminem uidi*
    - *neminem* : lemma *nemo*
    - *pronom fléchi : masculin nominatif singulier*
- `lp-01c` *quorum pater uenit*
    - *quorum* : lemma *qui*
    - *relatif au génitif pluriel : qui*

#### LP-2

[LP-2](lemmatisatio/pronomina.md#regles): Pronoms personnels et réfléchi

- `imp-07c` *sibi placet*
    - *sibi* : lemma *sui*
    - *sibi datif exigé : obl:arg*
- `fix-03d` *sicut et nos ita faciunt*
    - *nos* : lemma *nos*
    - *sicut et : et « aussi » ADV advmod:emph du mot qui suit*

#### LP-3

[LP-3](lemmatisatio/pronomina.md#regles): Possessifs

- `pos-04` *suos laudat*
    - *suos* : lemma *suus*
    - *possessif employé seul : garde suus et DET, relation de sa fonction*
- `lp-03b` *memor nostri est*
    - *nostri* : `PRON`, lemma *nos*
    - *nostri génitif du pronom « de nous » : nos*
- `lp-03c` *nostri uenerunt*
    - *nostri* : `DET`, lemma *noster*
    - *nostri nominatif pluriel de l'adjectif : noster*

#### LP-4

[LP-4](lemmatisatio/pronomina.md#regles): Démonstratifs, anaphoriques, identité

- `le-05` *ipsus uenit nichil dixit*
    - *ipsus* : lemma *ipse*
    - *forme tardive d'un mot classique : lemme classique*
- `lp-04` *huiusce rei*
    - *huiusce* : lemma *hic*
    - *particule -ce : lemme du démonstratif ; tot indéclinable*
- `lp-04b` *tot homines*
    - *tot* : lemma *tot*
- `lp-04c` *istuc uerbum audio*
    - *istuc* : lemma *iste*
    - *istuc : forme d'iste, non un autre lemme (I, § 3.4)*

#### LP-5

[LP-5](lemmatisatio/pronomina.md#regles): Interrogatif, indéfinis en *qu-*, relatif : un mot, un lemme

- `det-01h` *cuique homini aliqua uirtus est*
    - *aliqua* : lemma *aliquis*
    - *quisque et aliquis épithètes : DET ; aliqua sous le lemme aliquis ; datif de possession prédicat*
- `det-02c` *aliquis uenit*
    - *aliquis* : `PRON`, lemma *aliquis*
    - *aliquis employé seul : PRON*
- `det-03b` *quis homo uenit?*
    - *quis* : lemma *quis*
    - *quis accordé à un nom : même analyse que qui uir (DET, lemme quis)*
- `det-03c` *qui uir uenit?*
    - *qui* : lemma *quis*
    - *qui interrogatif accordé à un nom : DET, lemme quis*
- `det-03d` *qui uocat?*
    - *qui* : lemma *quis*
    - *qui interrogatif employé seul (Ergasilum qui uocat?, Pl. Capt. 833) : PRON, lemme quis*
- `det-03k` *quoquo modo fecit*
    - *quoquo* : lemma *quisquis*
    - *quisquis épithète : DET (II, § 18.33)*
- `lp-06e` *quoi dedisti*
    - *quoi* : `PRON`, lemma *quis*
    - *quoi interrogatif (= cui) : lemme quis*

#### LP-6

[LP-6](lemmatisatio/pronomina.md#regles): Formes archaïques et tardives

- `det-02` *ego nemini quicquam credo*
    - *quicquam* : lemma *quisquam*
    - *pronoms : PRON*
- `lp-06b` *quicquid dicit nec quicquam facit*
    - *quicquid* : lemma *quisquis*
    - *quicquam* : lemma *quisquam*
    - *quicquid ⇒ quisquis ; quicquam ⇒ quisquam*
- `lp-06e` *quoi dedisti*
    - *quoi* : lemma *quis*
    - *quoi interrogatif (= cui) : lemme quis*

#### LP-7

[LP-7](lemmatisatio/pronomina.md#regles): Quantifieurs

- `sub-03c` *ceteri fugerunt*
    - *ceteri* : lemma *ceterus*
    - *ceteri : lemme ceterus*
- `lp-07h` *huiusmodi rem timeo*
    - *huiusmodi* : `DET`, lemma *hujusmodi*
    - *composé de modus en un mot : DET, comme talis*
- `lp-07b` *ceteri abierunt ambo manserunt*
    - *ceteri* : lemma *ceterus*
    - *ambo* : lemma *ambo*
    - *ceteri ⇒ ceterus ; ambo ⇒ ambo (numéral au Vocabularium), mais DET par DET-1*

#### LP-8

[LP-8](lemmatisatio/pronomina.md#regles): Négatifs

- `det-02` *ego nemini quicquam credo*
    - *nemini* : lemma *nemo*
    - *pronoms : PRON*
- `fix-01b` *nihilo minus uenit*
    - *nihilo* : lemma *nihilum*
    - *nihilo minus en deux mots : fixed*

### Lemmatisation · Noms propres

[Lemmatisation · Noms propres](lemmatisatio/propria.md#regles)

#### LR-1

[LR-1](lemmatisatio/propria.md#regles): Graphie

- `np-01` *Gaius Iulius Caesar uenit*
    - *Caesar* : lemma *Caesar*
    - *nom propre composé : premier mot tête, les suivants flat:name, tous PROPN*
- `lem-01` *iuuenis uenit Pompeium*
    - *Pompeium* : lemma *Pompejus*
    - *lemme : vedette sans quantités, v et j consonantiques, minuscule sauf nom propre*

#### LR-2

[LR-2](lemmatisatio/propria.md#regles): Forme de citation

- `ag-04a` *Ioue natus*
    - *Ioue* : lemma *Juppiter*
    - *origine après natus : obl*
- `lem-03b` *Didonem amauit Iulia*
    - *Didonem* : lemma *Dido*
    - *Iulia* : lemma *Julia*
    - *nom propre grec : nominatif de sa propre déclinaison ; nom de femme : son propre lemme*

#### LR-3

[LR-3](lemmatisatio/propria.md#regles): Peuples, habitants, adjectifs de nom propre

- `lem-03a` *Germani pugnant*
    - *Germani* : lemma *Germanus*
    - *peuple : lemme au singulier*
- `lr-03b` *Gallicum bellum gessit*
    - *Gallicum* : `ADJ`, lemma *Gallicus*
    - *adjectif de nom propre : majuscule, son lemme, ADJ*
- `lr-03c` *Romani uicerunt*
    - *Romani* : `PROPN`, lemma *Romanus*
    - *Romani employé comme nom : entrée PROPN Romanus du Vocabularium*

#### LR-4

[LR-4](lemmatisatio/propria.md#regles): Noms composés de plusieurs mots

- `np-01` *Gaius Iulius Caesar uenit*
    - *Gaius* : lemma *Gaius*
    - *Iulius* : lemma *Julius*
    - *nom propre composé : premier mot tête, les suivants flat:name, tous PROPN*
- `le-03b` *C. Iulius dixit*
    - *Iulius* : lemma *Julius*
    - *prénom abrégé : lemme du prénom, Abbr=Yes*
- `lr-04b` *Marcus Tullius Cicero dixit*
    - *Marcus* : lemma *Marcus*
    - *Tullius* : lemma *Tullius*
    - *Cicero* : lemma *Cicero*
    - *nom à trois éléments : chaque mot son lemme*

#### LR-5

[LR-5](lemmatisatio/propria.md#regles): Noms bibliques et hébreux

- `lr-05` *Iesus intrauit Hierusalem*
    - *Iesus* : lemma *Iesus*
    - *Hierusalem* : lemma *Hierusalem*
    - *noms bibliques : vedette du Vocabularium ; indéclinable garde sa forme*
- `lr-05b` *rex Israel*
    - *Israel* : lemma *Israel*
    - *nom hébreu indéclinable : sa forme pour lemme*

#### LR-6

[LR-6](lemmatisatio/propria.md#regles): Noms absents du Vocabularium

- `lr-06` *Hludowicus regnat*
    - *Hludowicus* : lemma *Hludowicus*, MISC `Doute=lemme_hors_vocabularium`
    - *nom médiéval absent du Vocabularium : forme de citation reconstruite, Doute*
- `lr-06b` *Adalpertus dedit*
    - *Adalpertus* : lemma *Adalpertus*, MISC `Doute=lemme_hors_vocabularium`
    - *nom germanique absent du Vocabularium : forme de citation reconstruite, Doute*

#### LR-7

[LR-7](lemmatisatio/propria.md#regles): Nom propre ou nom commun

- `lr-07` *Fortuna fauet fortibus*
    - *Fortuna* : `PROPN`, lemma *Fortuna*
    - *divinité personnifiée qui agit : PROPN majuscule ; nom commun : minuscule*
- `lr-07b` *mala fortuna nocet*
    - *fortuna* : `NOUN`, lemma *fortuna*

### Lemmatisation · Segmentation

[Lemmatisation · Segmentation](lemmatisatio/segmentatio.md#regles)

#### SEG-1

[SEG-1](lemmatisatio/segmentatio.md#regles): Enclitiques

- `int-02` *uidesne?*
    - *ne* : lemma *ne*, split in *uidesne*
    - *-ne enclitique : token séparé, PART discourse du prédicat*
- `par-02c` *itaque abiit*
    - *itaque* : not split
    - *itaque : PART discourse, un seul mot, lemme itaque*
- `foc-02` *ego quoque uenio*
    - *quoque* : not split
    - *quoque PART, suit sa portée*

#### SEG-2

[SEG-2](lemmatisatio/segmentatio.md#regles): Préposition postposée

- `int-01d` *quare fugis?*
    - *quare* : lemma *quare*, not split
    - *quare : adverbe simple, non découpé*
- `pre-02b` *mecum uenit*
    - *me* : lemma *ego*, split in *mecum*
    - *cum* : lemma *cum*, split in *mecum*
    - *mecum : mot multi-tokens, le pronom porte la relation, cum case (Post)*
- `pre-06b` *postea uenit*
    - *postea* : not split
    - *adverbe écrit en un mot : pas de découpage*
- `seg-02b` *quocum uenis*
    - *quo* : lemma *quis*
    - *cum* : head *quo*, `case`
    - *quocum interrogatif : quis + cum*

#### SEG-3

[SEG-3](lemmatisatio/segmentatio.md#regles): Prodélision et aphérèse

- `seg-03` *certumst*
    - *certum* : split in *certumst*
    - *st* : lemma *sum*, split in *certumst*
    - *prodélision : deux mots, le second lemme sum*
- `seg-03b` *necessest*
    - *necesse* : split in *necessest*
    - *st* : lemma *sum*, split in *necessest*
    - *prodélision necessest : necesse + st (sum)*

#### SEG-4

[SEG-4](lemmatisatio/segmentatio.md#regles): Crase et formes contractées

- `par-05b` *Romam, scilicet urbem petiit*
    - *scilicet* : lemma *scilicet*, not split
    - *scilicet : ADV advmod de la reformulation*
- `mod-02` *dic, sodes*
    - *sodes* : lemma *sodes*, not split
    - *sodes formule de politesse : ADV discourse (MOD-2, VOC-6)*

#### SEG-5

[SEG-5](lemmatisatio/segmentatio.md#regles): Composés soudés par l'édition

- `seg-05` *egoipse ueni*
    - *egoipse* : lemma *ego*, split in *egoipse*
    - *ipse* : lemma *ipse*, split in *egoipse*
    - *soudure de l'édition hors Vocabularium : découpée, chaque partie son lemme*
- `seg-05b` *quamquam pluit, uenit*
    - *quamquam* : lemma *quamquam*, not split
    - *composé du Vocabularium : reste un mot*

#### SEG-6

[SEG-6](lemmatisatio/segmentatio.md#regles): Mots séparés par l'édition et tmèse

- `ord-04` *inter enim iecta est*
    - *inter* : lemma *inter*
    - *tmèse : le préverbe isolé ADV advmod, lemmatisé sous sa forme ; le verbe garde le lemme de sa forme*
- `ord-04b` *per mihi gratum est*
    - *per* : lemma *per*
    - *per intensif séparé : ADV advmod de l'adjectif*
- `ord-05` *quae me cumque uocant*
    - *cumque* : lemma *cumque*
    - *-cumque séparé : PART fixed du pronom, seule exception à la contiguïté*

#### SEG-7

[SEG-7](lemmatisatio/segmentatio.md#regles): *res publica*, *jus jurandum*

- `fix-03a` *res publica floret*
    - *publica* : lemma *publicus*
    - *res publica : analyse ordinaire, publica amod, deux lemmes*
- `seg-07b` *respublica floret*
    - *respublica* : lemma *respublica*, not split
    - *respublica en un mot : un mot, lemme respublica*
- `seg-07c` *ius iurandum seruauit*
    - *ius* : lemma *jus*, not split
    - *iurandum* : lemma *juro*, not split
    - *ius iurandum en deux mots : jus + juro*
- `ger-06c` *res publica mihi traditur sustinenda*
    - *publica* : lemma *publicus*, not split
    - *au passif, l'adjectif verbal prédicatif s'accorde avec le sujet (Cic. Mur. 3 ; II, § 21.9)*

#### SEG-8

[SEG-8](lemmatisatio/segmentatio.md#regles): Mots collés par erreur

- `seg-08` *iamueterem amicum uidi*
    - *iam* : lemma *jam*, MISC `SpaceAfter=No|CorrectSpaceAfter=Yes`, not split
    - *ueterem* : lemma *vetus*, not split
    - *mots collés par l'édition : deux tokens sans ligne de plage, SpaceAfter=No|CorrectSpaceAfter=Yes sur le premier ; # text garde iamueterem*
- `seg-08b` *Petrus etfilii uenerunt*
    - *et* : lemma *et*, MISC `SpaceAfter=No|CorrectSpaceAfter=Yes`, not split
    - *filii* : lemma *filius*, not split
    - *et collé au mot suivant : deux tokens, SpaceAfter=No sur et*

### Lemmatisation · Lemmes traités dans l'article d'un autre

[Lemmatisation · Lemmes traités dans l'article d'un autre](lemmatisatio/subordinata.md#4-regles)

#### LD-1

[LD-1](lemmatisatio/subordinata.md#4-regles): La place dans le dictionnaire ne compte pas

- `ld-01` *docte scribit*
    - *docte* : lemma *docte*
    - *adverbe défini dans l'article d'un verbe : son propre lemme*
- `ld-01b` *absolute loquitur*
    - *absolute* : lemma *absolute*
    - *adverbe défini dans l'article du participe : son propre lemme*

#### LD-2

[LD-2](lemmatisatio/subordinata.md#4-regles): Critère : un autre mot, ou une forme du même mot

- `ld-02` *maior est*
    - *maior* : lemma *magnus*
    - *degré : case du paradigme, pas un lemme*
- `ld-02b` *optimus est*
    - *optimus* : lemma *bonus*
    - *superlatif supplétif : lemme du positif*

#### LD-3

[LD-3](lemmatisatio/subordinata.md#4-regles): Adverbes dérivés

- `ld-01` *docte scribit*
    - *docte* : lemma *docte*
    - *adverbe défini dans l'article d'un verbe : son propre lemme*
- `ld-03` *certe punit seuerissime*
    - *certe* : lemma *certe*
    - *seuerissime* : lemma *severe*
    - *adverbe dérivé et ses degrés : lemme de l'adverbe au positif*

#### LD-4

[LD-4](lemmatisatio/subordinata.md#4-regles): Participes-adjectifs

- `ld-04` *aperta porta placet*
    - *aperta* : `ADJ`, lemma *apertus*
    - *participe-adjectif ADJ par défaut dans la liste (test 6) : son lemme*
- `ld-04b` *porta a seruo aperta est*
    - *aperta* : `VERB`, lemma *aperio*
    - *même mot avec un agent (test 3) : lemme du verbe*
- `ld-04m` *porta aperta est*
    - *aperta* : `ADJ`, lemma *apertus*
    - *sum ne décide pas : le participe ADJ par défaut est attribut (test 6)*
- `ld-04n` *urbs capta erat*
    - *capta* : `VERB`, lemma *capio*
    - *participe VERB par défaut avec sum : parfait passif (test 6)*
- `ld-04e` *homo deis inuisus est*
    - *inuisus* : `ADJ`, lemma *invisus*
    - *un datif ne fait pas un verbe (test 3) : ADJ par défaut*
- `ld-04f` *amans patriae est*
    - *amans* : `ADJ`, lemma *amans*
    - *participe présent et génitif que le verbe n'admet pas (test 5) : ADJ*
- `ld-04g` *bene meritus est*
    - *meritus* : `VERB`, lemma *mereor*
    - *déponent avec sum : toujours le parfait (test 2)*
- `lj-05b` *homo doctissimus*
    - *doctissimus* : `ADJ`, lemma *doctus*
    - *participe au superlatif : ADJ sous son propre lemme*
- `ld-04c` *praedicta causa ualet*
    - *praedicta* : `VERB`, lemma *praedico*
    - *praedictus « susdit » : hors de la liste, VERB, lemme praedico, acl*
- `ld-04d` *signa ostenduntur rerum futurarum*
    - *futurarum* : `AUX`, lemma *sum*
    - *res futurae : participe futur de sum en emploi attributif (Cic. nat. deor. 2.12 ; I, § 7.80, 11.43)*

#### LD-5

[LD-5](lemmatisatio/subordinata.md#4-regles): Noms tirés d'un adjectif ou d'un participe

- `ld-05` *summum bonum est*
    - *bonum* : `NOUN`, lemma *bonum*
    - *sous-lemme nom : NOUN sous ce lemme ; emploi occasionnel : lemme de l'adjectif*
- `ld-05b` *boni laudantur*
    - *boni* : `ADJ`, lemma *bonus*

#### LD-6

[LD-6](lemmatisatio/subordinata.md#4-regles): Dérivés de noms propres

- `ld-06` *populus Romanus uincit*
    - *Romanus* : `ADJ`, lemma *Romanus*
    - *adjectif tiré d'un nom propre : son lemme, distinct du nom de lieu*
- `lr-03b` *Gallicum bellum gessit*
    - *Gallicum* : `ADJ`, lemma *Gallicus*
    - *adjectif de nom propre : majuscule, son lemme, ADJ*
- `ld-06d` *Abellani ueniunt*
    - *Abellani* : `PROPN`, lemma *Abellanus*
    - *habitants absents de la liste des peuples : singulier régulier (-i ⇒ -us)*

#### LD-7

[LD-7](lemmatisatio/subordinata.md#4-regles): Doublons

- `ld-07` *doctus est*
    - *doctus* : `ADJ`, lemma *doctus*
    - *doublon sous-lemme / article : le lemme du Vocabularium*
- `ld-07b` *incitatior equus currit*
    - *incitatior* : `ADJ`, lemma *incitatus*
    - *doublon sous-lemme / article : un seul lemme ; ADJ au comparatif (LD-4, test 1)*

#### LD-8

[LD-8](lemmatisatio/subordinata.md#4-regles): Correspondance avec LiLa

- `ld-01` *docte scribit*
    - *docte* : lemma *docte*
    - *adverbe défini dans l'article d'un verbe : son propre lemme*
- `ld-04` *aperta porta placet*
    - *aperta* : lemma *apertus*
    - *participe-adjectif ADJ par défaut dans la liste (test 6) : son lemme*
- `ld-04b` *porta a seruo aperta est*
    - *aperta* : lemma *aperio*
    - *même mot avec un agent (test 3) : lemme du verbe*

#### LD-9

[LD-9](lemmatisatio/subordinata.md#4-regles): Défauts du Vocabularium

- `la-03n` *noctu uenit*
    - *noctu* : lemma *noctu*
    - *noctu adverbe, nocte nom*
- `ld-09` *occulte agit*
    - *occulte* : lemma *occulte*, MISC `Doute=lemme_hors_vocabularium`
    - *adverbe fondu dans un nom : lemme construit, Doute ; degrés idem*
- `ld-09b` *multum potest multum*
    - *multum* : lemma *multum*
    - *multum* : lemma *multus*
    - *adverbe publié au superlatif : positif multum ; nom multum ⇒ multus*

### Lemmatisation · Noms communs

[Lemmatisation · Noms communs](lemmatisatio/substantiua.md#regles)

#### LS-1

[LS-1](lemmatisatio/substantiua.md#regles): Forme de citation

- `ut-02b` *tanta uis fuit ut muri omnes caderent*
    - *uis* : lemma *vis*
    - *consécutive annoncée par un corrélatif : advcl du prédicat principal*
- `lem-07` *rosae florebant*
    - *rosae* : lemma *rosa*
    - *traits : inventaire et valeurs de LEM-7 ; temps et aspect selon LEM-8*

#### LS-2

[LS-2](lemmatisatio/substantiua.md#regles): Genre

- `ls-02` *baculus fractus est*
    - *baculus* : lemma *baculum*
    - *nom à deux genres : lemme publié par le Vocabularium, quel que soit le genre de la forme*
- `ls-02b` *crocus floret*
    - *crocus* : lemma *crocum*
    - *forme masculine d'un nom à deux genres : lemme publié crocum*

#### LS-3

[LS-3](lemmatisatio/substantiua.md#regles): Pluralia tantum

- `abs-01a` *urbe capta, Caesar ad castra rediit*
    - *castra* : lemma *castra*
    - *participe passif : nom nsubj:pass, participe advcl:abs du prédicat principal*
- `ger-02c` *decemuiri legibus scribundis*
    - *decemuiri* : lemma *decemviri*
    - *datif : l'adjectif verbal est tête*
- `co-02b` *arma uirumque cano*
    - *arma* : lemma *arma*
    - *uirumque : -que sur l'hôte même du conjoint*
- `sub-03d` *pauci restiterunt*
    - *pauci* : lemma *paucus*
    - *pauci « le petit nombre » : DET sous paucus, malgré l'entrée de nom du Vocabularium*
- `voc-02b` *mea Ipsitilla, meae deliciae, ueni*
    - *deliciae* : lemma *deliciae*
    - *seconde apostrophe à la même personne : appos de la première*
- `np-06a` *Kalendis Ianuariis uenit*
    - *Kalendis* : lemma *Kalendae*
    - *date : le nom du jour obl:tmod, le mois amod*
- `ls-03s` *superos oro*
    - *superos* : lemma *superi*, MISC `Lemme=L068561`
    - *superi : nom commun, sans majuscule, malgré le Vocabularium*

#### LS-4

[LS-4](lemmatisatio/substantiua.md#regles): Peuples et habitants

- `ag-04c` *a Sarmatis separatur*
    - *Sarmatis* : lemma *Sarmata*
    - *séparation en a/ab sous un passif : lieu propre, obl:lmod*
- `nom-02c` *fortissimi omnium sunt Belgae*
    - *Belgae* : lemma *Belga*
    - *génitif partitif après un superlatif : obl de l'adjectif*
- `lem-03a` *Germani pugnant*
    - *Germani* : lemma *Germanus*
    - *peuple : lemme au singulier*
- `ls-04c` *Athenienses uicerunt*
    - *Athenienses* : lemma *Atheniensis*, MISC `Lemme=L007233`
    - *peuple publié au pluriel : singulier que le Vocabularium a comme adjectif de même sens ; Lemme= reste celui du peuple*
- `ld-06d` *Abellani ueniunt*
    - *Abellani* : lemma *Abellanus*
    - *habitants absents de la liste des peuples : singulier régulier (-i ⇒ -us)*

#### LS-5

[LS-5](lemmatisatio/substantiua.md#regles): Noms en *-ius*, *-ium*

- `voc-01a` *Marce, ueni*
    - *Marce* : lemma *Marcus*
    - *apostrophe : vocative du prédicat ; les virgules se rattachent à l'apostrophe*
- `ls-05b` *fili, audi consili*
    - *fili* : lemma *filius*
    - *consili* : lemma *consilium*
    - *génitif et vocatif en -i : lemme en -ius / -ium*

#### LS-6

[LS-6](lemmatisatio/substantiua.md#regles): Noms issus d'adjectifs ou de participes

- `sub-01a` *malum uitat*
    - *malum* : `NOUN`, lemma *malum*
    - *adjectif substantivé à article de nom : NOUN sous le lemme du nom*
- `sub-03e` *omnes uenerunt*
    - *omnes* : lemma *omnis*
    - *omnes « tout le monde » : DET sous omnis, malgré l'entrée de nom du Vocabularium*
- `sup-02` *legatos mittunt auxilium rogatum*
    - *legatos* : `NOUN`, lemma *legatus*
    - *les compléments du supin dépendent de lui*
- `ls-06c` *senex miles dormit*
    - *senex* : `ADJ`, lemma *senex*
    - *senex avec un nom : ADJ ; employé seul : NOUN*
- `ls-06d` *senex dormit*
    - *senex* : `NOUN`, lemma *senex*
- `foc-05b` *non modo pueri sed etiam senes uenerunt*
    - *senes* : `NOUN`, lemma *senex*
    - *non modo… sed etiam : modo et etiam advmod:emph, non advmod:neg, sed cc ; modo dépend du premier terme, non de modo*

#### LS-7

[LS-7](lemmatisatio/substantiua.md#regles): Noms verbaux

- `sup-05` *maior natu est*
    - *natu* : `NOUN`, lemma *natus*
    - *forme en -u à fonction de nom : NOUN sous son propre lemme*
- `ls-07b` *lectio cursum impedit*
    - *lectio* : `NOUN`, lemma *lectio*
    - *cursum* : `NOUN`, lemma *cursus*
    - *noms d'action : leur propre lemme*

#### LS-8

[LS-8](lemmatisatio/substantiua.md#regles): Diminutifs et dérivés

- `ls-08` *puella libellum legit*
    - *puella* : lemma *puella*
    - *libellum* : lemma *libellus*
    - *diminutif : son propre lemme*
- `ls-08b` *ocellos claudit*
    - *ocellos* : lemma *ocellus*
    - *diminutif : ocellus ≠ oculus*

#### LS-9

[LS-9](lemmatisatio/substantiua.md#regles): Noms grecs

- `ls-09` *poesin amat*
    - *poesin* : lemma *poesis*, features `Variant=Greek`
    - *flexion grecque : même lemme, Variant=Greek sur la forme*
- `ls-09b` *Aenean uidit*
    - *Aenean* : lemma *Aeneas*, features `Variant=Greek`
    - *accusatif grec : même lemme, Variant=Greek*

#### LS-10

[LS-10](lemmatisatio/substantiua.md#regles): Noms indéclinables

- `ls-10` *fas est instar*
    - *fas* : lemma *fas*
    - *instar* : lemma *instar*
    - *nom indéclinable : sa forme pour lemme*
- `ls-10b` *mane uenit*
    - *mane* : `ADV`, lemma *mane*
    - *mane : adverbe de temps, bien que noté nom au Vocabularium (I, § 3.4)*
- `ls-10d` *sua sponte uenit*
    - *sponte* : `NOUN`, lemma *spons*
    - *sua sponte : sponte nom, sua son déterminant (I, § 11.30)*

### Lemmatisation · Verbes

[Lemmatisation · Verbes](lemmatisatio/verba.md#regles)

#### LV-1

[LV-1](lemmatisatio/verba.md#regles): Forme de citation

- `imp-01` *saluos sis licet*
    - *licet* : lemma *licet*
    - *subjonctif sans subordonnant sujet de licet : csubj*
- `imp-02a` *te oportet ire*
    - *oportet* : lemma *oportet*
    - *te oportet ire : te nsubj de l'infinitif, l'infinitif csubj d'oportet*
- `imp-03a` *me pudet stultitiae*
    - *pudet* : lemma *pudet*
    - *verbe de sentiment : personne obj, cause au génitif obl:arg*
- `imp-03b` *hoc me piget*
    - *piget* : lemma *piget*
    - *cause pronom neutre : nsubj*
- `imp-04a` *mea interest te uenire*
    - *interest* : lemma *interest*
    - *interest + possessif à l'ablatif féminin : obl:arg, DET*
- `imp-04b` *aratoris interest*
    - *interest* : lemma *interest*
    - *personne au génitif : obl:arg*
- `imp-06` *pluit*
    - *pluit* : lemma *pluo*
    - *verbe météorologique : pas de sujet, pas d'expl*
- `qq-01a` *gaudeo quod uenisti*
    - *gaudeo* : lemma *gaudeo*
    - *quod après un verbe de sentiment : ccomp, quod SCONJ mark*
- `lem-09` *sequens eum sequitur*
    - *sequens* : lemma *sequor*
    - *déponent : Voice=Pass aux formes passives, Voice=Act au participe présent ; lemme passif*
- `lv-01n` *ningit*
    - *ningit* : lemma *ningo*, MISC `Lemme=L046768`
    - *verbe de météorologie : première personne, quoique le Vocabularium publie ningit*

#### LV-2

[LV-2](lemmatisatio/verba.md#regles): *sum* et ses composés

- `aci-02a` *uincere possum*
    - *possum* : lemma *possum*
    - *infinitif sans sujet propre : xcomp*
- `obq-01d` *exercitui praeest*
    - *praeest* : lemma *praesum*
    - *composé de sum + datif : obl:arg*
- `ld-04d` *signa ostenduntur rerum futurarum*
    - *futurarum* : lemma *sum*
    - *res futurae : participe futur de sum en emploi attributif (Cic. nat. deor. 2.12 ; I, § 7.80, 11.43)*

#### LV-3

[LV-3](lemmatisatio/verba.md#regles): Verbes irréguliers

- `rel-02c` *ibo quo uoles*
    - *ibo* : lemma *eo*
    - *relative autonome circonstancielle, adverbe relatif de lieu : advcl:relcl*
- `cmp-05b` *malo mori quam seruire*
    - *malo* : lemma *malo*
    - *avec malo : le terme se rattache au verbe lui-même*
- `co-09a` *bellum indixit aut intulit*
    - *intulit* : lemma *infero*
    - *argument partagé : arbre de base CO-4, DEPS avec la relation à chaque conjoint*

#### LV-4

[LV-4](lemmatisatio/verba.md#regles): *fio* et *facio*

- `lv-04` *fit*
    - *fit* : lemma *fio*
    - *fieri ⇒ fio ; factum est ⇒ facio*
- `lv-04b` *factum est*
    - *factum* : lemma *facio*

#### LV-5

[LV-5](lemmatisatio/verba.md#regles): Formes non finies

- `sup-01` *salutatum uenit*
    - *salutatum* : lemma *saluto*
    - *supin en -um après un verbe de mouvement : VERB VerbForm=Sup Case=Acc, advcl*
- `sup-05` *maior natu est*
    - *natu* : `NOUN`, lemma *natus*
    - *forme en -u à fonction de nom : NOUN sous son propre lemme*

#### LV-6

[LV-6](lemmatisatio/verba.md#regles): Parfaits à sens de présent et verbes à radical double

- `det-01i` *istum hominem odi*
    - *odi* : lemma *odi*
- `ord-02` *magnum nobis attulit dolorem*
    - *attulit* : lemma *affero*
    - *hyperbate : le mot dépend de sa tête grammaticale, arbre non projectif*

#### LV-7

[LV-7](lemmatisatio/verba.md#regles): Homonymes verbaux

- `lh-04` *puer malum edit*
    - *edit* : lemma *edo*
    - *le sens départage malum « pomme » et malum « mal » ; même LEMMA*
- `lv-07` *fundus uenit magno*
    - *uenit* : lemma *veneo*
    - *venit « il est vendu » ⇒ veneo*
- `lv-07b` *auis uolat*
    - *uolat* : lemma *volo*
    - *volare ⇒ volo 2 (même LEMMA volo)*

#### LV-8

[LV-8](lemmatisatio/verba.md#regles): Voix et lemme

- `lt-04` *in eo errore uersatur*
    - *uersatur* : lemma *verso*
    - *lieu figuré : obl, avec LocFig=Yes*
- `lem-09` *sequens eum sequitur*
    - *sequens* : lemma *sequor*
    - *déponent : Voice=Pass aux formes passives, Voice=Act au participe présent ; lemme passif*
- `lem-02b` *hortatur nos*
    - *hortatur* : lemma *hortor*
    - *verbe : première personne du présent ; déponent sous sa forme passive*
- `lv-08d` *hostis a milite uidetur*
    - *uidetur* : lemma *video*
    - *uideor « être vu », avec un agent : vrai passif, lemme video, nsubj:pass*

#### LV-9

[LV-9](lemmatisatio/verba.md#regles): Périphrases

- `sup-04` *puto urbem captum iri*
    - *iri* : lemma *eo*
    - *infinitif futur passif : iri tête VERB, le supin advcl de iri, l'accusatif obj du supin*
- `lv-09b` *amaturus sum*
    - *amaturus* : lemma *amo*
    - *sum* : lemma *sum*
    - *périphrase : chaque mot garde son lemme*
- `lv-09c` *opus est abire*
    - *opus* : lemma *opus*
    - *est* : lemma *sum*
    - *opus est : opus + sum*

#### LV-10

[LV-10](lemmatisatio/verba.md#regles): Verbes à préfixe

- `lv-10` *adficit*
    - *adficit* : lemma *afficio*
    - *verbe composé : son propre lemme, préfixe dans la graphie de la vedette*
- `lv-10b` *conlocat*
    - *conlocat* : lemma *colloco*

#### LV-11

[LV-11](lemmatisatio/verba.md#regles): Fréquentatifs, inchoatifs, désidératifs

- `lv-11` *dictitat*
    - *dictitat* : lemma *dictito*
    - *fréquentatif, inchoatif : leur propre lemme*
- `lv-11b` *calescit*
    - *calescit* : lemma *calesco*

## Alternative trees

Ambiguous sentences ([AMB-2](phaenomena/ambiguitas.md#rule)): the reference tree is in `or.conllu`, each other reading in `or.alt.conllu`. The system is scored against the reading it is closest to ([AMB-6](phaenomena/ambiguitas.md#rule)).

| Sentence | Reading | Source |
|---|---|---|
| `gen-03` *aio te Aeacida Romanos uincere posse* | ambiguïté réelle de l'oracle : la lecture retenue est signalée par Doubt=Yes, l'autre est un arbre alternatif | |
| `gen-03~b` | Romanos sujet, te objet : « je dis que les Romains peuvent te vaincre, Éacide » | Cicéron, De diuinatione II, 116 |
| `co-09b` *accepit panem et benedixit* | partage douteux : la référence ne propage pas (défaut de CO-9), l'autre lecture est un arbre alternatif | |
| `co-09b~b` | panem objet aussi de benedixit : « il prit le pain et le bénit » | forme |
| `amb-01` *hic puer currit* | hic déterminant (référence, défaut de LH-4) ou adverbe de lieu (alternative ouverte par AMB-5) ; pas de lecture pronom, faute de ponctuation d'apposition | |
| `amb-01~b` | hic adverbe de lieu : « ici, le garçon court » | forme |
| `amb-04` *hic puer populum uidet* | deux ambiguïtés indépendantes (hic ; populum peuple ou peuplier) : deux arbres, ~b et ~c, et non quatre | |
| `amb-04~b` | hic adverbe de lieu : « ici, le garçon voit le peuple » | forme |
| `amb-04~c` | populum « peuplier » : « ce garçon voit le peuplier » | forme |

## Fault bench

Each line alters one word of a gold sentence. `verifier.py` must report the expected rule; when the Repair column is ticked, `convertir.py` must restore the gold exactly.

| Sentence | Word | Alteration | Expected rule | Repair |
|---|---|---|---|:-:|
| `ex-07a` *uenit; abiit.* | 3 *abiit* | tete 1 → 0, rel conj → root | EX-7 |  |
| `ex-06` *Caesar uenit.* | 3 *.* | rel punct → advmod | EX-6 | ✓ |
| `ex-06` *Caesar uenit.* | 2 *uenit* | upos VERB → PUNCT | EX-6 |  |
| `ex-08` *Caesar [...]us [--] uenit* | 2 *[...]us* | upos X → NOUN | EX-8 |  |
| `ex-06` *Caesar uenit.* | 1 *Caesar* | rel nsubj → nsubj:agens | inventaire | ✓ |
| `imp-02b` *licet mihi abire* | 2 *mihi* | rel obl:arg → iobj | OBQ-2 | ✓ |
| `imp-05b` *in urbem itur* | 2 *urbem* | rel obl:lmod → expl | IMP-6 |  |
| `cn-04` *tempus est abire* | 3 *abire* | tete 1 → 2 | mots-outils |  |
| `lx-06b` *utinam saluos siet* | 3 *siet* | upos AUX → VERB | COP-1 | ✓ |
| `cn-04` *tempus est abire* | 2 *est* | lemme sum → fio | COP-4 |  |
| `lv-04b` *factum est* | 2 *est* | lemme sum → habeo | COP-3 |  |
| `le-01b` *theos dicitur* | 1 *theos* | lemme theos → sum, upos X → VERB | COP-1 |  |
| `ld-04` *aperta porta placet* | 1 *aperta* | upos ADJ → VERB | PTC-1 |  |
| `lj-08` *totius urbis* | 1 *totius* | upos DET → ADJ | DET-1 | ✓ |
| `ld-09b` *multum potest multum* | 3 *multum* | upos DET → ADJ | DET-1 | ✓ |
| `lp-01` *neminem uidi* | 1 *neminem* | upos PRON → DET | DET-3 | ✓ |
| `abs-05` *quibus rebus cognitis Caesar profectus est* | 1 *quibus* | upos DET → PRON | DET-3 | ✓ |
| `det-03b` *quis homo uenit?* | 1 *quis* | upos DET → PRON | DET-3 | ✓ |
| `det-01h` *cuique homini aliqua uirtus est* | 3 *aliqua* | lemme aliquis → aliqui | DET-3 | ✓ |
| `det-03d` *qui uocat?* | 1 *qui* | upos PRON → DET | DET-3 |  |
| `sub-03d` *pauci restiterunt* | 1 *pauci* | lemme paucus → pauci, upos DET → NOUN | SUB-3 | ✓ |
| `sub-03e` *omnes uenerunt* | 1 *omnes* | lemme omnis → omnes, upos DET → NOUN | SUB-3 | ✓ |
| `par-02d` *ergo uenit* | 1 *ergo* | upos PART → ADV | PAR-2 | ✓ |
| `par-02h` *quippe omnes didicimus* | 1 *quippe* | upos PART → ADV, rel discourse → advmod | PAR-2 | ✓ |
| `par-01c` *ceterum uos considerate* | 1 *ceterum* | upos CCONJ → ADV, rel cc → advmod | PAR-1 | ✓ |
| `int-04a` *utrum uenis an manes?* | 3 *an* | upos CCONJ → PART | INT-4 | ✓ |
| `par-02g` *sed uero Caesar uenit* | 2 *uero* | rel advmod → discourse | PAR-2 |  |
| `voc-01c` *o Romani* | 1 *o* | upos INTJ → PART, rel discourse → advmod:emph | VOC-3 | ✓ |
| `int-05a` *quaero num ueniat* | 2 *num* | rel mark → discourse | INT-5 | ✓ |
| `foc-01c` *sapiens solum uiuit* | 2 *solum* | rel advmod:emph → advmod | FOC-1 | ✓ |
| `voc-01b` *si uenies, Marce, gaudebo* | 4 *Marce* | tete 6 → 2 | VOC-1 | ✓ |
| `le-02` *ly homo currit* | 1 *ly* | upos DET → PRON | DET-5 |  |
| `lp-04b` *tot homines* | 1 *tot* | rel det → nummod | NUM-1 |  |
| `lr-05` *Iesus intrauit Hierusalem* | 1 *Iesus* | rel nsubj → flat:name | NP-1 |  |
| `li-02` *abs te uenit ac abiit* | 4 *ac* | rel cc → obj | CO-2 |  |
| `li-02` *abs te uenit ac abiit* | 4 *ac* | rel cc → mark | CO-2 | ✓ |
| `co-02a` *pugnant magnoque animo uincunt* | 3 *que* | rel cc → advmod | FOC-2 |  |
| `cmp-01` *res aliter euenit ac putabam* | 4 *ac* | upos SCONJ → CCONJ | CO-2 | ✓ |
| `cmp-02a` *hic est melior quam ille* | 4 *quam* | upos SCONJ → CCONJ | CO-2 | ✓ |
| `cir-04` *cum uenerit, tum loquar* | 1 *cum* | upos SCONJ → CCONJ | CO-2 | ✓ |
| `cir-04` *cum uenerit, tum loquar* | 4 *tum* | upos ADV → CCONJ | FOC-2 | ✓ |
| `det-01l` *uniuersus populus totidem naues uidit* | 1 *uniuersus* | upos DET → ADJ | DET-1 | ✓ |
| `det-01l` *uniuersus populus totidem naues uidit* | 3 *totidem* | upos DET → NUM | DET-1 | ✓ |
| `det-03i` *ecquis uenit?* | 1 *ecquis* | upos PRON → DET | DET-3 | ✓ |
| `gen-01b` *ille quidem uenit* | 2 *quidem* | rel discourse → advmod:emph | PAR-2 | ✓ |
| `la-07` *haud scio immo quidem uidi* | 4 *quidem* | upos PART → ADV, rel discourse → advmod:emph | PAR-2 | ✓ |
| `pre-04a` *ante lucem surrexit* | 1 *ante* | upos ADP → ADV | PRE-1 | ✓ |
| `foc-01d` *tantum ualet* | 1 *tantum* | lemme tantum → tantus | DET-1 | ✓ |
| `pre-04f` *clam patrem abiit* | 1 *clam* | upos ADP → ADV | PRE-1 | ✓ |
| `ger-02b` *pacis petendae causa uenerunt* | 2 *petendae* | rel acl → amod | PTC-1 |  |
| `ger-02a` *ad pacem petendam uenerunt* | 3 *petendam* | rel advcl → amod, tete 4 → 2; #2 *pacem* rel nsubj:pass → obl, tete 3 → 4; #1 *ad* rel mark → case, tete 3 → 2 | PTC-1 | ✓ |
| `ger-02b` *pacis petendae causa uenerunt* | 2 *petendae* | rel acl → amod, tete 3 → 1; #1 *pacis* rel nsubj:pass → nmod, tete 2 → 3 | PTC-1 | ✓ |
| `par-02b` *Caesar igitur uenit* | 2 *igitur* | upos PART → CCONJ, rel discourse → cc | PAR-2 | ✓ |
| `la-07` *haud scio immo quidem uidi* | 1 *haud* | upos PART → ADV | NEG-1 | ✓ |
| `la-07` *haud scio immo quidem uidi* | 1 *haud* | rel advmod:neg → advmod | NEG-1 | ✓ |
| `la-07` *haud scio immo quidem uidi* | 1 *haud* | rel advmod:neg → discourse | NEG-1 | ✓ |
| `li-02b` *nil dixit nec uenit* | 3 *nec* | lemme neque → nec | LEM-5 | ✓ |
| `li-02` *abs te uenit ac abiit* | 1 *abs* | lemme ab → abs | LEM-5 | ✓ |
| `imp-07c` *sibi placet* | 1 *sibi* | lemme sui → sibi | LEM-5 | ✓ |
| `lh-01` *cum amico uenit* | 1 *cum* | rel case → advmod | PRE-1 |  |
| `li-01` *apud Caesarem cenat* | 1 *apud* | upos ADP → ADV | PRE-1 |  |
| `cn-05` *satis ad uiuendum habet* | 2 *ad* | rel mark → case | GER-3 | ✓ |
| `pre-07a` *inter ualere et aegrotare multum interest* | 1 *inter* | rel mark → case | PRE-7 | ✓ |
| `ptc-03c` *post Christum natum scripsit* | 1 *post* | rel mark → case | PRE-7 | ✓ |
| `rel-13e` *praeter quos nominaui nemo uenit* | 1 *praeter* | rel mark → case | PRE-7 | ✓ |
| `ptc-03c` *post Christum natum scripsit* | 3 *natum* | rel advcl → obl | GEN-11 | ✓ |
| `ptc-03b` *occisus dictator pulcherrimum uidebatur facinus* | 1 *occisus* | rel csubj → nsubj | GEN-11 | ✓ |
| `ger-04d` *agris colendis praeest* | 2 *colendis* | rel ccomp → xcomp | GEN-11 | ✓ |
| `gen-11b` *cupidus urbis uidendae est* | 3 *uidendae* | rel ccomp → xcomp | GEN-11 | ✓ |
| `cmp-02a` *hic est melior quam ille* | 4 *quam* | rel case → mark | CMP-1 | ✓ |
| `cmp-03a` *maior est quam putabam* | 3 *quam* | rel mark → case | CMP-1 |  |
| `cop-02d` *hoc est quod bonum est* | 2 *est* | rel cop:outer → cop | COP-2 |  |
| `nom-07` *Caesar uicit, rem non difficilem* | 4 *rem* | rel advcl:pred → appos | NOM-7 |  |
| `num-05a` *legio X uenit* | 2 *X* | upos ADJ → NUM | NUM-5 | ✓ |
| `lh-01b` *cum uenisset, discessit* | 1 *cum* | rel mark → advmod | CIR-1 |  |
| `ag-01` *a Caesare uicti sunt* | 1 *a* | rel case → advmod | AG-3 |  |
| `ag-01` *a Caesare uicti sunt* | 1 *a* | tete 2 → 3 | AG-3 |  |
| `ag-05a` *naues per Caesarem factae sunt* | 3 *Caesarem* | rel obl → obl:agent | AG-5 | ✓ |
| `ag-05b` *dictum est a Domino per prophetam* | 6 *prophetam* | rel obl → obl:agent | AG-5 | ✓ |
| `fix-01a` *quam ob rem abiit* | 2 *ob* | rel fixed → case, tete 1 → 3 | FIX-1 |  |
| `neg-07b` *si non, abibo* | 1 *si* | rel mark → nsubj | NEG-1 |  |
| `neg-05` *nec Caesar uenit* | 1 *nec* | upos PART → CCONJ | NEG-5 | ✓ |
| `neg-05` *nec Caesar uenit* | 1 *nec* | upos PART → CCONJ, rel advmod:neg → advmod | NEG-5 | ✓ |
| `neg-05` *nec Caesar uenit* | 1 *nec* | lemme neque → et, upos PART → CCONJ, traits Polarity=Neg → _ | FOC-2 |  |
| `int-07c` *nescio qua dulcedine capitur* | 2 *qua* | rel fixed → obj, tete 1 → 4 | DET-5 |  |
| `ex-09b` *et et Marcus uenit* | 1 *et* | rel reparandum → obj | CO-2 |  |
| `det-01j` *ambo consules uenerunt* | 1 *ambo* | upos DET → ADJ | DET-1 | ✓ |
| `det-01k` *alterutram partem elige* | 1 *alterutram* | upos DET → ADJ | DET-1 | ✓ |
| `cmp-06a` *multo maior est* | 1 *multo* | lemme multus → multo, upos DET → ADV | CMP-6 | ✓ |
| `cmp-06b` *paulo ante uenit* | 1 *paulo* | lemme paulus → paulo, upos ADJ → ADV | CMP-6 | ✓ |
| `cmp-06c` *multo malo* | 1 *multo* | lemme multus → multo, upos DET → ADV | CMP-6 | ✓ |
| `obq-05b` *uendo decem denariis* | 3 *denariis* | rel obl → obl:arg | OBQ-5 | ✓ |
| `par-05b` *Romam, scilicet urbem petiit* | 1 *Romam* | rel obj → obl:lmod | LT-7 | ✓ |
| `us-02b` *gladio hostem occidit* | 1 *gladio* | misc Usus=Instr → Usus=Gladius | US-2 |  |
| `us-02b` *gladio hostem occidit* | 2 *hostem* | misc _ → Usus=Instr | US-3 |  |
| `us-02a` *huc uenit* | 1 *huc* | misc Usus=Dir → Usus=Temp | US-4 |  |
| `us-04a` *tres annos regnauit* | 2 *annos* | misc Usus=Dur → Usus=Loc | US-4 |  |
| `us-04b` *tremunt artus* | 2 *artus* | misc Usus=Resp → Usus=Benef | US-4 |  |
| `us-02b` *gladio hostem occidit* | 3 *occidit* | misc _ → Usus=Autocaus | US-5 |  |
| `us-01` *in urbem uenit* | 2 *urbem* | misc Usus=Dir → Usus=Loc | US-6 |  |
| `us-02d` *pars militum fugit* | 2 *militum* | misc Usus=Part → Usus=Desc | US-6 |  |
| `us-06a` *magni aestimat* | 1 *magni* | misc Usus=Pret → Usus=Desc | US-6 |  |
| `us-06e` *capitis damnatus est* | 1 *capitis* | misc Usus=Poena → Usus=Crim | US-6 |  |
| `int-03c` *utrumne uirum malis?* | 1 *utrumne* | upos PART → ADV | INT-3 | ✓ |

## Checks on the gold corpus

Before any evaluation, `python3 scripts/benchmark.py valider` checks that the gold itself follows the standard: well-formed trees, no rule without a probe, no `verifier.py` deviation, no `convertir.py` change, lemmas present in the Vocabularium, form of the alternative trees. Details are on the [Benchmark](benchmark.md#gold-validation) page.
