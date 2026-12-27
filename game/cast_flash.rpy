# Flash. All adults; nothing sexual is shown or described here.

define say_flash = slow_speaker("flash", "Flash")

label scene_flash_2:
    scene bg dmv
    $ stage("flash", "player")
    say_flash "Why... did the sloth... cross... the road?"
    me "Why?"
    say_flash "Ask me... on Thursday."
    $ clear_stage()
    return

label scene_flash_3:
    scene bg dmv
    $ stage("flash", "player")
    "On the freeway, his car passes you like a comet."
    say_flash "You... saw... nothing."
    $ clear_stage()
    return

label scene_flash_4:
    scene bg dmv
    $ stage("flash", "player")
    say_flash "At work... everyone waits... on me."
    say_flash "Out there... nothing... does."
    $ clear_stage()
    return

label scene_flash_5:
    scene bg dmv
    $ stage("flash", "player")
    say_flash "You always... wait... for the end... of my sentence."
    say_flash "That's... a real... friend."
    $ clear_stage()
    return
