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
    carmelita "There's music at a place by the docks. I dance. Don't look surprised."
    "She leads. She is very good, and she knows it."
    carmelita "You're keeping up. That's annoying."
    $ clear_stage()
    return

label scene_carmelita_7:
    scene bg zpd
    $ stage("carmelita", "player")
    carmelita "You jumped in front of me today. Never do that again."
    me "I'd do it again."
    carmelita "¡Ay! You impossible..."
    "She grabs your shirt and kisses you hard, then fixes your collar as if it were evidence."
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
