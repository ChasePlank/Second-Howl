# Rita. All adults; nothing sexual is shown or described here.

define say_rita = speaker("rita", "Rita")

label scene_rita_2:
    scene bg shop
    $ stage("rita", "player")
    say_rita "You break it, you bought it. You sneeze on it, you bought it."
    $ clear_stage()
    return

label scene_rita_3:
    scene bg shop
    $ stage("rita", "player")
    say_rita "Washed your coin before I took it. Habit. Also it was sticky."
    $ clear_stage()
    return

label scene_rita_4:
    scene bg shop
    $ stage("rita", "player")
    say_rita "I started with a blanket on the sidewalk. Now there's a door and a bell."
    $ clear_stage()
    return

label scene_rita_5:
    scene bg shop
    $ stage("rita", "player")
    say_rita "Set aside the good stuff for you. Don't tell the regulars, they bite."
    $ clear_stage()
    return
