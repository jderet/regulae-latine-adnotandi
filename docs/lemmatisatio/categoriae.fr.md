# Catégorie des mots invariables dans les treebanks

Ces tableaux donnent, pour chaque treebank latin d'UD 2.18, l'UPOS qu'il attribue aux connecteurs, particules et adverbes de phrase (*ergo*, *quippe*, *uero*, *ceterum*, *an*…). Les occurrences sont comptées par lemme, sur les fichiers train, dev et test réunis, et la graphie est ramenée à *u* et *i* (*vero* ⇒ *uero*). Chaque case donne le pourcentage de chaque UPOS (les parts inférieures à 1 % sont omises) puis, entre parenthèses, le nombre d'occurrences. Un tiret signifie que le mot est absent du treebank. Les tableaux sont recalculés par `scripts/lemmatisatio.py`.

Aucun article ne présente ni ne justifie la catégorie de ces mots : les guides d'annotation (Bamman et al. 2007 pour le LDT, Haug 2010 pour PROIEL) traitent leur fonction (`AuxY`, `AuxZ`), et l'harmonisation de Gamba et Zeman (2023) porte sur les relations et les traits. La norme du projet est fixée dans [Particules et connecteurs](../phaenomena/particulae.md), [Interrogation](../phaenomena/interrogatio.md) et [Négation](../phaenomena/negatio.md).

## 1. Connecteurs, particules, adverbes de phrase

--8<-- "lemmatisatio-categoriae-particulae.fr.md"

## 2. Interrogatifs

--8<-- "lemmatisatio-categoriae-interrogatiua.fr.md"

## 3. *ne* selon l'emploi

Les treebanks donnent le même lemme *ne* à la conjonction, à la négation et à l'enclitique interrogatif. Les occurrences sont donc réparties d'après la structure, dans cet ordre :

- **enclitique** : *ne* est le second élément d'un token multi-mots (*non-ne*, *est-ne*) ;
- ***ne-c*, *ne-que*** : *ne* est le premier élément d'un token multi-mots, ou il est suivi de *c* ou *que* (découpage de *nec*, *neque*) ;
- ***ne… quidem*** : *quidem* figure dans les cinq tokens suivants ;
- **conjonction** : la relation est `mark` (*ne* final ou de crainte) ;
- **prohibitif et autres** : le reste (*ne metue*).

Les deux *ne* italiens d'UDante (« Doglia mi reca ne lo core »), étiquetés `X`, sont exclus.

--8<-- "lemmatisatio-categoriae-ne.fr.md"

PROIEL, ITTB et LLCT ne segmentent pas l'enclitique : *nonne* y reste un mot, étiqueté `ADV`. Le seul *ne* prohibitif d'ITTB est le *nec ne* « ou non ».

## 4. Ce qui ressort

- **Accord général.** *uero*, *tamen*, *etiam*, *ergo*, *quippe*, *immo*, *quare*, *ideo*, *praeterea*, *denique* sont `ADV` partout ; *sed* et *-ue* sont `CCONJ` partout ; le *-ne* enclitique, là où il est segmenté, est `PART` ; *ne* conjonction est `SCONJ` (sauf l'unique cas de LLCT).
- **PROIEL n'a pas de `PART`.** Il étiquette `ADV` ce que les autres étiquettent `PART` (*autem*, *enim*, *nam*, *igitur*, *itaque*, *quidem*, *quoque*), et même *at*. C'est la première cause de désaccord.
- **Les autres treebanks** partagent une liste de `PART` : *autem*, *enim*, *nam*, *namque*, *igitur*, *itaque*, *quidem*, *quoque*, *nempe*. Les conclusifs y sont pourtant scindés : *igitur*, *itaque* `PART`, mais *ergo* `ADV`. *uero*, rangé par Kroon (1995) avec *autem* et *enim*, est `ADV` partout.
- **Interrogatifs sans norme.** *an* est `SCONJ`, `CCONJ`, `PART` ou `ADV` selon le treebank ; *utrum* `CCONJ`, `ADV` ou `SCONJ` ; *num* `PART` ou `ADV`.
- **Négation non conjonctive.** *ne* prohibitif et *ne… quidem* sont `ADV` dans Perseus et PROIEL, `PART` dans UDante, CIRCSE et LLCT ; Perseus étiquette `SCONJ` six des huit *ne… quidem*, ce qui est sans doute une erreur.
- **Choix isolés.** *scilicet* et *uidelicet* sont `CCONJ` dans ITTB et UDante ; *quin* est `PART` dans CIRCSE ; *ceterum* est `NOUN` une fois sur trois dans Perseus (confusion probable avec le neutre de *ceterus*).

## 5. Limites

Plusieurs cases reposent sur très peu d'occurrences (CIRCSE, LLCT, et Perseus pour beaucoup de mots) : un 100 % sur une ou deux occurrences ne dit presque rien. Le tri des emplois de *ne* est automatique ; un *ne* final suivi d'un *quidem* sans rapport peut être compté comme *ne… quidem*, mais l'échantillon relu n'en contient pas.

## Références

- Bamman, D., Passarotti, M., Crane, G., Raynaud, S. (2007). *Guidelines for the Syntactic Annotation of Latin Treebanks* (v. 1.3).
- Gamba, F., Zeman, D. (2023). « Universalising Latin Universal Dependencies: a harmonisation of Latin treebanks in UD ». *UDW 2023*, p. 7-16. <https://aclanthology.org/2023.udw-1.2>
- Haug, D. (2010). *PROIEL guidelines for annotation*.
- Kroon, C. (1995). *Discourse Particles in Latin. A Study of* nam, enim, autem, vero *and* at. Amsterdam, Gieben.
