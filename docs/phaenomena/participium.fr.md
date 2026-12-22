# Participe

*Possidens paelex domum*, *terribilem picea tectus caligine uultum*, *comminatus eiecit* : le participe s'accorde avec un nom, exprimé ou non, et décrit en même temps une circonstance de l'action. Est-il le dépendant du nom (épithète, `acl`) ou du verbe (apposé, prédicatif, `advcl`) ? Les treebanks latins répondent de façons très différentes, et ce point pèse lourd dans les scores : le participe est fréquent, et chaque désaccord est une erreur de tête.

## Règle

!!! abstract "Norme"
    **PTC-1.** Un participe épithète restreint ou caractérise le nom indépendamment du temps de l'action principale (*possidens paelex*, *res gestae*, *tela fabricata*). Il dépend de son nom en `acl`. Un participe `VERB` n'est jamais `amod` ; un participe lexicalisé `ADJ` (PTC-5) est `amod`, comme un adjectif (*uir doctus*).

    **PTC-2.** Un participe prédicatif (apposé) dit l'état ou l'action de son référent pendant l'action du verbe principal (*terribilem picea tectus caligine uultum*, *comminatus eiecit*, *quae hinc modo flens abiit*). Il dépend du verbe principal en `advcl:pred`, que le nom soit exprimé ou non.

    **PTC-3.** Un participe dominant porte le sens principal du groupe, et ne peut pas être retiré sans changer ce qui est dit (*ab urbe condita*, *post Christum natum*, *occisus dictator*). Il est la tête du groupe, et le nom est son sujet : `nsubj:pass` si le participe est passif (*ab urbe condita*), `nsubj` s'il est actif ou déponent (*post Christum natum*), comme dans l'ablatif absolu ([ABS-2](ablativus-absolutus.md#regle)). Le groupe est une proposition ([GEN-11](principia.md#regle)). Il en prend les relations : `advcl` s'il est circonstant, `csubj` s'il est sujet (*occisus dictator facinus uidebatur*), `ccomp` s'il est exigé par le verbe, `acl` s'il complète un nom. La préposition qui l'introduit est son `mark` ([PRE-7](praepositiones.md#regle)), comme devant l'adjectif verbal ([GER-3](gerundium-gerundivum.md#regle)). Le sujet du participe peut être lui-même une proposition, `csubj:pass` d'un participe neutre (*auditum Philippum uenire terruit eos* : *auditum* `csubj` de *terruit*, *uenire* `csubj:pass` d'*auditum*).

    **PTC-4.** Un participe substantivé prend la relation de sa fonction (`obj`, `nsubj`…). Pour sa catégorie et son lemme, voir [SUB-1](substantiuum.md#regle).

    **PTC-5.** Les participes sont `VERB`, sous le lemme du verbe. Il y a une exception : le participe lexicalisé que les sept tests formels de [LD-4](../lemmatisatio/subordinata.md#4-regles) classent `ADJ` ([LJ-5](../lemmatisatio/adiectiua.md)). Il est alors `ADJ`, sous son propre lemme. Au comparatif ou au superlatif (*doctior*), un participe est toujours `ADJ`. Coordonné à un adjectif (*doctus et prudens*), ou participe présent suivi d'un génitif que son verbe n'admet pas (*amans patriae*), il l'est s'il a une entrée d'adjectif au Vocabularium. Avec un objet, une complétive ou un agent en *ab*, il est toujours `VERB`. Hors de ces cas, seuls les participes-adjectifs `ADJ` par défaut de la liste fermée tirée du LASLA le sont (*doctus*, *notus*, *tacitus*, *apertus*, *paratus*, *sapiens*, *patiens*…) : la liste complète est donnée ci-dessous. Un participe substantivé relève de [SUB-1](substantiuum.md#regle) (PTC-4).

    **PTC-6.** Nom ou adjectif dominant sous une préposition, sans participe (*ante me censorem* « avant que je fusse censeur », *post liberam ciuitatem* « après la libération de la cité ») : même analyse que PTC-3. Le prédicat (*censorem*, *liberam*) est la tête, `advcl` ; l'autre terme est son `nsubj` ; la préposition est `mark` du prédicat. Quand le nom désigne seul un âge ou un état (*a puero*, *ab adulescentia*), il est un complément ordinaire, `obl:tmod`, et la préposition est `case`. Sans préposition, un groupe de ce type peut être sujet (*augebat metum gnarus seditionis hostis* « le fait que l'ennemi était au courant ») : *gnarus* est `csubj` d'*augebat*, et *hostis* `nsubj` de *gnarus*. On ne l'admet que si le nom seul ne peut pas être le sujet.

    **PTC-7.** Accusatif et participe après un verbe de perception ou de représentation (*tibicinam cantantem audio*, *uidi eum uenientem*, *Homerus Laertam facit colentem agrum*) : l'accusatif est `obj` du verbe, et le participe `advcl:pred` du verbe, comme tout participe prédicatif (PTC-2). Il n'est ni `xcomp` ni `ccomp`. Avec un infinitif (*audio eam cantare*), c'est une infinitive, `ccomp` ([ACI-1](accusativus-cum-infinitivo.md#regle)).

**Tests**, à appliquer dans l'ordre :

0. Le participe porte-t-il le sens principal du groupe, de sorte qu'on traduit par un nom d'action (*ab urbe condita* « depuis la fondation de la ville ») ? Si oui, on applique PTC-3.
1. Peut-on remplacer le participe par une relative restrictive (« le … qui … ») sans changer qui est désigné, et le participe garde-t-il sa valeur hors du temps de l'action principale ? Si oui, on applique PTC-1.
2. Peut-on le remplacer par une circonstancielle (« alors que / après que / parce que il … ») dont le sujet est le nom ? Si oui, on applique PTC-2.
3. Si le participe s'accorde avec un nom qui n'est pas un argument de son verbe (génitif complément d'un nom, objet d'une préposition), on applique PTC-1.
4. Si l'on reste dans le doute pour un participe accordé à un argument du verbe principal (sujet, objet, datif…) ou à un sujet non exprimé, on applique PTC-2.

**Fondements.** Pinkster (II, ch. 21) range le participe apposé parmi les prédicats secondaires (§ 21.1, ex. *flens abiit*). C'est un constituant facultatif, rapporté à un argument avec lequel il s'accorde, mais qui « n'est pas un attribut de ce constituant ». Il est valable au temps du verbe principal. Pinkster ajoute que l'analyse adverbiale ne convient pas toujours (§ 21.1). UD range le prédicatif facultatif (« depictive ») parmi les `advcl`. Le sous-type `advcl:pred` est celui de CIRCSE et d'UDante. Le rattachement au verbe est celui de PROIEL, qui distinguait déjà le prédicatif (`xadv`) de l'épithète (`atr`). Le participe dominant est décrit par Pinkster en II, § 15.132 et § 14.14. Il y voit une proposition, sujet, argument ou satellite (§ 14.14). Une proposition n'a en UD que des relations de proposition, et le mot qui l'introduit est `mark` : d'où `advcl`, `csubj`, `ccomp`, et non `obl` ou `nsubj`. LLCT et UDante annotent déjà ainsi le participe précédé d'une préposition (`mark` · `advcl`) ; PROIEL garde `case` · `advcl`.

La proposition sujet d'un participe dominant est décrite en II, § 15.133. PTC-6 suit II, § 16.98 et 16.119 (*ante me censorem*, Cic. *Sen.* 19), et II, § 15.144 pour le sujet sans préposition (Tac. *Ann.* 1.36.2), un tour rare. PTC-7 suit II, § 21.8 : Pinkster range ce participe parmi les prédicats secondaires, rapportés à l'objet, et le distingue de l'infinitive (§ 15.98).

**Par rapport à adnotationes-latinae.** C'est le principal écart. CIRCSE et la norme adnotationes-latinae rattachent au nom, en `acl`, tout participe accordé à un nom exprimé, même en hyperbate. La norme proposée rattache au verbe le participe prédicatif (PTC-2), conformément à Pinkster et à UD. `advcl:pred` ne dépend donc plus de l'expression du nom. Le même participe reçoit la même analyse, que son nom soit écrit ou non. Cet écart a été validé.

**Écart validé** (11 décembre 2026) : PTC-3 fait aussi du participe dominant (*ab urbe condita*, *post Christum natum*) la tête du groupe, avec le nom en `nsubj:pass`. La norme rattache tout participe accordé au nom en `acl`. Pinkster (II, § 15) montre que dans ce tour le participe porte le sens principal : *ab urbe condita* signifie « depuis la fondation de la ville », et non « depuis la ville fondée ». Depuis le 22 décembre 2026, ce groupe est aussi traité comme une proposition : `advcl` ou `csubj`, et la préposition est `mark` ([GEN-11](principia.md#regle)). [GER-2](gerundium-gerundivum.md#regle) applique la même analyse à l'adjectif verbal accordé (*ad pacem petendam*), que la norme ne règle pas.

??? note "Liste fermée des participes-adjectifs (LD-4, test 6)"
    Hors degré, coordination et génitif, un participe n'est `ADJ` que s'il est `ADJ` par défaut dans cette liste. Elle est tirée du LASLA ; la procédure complète est celle de [LD-4](../lemmatisatio/subordinata.md#4-regles).

    --8<-- "lemmatisatio-participia.fr.md"

## En bref

| Norme | Participe accordé à un nom exprimé | Participe sans nom exprimé (*laetus uenit*) | Participe substantivé |
|---|---|---|---|
| [CIRCSE](../normes/circse.md) | **`acl` sur le nom**, même en hyperbate | `advcl:pred` sur le verbe | selon sa fonction (`obj`, `nsubj`…) |
| [Perseus](../normes/perseus.md) | **`amod` ou `nmod`** sur le nom, ou `advcl` sur le verbe, selon l'analyse du LDT (`ATR` ou `ADV`) | `advcl` | selon sa fonction |
| [PROIEL (UD)](../normes/proiel-ud.md) | **`advcl` sur le verbe** le plus souvent ; `acl` sur le nom quand il est épithète | `advcl` | selon sa fonction |
| [ITTB](../normes/ittb.md), [LLCT](../normes/llct.md) | `acl` sur le nom | `advcl` | selon sa fonction, souvent `obl` dans ITTB |
| [UDante](../normes/udante.md) | `acl` sur le nom | `advcl:pred` | selon sa fonction |
| [LDT](../normes/ldt.md) | `ATR` (épithète) ou `ADV` (circonstant), parfois `ATV` / `AtvV` (prédicatif) | `ADV` | selon sa fonction |
| [PROIEL](../normes/proiel.md) | `xadv` sur le verbe, avec une arête secondaire `xsub` vers le nom ; `atr` pour l'épithète | `xadv` | selon sa fonction |
| [adnotationes-latinae](../normes/adnotationes.md) | `acl` sur le nom, même en hyperbate (comme CIRCSE) | `advcl:pred` (décision 25) | selon sa fonction |

`amod` est réservé aux adjectifs dans CIRCSE et dans la norme adnotationes-latinae : un participe épithète y est `acl`. Perseus, qui hérite de la relation unique `ATR` du LDT, le met en `amod` ou en `nmod`.

### Points de divergence

- **Nom ou verbe.** Le participe apposé, qui décrit le sujet au moment de l'action (*tectus caligine uultum*), dépend du nom dans CIRCSE (`acl`, 61 % des participes) et du verbe dans PROIEL (`advcl`, 69 %). Ce choix vient des formats d'origine. PROIEL a une relation propre au prédicatif, `xadv`, rattachée au verbe avec une arête secondaire vers le nom (2 907 participes dans le treebank d'origine) ; la conversion en fait `advcl`. Le LDT hésite entre `ATR` (1 222 participes dans le LDT 2.1) et `ADV` (1 134) ; Perseus en hérite le partage entre `amod` ou `nmod` d'un côté, `advcl` de l'autre.
- **`advcl:pred`.** CIRCSE réserve ce sous-type au participe dont le nom n'est pas exprimé (*laetus uenit*, *sedens digerit*). Il l'emploie pour 22 % de ses participes, et rarement pour un participe accordé à un nom exprimé.
- **`nmod` pour un épithète.** Perseus met en `nmod` 24 % de ses participes, presque autant qu'en `amod` (23 %). Ce ne sont pas, pour l'essentiel, des participes substantivés compléments d'un nom (*oculi sequentum*), mais des épithètes accordés à leur nom : *antro aperto*, *ora indignantia*, *tela fabricata*. Les deux relations rendent le même `ATR` du LDT.
- **Catégorie.** Presque tous les participes sont VERB, dans Perseus comme dans CIRCSE (Perseus : 1 277 sur 1 298 ; CIRCSE : 1 331 sur 1 363). La norme adnotationes-latinae met en ADJ, sous leur propre lemme, les participes lexicalisés qui ont un article dans le Lewis & Short (*doctus*, *notus*, *perditus*, *tacitus*), ce que ni CIRCSE ni Perseus ne font.

## Fréquences

Chaque participe (`VerbForm=Part`), hors adjectif verbal et gérondif, hors périphrases (participe avec `aux` ou `cop`), hors ablatif absolu (`advcl:abs`), racine et conjoint. Analyse : relation du participe, et catégorie de sa tête (nom au sens large, ou verbe).

--8<-- "participium-frequences.fr.md"

## Exemples

Les mots en couleur sont le participe et sa tête. Le dernier exemple, tiré des *Catilinaires*, montre un participe en `amod` dans Perseus, là où CIRCSE mettrait `acl`.

--8<-- "participium-exemples.fr.md"
