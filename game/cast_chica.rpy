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
    say_chica "I wrote 'Chica's favorite' on a name tag. It's for you. Is that okay?"
    me "Only if it's official."
    say_chica "Super official! Paw, please!"
    "She swings your joined paws all the way down the main hall."
    say_chica "Everyone look! I got a wolf!"
    $ clear_stage()
    return

label scene_chica_6:
    scene bg pizzaplex
    $ stage("chica", "player")
    say_chica "You've got sauce on your lip."
    "She takes care of it with a little kiss that clicks."
    say_chica "Mm. Pepperoni. And you."
    $ clear_stage()
    return

label scene_chica_7:
    scene bg pizzaplex
    $ stage("chica", "player")
    say_chica "I'm not hungry. Isn't that weird? I just want this."
    "She wraps you up in both arms and kisses you properly, slow and warm, until the oven timer gives up."
    say_chica "Oh no, the pizza!"
    "She doesn't move an inch toward it."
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

label scene_chica_9:
    scene bg pizzaplex
    $ stage("chica", "player")
    say_chica "Sleepover! I packed blankets, pillows and three kinds of snacks."
    me "Only three?"
    say_chica "Okay, seven. I want you to stay all night. Will you?"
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
