# Verbes impersonnels et réfléchi

*oportet Heliam uenire*, *licet mihi dicere*, *salvos sis licet*, *me pudet facti*, *mea interest*, *pugnatum est*, *pluit*, *ipsa se classis premit* : un verbe impersonnel n'a pas de sujet personnel. Son sujet est une proposition (infinitive, *ut*, *quod*, subjonctif seul), ou il n'en a pas. Le latin n'a pas de sujet explétif, et le réfléchi *se* est toujours un argument. UD rattache la proposition sujet en `csubj`. Les treebanks divergent : PROIEL emploie `ccomp` et `xcomp`, ITTB laisse souvent la proposition sans lien direct ou en `advcl`, les autres suivent `csubj`.

## Règle

!!! abstract "Norme"
    **IMP-1.** La proposition qui accompagne un verbe impersonnel est son sujet : `csubj`. C'est le cas d'une infinitive, avec ou sans accusatif, d'une proposition en *ut*, *quod* ou *ne*, ou d'un subjonctif sans subordonnant. Les verbes concernés sont *oportet*, *licet*, *libet*, *decet*, *placet*, *constat*, *apparet*, *accidit*, *contingit*, *fit*, *sequitur*, *interest*, *refert*, et *necesse est* ou *opus est* ([ACI-1](accusativus-cum-infinitivo.md#regle), [UT-1](ut-completiva.md#regle)). Ainsi, dans *salvos sis licet*, *sis* est `csubj` de *licet*.

    **IMP-2.** L'accusatif qui accompagne *oportet* + infinitif (*te oportet ire*) est le sujet de l'infinitif (`nsubj` de *ire*), qui est `csubj` d'*oportet*. Le datif de *licet*, *libet*, *placet*, *expedit* (*licet mihi*) est `obl:arg` du verbe impersonnel ([OBQ-1](obliqui.md#regle)). Quand l'infinitif est *esse* avec un attribut (*licet mihi esse beato*), l'attribut est la tête de la proposition `csubj`, et *esse* en est le `cop` ([COP-1](copula.md#regle)).

    **IMP-3.** Verbes de sentiment (*pudet*, *piget*, *paenitet*, *taedet*, *miseret*) :

    - la personne qui éprouve, à l'accusatif, est `obj` ;
    - la cause, au génitif, est `obl:arg` ; le génitif de la personne devant qui l'on a honte aussi (*deum me pudet*) ;
    - si la cause est une proposition ou un pronom neutre (*facti nec facti piget*, *hoc me pudet*), elle est `csubj` ou `nsubj`.

    **IMP-4.** *interest* et *refert* : la personne intéressée, au génitif (*aratoris interest*), ou le possessif à l'ablatif féminin (*mea*, *tua*, *sua*), est `obl:arg`, le possessif restant `DET`. La chose qui importe est `csubj` (proposition) ou `nsubj` (pronom neutre). Le degré est circonstant : `obl` pour un génitif (*magni*, *tanti interest*), `advmod` pour un adverbe (*multum*, *maxime*). Il en va de même du but en *ad* + accusatif, `obl` (*ad honorem nostrum interest*).

    **IMP-5.** Passif impersonnel (*pugnatum est*, *itur*, *uentum est*, *mihi persuasum est*, *dictum est*) : le participe est la tête, *est* est `aux:pass`, et il n'y a pas de sujet. Une proposition qui dépend du verbe (*dictum est quod…*, *persuasum est ut…*) est `csubj:pass`. Le datif exigé par le verbe est `obl:arg` ([OBQ-1](obliqui.md#regle) : *mihi persuasum est*). Le datif d'agent est `obl:agent` ([AG-2](agens.md#regle) : *mihi deliberatum est*), et le datif libre `obl` ([OBQ-3](obliqui.md#regle)).

    **IMP-6.** Les verbes météorologiques (*pluit*, *tonat*, *ningit*, *lucescit*, *uesperascit*) n'ont d'ordinaire pas de sujet. Un nom au nominatif, s'il y en a un, est `nsubj` (*pluit nimbus*, *dies illucescit*) ; ce qui tombe est `obj` à l'accusatif (*sanguinem pluit*) et `obl` à l'ablatif (*imbri lapidauit*). On n'ajoute jamais de sujet explétif, et la relation `expl` n'est pas employée en latin.

    **IMP-7.** Le réfléchi *sui* / *sibi* / *se* est `PRON`, avec `Reflex=Yes`. Il prend toujours la relation de sa fonction : `obj` (*se torquet*), `obl:arg` (*sibi*, datif exigé), `obl` (*secum*, *inter se*), et `nsubj` dans une infinitive (*dixit se uenturum*, [ACI-1](accusativus-cum-infinitivo.md#regle)). Il n'est jamais `expl`, même quand le sens est moyen (*se mouere*, *se recipere*). *inter se* « mutuellement » est `obl`. *inuicem* « mutuellement, tour à tour » est `ADV` `advmod` ; *in uicem*, en deux mots, est `obl`. Le datif réfléchi superflu (*tibi habe*, *sibi uelle*) est `obl` aussi. Le possessif *suus* est `DET` avec `Reflex=Yes` ([POS-2](possessiuus.md#regle)).

    **IMP-8.** *est* impersonnel (« il est possible, il est permis, c'est un fait que ») + infinitif ou proposition (*scire est*, *est ut*) : *est* est la tête (`AUX`, [COP-2](copula.md#regle)), et l'infinitif ou la proposition est son `csubj` (IMP-1). *habet* impersonnel (*bene habet* « c'est bien ») est `VERB` sans sujet. En latin tardif, *habet* « il y a » (et *facit*) prend un accusatif : il est `obj`, sauf s'il est une étendue de lieu ou de temps (`obl:lmod`, `obl:tmod`, [LT-1, LT-2](loca-tempora.md#regle)).

    **IMP-9.** *uenit mihi in mentem* : *in mentem* est `obl:arg` de *uenit*, avec `LocFig=Yes` ([LT-4](loca-tempora.md#regle)), et la personne au datif est `obl`. Ce à quoi l'on pense est `nsubj` au nominatif (*haec mihi in mentem ueniunt*), `csubj` si c'est une proposition (*in mentem uenit ut…*), et `obl:arg` au génitif : le verbe est alors impersonnel (*uenit mihi Platonis in mentem*), comme en IMP-3.

    **IMP-10.** *coeptus sum*, *desitus sum* + infinitif passif (*urbs coepta est oppugnari*, *desitum est disputari*) : le participe est la tête, *sum* est `aux:pass`, et l'infinitif est `xcomp` ([ACI-2](accusativus-cum-infinitivo.md#regle)), jamais `csubj:pass`. Le passif du premier verbe ne fait que répéter celui de l'infinitif. Le sujet est `nsubj:pass` de *coeptus* ; avec un infinitif impersonnel, il n'y a pas de sujet.

    **IMP-11.** *opus est*, *usus est* « il faut, on a besoin de » : *opus* (ou *usus*), `NOUN`, est la tête, et *est* est `cop`. La chose nécessaire à l'ablatif est `obl:arg` (*opus est pecunia*) ; au nominatif, elle est `nsubj` (*dux nobis opus est*). La personne au datif est `obl`. Un participe neutre à l'ablatif (*mature facto opus est*, *opus est istuc exquisito*) est une proposition : `ccomp`. Il garde ses compléments : *istuc* `obj`, une proposition `ccomp`. Un infinitif ou une proposition est `csubj` (IMP-1).

**Tests.**

1. Sujet ou complément ? On remplace la proposition par *hoc*. Si *hoc oportet*, *hoc licet*, *hoc accidit* sont possibles, la proposition est le sujet (`csubj`). Si l'on doit dire *hoc dico*, elle est l'objet (`ccomp`).
2. Passif impersonnel ? Le participe est au neutre singulier, aucun nom ou pronom au nominatif ne s'accorde avec lui, et il n'y a pas de proposition sujet. C'est alors IMP-5 sans `csubj`.

**Fondements.** Pinkster (I, § 4.13–4.14) appelle impersonnels les verbes réduits à la troisième personne du singulier, sans sujet personnel. Leur sujet est souvent une proposition : infinitive, ou subjonctif seul comme dans *salvos sis licet*. D'où IMP-1, et le test 1. *licet* à deux places a un datif d'expérient, coréférent au sujet de l'infinitif (§ 4.14), d'où IMP-2. Les verbes de sentiment ont l'expérient à l'accusatif et la cause au génitif ou en proposition sujet (§ 4.48), d'où IMP-3. *interest* et *refert* ont la personne au génitif ou le possessif à l'ablatif féminin (§ 4.49), d'où IMP-4. Les verbes sans argument, comme *pluit*, sont décrits au § 4.90 ; Pinkster y relève aussi un sujet explicite (*pluit … nimbus*, Col. 10.364), la substance à l'accusatif et, plus souvent, à l'ablatif (*imbri lapidauit*, Liv. 43.13.4), d'où IMP-6. Sont décrits aussi et le passif impersonnel au § 5.21. Il décrit aussi *est* existentiel avec un infinitif ou une proposition pour sujet (§ 4.15 : *scire est*), et *habet* impersonnel (§ 4.16 : *bene habet* ; en latin tardif, *habet* et *facit* « verbes à une place avec un argument à l'accusatif », proches du « sujet réel » du français *il y a*), d'où IMP-8.

UD définit `csubj` pour une proposition sujet, et réserve `expl` aux langues qui ont un sujet vide. Le latin n'en a pas. Quatre treebanks sur six emploient `csubj` sous *licet* et *oportet* (CIRCSE, Perseus, LLCT, UDante).

*deum me pudet* est décrit au § 4.48 (I, appendice), le degré et le but avec *interest* au § 4.49, le datif réfléchi superflu au § 10.70 (appendice). *inuicem* est décrit au § 5.26. IMP-9 suit I, § 4.36 (génitif ou sujet au nominatif ; Cic. *Fin.* 5.2). IMP-10 suit I, § 5.13, qui traite *coepi* et *desino* en auxiliaires de phase mis au passif par accord avec l'infinitif. IMP-11 suit I, § 4.33 et 5.14, et II, § 15.133 (*opus mi est istuc exquisito*).

**Par rapport à adnotationes-latinae.** La norme ne détaille pas les verbes impersonnels. La présente fiche étend la règle [ACI-1](accusativus-cum-infinitivo.md#regle) (`csubj`) et ne s'en écarte pas.

## En bref

| Norme | *oportet* + infinitive | *licet mihi* | passif impersonnel | *se* |
|---|---|---|---|---|
| UD (règle générale) | `csubj` | `obl` | sans sujet | relation de la fonction |
| [CIRCSE](../normes/circse.md) | `csubj` | `obl:arg` | sans sujet | `obj`, `obl` |
| [Perseus](../normes/perseus.md) | `csubj` | `obl` | — | `obj`, `obl`, `nsubj` |
| [PROIEL (UD)](../normes/proiel-ud.md) | **`ccomp`** ou **`xcomp`** | `obl:arg` | sans sujet | `obj`, `obl`, `nsubj` ; parfois **`obl:agent`** |
| [ITTB](../normes/ittb.md) | `csubj` ; souvent **sans lien** ou **`advcl`** | `obl:arg` | `csubj:pass` | `obl`, `obj`, **`nmod`** |
| [LLCT](../normes/llct.md) | `csubj` | `obl:arg` | `csubj:pass` | `obl`, `nmod` |
| [UDante](../normes/udante.md) | `csubj` ; parfois `advcl` | `obl:arg` | `csubj:pass` | `obl`, `obj` |
| [adnotationes-latinae](../normes/adnotationes.md) | non précisé | non précisé | non précisé | non précisé |

### Points de divergence

- ***oportet*, *licet*.** PROIEL rattache l'infinitive en `ccomp` (108 cas) ou en `xcomp` (40 sous *licet*), comme l'objet d'un verbe personnel. ITTB laisse souvent *oportet* sans proposition directe (205 cas) ou y rattache une proposition en *ut* en `advcl` (474 cas). UDante fait de même 19 fois.
- **Réfléchi.** PROIEL met parfois *se* en `obl:agent` (34 cas), après un passif. ITTB et LLCT emploient `nmod` quand *sui* est un génitif complément de nom (288 et 12 cas).

## Fréquences

Deux cas sont comptés :

- chaque verbe d'une liste d'impersonnels (*oportet*, *licet*, *libet*, *decet*, *dedecet*, *placet*, *constat*, *apparet*, *accidit*, *contingit*, *interest*, *refert*, *pudet*, *piget*, *paenitet*, *taedet*, *miseret*), avec la relation de l'infinitif ou de la proposition qui en dépend (« - » s'il n'y en a pas) ;
- chaque réfléchi *sui* / *se*, avec sa catégorie et sa relation.

--8<-- "impersonalia-frequences.fr.md"

## Exemples

Les mots en couleur sont le verbe impersonnel et sa proposition, ou le réfléchi. Les trois derniers exemples montrent une proposition en `ccomp` sous *oportet* dans PROIEL, *oportet* sans proposition rattachée dans ITTB, et une infinitive en `xcomp` sous *licet* dans UDante.

--8<-- "impersonalia-exemples.fr.md"
