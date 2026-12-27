# Mr. Big. All adults; nothing sexual is shown or described here.

define say_mrbig = speaker("mrbig", "Mr. Big")

label scene_mrbig_2:
    scene bg estate
    $ stage("mrbig", "player")
    say_mrbig "You did a small thing for me. I remember small things."
    $ clear_stage()
    return

label scene_mrbig_3:
    scene bg estate
    $ stage("mrbig", "player")
    say_mrbig "Sit. Have a pastry. Nobody is getting iced over a pastry."
    $ clear_stage()
    return

label scene_mrbig_4:
    scene bg estate
    $ stage("mrbig", "player")
    say_mrbig "My daughter's wedding was the happiest day of my life. I cried. You will not repeat that."
    $ clear_stage()
    return

label scene_mrbig_5:
    scene bg estate
    $ stage("mrbig", "player")
    say_mrbig "You came here as a stranger with no family. That is a sad condition. I am correcting it."
    $ clear_stage()
    return
