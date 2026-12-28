# Bellwether and the mansion handover

define bellwether = speaker("bellwether", "Bellwether")

label intro_raid:
    scene bg zpd
    "The wool gives her away. Bellwether is out, and she has been buying up charms."
    "Bring friends."
    call raid_backup
    return

label win_raid:
    $ stage("bellwether", "player")
    bellwether "Do you know what these can make people do? I had such plans!"
    bellwether "Nobody ever looks twice at the sheep. You weren't supposed to either."
    return

label win_shipment:
    scene bg docks
    $ stage("sly", "player")
    $ renpy.say(voice_of("sly"), "Nothing personal. I only took the shiny half. Tell the fox in the trench coat I said hi.")
    "He tips his cap, drops the crate and is gone."
    scene bg estate
    $ stage("mrbig", "player")
    say_mrbig "You did right by my family. I do not forget such things."
    say_mrbig "I own a house nobody has loved in years. It is yours now."
    say_mrbig "It is in bad shape. When you want rooms fixed, come to me. For a price."
    "Your map now shows the mansion."
    return

# The first time the player sees Nyx at the bar
label nyx_intro:
    scene bg bar
    "You've barely got the door open when a chair goes over."
    "A patron is sprinting straight for you, clutching a very unpaid tab."
    $ stage("nyx", "player")
    nyx "Stop him!"
    "You don't think. Your arm goes out like a bar."
    "He meets it at full speed. His feet keep going. The rest of him does not."
    nyx "Oh. Now that was pretty."
    "She takes her time coming over, plucks the money from his pocket and puts him out with one foot."
    nyx "Thank you. I'd have caught him, but I'd have had to run, and I don't."
    me "Glad to help."
    nyx "I can tell. You look pleased with yourself. It suits you."
    nyx "Sit. No, not there. Here, where I can look at you."
    me "Do I get a say?"
    nyx "You got one. You used it on his neck. I'm Nyx, and I'll choose your drink."
    $ clear_stage()
    return
