# Roxy. All adults; nothing sexual is shown or described here.

define say_roxy = speaker("roxy", "Roxy")

label scene_roxy_2:
    scene bg pizzaplex
    $ stage("roxy", "player")
    say_roxy "Go on. Say the hair looks good."
    me "The hair looks good."
    say_roxy "I know. ...Say it again, slower."
    $ clear_stage()
    return

label scene_roxy_3:
    scene bg pizzaplex
    $ stage("roxy", "player")
    say_roxy "You didn't run this time."
    me "You're yourself this time."
    say_roxy "Yeah. So if I sit this close, it's because I want to."
    $ clear_stage()
    return

label scene_roxy_4:
    scene bg pizzaplex
    $ stage("roxy", "player")
    say_roxy "I don't remember much from when that thing had me."
    say_roxy "I remember chasing you. I'm... not great at apologizing."
    me "You don't owe me for that."
    say_roxy "Don't be nice about it. ...Okay. Be a little nice."
    $ clear_stage()
    return

label scene_roxy_5:
    scene bg pizzaplex
    $ stage("roxy", "player")
    say_roxy "So people are asking if I'm taken. Obviously everybody wants me."
    me "Are you taken?"
    say_roxy "I could be. If someone asked right."
    me "Be mine?"
    "She grabs your paw and holds it up like a trophy."
    say_roxy "Yes! Finally. You're so slow for a wolf."
    $ clear_stage()
    return

label scene_roxy_6:
    scene bg pizzaplex
    $ stage("roxy", "player")
    say_roxy "Lipstick check. Come here."
    "She plants a light kiss and inspects you."
    say_roxy "Purple's your color. Keep it on."
    $ clear_stage()
    return

label scene_roxy_7:
    scene bg pizzaplex
    $ stage("roxy", "player")
    say_roxy "I practiced this in the mirror. Don't laugh."
    "Then she forgets whatever she practiced, pulls you close and kisses you long and deep, her claws careful at your back."
    "She doesn't check the mirror afterward. Not once."
    say_roxy "...Was I good? No. Don't answer. I could tell."
    $ clear_stage()
    return

label scene_roxy_8:
    scene bg pizzaplex
    $ stage("roxy", "player")
    say_roxy "What if my voice box glitches, or the paint chips? What if I'm second?"
    me "Then you're second and I'm still here."
    say_roxy "...Nobody's ever finished that sentence like that."
    $ clear_stage()
    return

label scene_roxy_9:
    scene bg pizzaplex
    $ stage("roxy", "player")
    say_roxy "After closing the whole place is ours."
    "She has dimmed every light but one, and there isn't a mirror in sight."
    say_roxy "I don't need an audience tonight. Just you."
    $ clear_stage()
    return

label scene_roxy_10:
    scene bg pizzaplex
    $ stage("roxy", "player")
    say_roxy "I moved a picture. Of me. To make room for one of us."
    say_roxy "That's huge. You get that it's huge, right?"
    say_roxy "I love you. You're number one. Don't tell me if I'm number two."
    me "You're my number one. I love you too."
    $ clear_stage()
    return

label date_roxy(pick):
    if pick == "movies":
        say_roxy "Why isn't there a wolf like me in this? It'd be better."
    elif pick == "restaurant":
        say_roxy "I can't eat, but I look amazing at this table."
    elif pick == "park":
        say_roxy "Race you to the fountain. Go!"
    elif pick == "icecream":
        say_roxy "You eat it. I'll hold it for the photo."
    elif pick == "stroll":
        say_roxy "Everyone's staring. Obviously. Walk closer so they know."
    elif pick == "arcade":
        say_roxy "Every high score here is mine. Except that one. Fix it, Roxy."
    return
