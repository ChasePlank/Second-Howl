# Priscilla. All adults; nothing sexual is shown or described here.

define say_priscilla = speaker("priscilla", "Priscilla")

label scene_priscilla_2:
    scene bg dmv
    $ stage("priscilla", "player")
    say_priscilla "Flash told... a joke. I am... still... laughing."
    $ clear_stage()
    return

label scene_priscilla_3:
    scene bg dmv
    $ stage("priscilla", "player")
    say_priscilla "I moved... your form... to the top."
    me "Thank you!"
    say_priscilla "It will be... Friday."
    $ clear_stage()
    return

label scene_priscilla_4:
    scene bg dmv
    $ stage("priscilla", "player")
    say_priscilla "People shout... at the window. You... don't."
    $ clear_stage()
    return

label scene_priscilla_5:
    scene bg dmv
    $ stage("priscilla", "player")
    say_priscilla "I brought... two mugs. One... says... your name."
    $ clear_stage()
    return
