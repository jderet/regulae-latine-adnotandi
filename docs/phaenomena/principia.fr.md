# Principes de décision

Les fiches règlent chaque construction. Il reste les cas où deux règles semblent s'appliquer, où le texte admet deux lectures, ou bien où les tests d'une fiche ne donnent pas de réponse nette. Cette fiche fixe, pour ces cas, un choix par défaut unique. Ainsi, deux annotateurs qui appliquent la norme aboutissent au même arbre, même quand ils hésitent.

## Règle

!!! abstract "Norme"
    **GEN-1.** Priorité des règles. Une règle propre à une construction l'emporte sur une règle générale. Une règle de la fiche de la construction l'emporte sur un renvoi fait par une autre fiche. Si deux fiches se contredisent encore, la règle qui porte sur le mot le plus spécifique (lemme nommé dans la règle) l'emporte sur celle qui porte sur une classe.

    **GEN-2.** Texte. On annote le texte de l'édition tel qu'il est, avec sa ponctuation et sa division en phrases ([EX-7](extra.md#regle)), sans corriger ni compléter. Un mot ajouté par l'éditeur entre crochets obliques est annoté comme un mot du texte. Une lacune et un mot endommagé relèvent d'[EX-8](extra.md#regle). Des mots collés par erreur sont séparés en tokens, sans changer le texte ([SEG-8](../lemmatisatio/segmentatio.md#regles)).

    **GEN-3.** Lecture. Quand le texte admet plusieurs analyses de sens différent (ambiguïté réelle, et non hésitation de l'annotateur), on suit la traduction de référence du corpus. S'il n'y en a pas, on choisit la lecture que donnent les commentaires usuels. Sinon, on prend le choix par défaut que donne la fiche ou le lemme concernés ([LH-4](../lemmatisatio/homonyma.md)), et, s'il n'y en a pas, on applique GEN-4 à GEN-7. On signale le cas par `Doubt=Yes` dans MISC (la `NOTE doute` d'adnotationes-latinae). L'arbre ainsi choisi est l'arbre de référence, et chaque autre lecture est gardée comme arbre alternatif dans un fichier compagnon ([AMB-1 à AMB-7](ambiguitas.md#regle)).

    **GEN-4.** Rattachement. Quand un dépendant peut se rattacher à deux têtes sans changer le sens (par exemple un circonstant entre une principale et une infinitive), on le rattache à la tête la plus basse dans l'arbre, c'est-à-dire au verbe subordonné. Pour un dépendant commun à des conjoints, [CO-4](coordinatio.md#regle) s'applique. Entre deux têtes de même niveau, on prend la plus proche dans l'ordre linéaire, et en cas d'égalité, celle de gauche.

    **GEN-5.** Argument ou circonstant. Un complément n'est un argument (`obj`, `obl:arg`, `ccomp`, `xcomp`) que si le test de la fiche concernée est positif ([OBQ-1](obliqui.md#regle), [UT-1](ut-completiva.md#regle), [ACI-2](accusativus-cum-infinitivo.md#regle)). En cas de doute, il est circonstant : `obl`, `advcl`, `advmod`.

    **GEN-6.** Sous-type. Un sous-type (`obl:lmod`, `obl:tmod`, `advmod:tmod`, `advcl:pred`, `acl:relcl`…) n'est employé que si sa condition est remplie. En cas de doute, on emploie la relation de base (`obl`, `advmod`, `advcl`, `acl`), sauf pour `:relcl`, `:pass` et `:agent`, qui dépendent de la forme et se décident toujours.

    **GEN-7.** Reconstruction. On ne restitue un mot absent que dans les cas prévus : *sum* ([SV-1](sine-verbo.md#regle)) et le verbe d'un membre elliptique ([ELL-1](ellipsis.md#regle)). On n'ajoute jamais de nœud vide. On ne suppose pas d'ellipse quand la phrase s'analyse sans elle ([CMP-2](comparatio.md#regle)).

    **GEN-8.** Catégorie et lemme. Les listes fermées des fiches décident d'abord ([DET-1](determinans.md#regle), [LEM-5](lemmata.md#regle)). À défaut, on suit l'entrée du Vocabularium qui correspond au sens du passage ([LEM-1](lemmata.md#regle), [SUB-1](substantiuum.md#regle)). En règle générale, la catégorie dépend du lemme, et non de l'emploi. Les fiches nomment elles-mêmes les mots dont la catégorie suit l'emploi : les mots tantôt préposition, tantôt adverbe ([PRE-4](praepositiones.md#regle)), l'interrogatif, les indéfinis en *qu-* et le relatif ([DET-3](determinans.md#regle)), *an* ([INT-4](interrogatio.md#regle)), *uero* et *ergo* ([PAR-2](particulae.md#regle)), *tam* et *quam* ([COR-5](correlatiuae.md#regle)), les participes lexicalisés ([PTC-5](participium.md#regle)), les noms que le Vocabularium n'a que comme adjectifs, *senex*, *adulescens*… ([SUB-1](substantiuum.md#regle)), et les coordonnants et subordonnants à plusieurs emplois : *et* et *uel* « aussi, même » `ADV` ([FOC-2](focus.md#regle)), *cum* et *tum* `CCONJ` dans *cum… tum* ([CO-6](coordinatio.md#regle)), *ut* et *ita* `CCONJ` entre deux constituants ([CO-14](coordinatio.md#regle)), *cum* « où » `ADV` après un nom de temps ([REL-12](relativa.md#regle)), *qui* de souhait `ADV` ([MOD-8](modus.md#regle)), *ut* exclamatif `ADV` ([INT-9](interrogatio.md#regle)), *modo* « pourvu que » `SCONJ` ([FOC-4](focus.md#regle)), *atque* `SCONJ` après un mot d'identité ou de différence ([CMP-1](comparatio.md#regle)), *licet* « bien que » `SCONJ` ([CIR-2](circumstantiales.md#regle)), *ubi*, *quo*, *quando* et *quotiens* `SCONJ` quand ils introduisent une circonstancielle, `ADV` ailleurs ([CIR-2](circumstantiales.md#regle), [CIR-3](circumstantiales.md#regle), [INT-1](interrogatio.md#regle)), *quamuis* et *quamlibet* `ADV` de degré ([CMP-7](comparatio.md#regle)), *quin* « pourquoi ne… pas » `ADV` ([QQ-5](quod-quin.md#regle)), *quod* `PART` dans *quod si* ([FIX-4](fixed.md#regle)). Un préverbe séparé de son verbe est `ADV` ([ORD-4](ordo.md#regle)). *necesse* est `ADJ` et *mane* `ADV`, bien que le Vocabularium les note noms ; *nedum* est `CCONJ` ([CO-12](coordinatio.md#regle)), bien qu'il le note `SCONJ`.

    **GEN-9.** Structure informationnelle. Thème, focus et topique ne sont annotés que par `dislocated` ([EX-1](extra.md#regle)) et `advmod:emph` ([FOC-1](focus.md#regle)). L'ordre des mots n'est pas encodé ([ORD-1](ordo.md#regle)). Aucune autre relation ni aucun trait ne marque la saillance.

    **GEN-10.** Accord. L'accord aide à trouver la tête d'un adjectif, mais ne décide jamais d'une relation à lui seul. Un verbe accordé selon le sens (*pars militum capti sunt*), avec le conjoint le plus proche (*dixit hoc Zosippus et Ismenias*), avec l'attribut (*amantium irae amoris integratio est*) ou avec un groupe en *cum* (*Syrus cum illo consusurrant*) garde le même sujet, noté comme si l'accord était régulier. Les traits (`Number`, `Gender`) notent la forme écrite.

**Tests.**

1. Ambiguïté ou hésitation ? Si les deux analyses donnent deux traductions différentes, c'est une ambiguïté (GEN-3). Si elles donnent la même traduction, c'est une hésitation, et GEN-4 à GEN-6 la tranchent.
2. GEN-4 ne s'applique qu'après les règles des fiches. Il ne sert jamais à contredire une règle explicite.

**Fondements.** Pinkster (II, § 23.1) rappelle que l'ordre ne fait pas les constituants, d'où GEN-9. Les guides généraux d'UD demandent de rattacher un modificateur au mot qu'il modifie. Lorsque deux mots conviennent, UD laisse le choix, et la norme le fixe (GEN-4). Le choix du circonstant (GEN-5) et de la relation de base (GEN-6) suit le principe d'UD selon lequel le sous-type précise une relation sans la remplacer. Un annotateur qui ignore le sous-type produit donc une analyse moins précise, mais non fausse.

GEN-10 résume I, chapitre 13 (§ 13.2–13.15) : accord selon le sens, avec le conjoint le plus proche, avec l'attribut ou l'apposition. Pinkster y décrit des variations de l'accord, sans changer la fonction du sujet.

**Par rapport à adnotationes-latinae.** La norme invite à choisir « la lecture la plus probable » et à noter le doute (`doute:`), comme GEN-3. Elle ne fixe pas d'ordre de priorité ni de choix par défaut. La présente fiche ne s'en écarte pas.

## Voir aussi

- [Couverture](../couverture.md) : les chapitres de Pinkster et les fiches qui les règlent.
- [Vérification](../verification.md) : le contrôle automatique des règles et le corpus de référence.
