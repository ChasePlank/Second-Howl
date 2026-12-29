# Small lived-in moments. When the right people are in the right place, one may play.
# Each has only a chance to show, rolled once per visit, and plays only once.
# To let them repeat, set MOMENTS_REPEAT to True.

default moments_seen = set()
default moment_rolled = None

define MOMENT_CHANCE = 30      # percent
define MOMENTS_REPEAT = False

init python:
    # key: (who must be there, place, time slots, weather or None)
    MOMENTS = {
        "training_room": (('tigress', 'viper'), "mansion", (3,), None),
        "case_board": (('judy', 'carmelita'), "mansion", (3,), None),
        "late_papers": (('diane', 'judy'), "mansion", (3,), None),
        "quiet_song": (('gazelle', 'krystal'), "mansion", (3,), None),
        "breakfast_raid": (('chica', 'roxy'), "mansion", (0,), None),
        "night_shift": (('willow', 'nyx'), "mansion", (0,), None),
        "missing_spoons": (('kitty', 'nyx'), "mansion", (0,), None),
        "judy_kite": (('judy',), "park", (2,), 'clear'),
        "tigress_noodles": (('tigress',), "restaurant", (2,), None),
        "viper_flavors": (('viper',), "icecream", (2,), None),
        "gazelle_hat": (('gazelle',), "park", (1,), 'clear'),
        "kitty_sunbeam": (('kitty',), "night_rooftops", (1,), 'clear'),
        "diane_exhibit": (('diane',), "museum", (2,), None),
        "carmelita_count": (('carmelita',), "dance_hall", (2,), None),
        "roxy_autograph": (('roxy',), "raceway", (1,), 'clear'),
        "chica_claw": (('chica',), "arcade", (1,), None),
        "willow_nap": (('willow',), "park", (1,), 'clear'),
        "nyx_usher": (('nyx',), "theater", (1,), None),
        "desk_donuts": (('clawhauser', 'judy'), "zpd", (0, 1), None),
        "bogo_glasses": (('bogo',), "zpd", (0, 1), None),
        "dojo_forms": (('krystal', 'viper'), "dojo", (0,), None),
        "porch_tea": (('willow',), "willow_home", (0,), 'rain'),
        "rain_forms": (('tigress',), "park", (2,), 'rain'),
        "rain_face": (('krystal',), "park", (2,), 'rain'),
        "rain_cones": (('judy',), "icecream", (2,), 'rain'),
        "mal0_pond": (('mal0',), "park", (1,), 'clear'),
    }

    def moments_possible(place):
        here = present(place)
        return [k for k, (who, at, slots, sky) in MOMENTS.items()
                if at == place and store.slot in slots
                and sky in (None, weather_on(store.day))
                and all(w in here and w in store.met for w in who)
                and (MOMENTS_REPEAT or k not in store.moments_seen)]

label lived_in:
    if moment_rolled == (day, slot, where):
        return
    $ moment_rolled = (day, slot, where)
    $ found = moments_possible(where)
    if found and renpy.random.randint(1, 100) <= MOMENT_CHANCE:
        $ key = renpy.random.choice(found)
        $ moments_seen.add(key)
        $ stage(*(list(MOMENTS[key][0]) + ["player"]))
        call expression "moment_" + key
        $ clear_stage()
    return

label moment_training_room:
    $ renpy.say(voice_of("tigress"), "The training room is booked.")
    $ renpy.say(voice_of("viper"), "By who, sweetie?")
    $ renpy.say(voice_of("tigress"), "By me. Always.")
    $ renpy.say(voice_of("viper"), "Then I'm always your partner. How lovely for you.")
    return

label moment_case_board:
    $ renpy.say(voice_of("judy"), "You put a case board up in the hallway.")
    $ renpy.say(voice_of("carmelita"), "It was a blank wall. Now it is useful.")
    $ renpy.say(voice_of("judy"), "...Can I have the left half?")
    return

label moment_late_papers:
    "The mayor has fallen asleep on a stack of papers. Judy is tiptoeing a blanket over her."
    $ renpy.say(voice_of("judy"), "Shh. If she wakes up she'll start reading again.")
    return

label moment_quiet_song:
    $ renpy.say(voice_of("krystal"), "You are humming something that isn't finished.")
    $ renpy.say(voice_of("gazelle"), "You heard that? Out loud or in here?")
    $ renpy.say(voice_of("krystal"), "Both. The second verse is better in here.")
    return

