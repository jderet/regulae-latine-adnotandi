# Phénomènes

Chaque fiche commence par une section **Règle**. Elle donne l'analyse unique que propose ce site, avec des tests pour les cas douteux et ses fondements chez Pinkster, dans UD et dans les treebanks. Toutes les règles sont réunies sur la page [Règles](../regulae.md). La fiche suit ensuite le même plan :

1. **En bref** : un tableau qui donne, norme par norme, l'analyse du phénomène, des treebanks UD aux formats d'origine et à la norme adnotationes-latinae ;
2. **Points de divergence** : ce qui sépare réellement les normes, chiffres à l'appui ;
3. **Fréquences** : pour chaque treebank UD, les analyses les plus fréquentes du phénomène, comptées par le [script](../methode.md) ;
4. **Exemples** : une phrase par treebank, qui suit l'analyse la plus fréquente de ce treebank, avec l'arbre et les lignes CoNLL-U. Pour Perseus et PROIEL s'ajoute la même phrase dans son format d'origine.

## Fiches

| Fiche | Ce qui diverge |
|---|---|
| [Ambiguïté du texte : arbres alternatifs](ambiguitas.md) | une phrase à deux lectures (*hic puer currit*) : arbre de référence et arbres alternatifs dans un fichier compagnon |
| [Copule : *sum*](copula.md) | qui est tête, *sum* ou l'attribut ; *sum* dans la périphrase obligative |
| [Ablatif absolu](ablativus-absolutus.md) | `advcl:abs` ou `advcl` ; formules de datation |
| [Proposition infinitive](accusativus-cum-infinitivo.md) | `ccomp` ou `csubj` ; `xcomp` ou `ccomp` après *iubeo*, *sino* |
| [Gérondif et adjectif verbal](gerundium-gerundivum.md) | distinction morphologique ; préposition `case` ou `mark` |
| [Coordination par *-que*](coordinatio.md) | découpage ; rattachement à l'hôte ou à la tête du conjoint ; *neque* |
| [Dépendants partagés par des conjoints](coordinatio-communia.md) | objet commun à deux verbes ; perte d'information de l'arbre de base ; couche enrichie (CO-9) |
| [Proposition sans verbe](sine-verbo.md) | tête quand l'attribut est au datif, au génitif ou adverbe ; nœud vide de PROIEL, `ExD` du LDT |
| [Ellipse du verbe](ellipsis.md) | `orphan` ou nœud vide ; verbe absent du premier membre ; ellipse hors coordination |
| [Compléments régis](obliqui.md) | `obl:arg`, `obl` ou `obj` pour l'ablatif, le génitif et le datif régis ; `iobj` |
| [Participe](participium.md) | `acl` sur le nom ou `advcl` sur le verbe ; `amod`, `nmod` ; `advcl:pred` |
| [Relative](relativa.md) | `acl:relcl` ou `acl` ; relative sans antécédent avec ou sans `:relcl` ; relatif de liaison |
| [Complétive en *ut*](ut-completiva.md) | `ccomp` ou `advcl` après les verbes de demande, d'ordre et de crainte |
| [Adjectif prédicatif](praedicatiuum.md) | `advcl:pred` ou `xcomp` ; rattachement au verbe ou au nom |
| [Adjectif et participe substantivés](substantiuum.md) | NOUN sous le nom du dictionnaire, ou ADJ / VERB sous le mot d'origine |
| [Génitif possessif : *eius*, *illius*](possessiuus.md) | `det` ou `nmod` ; DET ou PRON ; lemme du possessif employé seul |
| [Complément d'agent](agens.md) | `obl:agent`, `obl` ou `obl:arg` ; ablatif d'une force ; datif d'agent |
| [Comparaison](comparatio.md) | second terme nominal `advcl:cmp` ou `obl:cmp` ; ablatif `obl:cmp` ou `obl` ; rattachement au verbe ou à l'adverbe ; *quam* tête dans PROIEL |
| [Attribut de l'objet](complementum-obiecti.md) | `xcomp` ou `advcl:pred` ; attribut ou infinitive sans *esse* |
| [Déterminants et pronoms](determinans.md) | `DET` fixe ou `PRON` selon l'emploi ; *is* `PRON` ; *multus*, *totus* `ADJ` dans PROIEL |
| [Discours rapporté](oratio.md) | discours `ccomp:reported` du verbe en toute position, ou verbe en incise `parataxis` ; discours hors de la phrase dans PROIEL |
| [Lieu et temps](loca-tempora.md) | `obl:lmod`, `obl:tmod` employés ou non ; accusatif de direction `obj`, `obl:arg` ou `obl:lmod` |
| [Emplois des cas et des constructions](usus.md) | couche facultative `Usus` en MISC ; aucun treebank UD ne note l'emploi ; étiquettes Harrington (Perseids) |
| [Subordonnées circonstancielles](circumstantiales.md) | *ubi* et *quando* `SCONJ` ou adverbes ; *nisi* « sauf » en `advcl:cmp` (PROIEL) ou `CCONJ` (LLCT) |
| [Interrogation](interrogatio.md) | *-ne* découpé ou soudé ; particules `PART` `discourse` ou `ADV` `advmod` ; *an* `cc`, `mark` ou `discourse` |
| [Négation](negatio.md) | `PART` `advmod:neg` ou `ADV` `advmod` ; négation locale ; *ne* prohibitif ; *nec* « pas même » |
| [Particules et connecteurs](particulae.md) | *igitur*, *ergo* `PART` `discourse` ; *uero* connecteur ou adverbe ; *tamen*, *at* ; rattachement après un subordonnant |
| [Prépositions](praepositiones.md) | *mecum* soudé ou découpé ; prépositions sans régime ; *usque ad* ; *causa* |
| [Groupe nominal](nomen.md) | apposition `appos`, `nmod` ou `flat` ; génitif des pronoms ; partitif |
| [Vocatif et interjections](uocatiuus.md) | *o* `PART` `advmod:emph` ou `INTJ` `discourse` ; *ecce* ; *uae* + datif |
| [Nombres](numeri.md) | nombres composés `flat`, `fixed` ou `compound` ; ordinaux `amod` ou `nmod` ; chiffres romains |
| [Noms propres et abréviations](nomina.md) | `flat:name`, `flat` ou `nmod` ; filiation ; `Abbr=Yes` ; dates |
| [Impersonnels et réfléchi](impersonalia.md) | *oportet* + infinitive `csubj`, `ccomp` ou `xcomp` ; passif impersonnel ; *se* |
| [Double accusatif](accusatiuus-duplex.md) | personne `iobj` ou `obj` ; deux `obj` (PROIEL) |
| [Complétives en quod et quin](quod-quin.md) | `advcl` ou argument ; *hoc… quod* `acl` ; *quin* `advcl:cmp` (UDante) |
| [Corrélatives et comparatives de manière](correlatiuae.md) | *sicut* `advcl` ou `advcl:cmp` ; *sicut* `ADV` (PROIEL) ; *tam… quam* |
| [Dislocation, parenthèse, ponctuation et racine](extra.md) | `dislocated` pour relatives reprises (PROIEL) ou précisions (LLCT) ; ponctuation |
| [Expressions figées](fixed.md) | `fixed` absent (Perseus, UDante) ou très étendu (LLCT) |
| [Supin](supinum.md) | supin `NOUN` (Perseus, ITTB) ; *-um* `ccomp` (PROIEL) ; *iri* `AUX` |
| [Adverbes focalisants](focus.md) | `advmod:emph`, `advmod` ou `discourse` (PROIEL) ; *et* « aussi » `CCONJ` |
| [Lemmes et traits](lemmata.md) | *se*/*sui*, *ac*/*atque*, v/j, `Voice` des déponents, `Tense` des participes |
| [Compléments de nom et d'adjectif](complementa.md) | infinitif sous un nom `acl`, `ccomp` (PROIEL) ou `xcomp` (LLCT) |
| [Souhaits, injonctions, voix moyenne](modus.md) | *age* `INTJ`, `conj` ou `discourse` ; *uide* + subjonctif `conj` |
| [Ordre des mots, hyperbate, tmèse](ordo.md) | *-cumque* séparé `mark` ou `case` |

## Couverture

Chaque chapitre de Pinkster est couvert par au moins une fiche et sa règle. La correspondance chapitre par chapitre se trouve sur la page [Couverture](../couverture.md).
