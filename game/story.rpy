# Story events that fire on their own, plus finales

label story_events:
    $ ensure_forecast()
    call housing_events
    if "p1" in flags and "outmatched" not in flags:
        call flattened
    if "p2" in flags and "underside" not in flags:
        $ stage("bogo", "judy", "player")
        bogo "A courier is missing. Hedgehog, young, last seen carrying a small parcel. Find her."
        $ set_flag("underside")
    if "chase" in flags and level("judy") >= 3 and "gazelle" not in flags:
        call meet("gazelle")
        $ set_flag("gazelle")
    if level("tigress") >= 3 and "viper" not in flags:
        call meet("viper")
        $ set_flag("viper")
    if "gym_open" in flags and level("willow") >= 3 and "krystal" not in flags:
        call krystal_crash
    if "mansion" in flags and "phone" in inventory and "mal0" not in flags:
        call mal0_install
    if where == "pizzaplex" and "mal0" in flags and "roxy" in met and "roxy_mal0" not in flags:
        call roxy_sees_mal0
    if "p3" in flags and "city_open" not in flags:
        $ stage("bogo", "clawhauser", "player")
        bogo "Charms are turning up around public events. Concert hall, night market, City Hall. Go."
        if CHAPTER3:
            claw "Also a guard named Vanessa keeps calling from the Mega Pizzaplex. She sounds scared!"
        $ set_flag("city_open")
    if "diane" in flags and "carmelita" not in flags:
        "A fox in a police jacket is waiting at the precinct."
        $ stage("carmelita", "player")
        carmelita "I've followed these charms across three countries. Try to keep up."
        $ set_flag("carmelita")
        $ met.add("carmelita")
    if "chase" in flags and day >= 2 and "nick_around" not in flags:
        call meet("nick")
        $ set_flag("nick_around")
    if where == "zpd" and "bogo_intro" not in flags and "chase" in flags:
        call meet("bogo")
        $ set_flag("bogo_intro")
    if where == "shop" and "rita_intro" not in flags:
        call meet("rita")
        $ set_flag("rita_intro")
    if where == "gym" and "tigress_intro" not in flags:
        call meet("tigress")
        $ set_flag("tigress_intro")
    if where == "pizzaplex" and "vanessa_brief" not in flags:
        scene bg pizzaplex
        $ stage("vanessa", "player")
        vanessa "You're the help? Good. Something is affecting the animatronics."
        vanessa "Freddy and Monty are stuck on low battery. They won't charge past a certain point."
        vanessa "Roxy and Chica are roaming all night, hunting for a mate. They aren't themselves."
        vanessa "Get to the control room after dark. If they catch you, you don't walk out."
        $ set_flag("vanessa_brief")
        $ met.add("vanessa")
    if where == "bar" and "nyx_intro" not in flags:
        $ seen_scenes.append(("nyx_intro", "Nyx: first meeting"))
        call nyx_intro
        $ set_flag("nyx_intro")
        $ met.add("nyx")
    if "chase" in flags and day >= next_event_day and weather_on(day) == "clear" and event_companions():
        call special_event
    $ clear_stage()
    while scene_queue:
        $ who_up, level_up = scene_queue.pop(0)
        $ scene_label = "scene_%s_%d" % (who_up, level_up)
        if renpy.has_label(scene_label):
            $ seen_scenes.append((scene_label, "%s, level %d" % (CHARS[who_up]["name"], level_up)))
            call expression scene_label
        # Private slot, after the written scene if there is one.
        $ private_label = "private_%s_%d" % (who_up, level_up)
        if renpy.has_label(private_label):
            $ seen_scenes.append((private_label, "%s, level %d: private" % (CHARS[who_up]["name"], level_up)))
            call expression private_label
        # Reactions that follow a scene, such as Nick noticing.
        $ after_label = "after_%s_%d" % (who_up, level_up)
        if renpy.has_label(after_label):
            $ seen_scenes.append((after_label, "%s, level %d: Nick" % (CHARS[who_up]["name"], level_up)))
            call expression after_label
    return

label nick_leaves:
    scene bg zpd
    $ moods = {"nick": "bitter", "judy": "worried"}
    $ stage("nick", "judy", "player")
    "Nick holds up the carrot pen and clicks it."
    "Judy's own voice comes out, from a bad day long before you: 'I can't do this without you.'"
    nick "Funny. Looks like you can."
    judy "You don't get to use that."
    nick "I got this badge because of you. Keep it."
    "He drops it on Bogo's desk and walks out. He leaves town that night."
    scene bg black
    $ moods = {}
    $ stage("judy", "player")
    judy "He chose that. I'm choosing this. Partners, [player_name]? At work, and after."
    $ clear_stage()
    "Partner jobs now pay more."
    return

label chapter_end:
    scene bg warehouse_ritual
    "The charms rise off the floor in a ring. The warehouse door opens onto the same red light."
    $ stage("bellwether", "player")
    bellwether "Too late. Somewhere down there, somebody will appreciate what I can do."
    "She jumps."
    me "Not getting away that easy."
    $ clear_stage()
    "You jump after her. The red light closes over you."
    "End of chapter 1. Chapter 2, Hell, is not built yet."
    "For now you're returned to just before the jump, so you can keep playing."
    $ set_flag("chapter1_done")
    jump city
