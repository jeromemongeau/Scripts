# Scénarios de Frosthaven

Généré depuis les données de Gloomhaven Secretariat (voir sources/donnees-ghs/VERSION.txt). Mise en place et déblocages seulement : le texte narratif et les règles spéciales sont dans le livre de scénarios.

### 0 · Howling in the Snow

- Complexité : 1
- Arc : intro
- Disponible dès le début
- Enchaîne vers : 1
- Monstres : Hound
- Récompenses : You should now be ready to take on scenario 1 on the following page in the Scenario Book. Do not perform an Outpost Phase until you have completed scenario 1. ; ignoredBonus: inspiration ; calendarIgnore: True
- Paquet de butin : money 8, lumber 2, metal 2, hide 2
- Errata : section197-1

### 1 · A Town in Flames

- Complexité : 1
- Arc : intro
- Disponible dès le début
- Débloque : 2, 3
- Monstres : Algox Archer, Algox Guard, Algox Priest, City Guard
- Alliés : City Guard
- Récompenses : (Gain 2+X morale, where X is the number of City Guards still on the map.) ; morale: 2+X
- Paquet de butin : money 6, lumber 5, metal 3, hide 3, rockroot 1, snowthistle 2

### 2 · Algox Scouting

- Complexité : 1
- Arc : intro
- Débloqué par : 1
- Débloque : 4B
- Bloque : 3, 4A
- Enchaîne vers : 4B
- Monstres : Algox Archer, Algox Guard
- Alliés : Algox Priest
- Récompenses : battleGoals: 1 ; overlaySticker: {'name': 'W', 'location': 'M7', 'coordinates': {'x': 784.5, 'y': 933.5, 'width': 288, 'height': 274}}
- Paquet de butin : money 4, lumber 4, metal 4, hide 4, rockroot 1, arrowvine 2, random_item 1
- Événement de route : road

### 3 · Algox Offensive

- Complexité : 2
- Arc : intro
- Débloqué par : 1
- Débloque : 4A
- Bloque : 2, 4B
- Enchaîne vers : 4A
- Monstres : Algox Archer, Algox Guard, Algox Priest, Hound
- Récompenses : battleGoals: 1 ; overlaySticker: {'name': 'W', 'location': 'M7', 'coordinates': {'x': 784.5, 'y': 933.5, 'width': 288, 'height': 274}}
- Paquet de butin : money 4, lumber 4, metal 4, hide 4, rockroot 1, arrowvine 2, random_item 1
- Événement de route : road

### 4A · Heart of Ice A

- Complexité : 2
- Arc : intro
- Débloqué par : 3
- Bloque : 4B
- Monstres : Algox Guard, Algox Scout
- Récompenses : prosperity: 1 ; morale: 1 ; calendarSection: 156.1-4
- Paquet de butin : money 6, lumber 3, metal 5, hide 2, rockroot 2, corpsecap 1, random_item 1
- Événement de route : road

### 4B · Heart of Ice B

- Complexité : 2
- Arc : intro
- Débloqué par : 2
- Bloque : 4A
- Monstres : Algox Archer, Algox Guard
- Récompenses : prosperity: 1 ; morale: 1 ; calendarSection: 156.1-4
- Paquet de butin : money 6, lumber 3, metal 5, hide 2, rockroot 2, corpsecap 1, random_item 1
- Événement de route : road

### 5 · Frozen Crypt

- Complexité : 2
- Arc : algox-1
- Débloque : 9, 10
- Bloque : 6
- Monstres : Ice Wraith
- Récompenses : collectiveResources: type lumber, value 2
- Paquet de butin : money 6, lumber 4, metal 3, hide 1, rockroot 2, corpsecap 2
- Événement de route : road

### 6 · Avalanche

- Complexité : 2
- Arc : algox-2
- Débloque : 11, 12
- Bloque : 5
- Monstres : Frost Demon, Snow Imp
- Objectifs : Snowdrift, Snow Rock
- Récompenses : collectiveResources: type metal, value 2
- Paquet de butin : money 9, lumber 4, metal 1, hide 1, snowthistle 2, arrowvine 2, axenut 1
- Événement de route : road

### 7 · Edge of the World

- Complexité : 1
- Arc : lurker
- Débloque : 13, 14
- Monstres : Lurker Clawcrusher, Lurker Soldier
- Récompenses : experience: 10 ; campaignSticker: coral-shard
- Paquet de butin : money 6, lumber 3, metal 3, hide 3, axenut 1, snowthistle 2
- Événement de route : road

### 8 · Crystal Trench

- Complexité : 1
- Arc : unfettered
- Débloque : 15, 16
- Monstres : Polar Bear, Snow Imp
- Récompenses : overlaySticker: {'name': 'X', 'location': 'C7', 'coordinates': {'x': 1891, 'y': 866, 'width': 204, 'height': 336}} ; collectiveResources: type lumber, value 1 | type hide, value 2
- Paquet de butin : money 6, lumber 5, hide 5, axenut 1, arrowvine 1, snowthistle 1
- Événement de route : road

### 9 · Glowing Catacombs

- Complexité : 1
- Arc : algox-1
- Débloqué par : 5
- Monstres : Ice Wraith, Living Doom, Living Spirit, Ooze
- Récompenses : collectiveResources: type corpsecap, value 2
- Paquet de butin : money 8, lumber 5, metal 3, rockroot 2, corpsecap 1, random_item 1
- Événement de route : road

### 10 · Crystal Enclosure

- Complexité : 2
- Arc : algox-1
- Débloqué par : 5
- Débloque : 18
- Conditions : buildings: sled
- Monstres : Algox Guard, Algox Priest
- Objectifs : Ice Pillar
- Récompenses : morale: 1 ; inspiration: 1
- Paquet de butin : money 8, lumber 4, hide 3, axenut 2, arrowvine 2, random_item 1
- Événement de route : road

### 11 · Snowscorn Peak

- Complexité : 2
- Arc : algox-2
- Débloqué par : 6
- Débloque : 19
- Enchaîne vers : 19
- Conditions : buildings: climbing-gear
- Monstres : Algox Stormcaller, Frost Demon, Wind Demon
- Récompenses : morale: 1 ; inspiration: 1
- Paquet de butin : money 6, lumber 4, metal 3, hide 3, flamefruit 1, axenut 2, random_item 1
- Événement de route : road

### 12 · Temple Entrance

- Complexité : 1
- Arc : algox-2
- Débloqué par : 6
- Débloque : 20
- Monstres : Ancient Artillery
- Récompenses : experience: 15
- Paquet de butin : money 8, lumber 4, metal 4, rockroot 2, corpsecap 1, random_item 1
- Événement de route : road

### 13 · Frozen Fjord

- Complexité : 2
- Arc : lurker
- Débloqué par : 7
- Débloque : 21, 32
- Monstres : Shrike Fiend
- Objectifs : Scenario
- Récompenses : items: 233
- Paquet de butin : money 7, lumber 5, hide 3, flamefruit 1, snowthistle 1, arrowvine 2, random_item 1
- Événement de route : road

### 14 · Jagged Shoals

- Complexité : 2
- Arc : lurker
- Débloqué par : 7
- Débloque : 22
- Conditions : buildings: boat
- Monstres : Abael Herder, Lightning Eel, Piranha Pig
- Objectifs : Snow Rock
- Récompenses : events: winter-outpost:WO-81 ; campaignSticker: coral-shard | shard-seeker ; chooseUnlockCharacter: coral | kelp
- Paquet de butin : money 7, lumber 4, metal 2, hide 5, snowthistle 2
- Événement de route : boat

### 15 · Ancient Spire

- Complexité : 2
- Arc : unfettered
- Débloqué par : 8
- Débloque : 23, 24
- Enchaîne vers : 23, 24
- Monstres : Chaos Lieutenant, Robotic Boltshooter, Ruined Machine
- Récompenses : collectiveResources: type lumber, value 1 | type metal, value 1 | type hide, value 1
- Paquet de butin : money 8, lumber 4, metal 5, hide 2, corpsecap 1, flamefruit 1, random_item 1
- Événement de route : road

### 16 · Derelict Elevator

