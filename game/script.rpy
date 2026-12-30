# Second Howl - age check, intro, tour and starter chase

default persistent.locked = False
default player_name = "Wolf"

define me = speaker("player", "[player_name]")
define judy = speaker("judy", "Judy")
define claw = speaker("clawhauser", "Clawhauser")
define bogo = speaker("bogo", "Chief Bogo")
define nick = speaker("nick", "Nick")
define carmelita = speaker("carmelita", "Carmelita")
define vanessa = speaker("vanessa", "Vanessa")
define blitzo = speaker("blitzo", "Blitzø")
define nyx = speaker("nyx", "Nyx")
define willow = speaker("willow", "Nurse Willow")
define chica = speaker("chica", "Chica")
define mrbig = speaker("mrbig", "Mr. Big")

label splashscreen:
    if persistent.locked:
        $ renpy.quit()
    return

label start:
    scene bg black
    "This game is for adults only (18+). Everyone in it who can be romanced is an adult."
    "It is a free, unofficial fan game."

label age_gate:
    menu:
        "Are you 18 or older?"
        "Yes":
            pass
        "No":
            menu:
                "Are you sure? Answering no will lock the game."
                "I am under 18":
                    $ persistent.locked = True
                    $ renpy.save_persistent()
                    $ renpy.quit()
                "Go back":
                    jump age_gate

    $ player_name = renpy.input("What's your name?", default="Wolf", length=16).strip() or "Wolf"
    $ player_name = player_name.replace("{", "{{")

label intro:
    scene bg street_old
    "Headlights. A horn. A very large truck with no intention of stopping."
    scene bg black
    "..."

    scene bg zootopia
    "You wake up on a sidewalk. Animals in work clothes step around you."
    "You have paws. A tail. A wolf's nose. You can't remember what you had before."
    "Maybe someone can tell you where you are. You start walking."

    scene bg zootopia_2 with dissolve
    "Cafe tables. Striped awnings. A train slides overhead. None of it rings a bell."
    "A shopkeeper takes one look at your face and suddenly has something to do inside."

    scene bg zootopia_3 with dissolve
    "Another street, longer than the last. The towers get taller and your feet get sorer."
    "Down at the end, something gold catches the sun."

    scene bg zpd_outside with dissolve
    "A badge, big as a car, hangs over a pair of glass doors."
    "If anyone here helps lost people, it's whoever owns that."

    scene bg zpd with dissolve
    $ stage("clawhauser", "player")
    claw "Hi there! Welcome to the ZPD! Ooh, you look like you've had a day."
    me "I don't know where I am. Or... much of anything."
    claw "Oh, you poor thing. Okay. Do you have a name?"
    me "[player_name]. That's the one thing I've got."
    $ stage("clawhauser", "judy", "player")
    judy "Clawhauser? Everything all right?"
    claw "Judy! [player_name] here is really lost."
    judy "Then let's start with where you are. Come on, I'll show you around."

label tour:
    $ stage("judy", "player")
    "Judy hands you a folded city map."
    judy "Gray spots aren't open to you yet. That changes as you get your feet under you."
    judy "This is the ZPD. Clawhauser's at the desk, and Chief Bogo hands out the work."
    judy "That's City Hall. Mayor Foxington doesn't see just anyone."
    judy "That's the gym. You won't need it unless you pick fights."
    judy "My apartment's over there. We are not at that stage."
    judy "The old warehouse is boarded up. Nobody goes in."
    judy "What's your number, in case you get lost again?"
    me "I don't think I own a phone."
    judy "We'll have to fix that. The shop sells them."

label chase:
    $ clear_stage()
    scene bg zootopia
    "An engine screams. A car tears past, close enough to ruffle your fur."
    judy "Hey! Stop! [player_name], stay with me!"

label chase_try:
    "The driver swerves into the market district."
    menu:
        "Cut through the alley":
            scene bg alley with dissolve
            $ won = stat_check("agility", 2)
        "Shove a cart into the road":
            $ won = stat_check("strength", 2)
        "Watch where the car is heading":
            $ won = stat_check("wits", 2)

    $ pass_time(1)
    if not won:
        judy "Lost them! Wait, there, they're stuck in traffic. Go again!"
        jump chase_try

    "The car jolts to a stop. The driver bolts, and something small clatters to the pavement."
    "It's a charm, warm to the touch, carved with a symbol neither of you knows."
    $ stage("judy", "player")
    judy "Huh. That's not like anything I've seen."
    $ money += 60
    judy "Consultant's fee. Sixty bucks. Get yourself that phone."
    $ clear_stage()
    $ set_flag("chase")
    $ met.update(["judy", "clawhauser"])
    call cot_night
    jump city
