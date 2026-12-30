# Krystal: proud, kind and stubborn, the last of Cerinia, and a telepath. All adults; nothing sexual is shown.

define say_krystal = speaker("krystal", "Krystal")

label krystal_crash:
    scene bg zootopia
    $ stage("willow", "player")
    "A streak of fire crosses the sky and comes down hard behind the hospital."
    willow "That was a ship. There's somebody in it. Come on!"
    scene bg crash_site
    # The flight suit is only worn while she is leaving her ship.
    $ outfit = "flight"
    $ stage("krystal", "willow", "player")
    say_krystal "Do not... touch the... who are you?"
    willow "I'm your nurse. You're hurt, and he's strong enough to carry you."
    say_krystal "You are frightened for me. Both of you. ...Very well."
    "She is asleep before you reach the doors."
    $ outfit = None
    scene bg hospital
    $ stage("willow", "player")
    willow "Broken leg, a fever and nobody to call. I can't sit with her all day. Will you help me?"
    me "Of course."
    $ clear_stage()
    $ set_flag("krystal")
    $ met.add("krystal")
    return

label scene_krystal_2:
    scene bg hospital
    $ stage("krystal", "player")
    "The fever breaks sometime near dawn. You are still holding the cup."
    say_krystal "You stayed. I could feel someone there, each time I surfaced."
    me "Willow had other patients."
    say_krystal "That is true, and it is not why you stayed."
    $ clear_stage()
    return

label scene_krystal_3:
    scene bg hospital
    $ stage("krystal", "player")
    say_krystal "I can hear thoughts. You should know that before you have many more of them."
    me "Can you hear where I came from?"
    "She is quiet for a long moment."
    say_krystal "No. There is a door with nothing behind it. I have one of those too. Mine had a planet behind it."
    $ clear_stage()
    return

label scene_krystal_4:
    scene bg hospital
    $ stage("krystal", "player")
    say_krystal "I do not like needing help. I was the one who flew in to help."
    me "Then hate it, and take the arm anyway."
    "She glares, and takes the arm."
    $ clear_stage()
    return

label scene_krystal_5:
    scene bg dojo
    $ stage("krystal", "player")
    say_krystal "I am not your patient any more. So I may say this without you blaming the fever."
    say_krystal "I want you beside me. As mine, if you will be."
    me "I will."
    say_krystal "I know. I heard. I wanted to hear you say it."
    $ clear_stage()
    return

label scene_krystal_6:
    $ start_cg("krystal", 6, "park")
    "She sits close in the grass and waits until you stop wondering whether to."
    say_krystal "Yes. You may."
    "The kiss is light, and she is smiling before it ends."
    $ end_cg()
    return

label scene_krystal_7:
    $ start_cg("krystal", 7, "rooftop")
    "The city is loud, and then she rests her forehead to yours and it is perfectly quiet."
    "She kisses you slowly and fully, her paw at the back of your neck."
    say_krystal "That is what it is like inside my head when you are near."
    $ end_cg()
    return

label scene_krystal_8:
    scene bg park
    $ stage("krystal", "player")
    say_krystal "I had a whole world once. I do not often say its name aloud."
    say_krystal "Cerinia. It is easier with you holding my paw."
    $ clear_stage()
    return

label scene_krystal_9:
    scene bg bedroom
    $ stage("krystal", "player")
    say_krystal "I have flown a long way alone, and called it freedom."
    say_krystal "Stay tonight. I do not want to be free of you."
    $ clear_stage()
    return

label scene_krystal_10:
    scene bg rooftop
    $ stage("krystal", "player")
    say_krystal "I used to watch the sky for a way home."
    say_krystal "I watch the door now, for you. I love you. I did not need to read that in you first."
    me "I love you too."
    say_krystal "Say it once more. Out loud, and slowly."
    $ clear_stage()
    return

label date_krystal(pick):
    if pick == "movies":
        say_krystal "I knew the ending from the man three rows ahead. Think louder, so I hear only you."
    elif pick == "restaurant":
        say_krystal "The cook is very proud of this sauce. We must finish it."
    elif pick == "park":
        say_krystal "Grass, sky and no walls. Lie down beside me."
    elif pick == "icecream":
        say_krystal "We had nothing like this at home. I will need to try each one."
    elif pick == "stroll":
        say_krystal "So many minds hurrying. Yours is walking."
    elif pick == "arcade":
        say_krystal "No, I will not read where the little mole will pop up. ...Perhaps once."
    return

label mansion_first_krystal:
    scene bg mansion
    $ stage("krystal", "player")
    say_krystal "So many rooms, and laughter in several. It does not sound like an empty house."
    $ clear_stage()
    return

label mansion_room_krystal:
    scene bg room_krystal
    $ stage("krystal", "player")
    say_krystal "A window that faces the stars, and a stand for my staff."
    say_krystal "You chose this thinking of me. It is still all over the walls."
    $ clear_stage()
    return

label mansion_area_krystal:
    scene bg rooftop
    $ stage("krystal", "player")
    say_krystal "From here I can hear the whole city breathing. Sit with me a while."
    $ clear_stage()
    return