- Complexité : 3
- Arc : unfettered
- Débloqué par : 8
- Débloque : 25, 26
- Enchaîne vers : 25, 26
- Monstres : Ancient Artillery, Ruined Machine
- Récompenses : experience: 5 ; overlaySticker: {'name': 'Y', 'location': 'C10', 'coordinates': {'x': 1736, 'y': 1200, 'width': 499, 'height': 349}} ; inspiration: 1
- Paquet de butin : money 8, lumber 4, metal 5, rockroot 2, random_item 1
- Événement de route : road

### 17 · Haunted Vault

- Complexité : 3
- Arc : algox-1
- Débloque : 27
- Objectifs : Spectral Helper
- Récompenses : battleGoals: 2
- Paquet de butin : money 10, lumber 5, metal 2, corpsecap 2, random_item 1
- Événement de route : road

### 18 · Crystal Fields

- Complexité : 1
- Arc : algox-1
- Débloqué par : 10
- Monstres : Frozen Corpse
- Alliés : Algox Guard
- Récompenses : morale: 1 ; randomItemBlueprint: 1 ; calendarSection: 122.3-4
- Paquet de butin : money 6, lumber 3, metal 2, hide 5, corpsecap 1, arrowvine 2, snowthistle 1
- Événement de route : road
- Errata : scenario18

### 19 · Skyhall

- Complexité : 3
- Arc : algox-2
- Débloqué par : 11
- Monstres : Earth Demon, Flame Demon, Ice Wraith
- Récompenses : morale: 1 ; randomItemBlueprint: 1 ; calendarSection: 54.3-4
- Paquet de butin : money 11, lumber 2, metal 2, hide 2, rockroot 1, corpsecap 1, random_item 1
- Événement de route : road

### 20 · Temple of Liberation

- Complexité : 3
- Arc : algox-2
- Débloqué par : 12
- Monstres : Flaming Bladespinner, Ruined Machine, Steel Automaton
- Objectifs : Cabinet, Cabinet
- Récompenses : gold: 15
- Paquet de butin : money 10, lumber 2, metal 5, rockroot 1, arrowvine 2
- Événement de route : road

### 20 · Wonder of Nature

- Scénario solo : drifter
- Disponible dès le début
- Débloqué par : 12
- Monstres : Forest Imp, Hound
- Récompenses : items: 248
- Paquet de butin : money 15

### 21 · Realm of Endless Frost

- Complexité : 3
- Arc : lurker
- Débloqué par : 13
- Conditions : buildings: sled
- Monstres : Frost Demon, Living Spirit
- Récompenses : prosperity: 2
- Paquet de butin : money 6, lumber 4, metal 3, hide 3, flamefruit 1, snowthistle 2, random_item 1
- Événement de route : road

### 21 · Race Against the Clock

- Scénario solo : blinkblade
- Disponible dès le début
- Débloqué par : 13
- Monstres : Robotic Boltshooter, Ruined Machine
- Objectifs : slow-declared
- Récompenses : items: 249
- Paquet de butin : money 15

### 22 · Ice Floes

- Complexité : 2
- Arc : lurker
- Débloqué par : 14
- Conditions : buildings: boat
- Monstres : Lurker Clawcrusher, Lurker Wavethrower
- Récompenses : experience: 15 ; Lose 1 collective lumber for each set of five hexes with water tiles on tile 7-G ; calendarSection: 62.2-2
- Paquet de butin : money 10, lumber 5, hide 2, arrowvine 2, random_item 1
- Événement de route : boat

### 22 · Scouting Ambush

- Scénario solo : banner-spear
- Disponible dès le début
- Débloqué par : 14
- Monstres : City Guard (Solo), Polar Bear, Vermling Scout
- Alliés : City Guard (Solo)
- Récompenses : items: 250
- Paquet de butin : money 15

### 23 · Spire Basement

- Complexité : 1
- Arc : unfettered
- Débloqué par : 15
- Débloque : 34
- Enchaîne vers : 34
- Monstres : Living Bones, Living Spirit
- Récompenses : randomItemBlueprint: 1
- Paquet de butin : money 8, lumber 4, metal 4, flamefruit 1, corpsecap 2, random_item 1
- Événement de route : road

### 23 · The Dead of Night

- Scénario solo : deathwalker
- Disponible dès le début
- Débloqué par : 15
- Monstres : Black Imp (Solo), Night Demon (Solo)
- Objectifs : Glowing Orb
- Récompenses : items: 251
- Paquet de butin : money 15

### 24 · Upper Spire

- Complexité : 2
- Arc : unfettered
- Débloqué par : 15
- Débloque : 34
- Enchaîne vers : 34
- Monstres : Chaos Demon, Living Bones
- Récompenses : randomItemBlueprint: 1
- Paquet de butin : money 8, lumber 2, metal 4, hide 2, axenut 2, flamefruit 1, random_item 1
- Événement de route : road

### 24 · Bones in the Dirt

- Scénario solo : boneshaper
- Disponible dès le début
- Débloqué par : 15
- Monstres : Earth Demon, Hollow Scholar, Snow Imp
- Récompenses : items: 252
- Paquet de butin : money 15

### 25 · Rusted Tunnels

- Complexité : 2
- Arc : unfettered
- Débloqué par : 16
- Bloque : 26
- Monstres : Flaming Bladespinner, Robotic Boltshooter
- Récompenses : collectiveResources: type lumber, value 2 | type metal, value 2 ; calendarSection: 128.2-4
- Paquet de butin : money 10, lumber 2, metal 4, rockroot 1, arrowvine 1
- Événement de route : road

### 25 · Divide and Conquer

- Scénario solo : geminate
- Disponible dès le début
- Débloqué par : 16
- Monstres : Flaming Bladespinner, Ice Wraith, Lightning Eel, Lurker Soldier, Lurker Wavethrower, Robotic Boltshooter
- Récompenses : items: 253
- Paquet de butin : money 15

### 26 · Quatryl Library

- Complexité : 2
- Arc : unfettered
- Débloqué par : 16
- Bloque : 25
- Monstres : Ancient Artillery, Ruined Machine, Steel Automaton
- Récompenses : experience: 10 ; calendarSection: 169.3-4
- Paquet de butin : money 10, lumber 2, metal 4, rockroot 1, arrowvine 1
- Événement de route : road

### 26 · Path of Ancestry

- Scénario solo : astral
- Disponible dès le début
- Débloqué par : 16
- Monstres : Incarnation of Ancestors
- Objectifs : Orb of Energy, Orb of Energy, Orb of Energy, Orb of Energy
- Récompenses : items: 254
- Paquet de butin : money 15

### 27 · Depths of Delirium

- Complexité : 2
- Arc : algox-1
- Débloqué par : 17
- Conditions : campaignSticker: shard-seeker
- Monstres : Deep Terror, Living Bones, Ooze
- Objectifs : Altar
- Récompenses : experience: 10 ; battleGoals: 1 ; campaignSticker: coral-shard
- Paquet de butin : money 13, lumber 2, metal 2, hide 2, random_item 1
- Événement de route : road

### 27 · Crumbling Descent

- Scénario solo : meteor
- Disponible dès le début
- Débloqué par : 17
- Monstres : Burrowing Blade, Mountain's Heart, Rending Drake
- Récompenses : items: 255
- Paquet de butin : money 15

### 28 · Summit Meeting

- Complexité : 3
- Arc : algox-3
- Débloque : 38
- Bloque : 29, 30
- Monstres : Algox Archer, Algox Guard, Algox Icespeaker, Algox Snowspeaker
- Objectifs : Emissary
- Récompenses : morale: -1
- Paquet de butin : money 11, lumber 2, hide 3, rockroot 2, arrowvine 1, axenut 1
- Événement de route : road
- Errata : scenario28

### 28 · Tuning the Resonance

- Scénario solo : shards
- Disponible dès le début
- Monstres : Algox Icespeaker (Solo)
- Objectifs : Stalagmite, Ice Pillar
- Récompenses : items: 256
- Paquet de butin : money 15
- Errata : solo28

### 29 · War of the Spire A

