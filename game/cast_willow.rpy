# Nurse Willow. All adults; nothing sexual is shown or described here.

define say_willow = speaker("willow", "Nurse Willow")

label scene_willow_2:
    scene bg hospital
    $ stage("willow", "player")
    say_willow "Hold the ice on it. No, on the part that hurts."
    $ clear_stage()
    return

label scene_willow_3:
    scene bg hospital
    $ stage("willow", "player")
    say_willow "Night shift is quiet until it isn't. You're usually why it isn't."
    $ clear_stage()
    return

label scene_willow_4:
    scene bg hospital
    $ stage("willow", "player")
    say_willow "I've patched a lot of brave people. I'd rather have careful ones."
    $ clear_stage()
    return

label scene_willow_5:
    scene bg hospital
    $ stage("willow", "player")
    say_willow "I drank your coffee and saved your chart on top. That's as sentimental as I get."
    $ clear_stage()
    return
