# The Pizzaplex belongs to Chapter 3. Its scenes, art and data stay in the project,
# but everything is taken out of play until CHAPTER3 is set to True.
define CHAPTER3 = False

init 50 python:
    if not CHAPTER3:
        FNAF = ("roxy", "chica", "freddy", "monty", "vanessa")
        FNAF_PLACES = ("pizzaplex", "raceway")

        for who in FNAF:
            CHARS.pop(who, None)
            SCHEDULE.pop(who, None)
            GATES.pop(who, None)
            JOBS.pop(who, None)
            MESSAGES.pop(who, None)
        SCHEDULE["flash"] = ("dmv", "dmv", "park", None)
        RAIN_PLANS["flash"] = {"park": "dmv"}

        PLACES[:] = [p for p in PLACES if p[0] not in FNAF_PLACES]
        MAINS[:] = [w for w in MAINS if w not in FNAF]
        MOVERS[:] = [w for w in MOVERS if w not in FNAF]

        for key in list(MISSIONS):
            if key == "pizza_case" or MISSIONS[key].get("quest") in FNAF:
                del MISSIONS[key]

        for key in ("grooming", "pizza", "kitchen", "bed_roxy", "bed_chica"):
            ITEMS.pop(key, None)
        AREAS.pop("kitchen", None)
        for key, (name, cost, need, owners) in list(AREAS.items()):
            AREAS[key] = (name, cost, need, [w for w in owners if w not in FNAF])
        AREA_OF.clear()
        AREA_OF.update((w, k) for k, a in AREAS.items() for w in a[3])

        GROUPS.pop("band", None)
        for key, moment in list(MOMENTS.items()):
            if set(moment[0]) & set(FNAF) or moment[1] in FNAF_PLACES:
                del MOMENTS[key]

        # Mal0's two quests leaned on Roxy. Carmelita and Krystal stand in for now.
        def relink(key, who, lvl, mission_values):
            m = MISSIONS[key]
            m["need"] = [c for c in m["need"] if not (c[0] == "level" and c[1] == "roxy")]
            m["need"].append(("level", who, lvl))
            m.update(mission_values)
            LINKS[key] = (who, lvl, mission_values.pop("why"), None)

        relink("q_mal0_4", "carmelita", 5, {
            "why": "she knows how to catch a watcher",
            "place": "night_rooftops",
            "after": ["mal0"],
            "steps": [("Screens in the windows below flicker one after another.",
                       [("Match the time stamps", "wits", 4), ("Chase her from window to window", "agility", 4)])],
            "lines_in": [("bg", "night_rooftops"),
                         ("Your phone buzzes: a picture of you, taken from somewhere nobody could stand.", None),
                         ("stage", "carmelita player"),
                         ("carmelita", "I've checked every angle. There is no vantage point for that shot."),
                         ("carmelita", "So your watcher isn't up here. She's inside the cameras. Talk to her.")]})

        relink("q_mal0_8", "krystal", 7, {
            "why": "she can sense where Mal0 is behind the glass",
            "lines_in": [("bg", "mansion"), ("stage", "krystal mal0 player"),
                         ("krystal", "I can hear her. She is past the wall, about an arm's length in."),
                         ("krystal", "And she is frightened you are going to say no."), ("player", "I'm saying yes."),
                         ("krystal", "Then reach a little to your left. There.")]})

