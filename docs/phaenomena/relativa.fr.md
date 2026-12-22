# Proposition relative

*Verbi quod dixerat ei Iesus*, *quae mente agitaui, audistis*, *qui bene amat, bene castigat* : la relative dépend d'ordinaire d'un antécédent, mais le latin l'emploie aussi sans antécédent, à la place d'un nom (sujet, objet, complément), et en tête de phrase pour relier deux phrases (*quae cum ita sint*, relatif de liaison). UD rattache la relative à son antécédent en `acl:relcl`. Sans antécédent, faut-il garder `acl:relcl`, prendre la relation du nom absent, ou les deux ?

## Règle

!!! abstract "Norme"
    **REL-1.** Une relative qui a un antécédent dépend de lui en `acl:relcl`. Un démonstratif corrélatif (*is qui*, *id quod*) est un antécédent. Exception : la relative finale (REL-2).

    **REL-2.** Une relative sans antécédent (relative « autonome ») prend la relation de sa fonction dans la phrase, suivie du sous-type `:relcl` :

    - sujet : `csubj:relcl` (*qui bene amat, bene castigat*) ;
    - objet : `ccomp:relcl` (*quae mente agitaui, audistis*) ;
    - argument au datif, au génitif ou à l'ablatif : `ccomp:relcl` aussi (*resolui argentum cui debeo*) ;
    - complément circonstanciel : `advcl:relcl` ;
    - prédicat secondaire (relative dite finale) : `advcl:relcl` du verbe, même si le nom auquel renvoie le relatif est exprimé (*legatos misit qui pacem peterent* : *peterent* dépend de *misit*), comme en [PRD-1](praedicatiuum.md#regle) ;
    - apposition à toute une proposition : `advcl:relcl` du prédicat de cette proposition (*quod non spero*, *quod caput est*). Avec un pronom (*id quod non spero*), *id* est `appos` ([NOM-7](nomen.md#regle)) et la relative `acl:relcl` de *id* (REL-1) ;
    - attribut d'un verbe copulatif ou de l'objet : `xcomp:relcl` (*fio quod es*). Avec *sum*, la relative attribut n'est pas un prédicat de [COP-1](copula.md#regle) : *sum* est la tête, et la relative en dépend en `xcomp:relcl` (*hoc est quod uolo* ; [COP-2](copula.md#regle)) ;
    - complément d'un nom : `acl:relcl` ;
    - complément d'un adjectif (*dignus qui imperet*) : `ccomp:relcl` ([CN-3](complementa.md#regle)).

    **REL-3.** Le pronom, le déterminant ou l'adverbe relatif garde sa fonction dans la relative (*quae* `obj` de *agitaui*). Le relatif est `PRON`. Le relatif déterminant (*quae res*, *quo die*) est `DET` `det` ([DET-3](determinans.md#regle)).

    **REL-4.** Un relatif de liaison commence une phrase de l'édition (*Quae cum ita sint…*, *Quibus rebus cognitis…*). Sa proposition est la racine de cette phrase, et le relatif garde sa fonction. Après un point-virgule ou un deux-points, l'édition ne coupe pas la phrase ([EX-7](extra.md#regle)) : la proposition du relatif de liaison se rattache alors à la principale qui précède, comme une seconde principale ([CO-5](coordinatio.md#regle)), en `conj` si le relatif se rendrait par *et is* ou *sed is*, en `parataxis` s'il se rendrait par *is enim*.

    **REL-5.** Une interrogative indirecte (*nescio quid dicas*) est `ccomp` du verbe qui la régit, `csubj` si elle est sujet et `csubj:pass` après un verbe passif ([INT-5](interrogatio.md#regle)). Elle est `acl` si elle complète un nom (*quaestio utrum* : [CN-1](complementa.md#regle)). Ce n'est pas une relative.

**Tests.**

1. Relatif de liaison ou relative en fin de phrase : on suit le découpage en phrases de l'édition. Après un point, un point d'interrogation ou un point d'exclamation, on applique REL-4 : la proposition est racine. Après un point-virgule ou un deux-points, on applique aussi REL-4, mais la proposition dépend de la principale qui précède. Après une virgule, la proposition est une relative (REL-1).
2. Relative autonome ou interrogative indirecte, avec les formes communes (*quae*, *quod*, *ubi*) :
    - le subjonctif après un verbe de question, de savoir ou de dire indique une interrogative (REL-5) ;
    - l'indicatif indique une relative (REL-2) ;
    - les formes propres à l'interrogatif (*quis*, *quid*, *uter*) indiquent toujours une interrogative.
3. Relative finale ou relative épithète ? La relative finale est au subjonctif, dépend d'un verbe d'action (*mitto*, *do*, *relinquo*, *deligo*, *uenio*, *arcesso*) et dit à quoi sert l'action : on peut remplacer *qui* par *ut is* (REL-2). Si la relative dit de quelle personne ou de quelle chose on parle, elle est `acl:relcl` (REL-1).

**Fondements.** Pinkster (II, ch. 18) distingue la relative adnominale (§ 18.3–18.14), la relative autonome, qui remplit les mêmes fonctions qu'un groupe nominal, sujet, objet ou circonstant (§ 18.15–18.16), et la liaison relative, qui relie des phrases indépendantes (§ 18.28). Au § 18.16, il donne aussi la relative autonome comme troisième argument, au datif ou à l'ablatif (ex. c, *resolui argentum quoi debeo*, Pl. *Men.* 929 ; ex. n), et comme prédicat secondaire : c'est la relative « de but », dont le sujet renvoie à un argument de la principale, même nommé (*legatos qui istum laudarent miserit*, Cic. *Ver.* 2.13). Il oppose cette relative à la relative épithète (§ 18.16, ex. ae ; § 18.26). Un prédicat secondaire dépend du verbe (PRD-1), d'où `advcl:relcl`. La relative qui commente toute une proposition est une « apposition de proposition » (§ 18.27 : *quod imperatum est*, *quod caput est*, *id quod non spero*). `appos` relie des groupes nominaux ; pour une relative qui modifie une proposition, UD a `advcl:relcl`. Le relatif de liaison équivaut à *et is*, *sed is* ou *is enim* (§ 18.28) : ce sont les relations que CO-5 distingue, d'où `conj` ou `parataxis` quand l'édition ne coupe pas la phrase. Il reconnaît que la frontière entre liaison et relative en fin de phrase n'est pas toujours sûre, et que les éditeurs ne ponctuent pas tous de la même façon (§ 18.28). La norme s'en remet donc à la ponctuation de l'édition. Pour la relative et l'interrogative indirecte, Pinkster (II, § 15.61) donne le mode et la forme du pronom comme indices. UD permet le sous-type `:relcl` sur les relations de proposition. CIRCSE, ITTB, UDante et LLCT l'emploient pour la relative autonome.

**Par rapport à adnotationes-latinae.** La norme est la même (décision 30). Elle y ajoute les tests de la liaison et de l'interrogative.

## En bref

| Norme | Relative à antécédent | Relative sans antécédent (*quae agitaui, audistis*) | Relatif de liaison |
|---|---|---|---|
| UD (règle générale) | `acl:relcl` sur l'antécédent | la relation du nom absent ; sous-type `:relcl` permis | racine de sa phrase |
| [CIRCSE](../normes/circse.md) | `acl:relcl` | relation du nom absent **avec le sous-type `:relcl`** (`csubj:relcl`, `ccomp:relcl`, `advcl:relcl`) | racine |
| [Perseus](../normes/perseus.md) | `acl:relcl` | **`acl:relcl` sur le verbe principal**, ou relation simple (`csubj`, `advcl`) ; jamais de sous-type `:relcl` ailleurs qu'`acl` | racine |
| [PROIEL (UD)](../normes/proiel-ud.md) | **`acl`**, sans sous-type | relation simple (`nsubj`, `obj`, `advcl`…) | racine |
| [ITTB](../normes/ittb.md), [UDante](../normes/udante.md) | `acl:relcl` | relation avec `:relcl`, comme CIRCSE | racine |
| [LLCT](../normes/llct.md) | `acl:relcl` | relation avec `:relcl`, surtout `ccomp:relcl` | racine |
| [LDT](../normes/ldt.md) | verbe de la relative `ATR` de l'antécédent | verbe de la relative avec la fonction du nom absent (`OBJ`, `SBJ`) | `PRED` |
| [PROIEL](../normes/proiel.md) | verbe de la relative `atr` de l'antécédent | fonction du nom absent | `pred` |
| [adnotationes-latinae](../normes/adnotationes.md) | `acl:relcl` | comme CIRCSE : relation du nom absent avec `:relcl` (décision 30) | racine |

Dans tous les cas, le relatif garde sa fonction dans la relative (*quae* `obj` de *agitaui*) ; seule varie la relation qui rattache la relative au reste de la phrase.

### Points de divergence

- **Sous-type `:relcl` hors d'`acl`.** CIRCSE, ITTB, UDante et LLCT marquent la relative sans antécédent par sa fonction et le sous-type `:relcl` : 156 cas dans CIRCSE, 2 579 dans ITTB. Perseus n'emploie que `acl:relcl` (288) : la relative sans antécédent y est tantôt `acl:relcl` rattachée au verbe principal (*quae mente agitaui* → *audistis*), tantôt une relation simple (`csubj`, 10 % des relatives). Dans le LDT, le verbe d'une telle relative portait la fonction du nom absent (`OBJ`) ; la conversion la transforme en `acl:relcl`.
- **`acl` ou `acl:relcl`.** PROIEL n'a aucun sous-type `:relcl` : la relative y est `acl`, comme un participe épithète, et la relative sans antécédent prend la relation simple du nom absent (`nsubj`, `obj`, `advcl`). Pour retrouver les relatives dans PROIEL, il faut passer par le pronom relatif.
- **Relatif de liaison.** *Quae cum ita sint*, *quibus rebus cognitis* : le relatif reprend la phrase précédente, et sa proposition est principale. Tous les treebanks font de sa proposition la racine de la phrase. C'est le cas de 3 à 11 % des relatifs : 11 % dans PROIEL, ITTB et UDante, 5 % dans CIRCSE, 3 % dans les chartes de LLCT.
- **Relative ou interrogative indirecte.** *Memorare possum, quibus in locis… fuderit* : *quibus* est ici un interrogatif, et la proposition est l'objet de *memorare* (`ccomp`), non une relative. UD Perseus l'analyse parfois en relative (`acl:relcl`), et lemmatise sous *quis* quelques relatifs de liaison.

## Fréquences

Chaque relatif (*qui*, *quicumque*, `PronType=Rel`), avec le prédicat de sa proposition (le premier verbe, ou mot qui porte une copule, au-dessus de lui) : relation de ce prédicat et catégorie de sa tête (nom au sens large : relative à antécédent ; verbe : le plus souvent relative sans antécédent). Les relatives coordonnées (`conj`) sont laissées de côté.

--8<-- "relativa-frequences.fr.md"

## Exemples

Les mots en couleur sont le relatif et le prédicat de sa proposition. Le dernier exemple, tiré du *Catilina* de Salluste, montre une relative sans antécédent rattachée en `acl:relcl` au verbe principal dans Perseus.

--8<-- "relativa-exemples.fr.md"
