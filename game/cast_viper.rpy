# Viper. All adults; nothing sexual is shown or described here.

define say_viper = speaker("viper", "Viper")

label scene_viper_2:
    scene bg dojo
    $ stage("viper", "player")
    say_viper "Ribbon dancing isn't just pretty, sweetie. Try to catch the end."
    "You miss. The ribbon boops your nose."
    say_viper "Aww. Again! You're so determined."
    $ clear_stage()
    return

label scene_viper_3:
    scene bg dojo
    $ stage("viper", "player")
    say_viper "Hold still, your posture's off. There."
    me "You could have just told me."
    say_viper "I could have. Where's the fun in that?"
    $ clear_stage()
    return

label scene_viper_4:
    scene bg dojo
    $ stage("viper", "player")
    say_viper "Did you know I was born without fangs?"
    me "I didn't."
    say_viper "My daddy thought I couldn't protect anybody. But I loved ribbon dancing, and one night that was enough."
    say_viper "Turns out nobody expects the ribbon."
    $ clear_stage()
    return

label scene_viper_5:
    scene bg dojo
    $ stage("viper", "player")
    say_viper "Sweetie, what are we? And don't say 'stretching partners'."
    me "Together, if you want."
    say_viper "If I want! I've wanted for ages."
    "She doesn't have hands, so she winds the end of her tail snugly around your fingers."
    say_viper "There. That's how I hold hands."
    $ clear_stage()
    return

label scene_viper_6:
    scene bg dojo
    $ stage("viper", "player")
    say_viper "Lean down, you're too tall. A little more."
    "She gives you the lightest kiss, right on the nose, then one on the lips."
    say_viper "Two! I'm very generous today."
    $ clear_stage()
    return

label scene_viper_7:
    scene bg dojo
    $ stage("viper", "player")
    say_viper "I've been giving you little pecks and being so well behaved."
    "She loops behind your neck and draws you into a long, proper kiss, warm and unhurried."
    "For once she has nothing bright to say right away."
    say_viper "Oh my. Give me a second, sweetie. All my coils went soft."
    $ clear_stage()
    return

label scene_viper_8:
    scene bg dojo
    $ stage("viper", "player")
    say_viper "I'm everybody's cheerful one. I patch them up and tell them it'll be fine."
    say_viper "Would it be all right if today it isn't?"
    me "Of course."
    "She rests her head under your chin and says nothing for a long while."
    $ clear_stage()
    return

label scene_viper_9:
    scene bg dojo
    $ stage("viper", "player")
    say_viper "I hung the lanterns myself. Do you know how long that takes without paws?"
    "She sways to music only she has been humming."
    say_viper "One dance, and then you're not going anywhere, sweetie."
    $ clear_stage()
    return

label scene_viper_10:
    scene bg dojo
    $ stage("viper", "player")
    say_viper "I made you something. It's a piece of my first ribbon."
    say_viper "I've never cut it for anybody."
    say_viper "I love you, sweetie. All the way from my nose to my tail, and that's a long way."
    me "I love you too."
    $ clear_stage()
    return

label date_viper(pick):
    if pick == "movies":
        say_viper "Ooh, hold my tail at the scary part."
    elif pick == "restaurant":
        say_viper "Let's order four things and share every one."
    elif pick == "park":
        say_viper "Look, blossoms! Stand under them. Perfect."
    elif pick == "icecream":
        say_viper "Strawberry! You have some on your nose. Don't move."
    elif pick == "stroll":
        say_viper "Slow down, I'm window shopping."
    elif pick == "arcade":
        say_viper "I win the claw machine by getting inside it. Is that cheating?"
    return
