# Gazelle. All adults; nothing sexual is shown or described here.

define say_gazelle = speaker("gazelle", "Gazelle")

label scene_gazelle_2:
    scene bg concert
    $ stage("gazelle", "player")
    say_gazelle "Everyone asks for a selfie. You asked if I'd had water today."
    me "Had you?"
    say_gazelle "No. That's why I'm still thinking about it."
    $ clear_stage()
    return

label scene_gazelle_3:
    scene bg concert
    $ stage("gazelle", "player")
    say_gazelle "Nobody sees the dressing room after a show. I'm a mess."
    me "You look fine to me."
    say_gazelle "Careful. I might start saving you a chair."
    $ clear_stage()
    return

label scene_gazelle_4:
    scene bg concert
    $ stage("gazelle", "player")
    say_gazelle "When the city turned on its own, I stood up with a microphone and asked everyone to stop."
    say_gazelle "I was terrified. People think I always know what to say."
    me "What do you want to say now?"
    say_gazelle "That I'd like to go somewhere nobody knows the words."
    $ clear_stage()
    return

label scene_gazelle_5:
    scene bg concert
    $ stage("gazelle", "player")
    say_gazelle "I've been asked a hundred times if I'm seeing someone. I want to be able to say yes."
    me "Then say yes."
    say_gazelle "Is that you asking me?"
    me "It is."
    "She laces her fingers with yours and walks you out the front door, cameras and all."
    $ clear_stage()
    return

label scene_gazelle_6:
    scene bg concert
    $ stage("gazelle", "player")
    say_gazelle "The car's waiting. I have thirty seconds."
    "She spends them well: one soft kiss, light as a hum."
    say_gazelle "Twenty of those seconds were nerves."
    $ clear_stage()
    return

label scene_gazelle_7:
    scene bg concert
    $ stage("gazelle", "player")
    say_gazelle "No curtain call, no car, nowhere to be."
    "She steps close, takes your face in her hands and kisses you the way she sings a last verse, with all of it."
    "It goes on until the stage lights time out."
    say_gazelle "I don't think I could write that down if I tried."
    $ clear_stage()
    return

label scene_gazelle_8:
    scene bg concert
    $ stage("gazelle", "player")
    say_gazelle "My manager says a public romance needs a plan."
    say_gazelle "I don't want a plan. I want breakfast with you and nobody filming it."
    me "I can cook badly."
    say_gazelle "Perfect. Burn something for me."
    $ clear_stage()
    return

label scene_gazelle_9:
    scene bg concert
    $ stage("gazelle", "player")
    say_gazelle "I cancelled tomorrow. All of it."
    me "Can you do that?"
    say_gazelle "I just did. Tonight I'm nobody's but yours."
    $ clear_stage()
    return

label scene_gazelle_10:
    scene bg concert
    $ stage("gazelle", "player")
    say_gazelle "I finished the song. I won't be releasing it."
    "She sings it once, quietly, to an empty hall and you."
    say_gazelle "I love you. There's no encore. That was the whole thing."
    me "I love you too."
    $ clear_stage()
    return

label date_gazelle(pick):
    if pick == "movies":
        say_gazelle "Hood up, glasses on. Do I look like anybody?"
    elif pick == "restaurant":
        say_gazelle "The back table. You're a genius."
    elif pick == "park":
        say_gazelle "No cameras. I might lie in the grass."
    elif pick == "icecream":
        say_gazelle "The vendor's humming my song and has no idea. Don't tell him."
    elif pick == "stroll":
        say_gazelle "I used to walk these streets for hours before anyone knew my face."
    elif pick == "arcade":
        say_gazelle "There's a dance machine with my song on it. I refuse to lose."
    return
