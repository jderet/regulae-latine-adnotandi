# Noms propres

## Règles

!!! abstract "Norme"
    **LR-1. Graphie.** Un nom propre (`PROPN`) a pour lemme la vedette du Vocabularium, avec une majuscule initiale (décision 44) : *Caesar*, *Roma*, *Juppiter*, *Cicero*. Les treebanks en minuscules (CIRCSE, ITTB, UDante) sont ramenés à la majuscule.

    **LR-2. Forme de citation.** Le nominatif singulier de sa propre déclinaison, grecque comprise (*Dido*, *Giton*, *Aeneas*, *Anchises*, *Habinnas*). Toutes les formes du nom ont le même lemme (*Didonis*, *Didus* ⇒ *Dido* ; *Iovis*, *Iovem* ⇒ *Juppiter*). Un nom de femme est son propre lemme (*Iulia*, non *Iulius* ; *Fortunata*, non *Fortunatus*).

    **LR-3. Peuples, habitants, adjectifs de nom propre.** Le nom de peuple a le lemme au singulier (LS-4). L'adjectif (*Romanus*, *Gallicus*) a son propre lemme avec majuscule ; employé comme nom (*Romani*), il prend le lemme du nom quand le Vocabularium a une entrée de nom propre de même graphie (*Romanus* 2, `PROPN`), sinon celui de l'adjectif (`ADJ`).

    **LR-4. Noms composés de plusieurs mots.** *Marcus Tullius Cicero* : chaque mot a son lemme (*Marcus*, *Tullius*, *Cicero*) ; le prénom abrégé (*M.*) prend le lemme développé (LE-3). Le gentilice a le lemme de la gens (*Cornelius*), non d'un individu (décision 94).

    **LR-5. Noms bibliques et hébreux.** Lemme = vedette du Vocabularium, J- initial ; exception : *Jesus* ⇒ *Iesus*, décision 97). *Hierusalem* et *Hierosolyma* sont deux entrées, donc deux lemmes. Un nom indéclinable (*Israel*, *Jacob*, *David*) garde sa forme ; *Iacobus* décliné ⇒ *Jacobus*, lemme distinct de *Jacob* (deux entrées).

    **LR-6. Noms absents du Vocabularium.** Noms médiévaux ou germaniques (*Hludowicus*, *Adalpertus*, *Gherardus*) : forme de citation reconstruite (nominatif singulier, graphie du texte normalisée en v/j, majuscule), sans `Lemme=`, avec `Doute=lemme_hors_vocabularium` (LX-8). Un même individu écrit de plusieurs façons (*Hlotharius*, *Lotharius*) garde une seule forme : celle qui est la plus fréquente dans le corpus, notée une fois dans une table de corpus.

    **LR-7. Nom propre ou nom commun.** Un mot employé comme nom commun (*fortuna* « hasard ») prend l'entrée commune et une minuscule. Si le Vocabularium n'a pas d'entrée commune pour ce sens, on garde le nom propre : *Mars* « guerre », *Venus* « charme » (son entrée *venus* est un autre mot, « vente »). Une divinité personnifiée (*Fortuna*, *Victoria*, *Fides*) est `PROPN` avec majuscule quand elle agit, est invoquée ou reçoit un culte ; sinon c'est le nom commun (*fortuna*, *victoria*, *fides*), quelle que soit la casse de l'édition.
