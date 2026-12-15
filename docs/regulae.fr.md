# Règles d'annotation

Cette page rassemble les règles de la norme proposée par ce site. Chaque règle est rédigée, avec ses tests et ses fondements, dans la section « Règle » de sa fiche. On en reprend ici l'énoncé, sans les listes, les tests ni les fondements, avec un lien vers la fiche.

## Principes

La norme cherche à donner **une seule analyse** à chaque construction, sans laisser de choix à l'annotateur. Ses règles sont fixées dans cet ordre :

1. **Les guides généraux d'UD.** Ils fixent le cadre : la tête est le mot plein, la copule et les mots grammaticaux sont des dépendants, un argument propositionnel est `ccomp`/`xcomp` et un circonstant `advcl`. La norme ne s'en écarte jamais.
2. **L'analyse de Pinkster** (*The Oxford Latin Syntax*, 2015 et 2021). Quand UD laisse un choix, la règle suit la description que Pinkster donne de la construction, en particulier sa distinction entre argument et satellite, entre attribut obligatoire et prédicat secondaire, entre relative adnominale et autonome. La fiche cite chaque fois la section.
3. **La pratique majoritaire des treebanks.** Quand Pinkster ne tranche pas pour l'annotation, ou quand sa distinction ne peut pas être rendue en UD, la règle suit la majorité des six treebanks UD. Les chiffres sont donnés dans la fiche.
4. **Un critère formel.** Si une distinction ne peut se faire que par le sens, la règle la remplace par un test de forme : cas, voix, accord, ponctuation de l'édition, article du dictionnaire. Le test est indiqué sous la règle.

## Écarts avec la norme adnotationes-latinae

La plupart des règles reprennent la norme d'[adnotationes-latinae](normes/adnotationes.md), qui suit CIRCSE, ou en tranchent les questions ouvertes. Elles s'en écartent sur vingt-deux points, tous validés (les dates sont dans les fiches). Dix-huit suivent Pinkster (*Oxford Latin Syntax* ; *On Latin Adverbs*, 1972), dont un (PAR-2) avec la majorité des treebanks. Un suit la page latine d'UD et CIRCSE (OR-1). Les trois derniers gardent une information que la norme laisse perdre (CO-9, AMB, SEG-8) :

