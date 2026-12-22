# Dislocation, parenthèse, ponctuation et racine

*Cancer ater, is olet*, *De forma, ouem esse oportet corpore amplo*, *quocumque introieritis in domum, illic manete*, *pretium recepi, argento soledos dece*, *Sed (balbi non sumus) ad rem redeamus*, *pone, precor, tumores* : certains constituents sont hors de la proposition. Ils la précèdent (thème), la suivent (queue) ou s'y insèrent (parenthèse). UD dispose pour eux de `dislocated` et de `parataxis`. La présente fiche dit quand les employer. Elle fixe aussi le rattachement de la ponctuation, le choix de la racine, et le traitement des lacunes et des répétitions de copiste.

Les treebanks emploient ces relations très inégalement :

- PROIEL met en `dislocated` les relatives antéposées reprises par un démonstratif (394 cas avant la tête) ;
- LLCT met en `dislocated:obj` les précisions ajoutées après le verbe dans les chartes (519 cas) ;
- CIRCSE et PROIEL n'ont pas de ponctuation.

## Règle

!!! abstract "Norme"
    **EX-1.** Un thème, c'est-à-dire un groupe nominal placé en tête, sans fonction marquée dans la proposition qui suit et souvent repris par un pronom (*cancer ater, is olet* ; nominatif suspendu), est `dislocated` du prédicat de cette proposition, sans sous-type. Le pronom de reprise garde sa fonction (*is* `nsubj`).

    **EX-2.** Un constituant en tête qui porte une préposition ou un cas de complément (*de forma*, *ceterum de…*) n'est pas un thème : il est `obl` du prédicat principal. Une proposition en *quod ad… attinet* ou *pertinet* n'est pas non plus `dislocated` : c'est une relative, `advcl:relcl` du prédicat principal ([QQ-4](quod-quin.md#regle)).

    **EX-3.** Une relative antéposée reprise par un mot de la principale n'est pas `dislocated` :

    - reprise par un pronom (*qui… is*, *quae… ea*, *quicumque… ei*), elle est `acl:relcl` de ce pronom ([REL-1](relativa.md#regle)) ;
    - reprise par un adverbe (*ubi… ibi*, *quocumque… illic*, *cum… tum*, *ut… ita*), elle dépend du prédicat principal ([REL-2](relativa.md#regle), [CIR-3](circumstantiales.md#regle), [CIR-4](circumstantiales.md#regle)), et l'adverbe garde sa relation (`advmod:lmod`, `advmod:tmod`, `advmod`).

    **EX-4.** Une queue est un groupe ajouté après la proposition et qui désigne le même référent qu'un de ses constituants. Ce constituant décide.

    - C'est un pronom (*eum laudo, Marcum*) : le pronom remplit la fonction et le groupe la double. Il est `dislocated` du prédicat, comme le thème (EX-1), dont il est le symétrique.
    - C'est un nom (*pretium recepi, argento soledos dece*) : le groupe le précise. Il en est l'`appos` ([NOM-3](nomen.md#regle)), même séparé par le verbe.

    Une proposition qui développe un pronom (*hoc scio, eum uenisse*) reste `acl` de ce pronom ([QQ-3](quod-quin.md#regle)). Une queue introduite par *dico* (« je veux dire ») a *dico* pour tête, en `parataxis`.

    **EX-5.** Une parenthèse, c'est-à-dire une phrase ou une proposition insérée sans lien grammatical (*balbi non sumus*, *nec quisquam alius affuit*), est `parataxis` du prédicat de la proposition hôte. Exceptions :

    - les verbes d'opinion ou de demande en incise (*credo*, *opinor*, *precor*, *quaeso*, *amabo*) relèvent d'[OR-4](oratio.md#regle) ;
    - *inquit* relève d'[OR-1](oratio.md#regle) ;
    - les apostrophes et jurons relèvent de [VOC-1](uocatiuus.md#regle) et [VOC-3](uocatiuus.md#regle) ;
    - les reformulations relèvent de [PAR-5](particulae.md#regle).

    **EX-6.** Ponctuation (norme adnotationes-latinae) : chaque signe est `PUNCT`, de lemme sa forme, en `punct`, et n'a jamais de dépendant. On le rattache selon le premier de ces cas qui s'applique :

    - le signe final se rattache à la racine, même après une subordonnée ou une apostrophe ;
    - les signes appariés (parenthèses, tirets, guillemets) se rattachent tous deux à la tête de l'unité qu'ils encadrent, et un signe qui ferme une unité subordonnée, une apposition, une apostrophe ou une parenthèse se rattache à la tête de cette unité (*Caesar, qui uenit, et Pompeius* : la seconde virgule va à *uenit*) ;
    - un signe qui sépare des conjoints se rattache au conjoint qui suit (*uenit, cum uidisset, fugit* : la première virgule va à *fugit*) ;
    - un signe qui ouvre une unité subordonnée, une apposition, une apostrophe ou une parenthèse se rattache à la tête de cette unité ;
    - dans tous les autres cas, le signe se rattache au nœud le plus haut qui garde l'arbre projectif.

    **EX-7.** Racine : chaque phrase a une seule racine, le prédicat de sa proposition principale. S'il y a plusieurs principales coordonnées, c'est le premier conjoint ([CO-1](coordinatio.md#regle)). Une phrase sans verbe suit [SV-1](sine-verbo.md#regle) à [SV-3](sine-verbo.md#regle). La phrase est délimitée par le point, le point d'interrogation et le point d'exclamation de l'édition. Le point-virgule et le deux-points ne la coupent pas ([OR-3](oratio.md#regle)).

    **EX-8.** Lacunes et signes d'édition (*[--]*, *†*, *\*\*\**, *+*, *< >*) : `PUNCT` `punct`, rattachés selon EX-6. Un mot mutilé dont on ne peut pas dire la fonction est `X`, en `dep` du prédicat de sa proposition. C'est le seul emploi de `dep`.

    **EX-9.** Répétition ou correction de copiste conservée par l'édition (dittographie, faux départ) : la forme abandonnée est `reparandum` de celle qui la remplace. Elle garde sa catégorie et n'a pas d'autre dépendant.

    **EX-10.** Mot qui annonce une phrase : *hoc*, *illud*, *ita*, *sic* suivis, sans subordonnant, d'une proposition indépendante qui les développe (*sic est factum : seruus uenit* ; *hoc scio : non redibit*). Le mot garde sa fonction (*sic* `advmod`, *hoc* `obj`), et la proposition est `parataxis` du prédicat qui le contient. Elle n'est ni `appos` ni `ccomp`, sauf si c'est un discours direct ([OR-1](oratio.md#regle)). Avec un subordonnant ou un infinitif (*hoc scio, eum uenisse*), la proposition est `acl` du pronom ([QQ-3](quod-quin.md#regle)).

**Tests.**

1. Thème ou complément ? Si le constituant en tête porte la marque de cas ou la préposition qu'exige sa fonction dans la proposition, c'est un complément (EX-2). Sinon, s'il est au nominatif sans être le sujet, ou repris par un pronom, c'est un thème (EX-1).
2. Queue `dislocated` ou `appos` ? On supprime le groupe ajouté et on regarde ce qu'il reprend : un pronom, c'est `dislocated` ; un nom, c'est `appos` (EX-4). Un démonstratif séparé du nom qu'il détermine n'est pas repris (*hanc… urnam* « cette urne ») : il est `det` ([ORD-2](ordo.md#regle)).
3. Parenthèse ou coordination ? Si l'insertion coupe la proposition hôte, ou si elle commente l'énoncé sans le continuer, c'est une parenthèse (EX-5). Sinon, voir [CO-5](coordinatio.md#regle).

**Fondements.** Pinkster (II, § 22.13–22.16) distingue trois fonctions extérieures à la proposition. Le thème la précède et oriente le destinataire. Il est souvent repris par un pronom, et la littérature générative l'appelle « dislocation à gauche » (§ 22.14). Le cadre (« setting », comme *de forma*) n'a pas de relation grammaticale avec la proposition. La queue suit la proposition et précise un de ses constituants, « comme les appositions nominales » (§ 22.16). De là viennent EX-1, EX-4 et les tests 1 et 2. La norme s'écarte de Pinkster pour la queue d'un pronom : il la compare à une apposition, mais UD la range avec le thème, en `dislocated` (« dislocation à droite »), et la place ne doit pas changer la relation ([ORD-1](ordo.md#regle)). EX-2 traite le cadre prépositionnel comme un circonstant, parce que sa préposition porte une relation que UD peut exprimer. La parenthèse est insérée dans une unité hôte sans en affecter la structure (§ 22.44–22.45), d'où EX-5. Pinkster distingue la phrase de la proposition (§ 2.3), d'où EX-7.

UD définit `dislocated` pour les éléments antéposés ou postposés qui n'ont pas de relation centrale dans la proposition, `parataxis` pour les éléments juxtaposés ou insérés, `reparandum` pour les reprises, et `dep` pour ce qu'on ne peut pas analyser. La règle de ponctuation est celle de la norme adnotationes-latinae, qui reprend les principes d'UD.

EX-10 suit II, § 14.16 et 24.13 : le démonstratif et l'adverbe préparent la phrase qui suit, sans la subordonner.

**Par rapport à adnotationes-latinae.** La norme réserve `parataxis` à la parenthèse et à la proposition insérée, et fixe la ponctuation comme EX-6. Elle ne traite ni le thème, ni la queue, ni les lacunes. La présente fiche ne s'en écarte pas.

## En bref

| Norme | thème (*cancer ater, is…*) | relative reprise (*qui…, is*) | queue (*pretium…, soledos dece*) | parenthèse | ponctuation finale |
|---|---|---|---|---|---|
| UD (règle générale) | `dislocated` | — | `dislocated` d'un pronom, `appos` d'un nom | `parataxis` | racine |
| [CIRCSE](../normes/circse.md) | `dislocated:nsubj` | — | — | `parataxis` | pas de ponctuation |
| [Perseus](../normes/perseus.md) | — | — | — | `parataxis` | racine |
| [PROIEL (UD)](../normes/proiel-ud.md) | `dislocated` | **`dislocated`** | — | `parataxis` | pas de ponctuation |
| [ITTB](../normes/ittb.md) | `dislocated:nsubj` | — | — | `parataxis` | racine |
| [LLCT](../normes/llct.md) | `dislocated:nsubj` | — | **`dislocated:obj`** | `parataxis` | racine |
| [UDante](../normes/udante.md) | `dislocated:obj` | — | — | `parataxis:reporting` | racine (sauf 6) |
| [adnotationes-latinae](../normes/adnotationes.md) | non précisé | non précisé | non précisé | `parataxis` | racine |

### Points de divergence

- **Relatives reprises.** PROIEL met en `dislocated` la relative antéposée reprise par un démonstratif ou un adverbe : *quocumque introieritis…, illic manete*. Cela représente 394 de ses 511 `dislocated`, les autres étant postposés.
- **Précisions des chartes.** LLCT met en `dislocated:obj` le montant ou la chose précisés après le verbe (*recepi pretium, argento soledos dece*). On en compte 519 après la tête et 177 avant.
- **Sous-types.** CIRCSE, ITTB, LLCT et UDante ajoutent à `dislocated` la fonction du pronom repris (`:nsubj`, `:obj`, `:csubj`). La règle n'emploie que `dislocated`.
- **Lacunes.** LLCT rattache les lacunes *[--]* en `dep` (124 cas après la tête). La règle en fait de la ponctuation.

## Fréquences

Chaque `dislocated`, `parataxis`, `reparandum` et `dep` est compté, avec sa position avant ou après sa tête. Est aussi compté le signe de ponctuation final de chaque phrase, selon qu'il dépend de la racine ou d'un autre mot.

--8<-- "extra-frequences.fr.md"

## Exemples

Les mots en couleur sont l'élément extérieur, ou le signe, et sa tête. Les quatre derniers exemples montrent :

- une précision de charte en `dislocated:obj` (LLCT) ;
- une relative reprise en `dislocated` (PROIEL) ;
- une lacune en `dep` (LLCT) ;
- un `reparandum` (LLCT).

--8<-- "extra-exemples.fr.md"
