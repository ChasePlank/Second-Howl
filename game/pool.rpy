# The mansion pool. Swimwear art (images/char/<key>_swim.png) is used when it
# exists; until then the normal art shows.

default outfit = None

init python:
    def pool_guests():
        return [w for w in MOVERS if w in CHARS and lives_at_mansion(w) and (w != "mal0" or level(w) >= 5)]

    def pool_open():
        return store.slot < 3 and weather_on(store.day) not in ("rain", "storm") and bool(pool_guests())

label pool:
    scene bg pool with dissolve
    $ pick = renpy.display_menu([("Join %s" % CHARS[w]["name"], w) for w in pool_guests()] + [("Head back inside", "back")])
    if pick == "back":
        return
    $ outfit = "swim"
    $ stage(pick, "player")
    call expression "pool_" + pick
    $ clear_stage()
    $ outfit = None
    return

label pool_judy:
    judy "Bunnies can swim. I want that on the record before you laugh at my paddle."
    judy "Race you to the far end. Loser makes dinner."
    return

label pool_tigress:
    say_tigress "I have been treading water for an hour. It is good conditioning."
    say_tigress "...You may join me. Floating is also permitted."
    return

label pool_viper:
    say_viper "Look, sweetie, no arms and I'm still the best swimmer here."
    say_viper "Get in! I'll teach you the ribbon stroke."
    return

label pool_gazelle:
    say_gazelle "No photographers, no schedule. I almost don't know what to do with my hooves."
    say_gazelle "Sit with me and keep them in the water."
    return

label pool_kitty:
    say_kitty "I am not getting my fur wet. I am supervising from the edge."
    say_kitty "Splash me and I know where you sleep. Exactly where."
    return

label pool_diane:
    say_diane "A full afternoon with nothing on the calendar. I checked twice."
    say_diane "If anyone from City Hall calls, I'm underwater."
    return

label pool_carmelita:
    carmelita "I keep scanning the hedges for a certain raccoon. Old habit."
    carmelita "Fine. Holster's inside. Get in before I change my mind."
    return

label pool_roxy:
    say_roxy "Waterproof rating's solid. Obviously. I checked for, like, a whole day."
    say_roxy "Watch this dive. You'd better be watching."
    return

label pool_chica:
    say_chica "Pool snacks! I brought enough for everybody, so it's mostly for me."
    say_chica "Cannonball first, eating second. Wait. Other way around."
    return

label pool_willow:
    say_willow "Did you stretch? You didn't stretch. Humor me."
    say_willow "There. Now we can enjoy it, and I won't have to fish anyone out."
    return

label pool_nyx:
    nyx "Lemonade, extra cherries. Off the clock, so you don't tip."
    nyx "Come sit. I like the company better than the water."
    return

label pool_krystal:
    say_krystal "On Cerinia we had warm lakes. This is very close to it."
    say_krystal "Float with me a while. I am not in a hurry to be anywhere else."
    return

label pool_mal0:
    say_mal0 "my reflection got here first. it says the water is fine"
    say_mal0 "stay close. i am still learning how to be wet"
    return

label pond_walk:
    scene bg park_pond with Dissolve(1.0)
    "You follow the path down to the water."
    return