- Complexité : 2
- Arc : algox-1
- Bloque : 28
- Monstres : Algox Icespeaker, Algox Priest, Algox Scout
- Alliés : Algox Archer, Algox Guard
- Objectifs : Ice Pillar, Ice Core
- Récompenses : events: winter-outpost:WO-68 ; Remove all fh-algox events from all outpost event decks ; morale: 3 ; campaignSticker: destroyer-of-the-icespeakers ; calendarSection: 46.3-5
- Paquet de butin : money 12, lumber 2, hide 2, snowthistle 2, arrowvine 1, axenut 1
- Événement de route : road

### 29 · A Magnificent Trap

- Scénario solo : trap
- Disponible dès le début
- Monstres : Algox Guard, Algox Snowspeaker (Solo), Wind Demon
- Récompenses : items: 257
- Paquet de butin : money 15

### 30 · War of the Spire B

- Complexité : 2
- Arc : algox-2
- Bloque : 28
- Monstres : Algox Archer, Algox Guard, Algox Icespeaker, Algox Scout, Algox Snowspeaker
- Alliés : Algox Icespeaker
- Récompenses : events: winter-outpost:WO-69 ; Remove all fh-algox events from all outpost event decks ; morale: 3 ; campaignSticker: destroyer-of-the-snowspeakers ; calendarSection: 34.2-5
- Paquet de butin : money 12, lumber 2, hide 2, axenut 1, arrowvine 1, snowthistle 2
- Événement de route : road

### 30 · A Collection of Suffering

- Scénario solo : shackles
- Disponible dès le début
- Monstres : Chaos Demon, Earth Demon, Flame Demon, Sun Demon
- Récompenses : items: 258
- Paquet de butin : money 15

### 31 · Crackling Tunnel

- Complexité : 2
- Arc : algox-2
- Débloque : 41
- Monstres : Flaming Bladespinner, Steel Automaton
- Récompenses : gold: 10 ; experience: 5
- Paquet de butin : money 11, lumber 2, metal 3, rockroot 2, arrowvine 1, flamefruit 1
- Événement de route : road

### 31 · Fighting Snow with Snow

- Scénario solo : snowflake
- Disponible dès le début
- Monstres : Algox Snowspeaker, Frost Demon, Wind Demon
- Objectifs : Rune Worker, Rune Worker
- Récompenses : items: 259
- Paquet de butin : money 15

### 32 · Ravens' Roost

- Complexité : 2
- Arc : lurker
- Débloqué par : 13
- Monstres : frozen-corpse-scenario-32
- Récompenses : itemBlueprints: 69 ; campaignSticker: into-the-forest
- Paquet de butin : money 7, lumber 5, hide 3, axenut 2, flamefruit 2, random_item 1
- Événement de route : road

### 32 · Under the Ice

- Scénario solo : fist
- Disponible dès le début
- Débloqué par : 13
- Monstres : Ancient Artillery, Flaming Bladespinner, Ruined Machine, Steel Automaton
- Récompenses : items: 260
- Paquet de butin : money 15

### 33 · Thawed Wood

- Complexité : 3
- Arc : lurker
- Conditions : campaignSticker: into-the-forest
- Monstres : Black Imp, Shrike Fiend
- Récompenses : items: 244 ; Gain 5 experience for each unrevealed dowsing rune ; calendarSection: 135.1-3
- Paquet de butin : money 8, lumber 5, hide 3, axenut 2, rockroot 1, flamefruit 1
- Événement de route : road

### 33 · Recharge

- Scénario solo : prism
- Disponible dès le début
- Monstres : Energized Corpse, Frozen Corpse, Living Bones, Living Spirit
- Récompenses : items: 261
- Paquet de butin : money 15

### 34 · Top of the Spire

- Complexité : 2
- Arc : unfettered
- Débloqué par : 23, 24
- Monstres : Chaos Spark, Lord of Chaos
- Récompenses : campaignSticker: coral-shard
- Événement de route : road

### 34 · Boiler Room

- Scénario solo : drill
- Disponible dès le début
- Débloqué par : 23, 24
- Monstres : Ancient Artillery, Flaming Bladespinner, Ruined Machine, Steel Automaton
- Récompenses : items: 262
- Paquet de butin : money 15

### 35 · Scrap Pit

- Complexité : 2
- Arc : unfettered
- Débloque : 43
- Monstres : Living Bones, Ruined Machine, Spitting Drake
- Objectifs : Crain
- Récompenses : collectiveResources: type lumber, value 2 | type metal, value 2 | type hide, value 2
- Paquet de butin : money 7, lumber 5, metal 5, hide 2, rockroot 2, random_item 1
- Événement de route : road

### 35 · Wet Work

- Scénario solo : kelp
- Disponible dès le début
- Monstres : Abael Scout, Abael Warlord, Burrowing Blade, Piranha Pig
- Récompenses : items: 263
- Paquet de butin : money 15

### 36 · Buried Ducts

- Complexité : 1
- Arc : unfettered
- Débloque : 44
- Bloque : 37
- Enchaîne vers : 44
- Monstres : Flaming Bladespinner, Robotic Boltshooter, Ruined Machine
- Objectifs : Door, Door, Door, Door
- Récompenses : itemBlueprints: 67 ; collectiveResources: type lumber, value 3 | type metal, value 3
- Paquet de butin : money 9, lumber 3, metal 5, arrowvine 2, random_item 1
- Événement de route : road
- Errata : scenario36-37

### 36 · Crash Against the Waves

- Scénario solo : coral
- Disponible dès le début
- Monstres : Lightning Eel, Lost in Seaweed
- Récompenses : items: 264
- Paquet de butin : money 15

### 37 · The Dead Mile

- Complexité : 1
- Arc : unfettered
- Débloque : 44
- Bloque : 36
- Enchaîne vers : 44
- Monstres : Living Bones, Living Spirit
- Récompenses : itemBlueprints: 67 ; collectiveResources: type lumber, value 3 | type hide, value 3
- Paquet de butin : money 10, lumber 3, metal 3, rockroot 1, arrowvine 2, random_item 1
- Événement de route : road
- Errata : scenario36-37|scenario37

### 38 · The Way Forward

- Complexité : 3
- Arc : algox-3
- Débloqué par : 28
- Débloque : 45, 46
- Monstres : Hound, Polar Bear
- Objectifs : Emissary, Emissary
- Récompenses : experience: 10 ; battleGoals: 1 ; inspiration: 1
- Paquet de butin : money 8, lumber 5, hide 3, axenut 2, arrowvine 1, random_item 1
- Événement de route : road

### 39 · Corrupted Camp

- Complexité : 3
- Arc : algox-1
- Débloque : 47
- Conditions : campaignSticker: into-the-forest
- Monstres : Algox Guard, Algox Scout, Black Imp, Frozen Corpse
- Alliés : Algox Guard, Algox Scout
- Récompenses : Gain 2 additional loot cards each ; inspiration: -1
- Paquet de butin : money 10, lumber 4, metal 2, hide 3, flamefruit 1, snowthistle 2
- Événement de route : road

### 40 · Relief Effort

- Complexité : 2
- Arc : algox-2
- Débloque : 48
- Monstres : Algox Guard, Ruined Machine, Steel Automaton
- Alliés : Algox Archer, Algox Guard
- Récompenses : Gain 2 additional loot cards each ; inspiration: -1
- Paquet de butin : money 10, lumber 3, metal 4, hide 2, flamefruit 1, arrowvine 2
- Événement de route : road

### 41 · Unfettered Shard

- Complexité : 2
- Arc : algox-2
- Débloqué par : 31
- Conditions : campaignSticker: shard-seeker
- Monstres : Deep Terror, Living Doom, Living Spirit
- Récompenses : gold: 15 ; Read section 36.7 now ; campaignSticker: coral-shard ; collectiveResources: type axenut, value 2
- Paquet de butin : money 9, lumber 2, metal 2, hide 2, rockroot 2, corpsecap 2, random_item 1
- Événement de route : road

### 42 · Sunless Trench

- Complexité : 1
- Arc : lurker
- Conditions : buildings: boat
- Monstres : Deep Terror, Ooze
- Récompenses : battleGoals: 2 ; events: boat:B-16 ; campaignSticker: coral-shard ; calendarSection: 114.2-3
- Paquet de butin : money 12, lumber 2, metal 3, flamefruit 1, snowthistle 1, random_item 1
- Événement de route : boat

