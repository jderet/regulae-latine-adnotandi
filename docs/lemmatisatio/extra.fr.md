# Hors lexique : mots étrangers, abréviations, latin tardif

## Règles

!!! abstract "Norme"
    **LE-1. Écriture grecque.** Un mot en alphabet grec a sa forme pour lemme, `X`, `Foreign=Yes` ([LEM-6](../phaenomena/lemmata.md#regle), décision 12). On ne translittère pas et on ne cherche pas le lemme grec. Un mot grec translittéré en latin (*theos*, *abba*) qui n'est pas dans le Vocabularium : forme du texte, `X`, `Foreign=Yes`. S'il est dans le Vocabularium (*sophia*, *philosophia*), c'est un mot latin.

    **LE-2. Autres langues.** Mot hébreu, germanique, roman cité tel quel (*Sabaoth* ; mais *alleluia* ⇒ *alleluja*, qui est dans le Vocabularium) : même règle que LE-1. *ly* scolastique (article roman) : `DET`, lemme *ly*, `Foreign=Yes`.

    **LE-3. Abréviations.** Une abréviation reçoit le lemme du mot complet, avec `Abbr=Yes`, la forme abrégée en FORM, point compris ([NP-5](../phaenomena/nomina.md#regle), décisions 54-55). Liste fermée des prénoms : *A.* *Aulus*, *C.* *Gaius*, *Cn.* *Gnaeus*, *D.* *Decimus*, *L.* *Lucius*, *M.* *Marcus*, *M'.* *Manius*, *N.* *Numerius*, *P.* *Publius*, *Q.* *Quintus*, *Ser.* *Servius*, *Sex.* *Sextus*, *Sp.* *Spurius*, *T.* *Titus*, *Ti.* *Tiberius*. Autres : *Kal.* *Kalendae*, *Non.* *Nonae*, *Id.* *Idus* (LX-3), *a. d.* *ante* + *dies*, *cos.* *consul*, *coss.* *consul*, *pr.* *praetor*, *tr. pl.* *tribunus* + *plebs*, *S. D.* *salus* + *dico*, *S.* *salus*, *s. v. b. e. e. v.* (un mot par lettre). Un sigle de plusieurs mots en un token (*S.P.Q.R.*, *S.C.*) : `PROPN` ou `NOUN`, lemme = forme, `Abbr=Yes`. Une abréviation dont le développement est incertain : lemme le plus probable selon le contexte, `Doute=abreviation`.

    **LE-4. Abréviations des manuscrits.** Les éditions diplomatiques (LLCT) : *dni* ⇒ *dominus*, *scs* ⇒ *sanctus*, *eps* ⇒ *episcopus*, *xps*, *xpc* ⇒ *Christus*, *ihs* ⇒ *Iesus*, `Abbr=Yes`.

    **LE-5. Latin tardif et médiéval : formes nouvelles de mots classiques.** Une forme fléchie nouvelle d'un mot classique garde le lemme classique : *quicquid*, *nichil*, *michi* ⇒ LG ; *suprascriptus* « susdit » : `ADJ` si absent comme entrée (LX-8) ; *ipsus* ⇒ *ipse* ; métaplasmes de genre (*fructa*, *mare* m.) ⇒ lemme classique ; confusions de cas ⇒ lemme du mot (*de terra*, *de terram* ⇒ *terra*).

    **LE-6. Mots nouveaux.** Un mot médiéval ou scolastique absent du Vocabularium (*petia*, *scabinus*, *curtis*, *intelligibilis*, *causo*, *sensitivus*, *quidditas*, *haecceitas*) : forme de citation reconstruite selon LX-8, graphie normalisée par LG-2 (v/j), sans `Lemme=`, `Doute=lemme_hors_vocabularium`.

    **LE-7. Du Cange.** Pour un mot de LE-6 qui a une vedette dans le *Glossarium mediae et infimae latinitatis* de Du Cange, le lemme est cette vedette, dans la graphie de LX-3, avec `DuCange=` en MISC. Le Du Cange ne sert jamais pour un mot que le Vocabularium connaît.

    **LE-8. Mot illisible ou lacune.** Un mot coupé par une lacune ou illisible (*[...]us*) : lemme `_`, `X`, `Doute=lacune`.
