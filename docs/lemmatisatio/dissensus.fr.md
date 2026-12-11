# Désaccords entre treebanks

Formes que deux treebanks au moins lemmatisent différemment, avec le lemme normatif et la règle qui le donne. Le lemme normatif d'une forme est obtenu en ramenant le lemme de chaque treebank à la norme : chaque treebank vote pour le lemme normatif de son lemme majoritaire, et les occurrences départagent les égalités. Pour une forme homographe (*cui* relatif ou interrogatif, *venit* de *venio* ou de *veneo*), la table donne la lecture la plus courante ; dans un texte, ce sont les règles des chapitres (LP-5, LV-7, LH) qui décident.

L'UPOS est celle du treebank, sauf pour un peuple écrit avec une majuscule et étiqueté `NOUN` : il est ramené à `PROPN` et au lemme du peuple (LS-4). Une forme en minuscules (*germani* chez CIRCSE) reste ambiguë entre *germanus* « frère » et le peuple ; dans un texte, c'est le sens qui décide (LH-4), et la table donne le vote des treebanks.

--8<-- "lemmatisatio-dissensus.fr.md"
