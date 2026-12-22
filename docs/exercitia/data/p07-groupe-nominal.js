/* Partie 7 : le groupe nominal. */
EXERCITIA.part({
  id: 'gn', num: 7, titre: 'Le groupe nominal',
  resume: 'nmod, amod, det ; possessifs et génitifs de is ; partitif ; apposition ; noms propres ; participe épithète.',
  regles: ['NOM-1…6', 'POS-1…4', 'DET-5', 'NP-1…5', 'PTC-1'],
  intro: `À l'intérieur du groupe nominal, quatre relations font l'essentiel : \`nmod\` (un nom qui dépend d'un nom), \`amod\` (un adjectif), \`det\` (un déterminant accordé), \`acl\` (un participe ou une proposition). S'y ajoutent l'apposition (\`appos\`) et les noms propres composés (\`flat:name\`).`,
  sections: [
    {
      titre: 'nmod et amod',
      lecon: `**Tout dépendant nominal d'un nom est \`nmod\`**, sans sous-type, quel que soit son sens (NOM-1) :

- le **génitif** : possession, sujet, objet, qualité, matière (*amor patriae*, *uir magni ingenii*, *liber Ciceronis*) ;
- l'**ablatif de qualité** (*uir summa uirtute*) ;
- le **groupe prépositionnel** (*amor in patriam*, *liber de amicitia*).

Un **adjectif** qui dépend d'un nom est \`amod\` ; un **participe** est \`acl\` (PTC-1) ; un **adverbe** est \`advmod\` (NOM-6).`,
      ex: [
        { s: 'amor amor NOUN 3 nsubj; patriae patria NOUN 1 nmod; magnus magnus ADJ 0 root; est sum AUX 3 cop', fr: 'L\'amour de la patrie est grand.', ask: [['rel', 2, ['obj', 'obl', 'amod']], ['head', 2]], n: { 2: 'Génitif complément d\'un nom (ici génitif objectif) : `nmod`, quel que soit son sens (NOM-1).' }, r: 'NOM-1' },
        { s: 'Cicero Cicero PROPN 5 nsubj; uirum vir NOUN 5 obj; magni magnus ADJ 4 amod; ingenii ingenium NOUN 2 nmod; laudat laudo VERB 0 root', fr: 'Cicéron loue un homme de grand talent.', ask: ['arbre', ['rel', 3]], n: { 4: 'Génitif de qualité : `nmod` du nom (NOM-1).', 3: 'L\'adjectif dépend de son nom *ingenii* en `amod`.' }, r: 'NOM-1' },
        { s: 'uir vir NOUN 4 nsubj; summa superus ADJ 3 amod; uirtute virtus NOUN 1 nmod; uenit venio VERB 0 root', fr: 'Un homme d\'un très grand courage arrive.', ask: [['rel', 3, ['obl', 'amod', 'obl:arg']], ['head', 3]], n: { 3: 'Ablatif de qualité complément d\'un nom : `nmod` (NOM-1). Il dépend de *uir*, non du verbe.' }, r: 'NOM-1' },
        { s: 'liber liber NOUN 4 nsubj; de de ADP 3 case; amicitia amicitia NOUN 1 nmod; placet placeo VERB 0 root', fr: 'Le livre sur l\'amitié plaît.', ask: [['rel', 3, ['obl', 'obl:arg', 'amod']], ['head', 3]], n: { 3: 'Groupe prépositionnel complément d\'un nom : `nmod` (NOM-1).', 2: 'La préposition dépend du nom qu\'elle introduit (PRE-1).' }, r: 'NOM-1 PRE-1' },
        { t: 'tri', q: '`amod` ou `nmod` pour le mot en italique ?', cats: ['`amod`', '`nmod`'], l: [['uir *magni* ingenii', 0], ['amor *patriae*', 1], ['uir summa *uirtute*', 1], ['*Romana* urbs', 0], ['liber *Ciceronis*', 1], ['pars *exercitus*', 1], ['*bona* res', 0], ['liber *de* amicitia → *amicitia*', 1]], e: 'Un adjectif accordé : `amod`. Un nom (génitif, ablatif de qualité, groupe prépositionnel) : `nmod` (NOM-1).', r: 'NOM-1' },
      ]
    },
    {
      titre: 'Possessifs et génitifs pronominaux',
      lecon: `- Un **possessif accordé** (*meus*, *tuus*, *suus*, *noster*, *uester*) est \`DET\` \`det\` de son nom (POS-2).
- Un **génitif non accordé** de *is*, *ille*, *hic*, *ipse*, *idem* (*pater eius*, *patria eorum*) est \`nmod\`, toujours \`DET\` (POS-1).
- Un démonstratif **accordé** au génitif avec un nom au génitif (*huius rei*, *eius belli*) est \`det\` (POS-3).
- Un possessif **seul** (*suos* « les siens ») garde lemme et catégorie (\`DET\`) et prend la relation de sa fonction (POS-4, DET-5).`,
      ex: [
        { s: 'pater pater NOUN 3 nsubj; meus meus DET 1 det; uenit venio VERB 0 root', fr: 'Mon père arrive.', ask: [['upos', 2], ['rel', 2, ['amod', 'nmod', 'nsubj']]], n: { 2: 'Possessif accordé : `DET` `det` (POS-2).' }, r: 'POS-2' },
        { s: 'pater pater NOUN 3 nsubj; eius is DET 1 nmod; uenit venio VERB 0 root', fr: 'Son père arrive.', ask: [['rel', 2, ['det', 'amod', 'nsubj']], ['upos', 2]], n: { 2: 'Génitif non accordé de *is* : `nmod` (POS-1), catégorie `DET`, lemme *is*.' }, r: 'POS-1 DET-1' },
        { s: 'huius hic DET 2 det; rei res NOUN 3 nmod; causam causa NOUN 4 obj; quaero quaero VERB 0 root', fr: 'Je cherche la cause de cette chose.', ask: [['rel', 1, ['nmod', 'amod', 'obj']], ['head', 1]], n: { 1: 'Démonstratif accordé avec un nom au génitif : `det` de ce nom (POS-3).', 2: 'Le génitif dépend de *causam* : `nmod` (NOM-1).' }, r: 'POS-3 NOM-1' },
        { s: 'Caesar Caesar PROPN 3 nsubj; suos suus DET 3 obj; laudat laudo VERB 0 root', fr: 'César loue les siens.', ask: [['upos', 2], ['rel', 2, ['det', 'nmod', 'nsubj']]], n: { 2: 'Possessif employé seul : il garde son lemme *suus* et sa catégorie `DET`, et prend la relation de sa fonction, ici `obj` (POS-4, DET-5).' }, r: 'POS-4 DET-5' },
        { s: 'patria patria NOUN 3 nsubj; eorum is DET 1 nmod; magna magnus ADJ 0 root; est sum AUX 3 cop', fr: 'Leur patrie est grande.', ask: [['err', 2, 1, 'det']], e: '*eorum* ne s\'accorde pas avec *patria* : génitif non accordé, `nmod` (POS-1). Seul le possessif accordé (*sua patria*) est `det`.', r: 'POS-1 POS-2' },
        { t: 'tri', q: '`det` ou `nmod` pour le mot en italique ?', cats: ['`det`', '`nmod`'], l: [['liber *meus*', 0], ['liber *eius*', 1], ['*huius* libri', 0], ['liber *illius*', 1], ['*nostra* patria', 0], ['*eorum* patria', 1], ['*ipsius* uerba « les paroles de lui-même »', 1], ['*suam* domum', 0], ['*eius* belli (génitif accordé)', 0]], e: 'Accordé au nom (même au génitif) : `det` (POS-2, POS-3). Génitif non accordé de *is*, *ille*, *hic*, *ipse*, *idem* : `nmod` (POS-1). La catégorie reste `DET` dans tous les cas.', r: 'POS-1 POS-2 POS-3' },
      ]
    },
    {
      titre: 'Partitif et adverbe dans le groupe nominal',
      lecon: `- Dans un **groupe partitif**, le **mot de quantité est la tête** : *multi militum*, *pars exercitus*, *nihil noui*, *unus ex illis* (NOM-2). Le génitif ou le groupe en *ex* / *de* en est \`nmod\`, et c'est le mot de quantité qui porte la relation du groupe.
- Après un **superlatif** (*doctissimus omnium*), le génitif partitif est \`obl\` de l'adjectif (NOM-2).
- Un **adverbe** qui modifie un nom ou un quantifiant (*paene omnes*, *circiter mille*) en dépend en \`advmod\` (NOM-6).`,
      ex: [
        { s: 'multi multus DET 3 nsubj; militum miles NOUN 1 nmod; fugerunt fugio VERB 0 root', fr: 'Beaucoup de soldats s\'enfuirent.', ask: [['head', 2], ['rel', 1, ['det', 'nmod', 'amod']]], n: { 2: 'Le mot de quantité est la tête ; le génitif en dépend en `nmod` (NOM-2).', 1: '*multi* porte la relation du groupe : sujet (NOM-2). Quantifiant : `DET` (DET-1).' }, r: 'NOM-2 DET-1' },
        { s: 'pars pars NOUN 3 nsubj; exercitus exercitus NOUN 1 nmod; uenit venio VERB 0 root', fr: 'Une partie de l\'armée arrive.', ask: [['head', 2], ['rel', 2]], n: { 2: '`nmod` de *pars*, tête du groupe partitif (NOM-2).' }, r: 'NOM-2' },
        { s: 'nihil nihil PRON 3 obj; noui novus ADJ 1 nmod; audiui audio VERB 0 root', fr: 'Je n\'ai rien appris de nouveau.', ask: [['rel', 2, ['amod', 'obj', 'det']], ['lemme', 2]], n: { 2: '*noui* est un génitif partitif, non accordé avec *nihil* : `nmod` (NOM-2). Lemme *novus*.', 1: '*nihil* ne s\'emploie que seul : `PRON` (DET-2).' }, r: 'NOM-2 DET-2' },
        { s: 'unus unus NUM 4 nsubj; ex ex ADP 3 case; illis ille DET 1 nmod; uenit venio VERB 0 root', fr: 'L\'un d\'eux est venu.', ask: [['upos', 1], ['head', 3]], n: { 1: '*unus* : `NUM` (DET-4).', 3: 'Le groupe en *ex* dépend du mot de quantité, en `nmod` (NOM-2).' }, r: 'NOM-2 DET-4' },
        { s: 'Marcus Marcus PROPN 2 nsubj; doctissimus doctus ADJ 0 root; omnium omnis DET 2 obl; est sum AUX 2 cop', fr: 'Marcus est le plus savant de tous.', ask: [['rel', 3, ['nmod', 'det', 'obl:arg']], ['lemme', 2]], n: { 3: 'Génitif partitif après un superlatif : `obl` de l\'adjectif (NOM-2).', 2: 'Le superlatif a le lemme du positif, *doctus*, avec `Degree=Sup` (LJ-3).' }, r: 'NOM-2' },
        { s: 'paene paene ADV 2 advmod; omnes omnis DET 3 nsubj; uenerunt venio VERB 0 root', fr: 'Presque tous sont venus.', ask: [['head', 1]], n: { 1: 'L\'adverbe porte sur le quantifiant, non sur le verbe : `advmod` de *omnes* (NOM-6).' }, r: 'NOM-6' },
        { t: 'qcm', q: 'Dans *magna pars militum fugit*, quel mot est `nsubj` de *fugit* ?', o: ['*pars*', '*militum*', '*magna*', 'aucun : c\'est une ellipse'], a: 0, e: 'Le mot de quantité *pars* est la tête du groupe et porte sa relation ; *militum* est `nmod`, *magna* `amod` de *pars* (NOM-2).', r: 'NOM-2' },
      ]
    },
    {
      titre: 'Apposition et noms propres',
      lecon: `- **Apposition** : deux noms au même cas qui désignent la même entité (*urbs Roma*, *Tarquinius rex*, *consul Caesar*). Le **premier est la tête**, le second est \`appos\`, quel que soit l'ordre du nom commun et du nom propre (NOM-3, NP-4).
- **Exception** : un nom ou un adjectif borné au temps de l'action (*Cato senex* « dans sa vieillesse ») est \`advcl:pred\` du verbe (NOM-4, PRD-1).
- **Nom propre composé** (*Gaius Julius Caesar*) : le premier mot est tête, les suivants \`flat:name\`, tous \`PROPN\` (NP-1).
- Filiation : *Marcus Marci filius* : *filius* est \`appos\` de *Marcus*, *Marci* \`nmod\` de *filius* (NP-2).
- Un mot **abrégé** (*M.*) garde sa forme, avec le lemme, la catégorie et les traits du mot complet, plus \`Abbr=Yes\` (NP-5).`,
      ex: [
        { s: 'urbs urbs NOUN 3 nsubj; Roma Roma PROPN 1 appos; magna magnus ADJ 0 root; est sum AUX 3 cop', fr: 'La ville de Rome est grande.', ask: [['rel', 2, ['flat:name', 'nmod', 'amod']], ['head', 2]], n: { 2: 'Même entité, même cas : apposition. Le premier nom est tête, le second `appos` (NOM-3).' }, r: 'NOM-3' },
        { s: 'consul consul NOUN 3 nsubj; Caesar Caesar PROPN 1 appos; uenit venio VERB 0 root', fr: 'Le consul César arrive.', ask: [['head', 1], ['rel', 2, ['flat:name', 'nsubj', 'nmod']]], n: { 1: 'Le premier des deux noms est la tête et porte la relation du groupe (NOM-3).', 2: 'Le premier mot est la tête, même si c\'est le nom commun (NOM-3, NP-4).' }, r: 'NOM-3 NP-4' },
        { s: 'Gaius Gaius PROPN 4 nsubj; Julius Julius PROPN 1 flat:name; Caesar Caesar PROPN 1 flat:name; uenit venio VERB 0 root', fr: 'Gaius Julius César arrive.', ask: ['arbre', ['lemme', 2]], n: { 2: 'Nom propre composé : chaque mot suivant dépend du premier en `flat:name` (NP-1). Lemme avec *J* : *Julius*.', 3: 'Lui aussi `flat:name` du premier mot, et non du deuxième (NP-1).' }, r: 'NP-1' },
        { s: 'Marcus Marcus PROPN 4 nsubj; Marci Marcus PROPN 3 nmod; filius filius NOUN 1 appos; uenit venio VERB 0 root', fr: 'Marcus, fils de Marcus, arrive.', ask: [['head', 2], ['rel', 3, ['flat:name', 'nmod', 'conj']]], n: { 2: 'Le génitif de filiation n\'est pas une partie du nom : `nmod` de *filius* (NP-2).', 3: '*filius* est `appos` du nom (NP-2).' }, r: 'NP-2' },
        { s: 'Cato Cato PROPN 5 nsubj; senex senex ADJ 5 advcl:pred; Graecas Graecus ADJ 4 amod; litteras littera NOUN 5 obj; didicit disco VERB 0 root', fr: 'Caton apprit le grec dans sa vieillesse.', ask: [['rel', 2, ['appos', 'amod', 'nsubj']], ['head', 2]], n: { 2: '*senex* est borné au temps de l\'action (« quand il était vieux ») : prédicat secondaire, `advcl:pred` du verbe (NOM-4, PRD-1).' }, r: 'NOM-4 PRD-1' },
        { s: 'M. Marcus PROPN 4 nsubj Abbr=Yes|Case=Nom|Gender=Masc|Number=Sing; Tullius Tullius PROPN 1 flat:name; Cicero Cicero PROPN 1 flat:name; scripsit scribo VERB 0 root', fr: 'Marcus Tullius Cicéron a écrit.', ask: [['lemme', 1], ['feats', 1, ['Abbr', 'Case']]], n: { 1: 'Abréviation : la forme *M.* est gardée ; lemme et traits du mot complet *Marcus*, plus `Abbr=Yes` (NP-5).', 3: 'Le premier mot du nom, même abrégé, est la tête (NP-1).' }, r: 'NP-5 NP-1' },
        { s: 'urbs urbs NOUN 3 nsubj; Roma Roma PROPN 1 appos; magna magnus ADJ 0 root; est sum AUX 3 cop', fr: 'La ville de Rome est grande.', ask: [['err', 2, 1, 'flat:name']], e: '`flat:name` relie les parties d\'un même nom propre (*Gaius Julius Caesar*). Un nom commun et un nom propre désignant la même entité forment une apposition : `appos` (NOM-3).', r: 'NOM-3 NP-1' },
        { t: 'tri', q: 'Relation du mot en italique :', cats: ['`appos`', '`flat:name`', '`nmod`', '`advcl:pred`'], l: [['urbs *Roma*', 0], ['Gaius *Julius* Caesar', 1], ['Marcus *Marci* filius', 2], ['Marcus Marci *filius*', 0], ['Cato *senex* didicit « dans sa vieillesse »', 3], ['Scipio *Africanus*', 1], ['flumen *Rhenus*', 0], ['rex *Ptolemaeus*', 0], ['Hannibal *Gisgonis* « fils de Gisgon »', 2], ['Gaius Julius *Caesar*', 1]], e: 'Parties d\'un même nom propre (y compris le surnom écrit avec une majuscule) : `flat:name` (NP-1, NP-3). Nom désignant la même entité : `appos` (NOM-3). Génitif de filiation : `nmod` (NP-2). Nom ou adjectif borné au temps de l\'action : `advcl:pred` (NOM-4).', r: 'NOM-3 NOM-4 NP-1 NP-2 NP-3' },
        { t: 'qcm', q: '*Alexander magnus* (en minuscule dans l\'édition) : quelle relation pour *magnus* ?', o: ['`amod`, `ADJ`', '`flat:name`, `PROPN`', '`appos`, `NOUN`', '`nmod`, `ADJ`'], a: 0, e: 'Un adjectif écrit en minuscule est un simple `amod` ; seul le surnom écrit avec une majuscule (*Alexander Magnus*) est `PROPN` `flat:name` (NP-3).', r: 'NP-3' },
      ]
    },
    {
      titre: 'Le participe épithète',
      lecon: `Un **participe épithète** caractérise le nom indépendamment du temps de l'action principale (*res gestae*, *tela fabricata*). Il dépend de son nom en **\`acl\`, jamais en \`amod\`** (PTC-1). Il reste \`VERB\`.

Un participe **lexicalisé** devenu adjectif (*doctus* « savant ») est \`ADJ\`, et donc \`amod\`.

(Le participe **apposé**, lié au temps de l'action, est traité dans la partie 11.)`,
      ex: [
        { s: 'Caesar Caesar PROPN 4 nsubj; res res NOUN 4 obj; gestas gero VERB 2 acl; narrat narro VERB 0 root', fr: 'César raconte ses exploits.', ask: [['rel', 3, ['amod', 'advcl', 'xcomp']], ['upos', 3]], n: { 3: 'Participe épithète : `VERB`, `acl` du nom (PTC-1). Lemme du verbe : *gero*.' }, r: 'PTC-1' },
        { s: 'milites miles NOUN 4 nsubj; tela telum NOUN 4 obj; fabricata fabrico VERB 2 acl; portant porto VERB 0 root', fr: 'Les soldats portent des traits fabriqués.', ask: [['rel', 3, ['amod', 'advcl:pred', 'obj']]], n: { 3: '`acl`, jamais `amod` (PTC-1).' }, r: 'PTC-1' },
        { s: 'uirum vir NOUN 3 obj; doctum doctus ADJ 1 amod; audio audio VERB 0 root', fr: 'J\'écoute un homme savant.', ask: [['upos', 2], ['rel', 2, ['acl', 'advcl', 'xcomp']]], n: { 2: 'Participe lexicalisé (« savant », sans valeur verbale) : `ADJ`, donc `amod` (LJ-5).' }, r: 'PTC-1' },
        { t: 'vf', q: 'Un participe épithète, puisqu\'il qualifie un nom comme un adjectif, est `amod`.', a: false, e: 'UD réserve `amod` aux adjectifs ; un participe, forme verbale, est `acl` (PTC-1). Seul un participe lexicalisé en adjectif (*doctus*) est `ADJ` `amod`.', r: 'PTC-1' },
      ]
    }
  ]
});
