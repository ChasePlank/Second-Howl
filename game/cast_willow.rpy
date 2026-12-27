# Nurse Willow: warm, kind and new to the job. All adults; nothing sexual is shown.

define say_willow = speaker("willow", "Nurse Willow")

label scene_willow_2:
    scene bg hospital
    $ stage("willow", "player")
    say_willow "There you are! Hold this ice on it. Gently, gently. Good."
    me "You're cheerful for this hour."
    say_willow "I'm new. I still get excited when the bandage stays on."
    $ clear_stage()
    return

label scene_willow_3:
    scene bg hospital
    $ stage("willow", "player")
    say_willow "I made you a chart with a little star on it. You're my most regular patient."
    me "Is that a good thing?"
    say_willow "It's good for my practice. It's not so good for you."
    $ clear_stage()
    return

label scene_willow_4:
    scene bg hospital
    $ stage("willow", "player")
    say_willow "I had my first really hard night. I kept thinking I'd done something wrong."
    me "Did you?"
    say_willow "The doctor says no. It helps to hear it twice. Will you sit a minute?"
    "You sit until her ears come back up."
    $ clear_stage()
    return

label scene_willow_5:
    scene bg hospital
    $ stage("willow", "player")
    say_willow "I've been trying to ask you something all night. I keep dropping things."
    me "Ask me."
    say_willow "Would you be my partner? Really, truly, the kind you tell your family about?"
    me "I'd love to."
    "She takes your paw in both of hers, then keeps one, and swings it gently down the quiet hallway."
    $ clear_stage()
    return

label scene_willow_6:
    scene bg hospital
    $ stage("willow", "player")
    say_willow "Hold very still. This is a new treatment."
    "She rises on her toes and gives you the softest little kiss."
    say_willow "Did it help? It helped me."
    $ clear_stage()
    return

label scene_willow_7:
    scene bg hospital
    $ stage("willow", "player")
    say_willow "My shift ended ten minutes ago, and I'm not going anywhere."
    "She closes the curtain, takes your face gently in her hands and kisses you, long and warm and certain."
    "Her ears are pink, but this time she doesn't apologize."
    say_willow "I've wanted to do that properly for so long."
    $ clear_stage()
    return

label scene_willow_8:
    scene bg hospital
    $ stage("willow", "player")
    say_willow "My first patient who went home well sent me a card. I keep it in my pocket."
    say_willow "I have something of yours in there now too. The paper star."
    say_willow "I like taking care of people. I love taking care of you."
    $ clear_stage()
    return

label scene_willow_9:
    scene bg hospital
    $ stage("willow", "player")
    say_willow "I have two whole days off. I checked three times."
    say_willow "I made soup, and the good blankets are clean."
    say_willow "Would you come and spend them with me?"
    $ clear_stage()
    return

label scene_willow_10:
    scene bg hospital
    $ stage("willow", "player")
    say_willow "I passed my review. Full nurse, no more trainee badge."
    say_willow "You were the first one I wanted to tell. You're always the first one now."
    say_willow "I love you. I want every good day and the sore ones too."
    me "I love you too."
    say_willow "Come here. No injuries required."
    $ clear_stage()
    return

label date_willow(pick):
    if pick == "movies":
        say_willow "I cried at the trailer. Please don't look at me."
    elif pick == "restaurant":
        say_willow "A meal nobody interrupts! I'm ordering dessert first."
    elif pick == "park":
        say_willow "I brought a blanket, snacks and a first aid kit. Just in case."
    elif pick == "icecream":
        say_willow "Which flavor made you smile? I'll have that one."
    elif pick == "stroll":
        say_willow "I wave at everyone I've ever bandaged. That's most of this street."
    elif pick == "arcade":
        say_willow "I won you a little plush! It has a sling. I added that."
    return
