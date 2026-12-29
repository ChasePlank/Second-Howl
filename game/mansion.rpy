# Mansion scenes: first look, her room, and her special area

label mansion_first_judy:
    scene bg mansion
    $ stage("judy", "player")
    judy "Look at this staircase. My whole apartment fits under it."
    judy "I keep waiting for a neighbor to yell through the wall. It's weird. I like it."
    $ clear_stage()
    return

label mansion_room_judy:
    scene bg room_judy
    $ stage("judy", "player")
    judy "A real window. And a shelf for the academy photo."
    judy "You saved me the side that gets morning sun. You remembered."
    $ clear_stage()
    return

label mansion_area_judy:
    scene bg garden
    $ stage("judy", "player")
    judy "Carrots. In actual dirt. My parents are going to want a tour."
    judy "Grab a trowel, partner."
    $ clear_stage()
    return

label mansion_first_tigress:
    scene bg mansion
    $ stage("tigress", "player")
    say_tigress "It is larger than necessary."
    say_tigress "...It is quiet. That is good."
    $ clear_stage()
    return

label mansion_room_tigress:
    scene bg room_tigress
    $ stage("tigress", "player")
    say_tigress "A mat, a shelf, a window. You did not add clutter."
    say_tigress "Thank you. I have not had many rooms that were chosen for me."
    $ clear_stage()
    return

label mansion_area_tigress:
    scene bg training
    $ stage("tigress", "player")
    say_tigress "The posts are ironwood."
    "She rests one paw on the wood."
    say_tigress "You listened."
    $ clear_stage()
    return

label mansion_first_viper:
    scene bg mansion
    $ stage("viper", "player")
    say_viper "Oh, sweetie, look at all these banisters! I'm never using the stairs."
    $ clear_stage()
    return

label mansion_room_viper:
    scene bg room_viper
    $ stage("viper", "player")
    say_viper "A heat lamp and ribbon hooks. You fussed over this."
    say_viper "Come sit. You never let anyone fuss over you."
    $ clear_stage()
    return

label mansion_area_viper:
    scene bg training
    $ stage("viper", "player")
    say_viper "High beams, padded floor. Class starts at sunrise, and no groaning."
    $ clear_stage()
    return

label mansion_first_gazelle:
    scene bg mansion
    $ stage("gazelle", "player")
    say_gazelle "No crowd at the gate. No cameras in the hedge."
    say_gazelle "I can just walk in a door and be home."
    $ clear_stage()
    return

label mansion_room_gazelle:
    scene bg room_gazelle
    $ stage("gazelle", "player")
    say_gazelle "No mirrors with lights around them. That's the nicest part."
    $ clear_stage()
    return

label mansion_area_gazelle:
    scene bg studio
    $ stage("gazelle", "player")
    say_gazelle "Soundproofed? Then you get to hear the songs that aren't ready."
    $ clear_stage()
    return

label mansion_first_kitty:
    scene bg mansion
    $ stage("kitty", "player")
    say_kitty "I found nine ways in. You'll want to fix six of them."
    $ clear_stage()
    return

label mansion_room_kitty:
    scene bg room_kitty
    $ stage("kitty", "player")
    say_kitty "A lock on the inside, and you gave me the only key."
    say_kitty "...Keep a spare. You. Nobody else."
    $ clear_stage()
    return

label mansion_area_kitty:
    scene bg rooftop
    $ stage("kitty", "player")
    say_kitty "Every rooftop in the city. No one can sneak up on us here."
    $ clear_stage()
    return

label mansion_first_diane:
    scene bg mansion
    $ stage("diane", "player")
    say_diane "No podium, no press. I hardly know where to put my hands."
    $ clear_stage()
    return

label mansion_room_diane:
    scene bg room_diane
    $ stage("diane", "player")
    say_diane "A reading lamp by the bed. You've noticed my habits."
    $ clear_stage()
    return

label mansion_area_diane:
    scene bg study
    $ stage("diane", "player")
    say_diane "Two desks. One of those had better be for someone who distracts me."
    $ clear_stage()
    return

label mansion_first_carmelita:
    scene bg mansion
    $ stage("carmelita", "player")
    carmelita "I checked the doors, windows and cellar. Professional habit."
    carmelita "It's secure. It's also... nice."
    $ clear_stage()
    return

label mansion_room_carmelita:
    scene bg room_carmelita
    $ stage("carmelita", "player")
    carmelita "Somewhere to hang the holster that isn't a motel chair."
    $ clear_stage()
    return

label mansion_area_carmelita:
    scene bg study
    $ stage("carmelita", "player")
    carmelita "A case board that covers the whole wall. Now you're just flirting."
    $ clear_stage()
    return

label mansion_first_roxy:
    scene bg mansion
    $ stage("roxy", "player")
    say_roxy "Big place. Obviously you needed someone impressive to fill it."
    $ clear_stage()
    return

label mansion_room_roxy:
    scene bg room_roxy
    $ stage("roxy", "player")
    say_roxy "A whole wall of mirrors... and a picture of us."
    say_roxy "I might look at the picture more."
    $ clear_stage()
    return

label mansion_area_roxy:
    scene bg studio
    $ stage("roxy", "player")
    say_roxy "My own studio. Sit there and tell me how good I am."
    say_roxy "...Or just listen. That works too."
    $ clear_stage()
    return

label mansion_first_chica:
    scene bg mansion
    $ stage("chica", "player")
    say_chica "Hi, house! Where's the fridge? I love the house already."
    $ clear_stage()
    return

label mansion_room_chica:
    scene bg room_chica
    $ stage("chica", "player")
    say_chica "A snack shelf by the bed! You get me."
    $ clear_stage()
    return

label mansion_area_chica:
    scene bg kitchen
    $ stage("chica", "player")
    say_chica "Two ovens! TWO! You can make me dinner right now!"
    $ clear_stage()
    return

label mansion_first_willow:
    scene bg mansion
    $ stage("willow", "player")
    say_willow "Oh, it's beautiful! It only needs some plants and a lot of blankets."
    $ clear_stage()
    return

label mansion_room_willow:
    scene bg room_willow
    $ stage("willow", "player")
    say_willow "Blackout curtains, so I can sleep after night shifts."
    say_willow "You thought about my whole day. Come here, you."
    $ clear_stage()
    return

label mansion_area_willow:
    scene bg infirmary
    $ stage("willow", "player")
    say_willow "My very own sick bay! I'm labelling every drawer."
    say_willow "You still have to promise not to need it much."
    $ clear_stage()
    return

label mansion_first_nyx:
    scene bg mansion
    $ stage("nyx", "player")
    nyx "Not bad. I'll be rearranging it, naturally."
    $ clear_stage()
    return

label mansion_room_nyx:
    scene bg room_nyx
    $ stage("nyx", "player")
    nyx "The biggest window and a door that locks. You're learning what I like."
    $ clear_stage()
    return

label mansion_area_nyx:
    scene bg lounge
    $ stage("nyx", "player")
    nyx "My own bar, and one stool."
    nyx "That one is yours. Sit, darling. I pour, you tell me about your day."
    $ clear_stage()
    return