### 43 · Overrun Barricade

- Complexité : 3
- Arc : unfettered
- Débloqué par : 35
- Débloque : 51
- Enchaîne vers : 51
- Monstres : Robotic Boltshooter, Ruined Machine, Steel Automaton
- Récompenses : experience: 10
- Paquet de butin : money 8, lumber 2, metal 4, rockroot 1, arrowvine 2, random_item 1
- Événement de route : road

### 44 · Nerve Center

- Complexité : 2
- Arc : unfettered
- Débloqué par : 36, 37
- Débloque : 58, 59
- Enchaîne vers : 58, 59
- Monstres : Flaming Bladespinner
- Objectifs : Metal Cabinet
- Récompenses : gold: 5 ; chooseLocation: 58 | 59 ; itemBlueprints: 73
- Paquet de butin : money 8, lumber 2, metal 4, rockroot 1, arrowvine 2, random_item 1
- Événement de route : road

### 45 · Living Glacier

- Complexité : 1
- Arc : algox-3
- Débloqué par : 38
- Débloque : 52
- Conditions : buildings: climbing-gear
- Monstres : Abael Herder, Abael Scout, Lightning Eel, Piranha Pig
- Récompenses : battleGoals: 1 ; morale: 1
- Paquet de butin : money 10, lumber 3, hide 5, rockroot 1, flamefruit 1
- Événement de route : road

### 46 · Dead Pass

- Complexité : 2
- Arc : algox-3
- Débloqué par : 38
- Débloque : 52
- Conditions : buildings: sled
- Monstres : Burrowing Blade, Shrike Fiend
- Récompenses : experience: 10 ; morale: 1
- Paquet de butin : money 9, lumber 3, metal 3, hide 3, rockroot 1, corpsecap 1
- Événement de route : road

### 47 · Carrion Ridge

- Complexité : 1
- Arc : algox-1
- Débloqué par : 39
- Débloque : 56
- Enchaîne vers : 56
- Monstres : Algox Icespeaker, Shrike Fiend
- Récompenses : gold: 10 ; collectiveResources: type lumber, value 2
- Paquet de butin : money 7, lumber 5, metal 2, hide 2, rockroot 2, flamefruit 2
- Événement de route : road

### 48 · Blizzard Island

- Complexité : 2
- Arc : algox-2
- Débloqué par : 40
- Débloque : 57
- Enchaîne vers : 57
- Conditions : buildings: boat
- Monstres : Abael Scout, Wind Demon
- Récompenses : experience: 10 ; collectiveResources: type metal, value 2
- Paquet de butin : money 7, lumber 2, metal 2, hide 5, corpsecap 2, snowthistle 2
- Événement de route : boat

### 49 · Beneath Sea and Stone

- Complexité : 3
- Arc : lurker
- Débloque : 53
- Enchaîne vers : 53
- Conditions : buildings: boat
- Monstres : Deep Terror
- Objectifs : Ice Pillar, Large Cave Rock, Stalagmites
- Récompenses : experience: 5 ; inspiration: 1
- Paquet de butin : money 13, metal 3, hide 2, snowthistle 2
- Événement de route : boat

### 50 · Explosive Descent

- Complexité : 2
- Arc : lurker
- Débloque : 54
- Enchaîne vers : 54
- Conditions : buildings: boat
- Monstres : Lightning Eel, Lurker Clawcrusher, Lurker Mindsnipper, Lurker Wavethrower
- Objectifs : Pulse Emitter
- Récompenses : inspiration: -2 ; collectiveResources: type lumber, value 4 | type metal, value 4
- Paquet de butin : money 13, lumber 2, hide 3, arrowvine 2
- Événement de route : boat

### 51 · Orphan's Halls

- Complexité : 3
- Arc : unfettered
- Débloqué par : 43
- Débloque : 58, 59
- Enchaîne vers : 58, 59
- Monstres : Ancient Artillery, Steel Automaton
- Récompenses : experience: 10 ; chooseLocation: 58 | 59 ; itemBlueprints: 74
- Paquet de butin : money 12, lumber 2, metal 4, flamefruit 1, arrowvine 1
- Événement de route : road

### 52 · Fleeting Permanence

- Complexité : 2
- Arc : algox-3
- Débloqué par : 45, 46
- Débloque : 55
- Conditions : scenarios: ['45', '46']
- Monstres : Frost Demon, Snow Imp
- Récompenses : morale: 1 ; inspiration: 1
- Paquet de butin : money 6, lumber 2, metal 2, hide 5, corpsecap 2, snowthistle 2, random_item 1
- Événement de route : road

### 53 · Underwater Throne

- Complexité : 2
- Arc : lurker
- Débloqué par : 49
- Débloque : 60
- Conditions : buildings: boat
- Monstres : Lurker Clawcrusher, Lurker Mindsnipper, Lurker Soldier, Seeker of the Abyss
- Récompenses : battleGoals: 2 ; campaignSticker: coral-shard
- Paquet de butin : money 8, lumber 2, metal 2, hide 3, arrowvine 2, axenut 2, random_item 1
- Événement de route : boat

### 54 · Among the Wreckage

- Complexité : 2
- Arc : lurker
- Débloqué par : 50
- Débloque : 60
- Conditions : buildings: boat
- Monstres : Lightning Eel, Lurker Clawcrusher, Lurker Mindsnipper, Lurker Soldier, Lurker Wavethrower
- Objectifs : Ice Pillar, Large Cave Rock
- Récompenses : battleGoals: 2 ; campaignSticker: coral-shard
- Paquet de butin : money 8, lumber 2, metal 2, hide 3, axenut 2, arrowvine 2, random_item 1
- Événement de route : boat

### 55 · Change of Heart

- Complexité : 2
- Arc : algox-3
- Débloqué par : 52
- Monstres : Algox Archer, Algox Guard, Algox Priest
- Récompenses : prosperity: 2 ; events: winter-outpost:WO-66 | winter-outpost:WO-67 ; Remove all fh-algox events from all outpost event decks ; morale: 2 ; campaignSticker: friend-of-the-frostspeakers ; chooseUnlockCharacter: fist | snowflake ; townGuardAm: fh-tg-add-plus50-algox
- Paquet de butin : money 3, lumber 2, metal 4, hide 2, rockroot 2, corpsecap 1, random_item 1
- Événement de route : road

### 56 · Call of the Harbinger

- Complexité : 3
- Arc : algox-1
- Débloqué par : 47
- Monstres : Black Imp, Harbinger of Shadow %game.mapMarker.2%, Harrower Infester
- Objectifs : Altar
- Récompenses : events: summer-outpost:SO-51 ; morale: 1 ; inspiration: 1 ; campaignSticker: friend-of-the-icespeakers ; unlockCharacter: fist ; townGuardAm: fh-tg-add-plus50
- Paquet de butin : money 6, lumber 5, metal 2, hide 2, rockroot 2, flamefruit 2
- Événement de route : road

### 57 · Sanctuary of Snow

- Complexité : 3
- Arc : algox-2
- Débloqué par : 48
- Conditions : buildings: boat
- Monstres : Render, Wind Demon
- Objectifs : Denpang
- Récompenses : events: winter-outpost:WO-68 ; morale: 1 ; inspiration: 1 ; campaignSticker: friend-of-the-snowspeakers ; unlockCharacter: snowflake ; townGuardAm: fh-tg-add-plus50
- Événement de route : boat

### 58 · Orphan's Core

- Complexité : 3
- Arc : unfettered
- Débloqué par : 44, 51
- Bloque : 59
- Monstres : Flaming Bladespinner, Orphan, Steel Automaton
- Objectifs : Glowing Orb
- Récompenses : items: 246 ; events: winter-outpost:WO-64 | winter-outpost:WO-65 ; Remove all fh-unfettered events from all outpost event decks ; morale: 1 ; collectiveResources: type lumber, value 3 | type metal, value 3 | type hide, value 3 ; campaignSticker: unfettered-deactivated ; unlockCharacter: prism ; townGuardAm: fh-tg-add-plus50-unfettered
- Paquet de butin : money 6, lumber 2, metal 4, corpsecap 1, flamefruit 1, random_item 1
- Événement de route : road

