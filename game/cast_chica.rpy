# Chica. All adults; nothing sexual is shown or described here.

define say_chica = speaker("chica", "Chica")

label scene_chica_2:
    scene bg pizzaplex
    $ stage("chica", "player")
    say_chica "Snack break! I'm counting it as cardio."
    me "How is that cardio?"
    say_chica "I ran to the oven!"
    $ clear_stage()
    return

label scene_chica_3:
    scene bg pizzaplex
    $ stage("chica", "player")
    say_chica "I split the last slice. That's your half."
    me "That seems like a big deal."
    say_chica "It is. Sit next to me while we eat it?"
    $ clear_stage()
    return

label scene_chica_4:
    scene bg pizzaplex
    $ stage("chica", "player")
    say_chica "I wrote a riff. It goes really loud and then really loud."
    "It does."
    say_chica "Since the charm came out I can hear myself again. You're the first one I wanted to play for."
    $ clear_stage()
    return

label scene_chica_5:
    scene bg pizzaplex
    $ stage("chica", "player")
    say_chica "Morning stretches! Partner stretches!"
    "She counts to eight, loses her place and simply leans on you."
    say_chica "This one's called the long lean. Very advanced."
    $ clear_stage()
    return

label scene_chica_7:
    scene bg pizzaplex
    $ stage("chica", "player")
    say_chica "I saved you something that isn't food."
    me "Is that possible?"
    say_chica "I know! It surprised me too."
    "She gives you a quick kiss with a clack of her beak, then a slower one."
    $ clear_stage()
    return

label scene_chica_8:
    scene bg pizzaplex
    $ stage("chica", "player")
    say_chica "Everybody thinks I'm the party. Sometimes the party's tired."
    me "You don't have to be loud with me."
    say_chica "Can we just sit by the oven where it's warm?"
    $ clear_stage()
    return

label scene_chica_10:
    scene bg pizzaplex
    $ stage("chica", "player")
    say_chica "I made a pizza. The toppings spell something."
    "It says I LOVE U in pepperoni. The U is mostly eaten."
    say_chica "I got nervous. I love you!"
    me "I love you too."
    $ clear_stage()
    return

label date_chica(pick):
    if pick == "movies":
        say_chica "I smuggled in a whole pizza under my top hat. Don't ask about the hat."
    elif pick == "restaurant":
        say_chica "One of everything, please!"
    elif pick == "park":
        say_chica "Is that a perfectly good sandwich in that bin? ...I'm being strong."
    elif pick == "icecream":
        say_chica "Twelve scoops. It's a balanced tower."
    elif pick == "stroll":
        say_chica "Let's walk past every bakery, slowly."
    elif pick == "arcade":
        say_chica "Dance game! Loser does five more songs!"
    return
