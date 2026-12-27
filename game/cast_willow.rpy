# Nurse Willow. All adults; nothing sexual is shown or described here.

define say_willow = speaker("willow", "Nurse Willow")

label scene_willow_2:
    scene bg hospital
    $ stage("willow", "player")
    say_willow "Hold the ice on it. No, on the part that hurts."
    me "You're very calm."
    say_willow "One of us has to be. You're bleeding on my floor."
    $ clear_stage()
    return

label scene_willow_3:
    scene bg hospital
    $ stage("willow", "player")
    say_willow "Night shift is quiet until it isn't. You're usually why it isn't."
    say_willow "Sit. You can fold gauze while you're not dying."
    $ clear_stage()
    return

label scene_willow_4:
    scene bg hospital
    $ stage("willow", "player")
    "She falls asleep at the desk for almost a minute, then catches you watching."
    say_willow "You didn't see that."
    me "See what?"
    say_willow "Good. You're learning."
    $ clear_stage()
    return

label scene_willow_5:
    scene bg hospital
    $ stage("willow", "player")
    say_willow "I write 'stable' on a lot of charts. I check yours twice."
    me "Is something wrong with me?"
    say_willow "No. That's what I can't explain to the day nurse."
    $ clear_stage()
    return

label scene_willow_7:
    scene bg hospital
    $ stage("willow", "player")
    say_willow "Give me your paw. I'm taking your pulse."
    "She counts for a long while, and doesn't let go when she's done."
    say_willow "Too fast."
    "She leans in and kisses you, quickly, before the call bell can ring."
    say_willow "That's not in your file."
    $ clear_stage()
    return

label scene_willow_8:
    scene bg hospital
    $ stage("willow", "player")
    say_willow "I don't get attached. It's the first thing you learn in this job."
    say_willow "I was very good at it. Then you kept coming back."
    me "Want me to stop?"
    say_willow "I want you to come back without stitches."
    $ clear_stage()
    return

label scene_willow_10:
    scene bg hospital
    $ stage("willow", "player")
    say_willow "I traded shifts. A whole weekend. I haven't done that in three years."
    me "What will you do with it?"
    say_willow "Sleep. Eat something hot. Do both next to you."
    say_willow "I love you. Please be careful with yourself. That part's mine now."
    me "I love you too."
    $ clear_stage()
    return

label date_willow(pick):
    if pick == "movies":
        say_willow "If I doze off, wake me for the ending."
    elif pick == "restaurant":
        say_willow "Hot food, sitting down. This is luxury."
    elif pick == "park":
        say_willow "Fresh air and nobody paging me. I could stay right here."
    elif pick == "icecream":
        say_willow "Doctor's orders. I'm not a doctor. Get two."
    elif pick == "stroll":
        say_willow "Walk slower. I've been running since sundown."
    elif pick == "arcade":
        say_willow "My reflexes are excellent. Ask anyone I've caught mid-faint."
    return