### 59 · Automaton Uprising

- Complexité : 2
- Arc : unfettered
- Débloqué par : 44, 51
- Bloque : 58
- Monstres : Flaming Bladespinner, Robotic Boltshooter, Ruined Machine
- Objectifs : Orphan
- Récompenses : prosperity: 2 ; items: 246 ; events: summer-outpost:SO-49 | winter-outpost:WO-63 ; Remove all fh-unfettered events from all outpost event decks ; morale: 2 ; campaignSticker: unfettered-allies ; unlockCharacter: prism ; townGuardAm: fh-tg-add-plus50-unfettered
- Paquet de butin : money 11, metal 4, rockroot 1, snowthistle 2, axenut 1, random_item 1
- Événement de route : road

### 60 · Uniting the Crown

- Complexité : 2
- Arc : lurker
- Débloqué par : 53, 54
- Conditions : buildings: boat ; campaignSticker: coral-shard:6
- Monstres : Fracture of the Deep, Lightning Eel, Fractured Lieutenant (Lurker Clawcrusher), Fractured Lieutenant (Lurker Mindsnipper), Fractured Lieutenant (Lurker Wavethrower)
- Récompenses : experience: 30 ; prosperity: 1 ; items: 224 ; events: summer-outpost:SO-48 | boat:B-17 ; Remove all fh-lurkers events from all outpost event decks ; morale: 2 ; campaignSticker: crown-united ; chooseUnlockCharacter: coral | kelp ; townGuardAm: fh-tg-add-plus50-lurkers
- Paquet de butin : money 8, arrowvine 1, axenut 1, corpsecap 1, rockroot 1, flamefruit 1, snowthistle 1, random_item 1
- Événement de route : boat
- Errata : scenario60

### 61 · Life and Death

- Complexité : 2
- Arc : puzzle-book
- Monstres : Deep Terror, Harrower Infester
- Objectifs : Moonshard
- Récompenses : unlockCharacter: shards ; calendarSection: 140.3-1
- Paquet de butin : money 5, lumber 4, metal 4, hide 4, rockroot 2, corpsecap 2, random_item 1
- Événement de route : road

### 62 · The Unfettered Seal

- Complexité : 3
- Arc : puzzle-book
- Débloque : 63
- Monstres : Black Imp, Chaos Demon, Harrower Infester
- Objectifs : Crain
- Récompenses : prosperity: 1
- Paquet de butin : money 5, lumber 4, metal 4, hide 4, snowthistle 2, arrowvine 2, random_item 1
- Événement de route : road

### 63 · The Savvas Seal

- Complexité : 3
- Arc : puzzle-book
- Débloqué par : 62
- Débloque : 64
- Enchaîne vers : 64
- Monstres : Earth Demon, Flame Demon, Frost Demon, Savvas Icestorm, Savvas Lavaflow, Wind Demon
- Objectifs : Crain
- Récompenses : prosperity: 2
- Paquet de butin : money 5, lumber 4, metal 4, hide 4, rockroot 2, corpsecap 2, random_item 1
- Événement de route : road

### 64 · The Frosthaven Seal

- Complexité : 3
- Arc : puzzle-book
- Débloqué par : 63
- Monstres : Burrowing Blade, Guard Captain, Living Doom, Living Spirit, Shrike Fiend
- Alliés : Guard Captain
- Objectifs : Tree, Militia
- Récompenses : prosperity: 3 ; battleGoals: 3 ; overlayCampaignSticker: {'name': '42-temple', 'location': '%game.scenarioNumber:64%', 'coordinates': {'x': 860.75, 'y': 2334.75, 'width': 225, 'height': 212}} ; hints: {'overlayCampaignSticker': 'Open the scenario flowchart window to the right of The Frozen Seal (%data.scenarioNumber:64%) and apply the sticker over the completed scenario'} ; morale: 3
- Paquet de butin : money 5, lumber 4, metal 4, hide 4, axenut 2, flamefruit 2, random_item 1
- Événement de route : road

### 65 · A Strong Foundation

- Complexité : 1
- Arc : personal-quests
- Monstres : Frozen Corpse, Living Bones, Snow Imp
- Récompenses : collectiveResources: type lumber, value 2 | type metal, value 2 ; calendarSection: 95.4-6
- Paquet de butin : money 8, lumber 2, metal 2, hide 4, snowthistle 2, arrowvine 2
- Événement de route : road

### 66 · Elemental Cores

- Complexité : 2
- Arc : personal-quests
- Récompenses : items: 212 ; Note the corresponding elements of the four doors that were opened ; calendarSection: 29.3-6
- Paquet de butin : money 12, lumber 2, metal 2, hide 2, rockroot 1, arrowvine 1, axenut 1, flamefruit 1, snowthistle 1, corpsecap 1
- Événement de route : road

### 67 · Core Attunement

- Complexité : 2
- Arc : personal-quests
- Débloque : 68
- Enchaîne vers : 68
- Monstres : Chaos Demon, Earth Demon, Flame Demon, Frost Demon, Night Demon, Sun Demon, Wind Demon
- Objectifs : Elemental Core
- Récompenses : prosperity: 1 ; morale: 1
- Paquet de butin : money 8, lumber 3, metal 3, hide 3, random_item 1
- Événement de route : road

### 68 · The Face of Torment

- Complexité : 2
- Arc : personal-quests
- Débloqué par : 67
- Monstres : Chaos Demon, Earth Demon, Flame Demon, Frost Demon, Night Demon, Sun Demon, Tormentor, Wind Demon
- Récompenses : "Aesther Outpost" quest complete ; calendarSection: 133.1-2
- Paquet de butin : lumber 5, metal 5, hide 5, random_item 1
- Événement de route : road

### 69 · Sacred Soil

- Complexité : 2
- Arc : personal-quests
- Conditions : campaignSticker: into-the-forest
- Monstres : Earth Demon, Forest Imp, Rending Drake
- Récompenses : collectiveResources: type arrowvine, value 1 | type axenut, value 1 | type flamefruit, value 1 ; calendarSection: 15.4-3
- Paquet de butin : money 8, lumber 5, hide 4, axenut 2, flamefruit 1
- Événement de route : road

### 70 · The True Oak

- Complexité : 1
- Arc : personal-quests
- Monstres : City Guard, Hound
- Objectifs : The Great Oak
- Récompenses : prosperity: 1 ; "The True Oak" quest complete
- Paquet de butin : money 7, lumber 5, hide 3, axenut 2, flamefruit 2, random_item 1
- Événement de route : road
- Errata : scenario70

### 71 · Invasion of the Dock

- Complexité : 3
- Arc : personal-quests
- Monstres : Abael Scout, Piranha Pig
- Récompenses : experience: 10 ; Damage any one even building between 71 and 89 ; calendarSection: 149.5-5
- Paquet de butin : money 8, lumber 4, metal 4, hide 4

### 72 · A Giant Block of Ice

- Complexité : 2
- Arc : personal-quests
- Débloque : 73
- Enchaîne vers : 73
- Monstres : Ice Wraith
- Récompenses : battleGoals: 1
- Paquet de butin : money 9, lumber 3, metal 5, corpsecap 2, random_item 1
- Événement de route : road

### 73 · Flotsam

- Complexité : 2
- Arc : personal-quests
- Débloqué par : 72
- Monstres : Lightning Eel
- Paquet de butin : money 9, lumber 5, hide 3, flamefruit 1, arrowvine 2
- Événement de route : road

### 74A · Gaps in the Road A

- Complexité : 2
- Arc : personal-quests
- Débloque : 76
- Bloque : 74B
- Conditions : campaignSticker: friend-of-the-fish-king
- Monstres : Algox Archer, Piranha Pig
- Alliés : Piranha Pig
- Objectifs : Small Tree
- Récompenses : randomItemBlueprint: 1
- Paquet de butin : money 7, lumber 5, metal 2, hide 3, arrowvine 2, flamefruit 1
- Événement de route : road

### 74B · Gaps in the Road B

