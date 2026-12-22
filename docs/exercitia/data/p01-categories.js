/* Partie 1 : les catégories (UPOS). */
EXERCITIA.part({
  id: 'categories', num: 1, titre: 'Catégories (UPOS)',
  resume: 'Nom, adjectif, verbe, auxiliaire ; déterminant ou pronom ; numéraux ; mots invariables ; mots substantivés.',
  regles: ['COP-1', 'COP-4', 'PTC-5', 'GER-1', 'SUP-1', 'DET-1…4', 'NUM-1…6', 'PRE-4', 'NEG-1', 'NEG-3', 'PAR-2', 'PAR-4', 'SUB-1…3'],
  intro: `La catégorie (colonne UPOS) **dépend du lemme, et non de l'emploi** (GEN-8, DET-1). Il y a deux exceptions : les mots qui sont tantôt préposition, tantôt adverbe (PRE-4), et les mots dont le dictionnaire a un article séparé pour un autre emploi (participe lexicalisé, adjectif substantivé). Cette partie passe en revue les classes où les treebanks divergent et où la norme a tranché.`,
  sections: [
    {
      titre: 'Nom, adjectif, verbe, auxiliaire',
      lecon: `- \`NOUN\` nom commun, \`PROPN\` nom propre (majuscule de l'édition et du Vocabularium), \`ADJ\` adjectif.
- **Seul *sum* est \`AUX\`**, qu'il soit copule, auxiliaire ou existentiel (COP-1, COP-2). *possum*, *fio*, *uideor* sont \`VERB\` (COP-4).
- Les **participes**, **gérondifs**, **adjectifs verbaux** et **supins** sont \`VERB\`, sous le lemme du verbe (PTC-5, GER-1, SUP-1).
- Exception : un participe **lexicalisé** (*doctus* « savant », *notus* « connu », *apertus* « franc ») de la liste fermée est \`ADJ\` sous son propre lemme, même avec *sum*, s'il n'a ni agent en *ab*, ni objet, ni complétive (PTC-5, LJ-5, LD-4).`,
      ex: [
        { s: 'Roma Roma PROPN 2 nsubj; urbs urbs NOUN 0 root; magna magnus ADJ 2 amod; est sum AUX 2 cop', fr: 'Rome est une grande ville.', ask: [['upos', 1], ['upos', 2]], n: { 4: '*sum* est toujours `AUX`, ici copule (COP-1).', 1: 'Nom propre : `PROPN` (majuscule de l\'édition et du Vocabularium).', 2: 'Nom commun : `NOUN`. Attribut de *sum*, il est ici la tête de la proposition (COP-1).', 3: 'Adjectif accordé : `ADJ`, `amod` de *urbs*.' }, r: 'COP-1' },
        { s: 'Marcus Marcus PROPN 3 nsubj; legere lego VERB 3 xcomp; potest possum VERB 0 root', fr: 'Marcus peut lire.', ask: [['upos', 3], ['lemme', 3]], n: { 3: '*possum* est un verbe plein, `VERB`, avec son propre lemme : seul *sum* est `AUX` (COP-4, LEM-2).' }, r: 'COP-4 LV-2' },
        { s: 'Marcus Marcus PROPN 3 nsubj; in in ADP 3 case; foro forum NOUN 0 root; fuit sum AUX 3 cop', fr: 'Marcus était au forum.', ask: [['upos', 4], ['head', 4]], n: { 4: 'Le parfait *fuit* a pour lemme *sum* et reste `AUX`. Le lieu est le prédicat, donc la tête (COP-1).' }, r: 'COP-1 LV-2' },
        { s: 'Marcus Marcus PROPN 2 nsubj; doctus doctus ADJ 0 root; est sum AUX 2 cop', fr: 'Marcus est savant.', ask: [['upos', 2], ['lemme', 2]], n: { 2: '*doctus* est `ADJ` par défaut dans la liste fermée, et rien ici ne le rend verbal (ni agent, ni objet) : `ADJ`, lemme *doctus* (PTC-5, LJ-5).' }, r: 'PTC-5 LJ-5' },
        { s: 'puer puer NOUN 5 nsubj:pass; a ab ADP 3 case; magistro magister NOUN 5 obl:agent; bene bene ADV 5 advmod; doctus doceo VERB 0 root; est sum AUX 5 aux:pass', fr: 'Le garçon a été bien instruit par son maître.', ask: [['upos', 5], ['lemme', 5]], n: { 5: 'Avec un agent (*a magistro*), *doctus* a sa valeur verbale : `VERB`, lemme *doceo*, et *est* est `aux:pass` (COP-3, test 1).' }, r: 'PTC-5 COP-3 LJ-5' },
        { s: 'ars ars NOUN 3 nsubj; scribendi scribo VERB 1 acl; difficilis difficilis ADJ 0 root; est sum AUX 3 cop', fr: 'L\'art d\'écrire est difficile.', ask: [['upos', 2], ['lemme', 2]], n: { 2: 'Le gérondif est `VERB`, sous le lemme du verbe (GER-1).' }, r: 'GER-1' },
        { s: 'legati legatus NOUN 2 nsubj; ueniunt venio VERB 0 root; pacem pax NOUN 4 obj; petitum peto VERB 2 advcl', fr: 'Les ambassadeurs viennent demander la paix.', ask: [['upos', 4], ['lemme', 4]], n: { 4: 'Le supin est `VERB`, sous le lemme du verbe, et non un nom (SUP-1).', 1: '*legatus* « ambassadeur » a un article de nom dans le Vocabularium : `NOUN` (SUB-1, LS-6).' }, r: 'SUP-1 SUB-1' },
        { s: 'puella puella NOUN 3 nsubj; ridens rideo VERB 3 advcl:pred; intrat intro VERB 0 root', fr: 'La jeune fille entre en riant.', ask: [['upos', 2]], n: { 2: 'Un participe est `VERB`, quel que soit son emploi (PTC-5).' }, r: 'PTC-5' },
        { t: 'tri', q: 'Classe chaque mot souligné selon sa catégorie.', cats: ['`VERB`', '`AUX`', '`ADJ`'], l: [['*erat* (*Caesar consul erat*)', 1], ['*potuit* (*uenire potuit*)', 0], ['*fit* (*Marcus consul fit*)', 0], ['*laudandus* (*puer laudandus est*)', 0], ['*notus* « connu de tous », sans complément', 2], ['*fore* (*dixit id fore*)', 1], ['*uidetur* (*bonus uidetur*)', 0], ['*amatus* (*a patre amatus*)', 0]], e: 'Seul *sum* (et toutes ses formes, *fore* compris) est `AUX`. Participes et adjectifs verbaux sont `VERB`, sauf le participe lexicalisé employé comme adjectif.', r: 'COP-1 COP-4 PTC-5' },
        { t: 'vf', q: '*uideor* « sembler » est un auxiliaire (`AUX`) quand il a un attribut.', a: false, e: 'Seul *sum* est copule et `AUX`. *uideor* est un verbe plein, tête de sa proposition, et son attribut est `xcomp` (COP-4).', r: 'COP-4' },
      ]
    },
    {
      titre: 'Déterminant ou pronom ?',
      lecon: `La catégorie dépend du **lemme** (DET-1) :

- **\`DET\`**, seuls ou avec un nom : *hic*, *iste*, *ille*, *is*, *idem*, *ipse* ; *alius*, *alter*, *uterque*, *neuter*, *ullus*, *nullus*, *solus*, *totus* ; *omnis*, *cunctus*, *ceterus*, *reliquus*, *multus*, *paucus*, *aliquot*, *complures* ; *talis*, *tantus*, *qualis*, *quantus*, *tot*, *quot* ; les possessifs *meus*, *tuus*, *suus*, *noster*, *uester*.
- **\`PRON\`**, toujours seuls : *ego*, *tu*, *nos*, *uos*, *sui* ; *nihil* (DET-2).
- **Interrogatif, relatif et indéfinis en *qu-*** (*quis*, *qui*, *aliquis*, *quispiam*, *quidam*, *quisque*, *unusquisque*, *quilibet*, *quiuis*, *quisquis*, *quisquam*, ainsi que *nemo* : DET-3) : la catégorie suit l'emploi, \`PRON\` seul (*quiddam*), \`DET\` épithète d'un nom (*quidam homo*) ; le lemme suit le mot, quelle que soit la forme. Interrogatif et indéfini après *si* → *quis* (*quis homo ?*, *qui uir ?*, *qui uocat ?*) ; *aliquis* (*aliqua res*) ; relatif → *qui* (*quae res*, *quo die*).
- *unus* : \`NUM\` (DET-4).

Relation (DET-5) : un \`DET\` épithète d'un nom est \`det\` ; employé seul, il prend la relation de sa fonction (\`nsubj\`, \`obj\`…).`,
      ex: [
        { s: 'ille ille DET 2 det; uir vir NOUN 3 nsubj; uenit venio VERB 0 root', fr: 'Cet homme-là vient.', ask: [['upos', 1], ['rel', 1]], e: '*ille* est dans la liste des déterminants (DET-1) ; accordé à un nom, il en dépend en `det` (DET-5).', r: 'DET-1 DET-5' },
        { s: 'ille ille DET 2 nsubj; uenit venio VERB 0 root', fr: 'Celui-là vient.', ask: [['upos', 1], ['rel', 1, ['det', 'nmod', 'obj']]], n: { 1: 'Même seul, *ille* reste `DET` (la catégorie suit le lemme) ; sa relation est celle de sa fonction : sujet (DET-1, DET-5).' }, r: 'DET-1 DET-5' },
        { s: 'omnes omnis DET 2 nsubj; uenerunt venio VERB 0 root', fr: 'Tous sont venus.', ask: [['upos', 1], ['lemme', 1]], n: { 1: 'Pluriel pronominal : `DET`, sous *omnis*, jamais `NOUN` (SUB-3).' }, r: 'SUB-3 DET-1' },
        { s: 'ego ego PRON 3 nsubj; te tu PRON 3 obj; uideo video VERB 0 root', fr: 'Moi, je te vois.', ask: [['upos', 2], ['lemme', 2]], e: 'Pronom personnel : `PRON` (DET-2). Toutes les formes de « tu » (*tui*, *tibi*, *te*) ont le lemme *tu* (LP-2).', r: 'DET-2 LP-2' },
        { s: 'nullus nullus DET 2 det; miles miles NOUN 3 nsubj; fugit fugio VERB 0 root', fr: 'Aucun soldat ne fuit.', ask: [['upos', 1], ['rel', 1]], e: '*nullus* est un déterminant (`DET`, avec `PronType=Neg`), `det` de son nom (DET-1, NEG-6).', r: 'DET-1 NEG-6' },
        { s: 'quae quis DET 2 det; res res NOUN 4 nsubj; te tu PRON 4 obj; mouet moveo VERB 0 root', fr: 'Quelle affaire t\'émeut ?', ask: [['upos', 1], ['lemme', 1]], n: { 1: 'Interrogatif accordé à un nom : `DET`, relation `det`. Le lemme est celui du mot interrogatif, *quis*, même si la forme *quae* est aussi celle du relatif (DET-3, LP-5).' }, r: 'DET-3 LP-5' },
        { s: 'quis quis DET 2 det; homo homo NOUN 3 nsubj; uenit venio VERB 0 root', fr: 'Quel homme vient ?', ask: [['upos', 1], ['lemme', 1]], n: { 1: 'Accordé à un nom, l\'interrogatif est `DET`. La forme *quis* (au lieu de *qui*) ne change ni la catégorie ni le lemme : Pinkster note que *quis* et *qui* sont « en pratique mal distingués » au nominatif masculin (§ 11.28) (DET-3, LP-5).' }, r: 'DET-3 LP-5' },
        { s: 'qui quis DET 2 det; uir vir NOUN 3 nsubj; uenit venio VERB 0 root', fr: 'Quel homme vient ?', ask: [['upos', 1], ['lemme', 1]], n: { 1: 'Même analyse que *quis homo ?* : `DET`, lemme *quis*. *qui* et *quis* sont deux formes du même interrogatif (Pinkster § 3.8) (DET-3, LP-5).' }, r: 'DET-3 LP-5' },
        { s: 'qui quis PRON 2 nsubj; uocat voco VERB 0 root', fr: 'Qui appelle ?', ask: [['upos', 1], ['lemme', 1]], n: { 1: 'Forme du déterminant, emploi du pronom (Pinkster § 11.160) : employé seul, l\'interrogatif est `PRON` ; son lemme reste *quis* (DET-3, LP-5).' }, r: 'DET-3 LP-5' },
        { s: 'quo qui DET 2 det; die dies NOUN 3 obl:tmod; profectus proficiscor VERB 0 root; est sum AUX 3 aux', fr: 'Ce jour-là, il partit.', ask: [['upos', 1], ['lemme', 1]], n: { 1: 'Relatif de liaison accordé à un nom : `DET`, mais lemme *qui*, car c\'est le relatif, un autre mot que l\'interrogatif (DET-3, REL-4).' }, r: 'DET-3 REL-4' },
        { t: 'tri', q: 'Lemme du mot en *qu-* (DET-3, LP-5) :', cats: ['*quis*', '*qui*'], l: [['*quis homo ?*', 0], ['*qui uir ?*', 0], ['*qui uocat ?*', 0], ['*quod facinus ?*', 0], ['*si qua res*', 0], ['*quae res* (relatif)', 1], ['*quo die* (relatif)', 1], ['*cuius filius uenit* (relatif)', 1]], e: 'Le lemme suit le mot, non la forme : l\'interrogatif et l\'indéfini après *si* sont *quis*, quelle que soit leur forme ; le relatif est *qui*.', r: 'DET-3 LP-5' },
        { s: 'liber liber NOUN 4 nsubj; quem qui PRON 3 obj; legis lego VERB 1 acl:relcl; bonus bonus ADJ 0 root; est sum AUX 4 cop', fr: 'Le livre que tu lis est bon.', ask: [['upos', 2], ['rel', 2]], n: { 2: 'Pronom relatif : `PRON`, lemme *qui* ; il garde sa fonction dans la relative, ici objet de *legis* (REL-3).' }, r: 'DET-3 REL-3' },
        { s: 'puer puer NOUN 3 nsubj; se sui PRON 3 obj; lauat lavo VERB 0 root', fr: 'Le garçon se lave.', ask: [['upos', 2], ['lemme', 2]], n: { 2: 'Le réfléchi est `PRON`, lemme *sui* (LEM-5), et prend la relation de sa fonction : `obj` (IMP-7).' }, r: 'IMP-7 LEM-5' },
        { s: 'unus unus NUM 2 nummod; miles miles NOUN 3 nsubj; restat resto VERB 0 root', fr: 'Un seul soldat reste.', ask: [['upos', 1], ['rel', 1]], n: { 1: '*unus* est `NUM`, `nummod`, quel que soit son sens (« un », « seul ») (DET-4).' }, r: 'DET-4 NUM-1' },
        { s: 'aliqua aliquis DET 2 det; res res NOUN 3 nsubj; accidit accido VERB 0 root', fr: 'Quelque chose est arrivé.', ask: [['upos', 1], ['lemme', 1]], n: { 1: 'Avec un nom, l\'indéfini est `DET` ; seul, `PRON`. Le lemme est toujours *aliquis* : *aliqua* est une forme du même mot (DET-3, LP-5).' }, r: 'DET-3 LP-5' },
        { t: 'tri', q: 'Range chaque lemme dans sa catégorie (DET-1, DET-2).', cats: ['`DET`', '`PRON`'], l: [['*hic*', 0], ['*ego*', 1], ['*ipse*', 0], ['*nihil*', 1], ['*omnis*', 0], ['*aliquot*', 0], ['*tantus*', 0], ['*nos*', 1], ['*alter*', 0], ['*suus*', 0], ['*sui*', 1], ['*ceterus*', 0]], e: 'Les lexèmes qui s\'emploient avec un nom ou seuls sont `DET` dans les deux emplois ; ceux qui ne s\'emploient que seuls sont `PRON`.', r: 'DET-1 DET-2' },
        { s: 'nemo nemo DET 2 det; homo homo NOUN 3 nsubj; uenit venio VERB 0 root', fr: 'Personne ne vient.', ask: [['upos', 1], ['rel', 1]], n: { 1: 'Accordé à *homo*, *nemo* est `DET` `det` ; seul, il serait `PRON` (Pinkster I, § 11.27) (DET-3).' }, r: 'DET-3 DET-5' },
        { t: 'vf', q: 'Dans *haec uidi* (« j\'ai vu ces choses »), *haec* est `PRON` puisqu\'il est employé seul.', a: false, e: 'La catégorie suit le lemme : *hic* est toujours `DET`. Seule la relation change : ici `obj` (DET-1, DET-5).', r: 'DET-1 DET-5' },
      ]
    },
    {
      titre: 'Numéraux',
      lecon: `- **Cardinaux** (*unus* à *nongenti*, *mille*) : \`NUM\`, \`NumType=Card\`, \`nummod\` du nom (NUM-1). *milia* est aussi \`NUM\`, tête de son groupe (NUM-2).
- **Ordinaux** (*primus*, *secundus*…) : \`ADJ\`, \`NumType=Ord\`, \`amod\` (NUM-4).
- **Distributifs** (*singuli*, *bini*) : \`ADJ\`, \`NumType=Dist\`, \`amod\` (NUM-6).
- **Multiplicatifs** (*semel*, *bis*, *ter*) : \`ADV\`, \`NumType=Mult\`, \`advmod\` (NUM-6).
- **Chiffres romains** : \`NUM\`, \`NumForm=Roman\` ; \`nummod\` comme cardinal, \`amod\` comme ordinal (NUM-5).`,
      ex: [
        { s: 'tres tres NUM 2 nummod; libros liber NOUN 3 obj; emi emo VERB 0 root', fr: 'J\'ai acheté trois livres.', ask: [['upos', 1], ['rel', 1]], e: 'Cardinal : `NUM` (`NumType=Card`), `nummod` du nom compté (NUM-1).', r: 'NUM-1' },
        { s: 'secundus secundus ADJ 2 amod; liber liber NOUN 3 nsubj; longus longus ADJ 0 root; est sum AUX 3 cop', fr: 'Le deuxième livre est long.', ask: [['upos', 1], ['rel', 1, ['nummod', 'det', 'nmod']]], n: { 1: 'Ordinal : `ADJ` (`NumType=Ord`), `amod` (NUM-4).' }, r: 'NUM-4' },
        { s: 'nuntius nuntius NOUN 3 nsubj; bis bis ADV 3 advmod; uenit venio VERB 0 root', fr: 'Le messager est venu deux fois.', ask: [['upos', 2], ['rel', 2]], e: 'Adverbe multiplicatif : `ADV` (`NumType=Mult`), `advmod` du verbe (NUM-6).', r: 'NUM-6' },
        { s: 'singulos singuli ADJ 2 amod; agros ager NOUN 3 obj; dedit do VERB 0 root', fr: 'Il donna un champ à chacun.', ask: [['upos', 1], ['lemme', 1]], n: { 1: 'Distributif : `ADJ`, lemme au pluriel *singuli*, tel que le publie le Vocabularium (NUM-6, LJ-2).' }, r: 'NUM-6 LJ-2' },
        { s: 'duo duo NUM 2 nummod; milia mille NUM 4 nsubj; militum miles NOUN 2 nmod; uenerunt venio VERB 0 root', fr: 'Deux mille soldats sont venus.', ask: [['upos', 2], ['head', 3]], n: { 2: '*milia* est un nom de nombre : `NUM`, tête de son groupe ; lemme *mille* (NUM-2, LN-1).', 3: 'La chose comptée, au génitif, est `nmod` de *milia* (NUM-2).' }, r: 'NUM-2 LN-1' },
        { t: 'tri', q: 'Catégorie de chaque numéral.', cats: ['`NUM`', '`ADJ`', '`ADV`'], l: [['*quinque*', 0], ['*quintus*', 1], ['*quinquies*', 2], ['*quini*', 1], ['*unus*', 0], ['*primus*', 1], ['*semel*', 2], ['*milites XII* (chiffre romain cardinal)', 0], ['*legio XII* (chiffre romain ordinal)', 1], ['*mille*', 0]], e: 'Cardinaux : `NUM` ; ordinaux et distributifs : `ADJ`. Un chiffre romain a la catégorie du mot qu\'on lirait : *duodecim* ou *duodecima* (NUM-5) ; multiplicatifs : `ADV`.', r: 'NUM-1 NUM-4 NUM-5 NUM-6' },
      ]
    },
    {
      titre: 'Mots invariables',
      lecon: `- **\`ADP\`** : préposition qui régit un nom. Les mots qui sont aussi adverbes (*ante*, *post*, *contra*, *circa*, *prope*, *supra*…) sont \`ADP\` quand ils régissent un cas, \`ADV\` sinon (PRE-4).
- **\`CCONJ\`** coordonnants (*et*, *-que*, *atque*, *aut*, *sed*, *nec*) ; **\`SCONJ\`** subordonnants (*cum*, *si*, *ut*, *ne*, *quod*, *quia*, *quam*…).
- **\`PART\`** : la négation *non*, *haud* (NEG-1), les connecteurs *nam*, *enim*, *autem*, *igitur*, *itaque*, *ergo*, *quippe*, *quidem*, *uero* « mais » (PAR-2), les particules interrogatives *num*, *nonne*, *-ne* (INT-3), *quoque* (FOC-2). Critère : une particule n'a pas de place libre, ne porte pas d'enclitique et ne répond jamais seule (PAR-7).
- **\`ADV\`** : adverbes de lieu et de temps (LT-3), adverbes de liaison *tamen*, *ita*, *sic* (PAR-4), *uero* « vraiment » (PAR-2), *etiam* (FOC-2), *utinam* (MOD-1).
- *ne* : adverbe \`PART\` dans une principale de défense (*ne timete*), conjonction \`SCONJ\` en tête de subordonnée (*timeo ne*) (NEG-3).`,
      ex: [
        { s: 'miles miles NOUN 4 nsubj; ante ante ADP 3 case; portam porta NOUN 4 obl:lmod; stat sto VERB 0 root', fr: 'Le soldat se tient devant la porte.', ask: [['upos', 2]], n: { 2: '*ante* régit un accusatif : préposition `ADP` (PRE-4).' }, r: 'PRE-4' },
        { s: 'paulo paulus ADJ 2 obl; ante ante ADV 3 advmod:tmod; uenit venio VERB 0 root', fr: 'Il est venu un peu avant.', ask: [['upos', 2], ['rel', 2]], n: { 2: 'Sans régime, *ante* est `ADV` ; au sens de temps, `advmod:tmod` (PRE-4).', 1: 'La mesure de la différence est `obl` du mot qui porte le degré (CMP-6).' }, r: 'PRE-4 CMP-6' },
        { s: 'cum cum SCONJ 2 mark; uenisset venio VERB 4 advcl; amicum amicus NOUN 4 obj; salutauit saluto VERB 0 root', fr: 'Quand il fut arrivé, il salua son ami.', ask: [['upos', 1]], n: { 1: '*cum* + subjonctif introduit une proposition : `SCONJ` `mark`.' }, r: 'CIR-2' },
        { s: 'Marcus Marcus PROPN 4 nsubj; cum cum ADP 3 case; amico amicus NOUN 4 obl; ambulat ambulo VERB 0 root', fr: 'Marcus se promène avec un ami.', ask: [['upos', 2], ['rel', 3, ['obl:arg', 'nmod', 'obl:lmod']]], n: { 2: '*cum* + ablatif : préposition `ADP` `case`. Même lemme *cum* que la conjonction (LI-3).', 3: 'Complément d\'accompagnement, non exigé par le verbe : `obl` (GEN-5).' }, r: 'PRE-1 LI-3' },
        { s: 'Marcus Marcus PROPN 3 nsubj; non non PART 3 advmod:neg; uenit venio VERB 0 root', fr: 'Marcus n\'est pas venu.', ask: [['upos', 2], ['rel', 2]], e: '*non* est `PART` (`Polarity=Neg`), `advmod:neg` du mot qu\'il nie, ici le verbe (NEG-1, NEG-2).', r: 'NEG-1 NEG-2' },
        { s: 'nam nam PART 3 discourse; Marcus Marcus PROPN 3 nsubj; uenit venio VERB 0 root', fr: 'Car Marcus est venu.', ask: [['upos', 1], ['rel', 1, ['cc', 'advmod', 'mark']]], n: { 1: 'Connecteur de phrase : `PART` `discourse` du prédicat (PAR-2, PAR-3).' }, r: 'PAR-2 PAR-3' },
        { s: 'Marcus Marcus PROPN 3 nsubj; tamen tamen ADV 3 advmod; uenit venio VERB 0 root', fr: 'Marcus est pourtant venu.', ask: [['upos', 2], ['rel', 2, ['discourse', 'cc', 'mark']]], n: { 2: 'Adverbe de liaison : `ADV` `advmod` (PAR-4).' }, r: 'PAR-4' },
        { s: 'Marcus Marcus PROPN 3 nsubj; quoque quoque PART 1 advmod:emph; uenit venio VERB 0 root', fr: 'Marcus aussi est venu.', ask: [['upos', 2], ['head', 2]], n: { 2: '*quoque* est `PART` (FOC-2). Il suit sa portée : il dépend du constituant qui le précède, ici *Marcus* (FOC-3).' }, r: 'FOC-2 FOC-3' },
        { s: 'ne ne PART 2 advmod:neg; timete timeo VERB 0 root', fr: 'N\'ayez pas peur.', ask: [['upos', 1], ['rel', 1, ['mark', 'discourse', 'advmod']]], n: { 1: 'Dans une principale de défense, *ne* est l\'adverbe négatif : `PART` `advmod:neg` (NEG-3).' }, r: 'NEG-3' },
        { s: 'timeo timeo VERB 0 root; ne ne SCONJ 4 mark; hostes hostis NOUN 4 nsubj; ueniant venio VERB 1 ccomp', fr: 'Je crains que les ennemis ne viennent.', ask: [['upos', 2], ['rel', 2, ['advmod:neg', 'discourse', 'cc']]], n: { 2: 'En tête d\'une subordonnée, *ne* est la conjonction : `SCONJ` `mark` (NEG-3, UT-1).' }, r: 'NEG-3 UT-1' },
        { t: 'tri', q: 'Catégorie de chaque mot (dans son emploi courant).', cats: ['`CCONJ`', '`SCONJ`', '`PART`', '`ADV`'], l: [['*sed*', 0], ['*quia*', 1], ['*enim*', 2], ['*tamen*', 3], ['*aut*', 0], ['*si*', 1], ['*autem*', 2], ['*ibi*', 3], ['*nec*', 0], ['*etsi*', 1], ['*nonne*', 2], ['*ergo*', 2], ['*haud*', 2], ['*etiam*', 3], ['*ceterum* « mais »', 0]], e: '*nec* et *ceterum* « mais » sont `CCONJ` (NEG-5, PAR-1). *etiam* est `ADV` (FOC-2) ; *enim*, *autem*, *ergo*, *haud* et *nonne* sont `PART` (PAR-2, PAR-7).', r: 'PAR-1 PAR-2 PAR-7 NEG-5 FOC-2 INT-3' },
        { t: 'vf', q: '*itaque* est un coordonnant `CCONJ`, comme *et*.', a: false, e: '*itaque* est un connecteur `PART` `discourse` (PAR-2). Il n\'est jamais découpé en *ita* + *que* (SEG-1, LI-4).', r: 'PAR-2 LI-4' },
      ]
    },
    {
      titre: 'Adjectifs et participes substantivés',
      lecon: `Un adjectif ou un participe employé comme nom :

- est \`NOUN\`, sous le lemme du nom, **si le Vocabularium a pour ce sens une entrée de nom** : *amicus*, *uicinus*, *bonum* « le bien », *malum* « le mal », *factum*, *legatus*, mais aussi *sapiens* « le sage », *stultus* « le sot », *pauper* « le pauvre » (SUB-1, LS-6) ;
- sinon il **garde** sa catégorie (\`ADJ\`, \`VERB\`, \`DET\`) et son lemme, et prend la relation de sa fonction (SUB-2) : *fortes*, *miseri*, *diuites*, *audaces* ;
- on ne devine pas : on regarde si le dictionnaire a l'entrée de nom. Beaucoup d'adjectifs courants en ont une (*bonus* 2 « homme de bien », *mortalis* 2 « un mortel ») ;
- les pluriels pronominaux (*omnia*, *multa*, *pauca*, *cetera*) restent \`DET\` (SUB-3).`,
      ex: [
        { s: 'fortes fortis ADJ 3 obj; fortuna fortuna NOUN 3 nsubj; adiuuat adjuvo VERB 0 root', fr: 'La fortune aide les audacieux.', ask: [['upos', 1], ['rel', 1, ['nsubj', 'amod', 'nmod']]], n: { 1: 'Pas d\'article de nom pour ce sens : *fortes* reste `ADJ`, sous *fortis*, et prend sa fonction, objet (SUB-2).', 3: 'Lemme avec *j* et *v* : *adjuvo* (LX-3).' }, r: 'SUB-2 LX-3' },
        { s: 'sapiens sapiens NOUN 3 nsubj; malum malum NOUN 3 obj; uitat vito VERB 0 root', fr: 'Le sage évite le mal.', ask: [['upos', 2], ['lemme', 2]], n: { 2: '*malum* « le mal » a une entrée de nom : `NOUN`, lemme *malum* (SUB-1).', 1: 'Le Vocabularium a une entrée de nom *sapiens* « le sage », distincte du participe-adjectif : `NOUN` (SUB-1, LS-6).' }, r: 'SUB-1 LS-6' },
        { s: 'amicus amicus NOUN 2 nsubj; uenit venio VERB 0 root', fr: 'Un ami est venu.', ask: [['upos', 1]], n: { 1: '*amicus* « ami » est un nom du dictionnaire : `NOUN` (SUB-1).' }, r: 'SUB-1' },
        { s: 'multa multus DET 2 obj; uidi video VERB 0 root', fr: 'J\'ai vu beaucoup de choses.', ask: [['upos', 1], ['lemme', 1]], n: { 1: 'Pluriel pronominal : `DET` sous *multus*, jamais `NOUN` (SUB-3).' }, r: 'SUB-3' },
        { s: 'stulti stultus NOUN 2 nsubj; rident rideo VERB 0 root', fr: 'Les sots rient.', ask: [['upos', 1]], n: { 1: 'Le Vocabularium a *stultus* 2, nom « un sot » : `NOUN` (SUB-1).' }, r: 'SUB-1 LS-6' },
        { t: 'tri', q: 'Le mot substantivé est-il `NOUN` ou garde-t-il sa catégorie ? (Indication : *pauper*, *amicus*, *uicinus* et *factum* ont une entrée de nom dans le Vocabularium ; *diues*, *fortis* et *miser* n\'en ont pas.)', cats: ['`NOUN`', 'garde `ADJ`/`VERB`/`DET`'], l: [['*amicus* « l\'ami »', 0], ['*diuites* « les riches »', 1], ['*bonum* « le bien »', 0], ['*omnia* « toutes choses »', 1], ['*uicinus* « le voisin »', 0], ['*miseri* « les malheureux »', 1], ['*factum* « le fait »', 0], ['*cetera* « le reste »', 1], ['*pauperes* « les pauvres »', 0]], e: '`NOUN` seulement si le Vocabularium a une entrée de nom pour ce sens (SUB-1, LS-6) ; sinon la catégorie de l\'adjectif ou du déterminant est gardée (SUB-2). Les pluriels des quantifiants (*omnia*, *cetera*, *pauci*) restent `DET` dans tous les cas (SUB-3).', r: 'SUB-1 SUB-2 SUB-3' },
      ]
    }
  ]
});
