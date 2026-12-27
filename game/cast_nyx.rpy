# Nyx: confident, proud, flirts first and takes the lead. All adults; nothing sexual is shown.

label scene_nyx_2:
    scene bg bar
    $ stage("nyx", "player")
    nyx "You came back. I told myself you would. I'm usually right."
    me "Lucky guess?"
    nyx "Darling, I don't guess. Sit where I can look at you."
    $ clear_stage()
    return

label scene_nyx_3:
    scene bg bar
    $ stage("nyx", "player")
    nyx "You want a rumor or a drink? Trick question. I've already chosen both."
    "She slides you a glass you didn't order. It's exactly what you wanted."
    nyx "Say thank you."
    me "Thank you."
    nyx "Mm. Manners. We'll get along."
    $ clear_stage()
    return

label scene_nyx_4:
    scene bg bar
    $ stage("nyx", "player")
    nyx "Walk me home after closing."
    me "Are you asking?"
    nyx "I'm telling you what you'd like to do. Am I wrong?"
    "She isn't."
    $ clear_stage()
    return

label scene_nyx_5:
    scene bg bar
    $ stage("nyx", "player")
    nyx "Let's not be vague. I don't share a stool with maybes."
    me "So what am I?"
    nyx "Mine. And I'm yours, which I don't say to just anyone. Agreed?"
    me "Agreed."
    "She takes your paw on top of the bar, in front of the whole room, and keeps it there while she pours one-handed."
    $ clear_stage()
    return

label scene_nyx_6:
    scene bg bar
    $ stage("nyx", "player")
    nyx "Closing time. You may have one."
    "She tips your chin up and brushes a light kiss across your mouth."
    nyx "One. Come back tomorrow and see if I'm generous."
    $ clear_stage()
    return

label scene_nyx_7:
    scene bg bar
    $ stage("nyx", "player")
    "The last customer is gone. She turns the sign and comes around the counter."
    nyx "I've been rationing you. I'm finished."
    "She walks you back against the bar, lifts your chin and kisses you deeply, taking her time, entirely in charge of when it ends."
    nyx "You may breathe now."
    $ clear_stage()
    return

label scene_nyx_8:
    scene bg bar
    $ stage("nyx", "player")
    nyx "Here's a secret, free of charge. I listen for your step on the stairs."
    nyx "You'll keep that to yourself, won't you, wolf?"
    me "Of course."
    nyx "Good. Now stay until closing. I'm not done with you."
    $ clear_stage()
    return

label scene_nyx_9:
    scene bg bar
    $ stage("nyx", "player")
    "She sets a key on the bar and covers it with one claw."
    nyx "Upstairs. Nobody goes up there."
    nyx "Lock the front when you're done admiring me, then follow."
    $ clear_stage()
    return

label scene_nyx_10:
    scene bg bar
    $ stage("nyx", "player")
    nyx "I run this room. I decide who drinks, who talks and who leaves."
    nyx "And I've decided on you. You stay."
    nyx "I love you. Now say it, and look at me while you do."
    me "I love you, Nyx."
    "For once it takes her a moment to answer."
    nyx "...Yes. That's the one I'm keeping."
    $ clear_stage()
    return

label date_nyx(pick):
    if pick == "movies":
        nyx "Sit close. I'll tell you who did it when I feel like it."
    elif pick == "restaurant":
        nyx "I've already ordered for us. You'll love it."
    elif pick == "park":
        nyx "Carry the basket, darling. You look good doing it."
    elif pick == "icecream":
        nyx "Black cherry for me. You'll try it too."
    elif pick == "stroll":
        nyx "Take my arm. Now walk at my pace."
    elif pick == "arcade":
        nyx "I intend to beat you at every machine. You may watch me do it."
    return