- Complexité : 2
- Arc : personal-quests
- Débloque : 75
- Bloque : 74A
- Monstres : Algox Archer
- Objectifs : Small Tree
- Récompenses : randomItemBlueprint: 1
- Paquet de butin : money 7, lumber 5, metal 2, hide 3, arrowvine 2, flamefruit 1
- Événement de route : road

### 75 · Infiltrating the Lair

- Complexité : 2
- Arc : personal-quests
- Débloqué par : 74B
- Débloque : 77
- Enchaîne vers : 77
- Conditions : buildings: boat
- Monstres : Abael Herder, Lightning Eel, Piranha Pig
- Récompenses : gold: 10
- Paquet de butin : money 8, metal 2, hide 5, axenut 1, snowthistle 2, random_item 1
- Événement de route : boat

### 76 · Apotheosis

- Complexité : 3
- Arc : personal-quests
- Débloqué par : 74A
- Conditions : buildings: boat
- Monstres : Algox Archer, Algox Guard, Fish King, Lurker Mindsnipper, Piranha Pig
- Alliés : Fish King, Piranha Pig
- Paquet de butin : money 9, metal 2, hide 5, axenut 1, snowthistle 2, random_item 1
- Événement de route : boat

### 77 · Fish King's Ascension

- Complexité : 3
- Arc : personal-quests
- Débloqué par : 75
- Conditions : buildings: boat
- Monstres : Fish King, Piranha Pig
- Récompenses : items: 201 ; events: boat:B-19 ; "Threat from the Deep" quest complete
- Paquet de butin : money 4, lumber 2, metal 2, hide 2, corpsecap 2, flamefruit 2, random_item 1
- Événement de route : boat

### 78 · The Lurker Problem

- Complexité : 2
- Arc : job-postings
- Conditions : buildings: climbing-gear
- Monstres : Lurker Soldier, Lurker Wavethrower, Piranha Pig
- Récompenses : experience: 10
- Paquet de butin : money 6, lumber 3, metal 3, hide 4, rockroot 2, arrowvine 2
- Événement de route : road
- Errata : scenario78

### 79 · Relic

- Complexité : 3
- Arc : job-postings
- Conditions : buildings: sled
- Monstres : Ice Wraith, Snow Imp
- Récompenses : morale: 3 ; calendarSection: 45.2-3
- Paquet de butin : money 8, lumber 3, metal 5, hide 2, corpsecap 2
- Événement de route : road

### 80 · Relic Renewed

- Complexité : 2
- Arc : job-postings
- Monstres : Robotic Boltshooter, Ruined Machine, Steel Automaton, The Relic
- Objectifs : Metal Cabinet, Metal Cabinet, Metal Cabinet, Metal Cabinet
- Récompenses : morale: 2 ; collectiveResources: type lumber, value 2 | type metal, value 2 | type hide, value 2
- Paquet de butin : money 8, lumber 2, metal 3, hide 2, rockroot 1, axenut 1, random_item 1
- Événement de route : road

### 81 · Ruinous Research Lab

- Complexité : 3
- Arc : other
- Monstres : aesther-ashblade, aesther-scout, Ancient Artillery, Ruined Machine, Steel Automaton
- Objectifs : Door, Door
- Récompenses : prosperity: 1 ; itemBlueprints: 70
- Paquet de butin : money 9, lumber 2, metal 5, hide 2, rockroot 1, random_item 1
- Événement de route : road

### 82 · Expedition North

- Complexité : 2
- Arc : other
- Monstres : Frost Demon, Wind Demon
- Objectifs : Location, Location, Location
- Récompenses : prosperity: 2 ; itemDesigns: 153:fc | 159:fc | 161:fc ; Add the following Forgotten Circles items to the Frosthaven supply: 153, 159, and 161
- Paquet de butin : money 12, rockroot 1, arrowvine 1, snowthistle 2, random_item 1
- Événement de route : road

### 83 · Rising Brine

- Complexité : 2
- Arc : job-postings
- Conditions : buildings: boat
- Monstres : Ancient Artillery, Giant Piranha Pig, Extra Boss Deck #83, Lurker Mindsnipper, Piranha Pig
- Récompenses : items: 202
- Paquet de butin : money 7, lumber 3, metal 3, hide 3, flamefruit 1, arrowvine 2, snowthistle 1
- Événement de route : boat

### 84 · Here There Be Oozes

- Complexité : 3
- Arc : job-postings
- Monstres : Elder Ooze, Ooze
- Récompenses : items: 234 ; campaignSticker: brummix
- Paquet de butin : money 15, lumber 3, metal 3, corpsecap 2, random_item 1
- Événement de route : road

### 85 · Deadly Pastimes

- Complexité : 3
- Arc : job-postings
- Conditions : buildings: climbing-gear
- Monstres : Burrowing Blade, Polar Bear
- Récompenses : experience: 15 ; battleGoals: 1
- Paquet de butin : money 7, lumber 2, metal 3, hide 4, rockroot 2, snowthistle 1, random_item 1
- Événement de route : road

### 86 · The Lady in White

- Complexité : 2
- Arc : job-postings
- Monstres : Black Imp, Earth Demon, Ice Wraith
- Objectifs : Tree
- Récompenses : morale: 2
- Paquet de butin : money 10, lumber 4, hide 2, axenut 1, arrowvine 2, flamefruit 1

### 87 · The Collection

- Complexité : 1
- Arc : job-postings
- Débloque : 88
- Enchaîne vers : 88
- Monstres : Algox Archer, Algox Guard
- Récompenses : Or 2 inspiration if both brothers survived ; inspiration: 1
- Paquet de butin : money 8, lumber 2, metal 4, hide 3, rockroot 1, arrowvine 1, corpsecap 1
- Événement de route : road

### 88 · Collection's Capstone

- Complexité : 2
- Arc : job-postings
- Débloqué par : 87
- Monstres : Earth Demon, Flame Demon, Frost Demon, Savvas Icestorm, Savvas Lavaflow, Wind Demon
- Récompenses : morale: 2
- Paquet de butin : money 8, lumber 3, metal 4, hide 2, rockroot 1, corpsecap 1, random_item 1
- Événement de route : road

### 89 · A Contained Fire

- Complexité : 2
- Arc : job-postings
- Monstres : Algox Guard
- Récompenses : collectiveResources: type rockroot, value 2 | type lumber, value 2
- Paquet de butin : money 10, lumber 2, metal 2, hide 2, flamefruit 1, arrowvine 2, random_item 1
- Événement de route : road

### 90 · Frozen Treasure

- Complexité : 2
- Arc : job-postings
- Monstres : Frozen Corpse, Ice Wraith, Polar Bear, Snow Imp
- Paquet de butin : money 5, lumber 4, hide 4, snowthistle 2
- Événement de route : road

### 91 · Shoreline Scramble

- Complexité : 2
- Arc : job-postings
- Monstres : Lightning Eel, Lurker Clawcrusher, Lurker Mindsnipper, Lurker Wavethrower
- Récompenses : morale: 1 ; collectiveResources: type lumber, value 2
- Paquet de butin : money 10, lumber 4, hide 4, flamefruit 1, snowthistle 1
- Événement de route : road

### 92 · Sinking Ship

- Complexité : 3
- Arc : job-postings
- Conditions : buildings: boat
- Monstres : Lurker Clawcrusher, Lurker Mindsnipper, Lurker Soldier, Lurker Wavethrower
- Récompenses : Collectively lose 5xC/2 loot tokens (rounded down), first taken from HE-RO-IC-S' pile, then taken as evenly as possible from the characters' collected loot tokens. If any loot tokens remain in the HE-RO-IC-S pile, distribute them as evenly as possible to all characters. Loot tokens are then traded in for loot cards ; calendarSection: 181.2-1
- Paquet de butin : money 7, lumber 4, metal 3, hide 2, flamefruit 1, axenut 2, random_item 1
- Événement de route : boat

### 93A · Midwinter Brawl A

- Complexité : 2
- Arc : job-postings
- Bloque : 93B
- Monstres : Algox Archer, Algox Guard, Algox Scout, Scabwit, Yoglang
- Alliés : Scabwit
- Récompenses : items: 235
- Paquet de butin : money 9, lumber 4, metal 2, hide 2, axenut 1, flamefruit 1, random_item 1
- Événement de route : road

