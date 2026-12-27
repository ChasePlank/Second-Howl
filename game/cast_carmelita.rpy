# Carmelita. All adults; nothing sexual is shown or described here.

label scene_carmelita_2:
    scene bg zpd
    $ stage("carmelita", "player")
    carmelita "Rule one. Don't touch my shock pistol."
    me "What's rule two?"
    carmelita "Don't make me repeat rule one."
    $ clear_stage()
    return

label scene_carmelita_3:
    scene bg zpd
    $ stage("carmelita", "player")
    carmelita "You took my side in there. Why?"
    me "You were right."
    carmelita "Hm. Buy me a coffee, and tell me what else I'm right about."
    $ clear_stage()
    return

label scene_carmelita_4:
    scene bg zpd
    $ stage("carmelita", "player")
    carmelita "I chased one thief across half the world. He always got away smiling."
    carmelita "People said I didn't really want to catch him."
    me "Did you?"
    carmelita "I wanted to stop running. I didn't know that was a different thing."
    $ clear_stage()
    return

label scene_carmelita_5:
    scene bg zpd
    $ stage("carmelita", "player")
    carmelita "I need a straight answer. Are we something, or am I wasting my evenings?"
    me "We're something."
    carmelita "Then we're official. I don't do halfway."
    "She grabs your paw and marches down the street with it, daring anyone to comment."
    carmelita "What? Keep walking."
    $ clear_stage()
    return

label scene_carmelita_6:
    scene bg zpd
    $ stage("carmelita", "player")
    carmelita "Hold still. You've got my report in your teeth."
    "A quick, light kiss lands at the corner of your mouth."
    carmelita "Don't read into it. ...Read into it a little."
    $ clear_stage()
    return

label scene_carmelita_7:
    scene bg zpd
    $ stage("carmelita", "player")
    carmelita "You've been looking at me like that all shift."
    "She shuts the file, pulls you up out of the chair and kisses you properly, with all the fire she usually saves for suspects."
    "Her tail gives her away the entire time."
    carmelita "If you tell Bogo, I'll deny it and then arrest you."
    $ clear_stage()
    return

label scene_carmelita_8:
    scene bg zpd
    $ stage("carmelita", "player")
    carmelita "I keep a bag packed. Always have. Next lead, next city."
    carmelita "This morning I unpacked it."
    me "All of it?"
    carmelita "Don't push. There's still a toothbrush in there. ...Fine. All of it."
    $ clear_stage()
    return

label scene_carmelita_9:
    scene bg zpd
    $ stage("carmelita", "player")
    carmelita "Shift's over. Radio's off. Don't say anything clever."
    "She hands you a helmet and waits by her bike."
    carmelita "Come on. I'm cooking, and you're staying."
    $ clear_stage()
    return

label scene_carmelita_10:
    scene bg zpd
    $ stage("carmelita", "player")
    carmelita "Inspector's report. Suspect: one wolf. Charge: theft."
    me "What did I take?"
    carmelita "Don't be dense. I love you. Case closed."
    me "I love you too."
    $ clear_stage()
    return

label date_carmelita(pick):
    if pick == "movies":
        carmelita "That detective contaminated the whole scene. Shameful."
    elif pick == "restaurant":
        carmelita "Ask them for the hot sauce. The real one."
    elif pick == "park":
        carmelita "I'm not watching the exits. I'm watching two of them."
    elif pick == "icecream":
        carmelita "Chili chocolate. Stop making that face and try it."
    elif pick == "stroll":
        carmelita "If anyone runs, I'm chasing them. Date or not."
    elif pick == "arcade":
        carmelita "The shooting gallery. Loser buys dinner."
    return
