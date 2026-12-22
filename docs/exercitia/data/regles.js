/* Généré par scripts/exercitia.mjs regles : ne pas modifier à la main. */
EXERCITIA.regles = {
 "GEN-1": {
  "f": "Principes de décision",
  "t": "Priorité des règles. Une règle propre à une construction l'emporte sur une règle générale. Une règle de la fiche de la construction l'emporte sur un renvoi fait par une autre fiche. Si deux fiches se contredisent encore, la règle qui porte sur le mot le plus spécifique (lemme nommé dans la règle) l'emporte sur celle qui porte sur une classe."
 },
 "GEN-2": {
  "f": "Principes de décision",
  "t": "Texte. On annote le texte de l'édition tel qu'il est, avec sa ponctuation et sa division en phrases (EX-7), sans corriger ni compléter. Un mot ajouté par l'éditeur entre crochets obliques est annoté comme un mot du texte. Une lacune et un mot endommagé relèvent d'EX-8. Des mots collés par erreur sont séparés en tokens, sans changer le texte (SEG-8)."
 },
 "GEN-3": {
  "f": "Principes de décision",
  "t": "Lecture. Quand le texte admet plusieurs analyses de sens différent (ambiguïté réelle, et non hésitation de l'annotateur), on suit la traduction de référence du corpus. S'il n'y en a pas, on choisit la lecture que donnent les commentaires usuels. Sinon, on prend le choix par défaut que donne la fiche ou le lemme concernés (LH-4), et, s'il n'y en a pas, on applique GEN-4 à GEN-7. On signale le cas par `Doubt=Yes` dans MISC (la `NOTE doute` d'adnotationes-latinae). L'arbre ainsi choisi est l'arbre de référence, et chaque autre lecture est gardée comme arbre alternatif dans un fichier compagnon (AMB-1 à AMB-7)."
 },
 "GEN-4": {
  "f": "Principes de décision",
  "t": "Rattachement. Quand un dépendant peut se rattacher à deux têtes sans changer le sens (par exemple un circonstant entre une principale et une infinitive), on le rattache à la tête la plus basse dans l'arbre, c'est-à-dire au verbe subordonné. Pour un dépendant commun à des conjoints, CO-4 s'applique. Entre deux têtes de même niveau, on prend la plus proche dans l'ordre linéaire, et en cas d'égalité, celle de gauche."
 },
 "GEN-5": {
  "f": "Principes de décision",
  "t": "Argument ou circonstant. Un complément n'est un argument (`obj`, `obl:arg`, `ccomp`, `xcomp`) que si le test de la fiche concernée est positif (OBQ-1, UT-1, ACI-2). En cas de doute, il est circonstant : `obl`, `advcl`, `advmod`."
 },
 "GEN-6": {
  "f": "Principes de décision",
  "t": "Sous-type. Un sous-type (`obl:lmod`, `obl:tmod`, `advmod:tmod`, `advcl:pred`, `acl:relcl`…) n'est employé que si sa condition est remplie. En cas de doute, on emploie la relation de base (`obl`, `advmod`, `advcl`, `acl`), sauf pour `:relcl`, `:pass` et `:agent`, qui dépendent de la forme et se décident toujours."
 },
 "GEN-7": {
  "f": "Principes de décision",
  "t": "Reconstruction. On ne restitue un mot absent que dans les cas prévus : *sum* (SV-1) et le verbe d'un membre elliptique (ELL-1). On n'ajoute jamais de nœud vide. On ne suppose pas d'ellipse quand la phrase s'analyse sans elle (CMP-2)."
 },
 "GEN-8": {
  "f": "Principes de décision",
  "t": "Catégorie et lemme. Les listes fermées des fiches décident d'abord (DET-1, LEM-5). À défaut, on suit l'entrée du Vocabularium qui correspond au sens du passage (LEM-1, SUB-1). En règle générale, la catégorie dépend du lemme, et non de l'emploi. Les fiches nomment elles-mêmes les mots dont la catégorie suit l'emploi : les mots tantôt préposition, tantôt adverbe (PRE-4), l'interrogatif, les indéfinis en *qu-* et le relatif (DET-3), *an* (INT-4), *uero* et *ergo* (PAR-2), *tam* et *quam* (COR-5), les participes lexicalisés (PTC-5), les noms que le Vocabularium n'a que comme adjectifs, *senex*, *adulescens*… (SUB-1), et les coordonnants et subordonnants à plusieurs emplois : *et* et *uel* « aussi, même » `ADV` (FOC-2), *cum* et *tum* `CCONJ` dans *cum… tum* (CO-6), *ut* et *ita* `CCONJ` entre deux constituants (CO-14), *cum* « où » `ADV` après un nom de temps (REL-12), *qui* de souhait `ADV` (MOD-8), *ut* exclamatif `ADV` (INT-9), *modo* « pourvu que » `SCONJ` (FOC-4), *atque* `SCONJ` après un mot d'identité ou de différence (CMP-1), *licet* « bien que » `SCONJ` (CIR-2), *ubi*, *quo*, *quando* et *quotiens* `SCONJ` quand ils introduisent une circonstancielle, `ADV` ailleurs (CIR-2, CIR-3, INT-1), *quamuis* et *quamlibet* `ADV` de degré (CMP-7), *quin* « pourquoi ne… pas » `ADV` (QQ-5), *quod* `PART` dans *quod si* (FIX-4). Un préverbe séparé de son verbe est `ADV` (ORD-4). *necesse* est `ADJ` et *mane* `ADV`, bien que le Vocabularium les note noms ; *nedum* est `CCONJ` (CO-12), bien qu'il le note `SCONJ`."
 },
 "GEN-9": {
  "f": "Principes de décision",
  "t": "Structure informationnelle. Thème, focus et topique ne sont annotés que par `dislocated` (EX-1) et `advmod:emph` (FOC-1). L'ordre des mots n'est pas encodé (ORD-1). Aucune autre relation ni aucun trait ne marque la saillance."
 },
 "GEN-10": {
  "f": "Principes de décision",
  "t": "Accord. L'accord aide à trouver la tête d'un adjectif, mais ne décide jamais d'une relation à lui seul. Un verbe accordé selon le sens (*pars militum capti sunt*), avec le conjoint le plus proche (*dixit hoc Zosippus et Ismenias*), avec l'attribut (*amantium irae amoris integratio est*) ou avec un groupe en *cum* (*Syrus cum illo consusurrant*) garde le même sujet, noté comme si l'accord était régulier. Les traits (`Number`, `Gender`) notent la forme écrite."
 },
 "AMB-1": {
  "f": "Ambiguïté du texte : arbres alternatifs",
  "t": "Ambiguïté ou hésitation. On distingue deux cas."
 },
 "AMB-2": {
  "f": "Ambiguïté du texte : arbres alternatifs",
  "t": "Arbre de référence. Le fichier principal contient exactement un arbre par phrase. En cas d'ambiguïté, c'est l'arbre de la lecture que choisit GEN-3 : la traduction de référence, puis les commentaires usuels, puis le choix par défaut de la fiche ou du lemme concernés. Les mots dont l'analyse change d'une lecture à l'autre, y compris par la seule colonne `DEPS` (CO-9), portent `Doubt=Yes` dans MISC. `Doute=…` (lemme hors Vocabularium, homonyme indécidable, lacune) marque au contraire un doute sans arbre alternatif. La phrase porte en commentaire la liste de ses alternatives : `# alt = b`, ou `# alt = b c` s'il y en a plusieurs."
 },
 "AMB-3": {
  "f": "Ambiguïté du texte : arbres alternatifs",
  "t": "Arbre alternatif. Chaque autre lecture est un arbre complet et valide en UD. Il a les mêmes mots, sauf si l'ambiguïté porte sur le découpage lui-même (*quin* ou *qui ne*). Il porte toutes les colonnes, et il est écrit dans un fichier compagnon qui a le même nom que le fichier principal, avec l'extension `.alt.conllu`. Ses commentaires :"
 },
 "AMB-4": {
  "f": "Ambiguïté du texte : arbres alternatifs",
  "t": "Un arbre par ambiguïté. Un arbre alternatif diffère de la référence sur une seule ambiguïté. Tout le reste est identique, au mot près. Deux ambiguïtés indépendantes dans une phrase donnent deux arbres (`~b`, `~c`), et non les quatre combinaisons. Celles-ci se calculent par script si l'on en a besoin. Si les ambiguïtés dépendent l'une de l'autre, parce que le choix de l'une change l'analyse de l'autre, on écrit un arbre par combinaison possible."
 },
 "AMB-5": {
  "f": "Ambiguïté du texte : arbres alternatifs",
  "t": "Seuil d'ouverture. On ouvre une lecture alternative si elle remplit l'une de ces conditions :"
 },
 "AMB-6": {
  "f": "Ambiguïté du texte : arbres alternatifs",
  "t": "Usage. Les comptages, les fréquences et les entraînements se font sur les arbres de référence seuls, et la phrase compte une fois. On évalue un analyseur ou un annotateur contre la meilleure des analyses de la phrase. Son analyse est comparée à la référence et à chacun des arbres alternatifs, et l'on retient le score le plus haut. Une recherche dans le corpus peut porter sur les deux fichiers."
 },
 "AMB-7": {
  "f": "Ambiguïté du texte : arbres alternatifs",
  "t": "Lemme seul. Une ambiguïté qui ne porte que sur le lemme, à catégorie et à syntaxe égales (*malum* « mal » ou « pomme », *populus* « peuple » ou « peuplier » sans accord), suit la même règle. L'arbre alternatif ne diffère alors que par LEMMA et par l'identifiant `Lemme=` en MISC. Si le sens reste indécidable faute de contexte (fragment, texte corrompu), on n'ouvre pas d'alternative, et LH-6 s'applique : le plus bas numéro, avec `Doute=homonyme`."
 },
 "COP-1": {
  "f": "Copule : sum",
  "t": "*sum* (UPOS `AUX`, lemme *sum*) est `cop` dès qu'il a un prédicat et qu'il n'est pas auxiliaire (COP-3). Le prédicat est la tête de la proposition. Il porte le sujet (`nsubj`), la négation, les circonstants et la relation de la proposition dans la phrase. Peuvent être prédicat :"
 },
 "COP-2": {
  "f": "Copule : sum",
  "t": "*sum* n'est tête (toujours `AUX`) que s'il n'a aucun prédicat : emploi existentiel (*fuit olim senex*, *est deus*, *sunt qui dicant*). Un circonstant de temps (*olim*) ne compte pas comme prédicat. *sum* est aussi tête quand son attribut est une relative sans antécédent (*hoc est quod uolo*) : la relative en dépend en `xcomp:relcl` (REL-2)."
 },
 "COP-3": {
  "f": "Copule : sum",
  "t": "*sum* auxiliaire. Il est `aux:pass` au parfait passif (*laudatus est*) et dans la périphrase obligative (*delenda est*). Il est `aux` au parfait des déponents (*locutus est*) et au futur périphrastique (*facturus est*). La forme verbale est la tête. COP-3 l'emporte sur COP-1 : quand *sum* est auxiliaire, un lieu, un ablatif ou un datif dépend de la forme verbale et n'est pas prédicat (*Romae occisus est* : *occisus* tête, *Romae* dépendant d'*occisus*)."
 },
 "COP-4": {
  "f": "Copule : sum",
  "t": "Seul *sum* est copule. *fio*, *uideor*, *maneo*, *euado*, *nascor*, *appellor* et *dicor* sont des verbes pleins : ils sont têtes, et leur attribut est `xcomp`."
 },
 "COP-5": {
  "f": "Copule : sum",
  "t": "Nom propre avec *nomen est* (*nomen mihi est Phronesium*, *cui Veterum nomen est*) : le nom donné est le prédicat, donc la tête, qu'il s'accorde avec *nomen* (nominatif), avec la personne (datif) ou qu'il soit au génitif. *nomen* est son `nsubj`, la personne au datif son `obl` (OBQ-3). Cette règle l'emporte sur l'ordre de COP-1, qui ferait du nom propre le sujet. Avec *nomen do*, *indo*, *impono* (*Gelasimo nomen mi indidit*), *nomen* est `obj`, la personne `obl:arg`, et le nom donné est `xcomp` du verbe, à quelque cas qu'il soit (OC-6) ; au passif, *nomen* est `nsubj:pass`."
 },
 "COP-6": {
  "f": "Copule : sum",
  "t": "Phrases clivées. *Charilaus fuit qui uenit*, *quis est qui reuocat ?* : *sum* a pour attribut une relative autonome ; il est la tête (COP-2), le terme mis en relief est `nsubj`, la relative `xcomp:relcl`. Il en va de même de *hoc est quod*, *quid est quod*, *quid est cur* « voilà pourquoi, pourquoi donc », où *quod* est un accusatif adverbial du relatif, `obl` dans sa proposition. Si la relative dit seulement quelle sorte de personne ou de chose existe (*nemo est qui nesciat*, *nihil est quod timeas*, subjonctif), elle est `acl:relcl` du pronom (REL-1). Si le terme mis en relief est un adverbe ou un groupe circonstanciel (*non temere est quod coruos cantat*, *iam diu est cum…*, *tertius dies est quod…*, *inde est quod*), il est le prédicat, donc la tête, *est* est `cop`, et la proposition en *quod* ou *cum* est `csubj`, avec son subordonnant pour `mark`."
 },
 "COP-7": {
  "f": "Copule : sum",
  "t": "*sum* + participe. Si le participe est `ADJ` selon PTC-5 (*sapiens est*, *patiens est*, *doctus est*, *paratus est*), *sum* est `cop` (COP-1). S'il est `VERB`, la suite est une seule expression verbale : le participe est la tête, et *sum* est `aux` au participe présent (*bibentes sunt*, *erat docens*), `aux:pass` ou `aux` au participe parfait (COP-3). Au parfait passif, *sum* reste `aux:pass` à tous ses temps (*laudatus fui*, *deletum fuisse*), y compris à l'infinitif *fore* (*dices deceptum fore*)."
 },
 "ABS-1": {
  "f": "Ablatif absolu",
  "t": "Le prédicat de l'ablatif absolu est la tête du groupe. Il dépend du prédicat de la proposition principale en `advcl:abs`. Ce prédicat est un participe (*urbe capta*), un nom (*Caesare duce*, *me consule*) ou un adjectif (*Hannibale uiuo*). Un nom de l'esprit, du corps ou du vêtement du sujet avec un participe (*demisso capite discessit*) relève de PRD-6."
 },
 "ABS-2": {
  "f": "Ablatif absolu",
  "t": "Le nom à l'ablatif est le sujet de ce prédicat. Il est `nsubj:pass` si le prédicat est un participe passif (*urbe capta*). Il est `nsubj` dans tous les autres cas : participe actif ou déponent (*regnante Hludouuico*, *duce profecto*), nom ou adjectif prédicat."
 },
 "ABS-3": {
  "f": "Ablatif absolu",
  "t": "Un participe à l'ablatif sans nom (*audito*, *comperto*, *cognito quod…*) est encore `advcl:abs`. La proposition qui en dépend est son sujet (`csubj:pass`)."
 },
 "ABS-4": {
  "f": "Ablatif absolu",
  "t": "Le nominatif absolu et l'accusatif absolu (Pinkster II, § 16.95 et § 16.97) suivent les mêmes règles, avec `advcl:abs`. Le génitif absolu (§ 16.96) aussi."
 },
 "ABS-5": {
  "f": "Ablatif absolu",
  "t": "Le relatif de liaison dans un ablatif absolu (*quibus rebus cognitis*) garde sa fonction de sujet (`nsubj:pass` de *cognitis*). Sa proposition est la racine de la phrase (REL-4)."
 },
 "ABS-6": {
  "f": "Ablatif absolu",
  "t": "Subordonnant dans l'ablatif absolu (*quasi re bene gesta*, *nisi munitis castris*, *quamuis repugnante populo*) : il est `mark` du prédicat, comme devant un verbe fini, et le groupe reste `advcl:abs`, puisque ce sous-type dépend de la forme (GEN-6). Devant un participe ou un adjectif accordé avec un nom de la principale (*quamquam fessus*, *quasi praeteriens*), il n'y a pas d'ablatif absolu : CIR-6 ou COR-2."
 },
 "ACI-1": {
  "f": "Proposition infinitive",
  "t": "La proposition infinitive (accusatif + infinitif) a pour tête l'infinitif. Celui-ci dépend du verbe principal en `ccomp` si la proposition est objet, en `csubj` si elle est sujet (*necesse est*, *oportet*, *constat*), et en `csubj:pass` si elle est sujet d'un verbe passif (*traditur*, *dicitur*, *creditur*), comme en IMP-5. L'accusatif est le sujet de l'infinitif : `nsubj`, ou `nsubj:pass` si l'infinitif est passif. Cela vaut aussi sans accusatif exprimé, quand le sujet de l'infinitif n'est pas celui du verbe principal : sujet laissé au contexte (*iubet abire*, ACI-3) ou infinitif sans sujet (*spero fore ut uincas*, UT-4). Si le sujet est celui du verbe principal, ACI-2 s'applique. Si un pronom annonce l'infinitive (*illud scio, te errare*), elle dépend de ce pronom en `acl` (QQ-3)."
 },
 "ACI-2": {
  "f": "Proposition infinitive",
  "t": "Un infinitif sans sujet propre, dont le sujet est celui du verbe principal (*possum*, *uolo* sans accusatif, *incipio*, *debeo*, *statuo*), est `xcomp`. Il l'est aussi après *habeo* « avoir à, pouvoir » (*habeo dicere*)."
 },
 "ACI-3": {
  "f": "Proposition infinitive",
  "t": "Verbes d'ordre et de permission. L'accusatif peut être le destinataire de l'ordre ou de la permission : il est alors l'objet du verbe principal, et l'infinitif est `xcomp`."
 },
 "ACI-4": {
  "f": "Proposition infinitive",
  "t": "Nominatif + infinitif (*dicitur esse*, *uidetur fecisse*) : le nominatif est le sujet du verbe principal (`nsubj:pass` de *dicitur*, `nsubj` de *uidetur*), et l'infinitif est `xcomp`."
 },
 "ACI-5": {
  "f": "Proposition infinitive",
  "t": "Un infinitif racine reste racine : discours indirect continu, infinitif de narration, infinitif d'ordre. L'accusatif y garde la relation `nsubj`."
 },
 "ACI-6": {
  "f": "Proposition infinitive",
  "t": "Infinitif de but, après un verbe de mouvement ou après *do*, *ministro* (*abiit uisere*, *bibere da*, *aurum arcessere ibit*) : il est `advcl` du verbe, comme le supin (SUP-2), et non `xcomp`. Test : on peut le remplacer par *ut* + subjonctif ou par un supin."
 },
 "GER-1": {
  "f": "Gérondif et adjectif verbal",
  "t": "Gérondif et adjectif verbal sont `VERB`, sous le lemme du verbe. Le gérondif a `VerbForm=Ger`, l'adjectif verbal `VerbForm=Gdv`."
 },
 "GER-2": {
  "f": "Gérondif et adjectif verbal",
  "t": "L'adjectif verbal accordé à un nom forme une proposition « dominante » dont il est la tête (*ad pacem petendam* : *petendam* tête). Le nom est son sujet en `nsubj:pass`. Il en va de même au génitif (*pacis petendae causa*) et au datif. Il en va autrement quand le nom est lui-même l'objet du verbe (*curo pontem faciendum* : GER-4), et quand l'adjectif verbal est épithète ou prédicatif (*uir laudandus*, *libros legendos misit* : GER-6). Dans *ab urbe condita*, le participe parfait est traité de même (PTC-3)."
 },
 "GER-3": {
  "f": "Gérondif et adjectif verbal",
  "t": "Une préposition qui introduit un gérondif ou un adjectif verbal (*ad*, *in*, *de*, *ob*) est `mark` de la forme en *-nd-*. Le gérondif garde ses compléments verbaux (*ad pugnandum*, *cupiditas agros uastandi* : *agros* `obj`)."
 },
 "GER-4": {
  "f": "Gérondif et adjectif verbal",
  "t": "Relation du groupe dans la phrase :"
 },
 "GER-5": {
  "f": "Gérondif et adjectif verbal",
  "t": "Périphrase obligative (*delenda est Carthago*) : l'adjectif verbal est tête, *sum* est `aux:pass` (COP-3). Le datif d'agent est `obl:agent` (AG-2)."
 },
 "GER-6": {
  "f": "Gérondif et adjectif verbal",
  "t": "Dans deux emplois, l'adjectif verbal accordé n'est pas la tête du groupe : le nom garde sa relation dans la phrase."
 },
 "GER-7": {
  "f": "Gérondif et adjectif verbal",
  "t": "Forme en *-ndum est* impersonnelle avec un objet à l'accusatif (*agitandum est uigilias*, *aeternas poenas timendum est*) : la forme en *-ndum* est la tête, *est* est `aux:pass` (GER-5), et l'accusatif est `obj`. Il n'y a pas de sujet. *habeo* + gérondif (*pugnandum habebam* « je devais combattre ») : le gérondif est `xcomp` de *habeo*."
 },
 "GER-8": {
  "f": "Gérondif et adjectif verbal",
  "t": "Nom au génitif auprès d'un gérondif au génitif qui ne s'accorde pas avec lui (*lucis tuendi copia*, *eius uidendi cupidus*) : le gérondif suit GER-4 (`acl` du nom, `xcomp` de l'adjectif), et le génitif dépend du même nom ou adjectif, en `nmod` ou `obl:arg`. Il n'est pas `obj` du gérondif, qui demanderait l'accusatif."
 },
 "CO-1": {
  "f": "Coordination par -que",
  "t": "Le premier conjoint est la tête de la coordination. Chacun des suivants dépend de lui en `conj`."
 },
 "CO-2": {
  "f": "Coordination par -que",
  "t": "Une conjonction de coordination (`CCONJ`, `cc`) dépend de la tête du conjoint qu'elle introduit, et non du mot auquel elle est attachée. C'est le cas de *et*, *atque*, *ac*, *-que*, *aut*, *uel*, *-ue*, *siue*, *seu*, *an* (INT-4), *nec*, *neque*, *neue*, *neu*, *sed*, *at*, *ast*, *atqui*, *uerum*, *ceterum*, *nedum* (CO-12). *cum* + ablatif n'est jamais un coordonnant, même avec un verbe au pluriel (*Syrus cum illo consusurrant* : *illo* `obl`, GEN-10). *immo*, *magis*, *potius* correctifs sont des adverbes, `ADV` `advmod` (PAR-4, CMP-11). Dans *studiisque ardentibus ausum talia deposcunt*, *que* est rattaché à *deposcunt*. Dans une coordination à deux termes (*et… et*, *neque… neque*, *aut… aut*), chaque conjonction dépend de la tête de son propre conjoint, le premier compris."
 },
 "CO-3": {
  "f": "Coordination par -que",
  "t": "*-que*, *-ue* et *-ne* forment avec leur hôte un mot multi-token (`4-5 uirumque` → `uirum` + `que`). *neque*, *nec* et *atque* restent un seul mot."
 },
 "CO-4": {
  "f": "Coordination par -que",
  "t": "Un dépendant commun à tous les conjoints dépend du premier conjoint, quelle que soit sa place, même s'il suit le dernier conjoint (*nutrit et fouet eam* : *eam* → *nutrit*). Un dépendant propre à un conjoint dépend de ce conjoint. Le partage est noté selon CO-9."
 },
 "CO-5": {
  "f": "Coordination par -que",
  "t": "Les conjoints juxtaposés sans conjonction sont aussi `conj`, à condition d'avoir la même fonction, d'être sur le même plan et de ne pas désigner la même chose (*ueni, uidi, uici*). Deux noms au même cas qui désignent la même entité sont une apposition (NOM-3). Deux propositions indépendantes juxtaposées sans rapport de série sont `parataxis` : incise, explication ou justification (le lien se rendrait par *nam* ou *enim*, non par *et*), discours direct introduit sans verbe. La relation adversative (*nolo uictimas; agninis placari uolo*), qu'on rendrait par *sed* ou *at*, reste `conj`."
 },
 "CO-6": {
  "f": "Coordination par -que",
  "t": "Les couples *non solum… sed etiam*, *cum… tum* et *et… et* sont des coordinations. *non* est `advmod:neg`, *solum* et *etiam* sont `advmod:emph` (FOC-1), *sed* est `cc`, *cum* et *tum* `cc`. *cum… tum* n'est une coordination qu'entre deux termes de même fonction (*cum in pace tum in bello*) ; *cum* + verbe fini… *tum* est une temporelle avec corrélatif (CIR-4)."
 },
 "CO-7": {
  "f": "Coordination par -que",
  "t": "Coordination épitactique, c'est-à-dire une précision ajoutée par un coordonnant sans conjoint correspondant dans ce qui précède (*multa euenient, et merito meo* ; *prohibiti estis, et prohibiti summa cum iniuria* ; *ueteranos tueri debeo, sed eos quibus sanitas est* ; *idque*, *et quidem*). La précision dépend de la tête de ce qu'elle précise en `conj:expl`, et le coordonnant est son `cc` (norme adnotationes-latinae). Si la précision n'a pas de verbe, son premier reste est la tête selon ELL-1. Sans coordonnant, il n'y a pas de coordination épitactique : la précision est `appos` si elle est nominale (NOM-3), `parataxis` si c'est une proposition (CO-5). La reformulation par *id est*, *scilicet*, *uidelicet* relève de PAR-5."
 },
 "CO-8": {
  "f": "Coordination par -que",
  "t": "Un mot répété à la suite sans coordonnant pour l'insistance (*iam iam*, *ego ego*, *i i*) : la répétition dépend du premier mot en `flat:redup`. Avec un coordonnant (*iam iamque*, *magis magisque*, *etiam atque etiam*), c'est une coordination ordinaire (CO-1, CO-2)."
 },
 "CO-9": {
  "f": "Coordination par -que",
  "t": "Un argument partagé par des prédicats coordonnés est noté dans la couche enrichie (colonne `DEPS`). Cela concerne `nsubj`, `nsubj:pass`, `csubj`, `csubj:pass`, `obj`, `ccomp`, `xcomp` et `obl:arg`. L'arbre de base reste celui de CO-4. Dans `DEPS`, l'argument reçoit sa relation à chacun des conjoints qui le partagent (*bellum indixit aut intulit* : *bellum* a `obj` vers *indixit* et `obj` vers *intulit*). Un dépendant sans cette propagation est propre au premier conjoint. Dans une phrase où l'on propage, la colonne `DEPS` de chaque mot reprend sa tête et sa relation de base (`HEAD:DEPREL`), et les relations propagées s'y ajoutent. Dans les autres phrases, `DEPS` vaut `_`. Si le partage dépend de l'interprétation (*accepit panem et benedixit* : bénir le pain, ou bénir Dieu), c'est une ambiguïté du texte (AMB-1 à AMB-7). L'arbre de référence suit la lecture que choisit GEN-3, et à défaut ne propage pas. L'autre lecture est un arbre alternatif qui ne diffère de la référence que par la colonne `DEPS`. L'argument partagé porte `Doubt=Yes` dans les deux arbres. Les circonstants (`obl`, `advmod`, `advcl`) ne sont pas propagés."
 },
 "CO-10": {
  "f": "Coordination par -que",
  "t": "Les conjoints n'ont pas à être de même catégorie. Il suffit qu'ils aient la même fonction au même niveau (pour des fonctions différentes, voir CO-13) : adverbe et nom (*recte atque ordine*), groupe prépositionnel et adverbe (*ex animo ac uere*), adverbe et proposition (*nunc et dum nocte premuntur*), nom et proposition (*consanguinitate et quod…*). Chaque conjoint garde sa catégorie et ses dépendants (`case`, `mark`), et le second est `conj` du premier (CO-1). Une préposition employée sans régime après un groupe prépositionnel (*in urbe et extra*) est un adverbe (PRE-4), `conj` du nom. En revanche, deux mots juxtaposés à des niveaux différents (*ibi tum*, *multi ciues boni*) ne sont pas coordonnés : chacun dépend de sa tête."
 },
 "CO-11": {
  "f": "Coordination par -que",
  "t": "Coordination à étages : un groupe de conjoints est lui-même coordonné à un autre terme (*peditesque equitesque et classis*, *ferro ignique uel fame*, *a et b, aut c et d*). Chaque groupe suit CO-1 : son premier terme en est la tête, et ses autres termes en dépendent. Entre les groupes, la tête du second dépend de la tête du premier en `conj`. La conjonction dépend de la tête de ce qu'elle introduit (CO-2). Les conjonctions et la ponctuation montrent les groupes ; si elles ne les montrent pas, la coordination est à un seul étage."
 },
 "CO-12": {
  "f": "Coordination par -que",
  "t": "*nedum* « encore moins, sans parler de » est un coordonnant entre deux termes ou deux propositions : `CCONJ` `cc` du second, qui est `conj` du premier (*satrapa numquam sufferre queat, nedum tu possis*, *in uestitu, nedum in uita*). Le verbe subjonctif ne change rien. Dans *nedum ut*, *ut* est `mark` du second conjoint."
 },
 "CO-13": {
  "f": "Coordination par -que",
  "t": "Coordination de fonctions différentes. Un coordonnant peut relier deux constituants dont chacun aurait sa propre relation avec la même tête (*quo tempore aut qua in re*, *quis et quando*, *et plura et a pluribus dicta*). La forme décide : le second est `conj` du premier, garde son cas et sa préposition, et ne reçoit pas d'autre relation. On ne suppose pas de verbe sous-entendu (GEN-7)."
 },
 "CO-14": {
  "f": "Coordination par -que",
  "t": "*ut… ita* (*sic*) entre deux constituants de même fonction, sans verbe propre au membre en *ut* (*Dolabellam ut Tarsenses ita Laodiceni arcessierunt*), est une coordination, comme *tam… quam* (COR-5). Le second terme est `conj` du premier, et *ut* et *ita* sont `CCONJ`, chacun `cc` du terme qu'il introduit. Si le membre en *ut* a son verbe, c'est une comparative (COR-1, COR-3), même quand le sens est concessif (« si… du moins »). *sicut*, *quemadmodum*, *uelut* restent comparatifs (COR-2)."
 },
 "CO-15": {
  "f": "Coordination par -que",
  "t": "Figures de coordination. L'arbre suit la forme, non la paraphrase. Zeugme (*pacem an bellum gerens*, *et in urbe et in eadem mente permanent*) : les conjoints dépendent du seul verbe écrit, même s'il ne convient qu'à l'un d'eux ou change de sens de l'un à l'autre, et on ne restitue pas de second verbe (GEN-7). Hendiadyin (*molem et montes*, *ferro et compagibus*) : les deux noms sont coordonnés, et l'un n'est pas `nmod` de l'autre. Hystéron protéron (*moriamur et in media arma ruamus*) : le premier conjoint est le premier écrit (CO-1), quel que soit l'ordre des faits. Quand les conjoints ont des relations différentes avec le verbe, CO-13 s'applique."
 },
 "SV-1": {
  "f": "Proposition sans verbe",
  "t": "Une proposition sans verbe ni copule s'analyse comme si *sum* était écrit, et la règle COP-1 en désigne la tête. Le prédicat est tête, quelle que soit sa forme : nominatif, génitif, datif, ablatif, groupe prépositionnel ou adverbe (*hic Suebiae finis* : *hic* tête, *finis* `nsubj`). Aucun nœud vide n'est ajouté."
 },
 "SV-2": {
  "f": "Proposition sans verbe",
  "t": "Si le verbe absent est un verbe plein, la règle d'ellipse s'applique (ELL-1). Il peut avoir été écrit dans un membre voisin, ou n'être que suggéré par le sens : *Petrus autem ad eam* (« alla »)."
 },
 "SV-3": {
  "f": "Proposition sans verbe",
  "t": "Une proposition sans verbe qui ne contient qu'un seul syntagme est la racine de sa phrase, avec ses dépendants. C'est le cas d'un titre, d'une adresse, d'une date, d'un nom écrit seul (enseigne, légende d'une image) ou d'une exclamation (*o tempora*), à quelque cas que soit le nom."
 },
 "SV-4": {
  "f": "Proposition sans verbe",
  "t": "Réponse d'un seul mot. Un adverbe ou une particule qui répond à une question ou à un ordre (*ita*, *etiam*, *sane*, *minime*, *non*, *immo*) est la racine de sa phrase et garde sa catégorie. Il en va de même du verbe repris (*Venit ? — Venit.*). Si la réponse contient d'autres restes de la proposition, ELL-1 désigne la tête (*non ego* : NEG-7). Suivi d'une proposition complète (*Minime, nam abiit* ; *Ita, uenit*), le mot de réponse est `parataxis` du prédicat si une ponctuation l'en sépare, sinon il a sa relation ordinaire. *immo* suivi d'une proposition reste `advmod` (PAR-4), avec ou sans virgule."
 },
 "SV-5": {
  "f": "Proposition sans verbe",
  "t": "Formules de lettre. L'adresse *Cicero Attico salutem* (*s.*, *sal.*, *s. d.*) est une phrase dont le verbe manque : *Cicero* est la racine (ELL-1), *Attico* et *salutem* en dépendent en `orphan`. Si *dicit* (*d.*) est écrit, il est la tête : *Cicero* `nsubj`, *Attico* `obl:arg`, *salutem* `obj`. *Vale* est la racine de sa phrase (VOC-6). Le lieu et la date (*Datum Kalendis Maiis Brundisio*) sont une phrase, dont le participe est la racine ; sans participe, ELL-1."
 },
 "ELL-1": {
  "f": "Ellipse du verbe",
  "t": "Quand un verbe plein manque, on promeut l'un des restes au rang de tête. On choisit le premier disponible dans cet ordre : `nsubj` > `obj` > `obl:arg` > `obl` > `advmod` > `ccomp` / `xcomp` / `advcl` > autres. À rang égal, on prend le reste le plus à gauche. Les autres restes dépendent du reste promu en `orphan`. Le reste promu prend la relation qu'aurait eue le verbe (`conj`, `advcl`, racine…)."
 },
 "ELL-2": {
  "f": "Ellipse du verbe",
  "t": "L'ordre des membres décide de la structure, non la présence du verbe. Si le verbe n'est écrit que dans le second membre (*partem tributorum Sarmatae, partem Quadi… imponunt*), le premier membre, sans verbe, est la tête de la coordination. Le membre qui contient le verbe en dépend en `conj`."
 },
 "ELL-3": {
  "f": "Ellipse du verbe",
  "t": "ELL-1 s'applique aussi hors de la coordination : réponse, phrase isolée, subordonnée de manière (*sicut…*, *ut…*). Seule exception : la comparaison de degré à un seul terme (*melior quam reditus*) n'est pas une ellipse, voir CMP-2."
 },
 "ELL-4": {
  "f": "Ellipse du verbe",
  "t": "Si le verbe absent est *sum*, on applique la règle de la proposition sans verbe (SV-1), et non ELL-1."
 },
 "ELL-5": {
  "f": "Ellipse du verbe",
  "t": "Génitif d'un nom de divinité sans nom tête (*ad Dianae*, *a Vestae*, « au temple de ») ou de propriétaire (*in Quintiliorum*, « dans le domaine de ») : on ne restitue pas *aedem* (GEN-7). Le génitif est la tête du groupe et garde `Case=Gen`. Il prend la relation qu'aurait le nom absent (`obl:lmod` pour un lieu, LT-1), et la préposition est son `case`."
 },
 "OBQ-1": {
  "f": "Compléments régis à l'ablatif, au génitif et au datif",
  "t": "Seul l'objet à l'accusatif est `obj`. Un complément exigé par le verbe à un autre cas est `obl:arg`, qu'il soit à l'ablatif (*utor*, *fruor*, *potior*, *careo*, *egeo*, *abundo*), au génitif (*obliuiscor*, *memini*, *misereor*) ou au datif (*parco*, *noceo*, *impero*, *pareo*, *faueo*, *studeo*, *credo*, et les composés : *praesum*, *insto*). Il en va de même du troisième argument d'un verbe qui a déjà un objet : à l'ablatif, avec les verbes qui signifient fournir, remplir, priver ou délivrer (*onero*, *compleo*, *afficio*, *priuo*, *spolio*, *libero* : *nauem mercibus onerat*) ; au génitif, avec les verbes judiciaires et ceux d'avertissement (*accuso*, *damno*, *absoluo*, *insimulo*, *admoneo* : *furti accusat*, *capitis damnat*)."
 },
 "OBQ-2": {
  "f": "Compléments régis à l'ablatif, au génitif et au datif",
  "t": "Le datif du destinataire des verbes à trois places (*do*, *dico*, *mitto*, *promitto*, *ostendo*, *affero*) est `obl:arg`. Il le reste quand le verbe sert de verbe support (*magnum nobis attulit dolorem*, *spem alicui dare*) : le datif est le troisième argument du verbe, et non un datif libre. `iobj` n'est pas employé en latin."
 },
 "OBQ-3": {
  "f": "Compléments régis à l'ablatif, au génitif et au datif",
  "t": "Le datif libre (intérêt, éthique, jugement) est `obl`. Le rare génitif de but, sans *causa* (*commodi* « pour sa commodité »), l'est aussi. Le datif de possession avec *sum* est le prédicat (COP-1), sauf si un attribut ou un lieu est présent : il est alors `obl` de ce prédicat (*mihi domus Romae est* : *Romae* tête, *mihi* `obl`)."
 },
 "OBQ-4": {
  "f": "Compléments régis à l'ablatif, au génitif et au datif",
  "t": "Le complément exigé par un adjectif à deux places est aussi `obl:arg` : *dignus*, *plenus*, *cupidus*, *similis*, *carus*, *aptus*, *memor*, *peritus*. Il en va de même du génitif d'un participe présent employé comme adjectif (*amans patriae*, *appetens gloriae*) et du complément de l'adverbe tiré d'un de ces adjectifs (*dignius cruce*). Le génitif de quantité (*satis pecuniae*) est `nmod`."
 },
 "OBQ-5": {
  "f": "Compléments régis à l'ablatif, au génitif et au datif",
  "t": "Le prix ou la valeur est `obl:arg` des verbes qui signifient coûter, valoir ou estimer (*magni aestimo*, *magno constat*, *minimo ualet*) : le verbe l'exige. Il est `obl` des verbes d'achat, de vente et de location (*emo*, *uendo*, *ueneo*, *loco*, *conduco* : *uendo decem denariis*, *magno emit*), qui ont un sens complet sans lui."
 },
 "OBQ-6": {
  "f": "Compléments régis à l'ablatif, au génitif et au datif",
  "t": "Un groupe prépositionnel exigé par le verbe est `obl:arg`, selon le même test qu'OBQ-1. C'est le cas du *cum* associatif des verbes qui supposent deux participants (*coire cum*, *coniurare cum*, *communicare aliquid cum aliquo*), de l'*ab* des verbes de différence (*differre ab*, *dissentire ab*, *abhorrere ab*), de la personne à qui l'on demande ou de qui l'on apprend (*quaerere ex*, *petere ab*, *audire ex*), et des autres constructions que le Lewis & Short ou Latin-VALLEX donnent au verbe (*pertinere ad*, *temperare a*). Cela vaut aussi pour un lieu figuré exigé (*pertinere ad*). Un lieu au sens propre, même exigé, reste `obl:lmod` (LT-5)."
 },
 "OBQ-7": {
  "f": "Compléments régis à l'ablatif, au génitif et au datif",
  "t": "L'accusatif d'un verbe intransitif employé transitivement est `obj`. C'est le cas de l'objet interne, de même racine que le verbe ou de même sens (*turbas turbare*, *fraudem frausus sit*, *uitam uiuere*), et de l'emploi étendu d'un verbe intransitif (*flere aliquem*, *olere unguenta*, *nauigare aequor*, *longam uiam currere*), même si le passif n'est pas attesté. L'accusatif de durée relève de LT-2, et le neutre adverbial de DA-9."
 },
 "OBQ-8": {
  "f": "Compléments régis à l'ablatif, au génitif et au datif",
  "t": "Verbes d'émotion. Avec *gaudeo*, *laetor*, *doleo*, *maereo*, *glorior*, *ardeo*, *laboro*, l'ablatif sans préposition ou le groupe en *de*, *ex*, *in* qui dit la cause (*gaudeo uictoria*, *de uita glorior*) est circonstant : `obl`, et non `obl:arg`. L'accusatif est `obj` (*meum casum doluerunt*, OBQ-7), la proposition `ccomp` (QQ-1, ACI-1)."
 },
 "OBQ-9": {
  "f": "Compléments régis à l'ablatif, au génitif et au datif",
  "t": "Verbes à deux constructions : *caueo*, *consulo*, *conuenio*, *cupio*, *maneo*, *metuo*, *prospicio*, *prouideo*, *tempero*, *timeo*, *uereor*, *uolo* (*bene*). Le datif (« veiller sur, craindre pour, vouloir du bien à ») est `obl:arg`, l'accusatif (« prendre garde à, consulter, craindre ») est `obj` : *consulo tibi*, *consulo te*. La relation suit donc le cas, non le sens. Le groupe en *ab*, *pro* ou *de* est `obl:arg` si le Lewis & Short le donne au verbe (*cauere ab*), `obl` sinon."
 },
 "OBQ-10": {
  "f": "Compléments régis à l'ablatif, au génitif et au datif",
  "t": "Datif et ablatif ensemble. Avec *interdico* (*interdicere alicui aqua et igni*) et *inuideo* (*inuidere laude alicui*), le verbe exige les deux : chacun est `obl:arg`. Avec *facio* et *fio* « faire de, advenir de » (*quid me fiet ?*, *quid hoc homine facias ?*), l'ablatif seul, l'ablatif avec *de* et le datif de la personne sont des circonstants : `obl`."
 },
 "PTC-1": {
  "f": "Participe",
  "t": "Un participe épithète restreint ou caractérise le nom indépendamment du temps de l'action principale (*possidens paelex*, *res gestae*, *tela fabricata*). Il dépend de son nom en `acl`. Un participe `VERB` n'est jamais `amod` ; un participe lexicalisé `ADJ` (PTC-5) est `amod`, comme un adjectif (*uir doctus*)."
 },
 "PTC-2": {
  "f": "Participe",
  "t": "Un participe prédicatif (apposé) dit l'état ou l'action de son référent pendant l'action du verbe principal (*terribilem picea tectus caligine uultum*, *comminatus eiecit*, *quae hinc modo flens abiit*). Il dépend du verbe principal en `advcl:pred`, que le nom soit exprimé ou non."
 },
 "PTC-3": {
  "f": "Participe",
  "t": "Un participe dominant porte le sens principal du groupe, et ne peut pas être retiré sans changer ce qui est dit (*ab urbe condita*, *post Christum natum*, *occisus dictator*). Il est la tête du groupe, et le nom est son sujet : `nsubj:pass` si le participe est passif (*ab urbe condita*), `nsubj` s'il est actif ou déponent (*post Christum natum*), comme dans l'ablatif absolu (ABS-2). Le groupe prend la relation qu'aurait le nom : `obl` sous une préposition, `nsubj` en sujet. Le sujet du participe peut être une proposition, `csubj:pass` d'un participe neutre (*auditum Philippum uenire terruit eos* : *auditum* `nsubj` de *terruit*, *uenire* `csubj:pass` d'*auditum*)."
 },
 "PTC-4": {
  "f": "Participe",
  "t": "Un participe substantivé prend la relation de sa fonction (`obj`, `nsubj`…). Pour sa catégorie et son lemme, voir SUB-1."
 },
 "PTC-5": {
  "f": "Participe",
  "t": "Les participes sont `VERB`, sous le lemme du verbe. Il y a une exception : le participe lexicalisé que les sept tests formels de LD-4 classent `ADJ` (LJ-5). Il est alors `ADJ`, sous son propre lemme. Au comparatif ou au superlatif (*doctior*), un participe est toujours `ADJ`. Coordonné à un adjectif (*doctus et prudens*), ou participe présent suivi d'un génitif que son verbe n'admet pas (*amans patriae*), il l'est s'il a une entrée d'adjectif au Vocabularium. Avec un objet, une complétive ou un agent en *ab*, il est toujours `VERB`. Hors de ces cas, seuls les participes-adjectifs `ADJ` par défaut de la liste fermée tirée du LASLA le sont (*doctus*, *notus*, *tacitus*, *apertus*, *paratus*, *sapiens*, *patiens*…) : la liste complète est donnée ci-dessous. Un participe substantivé relève de SUB-1 (PTC-4)."
 },
 "PTC-6": {
  "f": "Participe",
  "t": "Nom ou adjectif dominant sous une préposition, sans participe (*ante me censorem* « avant que je fusse censeur », *post liberam ciuitatem* « après la libération de la cité ») : même analyse que PTC-3. Le prédicat (*censorem*, *liberam*) est la tête et prend la relation du groupe, `obl:tmod` ou `obl` ; l'autre terme est son `nsubj` ; la préposition est `case` du prédicat. Quand le nom désigne seul un âge ou un état (*a puero*, *ab adulescentia*), il est un complément ordinaire, `obl:tmod`. Sans préposition, un groupe de ce type peut être sujet (*augebat metum gnarus seditionis hostis* « le fait que l'ennemi était au courant ») : *gnarus* est `nsubj` d'*augebat*, et *hostis* `nsubj` de *gnarus*. On ne l'admet que si le nom seul ne peut pas être le sujet."
 },
 "PTC-7": {
  "f": "Participe",
  "t": "Accusatif et participe après un verbe de perception ou de représentation (*tibicinam cantantem audio*, *uidi eum uenientem*, *Homerus Laertam facit colentem agrum*) : l'accusatif est `obj` du verbe, et le participe `advcl:pred` du verbe, comme tout participe prédicatif (PTC-2). Il n'est ni `xcomp` ni `ccomp`. Avec un infinitif (*audio eam cantare*), c'est une infinitive, `ccomp` (ACI-1)."
 },
 "REL-1": {
  "f": "Proposition relative",
  "t": "Une relative qui a un antécédent dépend de lui en `acl:relcl`. Un démonstratif corrélatif (*is qui*, *id quod*) est un antécédent. Exception : la relative finale (REL-2)."
 },
 "REL-2": {
  "f": "Proposition relative",
  "t": "Une relative sans antécédent (relative « autonome ») prend la relation de sa fonction dans la phrase, suivie du sous-type `:relcl` :"
 },
 "REL-3": {
  "f": "Proposition relative",
  "t": "Le pronom, le déterminant ou l'adverbe relatif garde sa fonction dans la relative (*quae* `obj` de *agitaui*). Le relatif est `PRON`. Le relatif déterminant (*quae res*, *quo die*) est `DET` `det` (DET-3)."
 },
 "REL-4": {
  "f": "Proposition relative",
  "t": "Un relatif de liaison commence une phrase de l'édition (*Quae cum ita sint…*, *Quibus rebus cognitis…*). Sa proposition est la racine de cette phrase, et le relatif garde sa fonction. Après un point-virgule ou un deux-points, l'édition ne coupe pas la phrase (EX-7) : la proposition du relatif de liaison se rattache alors à la principale qui précède, comme une seconde principale (CO-5), en `conj` si le relatif se rendrait par *et is* ou *sed is*, en `parataxis` s'il se rendrait par *is enim*."
 },
 "REL-5": {
  "f": "Proposition relative",
  "t": "Une interrogative indirecte (*nescio quid dicas*) est `ccomp` du verbe qui la régit, `csubj` si elle est sujet et `csubj:pass` après un verbe passif (INT-5). Elle est `acl` si elle complète un nom (*quaestio utrum* : CN-1). Ce n'est pas une relative."
 },
 "REL-6": {
  "f": "Proposition relative",
  "t": "Relative entrelacée : le relatif appartient à une proposition subordonnée à l'intérieur de la relative (*quem qui audiunt mirantur*, *quae ne fieri possent perfecerat*, *quem scio uenisse*). Il a sa fonction dans cette proposition, la plus basse, et dépend de son prédicat. La relative dépend de l'antécédent par son prédicat principal (*mirantur*, *perfecerat*, *scio*), en `acl:relcl`."
 },
 "REL-7": {
  "f": "Proposition relative",
  "t": "Attraction. Le relatif au cas de l'antécédent (*notante iudice quo nosti*) ou l'antécédent au cas du relatif (*urbem quam statuo uestra est*) gardent la relation que demande leur fonction : *urbem* est `nsubj` de *uestra*, bien qu'à l'accusatif. Le trait `Case` note la forme écrite. Il en va de même du relatif accordé avec son attribut (*animal, quem uocamus hominem*)."
 },
 "REL-8": {
  "f": "Proposition relative",
  "t": "*quae tua prudentia est*, *qua es prudentia* « avec la sagesse que tu as » : relative autonome qui commente l'énoncé, `advcl:relcl` du prédicat principal (REL-2). Sa tête est son prédicat selon COP-1 : *quae* au nominatif (*prudentia* `nsubj`), *prudentia* à l'ablatif de qualité (*qua* `det`)."
 },
 "REL-9": {
  "f": "Proposition relative",
  "t": "Nom ou adjectif placé dans la relative. Le relatif accordé à un nom est toujours `DET` `det` de ce nom (REL-3)."
 },
 "REL-10": {
  "f": "Proposition relative",
  "t": "Relatif non répété ou repris. Quand une seconde proposition coordonnée demanderait un relatif à un autre cas (*quos adduxerat neque adfuerant*), son prédicat est `conj` du premier, et on ne restitue pas le relatif (GEN-7). Un pronom personnel ou anaphorique qui reprend le relatif dans la même proposition (*cuius fructus eius*, latin tardif) en est l'`appos` (EX-4) ; le relatif garde sa fonction."
 },
 "REL-11": {
  "f": "Proposition relative",
  "t": "*quisquis*, *quicumque*, *utercumque*, *ubicumque*, *quoquo* introduisent des relatives comme les autres. Si la proposition occupe une place de la principale (*quidquid rogaueris dabo*), REL-2 s'applique. Si elle a une valeur de concession (« quel que soit… », *quidquid id est, timeo Danaos*), elle est `advcl:relcl` du prédicat principal. Le mot garde sa fonction dans sa proposition."
 },
 "REL-12": {
  "f": "Proposition relative",
  "t": "Adverbes relatifs de temps, de cause et de personne. Après un nom de temps, *cum* « où » (*fuit tempus cum*), après *causa*, *ratio*, *res*, les mots *cur*, *quare*, *quamobrem* (*causa cur*), et *unde*, *ubi*, *quo* renvoyant à une personne (*is unde petitur*) sont des adverbes relatifs : `ADV`, `advmod:tmod` pour *cum*, `advmod` pour la cause, `advmod:lmod` pour les autres. La proposition est `acl:relcl` du nom ou du pronom, comme en CIR-3. *ex quo* « depuis que », sans antécédent, est le relatif : *quo* `obl:tmod`, la proposition `advcl:relcl`."
 },
 "REL-13": {
  "f": "Proposition relative",
  "t": "Autres places de la relative autonome. Coordonnée à un nom (*erum et lenonem et qui dedit*), elle est `conj` du nom. Sujet d'un ablatif absolu (*remisso quod erepturi erant*), elle est `csubj:relcl` du participe. Employée pour appeler (*o qui regis terras, audi*), elle est `vocative` (VOC-1). Sous une préposition (*praeter quos nominaui*), elle est `advcl:relcl`, avec la préposition pour `case` (PRE-7)."
 },
 "REL-14": {
  "f": "Proposition relative",
  "t": "Plusieurs relatives. Coordonnées, avec ou sans conjonction, et de même portée (*leges quibus pareant, quas obseruent*) : la seconde est `conj` de la première (CO-5), et chaque relatif garde sa fonction. Emboîtées, quand la seconde porte sur l'antécédent déjà déterminé par la première (*eis qui trans Rhenum incolunt, quibuscum bellum gerunt*) : chacune est `acl:relcl` de l'antécédent. Le test est la coordination : si *et* peut s'ajouter, la première analyse s'applique. Une relative qui complète une relative autonome (*qui fruges inuenerunt, a quibus exculti sumus*) est `acl:relcl` du prédicat de celle-ci. Une préposition omise devant le relatif (*in ista sum sententia qua te fuisse scio*) n'est pas restituée."
 },
 "UT-1": {
  "f": "Complétive en ut et ne",
  "t": "Une proposition en *ut*, *ne*, *ut non* ou *quominus* au subjonctif est `ccomp` du verbe dont elle est l'argument, ou `csubj` si elle est sujet, et `csubj:pass` si elle est sujet d'un verbe passif (*imperatum est ut*, *persuasum est ut*). *ut* / *ne* est `SCONJ` `mark`. Si un pronom l'annonce (*id ago ut…*), elle dépend du pronom en `acl` (QQ-3). Cela vaut pour les verbes de :"
 },
 "UT-2": {
  "f": "Complétive en ut et ne",
  "t": "Une proposition finale ou consécutive circonstancielle est `advcl`. Elle n'est requise par aucun verbe (*uenit ut uideret* ; *tanta uis fuit ut…*)."
 },
 "UT-3": {
  "f": "Complétive en ut et ne",
  "t": "Une proposition en *ut* qui complète un nom (*spes ut…*, *consilium ne…*) est `acl`."
 },
 "UT-4": {
  "f": "Complétive en ut et ne",
  "t": "*fore ut* et *futurum esse ut* + subjonctif, qui remplacent l'infinitif futur : *fore* ou *futurum* (lemme *sum*, `AUX`) est la tête, comme *sum* existentiel (COP-2), et la proposition en *ut* est son `csubj` (IMP-1). *esse* est `aux` de *futurum* (COP-3). L'ensemble prend la relation de l'infinitive : `ccomp` de *spero*, *puto* (ACI-1)."
 },
 "UT-5": {
  "f": "Complétive en ut et ne",
  "t": "Subjonctif sans subordonnant après un verbe de demande ou de volonté (*te oro adiutor sis*, *rogauit uenires*, *sine ueniat*) : la proposition est `ccomp` du verbe, comme avec *ut* (MOD-3), et `csubj` si le verbe est impersonnel (IMP-1). *oro*, *quaeso*, *rogo*, *obsecro* à la première personne du présent, sans complément propre ni autre dépendant (*pacem faciatis oro*), sont des incises (OR-4) : l'ordre est alors la principale."
 },
 "UT-6": {
  "f": "Complétive en ut et ne",
  "t": "*tantum abest ut… ut…* (*tantum abest ut nostra miremur, ut…*) : la première proposition en *ut* est le sujet, `csubj` de *abest* ; la seconde est consécutive, `advcl` de *abest* (COR-8). *tantum* est `ADV` `advmod`."
 },
 "PRD-1": {
  "f": "Adjectif prédicatif",
  "t": "Un adjectif, un nom ou un quantificateur employé comme prédicat secondaire (libre) dit l'état de son référent pendant l'action du verbe principal. Il dépend de ce verbe en `advcl:pred` : *laetus uenit*, *nudus asto*, *abeunt securi domum*, *quaestorem consul ornaram*, *quos omnes uicit*. Il ne dépend jamais du nom."
 },
 "PRD-2": {
  "f": "Adjectif prédicatif",
  "t": "L'attribut d'un verbe copulatif autre que *sum* (*fio*, *uideor*, *maneo*, *euado*, *exsisto*, *appareo*, *nascor*, *appellor*, *dicor*, *clueo*, *audio* « passer pour ») est obligatoire. Il dépend du verbe en `xcomp`. Il en va de même du participe parfait avec *fio* (*coctus fieret*, latin tardif), et avec *deuenio* au sens de « devenir » : ni l'un ni l'autre n'est `aux:pass` (COP-4). Avec *uenio*, verbe de mouvement, le participe est un prédicatif libre (PRD-1)."
 },
 "PRD-3": {
  "f": "Adjectif prédicatif",
  "t": "L'attribut de l'objet est `xcomp` (OC-1)."
 },
 "PRD-4": {
  "f": "Adjectif prédicatif",
  "t": "Prédicat secondaire à un autre cas. Un génitif de qualité (*annorum octoginta profectus est*) et un datif prédicatif facultatif (*auxilio uenit*, *dono dedit*, *praesidio reliquit*) sont `advcl:pred` du verbe, comme un nom accordé. Le datif de la personne reste `obl:arg` ou `obl`. Si le datif est exigé (*laudi ducere*), il est `xcomp` (OC-6). Un datif accompagné d'un génitif ou d'un possessif qui dit pour qui l'action se fait (*librum lego meae uoluptati*) est `obl`. L'ablatif et le groupe prépositionnel relèvent de PRD-6."
 },
 "PRD-5": {
  "f": "Adjectif prédicatif",
  "t": "*idem* et *ipse* rapportés à un sujet ou à un objet déjà exprimé et séparés de lui (*Caesar haec idem fecit* « fit aussi cela ») : *idem* « en même temps, aussi » et *ipse* « en personne » sont `advcl:pred` du verbe, quel que soit leur cas. Contigus au nom ou au pronom (*Caesar ipse*, *ego idem*), ils en sont `det` (DET-5, DET-6). Seuls, sans autre sujet dans la phrase (*ipse uenit*), ils sont `nsubj`."
 },
 "PRD-6": {
  "f": "Adjectif prédicatif",
  "t": "Prédicat secondaire à l'ablatif ou sous une préposition. Un groupe facultatif qui dit dans quel état, avec quel aspect ou quel équipement se trouve le sujet ou l'objet pendant l'action est `advcl:pred` du verbe. Le nom en est la tête, l'adjectif son `amod`, la préposition son `case`. La classe du nom décide :"
 },
 "SUB-1": {
  "f": "Adjectif et participe substantivés",
  "t": "Un adjectif ou un participe employé comme nom est `NOUN`, sous le lemme du nom, si le Vocabularium a pour ce sens une entrée de nom (LS-6). Une entrée tirée d'un simple renvoi du Lewis & Short suffit (*mălum, i, v. malus*). C'est le cas de *malum*, *bonum*, *fera*, *iussum*, *mandatum*, *natus* « fils », *amicus*, *uicinus*, *superi*. Quelques noms très courants, que le Vocabularium ne donne que comme adjectifs ou participes, sont `NOUN` quand ils sont employés seuls et `ADJ` avec un nom, sous le même lemme : *senex*, *adulescens*, *ueteranus*, *amans* « amant », *oriens*… (liste fermée de LS-6)."
 },
 "SUB-2": {
  "f": "Adjectif et participe substantivés",
  "t": "Sinon, il garde la catégorie (`ADJ`, `VERB` ou `DET`) et le lemme de l'adjectif ou du verbe. Il prend la relation de sa fonction (`nsubj`, `obj`, `obl`…) : *fortes fortuna adiuuat*, *miseri*, *omnia*."
 },
 "SUB-3": {
  "f": "Adjectif et participe substantivés",
  "t": "Les pluriels substantivés des quantifiants de DET-1 sont `DET`, sous le lemme du singulier, même quand le Lewis & Short ou le Vocabularium leur donne une entrée de nom (exception à SUB-1 et à LS-3) : *omnes*, *omnia* ⇒ *omnis* ; *cuncti*, *cuncta* ⇒ *cunctus* ; *multi*, *multa* ⇒ *multus* ; *pauci*, *pauca* ⇒ *paucus* ; *ceteri*, *cetera* ⇒ *ceterus* ; *reliqui* ⇒ *reliquus* ; *plerique* ⇒ *plerusque* ; *nonnulli* ⇒ *nonnullus* ; *complures* et *aliquot*, sans singulier, gardent leur forme. Ils ne sont jamais `NOUN`. Les homographes sans rapport de sens gardent leur entrée : *multa* « amende » (`NOUN`), *ceterum* « du reste », coordonnant `CCONJ` (PAR-1)."
 },
 "SUB-4": {
  "f": "Adjectif et participe substantivés",
  "t": "Infinitif, adverbe, groupe prépositionnel ou mot cité employés comme noms. Accompagnés d'un déterminant ou d'un adjectif neutre (*hoc ridere meum*, *mane nouum*, *istud « fortasse »*), ils sont la tête, gardent leur catégorie et leur lemme, et prennent la relation de leur fonction (`csubj` ou `ccomp` pour l'infinitif, `nsubj`, `obj`… pour les autres, OR-7). Le déterminant en est `det`, l'adjectif `amod`. Si le déterminant renvoie à un nom sous-entendu dont il a le genre et le nombre (*illum cum armis aureis*, *illa supra*), c'est lui la tête : le groupe est son `nmod`, l'adverbe son `advmod`."
 },
 "POS-1": {
  "f": "Génitif possessif : eius, illius",
  "t": "Un génitif de *is*, *ille*, *hic*, *ipse* ou *idem* complément d'un nom, qui désigne le possesseur et non la chose même, est `nmod`, même si sa forme coïncide avec celle du nom (*patris eius* « de son père ») : *pater eius*, *in synagoga eorum*, *patrimonium illius*. La catégorie reste `DET`, selon DET-1."
 },
 "POS-2": {
  "f": "Génitif possessif : eius, illius",
  "t": "Un possessif (*meus*, *tuus*, *suus*, *noster*, *uester*) épithète d'un nom est `DET` `det` de ce nom. Attribut, il est la tête de la proposition, même s'il s'accorde avec le sujet (DET-5) : *liber meus est* : *meus* tête, *liber* `nsubj`."
 },
 "POS-3": {
  "f": "Génitif possessif : eius, illius",
  "t": "Un démonstratif au génitif qui désigne la même chose qu'un nom au génitif (*huius rei*, *eius belli* « de cette guerre ») est `det`. Test : mettre le nom au nominatif. Si le pronom devient *is*, *hic*… (*ea res*), il est `det` ; s'il reste au génitif (*pater eius*), il est `nmod` (POS-1)."
 },
 "POS-4": {
  "f": "Génitif possessif : eius, illius",
  "t": "Un possessif employé seul (*suos*, *meis* : « les siens », « les miens ») garde son lemme (*suus*, *meus*) et sa catégorie (`DET`). Il prend la relation de sa fonction."
 },
 "POS-5": {
  "f": "Génitif possessif : eius, illius",
  "t": "Génitif apposé à un possessif (*tuum, hominis simplicis, pectus*, *mea unius opera*, *nostra omnium patria*) : le possessif vaut le génitif du pronom personnel. Le nom, l'adjectif ou le numéral au génitif qui en précise le référent est `appos` du possessif, et non `nmod` du nom. Un datif réfléchi qui renforce le possessif (*suo sibi gladio*) est `obl` du verbe."
 },
 "AG-1": {
  "f": "Complément d'agent",
  "t": "Le complément en *a/ab* + ablatif d'un verbe passif ou d'un adjectif verbal (*a te faciendum*) est `obl:agent` s'il désigne celui qui serait le sujet du verbe actif (*a me factum*, *a Caesare uictus*). *a/ab* est `case`."
 },
 "AG-2": {
  "f": "Complément d'agent",
  "t": "Le datif d'agent est `obl:agent`, avec l'adjectif verbal (*mihi faciendum est*) et avec le parfait passif (*mihi consilium captum est*)."
 },
 "AG-3": {
  "f": "Complément d'agent",
  "t": "L'ablatif sans préposition d'une chose qui agit, cause ou moyen, est `obl`, même sous un passif : *uentis agitata*, *iugo premitur*, *fame interierunt*."
 },
 "AG-4": {
  "f": "Complément d'agent",
  "t": "L'origine après *natus*, *ortus* ou *genitus* (*Ioue natus*, *ab Hercule ortus*) est `obl`. L'éloignement ou la séparation en *a/ab* sous un passif (*a Sarmatis separatur*) est `obl` ou `obl:lmod` (LT-1)."
 },
 "AG-5": {
  "f": "Complément d'agent",
  "t": "*per* + accusatif d'une personne, qui désigne l'intermédiaire par lequel l'action se fait, est `obl`, jamais `obl:agent`, même sous un passif (*per exploratores Caesar certior factus est*, *quod dictum est a Domino per prophetam*). Cela vaut aussi quand le groupe en *per* désigne le responsable de l'action (*factae per Caesarem*). *per* est `case`."
 },
 "AG-6": {
  "f": "Complément d'agent",
  "t": "*a/ab* + ablatif hors du passif. Avec un verbe actif ou déponent de sens passif (*pereo*, *intereo*, *occido*, *cado*, *morior*, *uapulo*, *ueneo*, *fio*), le nom d'une personne est `obl:agent` (*perire ab hoste*), celui d'une chose `obl` (*interire ab ardore*, AG-3). Avec un adjectif (*a me pudica est*), le groupe est `obl`. Avec un nom verbal (*declaratio a populo*), il est `nmod` (NOM-1)."
 },
 "CMP-1": {
  "f": "Comparaison : quam et ablatif de comparaison",
  "t": "*quam* qui introduit le second terme d'une comparaison est `SCONJ` `mark`. Il dépend du second terme de la comparaison. Il en va de même d'*atque* / *ac* après *alius*, *aliter*, *idem*, *aeque*, *par*, *similis*, *contra*, *perinde*, *proinde*, *pariter*, *secus*, *iuxta*, et d'*et* après les mêmes mots (*aeque et tu*). Dans *ac si* et *quam si*, les deux mots sont `mark` (CIR-10)."
 },
 "CMP-2": {
  "f": "Comparaison : quam et ablatif de comparaison",
  "t": "Un second terme sans verbe est `obl:cmp`, qu'il soit un nominal (nom, pronom, adjectif substantivé) ou un groupe prépositionnel : *melior quam reditus*, *plus quam semel*. Il garde le cas qu'il aurait dans la proposition. Les mots qui en dépendent lui restent rattachés. Pas d'`orphan`."
 },
 "CMP-3": {
  "f": "Comparaison : quam et ablatif de comparaison",
  "t": "Un second terme qui contient un verbe (fini, infinitif ou participe) est `advcl:cmp` : *maior quam putabam*. Il en va de même d'un second terme sans verbe qui garde deux constituants qui seraient chacun dépendants du verbe : *plus Caesar equitibus quam Pompeius peditibus ualebat* donne `advcl:cmp`, avec le reste promu selon l'ordre d'ELL-1 et les autres en `orphan`."
 },
 "CMP-4": {
  "f": "Comparaison : quam et ablatif de comparaison",
  "t": "L'ablatif de comparaison (*bove latior*, *luce clarius*) est `obl:cmp` du comparatif."
 },
 "CMP-5": {
  "f": "Comparaison : quam et ablatif de comparaison",
  "t": "Le second terme se rattache au mot qui porte le degré ou la comparaison :"
 },
 "CMP-6": {
  "f": "Comparaison : quam et ablatif de comparaison",
  "t": "La mesure de la différence (*multo maior*, *paulo ante*, *eo magis*) est `obl` du comparatif. Elle n'est pas `obl:cmp`. C'est un neutre à l'ablatif, et non un adverbe : *multo*, *tanto*, *quanto* et *aliquanto* sont `DET` (*multus*, *tantus*, *quantus*, *aliquantus*, DET-1), *paulo* et *nimio* `ADJ` (*paulus*, *nimius*), *nihilo* `NOUN` (*nihilum*), comme *eo* et *quo* sont des formes de *is* et de *qui* (COR-7). Elle peut aussi dépendre de *malo* et de *praesto* (*multo malo*, *multo praestat*). Mais *longe* et l'accusatif figé *multum*, *aliquantum*, *paulum* sont des adverbes, `ADV` `advmod` (*longe melior*, *multum maior*, LA-3)."
 },
 "CMP-7": {
  "f": "Comparaison : quam et ablatif de comparaison",
  "t": "*quam* qui n'introduit pas de second terme est `ADV` `advmod` du mot qu'il gradue : *quam* + superlatif (*quam maximas copias*, *quam primum*, *quam celerrime*), comme *quam* exclamatif (INT-9). *quamuis* et *quamlibet* « aussi … qu'on voudra » devant un adjectif ou un adverbe (*quamuis multi*) sont aussi `ADV` `advmod`, quand on ne peut pas les remplacer par *quamquam* « bien que » ; sinon ils sont subordonnants (CIR-2). *mirum quam*, *mirum quantum*, *nimium quantum*, *incredibile quantum*, *immane quantum*, *sane quam*, *admodum quam*, *nimis quam*, *mire quam* « extrêmement » sont `fixed` (FIX-2), et `advmod` du mot gradué."
 },
 "CMP-8": {
  "f": "Comparaison : quam et ablatif de comparaison",
  "t": "Nombre auprès d'un comparatif sans *quam*. Avec *maior*, *minor* (*maior annos sexaginta*, *minor annis uiginti*), le nom de mesure, à l'accusatif, à l'ablatif ou au génitif, est `obl:cmp` du comparatif : il dit la limite, comme le ferait *quam*, et non la différence (CMP-6). Avec *plus*, *amplius*, *minus*, *longius*, *propius*, c'est l'adverbe qui dépend du nombre (PRE-4)."
 },
 "CMP-9": {
  "f": "Comparaison : quam et ablatif de comparaison",
  "t": "Second terme sous une autre forme : datif (*nulli inferior*), génitif (latin tardif), groupe en *ab* (*alter ab illo*, *alius ab*), *prae* (*minoris prae illo*), *praeter*, *supra*, *ultra* (*praeter ceteros*, avec un degré). Il est `obl:cmp` du mot qui porte le degré ou la différence, comme l'ablatif (CMP-4), sauf le datif des adjectifs qui exigent ce cas au positif (*par*, *similis* : `obl:arg`, OBQ-4). Sans degré exprimé, le groupe prépositionnel est `obl`."
 },
 "CMP-10": {
  "f": "Comparaison : quam et ablatif de comparaison",
  "t": "Autres emplois de *quam*. Sans comparatif (*tacita bona est mulier quam loquens* « plutôt que »), le second terme dépend du mot auquel il s'oppose, avec les relations de CMP-2 et CMP-3. Deux comparatifs (*longior quam latior*) : le second est `obl:cmp` du premier. *potius quam ut*, *maior quam ut*, *maior quam qui* : la proposition est `advcl:cmp` du mot gradué, *quam* et *ut* en sont tous deux `mark`, et le relatif garde sa fonction."
 },
 "CMP-11": {
  "f": "Comparaison : quam et ablatif de comparaison",
  "t": "Mots qui renforcent un comparatif. *magis* superflu (*magis aptior*), *adhuc* et *iam* « encore » (*adhuc melior*) sont `ADV` `advmod` du comparatif ; *etiam* (*etiam maior*) est `advmod:emph` (FOC-1). *magis* et *potius* « plutôt » qui opposent deux termes sont `advmod` du terme préféré."
 },
 "CMP-12": {
  "f": "Comparaison : quam et ablatif de comparaison",
  "t": "Superlatif renforcé. Avec un verbe de possibilité (*quam maximas potest copias*), *quam* introduit une proposition : il est `SCONJ` `mark` de *potest*, qui est `advcl:cmp` du superlatif. Sans verbe, CMP-7 s'applique. *uel*, *etiam* devant un superlatif sont `advmod:emph`, *longe*, *multo* suivent CMP-6. *unus* « entre tous » (*iustissimus unus*) est `nummod` du superlatif. Le terme de référence est `obl` au génitif (NOM-2), comme avec *ex*, *inter*, *ante*."
 },
 "OC-1": {
  "f": "Attribut de l'objet",
  "t": "Avec les verbes qui signifient faire, rendre, élire, désigner, estimer, tenir pour, appeler, l'objet est `obj`. Le second accusatif, qui dit ce qu'est ou ce que devient l'objet, est `xcomp` du verbe. C'est le cas pour *facio*, *efficio*, *reddo*, *creo*, *declaro*, *eligo*, *puto*, *existimo*, *duco*, *iudico*, *habeo*, *appello*, *uoco*, *nomino*, *dico*, *praesto*, *praebeo*. Exemples : *consulem eum creant*, *te felicem puto*, *irritum facitis praeceptum*."
 },
 "OC-2": {
  "f": "Attribut de l'objet",
  "t": "L'attribut de l'objet n'est jamais `advcl:pred`, même avec *reddo*, *praesto* et *habeo*."
 },
 "OC-3": {
  "f": "Attribut de l'objet",
  "t": "Au passif, l'ancien objet est `nsubj:pass` et l'attribut est `xcomp` (*consul creatur*, *dicitur deus optimus*)."
 },
 "OC-4": {
  "f": "Attribut de l'objet",
  "t": "Avec les verbes d'opinion :"
 },
 "OC-5": {
  "f": "Attribut de l'objet",
  "t": "Un attribut introduit par *pro* ou *tamquam* (*pro hoste habere*) est encore `xcomp`. *pro* est son `case`."
 },
 "OC-6": {
  "f": "Attribut de l'objet",
  "t": "Un attribut de l'objet qui n'est pas à l'accusatif est aussi `xcomp` du verbe : datif prédicatif (*laudi ducere*, *uitio dare*, *ludibrio habere*, *odio habere*), génitif (*aliquid sui iuris facere*), adverbe (*tepide habere*, *ita habere*) ou ablatif avec *utor* (*eo amico utebatur* : *eo* `obl:arg`, *amico* `xcomp`). Le datif de la personne (*mihi*, *tibi*) garde sa relation (`obl:arg` ou `obl`, OBQ-2, OBQ-3)."
 },
 "OC-7": {
  "f": "Attribut de l'objet",
  "t": "*se habere* « être dans tel état, se comporter » + adverbe de manière (*bene se habet*, *res sic se habet*, *parce ac duriter se habere*) n'est pas un attribut de l'objet : l'adverbe est `advmod` du verbe, même s'il est exigé, et *se* est `obj` (IMP-7). OC-6 ne s'applique que si l'adverbe qualifie un objet autre que le sujet (*aliquem tepide habere* « traiter froidement »)."
 },
 "OC-8": {
  "f": "Attribut de l'objet",
  "t": "*lucri facere* « gagner », *compendi facere* « épargner », *sumpti facere* « dépenser » (*aliquid lucri facere*) : le génitif est figé et ne dit pas ce que devient l'objet. Il n'est pas attribut (OC-6), mais `obl:arg` du verbe. Au passif (*pecunia lucri facta est*), il garde cette relation."
 },
 "OC-9": {
  "f": "Attribut de l'objet",
  "t": "*habeo*, *teneo* + objet + participe parfait passif (*compertum habeo*, *exploratum habeo*, *uinctum habere aliquem*) : le verbe reste la tête, l'objet est `obj` et le participe `xcomp`, comme tout attribut de l'objet (OC-1). *habeo* n'est jamais `aux` (COP-4). Si l'objet est une proposition (*compertum habeo te errare*), elle est `ccomp` de *habeo*."
 },
 "LT-1": {
  "f": "Lieu et temps",
  "t": "Un complément de lieu au sens propre est `obl:lmod`, avec ou sans préposition : situation (*in Italia*), direction (*in urbem*, *Romam*, *domum*, *rus*), origine (*ex urbe*, *Roma*, *domo*), passage (*per agros*, *ea uia*), étendue (*mille passus ambulat*, *duo milia passuum abest*). Le locatif (*Romae*, *domi*, *ruri*, *humi*) est aussi `obl:lmod`, avec `Case=Loc`."
 },
 "LT-2": {
  "f": "Lieu et temps",
  "t": "Un complément de temps est `obl:tmod`, avec ou sans préposition : date (*eo die*, *hieme*, *in tempore*), durée (*tres annos*, *per triennium*), délai (*paucis diebus*). L'âge est une durée : *annos uiginti natus*, *annos* `obl:tmod` de *natus*."
 },
 "LT-3": {
  "f": "Lieu et temps",
  "t": "Un adverbe de lieu (*ibi*, *hic*, *illuc*, *inde*, *ubi*) est `advmod:lmod`. Un adverbe de temps est `advmod:tmod` : tout adverbe qui situe l'action dans le temps, en mesure la durée ou en dit la fréquence, au positif comme au comparatif (*tum*, *nunc*, *iam*, *mox*, *postea*, *antea*, *prius*, *ante*, *post*, *deinde*, *olim*, *hodie*, *semper*, *cotidie*, *saepe*, *diu*, *diutius*, *saepius*). *primum*, *primo* « premièrement », qui marquent un ordre, restent `advmod` (NUM-4)."
 },
 "LT-4": {
  "f": "Lieu et temps",
  "t": "Un lieu figuré (*in eo errore*, *ex eo*, « de là » au sens de « par suite ») est `obl`, avec `LocFig=Yes` dans MISC. S'il est exigé par le verbe (*pertinere ad*), il est `obl:arg` (OBQ-6), avec le même trait."
 },
 "LT-5": {
  "f": "Lieu et temps",
  "t": "Ces sous-types s'appliquent aussi quand le lieu est exigé par le verbe (*eo Romam*, *habito Romae*, *uenio ex urbe*, *duo milia passuum abest*) ou par un adjectif de dimension (*fossa pedes decem lata* : *pedes* `obl:lmod` de *lata*). La mesure d'une différence auprès d'un comparatif reste `obl` (*pede altior*, *paulo ante* : CMP-6). La direction n'est jamais `obj`, même sans préposition, sauf après un composé de mouvement ou *peto* (LT-7)."
 },
 "LT-6": {
  "f": "Lieu et temps",
  "t": "Un lieu ou un temps prédicat de *sum* est la tête de la proposition (COP-1). Il n'a donc pas de relation `obl`."
 },
 "LT-7": {
  "f": "Lieu et temps",
  "t": "Un verbe de mouvement composé d'un préverbe qui régit l'accusatif du lieu sans préposition (*adeo*, *aggredior*, *circumeo*, *exeo*, *ineo*, *ingredior*, *obeo*, *praetereo*, *subeo*, *transeo*, *transgredior*) a cet accusatif pour objet, `obj` : *domum adire*, *flumen transire*, *limen exire*. L'accusatif devient en effet le sujet du passif (*flumen transitur*). Il en va de même de *peto* « gagner, chercher à atteindre », transitif : *Romam petiit*, *caelum petunt*. Si le verbe a aussi un objet déplacé (*milites flumen traducit*), on applique DA-3."
 },
 "LT-8": {
  "f": "Lieu et temps",
  "t": "Accusatif de direction figé (*infitias ire* « nier », *suppetias uenire* « venir au secours », *malam crucem ire*, *uenum dare*) : le nom ne désigne pas un lieu réel. Il est `obl:arg` du verbe, avec `LocFig=Yes` (LT-4), jamais `obj` : il ne devient pas sujet au passif. L'objet, s'il y en a un, est `obj` (*aliquem uenum dare*). *pessum* (*pessum dare*, *pessum ire*) est `ADV` `advmod`."
 },
 "LT-9": {
  "f": "Lieu et temps",
  "t": "Plusieurs compléments de lieu ou de temps dont l'un précise l'autre (*apud Heium Messanae*, *hic in urbe*, *postero die mane*, *cras hora sexta*) : chacun dépend du verbe, avec sa propre relation. Ils ne dépendent pas l'un de l'autre et ne sont ni coordonnés ni apposés (CO-10). Seuls deux noms au même cas qui désignent le même lieu sont en apposition (NOM-3)."
 },
 "LT-10": {
  "f": "Lieu et temps",
  "t": "*abhinc* + accusatif ou ablatif (*abhinc annos trecentos*, *abhinc triennium*) : *abhinc* est `ADV` `advmod:tmod` du verbe, et la durée écoulée dépend de lui en `obl`, comme la mesure avec *ante* et *post* adverbes (PRE-4)."
 },
 "LT-11": {
  "f": "Lieu et temps",
  "t": "Temps qu'il fait et conditions du moment : *caelum*, *aer*, *mare*, *uentus*, *aestus*, *annona*, *uilitas*, *caritas*, *otium*, *tumultus* à l'ablatif, seuls ou avec *in* (*mari tranquillo*, *caelo sereno*, *hac annona*, *in otio*). Le groupe est `obl` du verbe, sans sous-type, et l'adjectif `amod` du nom : ce n'est ni un complément de temps (LT-2), ni un ablatif absolu. Avec un autre nom ou un pronom dont l'adjectif est le prédicat (*me uiuo*, *patre inuito*), ABS-1 s'applique."
 },
 "US-1": {
  "f": "Emplois des cas et des constructions",
  "t": "Couche facultative. La clé `Usus` de MISC note l'emploi d'un constituant quand ni la relation UD ni le cas ne permettent de le retrouver. Un corpus peut ne pas la remplir ; s'il la remplit, il suit US-1 à US-5. La valeur se met sur la tête du constituant : le nom ou le pronom d'un groupe nominal, le nom régi d'un groupe prépositionnel (*in urbem* : sur *urbem*), l'adverbe, le prédicat pour la voix (US-5). Jamais sur un mot-outil (`case`, `det`, `amod`, `mark`). Si deux valeurs conviennent également (cause ou motif : *odio*), on n'en met pas."
 },
 "US-2": {
  "f": "Emplois des cas et des constructions",
  "t": "La valeur est prise dans la liste fermée ci-dessous. Elle nomme la fonction, non le cas : le cas se lit dans `Case`, la préposition dans le `case` de la tête. *Romam*, *in urbem* et *huc* sont tous trois `Usus=Dir` ; *gladio* et *per exploratores* sont `Usus=Instr` (AG-5)."
 },
 "US-3": {
  "f": "Emplois des cas et des constructions",
  "t": "On ne note rien là où l'arbre suffit : sujet, objet (`obj`), complément d'agent (`obl:agent`), second terme de comparaison (`obl:cmp`), ablatif absolu (`advcl:abs`), apostrophe (`vocative`), proposition. Deux exceptions : l'objet interne, qui est `obj` mais que l'arbre ne distingue pas de l'objet (`Usus=Int`, OBQ-7) ; le génitif, le datif ou l'ablatif attribut, tête de la proposition avec *sum* ou `xcomp` (OC-6), qui reçoit sa valeur (*hoc regis est* : `Usus=Poss`), et de même le datif, le génitif ou l'ablatif prédicat secondaire, `advcl:pred` (PRD-4, PRD-6, *auxilio mittere* : `Usus=Fin`, *infesto animo uenit* : `Usus=Desc`). Les relations admises sont donc `obl`, ses sous-types `obl:arg`, `obl:lmod`, `obl:tmod`, `nmod`, `advmod`, `advmod:lmod`, `advmod:tmod`, `advcl:pred`, `root`, `xcomp`, `obj` pour `Int` seulement, toute relation de proposition pour l'attribut tête avec *sum* (*dico hoc regis esse* : *regis* `ccomp`, `Usus=Poss`), et, pour un mot qui reprend la fonction d'un autre, `conj`, `appos`, `orphan`, `dislocated`."
 },
 "US-4": {
  "f": "Emplois des cas et des constructions",
  "t": "La valeur s'accorde avec le reste de l'annotation. Une valeur de lieu (`Loc`, `Dir`, `Src`, `Path`, `ExtL`) n'est jamais sur un `obl:tmod` ou un `advmod:tmod`, ni une valeur de temps (`Temp`, `Dur`, `Intra`) sur un `obl:lmod` ou un `advmod:lmod`. Sans préposition, le cas du nom doit être l'un de ceux que la liste admet pour la valeur (`Resp` : accusatif, ablatif ou génitif ; `Benef` : datif)."
 },
 "US-5": {
  "f": "Emplois des cas et des constructions",
  "t": "Voix. Un verbe passif (`Voice=Pass`) dont le sujet n'a pas d'agent extérieur reçoit `Usus=Decaus` si aucun agent n'est concevable (*Gallia est omnis diuisa in partes tres*) et `Usus=Autocaus` si le sujet prend part activement au procès (*lauor*, *uertor*, *togam induitur*, DA-8). Le vrai passif, qui admet un agent, ne reçoit rien."
 },
 "US-6": {
  "f": "Emplois des cas et des constructions",
  "t": "Valeurs fixées par la forme. Dans les configurations suivantes, la valeur est imposée. `scripts/usus.py` les remplit, et le vérificateur refuse toute autre valeur à leur place :"
 },
 "DET-1": {
  "f": "Déterminants et pronoms : hic, ille, is, omnis",
  "t": "Pour les lexèmes qui s'emploient aussi bien seuls qu'avec un nom, la catégorie dépend du lemme, non de l'emploi : ils sont `DET` dans les deux emplois. Seuls les mots de DET-3 font exception (*quis*, *qui*, *aliquis*, *quispiam*, *quidam*, *quisque*, *unusquisque*, *quilibet*, *quiuis*, *ecquis*, *numquis*, *quisnam*, *quisquis*, *quisquam*, *nemo*, *nonnemo*) : les autres interrogatifs, relatifs et indéfinis de la liste (*uter*, *qualis*, *quantus*, *quot*, *quicumque*) suivent DET-1. Ces lexèmes sont :"
 },
 "DET-2": {
  "f": "Déterminants et pronoms : hic, ille, is, omnis",
  "t": "Les pronoms qui ne s'emploient que seuls sont `PRON` : *ego*, *tu*, *nos*, *uos*, *sui*, *nihil*, *nonnihil*."
 },
 "DET-3": {
  "f": "Déterminants et pronoms : hic, ille, is, omnis",
  "t": "L'interrogatif, le relatif et les indéfinis en *qu-* : *quis*, *qui*, *aliquis*, *quispiam*, *quidam*, *quisque*, *unusquisque*, *quilibet* et *quiuis*, ainsi que les interrogatifs indéfinis *ecquis* (*ecqui*) et *numquis* (INT-3), l'interrogatif renforcé *quisnam* (*quinam*), le relatif indéfini *quisquis*, *quisquam* (*quicquam*), *nemo* et *nonnemo*, qui gardent leur lemme. La liste est fermée. Le paradigme de la plupart de ces mots oppose une forme autonome à une forme déterminative : *quis* / *qui* (*uir*), *quid* / *quod* (*facinus*), *aliquis* / *aliqui*, *aliquid* / *aliquod*, *quippiam* / *quodpiam*, *quiddam* / *quoddam*, *quidque* / *quodque*, *quidlibet* / *quodlibet*, *quiduis* / *quoduis*. On les annote ainsi :"
 },
 "DET-4": {
  "f": "Déterminants et pronoms : hic, ille, is, omnis",
  "t": "*unus* est `NUM` (`NumType=Card`), `nummod` avec un nom, quel que soit son sens (« un », « seul »)."
 },
 "DET-5": {
  "f": "Déterminants et pronoms : hic, ille, is, omnis",
  "t": "Relation. Un `DET` épithète d'un nom en dépend en `det`. Un `DET` employé seul reçoit la relation de sa fonction : `nsubj`, `obj`, `obl`, `nmod`… Un `DET` attribut est la tête de la proposition (COP-1), même s'il s'accorde avec le sujet (*haec res mea est* : *mea* tête, *res* `nsubj`)."
 },
 "DET-6": {
  "f": "Déterminants et pronoms : hic, ille, is, omnis",
  "t": "Plusieurs déterminants ou pronoms ensemble. Avec un nom, chacun dépend du nom (*hi omnes milites*, *quinto quoque anno*, *unum aliquod uerbum*). Sans nom, la tête est le premier présent dans l'ordre suivant, et les autres en dépendent (`det`, *unus* `nummod`, un adjectif `amod`) :"
 },
 "OR-1": {
  "f": "Discours rapporté",
  "t": "Le discours direct dépend du verbe de parole en `ccomp:reported`, quelle que soit la place du verbe : avant le discours, après lui ou en incise. Ce verbe peut être *inquam*, *aio*, *dico*, *respondeo*, *clamo*, *exclamo*, *for*, *interrogo*, etc. La tête du discours est le prédicat de sa première proposition. Si le verbe de parole lui-même manque (*Tum Scipio : « Atqui nactus es… »*), le reste promu (*Scipio*) est la racine selon ELL-1, et le discours en dépend en `parataxis` (CO-5), et non en `orphan`. Si le discours n'a pas de verbe, sa tête est le reste promu selon ELL-1. Exemples : *Ante hos sex menses male, ait, dixisti mihi* (*dixisti* `ccomp:reported` de *ait*), *Melibeus ait : « Tu… habebis ? »*."
 },
 "OR-2": {
  "f": "Discours rapporté",
  "t": "Avec un verbe de parole passif ou impersonnel (*dictum est*, *scriptum est*, *legitur*, *dicitur*), le discours direct est `csubj:reported`."
 },
 "OR-3": {
  "f": "Discours rapporté",
  "t": "Le verbe de parole et la première phrase du discours forment un seul arbre, même si un deux-points les sépare. Les phrases suivantes du discours sont des arbres distincts, chacune avec sa racine. Une nouvelle incise (*inquit*) dans l'une d'elles la gouverne à son tour selon OR-1. Dans la première phrase, les propositions qui suivent la première se rattachent à elle selon CO-1 et CO-5."
 },
 "OR-4": {
  "f": "Discours rapporté",
  "t": "Un verbe d'opinion, de demande ou de perception employé en parenthèse dépend du prédicat de la proposition en `parataxis:reporting`. C'est le cas de *credo*, *opinor*, *puto*, *quaeso*, *precor*, *obsecro*, *oro*, *spero*, *scio*, *uideo* quand ils ne régissent pas de proposition : *parce, precor*, *Perlege, deprecor, Fortuitorum Remedia*."
 },
 "OR-5": {
  "f": "Discours rapporté",
  "t": "Un mot qui prépare le discours (*hoc*, *haec*, *sic*, *ita*) garde sa relation : `obj` pour *hoc*, `advmod` pour *sic*. Le discours reste `ccomp:reported` du verbe (*sic hoc respondit : « … »*)."
 },
 "OR-6": {
  "f": "Discours rapporté",
  "t": "Discours indirect :"
 },
 "OR-7": {
  "f": "Discours rapporté",
  "t": "Une citation employée comme un nom (*hoc ipsum « honeste, sapienter, iuste »*) reçoit la relation de sa fonction (`nsubj`, `obj`, `nmod`). *hoc* en est le `det`. Sa structure interne est gardée."
 },
 "CIR-1": {
  "f": "Subordonnées circonstancielles",
  "t": "Une proposition circonstancielle dépend du prédicat qu'elle modifie en `advcl`, sans sous-type de sens. Ce prédicat peut être celui de la principale ou celui d'une autre subordonnée. Le subordonnant est `SCONJ` et dépend du prédicat de sa proposition en `mark`. Les seuls sous-types sont ceux des autres fiches : `advcl:cmp` (CMP-3), `advcl:abs` (ABS-1), `advcl:pred` (PRD-1), `advcl:relcl` (REL-2)."
 },
 "CIR-2": {
  "f": "Subordonnées circonstancielles",
  "t": "Sont `SCONJ` :"
 },
 "CIR-3": {
  "f": "Subordonnées circonstancielles",
  "t": "Au sens de lieu, *ubi*, *unde*, *quo* et *qua* sont des adverbes relatifs, non des subordonnants. Ils sont `ADV`, avec la relation `advmod:lmod` dans leur propre proposition. Leur proposition est `acl:relcl` de l'antécédent (*locus ubi…*), ou `advcl:relcl` s'il n'y en a pas (*ubi me recondam* interrogatif : voir REL-5). Au sens de temps (« quand », « dès que »), *ubi* relève de CIR-2."
 },
 "CIR-4": {
  "f": "Subordonnées circonstancielles",
  "t": "La place de la proposition n'y change rien : avant, après ou à l'intérieur de la principale, elle dépend du même prédicat. Un corrélatif de la principale dépend du prédicat principal, et la subordonnée ne se rattache pas à lui. Ces corrélatifs sont *tum*, *ita*, *sic*, *eo* (l'adverbe « pour cela », non l'ablatif de *is*), *ideo*, *idcirco*, *propterea* et *tamen*. Ils sont `advmod`, ou `advmod:tmod` pour *tum*. Dans *tum demum*, *demum* est `advmod:emph` de *tum* (FOC-1)."
 },
 "CIR-5": {
  "f": "Subordonnées circonstancielles",
  "t": "Subordonnants composés :"
 },
 "CIR-6": {
  "f": "Subordonnées circonstancielles",
  "t": "Une subordonnée sans verbe (*si quis*, *si forte*, *quamquam fessus*, *etsi iratus*, *nemo nisi Petrus*) prend pour tête le reste promu selon ELL-1. Ce reste est `advcl`, et le subordonnant est son `mark`. *nisi* « sauf », après une négation ou une interrogation (*non… nisi*, *nemo nisi*, *nihil nisi*), relève de cette règle : `advcl`, et non `advcl:cmp`, car ce n'est pas une comparaison de degré."
 },
 "CIR-7": {
  "f": "Subordonnées circonstancielles",
  "t": "*quamquam*, *etsi* ou *tametsi* en tête d'une phrase indépendante, au sens de « et pourtant » (*quamquam quid loquor ?*), restent `SCONJ` `mark`. Leur proposition est la racine."
 },
 "CIR-8": {
  "f": "Subordonnées circonstancielles",
  "t": "Deux subordonnées coordonnées : la seconde dépend de la première en `conj` (CO-1). Chacune garde son propre subordonnant (*siue… siue*, *si… sin*). Un subordonnant qui n'est pas répété ne se rattache qu'au premier conjoint."
 },
 "CIR-9": {
  "f": "Subordonnées circonstancielles",
  "t": "Subordination « inversée » : quand *cum*, *donec* ou *ni* introduisent l'événement principal (*uix agmen processerat, cum Galli…* ; *labebar longius, ni me retinuissem*), la forme décide, non le sens. La proposition introduite par le subordonnant est `advcl` du prédicat de l'autre."
 },
 "CIR-10": {
  "f": "Subordonnées circonstancielles",
  "t": "Subordonnants accumulés (*nisi si*, *nisi quod*, *praeterquam quod*, *praeterquam si*, *quasi si*, *tamquam si*, *ut si*, *ac si*, *ut ne*) : ils ne forment pas une expression figée (FIX-2). Chacun est `mark` du prédicat de la subordonnée. La relation de celle-ci est `advcl:cmp` si le premier est un comparatif (*quasi*, *tamquam*, *ut*, *ac* : COR-1, CMP-3), `advcl` sinon. Un adverbe de renfort garde sa relation : *praesertim cum* et *maxime cum* (FOC-3), *quippe cum* (PAR-2), *utpote cum* (`ADV` `advmod` du prédicat de la subordonnée)."
 },
 "CIR-11": {
  "f": "Subordonnées circonstancielles",
  "t": "Cause niée puis cause vraie (*non quo… sed quia*, *non quod… sed*, *non quin… sed quia*) : les deux propositions sont coordonnées. La première est `advcl` du prédicat principal, *non* en est `advmod:neg`, et la seconde est `conj` de la première (CIR-8), avec *sed* pour `cc`. *quo*, *quod*, *quin* et *quia* sont `mark`."
 },
 "CIR-12": {
  "f": "Subordonnées circonstancielles",
  "t": "Mot de liaison en tête d'une principale qui suit sa subordonnée (*si…, at…*, *cum…, et…*, *si…, ergo…*, *ubi…, tum…*) : il n'y a pas de coordination entre la subordonnée et la principale. Le mot dépend du prédicat principal selon sa catégorie : *at*, *et*, *atque*, *sed* `cc` (PAR-1), *ergo*, *igitur*, *itaque* `discourse` (PAR-2), *tum*, *iam* `advmod:tmod`, *tamen*, *certe* `advmod` (PAR-4)."
 },
 "CIR-13": {
  "f": "Subordonnées circonstancielles",
  "t": "Subordonnée qui commente l'énoncé et non le fait (*ut ita dicam*, *ne multa dicam*, *nisi fallor*, *si quaeris*, *si me amas*) : elle garde la relation que lui donne son subordonnant, `advcl` du prédicat principal, et `advcl` du mot commenté si elle ne porte que sur lui. Elle n'est pas `parataxis` : seule une incise sans subordonnant l'est (EX-5). *ut opinor*, *ut ait*, *ut uidetur* sont `advcl:cmp` (COR-1), *quod sciam*, *quantum scio* `advcl:relcl` (REL-2)."
 },
 "CIR-14": {
  "f": "Subordonnées circonstancielles",
  "t": "Condition sans subordonnant. Avec *et* (*dic… et eris magnus*), l'arbre suit la conjonction : le second verbe est `conj` du premier (CO-1). Sans aucun mot de liaison, les deux propositions suivent CO-5. Le tour figé *absque te esset* « sans toi » est la seule exception : *esset* est la tête, `advcl` du prédicat principal, et *te* est son `obl`, avec *absque* pour `case`."
 },
 "INT-1": {
  "f": "Interrogation",
  "t": "Une question directe n'a pas de structure propre. Sa racine est le prédicat, comme dans une phrase déclarative. Un pronom ou un déterminant interrogatif (*quis*, *quid*, *qui*, *uter*, *qualis*, *quantus*, *quot*) garde sa fonction dans la phrase : `nsubj`, `obj`, `obl`, `det`, `nmod`… Un adverbe interrogatif est `ADV` :"
 },
 "INT-2": {
  "f": "Interrogation",
  "t": "L'enclitique *-ne* est un token séparé de son hôte, dans un mot multi-tokens (*potesne* → *potes* + *ne*), comme *-que* (CO-3). Son lemme est *ne*, il est `PART`, et il dépend du prédicat de sa proposition, non de son hôte. Il porte `discourse` dans une question directe, `mark` dans une question indirecte (INT-5)."
 },
 "INT-3": {
  "f": "Interrogation",
  "t": "Les particules interrogatives *num*, *nonne*, *numquid*, *ecquid*, *utrum*, *utrumne* et *an* sont `PART`. Seul *an* qui relie deux membres est un coordonnant `CCONJ` (INT-4). Elles dépendent du prédicat de la proposition qu'elles mettent en question :"
 },
 "INT-4": {
  "f": "Interrogation",
  "t": "Question double (*utrum… an…*, *-ne… an…*, *… an…*) : le second membre est `conj` du premier (CO-1), et *an* en est le coordonnant `CCONJ` `cc`. Il en va de même de *an* « ou » entre deux termes hors question (*duobus an tribus mensibus*). *utrum* ou *-ne* du premier membre restent `discourse` ou `mark` de ce membre. *an* est la particule `PART` `discourse` (ou `mark`) seulement quand il ouvre une question simple, sans premier membre dans la même phrase (*an amas ?*). *necne* « ou non » est le second membre réduit : c'est un adverbe (`ADV`), `conj` du premier prédicat, selon ELL-1. *anne* et *annon* sont traités comme *an*, avec *-ne* et *non* séparés."
 },
 "INT-5": {
  "f": "Interrogation",
  "t": "Une question indirecte est `ccomp` du verbe qui la régit. Elle est `csubj` si elle est sujet (*incertum est utrum…*), et `csubj:pass` après un verbe passif (*quaeritur utrum…*). La particule (*-ne*, *num*, *utrum*, *an*) ou *si* interrogatif est `mark` du prédicat de la question. Le pronom ou l'adverbe interrogatif n'est pas `mark` : il garde sa fonction (INT-1), et la proposition n'a alors pas de `mark`. Une question indirecte n'est jamais une relative (REL-5)."
 },
 "INT-6": {
  "f": "Interrogation",
  "t": "*si* interrogatif (*quaero si*, *exspecto si*, *uide si*) et *ne* non enclitique de « pseudo-interrogative » (*uide ne*) sont `SCONJ` `mark`, comme ailleurs. Seule la relation de leur proposition change : `ccomp`, et non `advcl`."
 },
 "INT-7": {
  "f": "Interrogation",
  "t": "*nescio quis*, *nescio quid*, *nescio qui* + nom, *nescio quomodo*, *nescio an* employés comme indéfinis, en tant que constituant d'une autre proposition et sans verbe propre (*grande nescio quid parat*, *nescio qua dulcedine*), forment une expression figée. *nescio* en est la tête : il prend la relation du constituant entier (`obj`, `det`, `advmod`…), et le mot interrogatif dépend de lui en `fixed`. Dès que l'interrogatif a son propre verbe (*nescio quid dicas*), on applique INT-5."
 },
 "INT-8": {
  "f": "Interrogation",
  "t": "Une question sans verbe (*quid ?*, *quid tum ?*, *cur ?*, *quo mihi fortunam ?*) suit SV-1 et ELL-1 : le reste promu est la racine. *quid ?* seul est un `PRON` racine."
 },
 "INT-9": {
  "f": "Interrogation",
  "t": "Une exclamation (*quam magnus !*, *ut…!*, *qualis artifex pereo !*) se traite comme une question directe : *quam* et *ut* exclamatifs sont `ADV` `advmod` du mot qu'ils modifient, et *qualis* garde sa fonction."
 },
 "INT-10": {
  "f": "Interrogation",
  "t": "Accusatif proleptique (« pseudo-objet ») : un accusatif du verbe principal qui est en même temps le sujet de la proposition objet (*nosti Marcellum quam tardus sit*) est `obj` du verbe principal. La proposition reste `ccomp` (INT-5, UT-1), et on ne lui restitue pas de sujet (GEN-7)."
 },
 "INT-11": {
  "f": "Interrogation",
  "t": "*si*, *quasi*, *tamquam* : argument ou circonstant. La proposition est `ccomp` quand elle est l'argument du verbe : *si* après *exspecto*, *conor*, *miror* (*miror si uenit*), *quasi* et *tamquam* après *simulo*, *arguo*, *respondeo* (*simulat quasi eat*). Elle est circonstant dans les autres cas : *si* « pour voir si, au cas où » après un verbe d'action (*circumfunduntur, si aditum reperiant*) est `advcl`, de même que *si* après *mirum est* et *interest* ; *quasi* et *tamquam* de comparaison sont `advcl:cmp` (COR-1)."
 },
 "NEG-1": {
  "f": "Négation",
  "t": "*non*, *haud* et l'adverbe *nē* (prohibitif, et premier élément de *ne… quidem*) sont `PART`, avec le trait `Polarity=Neg`, et dépendent du mot qu'ils nient en `advmod:neg`."
 },
 "NEG-2": {
  "f": "Négation",
  "t": "Négation de proposition : quand la négation porte sur l'ensemble de la proposition, le négateur dépend du prédicat. C'est le verbe, ou le prédicat nominal dans une phrase à copule (COP-1). Ainsi, dans *in deo non sunt accidentia*, *non* dépend de *sunt*. Négation locale : quand la négation porte sur un seul constituant, le négateur dépend de ce constituant (*non magnum modum agri*, *non omnino*, *haud dubie*, *non uxor marito sed uxori maritus*). On ne déplace pas la négation selon le sens. Dans *non puto esse uenales*, la négation qui « monte » de l'infinitive reste sur *puto*, où elle est écrite."
 },
 "NEG-3": {
  "f": "Négation",
  "t": "*nē* adverbe et *nē* conjonction sont deux mots, avec le même lemme *ne*. Dans une proposition indépendante ou principale de volonté (*ne feceris*, *ne timete*, *tu ne cede malis*), *ne* est l'adverbe `PART` `advmod:neg` du prédicat (NEG-1). Dans une proposition subordonnée qu'il introduit (*timeo ne*, *ne uideretur*), *ne* est `SCONJ` `mark` (UT-1, CIR-2). L'enclitique *-ne* relève de INT-2."
 },
 "NEG-4": {
  "f": "Négation",
  "t": "*ne… quidem* : *ne* (`PART` `advmod:neg`) et *quidem* (`PART` `discourse`) dépendent tous deux du mot qu'ils encadrent, qui est le mot mis en relief (*ne epistula quidem* : *epistula*). Si ce mot est le prédicat, ils dépendent du prédicat. *ne quidem* écrit en contact, sans mot entre les deux, est une expression figée : *quidem* dépend de *ne* en `fixed`, et *ne* dépend du mot mis en relief en `advmod:neg` (norme adnotationes-latinae)."
 },
 "NEG-5": {
  "f": "Négation",
  "t": "*nec*, *neque*, *neue* et *neu* sont `CCONJ` avec `Polarity=Neg`, et ne sont jamais découpés (CO-3). Coordonnants, ils sont `cc` du conjoint qu'ils introduisent (CO-2). *nec… nec* : chaque *nec* est `cc` de son conjoint, y compris le premier. *nec* au sens de « pas même » (= *ne… quidem*), sans conjoint, est `advmod:neg` du mot qu'il met en relief."
 },
 "NEG-6": {
  "f": "Négation",
  "t": "Les mots négatifs gardent leur catégorie et leur fonction, avec le trait `PronType=Neg` :"
 },
 "NEG-7": {
  "f": "Négation",
  "t": "Une négation reste seule quand le reste de la proposition est sous-entendu : *an non ?*, *si non*, *uel non*, *non ego*. Seul reste, le négateur est promu : il prend la relation de la proposition absente (`conj`, `advcl`…). S'il reste d'autres constituants (*non ego*), le reste promu est choisi selon l'ordre d'ELL-1 (*ego*), et le négateur en dépend en `orphan`, comme les autres restes. *necne* relève de INT-4."
 },
 "NEG-8": {
  "f": "Négation",
  "t": "Plusieurs négations dans une proposition (*non nihil*, *nemo non*, *non nescio*, *neque… non*) : chaque négateur reçoit sa propre analyse selon NEG-1 à NEG-6. On n'en fusionne aucun, même quand le sens est positif."
 },
 "NEG-9": {
  "f": "Négation",
  "t": "*nolo* est un verbe (`VERB`) : *noli* + infinitif suit la règle des verbes de volonté (infinitif `xcomp`, ACI-2). *caue* + subjonctif sans subordonnant (*caue facias*) : la proposition au subjonctif est `ccomp` de *caue*. *haud scio an* : *haud* nie *scio*, et *an* est `mark` de la question (INT-5)."
 },
 "NEG-10": {
  "f": "Négation",
  "t": "*minus* employé comme négation atténuée (*minus probari* « ne pas être approuvé ») reste l'adverbe *minus* (lemme *parum*, `ADV`) en `advmod` du mot qu'il modifie, sans `Polarity=Neg` : seuls les négateurs de NEG-1 (*non*, *haud*, *ne* adverbe) et *nec* « pas même » (NEG-5) sont `advmod:neg`. Dans *si minus* « sinon », *minus* est le reste promu (NEG-7) : `advcl`, avec *si* pour `mark`. *quominus* relève de UT-1."
 },
 "NEG-11": {
  "f": "Négation",
  "t": "*nullus* « pas du tout » accordé avec un sujet ou un objet déterminé (*is nullus uenit*, *tu nullus affueris*) ne quantifie pas le nom : il nie l'action. Il est `DET` `advcl:pred` du verbe, comme les autres quantificateurs prédicatifs (PRD-1). Épithète d'un nom (*nullus homo uenit*), il est `det` ; seul sans autre sujet, `nsubj`."
 },
 "NEG-12": {
  "f": "Négation",
  "t": "Négation détaillée : après un mot négatif, *neque… neque*, *nec… nec* ou *aut… aut* énumèrent ce qu'il nie (*neminem, neque amicum neque cognatum*). Le premier terme est `appos` du mot négatif (NOM-3), les suivants `conj` du premier, et chaque *neque* est `cc` de son terme (NEG-5). Si les termes détaillent une proposition niée par *non*, le premier est `conj:expl` du mot qu'il précise (CO-7)."
 },
 "PAR-1": {
  "f": "Particules et connecteurs",
  "t": "Les coordonnants gardent leur analyse quand ils relient deux phrases : *et*, *-que*, *atque*, *ac*, *nec*, *neque*, *aut*, *uel*, *sed*, *at*, *ast*, *atqui*, *uerum* et *ceterum* (« mais », « du reste »). Ils sont `CCONJ` et dépendent en `cc` du prédicat de la proposition qu'ils introduisent (CO-2). En tête de phrase, ce prédicat est la racine."
 },
 "PAR-2": {
  "f": "Particules et connecteurs",
  "t": "Les connecteurs et les particules d'interaction sont `PART` et dépendent en `discourse` (PAR-3) : *nam*, *namque*, *enim*, *etenim*, *autem*, *igitur*, *itaque*, *ergo*, *quippe*, *nempe*, *quidem*, *equidem*, *ne* (*nae*) « certes », et *uero* connecteur. Ils ne sont jamais `cc` ni `advmod`. *uerum* « mais » est un coordonnant (PAR-1). Trois mots ont aussi un autre emploi :"
 },
 "PAR-3": {
  "f": "Particules et connecteurs",
  "t": "Un connecteur de phrase dépend du prédicat de la phrase qu'il relie à la précédente, c'est-à-dire du prédicat principal. Cela vaut même quand il est écrit en deuxième position dans une subordonnée initiale ou dans un constituant (*cum autem uenisset*, *si enim*, *in eo autem*). Dans une proposition coordonnée, il dépend du prédicat de ce conjoint. Dans une subordonnée placée après sa principale, il dépend du prédicat de la subordonnée. Dans une proposition sans verbe, il dépend de la tête promue (ELL-1)."
 },
 "PAR-4": {
  "f": "Particules et connecteurs",
  "t": "Les adverbes de liaison sont `ADV` `advmod` du prédicat : *tamen*, *contra*, *nihilominus*, *porro*, *praeterea*, *proinde*, *item*, *itidem*, *ideo*, *idcirco*, *propterea*, *ita*, *sic*. Il en va de même des adverbes d'attitude : *certe*, *profecto*, *sane*, *scilicet* « naturellement », *uidelicet*, *fortasse*, *forsitan*, *immo*. Les adverbes de temps et de lieu suivent LT-3 (*tum*, *deinde*, *postea* : `advmod:tmod`)."
 },
 "PAR-5": {
  "f": "Particules et connecteurs",
  "t": "Une reformulation introduite par *id est*, *hoc est*, *scilicet*, *uidelicet* ou *nempe* (« c'est-à-dire », « à savoir ») dépend de ce qu'elle reformule : en `appos` si elle est nominale, en `parataxis` si c'est une proposition. Le marqueur dépend de la reformulation. *scilicet* et *uidelicet* y sont `ADV` `advmod` ; *nempe* y est `PART` `discourse` (PAR-2). *id est* et *hoc est* forment une expression figée : *id* (ou *hoc*) en est la tête, *est* en dépend en `fixed`, et l'ensemble est `advmod`."
 },
 "PAR-6": {
  "f": "Particules et connecteurs",
  "t": "Plusieurs particules dans une même phrase (*sed tamen*, *at enim*, *et quidem*) reçoivent chacune leur analyse et dépendent toutes du même prédicat. Dans *nam et*, *et* « aussi » n'est pas une particule de liaison, mais une particule d'emphase : il est `ADV` `advmod:emph` du mot qui est sa portée (FOC-1). Elles ne dépendent pas les unes des autres."
 },
 "PAR-7": {
  "f": "Particules et connecteurs",
  "t": "Particules (`PART`). Un mot invariable qui n'est ni préposition (`ADP`), ni coordonnant (`CCONJ`), ni subordonnant (`SCONJ`), ni interjection (`INTJ`) est `PART` s'il n'appartient pas au contenu de sa proposition : il a une place fixe (en tête, en deuxième position ou juste après sa portée), il ne porte jamais d'enclitique (*-ne*, *-que*), il ne forme jamais seul une réponse, et il ne peut être ni nié ni mis en question. Sinon il est `ADV` (*tamen*, *contra*, *ideo*, *certe*, *profecto*, *etiam*, *solum*). Cette règle n'ajoute aucun mot au-delà des listes fermées des fiches, qui sont, pour toute la norme :"
 },
 "PRE-1": {
  "f": "Prépositions",
  "t": "Une préposition est `ADP`, avec le trait `AdpType=Prep`. Elle dépend en `case` de la tête du groupe qu'elle régit, c'est-à-dire du nom, du pronom ou du mot substantivé, jamais d'un adjectif ou d'un déterminant de ce groupe. C'est la tête qui porte la relation du groupe. La place de la préposition n'y change rien : dans *magna cum laude*, *cum* est `case` de *laude* ; dans *qua de causa*, *de* est `case` de *causa*."
 },
 "PRE-2": {
  "f": "Prépositions",
  "t": "Une postposition reçoit la même analyse, avec `AdpType=Post` : *tenus* (*Tauro tenus*), *uersus* (*Romam uersus*), et une préposition placée après son régime (*quem contra*, *his de rebus* restent `Prep`). *cum* soudé à un pronom (*mecum*, *tecum*, *secum*, *nobiscum*, *uobiscum*, *quocum*, *quacum*, *quicum*, *quibuscum*) forme un mot multi-tokens, comme les enclitiques (CO-3) : *me* + *cum*. Le pronom porte la relation du groupe, et *cum* est son `case` (`AdpType=Post`)."
 },
 "PRE-3": {
  "f": "Prépositions",
  "t": "*causa*, *gratia* et *fine* / *fini* (« pour », « jusqu'à ») avec un génitif restent des `NOUN`. Ils prennent la relation du groupe, `obl` en général, et le génitif en dépend en `nmod` : *honoris causa*, *huius rei gratia*. *mea causa*, *tua gratia* : le possessif est `det` (POS-2). *ergo* (+ génitif, « à cause de ») est `ADP` `case` (`AdpType=Post`)."
 },
 "PRE-4": {
  "f": "Prépositions",
  "t": "Le même mot peut être préposition ou adverbe : *ante*, *post*, *contra*, *circa*, *circum*, *prope*, *iuxta*, *supra*, *infra*, *intra*, *extra*, *ultra*, *citra*, *coram*, *pone*, *subter*, *super*, *propter*, *praeter*, *secundum*, *usque*, *clam*, *palam*, *aduersus* (*aduersum*), *circiter*, *subtus*, *simul*, *procul*, *foras*, *foris*. On tranche par l'emploi. S'il régit une forme casuelle, il est `ADP` `case`. Sinon il est `ADV`, avec la relation des adverbes :"
 },
 "PRE-5": {
  "f": "Prépositions",
  "t": "*usque* ou *inde* devant une préposition (*usque ad mortem*, *usque in finem*, *inde a principio*) est `ADV` `advmod` du nom régi par cette préposition. Devant un nom sans préposition (*usque Romam*, et en latin tardif *inde* + ablatif), il relève de PRE-4 et il est `ADP` `case`. *usque quaque*, *usquequo*, *adusque* : voir la fiche des expressions figées."
 },
 "PRE-6": {
  "f": "Prépositions",
  "t": "Une préposition devant un adverbe (*ex inde*, *de repente*, *a foris*, *in perpetuum*, *de improuiso*) dépend de ce mot en `case`. Le mot garde sa catégorie, et le groupe prend la relation du mot (`advmod`, `advmod:lmod`, `obl` pour un adjectif substantivé). Les adverbes écrits en un mot (*abhinc*, *deinde*, *interea*, *postea*, *quamobrem*) ne sont pas découpés."
 },
 "PRE-7": {
  "f": "Prépositions",
  "t": "Une préposition qui régit un infinitif ou une proposition (*inter ualere et aegrotare*, *praeter quod*, *pro eo quod*) dépend de l'infinitif ou du pronom en `case`. Le groupe est `obl`, ou `advcl` si la tête est un verbe fini. Une préposition suivie de *quam* (*antequam*, *postquam*, *priusquam*) est un subordonnant composé (CIR-5), même écrit en deux mots. *post* devant un participe de date (*post traditam*) reste une préposition : `ADP` `case` du participe, et non `mark`."
 },
 "PRE-8": {
  "f": "Prépositions",
  "t": "Deux prépositions coordonnées qui régissent un seul nom (*ante et post brumam*) : la première est `case` du nom, la seconde est `conj` de la première, et la conjonction est `cc` de la seconde. Une préposition non répétée devant des noms coordonnés (*in urbe et agris*) ne dépend que du premier conjoint (CO-4)."
 },
 "PRE-9": {
  "f": "Prépositions",
  "t": "Mesure auprès d'un groupe prépositionnel (*milibus duobus ultra eum*, *citra Veliam milia passuum III*, *paucis diebus ante Kalendas*) : elle dit la distance entre la chose et le repère. Elle dépend en `obl` du nom que régit la préposition, qui ne peut pas avoir de dépendant propre. Avec *ante* et *post* adverbes, elle dépend de l'adverbe (PRE-4)."
 },
 "NOM-1": {
  "f": "Groupe nominal",
  "t": "Tout dépendant nominal d'un nom est `nmod`, sans sous-type, quel que soit son sens. Cela vaut pour le génitif : possession, sujet, objet, partitif, qualité, définition, matière (*piscatores hominum*, *amor patriae*, *uir magni ingenii*, *urbs Romae*). Cela vaut aussi pour l'ablatif de qualité (*uir summa uirtute*), pour le datif adnominal et pour le groupe prépositionnel (*amor in patriam*, *liber de amicitia*). Les génitifs de *is*, *ille*, *hic* relèvent de POS-1 (`nmod`), les possessifs de POS-2 (`det`)."
 },
 "NOM-2": {
  "f": "Groupe nominal",
  "t": "Dans un groupe partitif, le mot de quantité est la tête : *multi militum*, *pars exercitus*, *nihil noui*, *quis nostrum*, *unus ex illis*, *duo milia passuum*, *satis pecuniae* (OBQ-4). Le génitif ou le groupe en *ex* / *de* est `nmod` de ce mot, et c'est ce mot qui porte la relation du groupe. Après un superlatif ou un adjectif (*fortissimi omnium*, *primus omnium*), le génitif partitif est `obl` de l'adjectif."
 },
 "NOM-3": {
  "f": "Groupe nominal",
  "t": "Deux noms au même cas, qui désignent la même entité, sans conjonction ni copule, forment une apposition : *urbs Roma*, *Tarquinius rex*, *flumen Rhenus*, *Petrus apostolus*, *dominus Iesus*. Le premier est la tête, le second dépend de lui en `appos`, quel que soit l'ordre du nom commun et du nom propre. L'apposition détachée (*Chrysopolim cepere, urbem in Arabia*) est aussi `appos` du nom qu'elle reprend, même à distance. Le nom de lieu après *in loco*, *in uico*, *in fundo* (*in loco Padule*) est `appos`."
 },
 "NOM-4": {
  "f": "Groupe nominal",
  "t": "Exceptions à NOM-3 :"
 },
 "NOM-5": {
  "f": "Groupe nominal",
  "t": "Un nom accordé avec un pronom personnel exprimé (*nos consules*, *ego Lemiso*, *uos philosophi*) suit la même alternative. S'il identifie le référent, il est `appos` du pronom. S'il est borné au temps de l'action (*nos consules perferemus*, « en tant que consuls »), il est `advcl:pred`. Avec un sujet non exprimé, le même test s'applique : le nom au nominatif est `nsubj` s'il identifie le référent (*philosophi sumus exorti*, *Themistocles ueni*), et `advcl:pred` s'il est borné au temps de l'action (*quaestorem consul ornaram*, PRD-1)."
 },
 "NOM-6": {
  "f": "Groupe nominal",
  "t": "Un adverbe qui modifie un nom, un quantificateur ou un nombre dans un groupe nominal (*non ita multi*, *circiter mille*, *paene omnes*, *sane pauci*) dépend en `advmod` du mot qu'il modifie : *multi*, *mille* (PRE-4), *omnes*, *pauci*. Un adjectif est `amod`, un participe `acl` (PTC-1)."
 },
 "NOM-7": {
  "f": "Groupe nominal",
  "t": "Une apposition de proposition, c'est-à-dire un groupe nominal qui juge toute la proposition précédente (*rem non difficilem*, *id quod*), dépend du prédicat de cette proposition en `appos`. Une relative autonome dans ce rôle relève de REL-2."
 },
 "NOM-8": {
  "f": "Groupe nominal",
  "t": "*partim* est `ADV`, en `advmod` du prédicat de chaque membre (*partim in pompa, partim in acie*). Suivi d'un génitif partitif dont il désigne une partie (*eorum partim … uoluerunt*), il est la tête du groupe (NOM-2) et prend la relation de sa fonction (`nsubj`). Le génitif est son `nmod`."
 },
 "NOM-9": {
  "f": "Groupe nominal",
  "t": "Termes distributifs. *alius alium*, *alter alterum*, *quisque*, *uterque* avec un verbe au pluriel (*alius alium percontamur*, *pro se quisque pugnant*) disent comment l'action se répartit dans le sujet : le nominatif est `advcl:pred` du verbe (PRD-1), et l'autre terme garde sa fonction (*alium* `obj`). Avec un verbe au singulier, le nominatif est le sujet (`nsubj`). Quand les parties développent un nom du même cas (*classes, alteram Misenensem, alteram Rauennatem*), la première est `appos` du nom (NOM-3) et les suivantes `conj` de la première."
 },
 "NOM-10": {
  "f": "Groupe nominal",
  "t": "Compléments d'un nom d'action. Ils gardent le cas ou la préposition qu'ils auraient avec le verbe (*receptui signum*, *domum reditus*, *supplicatio dies quindecim*, *hanc rem curatio*), mais dépendent du nom en `nmod`, jamais en `obj` ni en `obl` (NOM-1). Un adverbe y est `advmod` (NOM-6 : *bis die frictio*, *deinceps anni*)."
 },
 "NOM-11": {
  "f": "Groupe nominal",
  "t": "Neutre, adverbe de lieu ou de quantité + génitif (*hoc noctis*, *id aetatis*, *quid noui*, *ubi terrarum*, *largiter auri*) : le premier mot est la tête, avec la relation de sa fonction, et le génitif est `nmod` (NOM-2). Il en va de même de *intus*, *foras*, *longe* et *altrinsecus* avec un génitif (*intus aedium*) : ils restent `ADV`, et ne sont pas `case`. *id aetatis*, *id temporis* adverbiaux sont `obl` ou `obl:tmod`. Un adjectif accordé au neutre (*quid laetabile*, *nihil magnificum*) est `amod` du pronom. Les adjectifs *summus*, *medius*, *extremus*, *reliquus* « le haut de, le milieu de » (*summus mons*) sont épithètes du nom, qui reste la tête."
 },
 "NOM-12": {
  "f": "Groupe nominal",
  "t": "Énallage. Un adjectif accordé avec un nom, mais qui qualifie par le sens un autre nom du groupe (*Alexandri Phrygio sub pectore*, *angusti claustra Pelori*), est `amod` du nom avec lequel il s'accorde. On ne le rattache pas à l'autre. De même, quand un adjectif épithète vaut un génitif (*pugna Cannensis*, *erilis filius*), il reste `amod`."
 },
 "VOC-1": {
  "f": "Vocatif et interjections",
  "t": "Un nom (ou un pronom, un adjectif substantivé) en apostrophe dépend en `vocative` du prédicat de la proposition à laquelle il est adressé. Cela vaut quelle que soit sa place : en tête, en incise ou à la fin. Si l'apostrophe est écrite à l'intérieur d'une subordonnée (*si uenies, Marce, gaudebo*), elle dépend quand même du prédicat principal, car elle s'adresse à toute la phrase. Dans un discours direct, ce prédicat principal est celui du discours, non celui du verbe de parole (OR-1). Seule, sans proposition (*o Romani !*), elle est la racine."
 },
 "VOC-2": {
  "f": "Vocatif et interjections",
  "t": "Le nom en apostrophe porte `Case=Voc`, même quand sa forme se confond avec le nominatif (*patres conscripti*, *stulti*). Ses dépendants ont leur relation habituelle : *mea*, *bone* `amod` ou `det`, *adulescentum* `nmod`. Une seconde apostrophe adressée à la même personne (*mea dulcis Ipsitilla, meae deliciae*) est `appos` de la première (NOM-3). Une apostrophe à une autre personne est un second `vocative`."
 },
 "VOC-3": {
  "f": "Vocatif et interjections",
  "t": "Les interjections sont `INTJ` : *o*, *heu*, *eheu*, *heus*, *eho*, *ecce*, *en*, *em*, *uae*, *pro*, *hem*, *ehem*, *euge*, *eia*, *ei*, ainsi que les jurons *hercle*, *mehercule*, *pol*, *edepol*, *ecastor*. Une interjection dépend en `discourse` du prédicat de la phrase qu'elle précède ou qu'elle interrompt. *o* et *pro* devant une apostrophe ou une exclamation (*o nouercales manus*, *pro di immortales*, *o fortunatos*) dépendent du nom qui suit. Seule, une interjection est la racine."
 },
 "VOC-4": {
  "f": "Vocatif et interjections",
  "t": "*ecce* et *en* + nominatif ou accusatif (*ecce homo*, *en Priamus*, *ecce me*) : la phrase est une phrase sans verbe (SV-1). Le nom est la racine, et *ecce* en dépend en `discourse`. Dans *ecce tibi Sebosus !*, *tibi* n'est pas ce que montre *ecce*, mais un datif éthique : il est `obl` du nom, ou du verbe s'il y en a un (OBQ-3). L'accusatif d'exclamation (*me miserum !*) est la racine, de même."
 },
 "VOC-5": {
  "f": "Vocatif et interjections",
  "t": "*uae*, *ei*, *heu* + datif (*uae uictis*, *ei mihi*) : l'interjection est la racine, et le datif en dépend en `obl`. S'il y a un verbe dans la phrase, l'interjection reste `discourse` du verbe et le datif `obl` du verbe."
 },
 "VOC-6": {
  "f": "Vocatif et interjections",
  "t": "Verbes employés comme interjections ou formules :"
 },
 "VOC-7": {
  "f": "Vocatif et interjections",
  "t": "Vocatif hors de l'apostrophe. Un participe ou un adjectif au vocatif par attraction, qui dit l'état du sujet (*quibus Hector ab oris exspectate uenis ?*), est `advcl:pred` du verbe (PRD-1) et garde `Case=Voc`. Un nom employé comme exclamation, sans s'adresser à quelqu'un, est `discourse` du prédicat et garde sa catégorie : *malum* « diable ! » (*quae, malum, audacia est ?*), *di immortales*."
 },
 "NUM-1": {
  "f": "Nombres",
  "t": "Les cardinaux (*unus* à *nongenti*, *mille* au singulier) sont `NUM`, avec le trait `NumType=Card`. Avec un nom, ils en dépendent en `nummod`. Employés seuls, ils prennent la relation de leur fonction (`nsubj`, `obj`, `obl`…). *unus* relève de DET-4."
 },
 "NUM-2": {
  "f": "Nombres",
  "t": "*milia* (pluriel) est un nom de nombre : `NUM` (`NumType=Card`), tête de son groupe. Le multiplicateur en dépend en `nummod` (*duo milia*), et la chose comptée, au génitif, en `nmod` (NOM-2) : *duo milia passuum*. *mille* au singulier, accordé ou indéclinable, est `nummod` du nom (*mille passus*). Avec un génitif (*mille passuum*), il est la tête de son groupe, comme *milia* (test 1), et le génitif est son `nmod`."
 },
 "NUM-3": {
  "f": "Nombres",
  "t": "Un nombre composé écrit en plusieurs mots est une unité. Sans conjonction (*uiginti tres*, *septuaginta duo*, *centum quinquaginta*), le premier mot est la tête et les suivants en dépendent en `flat`. Avec *et* (*tres et uiginti*), les nombres sont coordonnés : `conj` et `cc` (CO-1). La tête du nombre porte la relation du groupe (`nummod` du nom compté, ou la fonction)."
 },
 "NUM-4": {
  "f": "Nombres",
  "t": "Les ordinaux (*primus*, *secundus*… *millesimus*) sont `ADJ`, avec le trait `NumType=Ord`. Ils dépendent du nom en `amod`, ou prennent leur fonction quand ils sont seuls (SUB-2) : *ad sextum dicendum*, *sextum* est `obl`. Seule exception : la fraction ou l'impôt nommés sans *pars* (*tertia* « le tiers », *decuma* « la dîme »), qui ont une entrée de nom, sont `NOUN` (SUB-1) ; dans *tertia pars*, *tertia* est `ADJ` `amod`. Un ordinal composé (*uicesimus sextus*) suit NUM-3 : le premier mot est la tête, les suivants sont `flat`. Les formes adverbiales *primum*, *primo*, *secundo*, *tertio*, *postremo* (« premièrement ») sont `ADV` `advmod`."
 },
 "NUM-5": {
  "f": "Nombres",
  "t": "Un chiffre romain est `NUM`, avec `NumForm=Roman`, et sa valeur dans MISC (`NumValue=10`). Employé comme cardinal (*milia passuum XX*), il est `nummod`. Employé comme ordinal (*legio X*, *anno XII*, *Kal. Ian. III*), il est `amod`, avec `NumType=Ord`. On prend l'ordinal quand le latin lirait un ordinal (*legio decima*, *anno duodecimo*)."
 },
 "NUM-6": {
  "f": "Nombres",
  "t": "Les distributifs (*singuli*, *bini*, *terni*) sont `ADJ` avec `NumType=Dist`, et `amod` du nom. Les adverbes multiplicatifs (*semel*, *bis*, *ter*, *quater*, *deciens*, *milliens*, lemme toujours en *-iens*, LN-4) sont `ADV` avec `NumType=Mult`, et `advmod` du verbe ou du nombre qu'ils multiplient (*bis mille*)."
 },
 "NUM-7": {
  "f": "Nombres",
  "t": "Un nombre dans une mesure garde sa règle, et la mesure prend la relation que lui donne la fiche concernée : âge (*annos natus uiginti* : *annos* `obl:tmod` de *natus*, LT-2), distance (*duo milia passuum abest* : *milia* `obl:lmod`, LT-1), prix (*denariis ducentis* : `obl` des verbes d'achat, `obl:arg` des verbes de coût, OBQ-5)."
 },
 "NP-1": {
  "f": "Noms propres et abréviations",
  "t": "Un nom propre composé de plusieurs noms propres au même cas, sans structure syntaxique interne, a pour tête son premier mot. Les mots suivants en dépendent en `flat:name`, et tous sont `PROPN`. C'est le cas du prénom, du gentilice et du surnom (*Gaius Iulius Caesar*, *Clodius Macer*, *Pontius Pilatus*) et du nom et surnom (*Simon Petrus*, *Iesus Christus*, *Ugolinus Bucciola*). La tête porte la relation du nom entier."
 },
 "NP-2": {
  "f": "Noms propres et abréviations",
  "t": "Un élément au génitif qui dit la filiation ou l'appartenance (*Dantes Alagherii*, *Hannibal Gisgonis*, *Caecilia Metelli*) n'est pas une partie du nom au même cas. Il est `nmod` du nom (NOM-1). *filius*, *filia*, *uxor* dans *Marcus Marci filius* sont `appos` du nom (NOM-3), et le génitif est `nmod` de *filius*."
 },
 "NP-3": {
  "f": "Noms propres et abréviations",
  "t": "Un nom propre qui a une structure interne garde cette structure, avec `PROPN` sur ses mots propres : *Forum Iulii* (*Iulii* `nmod`), *Aquae Sextiae* (*Sextiae* `amod`, `ADJ`), *Sanctus Petrus* (*Sanctus* `amod`). Un surnom écrit avec une majuscule par l'édition (*Alexander Magnus*, *Scipio Africanus*) est un `PROPN` `flat:name`. Un adjectif écrit en minuscule (*Alexander magnus*) est `amod`."
 },
 "NP-4": {
  "f": "Noms propres et abréviations",
  "t": "Un nom commun joint à un nom propre (*Pontio Pilato praesidi*, *Andrea clerico*, *rex Ptolemaeus*) relève de l'apposition (NOM-3). Deux personnes nommées à la suite, avec ou sans conjonction (*Castorem Pollucemque*), sont coordonnées : `conj` (CO-1)."
 },
 "NP-5": {
  "f": "Noms propres et abréviations",
  "t": "Un mot abrégé (*M.*, *C.*, *Cn.*, *Kal.*, *Id.*, *Non.*, *a. d.*, *cos.*, *cap.*, *S.P.Q.R.*) garde dans FORM la forme écrite, point compris. Il reçoit le lemme, la catégorie et les traits du mot complet, plus `Abbr=Yes`, et la relation que recevrait ce mot. Un sigle de plusieurs mots écrit en un token (*S.P.Q.R.*) est un seul token, sans découpage : `PROPN` s'il nomme une entité (*S.P.Q.R.*), `NOUN` sinon (*S.C.* « sénatus-consulte »)."
 },
 "NP-6": {
  "f": "Noms propres et abréviations",
  "t": "Dates :"
 },
 "IMP-1": {
  "f": "Verbes impersonnels et réfléchi",
  "t": "La proposition qui accompagne un verbe impersonnel est son sujet : `csubj`. C'est le cas d'une infinitive, avec ou sans accusatif, d'une proposition en *ut*, *quod* ou *ne*, ou d'un subjonctif sans subordonnant. Les verbes concernés sont *oportet*, *licet*, *libet*, *decet*, *placet*, *constat*, *apparet*, *accidit*, *contingit*, *fit*, *sequitur*, *interest*, *refert*, et *necesse est* ou *opus est* (ACI-1, UT-1). Ainsi, dans *salvos sis licet*, *sis* est `csubj` de *licet*."
 },
 "IMP-2": {
  "f": "Verbes impersonnels et réfléchi",
  "t": "L'accusatif qui accompagne *oportet* + infinitif (*te oportet ire*) est le sujet de l'infinitif (`nsubj` de *ire*), qui est `csubj` d'*oportet*. Le datif de *licet*, *libet*, *placet*, *expedit* (*licet mihi*) est `obl:arg` du verbe impersonnel (OBQ-1). Quand l'infinitif est *esse* avec un attribut (*licet mihi esse beato*), l'attribut est la tête de la proposition `csubj`, et *esse* en est le `cop` (COP-1)."
 },
 "IMP-3": {
  "f": "Verbes impersonnels et réfléchi",
  "t": "Verbes de sentiment (*pudet*, *piget*, *paenitet*, *taedet*, *miseret*) :"
 },
 "IMP-4": {
  "f": "Verbes impersonnels et réfléchi",
  "t": "*interest* et *refert* : la personne intéressée, au génitif (*aratoris interest*), ou le possessif à l'ablatif féminin (*mea*, *tua*, *sua*), est `obl:arg`, le possessif restant `DET`. La chose qui importe est `csubj` (proposition) ou `nsubj` (pronom neutre). Le degré est circonstant : `obl` pour un génitif (*magni*, *tanti interest*), `advmod` pour un adverbe (*multum*, *maxime*). Il en va de même du but en *ad* + accusatif, `obl` (*ad honorem nostrum interest*)."
 },
 "IMP-5": {
  "f": "Verbes impersonnels et réfléchi",
  "t": "Passif impersonnel (*pugnatum est*, *itur*, *uentum est*, *mihi persuasum est*, *dictum est*) : le participe est la tête, *est* est `aux:pass`, et il n'y a pas de sujet. Une proposition qui dépend du verbe (*dictum est quod…*, *persuasum est ut…*) est `csubj:pass`. Le datif exigé par le verbe est `obl:arg` (OBQ-1 : *mihi persuasum est*). Le datif d'agent est `obl:agent` (AG-2 : *mihi deliberatum est*), et le datif libre `obl` (OBQ-3)."
 },
 "IMP-6": {
  "f": "Verbes impersonnels et réfléchi",
  "t": "Les verbes météorologiques (*pluit*, *tonat*, *ningit*, *lucescit*, *uesperascit*) n'ont d'ordinaire pas de sujet. Un nom au nominatif, s'il y en a un, est `nsubj` (*pluit nimbus*, *dies illucescit*) ; ce qui tombe est `obj` à l'accusatif (*sanguinem pluit*) et `obl` à l'ablatif (*imbri lapidauit*). On n'ajoute jamais de sujet explétif, et la relation `expl` n'est pas employée en latin."
 },
 "IMP-7": {
  "f": "Verbes impersonnels et réfléchi",
  "t": "Le réfléchi *sui* / *sibi* / *se* est `PRON`, avec `Reflex=Yes`. Il prend toujours la relation de sa fonction : `obj` (*se torquet*), `obl:arg` (*sibi*, datif exigé), `obl` (*secum*, *inter se*), et `nsubj` dans une infinitive (*dixit se uenturum*, ACI-1). Il n'est jamais `expl`, même quand le sens est moyen (*se mouere*, *se recipere*). *inter se* « mutuellement » est `obl`. *inuicem* « mutuellement, tour à tour » est `ADV` `advmod` ; *in uicem*, en deux mots, est `obl`. Le datif réfléchi superflu (*tibi habe*, *sibi uelle*) est `obl` aussi. Le possessif *suus* est `DET` avec `Reflex=Yes` (POS-2)."
 },
 "IMP-8": {
  "f": "Verbes impersonnels et réfléchi",
  "t": "*est* impersonnel (« il est possible, il est permis, c'est un fait que ») + infinitif ou proposition (*scire est*, *est ut*) : *est* est la tête (`AUX`, COP-2), et l'infinitif ou la proposition est son `csubj` (IMP-1). *habet* impersonnel (*bene habet* « c'est bien ») est `VERB` sans sujet. En latin tardif, *habet* « il y a » (et *facit*) prend un accusatif : il est `obj`, sauf s'il est une étendue de lieu ou de temps (`obl:lmod`, `obl:tmod`, LT-1, LT-2)."
 },
 "IMP-9": {
  "f": "Verbes impersonnels et réfléchi",
  "t": "*uenit mihi in mentem* : *in mentem* est `obl:arg` de *uenit*, avec `LocFig=Yes` (LT-4), et la personne au datif est `obl`. Ce à quoi l'on pense est `nsubj` au nominatif (*haec mihi in mentem ueniunt*), `csubj` si c'est une proposition (*in mentem uenit ut…*), et `obl:arg` au génitif : le verbe est alors impersonnel (*uenit mihi Platonis in mentem*), comme en IMP-3."
 },
 "IMP-10": {
  "f": "Verbes impersonnels et réfléchi",
  "t": "*coeptus sum*, *desitus sum* + infinitif passif (*urbs coepta est oppugnari*, *desitum est disputari*) : le participe est la tête, *sum* est `aux:pass`, et l'infinitif est `xcomp` (ACI-2), jamais `csubj:pass`. Le passif du premier verbe ne fait que répéter celui de l'infinitif. Le sujet est `nsubj:pass` de *coeptus* ; avec un infinitif impersonnel, il n'y a pas de sujet."
 },
 "IMP-11": {
  "f": "Verbes impersonnels et réfléchi",
  "t": "*opus est*, *usus est* « il faut, on a besoin de » : *opus* (ou *usus*), `NOUN`, est la tête, et *est* est `cop`. La chose nécessaire à l'ablatif est `obl:arg` (*opus est pecunia*) ; au nominatif, elle est `nsubj` (*dux nobis opus est*). La personne au datif est `obl`. Un participe neutre à l'ablatif (*mature facto opus est*, *opus est istuc exquisito*) est lui-même `obl:arg`, et garde ses compléments : *istuc* `obj`, une proposition `ccomp`. Un infinitif ou une proposition est `csubj` (IMP-1)."
 },
 "DA-1": {
  "f": "Double accusatif",
  "t": "Avec les verbes d'enseignement et de demande (*doceo*, *edoceo*, *dedoceo*, *rogo*, *interrogo*, *perrogo*, *consulo*, *percontor*, *oro*, *posco*, *reposco*, *exposco*, *flagito*, *postulo*, *celo*), la personne à l'accusatif est `obj` : c'est l'accusatif qui devient sujet au passif (*doceor*, *rogatus sum*). La chose enseignée, demandée ou cachée est `obl:arg`, qu'elle soit un nom (*sapientiam*, *modium tritici*) ou un pronom neutre (*quicquam*, *hoc*, *id*). Si la personne n'est pas à l'accusatif, qu'elle soit absente (*artem docet*) ou au tour prépositionnel (*nummos ab eo poscit* : *eo* `obl:arg`, OBQ-6), la chose est le seul accusatif du verbe : elle est `obj` (OBQ-1), et `nsubj:pass` au passif (*consulatus petitur*)."
 },
 "DA-2": {
  "f": "Double accusatif",
  "t": "Avec *moneo*, *admoneo*, *hortor*, *cogo* et un pronom ou adjectif neutre (*hoc te moneo*, *id te cogit*, *pauca te hortor*), la personne est `obj` et le neutre `obl:arg`, comme en DA-1. Sans la personne, le neutre est `obj`."
 },
 "DA-3": {
  "f": "Double accusatif",
  "t": "Avec les composés de *trans*, *circum*, *praeter* (*traduco*, *traicio*, *transporto*, *circumduco*, *transmitto*), l'objet déplacé est `obj`, et le lieu franchi ou contourné est `obl:lmod` (LT-1, LT-5) : *milites flumen traducit*."
 },
 "DA-4": {
  "f": "Double accusatif",
  "t": "Au passif, l'ancien objet est `nsubj:pass`, et l'accusatif conservé garde sa relation (`obl:arg` ou `obl:lmod`) : *rogatus sententiam*, *Rhenum traducti*."
 },
 "DA-5": {
  "f": "Double accusatif",
  "t": "La chose peut être une proposition : une interrogative indirecte (*rogo te quid facias*) ou une proposition en *ut* (*rogo te ut uenias*). Elle est alors `ccomp` (INT-5, UT-1), et la personne reste `obj`."
 },
 "DA-6": {
  "f": "Double accusatif",
  "t": "Ce n'est pas un double accusatif quand le second accusatif est l'attribut de l'objet (*eum consulem creant*, *me miserum facis*). Il relève de OC-1 (`xcomp`), et les deux accusatifs deviennent nominatifs au passif."
 },
 "DA-7": {
  "f": "Double accusatif",
  "t": "L'accusatif de relation, qui désigne la partie du corps ou l'aspect concerné, est `obl` du verbe ou de l'adjectif qu'il précise, même auprès d'un participe passif : *tremit artus*, *os umerosque deo similis*, *nuda pedem*. Ce n'est pas un objet. De deux accusatifs qui désignent un tout et sa partie (*Latagum occupat os*), le tout est `obj` et la partie `obl`."
 },
 "DA-8": {
  "f": "Double accusatif",
  "t": "Avec un verbe d'habillement au passif autocausatif (*induor*, *exuor*, *cingor*, *accingor*, *amicior*), l'accusatif du vêtement est `obj` : *indutus togam*, *galeam induitur*. Le sujet reste `nsubj:pass` (MOD-5)."
 },
 "DA-9": {
  "f": "Double accusatif",
  "t": "Un neutre à l'accusatif employé comme circonstant de manière ou de quantité (« accusatif adverbial ») :"
 },
 "DA-10": {
  "f": "Double accusatif",
  "t": "Objet incorporé au verbe : *animum aduertere rem* « remarquer une chose », *ludos facere aliquem* « se jouer de quelqu'un ». Le nom et le verbe valent ensemble un verbe transitif. L'objet de l'ensemble, qui devient sujet au passif (*id animum aduersum est*), est `obj` ; le nom incorporé est `obl:arg`, comme le second accusatif de DA-1. Si le nom est le seul accusatif (*animum aduerte*, *ludos facere alicui*), il est `obj`."
 },
 "QQ-1": {
  "f": "Complétives en quod et quin",
  "t": "Une proposition en *quod*, *quia* ou *quoniam* qui est l'objet du verbe est `ccomp`, et son subordonnant `SCONJ` `mark`. C'est le cas après les verbes de dire, savoir, voir (latin tardif : *dico quod*, *scio quia*, et de même *quomodo* et *quemadmodum* « que », quand ils ne disent plus la manière), après *praetereo*, *mitto*, *omitto* (« je passe sur le fait que »), après les verbes de sentiment (*gaudeo*, *doleo*, *laetor*, *miror*, *queror*) et après les verbes d'éloge, de blâme, de félicitation et de remerciement (*laudo*, *uitupero*, *accuso*, *obiurgo*, *excuso*, *gratulor*, *gratias ago*). La place de la proposition n'y change rien (*quod scribis, gaudeo* : `ccomp`). La personne louée ou blâmée non plus, qu'elle soit objet, datif ou sujet du passif : *laudo te quod uenisti*, *gratulor tibi quod uenisti*, *laudor quod ueni* ont une proposition `ccomp`, car elle dit le contenu de l'éloge. Après *damno* et *condemno*, la proposition dit la raison : `advcl` (QQ-4)."
 },
 "QQ-2": {
  "f": "Complétives en quod et quin",
  "t": "Une proposition en *quod* qui est le sujet est `csubj` : *accedit quod*, *fit quod*, *bene accidit quod*, *apparet quod*, *constat quod*. Elle est `csubj:pass` après un verbe passif (*dicitur quod*, *non dicitur quod*)."
 },
 "QQ-3": {
  "f": "Complétives en quod et quin",
  "t": "Une proposition en *quod* qui développe un pronom préparatoire ou un nom de fait (*hoc… quod*, *illud… quod*, *ex eo quod*, *in hoc quod*, *ea res quod*) dépend de ce pronom ou de ce nom en `acl`. Le pronom garde sa fonction : `nsubj`, `obj`, `obl`… Ainsi, dans *hoc leue est quod sum nocens*, *hoc* est `nsubj` de *leue*, et la proposition est `acl` de *hoc*. Cela vaut aussi pour les subordonnants composés de CIR-5, et pour une proposition en *ut* ou *ne* ou une infinitive qui développe un pronom préparatoire (*hoc utile est, ut…*, *id ago ut…*, *illud scio, te errare*) : elle dépend du pronom en `acl`, et non du verbe en `ccomp` ou `csubj` (UT-1, ACI-1)."
 },
 "QQ-4": {
  "f": "Complétives en quod et quin",
  "t": "*quod* causal (« parce que ») est `advcl` (CIR-1), y compris après *damno* et *condemno* (*damnatus est quod…*). *quod* de relation en tête de phrase (« quant au fait que ») est aussi `advcl` du prédicat principal, quand celui-ci n'a pas de place pour la proposition (*quod scribis…, mihi mens integra est*). Dans *quod ad me attinet* « en ce qui me concerne » (et avec *pertinet*), *quod* n'est pas un subordonnant : c'est le relatif (`PRON`, lemme *qui*), `nsubj` d'*attinet*, et la proposition est une relative autonome, `advcl:relcl` (REL-2). Il en va de même de *quae ad… attinent* et de *quantum ad… attinet*. *quod* en tête d'une phrase sans principale (*quod nihil… praedicatur*, titre ou thèse) a sa proposition pour racine."
 },
 "QQ-5": {
  "f": "Complétives en quod et quin",
  "t": "*quin* :"
 },
 "QQ-6": {
  "f": "Complétives en quod et quin",
  "t": "*quod* relatif ou conjonction ? Si *quod* a une fonction dans sa proposition (sujet, objet), c'est le pronom relatif (REL-3). Sinon c'est la conjonction `SCONJ`."
 },
 "COR-1": {
  "f": "Corrélatives et comparatives de manière",
  "t": "Une proposition de manière ou de comparaison introduite par *ut*, *sicut*, *sicuti*, *uelut*, *ueluti*, *tamquam*, *quasi*, *quemadmodum*, *ceu*, *prout* est `advcl:cmp` du prédicat qu'elle modifie. Le subordonnant est `SCONJ` et dépend du prédicat de sa proposition en `mark`. Le prédicat qu'elle modifie peut aussi être un nom ou un adjectif prédicatif (*perfecti sicut pater*)."
 },
 "COR-2": {
  "f": "Corrélatives et comparatives de manière",
  "t": "Une comparative de manière sans verbe (*sicut oues*, *uelut umbra*, *tamquam hostis*, *ut consul*) suit ELL-3. Le reste promu est `advcl:cmp`, et le subordonnant est son `mark`. Ce n'est pas `obl:cmp` : seule la comparaison de degré à un terme (CMP-2) l'emploie."
 },
 "COR-3": {
  "f": "Corrélatives et comparatives de manière",
  "t": "Un corrélatif de manière dans la principale (*ita*, *sic*, *item*, *proinde*, *perinde*, *eodem modo*) dépend du prédicat principal en `advmod` (ou `obl` s'il est nominal). La subordonnée dépend aussi de ce prédicat, et non du corrélatif (CIR-4). Cela vaut que la subordonnée précède (*sicut… sic*) ou suive (*ita… ut*)."
 },
 "COR-4": {
  "f": "Corrélatives et comparatives de manière",
  "t": "Comparaison d'égalité (*tam… quam*, *aeque… ac*, *non minus… quam*) : *tam* est `advmod` du mot qu'il gradue. La proposition ou le terme introduit par *quam* dépend de ce même mot (CMP-5), en `advcl:cmp` s'il contient un verbe et en `obl:cmp` s'il n'est qu'un terme (CMP-2, CMP-3)."
 },
 "COR-5": {
  "f": "Corrélatives et comparatives de manière",
  "t": "*tam… quam* « aussi bien… que », sans mot gradué et entre deux termes de même fonction (*tam de casis quam de rebus*, *tam clerici quam laici*), est une coordination (CO-6). Le second terme est `conj` du premier. *tam* et *quam* sont `CCONJ`, et chacun est `cc` du terme qu'il introduit."
 },
 "COR-6": {
  "f": "Corrélatives et comparatives de manière",
  "t": "*tantus… quantus*, *talis… qualis*, *tot… quot*, *totiens… quotiens* : la proposition de *quantus*, *qualis*, *quot* ou *quotiens* est comparative. Elle est `advcl:cmp` du corrélatif, qui porte le degré ou la qualité (CMP-5). Le relatif garde sa fonction dans sa proposition (REL-3). Le corrélatif garde la sienne : `det` d'un nom, attribut, `obj`… *tantus*, *talis*, *quantus* et *qualis* sont `DET` (DET-1). Sans corrélatif (*qualis erat*, *quantum potest*), la proposition de *quantus*, *qualis* ou *quot* est `advcl:cmp` du prédicat qu'elle modifie. *quotiens* sans *totiens* est un subordonnant temporel « chaque fois que » : `SCONJ` `mark`, proposition `advcl` (CIR-2)."
 },
 "COR-7": {
  "f": "Corrélatives et comparatives de manière",
  "t": "Comparaison proportionnelle (*quo… eo*, *quanto… tanto*) : *quo* et *quanto* sont la mesure de la différence dans leur proposition, en `obl` (CMP-6). Leur proposition est `advcl:cmp` du prédicat principal. *eo* (ablatif de *is*, `DET`) et *tanto* sont `obl` du comparatif de la principale."
 },
 "COR-8": {
  "f": "Corrélatives et comparatives de manière",
  "t": "Une proposition consécutive annoncée par un corrélatif (*ita… ut*, *tam… ut*, *tantus… ut*, *adeo… ut*, *talis… ut*) n'est pas comparative. Elle est `advcl` du prédicat principal (UT-2), le corrélatif restant `advmod`, `amod` ou `det`."
 },
 "COR-9": {
  "f": "Corrélatives et comparatives de manière",
  "t": "*quasi*, *tamquam* ou *uelut* au sens de « pour ainsi dire » ou « environ », sans comparaison reconstructible (*quasi quidam*, *quasi decem*), sont `ADV` `advmod` du mot qu'ils modifient."
 },
 "COR-10": {
  "f": "Corrélatives et comparatives de manière",
  "t": "Proportion avec un superlatif ou un comparatif. *ut quisque… ita* (*ut quisque est optimus, ita minime…*), *quam… tam* (*quam maxime… tam maxime*, *quam magis… tam magis*) : la proposition en *ut* ou *quam* est `advcl:cmp` du prédicat principal, comme en COR-7, et son introducteur est `mark`. *ita* et *tam* sont `advmod` du prédicat principal, ou du mot qu'ils graduent. *quisque* garde sa fonction dans la première proposition."
 },
 "COR-11": {
  "f": "Corrélatives et comparatives de manière",
  "t": "*ut* restrictif ou explicatif. Avec un nom ou un groupe (*acuti homines, ut Siculi*, *multae, ut in homine Romano, litterae*, « pour un Romain »), il suit COR-2 : `advcl:cmp` du mot qualifié. Avec un verbe (*Clodius, ut erat furiosus*, *ut fit*, *ut temporibus illis*), la proposition est `advcl:cmp` du prédicat qu'elle explique. Un nom en *ut* « en qualité de » accordé avec un nom de la proposition (*ut consul*) dépend du verbe."
 },
 "EX-1": {
  "f": "Dislocation, parenthèse, ponctuation et racine",
  "t": "Un thème, c'est-à-dire un groupe nominal placé en tête, sans fonction marquée dans la proposition qui suit et souvent repris par un pronom (*cancer ater, is olet* ; nominatif suspendu), est `dislocated` du prédicat de cette proposition, sans sous-type. Le pronom de reprise garde sa fonction (*is* `nsubj`)."
 },
 "EX-2": {
  "f": "Dislocation, parenthèse, ponctuation et racine",
  "t": "Un constituant en tête qui porte une préposition ou un cas de complément (*de forma*, *ceterum de…*) n'est pas un thème : il est `obl` du prédicat principal. Une proposition en *quod ad… attinet* ou *pertinet* n'est pas non plus `dislocated` : c'est une relative, `advcl:relcl` du prédicat principal (QQ-4)."
 },
 "EX-3": {
  "f": "Dislocation, parenthèse, ponctuation et racine",
  "t": "Une relative antéposée reprise par un mot de la principale n'est pas `dislocated` :"
 },
 "EX-4": {
  "f": "Dislocation, parenthèse, ponctuation et racine",
  "t": "Une queue, c'est-à-dire une précision ajoutée après la proposition et qui désigne le même référent qu'un de ses constituants (*hanc… sacram urnam Veneris* ; *pretium recepi, argento soledos dece*), est `appos` de ce constituant (NOM-3), même si c'est un pronom. Elle n'est pas `dislocated`. Une queue introduite par *dico* (« je veux dire ») a *dico* pour tête, en `parataxis`."
 },
 "EX-5": {
  "f": "Dislocation, parenthèse, ponctuation et racine",
  "t": "Une parenthèse, c'est-à-dire une phrase ou une proposition insérée sans lien grammatical (*balbi non sumus*, *nec quisquam alius affuit*), est `parataxis` du prédicat de la proposition hôte. Exceptions :"
 },
 "EX-6": {
  "f": "Dislocation, parenthèse, ponctuation et racine",
  "t": "Ponctuation (norme adnotationes-latinae) : chaque signe est `PUNCT`, de lemme sa forme, en `punct`, et n'a jamais de dépendant. On le rattache selon le premier de ces cas qui s'applique :"
 },
 "EX-7": {
  "f": "Dislocation, parenthèse, ponctuation et racine",
  "t": "Racine : chaque phrase a une seule racine, le prédicat de sa proposition principale. S'il y a plusieurs principales coordonnées, c'est le premier conjoint (CO-1). Une phrase sans verbe suit SV-1 à SV-3. La phrase est délimitée par le point, le point d'interrogation et le point d'exclamation de l'édition. Le point-virgule et le deux-points ne la coupent pas (OR-3)."
 },
 "EX-8": {
  "f": "Dislocation, parenthèse, ponctuation et racine",
  "t": "Lacunes et signes d'édition (*[--]*, *†*, *\\*\\*\\**, *+*, *< >*) : `PUNCT` `punct`, rattachés selon EX-6. Un mot mutilé dont on ne peut pas dire la fonction est `X`, en `dep` du prédicat de sa proposition. C'est le seul emploi de `dep`."
 },
 "EX-9": {
  "f": "Dislocation, parenthèse, ponctuation et racine",
  "t": "Répétition ou correction de copiste conservée par l'édition (dittographie, faux départ) : la forme abandonnée est `reparandum` de celle qui la remplace. Elle garde sa catégorie et n'a pas d'autre dépendant."
 },
 "EX-10": {
  "f": "Dislocation, parenthèse, ponctuation et racine",
  "t": "Mot qui annonce une phrase : *hoc*, *illud*, *ita*, *sic* suivis, sans subordonnant, d'une proposition indépendante qui les développe (*sic est factum : seruus uenit* ; *hoc scio : non redibit*). Le mot garde sa fonction (*sic* `advmod`, *hoc* `obj`), et la proposition est `parataxis` du prédicat qui le contient. Elle n'est ni `appos` ni `ccomp`, sauf si c'est un discours direct (OR-1). Avec un subordonnant ou un infinitif (*hoc scio, eum uenisse*), la proposition est `acl` du pronom (QQ-3)."
 },
 "FIX-1": {
  "f": "Expressions figées et subordonnants composés",
  "t": "`fixed` ne s'emploie que pour une suite de mots contigus qui remplit le rôle d'un seul mot grammatical (adverbe, subordonnant, préposition, connecteur, interjection), dont on ne peut ni fléchir, ni modifier, ni séparer les éléments. Seule exception à l'absence de flexion : *nescio quis* et ses variantes, où *quis* se décline (*nescio quem*, INT-7). Le premier mot est la tête : il prend la relation de toute l'expression, et chacun des suivants en dépend directement en `fixed`, sans autre dépendant. Chaque mot garde sa catégorie et son lemme. Seule exception à la contiguïté : *-cumque*, *-libet* et *-uis* séparés de leur pronom (ORD-5)."
 },
 "FIX-2": {
  "f": "Expressions figées et subordonnants composés",
  "t": "Liste fermée des expressions `fixed` :"
 },
 "FIX-3": {
  "f": "Expressions figées et subordonnants composés",
  "t": "Ne sont pas `fixed` les suites dont un élément fléchit ou se laisse modifier (sauf *nescio quis*, FIX-1). Elles reçoivent leur analyse ordinaire :"
 },
 "FIX-4": {
  "f": "Expressions figées et subordonnants composés",
  "t": "*quod* devant *si*, *nisi*, *ubi*, *cum*, *ut* ou *utinam* en tête de phrase (*quod si…*, *quod ubi…*) est un connecteur. Il est `PART` (lemme *quod*) et dépend en `discourse` du prédicat principal (PAR-3). Ce n'est ni un pronom ni un subordonnant, et il ne forme pas d'expression figée avec *si*."
 },
 "FIX-5": {
  "f": "Expressions figées et subordonnants composés",
  "t": "Formules des chartes :"
 },
 "SUP-1": {
  "f": "Supin",
  "t": "Le supin est `VERB`, avec le trait `VerbForm=Sup` et un cas : `Case=Acc` en *-um*, `Case=Abl` en *-u*. Son lemme est celui du verbe (*salutatum* → *saluto*). Ce n'est pas un `NOUN`."
 },
 "SUP-2": {
  "f": "Supin",
  "t": "Le supin en *-um* après un verbe de mouvement ou qui implique un mouvement (*eo*, *uenio*, *mitto*, *proficiscor*, *uoco*, *do*) est `advcl` de ce verbe : c'est une proposition finale. Il n'est ni `obj`, ni `obl:lmod`, ni `ccomp`, ni `xcomp`. Ses compléments dépendent de lui (*rogatum auxilium* : *auxilium* `obj` de *rogatum*)."
 },
 "SUP-3": {
  "f": "Supin",
  "t": "Le supin en *-u* qui précise un adjectif ou une expression d'évaluation (*facilis*, *difficilis*, *mirabilis*, *incredibilis*, *dignus*, *horribilis*, *optimus*, *fas*, *nefas*, *opus est*) est `advcl` de cet adjectif ou de ce nom prédicat. Ce n'est ni `obl` ni `nmod`. Le groupe inséré comme un commentaire (*mirabile dictu*) est `parataxis` (EX-5), avec le supin `advcl` de l'adjectif."
 },
 "SUP-4": {
  "f": "Supin",
  "t": "Infinitif futur passif (*urbem captum iri*, *se occisum iri*) : *iri* est un `VERB` à l'infinitif, tête de la proposition, avec la relation de celle-ci (`ccomp` dans une infinitive, ACI-1). Le supin en dépend en `advcl`, selon SUP-2. Le nom à l'accusatif (*urbem*) est l'`obj` du supin. Ce n'est pas le sujet de *iri*, qui est impersonnel. On n'emploie pas `aux` : seul *sum* est auxiliaire (COP-3)."
 },
 "SUP-5": {
  "f": "Supin",
  "t": "Une forme en *-um* ou en *-u* n'est un supin que dans les emplois de SUP-2 (*-um* après un verbe de mouvement) et de SUP-3 (*-u* auprès d'une expression d'évaluation). Partout ailleurs, c'est le nom verbal de la quatrième déclinaison, `NOUN` sous son propre lemme : avec un déterminant, un adjectif ou une préposition, en fonction de nom (sujet, objet, complément du nom), ou en complément d'un verbe ou d'un autre adjectif. Exemples : *auditu* dans *auditu percipere*, *maior natu*, *in conspectum*, *intellectu* « par l'intelligence »."
 },
 "FOC-1": {
  "f": "Adverbes focalisants",
  "t": "Les particules d'emphase sont `advmod:emph` et dépendent du mot qui est leur portée. Cela vaut pour les additives et les scalaires (*etiam*, *quoque*, *et* et *uel* « aussi, même », *adeo* « même, justement »), les exclusives (*solum*, *tantum*, *modo*, *tantummodo*, *solummodo*, *dumtaxat*) et les particularisantes (*saltem*, *demum*, *praesertim*, *imprimis*). Si la portée est toute la proposition, ou le prédicat lui-même, elles dépendent du prédicat."
 },
 "FOC-2": {
  "f": "Adverbes focalisants",
  "t": "Catégories :"
 },
 "FOC-3": {
  "f": "Adverbes focalisants",
  "t": "Portée et place. La particule dépend de la tête du constituant qui est sa portée, et sa place permet de le trouver. *quoque*, *solum*, *modo*, *demum*, *dumtaxat* et *adeo* suivent leur portée : ils dépendent de la tête du constituant qui les précède immédiatement. Exception : dans *non solum* et *non modo*, *solum* et *modo* précèdent leur portée (FOC-5). Après *atque*, *ac* ou *et*, *adeo* précède sa portée, le second conjoint, et dépend de sa tête (*hoc consilio atque adeo hac amentia*). *etiam*, *et*, *uel*, *saltem*, *praesertim* et *imprimis* précèdent leur portée : ils dépendent de la tête du constituant qui les suit immédiatement. *tantum*, *tantummodo* et *solummodo* n'ont pas de place fixe : ils dépendent de la tête de celui des deux constituants voisins que le sens oppose à d'autres (*locum tantum… mutarat* « il n'avait changé que le lieu » : *locum* ; *tantummodo gloriae auidus* « avide de gloire seulement » : *gloriae*). Si le sens ne permet pas de choisir, ils dépendent du constituant qui les précède, comme *solum*, et en tête de proposition de celui qui les suit. Si la portée est une proposition subordonnée (*praesertim cum*, *saltem si*), la particule dépend du prédicat de cette subordonnée. *etiam si* écrit en contact n'en relève pas : c'est un subordonnant composé (CIR-5)."
 },
 "FOC-4": {
  "f": "Adverbes focalisants",
  "t": "Ne sont pas des particules d'emphase et gardent leur analyse ordinaire :"
 },
 "FOC-5": {
  "f": "Adverbes focalisants",
  "t": "*non solum… sed etiam* et *non modo… sed etiam* : *solum*, *modo* et *etiam* sont `advmod:emph`, *non* est `advmod:neg`, et *sed* est `cc` (CO-6). *solum* et *modo* dépendent de la tête du premier terme, qui les suit, et *non* dépend de *solum* ou de *modo*, le mot qu'il nie (NEG-1). *etiam* et *sed* dépendent de la tête du second terme (*non solum Romae sed etiam Athenis* : *solum* → *Romae*, *etiam* → *Athenis*)."
 },
 "FOC-6": {
  "f": "Adverbes focalisants",
  "t": "*praecipue*, *potissimum*, *maxime* « surtout », *utique*, *certe* « du moins » : quand ils portent sur un constituant (*haec potissimum causa*, *hoc certe tempore*), ils sont `ADV` `advmod:emph` de sa tête, comme *praesertim*. *potissimum* suit d'ordinaire sa portée, les autres la précèdent ; le sens décide si les deux sont possibles. Quand ils portent sur le verbe ou sur toute la phrase (*certe scio*, *maxime uolo*), ils sont `advmod` du prédicat (PAR-4). *hodieque* « encore aujourd'hui » est un seul mot, `ADV` `advmod:tmod`. Dans *non nisi* « seulement », *non* nie le prédicat, et le terme en *nisi* suit CIR-6."
 },
 "LEM-1": {
  "f": "Lemmes et traits morphologiques",
  "t": "Référence. Le lemme est la graphie d'une entrée du Vocabularium d'adnotationes-latinae (LX-1), qui réunit les vedettes du Lewis & Short, puis du Gaffiot et du Georges. Il est sans quantités, en minuscules sauf pour les noms propres, avec *v* et *j* consonantiques comme le Lewis & Short (*venio*, *jam*). La colonne MISC donne l'identifiant de l'entrée (`Lemme=`), l'article du Lewis & Short (`LS=`) ou à défaut du Gaffiot (`Gaffiot=`), et le lemme de la *Lemma Bank* LiLa (`LiLa=`). Un mot absent du Vocabularium suit LX-8."
 },
 "LEM-2": {
  "f": "Lemmes et traits morphologiques",
  "t": "Verbes :"
 },
 "LEM-3": {
  "f": "Lemmes et traits morphologiques",
  "t": "Noms :"
 },
 "LEM-4": {
  "f": "Lemmes et traits morphologiques",
  "t": "Adjectifs, pronoms et déterminants :"
 },
 "LEM-5": {
  "f": "Lemmes et traits morphologiques",
  "t": "Lemmes normalisés :"
 },
 "LEM-6": {
  "f": "Lemmes et traits morphologiques",
  "t": "Découpage et formes spéciales :"
 },
 "LEM-7": {
  "f": "Lemmes et traits morphologiques",
  "t": "Traits (FEATS). On n'emploie que les traits suivants, avec ces valeurs :"
 },
 "LEM-8": {
  "f": "Lemmes et traits morphologiques",
  "t": "Temps et aspect :"
 },
 "LEM-9": {
  "f": "Lemmes et traits morphologiques",
  "t": "Les déponents ont `Voice=Pass` à toutes les formes de forme passive, et `Voice=Act` à leurs participes présent et futur et à leur gérondif. Cela suit la forme, comme le code `p` de la norme adnotationes-latinae."
 },
 "CN-1": {
  "f": "Propositions compléments de nom et d'adjectif",
  "t": "Une proposition qui complète un nom est `acl` de ce nom, quel que soit son type. Cela vaut pour l'infinitive avec ou sans accusatif (*nuntium te quaestorem obtigisse*, *potestatem dare*, *tempus abeundi* relevant de GER-4), la proposition en *ut* ou *ne* (*spes ut*, *timor ne*), l'interrogative indirecte (*quaestio utrum*, *ratio pro quid*) et la proposition en *quod* (QQ-3). Sa structure interne ne change pas : l'accusatif d'une infinitive reste son `nsubj` (ACI-1)."
 },
 "CN-2": {
  "f": "Propositions compléments de nom et d'adjectif",
  "t": "Une proposition qui complète un adjectif dépend de lui :"
 },
 "CN-3": {
  "f": "Propositions compléments de nom et d'adjectif",
  "t": "Une relative sans antécédent qui complète un adjectif (*dignus qui imperet*, *indignos quos habeas*, *idoneus qui*) est `ccomp:relcl` de l'adjectif, selon REL-2. Le relatif garde sa fonction dans la relative (REL-3)."
 },
 "CN-4": {
  "f": "Propositions compléments de nom et d'adjectif",
  "t": "Si le nom ou l'adjectif est le prédicat de *sum* (exprimé ou non) et que la proposition en est le sujet, la proposition est `csubj` du prédicat, et non `acl` ou `ccomp`. C'est le cas de *tempus est abire*, *mos est*, *necesse est*, *opus est*, *facile est*, *utile est*, *aequum est*, *fas est*, et de *mihi uiuere Christus est* (IMP-1, COP-1). Si l'adjectif prédicat a son propre sujet nominal (*paratus sum pugnare*), on revient à CN-2."
 },
 "CN-5": {
  "f": "Propositions compléments de nom et d'adjectif",
  "t": "Une proposition qui complète un adverbe (*apte ad dicendum*, *satis ad uiuendum*) en dépend en `advcl`. Une comparative relève de COR-1."
 },
 "CN-6": {
  "f": "Propositions compléments de nom et d'adjectif",
  "t": "*certiorem facere* et *certior fieri* + proposition (*certiorem me fecit te uenisse*, *certior factus est quid ageretur*) : la proposition complète l'adjectif, `ccomp` de *certiorem* (CN-2). *certiorem* est `xcomp` du verbe (OC-1, OC-3). Avec un nom et un verbe support (*spem habeo fore ut*, *consilium cepit abire*, *potestatem fecit ut*), la proposition est `acl` du nom (CN-1), et non un argument du verbe."
 },
 "MOD-1": {
  "f": "Souhaits, injonctions et voix moyenne",
  "t": "*utinam* est `ADV` et dépend du prédicat de la proposition de souhait en `advmod`. Cette proposition est la racine. *o si* + subjonctif de souhait : *o* suit VOC-3, *si* est `SCONJ` `mark` du prédicat, et la proposition reste la racine, comme une proposition indépendante introduite par un subordonnant (CIR-7)."
 },
 "MOD-2": {
  "f": "Souhaits, injonctions et voix moyenne",
  "t": "*age*, *agite*, *agedum* devant un impératif ou un subjonctif d'exhortation sont `VERB` (lemme *ago*). Ils dépendent du prédicat de l'ordre en `discourse`, et non en `conj` ou `parataxis`. *sis* (« si tu veux ») et *sodes* employés comme formules de politesse sont `ADV` `discourse`. *amabo*, *quaeso*, *obsecro* et *precor* relèvent d'OR-4."
 },
 "MOD-3": {
  "f": "Souhaits, injonctions et voix moyenne",
  "t": "*fac*, *uide*, *caue*, *uelim*, *nolim*, *malim*, *uellem* + subjonctif sans subordonnant (*fac uenias*, *uelim scribas*, *uide sis*) : la proposition au subjonctif est `ccomp` du verbe de volonté (NEG-9 pour *caue*). Ce n'est pas une coordination. *noli* + infinitif relève de ACI-2."
 },
 "MOD-4": {
  "f": "Souhaits, injonctions et voix moyenne",
  "t": "L'infinitif de narration et l'infinitive d'exclamation (*me miserum esse !*) restent racines (ACI-5). L'accusatif d'exclamation sans verbe (*me miserum !*) suit SV-3."
 },
 "MOD-5": {
  "f": "Souhaits, injonctions et voix moyenne",
  "t": "Voix moyenne et intransitivation (*lauor*, *uertor*, *moueor*, *feror* « se précipiter », *exerceor*, *delector*) : le verbe garde `Voice=Pass`, et son sujet est `nsubj:pass`, puisque la forme est passive (LEM-9). Les déponents, eux, ont un sujet `nsubj` (norme adnotationes-latinae). Avec un verbe actif et *se* (*se mouet*), *se* est `obj` (IMP-7)."
 },
 "MOD-6": {
  "f": "Souhaits, injonctions et voix moyenne",
  "t": "Le subjonctif de souhait, d'exhortation, de délibération ou de possibilité dans une indépendante (*eamus*, *quid faciam ?*, *dicat aliquis*) n'a pas de structure propre. Le mode est porté par le trait `Mood=Sub`, et la proposition est la racine."
 },
 "MOD-7": {
  "f": "Souhaits, injonctions et voix moyenne",
  "t": "Une proposition en *ut* employée comme question indignée (*tu ut umquam te corrigas ?*, *egone ut te interpellem ?*) est la racine de sa phrase. *ut* est `SCONJ` `mark` de son prédicat, comme *quamquam* en tête de phrase (CIR-7), et *-ne* suit INT-2."
 },
 "MOD-8": {
  "f": "Souhaits, injonctions et voix moyenne",
  "t": "Proposition indépendante ouverte par un subordonnant : souhait en *ut* (*ut te di perdant*), comparaison en *quasi* (*quasi tu nescias !*), condition en *si* seule, question directe en *si* (*si licet sabbato curare ?*, latin tardif). Le subordonnant est `SCONJ` `mark` et la proposition est la racine, comme en MOD-1 et MOD-7. *qui* de souhait (*qui illum di perdant*) est l'adverbe *qui*, `ADV` `advmod`, comme *utinam*."
 },
 "MOD-9": {
  "f": "Souhaits, injonctions et voix moyenne",
  "t": "Serments et formules au subjonctif. Une formule insérée sans lien (*ita me di ament*, *ita uiuam*, *pace tua dixerim*) est `parataxis` du prédicat de la phrase, comme une parenthèse (EX-5) ; *ita* est `advmod` du verbe de la formule. Si l'affirmation jurée dépend de la formule par un subordonnant (*peream ni piscem putaui esse*, *moriar si…*, *ita me di ament ut ego laetor*), la formule est la principale, et la proposition en *ni*, *nisi*, *si* est `advcl`, celle en *ut* `advcl:cmp` (COR-3)."
 },
 "MOD-10": {
  "f": "Souhaits, injonctions et voix moyenne",
  "t": "Sujet d'un impératif. Un nominatif qui dit qui doit agir est `nsubj`, même quand le verbe est à la deuxième personne (*aperite aliquis*, *tu abi*). Il n'est `vocative` que s'il sert à appeler (VOC-1). L'impératif futur de troisième personne (*seruus esto*) a un sujet ordinaire."
 },
 "ORD-1": {
  "f": "Ordre des mots, hyperbate et tmèse",
  "t": "La place d'un mot ne change jamais sa relation. Un même constituant reçoit la même analyse quel que soit l'ordre (*Caesar uicit* / *uicit Caesar*). Seules les règles qui le disent expressément tiennent compte de la place. Elle sert à trouver le mot dont on dépend : portée des focalisants (FOC-3), prédicat d'un connecteur (PAR-3) ou d'une interjection (VOC-3), ponctuation (EX-6). Elle sert aussi à choisir la tête entre des mots de même fonction : premier conjoint (CO-1, ELL-2), premier nom (NOM-3, NP-1), à rang égal, reste le plus à gauche (ELL-1), tête la plus proche (GEN-4). Dans aucun de ces cas la place ne change la relation. Seule exception : un groupe hors de la proposition est un thème s'il la précède (`dislocated`, EX-1), une queue s'il la suit (`appos`, EX-4). Pinkster les définit par leur place (II, § 22.14 et 22.16)."
 },
 "ORD-2": {
  "f": "Ordre des mots, hyperbate et tmèse",
  "t": "Hyperbate : un mot séparé de sa tête par d'autres mots dépend de sa tête grammaticale, quelle que soit la distance (*magnum* `amod` de *dolorem* dans *magnum nobis attulit dolorem*). Les arbres non projectifs sont permis. On ne rattache jamais un mot à un voisin pour éviter un croisement de branches, et on n'emploie pour cela ni `dep`, ni `orphan`, ni `reparandum`."
 },
 "ORD-3": {
  "f": "Ordre des mots, hyperbate et tmèse",
  "t": "Conjoint disjoint (*Gallos uicit et Belgas*) : le second conjoint dépend du premier en `conj`, et la conjonction du second conjoint en `cc` (CO-1, CO-2), même si le verbe les sépare."
 },
 "ORD-4": {
  "f": "Ordre des mots, hyperbate et tmèse",
  "t": "Tmèse d'un verbe composé (*collo dare bracchia circum*, *inter enim iecta est*, *de me hortatur*) : on segmente selon le texte. Le préverbe isolé est `ADV`, lemmatisé sous sa forme (*circum*, *inter*, *de*), et dépend du verbe en `advmod`. Le verbe garde le lemme de sa forme écrite (*do*, *iacio*, *hortor*). Le préfixe intensif *per* séparé de son adjectif ou adverbe (*per mihi gratum*) est aussi `ADV` `advmod` de ce mot. Le préfixe négatif *in-* séparé par *-que* (*inque salutatam*) est de même `ADV` `advmod` du participe. Les coupures poétiques qui ne séparent pas un préverbe (*cere comminuit brum*, *conque tubernalem*) suivent la segmentation du texte (SEG-6)."
 },
 "ORD-5": {
  "f": "Ordre des mots, hyperbate et tmèse",
  "t": "*-cumque*, *-libet* et *-uis* séparés de leur pronom ou adverbe (*quae me cumque*, *qua te libet*) sont `PART`, lemmatisés *cumque*, *libet*, *uis*, et dépendent du pronom ou de l'adverbe en `fixed`. C'est la seule exception à l'exigence de contiguïté de FIX-1."
 },
 "ORD-6": {
  "f": "Ordre des mots, hyperbate et tmèse",
  "t": "Les enclitiques de deuxième position (*-que*, *-ue*, *-ne*, *enim*, *autem*, *uero*, *quidem*) dépendent selon leur fonction, et non de leur hôte : CO-2, INT-2, PAR-3, FOC-4."
 },
 "ORD-7": {
  "f": "Ordre des mots, hyperbate et tmèse",
  "t": "Constituant écrit hors de sa proposition, ou à la limite de deux propositions."
 },
 "LJ-1": {
  "f": "Lemmatisation · Adjectifs et participes",
  "t": "Forme de citation. Le lemme d'un adjectif est le masculin nominatif singulier du positif : *bona*, *bonis* ⇒ *bonus* ; *acris*, *acre* ⇒ *acer* ; *felicia* ⇒ *felix* ; *veteris* ⇒ *vetus*. Un adjectif sans masculin singulier attesté garde la forme que publie le Vocabularium (*singuli*, *bini*, *complures* ⇒ eux-mêmes ; mais *ceteri* ⇒ *ceterus*, *plerique* ⇒ *plerusque*, *pauci* ⇒ *paucus*, car le Vocabularium…"
 },
 "LJ-2": {
  "f": "Lemmatisation · Adjectifs et participes",
  "t": "Adjectifs pluriels. Les distributifs et les adjectifs à sens pluriel ont le lemme publié par le Vocabularium, au pluriel s'il est publié au pluriel : *singulos* ⇒ *singuli*, *binos* ⇒ *bini*, *paucis* ⇒ *paucus*, même substantivé (*pauci* « le petit nombre », SUB-3). Comme pour tout mot, la catégorie relève des fiches (LX-7) : *paucus* est un quantifiant, `DET` (DET-1), comme *multus*. La table du lexique tranche…"
 },
 "LJ-3": {
  "f": "Lemmatisation · Adjectifs et participes",
  "t": "Degrés. Le comparatif et le superlatif ont le lemme du positif (LEM-4), régulier ou supplétif. Un comparatif qui n'a pas de positif adjectif est lui-même le lemme, et son superlatif le suit. Liste fermée :"
 },
 "LJ-4": {
  "f": "Lemmatisation · Adjectifs et participes",
  "t": "Adjectifs dérivés. Un adjectif dérivé a son propre lemme, même proche du nom ou du verbe (*humanus* ≠ *homo*, *amabilis* ≠ *amo*, *aureus* ≠ *aurum*). Un adjectif féminin ou neutre substantivé n'est pas un lemme féminin : *humana* ⇒ *humanus* (CIRCSE donne *humana*)."
 },
 "LJ-5": {
  "f": "Lemmatisation · Adjectifs et participes",
  "t": "Participes lexicalisés. Un participe est `ADJ` sous son propre lemme **si et seulement si** les deux conditions sont remplies (PTC-5, décision 10) :"
 },
 "LJ-6": {
  "f": "Lemmatisation · Adjectifs et participes",
  "t": "Adjectifs substantivés. Voir LS-6 : `NOUN` sous un lemme de nom seulement avec une entrée de nom au Vocabularium, ou pour un mot de la liste de LS-6 (*senex*). *maiores* « ancêtres » ⇒ *majores* (`NOUN`, entrée propre) ; *maiores* « plus grands » ⇒ *magnus*."
 },
 "LJ-7": {
  "f": "Lemmatisation · Adjectifs et participes",
  "t": "Adjectifs de nom propre. Ils prennent une majuscule et leur propre lemme (*Romanus*, *Graecus*, *Tullianus*), qu'ils soient employés comme adjectifs ou comme noms (LR-3)."
 },
 "LJ-8": {
  "f": "Lemmatisation · Adjectifs et participes",
  "t": "Adjectifs pronominaux. *alius*, *alter*, *ullus*, *nullus*, *solus*, *totus*, *unus*, *uter*, *neuter*, *uterque* ont leur lemme au masculin singulier. Leur catégorie relève de DET-1, sauf *unus*, `NUM` (DET-4)."
 },
 "LA-1": {
  "f": "Lemmatisation · Adverbes",
  "t": "Forme de citation. Un adverbe est invariable : son lemme est sa forme au positif, dans la graphie du Vocabularium (*cotidie* ⇒ *cottidie*, *quotidie* ⇒ *cottidie*, *setius* ⇒ *secus*)."
 },
 "LA-2": {
  "f": "Lemmatisation · Adverbes",
  "t": "Adverbes dérivés. Un adverbe dérivé d'un adjectif, d'un nom ou d'un pronom a son propre lemme (décision 47, UD ; Pinkster 1972, ch. 5, qui conclut à la dérivation) : *bene*, *male*, *fortiter*, *facile*, *certe*, *vere*, *longe*, *recte*, *sane*, *valde*, *similiter*, *praecipue*, *subito*, *forte*, *statim*, *partim*, *ibi*, *hinc*, *huc*, *inde*, *unde*, *ubi*, *quo*, *qua*, *quomodo*. On ne le rattache jamais…"
 },
 "LA-3": {
  "f": "Lemmatisation · Adverbes",
  "t": "Cas figés pris comme adverbes. Un neutre, un ablatif ou un accusatif figé employé comme adverbe (`ADV`) a pour lemme l'entrée d'adverbe du Vocabularium, s'il en a une. Liste fermée des cas fréquents :"
 },
 "LA-4": {
  "f": "Lemmatisation · Adverbes",
  "t": "Degrés des adverbes. Le comparatif et le superlatif d'un adverbe ont le lemme de l'adverbe au positif (LEM-4). Pinkster (1972, p. 70) rattache plutôt *prudentissime* au superlatif *prudentissimus*. La norme suit UD, qui fait du degré une flexion (`Degree`), comme pour l'adjectif (voir LD-2). Liste fermée :"
 },
 "LA-5": {
  "f": "Lemmatisation · Adverbes",
  "t": "Adverbe ou préposition. *ante*, *post*, *circa*, *circum*, *contra*, *extra*, *infra*, *intra*, *juxta*, *prope*, *propter*, *supra*, *ultra*, *citra*, *coram*, *clam*, *palam* et tous les mots de la liste de PRE-4 ont un seul lemme, quel que soit l'emploi."
 },
 "LA-6": {
  "f": "Lemmatisation · Adverbes",
  "t": "Adverbes interrogatifs et relatifs. *cur*, *quare* (un mot, lemme *quare*), *quamobrem*, *quemadmodum*, *quomodo*, *ubi*, *unde*, *quo*, *qua*, *quando*, *quotiens*, *quam* : chacun son lemme. *quare* n'est jamais lemmatisé *qua* (PROIEL : *qua* ⇒ *quare*, erreur)."
 },
 "LA-7": {
  "f": "Lemmatisation · Adverbes",
  "t": "Adverbes de négation et d'affirmation. *non*, *haud*, *ne* (adverbe, NEG-3 ; tous trois `PART` par NEG-1), *nequaquam*, *neutiquam*, *minime* (⇒ *parum*, LA-4), *immo*, *etiam*, *sane*, *nae* « certes » (⇒ *ne*, LI-3) et *quidem* (tous deux `PART`, PAR-2)."
 },
 "LE-1": {
  "f": "Lemmatisation · Hors lexique : mots étrangers, abréviations, latin tardif",
  "t": "Écriture grecque. Un mot en alphabet grec a sa forme pour lemme, `X`, `Foreign=Yes` (LEM-6, décision 12). On ne translittère pas et on ne cherche pas le lemme grec. Un mot grec translittéré en latin (*theos*, *abba*) qui n'est pas dans le Vocabularium : forme du texte, `X`, `Foreign=Yes`. S'il est dans le Vocabularium (*sophia*, *philosophia*), c'est un mot latin."
 },
 "LE-2": {
  "f": "Lemmatisation · Hors lexique : mots étrangers, abréviations, latin tardif",
  "t": "Autres langues. Mot hébreu, germanique, roman cité tel quel (*Sabaoth* ; mais *alleluia* ⇒ *alleluja*, qui est dans le Vocabularium) : même règle que LE-1. *ly* scolastique (article roman) : `DET`, lemme *ly*, `Foreign=Yes`."
 },
 "LE-3": {
  "f": "Lemmatisation · Hors lexique : mots étrangers, abréviations, latin tardif",
  "t": "Abréviations. Une abréviation reçoit le lemme du mot complet, avec `Abbr=Yes`, la forme abrégée en FORM, point compris (NP-5, décisions 54-55). Liste fermée des prénoms : *A.* *Aulus*, *C.* *Gaius*, *Cn.* *Gnaeus*, *D.* *Decimus*, *L.* *Lucius*, *M.* *Marcus*, *M'.* *Manius*, *N.* *Numerius*, *P.* *Publius*, *Q.* *Quintus*, *Ser.* *Servius*, *Sex.* *Sextus*, *Sp.* *Spurius*, *T.* *Titus*, *Ti.* *Tiberius*. Autres…"
 },
 "LE-4": {
  "f": "Lemmatisation · Hors lexique : mots étrangers, abréviations, latin tardif",
  "t": "Abréviations des manuscrits. Les éditions diplomatiques (LLCT) : *dni* ⇒ *dominus*, *scs* ⇒ *sanctus*, *eps* ⇒ *episcopus*, *xps*, *xpc* ⇒ *Christus*, *ihs* ⇒ *Iesus*, `Abbr=Yes`."
 },
 "LE-5": {
  "f": "Lemmatisation · Hors lexique : mots étrangers, abréviations, latin tardif",
  "t": "Latin tardif et médiéval : formes nouvelles de mots classiques. Une forme fléchie nouvelle d'un mot classique garde le lemme classique : *quicquid*, *nichil*, *michi* ⇒ LG ; *suprascriptus* « susdit » ⇒ *suprascribo*, `VERB` (LD-4, test 4 : le Vocabularium n'a que le verbe) ; *ipsus* ⇒ *ipse* ; métaplasmes de genre (*fructa*, *mare* m.) ⇒ lemme classique ; confusions de cas ⇒ lemme du mot (*de terra*, *de terram*…"
 },
 "LE-6": {
  "f": "Lemmatisation · Hors lexique : mots étrangers, abréviations, latin tardif",
  "t": "Mots nouveaux. Un mot médiéval ou scolastique absent du Vocabularium (*petia*, *scabinus*, *curtis*, *intelligibilis*, *causo*, *sensitivus*, *quidditas*, *haecceitas*) : forme de citation reconstruite selon LX-8, graphie normalisée par LG-2 (v/j), sans `Lemme=`. S'il est attesté par le Du Cange (*petia*, *curtis*, *intelligibilis*, *causo*, *quidditas*), il porte `DuCange=` et pas de `Doute=` (LE-7, qui suit…"
 },
 "LE-7": {
  "f": "Lemmatisation · Hors lexique : mots étrangers, abréviations, latin tardif",
  "t": "Du Cange. Pour un mot que le Vocabularium n'a pas, on cherche sa forme de citation dans le *Glossarium mediae et infimae latinitatis* de Du Cange (base `DuCange_-_Glossarium_mediae_et_infimae_latinitatis_2.fdb`, 86 613 vedettes d'un seul mot). La recherche se fait sur la clé (u/i, sans casse ni ponctuation). Les verbes sont cherchés à l'infinitif, puisque le Du Cange les donne ainsi : *-o* ⇒ *-are*, *-ere*,…"
 },
 "LE-8": {
  "f": "Lemmatisation · Hors lexique : mots étrangers, abréviations, latin tardif",
  "t": "Mot illisible ou lacune. Un mot coupé par une lacune ou illisible (*[...]us*) : lemme `_`, `X`, `Doute=lacune`."
 },
 "LG-1": {
  "f": "Lemmatisation · Graphie",
  "t": "Ordre. Pour une graphie du texte qui n'est ni un lemme ni une vedette :"
 },
 "LG-2": {
  "f": "Lemmatisation · Graphie",
  "t": "u/v, i/j. *u* et *v*, *i* et *j* sont équivalents. Le lemme prend le *v* et le *j* du Vocabularium (*uenio* ⇒ *venio*, *iam* ⇒ *jam*, *iuuenis* ⇒ *juvenis*, *uoluo* ⇒ *volvo*). Deux lemmes que seuls u/v ou i/j distinguent n'existent pas dans le Vocabularium (décision 97)."
 },
 "LG-3": {
  "f": "Lemmatisation · Graphie",
  "t": "Préfixes. Assimilé et non assimilé sont équivalents : *ad-* / *ac-*, *af-*, *ag-*, *al-*, *an-*, *ap-*, *ar-*, *as-*, *at-* ; *con-* / *col-*, *com-*, *cor-*, *co-* ; *in-* / *il-*, *im-*, *ir-* ; *ob-* / *oc-*, *of-*, *op-* ; *sub-* / *suc-*, *suf-*, *sug-*, *sup-*, *sur-* ; *ex-* / *ef-*, *e-* ; *dis-* / *dif-*, *di-* ; *ab-* / *au-*, *as-*. Le lemme est la vedette de référence du Lewis & Short (décision 5) :…"
 },
 "LG-4": {
  "f": "Lemmatisation · Graphie",
  "t": "*exs-* / *ex-*. *exsisto* / *existo*, *exspecto* / *expecto*, *exsul* / *exul*, *exsilium* / *exilium*, *exsequor* / *exequor*, *exstinguo* / *extinguo* : vedette du Vocabularium (*exsisto*, *exspecto*…)."
 },
 "LG-5": {
  "f": "Lemmatisation · Graphie",
  "t": "Voyelles."
 },
 "LG-6": {
  "f": "Lemmatisation · Graphie",
  "t": "Consonnes."
 },
 "LG-7": {
  "f": "Lemmatisation · Graphie",
  "t": "Graphies médiévales systématiques. Les équivalences de `graphie-medievale.txt` d'adnotationes-latinae s'appliquent : *-cio* / *-tio*, *e* / *ae*, *ch* / *h* (*michi*), *mpn* / *mn*, *y* / *i*, *-ff-* / *-f-*. Elles ne servent qu'à reconnaître le lemme, jamais à l'écrire."
 },
 "LG-8": {
  "f": "Lemmatisation · Graphie",
  "t": "Casse et diacritiques. Majuscules, quantités, trémas et accents de l'édition sont ignorés pour la recherche. La casse du lemme suit LX-3."
 },
 "LG-9": {
  "f": "Lemmatisation · Graphie",
  "t": "Fautes du texte. Une faute évidente de l'édition (*mitarentur*) prend le lemme du mot juste, `Typo=Yes` sur la forme, et la forme juste en MISC (`CorrectForm=`), selon UD. Des mots collés par erreur ne sont pas une faute de forme : ils sont séparés en tokens (SEG-8)."
 },
 "LG-10": {
  "f": "Lemmatisation · Graphie",
  "t": "Graphies qui sont des mots distincts. Deux graphies proches que le Vocabularium traite comme deux lemmes restent deux lemmes, même si une équivalence LG-2 à LG-6 les rapprocherait : *condicio* « condition » ≠ *conditio* « fondation », *ora* ≠ *hora*, *ostium* ≠ *hostium* (de *hostis*), *os, oris* ≠ *os, ossis*, *aes* ≠ *es*. L'équivalence ne s'applique que si le résultat est un lemme et que la forme du texte…"
 },
 "LH-1": {
  "f": "Lemmatisation · Homonymes",
  "t": "Même lemme, identifiant distinct. Le LEMMA est la graphie commune, sans numéro (UD). Le numéro et l'identifiant vont en MISC (`Lemme=`, `LS=`)."
 },
 "LH-2": {
  "f": "Lemmatisation · Homonymes",
  "t": "Catégorie. On garde d'abord l'homonyme dont la nature convient à la catégorie du mot (LX-5) : *labor* verbe ⇒ *labor* 1, nom ⇒ *labor* 2 ; *cum* préposition / conjonction ; *volo* verbe / *volo* nom (« volontaire »)."
 },
 "LH-3": {
  "f": "Lemmatisation · Homonymes",
  "t": "Flexion. Entre deux homonymes de même catégorie, la forme du texte doit appartenir au paradigme :"
 },
 "LH-4": {
  "f": "Lemmatisation · Homonymes",
  "t": "Sens. Si la flexion ne départage pas, le sens du passage décide :"
 },
 "LH-5": {
  "f": "Lemmatisation · Homonymes",
  "t": "Gloses. Le sens se lit dans la colonne `glose_fr` du Vocabularium, qui donne le sens de base de chaque homonyme. Le sens du passage doit correspondre à cette glose ou à un sens dérivé de l'article du dictionnaire auquel l'entrée renvoie (`LS=`)."
 },
 "LH-6": {
  "f": "Lemmatisation · Homonymes",
  "t": "Indécidable. Si le sens reste indécidable après LH-2 à LH-5 (fragment, texte corrompu), on choisit l'homonyme de plus bas numéro (l'ordre du Lewis & Short, puis du Gaffiot et du Georges, tel que le Vocabularium le numérote), et on ajoute `Doute=homonyme`. Le choix reste donc unique ; `Doute=` signale seulement qu'il ne repose pas sur le texte. Quand le contexte permet deux lectures réelles, on n'applique pas LH-6…"
 },
 "LI-1": {
  "f": "Lemmatisation · Prépositions, conjonctions, particules, interjections",
  "t": "Forme de citation. Un mot invariable a sa forme pour lemme, dans la graphie du Vocabularium."
 },
 "LI-2": {
  "f": "Lemmatisation · Prépositions, conjonctions, particules, interjections",
  "t": "Doublets. Liste fermée (décision 8) : les deux formes ont un seul lemme."
 },
 "LI-3": {
  "f": "Lemmatisation · Prépositions, conjonctions, particules, interjections",
  "t": "Homonymes invariables."
 },
 "LI-4": {
  "f": "Lemmatisation · Prépositions, conjonctions, particules, interjections",
  "t": "Coordonnants et connecteurs composés. *itaque* (un mot, décision 38), *namque*, *atque*, *neque*, *etenim*, *quoque*, *quidem*, *equidem*, *igitur*, *ergo*, *enim*, *autem*, *tamen*, *verum*, *vero*, *sed*, *at*, *ast*, *aut*, *vel*. *itaque* n'est jamais lemmatisé *ita* (Perseus). Les enclitiques *-que*, *-ve*, *-ne* relèvent de SEG-1."
 },
 "LI-5": {
  "f": "Lemmatisation · Prépositions, conjonctions, particules, interjections",
  "t": "Prépositions. Lemme = forme, graphie de référence (*apud*, *adversus* / *adversum* ⇒ *adversus*, *erga*, *penes*, *tenus*, *usque*). *de*, *in*, *sub*, *super*, *pro*, *prae* : chacun son lemme. Une préposition postposée (*mecum*) suit SEG-2."
 },
 "LI-6": {
  "f": "Lemmatisation · Prépositions, conjonctions, particules, interjections",
  "t": "Interjections. Lemme = forme normalisée par le Vocabularium (*o*, *heu*, *eheu*, *ah*, *a* interjection ⇒ *ah*, *vae*, *ecce*, *en*, *eia*, *euoe*, *pol*, *edepol*, *ecastor*, *mehercule* ⇒ *mehercle*, *alleluia* ⇒ *alleluja*, *hem*, *em*, *ehem*, *hercle*). *o* est `INTJ` dans tous ses emplois, devant un vocatif comme seul (VOC-3, écart validé avec la décision 18, qui en faisait un `PART`)."
 },
 "LN-1": {
  "f": "Lemmatisation · Nombres",
  "t": "Cardinaux. Un cardinal écrit en lettres a pour lemme sa forme de citation : *unus*, *duo*, *tres*, *quattuor*… *decem*, *viginti*, *centum*, *ducenti*, *mille*. *milia*, *millia* (pluriel, `NUM` : NUM-2) ⇒ *mille* (liste fermée : le Vocabularium n'a que *mille*). *duo*, *duae*, *duorum*, *duum* ⇒ *duo* ; *tres*, *tria* ⇒ *tres* ; *ambo* ⇒ *ambo* 1 (LP-7)."
 },
 "LN-2": {
  "f": "Lemmatisation · Nombres",
  "t": "Ordinaux. *primus*, *secundus*, *tertius*… chacun son lemme au masculin singulier (NUM-4). *primus* n'est pas rattaché à *prior* (LJ-3)."
 },
 "LN-3": {
  "f": "Lemmatisation · Nombres",
  "t": "Distributifs. *singuli*, *bini*, *terni*, *quaterni*… : lemme publié par le Vocabularium, au pluriel (LJ-2)."
 },
 "LN-4": {
  "f": "Lemmatisation · Nombres",
  "t": "Adverbes multiplicatifs. *semel*, *bis*, *ter*, *quater*, puis toujours la finale *-iens* : *quinquiens*, *sexiens*, *deciens*, *viciens*, *centiens*, *milliens* (`ADV`, `NumType=Mult`). Les adverbes tirés de *tot*, *quot* et *aliquot* font de même : *totiens*, *quotiens*, *aliquotiens*. *-ies* et *-iens* sont deux graphies d'un même mot (LG-6) : *decies* ⇒ *deciens*, *millies*, *milies* ⇒ *milliens*, *quoties* ⇒…"
 },
 "LN-5": {
  "f": "Lemmatisation · Nombres",
  "t": "Chiffres. Un nombre écrit en chiffres romains (*XII*, *III*, *iii*) ou arabes (*12*) a sa forme pour lemme, telle qu'écrite, avec `NumForm=Roman` pour les chiffres romains et la valeur en MISC (`NumValue=12`) (décision 53). On ne le remplace jamais par le nombre en lettres (PROIEL : *III* ⇒ *tres*). Un chiffre romain suivi d'une abréviation ordinale reste un seul mot."
 },
 "LN-6": {
  "f": "Lemmatisation · Nombres",
  "t": "Composés. Un nombre composé écrit en plusieurs mots (*viginti quinque*) : chaque mot a son lemme ; écrit en un mot (*duodeviginti*, *undeviginti*), lemme = la vedette du Vocabularium."
 },
 "LN-7": {
  "f": "Lemmatisation · Nombres",
  "t": "Fractions et nombres nominaux. *dimidium*, *tertia* « le tiers » (sans *pars* ; *tertia pars* : `ADJ`, NUM-4), *as*, *semis*, *bes*, *triens*, *quadrans* : noms, lemme du Vocabularium."
 },
 "LX-1": {
  "f": "Lemmatisation · Principes et procédure",
  "t": "Référence. Le lexique de référence est le **Vocabularium** d'adnotationes-latinae (`lemmes.tsv`, `vedettes.tsv`), dans la version citée en tête des tables générées. Le lemme d'un mot est la colonne `lemme` d'une entrée du Vocabularium, et `Lemme=` est son identifiant. Une entrée de type `fausse leçon`, `lettre` ou `douteux` n'est jamais choisie."
 },
 "LX-2": {
  "f": "Lemmatisation · Principes et procédure",
  "t": "Priorité. On applique la première règle qui s'applique, dans cet ordre :"
 },
 "LX-3": {
  "f": "Lemmatisation · Principes et procédure",
  "t": "Graphie du lemme. Le lemme publié a la graphie du Vocabularium :"
 },
 "LX-4": {
  "f": "Lemmatisation · Principes et procédure",
  "t": "Recherche. On cherche la forme de citation du mot (nominatif singulier, première personne de l'indicatif présent, masculin singulier, selon LV, LS, LJ) dans le Vocabularium. On la compare sur sa clé : sans quantités, en minuscules, *v* → *u*, *j* → *i*, sans ponctuation. Les candidats sont :"
 },
 "LX-5": {
  "f": "Lemmatisation · Principes et procédure",
  "t": "Choix entre candidats. On garde, dans cet ordre :"
 },
 "LX-6": {
  "f": "Lemmatisation · Principes et procédure",
  "t": "Un mot, une entrée. Toutes les formes d'un paradigme reçoivent le même lemme et le même `Lemme=`, y compris les formes supplétives, archaïques, syncopées ou fautives : *tuli*, *latus* → *fero* ; *siet* → *sum* ; *amasti* → *amo* ; *duim* → *do*. Deux mots qui ne diffèrent que par la graphie ont un seul lemme (*tento* / *tempto*). Deux mots qui diffèrent par le sens ou par la flexion en ont deux, même si les…"
 },
 "LX-7": {
  "f": "Lemmatisation · Principes et procédure",
  "t": "Lemme et catégorie. Le lemme est déterminé par le Vocabularium, l'UPOS par les fiches. Quand la nature notée par le Vocabularium contredit la catégorie que les fiches imposent (*nemo*, noté nom, est `PRON` ou `DET` par DET-3 ; *mane*, noté nom, est `ADV` (LS-10) ; *aio*, noté participe-adjectif, est `VERB`), on garde le lemme et l'identifiant du Vocabularium et l'UPOS des fiches. L'écart est un défaut du…"
 },
 "LX-8": {
  "f": "Lemmatisation · Principes et procédure",
  "t": "Mots hors lexique. Un mot qu'aucune règle ne rattache à une entrée reçoit :"
 },
 "LX-9": {
  "f": "Lemmatisation · Principes et procédure",
  "t": "Unicité. Une même forme, dans un même emploi, reçoit toujours le même lemme dans tout le corpus. Deux annotateurs qui appliquent LX-1 à LX-8 au même mot, avec la même catégorie et le même sens, obtiennent le même LEMMA et le même `Lemme=`. Si ce n'est pas le cas, c'est un défaut de la norme, qu'il faut corriger par une règle, et non par un choix local."
 },
 "LP-1": {
  "f": "Lemmatisation · Pronoms et déterminants",
  "t": "Forme de citation. Un pronom ou un déterminant fléchi a pour lemme le masculin nominatif singulier, sauf dans les listes qui suivent."
 },
 "LP-2": {
  "f": "Lemmatisation · Pronoms et déterminants",
  "t": "Pronoms personnels et réfléchi."
 },
 "LP-3": {
  "f": "Lemmatisation · Pronoms et déterminants",
  "t": "Possessifs. Tous sont `DET` (DET-1). *meus* (aussi *mi* vocatif), *tuus*, *suus*, *noster*, *vester* (*voster*), *cuius, a, um* adjectif possessif archaïque ⇒ *cujus* 1 s'il est interrogatif (*cuium pecus ?* « à qui ce troupeau ? »), *cujus* 2 s'il est relatif ; *cuius* génitif de *qui* ou *quis* ⇒ *qui* ou *quis* (LP-5). *nostri* génitif du pronom (« de nous ») ⇒ *nos* ; *nostri* nominatif pluriel de l'adjectif…"
 },
 "LP-4": {
  "f": "Lemmatisation · Pronoms et déterminants",
  "t": "Démonstratifs, anaphoriques, identité. *hic* (*hice*, *haec*, *hoc*, *huiusce*), *iste*, *ille* (*olle*), *is*, *idem*, *ipse* (*ipsus*, *ipsissimus*), *talis*, *tantus*, *tot* (indéclinable : lemme *tot*), *totidem*. Les formes à particule *-ce*, *-c*, *-met* gardent le lemme du démonstratif : *huiusce* ⇒ *hic*, *istic*, *istaec*, *istuc* ⇒ *iste*, *illic*, *illaec*, *illuc* pronoms ⇒ *ille* (Pinkster appelle…"
 },
 "LP-5": {
  "f": "Lemmatisation · Pronoms et déterminants",
  "t": "Interrogatif, indéfinis en *qu-*, relatif : un mot, un lemme. Le lemme est celui du mot, et non de l'emploi ni de la forme (DET-3). La catégorie, elle, suit l'emploi : `PRON` seul, `DET` accordé à un nom."
 },
 "LP-6": {
  "f": "Lemmatisation · Pronoms et déterminants",
  "t": "Formes archaïques et tardives. *quoi*, *quoius* (= *cui*, *cuius*) et *queis*, *quis* (dat./abl. pl.) ⇒ *qui* s'ils sont relatifs, *quis* s'ils sont interrogatifs ou indéfinis (LP-5) ; *quoiquoi* ⇒ *quisquis* ; *quicquid*, *quidquid* ⇒ *quisquis* ; *quicquam*, *quidquam* ⇒ *quisquam* ; *hisce*, *hice* ⇒ *hic* ; *eapse* ⇒ *ipse* (*ea* + *pse*) ; *ollus* ⇒ *ille*."
 },
 "LP-7": {
  "f": "Lemmatisation · Pronoms et déterminants",
  "t": "Quantifieurs. *omnis*, *cunctus*, *totus*, *universus*, *multus*, *paucus*, *nullus*, *ceterus* (*ceteri* ⇒ *ceterus*), *reliquus*, *alius*, *alter*, *uterque*, *ambo* ⇒ lemme du Vocabularium au masculin singulier, ou au pluriel s'il est publié au pluriel (*ambo* 1 est un lemme). Il en va de même des autres quantitatifs de DET-1 : *aliquantus*, *tantulus*, *quantulus*, *quantuluscumque*, *tantusdem*,…"
 },
 "LP-8": {
  "f": "Lemmatisation · Pronoms et déterminants",
  "t": "Négatifs. *nemo*, *neminis*, *nemini*, *neminem* ⇒ *nemo* ; *nullius*, *nullo*, qui servent de génitif et d'ablatif à *nemo*, ⇒ *nullus*. *nihil* et *nil* (indéclinables) ⇒ *nihil* ; *nihilum*, *nihili*, *nihilo* (*nihilo minus*, *nihili facere*) ⇒ *nihilum*, entrée distincte. *nullus*, *neuter* : leur propre lemme."
 },
 "LR-1": {
  "f": "Lemmatisation · Noms propres",
  "t": "Graphie. Un nom propre (`PROPN`) a pour lemme la vedette du Vocabularium, avec une majuscule initiale (décision 44) : *Caesar*, *Roma*, *Juppiter*, *Cicero*. Les treebanks en minuscules (CIRCSE, ITTB, UDante) sont ramenés à la majuscule."
 },
 "LR-2": {
  "f": "Lemmatisation · Noms propres",
  "t": "Forme de citation. Le nominatif singulier de sa propre déclinaison, grecque comprise (*Dido*, *Giton*, *Aeneas*, *Anchises*, *Habinnas*). Toutes les formes du nom ont le même lemme (*Didonis*, *Didus* ⇒ *Dido* ; *Iovis*, *Iovem* ⇒ *Juppiter*). Un nom de femme est son propre lemme (*Iulia*, non *Iulius* ; *Fortunata*, non *Fortunatus*)."
 },
 "LR-3": {
  "f": "Lemmatisation · Noms propres",
  "t": "Peuples, habitants, adjectifs de nom propre. Le nom de peuple a le lemme au singulier (LS-4). L'adjectif (*Romanus*, *Gallicus*) a son propre lemme avec majuscule ; employé comme nom (*Romani*), il prend le lemme du nom quand le Vocabularium a une entrée de nom propre de même graphie (*Romanus* 2, `PROPN`), sinon celui de l'adjectif (`ADJ`)."
 },
 "LR-4": {
  "f": "Lemmatisation · Noms propres",
  "t": "Noms composés de plusieurs mots. *Marcus Tullius Cicero* : chaque mot a son lemme (*Marcus*, *Tullius*, *Cicero*) ; le prénom abrégé (*M.*) prend le lemme développé (LE-3). Le gentilice a le lemme de la gens (*Cornelius*), non d'un individu (décision 94)."
 },
 "LR-5": {
  "f": "Lemmatisation · Noms propres",
  "t": "Noms bibliques et hébreux. Lemme = vedette du Vocabularium, J- initial ; exception : *Jesus* ⇒ *Iesus*, décision 97). *Hierusalem* et *Hierosolyma* sont deux entrées, donc deux lemmes. Un nom indéclinable (*Israel*, *Jacob*, *David*) garde sa forme ; *Iacobus* décliné ⇒ *Jacobus*, lemme distinct de *Jacob* (deux entrées)."
 },
 "LR-6": {
  "f": "Lemmatisation · Noms propres",
  "t": "Noms absents du Vocabularium. Noms médiévaux ou germaniques (*Hludowicus*, *Adalpertus*, *Gherardus*) : forme de citation reconstruite (nominatif singulier, graphie du texte normalisée en v/j, majuscule), sans `Lemme=`, avec `Doute=lemme_hors_vocabularium` (LX-8). Un même individu écrit de plusieurs façons (*Hlotharius*, *Lotharius*) garde une seule forme : celle qui est la plus fréquente dans le corpus, notée…"
 },
 "LR-7": {
  "f": "Lemmatisation · Noms propres",
  "t": "Nom propre ou nom commun. Un mot employé comme nom commun (*fortuna* « hasard ») prend l'entrée commune et une minuscule. Si le Vocabularium n'a pas d'entrée commune pour ce sens, on garde le nom propre : *Mars* « guerre », *Venus* « charme » (son entrée *venus* est un autre mot, « vente »). Une divinité personnifiée (*Fortuna*, *Victoria*, *Fides*) est `PROPN` avec majuscule quand elle agit, est invoquée ou…"
 },
 "SEG-1": {
  "f": "Lemmatisation · Segmentation",
  "t": "Enclitiques. *-que*, *-ve*, *-ne* (interrogatif) sont des mots à part, dans un mot multi-tokens (CO-3, INT-2) : lemmes *que*, *ve*, *ne*. Le *-ce* des démonstratifs (*huiusce*, *hisce*) n'est pas découpé : il fait partie de la forme (LP-4). Ne sont pas découpés les mots où la finale fait partie du lemme : *itaque*, *namque*, *atque*, *neque*, *quoque*, *quisque*, *uterque*, *ubique*, *undique*, *plerique*,…"
 },
 "SEG-2": {
  "f": "Lemmatisation · Segmentation",
  "t": "Préposition postposée. *mecum*, *tecum*, *secum*, *nobiscum*, *vobiscum*, *quocum*, *quacum*, *quicum*, *quibuscum* : deux mots, *ego* / *tu* / *sui* / *nos* / *vos* / *qui* + *cum* (*quis* + *cum* si le pronom est interrogatif ou suit *si*, *ne* : LP-5) ; *quicum* ⇒ *qui* + *cum*, avec l'ancien ablatif *qui*. *quamobrem*, *quapropter*, *quemadmodum*, *quare*, *quomodo*, *postmodum*, *interea*, *praeterea*,…"
 },
 "SEG-3": {
  "f": "Lemmatisation · Segmentation",
  "t": "Prodélision et aphérèse. *certumst*, *dictust*, *opust*, *meliust*, *necessest* : deux mots, le second de lemme *sum* (*st*, *s*) (décision 52). *'st* séparé : *sum*."
 },
 "SEG-4": {
  "f": "Lemmatisation · Segmentation",
  "t": "Crase et formes contractées. *nostin* (*nostine*) ⇒ *nosco* + *ne* ; *satin* ⇒ *satis* + *ne* ; *viden* ⇒ *video* + *ne* ; *ain* ⇒ *aio* + *ne* ; *sis* « si tu veux » (= *si vis*) et *sodes* ne sont pas découpés : `ADV`, lemme *sis* (*si* + *vis* figé) et *sodes* (MOD-2). *ilicet*, *scilicet*, *videlicet* : un mot, entrée propre."
 },
 "SEG-5": {
  "f": "Lemmatisation · Segmentation",
  "t": "Composés soudés par l'édition. Une soudure qui n'est pas un mot du Vocabularium est découpée, et chaque partie a son lemme : *egoipse* ⇒ *ego* + *ipse* ; *seipsum* ⇒ *sui* + *ipse* ; *nosmetipsi* ⇒ *nos* + *ipse* ; *inquantum* ⇒ *in* + *quantus* (LA-3) ; *idest* ⇒ *is* + *sum*. Un composé que le Vocabularium a (*quamquam*, *etiamsi*, *quantumvis*, *nihilominus*, *respublica* ⇒ voir SEG-7) reste un mot."
 },
 "SEG-6": {
  "f": "Lemmatisation · Segmentation",
  "t": "Mots séparés par l'édition et tmèse. Un mot que l'édition coupe à tort (*con tra*) a le lemme du mot entier sur la première partie, selon UD. Une tmèse (*per mihi gratum*, *inque ligatus*, *quae me cumque vocant*) : chaque partie garde son propre lemme (*per* = *per* préfixe-adverbe ⇒ *per*), on ne reconstruit pas le composé."
 },
 "SEG-7": {
  "f": "Lemmatisation · Segmentation",
  "t": "*res publica*, *jus jurandum*. Écrits en deux mots, deux lemmes (*res* + *publicus*, *jus* + *juro*). Écrits en un mot (*respublica*, *jusjurandum*) : un mot, lemme *respublica* (entrée du Vocabularium) ; *jusjurandum* ⇒ *jusjurandum* (entrée du Vocabularium)."
 },
 "SEG-8": {
  "f": "Lemmatisation · Segmentation",
  "t": "Mots collés par erreur. Quand l'édition ou sa numérisation écrit ensemble, sans espace, des mots qui ne forment pas un mot (*iamveterem*, *tamengenio*, *etfiliisconcubinarum*), on les sépare en autant de tokens qu'il y a de mots. Chacun reçoit son lemme, sa catégorie, ses traits, sa tête et sa relation, comme si l'espace était écrite. Ce n'est pas un mot multi-tokens : il n'y a pas de ligne de plage, car cette…"
 },
 "LD-1": {
  "f": "Lemmatisation · Lemmes traités dans l'article d'un autre",
  "t": "La place dans le dictionnaire ne compte pas. Un mot est un lemme s'il a son entrée dans le Vocabularium, qu'un dictionnaire le définisse dans son propre article, dans l'article d'un autre mot (sous-lemme) ou par un renvoi (*abstruse*, v. *abstrudo*). Son identifiant est le sien (`Lemme=L000400`), et `LS=` donne l'unité où le Lewis & Short le définit, sous-lemme compris (`docte` : `n14602.4`). Un mot n'est jamais…"
 },
 "LD-2": {
  "f": "Lemmatisation · Lemmes traités dans l'article d'un autre",
  "t": "Critère : un autre mot, ou une forme du même mot. Un mot défini dans l'article d'un autre est un lemme s'il remplit une des conditions suivantes :"
 },
 "LD-3": {
  "f": "Lemmatisation · Lemmes traités dans l'article d'un autre",
  "t": "Adverbes dérivés. Un adverbe a toujours son propre lemme (LA-2), même :"
 },
 "LD-4": {
  "f": "Lemmatisation · Lemmes traités dans l'article d'un autre",
  "t": "Participes-adjectifs. Un sous-lemme participe-adjectif (*abditus*, *apertus*, *doctus*) est un lemme du lexique, mais un mot du texte ne le prend que s'il est `ADJ` selon LJ-5. En emploi verbal, le même mot prend le lemme du verbe (LV-5). La catégorie décide, jamais la place dans le dictionnaire : *aperta* `ADJ` « ouverte » (*aperta porta*) ⇒ *apertus* ; *aperta* `VERB` (*porta a servo aperta*) ⇒ *aperio*.…"
 },
 "LD-5": {
  "f": "Lemmatisation · Lemmes traités dans l'article d'un autre",
  "t": "Noms tirés d'un adjectif ou d'un participe. Un sous-lemme nom (*bonum*, *acceptum*, *subjectum*, *abortivum*) est le lemme d'un mot `NOUN` employé dans ce sens (LS-6). Un emploi substantivé occasionnel, sans entrée de nom, garde le lemme de l'adjectif (*boni viri* ⇒ *bonus* ; *bona* « les biens » ⇒ *bonum*)."
 },
 "LD-6": {
  "f": "Lemmatisation · Lemmes traités dans l'article d'un autre",
  "t": "Dérivés de noms propres. L'adjectif (*Romanus*, `ADJ`), le nom d'habitants (au singulier : *Germani* ⇒ *Germanus*, *Abellani* ⇒ *Abellanus*, LS-4) et le patronyme (*Abantiades*) ont chacun leur lemme, distinct du nom de lieu ou de personne de l'article (*Roma*, *Abella*, *Abas*). Quand l'adjectif et le nom de peuple ont la même graphie, le Vocabularium les distingue par l'identifiant (*Romanus* `ADJ` L061481,…"
 },
 "LD-7": {
  "f": "Lemmatisation · Lemmes traités dans l'article d'un autre",
  "t": "Doublons. Un mot défini à la fois en sous-lemme et en article (*doctus*, *incitatus*) n'a qu'un lemme, celui du Vocabularium. L'autre vedette est un renvoi `doublon`. `LS=` donne la vedette principale."
 },
 "LD-8": {
  "f": "Lemmatisation · Lemmes traités dans l'article d'un autre",
  "t": "Correspondance avec LiLa. Un hypolemme de LiLa correspond à un lemme de la norme dans deux cas : un adverbe dérivé, et un participe-adjectif employé `ADJ`. Pour un participe en emploi verbal, la norme prend le lemme dont l'hypolemme dépend (`lila:isHypolemma`). `LiLa=` donne toujours le nœud qui correspond au lemme normatif."
 },
 "LD-9": {
  "f": "Lemmatisation · Lemmes traités dans l'article d'un autre",
  "t": "Défauts du Vocabularium. Quand le Vocabularium fond un adverbe dérivé dans une autre entrée, l'adverbe garde sa propre forme de citation. Deux cas se présentent."
 },
 "LS-1": {
  "f": "Lemmatisation · Noms communs",
  "t": "Forme de citation. Le lemme d'un nom est son nominatif singulier, dans la graphie du Vocabularium : *rosae* ⇒ *rosa*, *itinera* ⇒ *iter*, *vim* ⇒ *vis*, *Iovis* ⇒ *Juppiter* (nom propre, LR), *bobus* ⇒ *bos*, *domui*, *domo* ⇒ *domus*. Une forme de la 2e déclinaison en *-um* au génitif pluriel (*deum*, *liberum*, *nummum*) garde le lemme du nom (*deus*, *liberi*, *nummus*)."
 },
 "LS-2": {
  "f": "Lemmatisation · Noms communs",
  "t": "Genre. Un nom que le Vocabularium donne sous deux genres (*baculum* / *baculus*, *crocum* / *crocus*, *balteus* / *balteum*) a le lemme publié par le Vocabularium, quel que soit le genre de la forme (décision 81). Deux noms de sens différent que seul le genre distingue sont deux lemmes, départagés par LH-3 : *finis* reste un seul lemme (m. ou f.), mais *frons, frondis* f. « feuillage » ≠ *frons, frontis* f. «…"
 },
 "LS-3": {
  "f": "Lemmatisation · Noms communs",
  "t": "Pluralia tantum. Un nom qui n'a que le pluriel, ou dont le pluriel a un sens propre que le Vocabularium traite en entrée distincte, a pour lemme le nominatif pluriel :"
 },
 "LS-4": {
  "f": "Lemmatisation · Noms communs",
  "t": "Peuples et habitants. Un nom de peuple a toujours pour lemme le singulier (décision 67), même quand le Vocabularium ne publie que le pluriel. On prend, dans cet ordre :"
 },
 "LS-5": {
  "f": "Lemmatisation · Noms communs",
  "t": "Noms en *-ius*, *-ium*. Le génitif en *-i* (*consili*, *ingeni*) et le vocatif en *-i* (*fili*) ont le lemme en *-ius* / *-ium*."
 },
 "LS-6": {
  "f": "Lemmatisation · Noms communs",
  "t": "Noms issus d'adjectifs ou de participes. Un adjectif ou un participe employé comme nom est `NOUN` sous un lemme de nom **si et seulement si** le Vocabularium a pour ce sens une entrée de nom (SUB-1) : *amicus*, *inimicus*, *vicinus*, *socius*, *familiaris*, *dextera*, *sinistra*, *bonum*, *malum*, *verum*, *factum*, *dictum*, *mandatum*, *legatus*, *praefectus*, *natus* « fils » (*natus* 2), *fera*, *superi*,…"
 },
 "LS-7": {
  "f": "Lemmatisation · Noms communs",
  "t": "Noms verbaux. Les noms d'action ou d'agent ont leur propre lemme (*lectio*, *lector*, *auditus*, *cursus*, *motus*). Une forme en *-u* / *-um* est le supin `VERB` sauf dans les cas de SUP-5."
 },
 "LS-8": {
  "f": "Lemmatisation · Noms communs",
  "t": "Diminutifs et dérivés. Un diminutif a son propre lemme (*puella* ≠ *puer*, *libellus* ≠ *liber*, *ocellus* ≠ *oculus*), même employé comme simple synonyme."
 },
 "LS-9": {
  "f": "Lemmatisation · Noms communs",
  "t": "Noms grecs. Un nom grec latinisé a le lemme du Vocabularium (finale latine ou grecque selon la vedette : *rhombos* ⇒ *rhombus*, *atomos* ⇒ *atomum* ; *poesis*, *Musa*). Les formes à flexion grecque (*poesin*, *aera*, *Aenean*) ont le même lemme, avec `Variant=Greek` sur la forme seulement (décision 49). Un mot écrit en alphabet grec relève de LE-1."
 },
 "LS-10": {
  "f": "Lemmatisation · Noms communs",
  "t": "Noms indéclinables. Un nom indéclinable a sa forme pour lemme : *fas*, *nefas*, *instar*, *pondo*, *nihil* (LP-8, mais `PRON`). *sponte* n'est pas indéclinable : c'est l'ablatif d'un nom défectif dont on a aussi *spontis* (*suae spontis*). Son lemme est donc le nominatif *spons*, comme *vicem*, *vices* ⇒ *vicis* ; le Vocabularium publie *sponte*, d'où `Lemme=` L066470. *sponte* est toujours `NOUN`, `obl` du…"
 },
 "LV-1": {
  "f": "Lemmatisation · Verbes",
  "t": "Forme de citation. Le lemme d'un verbe est la première personne du singulier de l'indicatif présent :"
 },
 "LV-2": {
  "f": "Lemmatisation · Verbes",
  "t": "*sum* et ses composés."
 },
 "LV-3": {
  "f": "Lemmatisation · Verbes",
  "t": "Verbes irréguliers. *eo* et ses composés (*abeo*, *redeo*, *pereo*, *veneo* « être vendu », distinct de *venio*), *fero* et ses composés (*affero*, *aufero*, *confero*, *differo*, *effero*, *infero*, *offero*, *perfero*, *profero*, *refero*, *suffero*, *tollo* avec *sustuli*, *sublatus*), *volo*, *nolo*, *malo*, *fio*, *edo* 1 « manger » (*est*, *esse* « il mange », « manger » ; voir LH-4), distinct de *edo* 2 «…"
 },
 "LV-4": {
  "f": "Lemmatisation · Verbes",
  "t": "*fio* et *facio*. Les formes de *fio* (*fit*, *fiunt*, *fieri*, *fiat*) ont pour lemme *fio*. Les formes passives de *facio* faites sur son radical (*factus*, *factum est*, *faciendus*) ont pour lemme *facio*. *fieri* n'est jamais lemmatisé *facio*. Les composés en *-ficio* ont un passif régulier (*efficitur* ⇒ *efficio*). Le passif en *-fio* des composés en *-facio* (*calefio*, *patefio*) a le lemme en *-facio*…"
 },
 "LV-5": {
  "f": "Lemmatisation · Verbes",
  "t": "Formes non finies. Le participe présent, parfait et futur, le gérondif, l'adjectif verbal (gérondif) et le supin ont le lemme du verbe : *amans*, *amatus*, *amaturus*, *amandi*, *amandus*, *amatum*, *amatu* ⇒ *amo* (GER-1, PTC-5, SUP-1). Exceptions :"
 },
 "LV-6": {
  "f": "Lemmatisation · Verbes",
  "t": "Parfaits à sens de présent et verbes à radical double. *novi*, *noram*, *nosse* ⇒ *nosco* ; *cognovi* ⇒ *cognosco* ; *consuevi* ⇒ *consuesco* ; *memini* ⇒ *memini* ; *odi*, *osurus* ⇒ *odi* ; *coepi*, *coeptus* ⇒ *coepio* ; *sustuli* ⇒ *tollo* (et non *suffero*) ; *tetuli* ⇒ *fero* ; *pepigi* ⇒ *pango* ; *fefelli* ⇒ *fallo*."
 },
 "LV-7": {
  "f": "Lemmatisation · Verbes",
  "t": "Homonymes verbaux. Quand deux verbes ont des formes communes, on les départage par la conjugaison, puis par le sens (LH-3, LH-4) :"
 },
 "LV-8": {
  "f": "Lemmatisation · Verbes",
  "t": "Voix et lemme. Un verbe actif employé au passif garde son lemme actif (*amatur* ⇒ *amo*). Seule exception : *videor* « sembler » est un autre verbe, lemme *videor* (LEM-2), avec un sujet `nsubj` (ACI-4) ; au sens d'« être vu », c'est le passif de *video* (`nsubj:pass`). Un déponent garde son lemme passif à toutes ses formes, actives comprises (*sequens*, *secuturus* ⇒ *sequor*). Un verbe que le Vocabularium donne…"
 },
 "LV-9": {
  "f": "Lemmatisation · Verbes",
  "t": "Périphrases. Chaque mot d'une périphrase garde son lemme : *amaturus sum* ⇒ *amo* + *sum* ; *amatum iri* ⇒ *amo* + *eo* ; *opus est* ⇒ *opus* + *sum* ; *necesse est* ⇒ *necesse* + *sum* ; *potis est* ⇒ *potis* + *sum* ; *pote est* ⇒ *pote* + *sum*. *potest* en un mot ⇒ *possum*."
 },
 "LV-10": {
  "f": "Lemmatisation · Verbes",
  "t": "Verbes à préfixe. Un verbe composé a son propre lemme, distinct du simple (*adeo* ≠ *eo*, *perficio* ≠ *facio*). La graphie du préfixe est celle de la vedette de référence (LX-3, Graphie) : *adficio* ⇒ *afficio*, *conlocare* ⇒ *colloco*, *inmitto* ⇒ *immitto*, *exspecto* (le Lewis & Short a *exspecto*), *exsisto* (et non *existo*). Une tmèse (*per mihi gratum*, *inque ligatus*) est traitée en Segmentation (SEG-6)."
 },
 "LV-11": {
  "f": "Lemmatisation · Verbes",
  "t": "Fréquentatifs, inchoatifs, désidératifs. Ils ont leur propre lemme (*dictito* ≠ *dicto* ≠ *dico* ; *calesco* ≠ *caleo* ; *esurio* ≠ *edo*), même quand une forme pourrait relever des deux (*pavesco* ≠ *paveo*)."
 }
};