### 93B · Midwinter Brawl B

- Complexité : 2
- Arc : job-postings
- Bloque : 93A
- Monstres : Hound, Polar Bear, Scabwit, Vermling Scout, Yoglang
- Alliés : Yoglang
- Récompenses : itemBlueprints: 79
- Paquet de butin : money 9, lumber 4, metal 2, hide 2, axenut 1, flamefruit 1, random_item 1
- Événement de route : road

### 94 · A Grand View

- Complexité : 3
- Arc : job-postings
- Conditions : buildings: sled
- Monstres : Ancient Artillery, Ruined Machine
- Objectifs : Flaming Bladespinner
- Récompenses : experience: 10
- Paquet de butin : money 9, lumber 3, metal 5, rockroot 1, arrowvine 1, random_item 1
- Événement de route : road

### 95 · To Bury the Dead

- Complexité : 2
- Arc : job-postings
- Monstres : Ice Wraith
- Récompenses : gold: 10 ; morale: 1
- Paquet de butin : money 8, lumber 4, metal 2, corpsecap 2, snowthistle 2

### 96 · Underground Station

- Complexité : 2
- Arc : job-postings
- Débloque : 97
- Enchaîne vers : 97
- Conditions : buildings: climbing-gear
- Monstres : Ancient Artillery, Rending Drake
- Objectifs : Debris
- Récompenses : experience: 5 ; morale: 1
- Paquet de butin : money 14, lumber 1, metal 3, axenut 1, rockroot 1
- Événement de route : road

### 97 · Program Control Nexus

- Complexité : 3
- Arc : job-postings
- Débloqué par : 96
- Débloque : 98
- Enchaîne vers : 98
- Monstres : Flaming Bladespinner, Program Director, Robotic Boltshooter, Ruined Machine, Steel Automaton
- Récompenses : morale: 1 ; collectiveResources: type metal, value 5
- Paquet de butin : money 10, lumber 2, metal 4, random_item 1
- Événement de route : road

### 98 · Collapsing Vent

- Complexité : 1
- Arc : job-postings
- Débloqué par : 97
- Monstres : Ancient Artillery, Black Imp, Spitting Drake
- Récompenses : prosperity: 1
- Paquet de butin : money 10, lumber 1, metal 4, hide 3, rockroot 2
- Événement de route : road

### 99 · Prison Break

- Complexité : 1
- Arc : job-postings
- Débloque : 100
- Monstres : Frozen Corpse, Robotic Boltshooter
- Récompenses : gold: 10
- Paquet de butin : money 10, lumber 2, metal 4, hide 2, arrowvine 2
- Événement de route : road

### 100 · Inside the Swarm

- Complexité : 3
- Arc : job-postings
- Débloqué par : 99
- Débloque : 101
- Monstres : Lurker Mindsnipper, Shrike Fiend
- Récompenses : gold: 5 ; experience: 10
- Paquet de butin : money 15
- Événement de route : road

### 101 · Harrower Library

- Complexité : 1
- Arc : job-postings
- Débloqué par : 100
- Débloque : 102
- Conditions : campaignSticker: into-the-forest
- Monstres : Algox Archer, Algox Guard
- Récompenses : experience: 10 ; battleGoals: 1
- Paquet de butin : money 8, lumber 3, metal 3, hide 3, rockroot 1, arrowvine 1, snowthistle 1
- Événement de route : road

### 102 · Into the Black

- Complexité : 3
- Arc : job-postings
- Débloqué par : 101
- Monstres : Chaos Demon, Frost Demon, Living Spirit, Night Demon, Savvas Icestorm, Wind Demon
- Récompenses : experience: 20
- Paquet de butin : money 15
- Événement de route : road

### 103 · The Lead Door

- Complexité : 2
- Arc : job-postings
- Monstres : Living Doom, Living Spirit, Lurker Clawcrusher, Shrike Fiend
- Objectifs : Ice Pillar
- Récompenses : gold: 10 ; experience: 30 ; battleGoals: 1
- Paquet de butin : money 15, random_item 1
- Événement de route : road

### 104 · Ruins of the Solstice

- Complexité : 2
- Arc : random-scenarios
- Conditions : buildings: sled
- Monstres : Earth Demon, Frost Demon, Wind Demon
- Récompenses : events: winter-road:WR-49 ; collectiveResources: type snowthistle, value 2
- Paquet de butin : money 10, lumber 3, metal 3, hide 2, axenut 1, snowthistle 1
- Événement de route : road
- Errata : scenario104

### 105 · Ruins of the Equinox

- Complexité : 2
- Arc : random-scenarios
- Conditions : buildings: climbing-gear
- Monstres : Earth Demon, Flame Demon, Savvas Lavaflow, Wind Demon
- Récompenses : collectiveResources: type flamefruit, value 2 ; calendarSection: 159.4-4
- Paquet de butin : money 10, lumber 3, metal 3, hide 2, corpsecap 1, flamefruit 1
- Événement de route : road

### 106 · The Tempus Forge

- Complexité : 2
- Arc : random-scenarios
- Récompenses : items: 213
- Paquet de butin : money 7, lumber 2, metal 4, hide 2, rockroot 2, arrowvine 2, random_item 1
- Événement de route : road

### 107 · My Private Empire

- Complexité : 2
- Arc : random-scenarios
- Conditions : buildings: climbing-gear
- Paquet de butin : money 10, lumber 3, metal 3, flamefruit 1, axenut 1, arrowvine 1, random_item 1
- Événement de route : road

### 108 · Lustrous Pit

- Complexité : 2
- Arc : random-scenarios
- Monstres : Ice Wraith, Snow Imp
- Récompenses : morale: 2 ; inspiration: 2
- Paquet de butin : money 15, lumber 2, metal 2, hide 2, rockroot 1, arrowvine 1, random_item 1
- Événement de route : road

### 109 · Furious Factory

- Complexité : 3
- Arc : random-scenarios
- Conditions : buildings: sled
- Monstres : Ancient Artillery
- Objectifs : Metal Cabinet
- Récompenses : collectiveResources: type metal, value 5
- Paquet de butin : money 11, lumber 2, metal 4, rockroot 2, flamefruit 1
- Événement de route : road

### 110 · Guardian's Temple

- Complexité : 2
- Arc : random-scenarios
- Conditions : buildings: climbing-gear
- Monstres : Living Spirit, Ruined Machine, Shrike Fiend
- Objectifs : Ice Pillar, Ice Pillar, Ice Pillar
- Récompenses : itemBlueprints: 75
- Paquet de butin : money 6, lumber 2, metal 3, hide 2, rockroot 1, corpsecap 1
- Événement de route : road
- Errata : scenario110

### 111 · Ice Cave

- Complexité : 3
- Arc : random-scenarios
- Conditions : buildings: sled
- Monstres : Frost Demon, Hound
- Récompenses : items: 236
- Paquet de butin : money 10, lumber 1, metal 3, hide 3, corpsecap 1, arrowvine 2
- Événement de route : road
- Errata : scenario111

### 112 · Raised by Wolves

- Complexité : 1
- Arc : random-scenarios
- Monstres : Burrowing Blade, Earth Demon, Hound
- Alliés : Hound
- Récompenses : experience: 15
- Paquet de butin : money 8, lumber 1, metal 3, hide 5, rockroot 2, axenut 1

### 113 · Lush Grotto

- Complexité : 1
- Arc : other
- Monstres : Chaos Demon, Forest Imp
- Récompenses : Gain any 4 collective herb resources
- Paquet de butin : money 8, lumber 4, rockroot 2, arrowvine 2, flamefruit 1, snowthistle 2, axenut 1, corpsecap 1
- Événement de route : road

### 114 · Work Freeze

- Complexité : 2
- Arc : other
- Monstres : Hound, Polar Bear, Snow Imp
- Objectifs : Ice Pillar, Ice Pillar
- Récompenses : collectiveResources: type hide, value 5 ; calendarSection: 86.1-4
- Paquet de butin : money 10, metal 3, hide 4, axenut 1, snowthistle 2
- Événement de route : road

### 115 · Pylon Problems

