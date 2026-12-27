# Nyx. All adults; nothing sexual is shown or described here.

label scene_nyx_2:
    scene bg bar
    $ stage("nyx", "player")
    nyx "People talk to whoever's wiping the glass. I wipe a lot of glasses."
    me "Heard anything about me?"
    nyx "That you ask questions like someone with no past. Careful with that."
    $ clear_stage()
    return

label scene_nyx_3:
    scene bg bar
    $ stage("nyx", "player")
    nyx "You want a rumor or a drink? The good ones come with both."
    "She slides you a glass you didn't order. It's exactly what you wanted."
    $ clear_stage()
    return

label scene_nyx_4:
    scene bg bar
    $ stage("nyx", "player")
    nyx "I never repeat who told me. That goes for you too."
    me "And what do you never tell anyone?"
    nyx "Buy me a jar of the good cherries and ask again."
    $ clear_stage()
    return

label scene_nyx_5:
    scene bg bar
    $ stage("nyx", "player")
    nyx "Corner seat's yours. It sees both doors."
    nyx "I used to sit there myself, watching for someone who didn't come back."
    $ clear_stage()
    return

label scene_nyx_7:
    scene bg bar
    $ stage("nyx", "player")
    "The last customer is gone. She turns the sign and comes around the counter."
    nyx "I've had a bar between us all this time. It was convenient."
    "Her tail loops around your ankle as she kisses you."
    nyx "Don't look so pleased. ...Fine. A little pleased."
    $ clear_stage()
    return

label scene_nyx_8:
    scene bg bar
    $ stage("nyx", "player")
    nyx "I trade in secrets, so here's one for free."
    nyx "I listen for your step on the stairs. Every night."
    me "What do I get charged for that one?"
    nyx "Stay until closing. Then we're even."
    $ clear_stage()
    return

label scene_nyx_10:
    scene bg bar
    $ stage("nyx", "player")
    nyx "Everyone in this city has told me something they love. I just nod."
    nyx "I wasn't going to hand mine to anyone."
    nyx "It's you. I love you. Say it back where only I can hear."
    "You lean close and tell her."
    nyx "There. That one I'm keeping."
    $ clear_stage()
    return

label date_nyx(pick):
    if pick == "movies":
        nyx "Old mysteries. I'll whisper who did it, and I'll be right."
    elif pick == "restaurant":
        nyx "Someone else is pouring tonight. I'm judging them."
    elif pick == "park":
        nyx "Daylight hates me, but the company helps."
    elif pick == "icecream":
        nyx "Black cherry. Don't act surprised."
    elif pick == "stroll":
        nyx "Every doorway has a story. Keep walking and I'll tell you three."
    elif pick == "arcade":
        nyx "Lights and noise. Nobody can eavesdrop. I like it more than I expected."
    return
