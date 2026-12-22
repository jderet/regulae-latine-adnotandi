# Génitif possessif : *eius*, *illius*

*pater eius*, *in synagoga eorum*, *patrimonium illius* : le latin n'a pas de possessif non réfléchi de la troisième personne. Pour dire « son, leur », il emploie le génitif d'un démonstratif, qui ne s'accorde pas avec le nom. *suus*, *meus*, *noster* sont au contraire des adjectifs accordés, que tous les treebanks rattachent en `det`. Le génitif *eius* est-il un déterminant possessif (`det`) ou un complément du nom au génitif (`nmod`) ?

## Règle

!!! abstract "Norme"
    **POS-1.** Un génitif de *is*, *ille*, *hic*, *ipse* ou *idem* complément d'un nom, qui désigne le possesseur et non la chose même, est `nmod`, même si sa forme coïncide avec celle du nom (*patris eius* « de son père ») : *pater eius*, *in synagoga eorum*, *patrimonium illius*. La catégorie reste `DET`, selon [DET-1](determinans.md#regle).

    **POS-2.** Un possessif (*meus*, *tuus*, *suus*, *noster*, *uester*) épithète d'un nom est `DET` `det` de ce nom. Attribut, il est la tête de la proposition, même s'il s'accorde avec le sujet ([DET-5](determinans.md#regle)) : *liber meus est* : *meus* tête, *liber* `nsubj`.

    **POS-3.** Un démonstratif au génitif qui désigne la même chose qu'un nom au génitif (*huius rei*, *eius belli* « de cette guerre ») est `det`. Test : mettre le nom au nominatif. Si le pronom devient *is*, *hic*… (*ea res*), il est `det` ; s'il reste au génitif (*pater eius*), il est `nmod` (POS-1).

    **POS-4.** Un possessif employé seul (*suos*, *meis* : « les siens », « les miens ») garde son lemme (*suus*, *meus*) et sa catégorie (`DET`). Il prend la relation de sa fonction.

    **POS-5.** Génitif apposé à un possessif (*tuum, hominis simplicis, pectus*, *mea unius opera*, *nostra omnium patria*) : le possessif vaut le génitif du pronom personnel. Le nom, l'adjectif ou le numéral au génitif qui en précise le référent est `appos` du possessif, et non `nmod` du nom. Un datif réfléchi qui renforce le possessif (*suo sibi gladio*) est `obl` du verbe.

**Tests.** On regarde l'accord. Si le génitif s'accorde avec le nom en cas, genre et nombre, on applique POS-3. Sinon, on applique POS-1. Dans *eius modi*, les deux mots sont au génitif et s'accordent : POS-3.

**Fondements.** Pinkster (I, § 3.8) sépare les adjectifs possessifs, qui s'accordent, des pronoms et déterminants. Le génitif *eius* n'est pas un possessif mais le génitif d'un pronom : il fonctionne comme un génitif complément du nom, sans accord. Pour UD, un nominal au génitif qui complète un nom est `nmod` ; `det` suppose une relation de détermination, que l'accord signale en latin. C'est l'analyse de CIRCSE (14 sur 17), Perseus (79 sur 79), ITTB (99 %) et UDante (91 %). PROIEL fait de *eius* un `det` : c'est un effet de la conversion de son `atr`.

POS-5 suit I, § 11.29 et 11.84 (*tuum, hominis simplicis, pectus*, Cic. *Phil.* 2.111), et § 11.30 pour *suus sibi*.

**Par rapport à adnotationes-latinae.** La norme fixait la catégorie (`DET`) mais pas la relation. POS-1 tranche pour `nmod`, comme CIRCSE. POS-4 suit la décision 101.

## En bref

