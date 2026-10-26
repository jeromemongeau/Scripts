# Potions de Frosthaven

App compagnon : choisir 2 ou 3 herbes et voir la potion obtenue (carte, effet en français, recette), avec le grimoire des 37 potions.

- **App :** https://claude.ai/artifact/ATUUQMWycA16DmNPzfzq4A (partagée à « toute personne ayant le lien »)

## Sources

### Recettes
- [Frosthaven Tools : liste des objets](https://frosthaventools.net/items/) : les 264 objets avec leur coût de fabrication. Les potions sont les objets 083 à 119, et le coût en herbes y est la recette.

### Cartes et effets
- [Worldhaven (any2cards)](https://github.com/any2cards/worldhaven) : images de toutes les cartes des jeux Gloomhaven et Frosthaven.
  - Index des objets : `https://raw.githubusercontent.com/any2cards/worldhaven/master/data/items.js`
  - Cartes de potions : `https://raw.githubusercontent.com/any2cards/worldhaven/master/images/items/frosthaven/083-119/fh-083-healing-potion.png` (même modèle pour 083 à 119)
  - La colonne jaune de chaque carte montre les herbes de la recette, ce qui permet de valider les recettes.
- [Gloomhaven Cards : objets Frosthaven](https://www.gloomhavencards.com/fh/items) : visionneuse de cartes avec filtre anti-divulgâcheur. Le texte des effets n'y est pas.

### Règles
- [Frosthaven Rule Book (HTML)](https://pikdonker.github.io/frosthaven-rule-book/) : livret de règles consultable, y compris les règles de l'alchimie (tableau à fenêtres, préparation, distillation).
- [FAQ officielle Frosthaven](https://cephalofairgames.github.io/frosthaven-faq/) : précisions officielles sur les règles, par exemple le moment où utiliser la Glancing Potion.
- [Cephalofair : What to Do with Those Resources](https://cephalofair.com/blogs/chronicle/what-to-do-with-those-resources) : billet de l'éditeur sur les herbes, l'Alchimiste et les recettes à 3 herbes.

### Discussions
- [BGG : Glancing Potion 093, how to use?](https://boardgamegeek.com/thread/3612012/glancing-potion-093-how-to-use)
- [Something Awful : fil Frosthaven](https://forums.somethingawful.com/showthread.php?threadid=3840191&pagenumber=381) : source de la règle « 2 herbes identiques = Unhealthy Mixture ».

## Ce qui reste à vérifier
- **Unhealthy Mixture :** la carte n'indique aucune herbe. La règle des « 2 herbes identiques » vient d'un forum, pas du livret de règles.
- **Stamina et Major Stamina :** une icône en plus (une pile de cartes barrée) n'a pas été interprétée.
