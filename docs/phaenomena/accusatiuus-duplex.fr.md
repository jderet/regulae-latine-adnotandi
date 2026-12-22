# Double accusatif

*diuina scriptura nos docet hanc ueritatem*, *ouem rogabat ceruus modium tritici*, *me non rogabitis quicquam*, *hoc te moneo*, *milites flumen traducit* : certains verbes à trois places ont deux arguments à l'accusatif. La personne enseignée ou interrogée est l'un, la chose enseignée ou demandée l'autre, ou le lieu franchi avec les composés de *trans*, *circum*, *praeter*. UD n'admet qu'un `obj` par verbe. Les treebanks résolvent le conflit de trois façons : `iobj` pour la personne (CIRCSE, Perseus, ITTB), deux `obj` (PROIEL) ou des relations diverses (LLCT). Notre règle [OBQ-2](obliqui.md#regle) exclut `iobj` en latin. La présente fiche fixe donc la seconde relation.

## Règle

!!! abstract "Norme"
    **DA-1.** Avec les verbes d'enseignement et de demande (*doceo*, *edoceo*, *dedoceo*, *rogo*, *interrogo*, *perrogo*, *consulo*, *percontor*, *oro*, *posco*, *reposco*, *exposco*, *flagito*, *postulo*, *celo*), la personne à l'accusatif est `obj` : c'est l'accusatif qui devient sujet au passif (*doceor*, *rogatus sum*). La chose enseignée, demandée ou cachée est `obl:arg`, qu'elle soit un nom (*sapientiam*, *modium tritici*) ou un pronom neutre (*quicquam*, *hoc*, *id*). Si la personne n'est pas à l'accusatif, qu'elle soit absente (*artem docet*) ou au tour prépositionnel (*nummos ab eo poscit* : *eo* `obl:arg`, [OBQ-6](obliqui.md#regle)), la chose est le seul accusatif du verbe : elle est `obj` ([OBQ-1](obliqui.md#regle)), et `nsubj:pass` au passif (*consulatus petitur*).

    **DA-2.** Avec *moneo*, *admoneo*, *hortor*, *cogo* et un pronom ou adjectif neutre (*hoc te moneo*, *id te cogit*, *pauca te hortor*), la personne est `obj` et le neutre `obl:arg`, comme en DA-1. Sans la personne, le neutre est `obj`.

    **DA-3.** Avec les composés de *trans*, *circum*, *praeter* (*traduco*, *traicio*, *transporto*, *circumduco*, *transmitto*), l'objet déplacé est `obj`, et le lieu franchi ou contourné est `obl:lmod` ([LT-1](loca-tempora.md#regle), [LT-5](loca-tempora.md#regle)) : *milites flumen traducit*.

    **DA-4.** Au passif, l'ancien objet est `nsubj:pass`, et l'accusatif conservé garde sa relation (`obl:arg` ou `obl:lmod`) : *rogatus sententiam*, *Rhenum traducti*.

    **DA-5.** La chose peut être une proposition : une interrogative indirecte (*rogo te quid facias*) ou une proposition en *ut* (*rogo te ut uenias*). Elle est alors `ccomp` ([INT-5](interrogatio.md#regle), [UT-1](ut-completiva.md#regle)), et la personne reste `obj`.

    **DA-6.** Ce n'est pas un double accusatif quand le second accusatif est l'attribut de l'objet (*eum consulem creant*, *me miserum facis*). Il relève de [OC-1](complementum-obiecti.md#regle) (`xcomp`), et les deux accusatifs deviennent nominatifs au passif.

    **DA-7.** L'accusatif de relation, qui désigne la partie du corps ou l'aspect concerné, est `obl` du verbe ou de l'adjectif qu'il précise, même auprès d'un participe passif : *tremit artus*, *os umerosque deo similis*, *nuda pedem*. Ce n'est pas un objet. De deux accusatifs qui désignent un tout et sa partie (*Latagum occupat os*), le tout est `obj` et la partie `obl`.

    **DA-8.** Avec un verbe d'habillement au passif autocausatif (*induor*, *exuor*, *cingor*, *accingor*, *amicior*), l'accusatif du vêtement est `obj` : *indutus togam*, *galeam induitur*. Le sujet reste `nsubj:pass` ([MOD-5](modus.md#regle)).

    **DA-9.** Un neutre à l'accusatif employé comme circonstant de manière ou de quantité (« accusatif adverbial ») :

    - si le Vocabularium a pour cette forme une entrée d'adverbe (*multum*, *plurimum*, *paulum*, *nimium*, *tantum*, *facile*), c'est cet adverbe, `ADV` `advmod` ([LA-2](../lemmatisatio/aduerbia.md#regles)) ;
    - sinon, le neutre garde sa catégorie et son lemme (`ADJ`, `DET`) et dépend du verbe en `obl`, comme *nihil* adverbial ([NEG-6](negatio.md#regle)) : *dulce ridentem*, *acerba tuens*, *horrendum stridens*. Un pronom neutre auprès d'un verbe qui a un sens complet sans lui est aussi `obl` : *quid rides ?* « pourquoi ris-tu ? », *id gaudeo*, *quid prodest ?* « en quoi ? ».

    Un neutre que le verbe exige reste `obj` (*pauca loquitur*) ou `obl:arg` (DA-2).

    **DA-10.** Objet incorporé au verbe : *animum aduertere rem* « remarquer une chose », *ludos facere aliquem* « se jouer de quelqu'un ». Le nom et le verbe valent ensemble un verbe transitif. L'objet de l'ensemble, qui devient sujet au passif (*id animum aduersum est*), est `obj` ; le nom incorporé est `obl:arg`, comme le second accusatif de DA-1. Si le nom est le seul accusatif (*animum aduerte*, *ludos facere alicui*), il est `obj`.

**Tests.**

1. Lequel est `obj` ? On met la phrase au passif. L'accusatif qui devient nominatif est `obj`, l'autre est `obl:arg` (ou `obl:lmod`).
2. Double accusatif ou attribut ? Si au passif les deux accusatifs deviennent nominatifs (*consul creatus est*), c'est un attribut (DA-6).

**Fondements.** Pinkster (I, § 4.71–4.79) distingue les verbes d'enseignement et de demande (§ 4.72–4.74) et les composés de préverbes « bitransitivés » (§ 4.78). Il décrit aussi les pronoms neutres à l'accusatif (§ 4.76). Dans les deux classes, seul le deuxième argument, la personne ou l'objet déplacé, peut devenir sujet du passif, et le troisième reste à l'accusatif (§ 4.71). Ce critère fonde DA-1, DA-3 et le test 1. Pinkster appelle la personne « l'objet » (§ 4.72). Mais quand seule la chose est exprimée, c'est elle qui est « l'unique constituant objet » et devient sujet du passif (§ 4.72, ex. h : *cum consulatus petebatur, non rogabatur*, Cic. *Phil.* 2.76) ; de même dans les emplois à deux places de *doceo* (§ 4.74, ex. b). *perrogo*, *consulo* et *percontor* sont ajoutés d'après le § 4.73. Les verbes dont les deux accusatifs deviennent nominatifs au passif sont d'un autre type (§ 4.87), d'où DA-6.

Pinkster range l'accusatif de relation parmi les circonstants de relation (I, § 10.92 : *tremit artus*), y compris auprès d'un participe passif, dont le statut est « très discuté » (§ 5.7), d'où DA-7. Avec les verbes d'habillement, il parle au contraire d'un passif autocausatif « qui régit un objet à l'accusatif » (§ 5.20 : *indutus*), d'où DA-8. Il traite enfin les neutres à l'accusatif comme des circonstants de manière (§ 10.45, « *inner objects* » ou « accusatifs adverbiaux ») ou de quantité (§ 10.63 : *multum*, *plurimum*), d'où DA-9. Les treebanks font de *multum*, *plurimum* et *nimium* des `ADV` `advmod` (PROIEL 31 fois pour *multum*).

UD n'admet qu'un `obj` par prédicat et réserve `iobj` au second objet nu. Notre règle OBQ-2 n'emploie pas `iobj` en latin, et le troisième argument prend donc la relation des autres arguments non objets, `obl:arg` ([OBQ-1](obliqui.md#regle)).

DA-10 suit I, § 4.79 (incorporation de l'objet). Le tout et la partie à l'accusatif sont traités au § 10.92 (I ; Verg. *Aen.* 10.698–699), le pronom neutre adverbial aux § 4.98 (appendice) et 10.89.

**Par rapport à adnotationes-latinae.** La norme ne traite pas le double accusatif. La présente fiche ne s'en écarte pas. Elle s'écarte de CIRCSE, qui met la personne en `iobj`, par cohérence avec OBQ-2.

## En bref

| Norme | *docet nos ueritatem* | *rogabat ouem modium* | *flumen traducit* |
|---|---|---|---|
| UD (règle générale) | `obj` + `iobj` | `obj` + `iobj` | — |
| [CIRCSE](../normes/circse.md) | personne **`iobj`**, chose `obj` | personne **`iobj`** | — |
| [Perseus](../normes/perseus.md) | personne **`iobj`**, chose `obj` | personne **`iobj`** | — |
| [PROIEL (UD)](../normes/proiel-ud.md) | **deux `obj`** | **deux `obj`** | — |
| [ITTB](../normes/ittb.md) | personne **`iobj`**, chose `obj` | — | — |
| [LLCT](../normes/llct.md) | — | relations diverses | — |
| [UDante](../normes/udante.md) | — | — | — |
| [adnotationes-latinae](../normes/adnotationes.md) | non précisé | non précisé | non précisé |

### Points de divergence

- ***iobj*.** CIRCSE, Perseus et ITTB mettent la personne en `iobj` et la chose en `obj`, ce qui inverse le critère du passif : c'est la personne qui devient sujet.
- **Deux *obj*.** PROIEL donne `obj` aux deux accusatifs (14 cas), ce que les règles d'UD interdisent.
- **Rareté.** La construction est rare : 41 cas dans les six treebanks, dont aucun dans UDante.

## Fréquences

Chaque verbe à double accusatif d'une liste (*doceo*, *edoceo*, *dedoceo*, *rogo*, *interrogo*, *oro*, *posco*, *reposco*, *flagito*, *postulo*, *celo*, *moneo*, *admoneo*, *traduco*, *traicio*, *transporto*, *circumduco*) qui a deux dépendants nominaux à l'accusatif sans préposition. Analyse : les relations des deux accusatifs.

--8<-- "accusatiuus-duplex-frequences.fr.md"

## Exemples

Les mots en couleur sont le verbe et ses deux accusatifs. Le dernier exemple montre les deux `obj` de PROIEL.

--8<-- "accusatiuus-duplex-exemples.fr.md"
