/* Partie 5 : sum, verbes copulatifs, propositions sans verbe. */
EXERCITIA.part({
  id: 'copule', num: 5, titre: 'La copule et les phrases sans verbe',
  resume: 'sum copule, existentiel ou auxiliaire ; fio, uideor et les verbes copulatifs ; propositions sans verbe ; proposition sujet d\'un prédicat nominal.',
  regles: ['COP-1…4', 'SV-1…3', 'ELL-4', 'LT-6', 'CN-4', 'PRD-2'],
  intro: `*sum* est toujours \`AUX\`. Il a trois emplois, et chacun donne un arbre différent : **copule** (le prédicat est tête, *sum* est \`cop\`), **existentiel** (*sum* est tête), **auxiliaire** (la forme verbale est tête, *sum* est \`aux\` ou \`aux:pass\`). Une proposition sans *sum* écrit a le **même arbre** que si *sum* l'était.`,
  sections: [
    {
      titre: 'sum copule : le prédicat est tête',
      lecon: `Dès que *sum* a un prédicat, ce prédicat est la **tête** de la proposition, et *sum* en dépend en \`cop\` (COP-1). Le prédicat porte le **sujet**, la **négation**, les **circonstants** et la relation de la proposition.

Peuvent être prédicat : un nom ou un pronom au nominatif (*Caesar consul erat*), un adjectif, un génitif d'appartenance ou de qualité (*haec domus patris est*), un datif prédicatif (*cordi est*), un adverbe (*bene est*), un **lieu** (*Romae est*, *in foro est*, LT-6), un **datif de possession** (*est mihi liber* : *mihi* tête, *liber* sujet).

Un lieu ou un temps prédicat de *sum* n'a donc **pas** de relation \`obl:lmod\` : il est tête (LT-6).`,
      ex: [
        { s: 'Caesar Caesar PROPN 2 nsubj; consul consul NOUN 0 root; erat sum AUX 2 cop', fr: 'César était consul.', ask: [['rel', 3, ['aux', 'aux:pass', 'xcomp']], ['head', 1]], n: { 3: '*sum* avec un prédicat : `cop` (COP-1).', 1: 'Le sujet dépend du prédicat, non de *sum* (COP-1).' }, r: 'COP-1' },
        { s: 'rosa rosa NOUN 2 nsubj; pulchra pulcher ADJ 0 root; est sum AUX 2 cop', fr: 'La rose est belle.', ask: ['arbre'], n: { 2: 'L\'adjectif prédicat est la tête (COP-1).' }, r: 'COP-1' },
        { s: 'Marcus Marcus PROPN 4 nsubj; non non PART 4 advmod:neg; est sum AUX 4 cop; laetus laetus ADJ 0 root', fr: 'Marcus n\'est pas joyeux.', ask: [['head', 2], ['head', 3]], n: { 2: 'La négation de la proposition dépend de sa tête, le prédicat, même si elle est placée devant *est* (COP-1, NEG-1).', 3: '*est* dépend du prédicat, où qu\'il soit placé (ORD-1).' }, r: 'COP-1 NEG-1 ORD-1' },
        { s: 'haec hic DET 2 det; domus domus NOUN 3 nsubj; patris pater NOUN 0 root; est sum AUX 3 cop', fr: 'Cette maison est à mon père.', ask: [['head', 2], ['rel', 2, ['nmod', 'obj', 'nsubj:pass']]], n: { 2: 'Le génitif d\'appartenance est le prédicat : il est tête, et *domus* est son sujet (COP-1).' }, r: 'COP-1' },
        { s: 'est sum AUX 2 cop; mihi ego PRON 0 root Case=Dat|Number=Sing|Person=1|PronType=Prs; liber liber NOUN 2 nsubj', fr: 'J\'ai un livre.', ask: [['head', 3], ['head', 1]], n: { 3: 'Datif de possession : le datif *mihi* est le prédicat, la chose possédée est le sujet (COP-1).', 1: '*est* reste `cop` du prédicat *mihi*.' }, r: 'COP-1' },
        { s: 'Marcus Marcus PROPN 2 nsubj; Romae Roma PROPN 0 root Case=Loc|Gender=Fem|Number=Sing; est sum AUX 2 cop', fr: 'Marcus est à Rome.', ask: [['head', 1], ['rel', 3, ['aux', 'xcomp', 'obl:lmod']]], n: { 1: 'Le lieu est le prédicat de *sum* : il est tête (LT-6, COP-1).', 3: '*est* avec un prédicat de lieu reste `cop`.', 2: 'Locatif : `Case=Loc` (LT-1).' }, r: 'LT-6 COP-1 LT-1' },
        { s: 'bene bene ADV 0 root; est sum AUX 1 cop', fr: 'C\'est bien.', ask: [['head', 2]], n: { 2: 'L\'adverbe d\'état est le prédicat : *est* est `cop` de *bene* (COP-1).' }, r: 'COP-1' },
        { s: 'Marcus Marcus PROPN 3 nsubj; patri pater NOUN 3 obl; cordi cor NOUN 0 root; est sum AUX 3 cop', fr: 'Marcus est cher à son père.', ask: [['head', 1], ['lemme', 3]], n: { 1: 'Le datif prédicatif *cordi* est la tête (COP-1).', 3: 'Lemme *cor*, « cœur ».' }, r: 'COP-1' },
        { s: 'Marcus Marcus PROPN 3 nsubj; in in ADP 3 case; horto hortus NOUN 0 root; est sum AUX 3 cop', fr: 'Marcus est dans le jardin.', ask: [['err', 1, 4, 'nsubj']], e: 'Avec *sum*, un lieu est le prédicat et donc la tête : le sujet dépend de *horto*, pas de *est*, et *horto* n\'a pas de relation `obl:lmod` (LT-6). La proposition a le même arbre que *Marcus in horto* sans *est* (SV-1).', r: 'LT-6 SV-1' },
        { t: 'vf', q: 'Dans *Marcus in horto est*, *est* est la tête parce qu\'il signifie « se trouver ».', a: false, e: 'La norme ne suit pas ici la distinction de sens : un lieu avec *sum* est prédicat, et *sum* est `cop` (COP-1, LT-6). Un ablatif ou un groupe prépositionnel avec *sum* n\'est circonstant que s\'il répond à « quand ? » ou « pourquoi ? » (test 2 de COP).', r: 'COP-1 LT-6' },
        { t: 'qcm', q: 'Quel mot porte la négation, le sujet et les circonstants dans une proposition à copule ?', o: ['Le prédicat', '*sum*', 'Le sujet', 'Le premier mot de la proposition'], a: 0, e: 'Le prédicat est tête et porte tout ce qui dépend de la proposition ; *sum* `cop` n\'a pas de dépendant (COP-1).', r: 'COP-1' },
      ]
    },
    {
      titre: 'sum existentiel et auxiliaire',
      lecon: `- **Existentiel** : *sum* n'a aucun prédicat (*est deus* « Dieu existe », *fuit olim rex*). Il est alors **tête**, toujours \`AUX\` (COP-2). Un circonstant de temps (*olim*) ne compte pas comme prédicat.
- **Auxiliaire** : la forme verbale est tête (COP-3).
  - \`aux:pass\` au **parfait passif** (*laudatus est*) et dans la **périphrase obligative** (*delenda est*) ;
  - \`aux\` au **parfait des déponents** (*locutus est*) et au **futur périphrastique** (*facturus est*).
- **Test du participe** : sa catégorie décide, la même qu'il ait ou non *sum* (PTC-5, LD-4). *capta* est \`VERB\` : *sum* est \`aux:pass\`. *doctus*, *notus*, *apertus*, *paratus* sont \`ADJ\` par défaut dans la liste fermée : *sum* est \`cop\` (*doctus est* « il est savant »). Un agent en *ab*, un objet ou une complétive les rend \`VERB\` (*a magistro doctus est*).`,
      ex: [
        { s: 'est sum AUX 0 root; deus deus NOUN 1 nsubj', fr: 'Dieu existe.', ask: [['upos', 1], ['rel', 2, ['nsubj:pass', 'obj', 'xcomp']]], n: { 1: '*sum* est toujours `AUX`, même tête (COP-2).', 2: 'Le sujet de *sum* existentiel : `nsubj`.' }, r: 'COP-2' },
        { s: 'fuit sum AUX 0 root; olim olim ADV 1 advmod:tmod; rex rex NOUN 1 nsubj', fr: 'Il était une fois un roi.', ask: [['head', 3], ['rel', 2, ['advmod', 'advmod:lmod', 'cop']]], n: { 3: 'Aucun prédicat : *fuit* est existentiel et tête (COP-2).', 2: 'Le circonstant de temps n\'est pas un prédicat (COP-2) : adverbe de temps, `advmod:tmod` (LT-3).' }, r: 'COP-2 LT-3' },
        { s: 'urbs urbs NOUN 4 nsubj:pass; a ab ADP 3 case; Gallis Gallus PROPN 4 obl:agent; capta capio VERB 0 root; est sum AUX 4 aux:pass', fr: 'La ville a été prise par les Gaulois.', ask: [['rel', 5, ['cop', 'aux', 'root']], ['upos', 4]], n: { 5: 'Parfait passif : `aux:pass` (COP-3).', 4: 'Le participe a un agent : il est verbal, `VERB` (test de COP).' }, r: 'COP-3' },
        { s: 'Marcus Marcus PROPN 2 nsubj; doctus doctus ADJ 0 root; est sum AUX 2 cop', fr: 'Marcus est savant.', ask: [['upos', 2], ['rel', 3, ['aux:pass', 'aux', 'root']]], n: { 2: '« Savant », sans agent : participe lexicalisé de la liste fermée, `ADJ`, lemme *doctus* (test de COP, LJ-5).', 3: 'Le participe adjectival est un prédicat : *est* est `cop`.' }, r: 'COP-1 COP-3' },
        { s: 'consul consul NOUN 2 nsubj; locutus loquor VERB 0 root; est sum AUX 2 aux', fr: 'Le consul a parlé.', ask: [['rel', 3, ['aux:pass', 'cop', 'root']], ['rel', 1, ['nsubj:pass', 'obj']]], n: { 3: 'Parfait d\'un déponent : `aux`, non `aux:pass` (COP-3).', 1: 'Sujet d\'un déponent : `nsubj` (MOD-5).' }, r: 'COP-3 MOD-5' },
        { s: 'Caesar Caesar PROPN 2 nsubj; profecturus proficiscor VERB 0 root; est sum AUX 2 aux', fr: 'César va partir.', ask: [['rel', 3, ['aux:pass', 'cop', 'xcomp']], ['lemme', 2]], n: { 3: 'Futur périphrastique : `aux` (COP-3).', 2: 'Le participe futur a le lemme de son verbe, ici le déponent *proficiscor* (LV-9).' }, r: 'COP-3' },
        { s: 'Carthago Carthago PROPN 2 nsubj:pass; delenda deleo VERB 0 root; est sum AUX 2 aux:pass', fr: 'Carthage doit être détruite.', ask: [['rel', 3, ['aux', 'cop', 'root']], ['rel', 1, ['nsubj', 'obj']]], n: { 3: 'Périphrase obligative : `aux:pass` (COP-3, GER-5).', 1: 'Le sujet d\'une forme passive : `nsubj:pass`.', 2: 'L\'adjectif verbal a le lemme du verbe : *deleo* (LV-9).' }, r: 'COP-3 GER-5' },
        { t: 'tri', q: 'Relation de la forme de *sum* en italique :', cats: ['`cop`', '`aux`', '`aux:pass`', '`root` (existentiel)'], l: [['Caesar consul *erat*', 0], ['urbs capta *est*', 2], ['*est* deus', 3], ['locutus *est*', 1], ['facturus *est*', 1], ['delenda *est*', 2], ['Romae *est*', 0], ['mihi *est* liber', 0], ['*fuit* olim rex', 3], ['doctus *est* « il est savant »', 0], ['hortati *sunt*', 1], ['laudati *sunt* a patre', 2]], e: '`cop` dès qu\'il y a un prédicat (nom, adjectif, lieu, datif de possession, participe adjectival). `aux:pass` : parfait passif et adjectif verbal. `aux` : parfait des déponents et futur périphrastique. Tête : aucun prédicat (COP-1 à COP-3).', r: 'COP-1 COP-2 COP-3' },
        { t: 'qcm', q: '*epistula scripta est*. Comment trancher entre `aux:pass` et `cop` ?', o: ['On cherche si l\'on peut ajouter un agent ou un temps propre à l\'action (*a Marco*, *heri*) : si oui, `aux:pass`', 'On regarde si le participe est au neutre', 'On choisit toujours `cop`', 'On regarde si *est* précède ou suit le participe'], a: 0, e: '*epistula a Marco heri scripta est* est possible : le participe est verbal, `aux:pass` (test de COP). Dans le doute, on applique COP-3.', r: 'COP-3' },
      ]
    },
    {
      titre: 'fio, uideor, maneo : verbes pleins',
      lecon: `**Seul *sum* est copule** (COP-4). *fio*, *uideor*, *maneo*, *euado*, *nascor*, *appellor*, *dicor* sont des verbes pleins : ils sont **têtes**, de catégorie \`VERB\`, et leur attribut obligatoire est \`xcomp\` (PRD-2).

Le sujet suit la forme : \`nsubj\` pour *fio* et *uideor* (ACI-4), \`nsubj:pass\` pour un vrai passif (*appellatur*, *creatur*).`,
      ex: [
        { s: 'Marcus Marcus PROPN 3 nsubj; consul consul NOUN 3 xcomp; fit fio VERB 0 root', fr: 'Marcus devient consul.', ask: [['upos', 3], ['rel', 2, ['nsubj', 'obj', 'appos']]], n: { 3: '*fio* est un verbe plein, `VERB`, de lemme *fio* (COP-4, LV-4).', 2: 'L\'attribut d\'un verbe copulatif autre que *sum* : `xcomp` (PRD-2).' }, r: 'COP-4 PRD-2 LV-4' },
        { s: 'puella puella NOUN 3 nsubj; laeta laetus ADJ 3 xcomp; uidetur videor VERB 0 root', fr: 'La jeune fille paraît joyeuse.', ask: [['lemme', 3]], n: { 3: '*uideor* est tête, `VERB`, lemme *videor*, distinct de *video* (COP-4, LEM-2).', 2: 'Attribut : `xcomp` (PRD-2).' }, r: 'COP-4 PRD-2' },
        { s: 'amicitia amicitia NOUN 3 nsubj; firma firmus ADJ 3 xcomp; manet maneo VERB 0 root', fr: 'L\'amitié demeure solide.', ask: [['rel', 2, ['amod', 'obj', 'advcl']], ['head', 1]], n: { 2: 'Attribut de *maneo* : `xcomp` (PRD-2).', 1: 'Le sujet dépend de *manet*, tête (COP-4).' }, r: 'COP-4 PRD-2' },
        { s: 'Roma Roma PROPN 3 nsubj:pass; caput caput NOUN 3 xcomp; appellatur appello VERB 0 root', fr: 'Rome est appelée la capitale.', ask: [['rel', 1, ['nsubj', 'obj']], ['rel', 2]], n: { 1: '*appellatur* est un passif : `nsubj:pass`.', 2: 'Attribut du sujet d\'*appellor* : `xcomp` (PRD-2).' }, r: 'COP-4 PRD-2 GEN-6' },
        { t: 'tri', q: 'Quel mot est la tête de la proposition ?', cats: ['l\'attribut', 'le verbe'], l: [['*Marcus consul est*', 0], ['*Marcus consul fit*', 1], ['*Marcus laetus uidetur*', 1], ['*Marcus laetus erat*', 0], ['*Marcus rex appellatur*', 1], ['*Marcus amicus manet*', 1], ['*Marcus Romae est*', 0]], e: 'Avec *sum* copule, l\'attribut est tête (COP-1). Avec tout autre verbe copulatif, le verbe est tête et l\'attribut est `xcomp` (COP-4).', r: 'COP-1 COP-4' },
        { t: 'vf', q: '*uideor* « sembler » est annoté `AUX` et `cop`, comme *sum*.', a: false, e: 'UD ne réserve `cop` qu\'à une copule par langue : en latin, *sum*. *uideor* est `VERB` et tête (COP-4).', r: 'COP-4' },
      ]
    },
    {
      titre: 'Propositions sans verbe',
      lecon: `- **SV-1** : sans verbe ni copule, on analyse **comme si *sum* était écrit**. Le prédicat est tête, quelle que soit sa forme (nominatif, génitif, ablatif, groupe prépositionnel, adverbe). Aucun nœud vide n'est ajouté.
- **Quel mot est prédicat ?** Remettre *est*. Un adjectif accordé avec un nom est prédicat (*uita breuis*). Entre deux noms, le sujet est le défini (nom propre, pronom, nom avec déterminant).
- **SV-2** : si le verbe absent est un **verbe plein** (« alla », « dit », « donna »), c'est une **ellipse** : on promeut le reste le plus haut dans l'ordre \`nsubj\` > \`obj\` > \`obl:arg\` > \`obl\` > \`advmod\`…, et les autres restes en dépendent en \`orphan\` (ELL-1). Test : remettre *est* ; si le sens ne tient pas, c'est SV-2.
- **ELL-4** : si le verbe absent est *sum* dans un membre coordonné, on applique SV-1, et non l'ellipse : pas d'\`orphan\`.
- **SV-3** : un titre, une adresse, une exclamation d'un seul syntagme : sa tête est la racine.`,
      ex: [
        { s: 'uita vita NOUN 2 nsubj; breuis brevis ADJ 0 root', fr: 'La vie est brève.', ask: [['head', 1], ['lemme', 2]], n: { 1: 'On remet *est* : *uita breuis est*. L\'adjectif est prédicat et tête (SV-1).', 2: 'Lemme avec *v* : *brevis*.' }, r: 'SV-1' },
        { s: 'Caesar Caesar PROPN 2 nsubj; consul consul NOUN 0 root', fr: 'César (est) consul.', ask: [['head', 1]], n: { 1: 'Entre deux noms, le défini (le nom propre) est le sujet ; l\'autre est prédicat et tête (test 2 de SV).' }, r: 'SV-1' },
        { s: 'Marcus Marcus PROPN 0 root; Romam Roma PROPN 1 orphan', fr: 'Marcus (alla) à Rome.', ask: [['rel', 2, ['obl:lmod', 'nmod', 'obj']], ['head', 1]], n: { 2: 'Le verbe absent est un verbe plein (« alla ») : ellipse. Le sujet est promu tête, l\'autre reste en dépend en `orphan` (SV-2, ELL-1).', 1: 'Le reste promu prend la place du verbe : ici la racine.' }, r: 'SV-2 ELL-1' },
        { s: 'ego ego PRON 0 root; tibi tu PRON 1 orphan; librum liber NOUN 1 orphan', fr: 'Moi, (je te donne) un livre.', ask: [['head', 3], ['rel', 2, ['obl:arg', 'nmod', 'obj']]], n: { 3: 'Ellipse d\'un verbe plein (« je donne ») : l\'ordre `nsubj` > `obj` > `obl:arg` promeut *ego* (ELL-1).', 2: 'Les autres restes : `orphan` du reste promu.' }, r: 'ELL-1 SV-2' },
        { s: 'tibi tu PRON 2 orphan; librum liber NOUN 0 root', fr: '(Je) te (donne) un livre.', ask: [['head', 1], ['rel', 1, ['obl:arg', 'obj', 'nmod']]], n: { 1: 'Sans sujet, `obj` passe avant `obl:arg` : *librum* est promu, *tibi* devient `orphan` (ELL-1).' }, r: 'ELL-1' },
        { s: 'Marcus Marcus PROPN 2 nsubj; laetus laetus ADJ 0 root; est sum AUX 2 cop; et et CCONJ 6 cc; Gaius Gaius PROPN 6 nsubj; tristis tristis ADJ 2 conj', fr: 'Marcus est joyeux, et Gaius triste.', ask: [['rel', 5, ['orphan', 'conj', 'nmod']], ['head', 4]], n: { 5: 'Le verbe absent du second membre est *sum* : on applique SV-1, pas l\'ellipse. *Gaius* est un vrai `nsubj` (ELL-4).', 4: 'La conjonction dépend de la tête de son membre (CO-1).', 6: '*tristis* est le prédicat du second membre, `conj` du premier prédicat.' }, r: 'ELL-4 SV-1 CO-1' },
        { s: 'de de ADP 2 case; amicitia amicitia NOUN 0 root', fr: 'De l\'amitié (titre).', ask: [['head', 1], ['head', 2]], n: { 1: 'La préposition dépend du nom qu\'elle introduit (PRE-1).', 2: 'Un titre d\'un seul syntagme : sa tête est la racine (SV-3).' }, r: 'SV-3 PRE-1' },
        { s: 'Marcus Marcus PROPN 2 nsubj; domi domus NOUN 0 root Case=Loc|Gender=Fem|Number=Sing', fr: 'Marcus (est) à la maison.', ask: [['err', 1, 2, 'orphan']], e: 'Le verbe sous-entendu est *sum* (« Marcus est à la maison ») : on applique SV-1, et le lieu prédicat est tête. Il n\'y a ni ellipse ni `orphan` (ELL-4, SV-1).', r: 'SV-1 ELL-4' },
        { t: 'tri', q: 'Quel est le verbe sous-entendu ? Choisissez la règle.', cats: ['SV-1 (*sum*)', 'SV-2 (verbe plein : ellipse)'], l: [['*uita breuis*', 0], ['*Petrus ad eam* « Pierre alla vers elle »', 1], ['*Marcus domi*', 0], ['*mihi liber* « j\'ai un livre »', 0], ['*ego tibi librum* « je te donne un livre »', 1], ['*hic finis* « ici est la limite »', 0], ['*Marcus Romam* « Marcus alla à Rome »', 1], ['*Caesar consul*', 0]], e: 'Test : remettre *est*. Si la phrase garde son sens, SV-1 ; sinon, le verbe absent est plein (*ait*, *uenit*, *dedit*) et l\'ellipse s\'applique (SV-2, ELL-1).', r: 'SV-1 SV-2' },
        { t: 'qcm', q: 'Dans une proposition sans verbe, ajoute-t-on un nœud vide pour *sum* ?', o: ['Non : le prédicat devient tête, aucun nœud n\'est ajouté', 'Oui, un nœud vide `AUX` en `cop`', 'Oui, mais seulement au présent', 'Non : le sujet devient tête'], a: 0, e: 'Aucun nœud vide n\'est ajouté ; l\'arbre est celui qu\'on aurait avec *sum*, moins *sum* (SV-1).', r: 'SV-1' },
      ]
    },
    {
      titre: 'Une proposition sujet d\'un prédicat',
      lecon: `Dans *facile est uincere*, *tempus est abire*, *utile est legere*, la proposition est le **sujet** du prédicat nominal : elle en dépend en \`csubj\`, et non en \`acl\` ou \`ccomp\` (CN-4). Le prédicat (*facile*, *tempus*) reste la tête, *est* est \`cop\`.

**Test** : remplacer la proposition par *hoc* (« *hoc facile est* »). Si cela convient, elle est le sujet.`,
      ex: [
        { s: 'facile facilis ADJ 0 root; est sum AUX 1 cop; uincere vinco VERB 1 csubj', fr: 'Il est facile de vaincre.', ask: [['rel', 3, ['ccomp', 'xcomp', 'acl']], ['head', 2]], n: { 3: '*hoc facile est* : la proposition est le sujet du prédicat, `csubj` (CN-4).', 2: '*facile* est le prédicat : *est* en dépend en `cop`.' }, r: 'CN-4 COP-1' },
        { s: 'tempus tempus NOUN 0 root; est sum AUX 1 cop; abire abeo VERB 1 csubj', fr: 'Il est temps de partir.', ask: [['rel', 3, ['acl', 'ccomp', 'nsubj']]], n: { 3: 'Le nom prédicat *tempus* a pour sujet la proposition : `csubj`, et non `acl` (CN-4).' }, r: 'CN-4' },
        { t: 'tri', q: 'L\'infinitif en italique est-il sujet (`csubj`) ou complément (`xcomp`) ?', cats: ['`csubj`', '`xcomp`'], l: [['facile est *uincere*', 0], ['tempus est *abire*', 0], ['paratus sum *pugnare*', 1], ['utile est *discere*', 0], ['dignus est *laudari*', 1], ['turpe est *fugere*', 0]], e: 'Si le prédicat n\'a pas d\'autre sujet et que *hoc* peut remplacer la proposition, celle-ci est `csubj` (CN-4). Si l\'adjectif a son propre sujet (*ego paratus sum*) et que l\'infinitif le partage, c\'est `xcomp` (CN-2).', r: 'CN-4 CN-2' },
      ]
    }
  ]
});
