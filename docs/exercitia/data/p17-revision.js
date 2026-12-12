/* Partie 17 : révision générale. */
EXERCITIA.part({
  id: 'revision', num: 17, titre: 'Révision : annoter des phrases entières',
  resume: 'Arbres complets avec catégories, puis chasse aux erreurs sur des phrases qui mêlent toutes les règles.',
  regles: ['GEN-1…8', 'toutes les fiches'],
  intro: `Dernière étape : annoter seul des phrases entières, comme dans un vrai corpus. Pour chaque mot, choisissez la catégorie, la tête et la relation. Les phrases mêlent les phénomènes des parties précédentes ; les notes renvoient à la règle en cause.`,
  sections: [
    {
      titre: 'Arbres complets : la proposition',
      lecon: `Méthode conseillée, mot par mot :

1. Trouvez le **prédicat** : le verbe, ou l'attribut si le verbe est *sum* (COP-1).
2. Rattachez les **arguments** (\`nsubj\`, \`obj\`, \`obl:arg\`, \`xcomp\`), puis les **circonstants** (\`obl\`, \`obl:lmod\`, \`advmod\`…).
3. Rattachez à chaque nom ses **dépendants** (\`det\`, \`amod\`, \`nmod\`, \`case\`).
4. Vérifiez qu'il n'y a qu'**une racine** et que chaque mot a une tête.`,
      ex: [
        { s: 'pueri puer NOUN 5 nsubj; in in ADP 3 case; horto hortus NOUN 5 obl:lmod; laeti laetus ADJ 5 advcl:pred; ludunt ludo VERB 0 root', fr: 'Les enfants jouent joyeusement dans le jardin.', ask: ['arbre+upos'], n: { 3: 'Lieu au sens propre : `obl:lmod` (LT-1).', 4: 'Prédicat secondaire : `advcl:pred` du verbe (PRD-1).' }, r: 'LT-1 PRD-1' },
        { s: 'Caesar Caesar PROPN 5 nsubj; milites miles NOUN 3 obj; hortatus hortor VERB 5 advcl:pred; castra castra NOUN 5 obj; mouit moveo VERB 0 root', fr: 'Après avoir exhorté ses soldats, César leva le camp.', ask: ['arbre+upos'], n: { 3: 'Participe apposé : `advcl:pred` du verbe principal (PTC-2).', 2: 'Objet du participe.' }, r: 'PTC-2' },
        { s: 'nemo nemo PRON 3 nsubj; tam tam ADV 3 advmod; fortis fortis ADJ 0 root; est sum AUX 3 cop; quam quam SCONJ 6 mark; Marcus Marcus PROPN 3 obl:cmp', fr: 'Personne n\'est aussi courageux que Marcus.', ask: ['arbre+upos'], n: { 3: 'L\'adjectif prédicat est tête (COP-1).', 6: 'Terme de comparaison sans verbe : `obl:cmp` du mot gradué (COR-4).', 5: '*quam* dépend du second terme (CMP-1).' }, r: 'COP-1 COR-4 CMP-1' },
      ]
    },
    {
      titre: 'Arbres complets : la phrase complexe',
      lecon: `Pour une phrase complexe, annotez d'abord chaque proposition comme une phrase simple, puis rattachez la tête de chaque subordonnée :

- argument du verbe → \`ccomp\` / \`csubj\` / \`xcomp\` (parties 12) ;
- complément d'un nom → \`acl\` ou \`acl:relcl\` (parties 12, 13) ;
- circonstant → \`advcl\` et ses sous-types (parties 11, 14).

Le subordonnant (\`mark\`) dépend toujours du prédicat de **sa** proposition.`,
      ex: [
        { s: 'puer puer NOUN 5 nsubj; quem qui PRON 4 obj; heri heri ADV 4 advmod:tmod; uidi video VERB 1 acl:relcl; filius filius NOUN 0 root; consulis consul NOUN 5 nmod; est sum AUX 5 cop', fr: 'L\'enfant que j\'ai vu hier est le fils du consul.', ask: ['arbre+upos'], n: { 4: 'Relative : `acl:relcl` de l\'antécédent (REL-1).', 5: 'Le nom prédicat est la tête (COP-1).', 3: 'Adverbe de temps : `advmod:tmod` (LT-3).' }, r: 'REL-1 COP-1' },
        { s: 'Caesar Caesar PROPN 4 nsubj; pontem pons NOUN 4 obj; faciendum facio VERB 4 xcomp; curauit curo VERB 0 root; ut ut SCONJ 7 mark; exercitum exercitus NOUN 7 obj; traduceret traduco VERB 4 advcl', fr: 'César fit construire un pont pour faire passer l\'armée.', ask: ['arbre+upos'], n: { 3: '*curo* + adjectif verbal : `xcomp`, et le nom est `obj` du verbe (GER-4).', 7: 'Finale non requise : `advcl` (UT-2).' }, r: 'GER-4 UT-2' },
        { s: 'non non PART 2 advmod:neg; dubito dubito VERB 0 root; quin quin SCONJ 5 mark; Marcus Marcus PROPN 5 nsubj; redeat redeo VERB 2 ccomp', fr: 'Je ne doute pas que Marcus revienne.', ask: ['arbre+upos'], n: { 5: 'Après un verbe nié de doute : `ccomp` (QQ-5).' }, r: 'QQ-5 NEG-2' },
        { s: 'milites miles NOUN 8 nsubj; qui qui PRON 4 nsubj; in in ADP 4 case; castris castra NOUN 1 acl:relcl; erant sum AUX 4 cop; magna magnus ADJ 7 amod; uoce vox NOUN 8 obl; clamabant clamo VERB 0 root', fr: 'Les soldats qui étaient dans le camp criaient d\'une voix forte.', ask: ['arbre+upos'], n: { 4: 'Dans la relative, le lieu prédicat de *sum* est tête ; la relative est `acl:relcl` (LT-6, REL-1).', 7: 'Manière : `obl` (GEN-5).' }, r: 'LT-6 REL-1' },
      ]
    },
    {
      titre: 'Repérer l\'erreur',
      lecon: `Dans chaque arbre, **une** arête est fausse. Cliquez sur le mot mal annoté, puis expliquez la règle en cause avant de lire la correction.`,
      ex: [
        { s: 'puer puer NOUN 5 nsubj; quem qui PRON 4 obj; heri heri ADV 4 advmod:tmod; uidi video VERB 1 acl:relcl; filius filius NOUN 0 root; consulis consul NOUN 5 nmod; est sum AUX 5 cop', fr: 'L\'enfant que j\'ai vu hier est le fils du consul.', ask: [['err', 1, 7, 'nsubj']], e: 'Le sujet dépend du prédicat nominal *filius*, et non de la copule (COP-1).', r: 'COP-1' },
        { s: 'Marcus Marcus PROPN 2 nsubj; dixit dico VERB 0 root; se sui PRON 5 nsubj; librum liber NOUN 5 obj; legisse lego VERB 2 ccomp', fr: 'Marcus a dit qu\'il avait lu le livre.', ask: [['err', 3, 2, 'obj']], e: 'Le réfléchi est le sujet de l\'infinitive (`nsubj` de *legisse*), et non l\'objet de *dixit* (ACI-1, IMP-7).', r: 'ACI-1 IMP-7' },
        { s: 'nemo nemo PRON 3 nsubj; tam tam ADV 3 advmod; fortis fortis ADJ 0 root; est sum AUX 3 cop; quam quam SCONJ 6 mark; Marcus Marcus PROPN 3 obl:cmp', fr: 'Personne n\'est aussi courageux que Marcus.', ask: [['err', 5, 3, 'mark']], e: '*quam* dépend du second terme de la comparaison, *Marcus* (CMP-1).', r: 'CMP-1' },
        { s: 'milites miles NOUN 8 nsubj; qui qui PRON 4 nsubj; in in ADP 4 case; castris castra NOUN 1 acl:relcl; erant sum AUX 4 cop; magna magnus ADJ 7 amod; uoce vox NOUN 8 obl; clamabant clamo VERB 0 root', fr: 'Les soldats qui étaient dans le camp criaient d\'une voix forte.', ask: [['err', 4, 8, 'obl:lmod']], e: '*in castris* est le prédicat de la relative (*qui in castris erant*) : il en est la tête, et la relative dépend de son antécédent en `acl:relcl` (LT-6, REL-1).', r: 'LT-6 REL-1' },
        { s: 'cum cum SCONJ 3 mark; hostes hostis NOUN 3 nsubj; appropinquarent appropinquo VERB 7 advcl; Caesar Caesar PROPN 7 nsubj; legatos legatus NOUN 7 obj; Romam Roma PROPN 7 obl:lmod; misit mitto VERB 0 root', fr: 'Comme les ennemis approchaient, César envoya des ambassadeurs à Rome.', ask: [['err', 6, 7, 'obj']], e: 'La direction n\'est jamais `obj`, même à l\'accusatif sans préposition : `obl:lmod` (LT-5).', r: 'LT-5' },
        { s: 'Caesar Caesar PROPN 4 nsubj; pontem pons NOUN 4 obj; faciendum facio VERB 4 xcomp; curauit curo VERB 0 root; ut ut SCONJ 7 mark; exercitum exercitus NOUN 7 obj; traduceret traduco VERB 4 advcl', fr: 'César fit construire un pont pour faire passer l\'armée.', ask: [['err', 5, 4, 'mark']], e: 'Le subordonnant dépend du prédicat de **sa** proposition, *traduceret* (CIR-1).', r: 'CIR-1' },
      ]
    }
  ]
});
