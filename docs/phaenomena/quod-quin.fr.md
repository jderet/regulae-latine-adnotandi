# Complétives en *quod* et *quin*

*accedit quod*, *praetereo quod*, *gaudeo quod*, *dixit quod per testes adprobare non poterat*, *apparet quod*, *hoc leue est quod sum nocens*, *ex hoc quod est appetibile*, *non dubito quin*, *nemo est quin sciat* : *quod* (et en latin tardif *quia*, *quoniam*) introduit des propositions arguments à côté de son emploi causal. *quin* introduit des propositions arguments après un verbe nié de doute ou d'empêchement. UD rattache une proposition argument en `ccomp` ou en `csubj`, et une proposition qui explique un nom ou un pronom en `acl`. Les treebanks divergent surtout sur la frontière entre `advcl` et l'argument, et sur la proposition qui développe un pronom préparatoire (*hoc… quod*).

## Règle

!!! abstract "Norme"
    **QQ-1.** Une proposition en *quod*, *quia* ou *quoniam* qui est l'objet du verbe est `ccomp`, et son subordonnant `SCONJ` `mark`. C'est le cas après les verbes de dire, savoir, voir (latin tardif : *dico quod*, *scio quia*, et de même *quomodo* et *quemadmodum* « que », quand ils ne disent plus la manière), après *praetereo*, *mitto*, *omitto* (« je passe sur le fait que »), après les verbes de sentiment (*gaudeo*, *doleo*, *laetor*, *miror*, *queror*) et après les verbes d'éloge, de blâme, de félicitation et de remerciement (*laudo*, *uitupero*, *accuso*, *obiurgo*, *excuso*, *gratulor*, *gratias ago*). La place de la proposition n'y change rien (*quod scribis, gaudeo* : `ccomp`). La personne louée ou blâmée non plus, qu'elle soit objet, datif ou sujet du passif : *laudo te quod uenisti*, *gratulor tibi quod uenisti*, *laudor quod ueni* ont une proposition `ccomp`, car elle dit le contenu de l'éloge. Après *damno* et *condemno*, la proposition dit la raison : `advcl` (QQ-4).

    **QQ-2.** Une proposition en *quod* qui est le sujet est `csubj` : *accedit quod*, *fit quod*, *bene accidit quod*, *apparet quod*, *constat quod*. Elle est `csubj:pass` après un verbe passif (*dicitur quod*, *non dicitur quod*).

    **QQ-3.** Une proposition en *quod* qui développe un pronom préparatoire ou un nom de fait (*hoc… quod*, *illud… quod*, *ex eo quod*, *in hoc quod*, *ea res quod*) dépend de ce pronom ou de ce nom en `acl`. Le pronom garde sa fonction : `nsubj`, `obj`, `obl`… Ainsi, dans *hoc leue est quod sum nocens*, *hoc* est `nsubj` de *leue*, et la proposition est `acl` de *hoc*. Cela vaut aussi pour les subordonnants composés de [CIR-5](circumstantiales.md#regle), et pour une proposition en *ut* ou *ne* ou une infinitive qui développe un pronom préparatoire (*hoc utile est, ut…*, *id ago ut…*, *illud scio, te errare*) : elle dépend du pronom en `acl`, et non du verbe en `ccomp` ou `csubj` ([UT-1](ut-completiva.md#regle), [ACI-1](accusativus-cum-infinitivo.md#regle)).

    **QQ-4.** *quod* causal (« parce que ») est `advcl` ([CIR-1](circumstantiales.md#regle)), y compris après *damno* et *condemno* (*damnatus est quod…*). *quod* de relation en tête de phrase (« quant au fait que ») est aussi `advcl` du prédicat principal, quand celui-ci n'a pas de place pour la proposition (*quod scribis…, mihi mens integra est*). Dans *quod ad me attinet* « en ce qui me concerne » (et avec *pertinet*), *quod* n'est pas un subordonnant : c'est le relatif (`PRON`, lemme *qui*), `nsubj` d'*attinet*, et la proposition est une relative autonome, `advcl:relcl` ([REL-2](relativa.md#regle)). Il en va de même de *quae ad… attinent*. *quantum ad… attinet* suit [COR-6](correlatiuae.md#regle), `advcl:cmp`. *quod* en tête d'une phrase sans principale (*quod nihil… praedicatur*, titre ou thèse) a sa proposition pour racine.

    **QQ-5.** *quin* :

    - après un verbe nié de doute (*non dubito*, *quis dubitat*, *non est dubium*), sa proposition est `ccomp` (ou `csubj` si le verbe est impersonnel) ;
    - après un verbe nié d'empêchement ou d'abstention (*non possum quin*, *non me teneo quin*, *nihil praetermisi quin*), elle est aussi `ccomp`, même si un pronom nié est l'objet du verbe ;
    - après un impersonnel nié (*fieri non potest quin*, *haud multum abest quin*), elle est `csubj` ([IMP-1](impersonalia.md#regle)) ;
    - après une principale niée de sens « sans que » (*numquam… quin*), elle est `advcl` ;
    - après un pronom nié sujet de *sum* (*nemo est quin sciat*, *nihil est quin*), elle est `acl` du pronom.

    *quin* « pourquoi ne… pas » et *quin etiam* « bien plus » sont des adverbes (`ADV` `advmod`), non des subordonnants. *quominus* relève de [UT-1](ut-completiva.md#regle).

    **QQ-6.** *quod* relatif ou conjonction ? Si *quod* a une fonction dans sa proposition (sujet, objet), c'est le pronom relatif ([REL-3](relativa.md#regle)). Sinon c'est la conjonction `SCONJ`.

**Tests.**

1. Argument ou circonstant ? On remplace la proposition par *hoc*. Si *gaudeo hoc*, *accedit hoc*, *praetereo hoc* conviennent, elle est argument (QQ-1, QQ-2). Si seul *ideo* convient (« pour cette raison »), elle est causale (QQ-4). Avec un verbe d'éloge ou de blâme, la personne n'occupe pas la place de la proposition : *laudo te quod uenisti* reste `ccomp` (QQ-1).
2. `acl` ou argument ? Si un pronom ou un nom de la principale annonce la proposition (*hoc*, *illud*, *eo*, *res*), elle dépend de lui (QQ-3). Sinon elle dépend du verbe.
3. Conjonction ou relatif ? On cherche dans la proposition un sujet ou un objet manquant. S'il manque et que *quod* peut le remplir, c'est un relatif.

**Fondements.** Pinkster (II, § 15.4–15.44) étudie les propositions arguments déclaratives finies. Le tableau 15.1 donne *quod* comme subordonnant d'argument avec *accedit*, avec les verbes qui signifient « passer sous silence », avec les verbes de sentiment, de louange et de blâme, de perception et de communication (latin tardif), et avec les pronoms préparatoires (*hoc*, *illud*). De là viennent QQ-1 à QQ-3. Le même tableau donne *quin* après une principale niée (*non dubito*), d'où QQ-5. Le § 15.38 range parmi ces arguments la proposition en *quin* d'*abest* (*haud procul afuit quin*) et celle de *non possum*, *facere non possum* et *fieri non potest* ; les deux impersonnels ont leur proposition pour sujet (IMP-1). *numquam accedo quin* est au contraire une consécutive, un satellite (§ 16.54), d'où `advcl`. Pinkster y joint *nemo est quin sciat*, mais relève un cas où ce *quin* est coordonné à une relative (Var. *R.* 2.4.2) ; la norme garde `acl` du pronom, comme pour *nemo est qui*. *quod* de relation (« quant à », § 16.38) et *quod* causal (§ 16.41) sont des satellites, et les subordonnants composés en *eo quod* sont décrits au § 16.84, d'où QQ-4. Un argument se reconnaît à ce que le verbe exige, non à sa place (I, § 4.3). Les verbes d'éloge, de blâme, de félicitation et de remerciement peuvent avoir trois arguments, dont la personne et le contenu (II, § 15.10 : *Accusat eos quod eius modi de se sermones habuerint*). Pinkster reconnaît qu'on hésite parfois entre le contenu et la raison, et signale que *gratias ago quod* est discuté ; la norme garde `ccomp` pour toute la classe. Il préfère la raison après *damno* et *condemno*. Dans *Nam quod scribis te audire…, mihi uero mens integra est* (I, § 10.78), la principale est complète. Le pronom préparatoire annonce la proposition (§ 14.16) : c'est lui qui a la fonction dans la principale, d'où `acl`. Avec *attinet* et *pertinet*, il distingue ce *quod* du subordonnant : c'est « le sujet d'une relative », qui a un pluriel *quae* (*quae ad custodiam religionis attinent*, V. Max. 1.1.14) (§ 16.38). Il donne à cette proposition la fonction de thème (§ 22.14), mais la norme réserve `dislocated` au groupe nominal sans marque ([EX-1](extra.md#regle)).

UD donne `ccomp` et `csubj` aux propositions arguments et `acl` à la proposition qui modifie un nom ou un pronom. ITTB, le treebank qui a le plus de complétives en *quod*, emploie `csubj` (2 499), `acl` (1 214), `csubj:pass` (1 057) et `ccomp` (840).

*quomodo* et *quemadmodum* « que » sont décrits en II, § 15.24 : à partir du IVe siècle, certains emplois ne sont plus interrogatifs.

**Par rapport à adnotationes-latinae.** La norme ne traite pas les complétives en *quod* et *quin*. La présente fiche ne s'en écarte pas.

## En bref

| Norme | *dixit quod* | *accedit quod* | *hoc… quod* | *non dubito quin* |
|---|---|---|---|---|
| UD (règle générale) | `ccomp` | `csubj` | `acl` | `ccomp` |
| [CIRCSE](../normes/circse.md) | — | — | **`advcl`** | — |
| [Perseus](../normes/perseus.md) | `ccomp` | `csubj` | **`advcl`** | `ccomp` ; parfois **racine** |
| [PROIEL (UD)](../normes/proiel-ud.md) | `ccomp` | `csubj` | `acl` ; souvent **`advcl`** | `ccomp` |
| [ITTB](../normes/ittb.md) | `ccomp` | `csubj` | `acl` | `ccomp` ou `advcl` |
| [LLCT](../normes/llct.md) | `ccomp` | — | — | — |
| [UDante](../normes/udante.md) | `ccomp` | `csubj` | `acl` ou `conj:expl` | **`advcl:cmp`** |
| [adnotationes-latinae](../normes/adnotationes.md) | non précisé | non précisé | non précisé | non précisé |

### Points de divergence

- ***advcl* ou argument.** CIRCSE et Perseus rattachent presque toutes les propositions en *quod* en `advcl` (17 cas sur 24 et 33 sur 46), y compris après un pronom préparatoire (*hoc leue est quod sum nocens*). PROIEL fait de même dans la moitié des cas.
- **Pronom préparatoire.** ITTB rattache la proposition au pronom en `acl` (1 214 cas). CIRCSE et UDante en font parfois un conjoint explicatif (`conj:expl`).
- **Racine.** ITTB fait de la proposition en *quod* la racine quand elle ouvre une thèse ou un titre (373 cas).
- ***quin*.** UDante en fait le subordonnant d'une comparative (`advcl:cmp`, 15 cas). Perseus fait de la proposition une racine (3 cas).

## Fréquences

Chaque *quod*, *quin* ou *quominus* employé comme `mark` (le pronom relatif *quod* est écarté). Analyse : catégorie du subordonnant et relation de la proposition qu'il introduit.

--8<-- "quod-quin-frequences.fr.md"

## Exemples

Les mots en couleur sont le subordonnant et le prédicat de sa proposition. Les trois derniers exemples montrent une proposition en `acl` d'un pronom (*ex hoc quod*) dans ITTB, *quin* en `advcl:cmp` dans UDante, et une proposition en *quod* racine dans ITTB.

--8<-- "quod-quin-exemples.fr.md"
