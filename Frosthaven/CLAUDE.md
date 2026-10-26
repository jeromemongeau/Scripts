# Répondre aux questions sur Frosthaven

Ce dossier sert à répondre aux questions de Jérôme sur le jeu Frosthaven : règles, scénarios, événements, campagne. L'inventaire des sources est dans [INDEX.md](INDEX.md).

**Jérôme joue à la version numérique sur Steam**, pas au jeu de plateau. Les règles sont les mêmes, mais le logiciel les applique lui-même et il y a quelques écarts : voir [version-steam.md](version-steam.md). Signaler un écart connu quand il touche la question. Pour une question de règle, rappeler que le jeu la gère automatiquement quand c'est le cas.

## Où chercher

- **Règles** : `sources/regles/livret-de-regles.md`, puis `sources/faq/faq-officielle.md` pour les cas limites et les errata. La FAQ a priorité sur le livret quand ils divergent.
- **Un scénario** : `scenarios.md` pour les déblocages, les monstres et les récompenses. Pour la mise en place salle par salle ou les règles codées, voir `sources/donnees-ghs/scenarios/NNN.json` et `sources/donnees-ghs/sections/`. Chercher aussi le numéro ou le nom du scénario dans la FAQ (section 7.0).
- **Un événement** : `evenements.md`, par numéro de carte (ex. `SO-12`, `WR-03`, `B-01`).
- **Monstres, classes, objets, bâtiments** : les JSON de `sources/donnees-ghs/`, avec les noms anglais dans `label/en.json`.

Utiliser Grep plutôt que de lire les gros fichiers en entier (le livret fait 270 Ko).

## Comment répondre

- Répondre en français, en gardant entre parenthèses les termes anglais du jeu quand ils aident à retrouver la règle (ex. « Riposte (Retaliate) »).
- Citer la source : page du livret (ancre `page_N`), numéro de question de la FAQ, numéro de scénario ou de carte.
- Si l'information n'est pas dans les sources, le dire. C'est souvent le cas du texte narratif et des règles spéciales du livre de scénarios. Proposer alors à Jérôme d'envoyer une photo de la page.
- **Divulgâcheurs** : répondre à la question posée sans révéler ce qui vient ensuite (scénarios débloqués, conclusions, contenu des enveloppes), sauf si Jérôme le demande.
