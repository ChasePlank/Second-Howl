# Bellwether and the mansion handover

define bellwether = speaker("bellwether", "Bellwether")

label intro_raid:
    scene bg zpd
    "The wool gives her away. Bellwether is out, and she has been buying up charms."
    "Bring friends."
    return

label win_raid:
    $ stage("bellwether", "player")
    bellwether "Do you know what these can make people do? I had such plans!"
    bellwether "Nobody ever looks twice at the sheep. You weren't supposed to either."
    return

label win_shipment:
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
    $ stage("nyx", "player")
    "A patron leans over the counter, grinning at the panther pouring drinks."
    "\"Come on, gorgeous. One smile. What time do you get off?\""
    nyx "No. Your drink's there. Enjoy it from your own side of the bar."
    "He catches her wrist. \"Don't be like that.\""
    "He is suddenly flat on the counter with his arm behind his back."
    nyx "I said no. I don't say things twice for free."
    "She marches him to the door by the scruff and puts him on the pavement."
    nyx "Come back when you've learned to hear it."
    "She straightens a glass, then notices you."
    nyx "And you? Are you going to be trouble, or are you going to sit down?"
    me "Sit down."
    nyx "Good answer. I'm Nyx. I'll choose your drink."
    $ clear_stage()
    return
