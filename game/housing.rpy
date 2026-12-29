# Where you sleep: a cot at the ZPD, then a rented room over Rita's shop, then the mansion.

default rent_due = 0
default rent_reminded = 0

define RENT = 150
define RENT_EVERY = 30
define ROOM_FOUND_DAY = 4

label cot_night:
    scene bg cot
    $ stage("clawhauser", "judy", "player")
    claw "You don't have anywhere to sleep, do you? I set up the cot in the back room. There's a blanket!"
    judy "It's not much. It's safe, and there's coffee ten steps away."
    me "It's more than I had an hour ago."
    claw "Come back to the precinct in the evening and it's all yours."
    $ clear_stage()
    $ set_flag("cot")
    return

label housing_events:
    # Saves that never had the first night still get the cot.
    if "chase" in flags and "cot" not in flags:
        call cot_night
    if "cot" in flags and "room_found" not in flags and day >= ROOM_FOUND_DAY and "mansion" not in flags:
        scene bg shop
        $ stage("judy", "rita", "player")
        judy "Clawhauser and I asked around. No one should live on a precinct cot."
        $ renpy.say(voice_of("rita"), "Room upstairs. A bed, a window, and a door that mostly shuts.")
        $ renpy.say(voice_of("rita"), "A hundred and fifty every thirty days. Do a few jobs and you won't feel it.")
        me "I'll take it."
        $ clear_stage()
        $ set_flag("room_found")
        $ set_flag("room")
        $ rent_due = day + RENT_EVERY
        "Your Room is now on the map."
    if "room" in flags and "mansion" in flags:
        "You hand Rita back her key. No more rent."
        $ flags.discard("room")
    elif "room" in flags and day >= rent_due:
        if money >= RENT:
            $ money -= RENT
            $ rent_due += RENT_EVERY
            "Rent day. You pay Rita $[RENT]."
        elif rent_reminded != rent_due:
            $ rent_reminded = rent_due
            $ renpy.say(voice_of("rita"), "Short this month? Pay me when you've got it. Don't make me chase you.")
    return
