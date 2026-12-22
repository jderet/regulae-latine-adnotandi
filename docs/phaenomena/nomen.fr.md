# Groupe nominal

*urbs Roma*, *Chrysopolim, urbem in Arabia*, *piscatores hominum*, *uir summa uirtute*, *multi militum*, *nihil noui*, *amor in patriam*, *nos consules* : un nom peut avoir pour dépendants un autre nom au même cas (apposition), un génitif, un ablatif de qualité ou un groupe prépositionnel. UD donne `nmod` à tout dépendant nominal d'un nom, et `appos` au second de deux noms qui désignent la même entité. Les treebanks s'accordent sur le génitif (`nmod`, plus de 95 % partout). Ils divergent sur l'apposition (`appos`, `nmod`, `flat`), sur la tête des appositions et sur les génitifs des pronoms.

## Règle

!!! abstract "Norme"
    **NOM-1.** Tout dépendant nominal d'un nom est `nmod`, sans sous-type, quel que soit son sens. Cela vaut pour le génitif : possession, sujet, objet, partitif, qualité, définition, matière (*piscatores hominum*, *amor patriae*, *uir magni ingenii*, *urbs Romae*). Cela vaut aussi pour l'ablatif de qualité (*uir summa uirtute*), pour le datif adnominal et pour le groupe prépositionnel (*amor in patriam*, *liber de amicitia*). Les génitifs de *is*, *ille*, *hic* relèvent de [POS-1](possessiuus.md#regle) (`nmod`), les possessifs de [POS-2](possessiuus.md#regle) (`det`).

    **NOM-2.** Dans un groupe partitif, le mot de quantité est la tête : *multi militum*, *pars exercitus*, *nihil noui*, *quis nostrum*, *unus ex illis*, *duo milia passuum*, *satis pecuniae* ([OBQ-4](obliqui.md#regle)). Le génitif ou le groupe en *ex* / *de* est `nmod` de ce mot, et c'est ce mot qui porte la relation du groupe. Après un superlatif ou un adjectif (*fortissimi omnium*, *primus omnium*), le génitif partitif est `obl` de l'adjectif.

    **NOM-3.** Deux noms au même cas, qui désignent la même entité, sans conjonction ni copule, forment une apposition : *urbs Roma*, *Tarquinius rex*, *flumen Rhenus*, *Petrus apostolus*, *dominus Iesus*. Le premier est la tête, le second dépend de lui en `appos`, quel que soit l'ordre du nom commun et du nom propre. L'apposition détachée (*Chrysopolim cepere, urbem in Arabia*) est aussi `appos` du nom qu'elle reprend, même à distance. Le nom de lieu après *in loco*, *in uico*, *in fundo* (*in loco Padule*) est `appos`.

    **NOM-4.** Exceptions à NOM-3 :

    - les éléments d'un nom propre composé (*Marcus Tullius Cicero*) sont `flat:name` (fiche des noms propres) ;
    - un nom borné au temps de l'action (*consul*, *puer*, *dux*, « quand il était consul ») est un prédicat secondaire, `advcl:pred` du verbe ([PRD-1](praedicatiuum.md#regle), test 3) ;
    - un nom au même cas qui désigne une mesure (*farinam libras quattuor*) est `nmod` (apposition partitive).

    **NOM-5.** Un nom accordé avec un pronom personnel exprimé (*nos consules*, *ego Lemiso*, *uos philosophi*) suit la même alternative. S'il identifie le référent, il est `appos` du pronom. S'il est borné au temps de l'action (*nos consules perferemus*, « en tant que consuls »), il est `advcl:pred`. Avec un sujet non exprimé, le même test s'applique : le nom au nominatif est `nsubj` s'il identifie le référent (*philosophi sumus exorti*, *Themistocles ueni*), et `advcl:pred` s'il est borné au temps de l'action (*quaestorem consul ornaram*, [PRD-1](praedicatiuum.md#regle)).

    **NOM-6.** Un adverbe qui modifie un nom, un quantificateur ou un nombre dans un groupe nominal (*non ita multi*, *circiter mille*, *paene omnes*, *sane pauci*) dépend en `advmod` du mot qu'il modifie : *multi*, *mille* ([PRE-4](praepositiones.md#regle)), *omnes*, *pauci*. Un adjectif est `amod`, un participe `acl` ([PTC-1](participium.md#regle)).

    **NOM-7.** Une apposition de proposition, c'est-à-dire un groupe nominal qui juge toute une proposition (*rem non difficilem*, *id quod non spero*), dépend du prédicat de cette proposition en `advcl:pred` : c'est un prédicat secondaire dont le sujet est le fait lui-même. `appos` ne relie que deux groupes nominaux (NOM-3). Une relative autonome dans ce rôle (*quod non spero*) est de même `advcl:relcl` ([REL-2](relativa.md#regle)).

    **NOM-8.** *partim* est `ADV`, en `advmod` du prédicat de chaque membre (*partim in pompa, partim in acie*). Suivi d'un génitif partitif dont il désigne une partie (*eorum partim … uoluerunt*), il est la tête du groupe ([NOM-2](nomen.md#regle)) et prend la relation de sa fonction (`nsubj`). Le génitif est son `nmod`.

    **NOM-9.** Termes distributifs. *alius alium*, *alter alterum*, *quisque*, *uterque* avec un verbe au pluriel (*alius alium percontamur*, *pro se quisque pugnant*) disent comment l'action se répartit dans le sujet : le nominatif est `advcl:pred` du verbe ([PRD-1](praedicatiuum.md#regle)), et l'autre terme garde sa fonction (*alium* `obj`). Avec un verbe au singulier, le nominatif est le sujet (`nsubj`). Quand les parties développent un nom du même cas (*classes, alteram Misenensem, alteram Rauennatem*), la première est `appos` du nom (NOM-3) et les suivantes `conj` de la première.

    **NOM-10.** Compléments d'un nom d'action. Ils gardent le cas ou la préposition qu'ils auraient avec le verbe (*receptui signum*, *domum reditus*, *supplicatio dies quindecim*, *hanc rem curatio*), mais dépendent du nom en `nmod`, jamais en `obj` ni en `obl` (NOM-1). Un adverbe y est `advmod` (NOM-6 : *bis die frictio*, *deinceps anni*).

    **NOM-11.** Neutre, adverbe de lieu ou de quantité + génitif (*hoc noctis*, *id aetatis*, *quid noui*, *ubi terrarum*, *largiter auri*) : le premier mot est la tête, avec la relation de sa fonction, et le génitif est `nmod` (NOM-2). Il en va de même de *intus*, *foras*, *longe* et *altrinsecus* avec un génitif (*intus aedium*) : ils restent `ADV`, et ne sont pas `case`. *id aetatis*, *id temporis* adverbiaux sont `obl` ou `obl:tmod`. Un adjectif accordé au neutre (*quid laetabile*, *nihil magnificum*) est `amod` du pronom. Les adjectifs *summus*, *medius*, *extremus*, *reliquus* « le haut de, le milieu de » (*summus mons*) sont épithètes du nom, qui reste la tête.

    **NOM-12.** Énallage. Un adjectif accordé avec un nom, mais qui qualifie par le sens un autre nom du groupe (*Alexandri Phrygio sub pectore*, *angusti claustra Pelori*), est `amod` du nom avec lequel il s'accorde. On ne le rattache pas à l'autre. De même, quand un adjectif épithète vaut un génitif (*pugna Cannensis*, *erilis filius*), il reste `amod`.

**Tests.**

1. Apposition ou complément ? Les critères de Pinkster (§ 11.80) : même fonction, même cas, même référent, et chacun des deux noms peut être supprimé sans changer la structure. Si tous sont remplis, c'est `appos`. Si les noms ont des cas différents, c'est `nmod`.
2. Apposition ou prédicat secondaire ? Si l'on peut paraphraser par « quand il était… », « en tant que… », c'est `advcl:pred`. Sinon c'est `appos`.
3. Tête du partitif ? Le mot qui s'accorde avec le verbe ou qui porte le cas exigé par la phrase est la tête. Dans *multi militum ceciderunt*, c'est *multi*.

**Fondements.** Pinkster (I, § 11.79–11.90) définit l'apposition nominale par quatre critères (§ 11.80) : même fonction, possibilité d'omettre l'un ou l'autre, même référent, et donc même cas. C'est le test 1. Il distingue l'apposition restrictive (nom propre + nom de fonction ou de parenté, § 11.81), non restrictive (§ 11.82), avec une première ou deuxième personne non exprimée (§ 11.86), d'où NOM-5. Il traite aussi l'apposition partitive des noms de mesure (§ 11.88) et l'apposition de proposition (§ 11.90), d'où NOM-7. La norme s'écarte ici du nom qu'il lui donne : UD réserve `appos` à deux groupes nominaux, et un groupe qui juge un fait en est le prédicat. L'ordre *urbs Roma* est de loin le plus fréquent (plus de 150 contre 1, § 11.81), mais l'ordre est libre. Pour que la règle ne dépende pas du sens, NOM-3 prend toujours le premier nom pour tête, comme le veut UD. Les arguments adnominaux des noms verbaux (*amor patriae*, *amor in patriam*) sont décrits aux § 11.70–11.74, et l'ambiguïté entre prédicat secondaire et apposition au § 21.21. *partim* « en partie » partage pour Pinkster certains traits du nom *pars* : il peut porter un génitif partitif et commander l'accord au pluriel (I, § 13.38 : *eorum partim … voluerunt*), d'où NOM-8. Les treebanks en font un `ADV` `advmod` (ITTB 14 fois, PROIEL 11 fois).

UD définit `appos` comme un nom qui suit immédiatement un autre nom et le définit ou le modifie. La relation va toujours de gauche à droite. `nmod` couvre tout autre dépendant nominal d'un nom. Les six treebanks annotent le génitif adnominal en `nmod` (CIRCSE 1 044 cas sur 1 048, ITTB 15 895 sur 16 439).

NOM-9 suit I, § 5.26, 11.85 et 13.11, et II, § 21.23. NOM-10 suit I, § 11.65–11.72. NOM-11 suit I, § 11.13, 11.59–11.60 et 11.77. *intus aedium* (Apul. *Met.* 8.29.6) et les adverbes de même emploi sont décrits en I, § 12.27.

NOM-12 suit I, § 11.78 (Lucr. 1.474 ; Verg. *Aen.* 3.411) : l'adjectif est transféré à l'autre nom, et Pinkster y voit un fait de style.

**Par rapport à adnotationes-latinae.** **Écart validé** (11 décembre 2026). La norme fait du nom accordé avec un pronom ou avec un sujet non exprimé un `xcomp`, « jamais `appos` » (*nos consules perferemus*, *ego uideo consul*, *te imperatorem desiderant*). NOM-5 applique à la place le test du prédicat secondaire, comme [PRD-1](praedicatiuum.md#regle) et [OC-2](complementum-obiecti.md#regle) : `advcl:pred` si le nom est borné au temps de l'action ; s'il identifie le référent, `appos` du pronom ou, sans pronom, `nsubj` ; jamais `xcomp`. Pinkster traite ces noms comme des appositions (§ 11.86) ou des prédicats secondaires, non comme des compléments exigés par le verbe.

## En bref

| Norme | génitif adnominal | *urbs Roma* | *Petrus apostolus* | *in loco Padule* | *multi militum* |
|---|---|---|---|---|---|
| UD (règle générale) | `nmod` | `appos`, tête à gauche | `appos` | `appos` | tête = quantité |
| [CIRCSE](../normes/circse.md) | `nmod` | `appos` ou `flat` | `appos` | — | `nmod` |
| [Perseus](../normes/perseus.md) | `nmod` | `appos` ; souvent **`nmod`** ou **`flat:name`** | `appos` | — | `nmod` |
| [PROIEL (UD)](../normes/proiel-ud.md) | `nmod` ; **`det`** pour *eius*, *eorum* | `appos` (673) ; parfois **`flat:name`** | `appos` | — | `nmod` |
| [ITTB](../normes/ittb.md) | `nmod` | **`nmod`** (523) ou `flat` | `nmod` | — | `nmod` |
| [LLCT](../normes/llct.md) | `nmod` | `appos` (4 439) ou **`nmod`** (4 192) | `appos` | **`flat`** | `nmod` |
| [UDante](../normes/udante.md) | `nmod` | `nmod`, `flat` ou `appos` | `appos` ou `flat` | — | `nmod` |
| [adnotationes-latinae](../normes/adnotationes.md) | `nmod` | non précisé | non précisé | non précisé | non précisé |

### Points de divergence

- **Apposition.** Deux noms voisins au même cas sont `appos` dans PROIEL, CIRCSE et une moitié de LLCT, mais `nmod` dans ITTB (523 cas) et dans l'autre moitié de LLCT (4 192), et souvent `flat` ou `flat:name` dans Perseus, UDante et LLCT. Ces derniers traitent alors le nom commun comme une partie du nom propre.
- **Tête.** Pour un nom commun et un nom propre voisins au même cas, tous les treebanks prennent le plus souvent le premier mot pour tête (PROIEL 414 contre 17, UDante 47 contre 1). LLCT fait exception une fois sur dix (616 cas sur 6 567, tête à droite).
- **Génitif des pronoms.** PROIEL met les génitifs *eius*, *eorum* en `det` (950 cas). Les autres treebanks emploient `nmod`, que suit POS-1.
- **Ablatif et datif adnominaux.** Ils sont rares : `nmod` dans la plupart des treebanks, `obl` dans ITTB et UDante, comme s'ils dépendaient du verbe.

## Fréquences

Chaque dépendant nominal d'un nom (`NOUN`, `PROPN`, `PRON`), sans préposition. On distingue trois cas :

- même cas que la tête, à deux mots au plus, avec une relation qui n'est ni `conj`, ni `nsubj`, ni `det` (apposition probable) ;
- génitif ;
- ablatif ou datif.

Analyse : relation.

--8<-- "nomen-frequences.fr.md"

## Exemples

Les mots en couleur sont le dépendant et le nom dont il dépend. Le choix favorise les appositions. Les trois derniers exemples montrent une apposition en `nmod` dans ITTB, un génitif de pronom en `det` dans PROIEL et *in loco Padule* en `flat` dans LLCT.

--8<-- "nomen-exemples.fr.md"
