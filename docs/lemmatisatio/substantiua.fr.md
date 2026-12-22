# Noms communs

## Règles

!!! abstract "Norme"
    **LS-1. Forme de citation.** Le lemme d'un nom est son nominatif singulier, dans la graphie du Vocabularium : *rosae* ⇒ *rosa*, *itinera* ⇒ *iter*, *vim* ⇒ *vis*, *Iovis* ⇒ *Juppiter* (nom propre, LR), *bobus* ⇒ *bos*, *domui*, *domo* ⇒ *domus*. Une forme de la 2e déclinaison en *-um* au génitif pluriel (*deum*, *liberum*, *nummum*) garde le lemme du nom (*deus*, *liberi*, *nummus*).

    **LS-2. Genre.** Un nom que le Vocabularium donne sous deux genres (*baculum* / *baculus*, *crocum* / *crocus*, *balteus* / *balteum*) a le lemme publié par le Vocabularium, quel que soit le genre de la forme (décision 81). Deux noms de sens différent que seul le genre distingue sont deux lemmes, départagés par LH-3 : *finis* reste un seul lemme (m. ou f.), mais *frons, frondis* f. « feuillage » ≠ *frons, frontis* f. « front » ; *mas*, *maris* « mâle » ≠ *mare*, *maris* « mer ».

    **LS-3. Pluralia tantum.** Un nom qui n'a que le pluriel, ou dont le pluriel a un sens propre que le Vocabularium traite en entrée distincte, a pour lemme le nominatif pluriel :

    - par exemple *arma*, *castra*, *divitiae*, *indutiae*, *insidiae*, *liberi* « enfants », *moenia*, *nuptiae*, *tenebrae*, *inferi*, *posteri*, *majores* « ancêtres » (LJ-6) ; avec majuscule, selon le Vocabularium : *Kalendae*, *Nonae*, *Idus*. *superi* prend une minuscule, comme *inferi* et *posteri* : c'est un nom commun, et le seul que le Vocabularium écrive avec une majuscule (`Lemme=` L068561) ;
    - *epulae* ⇒ *epulum* : le Vocabularium en fait une forme de genre-nombre d'*epulum*, et non une entrée propre ;
    - *litterae* « lettre, missive ; lettres » ⇒ *littera* : le Vocabularium n'a qu'une entrée *littera*, donc *littera*. *castra* ⇒ *castra* (entrée propre), *castrum* « fort » est un autre lemme. *copiae* « troupes » ⇒ *copia* (une entrée). *aedes* « maison » ⇒ *aedes* (même entrée). *fines* « territoire » ⇒ *finis*. *pauci* « le petit nombre » ⇒ *paucus* `DET`, malgré l'entrée de nom du Vocabularium, comme tous les pluriels des quantifiants ([SUB-3](../phaenomena/substantiuum.md#regle)). *opera* « travail » f. sg. ⇒ *opera* ; *opera* n. pl. ⇒ *opus*.

    Le critère est mécanique : le pluriel est le lemme **si et seulement si** le Vocabularium le publie au pluriel. Les tables du [lexique](lexicon/index.md) le disent pour chaque mot.

    **LS-4. Peuples et habitants.** Un nom de peuple a toujours pour lemme le singulier (décision 67), même quand le Vocabularium ne publie que le pluriel. On prend, dans cet ordre :

    1. le singulier de la liste des peuples d'adnotationes-latinae (`renvois.tsv`, type `peuple`, `garder = oui` : 577 peuples) : *Germani* ⇒ *Germanus*, *Helvetii* ⇒ *Helvetius*, *Belgae* ⇒ *Belga*, *Semnones* ⇒ *Semno*, *Aedui* ⇒ *Aeduus* ;
    2. sinon, le singulier que le Vocabularium publie dans une autre entrée, nom propre ou adjectif de même sens : *Athenienses* ⇒ *Atheniensis*, *Judaei* ⇒ *Judaeus*, *Cantabri* ⇒ *Cantaber*, *Aethiopes* ⇒ *Aethiops* ;
    3. sinon, le singulier régulier, d'après la finale, comme dans la liste : *-i* ⇒ *-us*, *-ae* ⇒ *-a*, *-ones* ⇒ *-o*, *-ates* ⇒ *-as*, *-ites* ⇒ *-is*, *-enses* ⇒ *-ensis*, *-ces* et *-ges* après voyelle ⇒ *-x* (*Abellani* ⇒ *Abellanus*, *Quirites* ⇒ *Quiris*, *Tolosates* ⇒ *Tolosas*).

    Un pluriel que rien ne ramène à un singulier garde sa forme (*Chalybes*). `Lemme=` est toujours celui de l'entrée du peuple (au pluriel). Une ville ou un lieu au pluriel (*Athenae*, *Veii*, *Thermopylae*) n'est pas un peuple : il suit LS-3. Un nom de peuple est un nom propre (`PROPN`, majuscule ; LR-1) ; s'il est `NOUN` dans un treebank (CIRCSE), on corrige l'UPOS, non le lemme.

    **LS-5. Noms en *-ius*, *-ium*.** Le génitif en *-i* (*consili*, *ingeni*) et le vocatif en *-i* (*fili*) ont le lemme en *-ius* / *-ium*.

    **LS-6. Noms issus d'adjectifs ou de participes.** Un adjectif ou un participe employé comme nom est `NOUN` sous un lemme de nom **si et seulement si** le Vocabularium a pour ce sens une entrée de nom ([SUB-1](../phaenomena/substantiuum.md#regle)) : *amicus*, *inimicus*, *vicinus*, *socius*, *familiaris*, *dextera*, *sinistra*, *bonum*, *malum*, *verum*, *factum*, *dictum*, *mandatum*, *legatus*, *praefectus*, *natus* « fils » (*natus* 2), *fera*, *superi*, *mortalis* 2, *juvenis* 2. Une liste fermée complète le Vocabularium, qui ne donne que l'adjectif ou le participe de quelques noms très courants : *senex*, *adulescens*, *veteranus*, *advena*, *accola*, *affinis*, *aemulus*, *amans* « amant », *ales* « oiseau », *bidens*, *caeles*, *armiger*, *decimanus*, *ministerialis*, *oriens*, *occidens*, *agens*, *accidens*, *instans*. Ils sont `NOUN` quand ils sont employés seuls, sous le même lemme et le même identifiant ; ils restent `ADJ` avec un nom (*senex miles*), au comparatif (*senior*) ou avec un génitif qui dépend du participe-adjectif (*amans patriae*). Sinon le mot garde la catégorie et le lemme de l'adjectif ou du verbe (*fortes*, *miseri*, *Romani* ⇒ LR-3). Les pluriels des quantifiants font exception : *omnes*, *omnia*, *multi*, *pauci*, *pauca*, *nonnulli*, *complures* ont une entrée de nom, mais sont `DET` sous le singulier ([SUB-3](../phaenomena/substantiuum.md#regle)).

    *Critère de la liste.* Le mot est nom, commun ou propre (*Oriens*), dans plus de la moitié de ses emplois, et au moins vingt fois, dans le LASLA et les six treebanks réunis. C'est le critère de la liste des participes-adjectifs (LD-4, test 6). Sans cette liste, *senex* serait adjectif et *juvenis* nom dans la même phrase. Pinkster parle du « nom *senex* » et tient *adulescens* pour un nom (I, § 11.1), *amans* et *sapiens* pour des participes devenus noms (§ 11.14).

    **LS-7. Noms verbaux.** Les noms d'action ou d'agent ont leur propre lemme (*lectio*, *lector*, *auditus*, *cursus*, *motus*). Une forme en *-u* / *-um* est le supin `VERB` sauf dans les cas de [SUP-5](../phaenomena/supinum.md#regle).

    **LS-8. Diminutifs et dérivés.** Un diminutif a son propre lemme (*puella* ≠ *puer*, *libellus* ≠ *liber*, *ocellus* ≠ *oculus*), même employé comme simple synonyme.

    **LS-9. Noms grecs.** Un nom grec latinisé a le lemme du Vocabularium (finale latine ou grecque selon la vedette : *rhombos* ⇒ *rhombus*, *atomos* ⇒ *atomum* ; *poesis*, *Musa*). Les formes à flexion grecque (*poesin*, *aera*, *Aenean*) ont le même lemme, avec `Variant=Greek` sur la forme seulement ([décision 49](../normes/adnotationes.md)). Un mot écrit en alphabet grec relève de LE-1.

    **LS-10. Noms indéclinables.** Un nom indéclinable a sa forme pour lemme : *fas*, *nefas*, *instar*, *pondo*, *nihil* (LP-8, mais `PRON`). *sponte* n'est pas indéclinable : c'est l'ablatif d'un nom défectif dont on a aussi *spontis* (*suae spontis*). Son lemme est donc le nominatif *spons*, comme *vicem*, *vices* ⇒ *vicis* ; le Vocabularium publie *sponte*, d'où `Lemme=` L066470. *sponte* est toujours `NOUN`, `obl` du verbe, avec ou sans possessif (*sua sponte* : *sua* `det`) : Pinkster y lit *suus* au sens de *proprius*, qui le remplace en latin tardif (*sponte propria*, I, § 11.30) ; *mane* n'est pas un nom, mais un adverbe (« *the indeclinable adverb mane* », I, § 3.4), même modifié (*mane nouum*) : `ADV` `advmod:tmod` ; les noms hébreux de la Vulgate (*manna*, *pascha*, *sabbatum*) ⇒ vedette du Vocabularium, sinon LE-2.

## Tests

1. **Pluriel ou singulier ?** Le lemme est au pluriel seulement si le Vocabularium publie l'entrée au pluriel. On ne juge pas sur le sens.
2. **Nom ou adjectif ?** Il faut une entrée de nom dans le Vocabularium pour le sens du passage. Un emploi substantivé occasionnel garde le lemme de l'adjectif. Pour *senex* et les autres mots de la liste de LS-6, employé seul ⇒ `NOUN`, avec un nom ⇒ `ADJ`.

## Par rapport aux treebanks

| Forme | CIRCSE | Perseus | PROIEL | ITTB | LLCT | UDante | Norme |
|---|---|---|---|---|---|---|---|
| *castra* | *castra* | *castrum* | *castra* | — | — | *castra* | *castra* |
| *litteras* | — | *littera* | *littera* | *littera* | — | *litterae* | *littera* |
| *Germani* | *germanus* | — | *Germani* | — | *Germanus* | — | *Germanus* |
| *sponte* | *spons* | *sponte* | *spons* | *spons* | — | *spons* | *spons* |
| *loca* | *locus* | *locum* | *locus* | *locus* | *locum* | — | *locus* |
| *mundi* | *mundus* | *mundum* | *mundus* | *mundus* | *mundus* | *mundus* | *mundus* |
| *hostium* | *hostis* | *hostis* | *hostis* | — | — | *ostium* | *hostis* (sens) |
