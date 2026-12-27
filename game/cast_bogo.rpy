# Chief Bogo. All adults; nothing sexual is shown or described here.

label scene_bogo_2:
    scene bg zpd
    $ stage("bogo", "player")
    bogo "You're still here."
    me "You keep giving me work."
    bogo "Don't read into it."
    $ clear_stage()
    return

label scene_bogo_3:
    scene bg zpd
    $ stage("bogo", "player")
    bogo "That was competent. I won't be saying it twice."
    $ clear_stage()
    return

label scene_bogo_4:
    scene bg zpd
    $ stage("bogo", "player")
    "His phone plays three seconds of a Gazelle concert before he slaps it silent."
    bogo "You heard nothing."
    me "Not a note."
    bogo "Good answer."
    $ clear_stage()
    return

label scene_bogo_5:
    scene bg zpd
    $ stage("bogo", "player")
    bogo "I've seen officers come through with something to prove. You came through with nothing at all."
    bogo "You built it anyway. Now get out of my office."
    $ clear_stage()
    return