- **Participe apposé** ([PTC-2](phaenomena/participium.md#regle)) : rattaché au verbe en `advcl:pred`, et non au nom en `acl`.
- **Ablatif sans préposition d'une force** et origine après *natus* ([AG-3, AG-4](phaenomena/agens.md#regle)) : `obl`, et non `obl:agent`.
- **Complément d'un adjectif** (*dignus*, *plenus*, *cupidus*) ([OBQ-4](phaenomena/obliqui.md#regle)) : `obl:arg`.
- **Interrogatif, indéfini et relatif épithètes d'un nom** ([DET-3](phaenomena/determinans.md#regle)) : `DET`, et non `PRON` (*qui uir?*, *quis homo?*, *aliqua res*, *quo die*). Le lemme suit le mot, comme dans la norme : *quis*, *aliquis*, relatif *qui*.
- ***quidam*, *quisque*, *unusquisque*, *quilibet*, *quiuis*** ([DET-3](phaenomena/determinans.md#regle)) : `PRON` employés seuls, `DET` épithètes, et non `DET` dans tous les cas (décision 105), comme *aliquis*.
- **Attribut de l'objet** ([OC-2](phaenomena/complementum-obiecti.md#regle)) : jamais `advcl:pred`.
- **Discours direct avec *inquit* en incise** ([OR-1](phaenomena/oratio.md#regle)) : le discours dépend du verbe en `ccomp:reported`, quelle que soit la place du verbe.
- ***igitur*, *ergo*, *itaque*** ([PAR-2](phaenomena/particulae.md#regle)) : connecteurs `discourse`, et non `CCONJ` `cc` (décisions 15 et 38), pour suivre Pinkster et tous les treebanks hors CIRCSE.
- **Nom accordé avec un pronom ou un sujet non exprimé** ([NOM-5](phaenomena/nomen.md#regle), [PRD-1](phaenomena/praedicatiuum.md#regle)) : `advcl:pred` s'il est borné au temps de l'action, sinon `appos` du pronom ou `nsubj`, et non `xcomp`.
- **Participe dominant** ([PTC-3](phaenomena/participium.md#regle), [GER-2](phaenomena/gerundium-gerundivum.md#regle)) : le participe est la tête, et le nom son `nsubj:pass`, au lieu du participe `acl` du nom.
- ***ergo*, *quippe*** ([PAR-2](phaenomena/particulae.md#regle)) : `PART` `discourse`, et non `ADV`.
- ***uero*** ([PAR-2](phaenomena/particulae.md#regle)) : connecteur `PART` `discourse`, adverbe `ADV` `advmod` (réponse, *sed uero*).
- ***ceterum* « mais »** ([PAR-1](phaenomena/particulae.md#regle)) : `CCONJ` `cc`, et non `ADV` `advmod`.
- ***an* coordonnant** ([INT-4](phaenomena/interrogatio.md#regle)) : `CCONJ` `cc`, et non `PART`.
- ***o*** ([VOC-3](phaenomena/uocatiuus.md#regle)) : `INTJ` `discourse`, et non `PART` `advmod:emph` (décision 18), car Pinkster en fait une interjection d'appel et d'expression (§ 22.50, § 22.52).
- **Particule d'une question indirecte** ([INT-5](phaenomena/interrogatio.md#regle)) : `mark`, et non `discourse`, car Pinkster y voit la marque de la subordination, comme *si* (§ 15.49–15.50, § 15.57).
- **Particules exclusives et particularisantes** (*solum*, *tantum*, *saltem*) ([FOC-1](phaenomena/focus.md#regle)) : `advmod:emph`, et non `advmod`, car Pinkster en fait une seule classe avec *etiam* et *quoque* (§ 22.20).
- **Proposition juxtaposée explicative** ([CO-5](phaenomena/coordinatio.md#regle)) : `parataxis`, et non `conj`, car Pinkster distingue la coordination asyndétique de la connexion explicative de phrases (§ 19.14, § 24.47).
- **Apostrophe dans une subordonnée** ([VOC-1](phaenomena/uocatiuus.md#regle)) : rattachée au prédicat principal, et non à celui de la subordonnée, car Pinkster en fait une unité indépendante adressée à toute la phrase (§ 22.56).
- **Arguments partagés par des prédicats coordonnés** ([CO-9](phaenomena/coordinatio.md#regle)) : notés dans la couche enrichie (`DEPS`), que la norme laisse vide.
- **Ambiguïté du texte** ([AMB-1 à AMB-7](phaenomena/ambiguitas.md#regle)) : chaque autre lecture est gardée comme arbre alternatif dans un fichier `.alt.conllu`, au lieu d'un simple doute dans NOTE.
- **Mots collés par erreur** ([SEG-8](lemmatisatio/segmentatio.md#regles)) : séparés en tokens, au lieu d'un seul token `X` avec `Doute=mots_soudés`.

Aucun écart ne reste en attente de validation.

## Règles par fiche

### [Principes de décision](phaenomena/principia.md#regle)

| Règle | Énoncé |
|---|---|
| [GEN-1](phaenomena/principia.md#regle) | Priorité des règles. Une règle propre à une construction l'emporte sur une règle générale. Une règle de la fiche de la construction l'emporte sur un renvoi fait par une autre fiche. Si deux fiches se contredisent encore, la règle qui porte sur le mot le plus spécifique (lemme nommé dans la règle) l'emporte sur celle qui porte sur une classe. |
| [GEN-2](phaenomena/principia.md#regle) | Texte. On annote le texte de l'édition tel qu'il est, avec sa ponctuation et sa division en phrases ([EX-7](phaenomena/extra.md#regle)), sans corriger ni compléter. Un mot ajouté par l'éditeur entre crochets obliques est annoté comme un mot du texte. Une lacune et un mot endommagé relèvent d'[EX-8](phaenomena/extra.md#regle). Des mots collés par erreur sont séparés en tokens, sans changer le texte ([SEG-8](lemmatisatio/segmentatio.md#regles)). |
| [GEN-3](phaenomena/principia.md#regle) | Lecture. Quand le texte admet plusieurs analyses de sens différent (ambiguïté réelle, et non hésitation de l'annotateur), on suit la traduction de référence du corpus. S'il n'y en a pas, on choisit la lecture que donnent les commentaires usuels. Sinon, on applique GEN-4 à GEN-7. On signale le cas par `Doubt=Yes` dans MISC (la `NOTE doute` d'adnotationes-latinae). L'arbre ainsi choisi est l'arbre de référence, et chaque autre lecture est gardée comme arbre alternatif dans un fichier compagnon ([AMB-1 à AMB-7](phaenomena/ambiguitas.md#regle)). |
| [GEN-4](phaenomena/principia.md#regle) | Rattachement. Quand un dépendant peut se rattacher à deux têtes sans changer le sens (par exemple un circonstant entre une principale et une infinitive), on le rattache à la tête la plus basse dans l'arbre, c'est-à-dire au verbe subordonné. Pour un dépendant commun à des conjoints, [CO-4](phaenomena/coordinatio.md#regle) s'applique. Entre deux têtes de même niveau, on prend la plus proche dans l'ordre linéaire, et en cas d'égalité, celle de gauche. |
| [GEN-5](phaenomena/principia.md#regle) | Argument ou circonstant. Un complément n'est un argument (`obj`, `obl:arg`, `ccomp`, `xcomp`) que si le test de la fiche concernée est positif ([OBQ-1](phaenomena/obliqui.md#regle), [UT-1](phaenomena/ut-completiva.md#regle), [ACI-2](phaenomena/accusativus-cum-infinitivo.md#regle)). En cas de doute, il est circonstant : `obl`, `advcl`, `advmod`. |
| [GEN-6](phaenomena/principia.md#regle) | Sous-type. Un sous-type (`obl:lmod`, `obl:tmod`, `advmod:tmod`, `advcl:pred`, `acl:relcl`…) n'est employé que si sa condition est remplie. En cas de doute, on emploie la relation de base (`obl`, `advmod`, `advcl`, `acl`), sauf pour `:relcl`, `:pass` et `:agent`, qui dépendent de la forme et se décident toujours. |
| [GEN-7](phaenomena/principia.md#regle) | Reconstruction. On ne restitue un mot absent que dans les cas prévus : *sum* ([SV-1](phaenomena/sine-verbo.md#regle)) et le verbe d'un membre elliptique ([ELL-1](phaenomena/ellipsis.md#regle)). On n'ajoute jamais de nœud vide. On ne suppose pas d'ellipse quand la phrase s'analyse sans elle ([CMP-2](phaenomena/comparatio.md#regle)). |
| [GEN-8](phaenomena/principia.md#regle) | Catégorie et lemme. Les listes fermées des fiches décident d'abord ([DET-1](phaenomena/determinans.md#regle), [LEM-5](phaenomena/lemmata.md#regle)). À défaut, on suit l'entrée du Vocabularium qui correspond au sens du passage ([LEM-1](phaenomena/lemmata.md#regle), [SUB-1](phaenomena/substantiuum.md#regle)). En règle générale, la catégorie dépend du lemme, et non de l'emploi. Les fiches nomment elles-mêmes les mots dont la catégorie suit l'emploi : les mots tantôt préposition, tantôt adverbe ([PRE-4](phaenomena/praepositiones.md#regle)), l'interrogatif, les indéfinis en *qu-* et le relatif ([DET-3](phaenomena/determinans.md#regle)), *an* ([INT-4](phaenomena/interrogatio.md#regle)), *uero* et *ergo* ([PAR-2](phaenomena/particulae.md#regle)), *tam* et *quam* ([COR-5](phaenomena/correlatiuae.md#regle)) et les participes lexicalisés ([PTC-5](phaenomena/participium.md#regle)). |
| [GEN-9](phaenomena/principia.md#regle) | Structure informationnelle. Thème, focus et topique ne sont annotés que par `dislocated` ([EX-1](phaenomena/extra.md#regle)) et `advmod:emph` ([FOC-1](phaenomena/focus.md#regle)). L'ordre des mots n'est pas encodé ([ORD-1](phaenomena/ordo.md#regle)). Aucune autre relation ni aucun trait ne marque la saillance. |

### [Ambiguïté du texte : arbres alternatifs](phaenomena/ambiguitas.md#regle)

| Règle | Énoncé |
|---|---|
| [AMB-1](phaenomena/ambiguitas.md#regle) | Ambiguïté ou hésitation. On distingue deux cas. |
| [AMB-2](phaenomena/ambiguitas.md#regle) | Arbre de référence. Le fichier principal contient exactement un arbre par phrase. En cas d'ambiguïté, c'est l'arbre de la lecture que choisit [GEN-3](phaenomena/principia.md#regle) : la traduction de référence, puis les commentaires usuels, puis le choix par défaut de la fiche ou du lemme concernés. Les mots dont l'analyse change d'une lecture à l'autre, y compris par la seule colonne `DEPS` ([CO-9](phaenomena/coordinatio.md#regle)), portent `Doubt=Yes` dans MISC. `Doute=…` (lemme hors Vocabularium, homonyme indécidable, lacune) marque au contraire un doute sans arbre alternatif. La phrase porte en commentaire la liste de ses alternatives : `# alt = b`, ou `# alt = b c` s'il y en a plusieurs. |
| [AMB-3](phaenomena/ambiguitas.md#regle) | Arbre alternatif. Chaque autre lecture est un arbre complet et valide en UD. Il a les mêmes mots, sauf si l'ambiguïté porte sur le découpage lui-même (*quin* ou *qui ne*). Il porte toutes les colonnes, et il est écrit dans un fichier compagnon qui a le même nom que le fichier principal, avec l'extension `.alt.conllu`. Ses commentaires : |
| [AMB-4](phaenomena/ambiguitas.md#regle) | Un arbre par ambiguïté. Un arbre alternatif diffère de la référence sur une seule ambiguïté. Tout le reste est identique, au mot près. Deux ambiguïtés indépendantes dans une phrase donnent deux arbres (`~b`, `~c`), et non les quatre combinaisons. Celles-ci se calculent par script si l'on en a besoin. Si les ambiguïtés dépendent l'une de l'autre, parce que le choix de l'une change l'analyse de l'autre, on écrit un arbre par combinaison possible. |
| [AMB-5](phaenomena/ambiguitas.md#regle) | Seuil d'ouverture. On ouvre une lecture alternative si elle remplit l'une de ces conditions : |
| [AMB-6](phaenomena/ambiguitas.md#regle) | Usage. Les comptages, les fréquences et les entraînements se font sur les arbres de référence seuls, et la phrase compte une fois. On évalue un analyseur ou un annotateur contre la meilleure des analyses de la phrase. Son analyse est comparée à la référence et à chacun des arbres alternatifs, et l'on retient le score le plus haut. Une recherche dans le corpus peut porter sur les deux fichiers. |
| [AMB-7](phaenomena/ambiguitas.md#regle) | Lemme seul. Une ambiguïté qui ne porte que sur le lemme, à catégorie et à syntaxe égales (*malum* « mal » ou « pomme », *populus* « peuple » ou « peuplier » sans accord), suit la même règle. L'arbre alternatif ne diffère alors que par LEMMA et par l'identifiant `Lemme=` en MISC. Si le sens reste indécidable faute de contexte (fragment, texte corrompu), on n'ouvre pas d'alternative, et [LH-6](lemmatisatio/homonyma.md#regles) s'applique : le plus bas numéro, avec `Doute=homonyme`. |

### [Copule : *sum*](phaenomena/copula.md#regle)

| Règle | Énoncé |
|---|---|
| [COP-1](phaenomena/copula.md#regle) | *sum* (UPOS `AUX`, lemme *sum*) est `cop` dès qu'il a un prédicat et qu'il n'est pas auxiliaire (COP-3). Le prédicat est la tête de la proposition. Il porte le sujet (`nsubj`), la négation, les circonstants et la relation de la proposition dans la phrase. Peuvent être prédicat : |
| [COP-2](phaenomena/copula.md#regle) | *sum* n'est tête (toujours `AUX`) que s'il n'a aucun prédicat : emploi existentiel (*fuit olim senex*, *est deus*, *sunt qui dicant*). Un circonstant de temps (*olim*) ne compte pas comme prédicat. |
| [COP-3](phaenomena/copula.md#regle) | *sum* auxiliaire. Il est `aux:pass` au parfait passif (*laudatus est*) et dans la périphrase obligative (*delenda est*). Il est `aux` au parfait des déponents (*locutus est*) et au futur périphrastique (*facturus est*). La forme verbale est la tête. COP-3 l'emporte sur COP-1 : quand *sum* est auxiliaire, un lieu, un ablatif ou un datif dépend de la forme verbale et n'est pas prédicat (*Romae occisus est* : *occisus* tête, *Romae* dépendant d'*occisus*). |
| [COP-4](phaenomena/copula.md#regle) | Seul *sum* est copule. *fio*, *uideor*, *maneo*, *euado*, *nascor*, *appellor* et *dicor* sont des verbes pleins : ils sont têtes, et leur attribut est `xcomp`. |

### [Ablatif absolu](phaenomena/ablativus-absolutus.md#regle)

| Règle | Énoncé |
|---|---|
| [ABS-1](phaenomena/ablativus-absolutus.md#regle) | Le prédicat de l'ablatif absolu est la tête du groupe. Il dépend du prédicat de la proposition principale en `advcl:abs`. Ce prédicat est un participe (*urbe capta*), un nom (*Caesare duce*, *me consule*) ou un adjectif (*Hannibale uiuo*). |
| [ABS-2](phaenomena/ablativus-absolutus.md#regle) | Le nom à l'ablatif est le sujet de ce prédicat. Il est `nsubj:pass` si le prédicat est un participe passif (*urbe capta*). Il est `nsubj` dans tous les autres cas : participe actif ou déponent (*regnante Hludouuico*, *duce profecto*), nom ou adjectif prédicat. |
| [ABS-3](phaenomena/ablativus-absolutus.md#regle) | Un participe à l'ablatif sans nom (*audito*, *comperto*, *cognito quod…*) est encore `advcl:abs`. La proposition qui en dépend est son sujet (`csubj:pass`). |
| [ABS-4](phaenomena/ablativus-absolutus.md#regle) | Le nominatif absolu et l'accusatif absolu (Pinkster II, § 16.95 et § 16.97) suivent les mêmes règles, avec `advcl:abs`. Le génitif absolu (§ 16.96) aussi. |
| [ABS-5](phaenomena/ablativus-absolutus.md#regle) | Le relatif de liaison dans un ablatif absolu (*quibus rebus cognitis*) garde sa fonction de sujet (`nsubj:pass` de *cognitis*). Sa proposition est la racine de la phrase ([REL-4](phaenomena/relativa.md#regle)). |

### [Proposition infinitive](phaenomena/accusativus-cum-infinitivo.md#regle)

| Règle | Énoncé |
|---|---|
| [ACI-1](phaenomena/accusativus-cum-infinitivo.md#regle) | La proposition infinitive (accusatif + infinitif) a pour tête l'infinitif. Celui-ci dépend du verbe principal en `ccomp` si la proposition est objet, en `csubj` si elle est sujet (*necesse est*, *oportet*, *constat*), et en `csubj:pass` si elle est sujet d'un verbe passif (*traditur*, *dicitur*, *creditur*), comme en [IMP-5](phaenomena/impersonalia.md#regle). L'accusatif est le sujet de l'infinitif : `nsubj`, ou `nsubj:pass` si l'infinitif est passif. |
| [ACI-2](phaenomena/accusativus-cum-infinitivo.md#regle) | Un infinitif sans sujet propre, dont le sujet est celui du verbe principal (*possum*, *uolo* sans accusatif, *incipio*, *debeo*, *statuo*), est `xcomp`. |
| [ACI-3](phaenomena/accusativus-cum-infinitivo.md#regle) | Verbes d'ordre et de permission. L'accusatif peut être le destinataire de l'ordre ou de la permission : il est alors l'objet du verbe principal, et l'infinitif est `xcomp`. |
| [ACI-4](phaenomena/accusativus-cum-infinitivo.md#regle) | Nominatif + infinitif (*dicitur esse*, *uidetur fecisse*) : le nominatif est le sujet du verbe principal (`nsubj:pass` de *dicitur*, `nsubj` de *uidetur*), et l'infinitif est `xcomp`. |
| [ACI-5](phaenomena/accusativus-cum-infinitivo.md#regle) | Un infinitif racine reste racine : discours indirect continu, infinitif de narration. L'accusatif y garde la relation `nsubj`. |

### [Gérondif et adjectif verbal](phaenomena/gerundium-gerundivum.md#regle)

| Règle | Énoncé |
|---|---|
| [GER-1](phaenomena/gerundium-gerundivum.md#regle) | Gérondif et adjectif verbal sont `VERB`, sous le lemme du verbe. Le gérondif a `VerbForm=Ger`, l'adjectif verbal `VerbForm=Gdv`. |
| [GER-2](phaenomena/gerundium-gerundivum.md#regle) | L'adjectif verbal accordé à un nom forme une proposition « dominante » dont il est la tête (*ad pacem petendam* : *petendam* tête). Le nom est son sujet en `nsubj:pass`. Il en va de même au génitif (*pacis petendae causa*) et au datif. Il en va autrement quand le groupe est l'argument d'un verbe (*curo pontem faciendum*) : le nom est alors l'objet du verbe (GER-4). Dans *ab urbe condita*, le participe parfait est traité de même ([PTC-3](phaenomena/participium.md#regle)). |
| [GER-3](phaenomena/gerundium-gerundivum.md#regle) | Une préposition qui introduit un gérondif ou un adjectif verbal (*ad*, *in*, *de*, *ob*) est `mark` de la forme en *-nd-*. Le gérondif garde ses compléments verbaux (*ad pugnandum*, *cupiditas agros uastandi* : *agros* `obj`). |
| [GER-4](phaenomena/gerundium-gerundivum.md#regle) | Relation du groupe dans la phrase : |
| [GER-5](phaenomena/gerundium-gerundivum.md#regle) | Périphrase obligative (*delenda est Carthago*) : l'adjectif verbal est tête, *sum* est `aux:pass` ([COP-3](phaenomena/copula.md#regle)). Le datif d'agent est `obl:agent` ([AG-2](phaenomena/agens.md#regle)). |

### [Coordination par *-que*](phaenomena/coordinatio.md#regle)

| Règle | Énoncé |
|---|---|
| [CO-1](phaenomena/coordinatio.md#regle) | Le premier conjoint est la tête de la coordination. Chacun des suivants dépend de lui en `conj`. |
| [CO-2](phaenomena/coordinatio.md#regle) | Une conjonction de coordination (`CCONJ`, `cc`) dépend de la tête du conjoint qu'elle introduit, et non du mot auquel elle est attachée. C'est le cas de *et*, *atque*, *ac*, *-que*, *aut*, *uel*, *-ue*, *sed*, *nec*, *neque*. Dans *studiisque ardentibus ausum talia deposcunt*, *que* est rattaché à *deposcunt*. Dans une coordination à deux termes (*et… et*, *neque… neque*, *aut… aut*), chaque conjonction dépend de la tête de son propre conjoint, le premier compris. |
| [CO-3](phaenomena/coordinatio.md#regle) | *-que*, *-ue* et *-ne* forment avec leur hôte un mot multi-token (`4-5 uirumque` → `uirum` + `que`). *neque*, *nec* et *atque* restent un seul mot. |
| [CO-4](phaenomena/coordinatio.md#regle) | Un dépendant commun à tous les conjoints dépend du premier conjoint, quelle que soit sa place, même s'il suit le dernier conjoint (*nutrit et fouet eam* : *eam* → *nutrit*). Un dépendant propre à un conjoint dépend de ce conjoint. Le partage est noté selon CO-9. |
| [CO-5](phaenomena/coordinatio.md#regle) | Les conjoints juxtaposés sans conjonction sont aussi `conj`, à condition d'avoir la même fonction et d'être sur le même plan (*ueni, uidi, uici*). Deux propositions indépendantes juxtaposées sans rapport de série sont `parataxis` : incise, explication ou justification (le lien se rendrait par *nam* ou *enim*, non par *et*), discours direct introduit sans verbe. La relation adversative (*nolo uictimas; agninis placari uolo*), qu'on rendrait par *sed* ou *at*, reste `conj`. |
| [CO-6](phaenomena/coordinatio.md#regle) | Les couples *non solum… sed etiam*, *cum… tum* et *et… et* sont des coordinations. *non* est `advmod:neg`, *solum* et *etiam* sont `advmod:emph` ([FOC-1](phaenomena/focus.md#regle)), *sed* est `cc`, *cum* et *tum* `cc`. |
| [CO-7](phaenomena/coordinatio.md#regle) | Coordination épitactique, c'est-à-dire une précision ajoutée par un coordonnant sans conjoint correspondant dans ce qui précède (*multa euenient, et merito meo* ; *prohibiti estis, et prohibiti summa cum iniuria* ; *ueteranos tueri debeo, sed eos quibus sanitas est* ; *idque*, *et quidem*). La précision dépend de la tête de ce qu'elle précise en `conj:expl`, et le coordonnant est son `cc` (norme adnotationes-latinae). Si la précision n'a pas de verbe, son premier reste est la tête selon [ELL-1](phaenomena/ellipsis.md#regle). La reformulation par *id est*, *scilicet*, *uidelicet* relève de [PAR-5](phaenomena/particulae.md#regle). |
| [CO-8](phaenomena/coordinatio.md#regle) | Un mot répété à la suite sans coordonnant pour l'insistance (*iam iam*, *ego ego*, *i i*) : la répétition dépend du premier mot en `flat:redup`. Avec un coordonnant (*iam iamque*, *magis magisque*, *etiam atque etiam*), c'est une coordination ordinaire (CO-1, CO-2). |
| [CO-9](phaenomena/coordinatio.md#regle) | Un argument partagé par des prédicats coordonnés est noté dans la couche enrichie (colonne `DEPS`). Cela concerne `nsubj`, `nsubj:pass`, `csubj`, `obj`, `ccomp`, `xcomp` et `obl:arg`. L'arbre de base reste celui de CO-4. Dans `DEPS`, l'argument reçoit sa relation à chacun des conjoints qui le partagent (*bellum indixit aut intulit* : *bellum* a `obj` vers *indixit* et `obj` vers *intulit*). Un dépendant sans cette propagation est propre au premier conjoint. Dans une phrase où l'on propage, la colonne `DEPS` de chaque mot reprend sa tête et sa relation de base (`HEAD:DEPREL`), et les relations propagées s'y ajoutent. Dans les autres phrases, `DEPS` vaut `_`. Si le partage dépend de l'interprétation (*accepit panem et benedixit* : bénir le pain, ou bénir Dieu), c'est une ambiguïté du texte ([AMB-1 à AMB-7](phaenomena/ambiguitas.md#regle)). L'arbre de référence suit la lecture que choisit [GEN-3](phaenomena/principia.md#regle), et à défaut ne propage pas. L'autre lecture est un arbre alternatif qui ne diffère de la référence que par la colonne `DEPS`. L'argument partagé porte `Doubt=Yes` dans les deux arbres. Les circonstants (`obl`, `advmod`, `advcl`) ne sont pas propagés. |

### [Proposition sans verbe](phaenomena/sine-verbo.md#regle)

| Règle | Énoncé |
|---|---|
| [SV-1](phaenomena/sine-verbo.md#regle) | Une proposition sans verbe ni copule s'analyse comme si *sum* était écrit, et la règle [COP-1](phaenomena/copula.md#regle) en désigne la tête. Le prédicat est tête, quelle que soit sa forme : nominatif, génitif, datif, ablatif, groupe prépositionnel ou adverbe (*hic Suebiae finis* : *hic* tête, *finis* `nsubj`). Aucun nœud vide n'est ajouté. |
| [SV-2](phaenomena/sine-verbo.md#regle) | Si le verbe absent est un verbe plein, la règle d'ellipse s'applique (ELL-1). Il peut avoir été écrit dans un membre voisin, ou n'être que suggéré par le sens : *Petrus autem ad eam* (« alla »). |
| [SV-3](phaenomena/sine-verbo.md#regle) | Une proposition sans verbe qui ne contient qu'un seul syntagme est la racine de sa phrase, avec ses dépendants. C'est le cas d'un titre, d'une adresse, d'une date ou d'une exclamation (*o tempora*). |

### [Ellipse du verbe](phaenomena/ellipsis.md#regle)

| Règle | Énoncé |
|---|---|
| [ELL-1](phaenomena/ellipsis.md#regle) | Quand un verbe plein manque, on promeut l'un des restes au rang de tête. On choisit le premier disponible dans cet ordre : `nsubj` > `obj` > `obl:arg` > `obl` > `advmod` > `ccomp` / `xcomp` / `advcl` > autres. À rang égal, on prend le reste le plus à gauche. Les autres restes dépendent du reste promu en `orphan`. Le reste promu prend la relation qu'aurait eue le verbe (`conj`, `advcl`, racine…). |
| [ELL-2](phaenomena/ellipsis.md#regle) | L'ordre des membres décide de la structure, non la présence du verbe. Si le verbe n'est écrit que dans le second membre (*partem tributorum Sarmatae, partem Quadi… imponunt*), le premier membre, sans verbe, est la tête de la coordination. Le membre qui contient le verbe en dépend en `conj`. |
| [ELL-3](phaenomena/ellipsis.md#regle) | ELL-1 s'applique aussi hors de la coordination : réponse, phrase isolée, subordonnée de manière (*sicut…*, *ut…*). Seule exception : la comparaison de degré à un seul terme (*melior quam reditus*) n'est pas une ellipse, voir [CMP-2](phaenomena/comparatio.md#regle). |
| [ELL-4](phaenomena/ellipsis.md#regle) | Si le verbe absent est *sum*, on applique la règle de la proposition sans verbe ([SV-1](phaenomena/sine-verbo.md#regle)), et non ELL-1. |

### [Compléments régis à l'ablatif, au génitif et au datif](phaenomena/obliqui.md#regle)

| Règle | Énoncé |
|---|---|
| [OBQ-1](phaenomena/obliqui.md#regle) | Seul l'objet à l'accusatif est `obj`. Un complément exigé par le verbe à un autre cas est `obl:arg`, qu'il soit à l'ablatif (*utor*, *fruor*, *potior*, *careo*, *egeo*, *abundo*), au génitif (*obliuiscor*, *memini*, *misereor*) ou au datif (*parco*, *noceo*, *impero*, *pareo*, *faueo*, *studeo*, *credo*, et les composés : *praesum*, *insto*). |
| [OBQ-2](phaenomena/obliqui.md#regle) | Le datif du destinataire des verbes à trois places (*do*, *dico*, *mitto*, *promitto*, *ostendo*) est `obl:arg`. `iobj` n'est pas employé en latin. |
| [OBQ-3](phaenomena/obliqui.md#regle) | Le datif libre (intérêt, éthique, jugement) est `obl`. Le datif de possession avec *sum* est le prédicat ([COP-1](phaenomena/copula.md#regle)), sauf si un attribut ou un lieu est présent : il est alors `obl` de ce prédicat (*mihi domus Romae est* : *Romae* tête, *mihi* `obl`). |
| [OBQ-4](phaenomena/obliqui.md#regle) | Le complément exigé par un adjectif à deux places est aussi `obl:arg` : *dignus*, *plenus*, *cupidus*, *similis*, *carus*, *aptus*, *memor*, *peritus*. Le génitif de quantité (*satis pecuniae*) est `nmod`. |
| [OBQ-5](phaenomena/obliqui.md#regle) | Le prix et la valeur (*magni aestimo*, *uendo decem denariis*) sont `obl:arg` des verbes d'estimation, de prix et d'achat. |

### [Participe](phaenomena/participium.md#regle)

| Règle | Énoncé |
|---|---|
| [PTC-1](phaenomena/participium.md#regle) | Un participe épithète restreint ou caractérise le nom indépendamment du temps de l'action principale (*possidens paelex*, *res gestae*, *tela fabricata*). Il dépend de son nom en `acl`. Un participe `VERB` n'est jamais `amod` ; un participe lexicalisé `ADJ` (PTC-5) est `amod`, comme un adjectif (*uir doctus*). |
| [PTC-2](phaenomena/participium.md#regle) | Un participe prédicatif (apposé) dit l'état ou l'action de son référent pendant l'action du verbe principal (*terribilem picea tectus caligine uultum*, *comminatus eiecit*, *quae hinc modo flens abiit*). Il dépend du verbe principal en `advcl:pred`, que le nom soit exprimé ou non. |
| [PTC-3](phaenomena/participium.md#regle) | Un participe dominant porte le sens principal du groupe, et ne peut pas être retiré sans changer ce qui est dit (*ab urbe condita*, *post Christum natum*, *occisus dictator*). Il est la tête du groupe, et le nom est son sujet : `nsubj:pass` si le participe est passif (*ab urbe condita*), `nsubj` s'il est actif ou déponent (*post Christum natum*), comme dans l'ablatif absolu ([ABS-2](phaenomena/ablativus-absolutus.md#regle)). Le groupe prend la relation qu'aurait le nom : `obl` sous une préposition, `nsubj` en sujet. |
| [PTC-4](phaenomena/participium.md#regle) | Un participe substantivé prend la relation de sa fonction (`obj`, `nsubj`…). Pour sa catégorie et son lemme, voir [SUB-1](phaenomena/substantiuum.md#regle). |
| [PTC-5](phaenomena/participium.md#regle) | Les participes sont `VERB`, sous le lemme du verbe. Il y a une exception : le participe lexicalisé que les sept tests formels de [LD-4](lemmatisatio/subordinata.md#4-regles) classent `ADJ` ([LJ-5](lemmatisatio/adiectiua.md)). Il est alors `ADJ`, sous son propre lemme. Au comparatif ou au superlatif (*doctior*), ou coordonné à un adjectif (*doctus et prudens*), un participe qui a une entrée d'adjectif au Vocabularium est `ADJ`. Hors de ces deux cas, seuls les participes-adjectifs `ADJ` par défaut de la liste fermée tirée du LASLA le sont (*doctus*, *notus*, *tacitus*, *apertus*, *paratus*, *sapiens*, *patiens*…) : la liste complète est donnée ci-dessous. Un participe substantivé relève de [SUB-1](phaenomena/substantiuum.md#regle) (PTC-4). |

### [Proposition relative](phaenomena/relativa.md#regle)

| Règle | Énoncé |
|---|---|
| [REL-1](phaenomena/relativa.md#regle) | Une relative qui a un antécédent dépend de lui en `acl:relcl`. Un démonstratif corrélatif (*is qui*, *id quod*) est un antécédent. |
| [REL-2](phaenomena/relativa.md#regle) | Une relative sans antécédent (relative « autonome ») prend la relation de sa fonction dans la phrase, suivie du sous-type `:relcl` : |
| [REL-3](phaenomena/relativa.md#regle) | Le pronom, le déterminant ou l'adverbe relatif garde sa fonction dans la relative (*quae* `obj` de *agitaui*). Le relatif est `PRON`. Le relatif déterminant (*quae res*, *quo die*) est `DET` `det` ([DET-3](phaenomena/determinans.md#regle)). |
| [REL-4](phaenomena/relativa.md#regle) | Un relatif de liaison commence une phrase de l'édition (*Quae cum ita sint…*, *Quibus rebus cognitis…*). Sa proposition est la racine de cette phrase, et le relatif garde sa fonction. |
| [REL-5](phaenomena/relativa.md#regle) | Une interrogative indirecte (*nescio quid dicas*) est `ccomp` (ou `csubj`). Ce n'est pas une relative. |

### [Complétive en *ut* et *ne*](phaenomena/ut-completiva.md#regle)

| Règle | Énoncé |
|---|---|
| [UT-1](phaenomena/ut-completiva.md#regle) | Une proposition en *ut*, *ne*, *ut non* ou *quominus* au subjonctif est `ccomp` du verbe dont elle est l'argument, ou `csubj` si elle est sujet, et `csubj:pass` si elle est sujet d'un verbe passif (*imperatum est ut*, *persuasum est ut*). *ut* / *ne* est `SCONJ` `mark`. Cela vaut pour les verbes de : |
| [UT-2](phaenomena/ut-completiva.md#regle) | Une proposition finale ou consécutive circonstancielle est `advcl`. Elle n'est requise par aucun verbe (*uenit ut uideret* ; *tanta uis fuit ut…*). |
| [UT-3](phaenomena/ut-completiva.md#regle) | Une proposition en *ut* qui complète un nom (*spes ut…*, *consilium ne…*) est `acl`. |

### [Adjectif prédicatif](phaenomena/praedicatiuum.md#regle)

| Règle | Énoncé |
|---|---|
| [PRD-1](phaenomena/praedicatiuum.md#regle) | Un adjectif, un nom ou un quantificateur employé comme prédicat secondaire (libre) dit l'état de son référent pendant l'action du verbe principal. Il dépend de ce verbe en `advcl:pred` : *laetus uenit*, *nudus asto*, *abeunt securi domum*, *quaestorem consul ornaram*, *quos omnes uicit*. Il ne dépend jamais du nom. |
| [PRD-2](phaenomena/praedicatiuum.md#regle) | L'attribut d'un verbe copulatif autre que *sum* (*fio*, *uideor*, *maneo*, *euado*, *nascor*, *appellor*, *dicor*) est obligatoire. Il dépend du verbe en `xcomp`. |
| [PRD-3](phaenomena/praedicatiuum.md#regle) | L'attribut de l'objet est `xcomp` ([OC-1](phaenomena/complementum-obiecti.md#regle)). |

### [Adjectif et participe substantivés](phaenomena/substantiuum.md#regle)

| Règle | Énoncé |
|---|---|
| [SUB-1](phaenomena/substantiuum.md#regle) | Un adjectif ou un participe employé comme nom est `NOUN`, sous le lemme du nom, si le Vocabularium a pour ce sens une entrée de nom ([LS-6](lemmatisatio/substantiua.md)). Une entrée tirée d'un simple renvoi du Lewis & Short suffit (*mălum, i, v. malus*). C'est le cas de *malum*, *bonum*, *fera*, *iussum*, *mandatum*, *natus* « fils », *amicus*, *uicinus*, *superi*. |
| [SUB-2](phaenomena/substantiuum.md#regle) | Sinon, il garde la catégorie (`ADJ`, `VERB` ou `DET`) et le lemme de l'adjectif ou du verbe. Il prend la relation de sa fonction (`nsubj`, `obj`, `obl`…) : *fortes fortuna adiuuat*, *mortales*, *omnia*. |
| [SUB-3](phaenomena/substantiuum.md#regle) | Les pluriels substantivés des quantifiants de [DET-1](phaenomena/determinans.md#regle) sont `DET`, sous le lemme du singulier, même quand le Lewis & Short ou le Vocabularium leur donne une entrée de nom (exception à SUB-1 et à [LS-3](lemmatisatio/substantiua.md)) : *omnes*, *omnia* ⇒ *omnis* ; *cuncti*, *cuncta* ⇒ *cunctus* ; *multi*, *multa* ⇒ *multus* ; *pauci*, *pauca* ⇒ *paucus* ; *ceteri*, *cetera* ⇒ *ceterus* ; *reliqui* ⇒ *reliquus* ; *plerique* ⇒ *plerusque* ; *nonnulli* ⇒ *nonnullus*. Ils ne sont jamais `NOUN`. Les homographes sans rapport de sens gardent leur entrée : *multa* « amende » (`NOUN`), *ceterum* « du reste », coordonnant `CCONJ` ([PAR-1](phaenomena/particulae.md#regle)). |

### [Génitif possessif : *eius*, *illius*](phaenomena/possessiuus.md#regle)

| Règle | Énoncé |
|---|---|
| [POS-1](phaenomena/possessiuus.md#regle) | Un génitif non accordé de *is*, *ille*, *hic*, *ipse* ou *idem* complément d'un nom est `nmod` : *pater eius*, *in synagoga eorum*, *patrimonium illius*. La catégorie reste `DET`, selon [DET-1](phaenomena/determinans.md#regle). |
| [POS-2](phaenomena/possessiuus.md#regle) | Un possessif (*meus*, *tuus*, *suus*, *noster*, *uester*) épithète d'un nom est `DET` `det` de ce nom. Attribut, il est la tête de la proposition, même s'il s'accorde avec le sujet ([DET-5](phaenomena/determinans.md#regle)) : *liber meus est* : *meus* tête, *liber* `nsubj`. |
| [POS-3](phaenomena/possessiuus.md#regle) | Un démonstratif accordé au génitif avec un nom au génitif (*huius rei*, *eius belli*) est `det`. |
| [POS-4](phaenomena/possessiuus.md#regle) | Un possessif employé seul (*suos*, *meis* : « les siens », « les miens ») garde son lemme (*suus*, *meus*) et sa catégorie (`DET`). Il prend la relation de sa fonction. |

### [Complément d'agent](phaenomena/agens.md#regle)

| Règle | Énoncé |
|---|---|
| [AG-1](phaenomena/agens.md#regle) | Le complément en *a/ab* + ablatif d'un verbe passif est `obl:agent` s'il désigne celui qui serait le sujet du verbe actif (*a me factum*, *a Caesare uictus*). *a/ab* est `case`. |
| [AG-2](phaenomena/agens.md#regle) | Le datif d'agent est `obl:agent`, avec l'adjectif verbal (*mihi faciendum est*) et avec le parfait passif (*mihi consilium captum est*). |
| [AG-3](phaenomena/agens.md#regle) | L'ablatif sans préposition d'une chose qui agit, cause ou moyen, est `obl`, même sous un passif : *uentis agitata*, *iugo premitur*, *fame interierunt*. |
| [AG-4](phaenomena/agens.md#regle) | L'origine après *natus*, *ortus* ou *genitus* (*Ioue natus*, *ab Hercule ortus*) est `obl`. L'éloignement ou la séparation en *a/ab* sous un passif (*a Sarmatis separatur*) est `obl` ou `obl:lmod` ([LT-1](phaenomena/loca-tempora.md#regle)). |

### [Comparaison : *quam* et ablatif de comparaison](phaenomena/comparatio.md#regle)

| Règle | Énoncé |
|---|---|
| [CMP-1](phaenomena/comparatio.md#regle) | *quam* est `SCONJ` `mark`. Il dépend du second terme de la comparaison. Il en va de même d'*atque* / *ac* après *alius*, *idem*, *aeque*, *par*, *similis*, *contra*. |
| [CMP-2](phaenomena/comparatio.md#regle) | Un second terme sans verbe est `obl:cmp`, qu'il soit un nominal (nom, pronom, adjectif substantivé) ou un groupe prépositionnel : *melior quam reditus*, *plus quam semel*. Il garde le cas qu'il aurait dans la proposition. Les mots qui en dépendent lui restent rattachés. Pas d'`orphan`. |
| [CMP-3](phaenomena/comparatio.md#regle) | Un second terme qui contient un verbe (fini, infinitif ou participe) est `advcl:cmp` : *maior quam putabam*. Il en va de même d'un second terme sans verbe qui garde deux constituants qui seraient chacun dépendants du verbe : *plus Caesar equitibus quam Pompeius peditibus ualebat* donne `advcl:cmp`, avec le premier reste promu et les autres en `orphan` ([ELL-1](phaenomena/ellipsis.md#regle)). |
| [CMP-4](phaenomena/comparatio.md#regle) | L'ablatif de comparaison (*bove latior*, *luce clarius*) est `obl:cmp` du comparatif. |
| [CMP-5](phaenomena/comparatio.md#regle) | Le second terme se rattache au mot qui porte le degré : |
| [CMP-6](phaenomena/comparatio.md#regle) | La mesure de la différence (*multo maior*, *paulo ante*, *eo magis*) est `obl` du comparatif. Elle n'est pas `obl:cmp`. |

### [Attribut de l'objet](phaenomena/complementum-obiecti.md#regle)

| Règle | Énoncé |
|---|---|
| [OC-1](phaenomena/complementum-obiecti.md#regle) | Avec les verbes qui signifient faire, rendre, élire, désigner, estimer, tenir pour, appeler, l'objet est `obj`. Le second accusatif, qui dit ce qu'est ou ce que devient l'objet, est `xcomp` du verbe. C'est le cas pour *facio*, *efficio*, *reddo*, *creo*, *declaro*, *eligo*, *puto*, *existimo*, *duco*, *iudico*, *habeo*, *appello*, *uoco*, *nomino*, *dico*, *praesto*, *praebeo*. Exemples : *consulem eum creant*, *te felicem puto*, *irritum facitis praeceptum*. |
| [OC-2](phaenomena/complementum-obiecti.md#regle) | L'attribut de l'objet n'est jamais `advcl:pred`, même avec *reddo*, *praesto* et *habeo*. |
| [OC-3](phaenomena/complementum-obiecti.md#regle) | Au passif, l'ancien objet est `nsubj:pass` et l'attribut est `xcomp` (*consul creatur*, *dicitur deus optimus*). |
| [OC-4](phaenomena/complementum-obiecti.md#regle) | Avec les verbes d'opinion : |
| [OC-5](phaenomena/complementum-obiecti.md#regle) | Un attribut introduit par *pro* ou *tamquam* (*pro hoste habere*) est encore `xcomp`. *pro* est son `case`. |

### [Lieu et temps](phaenomena/loca-tempora.md#regle)

| Règle | Énoncé |
|---|---|
| [LT-1](phaenomena/loca-tempora.md#regle) | Un complément de lieu au sens propre est `obl:lmod`, avec ou sans préposition : situation (*in Italia*), direction (*in urbem*, *Romam*, *domum*, *rus*), origine (*ex urbe*, *Roma*, *domo*), passage (*per agros*, *ea uia*). Le locatif (*Romae*, *domi*, *ruri*, *humi*) est aussi `obl:lmod`, avec `Case=Loc`. |
| [LT-2](phaenomena/loca-tempora.md#regle) | Un complément de temps est `obl:tmod`, avec ou sans préposition : date (*eo die*, *hieme*, *in tempore*), durée (*tres annos*, *per triennium*), délai (*paucis diebus*). |
| [LT-3](phaenomena/loca-tempora.md#regle) | Un adverbe de lieu (*ibi*, *hic*, *illuc*, *inde*, *ubi*) est `advmod:lmod`. Un adverbe de temps (*tum*, *nunc*, *iam*, *postea*, *semper*, *cotidie*) est `advmod:tmod`. Les listes sont fermées, voir la norme adnotationes-latinae. |
| [LT-4](phaenomena/loca-tempora.md#regle) | Un lieu figuré (*in eo errore*, *ex eo*, « de là » au sens de « par suite ») est `obl`, avec `LocFig=Yes` dans MISC. |
| [LT-5](phaenomena/loca-tempora.md#regle) | Ces sous-types s'appliquent aussi quand le lieu est exigé par le verbe (*eo Romam*, *habito Romae*, *uenio ex urbe*). La direction n'est jamais `obj`, même sans préposition. |
| [LT-6](phaenomena/loca-tempora.md#regle) | Un lieu ou un temps prédicat de *sum* est la tête de la proposition ([COP-1](phaenomena/copula.md#regle)). Il n'a donc pas de relation `obl`. |

### [Déterminants et pronoms : *hic*, *ille*, *is*, *omnis*](phaenomena/determinans.md#regle)

| Règle | Énoncé |
|---|---|
| [DET-1](phaenomena/determinans.md#regle) | Pour les lexèmes qui s'emploient aussi bien seuls qu'avec un nom, la catégorie dépend du lemme, non de l'emploi : ils sont `DET` dans les deux emplois. Seuls les mots de DET-3 font exception (*quis*, *qui*, *aliquis*, *quispiam*, *quidam*, *quisque*, *unusquisque*, *quilibet*, *quiuis*) : les autres interrogatifs, relatifs et indéfinis de la liste (*uter*, *qualis*, *quantus*, *quot*, *quicumque*) suivent DET-1. Ces lexèmes sont : |
| [DET-2](phaenomena/determinans.md#regle) | Les pronoms qui ne s'emploient que seuls sont `PRON` : *ego*, *tu*, *nos*, *uos*, *sui*, *quisquam* / *quicquam* (son déterminant est *ullus*), *nemo*, *nihil*. |
| [DET-3](phaenomena/determinans.md#regle) | L'interrogatif, le relatif et les indéfinis en *qu-* : *quis*, *qui*, *aliquis*, *quispiam*, *quidam*, *quisque*, *unusquisque*, *quilibet* et *quiuis*. La liste est fermée. Le paradigme de ces mots oppose une forme autonome à une forme déterminative : *quis* / *qui* (*uir*), *quid* / *quod* (*facinus*), *aliquis* / *aliqui*, *aliquid* / *aliquod*, *quippiam* / *quodpiam*, *quiddam* / *quoddam*, *quidque* / *quodque*, *quidlibet* / *quodlibet*, *quiduis* / *quoduis*. On les annote ainsi : |
| [DET-4](phaenomena/determinans.md#regle) | *unus* est `NUM` (`NumType=Card`), `nummod` avec un nom, quel que soit son sens (« un », « seul »). |
| [DET-5](phaenomena/determinans.md#regle) | Relation. Un `DET` épithète d'un nom en dépend en `det`. Un `DET` employé seul reçoit la relation de sa fonction : `nsubj`, `obj`, `obl`, `nmod`… Un `DET` attribut est la tête de la proposition ([COP-1](phaenomena/copula.md#regle)), même s'il s'accorde avec le sujet (*haec res mea est* : *mea* tête, *res* `nsubj`). |

### [Discours rapporté](phaenomena/oratio.md#regle)

| Règle | Énoncé |
|---|---|
| [OR-1](phaenomena/oratio.md#regle) | Le discours direct dépend du verbe de parole en `ccomp:reported`, quelle que soit la place du verbe : avant le discours, après lui ou en incise. Ce verbe peut être *inquam*, *aio*, *dico*, *respondeo*, *clamo*, *exclamo*, *for*, *interrogo*, etc. La tête du discours est le prédicat de sa première proposition. Si le discours n'a pas de verbe, c'est le reste promu selon [ELL-1](phaenomena/ellipsis.md#regle). Exemples : *Ante hos sex menses male, ait, dixisti mihi* (*dixisti* `ccomp:reported` de *ait*), *Melibeus ait : « Tu… habebis ? »*. |
| [OR-2](phaenomena/oratio.md#regle) | Avec un verbe de parole passif ou impersonnel (*dictum est*, *scriptum est*, *legitur*, *dicitur*), le discours direct est `csubj:reported`. |
| [OR-3](phaenomena/oratio.md#regle) | Le verbe de parole et la première phrase du discours forment un seul arbre, même si un deux-points les sépare. Les phrases suivantes du discours sont des arbres distincts, chacune avec sa racine. Une nouvelle incise (*inquit*) dans l'une d'elles la gouverne à son tour selon OR-1. Dans la première phrase, les propositions qui suivent la première se rattachent à elle selon [CO-1 et CO-5](phaenomena/coordinatio.md#regle). |
| [OR-4](phaenomena/oratio.md#regle) | Un verbe d'opinion, de demande ou de perception employé en parenthèse dépend du prédicat de la proposition en `parataxis:reporting`. C'est le cas de *credo*, *opinor*, *puto*, *quaeso*, *precor*, *obsecro*, *oro*, *spero*, *scio*, *uideo* quand ils ne régissent pas de proposition : *parce, precor*, *Perlege, deprecor, Fortuitorum Remedia*. |
| [OR-5](phaenomena/oratio.md#regle) | Un mot qui prépare le discours (*hoc*, *haec*, *sic*, *ita*) garde sa relation : `obj` pour *hoc*, `advmod` pour *sic*. Le discours reste `ccomp:reported` du verbe (*sic hoc respondit : « … »*). |
| [OR-6](phaenomena/oratio.md#regle) | Discours indirect : |
| [OR-7](phaenomena/oratio.md#regle) | Une citation employée comme un nom (*hoc ipsum « honeste, sapienter, iuste »*) reçoit la relation de sa fonction (`nsubj`, `obj`, `nmod`). *hoc* en est le `det`. Sa structure interne est gardée. |

### [Subordonnées circonstancielles](phaenomena/circumstantiales.md#regle)

| Règle | Énoncé |
|---|---|
| [CIR-1](phaenomena/circumstantiales.md#regle) | Une proposition circonstancielle dépend du prédicat qu'elle modifie en `advcl`, sans sous-type de sens. Ce prédicat peut être celui de la principale ou celui d'une autre subordonnée. Le subordonnant est `SCONJ` et dépend du prédicat de sa proposition en `mark`. Les seuls sous-types sont ceux des autres fiches : `advcl:cmp` ([CMP-3](phaenomena/comparatio.md#regle)), `advcl:abs` ([ABS-1](phaenomena/ablativus-absolutus.md#regle)), `advcl:pred` ([PRD-1](phaenomena/praedicatiuum.md#regle)), `advcl:relcl` ([REL-2](phaenomena/relativa.md#regle)). |
| [CIR-2](phaenomena/circumstantiales.md#regle) | Sont `SCONJ` : |
| [CIR-3](phaenomena/circumstantiales.md#regle) | Au sens de lieu, *ubi*, *unde*, *quo* et *qua* sont des adverbes relatifs, non des subordonnants. Ils sont `ADV`, avec la relation `advmod:lmod` dans leur propre proposition. Leur proposition est `acl:relcl` de l'antécédent (*locus ubi…*), ou `advcl:relcl` s'il n'y en a pas (*ubi me recondam* interrogatif : voir REL-5). Au sens de temps (« quand », « dès que »), *ubi* relève de CIR-2. |
| [CIR-4](phaenomena/circumstantiales.md#regle) | La place de la proposition n'y change rien : avant, après ou à l'intérieur de la principale, elle dépend du même prédicat. Un corrélatif de la principale dépend du prédicat principal, et la subordonnée ne se rattache pas à lui. Ces corrélatifs sont *tum*, *ita*, *sic*, *eo* (l'adverbe « pour cela », non l'ablatif de *is*), *ideo*, *idcirco*, *propterea* et *tamen*. Ils sont `advmod`, ou `advmod:tmod` pour *tum*. Dans *tum demum*, *demum* est `advmod:emph` de *tum* ([FOC-1](phaenomena/focus.md#regle)). |
| [CIR-5](phaenomena/circumstantiales.md#regle) | Subordonnants composés : |
| [CIR-6](phaenomena/circumstantiales.md#regle) | Une subordonnée sans verbe (*si quis*, *si forte*, *quamquam fessus*, *etsi iratus*, *nemo nisi Petrus*) prend pour tête le reste promu selon [ELL-1](phaenomena/ellipsis.md#regle). Ce reste est `advcl`, et le subordonnant est son `mark`. *nisi* « sauf », après une négation ou une interrogation (*non… nisi*, *nemo nisi*, *nihil nisi*), relève de cette règle : `advcl`, et non `advcl:cmp`, car ce n'est pas une comparaison de degré. |
| [CIR-7](phaenomena/circumstantiales.md#regle) | *quamquam*, *etsi* ou *tametsi* en tête d'une phrase indépendante, au sens de « et pourtant » (*quamquam quid loquor ?*), restent `SCONJ` `mark`. Leur proposition est la racine. |
| [CIR-8](phaenomena/circumstantiales.md#regle) | Deux subordonnées coordonnées : la seconde dépend de la première en `conj` ([CO-1](phaenomena/coordinatio.md#regle)). Chacune garde son propre subordonnant (*siue… siue*, *si… sin*). Un subordonnant qui n'est pas répété ne se rattache qu'au premier conjoint. |

### [Interrogation](phaenomena/interrogatio.md#regle)

| Règle | Énoncé |
|---|---|
| [INT-1](phaenomena/interrogatio.md#regle) | Une question directe n'a pas de structure propre. Sa racine est le prédicat, comme dans une phrase déclarative. Un pronom ou un déterminant interrogatif (*quis*, *quid*, *qui*, *uter*, *qualis*, *quantus*, *quot*) garde sa fonction dans la phrase : `nsubj`, `obj`, `obl`, `det`, `nmod`… Un adverbe interrogatif est `ADV` : |
| [INT-2](phaenomena/interrogatio.md#regle) | L'enclitique *-ne* est un token séparé de son hôte, dans un mot multi-tokens (*potesne* → *potes* + *ne*), comme *-que* ([CO-3](phaenomena/coordinatio.md#regle)). Son lemme est *ne*, il est `PART`, et il dépend du prédicat de sa proposition, non de son hôte. Il porte `discourse` dans une question directe, `mark` dans une question indirecte (INT-5). |
| [INT-3](phaenomena/interrogatio.md#regle) | Les particules interrogatives *num*, *nonne*, *numquid*, *ecquid*, *utrum* et *an* sont `PART`. Seul *an* qui relie deux membres est un coordonnant `CCONJ` (INT-4). Elles dépendent du prédicat de la proposition qu'elles mettent en question : |
| [INT-4](phaenomena/interrogatio.md#regle) | Question double (*utrum… an…*, *-ne… an…*, *… an…*) : le second membre est `conj` du premier ([CO-1](phaenomena/coordinatio.md#regle)), et *an* en est le coordonnant `CCONJ` `cc`. Il en va de même de *an* « ou » entre deux termes hors question (*duobus an tribus mensibus*). *utrum* ou *-ne* du premier membre restent `discourse` ou `mark` de ce membre. *an* est la particule `PART` `discourse` (ou `mark`) seulement quand il ouvre une question simple, sans premier membre dans la même phrase (*an amas ?*). *necne* « ou non » est le second membre réduit : il est `conj` du premier prédicat, selon [ELL-1](phaenomena/ellipsis.md#regle). *anne* et *annon* sont traités comme *an*, avec *-ne* et *non* séparés. |
| [INT-5](phaenomena/interrogatio.md#regle) | Une question indirecte est `ccomp` du verbe qui la régit. Elle est `csubj` si elle est sujet (*incertum est utrum…*), et `csubj:pass` après un verbe passif (*quaeritur utrum…*). La particule (*-ne*, *num*, *utrum*, *an*) ou *si* interrogatif est `mark` du prédicat de la question. Le pronom ou l'adverbe interrogatif n'est pas `mark` : il garde sa fonction (INT-1), et la proposition n'a alors pas de `mark`. Une question indirecte n'est jamais une relative ([REL-5](phaenomena/relativa.md#regle)). |
| [INT-6](phaenomena/interrogatio.md#regle) | *si* interrogatif (*quaero si*, *exspecto si*, *uide si*) et *ne* non enclitique de « pseudo-interrogative » (*uide ne*) sont `SCONJ` `mark`, comme ailleurs. Seule la relation de leur proposition change : `ccomp`, et non `advcl`. |
| [INT-7](phaenomena/interrogatio.md#regle) | *nescio quis*, *nescio quid*, *nescio qui* + nom, *nescio quomodo*, *nescio an* employés comme indéfinis, en tant que constituant d'une autre proposition et sans verbe propre (*grande nescio quid parat*, *nescio qua dulcedine*), forment une expression figée. *nescio* en est la tête : il prend la relation du constituant entier (`obj`, `det`, `advmod`…), et le mot interrogatif dépend de lui en `fixed`. Dès que l'interrogatif a son propre verbe (*nescio quid dicas*), on applique INT-5. |
| [INT-8](phaenomena/interrogatio.md#regle) | Une question sans verbe (*quid ?*, *quid tum ?*, *cur ?*, *quo mihi fortunam ?*) suit [SV-1](phaenomena/sine-verbo.md#regle) et [ELL-1](phaenomena/ellipsis.md#regle) : le reste promu est la racine. *quid ?* seul est un `PRON` racine. |
| [INT-9](phaenomena/interrogatio.md#regle) | Une exclamation (*quam magnus !*, *ut…!*, *qualis artifex pereo !*) se traite comme une question directe : *quam* et *ut* exclamatifs sont `ADV` `advmod` du mot qu'ils modifient, et *qualis* garde sa fonction. |

### [Négation](phaenomena/negatio.md#regle)

| Règle | Énoncé |
|---|---|
| [NEG-1](phaenomena/negatio.md#regle) | *non*, *haud* et l'adverbe *nē* (prohibitif, et premier élément de *ne… quidem*) sont `PART`, avec le trait `Polarity=Neg`, et dépendent du mot qu'ils nient en `advmod:neg`. |
| [NEG-2](phaenomena/negatio.md#regle) | Négation de proposition : quand la négation porte sur l'ensemble de la proposition, le négateur dépend du prédicat. C'est le verbe, ou le prédicat nominal dans une phrase à copule ([COP-1](phaenomena/copula.md#regle)). Ainsi, dans *in deo non sunt accidentia*, *non* dépend de *sunt*. Négation locale : quand la négation porte sur un seul constituant, le négateur dépend de ce constituant (*non magnum modum agri*, *non omnino*, *haud dubie*, *non uxor marito sed uxori maritus*). On ne déplace pas la négation selon le sens. Dans *non puto esse uenales*, la négation qui « monte » de l'infinitive reste sur *puto*, où elle est écrite. |
| [NEG-3](phaenomena/negatio.md#regle) | *nē* adverbe et *nē* conjonction sont deux mots, avec le même lemme *ne*. Dans une proposition indépendante ou principale de volonté (*ne feceris*, *ne timete*, *tu ne cede malis*), *ne* est l'adverbe `PART` `advmod:neg` du prédicat (NEG-1). Dans une proposition subordonnée qu'il introduit (*timeo ne*, *ne uideretur*), *ne* est `SCONJ` `mark` ([UT-1](phaenomena/ut-completiva.md#regle), [CIR-2](phaenomena/circumstantiales.md#regle)). L'enclitique *-ne* relève de [INT-2](phaenomena/interrogatio.md#regle). |
| [NEG-4](phaenomena/negatio.md#regle) | *ne… quidem* : *ne* (`PART` `advmod:neg`) et *quidem* (`PART` `discourse`) dépendent tous deux du mot qu'ils encadrent, qui est le mot mis en relief (*ne epistula quidem* : *epistula*). Si ce mot est le prédicat, ils dépendent du prédicat. *ne quidem* écrit en contact, sans mot entre les deux, est une expression figée : *quidem* dépend de *ne* en `fixed`, et *ne* dépend du mot mis en relief en `advmod:neg` (norme adnotationes-latinae). |
| [NEG-5](phaenomena/negatio.md#regle) | *nec*, *neque*, *neue* et *neu* sont `CCONJ` avec `Polarity=Neg`, et ne sont jamais découpés ([CO-3](phaenomena/coordinatio.md#regle)). Coordonnants, ils sont `cc` du conjoint qu'ils introduisent ([CO-2](phaenomena/coordinatio.md#regle)). *nec… nec* : chaque *nec* est `cc` de son conjoint, y compris le premier. *nec* au sens de « pas même » (= *ne… quidem*), sans conjoint, est `advmod:neg` du mot qu'il met en relief. |
| [NEG-6](phaenomena/negatio.md#regle) | Les mots négatifs gardent leur catégorie et leur fonction, avec le trait `PronType=Neg` : |
| [NEG-7](phaenomena/negatio.md#regle) | Une négation reste seule quand le reste de la proposition est sous-entendu : *an non ?*, *si non*, *uel non*, *non ego*. Le négateur est alors le reste promu selon [ELL-1](phaenomena/ellipsis.md#regle). Il prend la relation de la proposition absente (`conj`, `advcl`…), et ses éventuels autres restes en dépendent en `orphan`. *necne* relève de [INT-4](phaenomena/interrogatio.md#regle). |
| [NEG-8](phaenomena/negatio.md#regle) | Plusieurs négations dans une proposition (*non nihil*, *nemo non*, *non nescio*, *neque… non*) : chaque négateur reçoit sa propre analyse selon NEG-1 à NEG-6. On n'en fusionne aucun, même quand le sens est positif. |
| [NEG-9](phaenomena/negatio.md#regle) | *nolo* est un verbe (`VERB`) : *noli* + infinitif suit la règle des verbes de volonté (infinitif `xcomp`, [ACI-2](phaenomena/accusativus-cum-infinitivo.md#regle)). *caue* + subjonctif sans subordonnant (*caue facias*) : la proposition au subjonctif est `ccomp` de *caue*. *haud scio an* : *haud* nie *scio*, et *an* est `mark` de la question ([INT-5](phaenomena/interrogatio.md#regle)). |

### [Particules et connecteurs](phaenomena/particulae.md#regle)

| Règle | Énoncé |
|---|---|
| [PAR-1](phaenomena/particulae.md#regle) | Les coordonnants gardent leur analyse quand ils relient deux phrases : *et*, *-que*, *atque*, *ac*, *nec*, *neque*, *aut*, *uel*, *sed*, *at*, *ast*, *atqui*, *uerum* et *ceterum* (« mais », « du reste »). Ils sont `CCONJ` et dépendent en `cc` du prédicat de la proposition qu'ils introduisent ([CO-2](phaenomena/coordinatio.md#regle)). En tête de phrase, ce prédicat est la racine. |
| [PAR-2](phaenomena/particulae.md#regle) | Les connecteurs et les particules d'interaction sont `PART` et dépendent en `discourse` (PAR-3) : *nam*, *namque*, *enim*, *etenim*, *autem*, *igitur*, *itaque*, *ergo*, *quippe*, *nempe*, *quidem*, *equidem*, et *uero* connecteur. Ils ne sont jamais `cc` ni `advmod`. *uerum* « mais » est un coordonnant (PAR-1). Trois mots ont aussi un autre emploi : |
| [PAR-3](phaenomena/particulae.md#regle) | Un connecteur de phrase dépend du prédicat de la phrase qu'il relie à la précédente, c'est-à-dire du prédicat principal. Cela vaut même quand il est écrit en deuxième position dans une subordonnée initiale ou dans un constituant (*cum autem uenisset*, *si enim*, *in eo autem*). Dans une proposition coordonnée, il dépend du prédicat de ce conjoint. Dans une subordonnée placée après sa principale, il dépend du prédicat de la subordonnée. Dans une proposition sans verbe, il dépend de la tête promue ([ELL-1](phaenomena/ellipsis.md#regle)). |
| [PAR-4](phaenomena/particulae.md#regle) | Les adverbes de liaison sont `ADV` `advmod` du prédicat : *tamen*, *contra*, *nihilominus*, *porro*, *praeterea*, *proinde*, *item*, *itidem*, *ideo*, *idcirco*, *propterea*, *ita*, *sic*. Il en va de même des adverbes d'attitude : *certe*, *profecto*, *sane*, *scilicet* « naturellement », *uidelicet*, *fortasse*, *forsitan*, *immo*. Les adverbes de temps et de lieu suivent [LT-3](phaenomena/loca-tempora.md#regle) (*tum*, *deinde*, *postea* : `advmod:tmod`). |
| [PAR-5](phaenomena/particulae.md#regle) | Une reformulation introduite par *id est*, *hoc est*, *scilicet*, *uidelicet* ou *nempe* (« c'est-à-dire », « à savoir ») dépend de ce qu'elle reformule : en `appos` si elle est nominale, en `parataxis` si c'est une proposition. Le marqueur dépend de la reformulation. *scilicet* et *uidelicet* y sont `ADV` `advmod` ; *nempe* y est `PART` `discourse` (PAR-2). *id est* et *hoc est* forment une expression figée : *id* (ou *hoc*) en est la tête, *est* en dépend en `fixed`, et l'ensemble est `advmod`. |
| [PAR-6](phaenomena/particulae.md#regle) | Plusieurs particules dans une même phrase (*sed tamen*, *at enim*, *et quidem*, *nam et*) reçoivent chacune leur analyse et dépendent toutes du même prédicat. Elles ne dépendent pas les unes des autres. |
| [PAR-7](phaenomena/particulae.md#regle) | Particules (`PART`). Un mot invariable qui n'est ni préposition (`ADP`), ni coordonnant (`CCONJ`), ni subordonnant (`SCONJ`), ni interjection (`INTJ`) est `PART` s'il n'appartient pas au contenu de sa proposition : il a une place fixe (en tête, en deuxième position ou juste après sa portée), il ne porte jamais d'enclitique (*-ne*, *-que*), il ne forme jamais seul une réponse, et il ne peut être ni nié ni mis en question. Sinon il est `ADV` (*tamen*, *contra*, *ideo*, *certe*, *profecto*, *etiam*, *solum*). Cette règle n'ajoute aucun mot au-delà des listes fermées des fiches, qui sont, pour toute la norme : |

### [Prépositions](phaenomena/praepositiones.md#regle)

| Règle | Énoncé |
|---|---|
| [PRE-1](phaenomena/praepositiones.md#regle) | Une préposition est `ADP`, avec le trait `AdpType=Prep`. Elle dépend en `case` de la tête du groupe qu'elle régit, c'est-à-dire du nom, du pronom ou du mot substantivé, jamais d'un adjectif ou d'un déterminant de ce groupe. C'est la tête qui porte la relation du groupe. La place de la préposition n'y change rien : dans *magna cum laude*, *cum* est `case` de *laude* ; dans *qua de causa*, *de* est `case` de *causa*. |
| [PRE-2](phaenomena/praepositiones.md#regle) | Une postposition reçoit la même analyse, avec `AdpType=Post` : *tenus* (*Tauro tenus*), *uersus* (*Romam uersus*), et une préposition placée après son régime (*quem contra*, *his de rebus* restent `Prep`). *cum* soudé à un pronom (*mecum*, *tecum*, *secum*, *nobiscum*, *uobiscum*, *quocum*, *quacum*, *quibuscum*) forme un mot multi-tokens, comme les enclitiques ([CO-3](phaenomena/coordinatio.md#regle)) : *me* + *cum*. Le pronom porte la relation du groupe, et *cum* est son `case` (`AdpType=Post`). |
| [PRE-3](phaenomena/praepositiones.md#regle) | *causa*, *gratia* et *fine* / *fini* (« pour », « jusqu'à ») avec un génitif restent des `NOUN`. Ils prennent la relation du groupe, `obl` en général, et le génitif en dépend en `nmod` : *honoris causa*, *huius rei gratia*. *mea causa*, *tua gratia* : le possessif est `det` ([POS-2](phaenomena/possessiuus.md#regle)). *ergo* (+ génitif, « à cause de ») est `ADP` `case` (`AdpType=Post`). |
| [PRE-4](phaenomena/praepositiones.md#regle) | Le même mot peut être préposition ou adverbe : *ante*, *post*, *contra*, *circa*, *circum*, *prope*, *iuxta*, *supra*, *infra*, *intra*, *extra*, *ultra*, *citra*, *coram*, *pone*, *subter*, *super*, *propter*, *secundum*, *usque*. On tranche par l'emploi. S'il régit une forme casuelle, il est `ADP` `case`. Sinon il est `ADV`, avec la relation des adverbes : |
| [PRE-5](phaenomena/praepositiones.md#regle) | *usque* devant une préposition (*usque ad mortem*, *usque in finem*) est `ADV` `advmod` du nom régi par cette préposition. Devant un nom sans préposition (*usque Romam*), il relève de PRE-4 et il est `ADP` `case`. *usque quaque*, *usquequo*, *adusque* : voir la fiche des expressions figées. |
| [PRE-6](phaenomena/praepositiones.md#regle) | Une préposition devant un adverbe (*ex inde*, *de repente*, *a foris*, *in perpetuum*, *de improuiso*) dépend de ce mot en `case`. Le mot garde sa catégorie, et le groupe prend la relation du mot (`advmod`, `advmod:lmod`, `obl` pour un adjectif substantivé). Les adverbes écrits en un mot (*abhinc*, *deinde*, *interea*, *postea*, *quamobrem*) ne sont pas découpés. |
| [PRE-7](phaenomena/praepositiones.md#regle) | Une préposition qui régit un infinitif ou une proposition (*inter ualere et aegrotare*, *praeter quod*, *pro eo quod*) dépend de l'infinitif ou du pronom en `case`. Le groupe est `obl`, ou `advcl` si la tête est un verbe fini. Une préposition suivie de *quam* (*antequam*, *postquam*, *priusquam*) est un subordonnant composé ([CIR-5](phaenomena/circumstantiales.md#regle)), même écrit en deux mots. *post* devant un participe de date (*post traditam*) reste une préposition : `ADP` `case` du participe, et non `mark`. |
| [PRE-8](phaenomena/praepositiones.md#regle) | Deux prépositions coordonnées qui régissent un seul nom (*ante et post brumam*) : la première est `case` du nom, la seconde est `conj` de la première, et la conjonction est `cc` de la seconde. Une préposition non répétée devant des noms coordonnés (*in urbe et agris*) ne dépend que du premier conjoint ([CO-4](phaenomena/coordinatio.md#regle)). |

### [Groupe nominal](phaenomena/nomen.md#regle)

| Règle | Énoncé |
|---|---|
| [NOM-1](phaenomena/nomen.md#regle) | Tout dépendant nominal d'un nom est `nmod`, sans sous-type, quel que soit son sens. Cela vaut pour le génitif : possession, sujet, objet, partitif, qualité, définition, matière (*piscatores hominum*, *amor patriae*, *uir magni ingenii*, *urbs Romae*). Cela vaut aussi pour l'ablatif de qualité (*uir summa uirtute*), pour le datif adnominal et pour le groupe prépositionnel (*amor in patriam*, *liber de amicitia*). Les génitifs de *is*, *ille*, *hic* relèvent de [POS-1](phaenomena/possessiuus.md#regle) (`nmod`), les possessifs de [POS-2](phaenomena/possessiuus.md#regle) (`det`). |
| [NOM-2](phaenomena/nomen.md#regle) | Dans un groupe partitif, le mot de quantité est la tête : *multi militum*, *pars exercitus*, *nihil noui*, *quis nostrum*, *unus ex illis*, *duo milia passuum*, *satis pecuniae* ([OBQ-4](phaenomena/obliqui.md#regle)). Le génitif ou le groupe en *ex* / *de* est `nmod` de ce mot, et c'est ce mot qui porte la relation du groupe. Après un superlatif ou un adjectif (*fortissimi omnium*, *primus omnium*), le génitif partitif est `obl` de l'adjectif. |
| [NOM-3](phaenomena/nomen.md#regle) | Deux noms au même cas, qui désignent la même entité, sans conjonction ni copule, forment une apposition : *urbs Roma*, *Tarquinius rex*, *flumen Rhenus*, *Petrus apostolus*, *dominus Iesus*. Le premier est la tête, le second dépend de lui en `appos`, quel que soit l'ordre du nom commun et du nom propre. L'apposition détachée (*Chrysopolim cepere, urbem in Arabia*) est aussi `appos` du nom qu'elle reprend, même à distance. Le nom de lieu après *in loco*, *in uico*, *in fundo* (*in loco Padule*) est `appos`. |
| [NOM-4](phaenomena/nomen.md#regle) | Exceptions à NOM-3 : |
| [NOM-5](phaenomena/nomen.md#regle) | Un nom accordé avec un pronom personnel exprimé (*nos consules*, *ego Lemiso*, *uos philosophi*) suit la même alternative. S'il identifie le référent, il est `appos` du pronom. S'il est borné au temps de l'action (*nos consules perferemus*, « en tant que consuls »), il est `advcl:pred`. Avec un sujet non exprimé, le même test s'applique : le nom au nominatif est `nsubj` s'il identifie le référent (*philosophi sumus exorti*, *Themistocles ueni*), et `advcl:pred` s'il est borné au temps de l'action (*quaestorem consul ornaram*, [PRD-1](phaenomena/praedicatiuum.md#regle)). |
| [NOM-6](phaenomena/nomen.md#regle) | Un adverbe qui modifie un nom ou un groupe nominal (*non ita multi*, *circiter mille*, *paene omnes*, *sane pauci*) en dépend en `advmod`. Un adjectif est `amod`, un participe `acl` ([PTC-1](phaenomena/participium.md#regle)). |
| [NOM-7](phaenomena/nomen.md#regle) | Une apposition de proposition, c'est-à-dire un groupe nominal qui juge toute la proposition précédente (*rem non difficilem*, *id quod*), dépend du prédicat de cette proposition en `appos`. Une relative autonome dans ce rôle relève de [REL-2](phaenomena/relativa.md#regle). |

### [Vocatif et interjections](phaenomena/uocatiuus.md#regle)

| Règle | Énoncé |
|---|---|
| [VOC-1](phaenomena/uocatiuus.md#regle) | Un nom (ou un pronom, un adjectif substantivé) en apostrophe dépend en `vocative` du prédicat de la proposition à laquelle il est adressé. Cela vaut quelle que soit sa place : en tête, en incise ou à la fin. Si l'apostrophe est écrite à l'intérieur d'une subordonnée (*si uenies, Marce, gaudebo*), elle dépend quand même du prédicat principal, car elle s'adresse à toute la phrase. Dans un discours direct, ce prédicat principal est celui du discours, non celui du verbe de parole ([OR-1](phaenomena/oratio.md#regle)). Seule, sans proposition (*o Romani !*), elle est la racine. |
| [VOC-2](phaenomena/uocatiuus.md#regle) | Le nom en apostrophe porte `Case=Voc`, même quand sa forme se confond avec le nominatif (*patres conscripti*, *stulti*). Ses dépendants ont leur relation habituelle : *mea*, *bone* `amod` ou `det`, *adulescentum* `nmod`. Une seconde apostrophe adressée à la même personne (*mea dulcis Ipsitilla, meae deliciae*) est `appos` de la première ([NOM-3](phaenomena/nomen.md#regle)). Une apostrophe à une autre personne est un second `vocative`. |
| [VOC-3](phaenomena/uocatiuus.md#regle) | Les interjections sont `INTJ` : *o*, *heu*, *eheu*, *heus*, *eho*, *ecce*, *en*, *em*, *uae*, *pro*, *ehem*, *euge*, *eia*, *ei*, ainsi que les jurons *hercle*, *mehercule*, *pol*, *edepol*, *ecastor*. Une interjection dépend en `discourse` du prédicat de la phrase qu'elle précède ou qu'elle interrompt. *o* et *pro* devant une apostrophe ou une exclamation (*o nouercales manus*, *pro di immortales*, *o fortunatos*) dépendent du nom qui suit. Seule, une interjection est la racine. |
| [VOC-4](phaenomena/uocatiuus.md#regle) | *ecce* et *en* + nominatif ou accusatif (*ecce homo*, *en Priamus*, *ecce tibi*) : la phrase est une phrase sans verbe ([SV-1](phaenomena/sine-verbo.md#regle)). Le nom est la racine, et *ecce* en dépend en `discourse`. L'accusatif d'exclamation (*me miserum !*) est la racine, de même. |
| [VOC-5](phaenomena/uocatiuus.md#regle) | *uae*, *ei*, *heu* + datif (*uae uictis*, *ei mihi*) : l'interjection est la racine, et le datif en dépend en `obl`. S'il y a un verbe dans la phrase, l'interjection reste `discourse` du verbe et le datif `obl` du verbe. |
| [VOC-6](phaenomena/uocatiuus.md#regle) | Verbes employés comme interjections ou formules : |

### [Nombres](phaenomena/numeri.md#regle)

| Règle | Énoncé |
|---|---|
| [NUM-1](phaenomena/numeri.md#regle) | Les cardinaux (*unus* à *nongenti*, *mille* au singulier) sont `NUM`, avec le trait `NumType=Card`. Avec un nom, ils en dépendent en `nummod`. Employés seuls, ils prennent la relation de leur fonction (`nsubj`, `obj`, `obl`…). *unus* relève de [DET-4](phaenomena/determinans.md#regle). |
| [NUM-2](phaenomena/numeri.md#regle) | *milia* (pluriel) est un nom de nombre : `NUM` (`NumType=Card`), tête de son groupe. Le multiplicateur en dépend en `nummod` (*duo milia*), et la chose comptée, au génitif, en `nmod` ([NOM-2](phaenomena/nomen.md#regle)) : *duo milia passuum*. *mille* au singulier, accordé ou indéclinable, est `nummod` du nom (*mille passus*). |
| [NUM-3](phaenomena/numeri.md#regle) | Un nombre composé écrit en plusieurs mots est une unité. Sans conjonction (*uiginti tres*, *septuaginta duo*, *centum quinquaginta*), le premier mot est la tête et les suivants en dépendent en `flat`. Avec *et* (*tres et uiginti*), les nombres sont coordonnés : `conj` et `cc` ([CO-1](phaenomena/coordinatio.md#regle)). La tête du nombre porte la relation du groupe (`nummod` du nom compté, ou la fonction). |
| [NUM-4](phaenomena/numeri.md#regle) | Les ordinaux (*primus*, *secundus*… *millesimus*) sont `ADJ`, avec le trait `NumType=Ord`. Ils dépendent du nom en `amod`, ou prennent leur fonction quand ils sont seuls ([SUB-2](phaenomena/substantiuum.md#regle)) : *ad sextum dicendum*, *sextum* est `obl`. Un ordinal composé (*uicesimus sextus*) suit NUM-3 : le premier mot est la tête, les suivants sont `flat`. Les formes adverbiales *primum*, *primo*, *secundo*, *tertio*, *postremo* (« premièrement ») sont `ADV` `advmod`. |
| [NUM-5](phaenomena/numeri.md#regle) | Un chiffre romain est `NUM`, avec `NumForm=Roman`, et sa valeur dans MISC (`NumValue=10`). Employé comme cardinal (*milia passuum XX*), il est `nummod`. Employé comme ordinal (*legio X*, *anno XII*, *Kal. Ian. III*), il est `amod`, avec `NumType=Ord`. On prend l'ordinal quand le latin lirait un ordinal (*legio decima*, *anno duodecimo*). |
| [NUM-6](phaenomena/numeri.md#regle) | Les distributifs (*singuli*, *bini*, *terni*) sont `ADJ` avec `NumType=Dist`, et `amod` du nom. Les adverbes multiplicatifs (*semel*, *bis*, *ter*, *quater*, *decies*, *millies*) sont `ADV` avec `NumType=Mult`, et `advmod` du verbe ou du nombre qu'ils multiplient (*bis mille*). |
| [NUM-7](phaenomena/numeri.md#regle) | Un nombre dans une mesure garde sa règle, et la mesure prend la relation que lui donne la fiche concernée : âge (*annos natus uiginti* : *annos* `obl` de *natus*), distance (*duo milia passuum abest* : *milia* `obl`), prix (*denariis ducentis* : `obl:arg` des verbes d'achat, [OBQ-5](phaenomena/obliqui.md#regle)). |

### [Noms propres et abréviations](phaenomena/nomina.md#regle)

| Règle | Énoncé |
|---|---|
| [NP-1](phaenomena/nomina.md#regle) | Un nom propre composé de plusieurs noms propres au même cas, sans structure syntaxique interne, a pour tête son premier mot. Les mots suivants en dépendent en `flat:name`, et tous sont `PROPN`. C'est le cas du prénom, du gentilice et du surnom (*Gaius Iulius Caesar*, *Clodius Macer*, *Pontius Pilatus*) et du nom et surnom (*Simon Petrus*, *Iesus Christus*, *Ugolinus Bucciola*). La tête porte la relation du nom entier. |
| [NP-2](phaenomena/nomina.md#regle) | Un élément au génitif qui dit la filiation ou l'appartenance (*Dantes Alagherii*, *Hannibal Gisgonis*, *Caecilia Metelli*) n'est pas une partie du nom au même cas. Il est `nmod` du nom ([NOM-1](phaenomena/nomen.md#regle)). *filius*, *filia*, *uxor* dans *Marcus Marci filius* sont `appos` du nom ([NOM-3](phaenomena/nomen.md#regle)), et le génitif est `nmod` de *filius*. |
| [NP-3](phaenomena/nomina.md#regle) | Un nom propre qui a une structure interne garde cette structure, avec `PROPN` sur ses mots propres : *Forum Iulii* (*Iulii* `nmod`), *Aquae Sextiae* (*Sextiae* `amod`, `ADJ`), *Sanctus Petrus* (*Sanctus* `amod`). Un surnom écrit avec une majuscule par l'édition (*Alexander Magnus*, *Scipio Africanus*) est un `PROPN` `flat:name`. Un adjectif écrit en minuscule (*Alexander magnus*) est `amod`. |
| [NP-4](phaenomena/nomina.md#regle) | Un nom commun joint à un nom propre (*Pontio Pilato praesidi*, *Andrea clerico*, *rex Ptolemaeus*) relève de l'apposition ([NOM-3](phaenomena/nomen.md#regle)). Deux personnes nommées à la suite, avec ou sans conjonction (*Castorem Pollucemque*), sont coordonnées : `conj` ([CO-1](phaenomena/coordinatio.md#regle)). |
| [NP-5](phaenomena/nomina.md#regle) | Un mot abrégé (*M.*, *C.*, *Cn.*, *Kal.*, *Id.*, *Non.*, *a. d.*, *cos.*, *cap.*, *S.P.Q.R.*) garde dans FORM la forme écrite, point compris. Il reçoit le lemme, la catégorie et les traits du mot complet, plus `Abbr=Yes`, et la relation que recevrait ce mot. Un sigle de plusieurs mots écrit en un token (*S.P.Q.R.*) est un seul token `PROPN`, sans découpage. |
| [NP-6](phaenomena/nomina.md#regle) | Dates : |

### [Verbes impersonnels et réfléchi](phaenomena/impersonalia.md#regle)

| Règle | Énoncé |
|---|---|
| [IMP-1](phaenomena/impersonalia.md#regle) | La proposition qui accompagne un verbe impersonnel est son sujet : `csubj`. C'est le cas d'une infinitive, avec ou sans accusatif, d'une proposition en *ut*, *quod* ou *ne*, ou d'un subjonctif sans subordonnant. Les verbes concernés sont *oportet*, *licet*, *libet*, *decet*, *placet*, *constat*, *apparet*, *accidit*, *contingit*, *fit*, *sequitur*, *interest*, *refert*, et *necesse est* ou *opus est* ([ACI-1](phaenomena/accusativus-cum-infinitivo.md#regle), [UT-1](phaenomena/ut-completiva.md#regle)). Ainsi, dans *salvos sis licet*, *sis* est `csubj` de *licet*. |
| [IMP-2](phaenomena/impersonalia.md#regle) | L'accusatif qui accompagne *oportet* + infinitif (*te oportet ire*) est le sujet de l'infinitif (`nsubj` de *ire*), qui est `csubj` d'*oportet*. Le datif de *licet*, *libet*, *placet*, *expedit* (*licet mihi*) est `obl:arg` du verbe impersonnel ([OBQ-1](phaenomena/obliqui.md#regle)). Quand l'infinitif est *esse* avec un attribut (*licet mihi esse beato*), l'attribut est la tête de la proposition `csubj`, et *esse* en est le `cop` ([COP-1](phaenomena/copula.md#regle)). |
| [IMP-3](phaenomena/impersonalia.md#regle) | Verbes de sentiment (*pudet*, *piget*, *paenitet*, *taedet*, *miseret*) : |
| [IMP-4](phaenomena/impersonalia.md#regle) | *interest* et *refert* : la personne intéressée, au génitif (*aratoris interest*), ou le possessif à l'ablatif féminin (*mea*, *tua*, *sua*), est `obl:arg`, le possessif restant `DET`. La chose qui importe est `csubj` (proposition) ou `nsubj` (pronom neutre). |
| [IMP-5](phaenomena/impersonalia.md#regle) | Passif impersonnel (*pugnatum est*, *itur*, *uentum est*, *mihi persuasum est*, *dictum est*) : le participe est la tête, *est* est `aux:pass`, et il n'y a pas de sujet. Une proposition qui dépend du verbe (*dictum est quod…*, *persuasum est ut…*) est `csubj:pass`. Le datif exigé par le verbe est `obl:arg` ([OBQ-1](phaenomena/obliqui.md#regle) : *mihi persuasum est*). Le datif d'agent est `obl:agent` ([AG-2](phaenomena/agens.md#regle) : *mihi deliberatum est*), et le datif libre `obl` ([OBQ-3](phaenomena/obliqui.md#regle)). |
| [IMP-6](phaenomena/impersonalia.md#regle) | Les verbes météorologiques (*pluit*, *tonat*, *ningit*, *lucescit*, *uesperascit*) n'ont pas de sujet. On n'ajoute jamais de sujet explétif, et la relation `expl` n'est pas employée en latin. |
| [IMP-7](phaenomena/impersonalia.md#regle) | Le réfléchi *sui* / *sibi* / *se* est `PRON`, avec `Reflex=Yes`. Il prend toujours la relation de sa fonction : `obj` (*se torquet*), `obl:arg` (*sibi*, datif exigé), `obl` (*secum*, *inter se*), et `nsubj` dans une infinitive (*dixit se uenturum*, [ACI-1](phaenomena/accusativus-cum-infinitivo.md#regle)). Il n'est jamais `expl`, même quand le sens est moyen (*se mouere*, *se recipere*). *inter se* « mutuellement » est `obl`. Le possessif *suus* est `DET` avec `Reflex=Yes` ([POS-2](phaenomena/possessiuus.md#regle)). |

### [Double accusatif](phaenomena/accusatiuus-duplex.md#regle)

| Règle | Énoncé |
|---|---|
| [DA-1](phaenomena/accusatiuus-duplex.md#regle) | Avec les verbes d'enseignement et de demande (*doceo*, *edoceo*, *dedoceo*, *rogo*, *interrogo*, *oro*, *posco*, *reposco*, *flagito*, *postulo*, *celo*), la personne est `obj` : c'est l'accusatif qui devient sujet au passif (*doceor*, *rogatus sum*). La chose enseignée, demandée ou cachée est `obl:arg`, qu'elle soit un nom (*sapientiam*, *modium tritici*) ou un pronom neutre (*quicquam*, *hoc*, *id*). |
| [DA-2](phaenomena/accusatiuus-duplex.md#regle) | Avec *moneo*, *admoneo*, *hortor*, *cogo* et un pronom ou adjectif neutre (*hoc te moneo*, *id cogit*, *pauca te hortor*), la personne est `obj` et le neutre `obl:arg`, comme en DA-1. |
| [DA-3](phaenomena/accusatiuus-duplex.md#regle) | Avec les composés de *trans*, *circum*, *praeter* (*traduco*, *traicio*, *transporto*, *circumduco*, *transmitto*), l'objet déplacé est `obj`, et le lieu franchi ou contourné est `obl:lmod` ([LT-1](phaenomena/loca-tempora.md#regle), [LT-5](phaenomena/loca-tempora.md#regle)) : *milites flumen traducit*. |
| [DA-4](phaenomena/accusatiuus-duplex.md#regle) | Au passif, l'ancien objet est `nsubj:pass`, et l'accusatif conservé garde sa relation (`obl:arg` ou `obl:lmod`) : *rogatus sententiam*, *Rhenum traducti*. |
| [DA-5](phaenomena/accusatiuus-duplex.md#regle) | La chose peut être une proposition : une interrogative indirecte (*rogo te quid facias*) ou une proposition en *ut* (*rogo te ut uenias*). Elle est alors `ccomp` ([INT-5](phaenomena/interrogatio.md#regle), [UT-1](phaenomena/ut-completiva.md#regle)), et la personne reste `obj`. |
| [DA-6](phaenomena/accusatiuus-duplex.md#regle) | Ce n'est pas un double accusatif quand le second accusatif est l'attribut de l'objet (*eum consulem creant*, *me miserum facis*). Il relève de [OC-1](phaenomena/complementum-obiecti.md#regle) (`xcomp`), et les deux accusatifs deviennent nominatifs au passif. |

### [Complétives en *quod* et *quin*](phaenomena/quod-quin.md#regle)

| Règle | Énoncé |
|---|---|
| [QQ-1](phaenomena/quod-quin.md#regle) | Une proposition en *quod*, *quia* ou *quoniam* qui est l'objet du verbe est `ccomp`, et son subordonnant `SCONJ` `mark`. C'est le cas après les verbes de dire, savoir, voir (latin tardif : *dico quod*, *scio quia*), après *praetereo*, *mitto*, *omitto* (« je passe sur le fait que ») et après les verbes de sentiment et d'éloge ou de blâme (*gaudeo*, *doleo*, *laetor*, *miror*, *queror*, *laudo*, *accuso*, *gratulor*). |
| [QQ-2](phaenomena/quod-quin.md#regle) | Une proposition en *quod* qui est le sujet est `csubj` : *accedit quod*, *fit quod*, *bene accidit quod*, *apparet quod*, *constat quod*. Elle est `csubj:pass` après un verbe passif (*dicitur quod*, *non dicitur quod*). |
| [QQ-3](phaenomena/quod-quin.md#regle) | Une proposition en *quod* qui développe un pronom préparatoire ou un nom de fait (*hoc… quod*, *illud… quod*, *ex eo quod*, *in hoc quod*, *ea res quod*) dépend de ce pronom ou de ce nom en `acl`. Le pronom garde sa fonction : `nsubj`, `obj`, `obl`… Ainsi, dans *hoc leue est quod sum nocens*, *hoc* est `nsubj` de *leue*, et la proposition est `acl` de *hoc*. Cela vaut aussi pour les subordonnants composés de [CIR-5](phaenomena/circumstantiales.md#regle). |
| [QQ-4](phaenomena/quod-quin.md#regle) | *quod* causal (« parce que ») est `advcl` ([CIR-1](phaenomena/circumstantiales.md#regle)). *quod* de relation en tête de phrase (« quant au fait que » : *quod scribis…*) est aussi `advcl` du prédicat principal. *quod* en tête d'une phrase sans principale (*quod nihil… praedicatur*, titre ou thèse) a sa proposition pour racine. |
| [QQ-5](phaenomena/quod-quin.md#regle) | *quin* : |
| [QQ-6](phaenomena/quod-quin.md#regle) | *quod* relatif ou conjonction ? Si *quod* a une fonction dans sa proposition (sujet, objet), c'est le pronom relatif ([REL-3](phaenomena/relativa.md#regle)). Sinon c'est la conjonction `SCONJ`. |

### [Corrélatives et comparatives de manière](phaenomena/correlatiuae.md#regle)

| Règle | Énoncé |
|---|---|
| [COR-1](phaenomena/correlatiuae.md#regle) | Une proposition de manière ou de comparaison introduite par *ut*, *sicut*, *sicuti*, *uelut*, *ueluti*, *tamquam*, *quasi*, *quemadmodum*, *ceu*, *prout* est `advcl:cmp` du prédicat qu'elle modifie. Le subordonnant est `SCONJ` et dépend du prédicat de sa proposition en `mark`. Le prédicat qu'elle modifie peut aussi être un nom ou un adjectif prédicatif (*perfecti sicut pater*). |
| [COR-2](phaenomena/correlatiuae.md#regle) | Une comparative de manière sans verbe (*sicut oues*, *uelut umbra*, *tamquam hostis*, *ut consul*) suit [ELL-3](phaenomena/ellipsis.md#regle). Le reste promu est `advcl:cmp`, et le subordonnant est son `mark`. Ce n'est pas `obl:cmp` : seule la comparaison de degré à un terme ([CMP-2](phaenomena/comparatio.md#regle)) l'emploie. |
| [COR-3](phaenomena/correlatiuae.md#regle) | Un corrélatif de manière dans la principale (*ita*, *sic*, *item*, *proinde*, *perinde*, *eodem modo*) dépend du prédicat principal en `advmod` (ou `obl` s'il est nominal). La subordonnée dépend aussi de ce prédicat, et non du corrélatif ([CIR-4](phaenomena/circumstantiales.md#regle)). Cela vaut que la subordonnée précède (*sicut… sic*) ou suive (*ita… ut*). |
| [COR-4](phaenomena/correlatiuae.md#regle) | Comparaison d'égalité (*tam… quam*, *aeque… ac*, *non minus… quam*) : *tam* est `advmod` du mot qu'il gradue. La proposition ou le terme introduit par *quam* dépend de ce même mot ([CMP-5](phaenomena/comparatio.md#regle)), en `advcl:cmp` s'il contient un verbe et en `obl:cmp` s'il n'est qu'un terme ([CMP-2](phaenomena/comparatio.md#regle), [CMP-3](phaenomena/comparatio.md#regle)). |
| [COR-5](phaenomena/correlatiuae.md#regle) | *tam… quam* « aussi bien… que », sans mot gradué et entre deux termes de même fonction (*tam de casis quam de rebus*, *tam clerici quam laici*), est une coordination ([CO-6](phaenomena/coordinatio.md#regle)). Le second terme est `conj` du premier. *tam* et *quam* sont `CCONJ`, et chacun est `cc` du terme qu'il introduit. |
| [COR-6](phaenomena/correlatiuae.md#regle) | *tantus… quantus*, *talis… qualis*, *tot… quot*, *totiens… quotiens* : la proposition de *quantus*, *qualis*, *quot* ou *quotiens* est comparative. Elle est `advcl:cmp` du corrélatif, qui porte le degré ou la qualité ([CMP-5](phaenomena/comparatio.md#regle)). Le relatif garde sa fonction dans sa proposition ([REL-3](phaenomena/relativa.md#regle)). Le corrélatif garde la sienne : `det` d'un nom, attribut, `obj`… *tantus*, *talis*, *quantus* et *qualis* sont `DET` ([DET-1](phaenomena/determinans.md#regle)). Sans corrélatif (*qualis erat*, *quantum potest*), la proposition est `advcl:cmp` du prédicat qu'elle modifie. |
| [COR-7](phaenomena/correlatiuae.md#regle) | Comparaison proportionnelle (*quo… eo*, *quanto… tanto*) : *quo* et *quanto* sont la mesure de la différence dans leur proposition, en `obl` ([CMP-6](phaenomena/comparatio.md#regle)). Leur proposition est `advcl:cmp` du prédicat principal. *eo* (ablatif de *is*, `DET`) et *tanto* sont `obl` du comparatif de la principale. |
| [COR-8](phaenomena/correlatiuae.md#regle) | Une proposition consécutive annoncée par un corrélatif (*ita… ut*, *tam… ut*, *tantus… ut*, *adeo… ut*, *talis… ut*) n'est pas comparative. Elle est `advcl` du prédicat principal ([UT-2](phaenomena/ut-completiva.md#regle)), le corrélatif restant `advmod`, `amod` ou `det`. |
| [COR-9](phaenomena/correlatiuae.md#regle) | *quasi*, *tamquam* ou *uelut* au sens de « pour ainsi dire » ou « environ », sans comparaison reconstructible (*quasi quidam*, *quasi decem*), sont `ADV` `advmod` du mot qu'ils modifient. |

### [Dislocation, parenthèse, ponctuation et racine](phaenomena/extra.md#regle)

| Règle | Énoncé |
|---|---|
| [EX-1](phaenomena/extra.md#regle) | Un thème, c'est-à-dire un groupe nominal placé en tête, sans fonction marquée dans la proposition qui suit et souvent repris par un pronom (*cancer ater, is olet* ; nominatif suspendu), est `dislocated` du prédicat de cette proposition, sans sous-type. Le pronom de reprise garde sa fonction (*is* `nsubj`). |
| [EX-2](phaenomena/extra.md#regle) | Un constituant en tête qui porte une préposition ou un cas de complément (*de forma*, *quod ad me attinet*, *ceterum de…*) n'est pas un thème : il est `obl` (ou `advcl`) du prédicat principal. |
| [EX-3](phaenomena/extra.md#regle) | Une relative antéposée reprise par un mot de la principale n'est pas `dislocated` : |
| [EX-4](phaenomena/extra.md#regle) | Une queue, c'est-à-dire une précision ajoutée après la proposition et qui désigne le même référent qu'un de ses constituants (*hanc… sacram urnam Veneris* ; *pretium recepi, argento soledos dece*), est `appos` de ce constituant ([NOM-3](phaenomena/nomen.md#regle)), même si c'est un pronom. Elle n'est pas `dislocated`. Une queue introduite par *dico* (« je veux dire ») a *dico* pour tête, en `parataxis`. |
| [EX-5](phaenomena/extra.md#regle) | Une parenthèse, c'est-à-dire une phrase ou une proposition insérée sans lien grammatical (*balbi non sumus*, *nec quisquam alius affuit*), est `parataxis` du prédicat de la proposition hôte. Exceptions : |
| [EX-6](phaenomena/extra.md#regle) | Ponctuation (norme adnotationes-latinae) : chaque signe est `PUNCT`, de lemme sa forme, en `punct`, et n'a jamais de dépendant. On le rattache selon ces cas : |
| [EX-7](phaenomena/extra.md#regle) | Racine : chaque phrase a une seule racine, le prédicat de sa proposition principale. S'il y a plusieurs principales coordonnées, c'est le premier conjoint ([CO-1](phaenomena/coordinatio.md#regle)). Une phrase sans verbe suit [SV-1](phaenomena/sine-verbo.md#regle) à [SV-3](phaenomena/sine-verbo.md#regle). La phrase est délimitée par le point, le point d'interrogation et le point d'exclamation de l'édition. Le point-virgule et le deux-points ne la coupent pas ([OR-3](phaenomena/oratio.md#regle)). |
| [EX-8](phaenomena/extra.md#regle) | Lacunes et signes d'édition (*[--]*, *†*, *\*\*\**, *+*, *< >*) : `PUNCT` `punct`, rattachés selon EX-6. Un mot mutilé dont on ne peut pas dire la fonction est `X`, en `dep` du prédicat de sa proposition. C'est le seul emploi de `dep`. |
| [EX-9](phaenomena/extra.md#regle) | Répétition ou correction de copiste conservée par l'édition (dittographie, faux départ) : la forme abandonnée est `reparandum` de celle qui la remplace. Elle garde sa catégorie et n'a pas d'autre dépendant. |

### [Expressions figées et subordonnants composés](phaenomena/fixed.md#regle)

| Règle | Énoncé |
|---|---|
| [FIX-1](phaenomena/fixed.md#regle) | `fixed` ne s'emploie que pour une suite de mots contigus qui remplit le rôle d'un seul mot grammatical (adverbe, subordonnant, préposition, connecteur, interjection), dont on ne peut ni fléchir, ni modifier, ni séparer les éléments. Le premier mot est la tête : il prend la relation de toute l'expression, et chacun des suivants en dépend directement en `fixed`, sans autre dépendant. Chaque mot garde sa catégorie et son lemme. |
| [FIX-2](phaenomena/fixed.md#regle) | Liste fermée des expressions `fixed` : |
| [FIX-3](phaenomena/fixed.md#regle) | Ne sont pas `fixed` les suites dont un élément fléchit ou se laisse modifier. Elles reçoivent leur analyse ordinaire : |
| [FIX-4](phaenomena/fixed.md#regle) | *quod* devant *si*, *nisi*, *ubi*, *cum*, *ut* ou *utinam* en tête de phrase (*quod si…*, *quod ubi…*) est un connecteur. Il est `PART` (lemme *quod*) et dépend en `discourse` du prédicat principal ([PAR-3](phaenomena/particulae.md#regle)). Ce n'est ni un pronom ni un subordonnant, et il ne forme pas d'expression figée avec *si*. |
| [FIX-5](phaenomena/fixed.md#regle) | Formules des chartes : |

### [Supin](phaenomena/supinum.md#regle)

| Règle | Énoncé |
|---|---|
| [SUP-1](phaenomena/supinum.md#regle) | Le supin est `VERB`, avec le trait `VerbForm=Sup` et un cas : `Case=Acc` en *-um*, `Case=Abl` en *-u*. Son lemme est celui du verbe (*salutatum* → *saluto*). Ce n'est pas un `NOUN`. |
| [SUP-2](phaenomena/supinum.md#regle) | Le supin en *-um* après un verbe de mouvement ou qui implique un mouvement (*eo*, *uenio*, *mitto*, *proficiscor*, *uoco*, *do*) est `advcl` de ce verbe : c'est une proposition finale. Il n'est ni `obj`, ni `obl:lmod`, ni `ccomp`, ni `xcomp`. Ses compléments dépendent de lui (*rogatum auxilium* : *auxilium* `obj` de *rogatum*). |
| [SUP-3](phaenomena/supinum.md#regle) | Le supin en *-u* qui précise un adjectif ou une expression d'évaluation (*facilis*, *difficilis*, *mirabilis*, *incredibilis*, *dignus*, *horribilis*, *optimus*, *fas*, *nefas*, *opus est*) est `advcl` de cet adjectif ou de ce nom prédicat. Ce n'est ni `obl` ni `nmod`. |
| [SUP-4](phaenomena/supinum.md#regle) | Infinitif futur passif (*urbem captum iri*, *se occisum iri*) : *iri* est un `VERB` à l'infinitif, tête de la proposition, avec la relation de celle-ci (`ccomp` dans une infinitive, [ACI-1](phaenomena/accusativus-cum-infinitivo.md#regle)). Le supin en dépend en `advcl`, selon SUP-2. Le nom à l'accusatif (*urbem*) est l'`obj` du supin. Ce n'est pas le sujet de *iri*, qui est impersonnel. On n'emploie pas `aux` : seul *sum* est auxiliaire ([COP-3](phaenomena/copula.md#regle)). |
| [SUP-5](phaenomena/supinum.md#regle) | Une forme en *-u* ou *-um* qui a un déterminant, un adjectif, une préposition, ou une fonction de nom (sujet, objet d'un verbe qui n'est pas de mouvement, complément du nom) est le nom verbal de la quatrième déclinaison, `NOUN` sous son propre lemme : *auditu* dans *auditu percipere*, *maior natu*, *in conspectum*, *intellectu* « par l'intelligence ». |

### [Adverbes focalisants](phaenomena/focus.md#regle)

| Règle | Énoncé |
|---|---|
| [FOC-1](phaenomena/focus.md#regle) | Les particules d'emphase sont `advmod:emph` et dépendent du mot qui est leur portée. Cela vaut pour les additives et les scalaires (*etiam*, *quoque*, *et* et *uel* « aussi, même », *adeo* « même, justement »), les exclusives (*solum*, *tantum*, *modo*, *tantummodo*, *solummodo*, *dumtaxat*) et les particularisantes (*saltem*, *demum*, *praesertim*, *imprimis*). Si la portée est toute la proposition, ou le prédicat lui-même, elles dépendent du prédicat. |
| [FOC-2](phaenomena/focus.md#regle) | Catégories : |
| [FOC-3](phaenomena/focus.md#regle) | Portée et place. La particule dépend de la tête du constituant qui est sa portée, et sa place permet de le trouver. *quoque*, *solum*, *modo*, *demum*, *dumtaxat* et *adeo* suivent leur portée : ils dépendent de la tête du constituant qui les précède immédiatement. Après *atque*, *ac* ou *et*, *adeo* précède sa portée, le second conjoint, et dépend de sa tête (*hoc consilio atque adeo hac amentia*). *etiam*, *et*, *uel*, *saltem*, *praesertim* et *imprimis* précèdent leur portée : ils dépendent de la tête du constituant qui les suit immédiatement. *tantum*, *tantummodo* et *solummodo* n'ont pas de place fixe : ils dépendent de la tête de celui des deux constituants voisins que le sens oppose à d'autres (*locum tantum… mutarat* « il n'avait changé que le lieu » : *locum* ; *tantummodo gloriae auidus* « avide de gloire seulement » : *gloriae*). Si le sens ne permet pas de choisir, ils dépendent du constituant qui les précède, comme *solum*, et en tête de proposition de celui qui les suit. Si la portée est une proposition subordonnée (*etiam si*, *praesertim cum*), la particule dépend du prédicat de cette subordonnée. |
| [FOC-4](phaenomena/focus.md#regle) | Ne sont pas des particules d'emphase et gardent leur analyse ordinaire : |
| [FOC-5](phaenomena/focus.md#regle) | *non solum… sed etiam* et *non modo… sed etiam* : *solum*, *modo* et *etiam* sont `advmod:emph`, *non* est `advmod:neg`, et *sed* est `cc` ([CO-6](phaenomena/coordinatio.md#regle)). |

### [Lemmes et traits morphologiques](phaenomena/lemmata.md#regle)

| Règle | Énoncé |
|---|---|
| [LEM-1](phaenomena/lemmata.md#regle) | Référence. Le lemme est la graphie d'une entrée du Vocabularium d'adnotationes-latinae ([LX-1](lemmatisatio/principia.md)), qui réunit les vedettes du Lewis & Short, puis du Gaffiot et du Georges. Il est sans quantités, en minuscules sauf pour les noms propres, avec *v* et *j* consonantiques comme le Lewis & Short (*venio*, *jam*). La colonne MISC donne l'identifiant de l'entrée (`Lemme=`), l'article du Lewis & Short (`LS=`) ou à défaut du Gaffiot (`Gaffiot=`), et le lemme de la *Lemma Bank* LiLa (`LiLa=`). Un mot absent du Vocabularium suit [LX-8](lemmatisatio/principia.md). |
| [LEM-2](phaenomena/lemmata.md#regle) | Verbes : |
| [LEM-3](phaenomena/lemmata.md#regle) | Noms : |
| [LEM-4](phaenomena/lemmata.md#regle) | Adjectifs, pronoms et déterminants : |
| [LEM-5](phaenomena/lemmata.md#regle) | Lemmes normalisés : |
| [LEM-6](phaenomena/lemmata.md#regle) | Découpage et formes spéciales : |
| [LEM-7](phaenomena/lemmata.md#regle) | Traits (FEATS). On n'emploie que les traits suivants, avec ces valeurs : |
| [LEM-8](phaenomena/lemmata.md#regle) | Temps et aspect : |
| [LEM-9](phaenomena/lemmata.md#regle) | Les déponents ont `Voice=Pass` à toutes les formes de forme passive, et `Voice=Act` à leurs participes présent et futur et à leur gérondif. Cela suit la forme, comme le code `p` de la norme adnotationes-latinae. |

### [Propositions compléments de nom et d'adjectif](phaenomena/complementa.md#regle)

| Règle | Énoncé |
|---|---|
| [CN-1](phaenomena/complementa.md#regle) | Une proposition qui complète un nom est `acl` de ce nom, quel que soit son type. Cela vaut pour l'infinitive avec ou sans accusatif (*nuntium te quaestorem obtigisse*, *potestatem dare*, *tempus abeundi* relevant de [GER-4](phaenomena/gerundium-gerundivum.md#regle)), la proposition en *ut* ou *ne* (*spes ut*, *timor ne*), l'interrogative indirecte (*quaestio utrum*, *ratio pro quid*) et la proposition en *quod* ([QQ-3](phaenomena/quod-quin.md#regle)). Sa structure interne ne change pas : l'accusatif d'une infinitive reste son `nsubj` ([ACI-1](phaenomena/accusativus-cum-infinitivo.md#regle)). |
| [CN-2](phaenomena/complementa.md#regle) | Une proposition qui complète un adjectif dépend de lui : |
| [CN-3](phaenomena/complementa.md#regle) | Une relative sans antécédent qui complète un adjectif (*dignus qui imperet*, *indignos quos habeas*, *idoneus qui*) est `ccomp:relcl` de l'adjectif, selon [REL-2](phaenomena/relativa.md#regle). Le relatif garde sa fonction dans la relative ([REL-3](phaenomena/relativa.md#regle)). |
| [CN-4](phaenomena/complementa.md#regle) | Si le nom ou l'adjectif est le prédicat de *sum* (exprimé ou non) et que la proposition en est le sujet, la proposition est `csubj` du prédicat, et non `acl` ou `ccomp`. C'est le cas de *tempus est abire*, *mos est*, *necesse est*, *opus est*, *facile est*, *utile est*, *aequum est*, *fas est*, et de *mihi uiuere Christus est* ([IMP-1](phaenomena/impersonalia.md#regle), [COP-1](phaenomena/copula.md#regle)). Si l'adjectif prédicat a son propre sujet nominal (*paratus sum pugnare*), on revient à CN-2. |
| [CN-5](phaenomena/complementa.md#regle) | Une proposition qui complète un adverbe (*apte ad dicendum*, *satis ad uiuendum*) en dépend en `advcl`. Une comparative relève de [COR-1](phaenomena/correlatiuae.md#regle). |

### [Souhaits, injonctions et voix moyenne](phaenomena/modus.md#regle)

| Règle | Énoncé |
|---|---|
| [MOD-1](phaenomena/modus.md#regle) | *utinam* est `ADV` et dépend du prédicat de la proposition de souhait en `advmod`. Cette proposition est la racine. *o si* + subjonctif de souhait : *o* suit [VOC-3](phaenomena/uocatiuus.md#regle), *si* est `SCONJ` `mark` du prédicat, et la proposition reste la racine, comme une proposition indépendante introduite par un subordonnant ([CIR-7](phaenomena/circumstantiales.md#regle)). |
| [MOD-2](phaenomena/modus.md#regle) | *age*, *agite*, *agedum* devant un impératif ou un subjonctif d'exhortation sont `VERB` (lemme *ago*). Ils dépendent du prédicat de l'ordre en `discourse`, et non en `conj` ou `parataxis`. *sis* (« si tu veux ») et *sodes* employés comme formules de politesse sont `ADV` `discourse`. *amabo*, *quaeso*, *obsecro* et *precor* relèvent d'[OR-4](phaenomena/oratio.md#regle). |
| [MOD-3](phaenomena/modus.md#regle) | *fac*, *uide*, *caue*, *uelim*, *nolim*, *malim*, *uellem* + subjonctif sans subordonnant (*fac uenias*, *uelim scribas*, *uide sis*) : la proposition au subjonctif est `ccomp` du verbe de volonté ([NEG-9](phaenomena/negatio.md#regle) pour *caue*). Ce n'est pas une coordination. *noli* + infinitif relève de [ACI-2](phaenomena/accusativus-cum-infinitivo.md#regle). |
| [MOD-4](phaenomena/modus.md#regle) | L'infinitif de narration et l'infinitive d'exclamation (*me miserum esse !*) restent racines ([ACI-5](phaenomena/accusativus-cum-infinitivo.md#regle)). L'accusatif d'exclamation sans verbe (*me miserum !*) suit [SV-3](phaenomena/sine-verbo.md#regle). |
| [MOD-5](phaenomena/modus.md#regle) | Voix moyenne et intransitivation (*lauor*, *uertor*, *moueor*, *feror* « se précipiter », *exerceor*, *delector*) : le verbe garde `Voice=Pass`, et son sujet est `nsubj:pass`, puisque la forme est passive ([LEM-9](phaenomena/lemmata.md#regle)). Les déponents, eux, ont un sujet `nsubj` (norme adnotationes-latinae). Avec un verbe actif et *se* (*se mouet*), *se* est `obj` ([IMP-7](phaenomena/impersonalia.md#regle)). |
| [MOD-6](phaenomena/modus.md#regle) | Le subjonctif de souhait, d'exhortation, de délibération ou de possibilité dans une indépendante (*eamus*, *quid faciam ?*, *dicat aliquis*) n'a pas de structure propre. Le mode est porté par le trait `Mood=Sub`, et la proposition est la racine. |

### [Ordre des mots, hyperbate et tmèse](phaenomena/ordo.md#regle)

| Règle | Énoncé |
|---|---|
| [ORD-1](phaenomena/ordo.md#regle) | La place d'un mot ne change jamais sa relation. Un même constituant reçoit la même analyse quel que soit l'ordre (*Caesar uicit* / *uicit Caesar*). Seules les règles qui le disent expressément tiennent compte de la place. Elle sert à trouver le mot dont on dépend : portée des focalisants ([FOC-3](phaenomena/focus.md#regle)), prédicat d'un connecteur ([PAR-3](phaenomena/particulae.md#regle)) ou d'une interjection ([VOC-3](phaenomena/uocatiuus.md#regle)), ponctuation ([EX-6](phaenomena/extra.md#regle)). Elle sert aussi à choisir la tête entre des mots de même fonction : premier conjoint ([CO-1](phaenomena/coordinatio.md#regle), [ELL-2](phaenomena/ellipsis.md#regle)), premier nom ([NOM-3](phaenomena/nomen.md#regle), [NP-1](phaenomena/nomina.md#regle)), premier reste promu ([ELL-1](phaenomena/ellipsis.md#regle)), tête la plus proche ([GEN-4](phaenomena/principia.md#regle)). Dans aucun de ces cas la place ne change la relation. |
| [ORD-2](phaenomena/ordo.md#regle) | Hyperbate : un mot séparé de sa tête par d'autres mots dépend de sa tête grammaticale, quelle que soit la distance (*magnum* `amod` de *dolorem* dans *magnum nobis attulit dolorem*). Les arbres non projectifs sont permis. On ne rattache jamais un mot à un voisin pour éviter un croisement de branches, et on n'emploie pour cela ni `dep`, ni `orphan`, ni `reparandum`. |
| [ORD-3](phaenomena/ordo.md#regle) | Conjoint disjoint (*Gallos uicit et Belgas*) : le second conjoint dépend du premier en `conj`, et la conjonction du second conjoint en `cc` ([CO-1](phaenomena/coordinatio.md#regle), [CO-2](phaenomena/coordinatio.md#regle)), même si le verbe les sépare. |
| [ORD-4](phaenomena/ordo.md#regle) | Tmèse d'un verbe composé (*collo dare bracchia circum*, *inter enim iecta est*, *de me hortatur*) : on segmente selon le texte. Le préverbe isolé est `ADV`, lemmatisé sous sa forme (*circum*, *inter*, *de*), et dépend du verbe en `advmod`. Le verbe garde le lemme de sa forme écrite (*do*, *iacio*, *hortor*). Le préfixe intensif *per* séparé de son adjectif ou adverbe (*per mihi gratum*) est aussi `ADV` `advmod` de ce mot. |
| [ORD-5](phaenomena/ordo.md#regle) | *-cumque*, *-libet* et *-uis* séparés de leur pronom ou adverbe (*quae me cumque*, *qua te libet*) sont `PART`, lemmatisés *cumque*, *libet*, *uis*, et dépendent du pronom ou de l'adverbe en `fixed`. C'est la seule exception à l'exigence de contiguïté de [FIX-1](phaenomena/fixed.md#regle). |
| [ORD-6](phaenomena/ordo.md#regle) | Les enclitiques de deuxième position (*-que*, *-ue*, *-ne*, *enim*, *autem*, *uero*, *quidem*) dépendent selon leur fonction, et non de leur hôte : [CO-2](phaenomena/coordinatio.md#regle), [INT-2](phaenomena/interrogatio.md#regle), [PAR-3](phaenomena/particulae.md#regle), [FOC-4](phaenomena/focus.md#regle). |
