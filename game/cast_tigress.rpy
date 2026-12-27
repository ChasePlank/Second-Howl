# Tigress. All adults; nothing sexual is shown or described here.

define say_tigress = speaker("tigress", "Tigress")

label scene_tigress_2:
    scene bg gym
    $ stage("tigress", "player")
    "She strikes the ironwood post without pause. Her knuckles are flat and scarred."
    me "Doesn't that hurt?"
    say_tigress "It did. For years. Then it stopped."
    say_tigress "You may hold the post steady. Do not comment."
    $ clear_stage()
    return

label scene_tigress_3:
    scene bg gym
    $ stage("tigress", "player")
    say_tigress "You held that stance longer than I expected."
    me "Were you timing me, or watching me?"
    say_tigress "...Again. From the beginning."
    $ clear_stage()
    return

label scene_tigress_4:
    scene bg gym
    $ stage("tigress", "player")
    say_tigress "I was raised in a great hall by a master who rarely said \"good\"."
    me "Did you want him to?"
    say_tigress "I broke a great many things trying to make him."
    say_tigress "You said \"good\" to me yesterday. I did not know where to put it."
    $ clear_stage()
    return

label scene_tigress_5:
    scene bg gym
    $ stage("tigress", "player")
    say_tigress "I have considered this carefully. I do not wish to be only your teacher."
    me "What do you wish to be?"
    say_tigress "Yours. And for others to know it."
    "She takes your paw as stiffly as a new stance, then slowly relaxes her fingers between yours."
    say_tigress "You may not let go. That is part of the form."
    $ clear_stage()
    return

label scene_tigress_6:
    scene bg gym
    $ stage("tigress", "player")
    say_tigress "Close your eyes."
    "Something soft touches your mouth, barely, and is gone."
    say_tigress "That was practice."
    me "How was it?"
    say_tigress "I will need a great deal more practice."
    $ clear_stage()
    return

label scene_tigress_7:
    scene bg gym
    $ stage("tigress", "player")
    say_tigress "I have practiced restraint all my life. I am setting it down."
    "She draws you in with both arms and kisses you fully, fierce at first and then very tender."
    "When it ends she keeps her forehead against yours, breathing hard."
    say_tigress "No form for that. Good."
    $ clear_stage()
    return

label scene_tigress_8:
    scene bg gym
    $ stage("tigress", "player")
    say_tigress "I have trained to feel nothing when struck. I did not train for this."
    say_tigress "When you are hurt, my stance breaks."
    me "Then we practice that too."
    say_tigress "Yes. Together. I would like that."
    $ clear_stage()
    return

label scene_tigress_9:
    scene bg gym
    $ stage("tigress", "player")
    say_tigress "The gym is closed. I locked it myself."
    "She sets two cups of tea on the mat and sits beside you, shoulder to shoulder."
    say_tigress "I do not wish to say goodnight. Come home with me."
    $ clear_stage()
    return

label scene_tigress_10:
    scene bg gym
    $ stage("tigress", "player")
    "She has not touched the post all evening."
    say_tigress "I spent my life trying to earn a place beside someone."
    say_tigress "With you I did not have to earn it. I only had to stay."
    say_tigress "I love you. I will say it once more, so you know it was not a mistake. I love you."
    me "I love you too."
    $ clear_stage()
    return

label date_tigress(pick):
    if pick == "movies":
        say_tigress "The hero drops his guard in every fight. This is difficult to watch."
    elif pick == "restaurant":
        say_tigress "Plain noodles. Why does the menu need eleven pages?"
    elif pick == "park":
        say_tigress "Sit. We will not train. I am attempting it."
    elif pick == "icecream":
        say_tigress "It is very cold. ...I will have another."
    elif pick == "stroll":
        say_tigress "The city is loud. Walk on this side, where I can hear you."
    elif pick == "arcade":
        say_tigress "The punching machine is broken. I did that."
    return
