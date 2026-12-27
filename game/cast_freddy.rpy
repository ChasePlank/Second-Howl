# Freddy. All adults; nothing sexual is shown or described here.

define say_freddy = speaker("freddy", "Freddy")

label scene_freddy_2:
    scene bg pizzaplex
    $ stage("freddy", "player")
    say_freddy "Superstar! Have you eaten? Have you rested?"
    $ clear_stage()
    return

label scene_freddy_3:
    scene bg pizzaplex
    $ stage("freddy", "player")
    say_freddy "When my battery was stuck, I could not protect anyone. Thank you for protecting them."
    $ clear_stage()
    return

label scene_freddy_4:
    scene bg pizzaplex
    $ stage("freddy", "player")
    say_freddy "You do not remember where you came from. That is all right. You may start a playlist of new memories."
    $ clear_stage()
    return

label scene_freddy_5:
    scene bg pizzaplex
    $ stage("freddy", "player")
    say_freddy "I have added you to the list of family. It is a short, excellent list."
    $ clear_stage()
    return
