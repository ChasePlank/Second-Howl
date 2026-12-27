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
    "She loops loosely around your shoulders while you stretch."
    say_viper "Too much? Tell me if it is."
    me "It's nice."
    say_viper "Good. You're warm, and I'm not in any hurry."
    $ clear_stage()
    return

label scene_viper_7:
    scene bg dojo
    $ stage("viper", "player")
    say_viper "You always ask how my day was. And then you actually wait."
    "She rises until you're eye to eye."
    say_viper "I'm going to kiss you now. Speak up if that's a problem."
    me "No problem."
    "It's soft, and she is giggling before it ends."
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
