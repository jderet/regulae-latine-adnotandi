/* Partie 10 : prédicats secondaires et attributs de l'objet. */
EXERCITIA.part({
  id: 'attr', num: 10, titre: 'Prédicats secondaires et attributs',
  resume: 'advcl:pred (laetus uenit), xcomp de l\'objet (te felicem puto), nom accordé à un pronom, verbes d\'opinion avec et sans esse.',
  regles: ['PRD-1…3', 'OC-1…5', 'NOM-5'],
  intro: `Un adjectif ou un nom qui dit quelque chose d'un participant, sans en être l'épithète, est un **prédicat**. S'il est **libre** (on peut le supprimer sans changer le sens du verbe), c'est \`advcl:pred\` du verbe. S'il est **exigé** par le verbe (*fio*, *reddo*, *creo*, *puto*), c'est \`xcomp\`.`,
  sections: [
    {
      titre: 'Le prédicat secondaire : advcl:pred',
      lecon: `Un adjectif, un nom ou un quantifiant qui dit **l'état de son référent pendant l'action** dépend du **verbe** en \`advcl:pred\`, jamais du nom (PRD-1) : *laetus uenit*, *primus uenit*, *eos omnes uicit*.

**Tests** :
1. On peut paraphraser « et il était … à ce moment » ? Prédicat secondaire. L'adjectif **identifie** le référent ? Épithète, \`amod\`.
2. Un adjectif accordé est un prédicat **même si le français le rend par un adverbe** (*laetus* « joyeusement »).
3. Un nom **borné au temps de l'action** (*consul* « quand j'étais consul ») est \`advcl:pred\` ; un nom qui identifie le référent de façon permanente est \`appos\`.

Un nom accordé avec un **pronom personnel** (*nos consules*) suit la même alternative : \`appos\` s'il identifie, \`advcl:pred\` s'il est borné à l'action. Avec un sujet non exprimé (*Themistocles ueni*), le nom est \`nsubj\` (NOM-5).`,
      ex: [
        { s: 'Marcus Marcus PROPN 3 nsubj; laetus laetus ADJ 3 advcl:pred; uenit venio VERB 0 root', fr: 'Marcus arrive joyeux.', ask: [['rel', 2, ['amod', 'advmod', 'xcomp']], ['head', 2]], n: { 2: 'État du sujet pendant l\'action : prédicat secondaire, `advcl:pred` du verbe, jamais du nom (PRD-1).' }, r: 'PRD-1' },
        { s: 'Marcus Marcus PROPN 3 nsubj; primus primus ADJ 3 advcl:pred; uenit venio VERB 0 root', fr: 'Marcus est arrivé le premier.', ask: [['rel', 2, ['amod', 'advmod', 'nummod']], ['lemme', 2]], n: { 2: '« Le premier à arriver » : prédicat secondaire (PRD-1). Lemme *primus*, qui garde son propre lemme (LJ-3).' }, r: 'PRD-1 LJ-3' },
        { s: 'Caesar Caesar PROPN 4 nsubj; eos is DET 4 obj; omnes omnis DET 4 advcl:pred; uicit vinco VERB 0 root', fr: 'César les vainquit tous.', ask: [['head', 3], ['rel', 3, ['det', 'amod', 'nmod']]], n: { 3: 'Le quantifiant flottant dit l\'état de l\'objet pendant l\'action : `advcl:pred` du verbe (PRD-1).' }, r: 'PRD-1' },
        { s: 'miles miles NOUN 3 nsubj; fortis fortis ADJ 1 amod; pugnat pugno VERB 0 root', fr: 'Le soldat courageux combat.', ask: [['rel', 2, ['advcl:pred', 'xcomp', 'advmod']]], n: { 2: 'D\'après la traduction, l\'adjectif identifie le soldat (« celui qui est courageux ») : épithète, `amod` (PRD-1, test 1).' }, r: 'PRD-1' },
        { s: 'nos nos PRON 4 nsubj; consules consul NOUN 4 advcl:pred; hoc hic DET 4 obj; fecimus facio VERB 0 root', fr: 'Nous avons fait cela en tant que consuls.', ask: [['rel', 2, ['appos', 'nsubj', 'xcomp']], ['head', 2]], n: { 2: 'Borné au temps de l\'action (« en tant que consuls ») : `advcl:pred` du verbe (NOM-5, PRD-1).' }, r: 'NOM-5 PRD-1' },
        { s: 'ego ego PRON 4 nsubj; Marcus Marcus PROPN 1 appos; haec hic DET 4 obj; scripsi scribo VERB 0 root', fr: 'Moi, Marcus, j\'ai écrit ceci.', ask: [['rel', 2, ['advcl:pred', 'nsubj', 'flat:name']]], n: { 2: 'Le nom identifie le référent du pronom : `appos` (NOM-5).' }, r: 'NOM-5' },
        { s: 'Themistocles Themistocles PROPN 2 nsubj; ueni venio VERB 0 root', fr: 'Moi, Thémistocle, je suis venu.', ask: [['rel', 1, ['appos', 'advcl:pred', 'vocative']]], n: { 1: 'Le sujet n\'est pas exprimé par un pronom : le nom au nominatif est `nsubj` (NOM-5).' }, r: 'NOM-5' },
        { s: 'Marcus Marcus PROPN 3 nsubj; laetus laetus ADJ 3 advcl:pred; uenit venio VERB 0 root', fr: 'Marcus arrive joyeux.', ask: [['err', 2, 1, 'amod']], e: 'Le prédicat secondaire ne dépend jamais du nom : `advcl:pred` du verbe (PRD-1).', r: 'PRD-1' },
      ]
    },
    {
      titre: 'L\'attribut de l\'objet : xcomp',
      lecon: `Avec les verbes qui signifient **faire, rendre, élire, désigner, estimer, appeler** (*facio*, *reddo*, *creo*, *puto*, *existimo*, *habeo*, *appello*, *uoco*), l'objet est \`obj\` et le second accusatif, qui dit ce qu'est ou devient l'objet, est \`xcomp\` du verbe (OC-1, PRD-3). Il n'est **jamais** \`advcl:pred\` (OC-2).

- Au **passif**, l'objet devient \`nsubj:pass\` et l'attribut reste \`xcomp\` (OC-3).
- Introduit par ***pro*** ou *tamquam* (*pro hoste habere*), l'attribut est encore \`xcomp\`, *pro* son \`case\` (OC-5).
- **Verbes d'opinion** (OC-4) : *te felicem puto* → \`obj\` + \`xcomp\` ; *te felicem **esse** puto* → infinitive : *felicem* tête et \`ccomp\`, *te* \`nsubj\`, *esse* \`cop\` ; *urbem captam puto* → \`obj\` + \`xcomp\`.

**Test** : si l'on supprime le second accusatif, le verbe change-t-il de sens (*reddo* « rendre » → « restituer ») ? Alors \`xcomp\`. Sinon, prédicat libre.`,
      ex: [
        { s: 'te tu PRON 3 obj; felicem felix ADJ 3 xcomp; puto puto VERB 0 root', fr: 'Je te crois heureux.', ask: [['rel', 2, ['advcl:pred', 'amod', 'ccomp']], ['rel', 1]], n: { 2: 'Attribut de l\'objet avec un verbe d\'opinion, sans *esse* : `xcomp` (OC-1, OC-4).', 1: 'L\'objet : `obj`.' }, r: 'OC-1 OC-4' },
        { s: 'te tu PRON 2 nsubj; felicem felix ADJ 4 ccomp; esse sum AUX 2 cop; puto puto VERB 0 root', fr: 'Je pense que tu es heureux.', ask: [['head', 1], ['rel', 2, ['xcomp', 'obj', 'advcl:pred']]], n: { 1: 'Avec *esse*, c\'est une infinitive : *te* est le sujet du prédicat *felicem* (OC-4, ACI-1).', 2: 'L\'attribut est tête de l\'infinitive, `ccomp` du verbe (OC-4).', 3: '*esse* : `cop` (COP-1).' }, r: 'OC-4 ACI-1' },
        { s: 'Caesar Caesar PROPN 4 nsubj; urbem urbs NOUN 4 obj; tutam tutus ADJ 4 xcomp; reddidit reddo VERB 0 root', fr: 'César a rendu la ville sûre.', ask: [['rel', 3, ['advcl:pred', 'amod', 'obj']]], n: { 3: 'Sans *tutam*, *reddidit* signifierait « restituer » : l\'attribut est exigé, `xcomp` — jamais `advcl:pred` (OC-1, OC-2).' }, r: 'OC-1 OC-2' },
        { s: 'Marcum Marcus PROPN 4 obj; pro pro ADP 3 case; hoste hostis NOUN 4 xcomp; habent habeo VERB 0 root', fr: 'Ils tiennent Marcus pour un ennemi.', ask: [['rel', 3, ['obl', 'nmod', 'advcl:pred']], ['head', 2]], n: { 3: 'Attribut introduit par *pro* : encore `xcomp` (OC-5).', 2: '*pro* est `case` de l\'attribut.' }, r: 'OC-5' },
        { s: 'Marcus Marcus PROPN 3 nsubj:pass; consul consul NOUN 3 xcomp; creatur creo VERB 0 root', fr: 'Marcus est élu consul.', ask: [['rel', 1, ['nsubj', 'obj']], ['rel', 2, ['nsubj:pass', 'obj', 'appos']]], n: { 1: 'Au passif, l\'ancien objet : `nsubj:pass` (OC-3).', 2: 'L\'attribut reste `xcomp` (OC-3).' }, r: 'OC-3' },
        { s: 'urbem urbs NOUN 3 obj; captam capio VERB 3 xcomp; puto puto VERB 0 root', fr: 'Je considère la ville comme prise.', ask: [['rel', 2, ['acl', 'ccomp', 'advcl:pred']], ['upos', 2]], n: { 2: 'Participe parfait passif sans *esse* avec un verbe d\'opinion : `obj` + `xcomp` (OC-4). Il reste `VERB`.' }, r: 'OC-4' },
        { s: 'Caesar Caesar PROPN 4 nsubj; urbem urbs NOUN 4 obj; tutam tutus ADJ 4 xcomp; reddidit reddo VERB 0 root', fr: 'César a rendu la ville sûre.', ask: [['err', 3, 2, 'amod']], e: '*tutam* ne qualifie pas la ville en dehors de l\'action : il dit ce que l\'action en fait. Attribut de l\'objet, `xcomp` du verbe (OC-1).', r: 'OC-1' },
        { t: 'tri', q: 'Relation de l\'adjectif ou du nom en italique :', cats: ['`xcomp`', '`advcl:pred`', '`amod`', '`ccomp`'], l: [['te *felicem* puto', 0], ['*laetus* uenit', 1], ['urbem *tutam* reddidit', 0], ['eum *consulem* creant', 0], ['miles *fortis* (« le soldat courageux ») pugnat', 2], ['*primus* uenit', 1], ['te *felicem* esse puto', 3], ['Marcus consul *fit* → *consul*', 0], ['Cato *senex* didicit', 1], ['Marcum pro *hoste* habent', 0]], e: 'Exigé par le verbe (faire, rendre, élire, estimer, devenir) : `xcomp` (OC-1, PRD-2). Libre, borné à l\'action : `advcl:pred` (PRD-1). Identifiant : `amod`. Tête d\'une infinitive avec *esse* : `ccomp` (OC-4).', r: 'OC-1 OC-4 PRD-1 PRD-2' },
        { t: 'vf', q: 'Avec *reddo*, *praesto* et *habeo*, l\'attribut de l\'objet peut être `advcl:pred`.', a: false, e: 'Jamais : l\'attribut de l\'objet est toujours `xcomp` (OC-2).', r: 'OC-2' },
      ]
    }
  ]
});
