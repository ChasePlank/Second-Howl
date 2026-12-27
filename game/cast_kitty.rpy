# Kitty Softpaws. All adults; nothing sexual is shown or described here.

define say_kitty = speaker("kitty", "Kitty Softpaws")

label scene_kitty_2:
    scene bg market
    $ stage("kitty", "player")
    say_kitty "Looking for your wallet?"
    me "Is it gone?"
    say_kitty "It was. I put it back. You needed it more than I did."
    $ clear_stage()
    return

label scene_kitty_3:
    scene bg market
    $ stage("kitty", "player")
    say_kitty "You didn't even check your pockets this time."
    me "Should I?"
    say_kitty "Maybe I was only looking for an excuse to get close."
    $ clear_stage()
    return

label scene_kitty_4:
    scene bg market
    $ stage("kitty", "player")
    "She holds up one paw. No claws come out."
    say_kitty "Someone I trusted took them. That's why they call me Softpaws."
    me "I'm sorry."
    say_kitty "Don't pity me. It made me very, very quiet."
    $ clear_stage()
    return

label scene_kitty_5:
    scene bg market
    $ stage("kitty", "player")
    say_kitty "I don't do labels. Labels are how they find you."
    "Her paw slides into yours, and this time she isn't checking for a ring."
    say_kitty "...So don't lose this one. I'm yours. Say it back."
    me "And I'm yours."
    say_kitty "Good. Hold on. I might still try to run, out of habit."
    $ clear_stage()
    return

label scene_kitty_6:
    scene bg market
    $ stage("kitty", "player")
    say_kitty "You're too easy to sneak up on."
    "A kiss brushes your mouth, and she is three steps away before you blink."
    say_kitty "If you want it back, catch me."
    $ clear_stage()
    return

label scene_kitty_7:
    scene bg market
    $ stage("kitty", "player")
    say_kitty "I'm not running this time."
    "She backs you against the wall of the stall and kisses you properly, long and slow, claws nowhere and tail wrapped round your leg."
    say_kitty "Don't you dare look smug."
    me "Who, me?"
    say_kitty "Fine. Look smug. You've earned it."
    $ clear_stage()
    return

label scene_kitty_8:
    scene bg market
    $ stage("kitty", "player")
    say_kitty "There was someone once. We were both too good at leaving."
    me "Are you leaving?"
    say_kitty "I bought a plant. Do you know what that means for a cat like me?"
    say_kitty "It means somebody has to water it. So I have to come back."
    $ clear_stage()
    return

label scene_kitty_9:
    scene bg market
    $ stage("kitty", "player")
    say_kitty "I brought something. Don't make a face."
    "It's a small bag with her things in it."
    say_kitty "I'm not saying I'm staying. I'm saying ask me to."
    $ clear_stage()
    return

label scene_kitty_10:
    scene bg market
    $ stage("kitty", "player")
    "She presses something into your paw: a small, old key."
    say_kitty "Everything I own that I didn't steal is behind that lock. It isn't much."
    say_kitty "I love you. If you tell anyone I said it first, I'll deny it."
    me "I love you too."
    $ clear_stage()
    return

label date_kitty(pick):
    if pick == "movies":
        say_kitty "The thief in this is terrible. Look at those footsteps."
    elif pick == "restaurant":
        say_kitty "Order the cream. I'll pay. With my own money, stop staring."
    elif pick == "park":
        say_kitty "Rooftops are better, but this will do."
    elif pick == "icecream":
        say_kitty "Big sad eyes get me an extra scoop. Watch."
    elif pick == "stroll":
        say_kitty "Three unlocked windows on this street. I'm only observing."
    elif pick == "arcade":
        say_kitty "The prize counter isn't even guarded. Relax, I'm winning it fairly."
    return
