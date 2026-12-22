/* Partie 4 : le noyau de la proposition. */
EXERCITIA.part({
  id: 'noyau', num: 4, titre: 'Sujet, objet et compléments régis',
  resume: 'nsubj et nsubj:pass, objet, compléments exigés à l\'ablatif, au génitif et au datif (obl:arg), datif libre, agent, double accusatif.',
  regles: ['OBQ-1…5', 'AG-1…4', 'IMP-7', 'MOD-5', 'DA-1…6', 'GEN-5'],
  intro: `La norme distingue nettement **l'argument** (exigé par le verbe ou l'adjectif) du **circonstant** (libre). Seul l'objet à l'accusatif est \`obj\` ; tout autre complément exigé est \`obl:arg\`, et un complément libre est \`obl\` (OBQ-1, GEN-5). Le sujet d'un verbe de forme passive est \`nsubj:pass\` ; celui d'un déponent reste \`nsubj\` (MOD-5).`,
  sections: [
    {
      titre: 'Sujet et objet',
      lecon: `- **\`nsubj\`** : sujet d'un verbe actif, d'un **déponent**, d'un semi-déponent ou d'une copule.
- **\`nsubj:pass\`** : sujet d'un verbe de **forme passive** (non déponent), y compris au sens moyen (*rota uertitur*) (MOD-5, GEN-6).
- **\`obj\`** : seul l'objet à l'accusatif (OBQ-1).
- Le **réfléchi** *se* prend la relation de sa fonction : \`obj\` dans *se defendit*, même au sens moyen (*se recipere*). Il n'est jamais \`expl\` (IMP-7).`,
      ex: [
        { s: 'puer puer NOUN 3 nsubj; canem canis NOUN 3 obj; uidet video VERB 0 root', fr: 'Le garçon voit le chien.', ask: [['rel', 1], ['rel', 2]], e: 'Sujet d\'un verbe actif : `nsubj` ; objet à l\'accusatif : `obj` (OBQ-1).', r: 'OBQ-1' },
        { s: 'canis canis NOUN 4 nsubj:pass; a ab ADP 3 case; puero puer NOUN 4 obl:agent; laudatur laudo VERB 0 root', fr: 'Le chien est loué par le garçon.', ask: [['rel', 1, ['nsubj', 'obj', 'obl:arg']], ['rel', 3]], n: { 1: 'Verbe de forme passive : `nsubj:pass` (GEN-6).', 3: '*a* + ablatif désignant celui qui serait sujet à l\'actif : `obl:agent` (AG-1).' }, r: 'GEN-6 AG-1' },
        { s: 'urbs urbs NOUN 4 nsubj:pass; ab ab ADP 3 case; hostibus hostis NOUN 4 obl:agent; capta capio VERB 0 root; est sum AUX 4 aux:pass', fr: 'La ville a été prise par les ennemis.', ask: ['arbre'], n: { 4: 'Le participe est la tête ; *est* en dépend en `aux:pass` (COP-3).' }, r: 'COP-3 AG-1' },
        { s: 'orator orator NOUN 4 nsubj; in in ADP 3 case; foro forum NOUN 4 obl:lmod; loquitur loquor VERB 0 root', fr: 'L\'orateur parle sur le forum.', ask: [['rel', 1, ['nsubj:pass', 'obj', 'obl:agent']], 'arbre'], n: { 1: '*loquor* est déponent : sa forme est passive, mais son sujet est `nsubj` (MOD-5).' }, r: 'MOD-5' },
        { s: 'rota rota NOUN 2 nsubj:pass; uertitur verto VERB 0 root', fr: 'La roue tourne.', ask: [['rel', 1, ['nsubj', 'obj']]], n: { 1: 'Verbe actif employé au passif à sens moyen : la forme décide, `nsubj:pass` (MOD-5).' }, r: 'MOD-5' },
        { s: 'Marcus Marcus PROPN 3 nsubj; se sui PRON 3 obj; defendit defendo VERB 0 root', fr: 'Marcus se défend.', ask: [['rel', 2, ['nsubj', 'obl', 'obl:arg']]], n: { 2: 'Le réfléchi prend la relation de sa fonction : objet (IMP-7).' }, r: 'IMP-7' },
        { t: 'tri', q: '`nsubj` ou `nsubj:pass` pour le sujet de chaque verbe ?', cats: ['`nsubj`', '`nsubj:pass`'], l: [['*Marcus loquitur*', 0], ['*urbs capitur*', 1], ['*milites hortantur* (déponent)', 0], ['*puer lauatur* « se lave »', 1], ['*consul creatur*', 1], ['*Caesar profectus est*', 0], ['*liber legitur*', 1], ['*hostes secuti sunt*', 0]], e: 'La forme passive d\'un verbe actif donne `nsubj:pass` ; un déponent (*loquor*, *hortor*, *proficiscor*, *sequor*) a un sujet `nsubj` (MOD-5, GEN-6).', r: 'MOD-5 GEN-6' },
      ]
    },
    {
      titre: 'Compléments régis : obl:arg',
      lecon: `**Seul l'objet à l'accusatif est \`obj\`.** Un complément exigé à un autre cas est \`obl:arg\` (OBQ-1) :

- à l'**ablatif** : *utor*, *fruor*, *potior*, *careo*, *egeo*, *abundo* ;
- au **génitif** : *obliuiscor*, *memini*, *misereor* ;
- au **datif** : *parco*, *noceo*, *impero*, *pareo*, *faueo*, *studeo*, *credo*, et les composés (*praesum*, *insto*).

Aussi \`obl:arg\` : le **datif du destinataire** des verbes à trois places (*do*, *dico*, *mitto*, *ostendo*) — \`iobj\` n'est pas employé (OBQ-2) ; le complément d'un **adjectif** à deux places (*dignus*, *plenus*, *similis*, *cupidus*, *memor*, *peritus*) (OBQ-4) ; la **valeur** avec un verbe d'estimation ou de coût (*magni aestimo*, *magno constat*) (OBQ-5). Le **prix** avec un verbe d'achat ou de vente (*decem denariis emo*) est \`obl\`.

Reste \`obl\` : le **datif libre** (intérêt : *non scholae discimus*) (OBQ-3), l'ablatif d'instrument ou de manière non exigé (*gladio pugnat*).`,
      ex: [
        { s: 'miles miles NOUN 3 nsubj; gladio gladius NOUN 3 obl:arg; utitur utor VERB 0 root', fr: 'Le soldat se sert de son épée.', ask: [['rel', 2, ['obj', 'obl', 'nmod']]], n: { 2: '*utor* exige un ablatif : `obl:arg` (OBQ-1).' }, r: 'OBQ-1' },
        { s: 'miles miles NOUN 3 nsubj; gladio gladius NOUN 3 obl; pugnat pugno VERB 0 root', fr: 'Le soldat combat avec son épée.', ask: [['rel', 2, ['obl:arg', 'obj', 'nmod']]], n: { 2: '*pugno* n\'exige pas d\'ablatif : l\'instrument est un circonstant, `obl` (GEN-5).' }, r: 'GEN-5 OBQ-1' },
        { s: 'ciues civis NOUN 3 nsubj; pace pax NOUN 3 obl:arg; fruuntur fruor VERB 0 root', fr: 'Les citoyens jouissent de la paix.', ask: [['rel', 2], ['lemme', 3]], n: { 2: '*fruor* + ablatif : `obl:arg` (OBQ-1).', 3: 'Déponent : *fruor* (LV-1).' }, r: 'OBQ-1 LV-1' },
        { s: 'Marcus Marcus PROPN 3 nsubj; iniuriae injuria NOUN 3 obl:arg; obliuiscitur obliviscor VERB 0 root', fr: 'Marcus oublie l\'injustice.', ask: [['rel', 2, ['nmod', 'obj', 'obl']], ['lemme', 2]], n: { 2: '*obliuiscor* + génitif : `obl:arg` (OBQ-1). Lemme avec *j* : *injuria*.', 3: 'Déponent, *v* consonantique : *obliviscor*.' }, r: 'OBQ-1 LX-3' },
        { s: 'ciues civis NOUN 3 nsubj; legibus lex NOUN 3 obl:arg; parent pareo VERB 0 root', fr: 'Les citoyens obéissent aux lois.', ask: [['rel', 2], ['err', 2, 3, 'obl']], e: '*pareo* exige un datif : `obl:arg`, et non `obl` (OBQ-1).', r: 'OBQ-1' },
        { s: 'Caesar Caesar PROPN 3 nsubj; exercitui exercitus NOUN 3 obl:arg; praeest praesum VERB 0 root', fr: 'César commande l\'armée.', ask: [['rel', 2], ['upos', 3]], n: { 2: 'Composé gouvernant le datif : `obl:arg` (OBQ-1).', 3: '*praesum* est un composé de *sum* : son propre lemme, et `VERB` (seul *sum* est `AUX`) (LV-2, COP-4).' }, r: 'OBQ-1 LV-2 COP-4' },
        { s: 'Marcus Marcus PROPN 4 nsubj; puero puer NOUN 4 obl:arg; librum liber NOUN 4 obj; dat do VERB 0 root', fr: 'Marcus donne un livre au garçon.', ask: [['rel', 2, ['iobj', 'obl', 'nmod']]], n: { 2: 'Datif du destinataire d\'un verbe à trois places : `obl:arg` (OBQ-2).' }, r: 'OBQ-2' },
        { s: 'non non PART 2 advmod:neg; scholae schola NOUN 5 obl; sed sed CCONJ 4 cc; uitae vita NOUN 2 conj; discimus disco VERB 0 root', fr: 'Ce n\'est pas pour l\'école, mais pour la vie, que nous apprenons.', ask: [['rel', 2, ['obl:arg', 'nmod', 'obj']], ['head', 1]], n: { 2: 'Datif d\'intérêt, non exigé par *disco* : `obl` (OBQ-3).', 1: 'Négation locale : elle porte sur *scholae* seulement, et en dépend (NEG-2).', 4: 'Second conjoint : `conj` du premier (CO-1).' }, r: 'OBQ-3 NEG-2 CO-1' },
        { s: 'Marcus Marcus PROPN 3 nsubj; laude laus NOUN 3 obl:arg; dignus dignus ADJ 0 root; est sum AUX 3 cop', fr: 'Marcus est digne d\'éloge.', ask: [['rel', 2, ['obl', 'nmod', 'obj']], ['head', 2]], n: { 2: 'Complément exigé par l\'adjectif *dignus* : `obl:arg` de l\'adjectif (OBQ-4, écart validé).' }, r: 'OBQ-4' },
        { s: 'animus animus NOUN 3 nsubj; irae ira NOUN 3 obl:arg; plenus plenus ADJ 0 root; est sum AUX 3 cop', fr: 'Son cœur est plein de colère.', ask: [['rel', 2, ['nmod', 'obl', 'amod']]], n: { 2: 'Génitif exigé par *plenus* : `obl:arg` (OBQ-4).' }, r: 'OBQ-4' },
        { s: 'filius filius NOUN 3 nsubj; patri pater NOUN 3 obl:arg; similis similis ADJ 0 root; est sum AUX 3 cop', fr: 'Le fils ressemble à son père.', ask: [['rel', 2]], e: 'Complément de l\'adjectif *similis* : `obl:arg` (OBQ-4).', r: 'OBQ-4' },
        { s: 'amicitiam amicitia NOUN 3 obj; magni magnus ADJ 3 obl:arg; aestimo aestimo VERB 0 root', fr: 'J\'attache un grand prix à l\'amitié.', ask: [['rel', 2, ['nmod', 'obl', 'amod']]], n: { 2: 'La valeur avec un verbe d\'estimation : `obl:arg` (OBQ-5).' }, r: 'OBQ-5' },
        { s: 'librum liber NOUN 4 obj; decem decem NUM 3 nummod; denariis denarius NOUN 4 obl; emi emo VERB 0 root', fr: 'J\'ai acheté le livre dix deniers.', ask: [['rel', 3, ['obl:arg', 'nmod', 'obj']]], n: { 3: 'Le prix avec un verbe d\'achat : `obl`, car *librum emi* est complet sans lui (OBQ-5, NUM-7).' }, r: 'OBQ-5 NUM-7' },
        { t: 'tri', q: '`obl:arg` (exigé) ou `obl` (libre) pour le complément en italique ?', cats: ['`obl:arg`', '`obl`'], l: [['*armis* utuntur', 0], ['*armis* pugnant', 1], ['*mihi* credit', 0], ['*mihi* laborat « il travaille pour moi »', 1], ['*uino* abstinet « il s\'abstient de vin »', 0], ['*celeritate* uicit', 1], ['amicis *pecuniam* dat → *amicis*', 0], ['*magno* emit « il achète cher »', 1], ['*patriae* utilis est', 0], ['*noctu* uenit', 1]], e: 'Est `obl:arg` ce que le verbe ou l\'adjectif exige (*utor*, *credo*, *abstineo*, destinataire de *do*, complément de *utilis*). L\'instrument, la manière, le datif d\'intérêt, le temps et le prix d\'un achat sont des circonstants (OBQ-1 à OBQ-5, GEN-5).', r: 'OBQ-1 OBQ-2 OBQ-3 OBQ-4 OBQ-5' },
      ]
    },
    {
      titre: 'Complément d\'agent',
      lecon: `- ***a/ab* + ablatif** d'un verbe passif, désignant celui qui serait sujet à l'actif : \`obl:agent\` (AG-1). *a/ab* est \`case\`.
- **Datif d'agent** : \`obl:agent\`, avec l'adjectif verbal (*mihi faciendum est*) et avec le parfait passif (*mihi consilium captum est*) (AG-2).
- L'**ablatif sans préposition** d'une chose qui agit, cause ou moyen, est \`obl\`, **même sous un passif** (*uentis agitata*, *fame interierunt*) (AG-3).
- L'**origine** après *natus*, *ortus* (*Ioue natus*) est \`obl\` ; l'éloignement en *a/ab* (*a portu*) est \`obl\` ou \`obl:lmod\` (AG-4).`,
      ex: [
        { s: 'Galli Gallus PROPN 4 nsubj:pass; a ab ADP 3 case; Caesare Caesar PROPN 4 obl:agent; uicti vinco VERB 0 root; sunt sum AUX 4 aux:pass', fr: 'Les Gaulois ont été vaincus par César.', ask: [['head', 1], ['rel', 3]], n: { 1: 'Le sujet dépend du participe, tête de la forme passive.', 3: '*a/ab* + ablatif de celui qui ferait l\'action à l\'actif : `obl:agent` (AG-1).', 2: 'La préposition dépend du nom qu\'elle régit (PRE-1).' }, r: 'AG-1 COP-3' },
        { s: 'hoc hic DET 3 nsubj:pass; mihi ego PRON 3 obl:agent Case=Dat|Number=Sing|Person=1|PronType=Prs; faciendum facio VERB 0 root; est sum AUX 3 aux:pass', fr: 'Je dois faire cela.', ask: [['rel', 2, ['obl:arg', 'obl', 'iobj']]], n: { 2: 'Datif d\'agent avec l\'adjectif verbal : `obl:agent` (AG-2).', 3: 'Périphrase obligative : l\'adjectif verbal est tête, *est* est `aux:pass` (GER-5).' }, r: 'AG-2 GER-5' },
        { s: 'nauis navis NOUN 3 nsubj:pass; uentis ventus NOUN 3 obl; agitatur agito VERB 0 root', fr: 'Le navire est secoué par les vents.', ask: [['rel', 2, ['obl:agent', 'obl:arg', 'nmod']]], n: { 2: 'Ablatif sans préposition d\'une force : `obl`, même sous un passif (AG-3, écart validé).' }, r: 'AG-3' },
        { s: 'milites miles NOUN 3 nsubj; fame fames NOUN 3 obl; interierunt intereo VERB 0 root', fr: 'Les soldats sont morts de faim.', ask: [['rel', 2, ['obl:agent', 'obl:arg', 'nmod']]], e: 'Cause à l\'ablatif sans préposition : `obl` (AG-3).', r: 'AG-3' },
        { s: 'Hercules Hercules PROPN 3 nsubj; Ioue Juppiter PROPN 3 obl; natus nascor VERB 0 root; est sum AUX 3 aux', fr: 'Hercule est né de Jupiter.', ask: [['rel', 2, ['obl:agent', 'nmod', 'obl:arg']], ['lemme', 2]], n: { 2: 'Origine après *natus* : `obl`, et non `obl:agent` (AG-4). Lemme *Juppiter*.', 1: '*nascor* est déponent : `nsubj` (MOD-5).' }, r: 'AG-4 MOD-5' },
        { s: 'consul consul NOUN 4 nsubj; a ab ADP 3 case; portu portus NOUN 4 obl:lmod; profectus proficiscor VERB 0 root; est sum AUX 4 aux', fr: 'Le consul est parti du port.', ask: [['rel', 3, ['obl:agent', 'obl', 'nmod']]], n: { 3: '*a* + ablatif n\'est un agent que sous un passif et pour celui qui ferait l\'action. Ici, *proficiscor* est déponent, et *a portu* est un lieu d\'origine : `obl:lmod` (LT-1, AG-4).' }, r: 'AG-1 AG-4 LT-1' },
        { s: 'nauis navis NOUN 3 nsubj:pass; uentis ventus NOUN 3 obl; agitatur agito VERB 0 root', fr: 'Le navire est secoué par les vents.', ask: [['err', 2, 3, 'obl:agent']], e: 'La norme réserve `obl:agent` à *a/ab* + ablatif et au datif d\'agent. L\'ablatif seul d\'une force est `obl` (AG-3).', r: 'AG-3' },
        { t: 'tri', q: '`obl:agent` ou `obl` ?', cats: ['`obl:agent`', '`obl`'], l: [['*a patre* laudatur', 0], ['*amore* captus est', 1], ['*mihi* scribendum est', 0], ['*sagitta* uulneratus est', 1], ['*a militibus* occisus est', 0], ['*Venere* natus', 1], ['*tibi* consilium captum est', 0], ['*metu* territus', 1]], e: '`obl:agent` : *a/ab* + ablatif de l\'agent, ou datif d\'agent (AG-1, AG-2). Ablatif seul d\'une force ou d\'une cause, origine après *natus* : `obl` (AG-3, AG-4).', r: 'AG-1 AG-2 AG-3 AG-4' },
      ]
    },
    {
      titre: 'Double accusatif',
      lecon: `- Verbes d'**enseignement** et de **demande** (*doceo*, *rogo*, *posco*, *flagito*, *celo*) : la **personne** est \`obj\` (c'est elle qui devient sujet au passif) ; la **chose** est \`obl:arg\`, nom ou pronom neutre (DA-1). De même avec *moneo*, *hortor*, *cogo* + neutre (*hoc te moneo*) (DA-2).
- Composés de *trans*, *circum* (*traduco*, *traicio*) : l'objet déplacé est \`obj\`, le lieu franchi \`obl:lmod\` (DA-3).
- Au **passif**, l'ancien objet est \`nsubj:pass\` et l'autre accusatif garde sa relation (DA-4).
- Si la chose est une **proposition** (*rogo te ut uenias*), elle est \`ccomp\` (DA-5).
- **Attention** : *eum consulem creant* n'est pas un double accusatif mais un attribut de l'objet (\`xcomp\`, DA-6, OC-1).`,
      ex: [
        { s: 'magister magister NOUN 4 nsubj; pueros puer NOUN 4 obj; grammaticam grammatica NOUN 4 obl:arg; docet doceo VERB 0 root', fr: 'Le maître enseigne la grammaire aux garçons.', ask: [['rel', 2, ['obl:arg', 'iobj', 'obl']], ['rel', 3, ['obj', 'xcomp', 'obl']]], n: { 2: 'La personne enseignée est `obj` : c\'est elle qui devient sujet au passif (DA-1).', 3: 'La chose enseignée est `obl:arg` (DA-1).' }, r: 'DA-1' },
        { s: 'te tu PRON 3 obj; hoc hic DET 3 obl:arg; rogo rogo VERB 0 root', fr: 'Je te demande cela.', ask: [['rel', 1], ['rel', 2, ['obj', 'det', 'xcomp']]], n: { 1: 'La personne : `obj` (DA-1).', 2: 'La chose, pronom neutre : `obl:arg` (DA-1).' }, r: 'DA-1' },
        { s: 'id is DET 3 obl:arg; uos vos PRON 3 obj; moneo moneo VERB 0 root', fr: 'Je vous avertis de cela.', ask: [['rel', 1, ['obj', 'det', 'nsubj']], ['lemme', 2]], n: { 1: 'Avec *moneo* et un neutre, la personne est `obj` et le neutre `obl:arg` (DA-2).', 2: 'Lemme *vos*, distinct de *tu* (LP-2).' }, r: 'DA-2 LP-2' },
        { s: 'Caesar Caesar PROPN 4 nsubj; milites miles NOUN 4 obj; flumen flumen NOUN 4 obl:lmod; traducit traduco VERB 0 root', fr: 'César fait passer le fleuve à ses soldats.', ask: [['rel', 3, ['obj', 'obl:arg', 'xcomp']]], n: { 3: 'Le lieu franchi avec un composé de *trans* : `obl:lmod` (DA-3).' }, r: 'DA-3 LT-1' },
        { s: 'pueri puer NOUN 3 nsubj:pass; grammaticam grammatica NOUN 3 obl:arg; docentur doceo VERB 0 root', fr: 'On enseigne la grammaire aux garçons.', ask: [['rel', 1], ['rel', 2, ['obj', 'nsubj:pass', 'xcomp']]], n: { 1: 'Au passif, l\'ancienne personne objet est `nsubj:pass` (DA-4).', 2: 'L\'accusatif conservé garde sa relation, `obl:arg` (DA-4).' }, r: 'DA-4' },
        { s: 'rogo rogo VERB 0 root; te tu PRON 1 obj; ut ut SCONJ 4 mark; uenias venio VERB 1 ccomp', fr: 'Je te demande de venir.', ask: [['rel', 4, ['advcl', 'obl:arg', 'xcomp']]], n: { 4: 'La chose demandée est une proposition : `ccomp` ; la personne reste `obj` (DA-5, UT-1).' }, r: 'DA-5 UT-1' },
        { s: 'eum is DET 3 obj; consulem consul NOUN 3 xcomp; creant creo VERB 0 root', fr: 'Ils l\'élisent consul.', ask: [['rel', 2, ['obl:arg', 'obj', 'appos']]], n: { 2: 'Le second accusatif dit ce que devient l\'objet : attribut de l\'objet, `xcomp` (DA-6, OC-1). Au passif, les deux deviendraient nominatifs.' }, r: 'DA-6 OC-1' },
        { t: 'qcm', q: 'Dans *magister pueros grammaticam docet*, comment savoir quel accusatif est `obj` ?', o: ['C\'est celui qui devient sujet au passif (*pueri grammaticam docentur*)', 'C\'est le plus proche du verbe', 'C\'est le premier dans l\'ordre des mots', 'C\'est la chose enseignée'], a: 0, e: 'Le test du passif désigne la personne : *pueri docentur*. La chose reste à l\'accusatif, en `obl:arg` (DA-1, DA-4). L\'ordre n\'y fait rien (ORD-1).', r: 'DA-1 DA-4 ORD-1' },
      ]
    }
  ]
});
