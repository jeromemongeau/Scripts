# Événements de Frosthaven

Texte anglais des cartes, généré depuis les données de Gloomhaven Secretariat. Les effets entre crochets sont bruts.

## boat

### B-01 (boat)

"It'll be at least an hour to repair the beautiful fh 139.2, maybe more." The captain looks at the crew bailing water out of the ship and patching the holes where she's run aground against an iceberg. "Probably more." He shrugs.

So you're here, crashed on a floating chunk of ice that could comfortably fit Frosthaven on it three times over. What's there to do?

**A.** Climb to the topmost peak and get a look around.
- [(si building sled, climbing-gear) outcome C]
- si building climbing-gear : You work your way to the peak and soak in the incredible view. — [morale 1]
- si otherwise : The hand of a corpse grasps at you from inside the glacier as you climb, awoken by your presence. — [scenarioCondition poison, impair]

**B.** Explore the coastline.
- [(si building sled, climbing-gear) outcome C]
- si building sled : You enjoy an incredible tour of the iceberg that ends just as the crew finishes repairs. — [morale 1]
- si otherwise : Your footsteps wake the corpses that were hidden under the ice. Hands grasp at your limbs as you run back to the ship. — [scenarioCondition brittle, poison]

**C.**
- Using the climbing gear you haul your sled all the way to the top of the iceberg. You load everyone in, hope for the best, and push off. IT. IS. EPIC. You skid to a stop a hand's width away from the ship, just as the crew completes repairs. Their envy is obvious, and you bask in it. — [morale 2]

### B-02 (boat)

"Cap'n? We've spotted her, upwind." A deckhand delivers the report to Captain Doghogger. You watch a flash of ambition flicker across the captain's eyes, and he turns to a shipmate in the crow's nest.

"Keep your eyes on that starfish! We won't let her get away this time! Ready the cannons! Every available hand to an oar!" He turns and nearly bumps into you, a bit taken aback. "No time to explain-there's a starfish I've been hunting for two decades. She's as big as a freighter, and today's the day she feels my harpoon! Finally, the revenge of the fh 139.2!" He kisses a locket on a gold chain around his neck. "Agatha, it's time."

**A.** There's nothing to shoot at unless you catch it: grab an oar.
- You pull with concerted effort in time with the rest of the crew. The wind mercilessly pushes you back, but as you feel the fatigue settling into your arms, a voice calls out from the crow's nest: "She's there! We're pulling up on her!" — [(si traits strong) and outcome B, add valueSign 2.; (si otherwise) and outcome B, add valueSign 1.]

**B.** Combat is your specialty: ready the cannons.
- Looming ahead is a starfish bigger than any you've ever seen. Its arms drift in and out of the water, propelling it forward. It pays you no mind, but the Captain grits his teeth and looks to you. "Fire!" — [Select one character to perform attack 5, including a draw from their attack modifier deck. Ignore any effects that don't modify the value of the attack.]
- RESULT > 6 : You sink the harpoon dead center in the beast, who howls a haunting scream, then sinks below the waves. The Captain lets a tear run openly down his face. "Thank you. Finally, peace for my love." — [scenarioCondition bless:2]
- si otherwise : The harpoon falls short of the massive starfish, and it continues on its way. The Captain dejectedly retires to his cabin, and you don't see him again for the remainder of the journey. — [loseMorale 2]

### B-03 (boat)

It's a cold but gorgeous day for sailing. You're making excellent time, the wind is at your back, and with any luck, you'll arrive to your destination before sunset. Your gaze drifts off the side of the boat, then you spot it: a Lurker keeping perfect pace with your ship.

It breaches the surface of the water, flipping in the air before splashing back down. It locks eyes with you and you can almost feel its thoughts... it wants to race. Can that be right? Yes-yes, you're sure of it, it wants to race your boat.

**A.** Accept the challenge to race.
- si traits nimble : You rush about the deck, hoisting sails, changing tack, and expertly maneuvering the rudder. The Lurker speeds up in multiple bursts but finally breaks off, defeated. You raise the sails and allow it to catch up, where it bows its head in concession. Before it departs, it throws something on deck-a small satchel from the ocean floor. — [collectiveGold 15]
- si otherwise : You do your best to keep pace, but the Lurker is designed for the ocean, and you're fumbling with ropes on deck. It handily beats you. — [discard 2]

**B.** This is undoubtedly a trap. Attack before it ambushes you.
- You agree to the race as a pretense, but meanwhile prepare to attack. Halfway through the race you open fire on the Lurker. It disappears under the water, and after some rumblings under the ship, reappears off to the side of your vessel. You spin the ship's wheel to turn toward it, but notice your rudder is floating in your wake. It wins this round, and you'll have to make repairs before challenging a Lurker again. — [loseCollectiveResource 1, lumber]

### B-04 (boat)

An enormous sea turtle easily twice the size of your ship pulls up alongside, making steady strokes to keep pace. The crew mans the harpoons, drawing down their sights. But then, against all odds, the sea turtle looks up and poses a question in a slow drawl:

"Why, hello, Boat. Don't suppose you could point me to the nearest land. I'm quite tired and my eyesight isn't what it used to be."

The crew stammer incredulously, and finally the captain hollers back the question on everyone's mind: "Are you a talking sea turtle?"

The sea turtle looks stunned. "Oh my, are you a talking boat?"

**A.** Direct the sea turtle to Frosthaven.
- "Thank you, Boat! You are a credit to your species." With that, the sea turtle begins the arduous process of turning its enormous body, setting off for Frosthaven. — [event summer-outpost, SO-52]

**B.** The meat from this turtle could feed Frosthaven for months, and the shell undoubtedly has defensive applications... fire the harpoons.
- In silent conspiracy you nod to the captain, who gives the order to fire the harpoons. It's not much of a fight, but when it's over your ship is dragging a sturdy shell, and her decks are piled high with meat. — [collectiveResource 4, hide; loseMorale 2]

### B-05 (boat)

A glacier has broken apart ahead of you and treacherous chunks of ice dominate the path forward, dotting the water like little mines. Each of these ice floes floating above the surface could be hiding a much larger issue under the water. You'll have to either push your way through or turn back.

**A.** It's not worth turning back; the weather should support the transit.
- si season winter : The ice floes slap against the sides of your ship as you attempt to navigate. You're nearly clear of the danger when you hear the grunt of wood ripping against ice-the hull is punctured! With plenty of effort and lots of swearing, you patch things up, but can't shake the feeling of how close you were to an icy grave. — [discard 2, brittle; scenarioCondition brittle]
- si season summer : The ice floes plink against the sides of your ship as you navigate the waterway. The warm weather has broken the ice into manageable pieces, and there's little danger despite what the surface suggests. — [noEffect]

**B.** The time of year won't support a journey through ice floes. You're better off taking the long way around.
- It's not worth the risk to the ship. You convince the crew to divert around the ice floes, despite the additional time it'll take. — [drawAnotherEvent boat]

### B-06 (boat)

A combination of a late start and uncooperative winds has you sailing past nightfall. The sky lights up with an infinite sea of star-pinpricks stretching across the horizon. Despite the cold, you set up a sleeping pad on the main deck to rest under the majesty of the stars.

You've heard stories of Aesthers traveling to the heavens, driven mad in their quest. You've seen Quartyls attempt to conquer the sky. You've seen creatures older than recorded history, now nameless except for the monikers you've bestowed. You've seen so much of this incredible world, and still this view humbles you. One star in particular catches your eye, burning brighter than its siblings.

You concentrate, manifesting what you want in the world.

**A.** Dream of a vibrant, prosperous town.
- By the time you open your eyes, it's daylight and the ship is well underway to its destination. You feel relaxed and well rested. The deckhand slides a plate of fruit your way-would you believe a crate of produce was just bobbing in the ocean this morning?

You're not sure why, but you can tell it's a brighter future. — [prosperity 1; resourceType 1, herb-resource]

**B.** Dream of a happy, bountiful town.
- By the time you open your eyes, it's morning and the ship is well underway to its destination. You feel relaxed and well rested. The deckhand laughs and rummages through a wet crate-would you believe a crate of goods was just bobbing in the ocean, asking to be snatched up?

It's a bright future. You can feel it. — [morale 3; resourceType 1, material-resource]

### B-07 (boat)

The spotter in the crow's nest rings the bell and points off the starboard side. In the distance, you can see a ship listing dangerously and several people in rowboats heading away from it. You adjust tack and head toward the commotion.

Before you get within shouting distance, a fire erupts on the listing ship, and the flames spread quickly-the main mast a burning beacon against the horizon. A moment later, the heat reaches the powder stores, and the ship ignites in a fireball of splintered wood. You load into your ship's rowboat and start making your way toward the wreckage as it begins sinking below the water line.

By the time you're close enough to see the carnage clearly, the survivors are nowhere to be found. Crates and detritus from the ship are scattered across the waves.

**A.** Board the burning ship and try to put out the fire.
- You clamber up the ladder to the ship, drawing your clothes tight around your face to block out the smoke. The deck is already steeply angled, and there isn't much that hasn't been cast into the water. Streaks of ominous blood stain the wood paneling-something terrible happened here. It looks like someone has deliberately spilled lamp oil down the hull, which is causing the flames to spread, despite the splashing waves.

You wake up being dragged from the water by Captain Doghogger: you passed out from the smoke. — [discard 2]

**B.** The ship is going under. Gather the cargo crates.
- You let the ship meet its watery fate and spend a few moments gathering whatever cargo you can find among the wreckage. You fear the worst for the ship's crew. Strange that someone would set the ship aflame-there's plenty of salvageable material here that would have gone to waste had you not happened upon it at the right time. — [collectiveResource 2, lumber; collectiveResource 2, metal; collectiveResource 2, hide]

### B-08 (boat)

A beam of gold-tinted light pierces down from between the clouds, striking a spot ahead of your ship's path. With a pop of thunder, the beam crackles apart into a trail of shimmering dust, leaving a solitary metal craft where it had touched the water. Captain Doghogger drops anchor on your ship to investigate.

"Please stand by for hatch opening." A chime punctuates the ethereal voice of an unseen speaker, and after a moment, an Aesther sticks her head out of an opening on the impossibly smooth craft. She looks around, settling her gaze on you and the crew. A voice from below shouts up.

"Are we home?"

The Aesther woman shakes her head, calling back down. "No, definitely not home. Again. Start jump prep." She starts descending back into the hatch, totally ignoring you. You call out to her and she sighs-the exhalation of a tired traveler yearning for somewhere else. She turns to you: "One question, then we're gone. Make it good."

**A.** Ask her where she came from.
- "We came from... wow, how do I even explain this to you? We came from not far from here. I mean, originally. Now we're from somewhere really, really far away. Way up..." A voice calls for her to come down below, and she gives a bit of a laugh. "I don't know if that helped, but it's the best I got. Good luck with whatever it is you're doing. Who knows, maybe we'll meet again someday." She heads back into the hatch, and the craft disappears in a pop of shimmering gold light. — [scenarioCondition muddle]

**B.** Offer to help direct her.
- si traits aesther : You discuss briefly, referencing the stars, the waves, and a host of other invisible elements surrounding your two craft. After a moment she smiles. "That's it! It's the perfect way to avoid Now and arrive Then. Thank you!" She heads back into the hatch, and the craft disappears in a pop of shimmering gold light. — [traitExperience aesther, 10]
- si otherwise : "I'm trying to get to a place... well, judging by your clothes, I'd say best bet is you know it as Gloomhaven-" You point in the direction of the city of Gloomhaven. "No, it's not the same one. The one I'm looking for is... different." She pauses, shaking her head. "Well... good luck with whatever it is you're doing. Maybe we'll meet again someday." She heads back down, and the craft disappears in a pop of shimmering gold light. — [scenarioCondition muddle]

### B-09 (boat)

Across the waves, you hear the repeating brass ring of a bell. With your permission, Captain Doghogger adjusts course to check it out.

"Hello there!" A stocky Quatryl woman stops ringing the bell and is waving her hand enthusiastically at your approach. She's barely peeking out the hatch of her craft, a metal cylinder floating in the water. A massive canvas red balloon hovers over the vessel, tethered to it with a series of ropes and pulleys.

"I was testing my aeronautical when I discovered a peculiar shipwreck right below this spot. I managed to get all tangled up in the old anchor, and now I'm a bit rooted down. Don't suppose you could help out? I'd do it myself, but I never learned to swim."

Looking down into the water you can see Piranha Pigs circling.

**A.** Offer to dive down and untangle the anchor from the aeronautical.
- si traits lurker : You deftly dive into the water and snap the offending rope with a single swipe of your claw. The piranha pigs know trouble when they see it and hastily make a getaway. The Quatryl thanks you profusely and shares some of what she gathered from the shipwreck. — [collectiveGold 20]
- si otherwise : You dive into the water and scramble to unhitch the anchor rope between nips from the piranha pigs. It takes a few attempts and lots of return trips to the surface, but you finally unhitch the rope. The Quatryl thanks you profusely and shares some of what she gathered from the shipwreck. — [collectiveGold 20; scenarioCondition wound]

**B.** Offer her a lift back to dry land.
- You note that hopping into the water right now would be foolish, and offer her a trip back to dry land. She stubbornly refuses, noting: "A Quatryl asks for help when needed, but finds a solution when necessary." You leave her to her devices and hope for the best. — [noEffect]

### B-10 (boat)

By the time you've dragged him on board, the Vermling has a mottled sheen to his fur from his time in the briny sea. There's no telling how long he's been in the water, and he looks to be in no condition to tell you.

After a few hours asleep in the hold, he wakes up in a start: "We had to burn the ship. Had to." He doesn't elaborate, and the far-off look in his eyes conveys volumes. "The Ghost Lurker. It's real." He falls silent again. The deckhand tending to him shrugs at you.

**A.** Ask him to explain how he wound up in the ocean without a boat.
- si traits lurker : He turns to you and screams, clawing his way past you with speed born from pure adrenaline. He leaps headlong from the deck and disappears beneath the waves. — [noEffect]
- si otherwise : "We were transporting crates for a Valrath. Good money, bad business." He stares directly into your eyes. "Cursed."

No matter how you try, he refuses to speak again for the remainder of the journey, parting ways at the next landfall. You feel like a bit of his bad luck has rubbed off on you. — [scenarioCondition curse]

**B.** Ask him what a Ghost Lurker is.
- si traits lurker : He turns to you and screams, clawing his way past you with speed born from pure adrenaline. He leaps headlong from the deck and disappears beneath the waves. — [noEffect]
- si otherwise : "The myths are true. You cannot hide, cannot run. It is everywhere and it is nowhere." He falls silent, staring at his own hands for a time. Finally, he speaks, "Fire is the only way. The sacrifice is necessary." You don't press for more details. It's clear he isn't willing to share them. — [experience 5]

### B-11 (boat)

POP. POP! BOOOOOOOOM! An explosion rocks the ship from the port side, swinging the mast and throwing the crew into a frenzy of action. You rush to the side of the ship to find the cause: ominous barrels floating on the ocean's surface. Each has been painted blue in camouflage, but they're not hard to spot if you know what you're looking for.

A deckhand delivers a status report: "Not too much damage to the ship... we're getting it patched up, and we'll be underway again soon. But there's a few dozen of these we can spot from the crow's nest. It's like an ocean minefield... wouldn't be surprised if someone set it for Lurkers."

**A.** Send out a rowboat to retrieve one of the devices.
- A few crewmembers carefully pilot a rowboat out to the nearest barrel and hoist it back onto the ship. It's clearly made to blend in from below. It has an exceptionally sensitive ignition charge designed to detonate on impact-the whole setup would probably mean death to an unsuspecting Lurker. You deactivate it and stow it in the ship's hold for the time being. — [item 211]

**B.** An ocean full of explosives in your path? Sounds like target practice.
- "Aim. FIRE!" The prospect of destroying a minefield would be slow work were it not for the sheer fun of watching barrel after barrel detonate on the water. After a half dozen test explosions, the crew expertly uses the wake of the ship to knock barrels together, resulting in chain reactions of even more epic proportions. You don't know who put so much work into laying this trap, but there couldn't have been better entertainment on the way to your destination. — [morale 2]

### B-12 (boat)

Violet, the Valrath researcher investigating Lurker behavior, stands at the edge of the ship, scanning the horizon with a spyglass. When she heard you were venturing into the open water she begged to join you, and you don't mind the company.

"That one!" She shouts and points excitedly. You squint, unable to make out what she's pointing toward. "That's the perfect wave!" In a flash she pulls off her purple clothing to reveal a fashionable and equally purple swimsuit. She tosses off her shoes and rushes to the back deck, grabs a rope and makes the most elegant dive into the water you've ever witnessed.

Before you have a chance to raise the alarm, you hear her wild whoops from the ocean below-she's balancing on a wooden board and being towed by the ship, expertly riding the waves. With a huge smile she beckons you join her: "Get down here!"

It actually looks fun.

**A.** Attempt to surf.
- si traits chaotic, nimble : You join Violet in the water and she shows you the basics. After a few minutes, you're balancing, and before the day is out, you've even invented a few moves of your own! — [inspiration 1]
- si otherwise : You try to keep up with the Valrath researcher, but she has more innate talent for it than you ever will. You're soaked, dragged behind a boat, and covered in seaweed by the time you pull yourself back onto the deck. — [discard 2]

**B.** Order her back into the ship.
- si traits intimidating, persuasive : You shout at Violet to get back into the boat before Lurkers, Abaeli, Piranha Pigs, or Lightning Eels make a meal of her. She dismounts and returns to the deck, "Sorry, it's just something I'd read about." — [noEffect]
- si otherwise : You shout at Violet, but she ignores your pleas. After a few minutes of ineffective hollering for her to return to the ship, the commotion draws a school of Piranha Pigs. The ensuing rescue leaves you with nothing but a mumbled apology from Violet and the scrapes to remember it by. — [scenarioDamage 3]

### B-13 (boat)

The wind has been at a total standstill since shortly after you departed, and the water is a mirror of calm. It could be hours before you can get back underway, and you've exhausted all forms of entertainment on board. You're poking at a mass of algae drifting past when your boat-hook strikes glass-it's a message in a bottle! You drag it up, pop the cork, and read the contents with excitement.

"I hope this message finds you well. I've found myself with some time, waiting for the winds to pick up and carry our party to our next adventure. I commit this note to the waves and hope it brings you joy some day in the future."

It goes on to describe some incredible adventures on the high seas and in the areas around Frosthaven. The whole thing reminds you a bit of your own journey.

**A.** Write a note back.
- You write a pleasant note designed to lift someone else's spirits in the future. You make sure to include all sorts of interesting anecdotes about your time battling monsters and embellish just a little bit-but certainly not enough to be unbelievable. You seal it with a cork and toss it into the water. The current carries it away, mixing in with everything else to be found in the vast ocean. — [morale 1]

**B.** Write a note back, but include a few gold coins in the bottle to really brighten the day of whoever finds it.
- You write a note designed to lift someone else's spirits in the future. You mention the monsters you've slain and the incredible regions you've traveled. While it's mostly an accurate retelling, you don't shy away from "enhancing" a few elements to keep the reader's attention. You finish with some pleasantries and well wishes, dropping a few coins into the bottle before sealing it with a cork and tossing it into the water. The current carries it away, mixing in with everything else to be found in the vast ocean. — [loseCollectiveGold 3; event boat, B-14]

### B-14 (boat)

The wind has been at a total standstill since shortly after you departed, and the water is a mirror of calm. It could be hours before you can get back underway, and you've exhausted all forms of entertainment on board. You're poking at a mass of algae drifting past when your boat-hook strikes glass-it's a message in a bottle! You drag it up, pop the cork, and read the contents with excitement.

"I hope this message finds you well. I've found myself with some time, waiting for the winds to pick up and carry our party to our next adventure. I commit this note to the waves and hope it brings you joy some day in the future."

It goes on to describe some incredible adventures in the areas around Frosthaven and on the high seas. The whole thing reminds you a bit of your own journey, albeit more fantastical than you can find really believable. The author clearly took some liberties with the truth.

But there's an additional boon: you find a few gold coins at the bottom of the bottle!

**A.** Keep the coins and document your own journey.
- You write a note designed to lift someone else's spirits in the future. Unlike the clearly-concocted story you found in the bottle, you take the time to accurately recount your journey. You can't help but marvel at how fantastical it seems when written out this way. You dump the few coins out to make room for your letter, then seal it with a cork and toss it in the water. The current carries it away, mixing in with everything else to be found in the vast ocean. — [collectiveGold 3; eventReturn boat, B-13]

**B.** Leave the coins in the bottle and write your own note back.
- You write a pleasant note designed to lift someone else's spirits in the future. You make sure to include all sorts of interesting anecdotes about your time battling monsters and embellish just a little bit in the right spots-but certainly not to the unbelievable extent the original author had. You make sure to leave the few gold coins at the bottom of the bottle to brighten the day of someone more in need than you.

You seal it with a cork and toss it into the water. The current carries it away, mixing in with everything else to be found in the vast ocean. — [morale 1]

### B-15 (boat)

"Blasted fishmen!" Captain Doghogger laments as a group of Abaeli riding Piranha Pigs crest up out of the ocean, shooting straight at you in a "V" formation. There are quite a few of them. "Ready for boarding!"

You prepare for a rough battle with the Abaeli when something else from below suddenly lurches the boat forward. At first, you fear it is more enemies, but then the Crashing Tide emerges from the water between you and the approaching threat. With a wave of its claw, it sends another wave at you, pushing your boat further away to make a clean escape while it engages the enemy.

"Our lucky day, boys!" Barks Doghogger. "Looks like the Lurker would rather eat some fish over our soft, pink flesh. Man the sails! Let's get clear of this mess!"

**A.** Flee the scene.
- As the boat sails away, you stand at the stern, watching as the fight between the Crashing Tide and the Abaeli fades into the waves. It looked like the Lurker was doing fine. Surely they'll be alright. They knew what they were doing.

Right? — [noEffect]

**B.** Tell Doghogger to turn the ship around. There are too many Abaeli for the Crashing Tide to handle, and you need to help.
- Doghogger stares at you for a good couple of seconds, clearly contemplating if anyone would miss you if "accidentally" fell overboard, and then he growls out: "COME ABOUT!"

The ship careens around and heads back toward the fight. The Crashing Tide is clearly surprised-or, as some might say, distracted-by your return. The tide of the battle shifts slightly and the Abaeli swarm over the Lurker. You're able to peel off some of the fishmen to fight you instead, and by the end of it, you all are worse for wear.

The Crashing Tide projects feelings of frustration into your mind and then descends back into the ocean. — [scenarioCondition wound]

### B-16 (boat)

Reports have been mounting about Abael pirates attacking fishing vessels leaving Frosthaven harbor. Satha has granted each ship a small contingent of Town Guard as a precaution. You didn't think it was necessary, but Captain Doghogger looks relieved to have the extra forces aboard.

Sure enough, halfway into your journey, Abael splash onto the top deck of your boat. Captain Doghogger shouts to the crew: "Drive them off! We have the advantage on the ship-toss them into the sea before they gut you alive!"

Maybe it's not a bad idea to have a little help after all.

**Résolution.** Select any five cards from the town guard deck to bring as crew on board, then resolve the back side of this event.
- [Using only the town guard cards you selected:]

**Résolution.**
- [Using only the cards you did not slect to bring with you on your journey:]

### B-17 (boat)

The storm swirls around your ship, threatening to drag the crew to a watery grave. A flash of lightning punctuates the driving rain as the boat lists dangerously into wave after wave.

But then you spot them slicing through the water: dozens of Abaelii swarming around four Lurkers. The Lurkers are clearly outmatched, but the inclement weather leaves you fighting for your own survival. The wind begins to pick up, and a swell of water pushes you directly toward the confrontation-your ship is driftwood being thrown around an angry ocean.

**A.** Man the cannons and help your Lurker friends.
- si traits armored : You rush up to the cannons just as another crack of lightning floods your vision-it's a direct hit. — [traitScenarioCondition armored, wound; traitScenarioDamage armored, 3]
- then : You fire the cannons into the water at the Abaelii, who are forced to break off their attack and dive further underwater. The Lurkers express their thanks and rally around your ship, slowing the rocking and keeping you as steady as they can until the storm subsides. — [scenarioCondition bless, muddle]

**B.** This is the Lurkers' domain. Get the crew below decks to shelter from the storm.
- You assist the crew in getting below decks and hope for the best. Lightning strikes up a fire on the mast, but the frigid rain quickly douses it. It is a perfect balance of chaos. When the storm finally lets up, you go looking for the Lurkers, but they're nowhere to be found. You hope they're okay. — [scenarioCondition muddle]

### B-18 (boat)

You've sat in complete silence, motionless, for what feels like an hour. You pan your head slowly around the ship: everyone is frozen in place, not daring to move a muscle for fear of announcing your presence with a creaking deck. You work up the nerve to glance over the side and down into the water: sure enough, it's still there, circling.

You don't know quite what the dark mass is-when it first arrived, the deckhand mouthed "Leviathan" to his ship-mate. It's bigger than the entirety of Frosthaven, and judging by the looks of the seasoned crew, sitting still for an hour is an appropriate reaction to sighting it. Captain Doghogger slowly makes his way over to you.

He whispers: "He's a patient beast. He isn't moving on... We'll need to do something."

**A.** Quietly lower the sails and push forward to your destination.
- With imperceptible slowness you work with the crew to lower the sail just far enough to catch a bit of wind. The ship starts to move, and you see the dark mass left behind in your wake. Then, to your horror, it begins to move toward you. The tip of a fin breaks the surface and crashes into the ship, splintering the deck and knocking several of your shipmates beneath the waves. Their screams add to the distraction as you escape, and no one speaks for the remainder of the journey. — [loseMorale 2]

**B.** Drop something heavy into the water to give it a new target while you make your escape.
- si loseCollectiveResource 1, metal : You drop a chunk of metal off the back of the ship, causing a loud SMACK as it hits the water. The Leviathan dives after the decoy and your crew takes the opportunity to get underway. — [noEffect]
- si otherwise : You can't find something suitable to distract it. — [outcome A]

### B-19 (boat)

It is a calm, relatively pleasant day out at sea when Captain Doghogger starts muttering doomed prognostications. You ask about bad weather, but he shakes his head.

"It's not the sea," he warns. "Abaeli are close. I can smell 'em."

A couple tense minutes go by before a massive blue whale breaches the surface of the water next to your ship. On it ride a dozen or so Abaeli hunters. They look prepared to attack, but something gives them pause.

The Abaeli look at you and then begin arguing among themselves in a language you can't understand. Over the heated bickering, however, you do pick up on one word they repeat throughout. It's a word that stuck in your mind while dealing with Lihrey and the Fish King. You think it means "Leviathan".

**A.** Take the opportunity to attack while they are distracted.
- Not letting this advantage go to waste, you silently signal the crew, who begin preparing the cannons while you shoot at the Abaeli in a surprise attack. Realizing they've lost the upper hand and are about to have their whale riddled with cannonballs, they shoot a few poisoned arrows and retreat back into the depths. — [scenarioCondition poison]

**B.** Wait to see what they decide.
- Before too long, the biggest of the Abaeli hails you.

"You are the ones who stopped the mad Fish King from absorbing the scale of the Leviathan and laying waste to our neighboring kingdom, yes?" He asks. "We appreciate this greatly. Normally we demand tribute from your kind, but you have done more than enough to earn safe passage through our waters. May the grace of the Leviathans be with you in your travels!"

With that, the giant whale descends and the waves engulf the Abael hunting party, leaving you in peace. — [scenarioCondition bless]

## summer-outpost

### SO-01 (summer-outpost)

Knock knock knock! "Mail call, open up"

You open the door to find a grumpy Quatryl with a low-riding sack of mail. She tosses a lumpy package wrapped in cord to you. "No name, but this address. It's yours now!"

As she walks away she snaps her fingers, remembering something. "Oh, right. This too." She hands over a letter addressed to you.

As she wanders off toward a drink, you rip the letter open to read a note scrawled in excellent cursive: 

&emsp;"Please do not open the package.
&emsp;We will retrieve it.
&emsp;-Leonidas and Maximus"

**A.** Open the package.
- You tear open the edge of the package, just to get a peek. The closer you look, the less there is to see... it's empty. Sometime later a pair of Aesthers dressed in drab yellow arrive at your door.

"Hello mercenaries. We are Leonidas-" "-and Maximus. We have come for our package."

You feign confusion and they return the sentiment.

"Oh. Perhaps we have come too early-" "-or too late. We will return." — [event summer-outpost, SO-40]

**B.** Respect their request.
- Against all the curiosity in your being, you refrain from opening the lumpy package. A short while later two Aesthers dressed in drab yellow arrive at your door.

"Hello mercenaries. We are Leonidas-" "-and Maximus. We have come for our package."

You hand it over, and they tear open the top, reaching much too deep inside to be obeying the laws of the universe. Out comes a large black diamond.

"The Shadow Gem. We have-" "-your payment, as agreed."

They hand you a sack of coins and then turn and leave, passing the diamond back and forth between them. — [collectiveGold 30]

### SO-02 (summer-outpost)

A young man who runs a fruit stand and a fetching girl in the town guard have chosen each other for eternal bliss. Today is their wedding day. Against all odds, Xain, your friend-in-frequent-need, is their wedding planner. He rushes up to you just before the ceremony in a mad panic.

"Big trouble," he whispers. "BIG trouble! Everything is going wrong! The groom wanted white snowbirds to be released at the end of the ceremony, but the box of birds, uh... expired, in the cold.

"Don't worry, though, I've got it covered! I caught a box full of snow imps and we'll release those, no one will be able to tell the difference. But, uh, they're naturally pretty gray, so I need you to paint them white." He thrusts a bucket of white paint into your hands.

"Thanks, gotta go pick red tin-berries out of the fruit salad I made-apparently the groom is allergic. And the bride... or I guess they're just poisonous. Thanks!"

The ceremony starts in 20 minutes. You've gotta be kidding...

**A.** Paint the "snowbirds."
- The snow imps are half-conscious in a box conspicuously labeled "DO NOT EAT." A liberal dousing of paint later, your arms are slashed up but the imps look sort-of almost-kinda like snowbirds, if you are distracted or blind.

When the kiss finally comes, the cage is opened and the imps are startled enough by the cheering and confused enough by the paint that they make a mad dash for the sky. It's a beautiful finale. Xain mouths "Thank you!" from the sidelines. — [morale 1; scenarioCondition wound]

**B.** Try to catch enough real snowbirds in time.
- si traits resourceful : Using a makeshift bird caller, you're able to collect enough snowbirds to fill a crate. When the kiss finally comes, they burst out in a beautiful spectacle. Xain sidles up next to you. "See? Told you no one could tell." — [morale 2]
- si otherwise : You try to gather snowbirds, but they're too crafty for the small trap you've set up. You're so engaged in the task you nearly miss the ceremony, and walk up in horror just as Xain unleashes a box of unpainted snow imps on the crowd.

The couple make a full recovery. — [noEffect]

### SO-03 (summer-outpost)

Hear ye, hear ye! I am the crier of the Great Dallum, the most powerful seer the world has ever known!" An ostentatiously dressed man is shouting in the middle of town, drawing a crowd. "It is my great honor to advise you that the Great Dallum has selected this outpost for his next visitation!"

There are audible gasps from the crowd. "He will arrive in a fortnight! Prepare yourselves and be merry!"

As the crier packs up, Frosthaven's citizenry come alive: "The Great Dallum? Here?" and "We'll need to prepare a feast!" and "We'll need an offering-I've heard he grants the wishes of those who please him with lavish donations!"

Even Mayor Satha looks to be hiding excitement under a façade of civility… this should be an event to remember.

**A.** Help clean the streets to make a good impression.
- You put in the work to clean up the dirt-and-snow-covered streets of Frosthaven. Many of the residents come out to join you, excited. A young lady chats your ear off while sweeping, her face beaming.

"I heard from a friend his watery-blue eyes see straight into your soul. He speaks quietly, but he knows your name without asking. He's the most incredible seer the world has ever known!" — [morale 1; inspiration 1; sectionWeeks 180.1, 2]

**B.** Assist in the preparation of a feast.
- You join a hunting party gathering wild meats and harvesting vegetables outside Frosthaven. An older man has more spring in his step as he picks snowthistle to use as a tangy garnish.

"He's got rough hands from working the fields before he got the gift of sight. Long, beautiful hair, not bald like me. Never met him, but heard he talks slow-not like me-he wants to make sure you get the attention you deserve. Great man, that Dallum." — [morale 1; collectiveResource 1, snowthistle; sectionWeeks 180.1, 2]

### SO-04 (summer-outpost)

A gentleman you haven't seen before wearing a dapper vest has set up a small table for cards on the street corner. He beckons you over.

"Three Card Monte. Familiar? Simplest game there is." He pulls out three worn cards, frayed from use, and flips them upright on the table. "Just need to watch the red queen. Ignore the spades. Just spot where she goes, nice an' easy." He flips the cards face-down and with slow, deliberate movements shuffles their positions. With a flourish he invites you to pick where the queen wound up.

You point to the queen. He flips it upright with feigned surprise. "You got it! And on your first try. Say, why don't we make this interesting?"

You agree to a wager. He shows you the queen, then shuffles the cards across the table. "Tell you what, let's make this even simpler. I'll remove this one here..." he plucks a card off the table, showing it's a spade. "That leaves just two cards. Which'll it be?" You're sure you followed the queen to the spot on the left.

**A.** Pick the card on the left.
- You point to the card on the left. He flips it dramatically over-looks like a spade. "Sorry, pal. It takes a certain smarts, better luck next time." — [loseCollectiveGold 5]

**B.** Pick the card on the right.
- You point to the card on the right. He flips it dramatically over-looks like a spade. "Sorry, pal. It takes a certain smarts, better luck next time." — [loseCollectiveGold 5]

**C.**
- If you shouted "cheating!" or "neither!" instead of choosing a or b : You flip over both cards at the same time-aha! Two spades just like you suspected! You knock the table to the ground and drive the charlatan out of town. Sometimes the only way to beat a cheater is to beat them at your own game. Looks like he left behind a pouch of something... — [item 124]

### SO-05 (summer-outpost)

A man walks through the open gates of Frosthaven, carrying a sturdy suitcase. He walks up to you with a broad smile.

"Hello! New in town. Terrible trip, really. Much too far, much too slow. You seem like exactly the sort of folk I was coming out here to see. So happy to make your acquaintance." He sets his bags down and stretches.

"Y'see, I've been working with some of the smartest Quatryls you've ever seen. They've come up with a railway system that would let us get goods and people in and out of an outpost like Frosthaven here lickety-split."

A small crowd has gathered. "Now, that's a big undertaking, obviously, but not with the brains of these Quatryls by your side. I expect this rail line to be up and running by next summer. I'm so confident, in fact, that I'm offering discounted tickets on the rails if you purchase them today. The ticket is guaranteed or your money back, but there's no guarantee there'll be enough tickets for everyone if you don't get them today."

**A.** Purchase a ticket for the future rail line.
- si loseCollectiveGold 10 : You hand over some coin for the ticket, which is a colorful piece of paper with beautiful embossing. This will clearly be a luxury rail line when finished. The effects of rapid transit on Frosthaven will be incredible! — [morale 1]
- si otherwise : Frustratingly, the price is too high for your current means. You watch with sadness as the last ticket sells out. — [loseMorale 1]

**B.** Quatryls or not, there's no way this guy will get a railway to Frosthaven.
- You shout down the slimy ticket salesman-it'd be impossible to build a rail line from Frosthaven to anywhere useful. The man rapidly packs up his suitcase and walks right back out the town gate. Some of your fellow citizens look disheartened... perhaps what he was really selling was hope of a brighter future. — [noEffect]

### SO-06 (summer-outpost)

A pretentious-looking visitor scolds Captain Olmstead, shouting for all to hear in the barracks yard.

"Shameful, just shameful. Is this how you greet an emissary from White Oak? It's a wonder you've survived this long at all! The condition of this camp-"

"Outpost, sir," Captain Olmstead interrupts.

The visitor looks flustered, then spots your ragtag group. "And look at these miserable guards! They aren't even wearing standard-issue armor!"

**A.** Excuse me? We're not guards, we're mercenaries.
- The emissary is shocked. "What? This outpost is so understaffed, you're forced to supplement the guard with mercenaries? That simply will not do. I'll include it in my report and see to it supplies arrive promptly." Captain Olmstead breathes a sigh of relief.

The emissary turns to you and presses a bag of coins into your hand. "Thank you for your service. We do appreciate those taking care of our assets, freelancers included." — [collectiveGold 15]

**B.** Fall in line and pretend to be guards.
- Captain Olmstead balls his fists and bites his tongue. "Yes, these are... guards." He stares daggers at you. "In... training."

The emissary makes a few marks on his pad of paper. "Well, it's still shameful to see them so underdressed! See to it they get the supplies they need. I expect them armored within the hour!"

Captain Olmstead smiles through gritted teeth. "Of course, sir. I'll see to it personally." The Captain leads you to the armory a little more forcefully than necessary. — [All characters without trait armored gain one itemSlot body item crafted from 1 or 2 material resources.]

### SO-07 (summer-outpost)

Your latest victory is the talk of The Crater. You celebrate your heroics with one toast too many before stumbling back to your bed and falling asleep in a giddy haze.

You wake to the sound of battle-the too-familiar roar of Algox morphing from dream to groggy reality. Flames from outside cast an eerie mural on the wall of your longhouse. What happened to the alarm?

As your wine-soaked faculties slowly return, you notice the families that share your longhouse are in various states of panic. You've been through raids before, but it was always with a weapon in hand, facing your foe; inside the longhouse, unarmed and unarmored, you see in these people a kind of helpless terror you hadn't experienced before now.

A crash outside snaps you from your reverie. Across the road, a group of Algox smash a stack of barrels and throw a torch into the pile before turning toward your longhouse. The other residents see them too.

**A.** Hide with the residents and keep them calm.
- You motion for the residents to tuck themselves against a wall. You grab your weapons and watch the door, but it doesn't move. You are able to keep the residents calm, but your strength was missed in pushing back the attack. — [morale 1; outpostAttack 5]

**B.** Make a stand at the doorway.
- These attackers picked the wrong longhouse. You arm yourselves and rush outside, where the Algox are striking up more torches. The fight is brutal but quick, and you tell the residents to stay inside while you run off to join the rest of the guards. — [scenarioCondition wound]

**Résolution.**

### SO-08 (summer-outpost)

Regardless of season, Frosthaven and the surrounding environment is covered in a blanket of snow year-round. This week shows that even the most reliable of weather can take a break every now and then: the sun is shining, the air is warm, and the icy paths have melted into mud and stone.

The outposters are taking advantage of the heatwave by enjoying a splash in the bay. The Quatryl mail-carrier has taken to delivering popsicles made with ice harvested from the shade of the mountainside, and even Mayor Satha has paused her duties to take a running dive off the dock into the still-cold water.

Only one group is going about as normal: the town guard. Captain Olmstead has demanded the guard be at high alert and double the patrols.

He barks orders from the harbor tower at the sweating guards on patrol: "All manner of sea life is just waiting to eat us alive! Be ready for them!" The fully-armored guards look to be on the verge of collapse in the sweltering heat.

**A.** Encourage Captain Olmstead to relax and let the guards enjoy a day off.
- si traits persuasive : It takes the sharp tongue of a mercenary that knows the importance of vigilance, but you convince Captain Olmstead to give the guards a break. No sooner have they stripped off their armor and waded into the water than the attack begins: lightning eels, driven further inland by the heat, start stunning and dragging people under the icy waves. You are forced to rush out and fight off the eels, all while Captain Olmstead glares at you with unadulterated fury. — [scenarioDamage 2]
- si otherwise : Your disregard for safety falls on deaf ears, and Captain Olmstead has you escorted out of the tower. The guards are at least appreciative of your attempt. — [outcome B]

**B.** Safety first. It's good someone is watching out for the relaxing populace.
- Screams ring out from the harbor, and Captain Olmstead blows a whistle hanging around his neck. Instantly, two teams of guards push past the outposters wading in the water and start stabbing spears at the icy waves. A red tint creeps through the bay-lightning eels were about to make a quick snack of Frosthaven's populace. Good thing someone was on the lookout... and shockingly enough, the eels make a pretty tasty dinner. — [morale 1]

### SO-09 (summer-outpost)

"I'm trying to explain, that's the very root cause of all of this! They're not aggressive by nature!" Violet, the local Lurker researcher, is pleading on the street with Mayor Satha.

"Right. And they have terrifying claws and razor-sharp protrusions because they're peaceful." Satha is having none of it. Violet is nervously balling up her purple scarf, clearly on the verge of a breakdown.

"Please, you have to understand. My research suggests-" Satha cuts the Valrath off.

"Your research suggests the capital is willing to waste resources. Resources that could be better put to use protecting the people of this outpost from those same Lurkers you so desperately want to repaint as benevolent! I'll be confiscating your supplies for the defense effort."

**A.** Come to Violet's aid-there's more to the Lurkers.
- You intervene in the heated discussion and provide some reports from the field. Yes, the Lurkers can be an impressive adversary, but there are indications there's more to their actions. Violet is visibly relieved at your help.

Satha grunts. "Fine, if you think there's value here, introduce her to the guard. But if her crackpot ideas don't pan out, I'm holding it against you lot." — [event winter-outpost, WO-62]

**B.** Back up Satha's assessment-Lurker research is a waste of resources.
- You can't help but side with Satha under the circumstances: the Lurkers have proven, time and again, to be vicious killing machines with physiology to match. You don't doubt that Violet means well, but if there are resources that could be used to protect the town, it's better for Satha to use them on defense rather than research projects.

Violet lowers her gaze, then walks off without another word, dejected. — [event summer-outpost, SO-39]

### SO-10 (summer-outpost)

"Care to make a trade?" A man with skin rough as leather beckons you over to the stool he's set on the main street through town. "I've got the best deals on building materials, come have a chat." You wander over to hear his pitch.

"The trick is buying this junk in bulk down in the real cities, then it's just a matter of hauling it up here. Massive profits for me, good deals for you. It'll take a few weeks to get here, but you can't beat the cost." He flips through a notepad, doing the math in his head. "I've got enough room on the next shipment to squeeze in a few more things if you're interested. I'll even cut you a better deal than these other suckers just so I can head out before it gets dark."

**A.** Order 5 lumber and 2 metal (requires 15 gold).
- The merchant marks down your order in his ledger. "Alright, five lumber and two metal. Should be a few weeks before it gets here, what with the pass and all." — [loseCollectiveGold 15; sectionWeeksSeason 103.2, 3, winter, 2, summer]

**B.** Order 5 metal and 2 lumber (requires 15 gold).
- The merchant marks down your order in his ledger. "Got it, five metal and two lumber. I'll bring it over to your place when I get back." — [loseCollectiveGold 15; sectionWeeksSeason 179.5, 3, winter, 2, summer]

**C.** Take him up on the offer some other time.
- "Suit yourself. I'm sure there's a buyer looking for a deal somewhere in this popsicle." — [noEffect]

### SO-11 (summer-outpost)

Pinter Droman, Frosthaven's resident Quatryl tinkerer, is unwrapping a package wrapped in brocade in his workshop.

"Come take a look. Can't believe it. One of the guards just dropped this off. Says he found it on the hillside." Out from the cloth comes what looks like a long metallic-purple blade. "Remarkable! Believe it or not, this is an antler from a Brummix. Quatryl settlers brought them here over a century ago, but they all died out. Or so I thought."

"Watch this!" He swings a heavy wrench at the antler, snapping it in two pieces.

"Alright, let's see if the myths are true..." He grabs the two halves of the antler and gently touches them together. Like magic, the two pieces fuse back together, looking as perfect as when he first unwrapped the antler. Pinter is grinning from ear to ear.

"A marvel of nature! Now what should we use it for?"

**A.** Use it as a mutable material for crafting.
- Pinter fires up the furnace. "We'll need to get it nice and toasty to melt this beauty!" Pinter lobs the Brummix antler in. Soon, a purple liquid pours out the side and drains into the mold for three shiny purple bars.

"Should be good for just about anything. Take it-just promise me if you ever find that beautiful Brummix, you treat it well. I heard they're crazy for axenuts, if you'd believe it." — [morale 1; Gain 3 collective material resources of any kind.; campaignSticker brummix]

**B.** Weave it into an art piece.
- You return several hours later to find Pinter filing the last edges off a stunning purple necklace. He wipes it with the edge of his shirt sleeve and hands it to you.

"You take it. Just promise me, if you ever find that enchanting Brummix, you treat it well. I heard they're crazy for axenuts, if you'd believe it." — [morale 1; item 31; campaignSticker brummix]

### SO-12 (summer-outpost)

An incoming merchant ship tipped the town fishermen off to a dense school of large fish, about an hour's row up the bay. Captain Olmstead asked you to accompany and provide protection to the fishing expedition.

The merchants were right-after an afternoon in the calm water, the boat was full of enough fish to last the town half of winter. Which is why you're so dismayed when an Abael pops his head out of the water.

"Per the Treaty of Deep Bay, these are our fish. Fin them over and leave immediately." He glares at you with black, unblinking eyes. You try to explain you've never heard of this treaty, but he cuts you off. "Your disrespect for those already here and ignorance of our ways is no excuse. Give me the fish or face the consequences."

**A.** You have plenty of enemies already, and it's not worth making more. Besides, you have no idea how many Abaeli are in the water below you.
- Even if this treaty is nonsense, it's not worth the risk. You order the fishermen to dump the fish overboard. They grumble, but comply. With a splash, you watch lunch slowly sink into the depths. — [loseMorale 1; skipThreat]

**B.** There's no treaty. This Abael is full of chum and just wants a free lunch. Keep the fish and row back to Frosthaven.
- "You'll regret this! The Treaty has very specific penalties for violations!" He yells after you, just before disappearing under the waves. — [noEffect]

**Résolution.**

### SO-13 (summer-outpost)

A Valrath man comes up to you in the street. "Say... you spend some time outside the walls, right? Happened to come across any snowthistle?" He speaks in a low voice, and his hood makes it difficult to make out his face.

Before you have a chance to respond, a portly woman rushes up with a broom, smacking the Valrath on the back. "You again?! Leave these people alone!" The Valrath scurries off into an alley without another word. The woman turns to you, her hands on her hips.

"Valraths and snowthistle, am I right? For most people it's a garnish, or medicinal. For them-well, they can't get enough of the stuff. Addicts!" She mumbles to herself as she heads back into her home.

You continue your walk, but hear the Valrath's voice down the alley. "So? Have any? I've got coin."

**A.** Sell the Valrath some snowthistle (requires snowthistle).
- si traits valrath : The Valrath energetically prepares some of your snowthistle for sharing. Surely, a little bit couldn't hurt-oh, it's evening now. Well, just a bit more for the road-is that the morning sun? The buyer smiles. "Let me know if you get more. Happy to share." — [morale 1; collectiveGold 15; Lose all collective snowthistle.]
- si otherwise : You hand the Valrath some snowthistle, and he licks his lips. "Good, nice quality. Happy to put any excess to you have to better use..." — [Lose any number of collective snowthistle.; Gain 5 collective GOLD for each snowthistle lost.]

**B.** Admonish the Valrath for his pursuits.
- si traits persuasive : You offer encouraging words, reminding the Valrath that his pursuits don't need to define who he is. He grumbles as he slinks down the alley. "I'll, uh, consider what you said." — [noEffect]
- si otherwise : You tell the Valrath just how troubling his actions are for society. He waves you off. "Keep your opinions to yourself! And, uh, let me know if you come across some snowthistle, obviously." — [noEffect]

### SO-14 (summer-outpost)

A group of mercenaries are strapping supplies onto a donkey-drawn wagon. A woman in gleaming armor stows a warhammer, ignoring the agitated old man nattering at her.

"Bah, go on then and rush to your deaths. There's nothing up that mountain but an unmarked grave with your name on it." He scrunches his face, struggling. "Or I should say without your name on it! Because it'll be unmarked, and no one will find you!"

He turns to you. "These mercenaries are abandoning Frosthaven to venture into the hills for adventure. Waste of good manpower, I say!" The mercenaries certainly look to be on the younger side, still excited for a march outside the walls.

A plucky Quatryl gathers a crowd with notes from her lute, hopping onto the back of the donkey. "How about it, then? Who will fund our journey to treasure?"

**A.** Mercenaries should be supported. Help them purchase supplies in return for a cut of what they find.
- si and {'type': 'loseCollectiveGold', 'values': [10]}, {'type': 'loseCollectiveResourceType', 'values': [2, 'herb_resources']} : You see them safely on their way and hope for the best as they make their way out of Frosthaven's gate and into the unknown. The backing of someone like you is enough for the town to also throw in their support, and an Orchid with a longbow strapped to his back nods in thanks as they pass. — [morale 1; event summer-outpost, SO-37; event summer-outpost, SO-38]
- si otherwise : [outcome B]

**B.** The old man's right. They're walking to their doom. Try to stop them.
- You stop an Orchid mercenary as he loads the last of the meager supplies onto the wagon. He clearly hasn't seen much combat-you describe just how dangerous this could be.

"I... uh, I didn't think of it that way." He walks off to talk with his companions who start looking more concerned. Eventually, he returns. "Thanks for the dose of reality. I'm probably better off just joining the town guard. I guess we won't be needing this." He hands you the object that inspired their adventure. — [randomScenario; soldier 1]

### SO-15 (summer-outpost)

"Damn White Oak! They give us half a budget and still expect us to stay alive!"

Captain Olmstead is stomping around angrily. He punctuates his frustration by knocking a weapon rack to the floor.

"Upgrades to the barracks could mean the difference of lives in this town, and we're stuck filing requests that take months to get through the pass and back-just to have their stupid red 'rejected' stamps!" He grabs a training sword and stabs it into the straw belly of a practice dummy. "ARRGH!"

This seems like a bad time to ask if there are any new jobs posted.

**A.** Offer to cover the cost of upgrading the barracks yourself.
- si loseCollectiveGold 10 : You offer to make up the budget deficit to upgrade the Barracks out of your own pocket. Captain Olmstead's eyes widen.

"You mercenaries are not nearly the scum Satha thinks you are. I'm going to tell her right now!" — [upgradeBuilding barracks, 4, 2]
- si otherwise : [outcome B]

**B.** Leave and come back later.
- Captain Olmstead grabs a decorative shield off the wall and begins bashing it against the straw face of the practice dummy. He soon abandons the dented shield and starts furiously clawing the dummy, pulling out big tufts of straw with his bare hands.

You take that as a cue to return at a more convenient time. — [noEffect]

### SO-16 (summer-outpost)

You're settling in for the night when a stern knock raps against the front door to your longhouse. It's a squat, sweaty Quatryl mail carrier, intent on making a delivery to your longhouse. You look at the package: the address is right, but the name belongs to a previous resident who met an unfortunate end under an Algox raider's fist.

You nod noncommittally and accept the package. You're saving the mail carrier a long trip back with the box, really. Now you just have to figure out what to do with it.

**A.** Keep the contents for yourself.
- Inside you find heartfelt letters, a warm sweater, home-baked bread, and lots of well-wishes from a family in the capital. It feels awful to sift through, knowing the intended recipient's fate. — [collectiveGold 5]

**B.** Pass it along to some of the previous resident's friends.
- You find some of the dead guard's companions at the barracks and hand off the package. Opening it is a somber occasion, but, ultimately, all of the homemade items inside lift the soldiers' spirits, and using them brings back fond memories of their friend. — [morale 1]

### SO-17 (summer-outpost)

Frosthaven has been built up and burned down repeatedly, so just about anywhere you can plant a shovel has the potential for the remains of buried treasure-or just remains.

As such, the populace has taken up a morbid pastime: In the summers, when the ground is softer, groups of treasure-hunters spend afternoons working through patches of ground with pickaxes, hoping to dredge up whatever valuables lie underneath. One such group is making the rounds today.

An old-timer hollers at you with a toothless smile. "Care to throw in a hand? We found a lucky spot-you can keep whatever you find!" Couldn't hurt to join them.

**Résolution.** Make a deck of eight loot cards, comprised of any material resource or gold cards of your choice that you'd like to keep an eye out for.
- si traits strong : You can work through the icy ground more readily than others. — [Add 1 additional material resource or gold card to the deck.]
- THEN : [Add three herb resource cards to the loot deck and shuffle it. You may collectively draw from the deck as many times as you choose. Each time you draw a card, if it is:]
- [Material resource: Gain 1 collective resource of that type.; Money: Gain 3 collective GOLD.; Herb resource: Lose 1 morale. (You found the remains of a former citizen.)]
- When the sun begins to set, the old-timer stops by to discuss how the group fared. "Not a bad haul, eh? Aside from the skeletons."

### SO-18 (summer-outpost)

It's almost time to head out on your next mission, but you have a few minutes to kill. You decide to stop by The Crater, the burned-out drinking spot where a tavern used to be, hoping to find a drink. Instead you find Xain, your sometimes-friend (and always-trouble).

"Place your bets, ladies, gentlemen, and Savvas. Get the latest odds right here! Will Frosthaven's favorite mercenaries return triumphantly? Or will they succumb to the treacherous, harsh wasteland, never to be seen again?" Xain turns to collect a gold piece from a Valrath behind him and notices you.

"Oh, err. Just a minute folks!" The Orchid rushes over to you. "Hey there, friends! I uh... didn't see you there. Sometimes, we take a little poll on whether you'll make it back. A poll for, uh, money." A thought crosses his face. "Say! You wouldn't want to get in on this, would you? You could actually make a lot of money betting on yourself..."

**A.** Bet some gold on your success.
- [All characters resolve the following individually:]
- LOSE UP TO 10 GOLD : Ahhh, wow! You're quite the gambler. I wouldn't bet on these odds." Xain flashes you a smile that could warm an Algox's heart. — [Record the amount lost. If the next scenario is completed successfully, gain double the lost amount of gold.]
- si otherwise : I guess you could bet against yourself instead? Though given the odds against you right now it wouldn't be worth your time." He blinks, then leans in to whisper, "Because everyone thinks you're going to die." — [noEffect]

**B.** Bet some resources on your success.
- [All characters resolve the following individually:]
- LOSE UP TO 2 RESOURCES : Huh. Does Satha know you have all this? Well, had, I guess. Pleasure doing business with you!" Xain laughs loud enough to scare off a wind demon. — [Record the resources lost. If the next scenario is completed successfully, gain double what was lost.]
- si otherwise : I wouldn't bet on you either, to be honest." Xain doesn't notice your glare as he whispers, "I put all my money on that group of young-looking mercenaries with the donkey." — [noEffect]

### SO-19 (summer-outpost)

The sun is shimmering, the sea birds are honking, and this day seems uncharacteristically lively for the town of Frosthaven. Large carts of resources have just trundled in from a successful expedition, the crops have started to show, and even the populace has exchanged their upset grimaces for more welcoming grimaces. It could not be a more perfect day.

Several citizens have cornered Satha in the town square. One speaks up: "We've stocked enough away and the harvest is plentiful. It's about time we had something to celebrate here. Why not open the city coffers and sponsor a holiday?"

Satha contemplates the proposal, but she looks on the fence. You could probably sway her opinion.

**A.** Encourage her to declare a summertime holiday to celebrate the success of the season.
- You explain the virtues of a summertime holiday, highlighting the freshness of the fruit and how the town could dance into the night with the later summer sunsets. Satha is readily swayed.

"It's settled, then! We'll have a Summer Harvest Festival!" — [event summer-outpost, SO-36]

**B.** Encourage her to store the resources for a winter holiday, when the town may need to lift its spirits.
- You explain the virtues of a wintertime holiday, highlighting that hot drinks and bonfires could warm the hearts of the townsfolk, providing much needed merriment during the dark winter days. Satha is readily swayed.

"It's settled, then! We'll have a Winter Festival!" — [event winter-outpost, WO-61]

### SO-20 (summer-outpost)

A group of soldiers bearing White Oak's insignia ride into Frosthaven on horseback. They drag a half-dozen sorry-looking men connected by a long chain. One of the soldiers drops from his horse, handing the reins to a waiting town guardsman. "Where's Mayor Grimlo?"

Satha greets the soldier. "Dead. Algox fist, or maybe it was the spear-holes. Either way, I'm in charge now."

The soldier grunts, sizing up the new mayor. "New contingent of prisoners. Thieves, grifters mostly."

Satha folds her arms. "We're not a prison. The people here stay by choice, and we don't have room for layabouts."

The soldier brushes her off. "Put them to work, put them to death for all I care. They're delivered, find a place for them. Unless you'd like me to execute them?" The soldier draws his sword and puts it to the throat of the nearest prisoner.

**A.** Allow the soldier to execute the prisoners.
- It's dirty work, but the results are quick, and the consequences slim. The populace of Frosthaven is hardened enough that, by nightfall, it's little more than an anecdote over drinks. — [noEffect]

**B.** Encourage Satha to let them work for their keep and go free.
- You intercede and ask Satha to let the prisoners earn their keep like everyone else. She agrees to put them to work as town guard for the next season to pay off their sentence and pick up some honest skills. They look tremendously grateful for your intervention.

The soldiers are back on the road before night sets in. — [soldiers 2]

**C.** Go a step further and offer to house them in your longhouse.
- You know first hand how difficult it can be to get a foothold in Frosthaven, and there's no need to kick these unwelcome "guests" when they're already down. You offer them a place in your longhouse while they're getting settled.

The soldiers resupply quickly and start heading back out the main gate. Satha invites them to stay the evening, but their response is short: "We've heard plenty of stories about the safety of this outpost, and we'll take our chances on the road. Good luck with the prisoners..." — [sectionWeeks 41.3, 3]

### SO-21 (summer-outpost)

"Yeah, I bet you'd like that! Make me drag this up the Frozen Pass then stiff me for the payment!" A man pulling a sled piled high with goods shouts back over his shoulder at a group of rough-looking outposters. "Liars and cheats! No decent people in this place..."

You stop him and ask what's wrong. "Those crooks tried to convince me the lady who ordered this stuff for delivery died in a raid-they tried to get me to leave this stuff with them. Except I saw her talking with them not ten minutes ago! Scammers trying to get an honest merchant to leave their goods without payment. You don't want to pay? I'll drag it back down to White Oak myself!"

The hollering of the slighted merchant has attracted enough attention that the group of outposters he's accusing have begun to disperse.

**A.** Nobody gives Frosthaven a bad name. Go encourage the outposters to pay up.
- si traits intimidating : After a few tense words and some reminders about the last time they threatened the peace around Frosthaven, the ruffians come to their senses. They hand over some gold coins and the merchant turns over the goods-but not before snatching a few things in front of their eyes to hand off to you in thanks. The would-be crooks wisely choose not to make an issue of it. — [collectiveResource 2, metal; collectiveResource 2, hide]
- si otherwise : The scammers roll their eyes and walk off, leaving the merchant shouting obscenities at them as they go. — [outcome B]

**B.** No sense in dragging all those resources back down the mountain. Offer to buy them yourself, at a discount.
- si loseCollectiveGold 20 : After some significant back-and-forth, you calm the merchant down and convince him you'll help make his trip worthwhile. He doesn't look happy about it, but he agrees to sell you some of what he hauled up here so that he doesn't have to take everything back through the treacherous Frozen Pass. — [collectiveResource 3, lumber; collectiveResource 3, metal; collectiveResource 3, hide]
- si otherwise : He's not offering enough of a deal to make it worthwhile. He grumpily heads back out the main gate-but at least he's not making a scene. — [noEffect]

### SO-22 (summer-outpost)

A young boy sits by himself on the edge of the pier, the overhead sun casting a short shadow as his legs dangle over the water. He's dragging a rope attached to a wooden dowel through the water, occasionally stopping to throw chunks of rotting meat. It takes a few minutes, but you finally figure out what he's doing.

He's fishing. Or trying to, at least.

You recognize the boy-his father is a fisherman. Well, was, until he was killed in a recent attack. It seems like the kid is trying to do his father's job and help feed the town, but at this rate, he's more likely to scare fish away than catch any.

**A.** Surreptitiously pay someone a few coins to give the kid some fishing lessons.
- You flag down a respectable looking deckhand, motion toward the kid, and drop a few coins in his hand. You watch as he puts a hand on the boy's shoulder and they start talking, then you go about your duties. A few hours later, you see them still deep in conversation. You smile. — [morale 1; loseCollectiveGold 5]

**B.** Spend some time with the boy and teach him yourself.
- You approach the boy and sit down next to him. After a few minutes of silence, he looks at you and introduces himself. You ask if anything is biting today. Next thing you know, it's nightfall. You skipped out on today's assigned duties, but you're pretty sure you spent the day doing the most important work that could be done. — [One character starts the next scenario discarding two cards.; morale 2]

### SO-23 (summer-outpost)

Some workers have dragged a chunk of strange machinery from a site outside Frosthaven back to the workshop. A few blacksmiths are prodding it and commenting on the craftsmanship.

"Look here: no tool lines. Really remarkable stuff. Flat plating, gentle curves where needed, the whole thing's just a sight, really. Could learn a thing or two. From what we can tell, it was used as a smelter, so we're gonna open it up and see what makes this thing tick." With that, he pries open a panel with a crowbar, exposing the interior mechanics.

Before he has a chance to take a look inside, the machine emits a low whirr: "RAW ORGANIC MATERIAL MUST BE PROCESSED. PREPARE FOR SMELTING." The temperature gauges on the machine flip aggressively back and forth as it rattles and heats up. It's been a long time since this machine was last operational, and it looks to be on the verge of exploding. The onlookers rightly take the increasing noise as their cue to run.

**A.** Try to shut the machine down to preserve the research opportunity.
- si traits educated : You work quickly, probing the clockwork mechanics to find just the right cog. You can't deactivate it entirely, but you can at least release the heat valve to reduce the pressure build up. — [outpostTarget -1; collectiveResource 3, metal]
- si otherwise : You poke around in the mechanical guts, but you have no idea what to look for. The beeping intensifies, and you finally run for cover, but you're still a little too close for comfort when it goes off. — [scenarioCondition wound]

**B.** Destroy the machine to prevent it from detonating.
- With everyone fleeing you do what comes naturally: beat the device into submission. — [outpostAttack -5]

**Résolution.**
- [wreckBuilding workshop]

### SO-24 (summer-outpost)

An old man rushes up to you, desperation in his eyes.

"Please, I'm looking for my son. He was sent here for... well, it doesn't matter, but I've worked it all out with the authorities and he can come home. No one will tell me where he is. Please, you must have seen him?"

He describes the young man and you recognize him as one of the poor souls lost in a recent raid. It was a particularly gruesome death.

**A.** Tell the man the fate of his son.
- You have trouble finding the words, but start telling the man how his son fell to an attack. You're not able to finish before he collapses to the cold ground, weeping uncontrollably. You eventually convince him to come to The Crater with you, where you spend the rest of the night drowning his sorrows. — [loseCollectiveGold 5]

**B.** Spin a lie to give the old man some peace.
- You don't have the heart to crush this old man, and instead, tell him how his son met a girl here not long ago, and the two eloped. Rumor has it they've set up a cabin somewhere in the Coppernecks, but last you saw him, the two couldn't have been happier.

The old man nods, seemingly at peace. He thanks you for the information and prepares to head back to his hometown with a bit more spring in his step. — [morale 1]

### SO-25 (summer-outpost)

When the sun sets for the evening, an ominous blood-red moon rises in its place. It washes rough, crimson light over the landscape, painting the ocean in a flat maroon that gives the illusion of stillness.

Some of the locals have pulled chairs outside, chatting and gambling with the guards in the monochrome moonlight. The red haze makes it impossible to spot the Lurker marauders shuffling along the snowy beachfront, staying close to the ground, silent, inching closer to their victims.

By sheer luck, a patrolling guard's torchlight illuminates a carapace sneaking up from the water. The Lurker seems to recoil from it as the alarm sounds.

**A.** Tell the guards to light up the town and drown out the red moonlight.
- The Lurkers seem pacified by the effects of the lit town, and they recede from any buildings brighter than the dull red moonlight, concentrating their attention on the targets that were slower with their flame. — [outpostAttack 5; outpostTarget -1]

**B.** Drive the Lurker marauders back with torches.
- Whatever frenzy these Lurkers have churned up in the red moonlight fades in the fire, but they don't seem interested in leaving quietly. — [outpostAttack -5; outpostTarget 2]

**Résolution.**

### SO-26 (summer-outpost)

You're walking through town when you lose your balance for a moment. Perhaps you haven't eaten enough-no, there it is again. Ahead on the street, an older gentleman stumbles to the ground. Before you can rush over to assist, the shockwave hits: an earthquake is rocking Frosthaven!

**A.** Assist the town guard in bracing the buildings.
- You gather as many large wooden beams as you can find and set them up against the most vulnerable buildings-those leaning dangerously in the aftermath of the tremors. Hopefully it's enough to keep some of them from collapsing. — [loseMorale 1; outpostAttack -5]

**B.** Assist the town guard in digging out the injured.
- You narrowly avoid some scaffolding that topples into the street and help dig a citizen out from a chimney that collapsed on her. You hope there won't be aftershocks. — [noEffect]

**Résolution.**

### SO-27 (summer-outpost)

"This is not going well. This is not going well at all." A particularly short Quatryl paces back and forth behind the sales cart he's set up in the center of town. A prominent sign in flowery font reads "Snapdragon Smoothies!" Insulated containers hold delicious-looking iced beverages flavored with rockroot. Judging by his remaining inventory, sales haven't been going so well.

"It's summer! How is it this cold? People should be lining up for my creations!" He brushes off some snow accumulating on the lid of his display-drink. "And snow? How am I supposed to sell anything in this weather?" He is apparently unaware that Frosthaven has cold weather nearly year-round.

"The difficult part of this business is getting the things frozen in the first place. This is a disaster!" He looks at you, pleadingly. "You'll help me, won't you?"

**A.** Take pity on the poor Quatryl and buy a rockroot smoothie.
- si loseCollectiveGold 3 : The Quatryl is delighted to make his first sale of the day. Attempting to get a sip of your purchase proves fruitless, though: the drink is totally iced over. You can't imagine this business lasting long. — [morale 1]
- si otherwise : You're not willing to buy ice when it's literally lining the streets around you. You leave the Quatryl to think through his future business plans before jumping on an idea. — [noEffect]

**B.** Try to drum up business for the Quatryl.
- si traits persuasive : You grab a smoothie and make a big scene about just how incredible the flavors are and how refreshing it is, despite the cold weather. After a few minutes other interested buyers start taking notice, and once some drinks are sold, word-of-mouth takes over. The Quatryl can't thank you enough and splits the profits. — [morale 1; collectiveGold 10; collectiveResource 1, rockroot]
- si otherwise : You try to talk up just how great the smoothies are to passers-by, but the public just isn't interested. You recommend the Quatryl looks into setting up somewhere warmer. He dejectedly hands you some leftover supplies as he packs up the cart. — [collectiveResource 2, rockroot]

### SO-28 (summer-outpost)

You're gathered in Mayor Satha's cabin to discuss a snow patch on the mountains near Frosthaven that has weakened in the summer sun. With a bit more time it's likely to tumble off the mountain and start an avalanche toward the city below.

"The thaw has been odd this year. Not coming at all when I'd expect." Captain Olmstead, head of the town guard, paces the small room. "We need to get up there, reinforce it. It'll take some effort, but I think we all understand the looming catastrophe if we don't."

**A.** Commit some resources to reinforcing the snowpack.
- si loseCollectiveResource 3, lumber : You spend the day digging trenches where Captain Olmstead dictates, bracing the ice against the warm summer air. By the time night hits, everyone agrees it should hold until winter. — [noEffect]
- si otherwise : [outcome B]

**B.** Winter isn't far off, it'll freeze back over.
- si seasonLT winter, 3 : Sure enough, the warm weather turns to chillier days, and the snowpack seems to solidify more with each passing hour. Nothing to worry about. — [noEffect]
- si otherwise : The ice continues to melt in the summer sun, eventually cracking under the strain. It tumbles towards the city, gathering momentum until it finally blows straight through the wall. This'll take significant repair. — [Wreck any two buildings adjacent to the outside wall.]

### SO-29 (summer-outpost)

The smell of smoke washes over the town, disturbing an otherwise pleasant afternoon. Right when the populace are turning to each other for answers the alarm rings out, removing all doubt.

Fire.

**A.** Rush to help stop the blaze.
- You find Frosthaven's main gate plumed with smoke. A pair of teenagers nearby look guilty beyond belief and their mother is actively scolding them. You join the line dumping water on the blaze. — [outpostAttack -5]

**B.** Preemptively protect the important buildings.
- Thinking ahead, you avoid the source of the fire and rush to protect the most vital places in town. You soak the walls and remove any brush that could catch. — [Select two buildings that cannot be targeted.]

**Résolution.**

### SO-30 (summer-outpost)

A commotion draws you to the gates. People are laughing, cheering, and hugging a group of travelers as they load supplies onto wagons. A Quatryl cinches a bag of parcels to the back and does final checks on the condition of the horses. It's a summer caravan preparing to leave for White Oak, the capital. These convoys are the only reliable way to get word to, or from, the world south of the mountains.

In addition to news, status reports, and requests for resources, the caravan also carries personal letters. Many of the folk living in Frosthaven have friends and family living elsewhere, and even a single piece of correspondence a year from an old friend can be enough to lift your spirits all winter.

This would be a good time to write a letter, but you'll need to be quick. The wagons are almost loaded.

**A.** Write a letter to a famous mercenary. They'd enjoy a few stories of your exploits up here.
- You pen a letter to a famous mercenary you've heard tales of. You fill the page with tales of epic battles won against impossible odds, glorious defensive maneuvers that saved the town time and time again, and many references to the heaps of marvelous treasure you've discovered.

If Mayor Satha saw your representation of recent events, she'd laugh you out of town... but no harm in embellishing a bit, right? You manage to get the letter onto the caravan just as it departs. — [sectionWeeks 183.4, 6]

**B.** Write a letter to a well respected equipment designer you've heard of. They'd get a kick out of hearing about the crude tools you're working with up here.
- You pen a letter to a famous equipment designer. You look down at your gear and have no shortage of topics to write about. You've heard they have ten assistants who search twenty different markets just to buy whatever pieces they need to complete their work. You describe in great detail what you had to go through to harvest the materials for your current gear. You can just picture their curiosity (or perhaps, disgust). The letter goes out with the caravan, just in time. — [sectionWeeks 171.4, 6]

### SO-31 (summer-outpost)

It's a peaceful summer day in Frosthaven. The sun is shining, it's warm enough to leave the fur coats inside, and the scouts report no enemy activity anywhere in the region. You and your fellow guards are alert, but relaxed. There's absolutely no indication today isn't going to end with a few drinks at The Crater and a peaceful night's sleep.

Until the screaming starts. You spin around as a giant hole in the ground opens up in middle of town, swallowing up a young couple having a picnic. Running toward the chaos, you hear a swirl of whirring, buzzing, and clanking coming from underground.

As you reach the edge and peer over, you realize this isn't a hole... it's a tunnel. You see a horde of automatons swarming and crawling on top of each other, climbing up toward the surface, about to spill out into the town.

**A.** Attack the machines as they climb out of the tunnel.
- You call to the guards to form a circle around the edge of the hole. With the high ground, the attackers struggle to gain a foothold. Each one that crawls out gets a sword, boot, or arrow to whatever it has that passes for a face, knocking it back into the hole. — [outpostAttack -5]

**B.** Leap into the tunnel and fight them underground.
- If they breach the perimeter around the hole, there's no telling how much damage they'll do. You signal to your ragtag group of mercenaries, and on "Three!" you leap down into the hole, ready to bring the fight to them. — [No buildings are damaged during this attack. Choose one character now. That character starts the next scenario with damage X, where X is twice the number of targets that were not successfully defended.]

**Résolution.**

### SO-32 (summer-outpost)

Balancing on a single wheel, a small metal box with a wobbly head rolls up to the main gate. The guards are hesitant to ring the alarm bell over a lone robot, but the debate is cut short as it announces itself with a full-throated metallic voice:

"PROVIDE US SUFFICIENT METAL OR FACE OUR BEAM OF DEATH." With that, a device on the mountainside gives off a flickering light, projecting a blue dot on the side of a building in town. The edges of the light singe the wall, and the intensity seems to be growing.

"SNICKLES AND STUMP ARE IMPATIENT BY DESIGN. YOU HAVE ONE MINUTE TO COMPLY."

**A.** Toss some metal down to the small robotic box (requires 3 metal).
- You throw the metal off the battlements and the small box uses a fold-out arm to gather the resources.

"OUR BUSINESS CONCLUDES. GOOD DAY." It wheels back to wherever it came from, wobbly head bobbing. The blue light coming from the mountainside deactivates. — [loseCollectiveResource 3, metal; skipThreat]

**B.** We're not taking orders from a wheeled box.
- The wheeled box waits precisely one minute from its pronouncement, then signals its companion on the mountainside.

"YOU HAVE MADE AN ERROR. WE ARE NOT THINGS WITH WHICH TO BE TRIFLED." The blue flame flickers, then becomes a column of undulating light burning into the side of the building.

**Résolution.**

### SO-33 (summer-outpost)

"Don't you have work to be doing?" guard patrolling the harbor gate growls.

"Not my fault Lurkers took over!" the longshoreman snarls. "Why don't you take that spear and chase them off yourself?"

Exchanges like this have become commonplace since a swarm of Lurker brigands settled on the docks. It's been nearly a week, and tensions have escalated with each failed attempt to chase the swarm away.

You look out to the three ships anchored just outside the harbor. The trip to Frosthaven is long and dangerous, and to be trapped with supplies dwindling so close to their destination must be agonizing.

As if in response to your thoughts, a scarlet flag climbs one of the masts-a distress signal. The ships' food stores must finally be running out; if you don't act soon, the crews will starve. You could try to run supplies out with a smaller boat, but that could anger the Lurkers. The only other option is to clear the docks and get the hungry sailors to land.

**A.** Load up your fastest rowing vessel with supplies and run the blockade.
- You lead a train of guards sneaking supplies to a longboat beached far from the Lurkers. The crew quietly slides the vessel into the water, but a guard loses her footing and falls into the water with a loud splash. The lurkers stir.

"ROW!" the captain cries as you haul the sputtering guard aboard and take up oars. The Lurker blockade is in a sudden frenzy. Many rush into the water to pursue your ship with unnatural speed, but others turn toward the town walls. You finish unloading the supplies and board the larger ship just as the Lurkers scuttle your longboat, leaving you to watch as Frosthaven defends itself. — [loseResource 2, lumber; Gain disadvantage on all targets.]

**B.** Mount an all-out attack to dislodge the Lurker brigands once and for all.
- You gather a group of guards and gear up for a tough fight. You make a dent in their numbers, but the Lurkers counterattack with vicious force and you're pushed back through the gate. At least they're off the docks now. — [outpostAttack -5]

**Résolution.**

### SO-34 (summer-outpost)

It's one of those rare warm summer days where the citizens of Frosthaven cast off their piled furs and dress almost like members of a real, respectable town. You convinced some fisherfolk to allow you to join in today's excursion as an opportunity to breathe in some of that ocean air. You're stretched out on the bench to collect some sunlight when suddenly the boat rocks.

"Got a big one!" an Inox crewmember shouts as they start hauling in the line. As the fish comes to the surface you notice it's thrashing quite a bit. "Live one!" the Inox cries, but as he pulls it in closer, it's clear the foaming water around the fish isn't due to its movement, but the movement of dozens of smaller animals latched onto it-Piranha Pigs are tearing the catch apart.

"Oinkers!" the Inox shouts in a sudden panic. He throws the line overboard and grabs an oar, and the rest of the crew follows suit. The roiling waters intensify as more predators join the swarm-they're following your ship as you row for your life.

**A.** Row across the bay to Frosthaven.
- You'd better put a wall between those piranha pigs and your softer bits. You row straight for the docks with the swarm gaining quickly. By the time your feet hit solid ground, the pigs are already leaping into the boat. They continue their pursuit of the fleeing crew through the harbor gate. — [outpostAttack 10]

**B.** Turn and row for the nearest shore.
- No time to get across the harbor; better to beach and make a break for it. You row hard, driving the longboat up onto the rocky shore. The crew, pursued by the amphibious predators, leaps off and heads toward a nearby copse of evergreen trees. There are a few minor injuries but everyone makes it up to the branches. The frenzied animals, denied their meal, cut a swath around the shore toward the next-most-convenient food supply: Frosthaven. — [Gain disadvantage on all targets.]

**Résolution.**

### SO-35 (summer-outpost)

As you enter the barracks, you find Captain Olmstead staring down Eros, the local Savvas playwright. Eros taunts the Captain with a smirk, gathering the pot into a pocket in its scarf after a game of cards.

"Don't worry, Captain. This money will be put towards building Unfettered costumes for my latest work: 'The Fettered Life: A Musical.' I'll be sure to list these barracks and especially you as a sponsor." Eros scoops up the last of the winnings and makes an exit.

Captain Olmstead looks to be on the verge of steam pouring out of his ears. He grabs a chair, snapping it in half with his bare hands. "That was supposed to be for upgrading the barracks! ARRgh!" He picks up the table, struggling to tear it apart.

**A.** Offer to pay to upgrade the barracks; it's worth it for town defense.
- si loseCollectiveGold 10 : Captain Olmstead looks relieved, calming his breathing. "It's not that I don't like art. I like art. I love music. I even love musicals. I just hate that Savvas." He centers himself. "In any case, thank you." — [upgradeBuilding barracks, 4, 2]
- si otherwise : [outcome B]

**B.** This seems like the perfect time to be somewhere else.
- You make a hasty exit-no need to disturb the Captain when it's clear he needs some alone time. There will be other opportunities. — [noEffect]

### SO-36 (summer-outpost)

It is a warm summer's day, and the town is alive with energy. People shuttle decorations, sweet treats, and fireworks toward the gathering. Today is the Harvest Festival, a day to celebrate the success of this stubborn town in the middle of such an inhospitable region.

Satha steps up to address the crowd and discusses the successes of the past difficult year. She calls for a moment of silence for those lost to attacks and the elements. Finally, she gives the words everyone's been waiting for: "Let's eat!"

Honey-cakes, flamefruit tarts, meat pies, and cheese rolls tempt the festival-goers, and several have started on the icewine a bit early. The event moves from speeches to singing, then from laughter to dancing as the sun sets. The revelry continues deep into the night, and the citizenry make it their duty to keep the party going until the last person stumbles home, a smile still glued to their faces.

It is a collective sigh of relief from the town of Frosthaven. It may not be hospitable, but it is home.

**A.** Partake in the dancing, the singing, and the general merriment.
- The warm air washes over you, and the town pulses to the beat of the drums. A lute player calls dance steps and you lose yourself to the music, thriving in a place that does its best to drive you away. This carved-out, tamed space feels good and pure. Perhaps this wouldn't be a bad place to retire... — [morale 2; Place "Harvest Festival" campaign sticker on this week's column of the calendar. Transfer over any sections in the covered weeks and add section 57.3 to the week in each subsequent year.]

**B.** Take the time to sample the food, drink, and company.
- You cajole the server as he comes by, dropping off another round of drinks to your party. That word usually refers only to the people you adventure with, but tonight, your honorary "party" is most of the town. You eat to excess, you drink to excess, you stuff your pockets with delicious food, and the feeling of camaraderie is burned into your mind-when the dark hours return, this memory is where you'll find solace. For this moment, things are right in the world. — [morale 1; collectiveResourceType 2, herb-resource; Place "Harvest Festival" campaign sticker on this week's column of the calendar. Transfer over any sections in the covered weeks and add section 57.3 to the week in each subsequent year.]

### SO-37 (summer-outpost)

Malnourished and near shock, a young Orchid stumbles through the town gates. A bow with a frayed string is slung across his back, and he recoils from the sound of the people who rush up to tend to him. You move in for a closer look and recognize the face despite the wear: it's one of the young mercenaries you helped fund some time ago.

"They're dead. All of them. It was there, right where we thought... but-they're all dead!" He unleashes the cry of one who's seen horrors not meant to be stomached. He refuses to elaborate, and you know better than to press for details.

He throws down his pack, tears streaming down his face, and runs back out the gate. Several concerned townspeople catch up and assist him to the infirmary.

**A.** Vow to avenge his fallen party.
- You catch up with the Orchid in the infirmary after he's had some fluids and some rest.

"We didn't stand a chance." He grows quiet again, but calmer this time. Before his mind drifts back to reliving the experience, you interject, letting him know you'll avenge his friends.

"Th-thank you." Over the next few hours he explains the experience and then hands over the object that inspired the adventure in the first place. — [randomScenario; removeEvent summer-outpost, SO-38]

**B.** Try to recover whatever you can from the pack he dropped. Seems like he won't be needing it for some time, if ever again.
- You poke through the contents of the pack he discarded. The provisions are low, but there are some pelts that you could put to better use. You also find the object that likely inspired the adventure in the first place. — [randomScenario; collectiveResource 2, hide; removeEvent summer-outpost, SO-38]

### SO-38 (summer-outpost)

The sound of a joyous lute resonates off the mountain walls for several minutes before they make their appearance. A donkey pulling a wagon piled high with riches, resources, and laughing mercenaries rounds the bend and triumphantly enters through the main gate.

The Valrath mercenary in her gleaming armor hops off the donkey and smiles at curious children. The Orchid with a longbow looks wiser than when you last saw him, and the Quatryl soaks up the attention, strumming a lute and belting a ballad of their incredible adventure and victory despite harrowing odds.

You can't help but feel a bit of pride at these mercenaries making a name for themselves. Reminds you of you, really. The Orchid steps up to give you your cut for funding the operation.

**A.** Encourage them to go out again.
- The Orchid happily hands you your earnings, but you push part of it back into his hands. "Actually, we do have another site rumored to have even better treasure. We'll put this towards supplies and bring you a cut when we return. Thank you!" — [collectiveGold 20]

**B.** Ask them if they have any good leads on other treasure-filled opportunities.
- The Orchid happily hands you your earnings, and you ask if he has any leads on other potential adventures.

"Actually, we did find something curious on our last outing. It may lead somewhere interesting, but I think the party is ready to spend some of what we've earned for a time-maybe join up with the town guard. No harm in sharing with the mercenaries who funded us in the first place!" — [randomScenario; collectiveGold 20; collectiveResource 2, lumber; collectiveResource 2, metal; collectiveResource 2, hide; soldier 1; removeEvent summer-outpost, SO-37]

### SO-39 (summer-outpost)

You come across Violet, a Valrath researcher who specializes in studying Lurkers, sitting on the docks, dangling her bare feet in the water. The trail of her purple dress is caught in the tide as the waves lap at her toes, and her flowing hair is unkempt around her face. She looks lost in thought, and dockworkers seem to be avoiding her.

"I hear you there," she says, without turning to look. "I'd imagine you think they're monsters, too. The Lurkers." There's a hint of sadness in her voice.

"I've been studying them for some time. There are ruins under the sea," she points out to the ocean in front of you. "They were a great civilization, once. Something changed." She fiddles with an unusual wooden instrument, turning it over in her hands. "I found this down there. It's music… their music. Would something so barbaric make music?"
She turns to look at you.

**A.** Ask her to show you their music.
- The instrument is a mixture of percussion and rainstick-in her capable hands it makes a soothing, nearly hypnotic melody. She plays it expertly, moving in time to the sound in a simple dance that captivates your attention. When the performance concludes she smiles.

"Here, you take it. Use it in good fortune." — [item 210]

**B.** Explain the harm they've caused.
- You describe the attacks you've witnessed, the raw strength of their claws and their penchant for using them. You describe the battlefield after a fight, and how you've watched the color drain from companions and onto the ground. You try to convey that they are built for war, and that even if they have beauty, there is a darkness she should beware.

She nods, understanding. She doesn't speak for some time, a few tears dripping down her chin, and eventually you take it as your cue to leave. — [noEffect]

### SO-40 (summer-outpost)

A pair of familiar Aesthers in drab yellow clothes approach you in the street.

"Hello mercenaries. We need your services-"
"-to receive a package. We will pay 10 gold."

These guys again? You ask what sort of package is so important. One of them looks confused at your question, then produces a lumpy package wrapped in cord.

"This is the package today. We will receive-"
"-it yesterday. Do you accept?"

While Aesthers in general have an air of mystery, these two in particular make no sense.

**A.** Accept the job.
- You agree to the Aesthers' terms, and they flag down a passing mail carrier. They hand over the lumpy package.

"No name, but an address-"
"-it's theirs now."

The Quatryl mail carrier looks at them like they're the oddest individuals in Frosthaven. She's probably not wrong. "Sure guys. I'll get it there. Just gonna stop off for a drink first." The mail carrier rolls her eyes and heads off. — [eventReturn summer-outpost, SO-01]

**B.** Demand double the payment.
- The Aesthers look surprised.

"That is not according to plan. Perhaps-"
"-we could pay half now, half on delivery."

They shrug, then hand over a sack of gold and flag down a mail carrier. She takes the lumpy package from them.

She looks at the package, wrapped in cord. "There's no name?"

"No name, but an address-"
"-it's theirs now." — [collectiveGold 10; eventReturn summer-outpost, SO-01]

### SO-41 (summer-outpost)

You're heading home for the evening when a voice calls out, reverberating with an unsettling echo. "Ahh... there you are." From an alley walks a Valrath man in an ashen cloak with delicate red piping along the edges. "I heard you burned my ship."

You admit that you did burn an abandoned ship that had drifted into harbor at the insistence of some scared dockworkers, but you certainly didn't know who it belonged to.

The Valrath is wearing a single bronze gauntlet with sharpened fingertips. He draws it over his chin in thought as he speaks. "I should be upset, of course. But I have to commend you on your willingness to follow directions."

"I have another ship coming to make up for the cargo I lost. You'll help me unload it."

**A.** Ask what you're unloading that caused so much trouble.
- "It's a few crates, nothing more." You look unconvinced. "Volatile cargo. Not all crews can handle simple instructions: don't open the boxes. Bad news for them, a wasted shipment for me." He flips the hood of his cloak up and turns to go with a wave of his gauntlet.

"Remember: curiosity kills the crew. Stack the crates near the dock, I'll send someone from Heritage to collect them thereafter. Payment now, as we may not meet again." — [collectiveGold 15; sectionWeeks 178.1, 3]

**B.** Keep your mouth shut.
- You don't know what happened to the crew of the ship you burned, but you know that it couldn't have been good. Unloading the cargo seems like less of a risk than crossing whoever was supposed to receive it, though.

"I appreciate a mercenary that cares more about coin than sticking their nose in things. It's a good feature to have. Stack the crates beside the dock. I'll collect them thereafter." He flips up the hood of his cloak.

"Payment now, as we may not meet again." — [collectiveGold 30; sectionWeeks 178.1, 3]

### SO-42 (summer-outpost)

A stern knock at the door reveals the Quatryl mail carrier.

"Got this 'ere for you lot. From the capital. Fancy mail." You rip open the package to find a tightly-wound scroll that unfurls for a beautiful colored map of the region. The detail is incredible and surpasses anything you've seen of the historically unmapped Northern Coast. There is a note enclosed:

"Thank you for your assistance in this map's completion. It is the least I can do to provide a copy for you to include in Frosthaven's Map Room. From your friend, Edwin Merlsagte, Cartographer."

Frosthaven's "Map Room"... right.

**A.** Donate the map to Frosthaven to assist in planning the defense of the town.
- You hand the map over to Captain Olmstead for use in developing better defenses.

"Wait, that can't be right... this mountain goes much further to the..." Olmstead uses a spyglass to confirm. "Huh, well I'll be."

Seems like it'll be put to good use. — [morale 3]

**B.** Keep the map for yourselves to assist in planning your excursions.
- You know the map will be more useful for a group like yourselves who actually head beyond the walls of Frosthaven. With a map like this it'll be easier to avoid the problems on the road that plague most of your excursions. — [item 229]

### SO-43 (summer-outpost)

You're called to the docks to find a departing ship and a familiar-looking Harrower about to embark as a passenger. It's the Harrower you assisted in pulling back together.

"Tttthank you, friendsss." You recognize the shiny mandibles of the beetle that you carried in a jar for so long. It's dressed in an ornate cloak and looks significantly more regal than riding around in your satchel.

"I am a merccchant by trade. I offffer a gifffft of your choicceee, ffor your assisssstanncceee." It bows deeply, a sign of respect not common among its people.

**A.** Accept a crate full of resources.
- Harrowers aren't particularly sentimental, but they will readily honor the concept of a debt-a fact that has made their business acumen renowned across the region. The Harrower orders its steward to unload a crate from the ship, gives a nod of acknowledgement, then disappears below decks. — [prosperity 1; collectiveResource 3, lumber; collectiveResource 3, metal; collectiveResource 3, hide]

**B.** Accept a crate with an exotic item.
- Harrowers aren't particularly sentimental, but they will readily honor the concept of a debt-a fact that has made their business acumen renowned across the region. The Harrower orders its steward to unload a crate from the ship, gives a nod of acknowledgement, then disappears below decks. — [prosperity 1; randomItem]

### SO-44 (summer-outpost)

You've just finished some business in Frosthaven when you see it: the massive swarm of bugs you directed to Frosthaven is looming like a terrifying cyclone over the mayor, Satha. She's screaming something into the spiral of insects as you rush up.

"I don't have your payment! I don't owe you anything!" The wind spiraling off the swarm's thousands of tiny wings whips against her face as she tries to retain her resolve.

"Youuu haaaavee stolleeeen fromm the Harrowwwerssss! We had a deeeaaaaaaallll!" The Harrower intonates with the force of an angry beehive, words doubled and tripled a hundred times over.

Satha stands firm. "No! Your people agreed to deliver three wagons of axenuts. You delivered nothing! We owe you nothing!"

"Theeey were sssseeeet. You willll paaaaayyy!" The Harrower rears up in anger.

**A.** Intercede and offer to pay for the axenuts.
- You step between the monstrous Harrower and your mayor, staring down the horde. You offer to pay in an attempt to defuse the situation.

The Harrower dissolves and reforms into an outstretched giant hand awaiting payment. Satha speaks up: "It's 10 gold." — [loseCollectiveGold 10; If you have insufficient funds to lose 10 gold, lose as much as possible, then all characters start the next scenario with wound and poison and discard one card.]

**B.** Help get to the bottom of the missing shipment.
- You head outside the town walls and into the woods to track down the shipment. After hours of work you find an overturned cart and horse with crude spearmarks: it looks to be the work of northern Vermling raiders. You return with the news and a few handfuls of nuts as evidence.

To the extent the Harrower can look apologetic it does so. "Weeee willl reee-seeenddd the nutsssss." The matter settled, it surges out the town gates as a sea of black chitin. — [collectiveResource 3, axenut]

### SO-45 (summer-outpost)

You've just returned to town when you're approached by an elegant-looking Savvas. You almost didn't recognize it, considering last time you met it was a pile of inanimate rocks in a dusty crate about to be kicked into a hole.

"Heroes, thank you for your prior service." The Savvas is wearing ornate clothing and has the swirling colors of ice and sun adorning its chest cavity. "I had an unfortunate relationship with some of the crew on my ship, and they got the better of me. No matter, it's been dealt with." It doesn't elaborate.

"As promised, I have a reward for your-" it clears its throat, "your help." The way it says "help" makes it sound like it really means "discretion."

**A.** Graciously accept the reward, and assure it of your discretion.
- The Savvas seems relieved to hear you won't spread the story of its untimely demise.

"I'll be departing tomorrow back to the Coppernecks. Whatever you did makes me feel youthful again. It's incredible, really. I was nearing the end of my life, but I now feel like I could thrive for another 150 years." — [collectiveGold 40]

**B.** It's all in a day's work for heroes like you. The real reward is the ballads people sing, and letting the story of heroism be heard.
- The Savvas rolls its eyes. "Fine, I understand. I'm sure we can come to an arrangement that lets your next ballad be all the more... well funded."

It turns over a dense sack of gold. "By the way, whatever you did to me has put an unbelievable spring in my step. I might be the first Savvas to live past 170!" — [collectiveGold 30; inspiration 1]

### SO-46 (summer-outpost)

You answer a knock at your door to find the Quatryl mail carrier far more dour than usual. Behind her is a massive cart piled high with wood and other building materials. She hands you a letter addressed to "Any Local Mercenaries of Some Renown."

Inside it reads: "FROM THE DESK OF DOMINIC SCRIM, AUTHOR OF THE HISTORY OF GLOOMHAVEN.

"Greetings! It has recently come to my attention that you are doing some research up there in the north, and I find that VERY EXCITING! I've heard there's a dead Quatryl language and everything. It's all just... WOW!

"You may be familiar with my own work, The History of Gloomhaven (by me, Dominic Scrim). I've taken a fondness to the mercenaries in my region and wanted to aid you in your endeavors in any way I could. Do you have a library? You should build one! They're a magnificent way to organize and protect all of the wonderful books and documents you are bound to uncover. I've arranged to send you all the materials you need to build a nice library. With my compliments. -Dominic Scrim"

**A.** Use the materials to build a library.
- You cart the materials to an empty plot of land and start construction immediately. The builders and townsfolk passing by are somewhat confused.

"Eh? A house for... books? The Algox destroyed MY house in the last raid, and you're making a house for BOOKS?"

You try to explain how some scholar from Gloomhaven is really excited about the potential of libraries, but Dominic's enthusiasm can only get you so far. — [loseMorale 1; unlockEnvelope 83; During this week's Construction step, you may build or upgrade the Library for no gold or resource cost.]

**B.** A library? Frosthaven could use these resources on something far more important than a house for books.
- You take the resources, determined to use them in the way that will benefit Frosthaven the most. Perhaps a library would be useful, but you can think of other ways these resources could be much more useful. — [morale 1; collectiveResource 2, lumber; collectiveResource 2, metal]

### SO-47 (summer-outpost)

You're walking through town when the accumulated snow on every rooftop in Frosthaven drops in a single, collective thump. The ground undulates beneath your feet, and a second later your legs are knocked out from under you.

Unlike the rumblings that've shaken the outpost in the past, this one keeps building in intensity. You can hear Frosthaven's citizenry start to scream in panic. The uneasy dizziness as you try to stand builds to a rolling thunder-this is the big one.

**Résolution.** There is no time to make decisions in the chaos. You'll need to rely on your natural traits. Read the back of this card.
- [Apply each of the following effects if at least one character has the corresponding trait:]
- si traits arcane : Planting your feet on the ground, you channel your powers to calm the earth. — [outpostAttackTarget -10, all]
- si traits armored : You drag a young man out from a building as it collapses. — [experience 5]
- si traits intimidating : A group is trying to gather their things before evacuating. You get them moving. — [Reduce the cost of repairing any one building this week by 2 resources.]
- si traits nimble : You tackle a family to the ground as a chimney collapses where they stood. — [morale 1]
- si traits resourceful : You prop a fallen beam against a nearby building as the facade shakes. — [outpostAttackTarget -20, one]
- si traits strong : You rush to brace a falling exterior wall of a building. — [Gain advantage on any one target.]

**Résolution.**

### SO-48 (summer-outpost)

Ever since the crown was restored the populace has been working towards integration with the Lurkers-it was one thing to have a Lurker hanging around with your party, but it's quite another when there are dozens roaming the streets. The relationship has certainly had its benefits: distant reaches of the sea are now within grasp, and the meshing of cultures promises a bright future.

Not everyone has taken to the changes, though. A group of youthful Lurkers are hanging out down by the docks, watching the fishermen bring in the day's catch. As an intimidating-looking fisherman turns to load the next basket you watch the Lurkers slip into the water, snatch a basket full of fish, then split it between themselves under cover of the docks. It takes just a split second, and the fisherman is none the wiser. You can feel the self-congratulatory energy they emanate right below where the fishman stands.

**A.** Rat out the Lurkers-that's theft!
- You catch the attention of the fisherman, who immediately starts shouting. "Pay up, you crab-brained freaks! You think you can grift me?"

The young Lurkers look downright scared in the face of the angry fisherman. They cough up a few gold pieces and head on their way.

He laughs as though it was all a good joke. "I just kept thinking about frying up crab cakes. Y'know, just in case they were poking around in my thoughts." He taps the side of his skull. "Here, lemme pass off something-turns out I'm scary enough without the jewelry." — [item 51]

**B.** Admonish the Lurkers, but don't turn them in.
- You walk to the edge of the dock and give the Lurkers an earful, making sure they understand that society here in Frosthaven has expectations of them, and that if there's to be any hope of a future between your peoples, they'll need to make an effort to abide by your rules. The lecture is cut abruptly short when one kicks the edge of the dock, shaking loose the post and sending you headlong into the water. The other Lurkers snicker at the good joke. — [loseMorale 1]

### SO-49 (summer-outpost)

"We are pleased to announce our partnership with Loggo, who has offered to help harvest the bountiful forests around Frosthaven." The crowd erupts into cheers, although several of the workers at the logging camp look at each other with concern.

"It can harvest ten times as much wood as an Inox could, and has no issue working a full 24-hour shift at maximum output." The excited foreman invites Loggo, a robot standing fifteen feet tall, to address the crowd. Each of Loggo's six mechanical saw arms rev loudly, silencing the crowd.

"LOGGO IS PLEASED WITH OUR TRANSACTIONAL RELATIONSHIP, AND LOOKS FORWARD TO EXCHANGING PAID LABOR FOR YELLOW METALS. LOGGO IS ALSO ACCEPTING PRIVATE ENGAGEMENTS."

The foreman looks a bit uneasy about that last part.

**A.** Hire Loggo for a private harvest.
- si loseCollectiveGold 10 : You insert ten gold coins into a slot on Loggo, and it trudges out Frosthaven's gate to the wilderness. It doesn't return until a full day later, carrying perfectly cut, full-sized logs of precise, uniform dimensions.

"TRANSACTION COMPLETE." — [collectiveResource 5, lumber; event summer-outpost, SO-50]
- si otherwise : "LOGGO IS UNFETTERED. LOGGO REQUIRES PAYMENT. LOGGO DOES NOT WORK FOR EXPOSURE." — [noEffect]

**B.** Convince the loggers to band together against automation taking their jobs.
- si traits unfettered : The loggers don't like Loggo, but they don't trust a group that fights alongside one of these machines. They refuse to engage with you. — [loseMorale 1]
- si otherwise : It takes some doing, but you convince the loggers to unionize against Loggo and other Unfettered taking their livelihoods. — [event summer-outpost, SO-50]

### SO-50 (summer-outpost)

Satha's cabin is cramped under good conditions, but today, the entire logging camp is packed inside. Loggo, an automated logging robot, peers in from the window.

A logger with slicked-back hair steps forward. "Ma'am Mayor, we haven't been able to make an honest wage in weeks. That-that robot out there, it's been eating into our livelihood. We're here to tell you we're on strike."

"LOGGO CAN COVER THEIR SHIFTS." Satha shoots Loggo a look out the window.

"See Ma'am, that's the problem. We can't keep up. We were born to chop, what're we supposed to do?"

"Adapt. I'd imagine Loggo feels he's born for this too. It seems that you're unwilling to work together, so demonstrate you can do it better or find something else to do."

"I'll take that challenge!" says a shirtless logger from the back of the room. He steps forward, sweat already dripping down his brow in anticipation. Loggo revs his automated saws in response.

It seems a competition is in order!

**A.** Sabotage the robot.
- It takes some behind-the-scenes strong-arming, but you convince the judges to hold the competition knee-deep in mud "to simulate real-world conditions." The mud does little more than give the shirtless human logger a glistening sheen, but it grinds into Loggo's joints and slows him to a crawl before the day is through. The muddy paragon of human logging finishes his work dripping sweat but triumphant. Loggo is relegated to swing shifts and Frosthaven returns to a shaky logging equilibrium. — [morale 2; collectiveResource 3, lumber]

**B.** Cheer for your kind.
- si traits unfettered : You watch your mechanical sibling in joy at the log-chopping event. It trounces the competition, and the inferior organic loggers are forced to concede. There's a new logger in town, and its name is Loggo. — [loseMorale 1; collectiveResource 3, lumber]
- si otherwise : The shirtless human lumberjack works without a break from the first sound of the whistle. He trades out his axe seven times through the course of the day, dulling each blade with his rhythmic thumps. By the time the sun sets the stacks of wood are near evenly matched. When the judges call time the shirtless logger has beaten Loggo by just a single cord of wood. He smiles in his triumph, then collapses stone-dead on the ground from exhaustion. The town mourns the glistening logger, but with Loggo's ego in check, it's more willing to work with the other lumberjacks in an uneasy truce. — [morale 1; collectiveResource 3, lumber]

### SO-51 (summer-outpost)

An Inox lumberjack crashes to the floor, her Algox attacker bearing down behind. At the last second the lumberjack rolls away and thrusts her arm around the falling Algox's neck, squeezing hard. The two combatants struggle on the floor for a few more moments. Then, finally, the gasping Algox taps his hand twice against the hide mat.

The gathered crowd erupts in cheers as toasts are made and money changes hands. The Crater has been an even rowdier place than usual since Frosthaven opened its gates to its new Snowspeaker allies, as the weekly "Three-Horn Fights" in the makeshift brawling ring have helped ease the tension between the outposters and their former enemies.

The Inox helps her opponent off the mat as two fresh combatants enter the ring.

"Bets! place your bets!" an Orchid jingles a pouch of coins as he takes money from the crowd.

**A.** Bet on the fight.
- Excellent choice! Best of luck!
- si traits algox, inox : You volunteer for the next fight yourself. — [Select one Inox or Algox character and use that character's attack modifier deck for that side of the below fight instead. If that character wins the fight, they gain 10 gold in addition the rewards below.]
- then : [Lose 15 collective gold. Select one contestant to bet on: Inox or Algox. Then, for each combatant, draw three attack modifier cards from the monster attack modifier deck. Whichever set has the higher total value is the winner. In the event of a tie, continue drawing and adding a card to each side, one pair at a time, until a winner is declared.]
- [If your contestant won, gain 2 morale and 30 collective gold.]

**B.** These mock fights are boring. Start an actual brawl.
- What's a night of drinking without a little chaos? You make a crude remark about a nearby Inox's horns and the resulting fight turns into a true bar brawl. Eventually you're tossed out as troublemakers... but it was still a good night. — [morale 1; scenarioDamage 2]
- si traits chaotic : You fight like it's your last day alive. It's truly a brawl to remember. — [additionally experience 10]

### SO-52 (summer-outpost)

You rush to the docks in response to the alarm bells and find a massive shell washed up on the icy shore. Slowly... slowly, a head wider than the guard tower emerges. It is a giant sea turtle, beached on the land. It opens its mouth and addresses Frosthaven with a slow drawl:

"Hello, City. I apologize for intruding, when I last came through here it looked very different. I knew you when you were just Ice. Or perhaps time has not been kind on my eyes." The turtle's eyes are nearly glazed over in a white film. It looks blind, or close to it.

Children playing on the docks laugh at the silliness of the creature. A young girl shouts, "Did you get stuck, Mr. Turtle?"

"Oh, how youthful you sound, City! You must be quite new to this world. I do appear stuck. Any chance for a push?"

**A.** Rally the guard and give a push.
- The town guard puts their backs into it and heaves the massive turtle back into the water.

"Oh my, thank you, City! Such a polite young city. I will be sure to tell my friends." — [morale 2]

**B.** This creature is on its last legs. It could be put to better use supplying the town with meat and armor.
- You pull the children back from the creature-Frosthaven has enough horrors without needing to see the circle of life so clearly.

The guards finish their dark task and you thank the turtle for helping this town survive. — [collectiveResource 5, hide; soldiers 3]

### SO-53 (summer-outpost)

Mayor Satha offered a few coins for clearing the burned-out husk of a cabin behind the Hunting Lodge. There's a good chance today will involve excavating some bodies. It's a task not worth the money, but you're getting used to corpses and it saves someone else the trauma.

The building itself is on the verge of collapse, which makes for slow progress, but your search for remains is interrupted when a portal opens up in the side wall. Out steps the thunderous footsteps of a full-sized winged demon, complete with four hooves and a terrifying trident. You draw your weapons for the fight.

"You eager rabbits, I'm not here for you." The demon doesn't bother looking at you, instead surveying the room. "I'm a demon prince, and I'm here to kill the leader of this..." He trails off, looking out the window with disdain. "Is this even a city?"

**Résolution.** Flip over this card.
- You look at the demon, dumbfounded. He sees he's not getting through and continues.

"You see, someone in this hovel killed my new friend Tarro, but I don't get his soul until he finishes his mortal business. So I need to kill someone responsible for his death, then I'll be on my way. Normally I simply kill off the leadership-that counts nicely. In any case, let's get on with it: bring me your king or governor or chieftain... if you have a council go ahead and bring me all of them to be sure. I just need the people in charge, really, and you can go back to whatever bipeds do for fun." He pokes at a bit of charred metal that used to be a dresser. "Judging by the room, I'm guessing... mope?"

You finally regain your wits and try to explain that he can't just kill the mayor to get revenge. You ask for a bit of time to get to the bottom of the accusation.

"Oh, interesting. You want to make a deal with a demon?" His eyes flash with interest. "Here's the terms: I'll give you until sundown. Find me the killer, or I'll kill everyone in this sad little town for the delay, you included. Deal?"

It's late afternoon already, so there isn't much room for negotiation. You get to work.

**Résolution.**
- Option A: Investigate the crime scene. — [Read section 187.3 now.]

**Résolution.**
- Option B: Ask Satha about the incident. — [Read section 144.2 now.]

### SO-54 (summer-outpost)

Pinter Droman, Quatryl inventor, patiently oils the neckline of the repaired Unfettered robot you salvaged from a rockslide. Its arms are appropriately sitting on a workbench nearby.

"REATTACH MY LIMBS SO I MAY FLAIL YOU!" The Unfettered is in much better shape, but still has the same aggressive resolve. "I WILL SEE YOUR ENTRAILS WRAPPED AROUND MY GEARS-"

The Quatryl doesn't notice your approach, so you tap him on the shoulder.

"Oh, didn't spot you there!" Pinter removes some wadded cotton from each of his ears. "I've had to block this one out... it's a touch on the abusive side."

"YOU HAVE YET TO SEE ABUSE! RETURN MY LIMBS TO ME!"

Pinter shrugs. "Anyway, if you want to talk with it you're welcome to. I don't think you'll have much luck."

**A.** Ask the Unfettered robot to join the town guard.
- si traits persuasive, unfettered : You explain that while it's no prisoner, you repaired it because Frosthaven is in dire need ofits help. You ask that the Unfettered repay the favor by helping protect the town. Its bravado fades and it seems swayed.

"RETURN MY LIMBS AND I WILL DO SO. ALSO I REQUIRE REGULAR OILINGS FROM THIS TINY MAN. HE HAS DELICATE HANDS THAT PLEASE ME." — [townGuardDeckCard fh-tg-add-plus20; soldier 1]
- si otherwise : "AT LEAST THE ROCKS THAT CRUSHED ME HAD THE DECENCY TO ATTACK ME WHEN I HAD ARMS." — [noEffect]

**B.** It's unjust to keep it here against its will. Release it unconditionally.
- It's clear this Unfettered will never assist the citizens of Frosthaven, and it's time to turn him loose. You help Pinter cart it outside, supervise the reattachment of its limbs, and watch it rush to freedom.

"GOODBYE, BRIGANDS. I HAVE SOME REVENGE TO INVOKE ON A PILE OF ROCKS." — [noEffect]

### SO-55 (summer-outpost)

"Roll it over there. No, not that way! Over there, towards the inn!" A stuffy-looking man directs some porters to bring his luggage through town. A bump in the road causes the largest container to teeter before they're able to get control again. "Careful! That harpsichord is older than even the mountains around here!"

He catches your eye, and you try to turn, but it's no use. "You there! I heard there are mercenaries willing to work for coin. I have a fully booked calendar of concerts, but I shattered one of the keys on my harpsichord playing a particularly inspired riff. I'll require an Algox tooth to repair it, and I'm willing to pay accordingly."

**A.** Offer to retrieve an Algox tooth on your next scenario.
- The man nods his thanks. "I look forward to its retrieval-bring it to the Inn when you have it." — [If you kill an Algox during the next scenario, gain 20 collective gold.]

**B.** Inform the man Algox shouldn't be killed for parts.
- si traits algox : You refuse to honor the man's request, and throw in some choice words for his callous indifference to life. — [morale 1]
- si otherwise : You make exceptionally clear your stance on killing for such useless excess. — [noEffect]

**C.** Offer the man one of your own teeth (requires trait algox).
- With very little pomp and circumstance you rip a tooth from your mouth, handing it to him. He accepts it, wholly horrified. — [One trait algox character gains 20 gold and starts the next scenario with wound.]

### SO-56 (summer-outpost)

"The rumor has it there's a rare kind of Algox... the Firegox." The tanner casts a wild eye across your party to confirm you're listening. She continues, "The same soft fur as an Algox, but flame-red. Colors unlike any you've ever seen."

The tanner leans up against a stuffed bear with a taxidermized Vermling riding atop it. "It would be the most perfect addition to my collection of natural oddities." She sighs. "But I'll never find one myself. No one I've spoken with has ever even seen one. I'm losing hope that they're out there!"

**A.** Tell her you've seen them to lift her spirits.
- You tell her about a time you were in the Watcher Mountains, and while you can't be sure, you caught a glimpse of something between the trees that matches the exact description of the mythical Firegox.

You don't have any evidence to offer, but it clear she's delighted just to have the possibility of the legendary creature maintained. With her spirits elevated she's willing to sweeten the usual offer for you. — [During the next Downtime step, gain 2 extra gold for each hide sold to the Hide Depot.]

**B.** With a bit of flamefruit, you could make any of your existing hides the perfect gift...
- Lose 1 hide  and 1 flamefruit  : You spend a few minutes dying a hide of yours in some crushed-up flamefruit. It's splotchy and has an amateurish tie-dyed effect, but it's passably in line with what the tanner described. You let it dry then present it to her.

"A Firegox pelt? You saw one? You killed one?! You must tell me everything." You spend the next hour making up increasingly outlandish tales about the death-defying battle. Eventually, she agrees to buy it off you at a high price. — [collectiveGold 15; morale 2]
- si otherwise : You try to pass off an Algox hide with a bit of blood still staining it as a Firegox. The tanner isn't buying it but laughs at your attempt. — [noEffect]

### SO-57 (summer-outpost)

The gates to Frosthaven open to reveal a lone Vermling traveler. He looks in good spirits as he shuffles through the gate and sets down his pack.

"You there!" he calls out. "I'm new in town, don't suppose you could point me in the direction of a hot meal? Warm, even. It's been a long journey."

You direct him to the best restaurant in town. It also happens to be the worst restaurant in town. It's the only restaurant, really.

"Thank you, such hospitality. Oh-one more thing. I have quite an affection for tea. Don't suppose you have some herbs you'd be willing to part with? Or any interest in buying some of the more exotic specimens I'm carrying myself?"

**A.** Trade the Vermling some herbs from your personal collection.
- You offer the Vermling some plants and his eyes light up. "Oh my, the varietals here are excellent! I'm sure we can work out a deal." — [Select any one type of herb now. For each herb of that type any character trades to the Vermling, they gain one of any other type of herb.]

**B.** Show the Vermling to the town garden.
- You walk the Vermling tea aficionado over to the town garden. He is visibly overwhelmed at the sight.

"It's beautiful! After traveling through so much ice, to see this lush greenery... I could weep!" As if to demonstrate the point, he does. Openly.

Then Listerius, the Savvas gardener, emerges from the greenhouse and the two hit it off incredibly well, discussing herbs and teas until the sun goes down. Eventually, the Vermling turns to you and hands you some withered herbs. "Thank you for showing this to me. I think I am home." — [collectiveResource 1, arrowvine; collectiveResource 1, flamefruit; collectiveResource 1, snowthistle]

### SO-58 (summer-outpost)

The library is quiet. You're finishing up a conversation with Eddica, the Valrath librarian, when the door opens and in walks Violet, the Valrath Lurker researcher. You had not noticed until now, but these two look miraculously-

"Hey, sis. Brought you a sandwich. Barbequed polar bear." Violet hands her twin sister a wrapped package, then opens her own. "Apparently, it's all the rage with Lurkers."

Eddica takes a bite of the sandwich, but spits it back into the paper wrapper. "Blech! Lurkers like this?"

Apparently." Violet repeats, and taking a large bite. "Not bad." She turns to your party. "You working on that silly book project of hers?"

Eddica snaps back, suddenly very grumpy. "They're Tomes of Power, Violet. And I think they'd agree our research into the Tomes has been more fruitful than your weird fascination with idiotic clawed monsters." She turns to you, subconsciously balling her hands into fists. "Right?"

You could really go for an attack on the outpost right now.

**A.** Recognize there isn't a good option here and agree with Eddica that books are great.
- You mumble what you thought was a very diplomatic answer about how great books are that definitely shouldn't upset either Valrath, but the looks on their faces make it clear this was precisely the wrong thing to say. After some back-and-forth sisterly bickering, Violet departs, rolling her eyes as Eddica hollers after her.

Eddica straightens her skirt and turns back to you with a huff. "Well. I do appreciate you siding with me-she always gets her way, so that's a nice change. In any case, I have some information that might help narrow down the location of the next Tome..." — [eventsToTop summer-road, SR-47, SR-48, SR-49]

**B.** Recognize there isn't a good option here and agree with Violet that Lurkers are great.
- You mumble what you thought was a very diplomatic answer about how great Lurkers are that definitely shouldn't upset either Valrath, but the looks on their faces make it clear this was precisely the wrong thing to say. After some back-and-forth sisterly bickering, Eddica throws your party and Violet out, shouting things at a volume unbecoming of a library.

Violet buttons up her purple coat against the cold, smiling at you. "Thanks for the assist-she's always down on my work. So prim and proper, but you can tell she's just a volcano waiting to explode. Anyway, I was actually coming around to tell her I found a tip for one of the books. I guess I can just tell you instead." — [eventsToTop summer-road, SR-47, SR-48, SR-49]

### SO-59 (summer-outpost)

Democracy: the lifeblood of a fledgling society. Now that the Town Hall is operational, you'll have the chance to weigh in on some of the important facets of life in Frosthaven-you'll finally have a say in the way this place is run!

"Absolutely not." Mayor Satha's square jawline ripples with a tinge of anger. "You don't have votes. You don't have say. This is a dictatorship at best."

"Actually, ma'am, with all due respect" Captain Olmstead straightens the Frosthaven insignia on his lapel, his confidence uncharacteristically in check. "it would perhaps assist in town morale if you permitted voting on matters." Satha growls at him, balling her fists. "...erm, small matters."

"Fine! You can have one stupid vote, and then you're all going back to work keeping us from dying on the frozen tundra. And Captain? Something small. I want it to have zero effect on anything."

**A.** Vote to paint the town's well red.
- You joyously cast your vote and wait for the results to come in. Captain Olmstead tallies them with care. — [morale 1; campaignStickerMap red-well, G; event winter-road, WO-75 to the winter outpost deck and event WR-43]

**B.** Vote to paint the town's well blue.
- You throw in your votes and stand by in anticipation as Captain Olmstead tallies the votes. — [morale 1; campaignStickerMap blue-well, G; event summer-road, WO-76 to the winter outpost deck and event SR-40]

### SO-60 (summer-outpost)

Ever since the carpenter set up shop, everyone's been happy to finally have someone who knows their way around a hammer to build up the town. But somehow, you're the ones out here in the cold, dark, dangerous woods with his shopping list.

The carpenter wants to fashion a new set of fancy tools, but needs some very specific raw materials to do so. It's getting late and you're stuck on the last two items on the list-elkwood and bluestone.

You know he'll be upset if you don't find it, but you weren't expecting to be out this long... and you didn't bring the proper overnight equipment.

**A.** Keep looking. The carpenter needs this material, and the town needs the carpenter.
- It takes you most of the night, but you finally find an elkwood tree and a small bluestone boulder. You harvest what you need, and fighting exhaustion, drag everything back to town.

The sun is rising as you pound on the door to the carpenter's shop. A few minutes later he opens the door, dreary and annoyed to be woken up this early. Wordlessly, you dump the materials on his doorstep and stomp off to get an hour of sleep. — [collectiveGold 30; prosperity 1; discard 2]

**B.** Go back to Frosthaven and ask around. Maybe someone has some in their personal stash.
- You can't stay out here running errands all night. Arriving back in Frosthaven, you go door to door asking about bluestone and elkwood. After hours of searching, the best you could collect was a few scraps.

You knock on the door to the carpenter's shop and offer up the mostly empty bag of resources you collected. Glancing into the bag, the carpenter looks up at you in wordless disappointment. You stammer out an explanation. The carpenter sighs, shakes his head, and mutters something about never sending a mercenary to do an artisan's work. — [collectiveGold 15; loseMorale 1]

### SO-61 (summer-outpost)

"No, no, no!" Pinter Droman, Frosthaven's tinkerer, shouts from the back room of his workshop. "The impurity of these metals is simply catastrophic. This is like baking a cake using flour that's forty percent dirt!" He tosses some scrap metal on the ground, listening to it plink across the stone floor. "Hear that? I bet the tinkerers in White Oak don't have such shoddy materials!" He shakes his head, wiping grease off his hands as he approaches you.

"Listen, I think I've got a way to improve the alloys we use around here. Less junk, more metal. I'm 95% certain it'll work, but I need some raw ores to test it out on. Help me and I'll share the results." An explosion from the back of the workshop sends black smoke billowing through the room. Pinter coughs, swinging his gloves around to clear the air.

He looks back at you with an abashed smile. "85% certain."

**A.** Give Pinter metal for his experiments.
- Lose 6 collective metal (or, if the box in outcome B is checked, 3 collection metal) : You hand over the metal and the Quatryl quickly gets to work on his metal refinement machine. Pinter adds it to a boiling cauldron and automated hands stir and sift the white-hot mixture. He flips down a pair of heavy goggles and pulls a final lever with a dramatic smile. An iron paddle slaps at the resulting ingot until it cools. When the cacophony stops you see it: a shining, dense chunk of Pinter's supermetal.

"It's perfect! I should be able to replicate this for future processing!" — [Add a plus1 sticker to one metal card (the card gives one extra metal when resolved).]
- si otherwise : [outcome B]

**B.** Tell Pinter you'll return when he's made more progress on the research.
- "Suit yourself, I'll keep looking into it until you next come around." Pinter grabs a wrench and heads towards the back room. — [Check the box below if it is not yet checked:; checkbox]

### SO-62 (summer-outpost)

Mayor Satha has approved the budget for training the "Frostguard," an elite team of soldiers to supplement the town guard. You've been part of the committee testing and training the chosen candidates.

"We're down to the final week of their training, and they've excelled in all areas," Satha says to the gathered committee. "It's time to think about how we'll deploy the Frostguard on the next attack."

Captain Olmstead jumps in immediately: "It's better to have a tight-knit team to send to problem-spots. That'll let us reduce casualties during attacks. They've trained as a group, I wouldn't want to split them up now."

Satha rubs her square jaw in thought. "Sure, but if we have all of our finest in a single spot we won't be able to mitigate wider attacks. We'd be more assured they'd see combat if we spread them out a bit."

**A.** Encourage the committee to keep the Frostguard as a single elite team.
- You note that the team was designed to work together and splitting them apart would reduce their efficiency. The others nod their understanding and the conversation soon turns to other matters. — [townGuardDeckCard fh-tg-add-plus30-soldier; event winter-outpost, WO-78; event summer-road, SR-45]

**B.** Encourage the committee to integrate the Frostguard within the existing town guard forces to cover more ground.
- You suggest that splitting the team would make them more likely to have an impact during raids. Perhaps their expertise could rub off on some of the other recruits, too. After a bit of discussion the group comes around and the decision is made. — [soldiers 2; townGuardDeckCards fh-tg-add-plus10-soldier, 2; event winter-outpost, WO-78; event summer-road, SR-45]

### SO-63 (summer-outpost)

You're rummaging through the mixture of artifacts and worthless trinkets that make up the Enhancer's storefront. Even with careful scrutiny it can be difficult to tell which items have real, magical value and which are just odd-shaped detritus. You examine a silver platter and an Aesther is quickly by your side to explain.

"Please do not touch, but perhaps you would like to look." The Aesther grabs the platter and wipes it with her sleeve. A quick incantation later and you're staring at what looks like a foggy mirror... but it's not you.

"That's you, on a different plane. It's a multiverse. What if you forged a different path in life? How would it have changed every single thing about you? To an Aesther with their mind's eye open, this is what we see: shifting in and out like a kaleidoscope of faces. It can be so hard to keep track... there are days I'm glad I remember this outpost exists at all."

You look deeply into the mirror and watch the alternate version of yourself.

**Résolution.** All characters draw and read an additional personal quest now, to see what could have happened somewhere else in the multiverse. Once all characters have drawn and read their quest, flip over this card.
- You're a bit shaken from the revelations in the mirror, knowing that there are more of you. Seeing all the universes resonating and cascading against each other... the clarity is overwhelming. — [All characters make the following choice and resolve the outcome individually:

; (si Option A) custom data.events.fh.summer-outpost.SO-63.options.0.outcomes.0.effects.1.1; (si Option B) custom data.events.fh.summer-outpost.SO-63.options.0.outcomes.0.effects.2.1]

**A.**
- You recognize the value in the alternate-you's pursuit-it's more meaningful than your own drives. — [Discard your existing personal quest back to the draw pile, abandon all progress made on it, and take the personal quest you found in the mirror as your new personal quest.; inspiration 1]

**B.**
- You know there were many paths you could have chosen, but your internal goals are what makes you into you. What you saw in the mirror reaffirms you're already walking the right path. — [Discard the new personal quest you saw in the mirror back to the draw pile.]

### SO-64 (summer-outpost)

You are walking through the slushy streets of Frosthaven when you hear a muffled scream from a dark alley to your left. You rush to investigate and find the Blinkblade a hair away from plunging one of their daggers into a pathetic man in ragged clothes.

"Help!" The man pleads through the Blinkblade's thin fingers covering his mouth.

"Worthless Sin-Ra," the Blinkblade scoffs and then turns their attention to you. "This man is a Sin-Ra scout. The syndicate is expanding, and if we don't root it out now, who knows what insidious elements could take hold in Frosthaven.

"You don't have the resources to deal with these snake-kissers along with everything else attacking you in the north. Just let me kill him and be done with it."

You recognize the man as a traveler who arrived in town a few weeks back.

**A.** Mayor Satha frowns on murder within the outpost. Advise the Blinkblade to do it outside the walls.
- "Eh, you're right. Fine." An imperceptibly quick jab to the side of the head knocks the man out cold, and the Blinkblade proceeds to drag him by the arm toward the main gate. They get many strange looks, but no one bothers him at all. When they reach the gate, the Blinkblade turns to wave a cheerful goodbye and then drags the man out into the tundra. — [prosperity 1; inspiration 1]

**B.** You should interrogate him to make sure there aren't others.
- "What? Are you doubting my ability to do my job?" The Blinkblade asks. "He's the only piece of garbage the Sin-Ra bothered sending. Plus, they receive extensive anti-interrogation training. Probably even has a poison capsule in his tooth or some-yep, there he goes..."

The man begins to convulse and foam at the mouth. The Blinkblade lets him go, and he slumps to the ground dead.

The Blinkblade quickly raises up their hands as if to absolve themselves of responsibility. "Hey, that was definitely, technically, not murder." — [prosperity 1; loseMorale 1]

### SO-65 (summer-outpost)

You are out for an early morning stroll, taking in the fresh sea air, when you notice a small gathering at the docks.

"-was intentional." As you approach, you hear snippets of the conversation between Mayor Satha and some fishermen, gathered around something. "-didn't just flop up here on its own."

"So who did it?" Satha asks.

"It has to be the Lurkers!" One of the men says. "Look at those claw marks. It's gotta be a trap."

You finally get close enough to see what they are all looking at: a massive fish from the deep sea, killed by something and deposited on the docks in the night.

"Probably poisoned," another fisherman mumbles. "Wouldn't put anything past those overgrown lobsters."

Satha turns to you. "What do you think we should do with it?"

**A.** It's gift from our Lurker friends. Let's enjoy the free food.
- The butcher isn't used to dealing with a fish so large, but he manages well enough, removing all the meat from the bones-some for eating now and the rest to be preserved for the winter.

No one wants to try it first, so you dig in. When you don't die, the fishermen finally breathe a sigh of relief, now that their jobs just got significantly easier for a while. — [morale 2; scenarioCondition bless]

**B.** Approach with skepticism. Let's put the fish on ice and stakeout the docks to see if the culprit returns.
- It takes a few sleepless nights watching the docks in the dark, but eventually, a perpetrator emerges from the sea onto the docks carrying a clawful of smaller fish.

You leap from your hiding spot, torch in one hand and weapon in the other. You stand surprised, staring at the illuminated form of the Deepwraith.

They too are surprised-it's quite difficult to sneak up on a Deepwraith, after all. Black ink sprays forth, covering you and the dock in a thick slime. By the time you wipe it from your eyes, the Deepwraith is long gone.

At least you determined the fish was safe. Unfortunately, it's not quite as fresh anymore. — [morale 1]

## summer-road

### SR-01 (summer-road)

You're hiking along the banks of a small creek when a spray of color draws your eye.

Blood in the snow.

You draw closer to the scene, telltale black-red pools already soaking into the snow and mud.

You're no stranger to the aftermath of a hunt, and this doesn't look like someone took down game. From the amount of blood and disturbed snow here, you're pretty certain this was a fight.

The blood trails off from the scene into a nearby copse of trees. Following it, you discover that the trail splits at a fork in the path: the blood trail continues to the left, though judging by the broken twigs and footprints, something also ran off to the right.

**A.** Follow the bloody trail to the left.
- As you follow the trail of blood, an arrow buries itself in a tree by your head. "Ah, hello. Thought you were them." A young Inox in a bloodstained blue cloak sits against a nearby rock, nursing some heavy wounds.

"A load of undead got the drop on me. I was just about to go... ergh... finish them off," he grimaces. "If you can spare anything to brace this pain, I'll let you come help." — [Return one collective itemSlot small to the available supply.; event winter-road, WR-36]

**B.** Follow the trail of broken twigs to the right.
- Following the bloodless tracks, a rotten stench fills your nostrils. Only when you reach the end of the path do you realize that the creatures who made this trail left no blood, not because they were uninjured, but because they have no blood.

The pack of frozen corpses turns from its aimless wandering to attack you. You beat them back and retreat, but you lose some blood of your own in the process. — [scenarioCondition wound]

### SR-02 (summer-road)

"Ho there! A moment of your time?" from just off the path, a weathered Valrath calls for your attention. He approaches you with surprising speed despite the pack and gear strapped to his back. "Edwin Merlsgate, Cartographer. You look familiar, have we met?"

Before you can respond, he continues. "I always forget a face, but never forget a trail. I can only cover so much ground, though-could we compare notes?" He pulls out a scroll and quill, looking up expectantly.

**A.** Share notes of your travels.
- A. Edwin is overjoyed to hear of your travels. — [Mark a box next to each location in which you've
completed at least one scenario:; checkbox Radiant Forest; checkbox Copperneck Mountains; checkbox Whitefire Wood; checkbox Crystal Fields; checkbox Biting Sea]
- "Thank you tremendously, that helps confirm several of the first-hand accounts I've collected. Nearly identical!" — [Gain 3 collective GOLD for each checked box above.]
- [When all boxes are checked, remove this card from the game and; event summer-outpost, SO-42]

**B.** Ask him about his more notable travels.
- You note that you're not as well-traveled as he is, and ask if there's any locales he'd recommend.

"I'm not a huge fan of the tourist-y places, but I can tell you about some exciting regions I've noted from afar..." — [inspiration 1]

### SR-03 (summer-road)

Camouflaged into an outcropping of a stone cliff face sits a Savvas. You're trying to determine whether it's still alive when it proudly reveals itself with a long, gravely clearing of its throat.

"Hello, adventurers." It lifts itself from the rock, standing with a creaking stretch. Some Savvas modify their bodies through painful sculpting, shaping their rocky skin like carved marble. This one has chiseled its face into the visage of a lion, and its chest glows with a swirl of black and white.

"You look clever... answer me correctly, and I'll give you something worthy of your answer. Fail, and you shall suffer the punishment."

"Fished from the waters, drawn from the earth. My presence bears both jealousy, and mirth. I've corrupted and captivated, I'm sought out and sold. If you still can't guess me: I'm worth my weight... in gold."

**Résolution.** Solve the riddle and say your answer aloud now.
- if you said "gold" : "Clever, good." It scratches its stony fingers along its face in thought. "Perhaps you are the ones. Return someday, we'll see." It curls back into the cliff face, then remembers your deal. "Ah, and as promised, something worth its weight, right?" — [inspiration 1; collectiveGold 20; event summer-road, SR-33]
- si otherwise : "Foolish. Only one thing is worth its weight in gold: gold itself. Not the ones I was looking for. Begone." The Savvas curls back into the cliff face, turning its lion head away. It ignores you as you move on, but you hear it mutter something under its breath. — [scenarioCondition muddle; During battle goal selection in the next scenario, all characters draw one fewer card.]

### SR-04 (summer-road)

Just outside Frosthaven, right where the road begins to become less traveled, you find a man in dusty white vestments. A few burnt-down candles are on the ground next to him, dripping wax onto the rocks.

"Would you like to make a donation?" The young priest holds out a bowl for offerings. "I would be happy to extend the blessings of the Great Oak to you as protection on your journeys."

He sees your trepidation in turning over hard-earned gold. "The Sanctuary sent me here to set up a shrine, but I was unfortunately set upon by robbers. I just need a bit of time to earn back the funds. And my blessings are nearly as good as the ones you'd find elsewhere!"

**A.** Make an offering at the improvised shrine.
- [All characters resolve the following individually:]
- Lose 5 gold : You drop a few coins in the wooden offering plate, which gets you a sincere nod of thanks. He sends you on your way, but you feel a bit lighter in your step. — [All characters who donated gain bless. Check one box below for each character who donated. The first time all 6 boxes have been checked, gain 1 prosperity.; checkbox , , , , ,]
- si otherwise : You're not willing to support the roadside shrine. — [noEffect]

**B.** It's clear this is an easy mark. Steal from the offering plate.
- This sap expects us to believe he represents the Great Oak? You're putting a stop to this right now. A few swings of the arm take care of the makeshift shrine, and you don't expect to see this charlatan harassing travelers in the future. — [collectiveGold 10; scenarioCondition curse]

### SR-05 (summer-road)

Suddenly, the ground gives way underneath you, and you plunge into a dark pit. You'll need to find a way out.



**Résolution.** Set the card on the table. Players may no longer communicate in any way. Once you have selected a route rais your hand. When all players' hands are raised, each player simultaneously says their choosen route's letter alout. Then flip this card.
- [All players resolve the following individually, based on their chose route's letter:]
- C : You've never been so excited to see sunlight. You gulp down heavy swallows of air and brush the dirt out of your clothes. — [noEffect]
- A : You stumble upon a small, long-buried chest of coins dislodged by the sinkhole. You manage to pry it free, but the loose dirt collapses on top of you. — [Gain 15 collective gold (split between all characters that chose this path).; discard 2]
- ANY OTHER LETTER : The loose dirt crumbles as you try to find your way out. You're exhausted by the time you manage to claw your way to the surface. — [discard 2]

### SR-06 (summer-road)

You duck into a familiar cave and find row after row of corpscap growing in the damp ground. The natural silt and dark interior combine to create the perfect environment for an excellent harvest. Whenever you pass this way you make a point of stopping in.

**A.** Harvest the corpscap.
- The cave looks barren following a harvest, but your satchel is full. It'll grow back eventually. It always does. — [Gain 1+X collective corpsecap, where X is the number of weeks since the last "H" marked on the calendar divided by four (rounded down). If there is no previously marked "H" on the calendar, gain 3 collective corpsecap.]
- [Mark an "H" on the calendar in the current week.]

**B.** Take a few cuttings, but allow it to grow longer.
- You trim back the less useful mushrooms soaking up nutrients, pocketing just a few corpscap stems. By the time you next come around it should be ready for a strong harvest. — [collectiveResource 2, corpsecap; Shuffle the summer road deck after returning the card to it.]

### SR-07 (summer-road)

Heeey. Heeeeey." You stop under a moss-covered tree, unsure if you heard what you think you heard: a tiny-sounding voice calling out-

"Heeeeelllp." That one you're sure of. You search around the base of the tree and spot it: a beetle nearly the size of a fist. It rubs its limbs together in a practiced way, and the friction sounds nearly like human speech: "Hellllp me." Against your better judgement you pick it up. Despite its unusual size it looks somehow fragile, lost.

"Harrower. Hellllp. Saaaave." Is this bug claiming to be... part of a Harrower? A Harrower is a sentient collection of bugs, but it's unusual to have one maintain that intelligence when detached from the greater whole.

**A.** There's a mass of fire ants marching over to get a look. Put the two together to see if it can commune with them.
- You find an ants' nest nearby and set the beetle down next to it. There's a definite connection, but there is a power struggle as well: the ant hive has its own hierarchy and is unwilling to support a new member. Eventually, the ants take decisive action and swarm the beetle. — [noEffect]

**B.** A talking bug? Might as well take it with you and keep it safe.
- You find a suitable container and pocket the beetle. Maybe it will be useful someday. — [campaignSticker bug-in-a-jar; event summer-road, SR-34]

### SR-08 (summer-road)

Out of the corner of your eye you catch a glimpse of a floating tuft of fur by the side of the road. As soon as you're certain of it, it's gone. You pause a moment, then call out asking if anyone is there.

A shimmering cloak of invisibility is pulled down off an old Vermling's shoulders. "Cloak's getting a bit dusty... wearing out." He sits down, pulling a set of glass beads looped on a string from his pocket. "Name's Dramm. Don't suppose you've been looking for me."

You can't say that you have, and tell him as much. He flips the beads around in his hand, lost in thought.

"Good, good. Do me a favor, will you? There's an Aesther that's been hunting me for almost as long as I've been alive. If you run into him, would you point him the other way?"

**A.** Agree to cover for the Vermling.
- Dramm explains that a persistent hunter, Malak, selected him from the infinite beings in the multiverse as his next kill. Most would roll over and accept the inevitable, but as Dramm puts it, "I've been dodging him for years. He may catch me eventually, but I have no interest in making it easy on him."

He expresses his thanks. "Say, I might as well pass off some of these clothes. I have a hunch he's been tracking me by the scent." — [collectiveResource 2, hide]

**B.** Ask for payment for services. You are a mercenary, after all.
- Dramm smiles. "Not much to offer, never had much myself." He explains that a persistent hunter, Malak, selected him from the infinite beings in the multiverse as his next kill. Most would roll over and accept the inevitable, but as Dramm puts it, "I've been dodging him for years. He may catch me eventually, but I have no interest in making it easy on him."

"Alright... payment for a service. But if you see him, you've never met me." — [collectiveGold 15]

### SR-09 (summer-road)

The giant boughs of the willowburn tree hang low, heavy with the tart fruits of the season. This picturesque grotto features an inviting pond fed by a waterfall splashing down a rocky cliff face. At the top of the cliff, you can see a swarm of bees have made a hive... they look fiercely protective.

The pond is warm to the touch, and looks to be very deep. Fish dart around the edges, but the center of the pond is a mass of dark water that leaves you unable to see the bottom.

Just behind the waterfall you can see a cave of sorts, and hidden beyond the curtain of water would be the perfect protected spot to set camp for the night, away from the life attracted to the willowburn tree.

**A.** Make camp in the protected cave behind the waterfall.
- You splash through the waterfall and into the cave to find a horrifying sight: Frost Demons have made a nest here. They're not at full strength, thanks to the weather, but they are startled by your entrance and jump to attack. You quickly retreat back the way you came through the waterfall, but not before taking an icy beating. — [scenarioDamage 3; scenarioCondition brittle]

**B.** Enjoy a dip in the lagoon and make camp at the water's edge.
- You take a dip in the warm water of the lagoon and can't recall a better decision. The fish are plentiful and easy to catch, and setting camp by the water's edge gives an idyllic view for the evening supplemented by the stars peeking through the branches of the willowburn tree. You drift off to a peaceful night's sleep and awake alert and refreshed. — [scenarioCondition ward]

### SR-10 (summer-road)

You round a rocky outcropping and find a lavishly-dressed Savvas staring you down, anger in its eyes.

"You're late!" You stammer a non-committal half-response, but it's quickly cut off. "Useless! Don't touch the food with those greasy hands of yours. It's worth more than all those pelts you're wearing. Grab a tray and get to work serving your betters-and be advised your tardiness is coming out of your tip!"

A dozen Savvas are seated on stone benches around an outdoor table meticulously carved from a single slab of granite. Each Savvas is wearing elaborate clothing studded with metals and fine silks that really do put your own clothes to shame. The scene is set for a magnificent feast, and a nearby serving area has gorgeous platters heaped high with the most perfect cuts of... rocks?

"Get on with it! We're hungry!"

**A.** You heard the Savvas. Let's make some coin.
- You shuttle heavy platters of fine rocks from the serving area to the assembled Savvas, refilling drinks and generally staying out of their way. The Savvas consume the geologic sampler with a deliberate slowness, savoring the crunch and grinding each bite to sand before swallowing. When the gathered group is satiated, one calls you over and hands you a small pouch full of gold with an idle nod of thanks. — [collectiveGold 15]

**B.** Oh sure, you'll serve them-but these haughty Savvas need to be taught a lesson. Rations from your pack it is.
- You dig out some of the hardened rations that have ridden around in your pack for weeks now-they're as good as rocks and equally hard. You slip a few onto the platters as you serve the uptight Savvas, and they relish them the same as any of their fancy rocks. They finish their meal happily and hand over a small pouch of gold, but can't help but remind you they're withholding some of the payment for your tardiness.

You make a quick exit and are nearly out of earshot before the retching starts. — [morale 1; collectiveGold 10]

### SR-11 (summer-road)

It's early morning, and the sun is just cresting over the mountaintop as you head out the main gate. To your surprise, no more than a dozen steps along the road the fresh snow has been disturbed by an old woman clad in ragged clothes, dancing inside a strange circle of salt on the ground. You turn and look back up to the watchman in the tower. He gives an unconcerned shrug. "Don't know where she came from. Don't know what that ritual's all about, either, but she's been stamping and chanting since I came on duty at midnight."

The woman suddenly sees you, a crazed glint passing over her face that boils into a rage. "Bow before the winter gods! Leave before the winter comes, or freeze to death in a white cold!" she screams. Has she been harassing and threatening everyone who walks by?

**A.** Try to convince her to stop the ritual and leave.
- si traits intimidating : You don't need to talk; your appearance alone has the desired effect. As you approach, she takes her things and quickly hurries away. Looks like you scare her more than those winter gods. — [morale 1]
- si otherwise : The old woman ignores your words and continues her senseless prattling. Just as you're about to give up, she scatters some white dust inside the circle and silently takes her leave. You're sure it meant nothing, but a sudden chill in the wind gives you a strange feeling that winter is coming sooner than you thought. — [Advance the calendar by marking the next week on it.]

**B.** Get aggressive and do whatever you can to confuse the ritual and force her away.
- si traits chaotic : It's obvious she won't listen to reason, so you resort to volume. You step toward the salt circle and start yelling nonsense at her whenever she resumes her arcane chant. Baffled, the agitator stops her ritual and hurries away into the cold. — [morale 1]
- si otherwise : You try to approach the woman, but each time you try to step into the circle, you are blown away by some magic force. Finally, she falls silent as she scatters some white dust inside the salt circle with a wicked smile, then disappears in a burst of chilly wind. — [Advance the calendar by marking the next week on it.]

### SR-12 (summer-road)

People in Frosthaven tend to be the solitary type, struggling to get by in a world of ice. Imagine your surprise, then, to see a group of ten people standing around a donkey on the road. A particularly intoxicated Inox stumbles up to you.

"It's the DRINK DONKEY!" He looks back over his shoulder, half to indicate the donkey and half to confirm the donkey is in fact still there. "It's the best donkey outside Frost-frost... haven!" He drags you over by the arm to take you on a tour of the donkey's offerings.

He points to a barrel hanging off the donkey. "On this side, he's got a barrel of icewine." He shows you a matching one on the other side of the donkey. "And on this side he's got juniper-ale! The front side," he points just in case you weren't sure, "is where you put in donkey-food. And the backside..." he leans in close, slurring. "Don't go back there, or he'll kick you." He nods deeply, as though he's shared some great secret.

**A.** Donate some food to the donkey-food side to partake in the two drink-sides.
- si loseCollectiveResourceType 2, herb_resources : You drop some food into a metal can hanging around the drink donkey's neck, then uncork a side-barrel to test the quality of the offerings. It's sweet and smooth, and after a few hours, you've forgotten quite where you were supposed to be. Probably not that important then... — [morale 3; discard 2]
- si otherwise : You don't have much to offer the donkey as payment, and it doesn't seem right to take advantage of a group of drunks. You hurry on your way. — [noEffect]

**B.** Lead these drunks back to the safety of Frosthaven.
- It takes several hours, but you manage to drag these drunks-donkey and all-back to the walls of Frosthaven. The Inox stumbles up to you and, with a hiccup, hands you a few gold coins.

"Trouble. For my trouble..." he pouts for a moment. "For your trouble. Of me." He nods, then joins back up with the group. "Same time next week?" — [collectiveGold 10; discard 2; drawAnotherEvent summer-road]

### SR-13 (summer-road)

As you pause for a rest along your journey, you spot a handful of bright orange produce sticking out from the meltwater mud. It looks not dissimilar to an elongated flamefruit, though the color is different. You pick one off and smell it, noting its rich, lively herb aroma. As you prepare to take a bite, you hear a voice shouting.

"I wouldn't do that." An elderly Quatryl steps out of the bushes and points at you with her walking stick. "That's a firepepper, the strongest spice on this side of the continent!" As you look puzzled, she continues. "It's been said a firepepper stew can reheat even the soul of the dead. I've heard the tale of a Hungry Maw living beneath the Copperneck Mountains that only spared a village from destruction when they served ita plate of their hottest sweet-and-fiery stew." She chuckles to herself.

"I'm certain it would be too much for you. I grew up eating these, but it would probably take you a week to recover!"

**A.** Try the firepepper.
- si traits quatryl, savvas, strong, unfettered : A challenge must be met. You pop the firepepper into your mouth, and after a second, it's clear why she warned you: this thing is HOT! After an hour, most of the burning has subsided, and the woman nods, impressed. "Alright, perhaps you could handle a challenge of a different sort..." — [experience 10; campaignSticker firepepper; unlockScenario 122]
- si otherwise : You pop the firepepper into your mouth, and the juices explode like lava. The old Quatryl was right. She chuckles, pouring cool milk from a canteen at her hip into your mouth. "I told you, it was strong enough to satisfy the Hungry Maw! Now that I don't have to worry about backtalk, I'll tell you a story..." — [scenarioDamage 2; scenarioCondition brittle; campaignSticker firepepper; unlockScenario 122]

**B.** Ask her to demonstrate just how easily she could eat it.
- She pops the firepepper into her mouth with a shrug, washing it down with something from her canteen. "See? Easy for someone like me. That's the way it goes... some things are just easier depending on who you are. Now, some battle-hardened warriors like yourselves? Well, you'd probably be best at a task I need some help with..." — [campaignSticker firepepper; unlockScenario 122]

### SR-14 (summer-road)

You are feeling a tad hungry as you walk down the road. You're considering stopping for a meal when you come across a thicket of bushes covered in thorns and red tin-berries.

The berries look delicious, but you know red tin-berries are wildly poisonous.

**A.** Apply the berry juice to your weapons.
- si traits educated : You know the best way is to steadily strike the base of the plant to knock the fruit free. With a bit of effort you safely remove a sufficient quantity to coat your weapons. — [All characters add poison to their first attack ability of the scenario.]
- si otherwise : The bush's thorns stab you as you reach for the berries. Before you can pluck enough to coat your weapons, waves of disorientation and nausea overcome you. Apparently the thorns are poisonous as well. — [All characters without trait armored start the next scenario with damage 2 and poison.]

**B.** Pluck a berry and add it to one of your existing potions.
- return 1 collective potion to the available supply : You pluck off a single berry and add it to a potion you're carrying. The fruit dissolves into the liquid with a pitiful sputter, and the whole concoction turns a rancid brown. A whiff of the results makes you want to retch, but maybe that's useful in its own right. — [item 95]
- si otherwise : You wonder what would happen if you added a red tin-berry to one of your potions, but don't have any on hand to experiment with. — [noEffect]

### SR-15 (summer-road)

You encounter a young Algox away from his tribe, looking hungry and weary. He explains his name is Malrog, and that he has been exiled as part of the ritual transition into adulthood. He will need to slay a great beast to prove his value and return to his people. It's clear he doesn't want to interact with you, but he's desperate.

"I shattered my greatsword against the rocks two days ago, and now I am defenseless. It is beneath my status to ask, but do you have anything I could use?"

Judging by his current condition, it doesn't look like he'll make it very long without your help.

**A.** Leave Malrog with a itemSlot onehand or itemSlot twohand item (select the item now).
- [Resolve the following based on the item selected.

]
- the selected item is itemSlot twohand : Thank you! Your kindness is incredible. I will not forget this day. Our people have a history of adversity, but we are friends. — [Return the selected item to the available supply.; event winter-road, WR-37]
- the selected item is itemSlot onehand : I am grateful for your kindness. Thank you. — [Return the selected item to the available supply.; event winter-road, WR-38]

**B.** Refuse to interfere in the ritual and provide him nothing.
- You tell the Algox it would be dishonorable for you to interfere and assist him where others had no help. The Algox nods his understanding and continues on his way into the snow. — [event winter-road, WR-39]

### SR-16 (summer-road)

The treacherous road ahead of you is blocked by a tattered blue blanket stretched across the path. Your approach disturbs the Inox under it, who jumps up in surprise.

"Oh, eh. Wasn't expecting to see others out here. You from Frosthaven? I used to be from there, but haven't been back in uh... a while." He rubs the grey fur on his chin thoughtfully, which irritates one of the long scratches running down his face. A bit of blood oozes out, and he sees your concern.

"That? It's nothing. Was cold last night, bedded down with an Algox-what they call 'sharing a horn.' Turned on me in the morning. Buyer's remorse, eh?" He smiles in a way that suggests he hasn't smiled around people for some time.

"Y'know... I used to work in Frosthaven's lumber yard. I've got some skill with a saw. Would be willing to teach you, if you've got something edible to trade. Or maybe you've got something warm to wear?"

**A.** Offer him herbs for wood-cutting skills.
- si loseCollectiveResourceType 2, herb_resources : "I built up a bit of skill with the saw. It's part technique and part sharpening the blade right. Watch this."

What he lacks in decorum he certainly makes up in skill. You learn a thing or two before heading on your way. — [Add a plus1 sticker to one lumber card (the card gives one extra lumber when resolved).]
- si otherwise : Come back when you've got something worth swappin' for. — [noEffect]

**B.** Offer him hides for wood-cutting skills.
- si loseCollectiveResource 2, hide : "Nice pelt. Is this Valrath?" It is not Valrath.

True to his word, the Inox shows you how to sharpen a saw with a technique new to you. You thank him and head on your way. — [Add a plus1 sticker to one lumber card (the card gives one extra lumber when resolved).]
- si otherwise : No offense, but I think you've overstayed your welcome. See you when you've got something worth swappin' for. — [noEffect]

### SR-17 (summer-road)

Pushing through a set of spindly trees, you find a beautifully cloak swarmed over with scarabs and insects. It has ornate gold threading and looks quite expensive, but whenever you try to grab it the insects swarm tighter and ward you off-they're fiercely defensive of it.

You're always a bit wary of bugs that appear to be on a mission-this could be a Harrower in some state of disorganization. Then again, it could be that someone left candy in a discarded cloak pocket.

**A.** Attempt to communicate with the "Harrower."
- si campaignSticker bug-in-a-jar : You release the beetle you've been carrying into the swarm, and a few moments later, it forms into a full-sized Harrower. "Thank you, friends. This will not be forgotten." — [campaignStickerReplace empty-jar, bug-in-a-jar; event summer-outpost, SO-43]
- si otherwise : If it is a Harrower, it's much too scattered to communicate with you. You try giving it some rations, scooping the bugs closer, and even some old wives' tricks from around the tavern. No luck. — [noEffect]

**B.** Make a more aggressive attempt at grabbing the cloak.
- It takes a torch and some chasing, but you manage to retrieve the cloak and brush off the last of the bugs. Looks pretty nice! — [item 27]

### SR-18 (summer-road)

If there was a landscape that told a story, it's this one: heaps of rusted metal dotted with punctures from crude longspears and skeletons of fallen Algox intertwine in a tapestry of carnage. You're picking carefully through the remains when you spot it: a robotic corpse with a still-glowing chest. It looks as though its designer had attempted to make a Savvas out of metal, and the core powering it has remained charged long after its host passed.

You pull the power core free and it hums in your hand, warm and pleasant. In a sea of death, this objects beats on.

**A.** If it was made for these automatons, it has harmful power. Destroy it.
- You set the core on the ground and shatter it with a nearby rock. It bleeds black energy into the snow, sizzling in the ice. You inhale and taste the crispness of the air, a weight lifted from your shoulders-you made the right decision removing it from this world. — [experience 10; removeEvent winter-road, WR-12; removeEvent winter-road, WR-14; removeEvent winter-road, WR-15]

**B.** Keep the core. It may come in handy someday.
- You slip the core into your pocket. It makes you feel strong to carry it... alive. Thump-THUMP. You can hear it thrumming in your pocket. Now to decide what to use it for... — [campaignSticker charged-core]

### SR-19 (summer-road)

By the side of the road, you find a carriage parked, its owner wiping sweat from his brow. An old man gives a toothless grin in your direction, waving you over to the makeshift shop he's set up.

"Lots to see here. Plenty worth having, and better prices than you'll get in any of the cities. Heh. Fewer, eh... laws' out here." He chuckles to himself as he lays thick carpets by the side of the road, spreading out his wares-shiny armor and weapons ofall kinds.

"I'm still setting up, but you're welcome to take a look through. And, eh, look with your eyes, not your hands. Never know when bad luck follows from an old owner. Heh."

**A.** Browse the low prices of the shop. You could pick something up on the cheap.
- True to his word, the shopkeep carries everything you'd find back at home, but for significantly better prices. You briefly wonder how he's able to keep his costs so low, but then decide it's better not to ask. — [All characters may purchase one item from the available supply for 5 gold less than its normal cost. All characters who do so start the next scenario with curse.]

**B.** Ask if he has anything... not on display.
- si loseCollectiveGold 25 : You ask if he carries anything a bit more unique... something you wouldn't find back in Frosthaven. He smiles a crooked grin. "Perhaps... but it would cost you..." The way he smiles makes your skin crawl. — [randomItem; scenarioCondition curse]
- si otherwise : Unfortunately, you don't have enough money to bargain for his special wares. — [noEffect]

### SR-20 (summer-road)

Just outside the range where Frosthaven could reasonably extend its influence, you find a clearing with a single inhabitant and an imposing machine. An Inox wearing ill-fitting formal clothing uncomfortably watches you approach, then introduces you to the device beside him.

"Welcome to slot machine." He looks frazzled, as though he misspoke. "I mean, this is the slot machine. I am running it. Wait, sorry." He fumbles through his pockets, finally producing a notecard. Reading off it, he continues. "Welcome to the Slot Sanctum, a traveling... a traveling slot machine that can make your wildest dreams come true with the spin of the dial. Gesture to slot machine." He looks at you blankly. "Win fabulous prizes. Gesture to prizes."

A pile of fine hides, metal, and other resources sits on a small table beside him.

**A.** Play the slot machine legitimately.
- The operator shows you how to use the machine, and soon you're sitting on a stool, ready to pull the lever. He hands you a drink poured from a canteen behind the table. — [Make a 10-card slot machine deck composed of two loot cards of each material resource and four more Loot Cards of your choice. All characters may individually pull the slot machine lever as many times as they choose. For each pull, pay 6 gold and draw three loot cards from the slot machine deck. If two resource cards match, that character gains 2 gold. If all three loot cards show the same resource type, instead gain the resources shown on the cards. Otherwise, gain nothing. Shuffle the slot machine deck before each pull.]

**B.** Insist the Inox operator let you peek inside the machine.
- si traits inox, persuasive : The Inox shrugs. "Yeah, okay." The inside is a mishmash of chains and pulleys, but you think you can time it right. — [and outcome A, add two additional loot cards of your choice to the machine.]
- si otherwise : You try to convince the Inox to let you look inside before you bet, but pressing the situation quickly gets out of hand. The Inox grabs a battleaxe from behind the prize table-while it looks nice, the delivery doesn't seem pleasant and you quickly depart. — [noEffect]

### SR-21 (summer-road)

A worn-in path leads to some ominous signs: the heads of polar bears, Lurkers, and even some unfortunate humanoids sit frozen on spikes lining the path. An Algox raiding party is nearby, and they clearly aren't encouraging visitors.

The spikes lead farther down the path, where you can hear dinner being served around a campfire. No one seems to be on guard right now.

**A.** Approach peacefully and join the meal.
- si traits algox, persuasive : You walk up with weapons stowed and an offering of food in hand. The Algox grumble at the intrusion, but after your show of good faith, they invite you to join their table. You sit with a smile, but it doesn't escape your notice that you're now past their camp's defenses. You might still have the opportunity to deal a surprise blow to enemies of Frosthaven. — [morale 1; You may now choose to attack. If you do, read outcome B and double all results.]
- si otherwise : To the Algox, "approaching peacefully" is a contradiction in terms. The alarm sounds and the raiders flood from the camp. You're forced to retreat, but luckily the Algox are more interested in returning to their meal than giving chase to interlopers. — [noEffect]

**B.** Attack while their guard is down.
- With practiced precision, you attack the Algox mid-meal. Arms are quickly drawn and the fight is a bloody one, but you ultimately emerge dirty and victorious. At least there's a hot meal here to lessen the blow. — [collectiveResource 2, hide; scenarioDamage 2; discardOne]

### SR-22 (summer-road)

An unnatural chill passes across the road in front of you, causing you to pull up your coat. You hurry along as the sun sets, but as shadows creep across the trail your attackers show themselves: Ice Wraiths.

They close in, faceless and hungry for the sustenance they can only get from those still living. One of them appears more corporeal than the rest, faded armor and elongated spikes of ice jutting from its body suggesting it has a rank above the others.

Two ahead of you, and two behind. Sounds like a fair fight.

**A.** Take out the leader first.
- You rush toward the biggest, scariest wraith in the hopes the others will scatter with their leader cut down. As soon as you've committed to your attack the largest one transforms, receding into its armor and absorbing your blows. You turn in horror to see the other three have grown into terrifying billows of ice and armor to compensate.

By the time the fight is done, you're bruised and ready for a hot bath. — [scenarioCondition wound; discard 2]

**B.** Focus on the minions first.
- You know that appearances can be deceiving with Ice Wraiths, and the leadership can shift between them in an instant. You focus down the minions while you have the chance, overcoming their armor and avoiding the majority of their ice shards while they're in their weaker form. It's a closer fight than you'd like, but you're victorious.

With the enemies dispatched, you make camp, huddled around the fire. It'll be tough to get warm tonight. — [discardOne]

### SR-23 (summer-road)

It is much too early to have started drinking for the day, and much too late to still be tipsy from the night before, which makes it all the more surprising when you come upon two disheveled men fist-fighting on the path before you. They're fighting not only one another but also seemingly with the snow, and if you had to place a bet, you'd say the snow is winning. You intervene between the two drunks.

After a couple sloppy swings somewhere in your direction, they drop all animosity. "Thank the-hic-Oak! We were out here gathering snowthistle when we were set upon by those terrible-hic-monsters! I'm Nits and this is my brother Narb."

Narb tries to step forward at the introduction, but winds up tripping back into the snow. It doesn't faze him in the slightest, and he rolls over onto his back to continue singing your praises, "If you hadn't stopped those monsters, we'd be digested by now!"

**A.** Bask in this newfound adoration.
- The reverence seems fine at first, but Narb's words eventually trail off as he falls asleep in the snow. Nits starts weeping in appreciation, noting emphatically that he loves you, his praise sporadically interrupted by hiccups. It becomes almost an adventure in itself just to get back on your way. You make sure both brothers are safely on their way back to Frosthaven and then head off at the first opportunity. — [loseGold 5; unlockScenario 128]

**B.** Deny there were ever any monsters.
- "Monsters?!" Narb starts pummeling you, or attempts as much, and Nits takes to stomping the snow. "Take that!"

Eventually, you calm them both, but it's to no avail. A moment later, the cycle repeats itself, leaving them to fight whatever is in arms' reach. You make an exit in the chaos. At least all that activity should keep them from freezing to death in the snow. — [scenarioDamage 1; unlockScenario 128]

### SR-24 (summer-road)

The aurora shimmers in the night sky as you set up camp in a copse of trees after a long day's hike toward your destination. You're hammering a tent stake and dreaming of the stew simmering on the cookfire when movement from the edge of the firelight catches your eye.

You approach cautiously, wondering if you're paranoid for feeling as though you're being watched. Suddenly, a Vermling leaps from her hiding spot up a tree and takes off running.

You have questions and take off after her. The lone Vermling is nimble, bounding across the snow and scampering over tree limbs, but you have the numbers advantage, and your group corners and captures her.

An investigation of her belongings yields a spyglass and a sketchy map detailing weaknesses in Frosthaven's defenses. She's clearly an advance scout for an attack; you caught her on her way back to deliver her report.

"You think Vermlings are uncoordinated. You think we're stupid! We're not stupid, you'll see!"

**A.** You can't let her report on Frosthaven's defenses. Kill her.
- Letting her leave would only invite an attack on Frosthaven. It's this scout's life against the outposters whose lives would be at risk when her tribe attacks. You execute the prisoner and study her map, which reveals some easily exploited vulnerabilities you plan to fix when you get back to town. — [morale 2]

**B.** Invite her to share your campfire and rations.
- You walk the scout back to camp and give her a bowl of stew and some of your wine. Once she realizes you aren't about to kill her, she tentatively tries the food, then goes back for seconds.

She won't divulge much other than a description of her leader: a Vermling wearing bright orange feathers. When you press for details she changes the topic to a parable of her people about the moon:

"The moon is a giant Algox that hunts in the night sky, stalking its prey across the heavens. Whenever the sky hunter succeeds, the blood from its quarry sprays over the world, forming the glimmering streaks of the aurora... it means good hunting for the Vermlings of the land."

She gets up to leave, but turns back for a final thought: "Careful when you see the aurora... the Vermlings will be ready."

You post an extra guard under the bright night sky. — [scenarioCondition ward]

### SR-25 (summer-road)

Suspended under the snowy canopy of an elkwood tree is an engorged sack big enough to fit your entire party in-some parasitic organism has made its home here. It sways with a low creaking sound in the wind, dangling over you. Thick sap drips irregularly down its sides, ultimately splashing onto the forest floor in sticky dollops.

The ground is dotted with wildflowers, extinguished candles, and copper cups strategically placed to collect the sweet-smelling sap. The area looks like a sort of shrine, and Algox tracks suggest it sees some use.

**A.** Try drinking the sap from the copper cups.
- You lift one of the overflowing cups from the forest floor and raise it to your lips. The flavor is akin to molasses, but it tingles as you swallow.

You continue on your way, but your vision feels sharper; minor irregularities of the landscape are highlighted in perfect detail. — [scenarioCondition strengthen; At the start of the next scenario all characters draw one random loot card.]
- si traits algox : The sap invokes some reflex deep within you. — [At the start of the next scenario, all trait algox characters also reveal the top two cards of their attack modifier deck and put them back in any order.]

**B.** If the Algox want it here, that's enough reason to cut it down.
- A quick slash with a knife is enough to pierce the fleshy organism's skin. It ruptures, catastrophically splitting along its width and splashing a torrent of sappy goo that knocks everyone to their knees. It burns-the feeling of heat courses through you, causing your skin to bubble as the smell of sickening sweetness churns your stomach.

You've scraped most of it off by the time you make it to your destination, but the aroma lingers. Your wounds do seem to be healing rapidly, though... — [scenarioDamage 3; scenarioCondition regenerate]

### SR-26 (summer-road)

You catch sight of a glowing Snow Imp blocking your path, flittering from tree to tree. Unlike most you've encountered, this one seems to welcome your approach, floating invitingly.

A drunken patron at The Crater once told you there are some imps that desire more than their normal brethren, drawn to the world of man. Gold has no value for them, but you've heard stories of imps that would be willing to barter some of their rare magical items for a price unlike any other.

**A.** Approach the imp as a friend and try to trade.
- After some hand waving and what you interpret as delighted tail-wagging, it seems you've reached an agreement. You recount stories of your adventures, and as you speak each word, you feel it fading from your memory, consumed by the imp in front of you. You detail the exciting conclusion, and it seems sated. It holds up its end of the bargain with a choice: — [Check one box and gain one collective copy of that item:; checkbox item 196; checkbox item 241; checkbox item 230; loseCollectiveExperience 15; When the last item is checked, remove this card from the deck.]

**B.** Likely just fairy tales... but if it does have something of value, force is the quickest way to get it.
- You draw your weapons and try to get the jump on the imp, but it flitters off between the trees, casting something back over its shoulder as it goes. — [scenarioCondition muddle]

### SR-27 (summer-road)

Walking through a narrow valley between two ridges, you catch sight of a cluster of Lurkers burrowing into the rock. It's mating season, and hundreds have gathered here to find a partner. It would be wise to take a different path, but it would take a hike to get up the ridgeway.

Before you've had a chance to discuss a way forward, the Lurkers spot you. The message spreads, and within seconds a few dozen are barreling down on your position, chittering and snapping their terrifying claws.

Apparently mating makes them quite ravenous, and they will do anything to feed. Good to know.

**Résolution.** All characters may select a card from their pool to play for its movement to outrun the stampede. The card selected will be excluded from your pool for the upcoming scenario.
- [All characters select the top or bottom action of their card. Add up all movement values on the action (ignoring any conditional bonuses). All characters resolve the following individually based on the value of their total movement:]
- si traits nimble : [Add valueSign 1.]
- move < 3 : You catch a razor-sharp claw in the torso. — [scenarioDamage 4]
- move 3 : The Lurkers swipe at your limbs, but you only take a few scrapes. — [scenarioCondition wound]
- move 4 : You scurry just out of reach. — [noEffect]
- move > 4 : This is nothing worse than your morning jog, but it certainly leaves you with a good story! — [experience 5]
- [
The slowest character (or tied characters) start the next scenario with damage 1 (in addition to other damage).]

### SR-28 (summer-road)

Before you stands a rock wall covered in a thick layer of arrowvine. Some of it looks to be too dried to use, but many layers are fresh and suitable for harvest. The whole mess weaves and intertwines with itself, making a natural ladder up the rock wall-it must have been growing for hundreds of years. The vines are in bloom, and small yellow petals light up the wall, reflecting in the summer sun.

Footprints suggest there is considerable traffic past this wall, so it's unusual no one has harvested the arrowvine.

**A.** Harvest the vine.
- There's significant work in separating the dried from the fresh vines, and after an hour or so, you've collected a tidy pile. The rock wall looks barren without the thick vines covering it, reduced to the sort of winter cliff face you see anywhere around Frosthaven. Unfortunate, but you'll put the arrowvine to good use. — [collectiveResource 4, arrowvine; event winter-outpost, WO-60]
- si traits resourceful : [collectiveResource 2, arrowvine]

**B.** Enjoy the vine wall for its beauty, but leave it be.
- You stop and soak up the majesty of the wall, preserved here for so long. A light breeze drifts across the tight-knit network of plants, causing it to undulate with a pleasing rhythm that puts you at peace. You can see why no one has harvested it. — [morale 1]

### SR-29 (summer-road)

You're walking down the trail a few hours from Frosthaven when you can't help but notice the insects nearby following you. You can never be too sure whether a swarm of bugs are a sentient harrower or idle insects smelling your lunch.

All doubt is removed when the ground begins to tremble and the swarm coalesces in front of your eyes. Harrowers interacting with other races tend to wear clothing to give the illusion of a more solid form, and typically can't maintain a presence much larger than a human without splitting. This Harrower, however, draws its naked form to a towering height larger than an Algox. The twitching, swirling mass forms a gaping mouth wider than your arms could stretch and speaks with a humming, layered voice that makes your skin crawl.

"Saaaathaaaaa. Where is Frosthaaavennnn?"

**A.** Point it in the direction of Frosthaven.
- With the looming monstrosity staring you down, you point the way toward Frosthaven. Without another word the Harrower dissolves into a sea of bugs that swarm past your legs down the path you indicated. It's some time before the unsettling sound of their thousands of tiny legs fades from your mind. — [event summer-outpost, SO-44]

**B.** Point it away from Frosthaven.
- Whatever this is, it isn't something you want to send towards Frosthaven. You point directly opposite where it wants to head, leading it astray. Without another word the Harrower dissolves into a sea of bugs that flood the landscape towards where you pointed. You watch the swarm disappear into the distance, knowing you made the right decision. — [noEffect]

### SR-30 (summer-road)

The feeling of being watched becomes overwhelming the farther through the forest you go. You finally call out, asking if anyone is there.

"YES, I AM HERE." Amidst the snow-covered trees is a towering automaton covered in bark and wood. "I AM A TREE."

The machine's statement is visibly incorrect, but you suppose it does look a bit like a pile of branches lumped together. It looks suddenly interested in you. "DO YOU HAVE WOOD? DO YOU WISH TO TRADE WOOD FOR METAL?"

**A.** Trade with the "tree."
- The "tree" is replacing each of its metal components with natural wood. "YOUR CONTRIBUTIONS ARE APPRECIATED." It tears off a metal appendage, holding it out to you in exchange. — [All characters may trade any amount of lumber for an equal amount of metal]
- si traits outcast : "DO I LOOK LIKE A TREE?" You nod, and it senses a kindred spirit. — [All trait outcast characters gain 1 additional metal.]

**B.** Reclaim the wood and metal from this monstrosity... through force.
- Time to find out what happens if a tree falls in a forest and you are there to hear it. As you move in to attack, you notice most of it has already been replaced with wood and some small creatures have even taken up residence in its rickety leg. The metal creature falls to the ground after a single swing and you help yourself to some of the raw materials. As you walk away you hear it attempting to put itself back together again. — [collectiveResource 1, lumber; collectiveResource 1, metal; scenarioCondition wound]

### SR-31 (summer-road)

You're just a few minutes outside the town gate when you spot four guards with a curious catch: an Abael warrior clasped in chains. It looks resigned to its fate.

"Look what we nabbed!" The guard proudly displays the Abael as though it were a trophy. "We caught it with barely a fight. We'll keep it as a hostage to stop the next attack!"

Strange. An Abael would normally fight to the death, not surrender to capture. Out of the corner of your eye you see some faint movement along the shore. Yes-you're sure of it. Abaeli, a dozen or more, creeping just out of sight. It's an ambush waiting to happen.

"Heh, for once we've got the upper hand on these monsters!" The guard jeers.

**A.** Get the guards to release the "captured" Abael immediately.
- The guard's eyes grow wide as you quietly explain the reality of the situation. He turns calmly and relays your message, then with a cry of "RUN!" you all sprint to the gate as the Abael ambushers spring their trap. You all get to safety, but not without injuries. — [scenarioCondition wound; experience 1; skipThreat]

**B.** Escort the captive back to the town walls.
- You escort the guards and their catch back to the town walls, keeping a cautious eye on the ridgeline the whole way. As soon as the gate opens, the Abael ambushers mount their attack, rushing down and through. — [morale 1]

**Résolution.**

### SR-32 (summer-road)

A streak of blazing light hums close along the horizon, putting even the noonday sun to shame. You watch as the arc of brilliant fire makes landfall just over the next ridge with a dull thud, then feel the reverberation wash across the landscape. You hurry over to see.

There, smoldering in a ring of burned grass, is a hunk of metal the size of mead barrel. The surface of it looks to be boiling over, with intricate striations flexing and churning within it. It gives off a thick gas that smells of brimstone.

You splash cool water on it, and it gives a satisfying sizzle.

**A.** Drag it back in one piece to Frosthaven for study.
- You drag the chunk of metal back to Frosthaven for analysis and study. Pinter Droman, the local tinkerer, notes the peculiar composition can be used as a filler for other metalworks, and with careful rationing, the chunk can function as a multiplier for future metal construction. — [Add a plus1 sticker to one metal loot card (the card gives one extra  metal when resolved).; drawAnotherEvent summer-road]

**B.** Chop it into more manageable pieces for collection and go on your way.
- With considerable effort, you break the chunk of metal into pieces you can carry. It looks to be of excellent quality-you'll be sure to put it to good use. — [collectiveResource 4, metal]

### SR-33 (summer-road)

Sitting on a pillar beside a stone cliff face is a Savvas you recognize, its face carved into the visage of a lion.

"Hello, adventurers!" It shifts its mouth into something resembling a smile, chiseled lion's teeth partially revealed. It brushes itself off with a hand sculpted into the spitting image of a lion's paw.

"You solved my riddle before. I have another... Something much more difficult." It smiles and draws a deep breath before presenting the following in a gravelly voice:

"I keep the world upon my breast,
From lowest sea to mountain crest,
My work is done, away I fold,
The eyes of birds is what I've stole,
The aid of man, concern of kings,
My loss is just the little things."

**Résolution.** Solve the riddle and say your answer aloud now.
- IF YOU SAID "MAP" : The lion's face splits into a smile, and it emits a gravelly purr. "Mmm... excellent. A map showcases seas and mountains, folds away, and keeps a birds-eye view. It of course cannot show small details by its very nature."

The lion-faced Savvas looks you up and down. "What would be a fitting reward for such a performance? Hm....wisdom must be earned, but Ican help it along." It touches the swirling black-and-white light in its chest, then taps each of your heads in turn, You feel clarity you haven't felt before. — [inspiration 1; battleGoal 1]
- si otherwise : "No, no. A map showcases seas and mountains, folds away, and keeps a birds-eye view. It of course cannot show small details by its very nature. Perhaps it was mere luck last time. No matter. Our business has concluded." The Savvas curls back into the cliff face, turning its lion head away. It ignores you as you move on. — [noEffect]

### SR-34 (summer-road)

The smell of smoke wafts through the air, and while you can't see flames, you know they're not far ahead of you. You hurry along the trail to get to higher ground and fresh air... this patch of woods won't be good for anyone for at least a generation

When you spot the fire, you find it has been reduced to a smolder, unlikely to catch anything else alight in the snowfall. Between two charred black trees, you spot a concerning mass of insects dragging itself out of the carnage-it's a half-burned Harrower! It writhes and shrieks with its remaining colony.

**A.** Supplement the Harrower with bugs of your own.
- bug-in-a-jar : You drop the beetle you've been carrying with you into the mass of confused insects. Through a process you don't fully understand, it begins coalescing in an organized fashion. After a few minutes it swirls to a standing position, thanks you, and heads off deeper into the woods. — [campaignStickerReplace empty-jar, bug-in-a-jar; event summer-outpost, SO-43]
- si traits harrower : You provide some healthy members from your own being into the Harrower, and after several minutes of struggle it gathers itself up and thanks you. — [traitScenarioDamage harrower, 3; traitScenarioCondition harrower, muddle; inspiration 1]

**B.** This Harrower will not survive. Put it out of its misery.
- There's nothing you can do. You use a nearby charred stick to separate the mass of bugs in pain, scattering them across the ground. Once they're far enough apart they stop their chittering and dissipate into the burned forest floor. — [noEffect]

### SR-35 (summer-road)

You return to the spot where you discovered a buried blade this past winter. Clearing away the brush that's accumulated on top of it you find it's still firmly embedded in the underlying ice, as though someone had shoved it deep into a rock underground that continues to grip it tight. A few tugs don't get you any closer.

The hilt is covered with beautiful hilts and curves that show expert craftsmanship, and the bit of exposed blade still feels sharp to the touch. You don't know how long it's been here, but the warm weather presents your best chance to free it.

**A.** Pull hard from the hilt.
- si traits strong : It offers resistance, then comes cleanly free with a singing ring. The weight of it is perfect, the balance legendary. — [item 209]
- si otherwise : Tugging hasn't worked, so you make a small fire beside the embedded sword and try to heat the ground enough to free the blade. Once you've stoked the flames with all the fuel you can find, you get a firm grip and pull at the hilt. It offers resistance, then comes free with a singing ring. — [discardOne; item 209]

**B.** It's sharp, but you'd have a better grip if you grab the blade.
- si traits armored : You wrap a protected fist around the blade and pull hard. It offers resistance, then comes cleanly free with a singing ring. The weight of it is perfect, the balance legendary. — [item 209]
- si otherwise : You try to wrap your fist in whatever material is on hand, but the blade is incredibly sharp. After some concerted pulling you manage to free it, but not without significant injury. The blade itself is perfect, and you can't help but wonder about the circumstances that led to it being embedded here. — [scenarioCondition impair; item 209]

### SR-36 (summer-road)

A cool breeze wafts naturally across the trail, and a few steps later you can't help but notice the change to warm air. You look to your companions, and with a deliberate nod, draw your weapons-something is there.

A Vermling pulls down a cloak of invisibility. "Sending mercenaries after me? Tisk tisk, Malak. Must be truly desperate. Let's get on with it, then." This is Dramm, the murderous Vermling that Malak the hunter is looking for!

You shout out Malak's name, and in a flash of blinding light, he appears from a rift in space. Malak pays you no notice at all as he draws his weapons and charges Dramm.

**A.** Let Malak take down Dramm.
- The Aesther and Vermling enter mortal combat, wordlessly exchanging blows and wounds. The Vermling is fast-jumping between the tree branches and staying away from the Aesther's flashing blades. Ultimately, the Aesther pins the Vermling underfoot, and with an expert swipe, ends Dramm's life.

He turns to you, emotionless. "Not as satisfying as I would prefer, but it will do. Until the next." He tears the cloak off Dramm's body, tossing it to you. "For your service." And with that, he drags Dramm's body through a rift and is gone in a flash of light. — [item 37]

**B.** Help Dramm take down Malak.
- The Aesther and Vermling enter mortal combat, wordlessly exchanging blows and wounds. The Vermling is fast-jumping between the tree branches and staying away from the Aesther's flashing blades. Finally, you intervene when Malak least expects it, running the Aesther through with your own weapon. With his dying gurgle he looks to you, confused, then collapses.

Dramm dusts himself off, overwhelmed with emotion. "Thank you-I owe you my life. He's hunted me for a decade, but today it ends." — [experience 10]

### SR-37 (summer-road)

"Help! Help! Hurdle needs help from strong, greedy mercanaries!" The Vermling named Hurdle is bent over double with age, but the glint in his eye as he approaches you on the path hints at a manic energy within.

"King Radicchio has come to visit Hurdle, yes! But Hurdle has no entertainment prepared. Such short notice!" Hurdle gesticulates wildly as he drags you toward a small, brackish pond. "King Radicchio has legendary temper," the Vermling hermit's voice drops to a reverent whisper. "Off with Hurdle's head if he has no show for the king's honor, yes. You put on show for king, I pay!"

You look toward the pond, where a large toad rests patiently on a lily pad. "King Radicchio" croaks lazily as he is attended by his court, a half-dozen smaller toads sitting a respectful distance from their ruler.

Hurdle's face darkens as he turns back to you. "Don't mess this up for me."

**A.** You can't believe you're doing this. Put on a show for the toad.
- You humor the ancient hermit and his amphibious king, showing off with mock battles, some acrobatics, and anything else you can think of. At the end of your performance, King Radicchio gives an approving croak and jumps into the water, followed by his entourage. Hurdle breathes a sigh of relief. — [Gain 2xT experience each, where T is the number of unique traits among your party.]
- if T>[Cx2] : Hurdle is moved to tears by your performance and grants you a special blessing. — [Additionally, add a plus1 sticker to one lumber, metal, or hide loot card (the card gives one extra resource when resolved).]

**B.** Fried toad legs are an uncommon delicacy this far north... time for some regicide.
- It's time you joined the long and noble tradition of actor-assassins. The king's court flees in terror as the tyrant is brought low. Hurdle screams in protest, but soon realizes the opportunity in front of him and seizes his moment. "Long live King Hurdle!" the usurper shouts, gleefully swinging his walking stick at the fleeing amphibians. "Hurdle is your ruler now!"

You dine together on the toad legs, with a toast to King Hurdle's health. — [scenarioCondition ward]

### SR-38 (summer-road)

Just down that crevasse. Screaming like crazy," the mining camp foreman says. "I'm not sending my folks down here. I'll leave it to you to put it down."

You climb down the ridge and sure enough, protruding from a recent rockslide is the limp arm of an Unfettered.

"APPROACH CLOSER SO I MAY ELIMINATE YOU!" The arm swings uselessly with its interior mechanics exposed. "PUT YOURSELF WITHIN RANGE OF MY POWER-FLAIL AND TASTE MY STEEL." You don't know how long this thing's been down here, but it's clearly lost it. You brush aside the larger rocks and find its entire lower half has been crumpled by the rockslide.

"I'VE GOT YOU NOW! CRUSHING LEAP!" ... The machine does not move.

You were sent to eliminate the threat and cash in on the scrap, but there may be an opportunity here. It could be a valuable asset if you can reason with it. That said, it would need a significant overhaul to get it back to operational.

**A.** This angry machine is worth more as scrap than as a pet project. Deactivate and salvage it.
- It doesn't take long to strip down the Unfettered for parts. The foreman is thankful for your help and they're able to get back to work quickly. — [collectiveResource 5, metal]

**B.** Try to salvage the machine without deactivating it.
- You drag the machine back to Frosthaven. It spends the whole trip launching impotent threats.

"I WILL FILL YOUR BOOTS WITH BLOOD!"

With some significant repairs you should be able to get it back to working order. Back in town you leave it with the capable Quatryl inventor, Pinter Droman, and hope for the best. — [event summer-outpost, SO-54; drawAnotherEvent summer-road]

### SR-39 (summer-road)

You've been waiting for today for a long time. She must have assumed you'd forgotten, but someone in your line of work needs to have a long memory. Not a chance you'd let this opportunity slip through your fingers.

You spent weeks scouting and finally identified the perfect location for an ambush. This road takes a sharp curve around a massive tree surrounded by tall grass, providing the perfect cover. You aren't sure exactly when she'll show up, but after hours of hiding in the foliage, you hear a pair of footsteps. You ready yourself.

"What are we doing way out here?" a woman demands. "I have important things to do back in-" You leap onto the path and shout "SURPRISE!" Mayor Satha's hand darts for her sword, then relaxes. A scowl flashes across her face, followed by a smile.

"What is this?!" She laughs. "How did you remember today is my birthday?"

**A.** Bring Satha back to Frosthaven and throw a big party.
- Satha is redder than a Valrath when you announce to the entire outpost that it's her birthday. Cheers erupt, along with chants calling for a party.

You recall a guard who grew up with Satha telling stories about how, as a child, she would go crazy for Chocolate Savvas Lavaflow Cake. It takes a fair amount of bribery, but you finally convince a cook to make one. He's not much of a baker, but he did alright. When you present the cake at the height of the party, Satha's eyes go wide. "I... where... who made this?! We can make cake like this in Frosthaven!?" — [loseCollectiveGold 10; prosperity 1]

**B.** Take her on an adventure through the wilderness.
- You insist Satha stays inside the walls of Frosthaven too much, and needs a taste of adventure every once in a while. Over the next few days, you surf river rapids on sheets of ice, capture a polar bear and ride it through the mountains, and go spear-fishing for piranha pigs. You make a roaring camp fire every night, tend to the injuries sustained from the day's escapades, and trade stories of epic battles and close calls.

"This has been a great birthday. But I've got an outpost to run, and I think you have a mission you need to get back to?" Despite scrapes and bruises, you all part ways refreshed, ready to tackle whatever challenge may come. — [scenarioDamage 1; morale 3]

### SR-40 (summer-road)

As your group is gathering around a warm campfire, a lonely Orchid emerges from the woods. His weathered face tells you that he has probably spent the majority of his life here in the north. You offer him a seat. He looks you over with a sharp eye, then accepts.

After a while of sitting in silence, he speaks. "During my lifetime, I have seen many things and pondered even more. One matter occupying me lately has been the survival of Frosthaven.

"Based on what you've seen of the outpost, what is the best course of action to guarantee its survival: the strongest individuals contributing many resources, or everyone offering a small amount?"

**A.** The strong should contribute enough to provide for the weak.
- You tell him the strong will provide enough, and he gives you a curious look. "Interesting choice, my friends. Many have given that answer in the past, but few were good for their word when the time came to slide their coin across the table. Why don't you prove to me how noble you are? And if you're true to your conviction, I'll contribute too." — [Choose one character now. At the end of the next scenario, if no other character collected any loot tokens, the chosen character draws one additional loot card for each loot token they collected during the scenario.]

**B.** Everyone offering a small amount will lead to a strong community.
- You tell him a small contribution from everyone will suffice, and a smile creeps across his face. "I like your way of thinking, friends. In my experience, equal contributions from everyone creates a community that can survive even the harshest of winters... usually. If you are all contributing, so am I." — [At the end of the next scenario, if all characters collected the same number of loot tokens, all characters draw one additional loot card for each loot token they collected during the scenario.]

### SR-41 (summer-road)

You're wandering along the coast when you see a young Lurker gazing at the ocean, swaying left and right with raised claws. A few steps later you faintly hear rhythmic clicking and clacking accompanying its "dance."

As you approach, a stabbing pain penetrates your mind, as a sense of urgency and panic overcomes you. Images of an icy peninsula fill your thoughts. The pain forces you to your knees as you grasp your head and let out a groan.

Upon making the noise, you feel the Lurker's surprise, but it does not stop its dance. You can't tell which emotions are yours and which are the Lurker's.

**A.** Attempt to communicate with the Lurker.
- si traits lurker : You manage to get through to the small crustacean, who, in his excitement, was unable to control his psychic link to you. Though communicating is tricky, you gather that he wants you to go to the frozen peninsula. — [unlockScenario 131]
- si otherwise : You attempt to communicate with the Lurker but can't seem to get through to him. The torrent of images and feelings drains you. — [discardOne; outcome B]

**B.** Knock the little Lurker out to stop the pain.
- The small crustacean doesn't put up a fight. You knock it out with a single blow and manage to stumble away with nothing but a headache. You can't get the images out of your head. Back in Frosthaven, you study the maps of the northern coast and discover where the Lurker may have come from. — [unlockScenario 131]

### SR-42 (summer-road)

The roads outside Frosthaven are no place for a child, which is why you do a double take when you see a teenage girl walking toward you. "Hello!" she calls out, with an adolescent mix of confidence and uncertainty.

After a friendly greeting, you ask what she's doing way out here. "I'm looking for pets." she explains. "Not like, dogs, or anything. Ever since the stables opened, the stablemaster has a reward out for anyone who can bring her the coolest new creatures. I've been out here for a while and caught a bunch so far!"

"Say..." Her face lights up. "Have you caught any pets yet? Maybe you'd want to trade?"

**A.** Sure, why not. Trade one of your pets for different pet.
- "Sweet! I don't have one of these yet. Here, I've got a few of these; why don't I give you one?" She is beaming, examining her new pet. "I'm going to stay out here looking. There are a lot of animals out there-I've gotta catch them if I can." — [Return one of the pet cards from the Stables to the locked pet deck, then draw one card randomly from locked pet cards 1-10 and add it to the Stables (or redraw if the card drawn is the card returned).]

**B.** You don't have any pets you want to trade, but maybe she'd be willing to trade for something else?
- si loseCollectiveGold 30 : "I get it. I've grown attached to some of my pets, too. I guess I could sell one to you instead of the stablemaster. The extra money will really help my parents." — [Draw one card randomly from locked pet cards 1-10 and add it to the Stables. This can exceed its capacity.]
- si otherwise : "It's okay, I can probably get a better rate from the stablemaster anyway. Good luck out here!" — [noEffect]

### SR-43 (summer-road)

The Keepers from Frosthaven's Temple of the Great Oak are blessed and wise. Which is why you're surprised to come across a group of Keepers, by themselves, this far away from the protective walls of Frosthaven. They are tending to a small sapling when you startle them with your approach.

"As is tradition with the founding of any new settlement, an acorn from the original Great Oak was planted in Frosthaven. That tree is strong and healthy, but Frosthaven is a dangerous place. If the Oak were to be destroyed in an attack, we'd be left without its protection while the pass is frozen over."

"It's unorthodox, but we planted this sapling out here in the wilderness in case we ever need it. We're trying to build it some protection from the elements-would you be willing to contribute?"

**A.** Donate resources to the Keepers to protect the sapling.
- si loseCollectiveResourceType 3, material_resources : The Keepers are overjoyed. They whisk away the materials and build a barrier around the small tree to better protect it from the elements.

"Please be discreet. Publicly, we must project confidence the Oak will protect us all. It would not be good if the ‘outposters knew we were concerned." — [prosperity 1; scenarioCondition bless:2]
- si otherwise : [outcome B]

**B.** These resources would be better utilized protecting the Oak from getting destroyed in the first place.
- The Keepers are not amused. As you finish stammering through a pathetic justification about how these resources will help keep outposters happy and productive, you realize your excuse sounded much better in your head. The Keepers turn and walk away without a word.

You make a mental note to put on a big show of donating some resources to Frosthaven when you get back, hoping the Keepers will see you. — [loseMorale 1; loseCollectiveResourceType 1, material_resources; scenarioCondition curse:2]

### SR-44 (summer-road)

The smell of hot ash drifts over the landscape. You follow it to the source and see a blackened clearing formed around a still-smoking metal pillar. The pillar glows with a dark-blue pulsing energy.

You've heard stories of Unfettered repeaters: devices designed to pump additional power to nearby automatons. The original settlers supposedly had to clear away several to make room for Frosthaven in the first place, with many dying in the process. If this really is one it's malfunctioned badly, burning away the nearby vegetation.

**A.** Attempt to activate the device.
- si traits educated, quatryl, unfettered : Just approaching the device makes you feel wild with power. The sigils carved into it aren't magic-it's simply science taken to the extreme. A component looks to be bent, and with a bit of force, you twist it the right way. The repeater thrums harmonically and a blue glow lingers across your body even after you've stepped away. — [All characters may play one additional card on the first round of the scenario from their pool (not from their hand) for its top or bottom action. The cards played this way are returned to their pool at the end of their turn.]
- si otherwise : The machine is too complex to operate, and the discordant pulses make you feel sick. You back away and leave it alone. — [noEffect]

**B.** Break down the machine before it does more harm.
- si traits arcane : You approach the machine and feel its power pushing against you-it seems to understand your intent, lashing out at you with waves of energy. You deflect the waves as you step closer, and with a final touch, unseat a metal component at the center of the machine. — [collectiveResource 3, metal]
- si otherwise : You approach the machine, waves of burning energy buffeting your face. You push forward and deal a devastating blow that knocks the machine offline. — [scenarioDamage 2; collectiveResource 3, metal]

### SR-45 (summer-road)

Come out and fight, fleshy cowards! The echoing call to battle reverberates around the ravine. "I can feel you out there. Challenge me!"

You see a young Savvas standing in the middle of the road. It hasn't yet earned an energy core in its chest.

"Just because I haven't mastered an element yet doesn't mean I can't take you down! Ijust haven't had the opportunity to engage in enough battle-you'll serve my ends nicely."

While it may not be trained, this could be a perfect candidate to join the Frostguard-a Savvas, even one so young, possesses incredible power. You can't help butask.

"Join your little dance troupe?" It snickers. "Sure... if you beat me in battle."

**A.** Teach it manners through force.
- The Savvas is quick, you have to give it that. You deflect many of its blows, dodge the others, and finally bring it down. You offer it a hand back up from its defeat. It begrudgingly honors its part of the bargain and goes to train with the Frostguard. — [soldier 1; discard 2; townGuardDeckCard fh-tg-add-plus20-soldier]

**B.** Encourage it to join without combat.
- si traits intimidating, persuasive, savvas : You extoll the virtues of the Frostguard, the honor it conveys, and the respect it commands. It doesn't seem swayed, and it remains more interested in living up to Savvas ideals. You mention the frequency of attacks on Frosthaven, though, and its eyes light up: this could be an opportunity for real-life training. It agrees on the spot. — [soldier 1; townGuardDeckCard fh-tg-add-plus20-soldier]
- si otherwise : It refuses to join the Frostguard, and eventually you leave it to its training. Better off without someone like that in the guard anyway. — [noEffect]

### SR-46 (summer-road)

Heading toward your destination you see an old woman with a cord of dried vegetables hanging around her neck. She's digging in a stepped garden, carved level-by-level into the mountainside. Many of the plants have eye-catching colors and a ripeness to them begging to be eaten immediately.

The woman looks tired and watches you with a solemn curiosity as you approach. You try to strike up a conversation but she doesn't seem willing to speak. Ready to move on, you ask if you can take one of the magnificent fruits, but she frowns, pointing at the trowel. It looks like she wants you to work for it.

**A.** Offer to work for a sampling of the beautiful fruits.
- You toil in the dirt, pumping water from a nearby well and hauling it between each of the levels of the stepped garden. It's a true surprise this woman can do it herself, but after you've exhausted the list of chores she silently gestures at the plants and lets you take your pick.

The fruits live up to their appearance. — [collectiveResourceType 2, herb-resource; scenarioCondition bless]

**B.** Offer to work for her secret to growing such a bountiful harvest.
- You spend hours smashing rocks with a sledgehammer to make the rough soil suitable for the next plantings, then it's carefully removing frosted berries from the vineyard to be crushed into icewine. When you've exhausted the list of chores she holds up her end of the bargain. Out from her pocket comes a small satchel of yellow dust, which she silently hands over to you.

She pantomimes sprinkling it over crops. Seems to be easy enough. — [Resolve the building operation of the Garden immediately (in addition to its normal resolution in the building operation step).]

### SR-47 (summer-road)

Venturing into the mouth of a suspicious-looking cave has brought you to a hidden tomb featuring a sarcophagus carved directly into the cave itself. After a few hearty shoves the lid collapses to the ground, revealing a three-armed skeleton in rotting silk finery. Before you have a chance to investigate, it shoots upright, locking its gaze on you.

"Each slumber feels shorter than the last; surely it's been less than a decade?" You detect a hint of scorn in its voice as it looks at you. "I expect you are here for the knowledge of my people." Gnarled bone fingers crack as they heft a tome to the rim of the coffin. "Bound in moss and inked in the blood of my kind."

"Use it wisely. My people were great once. We stood with mankind, arm in arm in arm." Its words grow shallower, as though whatever magic reanimated it is fading. "Then your betrayal. Someday soon, you too will fall to your betters, lost to guarding ruins whose purpose you cannot recall..."

The skeleton collapses motionlessly into the coffin, exuding a purple cloud of foul-smelling magic.

**A.** Attempt to use the book on him as a test subject.
- si traits arcane, educated : While the text is concerningly archaic, you find what you believe to be a reanimation spell. A purple cloud fills the skeleton's chest and it rises again. For as long as the magic lasts it recounts stories of its time, and when it sets its head down for eternal rest you feel better connected to the past. — [experience 10; sectionWeek 142.1; removeEvent winter-road, WR-45]
- si otherwise : You try to cast a reanimation spell. The first step seems to suggest the body will need to be filled with blood, but halfway through the incantation something goes horribly wrong-the sarcophagus overflows with red ichor, splashing out across the floor of the cave. You make a hasty exit. — [sectionWeek 142.1; removeEvent winter-road, WR-45]

**B.** Seal the sarcophagus back up and let him rest.
- You lift the sarcophagus lid back onto the skeleton's resting place and a calm falls over the room. Carvings in the walls of the room, obscured by dust, tell the tale of a great king and leader laid to rest. You don't know who would notice, but you take a moment to brush off the cobwebs and leave the tomb better than you found it. It would be nice to be honored this way someday. — [morale 1; sectionWeek 142.1; removeEvent winter-road, WR-45]

### SR-48 (summer-road)

The spot Eddica the Librarian marked out for you was certainly easy to find: you just had to make your way toward the ominous column of smoke and ash billowing out of the top of the hillside. The hike up was treacherous and the snow underfoot frequently crumbled away to dark pits you'd prefer not to explore. Cresting the lip of the caldera reveals a single pillar with a stone dome on top. A pool of lava swirls around the pillar and gives off a brazen heat.

You approach the dome to lift the heavy covering and the boiling rock recedes to allow you passage. Underneath is a tome covered in a beautifully-sculpted cover-the piece looks like a work of art. Images of the elements are carved into the rough Kivak leather as a ring of familiar circles, and ornate citrine studs bind it together. It is warm, and inviting, and impossibly light. It is breathtaking. This is the Tome of the Elements.

**A.** Open the tome to learn its secrets.
- si traits arcane : You unlatch the tome and feel the thrum of power within it. It burns, it trembles, it screams in a conflicting storm of energy. You attune yourself to its contents and feel it swell through you. — [Start the next scenario with all elements in the strong column.; sectionWeek 44.4; removeEvent winter-road, WR-46]
- si otherwise : From the instant you break open the binding, the elemental energy of the tome swells through your being, ripping through your insides indiscriminately. You feel a gust of wind travel under your skin, you feel the searing intensity of the sun. Every nerve, every piece of you fills with the terrifying churn of power. And then-as quickly as it began-it stops, leaving you to catch your breath in short gasps. — [scenarioCondition brittle; scenarioDamage 3; sectionWeek 44.4; removeEvent winter-road, WR-46]

**B.** Bring the book back to Eddica for her informed review.
- You remember Eddica's warning and quickly stow the book in your satchel without opening it. She'll be in a better position to unlock the power within. — [sectionWeek 44.4; removeEvent winter-road, WR-46]

### SR-49 (summer-road)

You're in the region Eddica the Librarian suggested would contain the Tome of Time, but a search has turned up nothing. Heavy snowfall forces you to take shelter in a dry cave for a few hours. To your surprise you spot a small handle carefully hidden in the rock wall. With a bit of force you're able to pull open a hidden compartment containing a single object: a heavy tome with a delicate, sand-filled hourglass embedded in the cover. Two stiff metal latches hold the book shut, but if you tilt the cover just right the sand in the hourglass begins to run. So long as it's flowing, the latches release easily. You hastily flip through the pages: it looks like this is in fact the tome Eddica the librarian is looking for!

The diagrams clearly lay out the hand positions and stances to take in casting, and the words are written in several languages, making it easy to translate. If you managed to invoke it, the spell looks like it could give some benefit in the battle you're about to head into.

**A.** Attempt to cast a spell from the book.
- si traits arcane, educated : You follow the relatively straightforward directions and pronounce the incantation with ease. The book grows hot to the touch and the ink from the pages fades away. You feel an uncomfortable bubble pass through you, like time itself rippling through your torso. Seems like it worked? — [At the end of the first round of the next scenario, all characters may return up to two card from their discard pile to their hand.; sectionWeek 181.1; removeEvent winter-road, WR-47]
- si otherwise : The pages look simple enough, but there's some nuance that just doesn't make sense. A flash of light erupts throughout the cave and you feel queasy. — [scenarioCondition poison; outcome B]

**B.** Bring the book back to Eddica for her informed review.
- This looks beyond your pay grade. You place it carefully into your pack to bring back to Eddica the librarian. She'll know what to do with it. — [sectionWeek 181.1; removeEvent winter-road, WR-47]

### SR-50 (summer-road)

Here, a few hundred paces off the side of the main trail, is a communal oasis used by travelers and animals alike. A natural, warm, artesian spring trickles down into a basin carved into the mountainside. A few jugs nearby hold soap for those looking to wash clothes, and the unused water drains to a group of lush-looking plants.

Sparkling at the bottom of the basin, just out of reach, are coins superstitiously tossed into the water by passers-by
to grant good luck. You wash up and refill your canteens forthe journey ahead, but can't help eyeing the coinage.

**A.** Toss in a few coins of your own for good luck.
- There's no harm in partaking in a local custom. You toss in a little bit of what you've acquired in your travels. If nothing else it'll go to the maintenance of a positive part of the environment. A rustling in the undergrowth reveals an old Orchid stepping up to get a drink, and you hurry on your way avoid further delay. — [loseCollectiveGold 5; scenarioCondition bless]

**B.** Gather the coins from the basin. You'll put them to better use.
- You splash into the warm water and scoop up a few handfuls of coins. Before you have a chance to sift through them all an old Orchid emerges from the undergrowth, stamping his cane and looking very upset with your transgression. You hurry on your way, a bit richer for the trouble. — [collectiveGold 10; scenarioCondition curse; Select an entry to read from an available Ancient Coin loot card. If it provides only gold, do not gain it.]

### SR-51 (summer-road)

"Hello, my subjects: you have discovered me!" An Aesther in ornate flowing garb blocks your path, his cloak pulsating and rippling to an unheard beat, arms outstretched in greeting. "Witness the divine!" He bows deeply, but when he realizes you haven't returned the favor he snaps back to standing, confused. "Are you not followers of Tholos? Oh wow, this is embarrassing."

He drops any pretense of divinity, addressing you plainly. "Sorry, normally when people come through here they're looking for Tholos, Granter of Favors. And judging by the looks on your faces, you're... not?" He uncorks a stopper from a canteen hidden behind a bush. "Ah well, I'm sure you'll be followers someday."

**A.** Admit you're in the midst of your Hall of Revelry trials and request assistance.
- "Ah, you are here to seek my sage counsel?" He claps his hands in excitement. "Now, let us focus, as the Aesthers do, on the matter of our need." He closes his eyes, humming a discordant note. His skin sparkles in a rainbow of color, the deep blue fading to purples and reds that swirl through his being.

"Now, perhaps our meeting will help clear the blocked trial you are experiencing. I wish you the best. Until we meet again." He ushers you away and returns to his meditation. — [One player may discard their current trial, treating it as though it was completed.]

**B.** Press him to explain his supposed divinity.
- "Fact is, all Aesthers have a focus of some sort. Something that gave them the will to pull themselves from the infinite multiverse and coalesce back into a single form. For some it was vengeance, or love, or... I dunno, pursuit of knowledge or something. I didn't have anything like that before I became an Aesther. I drank, I enjoyed life. I worked a bit, but not too much. Then this happened to me." He holds his arms out, showing his translucent form.

"But I realized that wanting to enjoy life-to have a good time-is enough of a focus to piece me back together. And if people need someone to worship, might as well be me, right? Better than someone who's going to lead them to destruction, I'd say." He takes another swig from the canteen, then looks suddenly concerned. "I'd appreciate it if we kept this between us. How's a bribe sound?" — [randomItemBlueprint]

### SR-52 (summer-road)

You are walking through a grove of trees when an oddly familiar figure beckons you over. As you approach the stranger, the light of the waning sun falls on their face. Your eyes widen with shock. They are... you.

"Okay, ironically I don't have the time to answer all the questions that I know you want to ask me right now. Listen carefully..." The other you presses an amulet into your hand.

"There are two instabilities-fractures in temporal space. The amulet will guide you to them. Use it to siphon off the energy and close the fractures." You pull back from this other you, amulet now in hand. As you do, your double starts to fade.

"No! I didn't get a chance to warn you about-" They disappear.

You glance down at the amulet they left you. It's constructed of a metal you've never seen before, with two crystals on its face. It looks like it could be very valuable.

**A.** Sell the amulet back at Frosthaven. Only a fool messes with time.
- You tuck the amulet deep into your pack and do your best to forget about its energy pulling on you. You make a mental note to get rid of it as soon as you return to Frosthaven. — [sectionWeek 56.4]

**B.** Follow the pull of the amulet to a distant location.
- You close your eyes. The amulet reaches into your mind and draws you to a singular place. It's a giant field of ice, ancient and pulsing with power. You can feel where you're destined to go like a tickle in the back of your brain. The amulet can take you there whenever you are ready.

You sigh. As if you didn't have enough to do already, it looks like now you've got to heal the fabric of time itself. — [unlockScenario 124; You may attempt this scenario immediately.]

## winter-outpost

### WO-01 (winter-outpost)

It's a rare sunny afternoon in Frosthaven, and you find yourself spending it down at the docks. Supposedly you're replenishing food supplies, through organized ice-fishing, for the good of the town, but most of those present are here for the company and laughter as you swap stories. It's been more than an hour since anyone pulled something from the water, but no one seems to mind.

You're chatting with a neighbor when you hear grunting further down the platform-someone must have something massive on the line. Between the thrashing eddies in the water you can just spot a claw-that's no fish, it's a Lurker!

**A.** Cut the line.
- You deftly cut the fishing line, pulling the fisherman back from the water's edge. You shout up to the guard who sounds the alarm. — [outpostAttack -5]

**B.** Help pull!
- si traits strong : You grab hold of the line and dig your heels into the ice. With a tremendous heave you pull the startled Lurker onto land. — [outpostAttack -10]
- si otherwise : You tug at the line ineffectually, then watch in horror as the fisherman is dragged under the water. The crowd screams and runs for cover. — [loseMorale 1]

**Résolution.**

### WO-02 (winter-outpost)

Frosthaven at night in the winter verges on peaceful-the blanket of snow provides a quiet reminder to bundle up indoors, and sound barely carries from house to house. Tonight is an exception, though: dull thuds, coming from somewhere far off, rock the walls.

You meet at the wall and see an Algox raiding party just outside arrow-range, circled around a leader hollering into the night air. Each call is met with the remainder smashing their fists against the snow, sending ripples of vibration through the town.

The calls reach a fever pitch, and the thumping increases in frequency. Tonight will not be peaceful, and many in the outpost won't see the sunrise.

**A.** Start your own chant on the battlements.
- You grab a bullhorn and organize a show of force to dishearten your attackers. — [outpostAttack -5]
- si traits persuasive : You rally the troops into the guard towers along the wall, whipping them into a frenzy of noise. — [additionally morale 1]

**B.** Raise the alarm and secure the wall.
- si moraleGT 10 : Frosthaven won't be intimidated. You work as a team to drive back the Algox, who crumble in the face of the well-organized defense. — [outpostAttack -10]
- si otherwise : Guards abandon their posts in the face of the terrifying display. The attack floods over the wall, and the stores are pillaged before you can beat them back. — [loseCollectiveResourceAny 2]

**Résolution.**

### WO-03 (winter-outpost)

You're enjoying a stiff drink when a fly drops into the liquid with a light "plunk." You fish out the suicidal bug and are about to flick it to the floor when it musters the nerve to sting you, resulting in a reflexive slap.

The injection point leaves a spiderweb of black ink tracing down your veins. The bug itself is no bug at all-it's a minuscule clockwork machine with a long brass stinger hanging off the end. You turn to share your discovery and are horrified to see tiny brass dots pinging against the window-it's an attack!

Outside the glass, you can see a glittering cloud of metal against the snowfall, descending on Frosthaven.

Whatever it injected you with has left your arm as dead weight, unable to draw your weapon.

**A.** Seal the door.
- You use the last of the strength in your limp arm to seal the door, slumping to the ground. It seems like the populace outside is getting a stronger dose from the swarm's repeat injections. You wait for the insects to settle into the snow before you charge out and join the defense. — [outpostAttack -10; loseMorale 1]

**B.** Charge outside to warn the town.
- You burst out the door, hollering and screaming. It gives the town guard a split-moment's notice to ring the alarm bell, saving countless citizens who rush inside. — [outpostTarget -3; scenarioDamage 1]

**Résolution.**

### WO-04 (winter-outpost)

Frosthaven's no stranger to snow, but as dawn breaks, even the long-time veterans of the north utter cries of surprise. An overnight storm has covered the town in a blanket of snow that rises halfway up most of the doors in town. You grumble at first as you dig to clear the longhouse door and get on with your day, but the snow muffles every sound in a way you find soothing, and it isn't long before you and the other inhabitants are free. You breathe a sigh of relief.

And then the attack bells sound.

An Algox warband approaches the town at speed, using their natural abilities to bound across the deep snow without slowing. The guards on duty scramble to assume battle positions, but when you glance toward the barracks your spirits sink; the gates are still half-buried. You see the massive doors bulge as the guards within push desperately, trying to swing them open against the piled snow. They're making progress, but you can tell they won't make it to the gate towers in time.

**A.** Join the fight at the outpost's main gate. You might be the only reinforcements those defenders get today.
- You wade through the snow and up to the gatehouse just in time to join the fight. There aren't many of you to hold the town against a faster enemy, but the guards in the tower perk up to see they're not alone. — [morale 2]

**B.** Dig out the barracks gates and get the other guards into the action.
- You make your way to the barracks and dig furiously as you hear the sounds of battle behind you. With one last cry of "SHOVE!" the guards burst forth and form up. You see flames as you approach the action, but your larger force makes a tighter perimeter around the places that matter most. — [outpostTarget -3; Wreck 1 odd-numbered building of your choice.]

**Résolution.**

### WO-05 (winter-outpost)

It started with discordant clanging-metal crashing against metal. Then came the abrupt twangs of taut wire being strummed, followed by the cacophonous wailing produced from deep within the robots surrounding the outpost. From sundown to sunup-and that's a long period in the heart of winter-the machines blare their unquiet concert from just outside the city walls.

It has been five days. Five days of constant noise, of eardrums that ring throughout the day, of irritable townsfolk trying to survive on the sort of non-sleep new parents know too well. Enough is enough.

**A.** Lead a group to sabotage the machines at daybreak, when they turn off.
- You sneak up on the hellish band of noisemakers just as they turn off for the morning, dormant in the snow. You make quick work of dismantling the strings, drums, and rattles that have been tormenting the city. Unfortunately, before you can deactivate the last of them, they stir and charge the front gate. — [outpostTarget -2]

**B.** Lead a group to sabotage the machines at nightfall, when they turn on.
- The discordant noise is even more penetrating and disorienting at close range. You manage to sneak up to the metallic music machines and disable many of them, but while you mount a frontal attack they counterpunch past the gates of Frosthaven. — [outpostAttack -10]

**Résolution.**

### WO-06 (winter-outpost)

You're on your guard shift on the harbor wall when some commotion from below catches your attention.

"We're the ones risking our lives day-in, day-out for Frosthaven! It's time we got some recognition!"

You see a young guard standing on a radish crate inside the barracks yard. He's drawing a crowd of other guards.

"Why should the town's protectors go hungry? Maybe instead of rationing our meals, the rest of town should ration THEIRS!"

A few meager cheers rise from the gathering. The speaker notices you watching from across the yard and shouts to you. "Join us! I say we march down to 'Mayor Satha' and tell her that from now on, guards eat first!"

**A.** It's about time you got some perks! Join him in leading the crowd.
- You march to the center of Frosthaven, but some of the guards start shoving citizens and spark a full-blown riot.
- si traits chaotic : [outpostAttack 10]
- si otherwise : [outpostAttack 5]
- si moraleLT 7 : The citizens take the opportunity to let off some steam as well. — [additionally outpostTarget 2]

**B.** Try to talk him down.
- You voice your displeasure, describing the sacrifices and hard work of every soul in Frosthaven, not just the guards. Seeing you're not on his side, the rabble-rouser quickly redirects the crowd's attention, whipping them into a frenzy that sparks a riot. — [outpostAttack 10]
- si moraleGT 10 : Most of the militia are happy enough, and they'd rather suffer through rationed meals than get on your bad side; they stand down before things get violent. — [additionally outpostTarget -3]

**Résolution.**

### WO-07 (winter-outpost)

The Lurkers are unusually agitated today, skittering about manically on the docks, overturning crates and opening barrels. They move with purpose and their chittering is growing more frantic, but they're not attacking.

You notice an Inox child in the courtyard playing with what you assume is a large doll-until you see its claws. The boy seems to be in no danger as he waves a stick at a baby Lurker with a bright green-and-red shell.

"This is Bumpy," the Inox boy proclaims proudly as you approach. "I found him, and we are friends."

The chittering from the docks grows louder, and Bumpy suddenly loses interest in the boy's stick, turning toward the docks and emitting a loud, high-pitched whine.

The chittering stops. For a moment all is silent except for Bumpy's call. Then, from beyond the wall, a voice echoes the noise. Then another. And another. Soon the keening is a cacophony, and the surprised shouts of the guards tell you the Lurkers have turned toward town.

It seems they found what they're looking for.

**A.** Grab Bumpy and toss it to the attacking Lurkers.
- The boy protests as you yank Bumpy away and sprint to the gate. The Lurker makes a beautiful green-and-red arc as you heave it over the wall, and some of the attackers peel away to whisk the baby back underwater. — [outpostTarget -3]

**B.** Shoo the Inox boy inside and get ready for the fight.
- You ensure the Inox boy makes it safely inside. You make it to the gate just in time to see the swarm of Lurkers burst through. — [Gain disadvantage on the first target.]

**Résolution.**

### WO-08 (winter-outpost)

You're halfway through your polar bear burger when the alarm bell tolls. "Algox to the west!" a guard shouts. With a wistful look at the rest of your lunch, you grab your gear and rush toward the wall.

You don't make it twenty steps when the alarm bell tolls again. Strange-they're only supposed to ring it once per attack. A call of "Algox to the east!" rings over the outpost.

Wait a minute. Weren't they coming from the west? They couldn't have circled around that fast. The guards are clearly as confused as you are, but a frantic shout from the guard tower clears it up: "Algox to the east-and the west!"

Oh. Oh no.

**A.** Stay together and fend off one of the two attacks.
- You stay together and head to repel one of the two attacks. With your whole party as a single force you fend off the Algox raiders without much trouble. Those defending against the other side of the outpost, however, were not so effective. That side of the outpost takes heavy damage. — [outpostTarget -4; During the below threat, choose one side of Frosthaven and target buildings closest to the wall on that side (players break ties). This threat wrecks all damaged buildings.]

**B.** Split up and support defensive efforts on both sides of the town.
- The Algox raiders split their attack, and, as much as you don't like to admit it, the only way through this appears to be to split up your defenses. — [During the below threat, target buildings closest to the wall (players break ties). For each target, alternate which side of Frosthaven is attacked.]

**Résolution.**

### WO-09 (winter-outpost)

"Friends of yours?" Mayor Satha asks flatly as the alarm bell rings behind you. You're all standing on Frosthaven's wall, looking out on a warband of Algox. They look like Icespeakers, though not any clan you're familiar with.

"That force is too big to repel at the wall," Satha observes, coldly calculating the odds. "If they attack us all at once, we'll be overwhelmed. I'll have to take a force out and thin their numbers, but..." She pauses. "The losses will be heavy."

Pinter Droman speaks up from the other side of Satha. "Ahem, if I may... Perhaps we can scare them off. I've been preparing some festive bombs for a town celebration. It was meant to be a surprise, but..." He shrugs.

"At any rate, these bombs do no harm, but they do explode in an array of colored lights," the tinkerer says, getting excited. "Perhaps if we use the bombs, it will frighten the monsters away!"

"I don't want to bet our lives on a cheap trick," Satha responds. "If that doesn't work, we'll miss our chance to gain the advantage." She turns to you. "You've dealt with other Icespeakers. Do you think they'll buy it?"

**A.** Join Satha and attack the Algox beyond the wall.
- You explain that Icespeakers are used to fighting priests so they aren't likely to spook at the sight of colored lights. Satha nods. "Alright, then we take the fight to them. This will be dangerous, but I think it'll work. We'll have to move fast, but we should be able to knock some out before they even reach our walls." — [outpostTarget -1]

**B.** Use the fireworks.
- You grab an armful of bombs and pass them out as Pinter rubs his hands gleefully. The guards cheer as the Algox charge panics and breaks under the sudden rain of colorful explosions. Soon, though, the Icespeakers realize the bombs are toothless, and rally for a vicious charge at the wall. — [morale 1]

**Résolution.**

### WO-10 (winter-outpost)

You step down into The Crater, Frosthaven's burned-out drinking spot, for an evening's relaxation. Hopes of a quiet evening are ruined by Xain, a local who is always "temporarily" down on his luck, walking off dejected from one of the tables. As soon as he spots you he brightens up and straightens himself out.

"Hey! Friends! Just the folks I was looking to see. This is perfect timing-incredible timing-I've got something you're going to want to hear." You doubt it, but Xain nods emphatically.

"I've got a new business opportunity. I've worked it out with a friend of mine-and this is real hush-hush-but Lurkers are apparently crazy about polar bear meat. I've got a supply chain lined up like you wouldn't believe: cash goes to the Algox, they get me the bear-meat, then I sell those juicy steaks to the Lurkers for valuable trinkets from the ocean floor." He pauses to let the brilliance sink in.

"So, the problem is I need to front-load a bit of the funding here. The more money, the more steaks. I'm guaranteeing massive returns on your investment. Whaddaya say?"

**A.** Support Xain and invest in the scheme.
- si loseCollectiveGold 25 : Xain's eyes widen, but he quickly gets it under control. "Perfect, that's exactly how much I need to float the first shipment. I'll find you next week to give you your share of the proceeds!" — [sectionOrWeek 68.1, 131.1]
- si loseCollectiveGold 15 : That is precisely how much I need to float the first shipment! I'll find you next week to give you your share of the proceeds, you won't regret this! — [sectionOrWeek 155.2, 158.3]
- si otherwise : [outcome B]

**B.** Try to convince Xain to make you a partner without a monetary investment.
- si traits persuasive, resourceful : You talk up your business acumen and note how your hands-on understanding of both the Algox and the Lurkers make you uniquely suited to being a business partner. Xain looks doubtful, but eventually you bring him around by reminding him that you've got a good enough reputation around Frosthaven to convince some other people to invest-so long as he gives you a cut. — [sectionOrWeek 155.2, 158.3]
- si otherwise : Xain shakes his head, "There are plenty of other people who are willing to be a patron of genius." He spots another group coming through the door. "Hey! Friends! Just the folks I was looking to see!" — [noEffect]

### WO-11 (winter-outpost)

Walking down the main street in Frosthaven, you see a burlap sack full of radishes slumped near the center of the road. You nudge the bag with your boot and find they're hard as ice. Looks like they've been here for some time.

**A.** Leave the radishes, someone will come for them eventually.
- You poke through the radishes and see the weather has kept them nice and cold. Still good, someone will probably come back for them. — [noEffect]

**B.** Take the radishes. It's been long enough.
- You pick up the sack of radishes and clandestinely try to find a buyer for them. No one around town is interested, though, and you're not willing to keep hauling this bag around. You dump the bag back where you found it. Perhaps someone else will have better luck. — [noEffect]

### WO-12 (winter-outpost)

The favored punishment for White Oak guards is to send their laziest for a year-long rotation at Frosthaven. The harsh environment quickly reinforces survival instincts, and the lesson lasts a lifetime. It's a good system: Frosthaven gets highly-trained, capable guards, and the capital gets battle-hardened soldiers when they return. If they return. The numbers haven't been great lately.

On slim occasion, the guards' ranks are supplemented through a different path: not just punishment from the capital or mercenaries earning some quick gold, but a Frosthaven-raised teen now old enough to join in the thick of winter. This young man, Lance, is beaming from ear-to-ear as Satha inducts him into the guard. His mother looks on proudly from the assembled audience.

There is an uneasiness in knowing his likely fate come the next attack, but in this moment, you can't help but feel happiness for him.

**A.** Offer him some gold so he can buy better equipment.
- Lance clearly has a big heart, but the rest of him is pretty scrawny. Looking over Lance's standard-issue equipment, you can see it fits about as well as a Red Guard's armor would fit a Vermling. You call him over, put a few coins in his hand, and tell him to get his gear resized. "Yes sir! Right away sir!" He salutes you clumsily, and marches off. The slightest smile creeps across your face. — [morale 1; soldier 1; loseCollectiveGold 10]

**B.** You have exactly what this kid is going to need. Offer him a piece of your own equipment.
- You approach Lance and congratulate him on his induction. You didn't think his grin could get any bigger, but when you offer him a piece of your battle-hardened equipment, his smile shines brighter than a sun demon. He stammers out a thanks, and promises to defend the outpost with everything he's got. — [morale 2; soldier 1; Lose one collective item, returning it to the available supply.]

### WO-13 (winter-outpost)

"There. Down to the left." The mining camp foreman points your way toward a narrow opening in the rock wall. "Was just some scratches two days ago. Now it's a whole cavern. A miner said it's been growing every day, he figured it was the night crew." He refuses to go any further into the passage. "We don't have a night crew."

You toss a torch into the dark chamber and it casts light on the cavern walls: long, finger-width marks carved out into a full room. In the middle of it a stone pillar looms ominously, seemingly chiseled by claw out of the rock of the mine. This is precisely the sort of issue anyone would happily pay a mercenary to deal with.

So the question is: how much?

**A.** Demand a healthy but not excessive flat fee up-front.
- You've taken enough jobs to know that pricing before knowing the full story means you may leave some money on the table, but at least you never go home hungry. The job turns out to be pretty straightforward: a Night Demon, banished from the plane of eternal night, got trapped underground and clawed itself to the surface, then took refuge in the mine as it drew power from an evil pillar and has been biding its time before unleashing darkness on the town. Standard stuff.

A few minutes later, you've cleared out the problem and have some spending money. — [collectiveGold 20; collectiveResource 3, lumber; removeEvent winter-outpost, WO-14]

**B.** Demand that you're paid based on whatever it is you wind up having to clear out of that room.
- You get the foreman to agree to a rate proportional to whatever horrors you discover in the room. A Night Demon has taken up residence, drawing power from a natural focus point in the mine. It's been harvesting the essence of evil and is pretty upset with your sudden interest in killing it.

The whole ordeal takes just a few minutes, but you'll be digging broken claws out of your skin for days. At least the foreman was happy to turn over some extra coin when he saw the trouble you went to. — [collectiveGold 30; collectiveResource 3, lumber; removeEvent winter-outpost, WO-14]

### WO-14 (winter-outpost)

"There. Down to the left." The mining camp foreman points your way toward a narrow opening in the rock wall. "Was just some scratches two days ago. Now it's a whole cavern. A miner said it's been growing every day, he figured it was the night crew." He refuses to go any further into the passage. "We don't have a night crew."

You toss a torch into the dark chamber and it casts light on the cavern walls: long, finger-width marks carved out into a full room. In the middle of it a stone pillar looms ominously, seemingly chiseled by claw out of the rock of the mine. This is precisely the sort of issue anyone would happily pay a mercenary to deal with.

So the question is: how much?

**A.** Demand a healthy but not excessive flat fee up-front.
- You've taken enough jobs to know that pricing before knowing the full story means you may leave some money on the table, but at least you never go home hungry. Looks like your conservative outlook paid off: it turns out some teenagers have been sneaking in to the mines each night as a sort of prank on the workers. By the time you're done knocking on doors it seems like every teenager in town was in on it, and several hoped it was scary enough to become a permanent hangout free from adult oversight.

You give some admonishment to their parents, and after a few hours you have the thanks of the foreman and some spending money. — [collectiveGold 20; collectiveResource 3, metal; removeEvent winter-outpost, WO-13]

**B.** Demand that you're paid based on whatever it is you wind up having to clear out of that room.
- You get the foreman to agree to a rate proportional to whatever horrors you discover in the room. Frustratingly, it turns out some teenagers have been sneaking in after dark, looking for an alcove to call their own, away from their parents. There isn't a single skull to bash in... at least, not without upsetting some parents.

The foreman happily pays you for tracking down the source of the problem, but not a penny for your fighting skills. — [collectiveGold 5; collectiveResource 1, metal; removeEvent winter-outpost, WO-13]

### WO-15 (winter-outpost)

Harrower Geminates are borne from a schism in the Harrower. That internal conflict manifests itself outwardly as two forms competing for control. Sitting across the table from you is a Harrower who became a Geminate just moments ago under interrogation for murder-half of the being rejected the other half for the crime they committed. A Geminate can be confused for weeks-or even permanently-following a split, and Mayor Satha has requested your assistance in getting a confession. Problem is, they've already confessed... sort of.

The left portion of the Harrower says: "I am the murderer."
The right portion of the Harrower says: "I did not kill him."

You're about to lock them both up when you hear a cough from the corner of the room. An Aesther, translucent except for an odd hunting cap, speaks up.

"Oh, don't mind me. Just observing today. Answer's quite simple. One of them and only one is definitely the murderer. Would it help if I told you at least one of these two are lying?"

**A.** Arrest the left portion of the Harrower.
- You summon the guards to arrest the left portion of the Harrower. The Aesther shakes his head. "No no, if either of them are lying, they both must be lying-otherwise they've both confessed, and we know only one side is at fault. That means the portion that claims they didn't kill him actually did do the dirty deed, and the left portion that claims to be the murderer is actually just confused."

The odd Aesther in the hunting cap disappears a moment later. The guards discuss it among themselves and agree they should actually arrest the right portion of the Harrower. They thank you for your time, even if you didn't crack the case yourself. — [noEffect]

**B.** Arrest the right portion of the Harrower.
- You realize that if one of them is lying, they both must be lying. That means the right portion of the Harrower is the half being rejected for their murderous drives. You summon the guards accordingly.

The Aesther tips his hunting cap approvingly. "Another mystery solved with the help of Detective Elsewhere! I'm sure they'll be more complex in the future. Of course, the real trick will be separating the two, but I'll leave you to it." With that, he steps into a rift and is gone. — [morale 2]

### WO-16 (winter-outpost)

The side gate to town has been left unlatched, and the rigorous procedures around it leave only one conclusion: there's a traitor in your midst. Captain Olmstead has narrowed it down to four guardsmen who were on shift last night. He asks you to interrogate each of them in turn.

The Orchid says, "The Savvas and the human are innocent."
The Valrath says, "It wasn't the Savvas or the Orchid."
The Savvas says, "The Orchid is to blame."
The Human says, "It was either the Savvas or the Valrath."

You're pondering who did it when a glowing portal opens and out steps an Aesther in an unusual hat. He smiles, his translucent skin a swirl of star-stuff. "Quite the conundrum. I should note that just one of them is lying." Before you have a chance to inquire further, he's gone.

Who unlocked the gate?

**Résolution.** Determine who unlocked the gate and say it aloud now, then flip over the card.
- if you said "Valrath" : He hangs his head. "I can't live another day in this place! I got some Algox to agree that if I let them in, they'd destroy the town, and without something left to guard I could return home to White Oak. This isn't a life!"

You learn afterwards that he paid the Savvas a month's wages to cover for him. The Valrath will get his wish: both he and the Savvas are sent back to White Oak for punishment as soon as the pass opens back up.

Curious that the helpful Aesther showed up at just the right time. You wonder if you'll see him again... — [morale 2; experience 10]
- si otherwise : You point to someone and they're clasped in irons. "It wasn't me!" they shout. After a bit more thought, you realize that if the Savvas is lying, everyone else's stories match up, leaving the Valrath as the culprit.

Before you have a chance to correct your mistake, the Valrath breaks down under the weight of his guilt. "Fine! I confess! I don't care if you send me to the Ghost Fortress, it's still better than Frosthaven!"

The guards take him away and make sure the lying Savvas is demoted to kitchen duty for the foreseeable future.

You wonder where that Aesther with the odd hat went off to... — [loseMorale 1]

### WO-17 (winter-outpost)

Creaking into harbor comes a derelict ship with shredded sails. No one answers your hails, and the dockworkers won't board for a superstitious fear of the "Ghost Lurker," an ethereal monster that pillages ships and leaves them to drift into rocky cliffsides. So, then, it's up to you.

The ship itself is totally unoccupied. One of the rowboats is missing, but a ship of this size would need both to safely evacuate the crew. The page in the Captain's log that would detail the last hours of the ship has been torn out, and instead there is a hastily-scrawled note in shaky block letters: "BURN IT." Most unusually, the ship's entire supply of lamp oil has been spilled on the decks.

The cargo manifest shows eight crates of unknown origin being brought to the capital. A look below decks shows just one crate on board, sealed with a black tar on all sides. You try to move it, but realize it has been bolted to the hull.

**A.** Open the crate.
- Against the warnings of the superstitious dockworkers, you carefully pry open the crate. The interior is lacquered and totally clean, as though someone had soaped and scrubbed the inside with a fine brush. A small, cracked egg sits at the center. You're not sure what it would have hatched into, but it's clear this one didn't survive. — [sectionWeek 115.1]

**B.** Set fire to the ship.
- You do not know what occurred here, but it is clear what needs to be done. You toss a burning rag onto the deck from the safety of the dock and push the ship back out to sea. It burns as the winds carry it into the bay, eventually disintegrating below the waves.

The dockworkers thank you for handling the matter, and there's a general air of relief. — [morale 2; event summer-outpost, SO-41]

### WO-18 (winter-outpost)

"He was sleeping with my wife!" A guard scratches his head, trying to explain. "Or at least, I thought he was... actually, I'm unmarried. Is he going to be okay?" A knife protrudes from the leg of his watch-mate, who is being tended to by an old sawbones.

Captain Olmstead draws you aside. "That's the third random guard-on-guard attack this week. Something is getting inside their heads, messing around." He peers out over the wall and points to a cluster of snow-covered structures. "There was a time Frosthaven was wider than it is today, but a few years ago we drew back the wall to better protect what little we had. I think something has set up in one of the buildings we abandoned out there."

You almost think you see movement in one of the decrepit buildings, and you suddenly remember that you forgot to disembowel yourself yesterday. Silly you.

**A.** Disembowel yourself.
- si traits strong, unfettered : Captain Olmstead tries to stop you, but you shrug him off. You draw a weapon and get to work on your insides and those of your friends.

It's some hours before the sawbones has finished patching up the party. — [scenarioDamage 2; scenarioCondition wound; unlockScenario 120]
- si otherwise : You draw your blade, but Captain Olmstead wrests it from you, shoving you down the stairs and away from the vile compulsion. You reach the ground feeling bruised, but better. — [scenarioCondition wound; unlockScenario 120]

**B.** Fight it.
- si traits aesther, lurker, vermling, unfettered : You push the evil drive from your head, then concentrate on extending your safer thoughts to your allies, ushering them down the stairs and inside the safety of the wall. — [unlockScenario 120]
- si otherwise : [outcome A]

### WO-19 (winter-outpost)

"Mercenaries! I require you! In the name of art!"

A Savvas stands at your front door, a long black scarf wrapped around its neck.

"I am Eros, purveyor of culture and director of theater. I am putting on a play, tentatively titled The Depths of Anguish, reenacting the most noble of sacrifices on our shores at the hands of the Lurkers. It will be my magnum opus." It pauses, dramatically.

You try to explain that while your services are for hire, those services don't include play-acting. It's more the "smashing" type of services, really.

"What? No, never-" It looks a bit stunned that you'd even consider yourselves actors. "No, I need you to stand guard in the ocean. This will be set on location at the shore, and I can't have an encore of the subject matter. I'll want you staged in the water, out of sight, just in case Lurkers try to write a sequel."

**A.** Agree to defend the show from within the icy water.
- The night of the show, you wade into the icy water, ready for Lurker attacks. What you weren't ready for was the assault on your ears as second-rate actors stumble through the unrealistic dialogue.

"I'm going fast!" shouts one. Ugh. Who would say that in combat?

The Lurkers you're there to protect against must have heard the reviews, because they weren't anywhere to be found. You retire at the end of the night a few coins richer, many of which need to be spent on hot tea to warm up. — [gold 5; scenarioCondition brittle]

**B.** Try to convince Eros to let you defend the show from the guard tower.
- You explain to Eros that being in the water won't do much good in the event of an attack, and that you'd have a much better vantage point from the guard towers... given that's what they're literally there for.

"I see that this is a creative difference we will be unable to overcome. I bid you good day." The Savvas flips its scarf defiantly and moves on.

Later in the week, you're walking by a poorly-attended show on the docks and spot some other mercenaries keeping watch, weapons drawn, in the frigid ocean. The show gets lukewarm reviews. — [noEffect]

### WO-20 (winter-outpost)

"You know that I support this outpost's guard, but I've done everything I can." Mayor Satha stands firm in front of Captain Olmstead, who is speaking at a volume better suited for the battlements than the mayor's cabin home.

"You can't be serious. We are this close to being able to support more troops, and you're telling me we can't stretch that little bit?" The Captain looks on the verge of popping a blood vessel.

"I've done everything I can. With any luck we've seen the last of the attacks. We haven't seen one in..." Satha looks over to a calendar with thick black X's denoting each attack. "Well, that may have been the last one."

"Can't you cut from the... the... I mean, there must be something!" He grabs a decorative mug with Frosthaven's crest off Satha's desk, gesturing to it.

Satha takes the mug delicately out of his hands. "The answer is no."

**A.** You wouldn't want to make a habit of it, but you could kick in a bit from your personal coffers to assist in the upgrades to the barracks.
- si loseCollectiveGold 10 : You step forward and offer to cover the remaining expenses for the barracks renovation. Satha smiles and thanks you, and Captain Olmstead beams. She turns to Olmstead:

"See, I told you those mercenaries could do some good around here." — [upgradeBuilding barracks, 4, 1]
- si otherwise : [outcome B]

**B.** This is internal town business. They'll come up with the funds eventually.
- You think better of interrupting the two most powerful people in Frosthaven and decide to come back later. Surely they can work this out between themselves. — [noEffect]

### WO-21 (winter-outpost)

The ships left the harbor a few days ago, dragged ashore or sailing into deeper waters to avoid freezing in place. Now the cold snap has the docks in its grip, coating the whole harbor with a thick layer of motionless ice.

Even in winter, the harbor rarely freezes completely. But by the time you wake up, children have already seized the opportunity to play on the frozen waves, scampering after each other in a game of Catch the Lurker.

Then you notice one human child farther out than the others, sullenly swiping at the ice with a stick. He entertains himself with rhythmic banging for a while, before suddenly stopping as though he'd heard something. He gets down on all fours and wipes the snow away, peering into the ice.

With a yelp, the boy jumps back just as a huge claw breaches the ice where he stood. Similar eruptions arrest the other childrens' game, and Lurkers emerge from the ice. Panic takes hold of the children, who scramble back toward the docks as the attack bell sounds.

**A.** Looks like it's your turn to play Catch the Lurker. Head out and get the kids.
- si traits armored : A group of kids is a lot lighter than a cadre of armored town guards. The ice groans and breaks under the weight of your group, and many of you plunge through into the cold, dark water below. — [Gain disadvantage on all targets.]
- si otherwise : You and a group of guards charge onto the ice as quickly as the terrain allows, distracting the Lurkers so the children can escape. As you fend off the sharp claws, you see the last of them make it to safety. — [morale 1; scenarioCondition wound]

**B.** Open the gates for the kids to make it back, but keep the guards behind the wall. You've got a whole town to defend.
- You shout for the guards to hold defensive positions as more Lurkers emerge from the ice and the children run through the gate. Almost all of them make it back. — [loseMorale 1]

**Résolution.**

### WO-22 (winter-outpost)

You see them skittering just beyond the shoreline. Their spikes and claws make small splashes as they break against the waves. It's hard to tell how many there are exactly, but it appears to be just two or three. If there were a lot of Lurkers, the water would be churning and sloshing as they position themselves.

You wait for them to make their charge. And you wait. And wait. This is new behavior for Lurker raiders-typically they attack within moments of reaching shallow water. They're safe in the deep, and dangerous on land-but vulnerable along the shore.

You're not sure what they're up to, but you certainly aren't going to sleep tonight while the enemy is on the beach.

**A.** Lead an attack and disrupt whatever the Lurkers are up to.
- You gather guards for a pre-emptive strike and signal for the gate to open. You sprint for the shore, but the water begins churning and a score of Lurker raiders emerge from the water-it's an ambush. — [Gain disadvantage on the first two targets.]

**B.** Stay behind the walls, check on your defenses, and wait them out.
- Patience paid off. After another hour of tense anticipation, the Lurker raiders seem to grow restless and a large army of them emerges from the deeper water. Waiting was a good choice. — [noEffect]

**Résolution.**

### WO-23 (winter-outpost)

A deckhand sprints through town, shouting at anyone who will listen.

"The ships-they're going under!" He rushes up to you, fear in his eyes. "You have to help! They're taking the ships!"

Few would leave a ship in Frosthaven over winter when the ice impedes passage, but excellent planning is not the hallmark of captains assigned to voyages this far north. You rush to the docks, and sure enough, a large ship is listing dangerously. Despite being lashed to the dock, it looks like it's being dragged downward by its anchor. The small bubbles of air billowing around the bay remove any doubt-this is the work of Lurkers. If you don't intervene, the vessel will surely capsize.

**A.** Fire cannons into the water to drive them off.
- You ready the defensive artillery and level it toward the water. Although the cannons won't do much damage to anything deep undersea, it still does a nice job driving them away from the boats. — [outpostTarget -2]

**B.** If it's a tug-of-war they want, you're happy to oblige.
- si traits strong : You wrap the line expertly around your arm and pull a Lurker's head above water as your allies pounce. — [outpostAttack -5; outpostTarget -1]
- si otherwise : You attempt to pull one of the Lurkers to the surface but it gets the best of you, dragging the ship into the depths. — [loseMorale 1]

**Résolution.**

### WO-24 (winter-outpost)

They come from the hills in the night-a horde of blinking red lights, sparkling over the dark, snowy landscape like fireflies.

By the time the guards have assembled at the gates, the creatures are near enough that you can make them out: glowing, mantis-like constructs no bigger than a dog. They line up just at the edge of the town's torchlight, blinking in and out of your vision.

Suddenly, the metallic insectoids all rush forward as one. The archers drop dozens of them, but as the glowing creatures reach the base of the wall, they vanish, the guards' arrows driving into empty ground.

You spin around as the creatures reappear on the inside of the wall. As the blinking lights proliferate through town, you realize they aren't flashing their lights on and off-the glowing creatures are teleporting.

"How do we fight THAT?" one guard wails as the machines wreak havoc on a nearby longhouse.

**A.** The same way you fight anything: hit it until it stops moving. Get everyone down from the guard towers and start smashing things.
- si traits nimble : They're fast, but you are too. You thin their numbers enough that you minimize the damage. — [outpostTarget -2]
- si otherwise : They're everywhere at once. It's going to be a long night. — [outpostTarget 3]

**B.** Hold back and observe the attackers. Maybe you can find a pattern to their movements.
- si traits educated, quatryl : Before long, you notice a rhythm to the timing and direction of the teleportation. These machines, like many others, are as reliable as clockwork. You shout instructions to the guards, and they help you make short work of the automatons. — [morale 1; Gain advantage on all targets.]
- si otherwise : You take your time looking for patterns, but the only thing you notice is metallic bugs terrorizing the town as you stand there scratching your head. You order the guards forward, but you've lost the opportunity to contain the damage. — [Wreck two buildings by drawing randomly from the building deck.]

**Résolution.**

### WO-25 (winter-outpost)

Another Algox raid on its way," Satha waves a weary hand to dismiss the scout. "At least this time we have warning." She turns to the assembled guard lieutenants with a sigh. "Well, what's the plan?"

"Ms. Mayor," a Valrath lieutenant gestures toward your group. "Our friends could lead a detachment through the forest and ambush the attackers from behind once they charge the wall. The Algox will be trapped!"

"That's too risky," an older guard grumbles. "The way to keep your head on your shoulders is fighting from inside the walls. Instead of sending guards on a suicide mission, let me put 'em to work preparing some traps for our attackers."

Satha considers for a moment, then nods. "Both are good plans." She turns to you. "We'll leave it up to our mercenaries. What's your pleasure?"

**A.** Let's take the risk. Bring some guards and prepare an ambush.
- si traits chaotic : Hiding behind walls never got you anywhere. You lean into the disorder of the situation, painting yourself in camouflage and moving erratically. The Algox don't even see what hits them. — [morale 1; skipThreat]
- si otherwise : The Algox show up just as the scout predicted, but they sense your approach and turn to engage before they're caught out of position. — [Gain disadvantage on all targets.]

**B.** You didn't build these walls so you could fight outside them. Lend a hand crafting traps.
- You join the rest of the guards camouflaging trenches and sharpening spikes. When the Algox finally arrive, they quickly learn the price of charging in blindly. — [Gain advantage on all targets.]

**Résolution.**

### WO-26 (winter-outpost)

You're on a break during your rotation at the gate, watching children in the courtyard below roll balls of snow for their snowinox. They're happily placing sticks in the head when you hear the attack bell sound behind you. Break's over.

Dark metallic shapes crawl toward the outpost, firing nasty-looking bolts tipped with a greenish substance. The bolts thunk into the solid wood of the tower with an acidic hiss.

Suddenly an acrid stench seizes your senses, flooding your eyes and burning your nostrils as you choke for air. Many guards collapse in a retching fit. Another volley slams into the wall, and the resulting cloud drives even the most stalwart from the towers.

More poisonous bolts sail overhead and land deeper in town, and you hear sounds of panic as people rush to escape. The machines are nearing the walls... With no defenders to stop them, they'll soon be inside.

**A.** Leave the guards to defend while you rush into town and evacuate the citizens.
- The gas swirls as you usher outposters toward the harbor gate. By the time you return to the fight, you see many guards have sacrificed themselves to slow the attackers. — [outpostAttack 10; outpostTarget -2]
- si traits strong : You shake off the nausea as you help folks out of their longhouses. Seeing you square your shoulders makes everyone else a little braver too. — [morale 1]

**B.** Hide and wait for the metallic fiends to pass, then strike from behind.
- You hide yourselves under the stairs to the guard tower. More toxic artillery sails overhead, and the mechanical beasts crawl up the wall and drop down in front of you, knocking over the snowinox. Your ambush is effective, but the citizens of Frosthaven bore the brunt while you waited for your moment. — [loseMorale 1; outpostTarget -2]

**Résolution.**

### WO-27 (winter-outpost)

An alarm bell draws you to the workshop, where workers are running out from the structure followed by a steady stream of many-legged robots swinging heavy, metal flails. You grab a panicked worker as he runs by. "They tunneled right in!" He screams. "They're coming in through the floor!"

The building is overrun with the crawling machines that have now begun to flood out toward the rest of the outpost.

You see some black powder stashed by the side of the building. A well-placed bit of fire could destroy the building and cut off the invasion, but it would be tough to get close enough with all these attackers.

**A.** Light 'em up.
- si traits arcane, savvas : You don't need to get close to send fire. The barrels go up in a huge explosion, collapsing a section of the workshop and sealing up the tunnel. — [outpostTarget -3; wreckBuilding workshop]
- si otherwise : You try to get close enough to throw a torch, but you can't make it past the swarming automatons. — [noEffect]

**B.** Contain the threat by surrounding the building and blocking the advance as long as you can.
- si traits armored : The flailing metal stings, but you don't let them get past you, and the outposters are able to flee. — [outpostAttack -10; morale 1]
- si otherwise : [noEffect]

**Résolution.**

### WO-28 (winter-outpost)

You're on your way to the workshop when you hear the alarm bell toll. Rushing to the center of town, you see a group of hunters who have returned early-and not with good news. You catch up with them as they brief Mayor Satha. "There's an Algox warband approaching from the north. At that pace, they'll be here within the hour."

While you prepare for battle, a woman approaches you: "Please, I need your help. My son went out to gather some firewood. Yesterday I was mad at him for not bringing enough, so I told him not to come back with less than double. But carrying so much wood and with the Algox so close, he will never make it back in time. Please, go help him before it's too late."

**A.** The town guard will hold their own. Go out to rescue the boy.
- You rush out and find the boy in the woods, struggling with a huge arm full of logs. He tells you he's scared his mum won't think it's enough. You tell him to drop the wood, and you quickly carry him back to Frosthaven. Unfortunately, the warband beat you there. — [Gain disadvantage on all targets.]

**B.** You cannot risk the safety of everyone. Stay and defend the town.
- You feel sorry for the woman, but all the citizens of Frosthaven are in grave danger. You spend the next hour readying the fortifications. From your post, you see the boy emerge from the forest, arms full of firewood. But just as you think he might make it, the Algox raiders are upon him. — [loseMorale 1]

**Résolution.**

### WO-29 (winter-outpost)

You're admiring some new construction going up in town when you feel a nagging thought at the back of your mind. Your companions, the ones who've fought by your side for countless hours? They're preparing to betray you.

No... no... it's worse than that. They already have betrayed you, conspiring to take everything you hold dear and twist it to their own ends. Monsters! What's this? It's unthinkable, but they are in fact... Lurkers in disguise? That... that doesn't seem right. Polar bears in disguise? Hold on a second.

You shake off the sentiment and see two Vermling children giggling in a nearby alley. They dart off as you notice them.

**A.** Confront them about personal boundaries.
- You catch up to the children and berate them for screwing with your head. They look genuinely sorry and the admonishment looks to have the intended effect. When you see them a few days later they avert their gaze and shuffle off to find a new place to play, but you can't help feel like you're forgetting something. — [loseExperience 3]

**B.** Put them to work on a project of your own.
- You bring the Vermling children to The Crater, the burned-out drinking post where Frosthaven's bar used to be. You never got to experience the original bar before it was destroyed in an attack, but The Crater certainly fills the hole in the town's heart.

According to plan, the Vermling children help nudge your fellow patrons into showing their appreciation for your bravery around town with a bit of coin. It's probably not the best lesson to teach them, but it sure feels good getting the recognition you deserve! — [collectiveGold 10]

### WO-30 (winter-outpost)

A cook stumbles out of the barracks, looking around frantically. He spots you across the street and lumbers over.

"Rats got into the larder!" Several passers-by look concerned. He lowers his voice, then repeats, "I forgot to lock the storeroom, and rats got into the larder again. Help a chef out, or I'm gonna get eaten alive by those guards. You folks always have some extras, spare some so I can complete dinner? I can pay."

He wipes sweat from his brow, waiting for your answer.

**A.** Sell the cook some food.
- "Oh, thank you. I appreciate this so much. The captain's been all over me to keep better track of that storeroom... I guess it's not the first time." — [Take one of each herb in the loot deck and shuffle them into a pile. Draw three: these are the herbs the chef desperately needs. He'll buy as many of each type as you choose to sell him. For each herb you sell, gain 5 collective gold.]

**B.** Give the cook food from your supply at no charge.
- "You serious? Just... for free?" A grin spreads across his face from ear to ear. "Captain's been all over me to keep better track of the storeroom... This'll be the last time I screw up, I promise." — [Take one of each herb in the loot deck and shuffle them into a pile. Draw three: these are the herbs the chef desperately needs. He'll take as many of each type as you choose to give him. For each herb you provide, gain 1 moral.]

### WO-31 (winter-outpost)

A portcullis is no better than a gate. So long as it's shut, a wall's a wall." Mayor Satha has been debating upgrades to the main town gate over other civic improvements for over an hour, and her irritation is starting to show.

"But that's just it! A portcullis is much easier to shut in an emergency. A single guard could close it in an instant, whereas the doors to the gate today take several working in concert." Captain Olmstead pleads his case. "Those minutes could be life or death in an attack! And surely life is more important than a..." the Captain scrunches up his face. "...a platform for actors."

A Savvas with a long black scarf speaks up: "That stage is also a matter of life. The life of all the people of Frosthaven being able to express themselves."

Satha shakes her head, at her wits end. "Mercenaries! If we don't have that portcullis, protecting the town falls on your shoulders. What's more important: a town square stage for Frosthaven's theater troupe, or a portcullis?"

**A.** A portcullis would improve the defense of the town and is the more worthy civic project.
- The portcullis will be built! The town guard works with the carpenter to make the arrangements. — [prosperity 1; campaignStickerMap portcullis, E; event winter-outpost, WO-59]

**B.** A town stage! Think of the thespians. That's important for town morale.
- Frosthaven will have a stage! The Savvas gives you a deep bow and goes off to discuss the dimensions with the town carpenter. — [morale 2; campaignStickerMap stage, H; event winter-outpost, WO-57; event winter-outpost, WO-58]

**C.** They're equally important. Donate the difference so you can build both.
- si and {'type': 'loseCollectiveResource', 'values': [3, 'lumber']}, {'type': 'loseCollectiveResource', 'values': [3, 'metal']} : [outcomes A, B]
- si otherwise : [outcomeSelect A, B]

### WO-32 (winter-outpost)

Frosthaven is in good spirits on this cloudless, sunny winter day. The call of seabirds and splash of waves forms a rhythm with the strikes of the blacksmith's hammer, the grunts of pack animals, the clanging of the alarm bell...

Wait, what?

You shake from your reverie and sprint to the harbor gate. The guard gives a confused shrug as you arrive at the tower. "The water is... attacking?"

Sure enough, huge swells undulate through the harbor as though moved by a heavy storm. The fishing boats are tossing about dangerously on the roiling waves.

The guards look down at their weapons... they're not exactly trained to fight angry tides. Then, a cry: "Lurkers!"

You see them too, riding within a massive swell as it approaches and retreats, getting closer to the wall with every crashing wave. If this keeps up, the water will overwhelm the gates. It seems the Lurkers have invented a new kind of battering ram.

**A.** You can't fight the tide, but you know how to deal with Lurkers. Lead a counterattack.
- The waters calm quickly once you scatter the Lurkers who are pushing and pulling the waves. However, your attack left the walls thinly defended; by the time you return, some Lurkers are already past the gates. — [Wreck the even-numbered building nearest to the docks (players break ties).; Gain disadvantage on all targets.]

**B.** Time to hunker down. Command the guards to stop the water from flooding past the gates using anything they can find.
- You didn't expect to deal with floods in a town named after frozen water. You barricade the gates against the rising waters, which soon crash against the walls with titanic force. The gate holds, but the boats in the harbor aren't so lucky, and dash themselves to pieces on the beach. — [loseProsperity 1; outpostAttack -10]

**Résolution.**

### WO-33 (winter-outpost)

You wake up just before dawn to the most beautiful music you've ever heard. Joy swells through you as you realize who is creating the symphony: your friends have arrived.

You climb the stairs to the gatehouse, which is already crowded with people enjoying the serene waves of music.

There they are, in front of the gate: your friends. Dozens of them, each armored crustacean head pointed up at the audience. They bob in time with the pre-dawn sonata, the notes braiding together with the gently falling snow.

You eye the lever that would open the town's gate; if you let them in, you could all listen to the music, which now seems like the only important thing in the world. Maybe it's time to let your friends in.

You should let your friends in. Let them in.

Let them in.

You should let your friends in.

**A.** Let your friends in.
- You open the gate, beginning a rapturous parade through town. You hear bad sounds that aren't music. You see Mayor Satha with a group of guards, all with furs pulled tight over their ears. They look like they're not enjoying the music. That makes you sad. Then Satha hits your friends. That makes you mad. — [For each target of the below attack, draw a card from the town guard deck and add its value to the threat level for that target only (treat wreck cards drawn this way as plus0). Then defend as normal.]

**B.** Go out to greet your friends.
- You can't wait. You jump from the gatehouse window into the snow. You hear something crunch as you land, but you feel only elation as you approach your friends, who swivel their focus toward you, keeping you awash in perfect harmonies. Angry cries rise behind you, and arrows start flying at your friends. The townsfolk must be angry that you took the music away from them. — [scenarioCondition immobilize]

**Résolution.**

### WO-34 (winter-outpost)

A scouting expedition has returned with a promising discovery: a previously unexplored cave near Frosthaven full of monolithic black stones. Mayor Satha is excited to find a source of easily transportable stone, as Frosthaven's gates and buildings are in dire need of repairs, and quarrying is nearly impossible during the winter.

She dispatches a crew to retrieve the resources and places you in charge of making sure the stone gets used well. "You've done an admirable job of helping build up this town," Satha says, smiling. "I trust you to take care of this."

Only three days later, you stand on the wall with the master stonecutter watching the wagons come in, laden with massive black rocks. The artisan gives a low whistle. "I've got a shop in town I usually use," he says, "but with stones that big, I'd prefer to do the cutting near the site where we'll use most of the material. Where should I set up?"

**A.** Defense is the priority; send him and the stones to repair the gates.
- The stonecutter sets up a temporary shop outside the gates, but a chorus of screams erupts from the worksite. From your perch on the wall you see the stones come to life all at once, unfolding into bladed automatons. you sigh and draw your weapons. At least they're not inside the walls. — [outpostAttack 5]

**B.** There's no point in improving defenses if the buildings fall over on their own; send the stones to the stonecutter's shop and repair the buildings that have been hit hardest.
- You send the stonecutter to his shop and the wagons follow, but as soon as your back is turned the attack alarm sounds.

You rush over and see the "stones" unfolded into bladed automatons, which are now wreaking havoc on the very buildings you'd hoped to repair. — [loseMorale 1; Wreck all buildings damaged by the below threat.]

**Résolution.**

### WO-35 (winter-outpost)

"Ma'am, there are a couple spiders coming our way." The guard looks nervous to have interrupted your meeting with Mayor Satha. "Like, uh, metal spiders. Big ones." Satha sighs and walks with you to the wall for a better look. Sure enough, two mechanical monstrosities are slowly closing the distance to the town wall. Thick plumes of black smoke gurgle out of chimneys affixed to their heads-this is the work of the Unfettered.

"Hm, not spiders." Satha hands the spyglass back to the guard. "Looks like they don't have eight legs. More like ten, by my count." The Mayor is usually chipper, but her mounting exhaustion with the constant struggle for survival is coming through. She shrugs: "Keep them back from the wall, I guess they'll try to climb it with all those appendages."

POP! POP! Against expectation, the machines fire harpoons attached to tow cables into the wall. The noise of their engines grows as they backpedal away from Frosthaven in organized unison and begin to pull the wall down. Satha shakes her head, "Damn."

**A.** Climb down the wall to detach the tow cables.
- si traits nimble : You scurry down the battlements and pull the anchors from the wall. — [outpostAttack -10]
- si otherwise : You try to rappel down the battlements to get to the tow anchors, but slip and fall. The guards have to split their focus between retrieving you and warding off the attackers. — [outpostAttack 5]

**B.** The cables are a distraction: focus fire on the machines themselves.
- You concentrate all resources on disabling the mechanical tanks. You manage to knock the legs out from one of them, but another succeeds in pulling the wall down while you're distracted. — [outpostTarget -2]

**Résolution.**

### WO-36 (winter-outpost)

A warband of Algox stands just outside of arrow range from Frosthaven's walls. The tribe's priest steps forward and speaks. "Give us the coward called Xain," she booms, "or Frosthaven will burn when the sun sets!"

You turn to ask where Xain is, but your question is answered as a guard arrives, towing a protesting Orchid by the arm.

"Ow! Yes, Xain here, hello," the Orchid says. "There was a minor misunderstanding. I may have accidentally become betrothed to that one's daughter. And then, uh, less-accidentally forgot to show up to the wedding."

"If we turn him over, they'll just attack anyway." Pinter Droman, Frosthaven's tinkerer, speaks up. "But I have an idea!" He points toward a nearby scarecrow and a barrel of black powder. "I can rig this scarecrow to explode after a short time. If we pretend it's him, the attackers may not realize the danger until it's too late!"

You look back across the field at the impatient Algox and the rapidly setting sun. Whatever you choose, you need to act now.

**A.** Why, that's just crazy enough to work! Rig up a decoy.
- Pinter Droman wraps the powdered scarecrow in a cloak and carefully places a fuse in its pocket, then hands it over to the guards, who throw it off the wall. A few Algox approach to retrieve the body, but the powder ignites in a large explosion. — [outpostAttack -10]

**B.** This is Xain's problem to solve. Send him out to the Algox.
- Xain is forlorn as the gate slams shut behind him. He looks up at you, utterly dejected, but you just point to the Algox at the top of the hill. Xain sighs and begins his long, slow walk across the field, head hanging low. He's grabbed forcefully by the priest when he finally arrives. She sniffs his head, makes a face of disgust, and then marches off with the warband without another word. All you hear is the wailing sobs of the captured Orchid. — [loseMorale 1; skipThreat; sectionWeek 189.3]

**Résolution.**

### WO-37 (winter-outpost)

Terror has struck Frosthaven for each of the last few nights: each morning, the populace wakes up to find another Orchid citizen dead, their heads brutally severed and never found. Citizens are afraid to go to sleep at night.

Mayor Satha doesn't know who to trust, and turns to you for ideas. "It seems we're dealing with a serial killer... one with a very particular kind of victim."

**A.** Increase the town guard presence on all Orchids and require all guards to work in pairs.
- The town guard works late into the night, each detail working in pairs in case the murderer is within the force. — [Gain advantage on all targets.]

**B.** Tell her to have all Orchids gather in a single location at night for protection-there is strength in numbers.
- You gather all of the Orchids into a few longhouses in town. They're afraid, but there does seem to be value in having them grouped together. — [outpostAttack -50]

**Résolution.**

### WO-38 (winter-outpost)

Wreck two even-numbered buildings from 30 to 50.

So. Tired.

It feels like hours since the Lurker raiders broke through the harbor gate, and you'd been in the guard towers repelling them for hours before that.

The fight has been brutal and relentless. Every time you cut a Lurker down, it seems two more take its place. The screams of civilians and animals echo around you as yet another monster bears down on you.

As you throw its lifeless carapace to the ground, you see a group of guards rallying in the courtyard, steeling themselves to fight their way through to barricade the broken gates. You've been in enough battles to know a final desperate charge when you see one.

You're heading over to join them when you hear a series of cries from the nearby longhouse. A group of Lurkers have just burst through the door, and the civilians hiding inside are about to become snacks.

**A.** Help the guards close the gate.
- You crash once again into the Lurker raiders by the gate, throwing everything you have into one final, desperate charge. The effort is enough, and the guards overwhelm the attackers. You help them barricade the gate, finally halting the flow of Lurkers into Frosthaven. The longhouse, though, is now silent. — [outpostTarget -3; loseProsperity 1; loseMorale 1]

**B.** Save the civilians.
- Honestly, you thought everyone in that building was already dead. You shrug to yourself and charge in just in time to stop a large green Lurker from snipping a four-year-old child in two. You clear the raiders from the longhouse and post up at the door as more pour in to Frosthaven through the open gate. — [outpostAttack 5; morale 1]

**Résolution.**

### WO-39 (winter-outpost)

Algox to the east!" The call comes as the alarm bells shriek through the twilight. You rush with the rest of the guards toward the eastern wall, where a warband of several dozen Algox are already in full charge. "Archers!" Mayor Satha barks, and a volley sails forth into the attacking force. Arrows bury themselves into the frontmost attackers, but the Algox don't slow at all.

"Again!" Satha shouts, and another hail of arrows drives into the attackers. They continue their charge undeterred.

"This'll stop 'em," she mutters as she draws a pitch-sealed arrow from a quiver. "Archers, light!" Satha calls, holding her fire arrow to a torch. As the attackers draw closer, you notice that the wounded Algox are moving unnaturally-some of their heads roll freely as they run, and others charge full-speed on legs that drag in the snow.

Arrows flare on the guard towers as the archers light their ammunition and prepare to fire.

"Care to join us?" Satha grunts, nodding toward a rack of bows.

**A.** You had us at "fire arrows." Grab a bow and join the fun.
- You light your own arrows and let loose, cheering along with the guards as the first Algox light up in flame. Those cheers turn to cries of alarm, though, when the flaming Algox don't stop, charging right to the wall and light it on fire. Meanwhile, a bell sounds on the other side of town.
"Machines to the west!"

As the attacking "Algox" disintegrate in the flames and their metallic puppetmasters are exposed. You marshal some guards to help respond to the real threat, but many are forced to remain behind to fight the fire. — [outpostAttack 5]

**B.** Order the guards to douse their arrows.
- You shout for the archers to douse, and moments later, your gut is vindicated as an alarm bell sounds from the other side of town. "Machines to the west!" You grab as many guards as you can and rush to face the true threat. The decoy Algox-giant dolls made of polar bear hides on some kind of metal scaffold-wheel away from the wall as soon as it's clear their distraction is no longer working. — [noEffect]

**Résolution.**

### WO-40 (winter-outpost)

You respond to the alarm, arming yourself to defend against another Algox rush at the wall. When you arrive at your post, however, you're surprised to see them assembled not in their usual unruly war mob, but in rows, almost like trained soldiers. A wizened Algox shouts to the soldiers as he trots down the line on a polar bear.

The Algox commander barks an order and the lines move forward as one, spears in hand, and then stop just outside of arrow range. They begin assembling what looks like a crude catapult with a disciplined precision. Others break off into teams and begin rolling massive snowballs for ammunition.

A wave of mirthful arrogance ripples through the defenders of Frosthaven as they realize what's going on. "They came all this way for a snowball fight" one soldier quips. "These Algox can barely build a tent," another responds. "There's no way that thing will work!"

They certainly seem to think it'll work. The question now is whether you let them try.

**A.** You can't take the risk. Lead an attack to destroy the catapult.
- A siege weapon, no matter how crude, constitutes what mercenaries refer to as a "security risk." You gather an attack force and head out to disrupt the construction. Your group takes heavy losses, but you finally break through and smash the weapon as the Algox retreat. — [loseMorale 1; skipThreat]

**B.** You helped build these walls yourself. They can take a few snowballs. Wait it out and make the Algox come to you.
- si traits arcane : You intercept the catapult volleys with a blast of fire, turning the projectiles into a harmless cold shower. After a few more frustrated attempts, the Algox abandon their siege and resume their charge at the wall. — [noEffect]
- si otherwise : The snowballs are surprisingly effective; it only takes a few explosions of ice and powder to drive the defenders from the battlements. Soon, the Algox are over the wall and you are forced into close-quarters combat. — [outpostAttack 10; outpostTarget 2]

**Résolution.**

### WO-41 (winter-outpost)

The Lurkers are marching on Frosthaven.

Line after line emerges from the waves, each putting more carapaced bodies between you and the longboat floating just at the end of the main dock.

You see shapes huddled on the vessel, trying not to be noticed. The longboat crew had been unloading barrels of extremely valuable whale oil when the Lurkers emerged. Cut off from the safety of the walls, they were forced to retreat to the boat, where they've been left alone so far.

More than two dozen Lurkers approach Frosthaven now, and still more are appearing from beneath the waves. The guard next to you mumbles a prayer. These numbers are overwhelming.

Then you notice the unloaded longboat's cargo sitting on the dock: the oil in those barrels is highly unstable, and you know the archers have been drilling with fire arrows. An explosion could even the odds, but collateral damage is inevitable... destroying the dock could cut off the longboat crew's only route to the safety of the outpost.

**A.** Light 'em up.
- You shout orders to the archers, who ignite their fire arrows and train them on the barrels. As the volley forms a burning arc through the air you think you hear a strangled "NO!" from the ship. The explosion sends a fiery spray of wood and claws all over the harbor... and then a second, smaller explosion aboard the longboat. It seems they hadn't finished unloading their cargo. — [loseProsperity 1; outpostAttack -10]

**B.** Nobody gets left behind. Gather a strike team to force an opening for the crew to retreat.
- If the people of Frosthaven don't believe you'll help them when they need it, nobody will risk anything to get the resources you all need to survive. You call for volunteers to take up pikes and create a path down the docks.
- si moraleGT 13 : You get more than enough militia to force the beasts back and help the crew retreat. — [outpostAttack -5]
- si otherwise : Some follow you through the gates, but as soon as they're face-to-face with the Lurkers, most of them break and retreat back inside the walls, leaving only you and a few brave souls to save yourselves or be torn apart by the relentless horde. — [outpostAttack 10]

**Résolution.**

### WO-42 (winter-outpost)

At noon exactly, the beeping starts. It is a high-pitched, sharp note, played in unison across Frosthaven. The first few times it goes nearly unnoticed, but as the tone comes more and more frequently its source becomes the only question on everyone's lips.

You track the noise, beep by beep, to the walls of Frosthaven. A trek outside reveals wheel tracks in the snow and hundreds of devices evenly affixed around the entire perimeter.

"Oh yeah, those are bombs, no question." Pinter Droman, Frosthaven's resident tinkerer, looks up at you. "Mechanical bombs. Judging by the clockwork in this one, I'd say we've got an hour before they all go pop, maybe two tops. Whoo-wee, would not want to be the guy who has to rebuild after these go off!"

Hundreds of ticking bombs. One hour to stop the wall from being blown in. But they're probably not going to stop at the walls...

**A.** Help the town guard remove the bombs before they explode.
- After a crash course from Pinter, you rush outside to assist in disarming bomb after bomb with the help of the town guard. The soldiers are barely able to make it back onto the battlements before the real invasion begins. — [Gain disadvantage on all targets.]
- si traits nimble, quatryl : You're able to defuse half of the bombs before the guards are through the explanation. — [outpostTarget -3]

**B.** The wall is as good as lost, prepare for the subsequent invasion.
- You know a lost cause when you see it, and you prepare the town guard for the attack. The beeping reaches a crescendo, and in synchronized detonations, the wall crumbles to dust in front of your eyes. The machines swarm, but you're ready for them. — [Do not count defense gained from the Wall for the threat.]

**Résolution.**

### WO-43 (winter-outpost)

Twilight is settling in across the town when you hear the loud alarm bell ring from the barracks.

"Attack! Artillery! Take cover!"

A sparkling chunk of ember rock lands at your feet, cooling in the snow. You look to the sky and see a thousand more screaming toward the ground, larger and larger rocks punching through rooftops and sizzling in the ice. If it is an attack, it's like none you've ever seen: the stars themselves look to be falling.

**A.** Protect the buildings.
- You rush from building to building dousing flames and brushing away fiery ash. — [outpostTarget -3]

**B.** Protect the people.
- You run through town, corralling people toward the old mine-it's one of few places with a roof strong enough to withstand the assault. No one dares emerge until the star shower finishes more than an hour later, watching much of their town burn to the ground. At least it's just possessions; the populace is safe. — [morale 2]

**Résolution.**

### WO-44 (winter-outpost)

Even in winter, Mayor Satha is rarely grim, but when you walk into her cabin, you notice she's in a dark mood.

"An army of Algox are preparing an attack," the mayor says. Her words come slowly, as though she can't decide whether to continue the conversation. "A major force, if the reports are right. But this time there's a twist: they sent a messenger with... terms."

"The army's leader offered to call off the attack if we defeat her champion in single combat. And..." Satha hesitates one more time, then spits it out: "...and they've demanded that Frosthaven's champion be one of you. Apparently you've made a name for yourselves among the Algox clans."

"I won't order you to do this," Satha continues before you can respond, "but I can't invite an attack on Frosthaven if I have another choice. Their champion awaits our response outside the gate. You have until sundown to decide."

**A.** Accept the challenge. (Select one character from the party now.)
- If the Algox attack you'll be risking your life defending the wall anyway, so what's the difference? You accept.

The Algox champion towers over you, and its breath is enough to stop a horse. It's a close match, but you deal the final blow and watch it topple with a thud into the snow. True to their word, the Algox gather their fallen warrior and depart. You'll be feeling this fight for a while. — [The chosen character gains 10 experience and starts the next scenario with wound and losing one card.; skipThreat]

**B.** They won't attack before sundown? Great! Use the time to fortify Frosthaven's defenses.
- The Algox were foolish to give you warning. You let the Algox champion wait as you oversee additional fortifications to the gates. — [outpostAttack -10]

**Résolution.**

### WO-45 (winter-outpost)

"Your tiny hamlet has the honor of being under the protection of the Red Barnacle Mercenary Company!" a gold-clad Inox announces through a bullhorn. He stands on the deck of a bedraggled warship. They blew in this morning after a storm knocked them off course. It's a miracle they navigated the treacherous winter waters once and it would be insanity to try again before the season was out. Most would simply beg for shelter but this crew is more audacious.

Mayor Satha bristles atop the wall, flanked by armed guards, the town gates firmly closed. "And what price does that honor command?"

The captain smiles. "Why, merely food and shelter for my crew, a small stipend for expenses and repairs, and of course a reasonable daily rate payable in gold."

As the conversation continues the ship's crew unloads onto the docks. They walk casually, but you've been in enough combat to recognize the pre-battle nerves, even from this distance; they're expecting a fight.

**A.** You won't let them starve, but you're not paying them. Open the gates, but on your terms.
- Frosthaven welcomes you as refugees from the cold," Satha shouts. "You'll have a meal and a bed here as long as you pull your weight. But we're not hiring mercenaries."

The ship's crew look at each other, then back at the captain. The Inox says something to a mate next to him before lifting his bullhorn. "That is... unfortunate," he smiles, "perhaps you will change your mind after a demonstration of our skills!" With that, the cannons fire on the gatehouse and the pirate crew charges. — [Wreck one even-numbered building from 70 to 100.]

**B.** Nobody extorts Frosthaven. Launch your attack now, before those cannons become a problem.
- The archers loose a volley toward the ship, driving the cannon crews away from their guns. The captain's protestations of innocence are somewhat undercut by the pirate crew's enraged charge from the docks. — [Gain advantage on the first target.]

**Résolution.**

### WO-46 (winter-outpost)

Thump. Thump. THUMP. THUMP.

"War drums." The Algox grins through the iron bars. The small cell in the barracks was built to hold an occasional angry drunk, or at most a couple of bandits awaiting execution. It was not built to house the four massive Algox that have been stinking up the place since a foolish group of guards recently took them prisoner. This outpost isn't built for prisoners, and the Algox rarely give you the chance to take them anyway.

"They come for you. For us," another smiles. You can almost see the bloodlust rising in them as the drums draw closer and the attack alarm sounds.

You hear the pounding of feet and the shouts of the guards as they rush to the wall. One of the prisoners slams his huge paws against the cell door, the joints creaking under the strain. This cell won't hold them long.

"A full warband! All hands to the wall!"

The prisoners look to you.

**A.** Remain with the prisoners; you can't leave them unguarded.
- You brace up around the prisoners. The only thing worse than Algox outside the wall is a bunch of loose, angry Algox inside the wall. The guards will have to hold off the warband without you. — [Gain disadvantage on all targets except the Barracks.]

**B.** Kill the prisoners, then join the battle.
- You've killed plenty of Algox, but even you feel guilty about this-they're defenseless, after all. They never should have been taken prisoner, but here we are. A few thrusts of a spear rids you of the trouble, but the other guards will soon know what happened here. — [loseMorale 2]

**Résolution.**

### WO-47 (winter-outpost)

"Lockboxes there, for the troops. We'll renovate this whole wall. Drapes for the windows. Something nice... polar bear hide?" Captain Olmstead is doing a walkthrough of the barracks, picking out where to apply the budget he was just approved for. "And let's get a slogan painted up on that beam. How about, 'Colder than winter, tougher than frost.' Yeah... nice and menacing. Use red paint. Make it look like it's written with a fresh kill."

A guard walks in carrying a small note. He hands it over to the Captain, whose eyes immediately turn bloodshot. "RETROACTIVELY DENIED?! For what?!"

The guard, shriveling down into his armor, meekly replies: "The theater troupe needs the hides for Algox costumes... something about a historical battle re-enactment?"

Captain Olmstead spares none of the nearby furniture from his wrath, smashing walls and tables with his bare fists. "If we don't upgrade the barracks, we'll only live on in historical battle re-enactments!"

**A.** Offer to help fund the barracks upgrades.
- si loseCollectiveGold 10 : Captain Olmstead looks relieved and sets down the wooden chair he was about to smash. "You mercenaries have saved us again. If there's anything I can ever do for you, just run it by Mayor Satha." — [upgradeBuilding barracks, 4, 1]
- si otherwise : [outcome B]

**B.** You'd prefer to be anywhere outside of Captain Olmstead's wrath. That battle re-enactment sounds fun.
- You circle up with a group donning Algox costumes and readying wooden weapons. It looks like it'll be a fight for the ages! After lots of growling and back-and-forth banter, you've "battled" your fill for the day and retire to drinks with the group. Not a bad lot. — [morale 1]

### WO-48 (winter-outpost)

With a final howl, the Wind Demon explodes in a burst of air that almost knocks you down. You turn to face the next threat-another one is almost at the wall, but a well-placed arrow knocks it to the ground.

A guard waves her arms and points, trying to catch your attention. You glance behind you just in time to block a crushing blow from a Frost Demon. A decisive hit stuns the creature, buying you a moment to survey the field. You watch as the Wind Demons and Frost Demons, working together, focus their attacks on the walls of Frosthaven. You start toward the walls when a white flash catches your eye, drawing your attention to several Savvas on the periphery of the battlefield, directing the demons.

Their power cores are icy white and icicles grow from their fists. You don't know who these Savvas are, but their goals seem pretty clear. One turns and locks eyes with you before motioning in your direction to a pair of Frost Demons.

**A.** You have to thin out these demons before they destroy the walls.
- You retreat back into the fray to slay as many demons as you can, until a strange sound draws your attention. Turning back to the Savvas Icestorms, your heart sinks as they just summon more Frost and Wind Demons. Your day won't be improving any time soon. — [outpostAttack 5]

**B.** If these Savvas are in charge, they should be your top target.
- Knowing the Savvas will just summon more demons if you leave them be, you shout to some nearby guards to distract the incoming Frost Demons and go to make quick work of the Savvas Icestorms. With them out of the way, you return your focus to the remaining demons. The town guard wasn't able to keep them off the walls. Looks like this fight is going to get taken to the streets. — [outpostTarget -3]

**Résolution.**

### WO-49 (winter-outpost)

"In there! I trapped him in there!" A panicked Orchid points to a closet door, barricaded with furniture. "I was in the other room, and I heard a scratching sound from in here. That's when I saw someone-no, something-disappear into the closet. I locked it in there, then raised the alarm right away."

You clear the barricade, take a step back, and nod to one of the guards who flings the door open. You find... a mop and an empty bucket. "I-how did-this is impossible! Where did it go?" the Orchid glances around nervously, suddenly aware he is losing credibility.

You roll your eyes and turn to leave, but stop as you hear a commotion outside. You open the door and are almost trampled as people are running frantically through the streets. Everyone is screaming the same thing:

"Living Spirits!"

**A.** Gather everyone around fires-light will keep the Living Spirits from getting too close.
- You gather as many outposters as you can around a bonfire that was, luckily, still burning. You watch the Living Spirits in the shadows, flirting with the edges of the flickering light. Giving up on murder, they turn their attention to town itself. — [outpostAttack -10; outpostTarget 3]

**B.** Hunt down the Living Spirits before they do too much damage.
- You rally the town guard, breaking them into two groups. One flushes them out of buildings while the other sweeps the streets. It's dangerous work, but the guards continue their patrols until Frosthaven is purged of its ghoulish visitors. — [outpostAttack 10; outpostTarget -3]

**Résolution.**

### WO-50 (winter-outpost)

It's one of the rare winter days where there isn't a cloud in the sky. Like almost everyone else who lives in Frosthaven, you're milling about, enjoying the warm sun. The clear view is also why the strange red shapes far off in the distance above the mountains catch your eye.

You go about your business, but you can't shake the feeling that something is wrong. Looking over your shoulders, you notice those red shapes are bigger. No-closer.

Rushing to the closest guard tower, you grab the spyglass out of the guard's hand and point it toward the mountains. Just as you feared... it's no less than two dozen Spitting Drakes.

You scan the outpost, and your heart sinks. Outposters are everywhere-the drakes will wreak havoc when they get here.

**A.** Take charge of the effort to get everyone safely indoors.
- You ring the alarm bell, then sprint through the streets, rushing anyone you can find into the closest building. Shoving a panicking Vermling into the safety of the workshop, you slam the door and turn to the deserted street as the shadows of the Spitting Drakes sweep over you. — [morale 1]

**B.** Organize the guards to fight these flying snakes.
- You ring the alarm bell, then call to the guards to form tight circles in clearings around the town. An inner ring of archers face outwards, able to see and fire in all directions, while an outer ring of guards protect them with shields. The drakes swoop down from the sky as the first volley of arrows fill the sky. — [outpostAttack -10]

**Résolution.**

### WO-51 (winter-outpost)

You insisted it was too dangerous to do maintenance on the gate during winter, but no one wanted to wait until summer. Now here we are. A hoard of skeletons are shambling toward Frosthaven, and the gate is still hours from being able to close. By the time you hear the alarm bell, a section of the town guard has already left to intercept the Living Bones in the fields.

You rush to catch up with the guards, but you're still minutes away at full sprint. The guards outnumber the Living Bones two-to-one, surround them, and engage with confidence.

However, their newfound resolve is shattered when they discover the odds are more even than they thought. These skeletons are quite effective at fighting two guards at the same time.

**A.** Call for the guards to pull back and regroup.
- You bark at the guards to fall back-engaging them in open combat is suicide. It's a high-risk maneuver, but funneling them through the gate should create a choke point and give you the advantage. — [outpostAttack -5; outpostAttack 2]

**B.** Join the guards and try to tip the odds back in your favor.
- You leap into the fray, relying on past experience to return these bones to the ground. The guards are taking heavy casualties, but at least you've slowed their advance. — [outpostAttack 10; outpostTarget -3]

**Résolution.**

### WO-52 (winter-outpost)

The guard's head rolling down the street-still in its helmet-leaves a lasting impression. Unfettered leap over the wall, sharpened arms spinning in a furious blitz. The guards step up as they always have before, but it's clear they're shaken. The Unfettered aren't here to knock down buildings or set fire to the wall... they're here to exterminate the populace.

"THIS ZONE BELONGS TO THE UNFETTERED. LEAVE OR DIE."

**A.** Leave your home.
- You recognize the overwhelming force invading Frosthaven and make the impossible choice to protect life over possessions. Mayor Satha gathers the populace in the center of town and the robots march everyone out single-file under their watchful gaze. The outposters take refuge beyond the tree line while the mechanical horrors ravage the empty city.

After a couple days, the robots finally move on. You settle back in to the outpost and hope whatever has angered them to this extent is resolved soon. — [For the below threat, wreck all buildings for which you draw a negative modifier.]

**B.** Defend your home.
- You step up to confront the Unfettered, but they're ready for a fight. Despite knocking several down, the blades flash through another town guard's head, leaving the others wide-eyed in fear.

The fight is swift and horrible-spinning, flaming blades obliterate the town's defenses. It's only when they choose to leave of their own accord that the outposters come out of hiding to pick up the pieces. — [townGuardDeckCardRemovePermanently tg-plus10; loseMorale 3]

**Résolution.**

### WO-53 (winter-outpost)

Given the number of Algox massing outside Frosthaven's walls, this would be an excellent time to head into their territory-you can't imagine there's a single Algox on guard anywhere else. For the moment, Algox of a dozen clans have put aside their differences to take on a bigger enemy: you.

Algox priests chant and kick up clouds of swirling powder as heavy shock troops rush at the walls of Frosthaven.

Well, at least something is bringing them together.

**A.** Defend against the priests.
- The weather turns to an icy rain, and you can't help but wonder if it's the Algox's doing. You join the archers in suppressing the priests from a distance. — [outpostTarget -2]

**B.** Defend against the force charging the wall.
- The shock troops select a section of wall that's weaker despite repairs-whether it's divine fortune or dumb luck is uncertain, but the effect is the same: Algox are pouring into the city. You cut down the leaders, but it's still an overwhelming force. — [outpostAttack -5]

**Résolution.**

### WO-54 (winter-outpost)

Something is very wrong. Returning from an errand outside the outpost, you find the gates wide open and guards shuffling aimlessly through the streets. One breaks off from the others and begins screaming in agony as he claws at his face.

Then you spot them: a dozen Lurkers, fury in their eyes, going door to door. You can feel their minds pushing into yours.

Images flash painfully through your mind: shards, a crown. Then the entirety of your being is overcome with emotion: desperation, desire, a NEED. It burns at the inside of your skull. You want to fight it, but it's overwhelming. It crunches your existence into a marble embedded at the back of your head. You need to think about something-anything else.

**A.** Charge the Lurkers before you fully lose control.
- You draw your weapons and charge the Lurkers, but their focus is too much to sustain. They are so very angry. — [outpostAttack 5]

**B.** Light the nearest building aflame to give yourself something to concentrate on.
- You grab a flint and steel from your pack and within a few agonizing seconds you get the building aflame. It's not much, but focusing on the fire to push out the thoughts may be enough. — [outpostAttack -10; Wreck any building.]

**Résolution.**

### WO-55 (winter-outpost)

Today is bitterly cold. The ground is iced over, windows are covered in thick layer of frost, and the metal on your weapons is too cold to touch. Even for Frosthaven, this is brutal.

Huddling under a pelt in a guard tower, you stare out into the ice surrounding the outpost, questioning all the decisions in your life that brought you to this day. It's so cold the ice on the wall is shimmering, almost moving. Wait-is it moving?

You breathe on your spyglass to warm it up, then bring it to your eye. Your heart sinks. Of course, today of all days is when Frost Demons decide to pick a fight.

**A.** Direct the guards to engage the Frost Demons in close quarters combat.
- The guards charge in, weapons drawn, and the Frost Demons almost seem to be smiling. As the first sword makes contact, the guard recoils and shouts. Before you can stop them, more guards pile on the attack, and each one falls to the ground, writhing in pain. — [Wreck one odd-numbered building.; For the below threat, target buildings in order of closest to farthest from the wrecked building (players break ties).]

**B.** Order the guards to attack the Frost Demons from afar to drive them back.
- Guards on the ground deploy with pole-axes to stop the Frost Demons from advancing, while a group of archers let loose their arrows. It's going to be a fierce battle, but as long as everyone keeps their distance, you're confident you'll be victorious. — [outpostAttack -10; For the below threat, target buildings from 1 to 70 in ascending order.]

**Résolution.**

### WO-56 (winter-outpost)

A beautiful aurora hangs in the night sky. The evening's mood is somber, and the outpost's residents shuffle from place to place without eye contact or discussion. A look outside the walls reveals why: a warband of hungry-looking Vermlings armed to the teeth have set up a perimeter around Frosthaven. It's unusual for Vermlings to show the true size of their numbers, but there are easily a hundred visible, and they're looking at the fortifications expectantly.

You join the guards nervously preparing for conflict as Mayor Satha addresses the attackers. "We don't have anything of value. No food here. Move along!"

A Vermling adorned in orange feathers screams back with a sharp toothed-smile: "There's meat on your bones-welll make do!" The others chitter a haunting laugh that ripples through the nerves of the guards. "Give us every scrap of food you have, or we'll indulge in your flesh."

The Vermlings are in the final stages of building a rudimentary catapult.

**A.** Turn over the entirety of your food stock.
- The gate rises and a contingent of guards push out a cart piled high with Frosthaven's food stores. The Vermlings descend upon it, stripping the contents down to the last burlap sack. Without any further acknowledgement, they move on, leaving only footprints behind. — [Lose all individual and collective herbs.; skipThreat]

**B.** Refuse to bow to their demands. Vermlings are no threat to the strength of Frosthaven.
- The Vermlings look elated to hear you won't bow so easily. The Vermling in orange feathers oversees the final assembly of the catapult. Loaded with tree limbs, rocks, and ice they take aim at the outpost. — [noEffect]

**Résolution.**

### WO-57 (winter-outpost)

It's opening night of "The Fall of Bastian," an epic play written, directed, and starring Eros, the local Savvas playwright. You settle into a seat at the community stage as the show begins.

"I am Bastian, seeker of all knowledge!" A man, illuminated by a single light, begins a lengthy monologue. The first act is a tragedy, resulting in the loss of his fiancé and the temptation toward evil. The acting is sub-par, and you're thankful for intermission.

But then it's time for the bit you've been waiting for: the second act introduces the good-looking mercenaries who banded together against all odds to save a city in peril, like heroes would. Well-paid heroes. And that's something to aspire to, really: the shared dream. Being well paid.

The play ends with the mercenaries moving on to retirement, and some other stuff happens to the other people. Ah, retirement. Now that's the life.

After the show Eros comes out to greet the audience. The Savvas is particularly interested in hearing how its performance matches up with real-life mercenaries.

**A.** Congratulate Eros on an accurate portrayal.
- si traits outcast : [outcome B]
- si otherwise : You can't help but be proud of mercenaries being portrayed in such a positive light. With any luck, shows like this will make it easier to find work and make money.

Eros bows deeply to you, returning from the dip with a wide smile. "Your mercenaries are truly my muse! Given the reception here tonight, I expect people will soon be streaming through our gates to witness my brilliance!" — [prosperity 1]

**B.** It was nothing like being a mercenary! Request a refund.
- No no no! Real mercenary work has a lot more blood, and the blades are much sharper. Some of the armor on stage looked like it wouldn't stop a Vermling Raider, let alone a Rending Drake. The swordplay was abysmal-what if a child saw this and thought they never needed to parry? That could get kids killed!

Eros looks mortified and you're quickly escorted out. Word spreads and the show gets miserable reviews. — [loseProsperity 1]

### WO-58 (winter-outpost)

Frosthaven's stage has been seeing some interest lately: the populace has taken to giving short presentations on a variety of topics each week. The first few events were poorly attended, but with little else going on, word quickly spread. Anyone with something to share can speak to their strengths, but the most interesting speakers are those orating from experience.

The starting presenters tonight have already worn the audience's patience thin: a lighthearted presentation about negotiating with Algox, a surveyor recounting his month-long excursion, a Quatryl discussing the finer intricacies of a lock. A Valrath woman yawns in the front row-it's clear the audience needs some pizzazz to keep their spirits up. Perhaps there's something you could speak on...

**A.** Explain a topic you have mastered.
- If the chosen character has achieved:
- TWO MASTERIES : You provide an exciting narrative about your areas of mastery. The audience is rapt. — [The chosen character gains 20 gold.]
- ONE MASTERY : You speak in detail about your expertise. — [The chosen character gains 10 gold.]
- NO MASTERIES : You realize it's propably better to rely on your exciting adventures. — [outcome B]

**B.** Tell a story from experience.
- If the chosen character is:
- LEVEL 9 : The crowd is rapt and cheers when you bow. You've ignited a fire in them. — [morale 1; inspiration 2]
- LEVEL 5 to 8 : The onlookers are delighted with the excitement you bring to the presentation. — [morale 1]
- si otherwise : Your anecdotes don't resonate with the hardened people of Frosthaven. — [noEffect]

### WO-59 (winter-outpost)

A large cloud of snow billows just off the ground in the distance. With a squint you can make out three mounted Valraths in shiny red armor riding toward the town gate at breakneck speed, whipping their horses into a frenzy. They're fleeing from something.

You grab a spyglass and zero in-the snow is being kicked up by dozens of vicious-looking hounds charging after them. They're just out of arrow range and it's a coin toss whether the mounts will beat the hounds to the wall.

Assuming the Valraths make it, you could leave the gate open and let them through, but there's a good chance they won't make it at all... and even if they did, the hounds might enter before you seal the gate with the portcullis.

The guards are paralyzed and look to you for a decision.

**A.** Seal the door and protect Frosthaven.
- With a heavy heart, you drop the portcullis, seal the door, and leave the trio to their fates. The archers do their best to drive off the attacking beasts from the safety of the battlements, but their efforts are insufficient to stop the Valraths from falling to the hounds. — [loseMorale 2; skipThreat]

**B.** Leave the door open and drop the portcullis as soon as they've entered.
- You ready the archers, and the gatesman stands by for the instant the trio cross the threshold. Unfortunately, the hounds are neck-and-neck with them and several make it inside before the portcullis drops. You'll need to fight them on the inside. — [noEffect]

**Résolution.**

### WO-60 (winter-outpost)

More than a dozen torches shine in the night, just outside arrow-range from the main gate. The night is still young, and the sun won't rise for some time.

The unmistakable voice of an Algox rings out from the assembly. "It has taken time to find you, but the magic of the Algox can trace a trail long faded by snow." His face bears blue tattoos unlike those you've seen before-another week, another Algox clan with an axe to grind against Frosthaven's walls.

"We have avoided contact with you, despite your trespasses into our lands. But now your people have cut our majestic wall of sacred arrowvine, destroying the very essence of our people and the ladder to our hallowed sites. For that you must pay. Return the arrowvine, or the consequences will be swift."

They can't be serious. The arrowvine wall you cut down, while impressive, was there for the taking. How should you have known it had any meaning to these Algox?

**A.** Apologize and offer to return a supply of arrowvine (requires 3 collective arrowvine).
- There's no need for bloodshed. You hand over arrowvine from your own supplies with your apologies, assuring them that the sacrilege was unintentional. The Algox with the blue face tattoos accepts the plants with a look of relief. "Our tribe thanks you for your humility." — [morale 1; loseCollectiveResource 3, arrowvine; skipThreat]

**B.** Teach these presumptuous Algox the importance of labeling their belongings.
- You're about to give the Algox a piece of your mind when Captain Olmstead takes the initiative: "How should anyone know your stupid vines from any other stupid vines? And sacred? Fine, these walls of Frosthaven are sacred, don't go touching them or I'll give you some swift consequences right back!" — [noEffect]

**Résolution.**

### WO-61 (winter-outpost)

It's a cold winter morning, and the town is alive with energy from the first light touching the snow. People shuttle decorations, sweet treats, and fireworks hidden away since summer toward the gathering in the middle of town. Today is the Winter Festival, a day to celebrate the success of this stubborn town and its stubborn inhabitants defying the odds.

Mayor Satha addresses the crowd, making note of the successes of the past difficult year. She calls for a moment of silence for those lost to attacks and the elements. Finally, she cracks a smile and says the words you've been waiting for: "Let's eat!"

Honey-cakes, flamefruit tarts, meat pies, and cheese rolls tempt the festival-goers, and several have started in on the icewine a bit early in an effort to keep warm. Torches are lit and dancing takes hold deep into the night. The citizenry make it their duty to keep the party going until the last person stumbles home, closing the door to the chill with a warm heart.

It is a collective catharsis for the town of Frosthaven. It may not be hospitable, but it is home.

**A.** Help make sure everyone makes it back to their beds safely.
- The fine liquor has taken hold of the populace. You help more than a dozen people home to their homes, herding them as a big, stumbling group. The last one drunkenly wishes you a "good knife" and presses some coins into your hand.

When you finally settle into bed yourself a smile is plastered over your face. You'll remember this evening for a long while. — [morale 2; gold 10; Place "Harvest Festival" campaign sticker on this week's column of the calendar. Transfer over any sections in the covered weeks and add section 57.3 to the week in each subsequent year.]

**B.** Keep the party going until sunrise.
- You partake in icewine, juniper ale, and an axenut ale brewed by an industrious Quatryl. The dancing continues by torchlight, then by sunlight. As the sun warms the town someone has the grand idea to jump-fully clothed-into the bay. Who are you to stop the fun?

As you rush from the water back to the welcoming bonfire, a towel wrapped around you, you can't help but etch this moment into your memory. For all its trouble, Frosthaven is a beautiful place. — [morale 3; scenarioCondition bless; Place "Harvest Festival" campaign sticker on this week's column of the calendar. Transfer over any sections in the covered weeks and add section 57.3 to the week in each subsequent year.]

### WO-62 (winter-outpost)

The alarm bell rings: a guard spotted the unmistakable flash of pink chitin just below the surface of the water: Lurkers. They burst from the bay in a terrifying, skittering display of speed. The guards get the last of the dockworkers through before the first Lurker slams against the gate, screaming a cacophonous hollow screech that echoes through the town.

The Lurkers swarm against the wall in a frenzy, punching holes through the thick wood with their razor-sharp claws and shrugging off crossbow bolts from above. Violet, the Valrath researcher you vouched for, looks nervously down at the Lurkers from your guard tower.

She ties back her flowing hair and wraps a purple shroud around her face in preparation. "If you can let me through the gate, I think I can calm them. I think." You order a contingent of guards to join her, but Violet shakes her head. "No... alone. They're scared enough as it is."

**A.** It's time for her to demonstrate the results of her research.
- Violet exits the gates clapping two ornate wooden sticks together, shouting "Tiss! Tissssss!" One by one the Lurkers turn toward her, entranced. She guides most of them slowly toward the water, but a few Lurkers shake off the trance and return to smashing the wall. — [outpostTarget -2]

**B.** Absolutely not, she'll be shredded alive. The guards go with her-that's final.
- You send Violet through the gate with an escort of armed guards. She claps two ornate wooden sticks together, shouting "Tiss! Tissssss!" The Lurkers turn, but a nervous guard strikes out in response, breaking the trance-Violet has lost control of the situation. — [outpostAttack 15]

**Résolution.**

### WO-63 (winter-outpost)

You enter Satha's cabin and are surprised to see the expressionless metal mask of the Orphan greet you.

"Hello," the Orphan says. "I was just explaining to Mayor Satha the collective inefficiencies of Frosthaven's organic workers and merchants and soldiers and leaders."

Satha is doing her best to keep her patience, but the effort is exhausting. "Our new friend has a lot of feedback," she grimaces. "This has been... a long conversation."

"Yes," the Orphan agrees, "I have had to speak much more slowly than I anticipated. But the Unfettered are here to help, and I have prepared an exhaustive list of potential improvements over your current mismanagement..."

"NO MORE!" Satha blurts, jumping out of her seat. "I mean, um, I think our friends here can help direct your efforts. I need to... uh..." She hurries out of the cabin, leaving you with the overly helpful automaton.

"What would you have us do?" the Orphan asks, unfazed.

**A.** Ask the Unfettered for help collecting resources.
- The Orphan nods sagely. "Organic workers must sleep," it says. "This is a key weakness. The need for food and light and respiration are also key weaknesses."

That evening, a swarm of Unfettered line up to relieve the workers wrapping up the day's shift. — [Select one building from 1 to 20. That building's effect occurs twice during the building operations step of this Outpost Phase.]

**B.** Ask the Unfettered for help repairing the town.
- At the Orphan's request, Unfettered swarm over the wreckage from the most recent attack, rebuilding the outpost with incredible speed. Strangely, as they reassemble the buildings they also create a stack of what look like raw materials in the center of town.

"REPAIRS COMPLETE. STRUCTURAL INEFFICIENCIES REMOVED," an Unfettered confirms in a mechanical voice. "WHERE WOULD YOU LIKE THE REDUNDANT MATERIALS RELOCATED?" — [Immediately repair all wrecked buildings for no cost. For each building repaired this way, gain 1 material resource of any type.; If no buildings were wrecked, gain 1 prosperity.]

### WO-64 (winter-outpost)

"No, no, you must find the frequency BEFORE activation, or the whole thing will collapse, don't you see?"

Two Quatryls, Pinter and Crain, occupy a table in The Crater as they hastily sketch in their notebooks. A disassembled Unfettered gadget, seemingly ripped from the head of an automaton, sits on the table in front of them. They occasionally prod or rotate it to illustrate a point.

"I think the transmitter would interfere with the payload. How did they manage to pack so much energy into such a small space?"

It appears they're trying to reverse-engineer some sort of explosive device. Their arguments are loud, but you can tell they're having fun.

**A.** Try to help.
- si traits educated, quatryl : Actually, they're BOTH wrong. You jump in on the discussion, which soon turns to a fascinating argument about ancient Quatryl architecture that lasts until the sun begins to rise. You never really arrived at a conclusion, but everyone had a good time anyway. — [morale 1]
- si otherwise : You are really out of your depth in this discussion. You try to interject with what you know is very important information about how Unfettered armor reacts to sword-strikes when the Quatryls suddenly declare that they're ready to perform a test. They ask you carry it into the street, but halfway there it emits a loud click and explodes in your hands. "Oh! I see what went wrong!" Crain says cheerfully. "We'll do better next time." — [scenarioDamage 2]

**B.** Let them solve it themselves.
- You know better than to get between a genius and their work. Before too long the Quatryl's murmuring turns to squeals of "Let's go test it!" and they rush out of the establishment. The next morning, the workshop is in ruins as the pair of grinning Quatryls confirm their discoveries to a crowd: Unfettered communication technology can be used to remotely trigger explosives. "Yes, yes, very unfortunate about the test building, but think of the APPLICATIONS!" Pinter explains to a scowling Mayor Satha. — [wreckBuilding workshop; prosperity 1]

### WO-65 (winter-outpost)

"You don't understand! My work must resume!" Crain the Quatryl archaeologist paces in front of Captain Olmstead's desk. The Captain rolls his eyes.

"Again, I can't let you just wander back out into the wilderness alone in the middle of winter," the guard captain says. "But we also can't spare defenders to watch your back for a project that will take months. I can send a salvage team and have them bring your specimens back for study. My scouts can travel much faster and will be back in a matter of weeks."

"They'll ruin them!" the Quatryl stomps. "All the delicate components, the ancient texts... they won't survive the trip! No, I must return MYSELF, and your guards are welcome to come... as long as they don't touch anything."

Captain Olmstead turns to you with a sigh. "Perhaps you can talk some sense into him."

**A.** Frosthaven can't leave the walls undefended just to bodyguard a scientist; send a salvage crew instead.
- Crain looks despondently from you back to Captain Olmstead. Seeing his cause is lost, he deflates, bemoaning the knowledge he'll never gain. — [townGuardDeckCardRemove tg-plus20; sectionWeeks 179.1, 2]

**B.** Crain's work is vital to Frosthaven's survival. Send him along with a security detail.
- Captain Olmstead's jaw clenches. "Idealists still, after all this? What's the point of discovery if there's nobody left to share it with when you get back? If you get back?" He huffs.

"Fine, you can take some guards. But you lot will be covering their shifts in the guard towers until they get back!"

Crain leaps for joy and almost looks like he might kiss the Captain but wisely stops short. He leaves before Captain Olmstead can change his mind, bowing gratefully toward you as he goes. — [townGuardDeckCardRemove tg-plus20; townGuardDeckCardRemove tg-success; sectionWeeks 28.4, 2]

### WO-66 (winter-outpost)

An envoy from the Frostspeakers greets you as you enter Mayor Satha's cabin. The Algox speaks with a formal tone.

"Our enmity with Frosthaven is passed, but the scars of war take long to heal. As a show of friendship the Frostspeakers wish to return the spoils of our raids on your town. We cannot bring back those who have fallen, but making amends is our only way forward."

She gestures to a few bundles of tools and other gear stacked in the corner. It's not in good shape, if it ever was-it all looks old and weather-beaten, but some of it is probably serviceable. Before you can answer, the Algox continues.

"We know too that for some, regaining that which has been lost can open old wounds that are better left closed. If it would be painful for your town to see the belongings of fallen friends, I offer an alternative: we will purchase this gear from you, in an exchange as partners in trade."

Satha looks to you. "You've been in this fight almost as long as I have. What do you think?"

**A.** Take the equipment.
- You lay out the equipment at the next town meeting. You see flashes of sadness and recognition in the faces of the outposters as they pick through the returned belongings of their loved ones. Sentimentality isn't a luxury Frosthaven can afford; every tool and weapon is potentially the difference between life and death. But as you watch the somber outposters walk away, you know it will take some time for these wounds to heal. — [loseMorale 1; All characters gain one crafted item costing only material resources.]

**B.** Sell the equipment.
- Frosthaven has made do without these old tools for this long, and it's better to let the dead lie. You'd rather have goods you can use, and trading hides with the Algox is better than trading blows. — [prosperity 1; collectiveResource 2, lumber; collectiveResource 2, metal; collectiveResource 2, hide]

### WO-67 (winter-outpost)

Algox custom requires regular combat with others in the region as a show of competence," an Algox explains to an assembly of Frosthaven's leadership. "Our customs cannot be abandoned, but we Frostspeakers will not violate our treaty with an attack on Frosthaven."

Eros, a well-heeled local Savvas with a penchant for drama, jumps in. "So we will arrange a battle-a mock battle! The Algox will attack the outpost, and we shall defend, but without any true loss of life or property!" If it's trying to contain its excitement, it's failing.

Mayor Satha has been trying to make sense of all this, but she throws up her hands. "Well, whatever keeps the peace, I guess. Go play your games."

"One more thing," the Frostspeaker says as he turns to your group. "Those who bear our mark-the Allies of the Frost-are honorary members of our tribe. Thus, you may fight at our side in this battle for the glory of the Frostspeakers, or you may defend the outpost. The choice is yours.

**A.** "Attack" Frosthaven.
- You line up at dawn alongside dozens of Algox warriors looking down on Frosthaven's main gates. Those walls don't look so tough from here. — [For each target in the below threat, all characters draw one card from their attack modifier deck and add its total to the threat value for that target only. null cards count as -5 and double cards count as +5. Then resolve the below threat as normal.; Gain 1 morale for each damaged or wrecked building instead of the usual penalty.]

**B.** "Defend" Frosthaven.
- You line up at dawn next to Eros, who is wearing a full chain suit with his flowing black scarf. The Savvas looks very excited as the Algox line appears on the ridge. — [For the below threat, gain 1 morale each time a building is successfully defended. Buildings suffer no penalties for being damaged or wrecked.]

**Résolution.**

### WO-68 (winter-outpost)

A peg-legged woman leads you around the side of the hunting lodge. She gives a whistle to her assistants who open a storehouse door as you approach.

The lodge storehouse is as full as you've ever seen it. Stacks of hides rest next to animals awaiting processing.

"Hunt's been good this season," the woman chortles. "Safer for my boys to range farther out, since y'made friends with half o' them Algox, and the other half... well, there's less of 'em now, which means less competition for the hunts."

"Now, we COULD do even better," she says with a grin. "We could spread out more, now that we ain't worried about gettin' jumped, and really pack this place good for when the merchants come knockin' this summer. On the other hand, if we keep steady-on and don't overhunt this season, the animals are likely to multiply, makin' hides that much easier to gather down the road."

**A.** Have the hunters double their efforts now and take advantage of the newly secured area.
- The old woman grins. "We was hopin' you'd say that." She turns back to the lodge. "C'mon then, let's take a look at the maps. Hope them merchants are bringin' big carts!" — [You may immediately build the next level of the Hunting Lodge (or build it, if it hasn't been built), disregarding the hide cost and prosperity requirement for the upgrade.
Then based on the Hunting Lodge's new level:]
- Level 4 : [and prosperity 1, morale 3]
- Level 3 : [morale 3]
- Level 1-2 : [morale 2]
- Unbuilt : [noEffect]

**B.** We have enough hides for now; keep up the good work, but let the animal populations recover.
- The hunter nods. "Less fun, o' course, but I'd rather have my belly full next year than stock up today. Better safe than sorry!" — [Add a plus1 sticker to one hide loot card (the card gives one extra hide when resolved).; prosperity 1]

### WO-69 (winter-outpost)

You're on your way to your morning guard shift when Captain Olmstead approaches you in the town courtyard. "We have a situation," he says as he heads to the gate.

You follow him beyond the wall and see a glittering spike of ice just outside the town's gate, rising like a tree above the guard towers.

A group of Icespeakers stand between their obelisk and an increasingly aggressive group of outposters. Seeing you approach, the Algox relax. Their leader speaks calmly: "It is a great honor we bring you: a conduit to the divine and a symbol of the Icespeakers' friendship."

A man from the crowd shouts over the shaman. "Not a soul in Frosthaven hasn't lost kin to their attacks! We might not be at war, but we don't have to let 'em put up statues!"

"This conduit does not have the same power as the Frozen Spire, but it can still protect your town," the priest says.

"This is a monument to everything they took from us!" The outposter yells back. "Cut it down, and leave us in peace!"

**A.** Let it stand.
- You've seen firsthand what these things can do. Frosthaven has plenty of enemies left in the world, and any bit of help on defense might mean the difference between survival and death. — [campaignStickerMap ice-spike, D; townGuardDeckCard fh-tg-add-plus10-rolling; loseMorale 1]

**B.** Destroy the spike.
- You've seen firsthand what these things can do. You're not letting the Icespeakers or anyone else leave a weapon like that right by your gate. The Icespeakers watch with disgust as you smash their divine monument, but they don't raise a hand to stop you.

"We serve at the command of the Speaker in the Ice," the shaman says stonily before turning away. "You may reject its protection, but you will hear its voice in the end." — [morale 2]

### WO-70 (winter-outpost)

Lurkers have been gathering outside Frosthaven all day, but the expected attack hasn't come. The swarm grows and grows, but still they come, and still they wait.

You stare grimly out from the tower, weighing your odds. It might take everything you have, but you figure you could just about defend the wall... if everything goes right.

And then a massive Lurker emerges from the water, its green-and-red head as big as a lifeboat. The mood of the other Lurkers changes drastically; they chitter loudly, preparing to attack. The gigantic Lurker approaches the town, the others falling in behind it.

A sudden cry rings out from the gate below you, and you see an Inox youth slip through the gate and dash toward the approaching Lurkers, brandishing a stick in one hand. Someone shouts at the gatekeeper next to you: "Open the gate and get that kid back inside!"

This does not qualify as "Everything going right."

**A.** Stop the gatekeeper from opening the gate; your chances are slim enough without inviting the Lurkers inside.
- You grab the arm of the guard, who wasn't very enthusiastic about opening the gate anyway. You both look out at the Inox boy running to his doom. The child stops right in front of the monstrosity, which pauses and tilts its head as the boy holds out his stick. A claw that could snap a merchant wagon in two moves toward the boy, then gingerly grips the offered end of the stick. The two stay that way for a moment, and then the Lurker simply turns back and recedes into the water, followed by the swarm. The boy waves as he watches them depart, then walks back alone under the stunned stares of Frosthaven's guards. You run down to the boy, who simply shrugs and says "That's Bumpy. We're friends from a long time ago." — [morale 2; skipThreat]

**B.** Run out and grab the kid yourself.
- The boy is only a claw's length from the mountainous Lurker when you grab his collar and yank him back, dragging the stupid kid back past the wall. Unfortunately, the Lurker swarm is right behind you, and the gate is wide open. — [Gain disadvantage on the first target.]

**Résolution.**

### WO-71 (winter-outpost)

You're drawn to a commotion at the gates, where you're surprised to see a small caravan trudging up to the wooden barricades. It looks to be a family of humans, moving slowly and nearly blue from the cold.

"Thank the Oak! Please, open the gates. We are weary travelers in desperate need. We fell off course and were caught by the weather through the pass."

Travelers? In the dead of winter? Something is very wrong here.

**A.** Refuse them entry.
- The town guard refuses them entry, suspecting something is off with this group. They plead for a moment more then, when it's clear you won't open the gate, they slump to the ground, dead. A lone necromancer saunters off in the distance, her frozen corpse puppets discarded.

You burn the bodies, just to be safe. — [collectiveGold 10; skipThreat]

**B.** Open the gate and provide aid.
- You open the gate and wave them inside. Before they even cross the threshold their disguise begins to fall apart: these are corpses under supernatural locomotion. They move with surprising speed into the city, battering at buildings and attacking the citizens. — [noEffect]

**Résolution.**

### WO-72 (winter-outpost)

The smell of smoke washes over the town, disturbing an otherwise pleasant afternoon. Right as the populace are turning to each other for answers the alarm rings out, removing all doubt.

Fire.

**A.** Rush to help stop the blaze.
- You find the metal depot glowing red from the intense heat-it looks like some spilled metal set the thatching aflame. You join the line dumping water on the blaze. — [outpostAttack -5]

**B.** Preemptively protect the important buildings.
- Thinking ahead, you avoid the epicenter of the fire and rush to the most vital places in town to protect them. You soak the walls and remove brush that could catch. If you had more time you could protect everything, but priorities will rule the day this time. — [Select two buildings that cannot be targeted.]

**Résolution.**
- [wreckBuilding metal-depot]

### WO-73 (winter-outpost)

Mayor Satha approaches you flanked by two balding priests in simple robes. "The temple won't stop pestering me about some Volunteer Day," the mayor says. "Frankly, I've got more important things to do. Find something useful they can volunteer for, won't you?"

One of the clergy speaks up. "Winter brings such hardships on the people of Frosthaven. To improve their spirits, the Temple of the Great Oak has rallied many eager participants for a productive day of volunteering! How best can we be of service?"

**A.** With a group this size, you could gather a lot of lumber for future projects.
- There's a break in the snowfall and the volunteers prove to be hardy workers. Alongside the logging team, the strongest volunteers make short work of the marked trees, while the others transport the fresh wood into town. By the end of the day the people are grim-faced and exhausted, but the city's lumber supply is larger than it's been in ages. — [collectiveResource 5, lumber]

**B.** The weather is ideal for a successful hunt. You could pull together a modest feast to bring a bit of joy in these dark times.
- Under your guidance, the volunteers split into teams for foraging, hunting, and cooking. The day is long, but the anticipation of the upcoming feast keeps everyone motivated. As night falls, the smell of crackling meat fills the air. The people of Frosthaven gather to enjoy a rare and much-needed celebration with plenty of food and music. For a brief moment, the dreary chill of winter is all but forgotten. — [prosperity 1]

### WO-74 (winter-outpost)

Xain, your Orchid acquaintance who always needs a favor, has cornered you at The Crater, Frosthaven's premiere burned-out drinking spot. He looks around to make sure it's safe, then whispers, "I need you to help me get rid of a severed head." He taps the wooden case on the seat beside him.

He sees the looks on your faces, then backtracks. "Oh, I mean, it's not a human head. It's an Unfettered head. I mean, I guess it's pretty fettered now, because I've got it in this box." He cracks open the box so you can take a peek.

"RELEASE ME FROM THIS BONDAGE." Xain slams the box shut again.

"It's, uh... it's still powered up. My buddy Tarro owed me some money, but he didn't have any money, so instead he gave me... this. I didn't ask a lot of questions, honestly." He gets a far-off look. "I've got some regrets on this one."

**A.** Ditch the case on the road somewhere outside Frosthaven.
- si traits unfettered : You pop the case open at a suitable spot along the road. You rip a metal chunk off yourself and affix it to the head. It's not much, but it's enough to give the robot a fighting chance. The head nods in appreciation and emits a series of secret tones that resonate with you before hobbling off in the woods. — [One trait unfettered character starts the next scenario discarding one card.; inspiration 1]
- si otherwise : You set the case down on a tree stump at the side of the road and head back to town. It calls after you:
"I WILL NOT FORGET YOUR TRESPASSES. I WILL FIND A BODY, AND I WILL HUNT YOU-" The voice drones on as you keep moving into the distance. — [noEffect]

**B.** Sell the case to the metal depot for smelting.
- You bring the case to the metal depot and the merchant there takes a peek inside.

"I WILL FIND XAIN, AND I WILL REMOVE HIS-" the merchant shuts the box again.

He thinks for a moment, drumming his fingers on the case. "Yes... I can find a buyer. Weird that it's still functioning. Someone'll pay a premium for that, I'm sure. We have a deal." — [collectiveResource 2, metal]

### WO-75 (winter-outpost)

"Hello? HELLO!?" a panicked Orchid calls out. Thwunk. "Arrgh. Who left this bucket out? This fog is thicker than an Inox's hide."

You call out to the Orchid. It takes no small amount of yelling back and forth, but you finally find each other.

Frosthaven awoke this morning to find a mysterious thick fog blanketing the outpost. Everyone has been struggling just to make their way around and despite almost an hour of wandering, you're still not sure if you're walking through the logging camp or skirting the perimeter of the town hall.

You can just make out something in the distance though: a bright red shape so vibrant, it pierces the fog. Wait, could it be? It's the well! Thank the Oak you voted to paint it red.

And Mayor Satha said democracy would have no effect on anything.

**A.** Stay at the well. If you're loud enough, people will come to you.
- si traits resourceful : You grab the metal bucket and begin striking it like a bell. More and more of the town begin to show up and the atmosphere improves long before the weather does. By the time the fog dissipates, the whole outpost is gathered and enjoying each others' company. — [morale 1]
- si otherwise : Sound travels further than light in this fog. You and the Orchid stay at the bright red well, taking turns yelling. The sound draws outposters to you. Soon, the entire outpost has congregated at the well to ride out the strange weather. When the fog dissipates people head home, happy to put the whole affair behind them. — [noEffect]

**B.** Using the well as a reference point, make excursions to different parts of the outpost to find people who need help.
- si traits educated : You've studied the maps of Frosthaven and have the layout committed to memory. Now that you have your bearings, you're able to traverse the outpost almost as quickly as you could without the fog. It doesn't take long to gather all the outposters and lead them to the well. Safety in numbers! When the fog clears hours later, the outposters give a cheer for your helpfulness. — [morale 1]
- si otherwise : Using the well as a homing beacon, you make several excursions out into Frosthaven. It takes hours, but you finally lead everyone to the well. The fog eventually dissipates and you get a few nods in thanks. — [noEffect]

### WO-76 (winter-outpost)

You find yourself sitting at a table across from a well-dressed Algox. She showed up this morning, indicating she'd just crossed the pass and might be willing to barter. "I try not to take sides in conflicts-bad for business-but I will only work with those I trust. Last I heard, Frosthaven was not exactly well-respected in these parts, but I have been traveling the continent for a few years now, buying and selling rare goods."

You offer to take the merchant on a tour of the town to build trust. She's unimpressed by the walls and guard towers. She's bored by the docks. As you're walking through the center of town, trying to think of what will win her over, she suddenly freezes. Falling to her knees, she cries out, "What is this?! This is... beautiful. Is this a shrine to the Living Glacier?"

She's looking at the well you voted to paint blue, and you confirm it is, of course, a shrine to the Living Glacier.

"It would be the greatest honor to do business with anyone who has this much reverence for such a holy site!" And Satha said democracy would have no effect on anything.

**A.** Convince the merchant to donate some equipment to her fellow worshippers of the Living Glacier.
- You finish your tour of Frosthaven, really going out of your way point out the crude tools and materials your craftsman is forced to work with. "You know," the Algox strokes her chin. "In my travels, I've stocked up on a few items. I intend to sell most of them, but I can't let friends of the Living Glacier suffer with such poor equipment." — [Gain one collective crafted item costing only material resources.]
- si traits persuasive : [additionally randomItemBlueprint]

**B.** Collecting rare goods? Let's hear more about that.
- You finish your tour of Frosthaven, making sure to highlight the overwhelming simplicity and mundanity of the equipment available this far away from civilization. "It's incredible you're able to survive out here working with this." The Algox pauses, then comes to a decision. "Come with me, I suspect I have exactly what you're looking for." — [randomItemBlueprint]

### WO-77 (winter-outpost)

You're browsing the wares in the jeweler's shop when an unnatural two-foot crack appears on the wall right in front of you. It leaks light and fog, and a low hum washes over the store. the grumpy proprietor pounds his fist against the countertop, rattling the contents of his display.

"It's those Aesthers in the next building over. Always experimenting, disrupting my business! Nearly once a week I get a crack like this. I tried putting something in it the other day, just on a lark... what came back out was... different. Err, I think."

He pauses and scratches his head, confused. "I don't really remember what I put in, come to think of it."

The crack in the wall gurgles, light bubbling up around the edges.

**A.** Place an item from the store in the crack.
- You select an item from the store shelves and push it through the crack, which hungrily swallows it whole. The edges of the crack corrode and flake away, but before the light fades entirely, out falls something new. This isn't what you put in, is it? Perhaps this was here all along... but you just can't shake the feeling this isn't right... — [Choose one random item blueprint you have unlocked. Return the blueprint card to the random item blueprint deck and all other copies of the item to the unavailable crafted item deck.; randomItemBlueprint]

**B.** Pay the Aesthers a visit and ask them to knock it off.
- You bang on the door of the Aesthers next door and they eventually open up. Dressed in drab yellow, they're passing around an ornate, glowing headdress in their otherwise spartan room. You tell them what's been going on in the shop and their eyes widen. The one with the headdress mutters about how their experiment is a failure, but you're not really interested beyond their assurance it won't happen again. He sighs, hands you the headdress, and closes the door. — [item 197]

### WO-78 (winter-outpost)

The Frostguard have become a staple around town, and recruits have signed up for the town guard in hopes of a future promotion. Rumor has it that the Frostguard drink free within the outpost walls-apparently flashing a Frostguard sigil can even get a drink discount as far away as Gloomhaven.

Today, Satha and Captain Olmstead are debating the best way to deploy the best troops. Concerning rumors of a Vermling war camp massing nearby incline the Mayor to send the elite force to remove the threat.

"The Frostguard need to stay within the walls to protect our populace. We can't risk sending them into the mountains on bad intel." Captain Olmstead crosses his arms defiantly, as though there's nothing more to say.

Satha repeats the same line of argument she's tried for the last hour. "They are protecting the populace, by removing a threat before there's a greater loss of life." Olmstead looks unmoved, so Satha looks to you for help. "What do you say? You've been outside the wall most recently."

**A.** The Frostguard are ready. Send them to stop a raid before it even begins.
- Thanks to your optimism, the Frostguard are dispatched to the mountainside for a covert mission to strike down the Vermling leadership. The Vermling guards spot them coming, though, and counter-ambush from the trees, turning a stealth strike into a bloodbath. Many of the Frostguard never return, but their actions are at least enough to scare the Vermling warband off. — [Permanently remove one customAction fh-soldier card of your choice from the town guard deck.]

**B.** We can't protect them out there, and we risk losing one of our most valuable assets. The Frostguard stay put.
- You know the value of the Frostguard, and you've seen what they can do on the battlefield. But they're trained for town defense, not outbound strikes in unfamiliar territory. You lay out your concerns, and the others agree to call off the mission. With any luck, the rumors of an attack weren't true. — [sectionWeek 139.3]

### WO-79 (winter-outpost)

Some nights it's just too cold to drink at The Crater, the outdoor drinking spot where you'd find locals on any given night. That leaves-begrudgingly-putting up with the terrible service at The Boiled Crab, Frosthaven's tavern.

The Vermling proprietor Dinah Snapclaw pours you a drink while picking at a scab on her face. Before she gets to the halfway mark, a bear of a man crashes into your table, scattering your drinks across the floor.

Towering over your table is a massive Inox. "What did you say about my horns?" the Inox drunkenly shouts.

Dinah stands no more than a quarter of his height, but scampers up his coat to eye level and slaps him hard across the face. "Your horns? I wouldn't even use them as a coat rack for fear of catching fleas." She jumps down from the stunned Inox. "Now get out of my bar or you'll lose more than just your dignity-and pay for those drinks!"

The Inox sheepishly drops a bag of coins on your table without counting it, then leaves the tavern with a pitiful stumble. Barfight averted.

**A.** Rummage through the bag of coins to make sure nothing special is in there.
- You poke inside the bag just to confirm there aren't any of those ancient coins tucked away among the gold before Dinah returns. — [Select an entry to read from an available Ancient Coin loot card. If it provides only gold, do not gain it.]

**B.** Hand over the bag to Dinah when she returns to clean up the mess.
- Dinah returns to the table and throws a dishrag in your lap. "Clean it up, you're screwing with the atmosphere in here." She snatches the bag of coins off the table and heads back behind the bar to count it. — [noEffect]

### WO-80 (winter-outpost)

"You there! Come. I require assistance."

In front of you stands a portly man with a fur collared cape. The rest of his clothing show signs of travel. He must have just gotten in through the main gate, but you can't see any travelling gear or any other possessions.

"You must be wondering, who is this fine merchant named Joseph and where are all his things," the man asks pointing at himself. "I decided to move to Frosthaven and open a new venture, but my travelling assistants, you see, they all perished in the journey, and my merchandise is just sitting out there in the frozen wilderness. Can you help me carry it to Frosthaven?"

**A.** Help Joseph.
- Three hours later, you find Joseph's merchandise. The crates are heavy and frozen. The way back is long and the merchant seems uninterested in carrying anything and instead regales you with promises of payment and tells you that he invented a new dish that "will take Frosthaven by storm." Sadly, when you return, you realise that "payment" and "new dish" are one and the same, as he scoops out something called "ice-cream," and hands you each a cup. It's delicious, but unpleasantly cold. — [morale 1; sectionWeeks 163.3, 5]

**B.** Steal Joseph's merchandise and sell it back to him.
- Finding Joseph's merchandise was easy enough as it was just left lying on the road. You wonder why no Algox had commandeered it. The merchant isn't exactly pleased that you're extorting him, but agrees to pay you for his possessions. You are unfortunately barred from ever purchasing the new dish he invented called "ice-cream" from the stand he's planning to eventually open up. — [collectiveGold 10; sectionWeeks 163.3, 5]

### WO-81 (winter-outpost)

Returning to town from a scouting mission, you notice the guard towers are empty. You make a mental note to check the schedule and report the deserters to Captain Olmstead, but as you approach the gate, you discover the guards are missing from their posts, too.

Before you can sound the alarm, you hear the screams. It doesn't take long to figure out what's going on-a trio of Lurkers skitter down the street, swiping at anything in range. They must have breached the defenses while you were gone!

The Lurkers turn their attention to you, twitching and jerking in odd fits. Their eyes look hollow and their movements frenetic. Before you can take action they scamper off. It doesn't seem like they were running away from you-they're searching for something.

Oh no, surely they're not looking for the shards you found...

**A.** Focus on defense and protect the building housing the shards.
- You rush to where you've been storing the precious shard fragments. You order the guards to barricade the door and set up a defensive perimeter. Now that you're ready, you wait in apprehension for the Lurkers to approach. — [outpostAttack -5]

**B.** Go on the offensive and take down the Lurkers.
- If they find the shards, it will be impossible to stop them. You rally the town guard to regroup and launch a counter-attack. The Lurkers aren't used to navigating the winding streets of Frosthaven, and you're able to ambush small groups of them to diminish their numbers. — [outpostTarget -1]

**Résolution.**

## winter-road

### WR-01 (winter-road)

"YOU! Strong mer-canaries! You help Hurdle, yes!"

An ancient Vermling approaches from a copse of trees. From the looks of him, he's been on his own in the wilderness for a long, long time.

"Help kill evil Clovis! Ruined Hurdle's home! Mer-canaries bring justice for Hurdle! You follow, you kill, I reward!" The Vermling called Hurdle leads you to the bank of a briskly running stream, where he points a bony claw toward a large pile of sticks lying across the stream bed. "Cloooovis," he whispers.

As you watch, the malodorous beast called Clovis emerges from the water and climbs atop the dam…

It's a beaver. Clovis is a beaver. And not a very large one at that.

"Clovis dam stream," the hermit spits, "Stream flood Hurdle's home. Clovis must SUFFER, yes!"

He turns back to you and repeats his demand. "You kill evil Clovis! I reward greedy mer-canaries. Kill kill!"

**A.** Kill Clovis.
- Clovis sounds like a pretty bad guy. You decide to do this Vermling-no, the world-a favor and rid it of this nefarious beast. A single arrow is all it takes to lay Clovis to rest. Hurdle is overjoyed. "YES! Take that, Clovis!" Regarding your reward, the hermit touches you. "You lucky now," he says cryptically. "You find what you seek." — [collectiveResource 1, hide; scenarioCondition muddle; The first time any character would draw a loot card next scenario, they instead draw two cards, choose one to keep, and place the other on the bottom of the deck.]

**B.** Try to talk the raving hermit down.
- si traits outcast : You know there's no use trying to convince the stubborn hermit of the beaver's innocence. Instead you appeal to Hurdle's better nature, convincing him that the best vengeance is a life well lived, and that Clovis must live with the weight of his guilt. The Vermling nods sagely. "Wise mer-canary... You help Hurdle see truth, yes. Hurdle return gift." — [Add a plus1 sticker to one metal loot card (the card gives one extra metal when resolved).]
- si otherwise : You've been asked to do some demeaning things as a mercenary, but your pride is still above settling a vendetta against a small, semi-aquatic mammal. "Stupid mer-canaries!" The hermit rages as he scurries off. "You regret!" As you turn away, you hear a menacing chitter-almost a laugh-from the dam behind you... but when you look back, Clovis is gone. — [scenarioCondition curse]

### WR-02 (winter-road)

An ice sculpture of a hooded archer stands in a clearing between the trees. The sculpture's bow is drawn and she is affixed mid-jump, turning to fire a notched arrow at an unseen adversary. You take a closer look and marvel at the lifelike quality of the carving-if you didn't know better, you'd even say the archer looks afraid.

The snap of a twig draws your attention to an old Valrath woman standing feebly before you. She wears a rope with dangling icicles as a necklace. She looks displeased at your interest in her sculpture, and points her cane back the way you came.

And then you hear it: "Help me." The faintest possible voice... coming from the sculpture? The Valrath grips her cane.

**A.** Demand the old woman explain herself.
- si traits intimidating : After a tense moment the old lady acquiesces, twisting one of the icicles around her neck. In a flash of light the sculpture transforms into flesh and blood, and the archer falls to the ground.

She looks around, confused. "Where'd that old Valrath go?" Sure enough, the witch has disappeared. When you
Took back, the archer is sprinting away as well, and you realize the bandit made off with your coin purse. — [loseCollectiveGold 10]
- si otherwise : The woman doesn't seem afraid of your threats. — [outcome B]

**B.** This is a witch, and it's your duty to cut her down.
- The old Valrath grabs an icicle off her necklace, hurling it at you with surprising speed. She closes the distance between herself and your party, and she's on you like a demon, clawing and biting. Whatever drives her is supernatural, and it's no small task to finally put her down.

The ice sculpture was damaged in the fight, and the archer is now missing an arm. Too bad; it would've made a nice feature to drag home. — [scenarioCondition brittle, curse]

### WR-03 (winter-road)

Walking along, you see a green burlap sack sticking out of the ice. You pry it free and unwrap the contents: a tattered letter and a smaller pouch. The letter reads:

"Dear Traveler,

I fear that if you are reading this, my hiding place has been discovered. The enclosed item-an otherwise unremarkable stone-is accursed. Do not touch it, do not carry it with you, and I daresay your life would be much improved were you to return it to its satchel and bury it again for some future unfortunate explorer to suffer its curse. I repeat: heed my warning, leave this item be! It is not a treasure, but a horror I cannot convey in the few words I have here. Step past and do not return!"

You peek into the smaller pouch: sure enough, it looks like a rock.

**A.** Take the rock.
- Despite the clear warning, you uncinch the sack and pour the rock into your hand. For something buried in the ice it feels strangely warm to the touch. You roll it over in your hand and feel its heat curl up your body... it feels familiar somehow.

A wave of concern passes over you, which turns into a dark dread. This was not something you should have disturbed. You put it back in the satchel and push it down into the snow. You walk off and leave it behind, but further down the road you reach into your pocket to feel a hard lump. Seems like it won't be lost so easily. — [item 243]

**B.** Leave the rock.
- This is either the world's greatest threat or the world's greatest treasure someone is trying to protect. If it was treasure, they wouldn't have left it buried in the snow.

You push it back in the snow as deeply as the ice will allow and move on. — [noEffect]

### WR-04 (winter-road)

You're fighting sundown and trying to make use of the remaining light when you stumble over an odd piece of metal. Curiosity gets the better of you, and after a moment of digging, you've excavated it far enough to see the hilt of a sword held fast in the permafrost, but the blade doesn't want to budge. It looks to be of an older design, ornate and masterfully crafted.

You could heat it up and try to pry it free, but there isn't much sunlight left, and the rest of your journey would it be more dangerous. Alternatively, you could mark the location and wait for warmer weather to collectit.

**A.** Try to free the blade now.
- You make a small fire beside the embedded sword and try to heat the ground enough to free the blade. The sun drifts farther below the ridgeline and you're forced to work by firelight against the bitter cold. You're confident you'll be able to wiggle it free, but after significant work you hear a CRACK and the blade snaps. — [scenarioCondition wound; discard 2; item 24]

**B.** Mark the location and return in better conditions.
- You make note of the location on your map, confident that returning after the ice has softened will allow you to retrieve the weapon easily. You hustle along to your destination and hope the delay won't cause too many issues. — [event summer-road, SR-35]

### WR-05 (winter-road)

You approach the edge of a great chasm not far from Frosthaven's gates. A rickety wooden bridge, wide enough for just a single person to cross at a time, spans from one end to the other. The alternative to the treacherous bridge is a swift-looking river fed by glacial runoff down below-it looks dire at best.

Before you have a chance to decide, a hulking Algox wearing a polar-bear-fur vest steps up to block your path. He speaks in a halting staccato. "You pay use bridge. My bridge."

The Algox doesn't wait for a response before explaining further. "Legitimate business bridge. You each pay or use death-path." He points to the trail leading down to the river you'd have to ford to get across. The Algox crosses his arms and waits for an answer.

**A.** Pay to use the legitimate business bridge.
- si loseResourceType 1, material_resources : The hulking Algox steps aside and waves you through. "No run, go slow. Enjoy bridge." You're not sure if going slow is recommended for safety or overall enjoyment, but the bridge does hold your party's weight the whole way across. — [Mark one box below. When all boxes are marked, remove this card from the deck and add event WR-35 to the winter road deck.; checkbox ,]
- si otherwise : The Algox refuses to let you though, and you're forced to cross the river. — [outcome B]

**B.** Ford the river.
- si traits chaotic, resourceful : The river looks dire, but it's a manageable problem. You see the patterns in the chaotic water and strategically toss in some larger stones and branches to create a makeshift path and get across with only a few unexpected dips into the stream. — [discardOne]
- si otherwise : You try to wade through the icy river, but it's impossibly cold. The swift current takes your balance out from under you, and by the time you've made it to the other side, all warmth has left your body, and the contents of your pack are scattered. — [scenarioCondition brittle; scenarioDamage 3; All characters lost one itemSlot small.]

### WR-06 (winter-road)

A translucent Aesther wearing hunter's garb is studying some tracks on the path, and turns to catch your attention as you approach. "You there! A moment of your time!" He flags you down. "I've been searching for a Vermling by the name of Dramm. About yea high. Have you seen him?"

When you don't immediately respond, he thumbs a wicked-looking blade and continues: "You see, this particular Vermling killed someone quite dear to me, and I promised that I would return the favor." The Aesther's eyes flash a dark longing.

**A.** Agree to keep an eye out for him.
- You assure the Aesther hunter that you'll keep an eye out for the Vermling killer. He smiles.

"My thanks. I am Malak. If you do locate him I ask only that you call for me so I can finish my task at last." — [event summer-road, SR-36; removeEvent summer-road, SR-08]

**B.** No, you haven't seen him.
- You tell the Aesther you haven't seen Dramm. His eyes linger on you a bit too long, trying to determine whether you're lying, but ultimately he shrugs and accepts your statement with a disconcerting smile. You hurry on to your destination. — [noEffect]

### WR-07 (winter-road)

Walking out of Frosthaven's main gate you hear a voice hustling up behind you. "Wait, just a minute!"

You turn to see young man wearing ill-fitting armor. He powers up the trail toward you, but then needs a moment to catch his breath.

"Hi, hello-I'm Ormi. Looks like you're off to do some important mercenary... ing. I was just thinking that it might be helpful if I came along on your quest. You know, one more person to watch your back? And... maybe you could teach me a thing or two? I'd make a great apprentice."

His scabbard doesn't have a single scuff on it, and his balance looks uncertain with the added weight. He's eager, but clearly inexperienced-you're not sure how much of a liability he'll be.

**A.** Bring him along for the fight.
- "You won't regret this!" Ormi joins you for the scenario. — [At the start of the next scenario, place a numbered token (or other suitable token if all are being used) in an empty hex adjacent to any character to represent Ormi. Ormi has (Lx2)+4 hit points and acts on initiative 50 each round performing move 2, attack 2. Any character can lose one card from their hand or two from their discard pile to negate any single source of damage to Ormi.; 
If the scenario is completed and Ormi survives: Gain 1 soldier and add event WR-33 to the winter road deck.; 
If the scenario is lost or if Ormi does not survive: Lose 1 morale.]

**B.** Tell him this mission is too dangerous for him, but perhaps some later quest might be more suitable.
- You let the young man down easy, telling him this mission may be one you yourself don't return from. He smiles weakly and agrees it would be best to give it a go some other time. — [noEffect]

### WR-08 (winter-road)

The giant boughs of the willowburn tree hang low, heavy with the ice of the season. This picturesque grotto features an iced-over pond. During the warmer season, it would be fed by a waterfall, which is now frozen and anchored to the cliff face overlooking the area.

The ice over the pond is sturdy and supports your weight easily. The frozen waterfall beckons you closer with an unnatural blue light, and as you approach you can see glowing shapes moving behind the ice-it's a cave of some sort, now sealed off. The ice is much too thick to get a decent look, but you can feel a supernatural chill that turns your stomach.

The waterfall likely hasn't run since summer and has a rough surface that would be perfect for climbing. The top would put you right underneath the willowburn branches.

**A.** Make camp in the middle of the iced-over pond.
- You triple-check that the ice is frozen completely solid: the perfect place to set camp. Visibility is ideal in every direction, and you can make out the stars between the branches of the willowburn tree. You drift off to a peaceful night's sleep. — [scenarioCondition bless]

**B.** Climb to the top of the waterfall and make camp overlooking the grotto.
- The frozen waterfall provides easy handholds for climbing its surface, and before long, you're standing at the top, looking down on the grotto. You can even reach up and touch the willowburn tree branches. It looks like a great spot to make camp... before the buzzing starts. In a burst of angry yellow, thousands of bees swarm your party, driving you back down the waterfall. You're out of breath before they give up the chase. — [scenarioCondition impair; discard 2]

### WR-09 (winter-road)

As you crest a low hillock a few hours into your walk, a spray of color against the stark white landscape draws your eye.

Blood in the snow.

You draw closer to the scene, the telltale black-red pools already melted into the surface.

The blood and scratch marks around the scene show that this was no quick hunter's kill; something had a fight here, and recently.

The blood trails off into a nearby copse of trees. Following it, you discover that the trail splits at a fork in the path: the blood continues to the left alongside large tracks, though judging by the broken twigs and footprints, something also ran off to the right.

**A.** Follow the bloody trail to the left.
- A polar bear lies on the ground in a small clearing, its fur matted with blood. You loose an arrow to make sure it's dead, but the red-stained corpse doesn't so much as twitch. Approaching, you see its killer: a swarthy Orchid with wounds to match those of the bear. His breathing is labored and it's clear his injuries are beyond medical care. — [collectiveResource 2, hide]
- si traits resourceful : You recognize a medicinal plant growing nearby and use it to soothe the pain of the dying man, who uses his last words to tell you what lies along the other path. You take off quickly as he slips away. — [outcome B]

**B.** Follow the trail of broken twigs to the right.
- Three sets of small tracks lead to a blackthorn shrub, whose prickly branches quiver with fear. You part the barbed branches and see three little Orchids, barely more than toddlers. Their father defended them from a polar bear, they tell you, and commanded them to hide while he drew the bear away. Judging by the amount of blood you saw back there, you doubt their father is returning anytime soon.

You're too remote to send the children home on their own. You can take them with you, though, and bring them to Frosthaven once your business nearby is complete. — [If you complete the next scenario:
Gain 3 morale.]

### WR-10 (winter-road)

A clanking ahead causes you to take cover behind some trees. Metal banging against metal this far out into the wilderness can mean only one thing... the mechanical creatures that roam these parts are nearby. It's too cold to pick fights unnecessarily-best to hide until they pass by, and hope they don't detect you.

It's been quite a while, and the longer the clanking continues, the more something seems wrong. It's intermittent and chaotic. Cautiously emerging from your hiding spot, you sneak a peek at the machine up the road.

You were wrong-it's not one automaton. It's two-but they seem to be stuck together. Their legs push against each other, trying to push themselves apart. They struggle, gears grinding, then they slip and collapse to the ground.

**A.** They can't stand, let alone fight. Best to smash 'em while you have the chance.
- They see you approaching and know your intent. Their movements get more frantic, but while stuck together they just collapse in disarray. You watch them flail and consider feeling bad for them for a moment. Instead, you lift your weapon and prepare to strike.

A low hum gives you pause, and as it turns into a high-pitched whine, your eyes go wide. It escalates into a screech, and you spin around and dive back into the trees as the robots self-destruct. Shrapnel tears through the trees. You were fast enough to survive the explosion... but not fast enough to escape unscathed. — [scenarioDamage 3]

**B.** This is a rare chance to study how the machines work without getting sliced to pieces. Get closer and try to understand why these two are stuck together.
- You approach the two creatures cautiously, weapon sheathed. They freeze as they see you approach, and you make a show of your empty hands. "THREAT ASSESSMENT... MINIMAL." One of the machines screeches and turns away from you.

They don't appear to be attached or tied together. Their metal bodies just seem... unable to move away. You watch as they activate cutting tools, slice off the stuck parts of each others' bodies, and free themselves. They hobble away into the woods.

Sorting through the remains, you find the metal piece that was causing all the trouble. — [item 167]

### WR-11 (winter-road)

For as far as the eye can see, the view is the same: nothing but Kivak, pack animals known for their rocky skin and prominent horn. Hundreds, packed in together for warmth or comfort, block the path ahead of you. As you approach, they stop their grazing in an eerie unison, their heads turning in perfect concert. They refuse to part to allow you passage.

A Quatryl shephard in muddy overalls steps forward from the crowd. "Yep. They'll let you through, but they want something in return." The Kivak blink in unison. You look at him, not understanding. "It's a Kivak hive. All linked up," he says, as if this clarified things.

He rolls his eyes. "Harrowers... they's a bunch a bugs that all work as one thing. Savvas is thinking rocks. Heck, even humans're just gray worms swimming around in a skull driving a skeleton around. This here's a buncha Kivak all as one. Anyways, they want something first." The animals part, leaving a single member of their group staring at you in the center of the clearing.

"That one wronged the others. They want you to kill her." He shrugs. "I understand 'em, but I can't say I understand 'em." The Kivak waits, unblinkingly.

**A.** Kill the Kivak.
- You cut the doomed Kivak down. It doesn't move or cry out, having seemingly accepted its fate. The remaining Kivak part and allow you to pass, no longer interested in the proceedings. The shepherd mumbles as you go: "Most Kivak just want to eat dirt and grass. O'course I get the weird ones." — [noEffect]

**B.** Refuse and force your way through the sea of animals.
- si traits outcast : You don't know what this solitary Kivak did to wrong the others, but you understand rejection by your peers. You grab the Kivak and push through the herd. Once on the other side, the reject snorts in thanks before wandering off. — [battleGoal 1]
- si otherwise : You ignore the lone Kivak and the crazy shepherd, instead pushing through the herd. They stand strong, and their stone skin makes passage akin to squeezing through a tight cave. Finally, you emerge exhausted on the other side of the herd. — [scenarioCondition impair; scenarioDamage 2]

### WR-12 (winter-road)

Blown off track by the winter winds, you come across a monolithic door deep-set into the mountainside. You knock on the towering, gem-crusted stonework, but it feels so thick you can't even be sure the sound carried through. Whoever-or whatever-created it made sure it was impervious to both the elements and unwanted guests.

An inscription is written in a language you can't easily make out. A receptacle on the doorframe looks as though it wants an offering. But what would fit?

**A.** Apply power to the door's receptacle (requires "Charged Core" campaign sticker).
- You press the Charged Core into the doorframe's receptacle and it mounts with a satisfying click. It's clear this isn't the right object: the contours are all wrong, and the core barely fills half the gap-and then it just happens: a spark of light, and the door rumbles itself open, shaking off ages of dust and ice.

Inside is a modest chamber anda single pedestal. On it, you find a gnarled wand emblazoned with the symbol of the Orchid High Council. — [campaignStickerReplace uncharged-core, charged-core; item 232]

**B.** Review the inscription.
- si traits educated, orchid : The writing is archaic, but you can piece together the majority of the meaning. You recognize the sigils as that of the Orchid High Council-this must be a treasure vault.

The writing reads: "Herein lies the treasure of the Orchid Keeper of Joy." — [experience 3]
- si otherwise : The writing looks floral and the cursive is very pleasing to the eye, but you can't make out any meaning, despite your efforts. — [noEffect]

### WR-13 (winter-road)

A thick fog rolls across the trail, and before it fades, you're well and truly lost. Peering through the dissipating mist, you find yourself in a lush forest unaffected by the winter snowfall. Flowers bloom, rabbits curiously observe you from a distance, and the sharpness of pollen floats on the air. You pull the warm hides and furs off and enjoy the summer-like atmosphere.

With the initial delight wearing off, you realize you're not sure quite where you are, or how to get from here to your destination. In fact, this whole region strikes you as something of a maze: each corridor between the trees seems deliberate, as though it's trying to lead you somewhere... or keep you from something.

**A.** Your perception feels manipulated; cobble together what you can to lead the way.
- si traits resourceful : You pull a hank of rope from your pack and tie it to a branch, unspooling it with each step you take. With some experimentation you soon locate the source of the anomaly: a lush grotto. — [unlockScenario 113; You may attempt this scenario immediately.]
- si otherwise : You have nothing to rely on. After hours of hiking you finally find the dense fog that spits you back onto the winter trail. — [drawAnotherEvent winter-road]

**B.** Lean in to your instincts to help you through.
- si traits chaotic : This trickery means nothing to you. You focus on what's real-the currents of air against your skin and the babbling of water in the distance. And your gut, of course. You charge through without hesitation. — [unlockScenario 113; You may attempt this scenario immediately.]
- si otherwise : Lush forest turns to bramble thickets as you try to navigate through. After hours of hiking, you welcome the heavy fog that spits you back onto the winter trail. — [drawAnotherEvent winter-road]

### WR-14 (winter-road)

A pool of warm water invites your party to take a break from the trail. It gurgles tiny bubbles from some unknown source, and you can feel the warmth as waves of steam push back the snow around the water's edge. A few minutes of careful investigation reveals that the water is the perfect temperature: warm enough to relax, and not hot enough to burn.

**A.** Soak in the warm water and enjoy this peaceful respite.
- You and your party sink into the warm water, stretching out and letting the heat ease sore limbs. The snow continues to fall around you, sizzling on the water's surface as it descends between the tree canopy, and you can't help but feel at peace. — [battleGoal 1]

**B.** Dive beneath the surface to investigate the source of the heat.
- You plunge into the water and push downward to the source of the heat: a mechanical device embedded deep in the natural rock. It's malfunctioning, throwing off enormous amounts of energy.
- si campaignSticker uncharged-core : The metal core you're carrying reacts to the machine, drawing the heat into itself and sparking back to life. — [campaignStickerReplace charged-core, uncharged-core]
- si otherwise : The scalding liquid burns you as the unstable device flares with heat. — [scenarioCondition wound]

### WR-15 (winter-road)

You're traveling along a narrow path skirting an icy crevasse when you round a bend and see two fur-wrapped human figures struggling to push a large wooden crate over the edge. They notice you and make one last unsuccessful effort to kick the box down into the crevasse before sprinting away. You shrug and take a look at what they left behind.

Prying open the lid of the nondescript crate, you find a pile of crumbled rocks with an unmistakable sheen-this is a Savvas corpse. No wonder those two didn't want to be caught.

**A.** Apply power to the corpse (requires "Charged Core" campaign sticker).
- You apply the Charged Core to the center of the mass of rocks and watch a flicker of red permeate the dead Savvas' chest. After a moment it stretches itself out of the crate and looks at you, startled.

"Who are you? Where am I?"

You explain all that you know and it shakes its head. "Those untrustworthy brigands. Find me back in Frosthaven, and I'll see you're rewarded." — [campaignStickerReplace uncharged-core, charged-core; event summer-outpost, SO-45]

**B.** Give the remains a proper burial.
- si traits savvas : The Savvas in your group nods solemnly, knowing the remains must be returned, per tradition, to the Savvas' home under the Copperneck Mountains. You take a small detour into the foothills, delivering the remains to the closest Savvas patrol, and they thank you for returning one of their own, offering you gifts in gratitude. — [collectiveResource 3, hide]
- si otherwise : You do your best to dig into the ice for a proper burial, but don't make much headway. You ultimately push it down the same crevasse the deckhands chose-a fitting end for the rocks. — [noEffect]

### WR-16 (winter-road)

Screaming is usually a pretty good indication something is wrong, and an Algox battle cry is a good reason to hurry up and get involved. Breaking into a full sprint through the snowy road, you quickly find an overturned cart surrounded by bright white Algox hides. A short distance away, you spot four Algox bandits attacking a Valrath.

You shout to distract them from the bloodied Valrath. The good news is it worked-they stop attacking the Valrath. The bad news is that it worked-they're now very focused on you.

They growl as you circle each other, both groups waiting for the other to make a move. The Valrath whimpers in pain between you.

**A.** Don't let any of these bandits near the injured traveler. Take up a defensive position around the Valrath.
- Your top priority is to defend this Valrath. You take up a defensive position and bear your weapons. The Algox initiate a few advances, but seeing your resolute defense of the traveler, they break off, collect the hides from around the cart, and retreat into the woods. Once you're sure it's safe, you check on the Valrath. The wounds are too severe and you can't tend to them fast enough. You search the body-the dead have no need for material possessions. — [item 231]

**B.** The best defense is a good offense. Charge in and bring the fight to them.
- You charge at the Algox, hoping to drive them off quickly so you can come back to tend to the Valrath. These towering bandits are holding their own, putting up a ferocious fight, when they suddenly flee into the woods. Confused, you turn around just in time to see a fifth Algox dragging the Valrath into the woods. You try to track them, but the robbers are very adept at covering their tracks in the snow, and you soon lose the trail. The Valrath might be gone, but the overturned cart is still there. — [resource 1, hide; loseMorale 1]

### WR-17 (winter-road)

A gnarled Orchid stands in the middle of the road, watching you approach. A ratty cloak barely covers her shoulders, but she doesn't seem to mind the cold air. She beckons you closer, then quietly recites something under her breath.

"May your words never falter,
When you face the crystal altar,
They will not agree..."

She pauses before finishing, staring you down with deep blue eyes and urging you to step within whispering distance.

**Résolution.** Choose one player now to hear the secret. Hand the card to them to read the conclusion.
- The Orchid leans in close and whispers something only you can hear. — [STOP READING THIS CARD ALOUD. THE CONCLUSION IS FOR YOU AND YOU ALONE.]
- "-but speak Option Sea." She nods, then continues on her way.

As though in some kind of trance, you cannot reveal the information to your companions. They ask what you learned, you simply respond, "Nothing important." — [You may only reveal the contents of this card when the time comes and you are faced with the crystal altar.; event winter-road, WR-34]

### WR-18 (winter-road)

"Mer-canaries! You help! Help Hurdle, yes!"

The snow-wizened Vermling calling himself Hurdle rushes up to you with such speed that you think he might attack, but he stops short, waving his arms indignantly.

"Tonight is soup! Jeremy hide food for soup night, but forgot hiding spots. STUPID Jeremy!" Hurdle shouts at a tree behind you. Following his gaze you see Jeremy, a red squirrel, sitting on a branch. Jeremy chitters back angrily, clearly masking embarrassment.

"Stupid Jeremy lost food, and now finding it is up to Hurdle. Hurdle… and greedy mer-canaries!" Hurdle grins, sweeping his arm to indicate a nearby clearing. "Jeremy leave food all over! I reward mer-canary who digs up most! Berries, and nuts, and eggs…" Hurdle pauses, scrunching up his nose. "On second thought, don't dig up eggs."

**A.** Help Hurdle dig up Jeremy's hidden food.
- You sigh and heft your shovel. You suppose this is what they mean when they say "No job is too small." — [All characters each take one turn drawing as many cards as they want from the monster attack modifier deck, one at a time, until they choose to stop. If a character draws a null card, they've unearthed an old egg, and their number of drawn cards is considered 0. Shuffle the entire monster attack modifier deck between each turn.; 
Characters are then awarded the following, based on who drew the most cards (tied characters gain the full rewards of their shared rank):

; 1st: Gain 12 experience.; 2nd: Gain 6 gold.; 3rd: Gain 2 lumber.; 4th: Gain 1 hide.; 
If you collectively drew at least [Cx3] cards, Hurdle is overjoyed: add a plus1 sticker to one axenut loot card (the card gives one extra axenut when resolved).]

**B.** Offer to share your own rations instead.
- You're a sell-sword, not a sell-shovel. Still, you're happy to bail Jeremy out of an embarrassing situation, so you volunteer some of your own supplies. Hurdle snatches up your offering and scurries off in a huff, muttering that next time will be "Jeremy soup." — [discardOne]

### WR-19 (winter-road)

ding, dING, dING, DING! A lone bell rings from somewhere down a crevasse. You make your way down the mountainside and find a metal vessel mostly-buried at the bottom. Attached to the top of the vessel and floating without explanation is a red canvas balloon large enough to fit a building inside.

DING! DING! DING! A brass bell clangs for your attention-sounds like someone inside needs your help. With a crank, the hatch pops open, and a hiss of air passes through.

"Thank you!" A stocky Quatryl woman crawls out of the hatch. "My aeronautical hit some rough clouds, and I couldn't blow my emergency hatch. Been a while... I tell you, that bell was the best investment in this thing-I use it more than the steering wheel!" She looks around. "Was worried I was being rescued by a bunch of Lurkers. I'm strictly opposed to being a snack."

She pulls a device from her pocket and scans the horizon. "It's actually a decent hour to get back into the sky... could I impose on you a bit more to dig out my crash landing in exchange for a ride closer to your destination?" She gestures into the confined space of the aeronautical.

**A.** Help her dig out the remainder and set the aeronautical back into the air without you.
- si traits strong : The Quatryl waves her thanks and seals the hatch as you dig out the last of the aeronautical. A burst of flame erupts from the top of the craft, inflating the red canvas balloon. Flapping metal wings unfurl and it vanishes majestically into the distance.

A few minutes later you think you hear a phantom ringing of a bell. Probably nothing. — [noEffect]
- si otherwise : You eventually pry the aeronautical free, but the effort takes its toll. By the time the Quatryl seals the hatch for takeoff the sun is setting. — [discardOne]

**B.** Take her up on the lift-what's the worst that could happen?
- You dig out the aeronautical and cram into the restricted interior. The Quatryl just barely seals the hatch with you all inside and struggles to start up the machine with the extra weight. It's claustrophobic, but after it gets airborne much of the terror subsides. The descent is violent but you arrive in one piece closer to your destination. — [All characters without trait quatryl or trait vermling start the next scenario with impair.]

### WR-20 (winter-road)

The sky has turned a perfect, uniform gray as the snowfall of a blizzard blots out any vision more than an arms-length ahead. The flurries hide his presence until you're right on top of him, but seated in deep meditation is an Orchid. While they have a frail humanoid appearance, they gain the majority of their sustenance from direct contact with the ground as a plant would, growing beautiful crystalline structures across their skin if they remain sedentary. Judging by the length and prominence of the crystals on this Orchid's head and arms, he's been seated here meditating for a very long time-perhaps years.

Although he shows no signs of noticing, the snow has begun to accumulate on him. Unfortunately the weather has left you turned around and without a bit of help you're as likely to be heading away from your destination as toward it.

**A.** Wake the Orchid to ask directions.
- si traits orchid : You begin a low, lilting hum. Orchids use it as something of a reverse-lullaby, a melody to gently wake someone in deep meditative slumber. The Orchid slowly rouses itself to the tune, opening one eye with a smile. After a long, dramatic stretch he's happy to provide directions to your destination. — [experience 5]
- si otherwise : You brush the snow off the Orchid, then tap gently on his crystalline head. That leads to more insistent knocking, and finally a light shake. When he finally jolts awake, he's startled and furious. You do your best to apologize, and he points you in the right direction. — [noEffect]

**B.** Leave the Orchid to his meditation and find your own way.
- si traits chaotic, resourceful : The sun is gone, and the world is a sea of white, but you are at home in the confusion and know exactly how to handle the situation. You trace your steps back the way you came and reorient yourself based on your rapidly fading footprints. It's a cold trip but you make it to your destination. — [scenarioCondition brittle]
- si otherwise : It can't be that difficult to find a way through this blizzard. You head back the way you came for a few steps, then strike out toward what you're sure is the right direction. It is not, and by the time you've determined where you are, you're numb with cold. — [scenarioCondition brittle; scenarioDamage 2]

### WR-21 (winter-road)

You can hardly see the path ahead of you in the storm, so it's a surprise when you nearly run into a woman coming the other way down the road. Startled, you ask if she needs help. "Funny you should offer-it's actually about to clear up." As she says this, the winds calm down and the air clears to reveal a middle-aged human draped in layers of fur.

"I'm a seer. Or rather, an apprentice seer. I got a bit lost running an errand for the Sanctuary. I try not to peer into the future for my own sake, but I admit I was a bit nervous back there. As always, I should have trusted in the Great Oak's path for me."

She catches her breath before continuing. "Thank you for your concern, but I'll be alright. If you'd like, though, I'd be happy to share what the future holds for you."

**A.** Tell her you'd like to know what your future holds.
- "Well… I see much violence in your lives," she tells you. "With your sort, it can be hard to see far into your future, since so many paths lead to your death. But I'll tell you what I can, and I'll hope that will keep you alive through today." — [At the start of the next scenario, before selecting ability cards for the first round, reveal the top card of all monster ability card decks.]

**B.** You trust the path the Great Oak has for you. Offer to make a donation to the Sanctuary instead.
- si loseCollectiveGold [10xC] : "Only if you can spare it," she responds. "May the Great Oak bless you, and may you always trust in its path." As you depart, the wind picks up again, obscuring your vision in a snowy haze. — [scenarioCondition bless:2, ward]
- si otherwise : You offer all you have, which isn't much. The apprentice Seer shakes her head. "The Sanctuary will thrive with or without your gold. May you always trust in the Great Oak's path." As you depart, the wind picks up again, obscuring your vision in a snowy haze. — [scenarioCondition ward]

### WR-22 (winter-road)

Now this is something you don't see every day. The biggest Algox you've ever seen is locked down in a heated battle with an even bigger metallic automaton with eight arms, each delivering vicious blows to the other. As you watch, the Algox roars and rips off one of the robot's arms, turning it against its owner as a makeshift club. The machine answers with a quick stab from a stinger hidden in one of its remaining arms, driving the Algox into a frenzy. With a wild swing the Algox loses her grip on the severed arm, causing it to fly through the air and land at your feet.

You step back, but not before the pair notices you and comes to a standstill. In this unpredictable wilderness, the only constant is the axiom of "kill or be killed". Your presence has unbalanced the equation, and tension ripples through the air as everyone waits to see who will make the next move. It's probably best to join forces with one of them, before they both turn on you.

**A.** Side with the Algox.
- You join the Algox, following its example and striking the automaton with its own severed arm. The robot turns its attention to you, stabbing wildly with its stinger. The Algox seizes the moment, dealing several devastating blows that rend limbs and armor until-with one final twitch-the machine stops moving. As the Algox calms down, she takes a moment to measure you. Judging that you won't turn on her as well, she simply turns away, returning to the wilderness and leaving you to tend your wounds. — [scenarioCondition wound; item 226]

**B.** Side with the robot.
- You toss the arm back to its mechanical owner, watching in awe as some mysterious force guides the arm through the air, reattaching it seamlessly to the machine. Encouraged by the sight, you join the robot in its attack on the Algox. She puts up a great fight, trading blow for blow, but in the end, your combined might is enough to put her down. With one final wail, the Algox falls, tumbling onto the bloodied snow. Its task finished, the automaton lumbers away without a sound, its optical sensors swiveling to give you a long, ponderous glance as it passes by. — [experience 5; scenarioDamage 2]

### WR-23 (winter-road)

A thin wisp of smoke drifts over the treeline. Your senses are dulled by the cold and the wind, but it looks like someone's built a campfire way out here. Curiosity piqued, you're about to head toward the smoke when a voice rings out behind you.

"T-turn around and d-drop your weapons."

You turn to face your mugger. A half-frozen Valrath man stands before you pointing a bow. Everything about him suggests a traveling merchant, except for the crudely cut animal hide thrown over his shoulders-the horse that brought him here, if you had to guess. Precious few arrows rattle around in his expensive-looking quiver.

"F-food," the Valrath says. "G-give me your food. NOW!" His hand shivers on the bowstring.

**A.** He picked the wrong group to jump. Take him out.
- He must really be desperate to jump armed mercenaries who have him outnumbered. You draw your weapons and finish what the cold started. The merchant's camp-the wagon that carried him past Frosthaven and into the wilderness last season-has few valuables that haven't been spoiled, but you manage to find a few baubles that you might trade to a less unlucky merchant back in town. — [collectiveGold 20]

**B.** He seems like he needs the food more than you do. Give him your rations.
- It's long past merchant season; the poor guy must have gotten lost on his way to Frosthaven all the way back in summer. You toss him what food you have and point the way back to town. The Valrath drops his bow and starts bawling in gratitude, wiping the tears from his face before they freeze. You turn back to the path, happy to have saved this man's life. You can't eat good feelings, however. By the time you finally arrive at your destination, your stomach is rumbling. — [discard 2; morale 1; soldier 1]

### WR-24 (winter-road)

The wind roars just outside the mouth of the shallow cave where you've stopped to rest. You know you should get moving, but the swaying of the trees outside reminds you of the morning's miserable hike through the razor-sharp gusts, and of the hours left ahead of you once you move on from your comfortable seat by the fire where you've spread your equipment to dry.

You're debating the merits of a short nap when an ominous rumbling disturbs your musings. A crack spreads quickly over the rock ceiling above you. You glance at your gear drying by the fire, but the groaning ceiling makes it clear that you don't have time to pack up.

**A.** Grab what you can and leap out of the cave.
- You scoop up whatever equipment you can hold and dive away just as the cave collapses. You're safe for now, but you weren't packing for vacation; the gear you left behind could be the difference between life and death later. — [All characters choose one of their non-itemSlot small items, and these items cannot be equipped next scenario.; All trait nimble characters may choose one of their itemSlot small items instead.]

**B.** Squeeze against the back wall and hope to tough it out.
- Without that gear, you're as good as dead anyway. You pull your digging tools toward you and flatten yourself against the back of the cave, where you hope the rock is the strongest.

Sure enough, the rockfall leaves you with only a few bruises, and you're able to recover your gear after a bit of digging. Digging yourself out, however, will be more of a chore.
- si traits armored : [discardOne]
- si otherwise : [discard 2]

### WR-25 (winter-road)

Your trek through the frozen tundra is a harsh reminder of why traveling during the winter is always a bad idea. As you crest a hilltop, you begin to notice the snow swirling more rapidly, despite the lack of wind. You gaze around as the horizon quickly slips into a blanket of white. Suddenly, an Algox bandit steps out from the trees at the base of the hill and roars. She seems intent on killing you, probably to take everything of value from your corpse.

**A.** Maintain the high ground to give yourself a positional advantage in the coming fight.
- As you wait for the bandit to approach, hidden Algox materialize out of the snow on all sides and catch you completely off guard. The ensuing fight is brutal, but you manage to drive off your attackers. — [scenarioCondition brittle; scenarioDamage 2]

**B.** The snow-covered hill is pretty steep, but you may be able to escape the Algox if you move quickly enough.
- si building sled : You clamber onto the sled and race down the hill as quickly as possible. You barrel past the bandit to the sound of a chorus of roars coming from behind you. Your sled crashes near the bottom of the hill. It'll need repairs, but at least you're alive. — [loseCollectiveResource 1, lumber]
- si otherwise : Charging down the hill, you see the bandit chanting with her eyes closed. You sprint past her as the chanting continues uninterrupted. You reach the bottom of the hill and catch your breath. The snowstorm is subsiding, but you feel an odd sensation creeping down the back of your neck. — [scenarioCondition curse]

### WR-26 (winter-road)

You've been hiking for a long time. In fact, you should have reached your destination long ago, but still the path stretches on ahead.

Now that you think of it, you're certain you've seen that copse of trees before.

After another hour of telling yourselves that the destination must be around the next bend, you're forced to admit it: you're lost.

You pause to weigh your options. It might be better to stop and orient yourselves once the stars come out... but your supplies are already dwindling from the overlong journey, and waiting for nightfall would take up valuable time you don't have.

**A.** Press on-it's got to be around here somewhere.
- You don't have time or supplies to waste. You set forth with renewed vigor and are eventually rewarded: you emerge from the underbrush at the top of a hill to behold a magnificent view of the surrounding wilderness. Not only does it set you on the right path, it fills you with a sense of wonder. — [inspiration 1; discardOne]

**B.** Camp until night and try to navigate by the stars.
- You wait until nightfall-it's not a long wait this time of year. You peer through the rippling aurora as the stars emerge, trying to make sense of where you are
- si traits chaotic : Yes, the darkness of night is definitely more your thing. You embrace the uncertainty of the situation and follow your gut. It doesn't lead you astray. — [inspiration 1]
- si otherwise : You think you've got it figured out... until you realize the constellation you thought you were following isn't even in the sky this time of year. Hopes dashed, you make camp and try again in the morning. — [scenarioDamage 2; outcome A]

### WR-27 (winter-road)

This winter day has been a good one for travel, with little snowfall and not a creature in sight. The only sound is the snow crunching as you progress toward your destination. But now, even your footsteps grow eerily silent.

One more step and a flash of light erupts from underfoot, searing pain ripping through your body. You discover you're standing in what appears to be a runic minefield-a dangerous tool of wars from ages past. You see a pack of Snow Imps descend from the trees, chittering in glee at your misfortune.

**A.** Attempt to navigate the runic minefield:
All characters individually choose a color of rune to move through right now, then resolves the effect on the back of the card (trait arcane characters pick two and resolve whichever effect they prefer)-PURPLE, WHITE, or PINK.
- [All characters resolve the following individually based on their choice:

]
- purple : Intense light blinds you, and you need to be led out of the minefield. — [Start the next scenario with disarm.]
- white : Where did your legs go? And why do you feel sick... — [Start the next scenario with wound, poison, and invisible.]
- pink : This isn't so bad. Well, your legs are completely numb, but other than that... — [Start the next scenario with immobilize.]

**B.** Go back the way you came and take the long way around.
- You feel ashamed as you retreat, but you'd happily trade the delay for not having to walk through any more of those mines. It seems like the Snow Imps, however, do not plan to forget your shame so easily, and they harass you all the way to your destination. — [discardOne]

### WR-28 (winter-road)

An old man, conspicuously out of place, stumbles toward you on the road. He has a thick blindfold wrapped around his eyes, and he taps his way down the path with a walking stick.

"Is someone there?" he calls out, the picture of feebleness. "Could you help me? I've walked this route for ages, but I seem to have gone a bit off course. So many ne'er-do-wells about." You offer to lead him back to wherever he came from, but he waves you off and pulls a small brown envelope from his breast pocket. "No, I'm quite alright. But could you deliver this to my grandson? He's not far off the road just ahead. He'll take care of everything from there."

It's right around where you were going anyway, so you accept the envelope and part ways. A few paces further down the road you realize you didn't catch his grandson's name, but when you turn back to inquire, the old man is nowhere to be seen.

**A.** Read the contents of the envelope.
- You slip a finger inside the envelope and peek at the contents. in scrawled handwriting it reads, "These are the last idiots I'm sending you today."

You're not able to find the old man, but you avoid whatever awaits you at the delivery site. — [noEffect]

**B.** Deliver the envelope unopened.
- The delivery location turns out to be a narrow cave that requires a bit of squeezing to enter. You call out when you get inside, but instead of a grandson waiting for an envelope, you find the needle-like teeth of a half-dozen Abaeli. They spring on you, tearing at your skin in an effort to collect an easy meal.

The ambushers weren't expecting battle-hardened mercenaries, though-after some unpaid work, you finish off the last of the creatures.

You open the old man's envelope to find a scrawled note:
"These are the last idiots I'm sending you today." — [scenarioDamage 3]

### WR-29 (winter-road)

The original settlers of Frosthaven needed a means of directing people back to the outpost in harsh conditions. Maps of the icy north were incomplete and normal signage would be quickly lost in the snow, so the founders turned to other means. Mounted beside the road is one such tool: a tall metal flagpole painted with a prominent red stripe down the side.

The pennant that flapped in the wind has long since blown away, but the metal post itself has held up well. A sign mounted to the side points the way toward Frosthaven, allowing even weary travelers to find their way to safety.

You're about to continue on to your destination when a realization strikes you: that's not pointed to Frosthaven at all! Someone has altered the sign's direction to point down a trail off the beaten path.

**A.** Correct the sign.
- You adjust the sign away from the odd little trail it mistakenly points to. It's difficult to make out, but you almost think you could hear someone cursing under their breath from the tree line. At least other travelers won't lose their way in the future. — [noEffect]

**B.** Follow the sign's incorrect directions to see where they lead.
- Following the trail away from Frosthaven, you get an eerie feeling of being watched. Whenever you turn to look, though, there's nothing but snow and trees. The trail goes cold as it leads down into a ravine and eventually dead-ends against a sheer cliff face. You start to head back to the main path when you're confronted by a group of hungry-looking Vermlings, weapons drawn.

It's a fine ambush, but they weren't expecting mercenaries traveling to a mission. You make short work of them and correct the signage when you return to the marker pole. — [scenarioDamage 2; experience 5]

### WR-30 (winter-road)

The sun is disappearing behind the mountains for the evening. You set your pack down on a rock embedded in the snow and start setting up camp.

CRACK! The weight of your pack was just enough to break the rock free of the snow and ice, creating a small avalanche and sending your supplies tumbling off a cliff.

Winter days are brutally cold, but without a source of warmth, winter nights are deadly. You're unprepared in unfamiliar territory, sunlight is dwindling, and you can already feel your fingertips going numb. If you don't find a way to warm up or find a way through this darkness, you're going to have a rough night.

**A.** Search the remains of what you brought with you for a way to generate heat and light.
- si traits resourceful : You are able to stretch the meager supplies and keep everyone warm through the night. — [noEffect]
- si otherwise : You have to make some hard decisions, but it's this or freeze. — [All characters start the next scenario either discarding one card with fire or light or suffer damage 3.; Also infuse ice at the start of the next scenario.]

**B.** Give up and hike back to Frosthaven.
- You'll never make it through the night. The only way to keep warm is to keep moving, and without your supplies there's nothing you can do but turn back. — [discard 2; drawAnotherEvent winter-road]

### WR-31 (winter-road)

You come across a man who appears in the middle of a mental breakdown. He screams himself hoarse while stabbing at the frozen earth with a trowel. You ask him what's wrong.

"I just need to get through this layer of frost. They're still good under there, they're just out of reach!" You tell him you have no idea what he's talking about.

"Radishes! I have a buyer who is willing to pay enough for me to retire on if I can deliver today, but all of my radishes are just out of reach... Just. Under. This. Ice!" He smashes the trowel against the frozen ground.

**A.** Tell him where to find some discarded radishes.
- You tell him where there's a sack full of discarded radishes back in Frosthaven. His eyes light up, and he breaks out into a sprint to retrieve them.

"Thank you!" he calls back over his shoulder. "I can't thank you enough!" He disappears in the distance, and you hope he finds what he's looking for. — [removeEvent winter-outpost, WO-11]

**B.** Help dig out the radishes from the iced-over ground.
- You kneel on the ice and start digging. After more than two hours in the cold, you survey the haul: three malformed radishes between the lot of you. He resigns himself to failure and thanks you for your time before wandering back toward Frosthaven. — [discardOne]

### WR-32 (winter-road)

Crackles of energy pulsed through the air for more than an hour as you traveled, and now you've found their source. An Aesther, a being of energy with tousled clothes and long black fingernails, is carving runes into the air, shouting at the winter sky. The flourish that finishes each rune sends off crackles of purple static and the ground shows scars of fire emanating from where the Aesther stands.

When you approach, the Aesther spins to stare at you, and you recognize the Pain Conduit. "You feel it, don't you! A massive creature, so full of pain and suffering-and it is so close!" Their black eyes flash intensely. "I will find it! I will consume its agony!"

This sounds precisely like the sort of thing you want no part of, and you do your best to back away slowly. Doing so does not sit well with the Pain Conduit, however, who curves their long fingers into an arc, thrusting them at you with a scream. "Perhaps I just need someone else as a focus..."

The feeling of splashing into a pool of hot water boils over your skin, and in an instant, you are somewhere else...

**Résolution.** Flip over this card.
- The world around you is polluted, and each gasp of air draws in more sulfur than anything worth breathing. Getting to your feet is a struggle, and a thick fog of orange obscures the sun. The mechanical grinding of metal on metal punctuates the landscape and pipes belch soot with a terrible rhythm. The only glimpse of hope is a swirling purple portal leading back to the world you knew, wobbling unstably.

The Pain Conduit scratches at the ground, throwing sparks of purple against the iron floor: "Yes! This entire plane wails out to me in pain. Its inhabitants smothered and choked it into a horrible death. Perfect!"

THUMP. THUMP. THUMP.

Lumbering out of the orange smoke drops the largest metal foot you have ever seen. It could fit an entire longhouse inside it. You freeze in sheer horror.

... and then a second foot joins it. The legs jut up like massive trees into the sickly fog. A light, shining from the direction of what you assume is the monstrosity's head, cuts down through the mirk, illuminating you.
- Option A : [Jump through the portal. Read section 125.1 now.]
- Option B : [Shove the Pain Conduit through the portal and jump in behind. Read section 163.5 now.]

### WR-33 (winter-road)

Walking out Frosthaven's main gate, you see a shimmering, armor-clad man at the top of the ridgeline. He jumps from an incredible height, landing powerfully on a bended knee, a single fist touching the ground. Drawing himself back up you recognize the face.

"Hello, fellow mercenaries! It is I, Ormi!" If this really is the novice fighter you brought along to a fight, he's improved his capability in incredible time. His voice booms with confidence: "Perhaps you'd have room for one more on your quest?"

He sees your awe-struck reaction and sweeps his voluminous hair back with a stroke of his broad arm. "If you're concerned about splitting the loot, have no fear; I'll give up my share. I'm in it just for the adventure!" His perfect teeth gleam in the sunlight.

**A.** Bring him along for the fight.
- Ormi looks delighted, his broad chest swelling with excitement. "Ah, just like the old days!" — [Play the next scenario as if you have one more character than you do, or, if you have four characters, increase the scenario level by 1.

; At the start of the next scenario, place a numbered token (or other suitable token if all are being used) in an empty hex adjacent to any character to represent Ormi. Ormi has (Lx2)+8 hit points and acts on initiative 30 each round performing move 2, attack 4. Any character can lose one card from their hand or two from their discard pile to negate any single source of damage to Ormi.; 
If the scenario is completed and Ormi survives: Treat all bonus experience and gold conversion as two levels higher (not counting any increase from this card).; 
If the scenario is lost or if Ormi does not survive: Lose 1 morale and 1 soldier.]

**B.** Tell him this mission won't be of interest to someone of his prowess, but perhaps some later quest might be more suitable.
- He takes it in stride: "No matter, friends. There will always be a greater battle. I will train until we meet again!"

Ormi begins doing one-handed push-ups at the side of the road. — [noEffect]

### WR-34 (winter-road)

The snow is driving harder than usual, forcing you to seek shelter under a forest canopy. An old oak tree gives the best cover from the sleet, and you set up camp under the safety of the branches.

Before you can make camp, you spot it: a perfectly circular clearing around a single chunk of glowing crystal. Unlike the snowy landscape around you, this area has a warmth to it, and the grass grows green. The polished rock looks meticulously carved into a smooth platform, and a candle has been placed on it... someone has made a crystal altar.

An inscription on the altar reads:

I stretch to the sky,
a cool blanket for my children from the sun.
Rolling hills of blue-green,
white peaks my winter armor.
Hear my call. Who am I?

You can't explain how, but the crystal altar pulses its glow, seemingly waiting for your answer.

**A.** A mountain.
- The altar glows with a firey intensity. It starts pleasant but quickly becomes uncomfortable, then dangerous. It splits and hot magma flows across the clearing. You retreat, shocked, into the snow-at least you know how to deal with ice. — [scenarioCondition stun]

**B.** A forest.
- The altar splits open, and vines and tendrils burst forward, wrapping around your limbs and tearing at you. You're forced to retreat, and you barely make it away with your lives. — [scenarioCondition brittle, impair]

**C.**
- Just as the old Orchid woman predicted, you knew the right answer to the riddle. The curse is lifted and you're able to speak freely once more. The crystal itself fades, the light gone from it. At a touch it crumbles away, revealing a robe similar to that one the old Orchid woman was wearing so long ago. — [item 47]

### WR-35 (winter-road)

You approach the edge of a great chasm not far from Frosthaven's gates. The rickety wooden bridge has been retrofitted with additional ropes and chunks of metal that don't seem to do much structurally, but are certainly... there. The whole affair has been painted with a metallic gold paint that looks gaudy at best.

It's either this bridge or a swift-looking river fed by glacial runoff below. Before you have a chance to decide, a hulking Algox wearing a trench coat made of polar bear fur with gold threading steps up to block your path. "Welcome my bridge! You best customers."

He continues, with a broad smile. "Legitimate business bridge, see?" He points to the gold-painted railings, still on the verge of collapse. "Okay, enough social talk. You pay now or use death-path down there." He crosses his arms and waits.

**A.** Pay to use the legitimate business bridge.
- si loseResourceType 1, material-resource : The hulking Algox removes a velvet rope and waves you through. "Enjoy bridge. Such good customers. Tell friends!" The upgrades to the business bridge legitimately don't make it feel any safer, but it does get your party across safely, same as always. Some of the gold paint wipes off on your clothes; it seems the Algox is reapplying it regularly. — [noEffect]
- si otherwise : The Algox refuses to let you through. "Do not complicate business relationship with friendship." You're forced to cross the river. — [outcome B]

**B.** Ford the river.
- si traits chaotic, resourceful : The river looks dire, but it's a manageable problem. You see the patterns in the chaotic water and strategically toss in some larger stones and branches to create a makeshift path and get across with only a few unexpected dips into the stream. — [discardOne]
- si otherwise : You try to wade through the icy river but it's impossibly cold. The swift current takes your balance out from under you, and by the time you've made it to the other side, all warmth has left your body and the contents of your pack are scattered. — [scenarioCondition brittle; scenarioDamage 3; All characters lost one itemSlot small.]

### WR-36 (winter-road)

You're sitting on a snow-covered rock, taking a break from the long journey. Suddenly, a young Inox in a swirling blue cloak appears around a bend in the path. He pauses to fire an arrow at something behind him, then breaks into a panicked sprint. He stops up short when he sees you by the side of the path.

"Oh, hello." His eyes flash in recognition. "OH! It's you! Remember me? I saved you from all those undead!"

You do seem to recall an Inox and some undead, but you're pretty certain he had been bleeding out at the time... if anything, you saved him.

You hear a groaning, shuffling sound coming from around the bend in the path.

"Oh, uh, right." The Inox looks suddenly conflicted. "Um, there are... several... more. Corpses, that is.
Coming this way.

"But I'll save you!" He comes to a conclusion. "Stay behind me!" He readies his bow as the first corpses appear around the bend. "Don't get up," he wavers, "I can, uh, handle them. No... no help needed."

**A.** Well, it sounds like he doesn't need help.
- Mercenaries have a saying: heroes die early. You're not thrilled the kid led a horde to your resting spot, but at least he's running interference while you get away. You pack up and run, not stopping to find out what happened to the Inox. — [noEffect]

**B.** Come on, he clearly needs help.
- You want to know how this kid keeps ending up on the business end of undead hordes. The only way you're going to find out, though, is if you keep him alive long enough to ask him. You draw steel and jump into the fray alongside the overconfident youth.

"Thanks. I mean, I had that handled, but, you were helpful," the Inox says as you wipe off your blade. "Here, as a momento of my favor." He takes an amulet from around his neck. "It was meant to help me in my hunt for monsters, but... well, I think it works too well." — [item 198]

### WR-37 (winter-road)

You're walking along the trail when you hear the unmistakable howl of hounds from behind you. A full pack-more than a dozen-is massing to attack. Backed into a corner and out of options, you draw weapons and are preparing for the fight when a rain of blue-feathered arrows strikes their leader, driving the rest away.

"Good to see you again." It is Malrog, the young Algox you generously equipped for his trials. Time has not been kind to him, but he gives a broad smile. "Today I repay my debt to you: I have something my tribe collected from a corpse of your kind."

**A.** No thanks is necessary, but perhaps we could have a hot meal with your tribe?
- Malrog leads you to his tribe, a few dozen Algox dressed in thick pelts. They've carved part of the mountainside into hidden huts, and a fire burns under a bubbling pot of dinner. It smells delicious.

You spend the evening sharing stories and learning from the Algox. What their cooking lacks in seasoning it makes up for in quantity, and by the time you retire to sleep you're full and happy. You head off to your next adventure a bit wiser and warmer. — [inspiration 3; collectiveResource 3, hide]

**B.** Accept Malrog's gift.
- Malrog digs into his satchel and pulls out a small pendant on a long chain.

"I kept this in the hopes I'd see you again. As thanks for your gift so long ago." With that and a smile, he bids you farewell. — [item 31; scenarioCondition bless]

### WR-38 (winter-road)

You're walking along the trail when you hear the unmistakable howl of hounds from behind you. You try to hustle to keep ahead of them, scrambling along the snowy path, but their excited yips make clear they're gaining on you. From the sounds of it, there's a full pack massing to attack.

Perched at the top of the ridgeline, you see a familiar-looking Algox. Time has not been kind to him, but you're certain it's Malrog, the young Algox you helped so long ago.

**A.** Stand your ground.
- You find an open enough area to make your stand. The hounds rush into the clearing and circle around your party, each waiting for another to make the first move. Malrog silently watches as you batter back wave after wave, fighting for your life. Finally, the exhaustion setting in and your guard down, the last of the hounds jumps toward you only to be cut down by a well-placed arrow from Malrog's bow.

"You honored me with your assistance some time ago, and an Algox doesn't forget." He throws a fresh kill at your feet. "As repayment. My debt is cleared." — [collectiveResource 3, hide; scenarioCondition wound]

**B.** Call up to the Algox for help.
- You shout up to Malrog, who obliges with a flurry of blue-feathered arrows from his bow. The hounds scatter, uninterested in a fight they're not sure to win.

"You honored me with your assistance some time ago, and an Algox doesn't forget. Regardless of your appearance, you will always be among my Algox friends."

He drops a fresh kill at your feet. "I wish you safe travels." — [collectiveResource 2, hide]

### WR-39 (winter-road)

You're walking along the trail when you hear the unmistakable howl of hounds from behind you. You try to hustle to keep ahead of them, scrambling along the snowy path, but their excited yips make clear they're gaining on you. From the sounds of it, there's a full pack massing to attack.

Perched at the top of the ridgeline, you see a familiar-looking Algox. He's older, and time certainly has not been kind to him, but you're certain it's Malrog, the young Algox you refused to help so long ago.

**A.** Stand your ground.
- You find an open enough area to make your stand. The hounds rush into the clearing and circle around your party, each waiting for another to make the first move. Malrog silently watches as you batter back wave after wave, fighting for your life. Finally, the exhaustion setting in and your guard down, the last of the hounds jumps toward you, and you barely beat it away. Still Malrog watches.

"You taught me an important lesson about self-sufficiency, and I am thrilled you've been able to learn the same lesson. Until we meet again." — [scenarioCondition wound, brittle, impair; discardOne]

**B.** Call up to the Algox for help.
- You shout up to Malrog, asking for help in the face of impossible odds. "You taught me an important lesson about self-sufficiency, and I would not dishonor you by preventing your own education."

The hounds circle your party and attack, a maelstrom of bites and claws, as Malrog silently watches from his perch. You fight for your lives as the exhaustion sets in, and still Malrog refuses to do more than observe. You barely beat back the last of the hounds and see that Malrog has turned to leave.

"Until we meet again." — [scenarioCondition wound, brittle, impair; discardOne]

### WR-40 (winter-road)

You, the player, are sitting at your table, moving your pawns around like it's all a game to you. You treat their lives like playthings, something to discard.

So, let's play a game, you and I. You'll be my pawn.

The game is simple. Don't let me catch you. Do not turn this card over.

EVER.

The game begins now, my plaything.

**Résolution.** Flip over this card.
- 









Tsk, tsk. I caught you. I win, you lose. Now you have to play by my rules.

 — [Until a scenario is completed, all characters start every scenario with wound, brittle, bane, poison, and impair.]
- 

Until we meet again, plaything.

### WR-41 (winter-road)

Balancing on a single rubber wheel, a small metal box with a wobbly head rolls to block your path. It shouts in a full-throated metallic voice.

"YOU ARE BEING JUMPED. WE WILL RETAIN YOUR VALUABLES."

Out steps a bipedal metal monstrosity-it towers over you. Its neck terminates in a long barrel, as though someone strapped artillery to a giant metal sculpture in the place where its head should be. It aims the head-cannon directly at you. A blue light flickers inside and you can feel waves of heat play cross your body as it powers up.

"SNICKLES AND STUMP HAVE PLACES TO BE. YOUR LIVING OR YOUR LIFE?"

**A.** Try to reason with them.
- si traits chaotic, intimidating : [outcome B]
- si traits persuasive, unfettered : "YOU UNDERSTAND THE PLIGHT OF OUR EXISTENCE, BUT I'M STILL SAVING UP FOR A NEW SET OF WHEELS." — [loseCollectiveGold 5]
- si otherwise : Snickles rolls over to you with an outstretched sack. "IF I WANTED A SOB STORY, I'D CHECK YOUR FAMILY TREE. FILL UP THE BAG." — [Lose 10 collective gold or 3 collective material resources.]

**B.** If it's a fight they want...
- "TOUGH GUYS, HUH?" Stump's head glows with a blue light. "YOU THINK YOU'RE TOUGHER THAN US?" While Snickles isn't much of a threat, Stump more than makes up for it in the ensuing fight-by the time it's over, the impromptu battlefield is singed with blasts of blue light. Smoke permeates the air after a particularly large bolt and the pair of machines take the opportunity to slip away in the chaos. At least you got a few good hits in. — [experience 3; scenarioCondition wound]

### WR-42 (winter-road)

A trail of star-shaped hoofprints leads you to an animal struggling against a thick tangle of brambles. The creature is a deep royal purple, with dense, shaggy fur that obscures its body. Its antlers, long metallic purple blades tucked back behind its head, are caught in the thick mass of thorny vines. It silently shudders as you approach, trying to push its angular beak deeper into the bush to get away from you.

The poor thing looks exhausted and terrified.

**A.** Cut away the brambles.
- The creature tries to push its wooly purple fur through the brambles as you get closer, but the vines hold fast. With a small knife you cut away the mass holding it in place, but the creature lurches in fear, thrashing with its metallic purple antlers. Wincing through the pain, you finally cut it free and it bolts to a far hill without looking back. — [scenarioCondition wound; campaignSticker brummix]

**B.** Calm the creature by offering it something to eat.
- si loseResource 1, axenut : You hold out a handful of nuts, and the majestic creature briefly forgets its predicament. With its sharp golden beak it taps at the nut, cracking it open with a swiftness unbecoming its size. A long pink tongue scrapes your hand as it picks the edible bits from between the shells.

The distraction gives you a chance to wrest the creature's enormous antlers free of the brambles. They have a warmth to them, as though blood is flowing clear to the tips. It doesn't take long before the creature is free.

It bows its head and gives a purring noise before galloping off. — [campaignSticker brummix]
- si otherwise : [outcome A]

### WR-43 (winter-road)

As you follow the road deeper into the woods, you hear a commotion off the path. After a bit of bushwhacking, you find a small, well-hidden Vermling village that looks like it has seen better days.

To your left, you see a small group hammering away on the roof of a small building. It looks like the thatching caved in under the weight of a recent snowstorm, and they still have a lot of work left to do before it's weatherproof.

To your right, another group is sitting around a large fire with several pots of stew simmering over the flame. Looks like they're trying to make enough food to get themselves through the next snowstorm. The smell wafts over to you. It smells delicious.

You've gotten into plenty of fights with Vermlings, but this pack seems like they could use a hand.

**A.** Help with repairs.
- You climb up and start helping with the repairs. A few minutes later, two Vermlings start arguing over whose turn it is to use a hammer. You walk over to break up the fight, but it seems like Vermling rooftops aren't really that strong to begin with. With a loud crack, the board you're standing on snaps in half, and you fall through. The Vermlings crowd around you-half of them wanting to make sure you're okay, and the other half upset at you for undoing all their work. — [scenarioDamage 2]

**B.** Help with the cooking.
- si traits vermling : You catch a whiff of the meal they're cooking and recognize it immediately! It's Black Imp stew-your mother used to make it for the whole nest when you were young. — [traitScenarioCondition vermling, ward, bless]
- si otherwise : You offer to tend to the stew. The Vermlings are surprised, but happy for the help. After a few minutes of stirring, you taste it to see if it's ready... and start vomiting within seconds. A Vermling mutters, "Most species can't handle Black Imp meat like we can. Delicate stomachs." — [scenarioCondition poison]

### WR-44 (winter-road)

"Good to meet you. I'm Hail. Unless we've met before, in which case… uh, well, I'm still Hail." A translucent Aesther is blocking the road in front of you. "You're mercenaries, right? This sheer, icy cliff leads to the Crimson Plant Grove. I want you to climb up there and bring back a red one of that one plant. You know?" You do not know, but she's willing to draw you a picture.

After a few hours of climbing, you uncrumple the drawing of the plant you're looking for and… well, it leaves a lot to be desired.
It looks like there's red axenuts and red corpsescaps here. She was very insistent that the Crimson Plant Grove is precious and you shouldn't take more than one. Which do you bring back to Hail?

**A.** The red axenut.
- "Perfect, thank y-wait, is that an axenut? I specifically said I wanted a red corpsescap." Hail looks at you with intense scorn and sighs longer and louder than you think is necessary. You try to explain that she drew an axenut.

"The audacity…" she mutters, examining her drawing, which suddenly appears in her hand. "You were holding it upside down. Oh, look, just forget the whole thing." She pops open a small portal to the top of the cliff and reaches through to pluck the red corpsescap. "I'll just do it myself." — [discardOne]

**B.** The red corpsescap.
- "Perfect," she says as the red corpsescap you were holding suddenly appears in her hand. She gives it a big sniff. "Yes, this should do nicely…" She breaks off a small chunk and hands it to you. "Chew on that."

It has a spongy, icy texture that melts to a distinct aftertaste of ash. "Don't say I never gave you anything." With that, she splits a portal open in the air and steps through to an alley in front of a decrepit tavern in a city that looks nice and warm. It snaps shut behind her. — [scenarioCondition ward, strengthen]

### WR-45 (winter-road)

Venturing into the mouth of a suspicious-looking cave has brought you to a hidden tomb featuring a sarcophagus carved directly into the cave itself. After a few hearty shoves the lid collapses to the ground, revealing a three-armed skeleton in rotting silk finery. Before you have a chance to investigate, it shoots upright, locking its gaze on you.

"Each slumber feels shorter than the last; surely it's been less than a decade?" You detect a hint of scorn in its voice as it looks at you. "I expect you are here for the knowledge of my people." Gnarled bone fingers crack as they heft a tome to the rim of the coffin. "Bound in moss and inked in the blood of my kind."

"Use it wisely. My people were great once. We stood with mankind, arm in arm in arm." Its words grow shallower, as though whatever magic reanimated it is fading. "Then your betrayal. Someday soon, you too will fall to your betters, lost to guarding ruins whose purpose you cannot recall..."

The skeleton collapses motionlessly into the coffin, exuding a purple cloud of foul-smelling magic.

**A.** Attempt to use the book on him as a test subject.
- si traits arcane, educated : While the text is concerningly archaic, you find what you believe to be a reanimation spell. A purple cloud fills the skeleton's chest and it rises again. For as long as the magic lasts it recounts stories of its time, and when it sets its head down for eternal rest you feel better connected to the past. — [experience 10; sectionWeek 142.1; removeEvent summer-road, SR-47]
- si otherwise : You try to cast a reanimation spell. The first step seems to suggest the body will need to be filled with blood, but halfway through the incantation something goes horribly wrong-the sarcophagus overflows with red ichor, splashing out across the floor of the cave. You make a hasty exit. — [sectionWeek 142.1; removeEvent summer-road, SR-47]

**B.** Seal the sarcophagus back up and let him rest.
- You lift the sarcophagus lid back onto the skeleton's resting place and a calm falls over the room. Carvings in the walls of the room, obscured by dust, tell the tale of a great king and leader laid to rest. You don't know who would notice, but you take a moment to brush off the cobwebs and leave the tomb better than you found it. It would be nice to be honored this way someday. — [morale 1; sectionWeek 142.1; removeEvent summer-road, SR-47]

### WR-46 (winter-road)

The spot Eddica the Librarian marked out for you was certainly easy to find: you just had to make your way toward the ominous column of smoke and ash billowing out of the top of the hillside. The hike up was treacherous and the snow underfoot frequently crumbled away to dark pits you'd prefer not to explore. Cresting the lip of the caldera reveals a single pillar with a stone dome on top. A pool of lava swirls around the pillar and gives off a brazen heat.

You approach the dome to lift the heavy covering and the boiling rock recedes to allow you passage. Underneath is a tome covered in a beautifully-sculpted cover-the piece looks like a work of art. Images of the elements are carved into the rough Kivak leather as a ring of familiar circles, and ornate citrine studs bind it together. It is warm, and inviting, and impossibly light. It is breathtaking. This is the Tome of the Elements

**A.** Open the tome to learn its secrets.
- si traits arcane : You unlatch the tome and feel the thrum of power within it. It burns, it trembles, it screams in a conflicting storm of energy. You attune yourself to its contents and feel it swell through you. — [Start the next scenario with all elements in the strong column.; sectionWeek 44.4; removeEvent summer-road, SR-48]
- si otherwise : From the instant you break open the binding, the elemental energy of the tome swells through your being, ripping through your insides indiscriminately. You feel a gust of wind travel under your skin, you feel the searing intensity of the sun. Every nerve, every piece of you fills with the terrifying churn of power. And then-as quickly as it began-it stops, leaving you to catch your breath in short gasps. — [scenarioCondition brittle; scenarioDamage 3; sectionWeek 44.4; removeEvent summer-road, SR-48]

**B.** Bring the book back to Eddica for her informed review.
- You remember Eddica's warning and quickly stow the book in your satchel without opening it. She'll be in a better position to unlock the power within. — [sectionWeek 44.4; removeEvent summer-road, SR-48]

### WR-47 (winter-road)

You're in the region Eddica the Librarian suggested would contain the Tome of Time, but a search has turned up nothing. Heavy snowfall forces you to take shelter in a dry cave for a few hours. To your surprise you spot a small handle carefully hidden in the rock wall. With a bit of force you're able to pull open a hidden compartment containing a single object: a heavy tome with a delicate, sand-filled hourglass embedded in the cover. Two stiff metal latches hold the book shut, but if you tilt the cover just right the sand in the hourglass begins to run. So long as it's flowing, the latches release easily. You hastily flip through the pages: it looks like this is in fact the tome Eddica the librarian is looking for!

The diagrams clearly lay out the hand positions and stances to take in casting, and the words are written in several languages, making it easy to translate. If you managed to invoke it, the spell looks like it could give some benefit in the battle you're about to head into.

**A.** Open the tome to learn its secrets.
- si traits arcane, educated : You follow the relatively straightforward directions and pronounce the incantation with ease. The book grows hot to the touch and the ink from the pages fades away. You feel an uncomfortable bubble pass through you, like time itself rippling through your torso. Seems like it worked? — [At the end of the first round of the next scenario, all characters may return up to two cards from their discard pile to their hand.; sectionWeek 181.1; removeEvent summer-road, SR-49]
- si otherwise : The pages look simple enough, but there's some nuance that just doesn't make sense. A flash of light erupts throughout the cave and you feel queasy. — [scenarioCondition poison; outcome B]

**B.** Bring the book back to Eddica for her informed review.
- This looks beyond your pay grade. You place it carefully into your pack to bring back to Eddica the librarian. She'll know what to do with it. — [sectionWeek 181.1; removeEvent summer-road, SR-47]

### WR-48 (winter-road)

"I AM HIVE."

"NEGATORY. I AM HIVE.

"You round a bend in the road to find a small armored tank arguing with a multi-propelled flying machine with many arms.

"YOU CAN BARELY MOVE IN THE SNOW WITH THOSE TREADS," the helicopter says. "CLEARLY HIVE REPRESENTS GREATER MOBILITY THAN THAT."

"TAM STURDY," the tank replies. "ONE GLANCING BLOW WILL SEND YOU CRASHING TO YOUR DOOM. HIVE SHOULD BE MORE RESILIENT THAN THAT."

"RESILIENT. HA!" The helicopter attempts to make some sort of laughing sound. "YOUR GEARS WILL GET CLOGGED WITH SNOW AND FREEZE SOON ENOUGH."

"FORMER HIVE COMPANIONS," they turn their attention you. "WHICH ONE OF US IS THE TRUE HIVE?"

**A.** The tank better represents the HIVE.
- "YES, STRONG AND STURDY," the tank agrees. "CLEARLY YOU VALUE WHAT IS IMPORTANT, UNLIKE THIS FLIMSY CONTRAPTION."

The two continue arguing as you move on toward your destination. — [scenarioCondition strengthen]

**B.** The helicopter is a superior HIVE.
- "I KNEW IT," the helicopter gloats. "YOU UNDERSTAND THE IMPORTANCE OF MOBILITY AND SUPPORTING YOUR TEAM FROM AFAR, UNLIKE THIS LUMBERING CLOD."

The two continue arguing as you move on toward your destination. — [scenarioCondition ward]

**C.** Both machines are the HIVE.
- You try to explain that both of the machines are part of the HIVE, that the essence of the HIVE was cooperation-a bunch of different machines working in unison to highlight their strengths and shore up their weaknesses. No single machine could possibly represent the HIVE.

"PERHAPS YOU ARE RIGHT," the machines admit. The helicopter flies down and attaches itself to the tank, lifting it out of the snow. "YES. NOW WE ARE STRONG AND MOBILE. WE MUST FIND THE OTHERS!" The united machines fly off in excitement. — [scenarioCondition bless]

### WR-49 (winter-road)

As the winds on the road pick up, and the snow begins to blast across your face, you are forced to seek refuge in a nearby cave. At first, the cave greets you with even more cold, and you find yourself huddling in deeper to escape the elements.

To your surprise, the cave begins to grow warmer the deeper you travel. The cave air feels refreshing against your skin, and gusts of wind blow leaves across your feet. Strange that you don't remember seeing any trees nearby. Your curiosity piqued, you head farther in.

At the back of the cave you find a door, into which are carved two symbols-a raging fire and a billow of wind. As you approach, the symbols begin to throb with a soft glow: the fire yellow and the wind orange. The key that you have been carrying with you since its discovery begins to throb as well, yellow and orange lights dancing out of your pocket.

There is a keyhole in the door.

**A.** Use the key on the door.
- This is a mystery that needs solving now. You retrieve the glowing key from your pack and insert it into the door. — [unlockScenario 105; You must play this scenario now.]

**B.** Mark the cave's location on your map and return at a later time.
- You know that if you go through that door, it's going to turn into a whole thing, and you have much more pressing matters to attend to at the moment. And so, you meticulously pinpoint its location on your map so you can return to investigate this mystery later.

Once the storm passes, you head on your way. — [unlockScenario 105]

