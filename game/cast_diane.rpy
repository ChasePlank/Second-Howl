# Mayor Foxington. All adults; nothing sexual is shown or described here.

define say_diane = speaker("diane", "Mayor Foxington")

label scene_diane_2:
    scene bg cityhall
    $ stage("diane", "player")
    say_diane "You noticed the window latch. Most visitors notice the portrait."
    me "Should a mayor care about latches?"
    say_diane "A mayor should care about everything. Some of us care expertly."
    $ clear_stage()
    return

label scene_diane_3:
    scene bg cityhall
    $ stage("diane", "player")
    say_diane "My schedule says this meeting ended ten minutes ago."
    me "Should I go?"
    say_diane "I didn't say that. I said what the schedule says."
    $ clear_stage()
    return

label scene_diane_4:
    scene bg cityhall
    $ stage("diane", "player")
    say_diane "Suppose a public figure once had a very different career."
    me "How different?"
    say_diane "Rooftops. Museums. A certain red paw print."
    say_diane "Purely hypothetical. You will notice I'm watching your face very closely."
    me "I didn't hear a thing."
    $ clear_stage()
    return

label scene_diane_5:
    scene bg cityhall
    $ stage("diane", "player")
    say_diane "I've drafted a statement. 'The mayor is spoken for.' Too much?"
    me "Is it true?"
    say_diane "I would like it to be. That is the question, you see."
    me "Then yes."
    "Under the desk, out of sight of the whole city, her paw finds yours and stays."
    say_diane "Perhaps not so hidden. Walk me out. Like this."
    $ clear_stage()
    return

label scene_diane_6:
    scene bg cityhall
    $ stage("diane", "player")
    say_diane "There's something on your collar. Allow me."
    "She straightens it and steals a small, neat kiss on the way past."
    say_diane "Old habits. I did leave you something this time."
    $ clear_stage()
    return

label scene_diane_7:
    scene bg cityhall
    $ stage("diane", "player")
    say_diane "I have been terribly proper about this. It's exhausting."
    "She sets her glasses on the desk and kisses you, unhurried and thorough, as though every meeting has been cancelled."
    "They have not. The intercom buzzes twice."
    say_diane "Let it buzz. I'm governing."
    $ clear_stage()
    return

label scene_diane_8:
    scene bg cityhall
    $ stage("diane", "player")
    say_diane "If the other story got out, I'd lose this office."
    say_diane "Being with you makes me careless. I find I'm smiling in budget hearings."
    me "I'll keep your secret."
    say_diane "I know. That's the frightening part. I never doubted it."
    $ clear_stage()
    return

label scene_diane_9:
    scene bg cityhall
    $ stage("diane", "player")
    say_diane "My calendar says I'm at a zoning dinner."
    me "Are you?"
    say_diane "It's a very private zoning matter. Bring your coat."
    $ clear_stage()
    return

label scene_diane_10:
    scene bg cityhall
    $ stage("diane", "player")
    say_diane "No speech. I wrote four and they were all dreadful."
    say_diane "I love you. You know who I was and who I'm trying to be, and you stayed for both."
    me "I love you too."
    $ clear_stage()
    return

label date_diane(pick):
    if pick == "movies":
        say_diane "A heist film. Wrong, wrong, and that would trip the alarm."
    elif pick == "restaurant":
        say_diane "Sit with your back to the wall. Old habit."
    elif pick == "park":
        say_diane "Twenty minutes with no one asking about potholes. Bliss."
    elif pick == "icecream":
        say_diane "If a reporter sees this cone, it's an endorsement."
    elif pick == "stroll":
        say_diane "I know this city from above. Show it to me from the sidewalk."
    elif pick == "arcade":
        say_diane "Laser maze. Start the timer and try to keep up."
    return
