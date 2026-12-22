# Liste des tests

Cette page décrit chaque test du [banc d'essai](benchmark.md) : pour chaque règle de la norme, les phrases d'or qui la vérifient, les mots sondés et la valeur que la règle impose. Elle est générée à partir de `tests/benchmark/` par `python3 scripts/benchmark.py page` : ne pas la modifier à la main.

## Vue d'ensemble

| Fiche | Règles | Phrases | Sondes |
|---|---:|---:|---:|
| [Principes de décision](#principes-de-decision) | 11 | 28 | 33 |
| [Ambiguïté du texte : arbres alternatifs](#ambiguite-du-texte-arbres-alternatifs) | 7 | 12 | 40 |
| [Copule : *sum*](#copule-sum) | 7 | 42 | 85 |
| [Ablatif absolu](#ablatif-absolu) | 6 | 14 | 27 |
| [Proposition infinitive](#proposition-infinitive) | 6 | 20 | 34 |
| [Gérondif et adjectif verbal](#gerondif-et-adjectif-verbal) | 8 | 19 | 41 |
| [Coordination par *-que*](#coordination-par-que) | 15 | 36 | 63 |
| [Proposition sans verbe](#proposition-sans-verbe) | 5 | 10 | 17 |
| [Ellipse du verbe](#ellipse-du-verbe) | 5 | 14 | 26 |
| [Compléments régis à l'ablatif, au génitif et au datif](#complements-regis-a-lablatif-au-genitif-et-au-datif) | 10 | 34 | 36 |
| [Participe](#participe) | 7 | 17 | 27 |
| [Proposition relative](#proposition-relative) | 14 | 33 | 49 |
| [Complétive en *ut* et *ne*](#completive-en-ut-et-ne) | 6 | 16 | 24 |
| [Adjectif prédicatif](#adjectif-predicatif) | 6 | 19 | 21 |
| [Adjectif et participe substantivés](#adjectif-et-participe-substantives) | 4 | 13 | 14 |
| [Génitif possessif : *eius*, *illius*](#genitif-possessif-eius-illius) | 5 | 12 | 14 |
| [Complément d'agent](#complement-dagent) | 6 | 14 | 16 |
| [Comparaison : *quam* et ablatif de comparaison](#comparaison-quam-et-ablatif-de-comparaison) | 12 | 28 | 42 |
| [Attribut de l'objet](#attribut-de-lobjet) | 9 | 18 | 28 |
| [Lieu et temps](#lieu-et-temps) | 11 | 43 | 48 |
| [Emplois des cas et des constructions](#emplois-des-cas-et-des-constructions) | 6 | 19 | 22 |
| [Déterminants et pronoms : *hic*, *ille*, *is*, *omnis*](#determinants-et-pronoms-hic-ille-is-omnis) | 6 | 46 | 65 |
| [Discours rapporté](#discours-rapporte) | 7 | 18 | 25 |
| [Subordonnées circonstancielles](#subordonnees-circonstancielles) | 14 | 30 | 58 |
| [Interrogation](#interrogation) | 11 | 37 | 55 |
| [Négation](#negation) | 12 | 35 | 50 |
| [Particules et connecteurs](#particules-et-connecteurs) | 7 | 24 | 36 |
| [Prépositions](#prepositions) | 9 | 37 | 48 |
| [Groupe nominal](#groupe-nominal) | 12 | 29 | 37 |
| [Vocatif et interjections](#vocatif-et-interjections) | 7 | 18 | 25 |
| [Nombres](#nombres) | 7 | 17 | 24 |
| [Noms propres et abréviations](#noms-propres-et-abreviations) | 6 | 16 | 28 |
| [Verbes impersonnels et réfléchi](#verbes-impersonnels-et-reflechi) | 11 | 30 | 43 |
| [Double accusatif](#double-accusatif) | 10 | 19 | 30 |
| [Complétives en *quod* et *quin*](#completives-en-quod-et-quin) | 6 | 21 | 28 |
| [Corrélatives et comparatives de manière](#correlatives-et-comparatives-de-maniere) | 11 | 23 | 48 |
| [Dislocation, parenthèse, ponctuation et racine](#dislocation-parenthese-ponctuation-et-racine) | 10 | 31 | 44 |
| [Expressions figées et subordonnants composés](#expressions-figees-et-subordonnants-composes) | 5 | 21 | 35 |
| [Supin](#supin) | 5 | 9 | 17 |
| [Adverbes focalisants](#adverbes-focalisants) | 6 | 19 | 34 |
| [Lemmes et traits morphologiques](#lemmes-et-traits-morphologiques) | 9 | 32 | 40 |
| [Propositions compléments de nom et d'adjectif](#propositions-complements-de-nom-et-dadjectif) | 6 | 13 | 15 |
| [Souhaits, injonctions et voix moyenne](#souhaits-injonctions-et-voix-moyenne) | 10 | 22 | 30 |
| [Ordre des mots, hyperbate et tmèse](#ordre-des-mots-hyperbate-et-tmese) | 7 | 15 | 18 |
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

Les phrases comptent les 966 phrases d'or et leurs 5 arbres alternatifs ; une phrase qui sonde plusieurs règles figure sous chacune.

## Lire une entrée

Chaque test est une phrase minimale, avec son identifiant. Sous elle, chaque mot sondé est suivi de ce que la règle impose et que le système doit reproduire : sa tête (le mot dont il dépend), sa relation, sa catégorie, son lemme, ses traits, ses clés MISC, son découpage ou sa couche enrichie. Un champ non cité n'est pas évalué pour cette règle. La note du cas explique l'analyse.

## Tests par règle

### Principes de décision

[Principes de décision](phaenomena/principia.md#regle)

#### GEN-1

[GEN-1](phaenomena/principia.md#regle) : Priorité des règles.

- `gen-01a` *auxilii petendi causa uenerunt*
    - *petendi* : tête *causa*, `acl`
    - *règle de la construction contre règle générale : GER-4 (acl de causa) l'emporte sur le nmod de PRE-3*
- `gen-01b` *ille quidem uenit*
    - *quidem* : `PART`
    - *règle qui nomme le lemme contre règle de classe : quidem est PART (LA-7), non ADV comme les adverbes*

#### GEN-2

[GEN-2](phaenomena/principia.md#regle) : Texte.

- `gen-02` *Caesar < in > Galliam uenit*
    - *in* : tête *Galliam*, `case`, `ADP`
    - *mot ajouté par l'éditeur entre crochets obliques : annoté comme un mot du texte*
- `gen-02b` *pater < meus > uenit*
    - *meus* : tête *pater*, `det`, `DET`
    - *mot ajouté par l'éditeur entre crochets obliques : annoté comme un mot du texte, crochets punct du mot ajouté*

#### GEN-3

[GEN-3](phaenomena/principia.md#regle) : Lecture.

- `gen-03` *aio te Aeacida Romanos uincere posse*
    - *te* : tête *posse*, `nsubj`, MISC `Doubt=Yes`
    - *ambiguïté réelle de l'oracle : la lecture retenue est signalée par Doubt=Yes, l'autre est un arbre alternatif*
- `gen-03~b` *aio te Aeacida Romanos uincere posse* — arbre alternatif de `gen-03`
    - *te* : tête *uincere*, `obj`, MISC `Doubt=Yes`
    - *une seule ambiguïté (sujet / objet de l'infinitive) : te et Romanos changent ensemble, le reste est identique*

#### GEN-4

[GEN-4](phaenomena/principia.md#regle) : Rattachement.

- `gen-04` *credo eum hic manere*
    - *hic* : tête *manere*, `advmod:lmod`
    - *circonstant rattachable à la principale ou à l'infinitive sans changer le sens : la tête la plus basse*
- `gen-04b` *hodie legit et scribit*
    - *hodie* : tête *legit*, `advmod:tmod`
    - *dépendant commun à deux conjoints : CO-4, le premier conjoint*

#### GEN-5

[GEN-5](phaenomena/principia.md#regle) : Argument ou circonstant.

- `gen-05` *cum amicis cenat*
    - *amicis* : tête *cenat*, `obl`
    - *complément sans test d'argument positif : circonstant*
- `gen-05b` *gladio pugnat*
    - *gladio* : tête *pugnat*, `obl`
    - *instrument : le test d'argument (OBQ-1) est négatif, donc circonstant obl*
- `gen-05c` *hasta utitur*
    - *hasta* : tête *utitur*, `obl:arg`
    - *utor régit l'ablatif : argument obl:arg*

#### GEN-6

[GEN-6](phaenomena/principia.md#regle) : Sous-type.

- `gen-06` *in hac re errauit*
    - *re* : tête *errauit*, `obl`
    - *sous-type sans condition remplie (ni lieu propre, ni temps) : relation de base*
- `gen-06b` *magna cum cura scripsit*
    - *cura* : tête *scripsit*, `obl`
    - *complément de manière : aucune condition de sous-type, relation de base obl*

#### GEN-7

[GEN-7](phaenomena/principia.md#regle) : Reconstruction.

- `gen-07` *nihil est melius quam otium*
    - *otium* : tête *melius*, `obl:cmp`
    - *pas d'ellipse quand la phrase s'analyse sans elle : pas d'orphan, pas de nœud vide*
- `gen-07b` *pater est maior quam filius*
    - *filius* : tête *maior*, `obl:cmp`
    - *comparaison à un seul terme : pas de verbe restitué, le terme est obl:cmp du comparatif*

#### GEN-8

[GEN-8](phaenomena/principia.md#regle) : Catégorie et lemme.

- `gen-08` *illum uidi*
    - *illum* : `DET`
    - *la catégorie dépend du lemme : ille employé seul reste DET*
- `gen-08b` *ante uenit*
    - *ante* : tête *uenit*, `advmod:tmod`, `ADV`
    - *préposition ou adverbe selon l'emploi : ante sans régime est ADV*
- `seg-03b` *necessest*
    - *necesse* : `ADJ`
    - *prodélision necessest : necesse + st (sum)*

#### GEN-9

[GEN-9](phaenomena/principia.md#regle) : Structure informationnelle.

- `gen-09` *Caesarem uidi*
    - *Caesarem* : tête *uidi*, `obj`
    - *l'objet mis en tête garde sa relation : la saillance n'est pas encodée*
- `gen-09c` *librum Marcus legit*
    - *librum* : tête *legit*, `obj`
    - *objet focalisé en tête : l'ordre n'est pas encodé, obj ordinaire*

#### GEN-10

[GEN-10](phaenomena/principia.md#regle) : Accord.

- `gen-10a` *Syrus cum illo consusurrant*
    - *Syrus* : tête *consusurrant*, `nsubj`
    - *illo* : tête *consusurrant*, `obl`
    - *cum + ablatif et verbe pluriel : jamais une coordination*

#### GEN-11

[GEN-11](phaenomena/principia.md#regle) : Proposition ou groupe nominal.

- `ptc-03a` *de urbe capta narrat*
    - *de* : tête *capta*, `mark`
    - *capta* : tête *narrat*, `advcl`
    - *participe dominant sous préposition : tête d'une proposition advcl, nom nsubj:pass, préposition mark*
- `ger-04d` *agris colendis praeest*
    - *colendis* : tête *praeest*, `ccomp`
    - *argument au datif : le nom est le sujet propre de l'adjectif verbal, donc ccomp (Cic. Dom. 20 ; II, § 15.141)*
- `ptc-06a` *anno ante me censorem decessit*
    - *ante* : tête *censorem*, `mark`
    - *censorem* : tête *decessit*, `advcl`
    - *ante me censorem : prédicat nominal dominant sous préposition, proposition advcl*
- `gen-11a` *ab urbe condita multi anni fluxerunt*
    - *ab* : tête *condita*, `mark`
    - *condita* : tête *fluxerunt*, `advcl`
    - *participe dominant : proposition, donc advcl et mark*
- `gen-11c` *ab urbe uenit*
    - *ab* : tête *urbe*, `case`
    - *urbe* : tête *uenit*, `obl:lmod`
    - *même préposition devant un nom : obl et case*
- `gen-11b` *cupidus urbis uidendae est*
    - *uidendae* : tête *cupidus*, `ccomp`
    - *l'adjectif verbal a son propre sujet : ccomp de l'adjectif, et non xcomp*
- `pre-07g` *parati ad pugnandum erant*
    - *pugnandum* : tête *parati*, `xcomp`
    - *gérondif exigé par un adjectif, sous une préposition : sans sujet propre, donc xcomp ; ad mark*

### Ambiguïté du texte : arbres alternatifs

[Ambiguïté du texte : arbres alternatifs](phaenomena/ambiguitas.md#regle)

#### AMB-1

[AMB-1](phaenomena/ambiguitas.md#regle) : Ambiguïté ou hésitation.

- `amb-02` *hic et illic pugnant*
    - *hic* : tête *pugnant*, `advmod:lmod`, `ADV`, MISC `Lemme=L032209`
    - *corrélatif de lieu : un test formel impose l'adverbe, le déterminant n'est pas ouvert (pas de # alt, pas de Doubt)*
- `amb-03` *populus alta est*
    - *populus* : lemme *populus*, MISC `Lemme=L055272`
    - *l'accord (alta, féminin) départage peuple et peuplier : hésitation tranchée par la forme, pas d'alternative*

#### AMB-2

[AMB-2](phaenomena/ambiguitas.md#regle) : Arbre de référence.

- `gen-03` *aio te Aeacida Romanos uincere posse*
    - *te* : tête *posse*, `nsubj`, MISC `Doubt=Yes`
    - *Romanos* : tête *uincere*, `obj`, MISC `Doubt=Yes`
    - *ambiguïté réelle de l'oracle : la lecture retenue est signalée par Doubt=Yes, l'autre est un arbre alternatif*
- `gen-03~b` *aio te Aeacida Romanos uincere posse* — arbre alternatif de `gen-03`
    - *te* : tête *uincere*, `obj`, MISC `Doubt=Yes`
    - *Romanos* : tête *posse*, `nsubj`, MISC `Doubt=Yes`
    - *une seule ambiguïté (sujet / objet de l'infinitive) : te et Romanos changent ensemble, le reste est identique*
- `co-09b` *accepit panem et benedixit*
    - *panem* : MISC `Doubt=Yes`
    - *partage douteux : la référence ne propage pas (défaut de CO-9), l'autre lecture est un arbre alternatif*
- `amb-01` *hic puer currit*
    - *hic* : tête *puer*, `det`, `DET`, MISC `Lemme=L032208|Doubt=Yes`
    - *hic déterminant (référence, défaut de LH-4) ou adverbe de lieu (alternative ouverte par AMB-5) ; pas de lecture pronom, faute de ponctuation d'apposition*
- `amb-01~b` *hic puer currit* — arbre alternatif de `amb-01`
    - *hic* : tête *currit*, `advmod:lmod`, `ADV`, MISC `Lemme=L032209|Doubt=Yes`
- `amb-04` *hic puer populum uidet*
    - *hic* : tête *puer*, `det`, `DET`, MISC `Lemme=L032208|Doubt=Yes`
    - *populum* : MISC `Lemme=L055271|Doubt=Yes`
    - *deux ambiguïtés indépendantes (hic ; populum peuple ou peuplier) : deux arbres, ~b et ~c, et non quatre*
- `amb-04~b` *hic puer populum uidet* — arbre alternatif de `amb-04`
    - *hic* : tête *uidet*, `advmod:lmod`, `ADV`, MISC `Lemme=L032209|Doubt=Yes`
    - *populum* : MISC `Lemme=L055271|Doubt=Yes`
    - *seule l'ambiguïté de hic change ; populum garde la lecture de référence*
- `amb-04~c` *hic puer populum uidet* — arbre alternatif de `amb-04`
    - *hic* : tête *puer*, `det`, `DET`, MISC `Lemme=L032208|Doubt=Yes`
    - *populum* : MISC `Lemme=L055272|Doubt=Yes`
    - *ambiguïté de lemme seul : même LEMMA, l'arbre ne diffère que par Lemme= en MISC*

#### AMB-3

[AMB-3](phaenomena/ambiguitas.md#regle) : Arbre alternatif.

- `gen-03~b` *aio te Aeacida Romanos uincere posse* — arbre alternatif de `gen-03`
    - *te* : tête *uincere*, `obj`, MISC `Doubt=Yes`
    - *Romanos* : tête *posse*, `nsubj`, MISC `Doubt=Yes`
    - *une seule ambiguïté (sujet / objet de l'infinitive) : te et Romanos changent ensemble, le reste est identique*
- `co-09b~b` *accepit panem et benedixit* — arbre alternatif de `co-09b`
    - *panem* : MISC `Doubt=Yes`, DEPS `1:obj|4:obj`
    - *l'arbre alternatif ne diffère que par DEPS*
- `amb-01~b` *hic puer currit* — arbre alternatif de `amb-01`
    - *hic* : tête *currit*, `advmod:lmod`, `ADV`, MISC `Lemme=L032209|Doubt=Yes`

#### AMB-4

[AMB-4](phaenomena/ambiguitas.md#regle) : Un arbre par ambiguïté.

- `gen-03~b` *aio te Aeacida Romanos uincere posse* — arbre alternatif de `gen-03`
    - *aio* : racine
    - *Aeacida* : tête *aio*, `vocative`
    - *uincere* : tête *posse*, `xcomp`
    - *posse* : tête *aio*, `ccomp`
    - *une seule ambiguïté (sujet / objet de l'infinitive) : te et Romanos changent ensemble, le reste est identique*
- `amb-01~b` *hic puer currit* — arbre alternatif de `amb-01`
    - *puer* : tête *currit*, `nsubj`
    - *currit* : racine
- `amb-04~b` *hic puer populum uidet* — arbre alternatif de `amb-04`
    - *populum* : lemme *populus*, MISC `Lemme=L055271|Doubt=Yes`
    - *seule l'ambiguïté de hic change ; populum garde la lecture de référence*
- `amb-04~c` *hic puer populum uidet* — arbre alternatif de `amb-04`
    - *hic* : tête *puer*, `det`, `DET`, MISC `Lemme=L032208|Doubt=Yes`
    - *ambiguïté de lemme seul : même LEMMA, l'arbre ne diffère que par Lemme= en MISC*

#### AMB-5

[AMB-5](phaenomena/ambiguitas.md#regle) : Seuil d'ouverture.

- `amb-01` *hic puer currit*
    - *hic* : `DET`
    - *hic déterminant (référence, défaut de LH-4) ou adverbe de lieu (alternative ouverte par AMB-5) ; pas de lecture pronom, faute de ponctuation d'apposition*
- `amb-01~b` *hic puer currit* — arbre alternatif de `amb-01`
    - *hic* : `ADV`
- `amb-02` *hic et illic pugnant*
    - *hic* : tête *pugnant*, `advmod:lmod`, `ADV`
    - *corrélatif de lieu : un test formel impose l'adverbe, le déterminant n'est pas ouvert (pas de # alt, pas de Doubt)*

#### AMB-6

[AMB-6](phaenomena/ambiguitas.md#regle) : Usage.

- `amb-01` *hic puer currit*
    - *hic* : tête *puer*, `det`, `DET`
    - *hic déterminant (référence, défaut de LH-4) ou adverbe de lieu (alternative ouverte par AMB-5) ; pas de lecture pronom, faute de ponctuation d'apposition*
- `amb-01~b` *hic puer currit* — arbre alternatif de `amb-01`
    - *hic* : tête *currit*, `advmod:lmod`, `ADV`
- `amb-04` *hic puer populum uidet*
    - *hic* : tête *puer*, `det`, `DET`
    - *deux ambiguïtés indépendantes (hic ; populum peuple ou peuplier) : deux arbres, ~b et ~c, et non quatre*
- `amb-04~b` *hic puer populum uidet* — arbre alternatif de `amb-04`
    - *hic* : tête *uidet*, `advmod:lmod`, `ADV`
    - *seule l'ambiguïté de hic change ; populum garde la lecture de référence*
- `amb-04~c` *hic puer populum uidet* — arbre alternatif de `amb-04`
    - *hic* : tête *puer*, `det`, `DET`
    - *ambiguïté de lemme seul : même LEMMA, l'arbre ne diffère que par Lemme= en MISC*

#### AMB-7

[AMB-7](phaenomena/ambiguitas.md#regle) : Lemme seul.

- `amb-03` *populus alta est*
    - *populus* : lemme *populus*, MISC `Lemme=L055272`
    - *l'accord (alta, féminin) départage peuple et peuplier : hésitation tranchée par la forme, pas d'alternative*
- `amb-04` *hic puer populum uidet*
    - *populum* : lemme *populus*, MISC `Lemme=L055271|Doubt=Yes`
    - *deux ambiguïtés indépendantes (hic ; populum peuple ou peuplier) : deux arbres, ~b et ~c, et non quatre*
- `amb-04~b` *hic puer populum uidet* — arbre alternatif de `amb-04`
    - *populum* : lemme *populus*, MISC `Lemme=L055271|Doubt=Yes`
    - *seule l'ambiguïté de hic change ; populum garde la lecture de référence*
- `amb-04~c` *hic puer populum uidet* — arbre alternatif de `amb-04`
    - *populum* : lemme *populus*, MISC `Lemme=L055272|Doubt=Yes`
    - *ambiguïté de lemme seul : même LEMMA, l'arbre ne diffère que par Lemme= en MISC*
- `amb-05` *populum*
    - *populum* : lemme *populus*, MISC `Lemme=L055271|Doute=homonyme`
    - *fragment : sens indécidable, pas d'alternative ; plus bas numéro et Doute=homonyme*

### Copule : *sum*

[Copule : *sum*](phaenomena/copula.md#regle)

#### COP-1

[COP-1](phaenomena/copula.md#regle) : *sum* (UPOS `AUX`, lemme *sum*) est `cop` dès qu'il a un prédicat et qu'il n'est pas auxiliaire (COP-3).

- `cop-01a` *Caesar consul erat*
    - *Caesar* : tête *consul*, `nsubj`
    - *consul* : racine
    - *erat* : tête *consul*, `cop`, `AUX`, lemme *sum*
    - *prédicat nominal au nominatif*
- `cop-01b` *uita breuis est*
    - *uita* : tête *breuis*, `nsubj`
    - *breuis* : racine
    - *est* : tête *breuis*, `cop`, `AUX`
    - *prédicat adjectival*
- `cop-01c` *uita non est breuis*
    - *non* : tête *breuis*, `advmod:neg`
    - *la négation de la proposition dépend du prédicat nominal, non de la copule*
- `cop-01d` *haec sunt ingenii*
    - *sunt* : tête *ingenii*, `cop`
    - *ingenii* : racine
    - *génitif d'appartenance prédicat*
- `cop-01e` *id cordi est*
    - *cordi* : racine
    - *est* : tête *cordi*, `cop`
    - *datif prédicatif*
- `cop-01f` *tam firmo pectore est*
    - *pectore* : racine
    - *est* : tête *pectore*, `cop`
    - *ablatif de qualité prédicat*
- `cop-01g` *bene est*
    - *bene* : racine
    - *est* : tête *bene*, `cop`
    - *adverbe prédicat*
- `cop-01h` *Romae est*
    - *Romae* : racine
    - *est* : tête *Romae*, `cop`
    - *lieu prédicat : le locatif est la tête, sans relation obl*
- `cop-01i` *in conuiuio fuit*
    - *conuiuio* : racine
    - *groupe prépositionnel de lieu prédicat*
- `cop-01j` *est mihi liber*
    - *est* : tête *mihi*, `cop`
    - *mihi* : racine
    - *liber* : tête *mihi*, `nsubj`
    - *datif de possession : le datif est le prédicat, le possédé le sujet*
- `cop-01k` *Caesar Romae consul erat*
    - *Romae* : tête *consul*, `obl:lmod`
    - *consul* : racine
    - *attribut et lieu : l'attribut est le prédicat, le lieu son circonstant*
- `cop-01l` *in conuiuio comiter fuit*
    - *conuiuio* : racine
    - *comiter* : tête *conuiuio*, `advmod`
    - *lieu et adverbe de comportement : le lieu est le prédicat, l'adverbe advmod*
- `cop-01m` *Samia mihi mater fuit*
    - *Samia* : tête *mater*, `amod`
    - *mihi* : racine
    - *mater* : tête *mihi*, `nsubj`
    - *datif de possession et adjectif épithète du sujet : le datif est le prédicat*
- `cop-01n` *frater mihi carus est*
    - *mihi* : tête *carus*, `obl:arg`
    - *carus* : racine
    - *datif exigé par l'adjectif : l'adjectif est le prédicat, le datif obl:arg*
- `obq-03b` *mihi domus Romae est*
    - *Romae* : racine, `PROPN`
    - *datif de possession avec un lieu : le lieu est prédicat, le datif obl*
- `det-01h` *cuique homini aliqua uirtus est*
    - *homini* : racine
    - *quisque et aliquis épithètes : DET ; aliqua sous le lemme aliquis ; datif de possession prédicat*
- `cop-02d` *hoc est quod bonum est*
    - *est* : tête *bonum*, `cop`
    - *l'attribut est une relative qui a sa propre copule : deux sum, l'un cop:outer, l'autre cop*
- `cop-06e` *quis est qui me uocat*
    - *quis* : racine
    - *terme interrogatif : il est le prédicat, la relative est sujet*
- `cop-01q` *quis est hic*
    - *quis* : racine
    - *hic* : tête *quis*, `nsubj`
    - *l'interrogatif est toujours le prédicat*

#### COP-2

[COP-2](phaenomena/copula.md#regle) : Les deux cas limites.

- `cop-02a` *fuit olim senex*
    - *fuit* : racine, `AUX`
    - *olim* : tête *fuit*, `advmod:tmod`
    - *senex* : tête *fuit*, `nsubj`
    - *sum existentiel : tête, toujours AUX ; un circonstant de temps n'est pas un prédicat*
- `cop-02b` *sunt qui dicant*
    - *sunt* : racine, `AUX`
    - *sunt qui dicant : sum existentiel, relative sans antécédent sujet*
- `rel-02e` *hoc est quod uolo*
    - *hoc* : tête *uolo*, `nsubj:outer`
    - *est* : tête *uolo*, `cop:outer`, `AUX`
    - *relative autonome attribut de sum : son prédicat est la tête, le sujet de sum nsubj:outer, sum cop:outer*
- `cop-06a` *Charilaus fuit qui ad Publilium uenit*
    - *fuit* : tête *uenit*, `cop:outer`
    - *clivée à terme défini : le prédicat de la relative est la tête, Charilaus nsubj:outer, fuit cop:outer*
- `cop-02d` *hoc est quod bonum est*
    - *hoc* : tête *bonum*, `nsubj:outer`
    - *est* : tête *bonum*, `cop:outer`
    - *bonum* : racine
    - *l'attribut est une relative qui a sa propre copule : deux sum, l'un cop:outer, l'autre cop*
- `cop-02e` *uiuere est cogitare*
    - *uiuere* : tête *cogitare*, `csubj:outer`
    - *est* : tête *cogitare*, `cop:outer`
    - *cogitare* : racine
    - *infinitif sujet, infinitif attribut*

#### COP-3

[COP-3](phaenomena/copula.md#regle) : *sum* auxiliaire.

- `cop-03a` *urbs capta est*
    - *est* : tête *capta*, `aux:pass`, `AUX`
- `cop-03b` *Cicero locutus est*
    - *est* : tête *locutus*, `aux`
    - *parfait d'un déponent : aux, et non aux:pass*
- `cop-03c` *facturus est*
    - *est* : tête *facturus*, `aux`
    - *futur périphrastique actif : aux*
- `cop-03d` *Romae occisus est*
    - *Romae* : tête *occisus*, `obl:lmod`
    - *occisus* : racine, `VERB`
    - *est* : tête *occisus*, `aux:pass`, `AUX`
    - *sum auxiliaire avec un lieu : le participe est la tête, le lieu son circonstant*
- `aci-01b` *scio urbem captam esse*
    - *esse* : tête *captam*, `aux:pass`
    - *infinitif passif : l'accusatif est nsubj:pass*
- `ger-05` *mihi legendus est liber*
    - *est* : tête *legendus*, `aux:pass`
    - *périphrase obligative : l'adjectif verbal tête, sum aux:pass, datif d'agent obl:agent*
- `ld-04b` *porta a seruo aperta est*
    - *aperta* : racine
    - *même mot avec un agent (test 3) : lemme du verbe*

#### COP-4

[COP-4](phaenomena/copula.md#regle) : Seul *sum* est copule.

- `cop-04a` *consul fit*
    - *consul* : tête *fit*, `xcomp`
    - *fit* : racine, `VERB`, lemme *fio*
    - *fio n'est pas copule : verbe plein, attribut xcomp*
- `cop-04b` *Marcus uidetur sapiens*
    - *uidetur* : `VERB`
    - *sapiens* : tête *uidetur*, `xcomp`
    - *uideor : verbe plein, attribut xcomp*
- `cop-04c` *animus manet tranquillus*
    - *manet* : `VERB`
- `cop-04d` *Romulus appellatur rex*
    - *appellatur* : `VERB`
    - *appellor : verbe plein, attribut xcomp*

#### COP-5

[COP-5](phaenomena/copula.md#regle) : Nom propre avec *nomen est* (*nomen mihi est Phronesium*, *cui Veterum nomen est*) : le nom donné est le prédicat, donc la tête, qu'il s'accorde avec *nomen* (nominatif), avec la personne (datif) ou qu'il soit au génitif.

- `cop-05a` *nomen mihi Phronesium est*
    - *nomen* : tête *Phronesium*, `nsubj`
    - *Phronesium* : racine
    - *le nom donné est le prédicat, même accordé avec la personne au datif*
- `cop-05b` *Gelasimo nomen mi indidit pater*
    - *Gelasimo* : tête *indidit*, `xcomp`
    - *nomen* : tête *indidit*, `obj`
    - *nomen indo : nomen obj, le nom donné xcomp*

#### COP-6

[COP-6](phaenomena/copula.md#regle) : Phrases clivées : *sum* relie un terme et une proposition.

- `cop-06a` *Charilaus fuit qui ad Publilium uenit*
    - *Charilaus* : tête *uenit*, `nsubj:outer`
    - *uenit* : racine
    - *clivée à terme défini : le prédicat de la relative est la tête, Charilaus nsubj:outer, fuit cop:outer*
- `cop-06b` *non temere est quod coruos cantat*
    - *temere* : racine
    - *est* : tête *temere*, `cop`
    - *quod* : tête *cantat*, `mark`
    - *cantat* : tête *temere*, `csubj`
    - *adverbe mis en relief : non temere est quod*
- `cop-06e` *quis est qui me uocat*
    - *quis* : racine
    - *est* : tête *quis*, `cop`
    - *uocat* : tête *quis*, `csubj:relcl`
    - *terme interrogatif : il est le prédicat, la relative est sujet*
- `cop-06f` *quid est quod rides*
    - *quid* : racine
    - *quod* : tête *rides*, `obl`
    - *rides* : tête *quid*, `csubj:relcl`
    - *quid est quod causal : quid prédicat, quod accusatif adverbial*

#### COP-7

[COP-7](phaenomena/copula.md#regle) : *sum* + participe.

- `ld-04m` *porta aperta est*
    - *aperta* : racine, `ADJ`
    - *est* : tête *aperta*, `cop`
    - *sum ne décide pas : le participe ADJ par défaut est attribut (test 6)*
- `cop-07a` *milites bibentes sunt*
    - *bibentes* : racine
    - *sunt* : tête *bibentes*, `aux`
    - *sum + participe présent verbal : aux*
- `cop-07c` *dices deceptum fore*
    - *fore* : tête *deceptum*, `aux:pass`
    - *fore + participe parfait : infinitif futur antérieur (Pl. St. 610 ; I, § 7.75)*

### Ablatif absolu

[Ablatif absolu](phaenomena/ablativus-absolutus.md#regle)

#### ABS-1

[ABS-1](phaenomena/ablativus-absolutus.md#regle) : Le prédicat de l'ablatif absolu est la tête du groupe.

- `abs-01a` *urbe capta, Caesar ad castra rediit*
    - *capta* : tête *rediit*, `advcl:abs`
    - *participe passif : nom nsubj:pass, participe advcl:abs du prédicat principal*
- `abs-01b` *Caesare duce Galli uicti sunt*
    - *duce* : tête *uicti*, `advcl:abs`
    - *nom prédicat d'un ablatif absolu : le nom prédicat est tête, l'autre nsubj*
- `abs-01c` *Hannibale uiuo Romani timebant*
    - *uiuo* : tête *timebant*, `advcl:abs`
    - *adjectif prédicat d'un ablatif absolu*
- `abs-01d` *me consule res floruit*
    - *consule* : tête *floruit*, `advcl:abs`
    - *pronom personnel + nom : me consule*
- `abs-02b` *duce profecto milites fugerunt*
    - *profecto* : tête *fugerunt*, `advcl:abs`
    - *participe parfait d'un déponent : nom nsubj*
- `np-06b` *M. Messala M. Pisone consulibus uenit*
    - *consulibus* : tête *uenit*, `advcl:abs`
    - *date consulaire : ablatif absolu, consulibus tête, les consuls nsubj coordonnés*

#### ABS-2

[ABS-2](phaenomena/ablativus-absolutus.md#regle) : Le nom à l'ablatif est le sujet de ce prédicat.

- `abs-01a` *urbe capta, Caesar ad castra rediit*
    - *urbe* : tête *capta*, `nsubj:pass`
    - *participe passif : nom nsubj:pass, participe advcl:abs du prédicat principal*
- `abs-01b` *Caesare duce Galli uicti sunt*
    - *Caesare* : tête *duce*, `nsubj`
    - *nom prédicat d'un ablatif absolu : le nom prédicat est tête, l'autre nsubj*
- `abs-01c` *Hannibale uiuo Romani timebant*
    - *Hannibale* : tête *uiuo*, `nsubj`
    - *adjectif prédicat d'un ablatif absolu*
- `abs-01d` *me consule res floruit*
    - *me* : tête *consule*, `nsubj`
    - *pronom personnel + nom : me consule*
- `abs-02a` *regnante Augusto natus est*
    - *Augusto* : tête *regnante*, `nsubj`
    - *participe présent actif : nom nsubj, non nsubj:pass*
- `abs-02b` *duce profecto milites fugerunt*
    - *duce* : tête *profecto*, `nsubj`
    - *participe parfait d'un déponent : nom nsubj*
- `abs-04a` *uisa stella, magi gauisi sunt*
    - *stella* : tête *uisa*, `nsubj:pass`
    - *accusatif absolu (latin tardif)*
- `abs-04b` *dicentis eius omnes tacuerunt*
    - *eius* : tête *dicentis*, `nsubj`
    - *génitif absolu*

#### ABS-3

[ABS-3](phaenomena/ablativus-absolutus.md#regle) : Un participe à l'ablatif sans nom (*audito*, *comperto*, *cognito quod…*) est encore `advcl:abs`.

- `abs-03` *audito eum Romam uenisse, profectus est*
    - *audito* : tête *profectus*, `advcl:abs`
    - *uenisse* : tête *audito*, `csubj:pass`
    - *participe sans nom : la proposition qui en dépend est son sujet csubj:pass*
- `abs-03b` *cognito quod aberat, redierunt*
    - *cognito* : tête *redierunt*, `advcl:abs`
    - *aberat* : tête *cognito*, `csubj:pass`
    - *cognito quod : participe à l'ablatif sans nom, advcl:abs ; la proposition en quod est son csubj:pass*

#### ABS-4

[ABS-4](phaenomena/ablativus-absolutus.md#regle) : Le nominatif absolu et l'accusatif absolu (Pinkster II, § 16.95 et § 16.97) suivent les mêmes règles, avec `advcl:abs`.

- `abs-04a` *uisa stella, magi gauisi sunt*
    - *uisa* : tête *gauisi*, `advcl:abs`
    - *accusatif absolu (latin tardif)*
- `abs-04b` *dicentis eius omnes tacuerunt*
    - *dicentis* : tête *tacuerunt*, `advcl:abs`
    - *génitif absolu*

#### ABS-5

[ABS-5](phaenomena/ablativus-absolutus.md#regle) : Le relatif de liaison dans un ablatif absolu (*quibus rebus cognitis*) garde sa fonction de sujet (`nsubj:pass` de *cognitis*).

- `abs-05` *quibus rebus cognitis Caesar profectus est*
    - *rebus* : tête *cognitis*, `nsubj:pass`
    - *cognitis* : tête *profectus*, `advcl:abs`
    - *relatif de liaison dans un ablatif absolu : nsubj:pass, la proposition est racine*
- `abs-05b` *qua re audita fugerunt*
    - *re* : tête *audita*, `nsubj:pass`
    - *audita* : tête *fugerunt*, `advcl:abs`
    - *fugerunt* : racine
    - *relatif de liaison au singulier dans un ablatif absolu*

#### ABS-6

[ABS-6](phaenomena/ablativus-absolutus.md#regle) : Subordonnant dans l'ablatif absolu (*quasi re bene gesta*, *nisi munitis castris*, *quamuis repugnante populo*) : il est `mark` du prédicat, comme devant un verbe fini, et le groupe reste `advcl:abs`, puisque ce sous-type dépend de la forme ([GEN-6](phaenomena/principia.md#regle)).

- `abs-06a` *quasi re bene gesta abeunt*
    - *quasi* : tête *gesta*, `mark`
    - *gesta* : tête *abeunt*, `advcl:abs`
    - *quasi dans un ablatif absolu : advcl:abs, non advcl:cmp*

### Proposition infinitive

[Proposition infinitive](phaenomena/accusativus-cum-infinitivo.md#regle)

#### ACI-1

[ACI-1](phaenomena/accusativus-cum-infinitivo.md#regle) : La proposition infinitive (accusatif + infinitif) a pour tête l'infinitif.

- `aci-01a` *dico Caesarem uenisse*
    - *Caesarem* : tête *uenisse*, `nsubj`
    - *uenisse* : tête *dico*, `ccomp`
    - *infinitive objet : infinitif ccomp, accusatif nsubj*
- `aci-01b` *scio urbem captam esse*
    - *urbem* : tête *captam*, `nsubj:pass`
    - *captam* : tête *scio*, `ccomp`
    - *infinitif passif : l'accusatif est nsubj:pass*
- `aci-01c` *necesse est te abire*
    - *abire* : tête *necesse*, `csubj`
    - *infinitive sujet de necesse est : csubj*
- `aci-01d` *traditur Romulum urbem condidisse*
    - *Romulum* : tête *condidisse*, `nsubj`
    - *condidisse* : tête *traditur*, `csubj:pass`
    - *infinitive sujet d'un verbe passif : csubj:pass*
- `aci-03c` *iubet abire*
    - *abire* : tête *iubet*, `ccomp`
    - *iubeo sans accusatif : infinitive ccomp*
- `qq-03d` *illud scio, te errare*
    - *te* : tête *errare*, `nsubj`
    - *illud… te errare : l'infinitive développe illud, acl de illud*

#### ACI-2

[ACI-2](phaenomena/accusativus-cum-infinitivo.md#regle) : Un infinitif sans sujet propre, dont le sujet est celui du verbe principal (*possum*, *uolo* sans accusatif, *incipio*, *debeo*, *statuo*), est `xcomp`.

- `aci-02a` *uincere possum*
    - *uincere* : tête *possum*, `xcomp`
    - *infinitif sans sujet propre : xcomp*
- `aci-02b` *legere incipit*
    - *legere* : tête *incipit*, `xcomp`
- `aci-02c` *uolo abire*
    - *abire* : tête *uolo*, `xcomp`
    - *uolo sans accusatif : xcomp*
- `neg-09a` *noli abire*
    - *abire* : tête *noli*, `xcomp`
    - *noli + infinitif : nolo VERB, l'infinitif xcomp*

#### ACI-3

[ACI-3](phaenomena/accusativus-cum-infinitivo.md#regle) : Verbes d'ordre et de permission.

- `aci-02c` *uolo abire*
    - *abire* : tête *uolo*, `xcomp`
    - *uolo sans accusatif : xcomp*
- `aci-03a` *iubet eos castra munire*
    - *eos* : tête *iubet*, `obj`
    - *munire* : tête *iubet*, `xcomp`
    - *iubeo + accusatif + infinitif actif : obj + xcomp*
- `aci-03b` *pontem rescindi iubet*
    - *pontem* : tête *rescindi*, `nsubj:pass`
    - *rescindi* : tête *iubet*, `ccomp`
    - *iubeo + infinitif passif : infinitive ccomp*
- `aci-03c` *iubet abire*
    - *abire* : tête *iubet*, `ccomp`
    - *iubeo sans accusatif : infinitive ccomp*
- `aci-03d` *hostes cogit cedere*
    - *hostes* : tête *cogit*, `obj`
    - *cedere* : tête *cogit*, `xcomp`
    - *cogo : toujours obj + xcomp*
- `aci-03e` *patior te abire*
    - *te* : tête *abire*, `nsubj`
    - *abire* : tête *patior*, `ccomp`
    - *patior + accusatif : infinitive ccomp*
- `aci-03f` *uolo te uenire*
    - *te* : tête *uenire*, `nsubj`
    - *uenire* : tête *uolo*, `ccomp`
    - *uolo + accusatif + infinitif : infinitive ccomp*

#### ACI-4

[ACI-4](phaenomena/accusativus-cum-infinitivo.md#regle) : Nominatif + infinitif (*dicitur esse*, *uidetur fecisse*) : le nominatif est le sujet du verbe principal (`nsubj:pass` de *dicitur*, `nsubj` de *uidetur*), et l'infinitif est `xcomp`.

- `aci-04a` *Homerus dicitur caecus fuisse*
    - *Homerus* : tête *dicitur*, `nsubj:pass`
    - *caecus* : tête *dicitur*, `xcomp`
    - *nominatif + infinitif avec dicitur : nsubj:pass du verbe principal, infinitif xcomp*
- `aci-04b` *Marcus uidetur errasse*
    - *Marcus* : tête *uidetur*, `nsubj`
    - *errasse* : tête *uidetur*, `xcomp`
    - *uidetur + infinitif : nominatif nsubj, infinitif xcomp*

#### ACI-5

[ACI-5](phaenomena/accusativus-cum-infinitivo.md#regle) : Un infinitif racine reste racine : discours indirect continu, infinitif de narration, infinitif d'ordre.

- `aci-05` *hostes instare*
    - *hostes* : tête *instare*, `nsubj`
    - *instare* : racine
    - *infinitif de narration : racine, le sujet reste nsubj*
- `aci-05b` *ego illum sequi*
    - *ego* : tête *sequi*, `nsubj`
    - *sequi* : racine
    - *infinitif de narration : racine, sujet au nominatif nsubj*

#### ACI-6

[ACI-6](phaenomena/accusativus-cum-infinitivo.md#regle) : Infinitif de but, après un verbe de mouvement ou après *do*, *ministro* (*abiit uisere*, *bibere da*, *aurum arcessere ibit*) : il est `advcl` du verbe, comme le supin ([SUP-2](phaenomena/supinum.md#regle)), et non `xcomp`.

- `aci-06a` *abiit aedem uisere*
    - *uisere* : tête *abiit*, `advcl`
    - *infinitif de but*

### Gérondif et adjectif verbal

[Gérondif et adjectif verbal](phaenomena/gerundium-gerundivum.md#regle)

#### GER-1

[GER-1](phaenomena/gerundium-gerundivum.md#regle) : Gérondif et adjectif verbal sont `VERB`, sous le lemme du verbe.

- `ger-01a` *ad pugnandum uenerunt*
    - *pugnandum* : `VERB`, lemme *pugno*, traits `VerbForm=Ger|Case=Acc`
    - *gérondif après ad : VERB, VerbForm=Ger, ad mark, groupe advcl*
- `ger-01b` *cupiditas agros uastandi*
    - *uastandi* : `VERB`, lemme *vasto*, traits `VerbForm=Ger|Case=Gen`
    - *gérondif complément de nom avec objet : acl, l'objet reste obj*
- `ger-02a` *ad pacem petendam uenerunt*
    - *petendam* : `VERB`, traits `VerbForm=Gdv|Case=Acc|Gender=Fem`
    - *adjectif verbal accordé : tête du groupe, le nom nsubj:pass, ad mark*

#### GER-2

[GER-2](phaenomena/gerundium-gerundivum.md#regle) : L'adjectif verbal accordé à un nom forme une proposition « dominante » dont il est la tête (*ad pacem petendam* : *petendam* tête).

- `ger-02a` *ad pacem petendam uenerunt*
    - *pacem* : tête *petendam*, `nsubj:pass`
    - *petendam* : tête *uenerunt*, `advcl`
    - *adjectif verbal accordé : tête du groupe, le nom nsubj:pass, ad mark*
- `ger-02b` *pacis petendae causa uenerunt*
    - *pacis* : tête *petendae*, `nsubj:pass`
    - *petendae* : tête *causa*, `acl`
    - *génitif + causa : le groupe est acl de causa (GER-4 l'emporte sur le nmod de PRE-3, GEN-1), le nom nsubj:pass*
- `ger-02c` *decemuiri legibus scribundis*
    - *legibus* : tête *scribundis*, `nsubj:pass`
    - *scribundis* : tête *decemuiri*, `acl`
    - *datif : l'adjectif verbal est tête*
- `ger-04d` *agris colendis praeest*
    - *agris* : tête *colendis*, `nsubj:pass`
    - *argument au datif : le nom est le sujet propre de l'adjectif verbal, donc ccomp (Cic. Dom. 20 ; II, § 15.141)*
- `gen-11b` *cupidus urbis uidendae est*
    - *urbis* : tête *uidendae*, `nsubj:pass`
    - *l'adjectif verbal a son propre sujet : ccomp de l'adjectif, et non xcomp*

#### GER-3

[GER-3](phaenomena/gerundium-gerundivum.md#regle) : Une préposition qui introduit un gérondif ou un adjectif verbal (*ad*, *in*, *de*, *ob*) est `mark` de la forme en *-nd-*.

- `ger-01a` *ad pugnandum uenerunt*
    - *ad* : tête *pugnandum*, `mark`
    - *gérondif après ad : VERB, VerbForm=Ger, ad mark, groupe advcl*
- `ger-01b` *cupiditas agros uastandi*
    - *agros* : tête *uastandi*, `obj`
    - *gérondif complément de nom avec objet : acl, l'objet reste obj*
- `ger-02a` *ad pacem petendam uenerunt*
    - *ad* : tête *petendam*, `mark`
    - *adjectif verbal accordé : tête du groupe, le nom nsubj:pass, ad mark*
- `pre-07g` *parati ad pugnandum erant*
    - *ad* : tête *pugnandum*, `mark`
    - *gérondif exigé par un adjectif, sous une préposition : sans sujet propre, donc xcomp ; ad mark*

#### GER-4

[GER-4](phaenomena/gerundium-gerundivum.md#regle) : Relation du groupe dans la phrase :

- `ger-01a` *ad pugnandum uenerunt*
    - *pugnandum* : tête *uenerunt*, `advcl`
    - *gérondif après ad : VERB, VerbForm=Ger, ad mark, groupe advcl*
- `ger-01b` *cupiditas agros uastandi*
    - *uastandi* : tête *cupiditas*, `acl`
    - *gérondif complément de nom avec objet : acl, l'objet reste obj*
- `ger-02a` *ad pacem petendam uenerunt*
    - *petendam* : tête *uenerunt*, `advcl`
    - *adjectif verbal accordé : tête du groupe, le nom nsubj:pass, ad mark*
- `ger-02b` *pacis petendae causa uenerunt*
    - *petendae* : tête *causa*, `acl`
    - *génitif + causa : le groupe est acl de causa (GER-4 l'emporte sur le nmod de PRE-3, GEN-1), le nom nsubj:pass*
- `ger-04a` *cupidus uidendi*
    - *uidendi* : tête *cupidus*, `xcomp`
    - *gérondif complément d'un adjectif : xcomp*
- `ger-04b` *curat pontem faciendum*
    - *pontem* : tête *curat*, `obj`
    - *faciendum* : tête *curat*, `xcomp`
    - *argument d'un verbe : xcomp, l'objet du verbe en obj*
- `ger-04c` *ars dicendi*
    - *dicendi* : tête *ars*, `acl`
    - *gérondif complément de nom sans objet : acl*
- `gen-01a` *auxilii petendi causa uenerunt*
    - *petendi* : tête *causa*, `acl`
    - *règle de la construction contre règle générale : GER-4 (acl de causa) l'emporte sur le nmod de PRE-3*
- `ger-04d` *agris colendis praeest*
    - *colendis* : tête *praeest*, `ccomp`
    - *argument au datif : le nom est le sujet propre de l'adjectif verbal, donc ccomp (Cic. Dom. 20 ; II, § 15.141)*
- `gen-11b` *cupidus urbis uidendae est*
    - *uidendae* : tête *cupidus*, `ccomp`
    - *l'adjectif verbal a son propre sujet : ccomp de l'adjectif, et non xcomp*
- `pre-07g` *parati ad pugnandum erant*
    - *pugnandum* : tête *parati*, `xcomp`
    - *gérondif exigé par un adjectif, sous une préposition : sans sujet propre, donc xcomp ; ad mark*

#### GER-5

[GER-5](phaenomena/gerundium-gerundivum.md#regle) : Périphrase obligative (*delenda est Carthago*) : l'adjectif verbal est tête, *sum* est `aux:pass` ([COP-3](phaenomena/copula.md#regle)).

- `ger-05` *mihi legendus est liber*
    - *mihi* : tête *legendus*, `obl:agent`
    - *legendus* : racine
    - *est* : tête *legendus*, `aux:pass`
    - *périphrase obligative : l'adjectif verbal tête, sum aux:pass, datif d'agent obl:agent*
- `ger-05b` *eundum est*
    - *eundum* : racine, `VERB`
    - *est* : tête *eundum*, `aux:pass`
    - *périphrase obligative impersonnelle : l'adjectif verbal tête, sum aux:pass, pas de sujet*

#### GER-6

[GER-6](phaenomena/gerundium-gerundivum.md#regle) : Dans deux emplois, l'adjectif verbal accordé n'est pas la tête du groupe : le nom garde sa relation dans la phrase.

- `ger-06a` *libros legendos misit*
    - *libros* : tête *misit*, `obj`
    - *legendos* : tête *misit*, `advcl:pred`
    - *adjectif verbal prédicatif : advcl:pred du verbe, le nom reste obj (II, § 21.9)*
- `ger-06b` *uirum laudandum uidi*
    - *uirum* : tête *uidi*, `obj`
    - *laudandum* : tête *uirum*, `acl`
    - *adjectif verbal épithète, au sens de « digne de » : acl du nom (I, § 11.44)*
- `ger-06c` *res publica mihi traditur sustinenda*
    - *sustinenda* : tête *traditur*, `advcl:pred`
    - *au passif, l'adjectif verbal prédicatif s'accorde avec le sujet (Cic. Mur. 3 ; II, § 21.9)*

#### GER-7

[GER-7](phaenomena/gerundium-gerundivum.md#regle) : Forme en *-ndum est* impersonnelle avec un objet à l'accusatif (*agitandum est uigilias*, *aeternas poenas timendum est*) : la forme en *-ndum* est la tête, *est* est `aux:pass` (GER-5), et l'accusatif est `obj`.

- `ger-07a` *agitandum est uigilias*
    - *est* : tête *agitandum*, `aux:pass`
    - *uigilias* : tête *agitandum*, `obj`
    - *agitandum est + accusatif*

#### GER-8

[GER-8](phaenomena/gerundium-gerundivum.md#regle) : Nom au génitif auprès d'un gérondif au génitif qui ne s'accorde pas avec lui (*lucis tuendi copia*, *eius uidendi cupidus*) : le gérondif suit GER-4 (`acl` du nom, `xcomp` de l'adjectif), et le génitif dépend du même nom ou adjectif, en `nmod` ou `obl:arg`.

- `ger-08a` *lucis das tuendi copiam*
    - *lucis* : tête *copiam*, `nmod`
    - *tuendi* : tête *copiam*, `acl`
    - *lucis tuendi copia : lucis dépend du nom*

### Coordination par *-que*

[Coordination par *-que*](phaenomena/coordinatio.md#regle)

#### CO-1

[CO-1](phaenomena/coordinatio.md#regle) : Le premier conjoint est la tête de la coordination.

- `co-01` *Caesar et Pompeius uenerunt*
    - *Caesar* : tête *uenerunt*, `nsubj`
    - *Pompeius* : tête *Caesar*, `conj`
- `co-02a` *pugnant magnoque animo uincunt*
    - *uincunt* : tête *pugnant*, `conj`
    - *-que dépend de la tête du conjoint qu'il introduit, non de son hôte*
- `co-05a` *ueni, uidi, uici*
    - *uici* : tête *ueni*, `conj`
    - *conjoints juxtaposés sur le même plan : conj (CO-5)*
- `co-06a` *non solum Romae sed etiam Athenis*
    - *Athenis* : tête *Romae*, `conj`
    - *non solum… sed etiam : coordination ; solum dépend du premier terme, qui le suit, et non de solum (FOC-5)*

#### CO-2

[CO-2](phaenomena/coordinatio.md#regle) : Une conjonction de coordination (`CCONJ`, `cc`) dépend de la tête du conjoint qu'elle introduit, et non du mot auquel elle est attachée.

- `co-01` *Caesar et Pompeius uenerunt*
    - *et* : tête *Pompeius*, `cc`, `CCONJ`
- `co-02a` *pugnant magnoque animo uincunt*
    - *que* : tête *uincunt*, `cc`, `CCONJ`
    - *-que dépend de la tête du conjoint qu'il introduit, non de son hôte*
- `co-02b` *arma uirumque cano*
    - *que* : tête *uirum*, `cc`
    - *uirumque : -que sur l'hôte même du conjoint*
- `co-02c` *et Caesar et Pompeius uenerunt*
    - *et* : tête *Caesar*, `cc`
    - *et* : tête *Pompeius*, `cc`
    - *et… et : chaque conjonction dépend de son propre conjoint, la première comprise ; la première n'est pas focalisante (FOC, test 2)*
- `co-02d` *nec uenit nec scripsit*
    - *nec* : tête *uenit*, `cc`
    - *nec… nec : chaque nec est cc de son conjoint ; nec n'est pas découpé, lemme neque*
- `co-02e` *pater materue ueniet*
    - *ue* : tête *mater*, `cc`
    - *-ue : comme -que*

#### CO-3

[CO-3](phaenomena/coordinatio.md#regle) : *-que*, *-ue* et *-ne* forment avec leur hôte un mot multi-token (`4-5 uirumque` → `uirum` + `que`).

- `co-02a` *pugnant magnoque animo uincunt*
    - *que* : lemme *que*, découpé dans *magnoque*
    - *-que dépend de la tête du conjoint qu'il introduit, non de son hôte*
- `co-02b` *arma uirumque cano*
    - *que* : découpé dans *uirumque*
    - *uirumque : -que sur l'hôte même du conjoint*
- `co-02d` *nec uenit nec scripsit*
    - *nec* : non découpé
    - *nec… nec : chaque nec est cc de son conjoint ; nec n'est pas découpé, lemme neque*
- `co-02e` *pater materue ueniet*
    - *ue* : lemme *ve*, découpé dans *materue*
    - *-ue : comme -que*
- `co-03` *senatus ac populus Romanus decreuerunt*
    - *ac* : non découpé
    - *atque reste un seul mot ; ac a pour lemme atque*

#### CO-4

[CO-4](phaenomena/coordinatio.md#regle) : Un dépendant commun à tous les conjoints dépend du premier conjoint, quelle que soit sa place, même s'il suit le dernier conjoint (*nutrit et fouet eam* : *eam* → *nutrit*).

- `gen-04b` *hodie legit et scribit*
    - *hodie* : tête *legit*, `advmod:tmod`
    - *dépendant commun à deux conjoints : CO-4, le premier conjoint*
- `co-04` *Caesar uenit et uicit*
    - *Caesar* : tête *uenit*, `nsubj`
    - *sujet commun aux deux conjoints : il dépend du premier*
- `co-04b` *Marcus legit et Gaius scribit*
    - *Gaius* : tête *scribit*, `nsubj`
    - *dépendant propre au second conjoint : il dépend de ce conjoint*
- `pre-08b` *in urbe et agris uiuunt*
    - *in* : tête *urbe*, `case`
    - *préposition non répétée : elle ne dépend que du premier conjoint*
- `co-09a` *bellum indixit aut intulit*
    - *bellum* : tête *indixit*, `obj`
    - *argument partagé : arbre de base CO-4, DEPS avec la relation à chaque conjoint*
- `co-04c` *nutrit et fouet eam*
    - *eam* : tête *nutrit*, `obj`
    - *dépendant commun placé après le dernier conjoint : il dépend du premier*

#### CO-5

[CO-5](phaenomena/coordinatio.md#regle) : Les conjoints juxtaposés sans conjonction sont aussi `conj`, à condition d'avoir la même fonction, d'être sur le même plan et de ne pas désigner la même chose (*ueni, uidi, uici*).

- `co-05a` *ueni, uidi, uici*
    - *uidi* : tête *ueni*, `conj`
    - *uici* : tête *ueni*, `conj`
    - *conjoints juxtaposés sur le même plan : conj (CO-5)*
- `co-05b` *nihil timeo: innocens sum*
    - *innocens* : tête *timeo*, `parataxis`
    - *proposition juxtaposée explicative : parataxis (CO-5) ; le lien serait nam, non et (Pinkster § 24.47)*
- `co-05c` *nolo uictimas; agninis extis placari uolo*
    - *uolo* : tête *nolo*, `conj`
    - *asyndète adversative : on rétablirait sed, un coordonnant : conj (Pinkster § 24.47, ex. f)*
- `rel-04b` *Caesar uenit; quem uidi.*
    - *uidi* : tête *uenit*, `conj`
    - *relatif de liaison après un point-virgule : la phrase continue, conj (qui = et is ; II, § 18.28)*
- `or-01e` *tum Scipio: ueniam*
    - *ueniam* : tête *Scipio*, `parataxis`
    - *verbe de parole absent : Scipio promu, le discours en parataxis (Cic. rep. 1.14 ; II, § 14.25, 19.67)*

#### CO-6

[CO-6](phaenomena/coordinatio.md#regle) : Les couples *non solum… sed etiam*, *cum… tum* et *et… et* sont des coordinations.

- `co-06a` *non solum Romae sed etiam Athenis*
    - *non* : `advmod:neg`
    - *solum* : `advmod:emph`, `ADV`
    - *sed* : tête *Athenis*, `cc`
    - *etiam* : `advmod:emph`, `ADV`
    - *Athenis* : tête *Romae*, `conj`
    - *non solum… sed etiam : coordination ; solum dépend du premier terme, qui le suit, et non de solum (FOC-5)*
- `co-06b` *cum in pace tum in bello fortis fuit*
    - *cum* : tête *pace*, `cc`, `CCONJ`
    - *tum* : tête *bello*, `cc`, `CCONJ`
    - *bello* : tête *pace*, `conj`
    - *cum… tum : chaque élément est cc de son conjoint*

#### CO-7

[CO-7](phaenomena/coordinatio.md#regle) : Coordination épitactique, c'est-à-dire une précision ajoutée par un coordonnant sans conjoint correspondant dans ce qui précède (*multa euenient, et merito meo* ; *prohibiti estis, et prohibiti summa cum iniuria* ; *ueteranos tueri debeo, sed eos quibus sanitas est* ; *idque*, *et quidem*).

- `co-07` *multa euenient, et merito meo*
    - *et* : tête *merito*, `cc`
    - *merito* : tête *euenient*, `conj:expl`
    - *coordination épitactique : la précision est conj:expl de ce qu'elle précise, le coordonnant son cc*
- `co-07b` *ueteranos tueri debeo, sed eos quibus sanitas est*
    - *sed* : tête *eos*, `cc`
    - *eos* : tête *ueteranos*, `conj:expl`
    - *précision sans verbe introduite par sed : conj:expl de la tête précisée*

#### CO-8

[CO-8](phaenomena/coordinatio.md#regle) : Un mot répété à la suite sans coordonnant pour l'insistance (*iam iam*, *ego ego*, *i i*) : la répétition dépend du premier mot en `flat:redup`.

- `co-08a` *iam iam uenit*
    - *iam* : tête *iam*, `flat:redup`
    - *répétition d'insistance sans coordonnant : flat:redup du premier*
- `co-08b` *magis magisque crescit*
    - *magis* : tête *magis*, `conj`
    - *que* : tête *magis*, `cc`
    - *répétition avec coordonnant : coordination ordinaire*

#### CO-9

[CO-9](phaenomena/coordinatio.md#regle) : Un argument partagé par des prédicats coordonnés est noté dans la couche enrichie (colonne `DEPS`).

- `co-09a` *bellum indixit aut intulit*
    - *bellum* : tête *indixit*, `obj`, DEPS `2:obj|4:obj`
    - *indixit* : DEPS `0:root`
    - *argument partagé : arbre de base CO-4, DEPS avec la relation à chaque conjoint*
- `co-09b` *accepit panem et benedixit*
    - *panem* : tête *accepit*, `obj`, MISC `Doubt=Yes`
    - *partage douteux : la référence ne propage pas (défaut de CO-9), l'autre lecture est un arbre alternatif*
- `co-09b~b` *accepit panem et benedixit* — arbre alternatif de `co-09b`
    - *panem* : tête *accepit*, `obj`, MISC `Doubt=Yes`, DEPS `1:obj|4:obj`
    - *l'arbre alternatif ne diffère que par DEPS*

#### CO-10

[CO-10](phaenomena/coordinatio.md#regle) : Les conjoints n'ont pas à être de même catégorie.

- `co-10a` *recte atque ordine fecerunt*
    - *ordine* : tête *recte*, `conj`
    - *adverbe et nom coordonnés : même fonction, catégories différentes (Pinkster 1972, § 7.3.1.1)*
- `co-10b` *in urbe et extra sepulti sunt*
    - *extra* : tête *urbe*, `conj`
    - *in urbe et extra : extra sans régime est un adverbe, conj du nom (Pinkster 1972, § 9.1)*
- `oc-07` *semper parce ac duriter se habet*
    - *duriter* : tête *parce*, `conj`
    - *se habere + adverbe : advmod, pas attribut de l'objet (Pinkster 1972, § 6.1.2.2)*

#### CO-11

[CO-11](phaenomena/coordinatio.md#regle) : Coordination à étages : un groupe de conjoints est lui-même coordonné à un autre terme (*peditesque equitesque et classis*, *ferro ignique uel fame*, *a et b, aut c et d*).

- `co-11a` *ferro ignique uel fame perit*
    - *igni* : tête *ferro*, `conj`
    - *fame* : tête *ferro*, `conj`
    - *deux étages : (ferro ignique) uel fame*
- `co-11b` *arma aut equos uirosque quaerit*
    - *equos* : tête *arma*, `conj`
    - *uiros* : tête *equos*, `conj`
    - *deux étages : arma, puis (equos uirosque)*

#### CO-12

[CO-12](phaenomena/coordinatio.md#regle) : *nedum* « encore moins, sans parler de » est un coordonnant entre deux termes ou deux propositions : `CCONJ` `cc` du second, qui est `conj` du premier (*satrapa numquam sufferre queat, nedum tu possis*, *in uestitu, nedum in uita*).

- `co-12a` *satrapa non sufferat nedum tu possis*
    - *nedum* : tête *possis*, `cc`, `CCONJ`
    - *possis* : tête *sufferat*, `conj`
    - *nedum coordonnant*

#### CO-13

[CO-13](phaenomena/coordinatio.md#regle) : Coordination de fonctions différentes.

- `co-13a` *quo tempore aut qua in re fecit*
    - *re* : tête *tempore*, `conj`
    - *temps et lieu coordonnés*

#### CO-14

[CO-14](phaenomena/coordinatio.md#regle) : *ut… ita* (*sic*) entre deux constituants de même fonction, sans verbe propre au membre en *ut* (*Dolabellam ut Tarsenses ita Laodiceni arcessierunt*), est une coordination, comme *tam… quam* ([COR-5](phaenomena/correlatiuae.md#regle)).

- `co-14a` *ut Tarsenses ita Laodiceni ueniunt*
    - *ut* : tête *Tarsenses*, `cc`, `CCONJ`
    - *ita* : tête *Laodiceni*, `cc`, `CCONJ`
    - *Laodiceni* : tête *Tarsenses*, `conj`
    - *ut… ita entre deux sujets*

#### CO-15

[CO-15](phaenomena/coordinatio.md#regle) : Figures de coordination.

- `co-15a` *in urbe et in eadem mente permanent*
    - *mente* : tête *urbe*, `conj`
    - *zeugme : un seul verbe pour deux compléments de sens différent*
- `co-15b` *molem et montes imposuit*
    - *montes* : tête *molem*, `conj`
    - *hendiadyin : deux noms coordonnés, non nmod*

### Proposition sans verbe

[Proposition sans verbe](phaenomena/sine-verbo.md#regle)

#### SV-1

[SV-1](phaenomena/sine-verbo.md#regle) : Une proposition sans verbe ni copule s'analyse comme si *sum* était écrit, et la règle [COP-1](phaenomena/copula.md#regle) en désigne la tête.

- `sv-01a` *omnia praeclara rara*
    - *praeclara* : tête *rara*, `nsubj`
    - *rara* : racine
    - *proposition sans verbe ni copule : le prédicat est tête, sans nœud vide*
- `sv-01b` *Caesar in castris*
    - *Caesar* : tête *castris*, `nsubj`
    - *castris* : racine
    - *prédicat prépositionnel sans copule*
- `sv-01c` *hic Suebiae finis*
    - *hic* : racine, `ADV`
    - *finis* : tête *hic*, `nsubj`
    - *prédicat adverbial sans copule : hic tête, finis sujet*

#### SV-2

[SV-2](phaenomena/sine-verbo.md#regle) : Si le verbe absent est un verbe plein, la règle d'ellipse s'applique (ELL-1).

- `sv-02` *Petrus autem ad eam*
    - *Petrus* : racine
    - *eam* : tête *Petrus*, `orphan`
    - *verbe plein seulement suggéré (« alla ») : ellipse, le sujet est promu*
- `sv-02b` *Marcus uenit, Petrus Romam*
    - *Petrus* : tête *uenit*, `conj`
    - *Romam* : tête *Petrus*, `orphan`
    - *verbe plein écrit dans le membre voisin : le reste promu est conj du premier verbe*

#### SV-3

[SV-3](phaenomena/sine-verbo.md#regle) : Une proposition sans verbe qui ne contient qu'un seul syntagme est la racine de sa phrase, avec ses dépendants.

- `sv-03a` *De bello Gallico*
    - *bello* : racine
    - *titre : un seul syntagme, racine avec ses dépendants*
- `sv-03b` *me miserum*
    - *me* : racine
    - *accusatif d'exclamation*
- `sv-03c` *o tempora*
    - *tempora* : racine
    - *exclamation introduite par o ; o INTJ dépend du nom qui suit (VOC-3)*

#### SV-4

[SV-4](phaenomena/sine-verbo.md#regle) : Réponse d'un seul mot.

- `sv-04a` *minime.*
    - *minime* : racine
    - *réponse d'un seul adverbe*

#### SV-5

[SV-5](phaenomena/sine-verbo.md#regle) : Formules de lettre.

- `sv-05a` *Cicero Bruto salutem*
    - *Cicero* : racine
    - *Bruto* : tête *Cicero*, `orphan`
    - *salutem* : tête *Cicero*, `orphan`
    - *adresse de lettre sans verbe*

### Ellipse du verbe

[Ellipse du verbe](phaenomena/ellipsis.md#regle)

#### ELL-1

[ELL-1](phaenomena/ellipsis.md#regle) : Quand un verbe plein manque, on promeut l'un des restes au rang de tête.

- `sv-02` *Petrus autem ad eam*
    - *Petrus* : racine
    - *eam* : tête *Petrus*, `orphan`
    - *verbe plein seulement suggéré (« alla ») : ellipse, le sujet est promu*
- `ell-01a` *Caesar Gallos uicit, Pompeius Hispanos*
    - *Pompeius* : tête *uicit*, `conj`
    - *Hispanos* : tête *Pompeius*, `orphan`
    - *membre elliptique : le sujet est promu, l'objet en dépend en orphan*
- `ell-01b` *librum patri dedi, epistulam matri*
    - *epistulam* : tête *dedi*, `conj`
    - *matri* : tête *epistulam*, `orphan`
    - *sans sujet, l'objet passe avant le datif exigé*
- `ell-01c` *Romae diu mansit, Athenis breuiter*
    - *Athenis* : tête *mansit*, `conj`
    - *breuiter* : tête *Athenis*, `orphan`
    - *l'obl passe avant l'advmod*
- `ell-01d` *in urbe cenauit, in uilla cum amicis*
    - *uilla* : tête *cenauit*, `conj`
    - *amicis* : tête *uilla*, `orphan`
    - *à rang égal, le reste le plus à gauche est promu*
- `sv-02b` *Marcus uenit, Petrus Romam*
    - *Petrus* : tête *uenit*, `conj`
    - *verbe plein écrit dans le membre voisin : le reste promu est conj du premier verbe*
- `or-01e` *tum Scipio: ueniam*
    - *tum* : tête *Scipio*, `orphan`
    - *Scipio* : racine
    - *verbe de parole absent : Scipio promu, le discours en parataxis (Cic. rep. 1.14 ; II, § 14.25, 19.67)*

#### ELL-2

[ELL-2](phaenomena/ellipsis.md#regle) : L'ordre des membres décide de la structure, non la présence du verbe.

- `ell-02` *alii Romam, alii Athenas profecti sunt*
    - *alii* : racine
    - *Romam* : tête *alii*, `orphan`
    - *profecti* : tête *alii*, `conj`
    - *le verbe n'est écrit que dans le second membre : le premier membre, sans verbe, est la tête*
- `ell-02b` *alii Romam profecti sunt, alii Athenas*
    - *profecti* : racine
    - *alii* : tête *profecti*, `conj`
    - *Athenas* : tête *alii*, `orphan`
    - *verbe dans le premier membre seulement : ordre ordinaire, le second membre est conj*

#### ELL-3

[ELL-3](phaenomena/ellipsis.md#regle) : ELL-1 s'applique aussi hors de la coordination : réponse, phrase isolée, subordonnée de manière (*sicut…*, *ut…*).

- `ell-03` *fecit sicut pater*
    - *pater* : tête *fecit*, `advcl:cmp`
    - *subordonnée de manière sans verbe : ELL-1 hors coordination*
- `ell-03b` *Romam*
    - *Romam* : racine, `PROPN`
    - *réponse sans verbe : le reste est la racine*

#### ELL-4

[ELL-4](phaenomena/ellipsis.md#regle) : Si le verbe absent est *sum*, on applique la règle de la proposition sans verbe ([SV-1](phaenomena/sine-verbo.md#regle)), et non ELL-1.

- `ell-04` *Caesar consul erat, Pompeius praetor*
    - *Pompeius* : tête *praetor*, `nsubj`
    - *praetor* : tête *consul*, `conj`
    - *sum absent dans le second membre : proposition sans verbe, pas d'orphan*
- `ell-04b` *Caesar consul, Pompeius praetor*
    - *consul* : racine
    - *praetor* : tête *consul*, `conj`
    - *sum absent dans les deux membres : proposition sans verbe, le second prédicat conj du premier*

#### ELL-5

[ELL-5](phaenomena/ellipsis.md#regle) : Génitif d'un nom de divinité sans nom tête (*ad Dianae*, *a Vestae*, « au temple de ») ou de propriétaire (*in Quintiliorum*, « dans le domaine de ») : on ne restitue pas *aedem* ([GEN-7](phaenomena/principia.md#regle)).

- `ell-05` *ad Dianae uenit*
    - *Dianae* : tête *uenit*, `obl:lmod`, traits `Case=Gen`
    - *génitif d'un nom de divinité sans aedem : tête du groupe, obl:lmod (Pinkster I, § 11.20)*

### Compléments régis à l'ablatif, au génitif et au datif

[Compléments régis à l'ablatif, au génitif et au datif](phaenomena/obliqui.md#regle)

#### OBQ-1

[OBQ-1](phaenomena/obliqui.md#regle) : Seul l'objet à l'accusatif est `obj`.

- `obq-01a` *gladio utitur*
    - *gladio* : tête *utitur*, `obl:arg`
    - *ablatif exigé : obl:arg*
- `obq-01b` *hostibus parcit*
    - *hostibus* : tête *parcit*, `obl:arg`
    - *datif exigé : obl:arg*
- `obq-01c` *iniuriarum obliuiscitur*
    - *iniuriarum* : tête *obliuiscitur*, `obl:arg`
    - *génitif exigé : obl:arg*
- `obq-01d` *exercitui praeest*
    - *exercitui* : tête *praeest*, `obl:arg`
    - *composé de sum + datif : obl:arg*
- `obq-01e` *librum legit*
    - *librum* : tête *legit*, `obj`
    - *seul l'objet à l'accusatif est obj*
- `sup-02` *legatos mittunt auxilium rogatum*
    - *legatos* : tête *mittunt*, `obj`
    - *les compléments du supin dépendent de lui*
- `gen-05c` *hasta utitur*
    - *hasta* : tête *utitur*, `obl:arg`
    - *utor régit l'ablatif : argument obl:arg*
- `obq-01w` *nauem mercibus onerat*
    - *mercibus* : tête *onerat*, `obl:arg`
    - *troisième argument à l'ablatif (Pl. Men. 25 ; I, § 4.53-4.54)*
- `obq-01x` *furti seruum accusat*
    - *furti* : tête *accusat*, `obl:arg`
    - *chef d'accusation au génitif (I, § 4.63)*

#### OBQ-2

[OBQ-2](phaenomena/obliqui.md#regle) : Le datif du destinataire des verbes à trois places (*do*, *dico*, *mitto*, *promitto*, *ostendo*, *affero*) est `obl:arg`.

- `obq-02` *patri librum dat*
    - *patri* : tête *dat*, `obl:arg`
    - *datif du destinataire : obl:arg, jamais iobj*
- `ord-02` *magnum nobis attulit dolorem*
    - *nobis* : tête *attulit*, `obl:arg`
    - *hyperbate : le mot dépend de sa tête grammaticale, arbre non projectif*
- `obq-02b` *litteras amico misit*
    - *amico* : tête *misit*, `obl:arg`
    - *datif du destinataire de mitto : obl:arg, jamais iobj*
- `ger-06c` *res publica mihi traditur sustinenda*
    - *mihi* : tête *traditur*, `obl:arg`
    - *au passif, l'adjectif verbal prédicatif s'accorde avec le sujet (Cic. Mur. 3 ; II, § 21.9)*

#### OBQ-3

[OBQ-3](phaenomena/obliqui.md#regle) : Le datif libre (intérêt, éthique, jugement) est `obl`.

- `cop-01j` *est mihi liber*
    - *mihi* : racine
    - *datif de possession : le datif est le prédicat, le possédé le sujet*
- `obq-03` *non scholae sed uitae discimus*
    - *scholae* : tête *discimus*, `obl`
    - *datif d'intérêt : obl ; négation locale sur le constituant*
- `obq-03b` *mihi domus Romae est*
    - *mihi* : tête *Romae*, `obl`
    - *datif de possession avec un lieu : le lieu est prédicat, le datif obl*
- `voc-04c` *ecce tibi Sebosus*
    - *tibi* : tête *Sebosus*, `obl`
    - *ecce tibi + nominatif : le nom racine, tibi datif éthique obl (Cic. Att. 2.15.3 ; II, § 22.51)*
- `cop-05a` *nomen mihi Phronesium est*
    - *mihi* : tête *Phronesium*, `obl`
    - *le nom donné est le prédicat, même accordé avec la personne au datif*

#### OBQ-4

[OBQ-4](phaenomena/obliqui.md#regle) : Le complément exigé par un adjectif à deux places est aussi `obl:arg` : *dignus*, *plenus*, *cupidus*, *similis*, *carus*, *aptus*, *memor*, *peritus*.

- `cop-01n` *frater mihi carus est*
    - *mihi* : tête *carus*, `obl:arg`
    - *datif exigé par l'adjectif : l'adjectif est le prédicat, le datif obl:arg*
- `obq-04a` *dignus laude est*
    - *laude* : tête *dignus*, `obl:arg`
    - *complément exigé par un adjectif : obl:arg*
- `obq-04b` *plena timoris erat*
    - *timoris* : tête *plena*, `obl:arg`
- `obq-04c` *filius similis patri est*
    - *patri* : tête *similis*, `obl:arg`
- `obq-04d` *satis pecuniae habet*
    - *pecuniae* : tête *satis*, `nmod`
    - *génitif de quantité : nmod du mot de quantité*

#### OBQ-5

[OBQ-5](phaenomena/obliqui.md#regle) : Le prix ou la valeur est `obl:arg` des verbes qui signifient coûter, valoir ou estimer (*magni aestimo*, *magno constat*, *minimo ualet*) : le verbe l'exige.

- `obq-05a` *magni aestimo*
    - *magni* : tête *aestimo*, `obl:arg`
    - *valeur avec un verbe d'estimation : obl:arg*
- `obq-05b` *uendo decem denariis*
    - *denariis* : tête *uendo*, `obl`
    - *prix avec un verbe de vente : satellite, obl (Pinkster I, § 10.56)*
- `lv-07` *fundus uenit magno*
    - *magno* : tête *uenit*, `obl`
    - *venit « il est vendu » ⇒ veneo*

#### OBQ-6

[OBQ-6](phaenomena/obliqui.md#regle) : Un groupe prépositionnel exigé par le verbe est `obl:arg`, selon le même test qu'OBQ-1.

- `obq-06a` *multum ab hac consuetudine differunt*
    - *consuetudine* : tête *differunt*, `obl:arg`
    - *ab des verbes de différence : argument prépositionnel, obl:arg (Pinkster I, § 4.39) ; multum adverbe (§ 10.63)*
- `obq-06b` *sua cum sociis communicant*
    - *sociis* : tête *communicant*, `obl:arg`
    - *cum associatif d'un verbe à trois places : obl:arg (Pinkster I, § 4.69)*
- `da-01c` *nummos ab eo poscit*
    - *eo* : tête *poscit*, `obl:arg`
    - *la personne au tour prépositionnel : la chose est obj (I, § 4.72)*

#### OBQ-7

[OBQ-7](phaenomena/obliqui.md#regle) : L'accusatif d'un verbe intransitif employé transitivement est `obj`.

- `obq-07` *beatam uitam uiuit*
    - *uitam* : tête *uiuit*, `obj`
    - *objet interne d'un verbe intransitif : obj (Pinkster I, § 4.10, § 4.21)*

#### OBQ-8

[OBQ-8](phaenomena/obliqui.md#regle) : Verbes d'émotion.

- `obq-08a` *gaudent uictoria*
    - *uictoria* : tête *gaudent*, `obl`
    - *cause d'une émotion : circonstant*

#### OBQ-9

[OBQ-9](phaenomena/obliqui.md#regle) : Verbes à deux constructions : *caueo*, *consulo*, *conuenio*, *cupio*, *maneo*, *metuo*, *prospicio*, *prouideo*, *tempero*, *timeo*, *uereor*, *uolo* (*bene*).

- `obq-09a` *consulo tibi non te consulo*
    - *tibi* : tête *consulo*, `obl:arg`
    - *te* : tête *consulo*, `obj`
    - *datif et accusatif du même verbe*

#### OBQ-10

[OBQ-10](phaenomena/obliqui.md#regle) : Datif et ablatif ensemble.

- `obq-10a` *Ciceroni interdixit aqua et igni*
    - *Ciceroni* : tête *interdixit*, `obl:arg`
    - *aqua* : tête *interdixit*, `obl:arg`
    - *interdico : datif et ablatif exigés*
- `obq-10b` *quid me fiet*
    - *me* : tête *fiet*, `obl`
    - *quid me fiet : ablatif circonstant*

### Participe

[Participe](phaenomena/participium.md#regle)

#### PTC-1

[PTC-1](phaenomena/participium.md#regle) : Un participe épithète restreint ou caractérise le nom indépendamment du temps de l'action principale (*possidens paelex*, *res gestae*, *tela fabricata*).

- `ptc-01` *res gestae memorabiles sunt*
    - *gestae* : tête *res*, `acl`
    - *participe épithète : acl du nom, jamais amod ; VERB sous le lemme du verbe*
- `ptc-05` *uir doctus*
    - *doctus* : tête *uir*, `amod`, `ADJ`
    - *participe lexicalisé à article d'adjectif, employé dans ce sens : ADJ sous son propre lemme*
- `ptc-01b` *mulier flens abiit*
    - *flens* : tête *mulier*, `acl`, `VERB`
    - *participe présent épithète : acl, jamais amod*
- `ld-04d` *signa ostenduntur rerum futurarum*
    - *futurarum* : `acl`
    - *res futurae : participe futur de sum en emploi attributif (Cic. nat. deor. 2.12 ; I, § 7.80, 11.43)*

#### PTC-2

[PTC-2](phaenomena/participium.md#regle) : Un participe prédicatif (apposé) dit l'état ou l'action de son référent pendant l'action du verbe principal (*terribilem picea tectus caligine uultum*, *comminatus eiecit*, *quae hinc modo flens abiit*).

- `ptc-02a` *Marcus flens abiit*
    - *flens* : tête *abiit*, `advcl:pred`
    - *participe prédicatif accordé au sujet exprimé : advcl:pred du verbe, non acl du nom*
- `ptc-02b` *comminatus eiecit*
    - *comminatus* : tête *eiecit*, `advcl:pred`
    - *participe prédicatif sans nom exprimé*
- `ptc-02c` *hostem fugientem cepit*
    - *fugientem* : tête *cepit*, `advcl:pred`
    - *participe prédicatif accordé à l'objet, en hyperbate*

#### PTC-3

[PTC-3](phaenomena/participium.md#regle) : Un participe dominant porte le sens principal du groupe, et ne peut pas être retiré sans changer ce qui est dit (*ab urbe condita*, *post Christum natum*, *occisus dictator*).

- `ptc-03a` *de urbe capta narrat*
    - *urbe* : tête *capta*, `nsubj:pass`
    - *capta* : tête *narrat*, `advcl`
    - *participe dominant sous préposition : tête d'une proposition advcl, nom nsubj:pass, préposition mark*
- `ptc-03b` *occisus dictator pulcherrimum uidebatur facinus*
    - *occisus* : tête *uidebatur*, `csubj`
    - *dictator* : tête *occisus*, `nsubj:pass`
    - *participe dominant en fonction de sujet : csubj*
- `ptc-03c` *post Christum natum scripsit*
    - *Christum* : tête *natum*, `nsubj`
    - *natum* : tête *scripsit*, `advcl`
    - *participe dominant déponent : le nom est nsubj, non nsubj:pass*
- `gen-11a` *ab urbe condita multi anni fluxerunt*
    - *urbe* : tête *condita*, `nsubj:pass`
    - *condita* : tête *fluxerunt*, `advcl`
    - *participe dominant : proposition, donc advcl et mark*

#### PTC-4

[PTC-4](phaenomena/participium.md#regle) : Un participe substantivé prend la relation de sa fonction (`obj`, `nsubj`…).

- `ptc-04` *currentes fessi sunt*
    - *currentes* : tête *fessi*, `nsubj`
    - *participe substantivé : relation de sa fonction, VERB sous le lemme du verbe*
- `voc-05` *uae uictis*
    - *uictis* : tête *uae*, `obl`
    - *uae + datif : l'interjection racine, le datif obl*

#### PTC-5

[PTC-5](phaenomena/participium.md#regle) : Les participes sont `VERB`, sous le lemme du verbe.

- `ptc-01` *res gestae memorabiles sunt*
    - *gestae* : `VERB`, lemme *gero*
    - *participe épithète : acl du nom, jamais amod ; VERB sous le lemme du verbe*
- `ptc-05` *uir doctus*
    - *doctus* : `ADJ`, lemme *doctus*
    - *participe lexicalisé à article d'adjectif, employé dans ce sens : ADJ sous son propre lemme*
- `ld-04f` *amans patriae est*
    - *amans* : `ADJ`
    - *participe présent et génitif que le verbe n'admet pas (test 5) : ADJ*

#### PTC-6

[PTC-6](phaenomena/participium.md#regle) : Nom ou adjectif dominant sous une préposition, sans participe (*ante me censorem* « avant que je fusse censeur », *post liberam ciuitatem* « après la libération de la cité ») : même analyse que PTC-3.

- `ptc-06a` *anno ante me censorem decessit*
    - *ante* : tête *censorem*, `mark`
    - *me* : tête *censorem*, `nsubj`
    - *censorem* : tête *decessit*, `advcl`
    - *ante me censorem : prédicat nominal dominant sous préposition, proposition advcl*
- `ptc-06b` *augebat metum gnarus seditionis hostis*
    - *gnarus* : tête *augebat*, `csubj`
    - *hostis* : tête *gnarus*, `nsubj`
    - *prédicat nominal dominant sujet (Tac. Ann. 1.36.2 ; II, § 15.144) : csubj*

#### PTC-7

[PTC-7](phaenomena/participium.md#regle) : Accusatif et participe après un verbe de perception ou de représentation (*tibicinam cantantem audio*, *uidi eum uenientem*, *Homerus Laertam facit colentem agrum*) : l'accusatif est `obj` du verbe, et le participe `advcl:pred` du verbe, comme tout participe prédicatif (PTC-2).

- `ptc-07a` *tibicinam cantantem audio*
    - *tibicinam* : tête *audio*, `obj`
    - *cantantem* : tête *audio*, `advcl:pred`
    - *accusatif et participe après un verbe de perception*

### Proposition relative

[Proposition relative](phaenomena/relativa.md#regle)

#### REL-1

[REL-1](phaenomena/relativa.md#regle) : Une relative qui a un antécédent dépend de lui en `acl:relcl`.

- `rel-01a` *liber quem legi bonus est*
    - *legi* : tête *liber*, `acl:relcl`
    - *relative à antécédent : acl:relcl ; le relatif garde sa fonction*
- `rel-01b` *is qui uenit amicus est*
    - *uenit* : tête *is*, `acl:relcl`
    - *démonstratif corrélatif antécédent*
- `rel-03` *diem dicit, qua die conueniant*
    - *conueniant* : tête *diem*, `acl:relcl`
    - *relatif déterminant : DET det sous le lemme qui*

#### REL-2

[REL-2](phaenomena/relativa.md#regle) : Une relative sans antécédent (relative « autonome ») prend la relation de sa fonction dans la phrase, suivie du sous-type `:relcl` :

- `cop-02b` *sunt qui dicant*
    - *dicant* : tête *sunt*, `csubj:relcl`
    - *sunt qui dicant : sum existentiel, relative sans antécédent sujet*
- `rel-02a` *qui bene amat bene castigat*
    - *amat* : tête *castigat*, `csubj:relcl`
    - *relative autonome sujet : csubj:relcl*
- `rel-02b` *quae mente agitaui audistis*
    - *agitaui* : tête *audistis*, `ccomp:relcl`
    - *relative autonome objet : ccomp:relcl*
- `rel-02c` *ibo quo uoles*
    - *uoles* : tête *ibo*, `advcl:relcl`
    - *relative autonome circonstancielle, adverbe relatif de lieu : advcl:relcl*
- `rel-02d` *fio quod es*
    - *quod* : tête *fio*, `xcomp:relcl`
    - *relative autonome attribut d'un verbe copulatif autre que sum : xcomp:relcl*
- `rel-02e` *hoc est quod uolo*
    - *uolo* : racine
    - *relative autonome attribut de sum : son prédicat est la tête, le sujet de sum nsubj:outer, sum cop:outer*
- `rel-05b` *audio quae dicis*
    - *dicis* : tête *audio*, `ccomp:relcl`
    - *relative autonome objet à l'indicatif : ccomp:relcl*
- `cn-03` *dignus est qui imperet*
    - *imperet* : tête *dignus*, `ccomp:relcl`
    - *relative sans antécédent complément d'un adjectif : ccomp:relcl*
- `rel-02f` *legatos misit qui pacem peterent*
    - *peterent* : tête *misit*, `advcl:relcl`
    - *relative finale : advcl:relcl du verbe, même avec un nom exprimé (II, § 18.16)*
- `rel-02g` *argentum resolui cui debeo*
    - *debeo* : tête *resolui*, `ccomp:relcl`
    - *relative autonome, argument au datif : ccomp:relcl (Pl. Men. 929 : resolui argentum quoi debeo)*
- `rel-02h` *quod non spero, deseror*
    - *spero* : tête *deseror*, `advcl:relcl`
    - *relative qui commente toute la proposition : advcl:relcl de son prédicat (II, § 18.27)*
- `cir-13f` *quod sciam, abiit*
    - *sciam* : tête *abiit*, `advcl:relcl`
    - *quod sciam : relative autonome*

#### REL-3

[REL-3](phaenomena/relativa.md#regle) : Le pronom, le déterminant ou l'adverbe relatif garde sa fonction dans la relative (*quae* `obj` de *agitaui*).

- `cop-02b` *sunt qui dicant*
    - *qui* : tête *dicant*, `nsubj`, `PRON`
    - *sunt qui dicant : sum existentiel, relative sans antécédent sujet*
- `rel-01a` *liber quem legi bonus est*
    - *quem* : tête *legi*, `obj`, `PRON`, lemme *qui*
    - *relative à antécédent : acl:relcl ; le relatif garde sa fonction*
- `rel-01b` *is qui uenit amicus est*
    - *qui* : tête *uenit*, `nsubj`
    - *démonstratif corrélatif antécédent*
- `rel-02b` *quae mente agitaui audistis*
    - *quae* : tête *agitaui*, `obj`, `PRON`
    - *relative autonome objet : ccomp:relcl*
- `rel-02e` *hoc est quod uolo*
    - *quod* : tête *uolo*, `obj`
    - *relative autonome attribut de sum : son prédicat est la tête, le sujet de sum nsubj:outer, sum cop:outer*
- `rel-03` *diem dicit, qua die conueniant*
    - *qua* : tête *die*, `det`, `DET`
    - *relatif déterminant : DET det sous le lemme qui*
- `rel-04` *quem cum uidisset, fugit*
    - *quem* : tête *uidisset*, `obj`
    - *relatif de liaison en tête de phrase : sa proposition est la racine, il garde sa fonction*
- `rel-02f` *legatos misit qui pacem peterent*
    - *qui* : tête *peterent*, `nsubj`
    - *relative finale : advcl:relcl du verbe, même avec un nom exprimé (II, § 18.16)*
- `rel-02g` *argentum resolui cui debeo*
    - *cui* : tête *debeo*, `obl:arg`
    - *relative autonome, argument au datif : ccomp:relcl (Pl. Men. 929 : resolui argentum quoi debeo)*
- `rel-02h` *quod non spero, deseror*
    - *quod* : tête *spero*, `obj`
    - *relative qui commente toute la proposition : advcl:relcl de son prédicat (II, § 18.27)*

#### REL-4

[REL-4](phaenomena/relativa.md#regle) : Un relatif de liaison commence une phrase de l'édition (*Quae cum ita sint…*, *Quibus rebus cognitis…*).

- `abs-05` *quibus rebus cognitis Caesar profectus est*
    - *profectus* : racine
    - *relatif de liaison dans un ablatif absolu : nsubj:pass, la proposition est racine*
- `rel-04` *quem cum uidisset, fugit*
    - *quem* : tête *uidisset*, `obj`
    - *fugit* : racine
    - *relatif de liaison en tête de phrase : sa proposition est la racine, il garde sa fonction*
- `rel-04b` *Caesar uenit; quem uidi.*
    - *quem* : tête *uidi*, `obj`
    - *uidi* : tête *uenit*, `conj`
    - *relatif de liaison après un point-virgule : la phrase continue, conj (qui = et is ; II, § 18.28)*

#### REL-5

[REL-5](phaenomena/relativa.md#regle) : Une interrogative indirecte (*nescio quid dicas*) est `ccomp` du verbe qui la régit, `csubj` si elle est sujet et `csubj:pass` après un verbe passif ([INT-5](phaenomena/interrogatio.md#regle)).

- `da-05a` *rogo te quid facias*
    - *facias* : tête *rogo*, `ccomp`
    - *la chose est une interrogative indirecte : ccomp, la personne reste obj*
- `rel-05` *nescio quid dicas*
    - *dicas* : tête *nescio*, `ccomp`
    - *interrogative indirecte : ccomp, pas de :relcl*
- `rel-05c` *quaestionem habeo utrum ueniat*
    - *ueniat* : tête *quaestionem*, `acl`
    - *interrogative indirecte complément d'un nom : acl*
- `int-05d` *scio ubi sit*
    - *sit* : tête *scio*, `ccomp`
    - *l'adverbe interrogatif garde sa fonction : pas de mark*

#### REL-6

[REL-6](phaenomena/relativa.md#regle) : Relative entrelacée : le relatif appartient à une proposition subordonnée à l'intérieur de la relative (*quem qui audiunt mirantur*, *quae ne fieri possent perfecerat*, *quem scio uenisse*).

- `rel-06a` *Orpheus quem qui audiunt mirantur*
    - *quem* : tête *audiunt*, `obj`
    - *mirantur* : tête *Orpheus*, `acl:relcl`
    - *relative entrelacée : quem dans la proposition la plus basse*

#### REL-7

[REL-7](phaenomena/relativa.md#regle) : Attraction.

- `rel-07a` *urbem quam statuo uestra est*
    - *urbem* : tête *uestra*, `nsubj`
    - *antécédent attiré au cas du relatif*

#### REL-8

[REL-8](phaenomena/relativa.md#regle) : *quae tua prudentia est*, *qua es prudentia* « avec la sagesse que tu as » : relative autonome qui commente l'énoncé, `advcl:relcl` du prédicat principal (REL-2).

- `rel-08a` *quae tua prudentia est tacebis*
    - *quae* : tête *tacebis*, `advcl:relcl`
    - *prudentia* : tête *quae*, `nsubj`
    - *quae tua prudentia est : relative de commentaire*

#### REL-9

[REL-9](phaenomena/relativa.md#regle) : Nom ou adjectif placé dans la relative.

- `rel-09a` *uasa quae pulcherrima uiderat*
    - *pulcherrima* : tête *uiderat*, `advcl:pred`
    - *superlatif placé dans la relative*

#### REL-10

[REL-10](phaenomena/relativa.md#regle) : Relatif non répété ou repris.

- `rel-10a` *milites quos adduxerat neque adfuerant*
    - *adfuerant* : tête *adduxerat*, `conj`
    - *relatif non répété : rien n'est restitué*

#### REL-11

[REL-11](phaenomena/relativa.md#regle) : *quisquis*, *quicumque*, *utercumque*, *ubicumque*, *quoquo* introduisent des relatives comme les autres.

- `rel-11a` *quidquid id est, Danaos timeo*
    - *quidquid* : tête *timeo*, `advcl:relcl`
    - *quisquis concessif*

#### REL-12

[REL-12](phaenomena/relativa.md#regle) : Adverbes relatifs de temps, de cause et de personne.

- `rel-12a` *fuit tempus cum homines uagabantur*
    - *cum* : tête *uagabantur*, `advmod:tmod`, `ADV`
    - *uagabantur* : tête *tempus*, `acl:relcl`
    - *tempus cum : adverbe relatif*

#### REL-13

[REL-13](phaenomena/relativa.md#regle) : Autres places de la relative autonome.

- `rel-13a` *o qui regis terras, audi*
    - *regis* : tête *audi*, `vocative`
    - *relative autonome employée pour appeler*
- `rel-13e` *praeter quos nominaui nemo uenit*
    - *praeter* : tête *nominaui*, `mark`
    - *nominaui* : tête *uenit*, `advcl:relcl`
    - *relative autonome sous préposition : advcl:relcl, préposition mark*

#### REL-14

[REL-14](phaenomena/relativa.md#regle) : Plusieurs relatives.

- `rel-14a` *leges quibus parent, quas obseruant*
    - *obseruant* : tête *parent*, `conj`
    - *relatives coordonnées sans conjonction*
- `rel-14b` *qui fruges inuenerunt, a quibus exculti sumus*
    - *exculti* : tête *inuenerunt*, `acl:relcl`
    - *relative qui complète une relative autonome*

### Complétive en *ut* et *ne*

[Complétive en *ut* et *ne*](phaenomena/ut-completiva.md#regle)

#### UT-1

[UT-1](phaenomena/ut-completiva.md#regle) : Une proposition en *ut*, *ne*, *ut non* ou *quominus* au subjonctif est `ccomp` du verbe dont elle est l'argument, ou `csubj` si elle est sujet, et `csubj:pass` si elle est sujet d'un verbe passif (*imperatum est ut*, *persuasum est ut*).

- `da-05b` *rogo te ut uenias*
    - *ut* : tête *uenias*, `mark`, `SCONJ`
    - *uenias* : tête *rogo*, `ccomp`
- `ut-01a` *timeo ne ueniat*
    - *ne* : tête *ueniat*, `mark`, `SCONJ`
    - *ueniat* : tête *timeo*, `ccomp`
    - *crainte : ne SCONJ mark, la proposition ccomp*
- `ut-01b` *accidit ut Caesar abesset*
    - *abesset* : tête *accidit*, `csubj`
    - *impersonnel d'événement : csubj*
- `ut-01c` *imperatum est ut manerent*
    - *manerent* : tête *imperatum*, `csubj:pass`
    - *sujet d'un verbe passif : csubj:pass*
- `ut-01d` *impedio quominus abeat*
    - *quominus* : tête *abeat*, `mark`, `SCONJ`
    - *abeat* : tête *impedio*, `ccomp`
    - *empêchement avec quominus : ccomp*
- `ut-01e` *efficiam ut intellegas*
    - *intellegas* : tête *efficiam*, `ccomp`
    - *réalisation : facio ut, ccomp*
- `ut-01f` *efficit ut non timeam*
    - *timeam* : tête *efficit*, `ccomp`
    - *ut non : ccomp, non nie le verbe de la complétive*
- `qq-03c` *id ago ut ueniat*
    - *ueniat* : tête *id*, `acl`
    - *id… ut : la proposition en ut développe id, acl de id*

#### UT-2

[UT-2](phaenomena/ut-completiva.md#regle) : Une proposition finale ou consécutive circonstancielle est `advcl`.

- `ut-02a` *uenit ut uideret*
    - *uideret* : tête *uenit*, `advcl`
    - *finale circonstancielle : advcl*
- `ut-02b` *tanta uis fuit ut muri omnes caderent*
    - *caderent* : tête *fuit*, `advcl`
    - *consécutive annoncée par un corrélatif : advcl du prédicat principal*

#### UT-3

[UT-3](phaenomena/ut-completiva.md#regle) : Une proposition en *ut* qui complète un nom (*spes ut…*, *consilium ne…*) est `acl`.

- `ut-03` *spem habebat ut hostes cederent*
    - *cederent* : tête *spem*, `acl`
    - *proposition en ut complément d'un nom : acl*
- `ut-03b` *timor ne ueniret omnes tenebat*
    - *ueniret* : tête *timor*, `acl`
    - *proposition en ne complément d'un nom : acl*

#### UT-4

[UT-4](phaenomena/ut-completiva.md#regle) : *fore ut* et *futurum esse ut* + subjonctif, qui remplacent l'infinitif futur : *fore* ou *futurum* (lemme *sum*, `AUX`) est la tête, comme *sum* existentiel ([COP-2](phaenomena/copula.md#regle)), et la proposition en *ut* est son `csubj` ([IMP-1](phaenomena/impersonalia.md#regle)).

- `ut-04a` *spero fore ut uincas*
    - *fore* : tête *spero*, `ccomp`, `AUX`
    - *uincas* : tête *fore*, `csubj`
    - *fore ut : fore tête et ccomp, la proposition en ut csubj (Pinkster I, § 7.73)*
- `ut-04b` *puto futurum esse ut uincas*
    - *futurum* : tête *puto*, `ccomp`, `AUX`
    - *esse* : tête *futurum*, `aux`
    - *futurum esse ut : futurum tête, esse aux*

#### UT-5

[UT-5](phaenomena/ut-completiva.md#regle) : Subjonctif sans subordonnant après un verbe de demande ou de volonté (*te oro adiutor sis*, *rogauit uenires*, *sine ueniat*) : la proposition est `ccomp` du verbe, comme avec *ut* ([MOD-3](phaenomena/modus.md#regle)), et `csubj` si le verbe est impersonnel ([IMP-1](phaenomena/impersonalia.md#regle)).

- `ut-05a` *te oro adiutor sis*
    - *oro* : racine
    - *adiutor* : tête *oro*, `ccomp`
    - *subjonctif sans ut après oro, avec son propre complément*

#### UT-6

[UT-6](phaenomena/ut-completiva.md#regle) : *tantum abest ut… ut…* (*tantum abest ut nostra miremur, ut…*) : la première proposition en *ut* est le sujet, `csubj` de *abest* ; la seconde est consécutive, `advcl` de *abest* ([COR-8](phaenomena/correlatiuae.md#regle)).

- `ut-06a` *tantum abest ut nostra miremur ut nobis non satisfaciat Demosthenes*
    - *tantum* : tête *abest*, `advmod`
    - *miremur* : tête *abest*, `csubj`
    - *satisfaciat* : tête *abest*, `advcl`
    - *tantum abest ut… ut*

### Adjectif prédicatif

[Adjectif prédicatif](phaenomena/praedicatiuum.md#regle)

#### PRD-1

[PRD-1](phaenomena/praedicatiuum.md#regle) : Un adjectif, un nom ou un quantificateur employé comme prédicat secondaire (libre) dit l'état de son référent pendant l'action du verbe principal.

- `prd-01a` *laetus uenit*
    - *laetus* : tête *uenit*, `advcl:pred`
    - *adjectif prédicat secondaire : advcl:pred du verbe*
- `prd-01b` *puer Romam uenit*
    - *puer* : tête *uenit*, `advcl:pred`
    - *nom borné au temps de l'action (« quand il était enfant ») : advcl:pred*
- `prd-01c` *abeunt securi domum*
    - *securi* : tête *abeunt*, `advcl:pred`
    - *plusieurs prédicats secondaires accordés au sujet non exprimé*
- `nom-05b` *nos consules perferemus*
    - *consules* : tête *perferemus*, `advcl:pred`
    - *nom borné au temps de l'action (« en tant que consuls ») : advcl:pred*

#### PRD-2

[PRD-2](phaenomena/praedicatiuum.md#regle) : L'attribut d'un verbe copulatif autre que *sum* (*fio*, *uideor*, *maneo*, *euado*, *exsisto*, *appareo*, *nascor*, *appellor*, *dicor*, *clueo*, *audio* « passer pour ») est obligatoire.

- `cop-04a` *consul fit*
    - *consul* : tête *fit*, `xcomp`
    - *fio n'est pas copule : verbe plein, attribut xcomp*
- `cop-04b` *Marcus uidetur sapiens*
    - *sapiens* : tête *uidetur*, `xcomp`
    - *uideor : verbe plein, attribut xcomp*
- `cop-04c` *animus manet tranquillus*
    - *tranquillus* : tête *manet*, `xcomp`
- `cop-04d` *Romulus appellatur rex*
    - *rex* : tête *appellatur*, `xcomp`
    - *appellor : verbe plein, attribut xcomp*
- `prd-02` *poeta nascitur*
    - *poeta* : tête *nascitur*, `xcomp`
    - *attribut obligatoire d'un verbe copulatif autre que sum : xcomp*
- `prd-02e` *gallus coctus fiat*
    - *coctus* : tête *fiat*, `xcomp`
    - *fio + participe parfait : xcomp, fio reste la tête*

#### PRD-3

[PRD-3](phaenomena/praedicatiuum.md#regle) : L'attribut de l'objet est `xcomp` ([OC-1](phaenomena/complementum-obiecti.md#regle)).

- `oc-01a` *te felicem puto*
    - *felicem* : tête *puto*, `xcomp`
- `prd-03b` *eum sapientem iudico*
    - *sapientem* : tête *iudico*, `xcomp`
    - *attribut de l'objet avec un verbe de jugement : xcomp*

#### PRD-4

[PRD-4](phaenomena/praedicatiuum.md#regle) : Prédicat secondaire à un autre cas.

- `prd-04a` *legionem Caesari auxilio misit*
    - *auxilio* : tête *misit*, `advcl:pred`
    - *datif prédicatif facultatif*

#### PRD-5

[PRD-5](phaenomena/praedicatiuum.md#regle) : *idem* et *ipse* rapportés à un sujet ou à un objet déjà exprimé et séparés de lui (*Caesar haec idem fecit* « fit aussi cela ») : *idem* « en même temps, aussi » et *ipse* « en personne » sont `advcl:pred` du verbe, quel que soit leur cas.

- `prd-05a` *Caesar haec idem fecit*
    - *idem* : tête *fecit*, `advcl:pred`
    - *idem séparé de son référent*

#### PRD-6

[PRD-6](phaenomena/praedicatiuum.md#regle) : Prédicat secondaire à l'ablatif ou sous une préposition.

- `co-02a` *pugnant magnoque animo uincunt*
    - *animo* : tête *uincunt*, `advcl:pred`
    - *-que dépend de la tête du conjoint qu'il introduit, non de son hôte*
- `prd-06a` *infesto animo uenerunt*
    - *infesto* : tête *animo*, `amod`
    - *animo* : tête *uenerunt*, `advcl:pred`
    - *état d'esprit à l'ablatif (Cic. Ver. 2.149 ; II, § 21.12)*
- `prd-06b` *stetit cum telo*
    - *telo* : tête *stetit*, `advcl:pred`
    - *arme sous cum (Cic. Catil. 1.15 ; II, § 21.13)*
- `prd-06c` *demisso capite discesserat*
    - *demisso* : tête *capite*, `acl`
    - *capite* : tête *discesserat*, `advcl:pred`
    - *partie du corps et participe : ni ablatif absolu, ni obl (Cic. Clu. 58)*
- `prd-06d` *magna cura scribit*
    - *cura* : tête *scribit*, `obl`
    - *nom de qualité ou d'action : manière, obl (I, § 10.44)*

### Adjectif et participe substantivés

[Adjectif et participe substantivés](phaenomena/substantiuum.md#regle)

#### SUB-1

[SUB-1](phaenomena/substantiuum.md#regle) : Un adjectif ou un participe employé comme nom est `NOUN`, sous le lemme du nom, si le Vocabularium a pour ce sens une entrée de nom ([LS-6](lemmatisatio/substantiua.md)).

- `cop-02a` *fuit olim senex*
    - *senex* : `NOUN`
    - *sum existentiel : tête, toujours AUX ; un circonstant de temps n'est pas un prédicat*
- `rel-01b` *is qui uenit amicus est*
    - *amicus* : `NOUN`, lemme *amicus*
    - *démonstratif corrélatif antécédent*
- `sub-01a` *malum uitat*
    - *malum* : `NOUN`, lemme *malum*
    - *adjectif substantivé à article de nom : NOUN sous le lemme du nom*
- `sub-01b` *amicus uenit*
    - *amicus* : `NOUN`, lemme *amicus*

#### SUB-2

[SUB-2](phaenomena/substantiuum.md#regle) : Sinon, il garde la catégorie (`ADJ`, `VERB` ou `DET`) et le lemme de l'adjectif ou du verbe.

- `ptc-04` *currentes fessi sunt*
    - *currentes* : tête *fessi*, `nsubj`, `VERB`, lemme *curro*
    - *participe substantivé : relation de sa fonction, VERB sous le lemme du verbe*
- `sub-02` *fortes fortuna adiuuat*
    - *fortes* : tête *adiuuat*, `obj`, `ADJ`, lemme *fortis*
    - *adjectif substantivé sans article de nom : garde ADJ et son lemme*

#### SUB-3

[SUB-3](phaenomena/substantiuum.md#regle) : Les pluriels substantivés des quantifiants de [DET-1](phaenomena/determinans.md#regle) sont `DET`, sous le lemme du singulier, même quand le Lewis & Short ou le Vocabularium leur donne une entrée de nom (exception à SUB-1 et à [LS-3](lemmatisatio/substantiua.md)) : *omnes*, *omnia* ⇒ *omnis* ; *cuncti*, *cuncta* ⇒ *cunctus* ; *multi*, *multa* ⇒ *multus* ; *pauci*, *pauca* ⇒ *paucus* ; *ceteri*, *cetera* ⇒ *ceterus* ; *reliqui* ⇒ *reliquus* ; *plerique* ⇒ *plerusque* ; *nonnulli* ⇒ *nonnullus* ; *complures* et *aliquot*, sans singulier, gardent leur forme.

- `sub-03a` *omnia uidit*
    - *omnia* : `DET`, lemme *omnis*
    - *pluriel pronominal : DET sous omnis, jamais NOUN*
- `sub-03b` *multa scripsit*
    - *multa* : `DET`, lemme *multus*
- `sub-03c` *ceteri fugerunt*
    - *ceteri* : `DET`, lemme *ceterus*
    - *ceteri : lemme ceterus*
- `sub-03d` *pauci restiterunt*
    - *pauci* : `DET`, lemme *paucus*
    - *pauci « le petit nombre » : DET sous paucus, malgré l'entrée de nom du Vocabularium*
- `sub-03e` *omnes uenerunt*
    - *omnes* : `DET`, lemme *omnis*
    - *omnes « tout le monde » : DET sous omnis, malgré l'entrée de nom du Vocabularium*
- `det-01m` *complures uenerunt*
    - *complures* : `DET`
    - *complures seul : DET, quantifiant (I, § 9.24), jamais NOUN*

#### SUB-4

[SUB-4](phaenomena/substantiuum.md#regle) : Infinitif, adverbe, groupe prépositionnel ou mot cité employés comme noms.

- `sub-04a` *illum cum armis aureis uideo*
    - *illum* : tête *uideo*, `obj`
    - *armis* : tête *illum*, `nmod`
    - *groupe prépositionnel qui complète un démonstratif au nom sous-entendu*

### Génitif possessif : *eius*, *illius*

[Génitif possessif : *eius*, *illius*](phaenomena/possessiuus.md#regle)

#### POS-1

[POS-1](phaenomena/possessiuus.md#regle) : Un génitif de *is*, *ille*, *hic*, *ipse* ou *idem* complément d'un nom, qui désigne le possesseur et non la chose même, est `nmod`, même si sa forme coïncide avec celle du nom (*patris eius* « de son père ») : *pater eius*, *in synagoga eorum*, *patrimonium illius*.

- `pos-01` *pater eius uenit*
    - *eius* : tête *pater*, `nmod`, `DET`
    - *génitif non accordé de is complément d'un nom : nmod, DET*
- `pos-01b` *patrimonium illius*
    - *illius* : tête *patrimonium*, `nmod`, `DET`
    - *génitif de ille complément d'un nom : nmod, DET*
- `pos-03d` *nomen patris eius*
    - *eius* : tête *patris*, `nmod`, `DET`
    - *même forme qu'un nom au génitif, mais désigne le possesseur (« de son père ») : nmod*
- `pos-03c` *causa eius patet*
    - *eius* : tête *causa*, `nmod`, `DET`
    - *génitif non accordé : nmod*

#### POS-2

[POS-2](phaenomena/possessiuus.md#regle) : Un possessif (*meus*, *tuus*, *suus*, *noster*, *uester*) épithète d'un nom est `DET` `det` de ce nom.

- `pos-02` *pater meus uenit*
    - *meus* : tête *pater*, `det`, `DET`, traits `Poss=Yes`
- `pre-03a` *mea causa fecit*
    - *mea* : tête *causa*, `det`
    - *mea causa : causa NOUN, le possessif det*

#### POS-3

[POS-3](phaenomena/possessiuus.md#regle) : Un démonstratif au génitif qui désigne la même chose qu'un nom au génitif (*huius rei*, *eius belli* « de cette guerre ») est `det`.

- `pos-03` *huius rei causa uenit*
    - *huius* : tête *rei*, `det`
    - *démonstratif accordé au génitif avec un nom au génitif : det*
- `pos-03b` *eius belli causa patet*
    - *eius* : tête *belli*, `det`, `DET`
    - *démonstratif au génitif qui désigne la chose même : det*
- `pos-03d` *nomen patris eius*
    - *eius* : tête *patris*, `nmod`, `DET`
    - *même forme qu'un nom au génitif, mais désigne le possesseur (« de son père ») : nmod*
- `pos-03c` *causa eius patet*
    - *eius* : tête *causa*, `nmod`, `DET`
    - *génitif non accordé : nmod*

#### POS-4

[POS-4](phaenomena/possessiuus.md#regle) : Un possessif employé seul (*suos*, *meis* : « les siens », « les miens ») garde son lemme (*suus*, *meus*) et sa catégorie (`DET`).

- `pos-04` *suos laudat*
    - *suos* : tête *laudat*, `obj`, `DET`, lemme *suus*
    - *possessif employé seul : garde suus et DET, relation de sa fonction*
- `pos-04b` *meis placet*
    - *meis* : tête *placet*, `obl:arg`, `DET`, lemme *meus*
    - *possessif employé seul « les miens » : lemme meus, DET, relation de sa fonction*
- `lp-03c` *nostri uenerunt*
    - *nostri* : lemme *noster*
    - *nostri nominatif pluriel de l'adjectif : noster*

#### POS-5

[POS-5](phaenomena/possessiuus.md#regle) : Génitif apposé à un possessif (*tuum, hominis simplicis, pectus*, *mea unius opera*, *nostra omnium patria*) : le possessif vaut le génitif du pronom personnel.

- `pos-05a` *tuum hominis simplicis pectus uidimus*
    - *hominis* : tête *tuum*, `appos`
    - *génitif apposé au possessif*

### Complément d'agent

[Complément d'agent](phaenomena/agens.md#regle)

#### AG-1

[AG-1](phaenomena/agens.md#regle) : Le complément en *a/ab* + ablatif d'un verbe passif ou d'un adjectif verbal (*a te faciendum*) est `obl:agent` s'il désigne celui qui serait le sujet du verbe actif (*a me factum*, *a Caesare uictus*).

- `ag-01` *a Caesare uicti sunt*
    - *a* : tête *Caesare*, `case`, `ADP`
    - *Caesare* : tête *uicti*, `obl:agent`
    - *a/ab + ablatif d'un passif désignant le sujet de l'actif : obl:agent*
- `ag-01b` *ab hostibus occisus est*
    - *hostibus* : tête *occisus*, `obl:agent`
    - *ab devant voyelle*
- `ag-01c` *hoc a te faciendum est*
    - *te* : tête *faciendum*, `obl:agent`
    - *a/ab + ablatif avec l'adjectif verbal : obl:agent*
- `ag-05b` *dictum est a Domino per prophetam*
    - *Domino* : tête *dictum*, `obl:agent`
    - *l'agent en a/ab et l'intermédiaire en per dans la même proposition (Mt 1.22) : obl:agent et obl*

#### AG-2

[AG-2](phaenomena/agens.md#regle) : Le datif d'agent est `obl:agent`, avec l'adjectif verbal (*mihi faciendum est*) et avec le parfait passif (*mihi consilium captum est*).

- `ger-05` *mihi legendus est liber*
    - *mihi* : tête *legendus*, `obl:agent`
    - *périphrase obligative : l'adjectif verbal tête, sum aux:pass, datif d'agent obl:agent*
- `ag-02` *mihi consilium captum est*
    - *mihi* : tête *captum*, `obl:agent`
    - *datif d'agent avec le parfait passif*
- `imp-05d` *mihi deliberatum est*
    - *mihi* : tête *deliberatum*, `obl:agent`
    - *passif impersonnel avec datif d'agent : obl:agent, non obl:arg*

#### AG-3

[AG-3](phaenomena/agens.md#regle) : L'ablatif sans préposition d'une chose qui agit, cause ou moyen, est `obl`, même sous un passif : *uentis agitata*, *iugo premitur*, *fame interierunt*.

- `ag-03a` *uentis agitata est*
    - *uentis* : tête *agitata*, `obl`
    - *ablatif sans préposition d'une force : obl, même sous un passif*
- `ag-03b` *fame interierunt*
    - *fame* : tête *interierunt*, `obl`

#### AG-4

[AG-4](phaenomena/agens.md#regle) : L'origine après *natus*, *ortus* ou *genitus* (*Ioue natus*, *ab Hercule ortus*) est `obl`.

- `ag-04a` *Ioue natus*
    - *Ioue* : tête *natus*, `obl`
    - *origine après natus : obl*
- `ag-04b` *ab Hercule ortus*
    - *Hercule* : tête *ortus*, `obl`
    - *origine en a/ab après ortus : obl*
- `ag-04c` *a Sarmatis separatur*
    - *Sarmatis* : tête *separatur*, `obl:lmod`
    - *séparation en a/ab sous un passif : lieu propre, obl:lmod*

#### AG-5

[AG-5](phaenomena/agens.md#regle) : *per* + accusatif d'une personne, qui désigne l'intermédiaire par lequel l'action se fait, est `obl`, jamais `obl:agent`, même sous un passif (*per exploratores Caesar certior factus est*, *quod dictum est a Domino per prophetam*).

- `ag-05a` *naues per Caesarem factae sunt*
    - *Caesarem* : tête *factae*, `obl`
    - *per + accusatif d'une personne sous un passif : obl, même quand il désigne le responsable (Caes. Civ. 2.5.1)*
- `ag-05b` *dictum est a Domino per prophetam*
    - *prophetam* : tête *dictum*, `obl`
    - *l'agent en a/ab et l'intermédiaire en per dans la même proposition (Mt 1.22) : obl:agent et obl*

#### AG-6

[AG-6](phaenomena/agens.md#regle) : *a/ab* + ablatif hors du passif.

- `ag-06a` *ab hoste perierunt*
    - *hoste* : tête *perierunt*, `obl:agent`
    - *ab + personne avec un verbe actif de sens passif*

### Comparaison : *quam* et ablatif de comparaison

[Comparaison : *quam* et ablatif de comparaison](phaenomena/comparatio.md#regle)

#### CMP-1

[CMP-1](phaenomena/comparatio.md#regle) : *quam* qui introduit le second terme d'une comparaison est `SCONJ` et dépend de ce second terme : en `case` si c'est un seul terme (CMP-2), en `mark` si c'est une proposition (CMP-3), comme tout introducteur ([GEN-11](phaenomena/principia.md#regle)).

- `gen-07` *nihil est melius quam otium*
    - *quam* : tête *otium*, `case`, `SCONJ`
    - *pas d'ellipse quand la phrase s'analyse sans elle : pas d'orphan, pas de nœud vide*
- `cmp-01` *res aliter euenit ac putabam*
    - *ac* : tête *putabam*, `mark`, `SCONJ`, lemme *atque*
    - *ac après un mot de comparaison (aliter) : SCONJ mark, lemme atque*
- `cmp-02a` *hic est melior quam ille*
    - *quam* : tête *ille*, `case`, `SCONJ`
    - *second terme nominal sans verbe : obl:cmp, quam case du terme*
- `cmp-05f` *secus euenit ac putabam*
    - *ac* : tête *putabam*, `mark`, `SCONJ`, lemme *atque*
    - *secus ac : le second terme se rattache à secus*
- `cmp-05c` *idem sentio atque tu*
    - *atque* : tête *tu*, `case`, `SCONJ`, lemme *atque*
    - *idem… atque : le second terme dépend de idem, obl:cmp*
- `cor-03b` *perinde euenit ac putabam*
    - *ac* : tête *putabam*, `mark`, `SCONJ`, lemme *atque*
    - *perinde ac : ac SCONJ mark, la subordonnée dépend du prédicat, non de perinde*

#### CMP-2

[CMP-2](phaenomena/comparatio.md#regle) : Un second terme sans verbe est `obl:cmp`, qu'il soit un nominal (nom, pronom, adjectif substantivé) ou un groupe prépositionnel : *melior quam reditus*, *plus quam semel*.

- `gen-07` *nihil est melius quam otium*
    - *otium* : tête *melius*, `obl:cmp`
    - *pas d'ellipse quand la phrase s'analyse sans elle : pas d'orphan, pas de nœud vide*
- `cmp-02a` *hic est melior quam ille*
    - *ille* : tête *melior*, `obl:cmp`
    - *second terme nominal sans verbe : obl:cmp, quam case du terme*
- `cmp-02b` *libentius Romae quam in agris uiuit*
    - *agris* : tête *libentius*, `obl:cmp`
    - *second terme prépositionnel sans verbe : obl:cmp, pas d'orphan*
- `cmp-05c` *idem sentio atque tu*
    - *tu* : tête *idem*, `obl:cmp`
    - *idem… atque : le second terme dépend de idem, obl:cmp*
- `gen-07b` *pater est maior quam filius*
    - *filius* : tête *maior*, `obl:cmp`
    - *comparaison à un seul terme : pas de verbe restitué, le terme est obl:cmp du comparatif*

#### CMP-3

[CMP-3](phaenomena/comparatio.md#regle) : Un second terme qui contient un verbe (fini, infinitif ou participe) est `advcl:cmp` : *maior quam putabam*.

- `cmp-01` *res aliter euenit ac putabam*
    - *putabam* : tête *aliter*, `advcl:cmp`
    - *ac après un mot de comparaison (aliter) : SCONJ mark, lemme atque*
- `cmp-03a` *maior est quam putabam*
    - *putabam* : tête *maior*, `advcl:cmp`
    - *second terme avec verbe : advcl:cmp*
- `cmp-03b` *plus Caesar Gallis quam Pompeius Hispanis credebat*
    - *Pompeius* : tête *credebat*, `advcl:cmp`
    - *Hispanis* : tête *Pompeius*, `orphan`
    - *second terme sans verbe à deux constituants : advcl:cmp, premier reste promu, l'autre orphan*
- `cmp-05b` *malo mori quam seruire*
    - *seruire* : tête *malo*, `advcl:cmp`
    - *avec malo : le terme se rattache au verbe lui-même*

#### CMP-4

[CMP-4](phaenomena/comparatio.md#regle) : L'ablatif de comparaison (*bove latior*, *luce clarius*) est `obl:cmp` du comparatif.

- `cmp-04` *luce clarior est*
    - *luce* : tête *clarior*, `obl:cmp`
    - *ablatif de comparaison : obl:cmp du comparatif*
- `cmp-04b` *luce clarius lucet*
    - *luce* : tête *clarius*, `obl:cmp`
    - *ablatif de comparaison d'un adverbe comparatif*

#### CMP-5

[CMP-5](phaenomena/comparatio.md#regle) : Le second terme se rattache au mot qui porte le degré ou la comparaison :

- `cmp-01` *res aliter euenit ac putabam*
    - *putabam* : tête *aliter*, `advcl:cmp`
    - *ac après un mot de comparaison (aliter) : SCONJ mark, lemme atque*
- `cmp-02b` *libentius Romae quam in agris uiuit*
    - *agris* : tête *libentius*, `obl:cmp`
    - *second terme prépositionnel sans verbe : obl:cmp, pas d'orphan*
- `cmp-03b` *plus Caesar Gallis quam Pompeius Hispanis credebat*
    - *Pompeius* : tête *credebat*, `advcl:cmp`
    - *second terme sans verbe à deux constituants : advcl:cmp, premier reste promu, l'autre orphan*
- `cmp-05a` *Marcus magis idoneus est quam Gaius*
    - *Gaius* : tête *idoneus*, `obl:cmp`
    - *avec magis : le terme se rattache au mot que magis modifie*
- `cmp-05b` *malo mori quam seruire*
    - *seruire* : tête *malo*, `advcl:cmp`
    - *avec malo : le terme se rattache au verbe lui-même*
- `cmp-05f` *secus euenit ac putabam*
    - *putabam* : tête *secus*
    - *secus ac : le second terme se rattache à secus*
- `cmp-05c` *idem sentio atque tu*
    - *tu* : tête *idem*, `obl:cmp`
    - *idem… atque : le second terme dépend de idem, obl:cmp*
- `cor-03b` *perinde euenit ac putabam*
    - *putabam* : tête *euenit*
    - *perinde ac : ac SCONJ mark, la subordonnée dépend du prédicat, non de perinde*
- `cir-05b` *prius abiit quam uenimus*
    - *uenimus* : tête *abiit*, `advcl`
    - *prius… quam séparés : prius advmod:tmod du prédicat principal, quam mark de la subordonnée*

#### CMP-6

[CMP-6](phaenomena/comparatio.md#regle) : La mesure de la différence (*multo maior*, *paulo ante*, *eo magis*) est `obl` du comparatif.

- `cmp-06a` *multo maior est*
    - *multo* : tête *maior*, `obl`, `DET`, lemme *multus*
    - *mesure de la différence : obl du comparatif, non obl:cmp*
- `cmp-06b` *paulo ante uenit*
    - *paulo* : tête *ante*, `obl`, `ADJ`, lemme *paulus*
    - *paulo ante : ante adverbe de temps, paulo (paulus, et non l'adverbe) obl de ante*
- `cmp-06c` *multo malo*
    - *multo* : tête *malo*, `obl`, `DET`, lemme *multus*
    - *la mesure dépend de malo (Pinkster II, § 20.10)*
- `cmp-06d` *longe melior est*
    - *longe* : tête *melior*, `advmod`, `ADV`, lemme *longe*
    - *longe est un adverbe : advmod (Pinkster II, § 20.10)*
- `cmp-06q` *aliquanto maior est*
    - *aliquanto* : `DET`, lemme *aliquantus*
    - *aliquanto, mesure de la différence : DET obl*

#### CMP-7

[CMP-7](phaenomena/comparatio.md#regle) : *quam* qui n'introduit pas de second terme est `ADV` `advmod` du mot qu'il gradue : *quam* + superlatif (*quam maximas copias*, *quam primum*, *quam celerrime*), comme *quam* exclamatif ([INT-9](phaenomena/interrogatio.md#regle)).

- `cmp-07a` *quam celerrime uenit*
    - *quam* : tête *celerrime*, `advmod`, `ADV`
    - *quam + superlatif : ADV advmod, pas de second terme (Pinkster I, § 11.98)*
- `cmp-07b` *quamuis multi uenerunt*
    - *quamuis* : tête *multi*, `advmod`, `ADV`
    - *quamuis adverbe de degré « aussi nombreux qu'on voudra » (Pinkster I, § 11.97)*
- `cmp-07c` *mirum quam inimicus ibat*
    - *mirum* : tête *inimicus*, `advmod`
    - *quam* : tête *mirum*, `fixed`
    - *mirum quam « extrêmement » : fixed, advmod du mot gradué (Pinkster I, § 11.98)*

#### CMP-8

[CMP-8](phaenomena/comparatio.md#regle) : Nombre auprès d'un comparatif sans *quam*.

- `cmp-08a` *nemo maior annos sexaginta*
    - *annos* : tête *maior*, `obl:cmp`
    - *limite numérique sans quam*

#### CMP-9

[CMP-9](phaenomena/comparatio.md#regle) : Second terme sous une autre forme : datif (*nulli inferior*), génitif (latin tardif), groupe en *ab* (*alter ab illo*, *alius ab*), *prae* (*minoris prae illo*), *praeter*, *supra*, *ultra* (*praeter ceteros*, avec un degré).

- `cmp-09a` *tu eris alter ab illo*
    - *illo* : tête *alter*, `obl:cmp`
    - *second terme en ab*

#### CMP-10

[CMP-10](phaenomena/comparatio.md#regle) : Autres emplois de *quam*.

- `cmp-10a` *longior quam latior acies fuit*
    - *latior* : tête *longior*, `obl:cmp`
    - *deux comparatifs*

#### CMP-11

[CMP-11](phaenomena/comparatio.md#regle) : Mots qui renforcent un comparatif.

- `cmp-11a` *magis aptior est forma*
    - *magis* : tête *aptior*, `advmod`
    - *magis superflu devant un comparatif*

#### CMP-12

[CMP-12](phaenomena/comparatio.md#regle) : Superlatif renforcé.

- `cmp-12a` *quam maximas potest copias armat*
    - *quam* : tête *potest*, `mark`
    - *potest* : tête *maximas*, `advcl:cmp`
    - *quam potest + superlatif*

### Attribut de l'objet

[Attribut de l'objet](phaenomena/complementum-obiecti.md#regle)

#### OC-1

[OC-1](phaenomena/complementum-obiecti.md#regle) : Avec les verbes qui signifient faire, rendre, élire, désigner, estimer, tenir pour, appeler, l'objet est `obj`.

- `da-06` *eum consulem creant*
    - *consulem* : tête *creant*, `xcomp`
    - *second accusatif attribut de l'objet : xcomp, pas un double accusatif*
- `oc-01a` *te felicem puto*
    - *te* : tête *puto*, `obj`
    - *felicem* : tête *puto*, `xcomp`
- `oc-01b` *irritum facitis praeceptum*
    - *irritum* : tête *praeceptum*, `xcomp`
    - *praeceptum* : tête *facitis*, `obj`
- `prd-03b` *eum sapientem iudico*
    - *sapientem* : tête *iudico*, `xcomp`
    - *attribut de l'objet avec un verbe de jugement : xcomp*

#### OC-2

[OC-2](phaenomena/complementum-obiecti.md#regle) : L'attribut de l'objet n'est jamais `advcl:pred`, même avec *reddo*, *praesto* et *habeo*.

- `oc-02` *urbem tutam reddidit*
    - *tutam* : tête *reddidit*, `xcomp`
    - *même avec reddo, l'attribut de l'objet n'est pas advcl:pred*
- `oc-02b` *se fortem praestitit*
    - *fortem* : tête *praestitit*, `xcomp`
    - *attribut de l'objet avec praesto : xcomp, jamais advcl:pred*
- `oc-02c` *eum uiuum cepit*
    - *uiuum* : tête *cepit*, `advcl:pred`
    - *prédicat secondaire de l'objet, effaçable : advcl:pred*

#### OC-3

[OC-3](phaenomena/complementum-obiecti.md#regle) : Au passif, l'ancien objet est `nsubj:pass` et l'attribut est `xcomp` (*consul creatur*, *dicitur deus optimus*).

- `oc-03` *Cicero consul creatur*
    - *Cicero* : tête *creatur*, `nsubj:pass`
    - *consul* : tête *creatur*, `xcomp`
    - *passif : ancien objet nsubj:pass, attribut xcomp*
- `oc-03b` *deus optimus dicitur*
    - *deus* : tête *dicitur*, `nsubj:pass`
    - *optimus* : tête *dicitur*, `xcomp`
    - *passif d'un verbe de jugement : nsubj:pass, attribut xcomp*

#### OC-4

[OC-4](phaenomena/complementum-obiecti.md#regle) : Avec les verbes d'opinion :

- `oc-04a` *te felicem esse puto*
    - *te* : tête *felicem*, `nsubj`
    - *felicem* : tête *puto*, `ccomp`
    - *esse* : tête *felicem*, `cop`
    - *verbe d'opinion avec esse : infinitive, l'adjectif tête et ccomp, esse cop*
- `oc-04b` *urbem captam puto*
    - *urbem* : tête *puto*, `obj`
    - *captam* : tête *puto*, `xcomp`
    - *participe parfait passif sans esse : obj + xcomp*

#### OC-5

[OC-5](phaenomena/complementum-obiecti.md#regle) : Un attribut introduit par *pro* ou *tamquam* (*pro hoste habere*, *tamquam patrem colit*) est encore `xcomp`.

- `oc-05` *eum pro hoste habuit*
    - *pro* : tête *hoste*, `case`
    - *hoste* : tête *habuit*, `xcomp`
    - *attribut introduit par pro : xcomp, pro son case*
- `oc-05b` *eum tamquam patrem colit*
    - *patrem* : tête *colit*, `xcomp`
    - *tamquam devant l'attribut : xcomp, tamquam mark*

#### OC-6

[OC-6](phaenomena/complementum-obiecti.md#regle) : Un attribut de l'objet qui n'est pas à l'accusatif est aussi `xcomp` du verbe : datif prédicatif (*laudi ducere*, *uitio dare*, *ludibrio habere*, *odio habere*), génitif (*aliquid sui iuris facere*), adverbe (*tepide habere*, *ita habere*) ou ablatif avec *utor* (*eo amico utebatur* : *eo* `obl:arg`, *amico* `xcomp`).

- `oc-06a` *hoc mihi uitio dant*
    - *uitio* : tête *dant*, `xcomp`
    - *datif prédicatif, attribut de l'objet : xcomp (Pinkster I, § 9.43)*
- `oc-06b` *me ludibrio habuisti*
    - *ludibrio* : tête *habuisti*, `xcomp`
    - *ludibrio habere : datif prédicatif xcomp*

#### OC-7

[OC-7](phaenomena/complementum-obiecti.md#regle) : *se habere* « être dans tel état, se comporter » + adverbe de manière (*bene se habet*, *res sic se habet*, *parce ac duriter se habere*) n'est pas un attribut de l'objet : l'adverbe est `advmod` du verbe, même s'il est exigé, et *se* est `obj` ([IMP-7](phaenomena/impersonalia.md#regle)).

- `oc-07` *semper parce ac duriter se habet*
    - *parce* : tête *habet*, `advmod`
    - *se* : tête *habet*, `obj`
    - *se habere + adverbe : advmod, pas attribut de l'objet (Pinkster 1972, § 6.1.2.2)*

#### OC-8

[OC-8](phaenomena/complementum-obiecti.md#regle) : *lucri facere* « gagner », *compendi facere* « épargner », *sumpti facere* « dépenser » (*aliquid lucri facere*) : le génitif est figé et ne dit pas ce que devient l'objet.

- `oc-08a` *talentum lucri fecit*
    - *lucri* : tête *fecit*, `obl:arg`
    - *lucri facere : génitif figé, non attribut*

#### OC-9

[OC-9](phaenomena/complementum-obiecti.md#regle) : *habeo*, *teneo* + objet + participe parfait passif (*compertum habeo*, *exploratum habeo*, *uinctum habere aliquem*) : le verbe reste la tête, l'objet est `obj` et le participe `xcomp`, comme tout attribut de l'objet (OC-1).

- `oc-09a` *rem compertam habeo*
    - *rem* : tête *habeo*, `obj`
    - *compertam* : tête *habeo*, `xcomp`
    - *compertum habeo + objet*

### Lieu et temps

[Lieu et temps](phaenomena/loca-tempora.md#regle)

#### LT-1

[LT-1](phaenomena/loca-tempora.md#regle) : Un complément de lieu au sens propre est `obl:lmod`, avec ou sans préposition : situation (*in Italia*), direction (*in urbem*, *Romam*, *domum*, *rus*), origine (*ex urbe*, *Roma*, *domo*), passage (*per agros*, *ea uia*), étendue (*mille passus ambulat*, *duo milia passuum abest*).

- `cop-01k` *Caesar Romae consul erat*
    - *Romae* : tête *consul*, `obl:lmod`
    - *attribut et lieu : l'attribut est le prédicat, le lieu son circonstant*
- `cop-03d` *Romae occisus est*
    - *Romae* : tête *occisus*, `obl:lmod`
    - *sum auxiliaire avec un lieu : le participe est la tête, le lieu son circonstant*
- `abs-01a` *urbe capta, Caesar ad castra rediit*
    - *castra* : tête *rediit*, `obl:lmod`
    - *participe passif : nom nsubj:pass, participe advcl:abs du prédicat principal*
- `prd-01c` *abeunt securi domum*
    - *domum* : tête *abeunt*, `obl:lmod`
    - *plusieurs prédicats secondaires accordés au sujet non exprimé*
- `lt-01a` *in Italia uixit*
    - *Italia* : tête *uixit*, `obl:lmod`
    - *situation : obl:lmod*
- `lt-01b` *Romam it*
    - *Romam* : tête *it*, `obl:lmod`
    - *direction sans préposition, exigée par le verbe : obl:lmod, jamais obj*
- `lt-01c` *domo exiit*
    - *domo* : tête *exiit*, `obl:lmod`
    - *origine sans préposition*
- `lt-01d` *per agros errant*
    - *agros* : tête *errant*, `obl:lmod`
    - *passage*
- `lt-01e` *domi manet*
    - *domi* : tête *manet*, `obl:lmod`, traits `Case=Loc`
    - *locatif : obl:lmod avec Case=Loc*
- `lt-01f` *e castris eruperunt*
    - *castris* : tête *eruperunt*, `obl:lmod`
    - *ex urbe, e préposition : lemme ex*
- `num-02a` *duo milia passuum abest*
    - *milia* : tête *abest*, `obl:lmod`
    - *milia : NUM tête, le multiplicateur nummod, la chose comptée nmod*
- `num-02b` *mille passus ambulauit*
    - *passus* : tête *ambulauit*, `obl:lmod`
    - *mille au singulier : nummod du nom*
- `num-02c` *mille passuum ambulauit*
    - *mille* : tête *ambulauit*, `obl:lmod`
    - *mille + génitif : mille tête du groupe, le génitif nmod*
- `num-05b` *milia passuum XX abest*
    - *milia* : tête *abest*, `obl:lmod`
    - *chiffre romain cardinal : nummod*

#### LT-2

[LT-2](phaenomena/loca-tempora.md#regle) : Un complément de temps est `obl:tmod`, avec ou sans préposition : date (*eo die*, *hieme*, *in tempore*), durée (*tres annos*, *per triennium*), délai (*paucis diebus*).

- `rel-03` *diem dicit, qua die conueniant*
    - *die* : tête *conueniant*, `obl:tmod`
    - *relatif déterminant : DET det sous le lemme qui*
- `lt-02a` *eo die uenit*
    - *die* : tête *uenit*, `obl:tmod`
    - *date sans préposition*
- `lt-02b` *tres annos regnauit*
    - *annos* : tête *regnauit*, `obl:tmod`
    - *durée*
- `lt-02c` *per triennium pugnauit*
    - *triennium* : tête *pugnauit*, `obl:tmod`
    - *durée avec préposition*
- `lt-02d` *paucis diebus redibit*
    - *diebus* : tête *redibit*, `obl:tmod`
    - *délai*
- `num-07` *annos natus uiginti*
    - *annos* : tête *natus*, `obl:tmod`
    - *âge : durée, annos obl:tmod de natus*

#### LT-3

[LT-3](phaenomena/loca-tempora.md#regle) : Un adverbe de lieu (*ibi*, *hic*, *illuc*, *inde*, *ubi*) est `advmod:lmod`.

- `lt-03a` *ibi mansit*
    - *ibi* : tête *mansit*, `advmod:lmod`
- `lt-03b` *nunc scribo*
    - *nunc* : tête *scribo*, `advmod:tmod`
- `lt-03c` *cotidie legit*
    - *cotidie* : tête *legit*, `advmod:tmod`
    - *cotidie : lemme cottidie*
- `lt-03d` *inde profectus est*
    - *inde* : tête *profectus*, `advmod:lmod`
- `cir-05b` *prius abiit quam uenimus*
    - *prius* : tête *abiit*, `advmod:tmod`
    - *prius… quam séparés : prius advmod:tmod du prédicat principal, quam mark de la subordonnée*
- `fix-03e` *tunc risit cum uenisti*
    - *tunc* : `advmod:tmod`
    - *tunc cum : corrélatif de temps, advmod:tmod du prédicat principal, cum mark de sa proposition*
- `cor-07b` *quanto diutius manet, tanto magis timet*
    - *diutius* : tête *manet*, `advmod:tmod`
    - *quanto… tanto : quanto obl de sa proposition advcl:cmp, tanto obl du comparatif*
- `ls-10b` *mane uenit*
    - *mane* : `advmod:tmod`
    - *mane : adverbe de temps, bien que noté nom au Vocabularium (I, § 3.4)*

#### LT-4

[LT-4](phaenomena/loca-tempora.md#regle) : Un lieu figuré (*in eo errore*, *ex eo*, « de là » au sens de « par suite ») est `obl`, avec `LocFig=Yes` dans MISC.

- `lt-04` *in eo errore uersatur*
    - *errore* : tête *uersatur*, `obl`, MISC `LocFig=Yes`
    - *lieu figuré : obl, avec LocFig=Yes*
- `lt-04b` *ex eo factum est*
    - *eo* : tête *factum*, `obl`, MISC `LocFig=Yes`
    - *ex eo « par suite » : lieu figuré obl, LocFig=Yes*
- `lt-04c` *ex urbe exiit*
    - *urbe* : tête *exiit*, `obl:lmod`
    - *lieu réel : obl:lmod, sans LocFig*

#### LT-5

[LT-5](phaenomena/loca-tempora.md#regle) : Ces sous-types s'appliquent aussi quand le lieu est exigé par le verbe (*eo Romam*, *habito Romae*, *uenio ex urbe*, *duo milia passuum abest*) ou par un adjectif de dimension (*fossa pedes decem lata* : *pedes* `obl:lmod` de *lata*).

- `da-03` *milites flumen traducit*
    - *flumen* : tête *traducit*, `obl:lmod`
    - *traduco : objet obj, lieu franchi obl:lmod*
- `prd-01c` *abeunt securi domum*
    - *domum* : tête *abeunt*, `obl:lmod`
    - *plusieurs prédicats secondaires accordés au sujet non exprimé*
- `lt-01b` *Romam it*
    - *Romam* : tête *it*, `obl:lmod`
    - *direction sans préposition, exigée par le verbe : obl:lmod, jamais obj*
- `lt-01e` *domi manet*
    - *domi* : tête *manet*, `obl:lmod`
    - *locatif : obl:lmod avec Case=Loc*
- `lt-05` *Romae habito*
    - *Romae* : tête *habito*, `obl:lmod`
    - *lieu exigé (habito) : obl:lmod*
- `lt-05b` *fossa pedes decem lata est*
    - *pedes* : tête *lata*, `obl:lmod`
    - *étendue exigée par un adjectif de dimension : obl:lmod (I, § 4.104)*

#### LT-6

[LT-6](phaenomena/loca-tempora.md#regle) : Un lieu ou un temps prédicat de *sum* est la tête de la proposition ([COP-1](phaenomena/copula.md#regle)).

- `cop-01h` *Romae est*
    - *Romae* : racine
    - *lieu prédicat : le locatif est la tête, sans relation obl*
- `cop-01i` *in conuiuio fuit*
    - *conuiuio* : racine
    - *groupe prépositionnel de lieu prédicat*

#### LT-7

[LT-7](phaenomena/loca-tempora.md#regle) : Un verbe de mouvement composé d'un préverbe qui régit l'accusatif du lieu sans préposition (*adeo*, *aggredior*, *circumeo*, *exeo*, *ineo*, *ingredior*, *obeo*, *praetereo*, *subeo*, *transeo*, *transgredior*) a cet accusatif pour objet, `obj` : *domum adire*, *flumen transire*, *limen exire*.

- `par-05b` *Romam, scilicet urbem petiit*
    - *Romam* : tête *petiit*, `obj`
    - *scilicet : ADV advmod de la reformulation*
- `lt-07a` *flumen transierunt*
    - *flumen* : tête *transierunt*, `obj`
    - *composé de mouvement + accusatif du lieu : obj (Pinkster I, § 4.22)*
- `lt-07b` *flumen transitur*
    - *flumen* : tête *transitur*, `nsubj:pass`
    - *au passif, l'accusatif devient sujet : c'était bien l'objet*

#### LT-8

[LT-8](phaenomena/loca-tempora.md#regle) : Accusatif de direction figé (*infitias ire* « nier », *suppetias uenire* « venir au secours », *malam crucem ire*, *uenum dare*) : le nom ne désigne pas un lieu réel.

- `lt-08a` *infitias it*
    - *infitias* : tête *it*, `obl:arg`, MISC `LocFig=Yes`
    - *infitias ire*

#### LT-9

[LT-9](phaenomena/loca-tempora.md#regle) : Plusieurs compléments de lieu ou de temps dont l'un précise l'autre (*apud Heium Messanae*, *hic in urbe*, *postero die mane*, *cras hora sexta*) : chacun dépend du verbe, avec sa propre relation.

- `lt-09a` *apud Heium Messanae deuersatus est*
    - *Messanae* : tête *deuersatus*, `obl:lmod`
    - *deux lieux, chacun dépend du verbe*

#### LT-10

[LT-10](phaenomena/loca-tempora.md#regle) : *abhinc* + accusatif ou ablatif (*abhinc annos trecentos*, *abhinc triennium*) : *abhinc* est `ADV` `advmod:tmod` du verbe, et la durée écoulée dépend de lui en `obl`, comme la mesure avec *ante* et *post* adverbes ([PRE-4](phaenomena/praepositiones.md#regle)).

- `lt-10a` *abhinc annos trecentos fuit Demosthenes*
    - *abhinc* : tête *fuit*, `advmod:tmod`
    - *annos* : tête *abhinc*, `obl`
    - *abhinc + durée écoulée*

#### LT-11

[LT-11](phaenomena/loca-tempora.md#regle) : Temps qu'il fait et conditions du moment : *caelum*, *aer*, *mare*, *uentus*, *aestus*, *annona*, *uilitas*, *caritas*, *otium*, *tumultus* à l'ablatif, seuls ou avec *in* (*mari tranquillo*, *caelo sereno*, *hac annona*, *in otio*).

- `lt-11a` *aquam sumito mari tranquillo*
    - *mari* : tête *sumito*, `obl`
    - *tranquillo* : tête *mari*, `amod`
    - *état de la mer : obl, ni temps ni ablatif absolu*

### Emplois des cas et des constructions

[Emplois des cas et des constructions](phaenomena/usus.md#regle)

#### US-1

[US-1](phaenomena/usus.md#regle) : Couche facultative.

- `us-01` *in urbem uenit*
    - *urbem* : MISC `Usus=Dir`
    - *Usus sur le nom régi, non sur la préposition ; direction (Pinkster I, § 10.7–10.9)*

#### US-2

[US-2](phaenomena/usus.md#regle) : La valeur est prise dans la liste fermée ci-dessous.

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

[US-3](phaenomena/usus.md#regle) : On ne note rien là où l'arbre suffit : sujet, objet (`obj`), complément d'agent (`obl:agent`), second terme de comparaison (`obl:cmp`), ablatif absolu (`advcl:abs`), apostrophe (`vocative`), proposition.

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

[US-4](phaenomena/usus.md#regle) : La valeur s'accorde avec le reste de l'annotation.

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

[US-5](phaenomena/usus.md#regle) : Voix.

- `us-05a` *galeam induitur*
    - *induitur* : MISC `Usus=Autocaus`
    - *passif autocausatif : Usus sur le verbe ; le vêtement reste obj sans valeur (Pinkster I, § 5.20)*
- `us-05b` *Gallia diuisa est in partes tres*
    - *diuisa* : MISC `Usus=Decaus`
    - *passif décausatif : aucun agent concevable (Pinkster I, § 5.18)*

#### US-6

[US-6](phaenomena/usus.md#regle) : Valeurs fixées par la forme.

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

### Déterminants et pronoms : *hic*, *ille*, *is*, *omnis*

[Déterminants et pronoms : *hic*, *ille*, *is*, *omnis*](phaenomena/determinans.md#regle)

#### DET-1

[DET-1](phaenomena/determinans.md#regle) : Pour les lexèmes qui s'emploient aussi bien seuls qu'avec un nom, la catégorie dépend du lemme, non de l'emploi : ils sont `DET` dans les deux emplois.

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

[DET-2](phaenomena/determinans.md#regle) : Les pronoms qui ne s'emploient que seuls sont `PRON` : *ego*, *tu*, *nos*, *uos*, *sui*, *nihil*, *nonnihil*.

- `det-02` *ego nemini quicquam credo*
    - *ego* : `PRON`
    - *pronoms : PRON*
- `det-02b` *nihil uidit*
    - *nihil* : `PRON`
    - *nihil et nemo PRON avec PronType=Neg*

#### DET-3

[DET-3](phaenomena/determinans.md#regle) : L'interrogatif, le relatif et les indéfinis en *qu-* : *quis*, *qui*, *aliquis*, *quispiam*, *quidam*, *quisque*, *unusquisque*, *quilibet* et *quiuis*, ainsi que les interrogatifs indéfinis *ecquis* (*ecqui*) et *numquis* ([INT-3](phaenomena/interrogatio.md#regle)), l'interrogatif renforcé *quisnam* (*quinam*), le relatif indéfini *quisquis*, *quisquam* (*quicquam*), *nemo* et *nonnemo*, qui gardent leur lemme.

- `abs-05` *quibus rebus cognitis Caesar profectus est*
    - *quibus* : tête *rebus*, `det`, `DET`
    - *relatif de liaison dans un ablatif absolu : nsubj:pass, la proposition est racine*
- `rel-03` *diem dicit, qua die conueniant*
    - *qua* : tête *die*, `det`, `DET`, lemme *qui*
    - *relatif déterminant : DET det sous le lemme qui*
- `rel-05` *nescio quid dicas*
    - *quid* : `PRON`, lemme *quis*
    - *interrogative indirecte : ccomp, pas de :relcl*
- `det-01d` *quidam homo omnem pecuniam amisit*
    - *quidam* : `DET`
    - *quidam épithète : DET (DET-3) ; omnis : DET (DET-1)*
- `det-01h` *cuique homini aliqua uirtus est*
    - *cuique* : `DET`
    - *aliqua* : `DET`, lemme *aliquis*
    - *quisque et aliquis épithètes : DET ; aliqua sous le lemme aliquis ; datif de possession prédicat*
- `det-02` *ego nemini quicquam credo*
    - *nemini* : `PRON`, lemme *nemo*
    - *quicquam* : `PRON`, lemme *quisquam*
    - *pronoms : PRON*
- `det-02c` *aliquis uenit*
    - *aliquis* : `PRON`, lemme *aliquis*
    - *aliquis employé seul : PRON*
- `det-03` *quae res te mouet?*
    - *quae* : tête *res*, `det`, `DET`, lemme *quis*
    - *interrogatif accordé à un nom : DET det, lemme quis*
- `det-03e` *quiddam dixit*
    - *quiddam* : `PRON`, lemme *quidam*
    - *quidam employé seul : PRON, lemme quidam (Pinkster, § 11.153)*
- `det-03f` *suum quisque defendit*
    - *quisque* : `PRON`, lemme *quisque*
    - *quisque employé seul : PRON*
- `det-03b` *quis homo uenit?*
    - *quis* : tête *homo*, `det`, `DET`, lemme *quis*
    - *quis accordé à un nom : même analyse que qui uir (DET, lemme quis)*
- `det-03c` *qui uir uenit?*
    - *qui* : tête *uir*, `det`, `DET`, lemme *quis*
    - *qui interrogatif accordé à un nom : DET, lemme quis*
- `det-03d` *qui uocat?*
    - *qui* : tête *uocat*, `nsubj`, `PRON`, lemme *quis*
    - *qui interrogatif employé seul (Ergasilum qui uocat?, Pl. Capt. 833) : PRON, lemme quis*
- `det-03h` *ecquis homo uenit?*
    - *ecquis* : tête *homo*, `det`, `DET`, lemme *ecquis*
    - *ecquis épithète d'un nom : DET det, lemme ecquis*
- `det-03i` *ecquis uenit?*
    - *ecquis* : tête *uenit*, `nsubj`, `PRON`, lemme *ecquis*
    - *ecquis employé seul : PRON*
- `det-03g` *qui potui?*
    - *qui* : `ADV`, lemme *qui*, traits `PronType=Int`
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

[DET-4](phaenomena/determinans.md#regle) : *unus* est `NUM` (`NumType=Card`), `nummod` avec un nom, quel que soit son sens (« un », « seul »).

- `det-04` *unus homo uenit*
    - *unus* : tête *homo*, `nummod`, `NUM`, traits `NumType=Card`
    - *unus : NUM, nummod*
- `det-04b` *uni tibi credo*
    - *uni* : tête *tibi*, `nummod`, `NUM`
    - *unus au sens de « seul » : NUM nummod*

#### DET-5

[DET-5](phaenomena/determinans.md#regle) : Relation.

- `gen-08` *illum uidi*
    - *illum* : tête *uidi*, `obj`
    - *la catégorie dépend du lemme : ille employé seul reste DET*
- `det-01a` *hic liber et illa domus placent*
    - *hic* : tête *liber*, `det`
    - *illa* : tête *domus*, `det`
    - *déterminants accordés à un nom : DET det*
- `det-01b` *ipse idem dixit*
    - *ipse* : tête *dixit*, `nsubj`
    - *idem* : tête *dixit*, `obj`
    - *is, idem, ipse*
- `det-01e` *uterque fugit cum toto exercitu*
    - *uterque* : tête *fugit*, `nsubj`
    - *alter, uterque, totus, solus, cunctus, reliquus*
- `det-05` *liber meus est*
    - *meus* : racine
    - *DET attribut : tête de la proposition*
- `det-03j` *nemo homo uenit*
    - *nemo* : `det`
    - *nemo épithète : DET det, comme quis homo (I, § 11.27)*

#### DET-6

[DET-6](phaenomena/determinans.md#regle) : Plusieurs déterminants ou pronoms ensemble.

- `det-06a` *nemo quisquam uenit*
    - *nemo* : tête *uenit*, `nsubj`
    - *quisquam* : tête *nemo*, `det`
    - *nemo quisquam : nemo tête*
- `det-06b` *optimus quisque tacet*
    - *optimus* : tête *tacet*, `nsubj`
    - *quisque* : tête *optimus*, `det`
    - *optimus quisque : adjectif substantivé tête*

### Discours rapporté

[Discours rapporté](phaenomena/oratio.md#regle)

#### OR-1

[OR-1](phaenomena/oratio.md#regle) : Le discours direct dépend du verbe de parole en `ccomp:reported`, quelle que soit la place du verbe : avant le discours, après lui ou en incise.

- `or-01a` *uenio, inquit, Romam*
    - *uenio* : tête *inquit*, `ccomp:reported`
    - *inquit* : racine, `VERB`, lemme *inquam*
    - *inquit en incise : le discours dépend de lui en ccomp:reported ; inquit est la racine*
- `or-01b` *Marcus dixit: ueni*
    - *ueni* : tête *dixit*, `ccomp:reported`
    - *verbe de parole avant le discours, deux-points : un seul arbre*
- `or-01c` *ueni, ait*
    - *ueni* : tête *ait*, `ccomp:reported`
    - *verbe de parole après le discours*
- `or-02d` *ait: num uenis?*
    - *uenis* : tête *ait*, `ccomp:reported`
    - *question directe dans un discours direct : num reste discourse, la question n'est pas indirecte*
- `or-01e` *tum Scipio: ueniam*
    - *ueniam* : tête *Scipio*, `parataxis`
    - *verbe de parole absent : Scipio promu, le discours en parataxis (Cic. rep. 1.14 ; II, § 14.25, 19.67)*

#### OR-2

[OR-2](phaenomena/oratio.md#regle) : Avec un verbe de parole passif ou impersonnel (*dictum est*, *scriptum est*, *legitur*, *dicitur*), le discours direct est `csubj:reported`.

- `or-02` *dictum est: ama deum*
    - *ama* : tête *dictum*, `csubj:reported`
    - *verbe de parole passif : csubj:reported*
- `or-02b` *legitur: diligite*
    - *diligite* : tête *legitur*, `csubj:reported`
    - *verbe de parole passif simple : discours direct csubj:reported*
- `or-02c` *legitur: diligite, fratres*
    - *diligite* : tête *legitur*, `csubj:reported`
    - *apostrophe dans un discours direct au passif : vocative du prédicat du discours, même en csubj:reported*

#### OR-3

[OR-3](phaenomena/oratio.md#regle) : Le verbe de parole et la première phrase du discours forment un seul arbre, même si un deux-points les sépare.

- `or-01b` *Marcus dixit: ueni*
    - *dixit* : racine
    - *ueni* : tête *dixit*, `ccomp:reported`
    - *verbe de parole avant le discours, deux-points : un seul arbre*
- `or-03b` *respondit: nolo*
    - *nolo* : tête *respondit*, `ccomp:reported`
    - *deux-points : le verbe de parole et la première phrase du discours forment un seul arbre*

#### OR-4

[OR-4](phaenomena/oratio.md#regle) : Un verbe d'opinion, de demande ou de perception employé en parenthèse dépend du prédicat de la proposition en `parataxis:reporting`.

- `or-04a` *parce, precor, mihi*
    - *precor* : tête *parce*, `parataxis:reporting`
    - *verbe de demande en parenthèse : parataxis:reporting*
- `or-04b` *uenit, credo, Marcus*
    - *credo* : tête *uenit*, `parataxis:reporting`
    - *verbe d'opinion en parenthèse*
- `voc-06c` *dic, quaeso, quid uelis*
    - *quaeso* : tête *dic*, `parataxis:reporting`
    - *quaeso en incise : parataxis:reporting*

#### OR-5

[OR-5](phaenomena/oratio.md#regle) : Un mot qui prépare le discours (*hoc*, *haec*, *sic*, *ita*) garde sa relation : `obj` pour *hoc*, `advmod` pour *sic*.

- `or-05` *sic respondit: nolo*
    - *sic* : tête *respondit*, `advmod`
    - *nolo* : tête *respondit*, `ccomp:reported`
    - *mot qui prépare le discours : il garde sa relation, le discours reste ccomp:reported*
- `or-05b` *hoc dixit: abi*
    - *hoc* : tête *dixit*, `obj`
    - *abi* : tête *dixit*, `ccomp:reported`

#### OR-6

[OR-6](phaenomena/oratio.md#regle) : Discours indirect :

- `or-06a` *se Romam iturum esse*
    - *se* : tête *iturum*, `nsubj`
    - *iturum* : racine
    - *discours indirect libre : l'infinitif est racine, l'accusatif nsubj*
- `or-06b` *Caesar in Galliam reuerteretur*
    - *reuerteretur* : racine
    - *ordre au subjonctif dans le discours indirect : racine*

#### OR-7

[OR-7](phaenomena/oratio.md#regle) : Une citation employée comme un nom (*hoc ipsum « honeste, sapienter, iuste »*) reçoit la relation de sa fonction (`nsubj`, `obj`, `nmod`).

- `or-07` *hoc ipsum honeste laudat*
    - *hoc* : tête *honeste*, `det`
    - *honeste* : tête *laudat*, `obj`
    - *citation employée comme un nom : relation de sa fonction, hoc son det*
- `or-07b` *illud «caue» placet*
    - *caue* : tête *placet*, `nsubj`
    - *citation employée comme sujet : nsubj*

### Subordonnées circonstancielles

[Subordonnées circonstancielles](phaenomena/circumstantiales.md#regle)

#### CIR-1

[CIR-1](phaenomena/circumstantiales.md#regle) : Une proposition circonstancielle dépend du prédicat qu'elle modifie en `advcl`, sans sous-type de sens.

- `ut-02a` *uenit ut uideret*
    - *ut* : tête *uideret*, `mark`, `SCONJ`
    - *finale circonstancielle : advcl*
- `cir-01a` *cum uenisset, abiit*
    - *cum* : tête *uenisset*, `mark`, `SCONJ`
    - *uenisset* : tête *abiit*, `advcl`
    - *circonstancielle : advcl sans sous-type, subordonnant SCONJ mark*
- `cir-01b` *dixit se abiturum si pluisset*
    - *pluisset* : tête *abiturum*, `advcl`
    - *circonstancielle dans une autre subordonnée : advcl du prédicat qu'elle modifie*

#### CIR-2

[CIR-2](phaenomena/circumstantiales.md#regle) : Sont `SCONJ` :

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
    - *dum* : tête *legit*, `mark`, `SCONJ`
    - *quia* : tête *fessus*, `mark`, `SCONJ`
    - *postquam* : tête *cenauit*, `mark`, `SCONJ`
    - *subordonnants : SCONJ (dum, quia, quamquam, postquam, licet)*
- `cir-02b` *licet fremant, manebo*
    - *licet* : tête *fremant*, `mark`, `SCONJ`
    - *licet employé comme conjonction : SCONJ*
- `cir-02c` *ubi uenit, dixit*
    - *ubi* : tête *uenit*, `mark`, `SCONJ`
    - *ubi temporel : SCONJ mark*
- `cir-02e` *efficite qui detur tibi*
    - *qui* : tête *detur*, `mark`, `SCONJ`
    - *qui archaïque au sens d'ut*

#### CIR-3

[CIR-3](phaenomena/circumstantiales.md#regle) : Au sens de lieu, *ubi*, *unde*, *quo* et *qua* sont des adverbes relatifs, non des subordonnants.

- `rel-02c` *ibo quo uoles*
    - *quo* : tête *uoles*, `advmod:lmod`, `ADV`
    - *uoles* : tête *ibo*, `advcl:relcl`
    - *relative autonome circonstancielle, adverbe relatif de lieu : advcl:relcl*
- `cir-02c` *ubi uenit, dixit*
    - *ubi* : `SCONJ`
    - *ubi temporel : SCONJ mark*
- `cir-03` *locus ubi pugnatum est*
    - *ubi* : tête *pugnatum*, `advmod:lmod`, `ADV`
    - *pugnatum* : tête *locus*, `acl:relcl`
    - *ubi de lieu après antécédent : ADV advmod:lmod, proposition acl:relcl*

#### CIR-4

[CIR-4](phaenomena/circumstantiales.md#regle) : La place de la proposition n'y change rien : avant, après ou à l'intérieur de la principale, elle dépend du même prédicat.

- `cor-01` *ut sementem feceris, ita metes*
    - *feceris* : tête *metes*, `advcl:cmp`
    - *ita* : tête *metes*, `advmod`
    - *ut… ita : la comparative advcl:cmp du prédicat principal, ita advmod du même prédicat*
- `cir-04` *cum uenerit, tum loquar*
    - *uenerit* : tête *loquar*, `advcl`
    - *tum* : tête *loquar*, `advmod:tmod`
    - *corrélatif tum : advmod:tmod du prédicat principal ; la subordonnée ne s'y rattache pas ; cum + verbe fini… tum n'est pas une coordination (CIR, test 2)*

#### CIR-5

[CIR-5](phaenomena/circumstantiales.md#regle) : Subordonnants composés :

- `cir-05a` *simul ac uenit, abiit*
    - *simul* : tête *uenit*, `mark`, `ADV`
    - *ac* : tête *simul*, `fixed`
    - *subordonnant composé contigu : premier mot mark, qui garde sa catégorie (FIX-1), les suivants fixed*
- `cir-05b` *prius abiit quam uenimus*
    - *prius* : tête *abiit*, `advmod:tmod`
    - *quam* : tête *uenimus*, `mark`
    - *uenimus* : tête *abiit*, `advcl`
    - *prius… quam séparés : prius advmod:tmod du prédicat principal, quam mark de la subordonnée*
- `cir-05c` *pro eo quod fecit, laudatur*
    - *eo* : tête *laudatur*, `obl`
    - *fecit* : tête *eo*, `acl`
    - *pro eo quod : eo obl, la proposition en quod acl de eo*
- `pre-07b` *ante quam uenit, abiit*
    - *ante* : `ADV`
    - *quam* : tête *ante*, `fixed`
    - *ante quam écrit en deux mots : subordonnant composé*

#### CIR-6

[CIR-6](phaenomena/circumstantiales.md#regle) : Une subordonnée sans verbe (*si quis*, *si forte*, *quamquam fessus*, *etsi iratus*, *nemo nisi Petrus*) prend pour tête le reste promu selon [ELL-1](phaenomena/ellipsis.md#regle).

- `cir-06a` *quamquam fessus pugnauit*
    - *quamquam* : tête *fessus*, `mark`
    - *fessus* : tête *pugnauit*, `advcl`
    - *subordonnée sans verbe : le reste promu advcl, le subordonnant son mark*
- `cir-06b` *nemo nisi Petrus uenit*
    - *nisi* : tête *Petrus*, `mark`, `SCONJ`
    - *Petrus* : `advcl`
    - *nisi « sauf » après une négation : advcl, non advcl:cmp (tête non fixée par la norme : relation seule)*

#### CIR-7

[CIR-7](phaenomena/circumstantiales.md#regle) : *quamquam*, *etsi* ou *tametsi* en tête d'une phrase indépendante, au sens de « et pourtant » (*quamquam quid loquor ?*), restent `SCONJ` `mark`.

- `cir-07` *quamquam quid loquor?*
    - *quamquam* : tête *loquor*, `mark`, `SCONJ`
    - *loquor* : racine
    - *quamquam en tête d'une indépendante : mark, la proposition reste racine*
- `cir-07b` *etsi quid dicam*
    - *etsi* : tête *dicam*, `mark`, `SCONJ`
    - *dicam* : racine
    - *etsi « et pourtant » en tête de phrase : SCONJ mark, sa proposition racine*

#### CIR-8

[CIR-8](phaenomena/circumstantiales.md#regle) : Deux subordonnées coordonnées : la seconde dépend de la première en `conj` ([CO-1](phaenomena/coordinatio.md#regle)).

- `cir-08a` *si manseris et si abieris, gaudebo*
    - *si* : tête *abieris*, `mark`
    - *abieris* : tête *manseris*, `conj`
    - *deux subordonnées coordonnées, chacune avec son subordonnant : la seconde conj de la première*
- `cir-08b` *si uenies et manebis, gaudebo*
    - *si* : tête *uenies*, `mark`
    - *manebis* : tête *uenies*, `conj`
    - *subordonnant non répété : il ne se rattache qu'au premier conjoint*

#### CIR-9

[CIR-9](phaenomena/circumstantiales.md#regle) : Subordination « inversée » : quand *cum*, *donec* ou *ni* introduisent l'événement principal (*uix agmen processerat, cum Galli…* ; *labebar longius, ni me retinuissem*), la forme décide, non le sens.

- `cir-09a` *uix agmen processerat cum Galli instant*
    - *processerat* : racine
    - *instant* : tête *processerat*, `advcl`
    - *cum inversé : la forme décide*

#### CIR-10

[CIR-10](phaenomena/circumstantiales.md#regle) : Subordonnants accumulés (*nisi si*, *nisi quod*, *praeterquam quod*, *praeterquam si*, *quasi si*, *tamquam si*, *ut si*, *ac si*, *ut ne*) : ils ne forment pas une expression figée ([FIX-2](phaenomena/fixed.md#regle)).

- `cir-10a` *non ibo nisi si iusseris*
    - *nisi* : tête *iusseris*, `mark`
    - *si* : tête *iusseris*, `mark`
    - *nisi si : deux mark*

#### CIR-11

[CIR-11](phaenomena/circumstantiales.md#regle) : Cause niée puis cause vraie (*non quo… sed quia*, *non quod… sed*, *non quin… sed quia*) : les deux propositions sont coordonnées.

- `cir-11a` *taceo non quo timeam sed quia pudet*
    - *non* : tête *timeam*, `advmod:neg`
    - *quo* : tête *timeam*, `mark`
    - *timeam* : tête *taceo*, `advcl`
    - *pudet* : tête *timeam*, `conj`
    - *cause niée, puis cause vraie*

#### CIR-12

[CIR-12](phaenomena/circumstantiales.md#regle) : Mot de liaison en tête d'une principale qui suit sa subordonnée (*si…, at…*, *cum…, et…*, *si…, ergo…*, *ubi…, tum…*) : il n'y a pas de coordination entre la subordonnée et la principale.

- `cir-12a` *si non potes at certe uelis*
    - *potes* : tête *uelis*, `advcl`
    - *at* : tête *uelis*, `cc`
    - *at en tête de l'apodose : cc sans conj*

#### CIR-13

[CIR-13](phaenomena/circumstantiales.md#regle) : Subordonnée qui commente l'énoncé et non le fait (*ut ita dicam*, *ne multa dicam*, *nisi fallor*, *si quaeris*, *si me amas*) : elle garde la relation que lui donne son subordonnant, `advcl` du prédicat principal, et `advcl` du mot commenté si elle ne porte que sur lui.

- `cir-13a` *ut ita dicam mors dormit*
    - *dicam* : tête *dormit*, `advcl`
    - *ut ita dicam : advcl, non parataxis*
- `cor-06f` *quantum scio, abiit*
    - *scio* : tête *abiit*, `advcl:cmp`
    - *quantum scio : comparative, comme quantum potest*
- `cir-13f` *quod sciam, abiit*
    - *sciam* : tête *abiit*, `advcl:relcl`
    - *quod sciam : relative autonome*

#### CIR-14

[CIR-14](phaenomena/circumstantiales.md#regle) : Condition sans subordonnant.

- `cir-14a` *absque te esset perissem*
    - *te* : tête *esset*, `obl`
    - *esset* : tête *perissem*, `advcl`
    - *absque te esset*

### Interrogation

[Interrogation](phaenomena/interrogatio.md#regle)

#### INT-1

[INT-1](phaenomena/interrogatio.md#regle) : Une question directe n'a pas de structure propre.

- `rel-05` *nescio quid dicas*
    - *quid* : tête *dicas*, `obj`
    - *interrogative indirecte : ccomp, pas de :relcl*
- `det-03` *quae res te mouet?*
    - *quae* : tête *res*, `det`
    - *interrogatif accordé à un nom : DET det, lemme quis*
- `int-01a` *quis uenit?*
    - *quis* : tête *uenit*, `nsubj`, `PRON`, lemme *quis*
    - *uenit* : racine
    - *pronom interrogatif : garde sa fonction ; racine = le prédicat*
- `int-01b` *ubi es?*
    - *ubi* : tête *es*, `advmod:lmod`, `ADV`
    - *adverbes interrogatifs de lieu, de temps et autres*
- `int-01c` *quando uenies?*
    - *quando* : tête *uenies*, `advmod:tmod`, `ADV`
- `int-01d` *quare fugis?*
    - *quare* : tête *fugis*, `advmod`, `ADV`, non découpé
    - *quare : adverbe simple, non découpé*

#### INT-2

[INT-2](phaenomena/interrogatio.md#regle) : L'enclitique *-ne* est un token séparé de son hôte, dans un mot multi-tokens (*potesne* → *potes* + *ne*), comme *-que* ([CO-3](phaenomena/coordinatio.md#regle)).

- `int-02` *uidesne?*
    - *ne* : tête *uides*, `discourse`, `PART`, lemme *ne*, découpé dans *uidesne*
    - *-ne enclitique : token séparé, PART discourse du prédicat*
- `int-02b` *tune uenis?*
    - *ne* : tête *uenis*, `discourse`
    - *-ne sur un mot qui n'est pas le prédicat : il dépend du prédicat*
- `int-05e` *quaero ueneritne*
    - *ne* : lemme *ne*, découpé dans *ueneritne*
    - *-ne en question indirecte : marque de subordination, PART mark du prédicat de la question (Pinkster § 15.50)*
- `int-05f` *uenitne?*
    - *ne* : tête *uenit*, `discourse`, `PART`
    - *-ne en question directe : PART discourse, la phrase a sa force propre*

#### INT-3

[INT-3](phaenomena/interrogatio.md#regle) : Les particules interrogatives *num*, *nonne*, *numquid*, *ecquid*, *utrum*, *utrumne* et *an* sont `PART`.

- `det-03h` *ecquis homo uenit?*
    - *ecquis* : `DET`
    - *ecquis épithète d'un nom : DET det, lemme ecquis*
- `det-03i` *ecquis uenit?*
    - *ecquis* : `PRON`
    - *ecquis employé seul : PRON*
- `int-03` *num dubitas?*
    - *num* : tête *dubitas*, `discourse`, `PART`
    - *num, nonne : PART discourse dans une question directe*
- `int-03b` *nonne uides?*
    - *nonne* : tête *uides*, `discourse`, `PART`
- `int-04a` *utrum uenis an manes?*
    - *utrum* : `PART`
    - *utrum… an : le second membre conj du premier, an son coordonnant CCONJ cc, utrum discourse du premier*
- `int-04b` *an amas?*
    - *an* : `PART`
    - *an seul ouvrant une question simple : PART discourse, non CCONJ*
- `or-02d` *ait: num uenis?*
    - *num* : tête *uenis*, `discourse`, `PART`
    - *question directe dans un discours direct : num reste discourse, la question n'est pas indirecte*
- `int-03c` *utrumne uirum malis?*
    - *utrumne* : tête *malis*, `discourse`, `PART`
    - *utrumne, une seule particule (I, § 6.20 ; Cic. Inv. 1.51)*

#### INT-4

[INT-4](phaenomena/interrogatio.md#regle) : Question double (*utrum… an…*, *-ne… an…*, *… an…*) : le second membre est `conj` du premier ([CO-1](phaenomena/coordinatio.md#regle)), et *an* en est le coordonnant `CCONJ` `cc`.

- `int-04a` *utrum uenis an manes?*
    - *utrum* : tête *uenis*, `discourse`
    - *an* : tête *manes*, `cc`, `CCONJ`
    - *manes* : tête *uenis*, `conj`
    - *utrum… an : le second membre conj du premier, an son coordonnant CCONJ cc, utrum discourse du premier*
- `int-04b` *an amas?*
    - *an* : tête *amas*, `discourse`, `PART`
    - *an seul ouvrant une question simple : PART discourse, non CCONJ*
- `int-04c` *uenis necne?*
    - *necne* : tête *uenis*, `conj`, `ADV`
    - *necne : second membre réduit, conj du premier prédicat*

#### INT-5

[INT-5](phaenomena/interrogatio.md#regle) : Une question indirecte est `ccomp` du verbe qui la régit.

- `int-05a` *quaero num ueniat*
    - *num* : tête *ueniat*, `mark`, `PART`
    - *ueniat* : tête *quaero*, `ccomp`
    - *question indirecte : ccomp ; la particule mark (INT-5)*
- `int-05e` *quaero ueneritne*
    - *ne* : tête *uenerit*, `mark`, `PART`
    - *-ne en question indirecte : marque de subordination, PART mark du prédicat de la question (Pinkster § 15.50)*
- `int-05f` *uenitne?*
    - *ne* : `discourse`
    - *-ne en question directe : PART discourse, la phrase a sa force propre*
- `int-05b` *incertum est utrum ueniat*
    - *utrum* : tête *ueniat*, `mark`
    - *ueniat* : tête *incertum*, `csubj`
    - *question indirecte sujet : csubj*
- `int-05c` *quaeritur utrum mundus aeternus sit*
    - *aeternus* : tête *quaeritur*, `csubj:pass`
    - *question indirecte après un passif : csubj:pass*
- `int-05d` *scio ubi sit*
    - *ubi* : tête *sit*, `advmod:lmod`
    - *sit* : tête *scio*, `ccomp`
    - *l'adverbe interrogatif garde sa fonction : pas de mark*
- `neg-01b` *haud scio an ueniat*
    - *an* : tête *ueniat*, `mark`

#### INT-6

[INT-6](phaenomena/interrogatio.md#regle) : *si* interrogatif (*quaero si*, *exspecto si*, *uide si*) et *ne* non enclitique de « pseudo-interrogative » (*uide ne*) sont `SCONJ` `mark`, comme ailleurs.

- `int-06a` *quaero si ueniat*
    - *si* : tête *ueniat*, `mark`, `SCONJ`
    - *ueniat* : tête *quaero*, `ccomp`
    - *si interrogatif : SCONJ mark, la proposition ccomp*
- `int-06b` *uide ne cadas*
    - *ne* : tête *cadas*, `mark`, `SCONJ`
    - *cadas* : tête *uide*, `ccomp`
    - *uide ne : ne SCONJ mark, ccomp*

#### INT-7

[INT-7](phaenomena/interrogatio.md#regle) : *nescio quis*, *nescio quid*, *nescio qui* + nom, *nescio quomodo*, *nescio an* employés comme indéfinis, en tant que constituant d'une autre proposition et sans verbe propre (*grande nescio quid parat*, *nescio qua dulcedine*), forment une expression figée.

- `int-07` *grande nescio quid parat*
    - *nescio* : tête *parat*, `obj`
    - *quid* : tête *nescio*, `fixed`
    - *nescio quid indéfini : nescio tête avec la relation du constituant, quid fixed*
- `int-07b` *nescio quid paret*
    - *quid* : tête *paret*, `obj`
    - *paret* : tête *nescio*, `ccomp`
    - *l'interrogatif a son propre verbe : interrogative indirecte (INT-5), pas d'expression figée*
- `int-07c` *nescio qua dulcedine capitur*
    - *nescio* : tête *dulcedine*, `det`
    - *qua* : tête *nescio*, `fixed`
    - *nescio qui + nom : nescio det du nom*
- `int-07d` *nescio quem uideo*
    - *nescio* : tête *uideo*, `obj`
    - *quem* : tête *nescio*, `fixed`
    - *nescio quem : quis décliné dans l'expression figée (I, § 7.135)*

#### INT-8

[INT-8](phaenomena/interrogatio.md#regle) : Une question sans verbe (*quid ?*, *quid tum ?*, *cur ?*, *quo mihi fortunam ?*) suit [SV-1](phaenomena/sine-verbo.md#regle) et [ELL-1](phaenomena/ellipsis.md#regle) : le reste promu est la racine.

- `int-08a` *quid tum?*
    - *quid* : racine, `PRON`
    - *tum* : tête *quid*, `orphan`
    - *question sans verbe : le reste promu est la racine (obj avant advmod)*
- `int-08b` *quid?*
    - *quid* : racine, `PRON`
    - *quid ? seul : PRON racine*

#### INT-9

[INT-9](phaenomena/interrogatio.md#regle) : Une exclamation (*quam magnus !*, *ut…!*, *qualis artifex pereo !*) se traite comme une question directe : *quam* et *ut* exclamatifs sont `ADV` `advmod` du mot qu'ils modifient, et *qualis* garde sa fonction.

- `int-09` *quam magnus est!*
    - *quam* : tête *magnus*, `advmod`, `ADV`
    - *quam exclamatif : ADV advmod du mot qu'il modifie*
- `int-09b` *ut fallit!*
    - *ut* : tête *fallit*, `advmod`, `ADV`
    - *ut exclamatif : ADV advmod du mot modifié*

#### INT-10

[INT-10](phaenomena/interrogatio.md#regle) : Accusatif proleptique (« pseudo-objet ») : un accusatif du verbe principal qui est en même temps le sujet de la proposition objet (*nosti Marcellum quam tardus sit*) est `obj` du verbe principal.

- `int-10` *nosti hominem quam tardus sit*
    - *hominem* : tête *nosti*, `obj`
    - *tardus* : tête *nosti*, `ccomp`
    - *accusatif proleptique : obj du verbe principal, la question indirecte reste ccomp (Pinkster I, § 9.17)*

#### INT-11

[INT-11](phaenomena/interrogatio.md#regle) : *si*, *quasi*, *tamquam* : argument ou circonstant.

- `int-11a` *circumfunduntur si aditum reperiant*
    - *reperiant* : tête *circumfunduntur*, `advcl`
    - *si « pour voir si » après un verbe d'action*
- `int-11b` *simulat quasi eat*
    - *eat* : tête *simulat*, `ccomp`
    - *simulo quasi : argument*

### Négation

[Négation](phaenomena/negatio.md#regle)

#### NEG-1

[NEG-1](phaenomena/negatio.md#regle) : *non*, *haud* et l'adverbe *nē* (prohibitif, et premier élément de *ne… quidem*) sont `PART`, avec le trait `Polarity=Neg`, et dépendent du mot qu'ils nient en `advmod:neg`.

- `cop-01c` *uita non est breuis*
    - *non* : tête *breuis*, `advmod:neg`, `PART`, traits `Polarity=Neg`
    - *la négation de la proposition dépend du prédicat nominal, non de la copule*
- `neg-01` *non uenit*
    - *non* : tête *uenit*, `advmod:neg`, `PART`, traits `Polarity=Neg`
    - *négation de proposition : PART advmod:neg du verbe, Polarity=Neg*
- `neg-01b` *haud scio an ueniat*
    - *haud* : tête *scio*, `advmod:neg`, `PART`, traits `Polarity=Neg`
- `neg-03a` *ne timete*
    - *ne* : tête *timete*, `advmod:neg`, `PART`, traits `Polarity=Neg`
    - *ne prohibitif dans une indépendante : PART advmod:neg*

#### NEG-2

[NEG-2](phaenomena/negatio.md#regle) : Négation de proposition : quand la négation porte sur l'ensemble de la proposition, le négateur dépend du prédicat.

- `cop-01c` *uita non est breuis*
    - *non* : tête *breuis*, `advmod:neg`
    - *la négation de la proposition dépend du prédicat nominal, non de la copule*
- `obq-03` *non scholae sed uitae discimus*
    - *non* : tête *scholae*, `advmod:neg`
    - *datif d'intérêt : obl ; négation locale sur le constituant*
- `ut-01f` *efficit ut non timeam*
    - *non* : tête *timeam*, `advmod:neg`
    - *ut non : ccomp, non nie le verbe de la complétive*
- `neg-01` *non uenit*
    - *non* : tête *uenit*, `advmod:neg`
    - *négation de proposition : PART advmod:neg du verbe, Polarity=Neg*
- `neg-02a` *non magnum modum habet*
    - *non* : tête *magnum*, `advmod:neg`
    - *négation locale : le négateur dépend du constituant nié*
- `neg-02b` *non puto esse uenales*
    - *non* : tête *puto*, `advmod:neg`
    - *la négation reste où elle est écrite, même si elle porte sur l'infinitive*
- `neg-02c` *in deo non sunt accidentia*
    - *non* : tête *sunt*, `advmod:neg`
    - *exemple de la fiche : in deo non sunt accidentia, non dépend de sunt*

#### NEG-3

[NEG-3](phaenomena/negatio.md#regle) : *nē* adverbe et *nē* conjonction sont deux mots, avec le même lemme *ne*.

- `ut-01a` *timeo ne ueniat*
    - *ne* : tête *ueniat*, `mark`, `SCONJ`
    - *crainte : ne SCONJ mark, la proposition ccomp*
- `int-06b` *uide ne cadas*
    - *ne* : tête *cadas*, `mark`, `SCONJ`
    - *uide ne : ne SCONJ mark, ccomp*
- `neg-03a` *ne timete*
    - *ne* : tête *timete*, `advmod:neg`, `PART`
    - *ne prohibitif dans une indépendante : PART advmod:neg*
- `neg-03b` *cauebat ne caderet*
    - *ne* : tête *caderet*, `mark`, `SCONJ`
    - *ne subordonnant : SCONJ mark*

#### NEG-4

[NEG-4](phaenomena/negatio.md#regle) : *ne… quidem* : *ne* (`PART` `advmod:neg`) et *quidem* (`PART` `discourse`) dépendent tous deux du mot qu'ils encadrent, qui est le mot mis en relief (*ne epistula quidem* : *epistula*).

- `neg-04a` *ne epistulam quidem misit*
    - *ne* : tête *epistulam*, `advmod:neg`, `PART`
    - *quidem* : tête *epistulam*, `discourse`, `PART`
    - *ne… quidem : tous deux dépendent du mot mis en relief*
- `neg-04b` *ne quidem uenit*
    - *ne* : tête *uenit*, `advmod:neg`
    - *quidem* : tête *ne*, `fixed`
    - *ne quidem en contact : quidem fixed de ne*

#### NEG-5

[NEG-5](phaenomena/negatio.md#regle) : *nec*, *neque*, *neue* et *neu* sont `CCONJ` avec `Polarity=Neg`, et ne sont jamais découpés ([CO-3](phaenomena/coordinatio.md#regle)).

- `co-02d` *nec uenit nec scripsit*
    - *nec* : tête *uenit*, `cc`, `CCONJ`, traits `Polarity=Neg`
    - *nec* : tête *scripsit*, `cc`
    - *nec… nec : chaque nec est cc de son conjoint ; nec n'est pas découpé, lemme neque*
- `neg-05` *nec Caesar uenit*
    - *nec* : tête *Caesar*, `advmod:neg`, `PART`, traits `Polarity=Neg`
    - *nec « pas même », sans conjoint : PART advmod:neg du mot mis en relief*

#### NEG-6

[NEG-6](phaenomena/negatio.md#regle) : Les mots négatifs gardent leur catégorie et leur fonction, avec le trait `PronType=Neg` :

- `det-02b` *nihil uidit*
    - *nihil* : `PRON`, traits `PronType=Neg`
    - *nihil et nemo PRON avec PronType=Neg*
- `neg-06a` *numquam uenit*
    - *numquam* : tête *uenit*, `advmod:tmod`, `ADV`, traits `PronType=Neg`
    - *numquam ADV advmod:tmod*
- `neg-06e` *nusquam latet*
    - *nusquam* : tête *latet*, `advmod:lmod`, `ADV`
    - *nusquam ADV advmod:lmod*
- `neg-06b` *nihil moror*
    - *nihil* : tête *moror*, `obl`
    - *nihil adverbial : obl*
- `neg-06c` *nulla spes erat*
    - *nulla* : `DET`, traits `PronType=Neg`
    - *nullus DET*
- `neg-06f` *nequaquam cessit*
    - *nequaquam* : tête *cessit*, `advmod`, `ADV`
    - *nequaquam ADV advmod*
- `neg-06d` *nonnulli uenerunt*
    - *nonnulli* : `DET`, non découpé
    - *nonnulli : un seul mot*
- `neg-08a` *nemo non uenit*
    - *nemo* : `PRON`
    - *deux négations : chacune son analyse, aucune fusion*

#### NEG-7

[NEG-7](phaenomena/negatio.md#regle) : Une négation reste seule quand le reste de la proposition est sous-entendu : *an non ?*, *si non*, *uel non*, *non ego*.

- `neg-07a` *uenies an non?*
    - *non* : tête *uenies*, `conj`
    - *négation seule, reste promu : non conj du premier prédicat, an son cc*
- `neg-07c` *non ego*
    - *non* : tête *ego*, `orphan`
    - *ego* : racine
    - *non ego : ego promu selon ELL-1, non orphan*
- `neg-07b` *si non, abibo*
    - *non* : tête *abibo*, `advcl`
    - *si non : non promu prend la relation advcl de la proposition absente*

#### NEG-8

[NEG-8](phaenomena/negatio.md#regle) : Plusieurs négations dans une proposition (*non nihil*, *nemo non*, *non nescio*, *neque… non*) : chaque négateur reçoit sa propre analyse selon NEG-1 à NEG-6.

- `neg-08a` *nemo non uenit*
    - *nemo* : tête *uenit*, `nsubj`
    - *non* : tête *uenit*, `advmod:neg`
    - *deux négations : chacune son analyse, aucune fusion*
- `neg-08b` *non nihil profecit*
    - *non* : tête *nihil*, `advmod:neg`
    - *nihil* : tête *profecit*, `obl`
    - *non nihil : non nie nihil (négation locale)*

#### NEG-9

[NEG-9](phaenomena/negatio.md#regle) : *nolo* est un verbe (`VERB`) : *noli* + infinitif suit la règle des verbes de volonté (infinitif `xcomp`, [ACI-2](phaenomena/accusativus-cum-infinitivo.md#regle)).

- `or-05` *sic respondit: nolo*
    - *nolo* : `VERB`
    - *mot qui prépare le discours : il garde sa relation, le discours reste ccomp:reported*
- `neg-01b` *haud scio an ueniat*
    - *an* : tête *ueniat*, `mark`
    - *ueniat* : tête *scio*, `ccomp`
- `neg-09a` *noli abire*
    - *noli* : `VERB`, lemme *nolo*
    - *abire* : tête *noli*, `xcomp`
    - *noli + infinitif : nolo VERB, l'infinitif xcomp*
- `neg-09b` *caue facias*
    - *facias* : tête *caue*, `ccomp`
    - *caue + subjonctif sans subordonnant : ccomp*

#### NEG-10

[NEG-10](phaenomena/negatio.md#regle) : *minus* employé comme négation atténuée (*minus probari* « ne pas être approuvé ») reste l'adverbe *minus* (lemme *parum*, `ADV`) en `advmod` du mot qu'il modifie, sans `Polarity=Neg` : seuls les négateurs de NEG-1 (*non*, *haud*, *ne* adverbe) et *nec* « pas même » (NEG-5) sont `advmod:neg`.

- `neg-10a` *id minus probatur*
    - *minus* : tête *probatur*, `advmod`, `ADV`, lemme *parum*
    - *minus, négation atténuée : ADV advmod sous le lemme parum, non advmod:neg (Pinkster I, § 8.20)*
- `neg-10b` *si minus, scribe*
    - *minus* : tête *scribe*, `advcl`
    - *si minus « sinon » : minus reste promu, advcl*

#### NEG-11

[NEG-11](phaenomena/negatio.md#regle) : *nullus* « pas du tout » accordé avec un sujet ou un objet déterminé (*is nullus uenit*, *tu nullus affueris*) ne quantifie pas le nom : il nie l'action.

- `neg-11a` *is nullus uenit*
    - *nullus* : tête *uenit*, `advcl:pred`
    - *nullus « pas du tout »*

#### NEG-12

[NEG-12](phaenomena/negatio.md#regle) : Négation détaillée : après un mot négatif, *neque… neque*, *nec… nec* ou *aut… aut* énumèrent ce qu'il nie (*neminem, neque amicum neque cognatum*).

- `neg-12a` *neminem habeo neque amicum neque cognatum*
    - *neque* : tête *amicum*, `cc`
    - *amicum* : tête *neminem*, `appos`
    - *cognatum* : tête *amicum*, `conj`
    - *négation détaillée par neque… neque*

### Particules et connecteurs

[Particules et connecteurs](phaenomena/particulae.md#regle)

#### PAR-1

[PAR-1](phaenomena/particulae.md#regle) : Les coordonnants gardent leur analyse quand ils relient deux phrases : *et*, *-que*, *atque*, *ac*, *nec*, *neque*, *aut*, *uel*, *sed*, *at*, *ast*, *atqui*, *uerum* et *ceterum* (« mais », « du reste »).

- `par-01` *sed abiit*
    - *sed* : tête *abiit*, `cc`, `CCONJ`
    - *coordonnant en tête de phrase : CCONJ cc de la racine*
- `par-01c` *ceterum uos considerate*
    - *ceterum* : tête *considerate*, `cc`, `CCONJ`
    - *ceterum « mais » : coordonnant CCONJ cc, comme sed*
- `par-01b` *at ille negat*
    - *at* : tête *negat*, `cc`, `CCONJ`
    - *at en tête de phrase : CCONJ cc de la racine*

#### PAR-2

[PAR-2](phaenomena/particulae.md#regle) : Les connecteurs et les particules d'interaction sont `PART` et dépendent en `discourse` (PAR-3) : *nam*, *namque*, *enim*, *etenim*, *autem*, *igitur*, *itaque*, *ergo*, *quippe*, *nempe*, *quidem*, *equidem*, *ne* (*nae*) « certes », et *uero* connecteur.

- `par-02a` *nam Caesar uenit*
    - *nam* : tête *uenit*, `discourse`, `PART`
    - *connecteurs PART discourse : nam, igitur*
- `par-02b` *Caesar igitur uenit*
    - *igitur* : tête *uenit*, `discourse`, `PART`
    - *igitur PART discourse, jamais cc*
- `par-02c` *itaque abiit*
    - *itaque* : tête *abiit*, `discourse`, `PART`, lemme *itaque*
    - *itaque : PART discourse, un seul mot, lemme itaque*
- `par-02d` *ergo uenit*
    - *ergo* : tête *uenit*, `discourse`, `PART`
    - *ergo : particule d'interaction, PART discourse comme igitur*
- `par-02e` *Caesar uero uenit*
    - *uero* : tête *uenit*, `discourse`, `PART`
    - *uero postposé, seul connecteur : PART discourse*
- `par-02g` *sed uero Caesar uenit*
    - *uero* : tête *uenit*, `advmod`, `ADV`
    - *uero après un coordonnant : adverbe « vraiment », ADV advmod*
- `par-02h` *quippe omnes didicimus*
    - *quippe* : tête *didicimus*, `discourse`, `PART`
    - *quippe connecteur : PART discourse*
- `par-02f` *hic enim uenit*
    - *enim* : tête *uenit*, `discourse`, `PART`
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

[PAR-3](phaenomena/particulae.md#regle) : Un connecteur de phrase dépend du prédicat de la phrase qu'il relie à la précédente, c'est-à-dire du prédicat principal.

- `sv-02` *Petrus autem ad eam*
    - *autem* : tête *Petrus*, `discourse`
    - *verbe plein seulement suggéré (« alla ») : ellipse, le sujet est promu*
- `par-03a` *cum autem uenisset, abiit*
    - *autem* : tête *abiit*, `discourse`
    - *connecteur dans une subordonnée initiale : il dépend du prédicat principal*
- `par-03b` *in eo autem anno obiit*
    - *autem* : tête *obiit*, `discourse`
    - *connecteur dans un constituant : il dépend du prédicat principal*
- `par-03c` *uenit, nihil dixit; abiit enim*
    - *enim* : tête *abiit*, `discourse`
    - *dans une proposition coordonnée : il dépend du prédicat de ce conjoint*

#### PAR-4

[PAR-4](phaenomena/particulae.md#regle) : Les adverbes de liaison sont `ADV` `advmod` du prédicat : *tamen*, *contra*, *nihilominus*, *porro*, *praeterea*, *proinde*, *item*, *itidem*, *ideo*, *idcirco*, *propterea*, *ita*, *sic*.

- `par-04` *tamen certe uenit*
    - *tamen* : tête *uenit*, `advmod`, `ADV`
    - *certe* : tête *uenit*, `advmod`, `ADV`
    - *adverbes de liaison et d'attitude : ADV advmod*
- `par-04b` *praeterea deinde uenit*
    - *praeterea* : tête *uenit*, `advmod`, `ADV`
    - *deinde* : tête *uenit*, `advmod:tmod`, `ADV`
    - *adverbe de liaison ADV advmod ; adverbe de temps advmod:tmod*

#### PAR-5

[PAR-5](phaenomena/particulae.md#regle) : Une reformulation introduite par *id est*, *hoc est*, *scilicet*, *uidelicet* ou *nempe* (« c'est-à-dire », « à savoir ») dépend de ce qu'elle reformule : en `appos` si elle est nominale, en `parataxis` si c'est une proposition.

- `par-05a` *Caesarem, id est ducem, uidi*
    - *id* : tête *ducem*, `advmod`, `DET`
    - *est* : tête *id*, `fixed`
    - *ducem* : tête *Caesarem*, `appos`
    - *id est : id tête, est fixed, l'ensemble advmod de la reformulation nominale (appos)*
- `par-05b` *Romam, scilicet urbem petiit*
    - *scilicet* : tête *urbem*, `advmod`, `ADV`
    - *urbem* : tête *Romam*, `appos`
    - *scilicet : ADV advmod de la reformulation*

#### PAR-6

[PAR-6](phaenomena/particulae.md#regle) : Plusieurs particules dans une même phrase (*sed tamen*, *at enim*, *et quidem*) reçoivent chacune leur analyse et dépendent toutes du même prédicat.

- `par-06` *sed tamen uenit*
    - *sed* : tête *uenit*, `cc`
    - *tamen* : tête *uenit*, `advmod`
    - *plusieurs particules : chacune son analyse, toutes du même prédicat*
- `par-06b` *at enim uenit*
    - *at* : tête *uenit*
    - *enim* : tête *uenit*
    - *at enim : chaque particule dépend du prédicat, non l'une de l'autre*
- `par-06c` *nam et Caesar uenit*
    - *nam* : tête *uenit*, `discourse`
    - *et* : tête *Caesar*, `advmod:emph`
    - *nam et : et « aussi », emphase du mot qui suit, non particule de liaison (II, § 22.21)*

#### PAR-7

[PAR-7](phaenomena/particulae.md#regle) : Particules (`PART`).

- `par-02d` *ergo uenit*
    - *ergo* : `PART`
    - *ergo : particule d'interaction, PART discourse comme igitur*
- `par-02f` *hic enim uenit*
    - *enim* : `PART`
    - *enim et autem : PART discourse*
- `par-04` *tamen certe uenit*
    - *tamen* : `ADV`
    - *adverbes de liaison et d'attitude : ADV advmod*

### Prépositions

[Prépositions](phaenomena/praepositiones.md#regle)

#### PRE-1

[PRE-1](phaenomena/praepositiones.md#regle) : Une préposition est `ADP`, avec le trait `AdpType=Prep`.

- `oc-05` *eum pro hoste habuit*
    - *pro* : tête *hoste*, `case`, `ADP`, traits `AdpType=Prep`
    - *attribut introduit par pro : xcomp, pro son case*
- `pre-01a` *magna cum laude uicit*
    - *cum* : tête *laude*, `case`, `ADP`, traits `AdpType=Prep`
    - *préposition antéposée à l'adjectif : case du nom, jamais de l'adjectif*
- `pre-01b` *qua de causa abiit*
    - *de* : tête *causa*, `case`
    - *qua de causa : de case de causa*
- `gen-11c` *ab urbe uenit*
    - *ab* : tête *urbe*, `case`
    - *même préposition devant un nom : obl et case*

#### PRE-2

[PRE-2](phaenomena/praepositiones.md#regle) : Une postposition reçoit la même analyse, avec `AdpType=Post` : *tenus* (*Tauro tenus*), *uersus* (*Romam uersus*), et une préposition placée après son régime (*quem contra*, *his de rebus* restent `Prep`).

- `pre-02a` *Tauro tenus regnauit*
    - *tenus* : tête *Tauro*, `case`, `ADP`, traits `AdpType=Post`
    - *postposition tenus : AdpType=Post*
- `pre-02b` *mecum uenit*
    - *me* : tête *uenit*, `obl`
    - *cum* : tête *me*, `case`, `ADP`, traits `AdpType=Post`, découpé dans *mecum*
    - *mecum : mot multi-tokens, le pronom porte la relation, cum case (Post)*
- `pre-02c` *quem contra pugnauit*
    - *contra* : tête *quem*, `case`, `ADP`, traits `AdpType=Prep`
    - *préposition après son régime : case, AdpType=Prep*

#### PRE-3

[PRE-3](phaenomena/praepositiones.md#regle) : *causa*, *gratia* et *fine* / *fini* (« pour », « jusqu'à ») avec un génitif restent des `NOUN`.

- `ger-02b` *pacis petendae causa uenerunt*
    - *causa* : tête *uenerunt*, `obl`, `NOUN`
    - *génitif + causa : le groupe est acl de causa (GER-4 l'emporte sur le nmod de PRE-3, GEN-1), le nom nsubj:pass*
- `pos-03` *huius rei causa uenit*
    - *causa* : tête *uenit*, `obl`
    - *démonstratif accordé au génitif avec un nom au génitif : det*
- `pre-03a` *mea causa fecit*
    - *mea* : tête *causa*, `det`
    - *causa* : tête *fecit*, `obl`, `NOUN`
    - *mea causa : causa NOUN, le possessif det*
- `pre-03b` *honoris causa dixit*
    - *honoris* : tête *causa*, `nmod`
    - *causa* : `NOUN`
    - *honoris causa : le génitif nmod de causa*
- `pre-03c` *illius ergo uenit*
    - *ergo* : tête *illius*, `case`, `ADP`, traits `AdpType=Post`
    - *ergo + génitif : ADP case postposé*

#### PRE-4

[PRE-4](phaenomena/praepositiones.md#regle) : Le même mot peut être préposition ou adverbe : *ante*, *post*, *contra*, *circa*, *circum*, *prope*, *iuxta*, *supra*, *infra*, *intra*, *extra*, *ultra*, *citra*, *coram*, *pone*, *subter*, *super*, *propter*, *praeter*, *secundum*, *usque*, *clam*, *palam*, *aduersus* (*aduersum*), *circiter*, *subtus*, *simul*, *procul*, *foras*, *foris*.

- `cmp-06b` *paulo ante uenit*
    - *ante* : tête *uenit*, `advmod:tmod`, `ADV`
    - *paulo ante : ante adverbe de temps, paulo (paulus, et non l'adverbe) obl de ante*
- `pre-04a` *ante lucem surrexit*
    - *ante* : tête *lucem*, `case`, `ADP`
    - *ante qui régit un cas : ADP case*
- `pre-04b` *post uenit*
    - *post* : tête *uenit*, `advmod:tmod`, `ADV`
    - *post sans régime au sens de temps : ADV advmod:tmod, même lemme*
- `pre-04c` *circa errant*
    - *circa* : tête *errant*, `advmod:lmod`, `ADV`
    - *circa adverbe de lieu : advmod:lmod*
- `pre-04d` *multis post annis rediit*
    - *post* : tête *rediit*, `advmod:tmod`, `ADV`
    - *annis* : tête *post*, `obl`
    - *multis post annis : l'ablatif obl de l'adverbe post, post advmod:tmod du verbe*
- `pre-04e` *ad quadraginta milites ceciderunt*
    - *ad* : tête *quadraginta*, `advmod`, `ADV`
    - *ad devant un nombre : ADV advmod du nombre*
- `pre-04f` *clam patrem abiit*
    - *clam* : tête *patrem*, `case`, `ADP`
    - *clam « à l'insu de » qui régit l'accusatif : ADP case, même lemme que l'adverbe*
- `gen-08b` *ante uenit*
    - *ante* : tête *uenit*, `advmod:tmod`, `ADV`
    - *préposition ou adverbe selon l'emploi : ante sans régime est ADV*
- `co-10b` *in urbe et extra sepulti sunt*
    - *extra* : tête *urbe*, `conj`, `ADV`
    - *in urbe et extra : extra sans régime est un adverbe, conj du nom (Pinkster 1972, § 9.1)*
- `pre-04p` *cum equis plus quingentis uenit*
    - *plus* : tête *quingentis*, `advmod`, `ADV`, lemme *multum*
    - *plus devant un nombre sans quam : ADV advmod, le nombre garde son cas (Pinkster 1972, § 9.1, n. 6)*

#### PRE-5

[PRE-5](phaenomena/praepositiones.md#regle) : *usque* ou *inde* devant une préposition (*usque ad mortem*, *usque in finem*, *inde a principio*) est `ADV` `advmod` du nom régi par cette préposition.

- `pre-05a` *usque ad mortem pugnauit*
    - *usque* : tête *mortem*, `advmod`, `ADV`
    - *usque devant une préposition : ADV advmod du nom régi*
- `pre-05b` *usque Romam uenit*
    - *usque* : tête *Romam*, `case`, `ADP`
    - *usque devant un nom sans préposition : ADP case*
- `pre-05d` *inde a principio impudens uidetur*
    - *inde* : tête *principio*, `advmod`, `ADV`
    - *inde devant une préposition (Pl. Bac. 1006 ; I, § 10.35)*

#### PRE-6

[PRE-6](phaenomena/praepositiones.md#regle) : Une préposition devant un adverbe (*ex inde*, *de repente*, *a foris*, *in perpetuum*, *de improuiso*) dépend de ce mot en `case`.

- `pre-06` *de repente uenit*
    - *de* : tête *repente*, `case`, `ADP`
    - *repente* : tête *uenit*, `advmod`
    - *préposition devant un adverbe : case de l'adverbe, le groupe prend la relation de l'adverbe*
- `pre-06b` *postea uenit*
    - *postea* : non découpé
    - *adverbe écrit en un mot : pas de découpage*

#### PRE-7

[PRE-7](phaenomena/praepositiones.md#regle) : Une préposition qui introduit une proposition est `mark` du prédicat de celle-ci, et non `case` ([GEN-11](phaenomena/principia.md#regle)).

- `cir-05c` *pro eo quod fecit, laudatur*
    - *pro* : tête *eo*, `case`
    - *pro eo quod : eo obl, la proposition en quod acl de eo*
- `pre-07a` *inter ualere et aegrotare multum interest*
    - *inter* : tête *ualere*, `mark`
    - *ualere* : tête *interest*, `advcl`
    - *préposition qui introduit un infinitif : mark de l'infinitif, groupe advcl*
- `pre-07b` *ante quam uenit, abiit*
    - *ante* : tête *uenit*, `mark`, `ADV`
    - *quam* : tête *ante*, `fixed`
    - *ante quam écrit en deux mots : subordonnant composé*
- `pre-07c` *post urbem conditam regnauit*
    - *post* : tête *conditam*, `mark`, `ADP`
    - *conditam* : tête *regnauit*, `advcl`
    - *post + participe de date : ADP mark*
- `gen-11a` *ab urbe condita multi anni fluxerunt*
    - *ab* : tête *condita*, `mark`
    - *participe dominant : proposition, donc advcl et mark*
- `rel-13e` *praeter quos nominaui nemo uenit*
    - *praeter* : tête *nominaui*, `mark`
    - *nominaui* : tête *uenit*, `advcl:relcl`
    - *relative autonome sous préposition : advcl:relcl, préposition mark*
- `pre-07g` *parati ad pugnandum erant*
    - *ad* : tête *pugnandum*, `mark`
    - *pugnandum* : tête *parati*, `xcomp`
    - *gérondif exigé par un adjectif, sous une préposition : sans sujet propre, donc xcomp ; ad mark*

#### PRE-8

[PRE-8](phaenomena/praepositiones.md#regle) : Deux prépositions coordonnées qui régissent un seul nom (*ante et post brumam*) : la première est `case` du nom, la seconde est `conj` de la première, et la conjonction est `cc` de la seconde.

- `pre-08a` *ante et post brumam pluit*
    - *et* : tête *post*, `cc`
    - *post* : tête *ante*, `conj`
    - *deux prépositions coordonnées sur un seul nom : la seconde conj de la première*
- `pre-08b` *in urbe et agris uiuunt*
    - *in* : tête *urbe*, `case`
    - *préposition non répétée : elle ne dépend que du premier conjoint*

#### PRE-9

[PRE-9](phaenomena/praepositiones.md#regle) : Mesure auprès d'un groupe prépositionnel (*milibus duobus ultra eum*, *citra Veliam milia passuum III*, *paucis diebus ante Kalendas*) : elle dit la distance entre la chose et le repère.

- `pre-09a` *milibus duobus ultra eum constitit*
    - *milibus* : tête *eum*, `obl`
    - *mesure auprès d'un groupe prépositionnel*

### Groupe nominal

[Groupe nominal](phaenomena/nomen.md#regle)

#### NOM-1

[NOM-1](phaenomena/nomen.md#regle) : Tout dépendant nominal d'un nom est `nmod`, sans sous-type, quel que soit son sens.

- `nom-01a` *amor patriae mouet*
    - *patriae* : tête *amor*, `nmod`
    - *génitif complément du nom : nmod, sans sous-type*
- `nom-01b` *uir magni ingenii et summa uirtute*
    - *ingenii* : tête *uir*, `nmod`
    - *génitif de qualité et ablatif de qualité : nmod*
- `nom-01c` *liber de amicitia*
    - *amicitia* : tête *liber*, `nmod`
    - *groupe prépositionnel complément du nom : nmod*

#### NOM-2

[NOM-2](phaenomena/nomen.md#regle) : Dans un groupe partitif, le mot de quantité est la tête : *multi militum*, *pars exercitus*, *nihil noui*, *quis nostrum*, *unus ex illis*, *duo milia passuum*, *satis pecuniae* ([OBQ-4](phaenomena/obliqui.md#regle)).

- `obq-04d` *satis pecuniae habet*
    - *pecuniae* : tête *satis*, `nmod`
    - *génitif de quantité : nmod du mot de quantité*
- `nom-02a` *multi militum ceciderunt*
    - *multi* : tête *ceciderunt*, `nsubj`
    - *militum* : tête *multi*, `nmod`
    - *groupe partitif : le mot de quantité est la tête, le génitif nmod*
- `nom-02b` *unus ex illis uenit*
    - *unus* : tête *uenit*, `nsubj`
    - *illis* : tête *unus*, `nmod`
    - *unus ex illis : unus tête, le groupe en ex nmod*
- `nom-02c` *fortissimi omnium sunt Belgae*
    - *omnium* : tête *fortissimi*, `obl`
    - *génitif partitif après un superlatif : obl de l'adjectif*
- `nom-02d` *nihil noui audiui*
    - *nihil* : tête *audiui*, `obj`
    - *noui* : tête *nihil*, `nmod`
    - *nihil noui : nihil tête, le génitif nmod*

#### NOM-3

[NOM-3](phaenomena/nomen.md#regle) : Deux noms au même cas, qui désignent la même entité, sans conjonction ni copule, forment une apposition : *urbs Roma*, *Tarquinius rex*, *flumen Rhenus*, *Petrus apostolus*, *dominus Iesus*.

- `nom-03a` *urbs Roma creuit*
    - *urbs* : tête *creuit*, `nsubj`
    - *Roma* : tête *urbs*, `appos`
    - *apposition : le premier nom est la tête, le second appos, quel que soit l'ordre*
- `nom-03b` *Tarquinius rex regnauit*
    - *rex* : tête *Tarquinius*, `appos`
- `nom-03c` *Chrysopolim cepere, urbem in Arabia*
    - *urbem* : tête *Chrysopolim*, `appos`
    - *apposition détachée, même à distance*
- `nom-03d` *in loco Padule uixit*
    - *Padule* : tête *loco*, `appos`
    - *in loco Padule : le nom de lieu appos*

#### NOM-4

[NOM-4](phaenomena/nomen.md#regle) : Exceptions à NOM-3 :

- `prd-01b` *puer Romam uenit*
    - *puer* : tête *uenit*, `advcl:pred`
    - *nom borné au temps de l'action (« quand il était enfant ») : advcl:pred*
- `nom-04` *farinam libras quattuor dedit*
    - *libras* : tête *farinam*, `nmod`
    - *nom de mesure au même cas : nmod (apposition partitive)*

#### NOM-5

[NOM-5](phaenomena/nomen.md#regle) : Un nom accordé avec un pronom personnel exprimé (*nos consules*, *ego Lemiso*, *uos philosophi*) suit la même alternative.

- `nom-05a` *ego Marcus scribo*
    - *Marcus* : tête *ego*, `appos`
    - *nom qui identifie le pronom : appos du pronom*
- `nom-05b` *nos consules perferemus*
    - *consules* : tête *perferemus*, `advcl:pred`
    - *nom borné au temps de l'action (« en tant que consuls ») : advcl:pred*
- `nom-05c` *Themistocles ueni*
    - *Themistocles* : tête *ueni*, `nsubj`
    - *sujet non exprimé : le nominatif est nsubj*

#### NOM-6

[NOM-6](phaenomena/nomen.md#regle) : Un adverbe qui modifie un nom, un quantificateur ou un nombre dans un groupe nominal (*non ita multi*, *circiter mille*, *paene omnes*, *sane pauci*) dépend en `advmod` du mot qu'il modifie : *multi*, *mille* ([PRE-4](phaenomena/praepositiones.md#regle)), *omnes*, *pauci*.

- `cor-09` *uenerunt quasi decem milites*
    - *quasi* : tête *decem*, `advmod`
    - *quasi « environ » : ADV advmod du mot modifié*
- `nom-06` *paene omnes fugerunt*
    - *paene* : tête *omnes*, `advmod`
    - *adverbe qui modifie un groupe nominal : advmod*
- `nom-06b` *circiter mille homines uenerunt*
    - *circiter* : tête *mille*, `advmod`, `ADV`

#### NOM-7

[NOM-7](phaenomena/nomen.md#regle) : Une apposition de proposition, c'est-à-dire un groupe nominal qui juge toute une proposition (*rem non difficilem*, *id quod non spero*), dépend du prédicat de cette proposition en `advcl:pred` : c'est un prédicat secondaire dont le sujet est le fait lui-même.

- `nom-07` *Caesar uicit, rem non difficilem*
    - *rem* : tête *uicit*, `advcl:pred`
    - *apposition de proposition : prédicat secondaire du fait, advcl:pred du prédicat*
- `nom-07b` *uicit, id quod decuit*
    - *id* : tête *uicit*, `advcl:pred`
    - *id quod… en apposition de proposition : advcl:pred du prédicat*

#### NOM-8

[NOM-8](phaenomena/nomen.md#regle) : *partim* est `ADV`, en `advmod` du prédicat de chaque membre (*partim in pompa, partim in acie*).

- `nom-08a` *partim manent, partim abeunt*
    - *partim* : tête *manent*, `advmod`, `ADV`
    - *partim* : tête *abeunt*, `advmod`
    - *partim … partim : ADV advmod du prédicat de chaque membre (Pinkster I, § 13.38)*
- `nom-08b` *eorum partim manent*
    - *partim* : tête *manent*, `nsubj`, `ADV`
    - *partim + génitif partitif : partim tête du groupe, le génitif nmod*

#### NOM-9

[NOM-9](phaenomena/nomen.md#regle) : Termes distributifs.

- `nom-09a` *alius alium percontamur*
    - *alius* : tête *percontamur*, `advcl:pred`
    - *alium* : tête *percontamur*, `obj`
    - *alius alium avec un verbe pluriel*

#### NOM-10

[NOM-10](phaenomena/nomen.md#regle) : Compléments d'un nom d'action.

- `nom-10a` *domum reditus Heluetiorum*
    - *domum* : tête *reditus*, `nmod`
    - *accusatif de direction auprès d'un nom d'action*

#### NOM-11

[NOM-11](phaenomena/nomen.md#regle) : Neutre, adverbe de lieu ou de quantité + génitif (*hoc noctis*, *id aetatis*, *quid noui*, *ubi terrarum*, *largiter auri*) : le premier mot est la tête, avec la relation de sa fonction, et le génitif est `nmod` (NOM-2).

- `nom-11a` *quid hoc uenis noctis*
    - *hoc* : tête *uenis*, `obl:tmod`
    - *noctis* : tête *hoc*, `nmod`
    - *pronom neutre + génitif, adverbial*
- `nom-11d` *intus aedium latent*
    - *intus* : tête *latent*, `advmod:lmod`, `ADV`
    - *aedium* : tête *intus*, `nmod`
    - *adverbe + génitif : l'adverbe est tête (Apul. Met. 8.29.6 ; I, § 12.27)*

#### NOM-12

[NOM-12](phaenomena/nomen.md#regle) : Énallage.

- `nom-12a` *Alexandri Phrygio sub pectore ardet*
    - *Phrygio* : tête *pectore*, `amod`
    - *énallage : l'adjectif dépend du nom avec lequel il s'accorde*

### Vocatif et interjections

[Vocatif et interjections](phaenomena/uocatiuus.md#regle)

#### VOC-1

[VOC-1](phaenomena/uocatiuus.md#regle) : Un nom (ou un pronom, un adjectif substantivé) en apostrophe dépend en `vocative` du prédicat de la proposition à laquelle il est adressé.

- `voc-01a` *Marce, ueni*
    - *Marce* : tête *ueni*, `vocative`
    - *apostrophe : vocative du prédicat ; les virgules se rattachent à l'apostrophe*
- `voc-01b` *si uenies, Marce, gaudebo*
    - *Marce* : tête *gaudebo*, `vocative`
    - *apostrophe dans une subordonnée : vocative du prédicat principal (VOC-1, Pinkster § 22.56)*
- `voc-01c` *o Romani*
    - *Romani* : racine
    - *apostrophe seule : racine ; o INTJ discourse de l'apostrophe, jamais PART (VOC-3, LI-6)*
- `or-02c` *legitur: diligite, fratres*
    - *fratres* : tête *diligite*, `vocative`
    - *apostrophe dans un discours direct au passif : vocative du prédicat du discours, même en csubj:reported*

#### VOC-2

[VOC-2](phaenomena/uocatiuus.md#regle) : Le nom en apostrophe porte `Case=Voc`, même quand sa forme se confond avec le nominatif (*patres conscripti*, *stulti*).

- `voc-01a` *Marce, ueni*
    - *Marce* : traits `Case=Voc`
    - *apostrophe : vocative du prédicat ; les virgules se rattachent à l'apostrophe*
- `voc-02a` *patres conscripti audite*
    - *patres* : tête *audite*, `vocative`, traits `Case=Voc`
    - *Case=Voc même quand la forme se confond avec le nominatif*
- `voc-02b` *mea Ipsitilla, meae deliciae, ueni*
    - *deliciae* : tête *Ipsitilla*, `appos`
    - *seconde apostrophe à la même personne : appos de la première*

#### VOC-3

[VOC-3](phaenomena/uocatiuus.md#regle) : Les interjections sont `INTJ` : *o*, *heu*, *eheu*, *heus*, *eho*, *ecce*, *en*, *em*, *uae*, *pro*, *hem*, *ehem*, *euge*, *eia*, *ei*, ainsi que les jurons *hercle*, *mehercule*, *pol*, *edepol*, *ecastor*.

- `sv-03c` *o tempora*
    - *o* : tête *tempora*, `discourse`, `INTJ`
    - *exclamation introduite par o ; o INTJ dépend du nom qui suit (VOC-3)*
- `voc-01c` *o Romani*
    - *o* : tête *Romani*, `discourse`, `INTJ`
    - *apostrophe seule : racine ; o INTJ discourse de l'apostrophe, jamais PART (VOC-3, LI-6)*
- `voc-03` *heu quid agam?*
    - *heu* : tête *agam*, `discourse`, `INTJ`
    - *interjection : INTJ discourse du prédicat (VOC-3)*
- `voc-03b` *hercle uerum est*
    - *hercle* : tête *uerum*, `discourse`, `INTJ`
    - *juron : INTJ discourse*

#### VOC-4

[VOC-4](phaenomena/uocatiuus.md#regle) : *ecce* et *en* + nominatif ou accusatif (*ecce homo*, *en Priamus*, *ecce me*) : la phrase est une phrase sans verbe ([SV-1](phaenomena/sine-verbo.md#regle)).

- `sv-03b` *me miserum*
    - *me* : racine
    - *accusatif d'exclamation*
- `voc-04` *ecce homo*
    - *ecce* : tête *homo*, `discourse`, `INTJ`
    - *homo* : racine
    - *ecce + nominatif : phrase sans verbe, le nom racine, ecce discourse*
- `voc-04c` *ecce tibi Sebosus*
    - *ecce* : tête *Sebosus*, `discourse`
    - *tibi* : tête *Sebosus*, `obl`
    - *Sebosus* : racine
    - *ecce tibi + nominatif : le nom racine, tibi datif éthique obl (Cic. Att. 2.15.3 ; II, § 22.51)*

#### VOC-5

[VOC-5](phaenomena/uocatiuus.md#regle) : *uae*, *ei*, *heu* + datif (*uae uictis*, *ei mihi*) : l'interjection est la racine, et le datif en dépend en `obl`.

- `voc-05` *uae uictis*
    - *uae* : racine, `INTJ`
    - *uictis* : tête *uae*, `obl`
    - *uae + datif : l'interjection racine, le datif obl*
- `voc-05b` *uae mihi pereo*
    - *uae* : tête *pereo*, `discourse`, `INTJ`
    - *mihi* : tête *pereo*, `obl`
    - *interjection avec un verbe : discourse du verbe, le datif obl du verbe*

#### VOC-6

[VOC-6](phaenomena/uocatiuus.md#regle) : Verbes employés comme interjections ou formules :

- `voc-06a` *salue, Marce*
    - *salue* : racine, `VERB`
    - *salue : impératif racine, l'apostrophe vocative*
- `voc-06b` *age, dic*
    - *age* : tête *dic*, `discourse`, `VERB`, lemme *ago*
    - *age devant un impératif : VERB discourse du verbe suivant*
- `voc-06c` *dic, quaeso, quid uelis*
    - *quaeso* : tête *dic*, `parataxis:reporting`
    - *quaeso en incise : parataxis:reporting*

#### VOC-7

[VOC-7](phaenomena/uocatiuus.md#regle) : Vocatif hors de l'apostrophe.

- `voc-07a` *exspectate uenis*
    - *exspectate* : tête *uenis*, `advcl:pred`
    - *participe au vocatif par attraction*

### Nombres

[Nombres](phaenomena/numeri.md#regle)

#### NUM-1

[NUM-1](phaenomena/numeri.md#regle) : Les cardinaux (*unus* à *nongenti*, *mille* au singulier) sont `NUM`, avec le trait `NumType=Card`.

- `num-01a` *tres milites uenerunt*
    - *tres* : tête *milites*, `nummod`, `NUM`, traits `NumType=Card`
    - *cardinal avec un nom : NUM nummod*
- `num-01b` *tres uenerunt*
    - *tres* : tête *uenerunt*, `nsubj`, `NUM`
    - *cardinal seul : relation de sa fonction*

#### NUM-2

[NUM-2](phaenomena/numeri.md#regle) : *milia* (pluriel) est un nom de nombre : `NUM` (`NumType=Card`), tête de son groupe.

- `num-02a` *duo milia passuum abest*
    - *duo* : tête *milia*, `nummod`
    - *milia* : tête *abest*, `obl:lmod`, `NUM`, lemme *mille*
    - *passuum* : tête *milia*, `nmod`
    - *milia : NUM tête, le multiplicateur nummod, la chose comptée nmod*
- `num-02b` *mille passus ambulauit*
    - *mille* : tête *passus*, `nummod`, `NUM`
    - *mille au singulier : nummod du nom*
- `num-02c` *mille passuum ambulauit*
    - *mille* : tête *ambulauit*, `obl:lmod`, `NUM`
    - *passuum* : tête *mille*, `nmod`
    - *mille + génitif : mille tête du groupe, le génitif nmod*

#### NUM-3

[NUM-3](phaenomena/numeri.md#regle) : Un nombre composé écrit en plusieurs mots est une unité.

- `num-03a` *uiginti tres naues uenerunt*
    - *uiginti* : tête *naues*, `nummod`
    - *tres* : tête *uiginti*, `flat`
    - *nombre composé sans conjonction : premier mot tête, les suivants flat*
- `num-03b` *tres et uiginti naues uidit*
    - *tres* : tête *naues*, `nummod`
    - *et* : tête *uiginti*, `cc`
    - *uiginti* : tête *tres*, `conj`
    - *avec et : coordination*

#### NUM-4

[NUM-4](phaenomena/numeri.md#regle) : Les ordinaux (*primus*, *secundus*… *millesimus*) sont `ADJ`, avec le trait `NumType=Ord`.

- `num-04a` *primus dies uenit*
    - *primus* : tête *dies*, `amod`, `ADJ`, traits `NumType=Ord`
    - *ordinal : ADJ NumType=Ord, amod*
- `num-04b` *primum dicam*
    - *primum* : tête *dicam*, `advmod`, `ADV`
    - *forme adverbiale « premièrement » : ADV advmod*

#### NUM-5

[NUM-5](phaenomena/numeri.md#regle) : Un chiffre romain a la catégorie et la relation du mot qu'on lirait, avec `NumForm=Roman`, et sa valeur dans MISC (`NumValue=10`).

- `num-05a` *legio X uenit*
    - *X* : tête *legio*, `amod`, `ADJ`, traits `NumForm=Roman|NumType=Ord`, MISC `NumValue=10`
    - *chiffre romain ordinal : ADJ amod, NumType=Ord, NumForm=Roman, valeur en MISC*
- `num-05b` *milia passuum XX abest*
    - *XX* : tête *milia*, `nummod`, `NUM`, traits `NumForm=Roman|NumType=Card`, MISC `NumValue=20`
    - *chiffre romain cardinal : nummod*
- `np-06c` *a. d. III Kal. Apr. uenit*
    - *III* : tête *d.*, `amod`, `ADJ`
    - *a. d. III Kal. Apr. : diem obl:tmod, ante case, III amod, Kalendas nmod, Apriles amod de Kalendas*

#### NUM-6

[NUM-6](phaenomena/numeri.md#regle) : Les distributifs (*singuli*, *bini*, *terni*) sont `ADJ` avec `NumType=Dist`, et `amod` du nom.

- `num-06a` *singulos agros dedit*
    - *singulos* : tête *agros*, `amod`, `ADJ`, traits `NumType=Dist`
    - *distributif : ADJ NumType=Dist, amod*
- `num-06b` *bis uenit*
    - *bis* : tête *uenit*, `advmod`, `ADV`, traits `NumType=Mult`
    - *adverbe multiplicatif : ADV NumType=Mult, advmod*
- `ln-04i` *decies clamauit*
    - *decies* : `advmod`, `ADV`
    - *adverbe multiplicatif : toujours -iens*

#### NUM-7

[NUM-7](phaenomena/numeri.md#regle) : Un nombre dans une mesure garde sa règle, et la mesure prend la relation que lui donne la fiche concernée : âge (*annos natus uiginti* : *annos* `obl:tmod` de *natus*, [LT-2](phaenomena/loca-tempora.md#regle)), distance (*duo milia passuum abest* : *milia* `obl:lmod`, [LT-1](phaenomena/loca-tempora.md#regle)), prix (*denariis ducentis* : `obl` des verbes d'achat, `obl:arg` des verbes de coût, [OBQ-5](phaenomena/obliqui.md#regle)).

- `obq-05b` *uendo decem denariis*
    - *denariis* : tête *uendo*, `obl`
    - *prix avec un verbe de vente : satellite, obl (Pinkster I, § 10.56)*
- `num-02a` *duo milia passuum abest*
    - *milia* : tête *abest*, `obl:lmod`
    - *milia : NUM tête, le multiplicateur nummod, la chose comptée nmod*
- `num-07` *annos natus uiginti*
    - *annos* : tête *natus*, `obl:tmod`
    - *âge : durée, annos obl:tmod de natus*

### Noms propres et abréviations

[Noms propres et abréviations](phaenomena/nomina.md#regle)

#### NP-1

[NP-1](phaenomena/nomina.md#regle) : Un nom propre composé de plusieurs noms propres au même cas, sans structure syntaxique interne, a pour tête son premier mot.

- `np-01` *Gaius Iulius Caesar uenit*
    - *Gaius* : tête *uenit*, `nsubj`, `PROPN`
    - *Iulius* : tête *Gaius*, `flat:name`, `PROPN`
    - *Caesar* : tête *Gaius*, `flat:name`, `PROPN`
    - *nom propre composé : premier mot tête, les suivants flat:name, tous PROPN*
- `np-01b` *Simon Petrus uenit*
    - *Simon* : tête *uenit*, `nsubj`
    - *Petrus* : tête *Simon*, `flat:name`, `PROPN`
    - *nom et surnom : premier mot tête, flat:name*

#### NP-2

[NP-2](phaenomena/nomina.md#regle) : Un élément au génitif qui dit la filiation ou l'appartenance (*Dantes Alagherii*, *Hannibal Gisgonis*, *Caecilia Metelli*) n'est pas une partie du nom au même cas.

- `np-02a` *Hannibal Gisgonis uenit*
    - *Gisgonis* : tête *Hannibal*, `nmod`
    - *génitif de filiation : nmod, pas flat:name*
- `np-02b` *Marcus Marci filius uenit*
    - *Marci* : tête *filius*, `nmod`
    - *filius* : tête *Marcus*, `appos`
    - *Marcus Marci filius : filius appos, le génitif nmod de filius*

#### NP-3

[NP-3](phaenomena/nomina.md#regle) : Un nom propre qui a une structure interne garde cette structure, avec `PROPN` sur ses mots propres : *Forum Iulii* (*Iulii* `nmod`), *Aquae Sextiae* (*Sextiae* `amod`, `ADJ`), *Sanctus Petrus* (*Sanctus* `amod`).

- `np-03a` *Forum Iulii uenit*
    - *Iulii* : tête *Forum*, `nmod`
    - *nom propre à structure interne : Forum Iulii, Iulii nmod*
- `np-03b` *Scipio Africanus uicit*
    - *Africanus* : tête *Scipio*, `flat:name`, `PROPN`
    - *surnom écrit avec une majuscule : PROPN flat:name*
- `np-03c` *Alexander magnus uicit*
    - *magnus* : tête *Alexander*, `amod`, `ADJ`
    - *adjectif en minuscule : amod*

#### NP-4

[NP-4](phaenomena/nomina.md#regle) : Un nom commun joint à un nom propre (*Pontio Pilato praesidi*, *Andrea clerico*, *rex Ptolemaeus*) relève de l'apposition ([NOM-3](phaenomena/nomen.md#regle)).

- `nom-03b` *Tarquinius rex regnauit*
    - *rex* : tête *Tarquinius*, `appos`
- `np-04` *Castorem Pollucemque colunt*
    - *Pollucem* : tête *Castorem*, `conj`
    - *deux personnes nommées à la suite : conj*

#### NP-5

[NP-5](phaenomena/nomina.md#regle) : Un mot abrégé (*M.*, *C.*, *Cn.*, *Kal.*, *Id.*, *Non.*, *a.

- `np-05` *M. Tullius dixit*
    - *M.* : tête *dixit*, `nsubj`, `PROPN`, lemme *Marcus*, traits `Abbr=Yes`
    - *abréviation : forme écrite, lemme et traits du mot complet, Abbr=Yes*
- `np-05b` *ante Kal. uenit*
    - *Kal.* : `PROPN`, lemme *Kalendae*, traits `Abbr=Yes`
    - *abréviation de date : forme écrite, lemme du mot complet, Abbr=Yes*
- `le-03b` *C. Iulius dixit*
    - *C.* : `PROPN`, lemme *Gaius*
    - *prénom abrégé : lemme du prénom, Abbr=Yes*

#### NP-6

[NP-6](phaenomena/nomina.md#regle) : Dates :

- `np-06a` *Kalendis Ianuariis uenit*
    - *Kalendis* : tête *uenit*, `obl:tmod`
    - *Ianuariis* : tête *Kalendis*, `amod`, `ADJ`
    - *date : le nom du jour obl:tmod, le mois amod*
- `np-06b` *M. Messala M. Pisone consulibus uenit*
    - *M.* : tête *M.*, `conj`
    - *consulibus* : tête *uenit*, `advcl:abs`
    - *date consulaire : ablatif absolu, consulibus tête, les consuls nsubj coordonnés*
- `np-06c` *a. d. III Kal. Apr. uenit*
    - *a.* : tête *d.*, `case`, `ADP`, lemme *ante*
    - *d.* : tête *uenit*, `obl:tmod`, `NOUN`, lemme *dies*
    - *III* : tête *d.*, `amod`
    - *Kal.* : tête *d.*, `nmod`
    - *Apr.* : tête *Kal.*, `amod`
    - *a. d. III Kal. Apr. : diem obl:tmod, ante case, III amod, Kalendas nmod, Apriles amod de Kalendas*
- `np-06d` *pridie Kalendas Ianuarias uenit*
    - *pridie* : tête *uenit*, `advmod:tmod`
    - *Kalendas* : tête *pridie*, `obl`
    - *Ianuarias* : tête *Kalendas*, `amod`
    - *pridie : adverbe qui régit le nom du jour (Cic. Catil. 1.15 ; I, § 12.24)*

### Verbes impersonnels et réfléchi

[Verbes impersonnels et réfléchi](phaenomena/impersonalia.md#regle)

#### IMP-1

[IMP-1](phaenomena/impersonalia.md#regle) : La proposition qui accompagne un verbe impersonnel est son sujet : `csubj`.

- `aci-01c` *necesse est te abire*
    - *abire* : tête *necesse*, `csubj`
    - *infinitive sujet de necesse est : csubj*
- `ut-01b` *accidit ut Caesar abesset*
    - *abesset* : tête *accidit*, `csubj`
    - *impersonnel d'événement : csubj*
- `imp-01` *saluos sis licet*
    - *sis* : tête *licet*, `csubj`
    - *subjonctif sans subordonnant sujet de licet : csubj*
- `imp-02a` *te oportet ire*
    - *ire* : tête *oportet*, `csubj`
    - *te oportet ire : te nsubj de l'infinitif, l'infinitif csubj d'oportet*
- `imp-02b` *licet mihi abire*
    - *abire* : tête *licet*, `csubj`
    - *datif de licet : obl:arg*

#### IMP-2

[IMP-2](phaenomena/impersonalia.md#regle) : L'accusatif qui accompagne *oportet* + infinitif (*te oportet ire*) est le sujet de l'infinitif (`nsubj` de *ire*), qui est `csubj` d'*oportet*.

- `imp-02a` *te oportet ire*
    - *te* : tête *ire*, `nsubj`
    - *ire* : tête *oportet*, `csubj`
    - *te oportet ire : te nsubj de l'infinitif, l'infinitif csubj d'oportet*
- `imp-02b` *licet mihi abire*
    - *mihi* : tête *licet*, `obl:arg`
    - *datif de licet : obl:arg*

#### IMP-3

[IMP-3](phaenomena/impersonalia.md#regle) : Verbes de sentiment (*pudet*, *piget*, *paenitet*, *taedet*, *miseret*) :

- `imp-03a` *me pudet stultitiae*
    - *me* : tête *pudet*, `obj`
    - *stultitiae* : tête *pudet*, `obl:arg`
    - *verbe de sentiment : personne obj, cause au génitif obl:arg*
- `imp-03b` *hoc me piget*
    - *hoc* : tête *piget*, `nsubj`
    - *cause pronom neutre : nsubj*

#### IMP-4

[IMP-4](phaenomena/impersonalia.md#regle) : *interest* et *refert* : la personne intéressée, au génitif (*aratoris interest*), ou le possessif à l'ablatif féminin (*mea*, *tua*, *sua*), est `obl:arg`, le possessif restant `DET`.

- `imp-04a` *mea interest te uenire*
    - *mea* : tête *interest*, `obl:arg`, `DET`
    - *uenire* : tête *interest*, `csubj`
    - *interest + possessif à l'ablatif féminin : obl:arg, DET*
- `imp-04b` *aratoris interest*
    - *aratoris* : tête *interest*, `obl:arg`
    - *personne au génitif : obl:arg*

#### IMP-5

[IMP-5](phaenomena/impersonalia.md#regle) : Passif impersonnel (*pugnatum est*, *itur*, *uentum est*, *mihi persuasum est*, *dictum est*) : le participe est la tête, *est* est `aux:pass`, et il n'y a pas de sujet.

- `ut-01c` *imperatum est ut manerent*
    - *manerent* : tête *imperatum*, `csubj:pass`
    - *sujet d'un verbe passif : csubj:pass*
- `cir-03` *locus ubi pugnatum est*
    - *est* : tête *pugnatum*, `aux:pass`
    - *ubi de lieu après antécédent : ADV advmod:lmod, proposition acl:relcl*
- `imp-05` *pugnatum est acriter*
    - *pugnatum* : racine
    - *est* : tête *pugnatum*, `aux:pass`
    - *passif impersonnel : le participe tête, aux:pass, pas de sujet*
- `imp-05b` *in urbem itur*
    - *itur* : racine
    - *passif impersonnel à forme simple*
- `imp-05d` *mihi deliberatum est*
    - *mihi* : tête *deliberatum*, `obl:agent`
    - *passif impersonnel avec datif d'agent : obl:agent, non obl:arg*
- `imp-05c` *mihi persuasum est*
    - *mihi* : tête *persuasum*, `obl:arg`
    - *mihi persuasum est : le datif obl:arg*

#### IMP-6

[IMP-6](phaenomena/impersonalia.md#regle) : Les verbes météorologiques (*pluit*, *tonat*, *ningit*, *lucescit*, *uesperascit*) n'ont d'ordinaire pas de sujet.

- `cir-01b` *dixit se abiturum si pluisset*
    - *pluisset* : tête *abiturum*, `advcl`
    - *circonstancielle dans une autre subordonnée : advcl du prédicat qu'elle modifie*
- `imp-06` *pluit*
    - *pluit* : racine
    - *verbe météorologique : pas de sujet, pas d'expl*
- `imp-06b` *pluit nimbus*
    - *nimbus* : tête *pluit*, `nsubj`
    - *sujet au nominatif d'un verbe météorologique : nsubj (I, § 4.90)*
- `imp-06c` *imbri lapidauit*
    - *imbri* : tête *lapidauit*, `obl`
    - *ce qui tombe, à l'ablatif : obl (Liv. 43.13.4)*

#### IMP-7

[IMP-7](phaenomena/impersonalia.md#regle) : Le réfléchi *sui* / *sibi* / *se* est `PRON`, avec `Reflex=Yes`.

- `or-06a` *se Romam iturum esse*
    - *se* : `PRON`, lemme *sui*, traits `Reflex=Yes`
    - *discours indirect libre : l'infinitif est racine, l'accusatif nsubj*
- `imp-07a` *se torquet*
    - *se* : tête *torquet*, `obj`, `PRON`, lemme *sui*, traits `Reflex=Yes`
    - *réfléchi objet : PRON obj, Reflex=Yes, lemme sui*
- `imp-07b` *inter se amant*
    - *se* : tête *amant*, `obl`
    - *inter se « mutuellement » : obl*
- `imp-07c` *sibi placet*
    - *sibi* : tête *placet*, `obl:arg`, `PRON`, lemme *sui*
    - *sibi datif exigé : obl:arg*
- `imp-07e` *milites inuicem appellant*
    - *inuicem* : tête *appellant*, `advmod`, `ADV`
    - *inuicem réciproque : adverbe (I, § 5.26)*

#### IMP-8

[IMP-8](phaenomena/impersonalia.md#regle) : *est* impersonnel (« il est possible, il est permis, c'est un fait que ») + infinitif ou proposition (*scire est*, *est ut*) : *est* est la tête (`AUX`, [COP-2](phaenomena/copula.md#regle)), et l'infinitif ou la proposition est son `csubj` (IMP-1).

- `imp-08a` *scire est*
    - *scire* : tête *est*, `csubj`
    - *est* : racine, `AUX`
    - *est impersonnel + infinitif : est tête, l'infinitif csubj (Pinkster I, § 4.15)*
- `imp-08b` *bene habet*
    - *habet* : racine, `VERB`
    - *bene habet : habeo sans sujet (Pinkster I, § 4.16)*

#### IMP-9

[IMP-9](phaenomena/impersonalia.md#regle) : *uenit mihi in mentem* : *in mentem* est `obl:arg` de *uenit*, avec `LocFig=Yes` ([LT-4](phaenomena/loca-tempora.md#regle)), et la personne au datif est `obl`.

- `imp-09a` *uenit mihi mortis in mentem*
    - *mihi* : tête *uenit*, `obl`
    - *mortis* : tête *uenit*, `obl:arg`
    - *mentem* : tête *uenit*, `obl:arg`, MISC `LocFig=Yes`
    - *uenit in mentem + génitif de la chose*

#### IMP-10

[IMP-10](phaenomena/impersonalia.md#regle) : *coeptus sum*, *desitus sum* + infinitif passif (*urbs coepta est oppugnari*, *desitum est disputari*) : le participe est la tête, *sum* est `aux:pass`, et l'infinitif est `xcomp` ([ACI-2](phaenomena/accusativus-cum-infinitivo.md#regle)), jamais `csubj:pass`.

- `imp-10a` *urbs coepta est oppugnari*
    - *est* : tête *coepta*, `aux:pass`
    - *oppugnari* : tête *coepta*, `xcomp`
    - *coeptus sum + infinitif passif*

#### IMP-11

[IMP-11](phaenomena/impersonalia.md#regle) : *opus est*, *usus est* « il faut, on a besoin de » : *opus* (ou *usus*), `NOUN`, est la tête, et *est* est `cop`.

- `imp-11a` *dux nobis opus est*
    - *dux* : tête *opus*, `nsubj`
    - *nobis* : tête *opus*, `obl`
    - *opus* : racine
    - *opus est + nominatif et datif*
- `imp-11b` *opus est istuc exquisito*
    - *istuc* : tête *exquisito*, `obj`
    - *exquisito* : tête *opus*, `ccomp`
    - *opus est + participe à l'ablatif, qui garde son objet : proposition, ccomp*

### Double accusatif

[Double accusatif](phaenomena/accusatiuus-duplex.md#regle)

#### DA-1

[DA-1](phaenomena/accusatiuus-duplex.md#regle) : Avec les verbes d'enseignement et de demande (*doceo*, *edoceo*, *dedoceo*, *rogo*, *interrogo*, *perrogo*, *consulo*, *percontor*, *oro*, *posco*, *reposco*, *exposco*, *flagito*, *postulo*, *celo*), la personne à l'accusatif est `obj` : c'est l'accusatif qui devient sujet au passif (*doceor*, *rogatus sum*).

- `da-01a` *magister pueros grammaticam docet*
    - *pueros* : tête *docet*, `obj`
    - *grammaticam* : tête *docet*, `obl:arg`
    - *doceo : personne obj, chose obl:arg*
- `da-01b` *id te rogo*
    - *id* : tête *rogo*, `obl:arg`
    - *te* : tête *rogo*, `obj`
    - *rogo + pronom neutre : obl:arg*
- `da-01c` *nummos ab eo poscit*
    - *nummos* : tête *poscit*, `obj`
    - *la personne au tour prépositionnel : la chose est obj (I, § 4.72)*
- `da-01d` *consulatus petitur*
    - *consulatus* : tête *petitur*, `nsubj:pass`
    - *la chose seule, au passif : nsubj:pass (consulatus petebatur, non rogabatur, Cic. Phil. 2.76)*

#### DA-2

[DA-2](phaenomena/accusatiuus-duplex.md#regle) : Avec *moneo*, *admoneo*, *hortor*, *cogo* et un pronom ou adjectif neutre (*hoc te moneo*, *id te cogit*, *pauca te hortor*), la personne est `obj` et le neutre `obl:arg`, comme en DA-1.

- `da-02` *hoc te moneo*
    - *hoc* : tête *moneo*, `obl:arg`
    - *te* : tête *moneo*, `obj`
    - *moneo + neutre : personne obj, neutre obl:arg*
- `da-02b` *id nos cogit*
    - *id* : tête *cogit*, `obl:arg`
    - *nos* : tête *cogit*, `obj`
    - *neutre avec cogo : obl:arg, la personne obj*

#### DA-3

[DA-3](phaenomena/accusatiuus-duplex.md#regle) : Avec les composés de *trans*, *circum*, *praeter* (*traduco*, *traicio*, *transporto*, *circumduco*, *transmitto*), l'objet déplacé est `obj`, et le lieu franchi ou contourné est `obl:lmod` ([LT-1](phaenomena/loca-tempora.md#regle), [LT-5](phaenomena/loca-tempora.md#regle)) : *milites flumen traducit*.

- `da-03` *milites flumen traducit*
    - *milites* : tête *traducit*, `obj`
    - *flumen* : tête *traducit*, `obl:lmod`
    - *traduco : objet obj, lieu franchi obl:lmod*
- `da-03b` *exercitum urbem circumduxit*
    - *exercitum* : tête *circumduxit*, `obj`
    - *urbem* : tête *circumduxit*, `obl:lmod`
    - *composé de circum : objet déplacé obj, lieu contourné obl:lmod*

#### DA-4

[DA-4](phaenomena/accusatiuus-duplex.md#regle) : Au passif, l'ancien objet est `nsubj:pass`, et l'accusatif conservé garde sa relation (`obl:arg` ou `obl:lmod`) : *rogatus sententiam*, *Rhenum traducti*.

- `da-04a` *rogatus sententiam est*
    - *sententiam* : tête *rogatus*, `obl:arg`
    - *passif : l'ancien objet nsubj:pass, l'accusatif conservé garde obl:arg*
- `da-04b` *milites Rhenum traducti sunt*
    - *milites* : tête *traducti*, `nsubj:pass`
    - *Rhenum* : tête *traducti*, `obl:lmod`

#### DA-5

[DA-5](phaenomena/accusatiuus-duplex.md#regle) : La chose peut être une proposition : une interrogative indirecte (*rogo te quid facias*) ou une proposition en *ut* (*rogo te ut uenias*).

- `da-05a` *rogo te quid facias*
    - *te* : tête *rogo*, `obj`
    - *facias* : tête *rogo*, `ccomp`
    - *la chose est une interrogative indirecte : ccomp, la personne reste obj*
- `da-05b` *rogo te ut uenias*
    - *te* : tête *rogo*, `obj`
    - *uenias* : tête *rogo*, `ccomp`

#### DA-6

[DA-6](phaenomena/accusatiuus-duplex.md#regle) : Ce n'est pas un double accusatif quand le second accusatif est l'attribut de l'objet (*eum consulem creant*, *me miserum facis*).

- `da-06` *eum consulem creant*
    - *eum* : tête *creant*, `obj`
    - *consulem* : tête *creant*, `xcomp`
    - *second accusatif attribut de l'objet : xcomp, pas un double accusatif*
- `da-06b` *me miserum facis*
    - *miserum* : tête *facis*, `xcomp`
    - *second accusatif attribut de l'objet : xcomp, pas un double accusatif*

#### DA-7

[DA-7](phaenomena/accusatiuus-duplex.md#regle) : L'accusatif de relation, qui désigne la partie du corps ou l'aspect concerné, est `obl` du verbe ou de l'adjectif qu'il précise, même auprès d'un participe passif : *tremit artus*, *os umerosque deo similis*, *nuda pedem*.

- `da-07` *tremit artus*
    - *artus* : tête *tremit*, `obl`
    - *accusatif de relation : obl, ce n'est pas un objet (Pinkster I, § 10.92)*

#### DA-8

[DA-8](phaenomena/accusatiuus-duplex.md#regle) : Avec un verbe d'habillement au passif autocausatif (*induor*, *exuor*, *cingor*, *accingor*, *amicior*), l'accusatif du vêtement est `obj` : *indutus togam*, *galeam induitur*.

- `da-08` *togam indutus est*
    - *togam* : tête *indutus*, `obj`
    - *passif autocausatif d'un verbe d'habillement : le vêtement est obj (Pinkster I, § 5.20)*

#### DA-9

[DA-9](phaenomena/accusatiuus-duplex.md#regle) : Un neutre à l'accusatif employé comme circonstant de manière ou de quantité (« accusatif adverbial ») :

- `obq-06a` *multum ab hac consuetudine differunt*
    - *multum* : tête *differunt*, `advmod`, `ADV`, lemme *multum*
    - *ab des verbes de différence : argument prépositionnel, obl:arg (Pinkster I, § 4.39) ; multum adverbe (§ 10.63)*
- `da-09` *dulce ridet*
    - *dulce* : tête *ridet*, `obl`, `ADJ`, lemme *dulcis*
    - *neutre adverbial sans entrée d'adverbe : ADJ obl (Pinkster I, § 10.45)*

#### DA-10

[DA-10](phaenomena/accusatiuus-duplex.md#regle) : Objet incorporé au verbe : *animum aduertere rem* « remarquer une chose », *ludos facere aliquem* « se jouer de quelqu'un ».

- `da-10a` *rem animum aduertit*
    - *rem* : tête *aduertit*, `obj`
    - *animum* : tête *aduertit*, `obl:arg`
    - *animum aduertere rem*

### Complétives en *quod* et *quin*

[Complétives en *quod* et *quin*](phaenomena/quod-quin.md#regle)

#### QQ-1

[QQ-1](phaenomena/quod-quin.md#regle) : Une proposition en *quod*, *quia* ou *quoniam* qui est l'objet du verbe est `ccomp`, et son subordonnant `SCONJ` `mark`.

- `qq-01a` *gaudeo quod uenisti*
    - *quod* : tête *uenisti*, `mark`, `SCONJ`
    - *uenisti* : tête *gaudeo*, `ccomp`
    - *quod après un verbe de sentiment : ccomp, quod SCONJ mark*
- `qq-01c` *quod scribis, gaudeo*
    - *scribis* : tête *gaudeo*, `ccomp`
    - *proposition en tête, mais exigée par gaudeo : ccomp (Pinkster I, § 4.3, § 4.11)*
- `qq-01d` *laudo te quod uenisti*
    - *uenisti* : tête *laudo*, `ccomp`
    - *la personne louée est objet, la proposition dit le contenu de l'éloge : ccomp (Pinkster II, § 15.10)*
- `qq-01b` *scio quia filius uenit*
    - *quia* : tête *uenit*, `mark`, `SCONJ`
    - *uenit* : tête *scio*, `ccomp`
    - *latin tardif : scio quia, ccomp*

#### QQ-2

[QQ-2](phaenomena/quod-quin.md#regle) : Une proposition en *quod* qui est le sujet est `csubj` : *accedit quod*, *fit quod*, *bene accidit quod*, *apparet quod*, *constat quod*.

- `qq-02a` *accedit quod Caesar abest*
    - *abest* : tête *accedit*, `csubj`
    - *proposition en quod sujet : csubj*
- `qq-02b` *dicitur quod uenit*
    - *uenit* : tête *dicitur*, `csubj:pass`
    - *après un verbe passif : csubj:pass*

#### QQ-3

[QQ-3](phaenomena/quod-quin.md#regle) : Une proposition en *quod* qui développe un pronom préparatoire ou un nom de fait (*hoc… quod*, *illud… quod*, *ex eo quod*, *in hoc quod*, *ea res quod*) dépend de ce pronom ou de ce nom en `acl`.

- `cir-05c` *pro eo quod fecit, laudatur*
    - *eo* : tête *laudatur*, `obl`
    - *fecit* : tête *eo*, `acl`
    - *pro eo quod : eo obl, la proposition en quod acl de eo*
- `qq-03` *hoc leue est quod sum nocens*
    - *hoc* : tête *leue*, `nsubj`
    - *nocens* : tête *hoc*, `acl`
    - *hoc… quod : hoc garde sa fonction, la proposition acl de hoc*
- `qq-03c` *id ago ut ueniat*
    - *ueniat* : tête *id*, `acl`
    - *id… ut : la proposition en ut développe id, acl de id*
- `qq-03d` *illud scio, te errare*
    - *errare* : tête *illud*, `acl`
    - *illud… te errare : l'infinitive développe illud, acl de illud*

#### QQ-4

[QQ-4](phaenomena/quod-quin.md#regle) : *quod* causal (« parce que ») est `advcl` ([CIR-1](phaenomena/circumstantiales.md#regle)), y compris après *damno* et *condemno* (*damnatus est quod…*).

- `qq-04a` *damno te quod uenisti*
    - *uenisti* : tête *damno*, `advcl`
    - *après damno, la proposition dit la raison : advcl (Pinkster II, § 15.10)*
- `qq-04b` *quod scribis, mihi mens integra est*
    - *scribis* : tête *integra*, `advcl`
    - *quod de relation en tête de phrase : la principale est complète, advcl (d'après Cic. Att. 3.13.2, Pinkster I, § 10.78)*
- `ex-02b` *quod ad me attinet, consentio*
    - *quod* : `nsubj`, `PRON`, lemme *qui*
    - *attinet* : tête *consentio*, `advcl:relcl`
    - *quod ad me attinet : quod relatif, nsubj d'attinet ; relative autonome, non dislocated (II, § 16.38)*
- `qq-04g` *quantum ad me attinet, abeat*
    - *attinet* : tête *abeat*, `advcl:cmp`
    - *quantum ad me attinet : comparative de quantus*

#### QQ-5

[QQ-5](phaenomena/quod-quin.md#regle) : *quin* :

- `qq-05a` *non dubito quin ueniat*
    - *quin* : tête *ueniat*, `mark`, `SCONJ`
    - *ueniat* : tête *dubito*, `ccomp`
    - *quin après un verbe nié de doute : ccomp*
- `qq-05b` *nemo est quin sciat*
    - *sciat* : tête *nemo*, `acl`
    - *quin après un pronom nié : acl du pronom*
- `qq-05c` *numquam exit quin emat*
    - *emat* : tête *exit*, `advcl`
    - *principale niée « sans que » : advcl*
- `qq-05d` *quin uenis?*
    - *quin* : tête *uenis*, `advmod`, `ADV`
    - *quin « pourquoi ne… pas » : ADV advmod*
- `qq-05e` *fieri non potest quin ueniat*
    - *ueniat* : tête *potest*, `csubj`
    - *quin après un impersonnel nié : csubj (II, § 15.38)*
- `qq-05f` *nihil praetermisi quin scribam*
    - *scribam* : tête *praetermisi*, `ccomp`
    - *quin après un verbe nié d'omission, pronom nié objet : ccomp*

#### QQ-6

[QQ-6](phaenomena/quod-quin.md#regle) : *quod* relatif ou conjonction ?

- `cir-05c` *pro eo quod fecit, laudatur*
    - *quod* : `SCONJ`
    - *pro eo quod : eo obl, la proposition en quod acl de eo*
- `qq-06` *librum quod scripsisti*
    - *quod* : tête *scripsisti*, `obj`, `PRON`, lemme *qui*
    - *quod avec une fonction dans sa proposition : pronom relatif*

### Corrélatives et comparatives de manière

[Corrélatives et comparatives de manière](phaenomena/correlatiuae.md#regle)

#### COR-1

[COR-1](phaenomena/correlatiuae.md#regle) : Une proposition de manière ou de comparaison introduite par *ut*, *sicut*, *sicuti*, *uelut*, *ueluti*, *tamquam*, *quasi*, *quemadmodum*, *ceu*, *prout* est `advcl:cmp` du prédicat qu'elle modifie.

- `ell-03` *fecit sicut pater*
    - *sicut* : tête *pater*, `mark`, `SCONJ`
    - *subordonnée de manière sans verbe : ELL-1 hors coordination*
- `cor-01` *ut sementem feceris, ita metes*
    - *ut* : tête *feceris*, `mark`, `SCONJ`
    - *feceris* : tête *metes*, `advcl:cmp`
    - *ut… ita : la comparative advcl:cmp du prédicat principal, ita advmod du même prédicat*
- `cor-03` *ita fecit ut dixerat*
    - *dixerat* : tête *fecit*, `advcl:cmp`
    - *ita… ut comparatif : la subordonnée dépend du prédicat, non de ita*

#### COR-2

[COR-2](phaenomena/correlatiuae.md#regle) : Une comparative de manière sans verbe (*sicut oues*, *uelut umbra*, *tamquam hostis*, *ut consul*) suit [ELL-3](phaenomena/ellipsis.md#regle).

- `ell-03` *fecit sicut pater*
    - *pater* : tête *fecit*, `advcl:cmp`
    - *subordonnée de manière sans verbe : ELL-1 hors coordination*
- `cor-02` *transit uelut umbra*
    - *umbra* : tête *transit*, `advcl:cmp`
    - *comparative de manière sans verbe : reste promu advcl:cmp, jamais obl:cmp*

#### COR-3

[COR-3](phaenomena/correlatiuae.md#regle) : Un corrélatif de manière dans la principale (*ita*, *sic*, *item*, *proinde*, *perinde*, *eodem modo*) dépend du prédicat principal en `advmod` (ou `obl` s'il est nominal).

- `cor-01` *ut sementem feceris, ita metes*
    - *feceris* : tête *metes*, `advcl:cmp`
    - *ita* : tête *metes*, `advmod`
    - *ut… ita : la comparative advcl:cmp du prédicat principal, ita advmod du même prédicat*
- `cor-03` *ita fecit ut dixerat*
    - *ita* : tête *fecit*, `advmod`
    - *dixerat* : tête *fecit*, `advcl:cmp`
    - *ita… ut comparatif : la subordonnée dépend du prédicat, non de ita*
- `cor-03b` *perinde euenit ac putabam*
    - *perinde* : tête *euenit*, `advmod`
    - *putabam* : tête *euenit*
    - *perinde ac : ac SCONJ mark, la subordonnée dépend du prédicat, non de perinde*

#### COR-4

[COR-4](phaenomena/correlatiuae.md#regle) : Comparaison d'égalité (*tam… quam*, *aeque… ac*, *non minus… quam*) : *tam* est `advmod` du mot qu'il gradue.

- `cor-04` *tam fortis erat quam Caesar*
    - *tam* : tête *fortis*, `advmod`
    - *quam* : tête *Caesar*, `case`
    - *Caesar* : tête *fortis*, `obl:cmp`
    - *tam… quam : tam advmod du mot gradué, le terme obl:cmp de ce mot*
- `cor-04b` *tam celeriter cucurrit quam potuit*
    - *tam* : tête *celeriter*, `advmod`
    - *potuit* : tête *celeriter*, `advcl:cmp`
    - *égalité avec un verbe dans le second terme : advcl:cmp du mot gradué*
- `cor-05c` *tam doctus est quam frater*
    - *tam* : tête *doctus*, `advmod`, `ADV`
    - *frater* : tête *doctus*, `obl:cmp`
    - *avec un mot gradué : comparaison d'égalité, tam advmod*

#### COR-5

[COR-5](phaenomena/correlatiuae.md#regle) : *tam… quam* « aussi bien… que », sans mot gradué et entre deux termes de même fonction (*tam de casis quam de rebus*, *tam clerici quam laici*), est une coordination ([CO-6](phaenomena/coordinatio.md#regle)).

- `cor-05` *tam clerici quam laici uenerunt*
    - *tam* : tête *clerici*, `cc`, `CCONJ`
    - *quam* : tête *laici*, `cc`, `CCONJ`
    - *laici* : tête *clerici*, `conj`
    - *tam… quam « aussi bien… que » : coordination, tam et quam CCONJ cc*
- `cor-05b` *tam de casis quam de rebus nos loquimur*
    - *tam* : tête *casis*, `cc`, `CCONJ`
    - *quam* : tête *rebus*, `cc`, `CCONJ`
    - *rebus* : tête *casis*, `conj`
    - *tam… quam entre deux groupes prépositionnels de même fonction : coordination*

#### COR-6

[COR-6](phaenomena/correlatiuae.md#regle) : *tantus… quantus*, *talis… qualis*, *tot… quot*, *totiens… quotiens* : la proposition de *quantus*, *qualis*, *quot* ou *quotiens* est comparative.

- `cor-06a` *talis est qualis semper fuit*
    - *talis* : `DET`
    - *qualis* : tête *talis*, `advcl:cmp`, `DET`
    - *talis… qualis : la proposition de qualis advcl:cmp du corrélatif*
- `cor-06b` *quantum potest laborat*
    - *quantum* : `DET`
    - *potest* : tête *laborat*, `advcl:cmp`
    - *sans corrélatif : advcl:cmp du prédicat*
- `cor-06c` *quotiens uenit gaudeo*
    - *quotiens* : tête *uenit*, `mark`, `SCONJ`
    - *uenit* : tête *gaudeo*, `advcl`
    - *quotiens sans totiens : subordonnant temporel, SCONJ mark, advcl*
- `cor-06f` *quantum scio, abiit*
    - *scio* : tête *abiit*, `advcl:cmp`
    - *quantum scio : comparative, comme quantum potest*
- `qq-04g` *quantum ad me attinet, abeat*
    - *attinet* : tête *abeat*, `advcl:cmp`
    - *quantum ad me attinet : comparative de quantus*

#### COR-7

[COR-7](phaenomena/correlatiuae.md#regle) : Comparaison proportionnelle (*quo… eo*, *quanto… tanto*) : *quo* et *quanto* sont la mesure de la différence dans leur proposition, en `obl` ([CMP-6](phaenomena/comparatio.md#regle)).

- `cor-07` *quo plura habent, eo plura cupiunt*
    - *quo* : tête *plura*, `obl`
    - *habent* : tête *cupiunt*, `advcl:cmp`
    - *eo* : tête *plura*, `obl`
    - *quo… eo : mesures de la différence obl ; la proposition de quo advcl:cmp du prédicat principal*
- `cor-07b` *quanto diutius manet, tanto magis timet*
    - *quanto* : tête *manet*, `obl`
    - *manet* : tête *timet*, `advcl:cmp`
    - *tanto* : tête *magis*, `obl`
    - *quanto… tanto : quanto obl de sa proposition advcl:cmp, tanto obl du comparatif*

#### COR-8

[COR-8](phaenomena/correlatiuae.md#regle) : Une proposition consécutive annoncée par un corrélatif (*ita… ut*, *tam… ut*, *tantus… ut*, *adeo… ut*, *talis… ut*) n'est pas comparative.

- `ut-02b` *tanta uis fuit ut muri omnes caderent*
    - *tanta* : tête *uis*, `det`
    - *caderent* : tête *fuit*, `advcl`
    - *consécutive annoncée par un corrélatif : advcl du prédicat principal*
- `cor-08b` *ita pugnauit ut uinceret*
    - *ita* : tête *pugnauit*, `advmod`
    - *uinceret* : tête *pugnauit*, `advcl`
    - *ita… ut consécutif : advcl, ita advmod*

#### COR-9

[COR-9](phaenomena/correlatiuae.md#regle) : *quasi*, *tamquam* ou *uelut* au sens de « pour ainsi dire » ou « environ », sans comparaison reconstructible (*quasi quidam*, *quasi decem*), sont `ADV` `advmod` du mot qu'ils modifient.

- `cor-09` *uenerunt quasi decem milites*
    - *quasi* : tête *decem*, `advmod`, `ADV`
    - *quasi « environ » : ADV advmod du mot modifié*
- `cor-09b` *quasi quidam uenit*
    - *quasi* : tête *quidam*, `advmod`, `ADV`
    - *quasi « pour ainsi dire » : ADV advmod du mot modifié ; quidam seul : PRON*

#### COR-10

[COR-10](phaenomena/correlatiuae.md#regle) : Proportion avec un superlatif ou un comparatif.

- `cor-10a` *ut quisque optime dicit ita timet*
    - *optime* : tête *timet*, `advcl:cmp`
    - *ita* : tête *timet*, `advmod`
    - *ut quisque… ita*

#### COR-11

[COR-11](phaenomena/correlatiuae.md#regle) : *ut* restrictif ou explicatif.

- `cor-11a` *Clodius ut erat furiosus respondit*
    - *furiosus* : tête *respondit*, `advcl:cmp`
    - *ut explicatif avec un verbe*

### Dislocation, parenthèse, ponctuation et racine

[Dislocation, parenthèse, ponctuation et racine](phaenomena/extra.md#regle)

#### EX-1

[EX-1](phaenomena/extra.md#regle) : Un thème, c'est-à-dire un groupe nominal placé en tête, sans fonction marquée dans la proposition qui suit et souvent repris par un pronom (*cancer ater, is olet* ; nominatif suspendu), est `dislocated` du prédicat de cette proposition, sans sous-type.

- `ex-01` *cancer ater, is male olet*
    - *cancer* : tête *olet*, `dislocated`
    - *is* : tête *olet*, `nsubj`
    - *thème suspendu repris par un pronom : dislocated, sans sous-type ; le pronom garde sa fonction*
- `ex-01b` *Marcus, eum uidi*
    - *Marcus* : tête *uidi*, `dislocated`
    - *eum* : tête *uidi*, `obj`
    - *nominatif suspendu repris par un pronom objet : dislocated*

#### EX-2

[EX-2](phaenomena/extra.md#regle) : Un constituant en tête qui porte une préposition ou un cas de complément (*de forma*, *ceterum de…*) n'est pas un thème : il est `obl` du prédicat principal.

- `ex-02` *de forma, nihil dico*
    - *forma* : tête *dico*, `obl`
    - *constituant en tête avec préposition : obl, pas un thème*
- `ex-02b` *quod ad me attinet, consentio*
    - *attinet* : tête *consentio*, `advcl:relcl`
    - *quod ad me attinet : quod relatif, nsubj d'attinet ; relative autonome, non dislocated (II, § 16.38)*

#### EX-3

[EX-3](phaenomena/extra.md#regle) : Une relative antéposée reprise par un mot de la principale n'est pas `dislocated` :

- `ex-03a` *qui uenit, is laudem meretur*
    - *uenit* : tête *is*, `acl:relcl`
    - *relative antéposée reprise par un pronom : acl:relcl du pronom, pas dislocated*
- `ex-03b` *ubi fuit, ibi manet*
    - *fuit* : tête *manet*, `advcl:relcl`
    - *ibi* : tête *manet*, `advmod:lmod`
    - *relative reprise par un adverbe : dépend du prédicat principal, l'adverbe garde sa relation*

#### EX-4

[EX-4](phaenomena/extra.md#regle) : Une queue est un groupe ajouté après la proposition et qui désigne le même référent qu'un de ses constituants.

- `ex-04` *eam dedi, urnam sacram*
    - *urnam* : tête *dedi*, `dislocated`
    - *queue qui double un pronom : dislocated du prédicat, comme le thème*
- `ex-04b` *pretium recepi, denarios decem*
    - *denarios* : tête *pretium*, `appos`
    - *queue après la proposition, référent d'un nom : appos*
- `ord-01d` *is olet, cancer*
    - *cancer* : tête *olet*, `dislocated`
    - *queue : dislocated, comme le thème qui précède (II, § 22.16)*

#### EX-5

[EX-5](phaenomena/extra.md#regle) : Une parenthèse, c'est-à-dire une phrase ou une proposition insérée sans lien grammatical (*balbi non sumus*, *nec quisquam alius affuit*), est `parataxis` du prédicat de la proposition hôte.

- `or-04a` *parce, precor, mihi*
    - *precor* : tête *parce*, `parataxis:reporting`
    - *verbe de demande en parenthèse : parataxis:reporting*
- `ex-05` *Caesar (nec quisquam alius affuit) uicit*
    - *affuit* : tête *uicit*, `parataxis`
    - *parenthèse : parataxis du prédicat hôte ; parenthèses appariées sur la tête de la parenthèse*

#### EX-6

[EX-6](phaenomena/extra.md#regle) : Ponctuation (norme adnotationes-latinae) : chaque signe est `PUNCT`, de lemme sa forme, en `punct`, et n'a jamais de dépendant.

- `ell-01a` *Caesar Gallos uicit, Pompeius Hispanos*
    - *,* : tête *Pompeius*, `punct`
    - *membre elliptique : le sujet est promu, l'objet en dépend en orphan*
- `abs-01a` *urbe capta, Caesar ad castra rediit*
    - *,* : tête *capta*, `punct`
    - *participe passif : nom nsubj:pass, participe advcl:abs du prédicat principal*
- `co-05a` *ueni, uidi, uici*
    - *,* : tête *uidi*, `punct`
    - *conjoints juxtaposés sur le même plan : conj (CO-5)*
- `rel-03` *diem dicit, qua die conueniant*
    - *,* : tête *conueniant*, `punct`
    - *relatif déterminant : DET det sous le lemme qui*
- `det-03` *quae res te mouet?*
    - *?* : tête *mouet*, `punct`
    - *interrogatif accordé à un nom : DET det, lemme quis*
- `or-01b` *Marcus dixit: ueni*
    - *:* : tête *ueni*, `punct`
    - *verbe de parole avant le discours, deux-points : un seul arbre*
- `nom-03c` *Chrysopolim cepere, urbem in Arabia*
    - *,* : tête *urbem*, `punct`
    - *apposition détachée, même à distance*
- `voc-01a` *Marce, ueni*
    - *,* : tête *Marce*, `punct`
    - *apostrophe : vocative du prédicat ; les virgules se rattachent à l'apostrophe*
- `ex-01` *cancer ater, is male olet*
    - *,* : tête *cancer*, `punct`
    - *thème suspendu repris par un pronom : dislocated, sans sous-type ; le pronom garde sa fonction*
- `ex-05` *Caesar (nec quisquam alius affuit) uicit*
    - *(* : tête *affuit*, `punct`
    - *)* : tête *affuit*, `punct`
    - *parenthèse : parataxis du prédicat hôte ; parenthèses appariées sur la tête de la parenthèse*
- `ex-06` *Caesar uenit.*
    - *.* : tête *uenit*, `punct`, `PUNCT`, lemme *.*
    - *signe final rattaché à la racine*
- `ex-06b` *uenisti, Marce.*
    - *,* : tête *Marce*, `punct`
    - *.* : tête *uenisti*, `punct`
    - *signe final après une apostrophe : il va à la racine, non à l'apostrophe*
- `ex-06c` *Caesar, qui uenit, et Pompeius pugnant*
    - *,* : tête *uenit*, `punct`
    - *,* : tête *uenit*, `punct`
    - *virgule qui ferme une relative et précède un conjoint : elle va à la tête de la relative*
- `ex-06d` *uenit, cum uidisset, fugit*
    - *,* : tête *fugit*, `punct`
    - *,* : tête *uidisset*, `punct`
    - *virgule d'asyndète suivie d'une subordonnée antéposée : elle va au conjoint qui suit*
- `ex-07a` *uenit; abiit.*
    - *.* : tête *uenit*, `punct`
    - *principales coordonnées : la racine est le premier conjoint ; le point-virgule ne coupe pas la phrase*

#### EX-7

[EX-7](phaenomena/extra.md#regle) : Racine : chaque phrase a une seule racine, le prédicat de sa proposition principale.

- `ex-07a` *uenit; abiit.*
    - *uenit* : racine
    - *abiit* : tête *uenit*, `conj`
    - *principales coordonnées : la racine est le premier conjoint ; le point-virgule ne coupe pas la phrase*
- `ex-07b` *uenit: uicit.*
    - *uenit* : racine
    - *deux-points : ne coupe pas la phrase ; un seul arbre, la racine est la première principale*

#### EX-8

[EX-8](phaenomena/extra.md#regle) : Lacunes et signes d'édition (*[--]*, *†*, *\*\*\**, *+*, *< >*) : `PUNCT` `punct`, rattachés selon EX-6.

- `gen-02` *Caesar < in > Galliam uenit*
    - *>* : tête *in*, `punct`, `PUNCT`
    - *mot ajouté par l'éditeur entre crochets obliques : annoté comme un mot du texte*
- `ex-08` *Caesar [...]us [--] uenit*
    - *[...]us* : tête *uenit*, `dep`, `X`
    - *[--]* : tête *uenit*, `punct`, `PUNCT`
    - *mot mutilé : X en dep du prédicat ; signe de lacune PUNCT punct*
- `le-08b` *Romam [...]it uenit*
    - *[...]it* : tête *uenit*, `dep`, `X`
    - *mot illisible : lemme _, X, Doute=lacune, dep du prédicat*

#### EX-9

[EX-9](phaenomena/extra.md#regle) : Répétition ou correction de copiste conservée par l'édition (dittographie, faux départ) : la forme abandonnée est `reparandum` de celle qui la remplace.

- `ex-09` *uen uenit*
    - *uen* : tête *uenit*, `reparandum`
    - *faux départ conservé par l'édition : reparandum de la forme qui le remplace*
- `ex-09b` *et et Marcus uenit*
    - *et* : tête *et*, `reparandum`, `CCONJ`
    - *dittographie : le premier mot est reparandum du second, garde sa catégorie*

#### EX-10

[EX-10](phaenomena/extra.md#regle) : Mot qui annonce une phrase : *hoc*, *illud*, *ita*, *sic* suivis, sans subordonnant, d'une proposition indépendante qui les développe (*sic est factum : seruus uenit* ; *hoc scio : non redibit*).

- `ex-10a` *hoc scio: non redibit*
    - *hoc* : tête *scio*, `obj`
    - *redibit* : tête *scio*, `parataxis`
    - *hoc annonce une phrase*

### Expressions figées et subordonnants composés

[Expressions figées et subordonnants composés](phaenomena/fixed.md#regle)

#### FIX-1

[FIX-1](phaenomena/fixed.md#regle) : `fixed` ne s'emploie que pour une suite de mots contigus qui remplit le rôle d'un seul mot grammatical (adverbe, subordonnant, préposition, connecteur, interjection), dont on ne peut ni fléchir, ni modifier, ni séparer les éléments.

- `cir-05a` *simul ac uenit, abiit*
    - *ac* : tête *simul*, `fixed`
    - *subordonnant composé contigu : premier mot mark, qui garde sa catégorie (FIX-1), les suivants fixed*
- `par-05a` *Caesarem, id est ducem, uidi*
    - *est* : tête *id*, `fixed`
    - *id est : id tête, est fixed, l'ensemble advmod de la reformulation nominale (appos)*
- `fix-01a` *quam ob rem abiit*
    - *ob* : tête *quam*, `fixed`
    - *rem* : tête *quam*, `fixed`
    - *quam ob rem : expression figée, tête quam avec la relation du mot unique (advmod) ; quam, accordé à rem, reste DET (DET-3, FIX-1)*
- `int-07d` *nescio quem uideo*
    - *nescio* : `obj`
    - *nescio quem : quis décliné dans l'expression figée (I, § 7.135)*

#### FIX-2

[FIX-2](phaenomena/fixed.md#regle) : Liste fermée des expressions `fixed` :

- `cir-05a` *simul ac uenit, abiit*
    - *simul* : tête *uenit*, `mark`
    - *ac* : tête *simul*, `fixed`
    - *subordonnant composé contigu : premier mot mark, qui garde sa catégorie (FIX-1), les suivants fixed*
- `int-07` *grande nescio quid parat*
    - *quid* : tête *nescio*, `fixed`
    - *nescio quid indéfini : nescio tête avec la relation du constituant, quid fixed*
- `neg-04b` *ne quidem uenit*
    - *quidem* : tête *ne*, `fixed`
    - *ne quidem en contact : quidem fixed de ne*
- `par-05a` *Caesarem, id est ducem, uidi*
    - *id* : tête *ducem*, `advmod`
    - *id est : id tête, est fixed, l'ensemble advmod de la reformulation nominale (appos)*
- `fix-01a` *quam ob rem abiit*
    - *quam* : tête *abiit*, `advmod`
    - *ob* : tête *quam*, `fixed`
    - *rem* : tête *quam*, `fixed`
    - *quam ob rem : expression figée, tête quam avec la relation du mot unique (advmod) ; quam, accordé à rem, reste DET (DET-3, FIX-1)*
- `fix-01b` *nihilo minus uenit*
    - *nihilo* : tête *uenit*, `advmod`
    - *minus* : tête *nihilo*, `fixed`
    - *nihilo minus en deux mots : fixed*
- `fix-01c` *uerbi gratia dico*
    - *uerbi* : tête *dico*, `advmod`
    - *gratia* : tête *uerbi*, `fixed`
    - *uerbi gratia : fixed*
- `fix-02` *de sub terra exiit*
    - *de* : tête *terra*, `case`
    - *sub* : tête *de*, `fixed`
    - *double préposition tardive : la première tête et case, la seconde fixed*

#### FIX-3

[FIX-3](phaenomena/fixed.md#regle) : Ne sont pas `fixed` les suites dont un élément fléchit ou se laisse modifier (sauf *nescio quis*, FIX-1).

- `pre-05a` *usque ad mortem pugnauit*
    - *usque* : tête *mortem*, `advmod`
    - *usque devant une préposition : ADV advmod du nom régi*
- `fix-03a` *res publica floret*
    - *publica* : tête *res*, `amod`
    - *res publica : analyse ordinaire, publica amod, deux lemmes*
- `fix-03b` *ita egit ut omnes laudarent*
    - *ita* : tête *egit*, `advmod`
    - *ut* : tête *laudarent*, `mark`
    - *ita ut : ita advmod du prédicat principal, ut mark de sa proposition*
- `fix-03e` *tunc risit cum uenisti*
    - *tunc* : tête *risit*, `advmod:tmod`, `ADV`
    - *cum* : tête *uenisti*, `mark`
    - *tunc cum : corrélatif de temps, advmod:tmod du prédicat principal, cum mark de sa proposition*
- `fix-03c` *una cum amicis uenit*
    - *una* : tête *amicis*, `advmod`, `ADV`
    - *una cum : una ADV advmod du nom régi par cum*
- `fix-03d` *sicut et nos ita faciunt*
    - *et* : tête *nos*, `advmod:emph`, `ADV`
    - *sicut et : et « aussi » ADV advmod:emph du mot qui suit*

#### FIX-4

[FIX-4](phaenomena/fixed.md#regle) : *quod* devant *si*, *nisi*, *ubi*, *cum*, *ut* ou *utinam* en tête de phrase (*quod si…*, *quod ubi…*) est un connecteur.

- `fix-04` *quod si uenerit, gaudebo*
    - *quod* : tête *gaudebo*, `discourse`, `PART`, lemme *quod*
    - *quod si en tête de phrase : quod PART discourse du prédicat principal*
- `fix-04b` *quod ubi uidit abiit*
    - *quod* : tête *abiit*, `discourse`, `PART`, lemme *quod*
    - *quod ubi en tête de phrase : quod PART discourse*

#### FIX-5

[FIX-5](phaenomena/fixed.md#regle) : Formules des chartes :

- `fix-05a` *Petrus qui supra subscripsit*
    - *qui* : tête *Petrus*, `acl:relcl`
    - *supra* : tête *qui*, `orphan`
    - *qui supra : relative sans verbe, qui tête, supra orphan, le groupe acl:relcl*
- `fix-05b` *locus supra dictus uenditur*
    - *supra* : tête *dictus*, `advmod`
    - *dictus* : tête *locus*, `acl`
    - *supra dictus : le participe acl du nom, l'adverbe advmod du participe*
- `ld-04c` *praedicta causa ualet*
    - *praedicta* : `acl`, `VERB`
    - *praedictus « susdit » : hors de la liste, VERB, lemme praedico, acl*
- `le-05b` *suprascriptus locus uenditur*
    - *suprascriptus* : `acl`, `VERB`
    - *suprascriptus : le Vocabularium n'a que le verbe suprascribo (test 1)*

### Supin

[Supin](phaenomena/supinum.md#regle)

#### SUP-1

[SUP-1](phaenomena/supinum.md#regle) : Le supin est `VERB`, avec le trait `VerbForm=Sup` et un cas : `Case=Acc` en *-um*, `Case=Abl` en *-u*.

- `sup-01` *salutatum uenit*
    - *salutatum* : `VERB`, lemme *saluto*, traits `VerbForm=Sup|Case=Acc`
    - *supin en -um après un verbe de mouvement : VERB VerbForm=Sup Case=Acc, advcl*
- `sup-03` *facile dictu est*
    - *dictu* : `VERB`, traits `VerbForm=Sup|Case=Abl`
    - *supin en -u d'un adjectif d'évaluation : advcl de l'adjectif*
- `sup-05c` *auditum uenit*
    - *auditum* : `VERB`, lemme *audio*
    - *supin en -um après un verbe de mouvement : VERB, lemme du verbe*

#### SUP-2

[SUP-2](phaenomena/supinum.md#regle) : Le supin en *-um* après un verbe de mouvement ou qui implique un mouvement (*eo*, *uenio*, *mitto*, *proficiscor*, *uoco*, *do*) est `advcl` de ce verbe : c'est une proposition finale.

- `sup-01` *salutatum uenit*
    - *salutatum* : tête *uenit*, `advcl`
    - *supin en -um après un verbe de mouvement : VERB VerbForm=Sup Case=Acc, advcl*
- `sup-02` *legatos mittunt auxilium rogatum*
    - *auxilium* : tête *rogatum*, `obj`
    - *rogatum* : tête *mittunt*, `advcl`
    - *les compléments du supin dépendent de lui*

#### SUP-3

[SUP-3](phaenomena/supinum.md#regle) : Le supin en *-u* qui précise un adjectif ou une expression d'évaluation (*facilis*, *difficilis*, *mirabilis*, *incredibilis*, *dignus*, *horribilis*, *optimus*, *fas*, *nefas*, *opus est*) est `advcl` de cet adjectif ou de ce nom prédicat.

- `sup-03` *facile dictu est*
    - *dictu* : tête *facile*, `advcl`
    - *supin en -u d'un adjectif d'évaluation : advcl de l'adjectif*
- `sup-03b` *nefas est dictu*
    - *dictu* : tête *nefas*, `advcl`
    - *supin en -u d'une expression d'évaluation : advcl du nom prédicat*

#### SUP-4

[SUP-4](phaenomena/supinum.md#regle) : Infinitif futur passif (*urbem captum iri*, *se occisum iri*) : *iri* est un `VERB` à l'infinitif, tête de la proposition, avec la relation de celle-ci (`ccomp` dans une infinitive, [ACI-1](phaenomena/accusativus-cum-infinitivo.md#regle)).

- `sup-04` *puto urbem captum iri*
    - *urbem* : tête *captum*, `obj`
    - *captum* : tête *iri*, `advcl`
    - *iri* : tête *puto*, `ccomp`, `VERB`, lemme *eo*
    - *infinitif futur passif : iri tête VERB, le supin advcl de iri, l'accusatif obj du supin*
- `sup-04b` *dixit se occisum iri*
    - *se* : tête *occisum*, `obj`
    - *occisum* : tête *iri*, `advcl`
    - *iri* : tête *dixit*, `ccomp`, `VERB`
    - *se occisum iri : se obj du supin, iri tête ccomp*

#### SUP-5

[SUP-5](phaenomena/supinum.md#regle) : Une forme en *-um* ou en *-u* n'est un supin que dans les emplois de SUP-2 (*-um* après un verbe de mouvement) et de SUP-3 (*-u* auprès d'une expression d'évaluation).

- `sup-05` *maior natu est*
    - *natu* : `NOUN`, lemme *natus*
    - *forme en -u à fonction de nom : NOUN sous son propre lemme*
- `sup-05b` *auditu percipit*
    - *auditu* : `NOUN`, lemme *auditus*
    - *forme en -u avec un sens de nom : NOUN sous son propre lemme*
- `sup-05c` *auditum uenit*
    - *auditum* : `VERB`, lemme *audio*
    - *supin en -um après un verbe de mouvement : VERB, lemme du verbe*

### Adverbes focalisants

[Adverbes focalisants](phaenomena/focus.md#regle)

#### FOC-1

[FOC-1](phaenomena/focus.md#regle) : Les particules d'emphase sont `advmod:emph` et dépendent du mot qui est leur portée.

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

[FOC-2](phaenomena/focus.md#regle) : Catégories :

- `fix-03d` *sicut et nos ita faciunt*
    - *et* : `ADV`
    - *sicut et : et « aussi » ADV advmod:emph du mot qui suit*
- `foc-01` *etiam pueri uenerunt*
    - *etiam* : `ADV`
    - *etiam précède sa portée : advmod:emph du mot qui suit (FOC-1)*
- `foc-02` *ego quoque uenio*
    - *quoque* : tête *ego*, `advmod:emph`, `PART`
    - *quoque PART, suit sa portée*
- `par-06c` *nam et Caesar uenit*
    - *et* : `ADV`
    - *nam et : et « aussi », emphase du mot qui suit, non particule de liaison (II, § 22.21)*

#### FOC-3

[FOC-3](phaenomena/focus.md#regle) : Portée et place.

- `co-06a` *non solum Romae sed etiam Athenis*
    - *etiam* : tête *Athenis*, `advmod:emph`
    - *non solum… sed etiam : coordination ; solum dépend du premier terme, qui le suit, et non de solum (FOC-5)*
- `foc-01` *etiam pueri uenerunt*
    - *etiam* : tête *pueri*
    - *etiam précède sa portée : advmod:emph du mot qui suit (FOC-1)*
- `foc-01b` *tantum tres uenerunt*
    - *tantum* : tête *tres*
    - *particule exclusive tantum : advmod:emph (FOC-1)*
- `foc-01c` *sapiens solum uiuit*
    - *solum* : tête *sapiens*
    - *particule exclusive solum : advmod:emph, dépend du mot qui précède (Pinkster § 22.20, § 22.23)*
- `foc-02` *ego quoque uenio*
    - *quoque* : tête *ego*, `advmod:emph`
    - *quoque PART, suit sa portée*
- `foc-03` *etiam si pluet, ueniam*
    - *etiam* : tête *pluet*, `advmod:emph`
    - *etiam si : la particule dépend du prédicat de la subordonnée*
- `foc-05b` *non modo pueri sed etiam senes uenerunt*
    - *etiam* : tête *senes*
    - *non modo… sed etiam : modo et etiam advmod:emph, non advmod:neg, sed cc ; modo dépend du premier terme, non de modo*

#### FOC-4

[FOC-4](phaenomena/focus.md#regle) : Ne sont pas des particules d'emphase et gardent leur analyse ordinaire :

- `neg-04a` *ne epistulam quidem misit*
    - *quidem* : `discourse`, `PART`
    - *ne… quidem : tous deux dépendent du mot mis en relief*
- `foc-01d` *tantum ualet*
    - *tantum* : tête *ualet*, `advmod`, `ADV`
    - *tantum « tant », adverbe de degré du verbe : advmod, non advmod:emph*
- `foc-04a` *modo uenit*
    - *modo* : tête *uenit*, `advmod:tmod`, `ADV`
    - *modo « tout à l'heure » : advmod:tmod*
- `foc-04b` *hoc modo fecit*
    - *modo* : tête *fecit*, `obl`, `NOUN`, lemme *modus*
    - *modo nom : NOUN obl*
- `foc-04c` *ueniam modo liceat*
    - *modo* : tête *liceat*, `mark`, `SCONJ`
    - *modo « pourvu que » : SCONJ mark*
- `foc-04d` *tantum pecuniae habet*
    - *tantum* : `DET`, lemme *tantus*
    - *tantum déterminant : DET*
- `foc-04e` *maxime utilis est*
    - *maxime* : tête *utilis*, `advmod`
    - *maxime adverbe de degré : advmod*
- `foc-04f` *modo ridet, modo flet*
    - *modo* : tête *ridet*, `advmod:tmod`
    - *modo* : tête *flet*, `advmod:tmod`
    - *modo… modo : chacun advmod:tmod de son prédicat*

#### FOC-5

[FOC-5](phaenomena/focus.md#regle) : *non solum… sed etiam* et *non modo… sed etiam* : *solum*, *modo* et *etiam* sont `advmod:emph`, *non* est `advmod:neg`, et *sed* est `cc` ([CO-6](phaenomena/coordinatio.md#regle)).

- `co-06a` *non solum Romae sed etiam Athenis*
    - *non* : tête *solum*, `advmod:neg`
    - *solum* : tête *Romae*, `advmod:emph`
    - *sed* : tête *Athenis*, `cc`
    - *etiam* : tête *Athenis*, `advmod:emph`
    - *non solum… sed etiam : coordination ; solum dépend du premier terme, qui le suit, et non de solum (FOC-5)*
- `foc-05b` *non modo pueri sed etiam senes uenerunt*
    - *non* : tête *modo*, `advmod:neg`, `PART`
    - *modo* : tête *pueri*, `advmod:emph`, `ADV`
    - *sed* : tête *senes*, `cc`, `CCONJ`
    - *etiam* : `advmod:emph`, `ADV`
    - *non modo… sed etiam : modo et etiam advmod:emph, non advmod:neg, sed cc ; modo dépend du premier terme, non de modo*

#### FOC-6

[FOC-6](phaenomena/focus.md#regle) : *praecipue*, *potissimum*, *maxime* « surtout », *utique*, *certe* « du moins » : quand ils portent sur un constituant (*haec potissimum causa*, *hoc certe tempore*), ils sont `ADV` `advmod:emph` de sa tête, comme *praesertim*.

- `foc-06a` *hac causa potissimum uenit*
    - *potissimum* : tête *causa*, `advmod:emph`
    - *potissimum porte sur le constituant qui précède*

### Lemmes et traits morphologiques

[Lemmes et traits morphologiques](phaenomena/lemmata.md#regle)

#### LEM-1

[LEM-1](phaenomena/lemmata.md#regle) : Référence.

- `lem-01` *iuuenis uenit Pompeium*
    - *iuuenis* : lemme *juvenis*
    - *uenit* : lemme *venio*
    - *lemme : vedette sans quantités, v et j consonantiques, minuscule sauf nom propre*
- `lem-01c` *iam uenit*
    - *iam* : lemme *jam*
    - *adverbe : vedette avec j consonantique*

#### LEM-2

[LEM-2](phaenomena/lemmata.md#regle) : Verbes :

- `cop-04b` *Marcus uidetur sapiens*
    - *uidetur* : lemme *videor*
    - *uideor : verbe plein, attribut xcomp*
- `or-01a` *uenio, inquit, Romam*
    - *inquit* : lemme *inquam*
    - *inquit en incise : le discours dépend de lui en ccomp:reported ; inquit est la racine*
- `lem-02b` *hortatur nos*
    - *hortatur* : lemme *hortor*
    - *verbe : première personne du présent ; déponent sous sa forme passive*
- `lem-02c` *fert onus*
    - *fert* : lemme *fero*
    - *verbe irrégulier : fero*
- `lv-08d` *hostis a milite uidetur*
    - *uidetur* : lemme *video*
    - *uideor « être vu », avec un agent : vrai passif, lemme video, nsubj:pass*

#### LEM-3

[LEM-3](phaenomena/lemmata.md#regle) : Noms :

- `lem-03a` *Germani pugnant*
    - *Germani* : lemme *Germanus*
    - *peuple : lemme au singulier*
- `lem-03b` *Didonem amauit Iulia*
    - *Didonem* : lemme *Dido*
    - *Iulia* : lemme *Julia*
    - *nom propre grec : nominatif de sa propre déclinaison ; nom de femme : son propre lemme*
- `ls-04c` *Athenienses uicerunt*
    - *Athenienses* : lemme *Atheniensis*
    - *peuple publié au pluriel : singulier que le Vocabularium a comme adjectif de même sens ; Lemme= reste celui du peuple*

#### LEM-4

[LEM-4](phaenomena/lemmata.md#regle) : Adjectifs, pronoms et déterminants :

- `ptc-03b` *occisus dictator pulcherrimum uidebatur facinus*
    - *pulcherrimum* : lemme *pulcher*
    - *participe dominant en fonction de sujet : csubj*
- `cmp-05a` *Marcus magis idoneus est quam Gaius*
    - *magis* : lemme *magis*
    - *avec magis : le terme se rattache au mot que magis modifie*
- `lj-03p` *proximam uillam emit*
    - *proximam* : lemme *propior*
    - *comparatif sans positif : il est le lemme, et son superlatif le suit*

#### LEM-5

[LEM-5](phaenomena/lemmata.md#regle) : Lemmes normalisés :

- `co-02d` *nec uenit nec scripsit*
    - *nec* : lemme *neque*
    - *nec* : lemme *neque*
    - *nec… nec : chaque nec est cc de son conjoint ; nec n'est pas découpé, lemme neque*
- `co-03` *senatus ac populus Romanus decreuerunt*
    - *ac* : lemme *atque*
    - *atque reste un seul mot ; ac a pour lemme atque*
- `ag-01` *a Caesare uicti sunt*
    - *a* : lemme *ab*
    - *a/ab + ablatif d'un passif désignant le sujet de l'actif : obl:agent*
- `da-05a` *rogo te quid facias*
    - *quid* : lemme *quis*
    - *la chose est une interrogative indirecte : ccomp, la personne reste obj*
- `rel-05b` *audio quae dicis*
    - *quae* : lemme *qui*
    - *relative autonome objet à l'indicatif : ccomp:relcl*
- `lt-01f` *e castris eruperunt*
    - *e* : lemme *ex*
    - *ex urbe, e préposition : lemme ex*
- `or-06a` *se Romam iturum esse*
    - *se* : lemme *sui*
    - *discours indirect libre : l'infinitif est racine, l'accusatif nsubj*

#### LEM-6

[LEM-6](phaenomena/lemmata.md#regle) : Découpage et formes spéciales :

- `co-02a` *pugnant magnoque animo uincunt*
    - *que* : lemme *que*, découpé dans *magnoque*
    - *-que dépend de la tête du conjoint qu'il introduit, non de son hôte*
- `pre-02b` *mecum uenit*
    - *cum* : lemme *cum*, découpé dans *mecum*
    - *mecum : mot multi-tokens, le pronom porte la relation, cum case (Post)*
- `np-05` *M. Tullius dixit*
    - *M.* : lemme *Marcus*
    - *abréviation : forme écrite, lemme et traits du mot complet, Abbr=Yes*

#### LEM-7

[LEM-7](phaenomena/lemmata.md#regle) : Traits (FEATS).

- `lem-07` *rosae florebant*
    - *rosae* : traits `Case=Nom|Gender=Fem|Number=Plur`
    - *florebant* : traits `Aspect=Imp|Mood=Ind|Number=Plur|Person=3|Tense=Past|VerbForm=Fin|Voice=Act`
    - *traits : inventaire et valeurs de LEM-7 ; temps et aspect selon LEM-8*
- `lem-07b` *fortior est*
    - *fortior* : traits `Case=Nom|Degree=Cmp|Gender=Masc|Number=Sing`
    - *est* : traits `Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin`
    - *adjectif au comparatif : Case, Gender, Number, Degree*

#### LEM-8

[LEM-8](phaenomena/lemmata.md#regle) : Temps et aspect :

- `cop-03c` *facturus est*
    - *facturus* : traits `VerbForm=Part|Voice=Act|Aspect=Prosp`
    - *futur périphrastique actif : aux*
- `ptc-02a` *Marcus flens abiit*
    - *flens* : traits `VerbForm=Part|Voice=Act|Aspect=Imp`
    - *participe prédicatif accordé au sujet exprimé : advcl:pred du verbe, non acl du nom*
- `lem-07` *rosae florebant*
    - *florebant* : traits `Aspect=Imp|Mood=Ind|Number=Plur|Person=3|Tense=Past|VerbForm=Fin|Voice=Act`
    - *traits : inventaire et valeurs de LEM-7 ; temps et aspect selon LEM-8*
- `lem-08` *uenerat cum uenero*
    - *uenerat* : traits `Aspect=Perf|Mood=Ind|Tense=Pqp|VerbForm=Fin`
    - *uenero* : traits `Aspect=Perf|Mood=Ind|Tense=Fut|VerbForm=Fin`
    - *plus-que-parfait et futur antérieur*
- `ut-04a` *spero fore ut uincas*
    - *fore* : traits `VerbForm=Inf|Aspect=Prosp`
    - *fore ut : fore tête et ccomp, la proposition en ut csubj (Pinkster I, § 7.73)*

#### LEM-9

[LEM-9](phaenomena/lemmata.md#regle) : Les déponents ont `Voice=Pass` à toutes les formes de forme passive, et `Voice=Act` à leurs participes présent et futur et à leur gérondif.

- `cop-03b` *Cicero locutus est*
    - *locutus* : lemme *loquor*, traits `VerbForm=Part|Voice=Pass|Aspect=Perf`
    - *parfait d'un déponent : aux, et non aux:pass*
- `ptc-02b` *comminatus eiecit*
    - *comminatus* : traits `VerbForm=Part|Voice=Pass`
    - *participe prédicatif sans nom exprimé*
- `lem-09` *sequens eum sequitur*
    - *sequens* : lemme *sequor*, traits `VerbForm=Part|Voice=Act|Aspect=Imp`
    - *sequitur* : lemme *sequor*, traits `Voice=Pass`
    - *déponent : Voice=Pass aux formes passives, Voice=Act au participe présent ; lemme passif*

### Propositions compléments de nom et d'adjectif

[Propositions compléments de nom et d'adjectif](phaenomena/complementa.md#regle)

#### CN-1

[CN-1](phaenomena/complementa.md#regle) : Une proposition qui complète un nom est `acl` de ce nom, quel que soit son type.

- `rel-05c` *quaestionem habeo utrum ueniat*
    - *ueniat* : tête *quaestionem*, `acl`
    - *interrogative indirecte complément d'un nom : acl*
- `ut-03` *spem habebat ut hostes cederent*
    - *cederent* : tête *spem*, `acl`
    - *proposition en ut complément d'un nom : acl*
- `ut-03b` *timor ne ueniret omnes tenebat*
    - *ueniret* : tête *timor*, `acl`
    - *proposition en ne complément d'un nom : acl*
- `cn-01` *nuntius te quaestorem factum uenit*
    - *te* : tête *factum*, `nsubj`
    - *factum* : tête *nuntius*, `acl`
    - *infinitive complément d'un nom : acl ; l'accusatif reste nsubj*

#### CN-2

[CN-2](phaenomena/complementa.md#regle) : Une proposition qui complète un adjectif dépend de lui :

- `cn-02a` *paratus pugnare est*
    - *pugnare* : tête *paratus*, `xcomp`
    - *infinitif sans sujet propre d'un adjectif : xcomp*
- `cn-02b` *dignus est ut laudetur*
    - *laudetur* : tête *dignus*, `ccomp`
    - *proposition avec subordonnant complément d'un adjectif : ccomp*

#### CN-3

[CN-3](phaenomena/complementa.md#regle) : Une relative sans antécédent qui complète un adjectif (*dignus qui imperet*, *indignos quos habeas*, *idoneus qui*) est `ccomp:relcl` de l'adjectif, selon [REL-2](phaenomena/relativa.md#regle).

- `cn-03` *dignus est qui imperet*
    - *qui* : tête *imperet*, `nsubj`
    - *imperet* : tête *dignus*, `ccomp:relcl`
    - *relative sans antécédent complément d'un adjectif : ccomp:relcl*
- `cn-03b` *idoneus est qui doceat*
    - *doceat* : tête *idoneus*, `ccomp:relcl`
    - *relative sans antécédent complément d'un adjectif : ccomp:relcl*

#### CN-4

[CN-4](phaenomena/complementa.md#regle) : Si le nom ou l'adjectif est le prédicat de *sum* (exprimé ou non) et que la proposition en est le sujet, la proposition est `csubj` du prédicat, et non `acl` ou `ccomp`.

- `aci-01c` *necesse est te abire*
    - *abire* : tête *necesse*, `csubj`
    - *infinitive sujet de necesse est : csubj*
- `cn-04` *tempus est abire*
    - *abire* : tête *tempus*, `csubj`
    - *nom prédicat de sum, proposition sujet : csubj*

#### CN-5

[CN-5](phaenomena/complementa.md#regle) : Une proposition qui complète un adverbe (*apte ad dicendum*, *satis ad uiuendum*) en dépend en `advcl`.

- `cn-05` *satis ad uiuendum habet*
    - *uiuendum* : tête *satis*, `advcl`
    - *proposition qui complète un adverbe : advcl*
- `cn-05b` *apte ad dicendum loquitur*
    - *dicendum* : tête *apte*, `advcl`
    - *proposition qui complète un adverbe : advcl de l'adverbe*

#### CN-6

[CN-6](phaenomena/complementa.md#regle) : *certiorem facere* et *certior fieri* + proposition (*certiorem me fecit te uenisse*, *certior factus est quid ageretur*) : la proposition complète l'adjectif, `ccomp` de *certiorem* (CN-2).

- `cn-06a` *certiorem me fecit te uenisse*
    - *uenisse* : tête *certiorem*, `ccomp`
    - *certiorem facere + infinitive*

### Souhaits, injonctions et voix moyenne

[Souhaits, injonctions et voix moyenne](phaenomena/modus.md#regle)

#### MOD-1

[MOD-1](phaenomena/modus.md#regle) : *utinam* est `ADV` et dépend du prédicat de la proposition de souhait en `advmod`.

- `mod-01a` *utinam ueniat*
    - *utinam* : tête *ueniat*, `advmod`, `ADV`
    - *ueniat* : racine
    - *utinam : ADV advmod du prédicat, la proposition racine*
- `mod-01b` *o si ueniat*
    - *si* : tête *ueniat*, `mark`, `SCONJ`
    - *ueniat* : racine
    - *o si + subjonctif : si mark, la proposition reste racine*

#### MOD-2

[MOD-2](phaenomena/modus.md#regle) : *age*, *agite*, *agedum* devant un impératif ou un subjonctif d'exhortation sont `VERB` (lemme *ago*).

- `voc-06b` *age, dic*
    - *age* : tête *dic*, `discourse`, `VERB`, lemme *ago*
    - *age devant un impératif : VERB discourse du verbe suivant*
- `mod-02` *dic, sodes*
    - *sodes* : tête *dic*, `discourse`, `ADV`, lemme *sodes*
    - *sodes formule de politesse : ADV discourse (MOD-2, VOC-6)*

#### MOD-3

[MOD-3](phaenomena/modus.md#regle) : *fac*, *uide*, *caue*, *uelim*, *nolim*, *malim*, *uellem* + subjonctif sans subordonnant (*fac uenias*, *uelim scribas*, *uide sis*) : la proposition au subjonctif est `ccomp` du verbe de volonté ([NEG-9](phaenomena/negatio.md#regle) pour *caue*).

- `neg-09b` *caue facias*
    - *facias* : tête *caue*, `ccomp`
    - *caue + subjonctif sans subordonnant : ccomp*
- `mod-03a` *fac uenias*
    - *uenias* : tête *fac*, `ccomp`
    - *fac + subjonctif sans subordonnant : ccomp*
- `mod-03b` *uelim scribas*
    - *scribas* : tête *uelim*, `ccomp`

#### MOD-4

[MOD-4](phaenomena/modus.md#regle) : L'infinitif de narration et l'infinitive d'exclamation (*me miserum esse !*) restent racines ([ACI-5](phaenomena/accusativus-cum-infinitivo.md#regle)).

- `sv-03b` *me miserum*
    - *me* : racine
    - *accusatif d'exclamation*
- `aci-05` *hostes instare*
    - *instare* : racine
    - *infinitif de narration : racine, le sujet reste nsubj*

#### MOD-5

[MOD-5](phaenomena/modus.md#regle) : Voix moyenne et intransitivation (*lauor*, *uertor*, *moueor*, *feror* « se précipiter », *exerceor*, *delector*) : le verbe garde `Voice=Pass`, et son sujet est `nsubj:pass`, puisque la forme est passive ([LEM-9](phaenomena/lemmata.md#regle)).

- `cop-03b` *Cicero locutus est*
    - *Cicero* : tête *locutus*, `nsubj`
    - *parfait d'un déponent : aux, et non aux:pass*
- `imp-07a` *se torquet*
    - *se* : tête *torquet*, `obj`
    - *réfléchi objet : PRON obj, Reflex=Yes, lemme sui*
- `mod-05a` *puer lauatur*
    - *puer* : tête *lauatur*, `nsubj:pass`
    - *lauatur* : traits `Voice=Pass`
    - *voix moyenne : Voice=Pass, sujet nsubj:pass*
- `mod-05b` *se mouet*
    - *se* : tête *mouet*, `obj`
    - *verbe actif + se : se obj*

#### MOD-6

[MOD-6](phaenomena/modus.md#regle) : Le subjonctif de souhait, d'exhortation, de délibération ou de possibilité dans une indépendante (*eamus*, *quid faciam ?*, *dicat aliquis*) n'a pas de structure propre.

- `or-06b` *Caesar in Galliam reuerteretur*
    - *reuerteretur* : racine, traits `Mood=Sub`
    - *ordre au subjonctif dans le discours indirect : racine*
- `mod-06` *eamus*
    - *eamus* : racine, traits `Mood=Sub`
    - *subjonctif d'exhortation : racine, Mood=Sub*

#### MOD-7

[MOD-7](phaenomena/modus.md#regle) : Une proposition en *ut* employée comme question indignée (*tu ut umquam te corrigas ?*, *egone ut te interpellem ?*) est la racine de sa phrase.

- `mod-07` *egone ut te interpellem?*
    - *ut* : tête *interpellem*, `mark`, `SCONJ`
    - *interpellem* : racine
    - *question indignée en ut : la proposition est racine, ut mark (Pinkster I, § 6.26)*

#### MOD-8

[MOD-8](phaenomena/modus.md#regle) : Proposition indépendante ouverte par un subordonnant : souhait en *ut* (*ut te di perdant*), comparaison en *quasi* (*quasi tu nescias !*), condition en *si* seule, question directe en *si* (*si licet sabbato curare ?*, latin tardif).

- `mod-08a` *ut te di perdant*
    - *ut* : tête *perdant*, `mark`
    - *perdant* : racine
    - *ut de souhait : mark de la racine*
- `mod-08b` *qui illum di perdant*
    - *qui* : tête *perdant*, `advmod`, `ADV`
    - *qui de souhait : adverbe*
- `mod-08c` *si licet sabbato curare*
    - *si* : tête *licet*, `mark`
    - *licet* : racine
    - *question directe en si, latin tardif (Vulg. Luc. 14.3 ; I, § 6.17)*

#### MOD-9

[MOD-9](phaenomena/modus.md#regle) : Serments et formules au subjonctif.

- `mod-09a` *peream ni piscem eum putaui*
    - *peream* : racine
    - *putaui* : tête *peream*, `advcl`
    - *serment suivi de ni : la formule est la principale*
- `mod-09b` *ita me di ament, gaudeo*
    - *ita* : tête *ament*, `advmod`
    - *ament* : tête *gaudeo*, `parataxis`
    - *formule insérée sans lien : parataxis*

#### MOD-10

[MOD-10](phaenomena/modus.md#regle) : Sujet d'un impératif.

- `mod-10a` *aperite aliquis*
    - *aliquis* : tête *aperite*, `nsubj`
    - *sujet indéfini d'un impératif de deuxième personne*

### Ordre des mots, hyperbate et tmèse

[Ordre des mots, hyperbate et tmèse](phaenomena/ordo.md#regle)

#### ORD-1

[ORD-1](phaenomena/ordo.md#regle) : La place d'un mot ne change jamais sa relation.

- `gen-09` *Caesarem uidi*
    - *Caesarem* : tête *uidi*, `obj`
    - *l'objet mis en tête garde sa relation : la saillance n'est pas encodée*
- `gen-09b` *uidi Caesarem*
    - *Caesarem* : tête *uidi*, `obj`
- `ord-01d` *is olet, cancer*
    - *cancer* : `dislocated`
    - *queue : dislocated, comme le thème qui précède (II, § 22.16)*

#### ORD-2

[ORD-2](phaenomena/ordo.md#regle) : Hyperbate : un mot séparé de sa tête par d'autres mots dépend de sa tête grammaticale, quelle que soit la distance (*magnum* `amod` de *dolorem* dans *magnum nobis attulit dolorem*).

- `ord-02` *magnum nobis attulit dolorem*
    - *magnum* : tête *dolorem*, `amod`
    - *hyperbate : le mot dépend de sa tête grammaticale, arbre non projectif*
- `ord-02b` *summam ille habet gloriam*
    - *summam* : tête *gloriam*, `amod`
    - *hyperbate de l'adjectif : amod de son nom malgré la distance*

#### ORD-3

[ORD-3](phaenomena/ordo.md#regle) : Conjoint disjoint (*Gallos uicit et Belgas*) : le second conjoint dépend du premier en `conj`, et la conjonction du second conjoint en `cc` ([CO-1](phaenomena/coordinatio.md#regle), [CO-2](phaenomena/coordinatio.md#regle)), même si le verbe les sépare.

- `ord-03` *Gallos uicit et Belgas*
    - *et* : tête *Belgas*, `cc`
    - *Belgas* : tête *Gallos*, `conj`
    - *conjoint disjoint : conj du premier conjoint, cc du second*
- `ord-03b` *pater uenit et mater*
    - *et* : tête *mater*, `cc`
    - *mater* : tête *pater*, `conj`
    - *conjoint disjoint sujet après le verbe*

#### ORD-4

[ORD-4](phaenomena/ordo.md#regle) : Tmèse d'un verbe composé (*collo dare bracchia circum*, *inter enim iecta est*, *de me hortatur*) : on segmente selon le texte.

- `ord-04` *inter enim iecta est*
    - *inter* : tête *iecta*, `advmod`, `ADV`, lemme *inter*
    - *iecta* : lemme *jacio*
    - *tmèse : le préverbe isolé ADV advmod, lemmatisé sous sa forme ; le verbe garde le lemme de sa forme*
- `ord-04b` *per mihi gratum est*
    - *per* : tête *gratum*, `advmod`, `ADV`, lemme *per*
    - *per intensif séparé : ADV advmod de l'adjectif*

#### ORD-5

[ORD-5](phaenomena/ordo.md#regle) : *-cumque*, *-libet* et *-uis* séparés de leur pronom ou adverbe (*quae me cumque*, *qua te libet*) sont `PART`, lemmatisés *cumque*, *libet*, *uis*, et dépendent du pronom ou de l'adverbe en `fixed`.

- `ord-05` *quae me cumque uocant*
    - *cumque* : tête *quae*, `fixed`, `PART`, lemme *cumque*
    - *-cumque séparé : PART fixed du pronom, seule exception à la contiguïté*
- `ord-05b` *ubi me cumque uidebis, saluta*
    - *cumque* : tête *ubi*, `fixed`, `PART`, lemme *cumque*
    - *-cumque séparé d'un adverbe : PART fixed de l'adverbe*

#### ORD-6

[ORD-6](phaenomena/ordo.md#regle) : Les enclitiques de deuxième position (*-que*, *-ue*, *-ne*, *enim*, *autem*, *uero*, *quidem*) dépendent selon leur fonction, et non de leur hôte : [CO-2](phaenomena/coordinatio.md#regle), [INT-2](phaenomena/interrogatio.md#regle), [PAR-3](phaenomena/particulae.md#regle), [FOC-4](phaenomena/focus.md#regle).

- `int-02b` *tune uenis?*
    - *ne* : tête *uenis*, `discourse`
    - *-ne sur un mot qui n'est pas le prédicat : il dépend du prédicat*
- `par-03a` *cum autem uenisset, abiit*
    - *autem* : tête *abiit*, `discourse`
    - *connecteur dans une subordonnée initiale : il dépend du prédicat principal*

#### ORD-7

[ORD-7](phaenomena/ordo.md#regle) : Constituant écrit hors de sa proposition, ou à la limite de deux propositions.

- `ord-07a` *unam rem uereor ne non probes*
    - *rem* : tête *probes*, `obj`
    - *constituant écrit avant le subordonnant dont il dépend*
- `ord-07b` *Agamemnon cum filiam deuouisset immolauit*
    - *Agamemnon* : tête *immolauit*, `nsubj`
    - *constituant initial commun aux deux propositions*

### Lemmatisation · Adjectifs et participes

[Lemmatisation · Adjectifs et participes](lemmatisatio/adiectiua.md#regles)

#### LJ-1

[LJ-1](lemmatisatio/adiectiua.md#regles) : Forme de citation

- `sub-03c` *ceteri fugerunt*
    - *ceteri* : lemme *ceterus*
    - *ceteri : lemme ceterus*
- `det-01g` *plerique fugerunt*
    - *plerique* : lemme *plerusque*
    - *plerique : DET (DET-1), lemme plerusque (LJ-1, SUB-3)*

#### LJ-2

[LJ-2](lemmatisatio/adiectiua.md#regles) : Adjectifs pluriels

- `num-06a` *singulos agros dedit*
    - *singulos* : lemme *singuli*
    - *distributif : ADJ NumType=Dist, amod*
- `lj-02b` *singulos denarios dedit paucis*
    - *singulos* : lemme *singuli*
    - *paucis* : lemme *paucus*
    - *distributif publié au pluriel ; paucus au singulier, quantifiant DET (DET-1, LX-7)*

#### LJ-3

[LJ-3](lemmatisatio/adiectiua.md#regles) : Degrés

- `ptc-03b` *occisus dictator pulcherrimum uidebatur facinus*
    - *pulcherrimum* : lemme *pulcher*
    - *participe dominant en fonction de sujet : csubj*
- `cmp-02a` *hic est melior quam ille*
    - *melior* : lemme *bonus*
    - *second terme nominal sans verbe : obl:cmp, quam case du terme*
- `cmp-03a` *maior est quam putabam*
    - *maior* : lemme *magnus*
    - *second terme avec verbe : advcl:cmp*
- `nom-01b` *uir magni ingenii et summa uirtute*
    - *summa* : lemme *superus*
    - *génitif de qualité et ablatif de qualité : nmod*
- `lj-03p` *proximam uillam emit*
    - *proximam* : lemme *propior*
    - *comparatif sans positif : il est le lemme, et son superlatif le suit*

#### LJ-4

[LJ-4](lemmatisatio/adiectiua.md#regles) : Adjectifs dérivés

- `lj-04` *aureus anulus*
    - *aureus* : lemme *aureus*
    - *adjectif dérivé : son propre lemme ; féminin substantivé ⇒ masculin*
- `lj-04b` *humana curat*
    - *humana* : lemme *humanus*

#### LJ-5

[LJ-5](lemmatisatio/adiectiua.md#regles) : Participes lexicalisés

- `ptc-05` *uir doctus*
    - *doctus* : `ADJ`, lemme *doctus*
    - *participe lexicalisé à article d'adjectif, employé dans ce sens : ADJ sous son propre lemme*
- `lj-05b` *homo doctissimus*
    - *doctissimus* : `ADJ`, lemme *doctus*
    - *participe au superlatif : ADJ sous son propre lemme*

#### LJ-6

[LJ-6](lemmatisatio/adiectiua.md#regles) : Adjectifs substantivés

- `lj-06` *maiores dixerunt*
    - *maiores* : `NOUN`, lemme *majores*
    - *maiores « ancêtres » : NOUN majores*
- `lj-06b` *maiores sunt*
    - *maiores* : `ADJ`, lemme *magnus*
    - *maiores « plus grands » : magnus*

#### LJ-7

[LJ-7](lemmatisatio/adiectiua.md#regles) : Adjectifs de nom propre

- `ld-06` *populus Romanus uincit*
    - *Romanus* : `ADJ`, lemme *Romanus*
    - *adjectif tiré d'un nom propre : son lemme, distinct du nom de lieu*
- `lj-07` *Graeci uenerunt Tulliana*
    - *Graeci* : lemme *Graecus*
    - *Tulliana* : lemme *Tullianus*
    - *adjectif de nom propre employé comme nom : majuscule, son lemme*

#### LJ-8

[LJ-8](lemmatisatio/adiectiua.md#regles) : Adjectifs pronominaux

- `lj-08` *totius urbis*
    - *totius* : lemme *totus*
    - *adjectifs pronominaux : masculin singulier*
- `lj-08b` *nullius rei*
    - *nullius* : lemme *nullus*

### Lemmatisation · Adverbes

[Lemmatisation · Adverbes](lemmatisatio/aduerbia.md#regles)

#### LA-1

[LA-1](lemmatisatio/aduerbia.md#regles) : Forme de citation

- `lt-03c` *cotidie legit*
    - *cotidie* : lemme *cottidie*
    - *cotidie : lemme cottidie*
- `la-01b` *cotidie uenit*
    - *cotidie* : lemme *cottidie*
    - *adverbe : forme du positif dans la graphie du Vocabularium*
- `la-01c` *setius fit*
    - *setius* : lemme *secus*

#### LA-2

[LA-2](lemmatisatio/aduerbia.md#regles) : Adverbes dérivés

- `ld-03` *certe punit seuerissime*
    - *certe* : lemme *certe*
    - *adverbe dérivé et ses degrés : lemme de l'adverbe au positif*
- `la-02c` *ualde fortiter pugnat*
    - *ualde* : lemme *valde*
    - *fortiter* : lemme *fortiter*
    - *adverbes dérivés : leur propre lemme*

#### LA-3

[LA-3](lemmatisatio/aduerbia.md#regles) : Cas figés pris comme adverbes

- `fix-03c` *una cum amicis uenit*
    - *una* : lemme *una*
    - *una cum : una ADV advmod du nom régi par cum*
- `foc-01b` *tantum tres uenerunt*
    - *tantum* : lemme *tantum*
    - *particule exclusive tantum : advmod:emph (FOC-1)*
- `la-03n` *noctu uenit*
    - *noctu* : `ADV`, lemme *noctu*, MISC `Lemme=L046897`
    - *noctu adverbe, nocte nom*
- `la-03o` *nocte uenit*
    - *nocte* : `NOUN`, lemme *nox*

#### LA-4

[LA-4](lemmatisatio/aduerbia.md#regles) : Degrés des adverbes

- `co-08b` *magis magisque crescit*
    - *magis* : lemme *magis*
    - *répétition avec coordonnant : coordination ordinaire*
- `cmp-02b` *libentius Romae quam in agris uiuit*
    - *libentius* : lemme *libenter*
    - *second terme prépositionnel sans verbe : obl:cmp, pas d'orphan*
- `cmp-03b` *plus Caesar Gallis quam Pompeius Hispanis credebat*
    - *plus* : lemme *multum*
    - *second terme sans verbe à deux constituants : advcl:cmp, premier reste promu, l'autre orphan*
- `cmp-05a` *Marcus magis idoneus est quam Gaius*
    - *magis* : lemme *magis*
    - *avec magis : le terme se rattache au mot que magis modifie*
- `foc-04e` *maxime utilis est*
    - *maxime* : lemme *magis*
    - *maxime adverbe de degré : advmod*
- `cmp-04b` *luce clarius lucet*
    - *clarius* : lemme *clare*
    - *ablatif de comparaison d'un adverbe comparatif*
- `foc-06a` *hac causa potissimum uenit*
    - *potissimum* : lemme *potius*
    - *potissimum porte sur le constituant qui précède*

#### LA-5

[LA-5](lemmatisatio/aduerbia.md#regles) : Adverbe ou préposition

- `pre-04a` *ante lucem surrexit*
    - *ante* : lemme *ante*
    - *ante qui régit un cas : ADP case*
- `pre-04b` *post uenit*
    - *post* : lemme *post*
    - *post sans régime au sens de temps : ADV advmod:tmod, même lemme*
- `pre-04f` *clam patrem abiit*
    - *clam* : lemme *clam*
    - *clam « à l'insu de » qui régit l'accusatif : ADP case, même lemme que l'adverbe*

#### LA-6

[LA-6](lemmatisatio/aduerbia.md#regles) : Adverbes interrogatifs et relatifs

- `int-01d` *quare fugis?*
    - *quare* : lemme *quare*
    - *quare : adverbe simple, non découpé*
- `la-06b` *quare uenis?*
    - *quare* : lemme *quare*
    - *interrogatifs : quare un mot, lemme quare ; quomodo*
- `la-06c` *quomodo uales?*
    - *quomodo* : lemme *quomodo*

#### LA-7

[LA-7](lemmatisatio/aduerbia.md#regles) : Adverbes de négation et d'affirmation

- `la-07` *haud scio immo quidem uidi*
    - *haud* : lemme *haud*
    - *immo* : `ADV`, lemme *immo*
    - *quidem* : `PART`, lemme *quidem*
    - *adverbes de négation et d'affirmation*
- `la-07b` *minime placet nequaquam uenit*
    - *minime* : lemme *parum*
    - *nequaquam* : lemme *nequaquam*
    - *minime ⇒ parum ; nequaquam*

### Lemmatisation · Hors lexique : mots étrangers, abréviations, latin tardif

[Lemmatisation · Hors lexique : mots étrangers, abréviations, latin tardif](lemmatisatio/extra.md#regles)

#### LE-1

[LE-1](lemmatisatio/extra.md#regles) : Écriture grecque

- `le-01` *dicitur λόγος*
    - *λόγος* : `X`, lemme *λόγος*, traits `Foreign=Yes`
    - *mot en alphabet grec : forme pour lemme, X, Foreign=Yes*
- `le-01b` *theos dicitur*
    - *theos* : `X`, lemme *theos*, traits `Foreign=Yes`
    - *mot grec translittéré absent du Vocabularium : forme du texte, X, Foreign=Yes*

#### LE-2

[LE-2](lemmatisatio/extra.md#regles) : Autres langues

- `le-02` *ly homo currit*
    - *ly* : `DET`, lemme *ly*, traits `Foreign=Yes`
    - *ly scolastique : DET, lemme ly, Foreign=Yes*
- `le-02b` *alleluia cantant*
    - *alleluia* : `INTJ`, lemme *alleluja*
    - *mot hébreu présent dans le Vocabularium : mot latin, lemme alleluja*

#### LE-3

[LE-3](lemmatisatio/extra.md#regles) : Abréviations

- `np-05` *M. Tullius dixit*
    - *M.* : lemme *Marcus*, traits `Abbr=Yes`
    - *abréviation : forme écrite, lemme et traits du mot complet, Abbr=Yes*
- `le-03b` *C. Iulius dixit*
    - *C.* : lemme *Gaius*, traits `Abbr=Yes`
    - *prénom abrégé : lemme du prénom, Abbr=Yes*

#### LE-4

[LE-4](lemmatisatio/extra.md#regles) : Abréviations des manuscrits

- `le-04` *dni gratia*
    - *dni* : lemme *dominus*, traits `Abbr=Yes`
    - *abréviation des manuscrits : lemme du mot complet, Abbr=Yes*
- `le-04b` *scs Petrus uenit*
    - *scs* : lemme *sanctus*, traits `Abbr=Yes`
    - *abréviation de manuscrit : scs ⇒ sanctus*

#### LE-5

[LE-5](lemmatisatio/extra.md#regles) : Latin tardif et médiéval : formes nouvelles de mots classiques

- `lg-07` *da michi panem*
    - *michi* : lemme *ego*
    - *graphie médiévale ch / h*
- `le-05` *ipsus uenit nichil dixit*
    - *ipsus* : lemme *ipse*
    - *nichil* : lemme *nihil*
    - *forme tardive d'un mot classique : lemme classique*
- `le-05b` *suprascriptus locus uenditur*
    - *suprascriptus* : `VERB`, lemme *suprascribo*
    - *suprascriptus : le Vocabularium n'a que le verbe suprascribo (test 1)*

#### LE-6

[LE-6](lemmatisatio/extra.md#regles) : Mots nouveaux

- `lx-08` *quidditas quaeritur*
    - *quidditas* : lemme *quidditas*, MISC `DuCange=QUIDDITAS`
    - *mot scolastique hors Vocabularium mais attesté par le Du Cange : forme de citation reconstruite, DuCange=, pas de Doute (LE-6, LE-7)*
- `lx-08b` *scabini iudicant*
    - *scabini* : lemme *scabinus*, MISC `Doute=lemme_hors_vocabularium`
    - *nom au pluriel ramené au nominatif singulier reconstruit*

#### LE-7

[LE-7](lemmatisatio/extra.md#regles) : Du Cange

- `lx-08` *quidditas quaeritur*
    - *quidditas* : lemme *quidditas*, MISC `DuCange=QUIDDITAS`
    - *mot scolastique hors Vocabularium mais attesté par le Du Cange : forme de citation reconstruite, DuCange=, pas de Doute (LE-6, LE-7)*
- `le-07a` *petiam dedit*
    - *petiam* : lemme *petia*, MISC `DuCange=PETIA`
    - *nom hors Vocabularium attesté par le Du Cange : lemme reconstruit, DuCange=, pas de Doute*
- `le-07b` *causat*
    - *causat* : lemme *causo*, MISC `DuCange=CAUSARE`
    - *verbe : le Du Cange donne l'infinitif (CAUSARE), le lemme reste la première personne causo*
- `le-07c` *scabinus iudicat*
    - *scabinus* : lemme *scabinus*, MISC `Doute=lemme_hors_vocabularium`
    - *mot absent des deux lexiques : Doute=lemme_hors_vocabularium, pas de DuCange*

#### LE-8

[LE-8](lemmatisatio/extra.md#regles) : Mot illisible ou lacune

- `ex-08` *Caesar [...]us [--] uenit*
    - *[...]us* : `X`, lemme *_*, MISC `Doute=lacune`
    - *mot mutilé : X en dep du prédicat ; signe de lacune PUNCT punct*
- `le-08b` *Romam [...]it uenit*
    - *[...]it* : `X`, lemme *_*, MISC `Doute=lacune`
    - *mot illisible : lemme _, X, Doute=lacune, dep du prédicat*

### Lemmatisation · Graphie

[Lemmatisation · Graphie](lemmatisatio/graphia.md#regles)

#### LG-1

[LG-1](lemmatisatio/graphia.md#regles) : Ordre

- `lg-01` *expectat*
    - *expectat* : lemme *exspecto*
    - *graphie hors Vocabularium ramenée à la vedette par une équivalence (exs- / ex-)*
- `lg-01b` *adtulit munera*
    - *adtulit* : lemme *affero*
    - *graphie hors vedette : équivalence de préfixe ad- / af-*

#### LG-2

[LG-2](lemmatisatio/graphia.md#regles) : u/v, i/j

- `aci-02c` *uolo abire*
    - *uolo* : lemme *volo*
    - *uolo sans accusatif : xcomp*
- `aci-03a` *iubet eos castra munire*
    - *iubet* : lemme *jubeo*
    - *iubeo + accusatif + infinitif actif : obj + xcomp*
- `obq-01c` *iniuriarum obliuiscitur*
    - *iniuriarum* : lemme *injuria*
    - *génitif exigé : obl:arg*
- `np-01` *Gaius Iulius Caesar uenit*
    - *Iulius* : lemme *Julius*
    - *nom propre composé : premier mot tête, les suivants flat:name, tous PROPN*
- `lem-01` *iuuenis uenit Pompeium*
    - *iuuenis* : lemme *juvenis*
    - *lemme : vedette sans quantités, v et j consonantiques, minuscule sauf nom propre*
- `lx-08b` *scabini iudicant*
    - *iudicant* : lemme *judico*
    - *nom au pluriel ramené au nominatif singulier reconstruit*
- `lx-03b` *iustus est*
    - *iustus* : lemme *justus*
    - *i consonne initial devant voyelle ⇒ j*

#### LG-3

[LG-3](lemmatisatio/graphia.md#regles) : Préfixes

- `ex-05` *Caesar (nec quisquam alius affuit) uicit*
    - *affuit* : lemme *adsum*
    - *parenthèse : parataxis du prédicat hôte ; parenthèses appariées sur la tête de la parenthèse*
- `ord-02` *magnum nobis attulit dolorem*
    - *attulit* : lemme *affero*
    - *hyperbate : le mot dépend de sa tête grammaticale, arbre non projectif*
- `lv-10` *adficit*
    - *adficit* : lemme *afficio*
    - *verbe composé : son propre lemme, préfixe dans la graphie de la vedette*
- `lv-10b` *conlocat*
    - *conlocat* : lemme *colloco*
- `lg-01b` *adtulit munera*
    - *adtulit* : lemme *affero*
    - *graphie hors vedette : équivalence de préfixe ad- / af-*

#### LG-4

[LG-4](lemmatisatio/graphia.md#regles) : *exs-* / *ex-*

- `lg-01` *expectat*
    - *expectat* : lemme *exspecto*
    - *graphie hors Vocabularium ramenée à la vedette par une équivalence (exs- / ex-)*
- `lg-04b` *exul errat*
    - *exul* : lemme *exsul*

#### LG-5

[LG-5](lemmatisatio/graphia.md#regles) : Voyelles

- `lg-05` *celum intelligo*
    - *celum* : lemme *caelum*
    - *intelligo* : lemme *intellego*
    - *e pour ae, i pour e : vedette du Vocabularium*
- `lg-05b` *pena manet*
    - *pena* : lemme *poena*
    - *oe / e*

#### LG-6

[LG-6](lemmatisatio/graphia.md#regles) : Consonnes

- `lg-06` *litera legit nuncius*
    - *litera* : lemme *littera*
    - *nuncius* : lemme *nuntius*
    - *consonne simple / double ; ci / ti*
- `ln-04i` *decies clamauit*
    - *decies* : lemme *deciens*
    - *adverbe multiplicatif : toujours -iens*
- `la-01b` *cotidie uenit*
    - *cotidie* : lemme *cottidie*
    - *adverbe : forme du positif dans la graphie du Vocabularium*
- `lg-06c` *gracia manet*
    - *gracia* : lemme *gratia*
    - *ci / ti devant voyelle*

#### LG-7

[LG-7](lemmatisatio/graphia.md#regles) : Graphies médiévales systématiques

- `lg-05` *celum intelligo*
    - *celum* : lemme *caelum*
    - *e pour ae, i pour e : vedette du Vocabularium*
- `lg-07` *da michi panem*
    - *michi* : lemme *ego*
    - *graphie médiévale ch / h*
- `le-05` *ipsus uenit nichil dixit*
    - *nichil* : lemme *nihil*
    - *forme tardive d'un mot classique : lemme classique*

#### LG-8

[LG-8](lemmatisatio/graphia.md#regles) : Casse et diacritiques

- `lg-08` *Puer uenít*
    - *Puer* : lemme *puer*
    - *uenít* : lemme *venio*
    - *majuscule d'initiale de phrase et diacritiques ignorés*
- `lg-08b` *Rōmam uēnit*
    - *Rōmam* : lemme *Roma*
    - *uēnit* : lemme *venio*
    - *quantités de l'édition ignorées*

#### LG-9

[LG-9](lemmatisatio/graphia.md#regles) : Fautes du texte

- `lg-09` *Caesar uenti*
    - *uenti* : lemme *venio*, traits `Typo=Yes`, MISC `CorrectForm=uenit`
    - *faute évidente de l'édition : lemme du mot juste, Typo=Yes, CorrectForm=*
- `lg-09b` *amicuss uenit*
    - *amicuss* : lemme *amicus*, traits `Typo=Yes`, MISC `CorrectForm=amicus`
    - *faute évidente : lemme du mot juste, Typo=Yes, CorrectForm=*

#### LG-10

[LG-10](lemmatisatio/graphia.md#regles) : Graphies qui sont des mots distincts

- `lg-10` *conditio urbis antiqua est*
    - *conditio* : lemme *conditio*
    - *deux graphies que le Vocabularium distingue restent deux lemmes*
- `lg-10b` *condicio dura est*
    - *condicio* : lemme *condicio*
- `lg-10c` *ora patet*
    - *ora* : lemme *ora*
    - *ora « rivage » ≠ hora*

### Lemmatisation · Homonymes

[Lemmatisation · Homonymes](lemmatisatio/homonyma.md#regles)

#### LH-1

[LH-1](lemmatisatio/homonyma.md#regles) : Même lemme, identifiant distinct

- `lg-10c` *ora patet*
    - *ora* : lemme *ora*
    - *ora « rivage » ≠ hora*
- `lh-01` *cum amico uenit*
    - *cum* : lemme *cum*
    - *homonymes : LEMMA sans numéro, cum préposition et cum conjonction ont le même lemme*
- `lh-01b` *cum uenisset, discessit*
    - *cum* : lemme *cum*

#### LH-2

[LH-2](lemmatisatio/homonyma.md#regles) : Catégorie

- `lh-02` *labitur*
    - *labitur* : `VERB`, lemme *labor*
    - *labor verbe / labor nom : la catégorie départage*
- `lh-02b` *labor uincit*
    - *labor* : `NOUN`, lemme *labor*

#### LH-3

[LH-3](lemmatisatio/homonyma.md#regles) : Flexion

- `lh-03` *ossa iacent*
    - *ossa* : lemme *os*
    - *la flexion départage : ossa ⇒ os, ossis ; ore ⇒ os, oris*
- `lh-03b` *ore loquitur*
    - *ore* : lemme *os*

#### LH-4

[LH-4](lemmatisatio/homonyma.md#regles) : Sens

- `lh-04` *puer malum edit*
    - *malum* : `NOUN`, lemme *malum*
    - *le sens départage malum « pomme » et malum « mal » ; même LEMMA*
- `lh-04b` *malum fugit*
    - *malum* : `NOUN`, lemme *malum*
    - *malum « mal » : même LEMMA que « pomme », le sens choisit l'entrée*

#### LH-5

[LH-5](lemmatisatio/homonyma.md#regles) : Gloses

- `lh-05a` *ora maritima nauigat*
    - *ora* : lemme *ora*, MISC `Lemme=L049274`
    - *ora « côte » : glose de ora 1*
- `lh-05b` *oram soluit*
    - *oram* : lemme *ora*, MISC `Lemme=L049275`
    - *oram soluere « larguer l'amarre » : glose de ora 2*

#### LH-6

[LH-6](lemmatisatio/homonyma.md#regles) : Indécidable

- `lh-06` *legat*
    - *legat* : lemme *lego*, MISC `Doute=homonyme`
    - *fragment indécidable : homonyme de plus bas numéro, Doute=homonyme*
- `amb-05` *populum*
    - *populum* : lemme *populus*, MISC `Lemme=L055271|Doute=homonyme`
    - *fragment : sens indécidable, pas d'alternative ; plus bas numéro et Doute=homonyme*

### Lemmatisation · Prépositions, conjonctions, particules, interjections

[Lemmatisation · Prépositions, conjonctions, particules, interjections](lemmatisatio/inuariabilia.md#regles)

#### LI-1

[LI-1](lemmatisatio/inuariabilia.md#regles) : Forme de citation

- `li-01` *apud Caesarem cenat*
    - *apud* : lemme *apud*
    - *mot invariable : sa forme pour lemme*
- `li-01b` *erga patrem pius*
    - *erga* : lemme *erga*
    - *préposition invariable : sa forme*

#### LI-2

[LI-2](lemmatisatio/inuariabilia.md#regles) : Doublets

- `li-02` *abs te uenit ac abiit*
    - *abs* : lemme *ab*
    - *ac* : lemme *atque*
    - *doublets : un seul lemme*
- `li-02b` *nil dixit nec uenit*
    - *nil* : lemme *nihil*
    - *nec* : lemme *neque*
- `li-02c` *uti ante dixi*
    - *uti* : lemme *ut*

#### LI-3

[LI-3](lemmatisatio/inuariabilia.md#regles) : Homonymes invariables

- `lh-01` *cum amico uenit*
    - *cum* : `ADP`, lemme *cum*
    - *homonymes : LEMMA sans numéro, cum préposition et cum conjonction ont le même lemme*
- `lh-01b` *cum uenisset, discessit*
    - *cum* : `SCONJ`, lemme *cum*
- `li-03` *nae stultus es*
    - *nae* : lemme *ne*
    - *nae « certes » ⇒ ne ; PART comme equidem (I, § 6.2)*

#### LI-4

[LI-4](lemmatisatio/inuariabilia.md#regles) : Coordonnants et connecteurs composés

- `par-02c` *itaque abiit*
    - *itaque* : lemme *itaque*
    - *itaque : PART discourse, un seul mot, lemme itaque*
- `foc-02` *ego quoque uenio*
    - *quoque* : lemme *quoque*
    - *quoque PART, suit sa portée*

#### LI-5

[LI-5](lemmatisatio/inuariabilia.md#regles) : Prépositions

- `li-01` *apud Caesarem cenat*
    - *apud* : lemme *apud*
    - *mot invariable : sa forme pour lemme*
- `li-05` *aduersum hostes pugnat*
    - *aduersum* : lemme *adversus*
    - *adversum ⇒ adversus*

#### LI-6

[LI-6](lemmatisatio/inuariabilia.md#regles) : Interjections

- `voc-01c` *o Romani*
    - *o* : `INTJ`, lemme *o*
    - *apostrophe seule : racine ; o INTJ discourse de l'apostrophe, jamais PART (VOC-3, LI-6)*
- `voc-03` *heu quid agam?*
    - *heu* : lemme *heu*
    - *interjection : INTJ discourse du prédicat (VOC-3)*
- `voc-05` *uae uictis*
    - *uae* : lemme *vae*
    - *uae + datif : l'interjection racine, le datif obl*
- `le-02b` *alleluia cantant*
    - *alleluia* : lemme *alleluja*
    - *mot hébreu présent dans le Vocabularium : mot latin, lemme alleluja*

### Lemmatisation · Nombres

[Lemmatisation · Nombres](lemmatisatio/numeralia.md#regles)

#### LN-1

[LN-1](lemmatisatio/numeralia.md#regles) : Cardinaux

- `num-01a` *tres milites uenerunt*
    - *tres* : lemme *tres*
    - *cardinal avec un nom : NUM nummod*
- `num-02a` *duo milia passuum abest*
    - *milia* : lemme *mille*
    - *milia : NUM tête, le multiplicateur nummod, la chose comptée nmod*

#### LN-2

[LN-2](lemmatisatio/numeralia.md#regles) : Ordinaux

- `num-04a` *primus dies uenit*
    - *primus* : lemme *primus*
    - *ordinal : ADJ NumType=Ord, amod*
- `ln-02b` *secundo die uenit*
    - *secundo* : lemme *secundus*
    - *ordinal : son propre lemme au masculin*

#### LN-3

[LN-3](lemmatisatio/numeralia.md#regles) : Distributifs

- `num-06a` *singulos agros dedit*
    - *singulos* : lemme *singuli*
    - *distributif : ADJ NumType=Dist, amod*
- `lj-02b` *singulos denarios dedit paucis*
    - *singulos* : lemme *singuli*
    - *distributif publié au pluriel ; paucus au singulier, quantifiant DET (DET-1, LX-7)*

#### LN-4

[LN-4](lemmatisatio/numeralia.md#regles) : Adverbes multiplicatifs

- `num-06b` *bis uenit*
    - *bis* : lemme *bis*
    - *adverbe multiplicatif : ADV NumType=Mult, advmod*
- `ln-04i` *decies clamauit*
    - *decies* : lemme *deciens*, traits `NumType=Mult`, MISC `Lemme=L020194`
    - *adverbe multiplicatif : toujours -iens*
- `ln-04b` *ter uenit*
    - *ter* : `ADV`, lemme *ter*, traits `NumType=Mult`
    - *adverbe multiplicatif : lemme = forme, ADV, NumType=Mult*

#### LN-5

[LN-5](lemmatisatio/numeralia.md#regles) : Chiffres

- `num-05a` *legio X uenit*
    - *X* : lemme *X*, traits `NumForm=Roman|NumType=Ord`, MISC `NumValue=10`
    - *chiffre romain ordinal : ADJ amod, NumType=Ord, NumForm=Roman, valeur en MISC*
- `ln-05b` *XII milites uenerunt*
    - *XII* : `NUM`, lemme *XII*, traits `NumForm=Roman`, MISC `NumValue=12`
    - *chiffres romains : forme pour lemme, NumForm=Roman, NumValue=*

#### LN-6

[LN-6](lemmatisatio/numeralia.md#regles) : Composés

- `num-03a` *uiginti tres naues uenerunt*
    - *uiginti* : lemme *viginti*
    - *nombre composé sans conjonction : premier mot tête, les suivants flat*
- `ln-06b` *duodeuiginti naues uidit*
    - *duodeuiginti* : lemme *duodeviginti*
    - *nombre composé en un mot : vedette du Vocabularium*
- `ln-06c` *uiginti quinque anni transierunt*
    - *uiginti* : lemme *viginti*
    - *quinque* : lemme *quinque*
    - *nombre composé en deux mots : chaque mot son lemme*

#### LN-7

[LN-7](lemmatisatio/numeralia.md#regles) : Fractions et nombres nominaux

- `ln-07` *dimidium dedit trientem*
    - *dimidium* : `NOUN`, lemme *dimidium*
    - *trientem* : `NOUN`, lemme *triens*
    - *fractions : noms, lemme du Vocabularium*
- `ln-07b` *quadrantem soluit*
    - *quadrantem* : `NOUN`, lemme *quadrans*
    - *fraction : nom, lemme du Vocabularium*

### Lemmatisation · Principes et procédure

[Lemmatisation · Principes et procédure](lemmatisatio/principia.md#regles)

#### LX-1

[LX-1](lemmatisatio/principia.md#regles) : Référence

- `lx-01a` *intelligit*
    - *intelligit* : lemme *intellego*, MISC `Lemme=L036992`
    - *le lemme est la colonne lemme du Vocabularium, Lemme= son identifiant*
- `lx-01b` *negligit rem*
    - *negligit* : lemme *neglego*, MISC `Lemme=L046308`
    - *référence : lemme et identifiant du Vocabularium, quelle que soit la graphie du texte*

#### LX-2

[LX-2](lemmatisatio/principia.md#regles) : Priorité

- `lx-02a` *maxime gaudeo*
    - *maxime* : lemme *magis*, MISC `Lemme=L041894`
    - *une liste fermée l'emporte sur le Vocabularium : maxime a une entrée (degré de magnus), mais le lemme est magis*
- `lx-02b` *minime placet*
    - *minime* : lemme *parum*, MISC `Lemme=L050996`
    - *liste fermée avant le Vocabularium : minime ⇒ parum*

#### LX-3

[LX-3](lemmatisatio/principia.md#regles) : Graphie du lemme

- `lem-01` *iuuenis uenit Pompeium*
    - *iuuenis* : lemme *juvenis*
    - *Pompeium* : lemme *Pompejus*
    - *lemme : vedette sans quantités, v et j consonantiques, minuscule sauf nom propre*
- `lem-01c` *iam uenit*
    - *iam* : lemme *jam*
    - *adverbe : vedette avec j consonantique*
- `lx-03b` *iustus est*
    - *iustus* : lemme *justus*
    - *i consonne initial devant voyelle ⇒ j*

#### LX-4

[LX-4](lemmatisatio/principia.md#regles) : Recherche

- `lx-04a` *coepit loqui*
    - *coepit* : lemme *coepio*, MISC `Lemme=L014973`
    - *renvoi de type forme : coepi ⇒ coepio*
- `lx-04b` *quotidie orat*
    - *quotidie* : lemme *cottidie*, MISC `Lemme=L018478`
    - *renvoi de type graphie : cotidie ⇒ cottidie*

#### LX-5

[LX-5](lemmatisatio/principia.md#regles) : Choix entre candidats

- `lx-05a` *hic manet*
    - *hic* : `ADV`, lemme *hic*, MISC `Lemme=L032209`
    - *hic ADV : l'entrée dont la nature convient à la catégorie (hīc 2 adverbe)*
- `lx-05b` *hic uir manet*
    - *hic* : `DET`, lemme *hic*, MISC `Lemme=L032208`
    - *hic DET : hīc 1*

#### LX-6

[LX-6](lemmatisatio/principia.md#regles) : Un mot, une entrée

- `lx-06` *tulit*
    - *tulit* : lemme *fero*
    - *un paradigme, un lemme : formes supplétives, archaïques, syncopées*
- `lx-06c` *amasti*
    - *amasti* : lemme *amo*
- `lx-06b` *utinam saluos siet*
    - *siet* : lemme *sum*
    - *forme archaïque de sum*

#### LX-7

[LX-7](lemmatisatio/principia.md#regles) : Lemme et catégorie

- `or-01c` *ueni, ait*
    - *ait* : `VERB`, lemme *aio*
    - *verbe de parole après le discours*
- `lx-07b` *nemo uenit*
    - *nemo* : `PRON`, lemme *nemo*
    - *nemo : lemme du Vocabularium (noté nom), UPOS PRON imposée par la fiche*
- `lx-07c` *aiunt*
    - *aiunt* : `VERB`, lemme *aio*
    - *aio : noté participe-adjectif, VERB*

#### LX-8

[LX-8](lemmatisatio/principia.md#regles) : Mots hors lexique

- `lx-08b` *scabini iudicant*
    - *scabini* : lemme *scabinus*, MISC `Doute=lemme_hors_vocabularium`
    - *nom au pluriel ramené au nominatif singulier reconstruit*
- `le-07c` *scabinus iudicat*
    - *scabinus* : lemme *scabinus*, MISC `Doute=lemme_hors_vocabularium`
    - *mot absent des deux lexiques : Doute=lemme_hors_vocabularium, pas de DuCange*

#### LX-9

[LX-9](lemmatisatio/principia.md#regles) : Unicité

- `lx-09a` *intellegit rem*
    - *intellegit* : lemme *intellego*, MISC `Lemme=L036992`
    - *unicité : même mot, même emploi, même lemme et même Lemme=, quelle que soit la graphie*
- `lx-09b` *intelligit causam*
    - *intelligit* : lemme *intellego*, MISC `Lemme=L036992`

### Lemmatisation · Pronoms et déterminants

[Lemmatisation · Pronoms et déterminants](lemmatisatio/pronomina.md#regles)

#### LP-1

[LP-1](lemmatisatio/pronomina.md#regles) : Forme de citation

- `lp-01` *neminem uidi*
    - *neminem* : lemme *nemo*
    - *pronom fléchi : masculin nominatif singulier*
- `lp-01c` *quorum pater uenit*
    - *quorum* : lemme *qui*
    - *relatif au génitif pluriel : qui*

#### LP-2

[LP-2](lemmatisatio/pronomina.md#regles) : Pronoms personnels et réfléchi

- `imp-07c` *sibi placet*
    - *sibi* : lemme *sui*
    - *sibi datif exigé : obl:arg*
- `fix-03d` *sicut et nos ita faciunt*
    - *nos* : lemme *nos*
    - *sicut et : et « aussi » ADV advmod:emph du mot qui suit*

#### LP-3

[LP-3](lemmatisatio/pronomina.md#regles) : Possessifs

- `pos-04` *suos laudat*
    - *suos* : lemme *suus*
    - *possessif employé seul : garde suus et DET, relation de sa fonction*
- `lp-03b` *memor nostri est*
    - *nostri* : `PRON`, lemme *nos*
    - *nostri génitif du pronom « de nous » : nos*
- `lp-03c` *nostri uenerunt*
    - *nostri* : `DET`, lemme *noster*
    - *nostri nominatif pluriel de l'adjectif : noster*

#### LP-4

[LP-4](lemmatisatio/pronomina.md#regles) : Démonstratifs, anaphoriques, identité

- `le-05` *ipsus uenit nichil dixit*
    - *ipsus* : lemme *ipse*
    - *forme tardive d'un mot classique : lemme classique*
- `lp-04` *huiusce rei*
    - *huiusce* : lemme *hic*
    - *particule -ce : lemme du démonstratif ; tot indéclinable*
- `lp-04b` *tot homines*
    - *tot* : lemme *tot*
- `lp-04c` *istuc uerbum audio*
    - *istuc* : lemme *iste*
    - *istuc : forme d'iste, non un autre lemme (I, § 3.4)*

#### LP-5

[LP-5](lemmatisatio/pronomina.md#regles) : Interrogatif, indéfinis en *qu-*, relatif : un mot, un lemme

- `det-01h` *cuique homini aliqua uirtus est*
    - *aliqua* : lemme *aliquis*
    - *quisque et aliquis épithètes : DET ; aliqua sous le lemme aliquis ; datif de possession prédicat*
- `det-02c` *aliquis uenit*
    - *aliquis* : `PRON`, lemme *aliquis*
    - *aliquis employé seul : PRON*
- `det-03b` *quis homo uenit?*
    - *quis* : lemme *quis*
    - *quis accordé à un nom : même analyse que qui uir (DET, lemme quis)*
- `det-03c` *qui uir uenit?*
    - *qui* : lemme *quis*
    - *qui interrogatif accordé à un nom : DET, lemme quis*
- `det-03d` *qui uocat?*
    - *qui* : lemme *quis*
    - *qui interrogatif employé seul (Ergasilum qui uocat?, Pl. Capt. 833) : PRON, lemme quis*
- `det-03k` *quoquo modo fecit*
    - *quoquo* : lemme *quisquis*
    - *quisquis épithète : DET (II, § 18.33)*
- `lp-06e` *quoi dedisti*
    - *quoi* : `PRON`, lemme *quis*
    - *quoi interrogatif (= cui) : lemme quis*

#### LP-6

[LP-6](lemmatisatio/pronomina.md#regles) : Formes archaïques et tardives

- `det-02` *ego nemini quicquam credo*
    - *quicquam* : lemme *quisquam*
    - *pronoms : PRON*
- `lp-06b` *quicquid dicit nec quicquam facit*
    - *quicquid* : lemme *quisquis*
    - *quicquam* : lemme *quisquam*
    - *quicquid ⇒ quisquis ; quicquam ⇒ quisquam*
- `lp-06e` *quoi dedisti*
    - *quoi* : lemme *quis*
    - *quoi interrogatif (= cui) : lemme quis*

#### LP-7

[LP-7](lemmatisatio/pronomina.md#regles) : Quantifieurs

- `sub-03c` *ceteri fugerunt*
    - *ceteri* : lemme *ceterus*
    - *ceteri : lemme ceterus*
- `lp-07h` *huiusmodi rem timeo*
    - *huiusmodi* : `DET`, lemme *hujusmodi*
    - *composé de modus en un mot : DET, comme talis*
- `lp-07b` *ceteri abierunt ambo manserunt*
    - *ceteri* : lemme *ceterus*
    - *ambo* : lemme *ambo*
    - *ceteri ⇒ ceterus ; ambo ⇒ ambo (numéral au Vocabularium), mais DET par DET-1*

#### LP-8

[LP-8](lemmatisatio/pronomina.md#regles) : Négatifs

- `det-02` *ego nemini quicquam credo*
    - *nemini* : lemme *nemo*
    - *pronoms : PRON*
- `fix-01b` *nihilo minus uenit*
    - *nihilo* : lemme *nihilum*
    - *nihilo minus en deux mots : fixed*

### Lemmatisation · Noms propres

[Lemmatisation · Noms propres](lemmatisatio/propria.md#regles)

#### LR-1

[LR-1](lemmatisatio/propria.md#regles) : Graphie

- `np-01` *Gaius Iulius Caesar uenit*
    - *Caesar* : lemme *Caesar*
    - *nom propre composé : premier mot tête, les suivants flat:name, tous PROPN*
- `lem-01` *iuuenis uenit Pompeium*
    - *Pompeium* : lemme *Pompejus*
    - *lemme : vedette sans quantités, v et j consonantiques, minuscule sauf nom propre*

#### LR-2

[LR-2](lemmatisatio/propria.md#regles) : Forme de citation

- `ag-04a` *Ioue natus*
    - *Ioue* : lemme *Juppiter*
    - *origine après natus : obl*
- `lem-03b` *Didonem amauit Iulia*
    - *Didonem* : lemme *Dido*
    - *Iulia* : lemme *Julia*
    - *nom propre grec : nominatif de sa propre déclinaison ; nom de femme : son propre lemme*

#### LR-3

[LR-3](lemmatisatio/propria.md#regles) : Peuples, habitants, adjectifs de nom propre

- `lem-03a` *Germani pugnant*
    - *Germani* : lemme *Germanus*
    - *peuple : lemme au singulier*
- `lr-03b` *Gallicum bellum gessit*
    - *Gallicum* : `ADJ`, lemme *Gallicus*
    - *adjectif de nom propre : majuscule, son lemme, ADJ*
- `lr-03c` *Romani uicerunt*
    - *Romani* : `PROPN`, lemme *Romanus*
    - *Romani employé comme nom : entrée PROPN Romanus du Vocabularium*

#### LR-4

[LR-4](lemmatisatio/propria.md#regles) : Noms composés de plusieurs mots

- `np-01` *Gaius Iulius Caesar uenit*
    - *Gaius* : lemme *Gaius*
    - *Iulius* : lemme *Julius*
    - *nom propre composé : premier mot tête, les suivants flat:name, tous PROPN*
- `le-03b` *C. Iulius dixit*
    - *Iulius* : lemme *Julius*
    - *prénom abrégé : lemme du prénom, Abbr=Yes*
- `lr-04b` *Marcus Tullius Cicero dixit*
    - *Marcus* : lemme *Marcus*
    - *Tullius* : lemme *Tullius*
    - *Cicero* : lemme *Cicero*
    - *nom à trois éléments : chaque mot son lemme*

#### LR-5

[LR-5](lemmatisatio/propria.md#regles) : Noms bibliques et hébreux

- `lr-05` *Iesus intrauit Hierusalem*
    - *Iesus* : lemme *Iesus*
    - *Hierusalem* : lemme *Hierusalem*
    - *noms bibliques : vedette du Vocabularium ; indéclinable garde sa forme*
- `lr-05b` *rex Israel*
    - *Israel* : lemme *Israel*
    - *nom hébreu indéclinable : sa forme pour lemme*

#### LR-6

[LR-6](lemmatisatio/propria.md#regles) : Noms absents du Vocabularium

- `lr-06` *Hludowicus regnat*
    - *Hludowicus* : lemme *Hludowicus*, MISC `Doute=lemme_hors_vocabularium`
    - *nom médiéval absent du Vocabularium : forme de citation reconstruite, Doute*
- `lr-06b` *Adalpertus dedit*
    - *Adalpertus* : lemme *Adalpertus*, MISC `Doute=lemme_hors_vocabularium`
    - *nom germanique absent du Vocabularium : forme de citation reconstruite, Doute*

#### LR-7

[LR-7](lemmatisatio/propria.md#regles) : Nom propre ou nom commun

- `lr-07` *Fortuna fauet fortibus*
    - *Fortuna* : `PROPN`, lemme *Fortuna*
    - *divinité personnifiée qui agit : PROPN majuscule ; nom commun : minuscule*
- `lr-07b` *mala fortuna nocet*
    - *fortuna* : `NOUN`, lemme *fortuna*

### Lemmatisation · Segmentation

[Lemmatisation · Segmentation](lemmatisatio/segmentatio.md#regles)

#### SEG-1

[SEG-1](lemmatisatio/segmentatio.md#regles) : Enclitiques

- `int-02` *uidesne?*
    - *ne* : lemme *ne*, découpé dans *uidesne*
    - *-ne enclitique : token séparé, PART discourse du prédicat*
- `par-02c` *itaque abiit*
    - *itaque* : non découpé
    - *itaque : PART discourse, un seul mot, lemme itaque*
- `foc-02` *ego quoque uenio*
    - *quoque* : non découpé
    - *quoque PART, suit sa portée*

#### SEG-2

[SEG-2](lemmatisatio/segmentatio.md#regles) : Préposition postposée

- `int-01d` *quare fugis?*
    - *quare* : lemme *quare*, non découpé
    - *quare : adverbe simple, non découpé*
- `pre-02b` *mecum uenit*
    - *me* : lemme *ego*, découpé dans *mecum*
    - *cum* : lemme *cum*, découpé dans *mecum*
    - *mecum : mot multi-tokens, le pronom porte la relation, cum case (Post)*
- `pre-06b` *postea uenit*
    - *postea* : non découpé
    - *adverbe écrit en un mot : pas de découpage*
- `seg-02b` *quocum uenis*
    - *quo* : lemme *quis*
    - *cum* : tête *quo*, `case`
    - *quocum interrogatif : quis + cum*

#### SEG-3

[SEG-3](lemmatisatio/segmentatio.md#regles) : Prodélision et aphérèse

- `seg-03` *certumst*
    - *certum* : découpé dans *certumst*
    - *st* : lemme *sum*, découpé dans *certumst*
    - *prodélision : deux mots, le second lemme sum*
- `seg-03b` *necessest*
    - *necesse* : découpé dans *necessest*
    - *st* : lemme *sum*, découpé dans *necessest*
    - *prodélision necessest : necesse + st (sum)*

#### SEG-4

[SEG-4](lemmatisatio/segmentatio.md#regles) : Crase et formes contractées

- `par-05b` *Romam, scilicet urbem petiit*
    - *scilicet* : lemme *scilicet*, non découpé
    - *scilicet : ADV advmod de la reformulation*
- `mod-02` *dic, sodes*
    - *sodes* : lemme *sodes*, non découpé
    - *sodes formule de politesse : ADV discourse (MOD-2, VOC-6)*

#### SEG-5

[SEG-5](lemmatisatio/segmentatio.md#regles) : Composés soudés par l'édition

- `seg-05` *egoipse ueni*
    - *egoipse* : lemme *ego*, découpé dans *egoipse*
    - *ipse* : lemme *ipse*, découpé dans *egoipse*
    - *soudure de l'édition hors Vocabularium : découpée, chaque partie son lemme*
- `seg-05b` *quamquam pluit, uenit*
    - *quamquam* : lemme *quamquam*, non découpé
    - *composé du Vocabularium : reste un mot*

#### SEG-6

[SEG-6](lemmatisatio/segmentatio.md#regles) : Mots séparés par l'édition et tmèse

- `ord-04` *inter enim iecta est*
    - *inter* : lemme *inter*
    - *tmèse : le préverbe isolé ADV advmod, lemmatisé sous sa forme ; le verbe garde le lemme de sa forme*
- `ord-04b` *per mihi gratum est*
    - *per* : lemme *per*
    - *per intensif séparé : ADV advmod de l'adjectif*
- `ord-05` *quae me cumque uocant*
    - *cumque* : lemme *cumque*
    - *-cumque séparé : PART fixed du pronom, seule exception à la contiguïté*

#### SEG-7

[SEG-7](lemmatisatio/segmentatio.md#regles) : *res publica*, *jus jurandum*

- `fix-03a` *res publica floret*
    - *publica* : lemme *publicus*
    - *res publica : analyse ordinaire, publica amod, deux lemmes*
- `seg-07b` *respublica floret*
    - *respublica* : lemme *respublica*, non découpé
    - *respublica en un mot : un mot, lemme respublica*
- `seg-07c` *ius iurandum seruauit*
    - *ius* : lemme *jus*, non découpé
    - *iurandum* : lemme *juro*, non découpé
    - *ius iurandum en deux mots : jus + juro*
- `ger-06c` *res publica mihi traditur sustinenda*
    - *publica* : lemme *publicus*, non découpé
    - *au passif, l'adjectif verbal prédicatif s'accorde avec le sujet (Cic. Mur. 3 ; II, § 21.9)*

#### SEG-8

[SEG-8](lemmatisatio/segmentatio.md#regles) : Mots collés par erreur

- `seg-08` *iamueterem amicum uidi*
    - *iam* : lemme *jam*, MISC `SpaceAfter=No|CorrectSpaceAfter=Yes`, non découpé
    - *ueterem* : lemme *vetus*, non découpé
    - *mots collés par l'édition : deux tokens sans ligne de plage, SpaceAfter=No|CorrectSpaceAfter=Yes sur le premier ; # text garde iamueterem*
- `seg-08b` *Petrus etfilii uenerunt*
    - *et* : lemme *et*, MISC `SpaceAfter=No|CorrectSpaceAfter=Yes`, non découpé
    - *filii* : lemme *filius*, non découpé
    - *et collé au mot suivant : deux tokens, SpaceAfter=No sur et*

### Lemmatisation · Lemmes traités dans l'article d'un autre

[Lemmatisation · Lemmes traités dans l'article d'un autre](lemmatisatio/subordinata.md#4-regles)

#### LD-1

[LD-1](lemmatisatio/subordinata.md#4-regles) : La place dans le dictionnaire ne compte pas

- `ld-01` *docte scribit*
    - *docte* : lemme *docte*
    - *adverbe défini dans l'article d'un verbe : son propre lemme*
- `ld-01b` *absolute loquitur*
    - *absolute* : lemme *absolute*
    - *adverbe défini dans l'article du participe : son propre lemme*

#### LD-2

[LD-2](lemmatisatio/subordinata.md#4-regles) : Critère : un autre mot, ou une forme du même mot

- `ld-02` *maior est*
    - *maior* : lemme *magnus*
    - *degré : case du paradigme, pas un lemme*
- `ld-02b` *optimus est*
    - *optimus* : lemme *bonus*
    - *superlatif supplétif : lemme du positif*

#### LD-3

[LD-3](lemmatisatio/subordinata.md#4-regles) : Adverbes dérivés

- `ld-01` *docte scribit*
    - *docte* : lemme *docte*
    - *adverbe défini dans l'article d'un verbe : son propre lemme*
- `ld-03` *certe punit seuerissime*
    - *certe* : lemme *certe*
    - *seuerissime* : lemme *severe*
    - *adverbe dérivé et ses degrés : lemme de l'adverbe au positif*

#### LD-4

[LD-4](lemmatisatio/subordinata.md#4-regles) : Participes-adjectifs

- `ld-04` *aperta porta placet*
    - *aperta* : `ADJ`, lemme *apertus*
    - *participe-adjectif ADJ par défaut dans la liste (test 6) : son lemme*
- `ld-04b` *porta a seruo aperta est*
    - *aperta* : `VERB`, lemme *aperio*
    - *même mot avec un agent (test 3) : lemme du verbe*
- `ld-04m` *porta aperta est*
    - *aperta* : `ADJ`, lemme *apertus*
    - *sum ne décide pas : le participe ADJ par défaut est attribut (test 6)*
- `ld-04n` *urbs capta erat*
    - *capta* : `VERB`, lemme *capio*
    - *participe VERB par défaut avec sum : parfait passif (test 6)*
- `ld-04e` *homo deis inuisus est*
    - *inuisus* : `ADJ`, lemme *invisus*
    - *un datif ne fait pas un verbe (test 3) : ADJ par défaut*
- `ld-04f` *amans patriae est*
    - *amans* : `ADJ`, lemme *amans*
    - *participe présent et génitif que le verbe n'admet pas (test 5) : ADJ*
- `ld-04g` *bene meritus est*
    - *meritus* : `VERB`, lemme *mereor*
    - *déponent avec sum : toujours le parfait (test 2)*
- `lj-05b` *homo doctissimus*
    - *doctissimus* : `ADJ`, lemme *doctus*
    - *participe au superlatif : ADJ sous son propre lemme*
- `ld-04c` *praedicta causa ualet*
    - *praedicta* : `VERB`, lemme *praedico*
    - *praedictus « susdit » : hors de la liste, VERB, lemme praedico, acl*
- `ld-04d` *signa ostenduntur rerum futurarum*
    - *futurarum* : `AUX`, lemme *sum*
    - *res futurae : participe futur de sum en emploi attributif (Cic. nat. deor. 2.12 ; I, § 7.80, 11.43)*

#### LD-5

[LD-5](lemmatisatio/subordinata.md#4-regles) : Noms tirés d'un adjectif ou d'un participe

- `ld-05` *summum bonum est*
    - *bonum* : `NOUN`, lemme *bonum*
    - *sous-lemme nom : NOUN sous ce lemme ; emploi occasionnel : lemme de l'adjectif*
- `ld-05b` *boni laudantur*
    - *boni* : `ADJ`, lemme *bonus*

#### LD-6

[LD-6](lemmatisatio/subordinata.md#4-regles) : Dérivés de noms propres

- `ld-06` *populus Romanus uincit*
    - *Romanus* : `ADJ`, lemme *Romanus*
    - *adjectif tiré d'un nom propre : son lemme, distinct du nom de lieu*
- `lr-03b` *Gallicum bellum gessit*
    - *Gallicum* : `ADJ`, lemme *Gallicus*
    - *adjectif de nom propre : majuscule, son lemme, ADJ*
- `ld-06d` *Abellani ueniunt*
    - *Abellani* : `PROPN`, lemme *Abellanus*
    - *habitants absents de la liste des peuples : singulier régulier (-i ⇒ -us)*

#### LD-7

[LD-7](lemmatisatio/subordinata.md#4-regles) : Doublons

- `ld-07` *doctus est*
    - *doctus* : `ADJ`, lemme *doctus*
    - *doublon sous-lemme / article : le lemme du Vocabularium*
- `ld-07b` *incitatior equus currit*
    - *incitatior* : `ADJ`, lemme *incitatus*
    - *doublon sous-lemme / article : un seul lemme ; ADJ au comparatif (LD-4, test 1)*

#### LD-8

[LD-8](lemmatisatio/subordinata.md#4-regles) : Correspondance avec LiLa

- `ld-01` *docte scribit*
    - *docte* : lemme *docte*
    - *adverbe défini dans l'article d'un verbe : son propre lemme*
- `ld-04` *aperta porta placet*
    - *aperta* : lemme *apertus*
    - *participe-adjectif ADJ par défaut dans la liste (test 6) : son lemme*
- `ld-04b` *porta a seruo aperta est*
    - *aperta* : lemme *aperio*
    - *même mot avec un agent (test 3) : lemme du verbe*

#### LD-9

[LD-9](lemmatisatio/subordinata.md#4-regles) : Défauts du Vocabularium

- `la-03n` *noctu uenit*
    - *noctu* : lemme *noctu*
    - *noctu adverbe, nocte nom*
- `ld-09` *occulte agit*
    - *occulte* : lemme *occulte*, MISC `Doute=lemme_hors_vocabularium`
    - *adverbe fondu dans un nom : lemme construit, Doute ; degrés idem*
- `ld-09b` *multum potest multum*
    - *multum* : lemme *multum*
    - *multum* : lemme *multus*
    - *adverbe publié au superlatif : positif multum ; nom multum ⇒ multus*

### Lemmatisation · Noms communs

[Lemmatisation · Noms communs](lemmatisatio/substantiua.md#regles)

#### LS-1

[LS-1](lemmatisatio/substantiua.md#regles) : Forme de citation

- `ut-02b` *tanta uis fuit ut muri omnes caderent*
    - *uis* : lemme *vis*
    - *consécutive annoncée par un corrélatif : advcl du prédicat principal*
- `lem-07` *rosae florebant*
    - *rosae* : lemme *rosa*
    - *traits : inventaire et valeurs de LEM-7 ; temps et aspect selon LEM-8*

#### LS-2

[LS-2](lemmatisatio/substantiua.md#regles) : Genre

- `ls-02` *baculus fractus est*
    - *baculus* : lemme *baculum*
    - *nom à deux genres : lemme publié par le Vocabularium, quel que soit le genre de la forme*
- `ls-02b` *crocus floret*
    - *crocus* : lemme *crocum*
    - *forme masculine d'un nom à deux genres : lemme publié crocum*

#### LS-3

[LS-3](lemmatisatio/substantiua.md#regles) : Pluralia tantum

- `abs-01a` *urbe capta, Caesar ad castra rediit*
    - *castra* : lemme *castra*
    - *participe passif : nom nsubj:pass, participe advcl:abs du prédicat principal*
- `ger-02c` *decemuiri legibus scribundis*
    - *decemuiri* : lemme *decemviri*
    - *datif : l'adjectif verbal est tête*
- `co-02b` *arma uirumque cano*
    - *arma* : lemme *arma*
    - *uirumque : -que sur l'hôte même du conjoint*
- `sub-03d` *pauci restiterunt*
    - *pauci* : lemme *paucus*
    - *pauci « le petit nombre » : DET sous paucus, malgré l'entrée de nom du Vocabularium*
- `voc-02b` *mea Ipsitilla, meae deliciae, ueni*
    - *deliciae* : lemme *deliciae*
    - *seconde apostrophe à la même personne : appos de la première*
- `np-06a` *Kalendis Ianuariis uenit*
    - *Kalendis* : lemme *Kalendae*
    - *date : le nom du jour obl:tmod, le mois amod*
- `ls-03s` *superos oro*
    - *superos* : lemme *superi*, MISC `Lemme=L068561`
    - *superi : nom commun, sans majuscule, malgré le Vocabularium*

#### LS-4

[LS-4](lemmatisatio/substantiua.md#regles) : Peuples et habitants

- `ag-04c` *a Sarmatis separatur*
    - *Sarmatis* : lemme *Sarmata*
    - *séparation en a/ab sous un passif : lieu propre, obl:lmod*
- `nom-02c` *fortissimi omnium sunt Belgae*
    - *Belgae* : lemme *Belga*
    - *génitif partitif après un superlatif : obl de l'adjectif*
- `lem-03a` *Germani pugnant*
    - *Germani* : lemme *Germanus*
    - *peuple : lemme au singulier*
- `ls-04c` *Athenienses uicerunt*
    - *Athenienses* : lemme *Atheniensis*, MISC `Lemme=L007233`
    - *peuple publié au pluriel : singulier que le Vocabularium a comme adjectif de même sens ; Lemme= reste celui du peuple*
- `ld-06d` *Abellani ueniunt*
    - *Abellani* : lemme *Abellanus*
    - *habitants absents de la liste des peuples : singulier régulier (-i ⇒ -us)*

#### LS-5

[LS-5](lemmatisatio/substantiua.md#regles) : Noms en *-ius*, *-ium*

- `voc-01a` *Marce, ueni*
    - *Marce* : lemme *Marcus*
    - *apostrophe : vocative du prédicat ; les virgules se rattachent à l'apostrophe*
- `ls-05b` *fili, audi consili*
    - *fili* : lemme *filius*
    - *consili* : lemme *consilium*
    - *génitif et vocatif en -i : lemme en -ius / -ium*

#### LS-6

[LS-6](lemmatisatio/substantiua.md#regles) : Noms issus d'adjectifs ou de participes

- `sub-01a` *malum uitat*
    - *malum* : `NOUN`, lemme *malum*
    - *adjectif substantivé à article de nom : NOUN sous le lemme du nom*
- `sub-03e` *omnes uenerunt*
    - *omnes* : lemme *omnis*
    - *omnes « tout le monde » : DET sous omnis, malgré l'entrée de nom du Vocabularium*
- `sup-02` *legatos mittunt auxilium rogatum*
    - *legatos* : `NOUN`, lemme *legatus*
    - *les compléments du supin dépendent de lui*
- `ls-06c` *senex miles dormit*
    - *senex* : `ADJ`, lemme *senex*
    - *senex avec un nom : ADJ ; employé seul : NOUN*
- `ls-06d` *senex dormit*
    - *senex* : `NOUN`, lemme *senex*
- `foc-05b` *non modo pueri sed etiam senes uenerunt*
    - *senes* : `NOUN`, lemme *senex*
    - *non modo… sed etiam : modo et etiam advmod:emph, non advmod:neg, sed cc ; modo dépend du premier terme, non de modo*

#### LS-7

[LS-7](lemmatisatio/substantiua.md#regles) : Noms verbaux

- `sup-05` *maior natu est*
    - *natu* : `NOUN`, lemme *natus*
    - *forme en -u à fonction de nom : NOUN sous son propre lemme*
- `ls-07b` *lectio cursum impedit*
    - *lectio* : `NOUN`, lemme *lectio*
    - *cursum* : `NOUN`, lemme *cursus*
    - *noms d'action : leur propre lemme*

#### LS-8

[LS-8](lemmatisatio/substantiua.md#regles) : Diminutifs et dérivés

- `ls-08` *puella libellum legit*
    - *puella* : lemme *puella*
    - *libellum* : lemme *libellus*
    - *diminutif : son propre lemme*
- `ls-08b` *ocellos claudit*
    - *ocellos* : lemme *ocellus*
    - *diminutif : ocellus ≠ oculus*

#### LS-9

[LS-9](lemmatisatio/substantiua.md#regles) : Noms grecs

- `ls-09` *poesin amat*
    - *poesin* : lemme *poesis*, traits `Variant=Greek`
    - *flexion grecque : même lemme, Variant=Greek sur la forme*
- `ls-09b` *Aenean uidit*
    - *Aenean* : lemme *Aeneas*, traits `Variant=Greek`
    - *accusatif grec : même lemme, Variant=Greek*

#### LS-10

[LS-10](lemmatisatio/substantiua.md#regles) : Noms indéclinables

- `ls-10` *fas est instar*
    - *fas* : lemme *fas*
    - *instar* : lemme *instar*
    - *nom indéclinable : sa forme pour lemme*
- `ls-10b` *mane uenit*
    - *mane* : `ADV`, lemme *mane*
    - *mane : adverbe de temps, bien que noté nom au Vocabularium (I, § 3.4)*
- `ls-10d` *sua sponte uenit*
    - *sponte* : `NOUN`, lemme *spons*
    - *sua sponte : sponte nom, sua son déterminant (I, § 11.30)*

### Lemmatisation · Verbes

[Lemmatisation · Verbes](lemmatisatio/verba.md#regles)

#### LV-1

[LV-1](lemmatisatio/verba.md#regles) : Forme de citation

- `imp-01` *saluos sis licet*
    - *licet* : lemme *licet*
    - *subjonctif sans subordonnant sujet de licet : csubj*
- `imp-02a` *te oportet ire*
    - *oportet* : lemme *oportet*
    - *te oportet ire : te nsubj de l'infinitif, l'infinitif csubj d'oportet*
- `imp-03a` *me pudet stultitiae*
    - *pudet* : lemme *pudet*
    - *verbe de sentiment : personne obj, cause au génitif obl:arg*
- `imp-03b` *hoc me piget*
    - *piget* : lemme *piget*
    - *cause pronom neutre : nsubj*
- `imp-04a` *mea interest te uenire*
    - *interest* : lemme *interest*
    - *interest + possessif à l'ablatif féminin : obl:arg, DET*
- `imp-04b` *aratoris interest*
    - *interest* : lemme *interest*
    - *personne au génitif : obl:arg*
- `imp-06` *pluit*
    - *pluit* : lemme *pluo*
    - *verbe météorologique : pas de sujet, pas d'expl*
- `qq-01a` *gaudeo quod uenisti*
    - *gaudeo* : lemme *gaudeo*
    - *quod après un verbe de sentiment : ccomp, quod SCONJ mark*
- `lem-09` *sequens eum sequitur*
    - *sequens* : lemme *sequor*
    - *déponent : Voice=Pass aux formes passives, Voice=Act au participe présent ; lemme passif*
- `lv-01n` *ningit*
    - *ningit* : lemme *ningo*, MISC `Lemme=L046768`
    - *verbe de météorologie : première personne, quoique le Vocabularium publie ningit*

#### LV-2

[LV-2](lemmatisatio/verba.md#regles) : *sum* et ses composés

- `aci-02a` *uincere possum*
    - *possum* : lemme *possum*
    - *infinitif sans sujet propre : xcomp*
- `obq-01d` *exercitui praeest*
    - *praeest* : lemme *praesum*
    - *composé de sum + datif : obl:arg*
- `ld-04d` *signa ostenduntur rerum futurarum*
    - *futurarum* : lemme *sum*
    - *res futurae : participe futur de sum en emploi attributif (Cic. nat. deor. 2.12 ; I, § 7.80, 11.43)*

#### LV-3

[LV-3](lemmatisatio/verba.md#regles) : Verbes irréguliers

- `rel-02c` *ibo quo uoles*
    - *ibo* : lemme *eo*
    - *relative autonome circonstancielle, adverbe relatif de lieu : advcl:relcl*
- `cmp-05b` *malo mori quam seruire*
    - *malo* : lemme *malo*
    - *avec malo : le terme se rattache au verbe lui-même*
- `co-09a` *bellum indixit aut intulit*
    - *intulit* : lemme *infero*
    - *argument partagé : arbre de base CO-4, DEPS avec la relation à chaque conjoint*

#### LV-4

[LV-4](lemmatisatio/verba.md#regles) : *fio* et *facio*

- `lv-04` *fit*
    - *fit* : lemme *fio*
    - *fieri ⇒ fio ; factum est ⇒ facio*
- `lv-04b` *factum est*
    - *factum* : lemme *facio*

#### LV-5

[LV-5](lemmatisatio/verba.md#regles) : Formes non finies

- `sup-01` *salutatum uenit*
    - *salutatum* : lemme *saluto*
    - *supin en -um après un verbe de mouvement : VERB VerbForm=Sup Case=Acc, advcl*
- `sup-05` *maior natu est*
    - *natu* : `NOUN`, lemme *natus*
    - *forme en -u à fonction de nom : NOUN sous son propre lemme*

#### LV-6

[LV-6](lemmatisatio/verba.md#regles) : Parfaits à sens de présent et verbes à radical double

- `det-01i` *istum hominem odi*
    - *odi* : lemme *odi*
- `ord-02` *magnum nobis attulit dolorem*
    - *attulit* : lemme *affero*
    - *hyperbate : le mot dépend de sa tête grammaticale, arbre non projectif*

#### LV-7

[LV-7](lemmatisatio/verba.md#regles) : Homonymes verbaux

- `lh-04` *puer malum edit*
    - *edit* : lemme *edo*
    - *le sens départage malum « pomme » et malum « mal » ; même LEMMA*
- `lv-07` *fundus uenit magno*
    - *uenit* : lemme *veneo*
    - *venit « il est vendu » ⇒ veneo*
- `lv-07b` *auis uolat*
    - *uolat* : lemme *volo*
    - *volare ⇒ volo 2 (même LEMMA volo)*

#### LV-8

[LV-8](lemmatisatio/verba.md#regles) : Voix et lemme

- `lt-04` *in eo errore uersatur*
    - *uersatur* : lemme *verso*
    - *lieu figuré : obl, avec LocFig=Yes*
- `lem-09` *sequens eum sequitur*
    - *sequens* : lemme *sequor*
    - *déponent : Voice=Pass aux formes passives, Voice=Act au participe présent ; lemme passif*
- `lem-02b` *hortatur nos*
    - *hortatur* : lemme *hortor*
    - *verbe : première personne du présent ; déponent sous sa forme passive*
- `lv-08d` *hostis a milite uidetur*
    - *uidetur* : lemme *video*
    - *uideor « être vu », avec un agent : vrai passif, lemme video, nsubj:pass*

#### LV-9

[LV-9](lemmatisatio/verba.md#regles) : Périphrases

- `sup-04` *puto urbem captum iri*
    - *iri* : lemme *eo*
    - *infinitif futur passif : iri tête VERB, le supin advcl de iri, l'accusatif obj du supin*
- `lv-09b` *amaturus sum*
    - *amaturus* : lemme *amo*
    - *sum* : lemme *sum*
    - *périphrase : chaque mot garde son lemme*
- `lv-09c` *opus est abire*
    - *opus* : lemme *opus*
    - *est* : lemme *sum*
    - *opus est : opus + sum*

#### LV-10

[LV-10](lemmatisatio/verba.md#regles) : Verbes à préfixe

- `lv-10` *adficit*
    - *adficit* : lemme *afficio*
    - *verbe composé : son propre lemme, préfixe dans la graphie de la vedette*
- `lv-10b` *conlocat*
    - *conlocat* : lemme *colloco*

#### LV-11

[LV-11](lemmatisatio/verba.md#regles) : Fréquentatifs, inchoatifs, désidératifs

- `lv-11` *dictitat*
    - *dictitat* : lemme *dictito*
    - *fréquentatif, inchoatif : leur propre lemme*
- `lv-11b` *calescit*
    - *calescit* : lemme *calesco*

## Arbres alternatifs

Phrases ambiguës ([AMB-2](phaenomena/ambiguitas.md#regle)) : l'arbre de référence est dans `or.conllu`, chaque autre lecture dans `or.alt.conllu`. Le système est noté contre la lecture dont il est le plus proche ([AMB-6](phaenomena/ambiguitas.md#regle)).

| Phrase | Lecture | Source |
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

## Banc de fautes

Chaque ligne altère un mot d'une phrase d'or. `verifier.py` doit signaler la règle attendue ; quand la colonne Réparation est cochée, `convertir.py` doit rendre l'or à l'identique.

| Phrase | Mot | Altération | Règle attendue | Réparation |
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

## Contrôles du corpus d'or

Avant toute évaluation, `python3 scripts/benchmark.py valider` vérifie que l'or suit lui-même la norme : arbres bien formés, aucune règle sans sonde, aucun écart de `verifier.py`, `convertir.py` sans effet, lemmes présents dans le Vocabularium, forme des arbres alternatifs. Le détail est sur la page [Banc d'essai](benchmark.md#validation-de-lor).
