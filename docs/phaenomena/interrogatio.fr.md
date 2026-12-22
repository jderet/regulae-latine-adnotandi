# Interrogation

*potesne ciues… uidere ?*, *num*, *nonne cotidie extirpat… ?*, *utrum… an…*, *quaeramus utrum…*, *nescio quid dicas* : le latin marque la question par une particule (*-ne*, *num*, *nonne*, *an*, *utrum*, *numquid*, *ecquid*), par un mot interrogatif (*quis*, *cur*, *quomodo*) ou par la seule intonation. La question directe est une phrase indépendante. La question indirecte est une proposition argument d'un verbe de savoir, de dire ou de demander. UD ne donne pas de relation propre aux particules interrogatives, et les treebanks latins les traitent de cinq façons au moins. Ils divergent aussi sur le découpage de *-ne* et sur *an*.

## Règle

!!! abstract "Norme"
    **INT-1.** Une question directe n'a pas de structure propre. Sa racine est le prédicat, comme dans une phrase déclarative. Un pronom ou un déterminant interrogatif (*quis*, *quid*, *qui*, *uter*, *qualis*, *quantus*, *quot*) garde sa fonction dans la phrase : `nsubj`, `obj`, `obl`, `det`, `nmod`… Un adverbe interrogatif est `ADV` :

    - `advmod:lmod` pour le lieu : *ubi*, *unde*, *quo*, *qua* ;
    - `advmod:tmod` pour le temps : *quando*, *quamdiu*, *quotiens* ;
    - `advmod` pour les autres : *cur*, *quare*, *quomodo*, *quam*, *qui* « comment ».

    *quare* et *quamobrem* sont des adverbes simples : ils ne sont pas découpés en *qua re*.

    **INT-2.** L'enclitique *-ne* est un token séparé de son hôte, dans un mot multi-tokens (*potesne* → *potes* + *ne*), comme *-que* ([CO-3](coordinatio.md#regle)). Son lemme est *ne*, il est `PART`, et il dépend du prédicat de sa proposition, non de son hôte. Il porte `discourse` dans une question directe, `mark` dans une question indirecte (INT-5).

    **INT-3.** Les particules interrogatives *num*, *nonne*, *numquid*, *ecquid*, *utrum*, *utrumne* et *an* sont `PART`. Seul *an* qui relie deux membres est un coordonnant `CCONJ` (INT-4). Elles dépendent du prédicat de la proposition qu'elles mettent en question :

    - dans une question directe : `discourse` ;
    - dans une question indirecte : `mark` (INT-5).

    *numquid*, *ecquid* et *utrumne* ne sont pas découpés. *ecquis*, *ecqui* et *numquis* sont des pronoms indéfinis interrogatifs (`PRON` seuls, `DET` avec un nom, selon [DET-3](determinans.md#regle)) et gardent leur fonction.

    **INT-4.** Question double (*utrum… an…*, *-ne… an…*, *… an…*) : le second membre est `conj` du premier ([CO-1](coordinatio.md#regle)), et *an* en est le coordonnant `CCONJ` `cc`. Il en va de même de *an* « ou » entre deux termes hors question (*duobus an tribus mensibus*). *utrum* ou *-ne* du premier membre restent `discourse` ou `mark` de ce membre. *an* est la particule `PART` `discourse` (ou `mark`) seulement quand il ouvre une question simple, sans premier membre dans la même phrase (*an amas ?*). *necne* « ou non » est le second membre réduit : c'est un adverbe (`ADV`), `conj` du premier prédicat, selon [ELL-1](ellipsis.md#regle). *anne* et *annon* sont traités comme *an*, avec *-ne* et *non* séparés.

    **INT-5.** Une question indirecte est `ccomp` du verbe qui la régit. Elle est `csubj` si elle est sujet (*incertum est utrum…*), et `csubj:pass` après un verbe passif (*quaeritur utrum…*). La particule (*-ne*, *num*, *utrum*, *an*) ou *si* interrogatif est `mark` du prédicat de la question. Le pronom ou l'adverbe interrogatif n'est pas `mark` : il garde sa fonction (INT-1), et la proposition n'a alors pas de `mark`. Une question indirecte n'est jamais une relative ([REL-5](relativa.md#regle)).

    **INT-6.** *si* interrogatif (*quaero si*, *exspecto si*, *uide si*) et *ne* non enclitique de « pseudo-interrogative » (*uide ne*) sont `SCONJ` `mark`, comme ailleurs. Seule la relation de leur proposition change : `ccomp`, et non `advcl`.

    **INT-7.** *nescio quis*, *nescio quid*, *nescio qui* + nom, *nescio quomodo*, *nescio an* employés comme indéfinis, en tant que constituant d'une autre proposition et sans verbe propre (*grande nescio quid parat*, *nescio qua dulcedine*), forment une expression figée. *nescio* en est la tête : il prend la relation du constituant entier (`obj`, `det`, `advmod`…), et le mot interrogatif dépend de lui en `fixed`. Dès que l'interrogatif a son propre verbe (*nescio quid dicas*), on applique INT-5.

    **INT-8.** Une question sans verbe (*quid ?*, *quid tum ?*, *cur ?*, *quo mihi fortunam ?*) suit [SV-1](sine-verbo.md#regle) et [ELL-1](ellipsis.md#regle) : le reste promu est la racine. *quid ?* seul est un `PRON` racine.

    **INT-9.** Une exclamation (*quam magnus !*, *ut…!*, *qualis artifex pereo !*) se traite comme une question directe : *quam* et *ut* exclamatifs sont `ADV` `advmod` du mot qu'ils modifient, et *qualis* garde sa fonction.

    **INT-10.** Accusatif proleptique (« pseudo-objet ») : un accusatif du verbe principal qui est en même temps le sujet de la proposition objet (*nosti Marcellum quam tardus sit*) est `obj` du verbe principal. La proposition reste `ccomp` ([INT-5](interrogatio.md#regle), [UT-1](ut-completiva.md#regle)), et on ne lui restitue pas de sujet ([GEN-7](principia.md#regle)).

    **INT-11.** *si*, *quasi*, *tamquam* : argument ou circonstant. La proposition est `ccomp` quand elle est l'argument du verbe : *si* après *exspecto*, *conor*, *miror* (*miror si uenit*), *quasi* et *tamquam* après *simulo*, *arguo*, *respondeo* (*simulat quasi eat*). Elle est circonstant dans les autres cas : *si* « pour voir si, au cas où » après un verbe d'action (*circumfunduntur, si aditum reperiant*) est `advcl`, de même que *si* après *mirum est* et *interest* ; *quasi* et *tamquam* de comparaison sont `advcl:cmp` ([COR-1](correlatiuae.md#regle)).

**Tests.**

1. Question ou relative autonome ? Si l'on peut placer *utrum* ou paraphraser par « la question de savoir », ou si le mode est le subjonctif après un verbe de savoir ou de dire, c'est une question indirecte (INT-5). Si l'on peut paraphraser par « ce que », « celui qui », c'est une relative autonome ([REL-2](relativa.md#regle)). Ainsi, *nescio quid dicas* est une question indirecte, et *facio quod dicis* est une relative.
2. *an* coordonnant ou particule ? S'il y a dans la phrase un premier membre de question (avec ou sans *utrum* / *-ne*), *an* est `cc` (INT-4). Sinon il est `discourse` (question directe) ou `mark` (question indirecte).
3. *ne* enclitique ou conjonction ? Si *ne* est soudé au mot précédent dans le texte et qu'il ne s'agit pas de *neque* / *nec*, c'est l'enclitique interrogatif (INT-2). S'il est un mot séparé en tête de proposition, c'est la conjonction *ne* ([UT-1](ut-completiva.md#regle)).
4. *nescio quis* figé ou libre ? S'il n'y a pas de verbe après le mot interrogatif et que l'ensemble peut être remplacé par *aliquis*, *aliquid* ou *aliquo modo*, on applique INT-7.

**Fondements.** Pinkster (I, ch. 6) traite les questions comme un type de phrase. Il distingue les questions totales, avec ou sans particule (§ 6.8–6.18), les questions partielles introduites par un interrogatif (§ 6.19) et les questions multiples (§ 6.20). *-ne* (§ 6.11), *nonne* (§ 6.12), *num* et *numquid* (§ 6.13), *an* (§ 6.14) et *utrum* (§ 6.16), qui se soude à *-ne* « en une seule particule *utrumne* » (§ 6.20), y modifient la force illocutoire de la phrase. Ce ne sont ni des arguments ni des satellites du prédicat, d'où `discourse` dans les questions directes. Dans les questions indirectes (II, § 15.45–15.60), les mêmes particules introduisent une proposition argument (§ 15.51–15.56), ce qui est le rôle d'un subordonnant, d'où `mark`. Pinkster le montre par la fréquence : dans les questions directes, la particule est très souvent omise ; dans les questions indirectes, son absence est rare (§ 15.49), et pour cause : « avec la plupart des verbes recteurs, une subordonnée sans marque de subordination serait ambiguë » (§ 15.50). La particule n'y modifie plus la force d'une phrase, puisque la proposition n'a pas de force propre : elle signale la subordination. Pinkster range d'ailleurs *si* parmi ces « particules de question indirecte » au même titre que *-ne* (§ 15.57), et *si* est `SCONJ` `mark` dans tous les treebanks (124 cas). Une même fonction doit recevoir une même relation. La particule garde sa catégorie `PART`, car c'est le même mot que dans la question directe, et UD admet `PART` en `mark`. *si* interrogatif apparaît dans ce rôle (§ 6.17, § 15.57), ainsi que *ne* non enclitique (§ 15.58). Les interrogatifs des questions partielles indirectes ont une fonction dans leur proposition (§ 15.60), comme les relatifs. Pour les questions doubles, Pinkster décrit *an* comme liant le second membre au premier (§ 6.20). Il le range aussi parmi les coordonnants disjonctifs (II, § 19.43), employé « rarement » au sens de *aut* dès Cicéron (*duobus an tribus mensibus*, Cic. Fam. 13.29.4). Dans ce rôle *an* est un coordonnant, d'où `CCONJ` `cc`, comme dans LLCT et PROIEL. Quand il ouvre une question simple, c'est une particule qui modifie la force de la phrase (§ 6.14), d'où `PART`. Les questions elliptiques sont décrites au § 6.25, les exclamations au § 6.35. Pinkster appelle « pseudo-objet » l'accusatif proleptique : un argument de la proposition principale, alors que la proposition subordonnée est elle-même l'objet (I, § 9.17), d'où INT-10.

UD réserve `mark` aux mots qui introduisent une proposition subordonnée, et `discourse` aux particules qui ne jouent aucun rôle syntaxique dans la proposition. Les directives générales prévoient que les particules interrogatives d'une question indirecte (comme *whether* et *if* en anglais) sont `mark`. Les enclitiques sont découpés en mots multi-tokens dans la norme [adnotationes-latinae](../normes/adnotationes.md).

INT-11 suit II, § 15.40–15.44 (propositions arguments en *si*, *quasi*, *tamquam*), qui range *mirum est si* parmi les conditionnelles (§ 15.42), et § 16.59 (*si* de but).

**Par rapport à adnotationes-latinae.** La norme met *-ne* et *num* interrogatifs en `PART` `discourse` et découpe les enclitiques, comme INT-2 et INT-3. **Écart validé** (12 décembre 2026) : la chaîne d'adnotationes fait d'*an* un `PART` dans tous les cas, alors qu'INT-4 en fait un `CCONJ` quand il est `cc`. **Écart validé** (12 décembre 2026) : dans une question indirecte, INT-5 fait de la particule (*-ne*, *num*, *utrum*, *an*) le `mark` de la proposition, alors que la norme garde `discourse` dans tous les emplois. Les treebanks sont partagés : pour *num*, *utrum* et *an* en question indirecte, 23 `mark` (CIRCSE, Perseus, ITTB *an*, UDante *utrum*), 7 `discourse` (UDante, CIRCSE), 38 `advmod` (ITTB *utrum*, PROIEL). Pinkster traite ces particules comme les marqueurs des questions indirectes (§ 15.51–15.56), au même titre que *si* interrogatif, qui est `SCONJ` `mark`.

## En bref

| Norme | *-ne* | *num*, *nonne* | *an* (question double) | *utrum* (indirecte) | *nescio quid* figé |
|---|---|---|---|---|---|
| UD (règle générale) | — | `discourse` ; `mark` en indirecte | `cc` | `mark` | `fixed` |
| [CIRCSE](../normes/circse.md) | découpé, `PART` `discourse` | `PART` `discourse` | **`PART` `cc`** | `SCONJ` `mark` | `ccomp:relcl` |
| [Perseus](../normes/perseus.md) | souvent soudé à l'hôte (*Legesne*) | `PART` `discourse` | **`SCONJ` `cc`** | — | — |
| [PROIEL (UD)](../normes/proiel-ud.md) | soudé | **`ADV` `advmod`** (*num*, *numquid*) ; `ADV` `discourse` (*nonne*) | `CCONJ` `cc` | `ADV` `advmod` | **`fixed`** sous *nescio* |
| [ITTB](../normes/ittb.md) | soudé | *nonne* `ADV` `advmod:emph` | `SCONJ` `mark` | **`ADV` `advmod`** | — |
| [LLCT](../normes/llct.md) | soudé | — | `CCONJ` `cc` | — | — |
| [UDante](../normes/udante.md) | découpé, `PART` `discourse` | `PART` `discourse` | `PART` `discourse` ou `CCONJ` `cc` | **`SCONJ` `mark`** | `acl` |
| [adnotationes-latinae](../normes/adnotationes.md) | découpé (mot multi-tokens) | non précisé | non précisé | non précisé | non précisé |

### Points de divergence

- **Découpage de *-ne*.** CIRCSE et UDante découpent *-ne* et en font un `PART` `discourse`, rattaché au prédicat le plus souvent (CIRCSE 17 cas sur 28 pour la racine). Les autres treebanks laissent *-ne* soudé à son hôte (*Legesne* est un seul token dans Perseus). Le mot interrogatif n'y est alors pas représenté du tout.
- **Catégorie des particules.** *num*, *nonne* et *numquid* sont `PART` dans CIRCSE, Perseus et UDante, `ADV` dans PROIEL et ITTB. La relation suit : `discourse` dans les premiers, `advmod` (ou `advmod:emph` pour *nonne* dans ITTB) dans les seconds. PROIEL donne toutefois `discourse` à *nonne* (56 cas sur 60).
- ***an*.** C'est le mot le plus dispersé. Il est `PART` `cc` dans CIRCSE, `SCONJ` `cc` dans Perseus, `CCONJ` `cc` dans PROIEL et LLCT, `SCONJ` `mark` dans ITTB, et `PART` `discourse` dans UDante, même dans une question double. Dans LLCT, *an* est aussi l'abréviation de *annus* (`DET` `det` 17 fois), écartée ici.
- ***utrum*.** `ADV` `advmod` dans ITTB (*utrum christus… apparebit*, 56 cas, au début des articles de saint Thomas) et PROIEL, `SCONJ` `mark` dans UDante.
- ***nescio quid*.** Seul PROIEL emploie `fixed`. Les autres analysent *nescio* comme un verbe à part entière, rattaché en `acl`, `conj` ou `ccomp:relcl`.

## Fréquences

Chaque particule interrogative : *-ne* découpé de son hôte (hors *neque* et *nec*), *num*, *nonne*, *an*, *utrum*, *numquid*, *ecquid*, *necne*. *an* déterminant ou préposition, abréviation des chartes de LLCT, est laissé de côté. Analyse : catégorie et relation de la particule, puis relation de la proposition dont elle dépend (`root` pour une question directe, `ccomp` ou `csubj` pour une question indirecte, `conj` pour le second membre d'une question double).

--8<-- "interrogatio-frequences.fr.md"

## Exemples

Les mots en couleur sont la particule et le prédicat dont elle dépend. Le choix favorise *-ne*, *num* et *utrum*. Les trois derniers exemples montrent *an* `PART` `cc` dans CIRCSE, *numquid* `ADV` `advmod` dans PROIEL et *utrum* `SCONJ` `mark` d'une question indirecte dans UDante.

--8<-- "interrogatio-exemples.fr.md"