- Complexité : 2
- Arc : other
- Monstres : Algox Guard, Algox Snowspeaker, Snow Imp
- Objectifs : Ice Pillar
- Récompenses : experience: 15 ; calendarSectionManual: section 66.2, hint %data.scenario.rules.fh.115.1%
- Paquet de butin : money 8, lumber 3, metal 3, hide 3, arrowvine 1, rockroot 1, snowthistle 1
- Événement de route : road

### 116 · Caravan Guards

- Complexité : 2
- Arc : other
- Monstres : Algox Archer, Algox Guard, Algox Icespeaker, Algox Scout
- Objectifs : Caravan Wagon
- Paquet de butin : money 5, lumber 4, metal 4, hide 4, rockroot 1, arrowvine 1, axenut 1
- Événement de route : road

### 117 · A Waiting Game

- Complexité : 2
- Arc : other
- Monstres : Hound, Polar Bear, Vermling Priest, Vermling Scout
- Récompenses : gold: 10 ; collectiveResources: type hide, value 4
- Paquet de butin : money 6, lumber 4, hide 6, axenut 1, arrowvine 2, flamefruit 1
- Événement de route : road
- Errata : scenario117

### 118 · Lurker Necromancy

- Complexité : 1
- Arc : other
- Conditions : buildings: sled
- Monstres : Frozen Corpse, frozen-corpse-scenario-118, Living Bones, living-bones-scenario-118
- Récompenses : Trade all numbered and lettered tokens in for loot cards ; itemBlueprints: 66
- Paquet de butin : money 8, lumber 3, metal 3, hide 3, rockroot 1, snowthistle 2
- Événement de route : road

### 119 · Radiant Dust

- Complexité : 2
- Arc : other
- Conditions : campaignSticker: into-the-forest
- Monstres : Burrowing Blade, Rending Drake, Spitting Drake
- Objectifs : Infuser
- Récompenses : Spend any remaining dust to gain the following: 

 Spend seven (once only): Scepter of Control Item #203 
Spend one: Any 1 material resource 
Spend two: Any 1 herb resource
- Événement de route : road

### 120 · Under the Influence

- Complexité : 1
- Arc : other
- Monstres : City Guard, Hound
- Récompenses : morale: 1 ; collectiveResources: type lumber, value 2 ; calendarSection: 76.3-10
- Paquet de butin : money 8, lumber 4, metal 4, hide 4

### 121 · Black Memories

- Complexité : 3
- Arc : other
- Monstres : Vermling Priest, Vermling Scout
- Paquet de butin : money 9, lumber 3, metal 3, hide 2, rockroot 1, axenut 1, random_item 1
- Événement de route : road

### 122 · The Eternal Crave

- Complexité : 2
- Arc : other
- Paquet de butin : money 6, lumber 3, metal 3, hide 4, rockroot 2, axenut 1, random_item 1
- Événement de route : road

### 123 · The Titan

- Complexité : 3
- Arc : other
- Monstres : Ancient Artillery
- Récompenses : morale: 1 ; inspiration: 1
- Paquet de butin : money 9, lumber 2, metal 6, flamefruit 1, snowthistle 1, random_item 1
- Événement de route : road

### 124 · A Growing Problem

- Complexité : 2
- Arc : other
- Débloque : 125
- Monstres : Living Bones, Living Spirit
- Récompenses : experience: 15
- Paquet de butin : money 10, lumber 4, metal 2, hide 2, snowthistle 1, arrowvine 1

### 125 · The Longest Second

- Complexité : 2
- Arc : other
- Débloqué par : 124
- Monstres : Robotic Boltshooter, Ruined Machine
- Récompenses : items: 194
- Paquet de butin : money 9, lumber 2, metal 4, hide 2, rockroot 1, corpsecap 1, random_item 1

### 126 · Joseph the Lion

- Complexité : 2
- Arc : other
- Monstres : Ice Wraith, Living Spirit, Snow Imp
- Objectifs : Helper, Helper, Helper, Crate, Barrel
- Récompenses : gold: 10
- Paquet de butin : money 5, lumber 3, metal 3, hide 2, flamefruit 1, snowthistle 2

### 127 · Derelict Freighter

- Complexité : 1
- Arc : other
- Monstres : Ancient Artillery, Ice Wraith
- Paquet de butin : money 5, lumber 6, metal 4, hide 4, random_item 1

### 128 · A Tall Drunken Tale

- Complexité : 3
- Arc : other
- Monstres : Abael Scout, Lurker Wavethrower, Steel Automaton
- Paquet de butin : money 2, lumber 3, metal 1, hide 8, snowthistle 1, arrowvine 1, flamefruit 2

### 129 · How to Lay an Ambush

- Complexité : 3
- Arc : other
- Débloque : 130
- Enchaîne vers : 130
- Monstres : City Guard
- Alliés : City Guard
- Récompenses : battleGoals: 1 ; Note the amount of remaining sun agates
- Paquet de butin : money 10, lumber 4, metal 2, hide 2, axenut 1, snowthistle 1
- Événement de route : road

### 130 · And Then, a Stream

- Complexité : 3
- Arc : other
- Débloqué par : 129
- Monstres : Frozen Corpse, Lightning Eel, Shrike Fiend
- Paquet de butin : money 6, lumber 5, metal 2, hide 3, flamefruit 1, arrowvine 2, random_item 1
- Événement de route : road
- Errata : scenario130

### 131 · The Dancing Iceberg

- Complexité : 3
- Arc : other
- Monstres : Lurker Mindsnipper, Lurker Soldier
- Récompenses : experience: 10 ; items: 237
- Événement de route : road

### 132 · Temple of Feline Power

- Complexité : 2
- Arc : job-postings
- Débloque : 133
- Enchaîne vers : 133
- Conditions : buildings: climbing-gear
- Monstres : Ice Wraith, Snow Imp
- Récompenses : inspiration: 1
- Paquet de butin : money 12, lumber 2, metal 2, hide 2, corpsecap 1, arrowvine 1
- Événement de route : road

### 133 · Bolt

- Complexité : 2
- Arc : job-postings
- Débloqué par : 132
- Monstres : Forest Imp, Rending Drake, Spitting Drake
- Récompenses : items: 238
- Paquet de butin : money 7, lumber 3, metal 3, hide 3, rockroot 2, corpsecap 1, random_item 1
- Événement de route : road

### 134 · Tower of Knowledge

- Complexité : 3
- Arc : other
- Conditions : campaignSticker: into-the-forest
- Monstres : Flaming Bladespinner, Robotic Boltshooter, Ruined Machine
- Récompenses : items: 219
- Paquet de butin : money 10, lumber 2, metal 4, hide 2, arrowvine 1, random_item 1
- Événement de route : road

### 135 · Belara's Keep

- Complexité : 3
- Arc : other
- Monstres : Earth Demon, Flame Demon, Rending Drake, Sun Demon
- Récompenses : prosperity: 2 ; items: 220 ; morale: 2 ; inspiration: 1
- Paquet de butin : money 7, lumber 4, metal 4, hide 2, corpsecap 1, flamefruit 1, random_item 1
- Événement de route : road

### 136 · Abandoned Hideout

- Complexité : 2
- Arc : other
- Conditions : buildings: boat
- Monstres : Lightning Eel, Lurker Wavethrower
- Récompenses : gold: 20 ; items: 245
- Paquet de butin : money 8, lumber 4, hide 4, snowthistle 1, arrowvine 1
- Événement de route : boat

### 137 · Pirate Queen's Haul

- Complexité : 1
- Arc : other
- Conditions : buildings: boat
- Monstres : Forest Imp, Piranha Pig, Polar Bear
- Récompenses : gold: 30 ; prosperity: 2 ; Add one +1 sticker to a money loot card (the card gives one extra money token when resolved) ; morale: 3
- Paquet de butin : money 12, lumber 4, metal 4, hide 4, random_item 1
- Événement de route : boat

### rnd · Random Dungeon

- Disponible dès le début
- Paquet de butin : money 12, lumber 2, metal 2, hide 2, snowthistle 1, arrowvine 1, axenut 1, flamefruit 1, corpsecap 1, rockroot 1

