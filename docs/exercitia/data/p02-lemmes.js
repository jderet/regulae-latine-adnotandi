/* Partie 2 : lemmatisation. */
EXERCITIA.part({
  id: 'lemmes', num: 2, titre: 'Lemmes',
  resume: 'Graphie du lemme (v/j, préfixes), verbes, noms, adjectifs et degrés, pronoms, adverbes et mots invariables, segmentation, homonymes.',
  regles: ['LX-3', 'LX-6', 'LG-2…6', 'LV-1…11', 'LS-1…8', 'LJ-1…5', 'LP-1…8', 'LA-1…6', 'LI-2…4', 'SEG-1…5', 'LH-1…4', 'LR-1…2'],
  intro: `Le lemme est la **vedette du Vocabularium** d'adnotationes-latinae, c'est-à-dire, en pratique, celle du Lewis & Short (LX-1, LEM-1). Il s'écrit sans quantités, avec *v* et *j* consonantiques, et en minuscules sauf pour les noms propres et leurs adjectifs. Toutes les formes d'un même mot reçoivent le même lemme, formes supplétives et archaïques comprises (LX-6).

Dans ces exercices, **tape le lemme** : la graphie compte. Le texte des phrases écrit *u* pour la consonne (*uenit*) ; le lemme, lui, s'écrit *venio*.`,
  sections: [
    {
      titre: 'Graphie du lemme',
      lecon: `- **u/v, i/j** (LX-3, LG-2) : le lemme prend le *v* et le *j* consonantiques du Vocabularium : *uenit* → *venio*, *iam* → *jam*, *iuuenis* → *juvenis*, *Iouem* → *Juppiter*. Mais les voyelles restent *u* et *i* : *tuus*, *duo*, *fluo*.
- **Préfixes** (LG-3, LV-10) : assimilé ou non, le lemme suit la vedette du dictionnaire : *adfero* → *affero*, *conloco* → *colloco*, *inmitto* → *immitto*.
- ***exs-*** (LG-4) : *expecto* → *exspecto*, *existo* → *exsisto*.
- **Voyelles et consonnes** (LG-5, LG-6) : graphies médiévales ou variantes ramenées à la vedette : *celum* → *caelum*, *pena* → *poena*, *michi* → *ego*, *nichil* → *nihil*, *intelligo* → *intellego*, *litera* → *littera*, *cotidie* → *cottidie*.
- **Casse** (LX-3) : majuscule pour les noms propres et leurs adjectifs (*Roma*, *Romanus*), minuscule sinon.`,
      ex: [
        { s: 'nuntius nuntius NOUN 2 nsubj; uenit venio VERB 0 root', fr: 'Le messager arrive.', ask: [['lemme', 2]], e: '*v* consonantique dans le lemme (LX-3).', r: 'LX-3 LG-2' },
        { s: 'iam jam ADV 2 advmod:tmod; uenit venio VERB 0 root', fr: 'Il arrive déjà.', ask: [['lemme', 1]], e: '*i* consonantique à l\'initiale devant voyelle : *j* (LX-3).', r: 'LX-3 LG-2' },
        { s: 'Iouem Juppiter PROPN 2 obj; colunt colo VERB 0 root', fr: 'Ils honorent Jupiter.', ask: [['lemme', 1]], e: 'Toutes les formes du nom ont le même lemme, nominatif de sa déclinaison, avec majuscule et graphie du Vocabularium : *Juppiter* (LR-1, LR-2).', r: 'LR-1 LR-2 LS-1' },
        { s: 'seruus servus NOUN 3 nsubj; aquam aqua NOUN 3 obj; attulit affero VERB 0 root', fr: 'L\'esclave a apporté de l\'eau.', ask: [['lemme', 3], ['lemme', 1]], n: { 3: 'Parfait supplétif de *affero* (*attuli*) : même lemme que le présent (LX-6). Le préfixe suit la vedette du Lewis & Short : *affero*, et non *adfero* (LG-3).', 1: '*v* consonantique entre voyelles : *servus* (LX-3).' }, r: 'LX-6 LG-3 LV-3' },
        { s: 'Caesar Caesar PROPN 3 nsubj; castra castra NOUN 3 obj; conlocat colloco VERB 0 root', fr: 'César établit son camp.', ask: [['lemme', 3], ['lemme', 2]], n: { 3: 'Préfixe non assimilé dans le texte, assimilé dans la vedette : *colloco* (LG-3, LV-10).', 2: '*castra* « camp » est un *plurale tantum* qui a sa propre entrée : lemme *castra* (LS-3).' }, r: 'LG-3 LV-10 LS-3' },
        { s: 'amicum amicus NOUN 2 obj; expectat exspecto VERB 0 root', fr: 'Il attend son ami.', ask: [['lemme', 2]], e: '*exs-* / *ex-* : la vedette du Vocabularium est *exspecto* (LG-4).', r: 'LG-4' },
        { s: 'puer puer NOUN 2 nsubj; intelligit intellego VERB 0 root', fr: 'Le garçon comprend.', ask: [['lemme', 2]], e: '*e* / *i* : vedette du Vocabularium, *intellego* (LG-5).', r: 'LG-5' },
        { s: 'aues avis NOUN 3 nsubj; celum caelum NOUN 3 obj; petunt peto VERB 0 root', fr: 'Les oiseaux gagnent le ciel.', ask: [['lemme', 2]], e: 'Graphie médiévale *e* pour *ae* : lemme classique *caelum* (LG-5, LG-7).', r: 'LG-5 LG-7' },
        { s: 'michi ego PRON 2 obl:arg; placet placeo VERB 0 root', fr: 'Cela me plaît.', ask: [['lemme', 1]], e: '*michi* (graphie médiévale avec *ch*) est *mihi* : lemme *ego* (LG-6, LP-2).', r: 'LG-6 LP-2' },
        { s: 'nichil nihil PRON 2 obj; uidit video VERB 0 root', fr: 'Il n\'a rien vu.', ask: [['lemme', 1]], e: '*nichil* et *nil* ont pour lemme *nihil* (LG-6, LP-8).', r: 'LG-6 LP-8' },
        { s: 'literas littera NOUN 2 obj; scribit scribo VERB 0 root', fr: 'Il écrit une lettre.', ask: [['lemme', 1]], e: 'Consonne simple ou double : vedette *littera* (LG-6). *litterae* « missive » n\'a pas d\'entrée propre : lemme *littera* (LS-3).', r: 'LG-6 LS-3' },
        { t: 'tri', q: 'Le lemme est-il écrit correctement selon la norme ?', cats: ['correct', 'incorrect'], l: [['*uenio*', 1], ['*venio*', 0], ['*iuuenis*', 1], ['*tuus*', 0], ['*Iuppiter*', 1], ['*jam*', 0], ['*volo*', 0], ['*adfero*', 1], ['*exspecto*', 0], ['*caelum*', 0], ['*Roma*', 0], ['*roma*', 1]], e: '*v* et *j* consonantiques, voyelles *u* et *i* (*tuus*), vedette du dictionnaire pour les préfixes (*affero*), majuscule aux noms propres (LX-3).', r: 'LX-3 LG-2 LG-3' },
      ]
    },
    {
      titre: 'Verbes',
      lecon: `- Lemme : **1re personne du singulier de l'indicatif présent**, actif (*dico*), passif pour un **déponent** (*sequor*, *hortor*), actif pour un **semi-déponent** (*audeo*, *gaudeo*) (LV-1).
- Toutes les formes de « être » → ***sum*** (*fuit*, *esse*, *fore*, *futurus*). Les composés ont leur lemme : *possum*, *prosum*, *absum* (LV-2).
- Irréguliers : *tulit* → *fero* ; *sustulit* → *tollo* ; *fit*, *fieri* → ***fio*** ; mais *factus*, *factum est* → ***facio*** (LV-3, LV-4).
- **Formes non finies** (participes, gérondif, adjectif verbal, supin) → lemme du **verbe** (LV-5) : *amatus*, *amaturus*, *amandus* → *amo* ; *secutus* → *sequor*.
- Parfaits à sens de présent (LV-6) : *noui* → *nosco* ; *memini*, *odi* gardent leur forme ; *coepi* → *coepio*.
- Défectifs : *inquit* → *inquam*, *ait* → *aio*. Impersonnels : 3e personne pour *oportet*, *licet*, *libet*, *decet*, *paenitet*, *piget*, *pudet*, *taedet*, *interest*, *refert* ; 1re personne pour ceux qui ont aussi un emploi personnel (*pluit* → *pluo*, *accidit* → *accido*) (LV-1).
- Un passif garde le lemme actif (*amatur* → *amo*) (LV-8). Fréquentatifs et inchoatifs ont leur lemme (*dictito*, *calesco*) (LV-11).`,
      ex: [
        { s: 'canis canis NOUN 3 nsubj; dominum dominus NOUN 3 obj; sequitur sequor VERB 0 root', fr: 'Le chien suit son maître.', ask: [['lemme', 3]], e: 'Déponent : lemme à la forme passive, *sequor* (LV-1).', r: 'LV-1' },
        { s: 'Marcus Marcus PROPN 2 nsubj; ausus audeo VERB 0 root; est sum AUX 2 aux', fr: 'Marcus a osé.', ask: [['lemme', 2], ['lemme', 3]], n: { 2: 'Semi-déponent : lemme actif, *audeo* (LV-1).', 3: 'Toute forme de « être » : *sum* (LV-2).' }, r: 'LV-1 LV-2 COP-3' },
        { s: 'haec hic DET 3 nsubj; tibi tu PRON 3 obl:arg; proderit prosum VERB 0 root', fr: 'Cela te sera utile.', ask: [['lemme', 3]], e: 'Composé de *sum* : son propre lemme, *prosum* (LV-2). Le datif exigé est `obl:arg` (OBQ-1).', r: 'LV-2 OBQ-1' },
        { s: 'pater pater NOUN 3 nsubj; onus onus NOUN 3 obj; tulit fero VERB 0 root', fr: 'Le père a porté le fardeau.', ask: [['lemme', 3]], e: 'Parfait supplétif : même lemme que le présent, *fero* (LX-6, LV-3).', r: 'LX-6 LV-3' },
        { s: 'puer puer NOUN 3 nsubj; manum manus NOUN 3 obj; sustulit tollo VERB 0 root', fr: 'Le garçon a levé la main.', ask: [['lemme', 3]], e: '*sustuli* est le parfait de *tollo*, et non de *suffero* (LV-6).', r: 'LV-6 LV-3' },
        { s: 'Marcus Marcus PROPN 2 nsubj; fit fio VERB 0 root; consul consul NOUN 2 xcomp', fr: 'Marcus devient consul.', ask: [['lemme', 2]], e: 'Les formes de *fio* ont pour lemme *fio*, jamais *facio* (LV-4).', r: 'LV-4' },
        { s: 'pons pons NOUN 2 nsubj:pass; factus facio VERB 0 root; est sum AUX 2 aux:pass', fr: 'Le pont a été construit.', ask: [['lemme', 2]], e: 'Passif fait sur le radical de *facio* : lemme *facio* (LV-4, LV-5).', r: 'LV-4 LV-5' },
        { s: 'id is DET 3 nsubj; fieri fio VERB 3 xcomp; potest possum VERB 0 root', fr: 'Cela peut se faire.', ask: [['lemme', 2], ['lemme', 3]], n: { 2: '*fieri* n\'est jamais lemmatisé *facio* (LV-4).', 3: '*possum*, composé de *sum*, a son propre lemme (LV-2).' }, r: 'LV-4 LV-2' },
        { s: 'Marcus Marcus PROPN 3 nsubj; uiam via NOUN 3 obj; nouit nosco VERB 0 root', fr: 'Marcus connaît le chemin.', ask: [['lemme', 3]], e: 'Parfait à sens de présent : *noui* → *nosco* (LV-6).', r: 'LV-6' },
        { s: 'puer puer NOUN 3 nsubj; legere lego VERB 3 xcomp; coepit coepio VERB 0 root', fr: 'Le garçon a commencé à lire.', ask: [['lemme', 3]], e: 'Défectif : la vedette du Vocabularium (et du Lewis & Short) est *coepio* (LV-1, LV-6).', r: 'LV-1 LV-6' },
        { s: 'puer puer NOUN 2 nsubj:pass; amatur amo VERB 0 root; a ab ADP 4 case; patre pater NOUN 2 obl:agent', fr: 'L\'enfant est aimé de son père.', ask: [['lemme', 2], ['lemme', 3]], n: { 2: 'Un verbe actif au passif garde son lemme actif (LV-8).', 3: '*a* et *abs* ont pour lemme *ab* (LI-2, LEM-5).' }, r: 'LV-8 LI-2' },
        { s: 'Carthago Carthago PROPN 2 nsubj:pass; delenda deleo VERB 0 root; est sum AUX 2 aux:pass', fr: 'Carthage doit être détruite.', ask: [['lemme', 2]], e: 'L\'adjectif verbal a le lemme du verbe (LV-5, GER-1).', r: 'LV-5 GER-1' },
        { s: 'ueni venio VERB 2 ccomp:reported; inquit inquam VERB 0 root', fr: '« Viens », dit-il.', ask: [['lemme', 2]], e: 'Défectif : la vedette est *inquam* (LV-1). Le discours direct est `ccomp:reported` du verbe de parole, quelle que soit sa place (OR-1).', r: 'LV-1 OR-1' },
        { s: 'me ego PRON 2 obj; pudet pudet VERB 0 root', fr: 'J\'ai honte.', ask: [['lemme', 2]], e: '*pudet* est dans la liste des impersonnels cités à la 3e personne, comme *paenitet* (LV-1).', r: 'LV-1 IMP-3' },
        { s: 'te tu PRON 2 nsubj; ire eo VERB 3 csubj; oportet oportet VERB 0 root', fr: 'Il faut que tu partes.', ask: [['lemme', 3], ['lemme', 2]], n: { 3: 'Impersonnel dont la vedette est la 3e personne : *oportet* (LV-1).', 2: '*ire* est l\'infinitif de *eo* (LV-3).' }, r: 'LV-1 LV-3 IMP-1' },
        { s: 'pluit pluo VERB 0 root', fr: 'Il pleut.', ask: [['lemme', 1]], e: 'La vedette du Vocabularium est *pluo* (LV-1). Pas de sujet explétif (IMP-6).', r: 'LV-1 IMP-6' },
        { s: 'puer puer NOUN 2 nsubj; dictitat dictito VERB 0 root; haec hic DET 2 obj', fr: 'Le garçon répète sans cesse ces mots.', ask: [['lemme', 2]], e: 'Un fréquentatif a son propre lemme, distinct de *dico* et de *dicto* (LV-11).', r: 'LV-11' },
        { t: 'qcm', q: 'Quel est le lemme de *fore* (« devoir être ») ?', o: ['*sum*', '*fore*', '*fio*', '*futurus*'], a: 0, e: 'Toutes les formes de « être », *fore* et *futurus* compris, ont pour lemme *sum* (LV-2).', r: 'LV-2' },
        { t: 'qcm', q: 'Quel est le lemme de *odit* (« il hait ») ?', o: ['*odi*', '*odio*', '*odium*', '*odeo*'], a: 0, e: '*memini* et *odi* sont des défectifs dont la vedette est le parfait (LV-6).', r: 'LV-6' },
        { t: 'vf', q: '*amaturus est* reçoit deux lemmes : *amo* et *sum*.', a: true, e: 'Chaque mot d\'une périphrase garde son lemme (LV-9).', r: 'LV-9' },
        { t: 'vf', q: '*potest* (en un mot) a pour lemmes *potis* + *sum*.', a: false, e: '*potest* en un mot → *possum*. Seul *potis est* écrit en deux mots donne *potis* + *sum* (LV-9).', r: 'LV-9' },
      ]
    },
    {
      titre: 'Noms et adjectifs',
      lecon: `- **Nom** : nominatif singulier (*itinera* → *iter*, *uim* → *vis*, *bobus* → *bos*, *domo* → *domus*) (LS-1). Le génitif pluriel en *-um* (*deum*) garde le lemme du nom (*deus*).
- ***Pluralia tantum*** (LS-3) : lemme au pluriel quand il n'y a pas de singulier ou que le pluriel a une entrée propre : *arma*, *castra*, *insidiae*, *liberi* « enfants ». Mais *litterae* → *littera*, *copiae* → *copia* (une seule entrée).
- **Peuples** : singulier, *Germani* → *Germanus* (LS-4). Génitif en *-i* des noms en *-ius* : *consili* → *consilium* (LS-5). Diminutifs : leur lemme, *libellus* ≠ *liber* (LS-8).
- **Adjectif** : masculin nominatif singulier du positif (*acre* → *acer*, *ueteris* → *vetus*) (LJ-1).
- **Degrés** (LJ-3) : lemme du positif, même supplétif : *maior*, *maximus* → *magnus* ; *melior*, *optimus* → *bonus* ; *peior* → *malus* ; *minor* → *parvus* ; *plures*, *plurimus* → *multus* ; *summus*, *superior* → *superus*. Un comparatif sans positif est le lemme : *proximus* → *propior*, *intimus* → *interior*, *potissimus* → *potior*. Gardent leur lemme : *prior*, *primus*, *ulterior*, *ultimus*.
- Adjectif dérivé : son lemme (*humanus* ≠ *homo*) (LJ-4).`,
      ex: [
        { s: 'longa longus ADJ 2 amod; itinera iter NOUN 3 obj; fecerunt facio VERB 0 root', fr: 'Ils ont fait de longues marches.', ask: [['lemme', 2], ['lemme', 1]], e: 'Nominatif singulier pour le nom (*iter*), masculin singulier pour l\'adjectif (*longus*) (LS-1, LJ-1).', r: 'LS-1 LJ-1' },
        { s: 'domo domus NOUN 2 obl:lmod; exiit exeo VERB 0 root', fr: 'Il est sorti de la maison.', ask: [['lemme', 1], ['rel', 1, ['obl', 'obj', 'advmod:lmod']]], n: { 1: 'Lemme *domus*. L\'origine sans préposition est un lieu au sens propre : `obl:lmod` (LT-1).' }, r: 'LS-1 LT-1' },
        { s: 'Heluetii Helvetius PROPN 3 nsubj; fines finis NOUN 3 obj; reliquerunt relinquo VERB 0 root', fr: 'Les Helvètes quittèrent leur territoire.', ask: [['lemme', 1], ['lemme', 2]], n: { 1: 'Peuple : singulier *Helvetius*, avec *v* (LS-4, LX-3).', 2: '*fines* « territoire » → *finis* (LS-3).' }, r: 'LS-4 LS-3' },
        { s: 'arma arma NOUN 2 obj; capiunt capio VERB 0 root', fr: 'Ils prennent les armes.', ask: [['lemme', 1]], e: '*Plurale tantum* : lemme *arma* (LS-3).', r: 'LS-3' },
        { s: 'copiae copia NOUN 2 nsubj; uenerunt venio VERB 0 root', fr: 'Les troupes sont arrivées.', ask: [['lemme', 1]], e: '*copiae* « troupes » n\'a pas d\'entrée propre dans le Vocabularium : lemme *copia* (LS-3).', r: 'LS-3' },
        { s: 'consili consilium NOUN 2 obl:arg; plenus plenus ADJ 0 root', fr: 'Plein de sagesse.', ask: [['lemme', 1], ['rel', 1, ['nmod', 'obl', 'amod']]], n: { 1: 'Génitif en *-i* d\'un nom en *-ium* : lemme *consilium* (LS-5). Complément exigé par l\'adjectif *plenus* : `obl:arg` (OBQ-4).' }, r: 'LS-5 OBQ-4' },
        { s: 'libellum libellus NOUN 2 obj; legit lego VERB 0 root', fr: 'Il lit un petit livre.', ask: [['lemme', 1]], e: 'Diminutif : son propre lemme, *libellus*, et non *liber* (LS-8).', r: 'LS-8' },
        { s: 'optimus bonus ADJ 2 amod; ciuis civis NOUN 3 nsubj; uenit venio VERB 0 root', fr: 'Le meilleur citoyen vient.', ask: [['lemme', 1], ['lemme', 2]], n: { 1: 'Superlatif supplétif : *bonus* (LJ-3).', 2: '*v* consonantique : *civis* (LX-3).' }, r: 'LJ-3 LX-3' },
        { s: 'plurimi multus DET 2 nsubj; uenerunt venio VERB 0 root', fr: 'Un très grand nombre sont venus.', ask: [['lemme', 1]], e: '*plurimus* → *multus* (LJ-3). Comme *multus*, il est `DET` (DET-1) et, seul, prend la relation de sa fonction (DET-5).', r: 'LJ-3' },
        { s: 'in in ADP 3 case; summo superus ADJ 3 amod; monte mons NOUN 4 obl:lmod; stat sto VERB 0 root', fr: 'Il se tient au sommet de la montagne.', ask: [['lemme', 2]], e: '*summus* → *superus* (LJ-3).', r: 'LJ-3' },
        { s: 'proximo propior ADJ 2 amod; die dies NOUN 3 obl:tmod; uenit venio VERB 0 root', fr: 'Il vint le jour suivant.', ask: [['lemme', 1], ['rel', 2, ['obl', 'advmod:tmod', 'nmod']]], n: { 1: '*proximus* → *propior*, comparatif sans positif (LJ-3).', 2: 'Date sans préposition : `obl:tmod` (LT-2).' }, r: 'LJ-3 LT-2' },
        { s: 'primus primus ADJ 2 advcl:pred; uenit venio VERB 0 root', fr: 'Il arriva le premier.', ask: [['lemme', 1], ['rel', 1, ['nsubj', 'amod', 'advmod']]], n: { 1: '*primus* garde son lemme, faute de positif adjectif usuel (LJ-3, LN-2). Il dit l\'état du sujet pendant l\'action : prédicat secondaire, `advcl:pred` du verbe (PRD-1).' }, r: 'LJ-3 LN-2 PRD-1' },
        { s: 'acre acer ADJ 2 amod; bellum bellum NOUN 3 obj; gerunt gero VERB 0 root', fr: 'Ils mènent une guerre acharnée.', ask: [['lemme', 1]], e: 'Masculin nominatif singulier : *acer* (LJ-1).', r: 'LJ-1' },
        { t: 'tri', q: 'Lemme normatif de chaque forme : celui du positif, ou son propre lemme ?', cats: ['lemme du positif', 'son propre lemme'], l: [['*maximus*', 0], ['*primus*', 1], ['*melior*', 0], ['*prior*', 1], ['*minimus*', 0], ['*ultimus*', 1], ['*superior*', 0], ['*potior*', 1], ['*fortissimus*', 0]], e: 'Les degrés ont le lemme du positif, régulier ou supplétif. *prior*, *primus*, *ultimus*, *potior* n\'ont pas de positif adjectif usuel et gardent leur lemme (LJ-3).', r: 'LJ-3' },
      ]
    },
    {
      titre: 'Pronoms, adverbes, mots invariables',
      lecon: `- **Personnels** (LP-2) : *mihi*, *me* → *ego* ; *tibi*, *te* → *tu* ; *nobis* → ***nos*** ; *uobis* → ***vos*** (lemmes distincts de *ego* et *tu*) ; *se*, *sibi*, *sese* → ***sui***.
- **Relatif** → *qui* ; **interrogatif** et indéfini après *si* → *quis*, seul ou avec un nom (*quis homo ?*, *qui uir ?*) ; indéfini *aliquis*, seul ou avec un nom (*aliqua res*) (LP-5). *quicquam* → *quisquam*, *quidquid* → *quisquis* (LP-6).
- *nil* → *nihil* ; *ac* → *atque* ; *nec* → *neque* ; *e* → *ex* ; *a*, *abs* → *ab* ; *seu* → *sive* (LEM-5, LI-2).
- **Adverbes** : un adverbe dérivé a son lemme, jamais celui de l'adjectif (*fortiter*, *bene*) (LA-2). Ses degrés ont le lemme de l'adverbe au positif : *melius*, *optime* → *bene* ; *minus*, *minime* → *parum* ; *diutius* → *diu* ; *fortius* → *fortiter* (LA-4). Sans positif, le comparatif est le lemme : *magis*, *maxime* → *magis* ; *potius*, *potissimum* → *potius* ; *prius*.
- *itaque*, *namque*, *quoque* sont un seul mot, avec leur lemme (LI-4).`,
      ex: [
        { s: 'nobis nos PRON 2 obl:arg; persuasit persuadeo VERB 0 root', fr: 'Il nous a persuadés.', ask: [['lemme', 1]], e: '*nos* est un lemme distinct de *ego* (LP-2).', r: 'LP-2 OBQ-1' },
        { s: 'uir vir NOUN 5 nsubj; cuius qui PRON 3 nmod; filius filius NOUN 4 nsubj; uenit venio VERB 1 acl:relcl; adest adsum VERB 0 root', fr: 'L\'homme dont le fils est venu est là.', ask: [['lemme', 1]], e: 'Génitif du relatif : lemme *qui* (LP-3, LP-5).', r: 'LP-5' },
        { s: 'quid quis PRON 2 obj; uides video VERB 0 root', fr: 'Que vois-tu ?', ask: [['lemme', 1]], e: 'Interrogatif employé seul : *quis* (LP-5, LEM-5).', r: 'LP-5' },
        { s: 'nemo nemo PRON 3 nsubj; quicquam quisquam PRON 3 obj; uidit video VERB 0 root', fr: 'Personne n\'a rien vu.', ask: [['lemme', 2]], e: '*quicquam*, *quidquam* → *quisquam* (LP-6).', r: 'LP-6' },
        { s: 'quidquid quisquis PRON 2 obj; agis ago VERB 4 ccomp:relcl; bene bene ADV 4 advmod; agis ago VERB 0 root', fr: 'Tout ce que tu fais, tu le fais bien.', ask: [['lemme', 1]], e: '*quidquid*, *quicquid* → *quisquis* (LP-6).', r: 'LP-6' },
        { s: 'pater pater NOUN 4 nsubj; ac atque CCONJ 3 cc; mater mater NOUN 1 conj; ueniunt venio VERB 0 root', fr: 'Le père et la mère viennent.', ask: [['lemme', 2]], e: '*ac* → *atque* (LEM-5, LI-2).', r: 'LEM-5 LI-2' },
        { s: 'maxime magis ADV 2 advmod; timet timeo VERB 0 root', fr: 'Il craint surtout.', ask: [['lemme', 1]], e: '*magis*, *maxime* → *magis* : le comparatif n\'a pas de positif (LA-4, LEM-4).', r: 'LA-4' },
        { s: 'melius bene ADV 2 advmod; scribit scribo VERB 0 root', fr: 'Il écrit mieux.', ask: [['lemme', 1]], e: '*melius*, *optime* → *bene* (LA-4).', r: 'LA-4' },
        { s: 'fortiter fortiter ADV 2 advmod; pugnat pugno VERB 0 root', fr: 'Il combat vaillamment.', ask: [['lemme', 1]], e: 'Un adverbe dérivé a son propre lemme, jamais celui de l\'adjectif *fortis* (LA-2).', r: 'LA-2' },
        { s: 'fortius fortiter ADV 2 advmod; pugnat pugno VERB 0 root', fr: 'Il combat plus vaillamment.', ask: [['lemme', 1]], e: 'Degré régulier d\'un adverbe : lemme de l\'adverbe au positif, *fortiter* (LA-4).', r: 'LA-4' },
        { s: 'itaque itaque PART 2 discourse; abiit abeo VERB 0 root', fr: 'C\'est pourquoi il partit.', ask: [['lemme', 1]], e: '*itaque* est un mot, jamais lemmatisé *ita* (LI-4).', r: 'LI-4 PAR-2' },
        { t: 'qcm', q: 'Quel est le lemme de *seu* ?', o: ['*sive*', '*seu*', '*si*', '*ve*'], a: 0, e: '*seu* et *sive* forment un doublet : un seul lemme, *sive* (LI-2).', r: 'LI-2' },
        { t: 'qcm', q: 'Quel est le lemme de l\'adverbe *maxime* ?', o: ['*magis*', '*magnus*', '*maxime*', '*magnopere*'], a: 0, e: 'Liste fermée LA-4 : *magis*, *maxime* → *magis*. *magnopere* est un autre mot, soudure de *magno opere*. L\'adjectif *maximus* aurait pour lemme *magnus* (LJ-3).', r: 'LA-4 LJ-3' },
      ]
    },
    {
      titre: 'Segmentation',
      lecon: `- Les **enclitiques** *-que*, *-ue*, *-ne* sont des mots à part (mot multi-tokens) : *uirumque* → *uirum* + *que* (SEG-1, CO-3). Lemmes *que*, *ve*, *ne*.
- Ne sont **pas découpés** les mots dont la finale fait partie du lemme : *itaque*, *namque*, *atque*, *neque*, *quoque*, *quisque*, *uterque*, *ubique* (SEG-1).
- ***cum* postposé** : *mecum* → *me* + *cum*, *nobiscum* → *nobis* + *cum* (SEG-2). Mais *quamobrem*, *quare*, *postea* ne sont pas découpés.
- **Prodélision** : *certumst* → *certum* + *st* (lemme *sum*) (SEG-3).
- Formes contractées : *nostin* → *nosti* + *n* (lemmes *nosco* + *ne*) ; *sis* « si tu veux » n'est pas découpé (SEG-4).
- Soudures de l'édition qui ne sont pas des mots du Vocabularium : découpées (*idest* → *id* + *est*) (SEG-5).`,
      ex: [
        { t: 'tri', q: 'Ce mot doit-il être découpé en plusieurs tokens ?', cats: ['découpé', 'un seul token'], l: [['*populusque*', 0], ['*itaque*', 1], ['*mecum*', 0], ['*quoque*', 1], ['*potesne*', 0], ['*atque*', 1], ['*certumst*', 0], ['*quisque*', 1], ['*nobiscum*', 0], ['*quamobrem*', 1], ['*armaque*', 0], ['*neque*', 1]], e: 'On découpe les enclitiques ajoutés à un mot (*-que*, *-ne*, *cum* postposé, *-st*). On ne découpe pas un mot dont la finale appartient au lemme, ni un composé qui a son entrée (*quamobrem*) (SEG-1 à SEG-3).', r: 'SEG-1 SEG-2 SEG-3' },
        { s: 'senatus senatus NOUN 4 nsubj; populus populus NOUN 1 conj; ~que que CCONJ 2 cc; censet censeo VERB 0 root', fr: 'Le sénat et le peuple décident.', ask: [['lemme', 3], ['head', 3]], n: { 3: '*-que* est un token, lemme *que*, `cc` du conjoint qu\'il suit, *populus* (CO-2, CO-3).' }, r: 'SEG-1 CO-2 CO-3' },
        { s: 'me ego PRON 3 obl; ~cum cum ADP 1 case; uenit venio VERB 0 root', fr: 'Il vient avec moi.', ask: [['lemme', 2], ['upos', 2]], n: { 2: '*mecum* = *me* + *cum* ; *cum* est la préposition, `ADP` `case` du pronom (SEG-2, PRE-2).' }, r: 'SEG-2 PRE-2' },
        { s: 'certum certus ADJ 0 root; ~st sum AUX 1 cop', fr: 'C\'est certain.', ask: [['lemme', 2], ['rel', 2, ['aux', 'nsubj', 'fixed']]], n: { 2: 'Prodélision : *st* est une forme de *sum* (SEG-3, LV-2), ici copule.' }, r: 'SEG-3 LV-2 COP-1' },
        { s: 'potes possum VERB 0 root; ~ne ne PART 1 discourse; uenire venio VERB 1 xcomp', fr: 'Peux-tu venir ?', ask: [['lemme', 2], ['upos', 2]], n: { 2: '*-ne* interrogatif : token séparé, `PART`, lemme *ne* ; dans une question directe, `discourse` du prédicat (INT-2).' }, r: 'SEG-1 INT-2' },
        { t: 'vf', q: '*itaque* se segmente en *ita* + *que*.', a: false, e: '*itaque* est un mot, avec son lemme (SEG-1, LI-4). Perseus le lemmatise parfois *ita* : c\'est une erreur pour la norme.', r: 'SEG-1 LI-4' },
        { t: 'vf', q: 'Dans un mot multi-tokens comme *uirumque*, le texte garde une ligne pour la forme écrite (*4-5 uirumque*), puis une ligne par token.', a: true, e: 'C\'est la convention CoNLL-U des mots multi-tokens (CO-3).', r: 'CO-3' },
        { t: 'qcm', q: 'L\'édition imprime *idest*. Que fait-on ?', o: ['On découpe en *id* + *est* (lemmes *is* et *sum*)', 'On garde un token, lemme *idest*', 'On garde un token, lemme *id est*', 'On corrige le texte en *id est*'], a: 0, e: 'Une soudure qui n\'est pas un mot du Vocabularium est découpée, et chaque partie a son lemme (SEG-5). Le texte n\'est pas corrigé (GEN-2).', r: 'SEG-5 GEN-2' },
      ]
    },
    {
      titre: 'Homonymes et noms propres',
      lecon: `- Deux homonymes de même graphie gardent le **même LEMMA** ; seul l'identifiant (\`Lemme=\` en MISC) les distingue (LH-1). Quand les lemmes diffèrent, on départage d'abord par la **catégorie** (LH-2), puis par la **flexion** (LH-3), enfin par le **sens** (LH-4).
- Exemples : *uenit* « il vient » → *venio*, mais « il est vendu » → *veneo* (LV-7) ; *est* « il mange » → *edo* (LV-7) ; *suis* « du porc » → *sus* ; *uis* « tu veux » → *volo* ; *generis* → *genus* (sauf « gendre ») ; *hostium* avec *h* → *hostis* (LH-4, LG-10).
- **Noms propres** : majuscule, nominatif de leur propre déclinaison (LR-1, LR-2) : *Didonis* → *Dido* ; *Aenean* → *Aeneas*.`,
      ex: [
        { s: 'seruus servus NOUN 2 nsubj; uenit veneo VERB 0 root; magno magnus ADJ 2 obl', fr: 'L\'esclave est vendu cher.', ask: [['lemme', 2]], e: '« être vendu » : *veneo*, et non *venio* (LV-7, LH-4). Le prix est `obl` d\'un verbe de vente (OBQ-5).', r: 'LV-7 LH-4 OBQ-5' },
        { s: 'canis canis NOUN 3 nsubj; panem panis NOUN 3 obj; est edo VERB 0 root', fr: 'Le chien mange du pain.', ask: [['lemme', 3], ['upos', 3]], n: { 3: 'Avec un objet et un contexte de nourriture, *est* est une forme de *edo* « manger » (LV-7) : `VERB`, et non `AUX`.' }, r: 'LV-7 LH-4' },
        { s: 'caro caro NOUN 3 nsubj; suis sus NOUN 1 nmod; dura durus ADJ 0 root; est sum AUX 3 cop', fr: 'La viande de porc est dure.', ask: [['lemme', 2]], e: 'Ici « du porc » : catégorie `NOUN`, lemme *sus*, et non le possessif *suus* (LH-2, LH-4). Le génitif complément du nom est `nmod` (NOM-1).', r: 'LH-2 LH-4 NOM-1' },
        { s: 'quid quis PRON 2 obj; uis volo VERB 0 root', fr: 'Que veux-tu ?', ask: [['lemme', 2], ['upos', 2]], n: { 2: '*uis* « tu veux » : verbe, lemme *volo* (LH-2).' }, r: 'LH-2 LV-7' },
        { s: 'hostium hostis NOUN 2 nmod; impetus impetus NOUN 3 nsubj; fuit sum AUX 0 root', fr: 'Il y eut une attaque des ennemis.', ask: [['lemme', 1]], e: 'Avec *h*, *hostium* est le génitif pluriel de *hostis* (LG-10, LH-4).', r: 'LG-10 LH-4' },
        { s: 'regina regina NOUN 4 nsubj; Didonis Dido PROPN 3 nmod; urbem urbs NOUN 4 obj; uidit video VERB 0 root', fr: 'La reine vit la ville de Didon.', ask: [['lemme', 2]], e: 'Nom propre : nominatif de sa propre déclinaison, *Dido* (LR-2).', r: 'LR-2' },
        { s: 'Aenean Aeneas PROPN 2 obj; uidit video VERB 0 root', fr: 'Elle vit Énée.', ask: [['lemme', 1]], e: 'Flexion grecque, même lemme : *Aeneas* (LR-2, LS-9).', r: 'LR-2 LS-9' },
        { s: 'legatos legatus NOUN 2 obj; legare lego VERB 3 xcomp; statuit statuo VERB 0 root', fr: 'Il décida d\'envoyer des ambassadeurs.', ask: [['lemme', 2]], e: '*legare* (1re conj.) « déléguer » : *lego* 1 ; *legere* (3e) « lire » : *lego* 2. Les deux ont le LEMMA *lego* ; seul l\'identifiant `Lemme=` les distingue (LH-1, LV-7).', r: 'LH-1 LV-7' },
        { t: 'qcm', q: 'Deux homonymes ont la même graphie (*populus* « peuple » et *populus* « peuplier »). Que porte la colonne LEMMA ?', o: ['*populus* dans les deux cas ; l\'identifiant du Vocabularium (`Lemme=`) les distingue', '*populus1* et *populus2*', '*populus* et *populus_arbor*', 'le lemme du sens le plus fréquent'], a: 0, e: 'Le LEMMA est la graphie commune, sans numéro, selon UD. Le numéro et l\'identifiant vont en MISC (LH-1).', r: 'LH-1' },
        { t: 'qcm', q: 'Dans l\'ordre, quels critères départagent deux homonymes ?', o: ['catégorie, flexion, sens', 'sens, catégorie, flexion', 'fréquence, sens, flexion', 'flexion, fréquence, catégorie'], a: 0, e: 'LH-2 (catégorie), LH-3 (flexion), LH-4 (sens) ; en dernier recours, le plus bas numéro avec `Doute=homonyme` (LH-6).', r: 'LH-2 LH-3 LH-4 LH-6' },
      ]
    }
  ]
});
