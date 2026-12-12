/* Partie 9 : coordination et ellipse. */
EXERCITIA.part({
  id: 'coord', num: 9, titre: 'Coordination et ellipse',
  resume: 'conj et cc, enclitiques, dépendants communs, conjoint disjoint, et… et, cum… tum, ellipse dans la coordination, conj:expl, flat:redup, nombres composés.',
  regles: ['CO-1…4', 'CO-6…8', 'ELL-1…3', 'ORD-3', 'ORD-6', 'NUM-3'],
  intro: `La coordination UD est **asymétrique** : le premier conjoint est la tête, les suivants en dépendent en \`conj\`, et chaque conjonction dépend du conjoint **qu'elle introduit**. Quand un membre coordonné a perdu son verbe, l'ellipse promeut un de ses restes.`,
  sections: [
    {
      titre: 'Conjoints et conjonctions',
      lecon: `- Le **premier conjoint** est la tête ; chacun des suivants en dépend en \`conj\` (CO-1). Le groupe entier prend la relation du premier.
- La **conjonction** (\`CCONJ\`, \`cc\`) dépend de la tête du conjoint **qu'elle introduit** (CO-2).
- Des propositions coordonnées suivent la même règle : le prédicat de la seconde est \`conj\` du prédicat de la première.
- **Sans conjonction** (asyndète) : si l'on peut insérer *et*, *sed* ou *aut*, c'est \`conj\` (*ueni, uidi, uici*). Si la seconde proposition explique la première (on mettrait *nam*), c'est \`parataxis\` (CO-5).`,
      ex: [
        { s: 'Marcus Marcus PROPN 4 nsubj; et et CCONJ 3 cc; Gaius Gaius PROPN 1 conj; ueniunt venio VERB 0 root', fr: 'Marcus et Gaius viennent.', ask: [['head', 2], ['head', 3]], n: { 2: 'La conjonction dépend du conjoint qu\'elle introduit, *Gaius* (CO-2).', 3: 'Le second conjoint dépend du premier en `conj` (CO-1).' }, r: 'CO-1 CO-2' },
        { s: 'pater pater NOUN 4 nsubj; aut aut CCONJ 3 cc; mater mater NOUN 1 conj; ueniet venio VERB 0 root', fr: 'Le père ou la mère viendra.', ask: ['arbre'], n: { 1: 'Le premier conjoint porte la relation du groupe (CO-1).' }, r: 'CO-1 CO-2' },
        { s: 'Marcus Marcus PROPN 2 nsubj; legit lego VERB 0 root; et et CCONJ 5 cc; Gaius Gaius PROPN 5 nsubj; scribit scribo VERB 2 conj', fr: 'Marcus lit et Gaius écrit.', ask: [['head', 5], ['head', 3]], n: { 5: 'Le prédicat de la seconde proposition est `conj` du premier (CO-1).', 3: '*et* dépend du prédicat qu\'il introduit (CO-2).', 4: 'Chaque proposition garde son sujet.' }, r: 'CO-1 CO-2' },
        { s: 'Marcus Marcus PROPN 6 nsubj; Gaius Gaius PROPN 1 conj; Titus Titus PROPN 1 conj; et et CCONJ 5 cc; Lucius Lucius PROPN 1 conj; ueniunt venio VERB 0 root', fr: 'Marcus, Gaius, Titus et Lucius viennent.', ask: [['head', 3], ['head', 5]], n: { 3: 'Tous les conjoints suivants dépendent du premier, pas du précédent (CO-1).', 5: 'Même le dernier conjoint dépend du premier (CO-1).' }, r: 'CO-1' },
        { s: 'ueni venio VERB 0 root; , , PUNCT 3 punct; uidi video VERB 1 conj; , , PUNCT 5 punct; uici vinco VERB 1 conj', fr: 'Je suis venu, j\'ai vu, j\'ai vaincu.', ask: [['rel', 3, ['parataxis', 'ccomp', 'advcl']]], n: { 3: 'Asyndète en série : on pourrait insérer *et*, les propositions sont sur le même plan : `conj` (CO-5, Pinkster § 19.14).' }, r: 'CO-5' },
        { s: 'nihil nihil PRON 2 obj; timeo timeo VERB 0 root; : : PUNCT 5 punct; innocens innocens ADJ 2 parataxis; sum sum AUX 4 cop', fr: 'Je ne crains rien : je suis innocent.', ask: [['rel', 4, ['conj', 'advcl', 'ccomp']]], n: { 4: 'La seconde proposition explique la première : le lien serait *nam*, un connecteur, non *et*. Ce n\'est pas une coordination : `parataxis` (CO-5, Pinkster § 24.47).' }, r: 'CO-5' },
      ]
    },
    {
      titre: 'Enclitiques et conjoints disjoints',
      lecon: `- *-que*, *-ue* forment avec leur hôte un mot multi-token (*uirumque* → *uirum* + *que*) (CO-3). *neque*, *nec*, *atque* restent un seul mot.
- L'enclitique dépend, comme toute conjonction, de la **tête du conjoint qu'il introduit**, et non de son hôte (CO-2, ORD-6). Dans *studiisque ardentibus ausum talia deposcunt*, *que* dépend de *deposcunt*.
- **Conjoint disjoint** (*Gallos uicit et Belgas*) : le second conjoint dépend du premier en \`conj\`, même si le verbe les sépare (ORD-3).`,
      ex: [
        { s: 'arma arma NOUN 4 obj; uirum vir NOUN 1 conj; ~que que CCONJ 2 cc; cano cano VERB 0 root', fr: 'Je chante les armes et le héros.', ask: [['head', 3], ['head', 2]], n: { 3: '*-que* est un token, `cc` du conjoint qu\'il introduit, *uirum* (CO-2, CO-3).', 2: '`conj` du premier conjoint, *arma*.' }, r: 'CO-2 CO-3' },
        { s: 'milites miles NOUN 2 nsubj; clamant clamo VERB 0 root; hostes hostis NOUN 5 nsubj; ~que que CCONJ 5 cc; fugiunt fugio VERB 2 conj', fr: 'Les soldats crient, et les ennemis fuient.', ask: [['head', 4], ['head', 5]], n: { 4: '*-que* est attaché à *hostes*, mais il introduit la proposition : il dépend de son prédicat *fugiunt* (CO-2, ORD-6).', 5: 'Second prédicat : `conj` du premier (CO-1).' }, r: 'CO-2 ORD-6' },
        { s: 'Caesar Caesar PROPN 3 nsubj; Gallos Gallus PROPN 3 obj; uicit vinco VERB 0 root; et et CCONJ 5 cc; Belgas Belga PROPN 2 conj', fr: 'César vainquit les Gaulois, et les Belges.', ask: [['head', 5], ['rel', 5, ['obj', 'orphan', 'nsubj']]], n: { 5: 'Conjoint disjoint : il dépend du premier conjoint *Gallos* en `conj`, même si le verbe les sépare (ORD-3).' }, r: 'ORD-3 CO-1' },
      ]
    },
    {
      titre: 'Dépendants communs et propres',
      lecon: `Un dépendant **commun à tous les conjoints** dépend du **premier** conjoint. Un dépendant **propre à un conjoint** dépend de ce conjoint (CO-4).

*Marcus legit et scribit* : *Marcus* est sujet des deux verbes ; il dépend du premier, *legit*. *Marcus legit et Gaius scribit* : chaque verbe a son sujet.`,
      ex: [
        { s: 'Marcus Marcus PROPN 2 nsubj; legit lego VERB 0 root; et et CCONJ 4 cc; scribit scribo VERB 2 conj', fr: 'Marcus lit et écrit.', ask: [['head', 1]], n: { 1: 'Sujet commun aux deux verbes : il dépend du premier conjoint (CO-4).' }, r: 'CO-4' },
        { s: 'librum liber NOUN 2 obj; legit lego VERB 0 root; et et CCONJ 4 cc; laudat laudo VERB 2 conj', fr: 'Il lit et loue le livre.', ask: [['head', 1]], n: { 1: 'Objet commun : premier conjoint (CO-4).' }, r: 'CO-4' },
        { s: 'Marcus Marcus PROPN 3 nsubj; librum liber NOUN 3 obj; legit lego VERB 0 root; et et CCONJ 6 cc; epistulam epistula NOUN 6 obj; scribit scribo VERB 3 conj', fr: 'Marcus lit un livre et écrit une lettre.', ask: [['head', 1], ['head', 5]], n: { 1: 'Sujet commun : premier conjoint (CO-4).', 5: 'Objet propre au second verbe : il dépend de lui (CO-4).' }, r: 'CO-4' },
        { s: 'Marcus Marcus PROPN 2 nsubj; legit lego VERB 0 root; et et CCONJ 4 cc; scribit scribo VERB 2 conj', fr: 'Marcus lit et écrit.', ask: [['err', 1, 4, 'nsubj']], e: 'Un dépendant commun aux deux conjoints dépend du premier conjoint, ici *legit* (CO-4).', r: 'CO-4' },
      ]
    },
    {
      titre: 'et… et, neque… neque, cum… tum',
      lecon: `Dans une coordination à deux termes (*et… et*, *neque… neque*, *aut… aut*), **chaque** conjonction dépend de la tête de **son propre** conjoint, la première comprise (CO-2). *cum… tum* « non seulement… mais surtout » est une coordination : *cum* et *tum* sont \`cc\` (CO-6).

**Nombres composés** : sans conjonction (*uiginti tres*), le premier mot est tête et le suivant \`flat\` ; avec *et* (*tres et uiginti*), on coordonne : \`conj\` et \`cc\` (NUM-3).`,
      ex: [
        { s: 'et et CCONJ 2 cc; Marcus Marcus PROPN 5 nsubj; et et CCONJ 4 cc; Gaius Gaius PROPN 2 conj; uenerunt venio VERB 0 root', fr: 'Et Marcus et Gaius sont venus.', ask: [['head', 1], ['head', 3]], n: { 1: 'Le premier *et* dépend de son propre conjoint, *Marcus* (CO-2).', 3: 'Le second, de *Gaius*.', 4: '`conj` du premier conjoint (CO-1).' }, r: 'CO-2 CO-1' },
        { s: 'neque neque CCONJ 2 cc; legit lego VERB 0 root; neque neque CCONJ 4 cc; scribit scribo VERB 2 conj', fr: 'Il ne lit ni n\'écrit.', ask: ['arbre'], n: { 1: 'Chaque *neque* dépend de son propre conjoint (CO-2).', 4: '`conj` du premier verbe (CO-1).' }, r: 'CO-2' },
        { s: 'cum cum CCONJ 2 cc; Marcum Marcus PROPN 5 obj; tum tum CCONJ 4 cc; Gaium Gaius PROPN 2 conj; laudo laudo VERB 0 root', fr: 'Je loue Marcus, et surtout Gaius.', ask: [['upos', 1], ['rel', 3, ['advmod:tmod', 'mark', 'advmod']]], n: { 1: '*cum* de *cum… tum* : coordonnant, `CCONJ` `cc` (CO-6).', 3: '*tum* est ici `cc`, non un adverbe de temps (CO-6).' }, r: 'CO-6' },
        { s: 'uiginti viginti NUM 3 nummod; tres tres NUM 1 flat; milites miles NOUN 4 nsubj; uenerunt venio VERB 0 root', fr: 'Vingt-trois soldats sont venus.', ask: [['rel', 2, ['nummod', 'conj', 'amod']], ['head', 1]], n: { 2: 'Nombre composé sans conjonction : le premier mot est tête, le suivant `flat` (NUM-3).', 1: 'La tête du nombre porte la relation du groupe : `nummod` du nom.' }, r: 'NUM-3' },
        { s: 'tres tres NUM 4 nummod; et et CCONJ 3 cc; uiginti viginti NUM 1 conj; milites miles NOUN 5 nsubj; uenerunt venio VERB 0 root', fr: 'Vingt-trois soldats sont venus.', ask: [['rel', 3, ['flat', 'nummod', 'amod']], ['head', 2]], n: { 3: 'Avec *et*, les nombres sont coordonnés : `conj` (NUM-3).', 2: '`cc` du second conjoint.' }, r: 'NUM-3 CO-2' },
      ]
    },
    {
      titre: 'L\'ellipse dans la coordination',
      lecon: `Quand le second membre a perdu son verbe (*Marcus librum legit et Gaius epistulam*), on **promeut un reste** selon l'ordre \`nsubj\` > \`obj\` > \`obl:arg\` > \`obl\` > \`advmod\` > … (ELL-1). Le reste promu prend la relation qu'aurait eue le verbe (\`conj\`), les autres restes en dépendent en \`orphan\`, et la conjonction se rattache au reste promu.

Un dépendant d'un reste garde sa tête : dans *magnum librum*, *magnum* reste \`amod\` de *librum*.

Si le verbe n'est écrit que dans le **second** membre (*Marcus librum et Gaius epistulam legit*), le premier membre, sans verbe, est la tête de la coordination ; le membre qui a le verbe en dépend en \`conj\` (ELL-2).`,
      ex: [
        { s: 'Marcus Marcus PROPN 3 nsubj; librum liber NOUN 3 obj; legit lego VERB 0 root; et et CCONJ 5 cc; Gaius Gaius PROPN 3 conj; epistulam epistula NOUN 5 orphan', fr: 'Marcus lit un livre, et Gaius une lettre.', ask: [['rel', 5, ['nsubj', 'orphan', 'appos']], ['rel', 6, ['obj', 'conj', 'nmod']]], n: { 5: 'Le sujet, reste le plus haut, est promu : il prend la relation du verbe absent, `conj` (ELL-1).', 6: 'L\'autre reste : `orphan` du reste promu (ELL-1).', 4: 'La conjonction se rattache au reste promu (test d\'ELL).' }, r: 'ELL-1' },
        { s: 'tibi tu PRON 3 obl:arg; librum liber NOUN 3 obj; do do VERB 0 root; et et CCONJ 6 cc; Marco Marcus PROPN 6 orphan; epistulam epistula NOUN 3 conj', fr: 'Je te donne un livre, et à Marcus une lettre.', ask: [['head', 5], ['rel', 6, ['obj', 'orphan', 'obl:arg']]], n: { 5: 'Sans sujet, `obj` passe avant `obl:arg` : *epistulam* est promu, *Marco* en dépend en `orphan` (ELL-1).', 6: 'Le reste promu prend la relation du verbe absent : `conj` de *do*.' }, r: 'ELL-1' },
        { s: 'Marcus Marcus PROPN 3 nsubj; Romam Roma PROPN 3 obl:lmod; it eo VERB 0 root; et et CCONJ 5 cc; Gaius Gaius PROPN 3 conj; Athenas Athenae PROPN 5 orphan', fr: 'Marcus va à Rome, et Gaius à Athènes.', ask: [['lemme', 3]], n: { 5: 'Sujet promu : `conj` (ELL-1).', 6: '`orphan` du reste promu.', 3: '*it* : lemme *eo*.' }, r: 'ELL-1' },
        { s: 'Marcus Marcus PROPN 0 root; librum liber NOUN 1 orphan; et et CCONJ 6 cc; Gaius Gaius PROPN 6 nsubj; epistulam epistula NOUN 6 obj; legit lego VERB 1 conj', fr: 'Marcus (lit) un livre, et Gaius lit une lettre.', ask: [['head', 6], ['rel', 2, ['obj', 'conj', 'nmod']]], n: { 6: 'Le verbe n\'est écrit que dans le second membre : le premier membre, sans verbe, est la tête de la coordination, et le membre avec verbe en dépend en `conj` (ELL-2).', 2: 'Reste du premier membre : `orphan` du reste promu *Marcus* (ELL-1).', 4: 'Le second membre a son verbe : *Gaius* est un vrai sujet.' }, r: 'ELL-2 ELL-1' },
        { s: 'Marcus Marcus PROPN 3 nsubj; librum liber NOUN 3 obj; legit lego VERB 0 root; et et CCONJ 5 cc; Gaius Gaius PROPN 3 conj; epistulam epistula NOUN 5 orphan', fr: 'Marcus lit un livre, et Gaius une lettre.', ask: [['err', 6, 3, 'obj']], e: 'Le reste du second membre ne dépend pas du verbe du premier : il dépend du reste promu *Gaius* en `orphan` (ELL-1).', r: 'ELL-1' },
        { t: 'qcm', q: '*Caesar Gallos uicit, et Pompeius Hispanos* (« vainquit ») : quel mot est promu dans le second membre ?', o: ['*Pompeius*, `conj` de *uicit*', '*Hispanos*, `conj` de *Gallos*', '*Pompeius*, `nsubj` de *uicit*', 'aucun : on ajoute un nœud vide'], a: 0, e: 'Le sujet est promu (ELL-1) et prend la relation du verbe absent : `conj` de *uicit* ; *Hispanos* est `orphan` de *Pompeius*.', r: 'ELL-1' },
      ]
    },
    {
      titre: 'Précision ajoutée et répétition',
      lecon: `- **Coordination épitactique** : une précision ajoutée par un coordonnant, sans conjoint correspondant (*Marcum laudo, et merito*). La précision dépend de la tête de ce qu'elle précise en \`conj:expl\`, et le coordonnant est son \`cc\` (CO-7).
- **Répétition d'insistance sans coordonnant** (*iam iam*) : la répétition dépend du premier mot en \`flat:redup\`. **Avec** coordonnant (*iam iamque*), c'est une coordination ordinaire (CO-8).`,
      ex: [
        { s: 'Marcum Marcus PROPN 2 obj; laudo laudo VERB 0 root; et et CCONJ 4 cc; merito merito ADV 2 conj:expl', fr: 'Je loue Marcus, et à juste titre.', ask: [['rel', 4, ['conj', 'advmod', 'orphan']], ['head', 3]], n: { 4: 'Précision sans conjoint correspondant : `conj:expl` de la tête précisée (CO-7).', 3: 'Le coordonnant est `cc` de la précision.' }, r: 'CO-7' },
        { s: 'iam jam ADV 3 advmod:tmod; iam jam ADV 1 flat:redup; ueniet venio VERB 0 root', fr: 'Il va arriver d\'un instant à l\'autre.', ask: [['rel', 2, ['conj', 'advmod:tmod', 'fixed']], ['lemme', 1]], n: { 2: 'Répétition d\'insistance sans coordonnant : `flat:redup` du premier mot (CO-8).', 1: '*i* consonantique : lemme *jam*.' }, r: 'CO-8' },
        { s: 'iam jam ADV 4 advmod:tmod; iam jam ADV 1 conj; ~que que CCONJ 2 cc; aderit adsum VERB 0 root', fr: 'Il va être là d\'un instant à l\'autre.', ask: [['rel', 2, ['flat:redup', 'advmod:tmod', 'fixed']]], n: { 2: 'Avec un coordonnant, la répétition est une coordination ordinaire : `conj` (CO-8).' }, r: 'CO-8' },
        { t: 'tri', q: 'Relation du mot en italique :', cats: ['`conj`', '`conj:expl`', '`flat:redup`', '`orphan`'], l: [['Marcus et *Gaius* ueniunt', 0], ['Marcum laudo, et *merito*', 1], ['iam *iam* ueniet', 2], ['iam *iam*que aderit', 0], ['Marcus librum, et Gaius *epistulam* (« lit »)', 3], ['Gallos uicit et *Belgas*', 0]], e: 'Conjoint ordinaire : `conj` (CO-1, ORD-3, CO-8). Précision sans conjoint correspondant : `conj:expl` (CO-7). Répétition sans coordonnant : `flat:redup` (CO-8). Reste non promu d\'une ellipse : `orphan` (ELL-1).', r: 'CO-1 CO-7 CO-8 ELL-1' },
      ]
    }
  ]
});
