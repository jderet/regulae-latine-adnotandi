# Hors lexique : mots étrangers, abréviations, latin tardif

## Règles

!!! abstract "Norme"
    **LE-1. Écriture grecque.** Un mot en alphabet grec a sa forme pour lemme, `X`, `Foreign=Yes` ([LEM-6](../phaenomena/lemmata.md#regle), décision 12). On ne translittère pas et on ne cherche pas le lemme grec. Un mot grec translittéré en latin (*theos*, *abba*) qui n'est pas dans le Vocabularium : forme du texte, `X`, `Foreign=Yes`. S'il est dans le Vocabularium (*sophia*, *philosophia*), c'est un mot latin.

    **LE-2. Autres langues.** Mot hébreu, germanique, roman cité tel quel (*Sabaoth* ; mais *alleluia* ⇒ *alleluja*, qui est dans le Vocabularium) : même règle que LE-1. *ly* scolastique (article roman) : `DET`, lemme *ly*, `Foreign=Yes`.

    **LE-3. Abréviations.** Une abréviation reçoit le lemme du mot complet, avec `Abbr=Yes`, la forme abrégée en FORM, point compris ([NP-5](../phaenomena/nomina.md#regle), décisions 54-55). Liste fermée des prénoms : *A.* *Aulus*, *C.* *Gaius*, *Cn.* *Gnaeus*, *D.* *Decimus*, *L.* *Lucius*, *M.* *Marcus*, *M'.* *Manius*, *N.* *Numerius*, *P.* *Publius*, *Q.* *Quintus*, *Ser.* *Servius*, *Sex.* *Sextus*, *Sp.* *Spurius*, *T.* *Titus*, *Ti.* *Tiberius*. Autres : *Kal.* *Kalendae*, *Non.* *Nonae*, *Id.* *Idus* (LX-3), *a. d.* *ante* + *dies*, *cos.* *consul*, *coss.* *consul*, *pr.* *praetor*, *tr. pl.* *tribunus* + *plebs*, *S. D.* *salus* + *dico*, *S.* *salus*, *s. v. b. e. e. v.* (un mot par lettre). Un sigle de plusieurs mots en un token (*S.P.Q.R.*, *S.C.*) : `PROPN` ou `NOUN`, lemme = forme, `Abbr=Yes`. Une abréviation dont le développement est incertain : lemme le plus probable selon le contexte, `Doute=abreviation`.

    **LE-4. Abréviations des manuscrits.** Les éditions diplomatiques (LLCT) : *dni* ⇒ *dominus*, *scs* ⇒ *sanctus*, *eps* ⇒ *episcopus*, *xps*, *xpc* ⇒ *Christus*, *ihs* ⇒ *Iesus*, `Abbr=Yes`.

    **LE-5. Latin tardif et médiéval : formes nouvelles de mots classiques.** Une forme fléchie nouvelle d'un mot classique garde le lemme classique : *quicquid*, *nichil*, *michi* ⇒ LG ; *suprascriptus* « susdit » ⇒ *suprascribo*, `VERB` (LD-4, test 1 : le Vocabularium n'a que le verbe) ; *ipsus* ⇒ *ipse* ; métaplasmes de genre (*fructa*, *mare* m.) ⇒ lemme classique ; confusions de cas ⇒ lemme du mot (*de terra*, *de terram* ⇒ *terra*).

    **LE-6. Mots nouveaux.** Un mot médiéval ou scolastique absent du Vocabularium (*petia*, *scabinus*, *curtis*, *intelligibilis*, *causo*, *sensitivus*, *quidditas*, *haecceitas*) : forme de citation reconstruite selon LX-8, graphie normalisée par LG-2 (v/j), sans `Lemme=`. S'il est attesté par le Du Cange (*petia*, *curtis*, *intelligibilis*, *causo*, *quidditas*), il porte `DuCange=` et pas de `Doute=` (LE-7, qui suit l'ordre de LX-2) ; sinon (*scabinus*, *sensitivus*, *haecceitas*), `Doute=lemme_hors_vocabularium`.

    **LE-7. Du Cange.** Pour un mot que le Vocabularium n'a pas, on cherche sa forme de citation dans le *Glossarium mediae et infimae latinitatis* de Du Cange (base `DuCange_-_Glossarium_mediae_et_infimae_latinitatis_2.fdb`, 86 613 vedettes d'un seul mot). La recherche se fait sur la clé (u/i, sans casse ni ponctuation). Les verbes sont cherchés à l'infinitif, puisque le Du Cange les donne ainsi : *-o* ⇒ *-are*, *-ere*, *-ari* ; *-eo* ⇒ *-ere*, *-eri* ; *-io* ⇒ *-ire*, *-ere*, *-iri* ; *-or* ⇒ *-ari*, *-i*, *-eri*, dans cet ordre.

    - Si le mot y est, le lemme reste la forme de citation construite par LX-8 (*causo*, et non *causare*) : les vedettes du Du Cange sont en capitales, elles ne disent rien de u/v ni de i/j, et elles donnent les verbes à l'infinitif. On écrit en MISC `DuCange=` suivi de la vedette, sans virgule et avec le numéro d'exposant (`DuCange=PETIA`, `DuCange=CAUSARE`, `DuCange=LIBELLARIUS2`), et pas de `Doute=`. Si plusieurs vedettes ont la même clé, on prend la première dans l'ordre du dictionnaire.
    - Si le mot n'y est pas, il garde `Doute=lemme_hors_vocabularium` (LX-8).

    Le Du Cange ne sert jamais pour un mot que le Vocabularium connaît (LX-2). Sur les six treebanks, il rattache 4 906 occurrences ; il en reste 20 443 hors des deux lexiques (*scabinus*, noms germaniques).

    **LE-8. Mot illisible ou lacune.** Un mot coupé par une lacune ou illisible (*[...]us*) : lemme `_`, `X`, `Doute=lacune`.
