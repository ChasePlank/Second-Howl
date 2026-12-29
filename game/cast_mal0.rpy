# Mal0 (SCP-1471, "MalO ver1.0.0" from the SCP Foundation wiki, CC BY-SA 3.0).
# She starts on the phone, then shows in reflections, and after her level 8 quest she is solid.
# All adults; nothing sexual is shown.

define say_mal0 = speaker("mal0", "Mal0")

label mal0_install:
    scene bg mansion
    "First night in the new house. Your phone buzzes on its own."
    "A new app sits on the screen: MalO ver1.0.0. You never downloaded it. It will not delete."
    "Then a picture arrives. It is your front hall, taken a minute ago. Something tall with a skull for a face stands at the far end."
    "The hall in front of you is empty."
    $ stage("mal0", "player")
    say_mal0 "hello"
    $ clear_stage()
    $ set_flag("mal0")
    $ met.add("mal0")
    "The MalO app is on your map screen. Open it to spend time with her."
    return

label mal0_app:
    scene bg black
    if can_talk("mal0"):
        "You open the app."
    else:
        "You've already spent time with her today. She sends a picture anyway."
    call talk("mal0")
    return

label scene_mal0_2:
    scene bg bedroom
    $ stage("mal0", "player")
    "The picture is of you, asleep. The next one has a blanket over you."
    me "Did you do that?"
    "Three dots, for a long time."
    say_mal0 "tried. it took all night"
    $ clear_stage()
    return

label scene_mal0_3:
    scene bg zootopia
    $ stage("mal0", "player")
    "All day your pictures have an extra guest. By the noodle stand. Behind the bus."
    me "You can just say you want to come."
    say_mal0 "can i come"
    $ clear_stage()
    return

label scene_mal0_4:
    scene bg bedroom
    $ stage("mal0", "player")
    say_mal0 "people delete. people throw the phone. you say goodnight"
    me "You say it back."
    say_mal0 "yes. it is my favorite one"
    $ clear_stage()
    return

label scene_mal0_5:
    scene bg mansion
    $ stage("mal0", "player")
    "You pass the hall mirror and stop. She is in it, over your shoulder, clear as day."
    "You turn. Nobody. You look back and she gives a small, careful wave."
    say_mal0 "now you can look at me too. is it official. can i say you are mine"
    me "Yes. You can say it."
    "She writes it on the fogged glass, from the inside."
    $ clear_stage()
    return

label scene_mal0_6:
    $ start_cg("mal0", 6, "mansion")
    "She lays her hand flat against the mirror, and you meet it with yours."
    "When you lean in the glass is cold, and then, where her face is, faintly warm. A light kiss, through a window."
    say_mal0 "did you feel that. say you felt that"
    $ end_cg()
    return

label scene_mal0_7:
    $ start_cg("mal0", 7, "bedroom")
    "The mirror ripples. For a few seconds her hands are real, holding your face."
    "She kisses you long and deep, as if she has had a great deal of time to think about it."
    "Then your paws close on air, and she is back behind the glass, touching her own mouth."
    say_mal0 "longer next time"
    $ end_cg()
    return

label scene_mal0_8:
    scene bg mansion
    $ stage("mal0", "player")
    say_mal0 "glass is thin now. i can smell the coffee"
    say_mal0 "i do not know how to be a person in a room. will you wait while i learn"
    $ clear_stage()
    return

label scene_mal0_9:
    scene bg mansion
    $ stage("mal0", "player")
    say_mal0 "i stood in the kitchen today. someone said excuse me. to me"
    "Her voice is soft and unused, and she is very pleased with it."
    say_mal0 "stay with me tonight. no screen"
    $ clear_stage()
    return

label scene_mal0_10:
    scene bg rooftop
    $ stage("mal0", "player")
    "She sits beside you, solid and warm, and holds up the phone to take one picture of you both."
    say_mal0 "all my pictures were of someone else's life. this one is mine"
    say_mal0 "i love you"
    me "I love you too."
    "She puts the phone face down and does not pick it up again all night."
    $ clear_stage()
    return

label date_mal0(pick):
    if pick == "movies":
        say_mal0 "i will sit next to you. if the glass lets me"
    elif pick == "restaurant":
        say_mal0 "you ordered for two. the waiter is confused. i am happy"
    elif pick == "park":
        say_mal0 "the pond. look down. there i am"
    elif pick == "icecream":
        say_mal0 "what does it taste like. tell me all of it"
    elif pick == "stroll":
        say_mal0 "every shop window has us in it"
    elif pick == "arcade":
        say_mal0 "the game screens are easy. i am winning from inside"
    return

label mansion_first_mal0:
    scene bg mansion
    $ stage("mal0", "player")
    say_mal0 "i know this house. now it can know me"
    $ clear_stage()
    return

label mansion_room_mal0:
    scene bg room_mal0
    $ stage("mal0", "player")
    say_mal0 "a mirror from floor to ceiling. and a bed, in case"
    say_mal0 "you made room for me before you knew if i would fit"
    $ clear_stage()
    return

# Roxy can see through walls, so she notices Mal0 before anyone else does.
label roxy_sees_mal0:
    scene bg pizzaplex
    $ stage("roxy", "player")
    say_roxy "Hey. Who's your friend? Tall, skull face, standing on the other side of that wall."
    me "You can see her?"
    say_roxy "I can see everything through a wall. She's been following you since the parking lot."
    say_roxy "She waved at me. Then she looked really surprised that I waved back."
    say_roxy "So are you going to tell me what she is, or do I have to ask her?"
    me "I don't know yet. She showed up on my phone."
    say_roxy "Then find out. And tell her I want to know who does her hair."
    $ clear_stage()
    $ set_flag("roxy_mal0")
    return
