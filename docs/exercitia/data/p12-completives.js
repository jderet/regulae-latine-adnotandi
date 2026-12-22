/* Partie 12 : propositions complétives. */
EXERCITIA.part({
  id: 'compl', num: 12, titre: 'Les propositions complétives',
  resume: 'infinitive (ccomp, csubj, csubj:pass), xcomp, verbes d\'ordre, nominatif + infinitif, impersonnels, ut / ne, quod, quin, propositions compléments de nom et d\'adjectif.',
  regles: ['ACI-1…4', 'IMP-1…7', 'UT-1…3', 'QQ-1…6', 'CN-1…2', 'DA-5'],
  intro: `Une proposition qui est un **argument** du verbe est \`ccomp\` (objet) ou \`csubj\` (sujet ; \`csubj:pass\` sujet d'un passif). Un infinitif **sans sujet propre**, qui partage le sujet ou l'objet du verbe principal, est \`xcomp\`. Une proposition qui complète un **nom** est \`acl\`.`,
  sections: [
    {
      titre: 'La proposition infinitive',
      lecon: `L'infinitive a pour **tête l'infinitif** (ACI-1). Il dépend du verbe principal en :

- \`ccomp\` si la proposition est **objet** (*dico te uenire*) ;
- \`csubj\` si elle est **sujet** (*constat*, *oportet*, *necesse est*) ;
- \`csubj:pass\` si elle est sujet d'un **verbe passif** (*traditur*, *dicitur*).

L'**accusatif est le sujet de l'infinitif** : \`nsubj\`, ou \`nsubj:pass\` si l'infinitif est passif. Le réfléchi *se* y est \`nsubj\` (IMP-7). Les règles de *sum* valent dans l'infinitive : *te felicem esse* → *felicem* tête, *esse* \`cop\` ; *captam esse* → *captam* tête, *esse* \`aux:pass\`.`,
      ex: [
        { s: 'dico dico VERB 0 root; te tu PRON 3 nsubj; uenire venio VERB 1 ccomp', fr: 'Je dis que tu viens.', ask: [['head', 2], ['rel', 2, ['obj', 'obl', 'iobj']]], n: { 2: 'L\'accusatif est le sujet de l\'infinitif : `nsubj` (ACI-1).', 3: 'L\'infinitive objet : `ccomp` (ACI-1).' }, r: 'ACI-1' },
        { s: 'Marcum Marcus PROPN 2 nsubj; uenisse venio VERB 3 ccomp; audio audio VERB 0 root', fr: 'J\'apprends que Marcus est venu.', ask: ['arbre'], n: { 2: 'L\'infinitif est la tête de l\'infinitive (ACI-1).' }, r: 'ACI-1' },
        { s: 'puto puto VERB 0 root; urbem urbs NOUN 3 nsubj:pass; captam capio VERB 1 ccomp; esse sum AUX 3 aux:pass', fr: 'Je pense que la ville a été prise.', ask: [['rel', 2, ['nsubj', 'obj', 'obl']], ['head', 4]], n: { 2: 'L\'infinitif est passif : son sujet est `nsubj:pass` (ACI-1).', 4: 'Parfait passif dans l\'infinitive : le participe est tête, *esse* `aux:pass` (COP-3).' }, r: 'ACI-1 COP-3' },
        { s: 'Marcus Marcus PROPN 5 nsubj; se sui PRON 3 nsubj; uenturum venio VERB 5 ccomp; esse sum AUX 3 aux; dixit dico VERB 0 root', fr: 'Marcus a dit qu\'il viendrait.', ask: [['rel', 2, ['obj', 'expl', 'nsubj:pass']], ['head', 4]], n: { 2: 'Le réfléchi sujet de l\'infinitive : `nsubj` (IMP-7, ACI-1) ; `PRON` avec `Reflex=Yes`.', 4: 'Futur périphrastique dans l\'infinitive : *esse* `aux` du participe (COP-3).' }, r: 'IMP-7 ACI-1' },
        { s: 'traditur trado VERB 0 root; Homerum Homerus PROPN 3 nsubj; caecum caecus ADJ 1 csubj:pass; fuisse sum AUX 3 cop', fr: 'On rapporte qu\'Homère était aveugle.', ask: [['rel', 3, ['ccomp', 'xcomp', 'csubj']], ['head', 2]], n: { 3: 'L\'infinitive est sujet d\'un verbe passif : `csubj:pass` (ACI-1). Sa tête est le prédicat *caecum* (COP-1).', 2: 'Sujet du prédicat de l\'infinitive (ACI-1, COP-1).', 4: '*fuisse* : `cop`.' }, r: 'ACI-1 COP-1' },
        { s: 'constat consto VERB 0 root; Marcum Marcus PROPN 3 nsubj; uenisse venio VERB 1 csubj', fr: 'Il est établi que Marcus est venu.', ask: [['rel', 3, ['ccomp', 'xcomp', 'csubj:pass']], ['lemme', 1]], n: { 3: 'Sujet d\'un impersonnel : `csubj` (ACI-1, IMP-1).', 1: 'Impersonnel dont la vedette du Vocabularium est à la 1re personne : *consto* (LV-1). Comparez *oportet*, vedette à la 3e personne.' }, r: 'ACI-1 IMP-1 LV-1' },
        { s: 'dico dico VERB 0 root; te tu PRON 3 nsubj; uenire venio VERB 1 ccomp', fr: 'Je dis que tu viens.', ask: [['err', 2, 1, 'obj']], e: 'Dans l\'infinitive, l\'accusatif est le sujet de l\'infinitif, `nsubj`, et non l\'objet du verbe principal (ACI-1).', r: 'ACI-1' },
      ]
    },
    {
      titre: 'xcomp : infinitif sans sujet propre',
      lecon: `- Un infinitif dont le sujet est **celui du verbe principal** (*possum*, *uolo* sans accusatif, *incipio*, *debeo*, *statuo*) est \`xcomp\` (ACI-2).
- **Verbes d'ordre** (ACI-3) : *cogo*, *prohibeo*, *doceo* → toujours \`obj\` + \`xcomp\` ; *iubeo*, *ueto*, *sino* → \`obj\` + \`xcomp\` si l'infinitif est actif, infinitive \`ccomp\` s'il est passif ou sans accusatif ; *uolo*, *cupio*, *patior*, *impero* + accusatif → infinitive \`ccomp\` (sans accusatif et avec le même sujet : \`xcomp\`, ACI-2). **Test** : le verbe a-t-il un sens avec l'accusatif seul (*cogo te*) ? Alors \`obj\` + \`xcomp\`.
- **Nominatif + infinitif** (*dicitur uenisse*, *uidetur fecisse*) : le nominatif est sujet du verbe principal (\`nsubj:pass\` de *dicitur*, \`nsubj\` de *uidetur*), et l'infinitif est \`xcomp\` (ACI-4).`,
      ex: [
        { s: 'Marcus Marcus PROPN 3 nsubj; ire eo VERB 3 xcomp; potest possum VERB 0 root', fr: 'Marcus peut partir.', ask: [['rel', 2, ['ccomp', 'obj', 'csubj']], ['upos', 3]], n: { 2: 'Infinitif sans sujet propre, de même sujet que *potest* : `xcomp` (ACI-2).', 3: '*possum* est un verbe plein : `VERB` (COP-4).' }, r: 'ACI-2' },
        { s: 'Caesar Caesar PROPN 5 nsubj; eos is DET 5 obj; castra castra NOUN 4 obj; munire munio VERB 5 xcomp; iubet jubeo VERB 0 root', fr: 'César leur ordonne de fortifier le camp.', ask: [['rel', 2, ['nsubj', 'iobj', 'obl:arg']], ['rel', 4, ['ccomp', 'advcl', 'obj']]], n: { 2: '*iubeo* + infinitif actif : l\'accusatif est le destinataire de l\'ordre, `obj` (ACI-3).', 4: 'L\'infinitif : `xcomp` (ACI-3).', 3: 'L\'objet de l\'infinitif dépend de lui.', 5: '*j* consonantique : *jubeo*.' }, r: 'ACI-3' },
        { s: 'pontem pons NOUN 2 nsubj:pass; rescindi rescindo VERB 3 ccomp; iubet jubeo VERB 0 root', fr: 'Il ordonne que le pont soit coupé.', ask: [['rel', 1, ['obj', 'nsubj', 'obl']], ['rel', 2, ['xcomp', 'csubj', 'advcl']]], n: { 1: 'Infinitif passif après *iubeo* : c\'est une infinitive ; l\'accusatif en est le sujet, `nsubj:pass` (ACI-3, ACI-1).', 2: 'Infinitive objet : `ccomp`.' }, r: 'ACI-3 ACI-1' },
        { s: 'uolo volo VERB 0 root; te tu PRON 3 nsubj; uenire venio VERB 1 ccomp', fr: 'Je veux que tu viennes.', ask: [['rel', 2, ['obj', 'iobj', 'obl']], ['rel', 3, ['xcomp', 'csubj', 'advcl']]], n: { 2: '*uolo te* n\'a pas de sens seul : infinitive, *te* est `nsubj` de l\'infinitif (ACI-3, test).', 3: '`ccomp` (ACI-3).' }, r: 'ACI-3' },
        { s: 'cogo cogo VERB 0 root; te tu PRON 1 obj; abire abeo VERB 1 xcomp', fr: 'Je te force à partir.', ask: ['arbre'], n: { 2: '*cogo* : toujours `obj` + `xcomp` (ACI-3).' }, r: 'ACI-3' },
        { s: 'Marcus Marcus PROPN 3 nsubj:pass; uenisse venio VERB 3 xcomp; dicitur dico VERB 0 root', fr: 'On dit que Marcus est venu.', ask: [['rel', 1, ['nsubj', 'obj']], ['head', 1]], n: { 1: 'Nominatif + infinitif : le nominatif est sujet de *dicitur*, `nsubj:pass` (ACI-4).', 2: 'L\'infinitif est `xcomp` (ACI-4).' }, r: 'ACI-4' },
        { s: 'Marcus Marcus PROPN 3 nsubj; legisse lego VERB 3 xcomp; uidetur videor VERB 0 root', fr: 'Marcus semble avoir lu.', ask: [['rel', 1, ['nsubj:pass', 'obj']], ['rel', 2]], n: { 1: 'Sujet de *uidetur* : `nsubj` (ACI-4).', 2: '`xcomp` (ACI-4).' }, r: 'ACI-4' },
        { s: 'Caesar Caesar PROPN 5 nsubj; eos is DET 5 obj; castra castra NOUN 4 obj; munire munio VERB 5 xcomp; iubet jubeo VERB 0 root', fr: 'César leur ordonne de fortifier le camp.', ask: [['err', 2, 4, 'nsubj']], e: 'Avec *iubeo* et un infinitif actif, l\'accusatif est le destinataire de l\'ordre : `obj` de *iubet*, et l\'infinitif est `xcomp` (ACI-3).', r: 'ACI-3' },
        { t: 'tri', q: 'L\'infinitif est-il `ccomp` (infinitive) ou `xcomp` ?', cats: ['`ccomp`', '`xcomp`'], l: [['dico te *uenire*', 0], ['possum *ire*', 1], ['cogo te *abire*', 1], ['uolo te *uenire*', 0], ['iubet eos castra *munire*', 1], ['pontem *rescindi* iubet', 0], ['Marcus *uenisse* dicitur', 1], ['puto urbem captam *esse* → *captam*', 0], ['incipit *scribere*', 1], ['prohibet eos *exire*', 1]], e: '`xcomp` : l\'infinitif n\'a pas de sujet propre ; il partage celui du verbe ou son objet (ACI-2, ACI-3, ACI-4). `ccomp` : vraie infinitive, avec son sujet à l\'accusatif (ACI-1).', r: 'ACI-1 ACI-2 ACI-3 ACI-4' },
      ]
    },
    {
      titre: 'Verbes impersonnels',
      lecon: `- La proposition qui accompagne un **impersonnel** (*oportet*, *licet*, *placet*, *constat*, *accidit*, *interest*, *necesse est*) est son **sujet** : \`csubj\` (IMP-1).
- *te oportet ire* : *te* est \`nsubj\` de *ire*, qui est \`csubj\` d'*oportet*. Le datif de *licet*, *placet* (*licet mihi*) est \`obl:arg\` (IMP-2).
- **Sentiment** (*pudet*, *paenitet*, *taedet*) : la personne à l'accusatif est \`obj\`, la cause au génitif \`obl:arg\` (IMP-3).
- *interest* / *refert* : la personne (*mea*, génitif) est \`obl:arg\` ; la chose qui importe est \`csubj\` (IMP-4).
- **Passif impersonnel** (*pugnatum est*, *itur*) : participe tête, *est* \`aux:pass\`, **pas de sujet** (IMP-5).
- **Météorologiques** (*pluit*) : d'ordinaire pas de sujet (mais *pluit nimbus* : \`nsubj\`) ; \`expl\` n'est jamais employé (IMP-6).`,
      ex: [
        { s: 'te tu PRON 3 nsubj; oportet oportet VERB 0 root; ire eo VERB 2 csubj', fr: 'Il faut que tu partes.', ask: [['head', 1], ['rel', 1, ['obj', 'obl:arg', 'expl']]], n: { 1: 'L\'accusatif est le sujet de l\'infinitif (IMP-2).', 3: 'L\'infinitif est le sujet d\'*oportet* : `csubj` (IMP-1).' }, r: 'IMP-1 IMP-2' },
        { s: 'licet licet VERB 0 root; mihi ego PRON 1 obl:arg Case=Dat|Number=Sing|Person=1|PronType=Prs; abire abeo VERB 1 csubj', fr: 'Il m\'est permis de partir.', ask: [['rel', 2, ['obl', 'nsubj', 'iobj']], ['rel', 3, ['xcomp', 'ccomp', 'advcl']]], n: { 2: 'Datif de *licet* : `obl:arg` (IMP-2).', 3: 'Sujet de l\'impersonnel : `csubj` (IMP-1).' }, r: 'IMP-1 IMP-2' },
        { s: 'me ego PRON 3 obj; stultitiae stultitia NOUN 3 obl:arg; pudet pudeo VERB 0 root', fr: 'J\'ai honte de ma sottise.', ask: [['rel', 1, ['nsubj', 'obl:arg', 'expl']], ['rel', 2, ['nmod', 'obj', 'nsubj']]], n: { 1: 'La personne qui éprouve, à l\'accusatif : `obj` (IMP-3).', 2: 'La cause au génitif : `obl:arg` (IMP-3).' }, r: 'IMP-3' },
        { s: 'mea meus DET 2 obl:arg; interest interest VERB 0 root; te tu PRON 4 nsubj; uenire venio VERB 2 csubj', fr: 'Il m\'importe que tu viennes.', ask: [['upos', 1], ['rel', 1, ['det', 'nsubj', 'obl']]], n: { 1: 'Le possessif à l\'ablatif féminin reste `DET` ; il est `obl:arg` (IMP-4).', 4: 'La chose qui importe, une proposition : `csubj` (IMP-4).' }, r: 'IMP-4' },
        { s: 'acriter acriter ADV 2 advmod; pugnatum pugno VERB 0 root; est sum AUX 2 aux:pass', fr: 'On combattit avec acharnement.', ask: [['rel', 3, ['cop', 'aux', 'root']], ['head', 1]], n: { 3: 'Passif impersonnel : participe tête, *est* `aux:pass`, sans sujet (IMP-5).', 1: 'L\'adverbe de manière dépend du participe, tête de la proposition.' }, r: 'IMP-5' },
        { s: 'heri heri ADV 2 advmod:tmod; pluit pluo VERB 0 root', fr: 'Il a plu hier.', ask: [['head', 1]], n: { 1: 'Verbe météorologique sans sujet, ni explétif (IMP-6).' }, r: 'IMP-6' },
        { t: 'vf', q: 'Dans *pluit*, on ajoute un sujet explétif `expl`, comme le *il* du français.', a: false, e: 'Jamais : *pluit* seul n\'a pas de sujet, et `expl` n\'est pas employé en latin (IMP-6).', r: 'IMP-6' },
      ]
    },
    {
      titre: 'Complétives en ut / ne',
      lecon: `Une proposition en *ut*, *ne*, *ut non*, *quominus* au subjonctif, **argument** du verbe, est \`ccomp\` (\`csubj\` si elle est sujet, \`csubj:pass\` sujet d'un passif) ; *ut* / *ne* est \`SCONJ\` \`mark\` (UT-1). Verbes de demande, d'ordre, d'effort (*rogo*, *impero*, *curo*), de crainte (*timeo ne*), d'empêchement, de réalisation (*efficio ut*), impersonnels d'événement (*accidit ut* → \`csubj\`).

Avec *rogo te ut…*, la personne reste \`obj\` et la proposition est \`ccomp\` (DA-5).

Une finale ou consécutive **non requise** est \`advcl\` (UT-2, partie 14). Une proposition en *ut* qui complète un **nom** (*consilium ut…*) est \`acl\` (UT-3).`,
      ex: [
        { s: 'Caesar Caesar PROPN 2 nsubj; imperauit impero VERB 0 root; ut ut SCONJ 5 mark; milites miles NOUN 5 nsubj; pugnarent pugno VERB 2 ccomp', fr: 'César ordonna que les soldats combattent.', ask: [['rel', 5, ['advcl', 'xcomp', 'obj']], ['rel', 3, ['cc', 'advmod', 'case']]], n: { 5: 'Proposition exigée par un verbe d\'ordre : `ccomp` (UT-1).', 3: '*ut* : `SCONJ` `mark` du verbe de sa proposition (UT-1).' }, r: 'UT-1' },
        { s: 'timeo timeo VERB 0 root; ne ne SCONJ 4 mark; hostes hostis NOUN 4 nsubj; ueniant venio VERB 1 ccomp', fr: 'Je crains que les ennemis ne viennent.', ask: [['upos', 2], ['rel', 4, ['advcl', 'acl', 'obj']]], n: { 2: '*ne* complétif : `SCONJ` (UT-1).', 4: 'Verbe de crainte : `ccomp` (UT-1).' }, r: 'UT-1' },
        { s: 'accidit accido VERB 0 root; ut ut SCONJ 3 mark; abesset absum VERB 1 csubj', fr: 'Il se trouva qu\'il était absent.', ask: [['rel', 3, ['ccomp', 'advcl', 'nsubj']]], n: { 3: 'Sujet d\'un impersonnel d\'événement : `csubj` (UT-1, IMP-1).' }, r: 'UT-1 IMP-1' },
        { s: 'Marcus Marcus PROPN 3 nsubj; consilium consilium NOUN 3 obj; cepit capio VERB 0 root; ut ut SCONJ 5 mark; abiret abeo VERB 2 acl', fr: 'Marcus prit la décision de partir.', ask: [['head', 5], ['rel', 5, ['ccomp', 'advcl', 'xcomp']]], n: { 5: 'Proposition qui complète un nom : `acl` du nom (UT-3, CN-1).' }, r: 'UT-3 CN-1' },
      ]
    },
    {
      titre: 'Complétives en quod et quin',
      lecon: `- *quod* **objet** (après *gaudeo*, *doleo*, *laudo (te)*, *mitto*… ou, en latin tardif, *dico quod*) : \`ccomp\` ; *quod* est \`SCONJ\` \`mark\` (QQ-1).
- *quod* **sujet** (*accedit quod*, *fit quod*) : \`csubj\` (QQ-2).
- *quod* qui **développe un pronom** (*hoc… quod*) : \`acl\` du pronom, qui garde sa fonction (QQ-3).
- *quod* causal « parce que » : \`advcl\` (QQ-4, partie 14).
- *quin* après un verbe **nié** de doute (*non dubito quin*) : \`ccomp\` (QQ-5).
- *quod* a une fonction dans sa proposition (sujet, objet) ? C'est le **relatif** (QQ-6).`,
      ex: [
        { s: 'gaudeo gaudeo VERB 0 root; quod quod SCONJ 3 mark; uenisti venio VERB 1 ccomp', fr: 'Je me réjouis que tu sois venu.', ask: [['rel', 3, ['advcl', 'acl', 'obj']], ['upos', 2]], n: { 3: 'Après un verbe de sentiment, la proposition en *quod* est objet : `ccomp` (QQ-1).', 2: 'Conjonction : `SCONJ` `mark` (QQ-1, QQ-6).' }, r: 'QQ-1 QQ-6' },
        { s: 'accedit accedo VERB 0 root; quod quod SCONJ 4 mark; Marcus Marcus PROPN 4 nsubj; abest absum VERB 1 csubj', fr: 'À cela s\'ajoute que Marcus est absent.', ask: [['rel', 4, ['ccomp', 'advcl', 'nsubj']]], n: { 4: 'La proposition est le sujet d\'*accedit* : `csubj` (QQ-2).' }, r: 'QQ-2' },
        { s: 'hoc hic DET 2 obj; laudo laudo VERB 0 root; quod quod SCONJ 4 mark; uenisti venio VERB 1 acl', fr: 'Je loue ceci, que tu sois venu.', ask: [['head', 4], ['rel', 1, ['det', 'nsubj', 'expl']]], n: { 4: 'La proposition développe le pronom *hoc* : `acl` du pronom (QQ-3).', 1: 'Le pronom garde sa fonction : `obj` (QQ-3).' }, r: 'QQ-3' },
        { s: 'non non PART 2 advmod:neg; dubito dubito VERB 0 root; quin quin SCONJ 4 mark; uenturus venio VERB 2 ccomp; sit sum AUX 4 aux', fr: 'Je ne doute pas qu\'il viendra.', ask: [['rel', 4, ['advcl', 'acl', 'obj']], ['upos', 3]], n: { 4: 'Après un verbe nié de doute : `ccomp` (QQ-5).', 3: '*quin* subordonnant : `SCONJ` `mark`.', 5: 'Futur périphrastique : `aux` (COP-3).' }, r: 'QQ-5 COP-3' },
        { t: 'tri', q: 'Relation de la proposition en *quod* :', cats: ['`ccomp`', '`csubj`', '`acl`', '`advcl`'], l: [['gaudeo *quod uenisti*', 0], ['accedit *quod abest*', 1], ['hoc laudo *quod uenisti*', 2], ['abiit *quod aeger erat* « parce qu\'il était malade »', 3], ['doleo *quod abes*', 0], ['laudo te *quod uenisti*', 0], ['accidit *quod aberat* « il se trouva qu\'il était absent »', 1], ['ex eo *quod*… (« du fait que »)', 2]], e: 'Objet d\'un verbe de sentiment ou d\'éloge : `ccomp`, même si la personne est déjà objet (QQ-1). Sujet : `csubj` (QQ-2). Développe un pronom : `acl` (QQ-3). Cause : `advcl` (QQ-4).', r: 'QQ-1 QQ-2 QQ-3 QQ-4' },
      ]
    },
    {
      titre: 'Propositions compléments de nom et d\'adjectif',
      lecon: `- Une proposition qui complète un **nom** est \`acl\`, quel que soit son type (infinitive, *ut*, *quod*, interrogative) ; sa structure interne ne change pas (CN-1). **Test** : peut-elle se rattacher au verbe sans changer le sens ? Si non, elle complète le nom.
- Une proposition qui complète un **adjectif** : \`xcomp\` si c'est un infinitif sans sujet propre (*paratus pugnare*) ; \`ccomp\` si elle a son sujet ou un subordonnant (*certus eum uenturum esse*) (CN-2).
- Si le nom ou l'adjectif est le **prédicat de *sum*** et que la proposition est son sujet (*facile est uincere*), c'est \`csubj\` (CN-4, partie 5).`,
      ex: [
        { s: 'nuntium nuntius NOUN 4 obj; Caesarem Caesar PROPN 3 nsubj; uenisse venio VERB 1 acl; accepi accipio VERB 0 root', fr: 'J\'ai reçu la nouvelle que César était venu.', ask: [['head', 3], ['rel', 3, ['ccomp', 'xcomp', 'nmod']]], n: { 3: '*accepi Caesarem uenisse* changerait le sens : l\'infinitive complète le nom, `acl` (CN-1).' }, r: 'CN-1' },
        { s: 'milites miles NOUN 2 nsubj; parati paratus ADJ 0 root; sunt sum AUX 2 cop; pugnare pugno VERB 2 xcomp', fr: 'Les soldats sont prêts à combattre.', ask: [['rel', 4, ['csubj', 'ccomp', 'acl']], ['head', 4]], n: { 4: 'Infinitif sans sujet propre, de même sujet que l\'adjectif : `xcomp` de l\'adjectif (CN-2). Ce n\'est pas `csubj` : *parati* a déjà son sujet *milites* (CN-4).' }, r: 'CN-2 CN-4' },
        { s: 'certus certus ADJ 0 root; sum sum AUX 1 cop; eum is DET 4 nsubj; uenturum venio VERB 1 ccomp; esse sum AUX 4 aux', fr: 'Je suis certain qu\'il viendra.', ask: [['rel', 4, ['xcomp', 'csubj', 'acl']]], n: { 4: 'La proposition a son propre sujet : `ccomp` de l\'adjectif (CN-2).' }, r: 'CN-2' },
      ]
    }
  ]
});
