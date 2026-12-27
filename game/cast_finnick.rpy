# Finnick. All adults; nothing sexual is shown or described here.

define say_finnick = speaker("finnick", "Finnick")

label scene_finnick_2:
    scene bg van
    $ stage("finnick", "player")
    say_finnick "You got a problem with how tall I am?"
    me "No."
    say_finnick "Then we're gonna be fine."
    $ clear_stage()
    return

label scene_finnick_3:
    scene bg van
    $ stage("finnick", "player")
    say_finnick "Used to run a popsicle hustle. Nobody suspects the little guy with the pacifier."
    $ clear_stage()
    return

label scene_finnick_4:
    scene bg van
    $ stage("finnick", "player")
    say_finnick "You see a kid costume in the back, you didn't."
    $ clear_stage()
    return

label scene_finnick_5:
    scene bg van
    $ stage("finnick", "player")
    say_finnick "Sleeping bag's in the back if the city chews you up. One night. Don't get mushy."
    $ clear_stage()
    return
