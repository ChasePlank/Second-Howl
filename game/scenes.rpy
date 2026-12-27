# Level 3 scenes: trust, with a little teasing. Nothing sexual is described or shown.

define say_judy = speaker("judy", "Judy")
define say_tigress = speaker("tigress", "Tigress")
define say_viper = speaker("viper", "Viper")
define say_gazelle = speaker("gazelle", "Gazelle")
define say_kitty = speaker("kitty", "Kitty Softpaws")
define say_diane = speaker("diane", "Mayor Foxington")
define say_carmelita = speaker("carmelita", "Carmelita")
define say_roxy = speaker("roxy", "Roxy")
define say_chica = speaker("chica", "Chica")

label scene_judy_3:
    scene bg apartment
    $ stage("judy", "player")
    say_judy "You can head home, you know. I'm only finishing reports."
    me "I don't mind staying."
    say_judy "Good. I was hoping you'd say that. Don't make it a thing."
    $ clear_stage()
    return

label scene_tigress_3:
    scene bg gym
    $ stage("tigress", "player")
    say_tigress "You held that stance longer than I expected."
    me "Were you timing me, or watching me?"
    say_tigress "...Again. From the beginning."
    $ clear_stage()
    return

label scene_viper_3:
    scene bg dojo
    $ stage("viper", "player")
    say_viper "Hold still, your posture's off. There."
    me "You could have just told me."
    say_viper "I could have, sweetie. Where's the fun in that?"
    $ clear_stage()
    return

label scene_gazelle_3:
    scene bg concert
    $ stage("gazelle", "player")
    say_gazelle "Nobody sees the dressing room after a show. I'm a mess."
    me "You look fine to me."
    say_gazelle "Careful. I might start saving you a chair."
    $ clear_stage()
    return

label scene_kitty_3:
    scene bg market
    $ stage("kitty", "player")
    say_kitty "You didn't even check your pockets this time."
    me "Should I?"
    say_kitty "Maybe I was only looking for an excuse to get close."
    $ clear_stage()
    return

label scene_diane_3:
    scene bg cityhall
    $ stage("diane", "player")
    say_diane "My schedule says this meeting ended ten minutes ago."
    me "Should I go?"
    say_diane "I didn't say that. I said what the schedule says."
    $ clear_stage()
    return

label scene_carmelita_3:
    scene bg zpd
    $ stage("carmelita", "player")
    say_carmelita "You took my side in there. Why?"
    me "You were right."
    say_carmelita "Hm. Buy me a coffee, and tell me what else I'm right about."
    $ clear_stage()
    return

label scene_roxy_3:
    scene bg pizzaplex
    $ stage("roxy", "player")
    say_roxy "You didn't run this time."
    me "You're yourself this time."
    say_roxy "Yeah. So if I sit this close, it's because I want to."
    $ clear_stage()
    return

label scene_chica_3:
    scene bg pizzaplex
    $ stage("chica", "player")
    say_chica "I split the last slice. That's your half."
    me "That seems like a big deal."
    say_chica "It is. Sit next to me while we eat it?"
    $ clear_stage()
    return
