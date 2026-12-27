# Monty. All adults; nothing sexual is shown or described here.

define say_monty = speaker("monty", "Monty")

label scene_monty_2:
    scene bg pizzaplex
    $ stage("monty", "player")
    say_monty "Mini golf. Now. You're goin' down."
    $ clear_stage()
    return

label scene_monty_3:
    scene bg pizzaplex
    $ stage("monty", "player")
    say_monty "Bass carries the whole band. Nobody claps for the bass."
    me "I was clapping."
    say_monty "...Yeah?"
    $ clear_stage()
    return

label scene_monty_4:
    scene bg pizzaplex
    $ stage("monty", "player")
    say_monty "I wreck stuff when I get mad. Trying to do that less."
    $ clear_stage()
    return

label scene_monty_5:
    scene bg pizzaplex
    $ stage("monty", "player")
    say_monty "Got you a pass to my golf course. Lifetime. Don't make it weird."
    $ clear_stage()
    return
