# Group scenes

label group_spar:
    scene bg gym
    $ stage("tigress", "viper", "player")
    say_tigress "Again. You dodge instead of blocking."
    say_viper "That's the point, sweetie. You can't break what you can't catch."
    "Ten exchanges later, Tigress has Viper's tail and Viper has Tigress by both ankles."
    say_tigress "...A draw."
    say_viper "Same time next week? Our wolf can keep score."
    $ clear_stage()
    return

label group_encore:
    scene bg concert
    $ stage("judy", "gazelle", "player")
    judy "I had your poster up in my room back home. I'm saying that calmly."
    say_gazelle "You're the officer who stood up for this city. I should be nervous."
    judy "Please don't be, or I'll start."
    say_gazelle "Then let's both sit down, and our friend can get the drinks."
    $ clear_stage()
    return

label group_sloths:
    scene bg dmv
    $ stage("flash", "priscilla", "player")
    say_flash "Priscilla... heard a... new one."
    say_priscilla "What... do you call... a fast sloth?"
    say_flash "Me."
    "They start laughing. You check the clock twice before they finish."
    $ clear_stage()
    return

label group_potluck:
    scene bg zpd
    $ stage("judy", "clawhauser", "bogo", "player")
    claw "Potluck! I brought donuts, and backup donuts."
    judy "Carrot cake. Don't look at me like that, it's traditional."
    bogo "I brought napkins. Someone in this building has to think ahead."
    claw "Chief, you baked! I can see the box under your desk!"
    bogo "...Speak of it and you're on parking duty."
    $ clear_stage()
    return

label group_band:
    scene bg pizzaplex
    $ stage("roxy", "chica", "freddy", "monty", "player")
    say_roxy "First show since we got our heads back. Nobody mess up."
    say_chica "I brought snacks for after! And during!"
    say_freddy "I am happy to hear all of us on one stage again."
    say_monty "Less talking. Count it in, wolf."
    "You clap four beats. The whole room shakes with the first chord."
    $ clear_stage()
    return
