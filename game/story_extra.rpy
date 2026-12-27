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
