# Gérondif et adjectif verbal

*ars amandi*, *ad pacem petendam*, *Carthago delenda est* : le gérondif (nom verbal : *amandi*) et l'adjectif verbal en *-ndus* (gérondif adjectival : *petendam*, *delenda*) partagent la même forme. Ils posent trois questions aux normes : faut-il les distinguer dans la morphologie ? Dans *ad pacem petendam*, qui est la tête, le nom ou l'adjectif verbal ? Et la préposition y est-elle `case`, comme devant un nom, ou `mark`, comme devant une proposition ?

## Règle

!!! abstract "Norme"
    **GER-1.** Gérondif et adjectif verbal sont `VERB`, sous le lemme du verbe. Le gérondif a `VerbForm=Ger`, l'adjectif verbal `VerbForm=Gdv`.

    **GER-2.** L'adjectif verbal accordé à un nom forme une proposition « dominante » dont il est la tête (*ad pacem petendam* : *petendam* tête). Le nom est son sujet en `nsubj:pass`. Il en va de même au génitif (*pacis petendae causa*) et au datif. Il en va autrement quand le groupe est l'argument d'un verbe (*curo pontem faciendum*) : le nom est alors l'objet du verbe (GER-4). Dans *ab urbe condita*, le participe parfait est traité de même ([PTC-3](participium.md#regle)).

    **GER-3.** Une préposition qui introduit un gérondif ou un adjectif verbal (*ad*, *in*, *de*, *ob*) est `mark` de la forme en *-nd-*. Le gérondif garde ses compléments verbaux (*ad pugnandum*, *cupiditas agros uastandi* : *agros* `obj`).

    **GER-4.** Relation du groupe dans la phrase :

    - circonstant du verbe (but, moyen) : `advcl` ;
    - complément d'un nom (*ars dicendi*, *causa*) : `acl` ;
    - complément d'un adjectif (*cupidus uidendi*) : `xcomp` ;
    - argument d'un verbe (*curo pontem faciendum*) : `xcomp`, avec l'objet du verbe en `obj`.

    **GER-5.** Périphrase obligative (*delenda est Carthago*) : l'adjectif verbal est tête, *sum* est `aux:pass` ([COP-3](copula.md#regle)). Le datif d'agent est `obl:agent` ([AG-2](agens.md#regle)).

**Tests.** Gérondif ou adjectif verbal : une forme neutre au singulier, sans nom accordé, est un gérondif. Une forme accordée à un nom est un adjectif verbal.

**Fondements.** Pinkster (II, § 14.14 ; § 15.135–15.142) décrit les propositions gérondives et les propositions à adjectif verbal « dominantes ». Ce sont des propositions dont l'adjectif verbal est le prédicat et le nom le sujet, comme *ab urbe condita* pour le participe (§ 15.132). Pinkster les oppose ainsi à un groupe nominal épithète. Il range la périphrase *laudandus sum* parmi les emplois auxiliaires de *sum* (I, § 4.93). UD rattache en `mark` un mot qui introduit une proposition, même s'il s'agit d'une préposition. La distinction morphologique `Ger` / `Gdv` est celle des deux formats d'origine, de CIRCSE et de PROIEL.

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