label moment_breakfast_raid:
    $ renpy.say(voice_of("roxy"), "That was my breakfast.")
    $ renpy.say(voice_of("chica"), "It had no name on it!")
    $ renpy.say(voice_of("roxy"), "It was on a plate shaped like my face.")
    $ renpy.say(voice_of("chica"), "I thought that was decoration!")
    return

label moment_night_shift:
    "Both just off the night shift, they share one couch and a pot of tea."
    $ renpy.say(voice_of("nyx"), "You patch them up, I throw them out.")
    $ renpy.say(voice_of("willow"), "We should really coordinate.")
    return

label moment_missing_spoons:
    $ renpy.say(voice_of("nyx"), "The good spoons, darling.")
    $ renpy.say(voice_of("kitty"), "What spoons?")
    "Nyx holds out her paw and waits. Six spoons appear, one at a time."
    return

label moment_judy_kite:
    "A young rabbit's kite is stuck high in a tree. Judy is already halfway up."
    $ renpy.say(voice_of("judy"), "Off duty doesn't mean off!")
    return

label moment_tigress_noodles:
    "The cook sets down a bowl before Tigress says a word."
    $ renpy.say(voice_of("tigress"), "...I am not predictable. It is simply the correct soup.")
    return

label moment_viper_flavors:
    $ renpy.say(voice_of("viper"), "I'm sampling. All of them. He said I could.")
    "The clerk does not look like he said she could."
    return

label moment_gazelle_hat:
    "A busker is playing one of her songs, badly. Gazelle drops a coin in the case."
    $ renpy.say(voice_of("gazelle"), "Don't you dare tell him. He's having such a good time.")
    return

label moment_kitty_sunbeam:
    "Kitty is asleep in the only patch of sun on the roof."
    $ renpy.say(voice_of("kitty"), "Move. You're in my warm.")
    return

label moment_diane_exhibit:
    $ renpy.say(voice_of("diane"), "That painting was stolen twice.")
    "She considers it a little too long."
    $ renpy.say(voice_of("diane"), "Neither time by me.")
    return

label moment_carmelita_count:
    "Carmelita is counting steps under her breath for a nervous beginner."
    $ renpy.say(voice_of("carmelita"), "One, two... no, do not look at your feet. Look at her.")
    return

label moment_roxy_autograph:
    "A small fan asks for an autograph. Roxy signs, then signs again, bigger."
    $ renpy.say(voice_of("roxy"), "So he can see it from far away. Obviously.")
    return

label moment_chica_claw:
    "Chica has won nineteen plush pizzas from the claw machine."
    $ renpy.say(voice_of("chica"), "One more and I have a whole family!")
    return

label moment_willow_nap:
    "Willow has dozed off on a bench, still holding a pamphlet on sleep."
    $ renpy.say(voice_of("willow"), "I was testing it.")
    return

label moment_nyx_usher:
    "Someone in row three keeps talking. Nyx turns around, once."
    $ renpy.say(voice_of("nyx"), "There. Now we can all enjoy it.")
    return

label moment_desk_donuts:
    $ renpy.say(voice_of("clawhauser"), "I saved you the last sprinkle one!")
    $ renpy.say(voice_of("judy"), "There's a bite out of it.")
    $ renpy.say(voice_of("clawhauser"), "I had to make sure it was still good.")
    return

label moment_bogo_glasses:
    "Chief Bogo is searching his desk for his glasses. They are on his horns."
    $ renpy.say(voice_of("bogo"), "Not one word.")
    return

label moment_dojo_forms:
    $ renpy.say(voice_of("viper"), "Stop reading my next move, sweetie, it's rude.")
    $ renpy.say(voice_of("krystal"), "Stop thinking it so loudly.")
    return

label moment_porch_tea:
    "Willow has two mugs out before you knock."
    $ renpy.say(voice_of("willow"), "It's raining. Somebody might come by. Somebody did!")
    return

label moment_rain_forms:
    "Tigress moves through her forms in the downpour, eyes shut."
    $ renpy.say(voice_of("tigress"), "The rain shows me where I am slow. Stand still and watch, or join me.")
    return

label moment_rain_face:
    "Krystal stands in the open with her face turned up."
    $ renpy.say(voice_of("krystal"), "So many people thinking about staying dry. Out here it is quiet.")
    return

label moment_rain_cones:
    "Judy shakes the water off her ears and orders two cones anyway."
    $ renpy.say(voice_of("judy"), "Weather doesn't get a vote.")
    return

label moment_mal0_pond:
    "Mal0 is photographing ducks, very seriously, from a great height."
    $ renpy.say(voice_of("mal0"), "they did not ask me to delete it")
    return
