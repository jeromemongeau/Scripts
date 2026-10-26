# Frosthaven : inventaire des sources

Tout ce qui sert à répondre aux questions sur les règles et les scénarios de Frosthaven. Les sources téléchargées sont dans `sources/`. Les fiches lisibles à la racine sont générées à partir de ces sources.

## Ce qu'on a

| Fichier | Contenu | Bon pour | Langue |
|---|---|---|---|
| [sources/regles/livret-de-regles.md](sources/regles/livret-de-regles.md) | Le livret de règles complet (84 p.), transcrit avec les numéros de page (`page_N`) | Toute question de règles : tour de jeu, capacités, monstres, phase d'avant-poste, bâtiments, améliorations, annexes | EN |
| [sources/regles/nouveau-a-frosthaven.md](sources/regles/nouveau-a-frosthaven.md) | Différences avec Gloomhaven | Joueurs qui viennent de Gloomhaven | EN |
| [sources/faq/faq-officielle.md](sources/faq/faq-officielle.md) | FAQ officielle de Cephalofair, avec les errata de la 1re impression | Cas limites, errata, questions par scénario (section 7.0), par classe (8.0) et par objet (9.0) | EN |
| [scenarios.md](scenarios.md) | Les 159 scénarios : complexité, arc, déblocages, conditions, monstres, alliés, récompenses, butin | Questions de campagne : quoi débloque quoi, quoi préparer | EN/FR |
| [evenements.md](evenements.md) | Les 266 cartes d'événements (route, avant-poste, bateau, été et hiver) avec texte, options et résultats | Lire une carte d'événement, ses conditions et ses effets | EN |
| [version-steam.md](version-steam.md) | Écarts entre la version Steam et le jeu de plateau, ce qui est automatisé, ce qui est ajouté | Savoir si une règle s'applique pareil dans le jeu numérique | FR |
| [frosthaven-potions.md](frosthaven-potions.md) | Potions, recettes et lien vers l'app | Alchimie | FR |
| [sources/donnees-ghs/](sources/donnees-ghs/) | Données JSON brutes de Gloomhaven Secretariat | Détails absents des fiches : mise en place salle par salle (`scenarios/`, `sections/`), statistiques des monstres (`monster/`), cartes de classes (`character/`), objets, bâtiments, trésors, quêtes personnelles, objectifs de bataille | EN |

## Ce qu'on n'a pas

- **Le texte du livre de scénarios et du livre de sections** : narration, règles spéciales, conclusions. Ce texte est protégé par le droit d'auteur et il n'existe pas de version texte libre. On a la mise en place et les déblocages, mais pas le texte lu à voix haute ni les règles spéciales complètes. Pour une question pointue, une photo de la page du livre suffit.
- **Le texte des cartes de quêtes personnelles** : seuls les titres et les compteurs sont dans les données.
- **Une version française des règles** : toutes les sources de règles sont en anglais.

## Origine et mise à jour

| Source | Origine | Version |
|---|---|---|
| Livret de règles | [pikdonker/frosthaven-rule-book](https://github.com/pikdonker/frosthaven-rule-book), site : https://pikdonker.github.io/frosthaven-rule-book/ | Téléchargé le 2026-10-25 |
| FAQ officielle | [CephalofairGames/frosthaven-faq](https://github.com/CephalofairGames/frosthaven-faq), site : https://cephalofairgames.github.io/frosthaven-faq/ | Téléchargé le 2026-10-25 |
| Données de campagne | [Lurkars/gloomhavensecretariat](https://github.com/Lurkars/gloomhavensecretariat), dossier `data/fh` | Voir `sources/donnees-ghs/VERSION.txt` |
| Cartes (images) | [any2cards/worldhaven](https://github.com/any2cards/worldhaven) | Non téléchargé ; voir frosthaven-potions.md |

Pour régénérer les fiches après une mise à jour des données :

```
python -I outils/build_fiches.py sources/donnees-ghs .
```

Tests de l'outil : `cd outils && python -m unittest test_build_fiches`

## Autres liens utiles

- [Page officielle Frosthaven](https://cephalofair.com/frosthaven) : errata majeurs de la 1re impression, ressources de l'éditeur.
- [Gloomhaven Secretariat (app web)](https://gloomhaven-secretariat.de) : app compagnon pour suivre une partie.
- [Frosthaven Tools](https://frosthaventools.net/items/) : liste des objets et coûts de fabrication.
