# Judy's arc: getting you on your feet (1-3), growing close (4-7), love (8-10).
# Nick notices along the way. Levels 6 and 9 have blank private slots in slots.rpy.

label scene_judy_2:
    scene bg zootopia
    $ stage("judy", "player")
    judy "See that train? Three climates in one ride. I still press my nose to the window."
    me "You really love this place."
    judy "I fought hard to get here. It didn't always love me back. It's worth it anyway."
    judy "You don't have to know who you were to belong here. Start with where you like to eat."
    $ stage("nick", "judy", "player")
    nick "Aw. The deluxe tour. I got a ticket quota and a lecture."
    judy "You got both because you earned both."
    nick "Sure, Carrots. Just saying. You never packed me a lunch."
    $ clear_stage()
    return

label scene_judy_3:
    scene bg zpd
    $ stage("judy", "player")
    judy "You can head home, you know. I'm only finishing reports."
    me "I don't really have a home yet."
    judy "...Then pull up a chair. We'll circle apartment listings after."
    judy "I like having someone here. Don't make it a thing."
    $ stage("nick", "judy", "player")
    nick "Reports and apartment hunting. Careful, wolf. Next she'll be naming a drawer for you."
    judy "Go home, Nick."
    nick "I was waiting to walk you out. Like usual."
    judy "Oh. Raincheck?"
    nick "Yeah. Raincheck."
    $ clear_stage()
    return

label scene_judy_4:
    scene bg zootopia
    $ stage("judy", "player")
    judy "Here. That's my spare key card for the lobby."
    judy "My apartment's tiny, the walls are thin and the neighbors argue. Come by anyway."
    me "Is that an official invitation?"
    judy "It's a very unofficial one."
    "Your map now shows Judy's apartment."
    $ stage("nick", "player")
    nick "A key card. Huh. I've known her a lot longer than you."
    nick "I waited outside that lobby in the rain once. Be nice to her. That's not advice."
    $ clear_stage()
    return

label scene_judy_5:
    scene bg apartment
    $ stage("judy", "player")
    judy "My parents keep asking who 'the wolf' is. I never know what to call you."
    me "What do you want to call me?"
    judy "Mine. Officially. If you'll have me."
    me "Yes."
    "She slips her paw into yours and doesn't let go the whole way home."
    judy "Okay. I'm telling Mom. Cover your ears, she's going to scream."
    $ clear_stage()
    return

label after_judy_5:
    scene bg zpd
    $ stage("nick", "judy")
    nick "You've been busy."
    judy "Say what you mean, Nick."
    nick "I mean you used to call me first."
    judy "You're my friend. That hasn't changed."
    nick "Friend. Right. Good talk."
    $ clear_stage()
    return

label after_judy_6:
    scene bg zpd
    $ stage("nick", "player")
    nick "She hummed all through briefing. She doesn't hum."
    me "Is that a problem?"
    nick "Who got her through the worst case of her life? Think about that when you're feeling lucky."
    $ clear_stage()
    return

label scene_judy_6:
    scene bg apartment
    $ stage("judy", "player")
    judy "You've got a crumb. Right there. Hold still."
    "There is no crumb. She kisses you, light and quick."
    judy "...I've been planning that since breakfast."
    $ clear_stage()
    return

label scene_judy_7:
    scene bg park
    $ stage("judy", "player")
    judy "I kept telling myself those little kisses were enough."
    me "Were they?"
    judy "Not even close."
    "She pulls you down by both sides of your collar. This kiss is slow and deep, and neither of you hurries to end it."
    judy "Wow. Okay. I'm going to be useless at briefing tomorrow."
    $ clear_stage()
    return

label after_judy_7:
    scene bg bar
    $ stage("nick", "player")
    nick "Saw you two in the park. Cute."
    nick "Here's a tip. She picks up strays and fixes them. Then she gets bored."
    me "Is that what happened to you?"
    "His smile stays where it is. His eyes don't."
    nick "Watch your mouth, rookie."
    $ clear_stage()
    return

label scene_judy_8:
    scene bg apartment
    $ stage("judy", "player")
    judy "I'm good at being brave on the job. This is harder."
    judy "When you're late, I watch the door. I've never watched a door for anyone."
    me "I'm not going anywhere."
    judy "You can't promise that. Promise you'll try."
    me "I'll try. Every day."
    $ clear_stage()
    return

label after_judy_9:
    scene bg zpd
    $ stage("nick", "judy")
    nick "Tell me there's still a partnership here."
    judy "There is, when you show up as my partner."
    nick "And when it comes down to him or me?"
    judy "Don't make it come down to that."
    nick "Too late, Carrots."
    $ clear_stage()
    return

label scene_judy_9:
    scene bg apartment
    $ stage("judy", "player")
    "There's a second toothbrush on her sink, still in the packet."
    judy "I bought it weeks ago. I kept losing my nerve."
    judy "Stay tonight? I want to wake up and find you're still here."
    $ clear_stage()
    return

label scene_judy_10:
    scene bg zootopia
    $ stage("judy", "player")
    "You're back at the spot where she first showed you the trains."
    judy "You woke up here with nothing. No name for any of it."
    me "I had my name."
    judy "And now you've got a city, a badge to work beside and me."
    judy "I love you, [player_name]."
    me "I love you too."
    $ clear_stage()
    return

# Quest scenes
label win_judy_tour:
    scene bg zootopia
    $ stage("judy", "player")
    judy "Sahara Square for the heat, Tundratown for the ice pops, and the Rainforest District if you like wet fur."
    me "Which is your favorite?"
    judy "All of it. That's the problem."
    return

label intro_judy_backup:
    scene bg zootopia
    $ stage("nick", "judy", "player")
    judy "This one's risky, so Nick's our backup."
    nick "Backup. Love that for me."
    return

label win_judy_backup:
    $ stage("nick", "judy", "player")
    judy "You read that perfectly!"
    nick "I was right behind you, by the way. In case anyone's counting."
    return

label intro_judy_pickup:
    scene bg apartment
    $ stage("judy", "player")
    judy "You came to get me? Give me two minutes and one boot."
    return

label win_judy_pickup:
    scene bg zpd
    $ stage("nick", "judy", "player")
    nick "I brought her usual coffee. Oh. She's already got one."
    judy "[player_name] picked it up. Thanks though, Nick."
    nick "No problem. I'll drink both."
    return

label intro_judy_team:
    scene bg zpd
    $ stage("nick", "bogo", "judy", "player")
    nick "Warehouse district. Me and Carrots, like old times."
    bogo "Hopps goes with the wolf. You're on the radio, Wilde."
    nick "You're joking."
    bogo "Do I look like I'm joking?"
    return

label win_judy_team:
    $ stage("nick", "judy", "player")
    judy "Good work on the radio."
    nick "Yeah. Great radio. Best seat in the house to hear you two laughing."
    return

# Date lines
label date_judy(pick):
    if pick == "stroll":
        judy "This is my favorite thing. No case, no clock. Just the city and you."
    elif pick == "movies":
        judy "If the bunny dies first, we're leaving."
    elif pick == "restaurant":
        judy "I ironed something for this. Please notice."
    elif pick == "park":
        judy "Sit. I want to hear about your day, even the boring parts."
    elif pick == "icecream":
        judy "Ice pops are better, but I'll allow it."
    else:
        judy "I'm a trained officer. That claw machine is going down."
    if level("judy") >= 5 and "partner" not in flags:
        "Her phone buzzes. It's Nick, asking where she is. She turns it face down."
    return
