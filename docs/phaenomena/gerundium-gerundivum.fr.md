# Gérondif et adjectif verbal

*ars amandi*, *ad pacem petendam*, *Carthago delenda est* : le gérondif (nom verbal : *amandi*) et l'adjectif verbal en *-ndus* (gérondif adjectival : *petendam*, *delenda*) partagent la même forme. Ils posent trois questions aux normes : faut-il les distinguer dans la morphologie ? Dans *ad pacem petendam*, qui est la tête, le nom ou l'adjectif verbal ? Et la préposition y est-elle `case`, comme devant un nom, ou `mark`, comme devant une proposition ?

## Règle

!!! abstract "Norme"
    **GER-1.** Gérondif et adjectif verbal sont `VERB`, sous le lemme du verbe. Le gérondif a `VerbForm=Ger`, l'adjectif verbal `VerbForm=Gdv`.

    **GER-2.** L'adjectif verbal accordé à un nom forme une proposition « dominante » dont il est la tête (*ad pacem petendam* : *petendam* tête). Le nom est son sujet en `nsubj:pass`. Il en va de même au génitif (*pacis petendae causa*) et au datif. Il en va autrement quand le nom est lui-même l'objet du verbe (*curo pontem faciendum* : GER-4), et quand l'adjectif verbal est épithète ou prédicatif (*uir laudandus*, *libros legendos misit* : GER-6). Dans *ab urbe condita*, le participe parfait est traité de même ([PTC-3](participium.md#regle)).

    **GER-3.** Une préposition qui introduit un gérondif ou un adjectif verbal (*ad*, *in*, *de*, *ob*) est `mark` de la forme en *-nd-*. Le gérondif garde ses compléments verbaux (*ad pugnandum*, *cupiditas agros uastandi* : *agros* `obj`).

    **GER-4.** Relation du groupe dans la phrase :

    - circonstant du verbe (but, moyen) : `advcl` ;
    - complément d'un nom (*ars dicendi*, *causa*) : `acl` ;
    - complément d'un adjectif : `xcomp` au gérondif, qui n'a pas de sujet propre (*cupidus uidendi*), `ccomp` à l'adjectif verbal, dont le nom est le sujet (*cupidus urbis uidendae*), comme en [CN-2](complementa.md#regle) ;
    - objet de *curo*, *loco*, ou de *do* « donner à faire » (*curo pontem faciendum*) : `xcomp`, avec le nom en `obj` du verbe ;
    - autre argument d'un verbe, au génitif, au datif, à l'ablatif ou sous une préposition (*agris colendis praeest*, *studet armis componendis*) : `ccomp`, car le nom n'est pas l'objet du verbe : il est `nsubj:pass` de l'adjectif verbal (GER-2), qui a donc son propre sujet. Au gérondif (*studet scribendo*), `xcomp` ;
    - attribut au génitif ou au datif avec *sum* (*quae res euertendae rei publicae solent esse*, *soluendo non erat*, *oneri ferendo est*) : l'adjectif verbal est la tête, comme tout attribut ([COP-1](copula.md#regle)), et *rei publicae* est son `nsubj:pass`.

    **GER-5.** Périphrase obligative (*delenda est Carthago*) : l'adjectif verbal est tête, *sum* est `aux:pass` ([COP-3](copula.md#regle)). Le datif d'agent est `obl:agent` ([AG-2](agens.md#regle)).

    **GER-6.** Dans deux emplois, l'adjectif verbal accordé n'est pas la tête du groupe : le nom garde sa relation dans la phrase.

    - Épithète, au sens de « digne de, qui doit être » (*facta miranda*, *uir laudandus*, *pudendis uulneribus*, *ius iurandum*) : `acl` du nom, comme le participe épithète ([PTC-1](participium.md#regle)). Il reste `VERB`, jamais `amod`.
    - Prédicatif, auprès de l'objet d'un verbe comme *do*, *trado*, *mitto*, *relinquo*, *accipio*, *suscipio*, *conduco*, *rogo*, *habeo* (*libros legendos misit*, *filium adoptandum dedit*, *agrum colendum habebat*), ou du sujet au passif (*res publica mihi traditur sustinenda*) : `advcl:pred` du verbe, comme tout prédicat secondaire ([PRD-1](praedicatiuum.md#regle)).

    **GER-7.** Forme en *-ndum est* impersonnelle avec un objet à l'accusatif (*agitandum est uigilias*, *aeternas poenas timendum est*) : la forme en *-ndum* est la tête, *est* est `aux:pass` (GER-5), et l'accusatif est `obj`. Il n'y a pas de sujet. *habeo* + gérondif (*pugnandum habebam* « je devais combattre ») : le gérondif est `xcomp` de *habeo*.

    **GER-8.** Nom au génitif auprès d'un gérondif au génitif qui ne s'accorde pas avec lui (*lucis tuendi copia*, *eius uidendi cupidus*) : le gérondif suit GER-4 (`acl` du nom, `xcomp` de l'adjectif), et le génitif dépend du même nom ou adjectif, en `nmod` ou `obl:arg`. Il n'est pas `obj` du gérondif, qui demanderait l'accusatif.

**Tests.** Gérondif ou adjectif verbal : une forme neutre au singulier, sans nom accordé, est un gérondif. Une forme accordée à un nom est un adjectif verbal.

Épithète ou dominant ? Si l'adjectif verbal peut être remplacé par un adjectif en *-bilis* (*laudandus* → *laudabilis*), il est épithète (GER-6). S'il se traduit par un nom d'action (*ad pacem petendam* « pour la demande de paix »), il est dominant (GER-2).

Objet de *curo* ou prédicatif ? Si la chose résulte de l'action de l'adjectif verbal, ou si le verbe veut dire « faire faire » (*pontem faciendum curat* : le pont n'existe pas encore), c'est `xcomp` (GER-4). Si la chose existe déjà et que le verbe la donne, l'envoie ou la reçoit (*filium adoptandum dedit*), c'est `advcl:pred` (GER-6).

**Fondements.** Pinkster (II, § 14.14 ; § 15.135–15.142) décrit les propositions gérondives et les propositions à adjectif verbal « dominantes ». Ce sont des propositions dont l'adjectif verbal est le prédicat et le nom le sujet, comme *ab urbe condita* pour le participe (§ 15.132). Pinkster les oppose ainsi à un groupe nominal épithète. Une proposition qui a son propre sujet est `ccomp`, et non `xcomp` ([GEN-11](principia.md#regle)), d'où GER-4. Au § 15.141, il donne la proposition à adjectif verbal comme argument au datif (*bello gerendo M. Catonem praefecisti*, Cic. *Dom.* 20) et comme attribut au génitif (ex. i, Cic. *Ver.* 2.132). Il y limite l'emploi comme objet à *curo*, *do* et *loco*, dont l'objet est le plus souvent le résultat de l'action (« effected »), et l'oppose au prédicat secondaire, dont l'objet existe avant elle (« affected »). Ce prédicat secondaire est décrit au § 21.9 : *do*, *mitto*, *rogo*, *suscipio*, et *habeo* (*agrum colendum habebat*, Ter. *Ph.* 364–365) ; il s'accorde avec l'objet, ou avec le sujet au passif (Cic. *Mur.* 3). Un prédicat secondaire dépend du verbe (PRD-1), d'où `advcl:pred`. L'épithète est décrite au § 11.44 du vol. I : l'adjectif verbal y vient presque toujours d'un verbe d'appréciation (*contemnendus*, *laudandus*, *mirandus*, mais pas *aedificandus*) et a le sens d'un adjectif en *-bilis*. *ius iurandum*, formule figée par l'usage, suit la même analyse. Il range la périphrase *laudandus sum* parmi les emplois auxiliaires de *sum* (I, § 4.93). UD rattache en `mark` un mot qui introduit une proposition, même s'il s'agit d'une préposition. La distinction morphologique `Ger` / `Gdv` est celle des deux formats d'origine, de CIRCSE et de PROIEL.

GER-7 suit I, § 5.39 et 5.41. GER-8 suit II, § 17.18 : *tuendi* dépend de *copia*, et *lucis* complète l'ensemble. L'attribut au datif est décrit en II, § 15.137.

**Par rapport à adnotationes-latinae.** La morphologie et la périphrase sont celles de la norme. La norme ne règle pas l'adjectif verbal accordé hors de la périphrase. GER-2 en fait la tête, comme le participe dominant de [PTC-3](participium.md#regle) : **écart validé** (11 décembre 2026). La norme écrite ne réglait pas le groupe prépositionnel. GER-3 tranche pour `mark`, comme CIRCSE, LLCT et UDante, et contre PROIEL et ITTB (`case`).

## En bref

| Norme | Morphologie | *ad (pacem) petendam* | *delenda est* |
|---|---|---|---|
| [CIRCSE](../normes/circse.md) | `VerbForm=Ger` / `VerbForm=Gdv` (le plus souvent) | forme en *-nd-* tête, préposition `mark` (3 cas seulement) | adjectif verbal tête, *sum* `aux:pass` |
| [PROIEL (UD)](../normes/proiel-ud.md) | `VerbForm=Ger` / `VerbForm=Gdv` | forme en *-nd-* tête, préposition **`case`**, le nom en `nsubj` | adjectif verbal tête, *sum* `cop` |
| [ITTB](../normes/ittb.md) | `VerbForm=Part`, `Aspect=Prosp`, `Voice=Pass` : pas de distinction | forme en *-nd-* tête, préposition **`case`**, le nom en `obj` ou `nsubj:pass` | adjectif verbal tête, *sum* `aux:pass` |
| [LLCT](../normes/llct.md), [UDante](../normes/udante.md) | `VerbForm=Part`, `Aspect=Prosp`, `Voice=Pass` | forme en *-nd-* tête, préposition **`mark`** ; mais dans un quart (UDante) à un tiers (LLCT) des cas, le nom est tête et l'adjectif verbal `acl` | adjectif verbal tête, *sum* `aux:pass` (UDante) |
| [Perseus](../normes/perseus.md) | `VerbForm=Part`, `Aspect=Prosp`, `Voice=Pass` | variable (peu d'exemples) | adjectif verbal tête, *sum* `aux:pass` |
| [LDT](../normes/ldt.md) | mode `d` (gérondif) / `g` (adjectif verbal) dans l'étiquette | la préposition est tête (`AuxP`) ; sous elle, le plus souvent la forme en *-nd-*, parfois le nom avec l'adjectif verbal en `ATR` | *sum* tête, adjectif verbal `PNOM` |
| [PROIEL](../normes/proiel.md) | mode `d` / `g` dans l'étiquette | la préposition est tête ; la forme en *-nd-* en dépend (`obl`) | *sum* tête, adjectif verbal `xobj` |
| [adnotationes-latinae](../normes/adnotationes.md) | comme CIRCSE : `Ger` / `Gdv` ; UPOS VERB, lemme du verbe | non tranché par la norme écrite | adjectif verbal tête, *sum* `aux:pass` |

### Points de divergence

- **La distinction morphologique** existe dans les deux formats d'origine (LDT et PROIEL), et en UD dans CIRCSE et PROIEL. Elle est perdue dans Perseus, ITTB, LLCT et UDante, qui rendent les deux formes comme un participe « prospectif » passif (`Aspect=Prosp`, comme le participe futur, mais avec `Voice=Pass`). Pour y retrouver un gérondif, il faut ajouter le contexte (neutre singulier sans nom accordé).
- **Le groupe prépositionnel** : tous les treebanks UD font le plus souvent de la forme en *-nd-* la tête du groupe. Ils diffèrent par la relation de la préposition. PROIEL et ITTB la traitent comme devant un nom (`case`). LLCT, UDante, CIRCSE et Perseus la traitent comme une conjonction qui introduit une proposition (`mark`). LLCT garde en outre souvent la structure nominale (*pacem* tête, *petendam* `acl`). Groupes prépositionnels avec gérondif ou adjectif verbal, dans les données UD 2.18 :

  | Structure | CIRCSE | Perseus | PROIEL | ITTB | LLCT | UDante |
  |---|---:|---:|---:|---:|---:|---:|
  | forme en *-nd-* tête, préposition `case` | 0 | 5 | 262 | 833 | 0 | 0 |
  | forme en *-nd-* tête, préposition `mark` | 3 | 11 | 0 | 23 | 359 | 68 |
  | nom tête, préposition sur le nom | 0 | 3 | 30 | 74 | 233 | 21 |

- **La périphrase obligative** : voir la fiche [Copule](copula.md).

## Fréquences

Toutes les formes en *-nd-* reconnues par leurs traits : catégorie, traits et relation.

--8<-- "gerundium-gerundivum-frequences.fr.md"

## Exemples

Le mot en couleur est le gérondif ou l'adjectif verbal, avec sa préposition s'il en a une.

--8<-- "gerundium-gerundivum-exemples.fr.md"