| Norme | *pater eius* | Catégorie de *is* | *pater suus* |
|---|---|---|---|
| UD (règle générale) | `nmod` (nom ou pronom au génitif) ; `det` pour les possessifs accordés | PRON | `det` |
| [CIRCSE](../normes/circse.md) | **`nmod`** (14 sur 17) | DET chez Sénèque, PRON chez Tacite | `det` |
| [Perseus](../normes/perseus.md) | **`nmod`** (79 sur 79) | PRON (*is*), DET (*ille*, *hic*) | `det` |
| [PROIEL (UD)](../normes/proiel-ud.md) | **`det`** (94 %) ; `nmod` pour le génitif complément ou partitif | PRON | `det` |
| [ITTB](../normes/ittb.md) | `nmod` (99 %) | PRON (*is*), DET (*ipse*, *hic*) | `det` |
| [LLCT](../normes/llct.md) | `det` ou `nmod` (62 % et 38 %) | PRON (*is*), DET (*ipse*) | `det` |
| [UDante](../normes/udante.md) | `nmod` (91 %) | PRON (*is*), DET (*hic*, *ille*) | `det` |
| [LDT](../normes/ldt.md) | `ATR` | pronom | `ATR` |
| [PROIEL](../normes/proiel.md) | `atr` (possesseur) ; `narg` ou `part` (génitif complément ou partitif) | pronom | `atr` |
| [adnotationes-latinae](../normes/adnotationes.md) | non précisé | DET (décisions 16 et 17) | `det` |

### Points de divergence

- **`det` ou `nmod`.** Pour UD, un pronom au génitif reste un nominal : `nmod`. C'est le choix de CIRCSE, de Perseus, d'ITTB et d'UDante. PROIEL fait autrement. Son format d'origine sépare le génitif possesseur (`atr`), le génitif complément (`narg`) et le partitif (`part`). Sa conversion fait du premier un `det` et des deux autres un `nmod` : 907 génitifs possessifs de pronom (*eius*, *eorum*) sont `det` de leur nom, comme le serait *suus*. LLCT hésite entre les deux pour *eius* (221 `det`, 201 `nmod`).
- **Accord.** Un démonstratif accordé au génitif (*huius rei*, *eius belli*) est `det` partout. Seul le génitif non accordé est compté ici ; *eius modi* (« de cette sorte »), où les deux mots sont au génitif, est laissé de côté.
- **La catégorie ne décide pas de la relation.** CIRCSE (Sénèque) et la norme adnotationes-latinae mettent *is* en DET, mais un DET peut être `nmod` : 8 des 17 génitifs de CIRCSE sont des DET (*huius*, *ipsius*) en `nmod`. Les treebanks qui mettent *is* en PRON (Perseus, ITTB, UDante) laissent souvent *hic*, *ille*, *ipse* en DET, pour la même fonction.
- **adnotationes-latinae.** La norme fixe la catégorie (DET) mais pas la relation, et les annotations produites sont partagées : sur un échantillon de Perseus *latinLit*, *eius* non accordé est `nmod` 1 914 fois et `det` 1 086 fois. Suivre CIRCSE voudrait dire `nmod`.
- **Possessif employé seul** (*suos*, *meis* : « les siens », « les miens »). CIRCSE le range sous le pronom personnel (*sui*, *mei*, *tui*) en DET, 15 fois sur 17. Perseus et LLCT le laissent sous *suus*, *meus* (DET), PROIEL aussi, mais en PRON (145 fois). La norme adnotationes-latinae garde *suus* : la convention de CIRCSE n'apparaît que 2 fois sur 4 hors du test (décision 101).

## Fréquences

Chaque génitif de *is*, *ille*, *hic*, *iste*, *ipse* ou *idem* qui dépend d'un nom (NOUN, PROPN) qui n'est pas lui-même au génitif. Analyse : catégorie et relation du pronom.

--8<-- "possessiuus-frequences.fr.md"

## Exemples

Les mots en couleur sont le pronom et le nom dont il dépend.

--8<-- "possessiuus-exemples.fr.md"
