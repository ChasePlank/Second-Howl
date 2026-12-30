# First meetings, the courier case, Tai Lung and backup for the raid.

init -1 python:
    P = "player"
    INTRO_LINES = {
        "bogo": [("bg", "zpd"), ("stage", "bogo judy player"), ("judy", "Chief, this is [player_name]. No memory, good nose, bought a phone."),
                 ("bogo", "Wonderful. A stray. If you want to eat, you can write tickets.")],
        "rita": [("bg", "shop"), ("stage", "rita judy player"), ("judy", "Rita sells just about everything."),
                 ("rita", "Everything that's paid for. New face? Touch nothing until you're buying.")],
        "nick": [("bg", "zpd"), ("stage", "nick judy player"), ("nick", "So this is the stray. Carrots, you said \"cute\" twice."),
                 ("judy", "I said \"lost\" twice."), ("nick", "Nick Wilde. Her partner. Emphasis on partner.")],
        "tigress": [("bg", "gym"), ("stage", "tigress player"), ("Judy sent you here. A tiger is punishing a wooden post.", None),
                    ("tigress", "You are the one who lasted four seconds."), (P, "Who told you that?"),
                    ("tigress", "Your face. Stand there. We begin.")],
        "viper": [("bg", "gym"), ("stage", "tigress viper player"), ("tigress", "You need to move, not only hit. This is Viper."),
                  ("viper", "We grew up under the same master. When she says \"need\", she means she likes you."),
                  ("viper", "Come by the dojo, sweetie.")],
        "gazelle": [("bg", "concert"), ("stage", "judy player"), ("judy", "Two tickets to Gazelle. Don't look at me like that, you're coming."),
                    ("Halfway through the encore, a stagehand waves Judy backstage. She pulls you with her.", None),
                    ("bg", "dressing_room"), ("stage", "gazelle judy player"),
                    ("gazelle", "Officer Hopps! And you brought someone who isn't asking for a selfie."),
                    ("gazelle", "Give me your phone. I'm putting my number in before somebody interrupts.")],
    }

    # One line each, so any mix of them can show up together.
    BACKUP_LINES = {
        "judy": "Same as always, partner. I go first, you go with me.",
        "tigress": "Show me the stairs. I will remove whatever is on them.",
        "viper": "Nobody hurts my wolf, sweetie. Nobody.",
        "gazelle": "I can't fight, but half this city will look where I point. I'm pointing.",
        "kitty": "Every door in there is already open. You're welcome.",
        "diane": "I have a warrant, a car and a very old set of skills.",
        "carmelita": "Stay behind me. Fine. Beside me.",
        "roxy": "Obviously I'm here. You can't have a finale without me.",
        "chica": "I brought snacks and a very heavy baking tray!",
        "willow": "I'm your medic. Try not to need me.",
        "krystal": "I can hear exactly where they are waiting. Follow me.",
        "mal0": "i already took pictures of every guard. here",
        "nyx": "Someone's been rude to you. I've come to show them the door.",
    }

label meet(who):
    if who == "nick":
        $ store.met.add("nick")
    else:
        $ store.met.add(who)
    call play_lines(INTRO_LINES[who])
    $ clear_stage()
    return

label flattened:
    scene bg zootopia
    "The charm from the chase is still in your pocket. That is when a snow leopard the size of a doorway steps out."
    $ stage("tai_lung", "player")
    $ renpy.say(voice_of("tai_lung"), "You reek of it. Hand it over.")
    "You last about four seconds."
    scene bg hospital
    $ stage("willow", "player")
    willow "Easy, easy. You're all right. Don't sit up so fast, sweetie."
    willow "I'm Willow. I'm on nights, so if you make a habit of this, you'll see a lot of me."
    $ stage("willow", "judy", "player")
    judy "He threw you like a sack of laundry. Go to the gym. There's someone there who can fix that."
    $ set_flag("outmatched")
    $ set_flag("gym_open")
    $ met.add("willow")
    $ where = "hospital"
    $ clear_stage()
    return

label vox_reach:
    scene bg portal_red
    $ stage("bellwether", "vox_arm", "player")
    "Across the dark, a ring of red light splits the air. A long, clawed arm reaches out of it."
    "Bellwether drops the charm into the waiting hand. The arm withdraws, and the light snaps shut."
    me "What was that?"
    $ clear_stage()
    return

label win_getaway:
    $ stage("flash", "judy", "player")
    "The getaway driver is a sloth, still in his work tie."
    call play_lines([("flash", "Was... I... speeding?"), ("judy", "Flash. Of course it's Flash."),
                     ("flash", "A sheep... paid me... to carry... jewelry.")])
    $ met.add("flash")
    $ clear_stage()
    return

label win_courier:
    scene bg limo
    "You're halfway through the glovebox of a long white limousine when the door locks."
    scene bg estate_hall
    $ stage("mrbig", "player")
    mrbig "You go through my car. In my family, we have a way with snoops. Ice him."
    scene bg ice_cellar with dissolve
    "The floor slides open on black, freezing water."
    scene bg estate_hall with dissolve
    $ stage("judy", "mrbig", "player")
    judy "Wait! Mr. Big, he's with me. He's my partner."
    mrbig "...Your partner. Why did you not say?"
    "The trapdoor snaps shut."
    mrbig "Put him down. Gently. Now, wolf, explain why you are in my car."
    me "A courier named Hazel is missing. Her last pickup was one of yours."
    mrbig "The little one with the parcel. She is under my roof."
    $ stage("courier", "mrbig", "judy", "player")
    $ renpy.say(voice_of("courier"), "Goats. They wanted the thing I was carrying. I saw their faces, so I hid.")
    mrbig "Now you know, and she is safe. You and I will talk business."
    $ clear_stage()
    return

label win_concert:
    call vox_reach
    return

label win_exhibit:
    call vox_reach
    return

label win_tai_lung:
    scene bg mountain_path
    $ stage("tai_lung", "shifu", "player")
    call play_lines([("tai_lung", "The sheep said whoever held those charms would be Dragon Warrior. You had one."),
                     ("shifu", "She lied to you. And you wanted it badly enough to believe her."),
                     ("tai_lung", "...Yes."), ("shifu", "Then come down the mountain and tell the police what you know.")])
    $ clear_stage()
    return

label raid_backup:
    $ helpers = ["judy"] + [w for w in MAINS if w != "judy" and level(w) >= 8]
    while helpers:
        $ helper = helpers.pop(0)
        $ stage(helper, "player")
        $ renpy.say(voice_of(helper), BACKUP_LINES[helper])
    $ clear_stage()
    return
