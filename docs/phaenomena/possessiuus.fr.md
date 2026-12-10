# Génitif possessif : *eius*, *illius*

*pater eius*, *in synagoga eorum*, *patrimonium illius* : le latin n'a pas de possessif non réfléchi de la troisième personne. Pour dire « son, leur », il emploie le génitif d'un démonstratif, qui ne s'accorde pas avec le nom. *suus*, *meus*, *noster* sont au contraire des adjectifs accordés, que tous les treebanks rattachent en `det`. Le génitif *eius* est-il un déterminant possessif (`det`) ou un complément du nom au génitif (`nmod`) ?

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
