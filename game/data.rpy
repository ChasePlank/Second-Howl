# Everything you'd tune lives here: places, characters, requirements, items, missions.
# Conditions: ("flag", name) ("stat", name, n) ("level", who, n) ("item", key) ("night",) ("allies", count, level)

init -2 python:
    SLOTS = ["Morning", "Noon", "Evening", "Night"]
    ALL = (0, 1, 2, 3)
    DAY = (0, 1, 2)
    LATE = (2, 3)
    STATS = ["strength", "agility", "charm", "wits"]
    STAT_MAX = 10

    # key: (map name, flag needed to open it)
    PLACES = [
        ("zpd", "ZPD Precinct", "chase"),
        ("shop", "Shop", "chase"),
        ("cityhall", "City Hall", "city_open"),
        ("gym", "Gym", "gym_open"),
        ("hospital", "Hospital", "gym_open"),
        ("dojo", "Dojo", "p2"),
        ("van", "Finnick's Van", "underside"),
        ("bar", "Bar", "underside"),
        ("estate", "Mr. Big's Estate", "underside"),
        ("dmv", "DMV", "p3"),
        ("concert", "Concert Hall", "city_open"),
        ("market", "Night Market", "city_open"),
        ("pizzaplex", "Mega Pizzaplex", "city_open"),
        ("apartment", "Judy's Apartment", "apartment"),
        ("warehouse", "Abandoned Warehouse", "p5"),
        ("mansion", "Your Mansion", "mansion"),
    ]
    # Places that stay off the map entirely until unlocked.
    HIDDEN = ("mansion",)

    def C(name, kind, place, slots, flag, gift, lines):
        return {"name": name, "kind": kind, "place": place, "slots": slots,
                "flag": flag, "gift": gift, "lines": lines}

    # lines: early, middle, close
    CHARS = {
        "judy": C("Judy", "main", "zpd", DAY, "chase", "carrots", [
            "First rule around here: ask questions. I did. I still do.",
            "I saved you the good chair. Don't tell anyone.",
            "I used to think I had to prove everything alone. Then you showed up."]),
        "tigress": C("Tigress", "main", "gym", DAY, "gym_open", "dumplings", [
            "You are standing in my way.",
            "Your stance is less terrible.",
            "Stay. The hall is too quiet when you leave."]),
        "viper": C("Viper", "main", "dojo", DAY, "p2", "ribbon", [
            "Speed isn't rushing, sweetie. Watch.",
            "Look at you, almost graceful!",
            "I slow down for you. I don't do that for just anyone."]),
        "gazelle": C("Gazelle", "main", "concert", LATE, "concert", "flowers", [
            "You're the one who kept everybody safe. Thank you.",
            "Rehearsal's better with an audience of one.",
            "Out there they love the songs. You ask how I am."]),
        "kitty": C("Kitty Softpaws", "main", "market", LATE, "kitty", "trinket", [
            "You caught me once. Don't get used to it.",
            "Relax. Your wallet's still there. I checked.",
            "I trust you. That's the most valuable thing I've got."]),
        "diane": C("Mayor Foxington", "main", "cityhall", (0, 1), "diane", "book", [
            "You have five minutes. Use them well.",
            "Off the record? I enjoy these visits.",
            "No speeches. No cameras. Just sit with me."]),
        "carmelita": C("Carmelita", "main", "zpd", DAY, "carmelita", "coffee", [
            "I don't need a consultant slowing me down.",
            "You read a crime scene better than I expected.",
            "I've chased plenty of people. You're the first I wanted to stay put."]),
        "roxy": C("Roxy", "main", "pizzaplex", LATE, "pizzaplex", "grooming", [
            "Obviously you came to see me. I'm the best.",
            "You think I'm... actually good? Say that again.",
            "I don't have to be number one with you. Weird. I like it."]),
        "chica": C("Chica", "main", "pizzaplex", LATE, "pizzaplex", "pizza", [
            "Hi! Are you gonna finish that?",
            "I made a playlist for our snack break!",
            "I saved you the last slice. That's serious."]),
        "clawhauser": C("Clawhauser", "side", "zpd", ALL, "chase", "donuts", [
            "Pull up a chair! I have so much to tell you.",
            "I told the whole front desk you're my friend. So, me.",
            "Whatever happens out there, this desk is always open."]),
        "bogo": C("Chief Bogo", "side", "zpd", DAY, "chase", "coffee", [
            "If this isn't about work, make it short.",
            "Not bad, wolf. Don't let it go to your head.",
            "You're one of mine now. Act like it."]),
        "nick": C("Nick", "rival", "zpd", DAY, "nick_around", None, [
            "New partner audition? Cute.", "Still hanging around, huh?", "Don't get comfortable."]),
        "flash": C("Flash", "side", "dmv", (0, 1, 2), "p3", None, [
            "Hello... there.", "Want... to hear... a joke?", "You're... my fastest... friend."]),
        "priscilla": C("Priscilla", "npc", "dmv", (0, 1), "p3", None, [
            "Take... a number.", "Flash told... a joke. I am... still... laughing.",
            "Your form... is on... the top. It will be... Friday."]),
        "finnick": C("Finnick", "side", "van", ALL, "underside", None, [
            "What are you lookin' at?", "Cash first. Questions never.", "You're alright. Tell nobody."]),
        "mrbig": C("Mr. Big", "side", "estate", LATE, "underside", None, [
            "You come to my house. Be respectful.", "You did right by me.", "You are practically family."]),
        "rita": C("Rita", "npc", "shop", DAY, "chase", "donuts", [
            "No touching unless you're buying.", "Fresh stock in back. Don't sniff it.",
            "Exact change is a love language."]),
        "willow": C("Nurse Willow", "main", "hospital", (3,), "gym_open", "coffee", [
            "Oh, hello! Let me see that scrape.", "I saved you the comfy chair.",
            "Come home safe. I mean it, sweetheart."]),
        "nyx": C("Nyx", "main", "bar", LATE, "underside", "cherries", [
            "Sit. I'll decide what you're drinking.", "Missed me? Don't answer, I can tell.", "There's my wolf. Come here."]),
        "freddy": C("Freddy", "side", "pizzaplex", ALL, "pizzaplex", None, [
            "Welcome, superstar!", "I am glad you are looking out for us.", "You will always have a place here."]),
        "monty": C("Monty", "side", "pizzaplex", LATE, "pizzaplex", None, [
            "Outta my way.", "You play golf? Didn't think so.", "Okay. You're not bad."]),
        "vanessa": C("Vanessa", "side", "pizzaplex", ALL, "city_open", "coffee", [
            "We're closed.", "Nights are long. Company helps.", "Thanks for believing me."]),
    }

    MAX_LEVEL = {"main": 10, "side": 5, "rival": 1, "npc": 1}

    # Extra conditions to REACH a level. Levels not listed only need time spent.
    GATES = {
        "judy": {3: [("flag", "p1"), ("flag", "j_tour")], 5: [("stat", "wits", 3), ("flag", "j_backup")],
                 6: [("flag", "j_pickup")], 7: [("flag", "p3")], 8: [("flag", "j_team")],
                 9: [("flag", "p4")], 10: [("flag", "partner")]},
        "tigress": {3: [("stat", "strength", 4)], 6: [("stat", "strength", 6)], 9: [("stat", "strength", 8)]},
        "viper": {3: [("stat", "agility", 3)], 6: [("stat", "agility", 6)], 9: [("stat", "agility", 8)]},
        "gazelle": {4: [("stat", "charm", 4)], 8: [("stat", "charm", 7)]},
        "kitty": {4: [("stat", "agility", 5)], 8: [("stat", "charm", 5)]},
        "diane": {3: [("stat", "charm", 4)], 6: [("stat", "wits", 6)], 9: [("flag", "p5")]},
        "carmelita": {4: [("stat", "wits", 5)], 8: [("stat", "agility", 7)]},
        "roxy": {3: [("stat", "charm", 3)], 7: [("stat", "agility", 6)]},
        "chica": {3: [("item", "phone")], 6: [("stat", "charm", 4)]},
        "willow": {4: [("stat", "wits", 4)], 8: [("stat", "strength", 6)]},
        "nyx": {3: [("stat", "charm", 3)], 7: [("stat", "wits", 6)]},
    }

    # Judy's apartment opens at this level.
    APARTMENT_LEVEL = 4
    # Mains: levels 1-4 build up, 5 is official (dates unlock), 6 a light kiss, 7 a full kiss,
    # 8-10 each have a blank private slot (slots.rpy). Scenes are labels named scene_<key>_<level>.

    def I(name, price, once, desc, where="shop", need=(), stat=None):
        return {"name": name, "price": price, "once": once, "desc": desc,
                "where": where, "need": list(need), "stat": stat}

    ITEMS = {
        "phone": I("Phone", 50, True, "Tracks who you've met, their level and what they need."),
        "carrots": I("Carrot bundle", 10, False, "Fresh from the market."),
        "cherries": I("Jar of cherries", 15, False, "The dark, expensive kind.", need=[("flag", "underside")]),
        "donuts": I("Box of donuts", 12, False, "Sprinkled. Extremely sprinkled."),
        "coffee": I("Good coffee", 8, False, "For anyone working late."),
        "dumplings": I("Dumplings", 14, False, "Warm, plain and filling.", need=[("flag", "gym_open")]),
        "ribbon": I("Silk ribbon", 15, False, "Light and bright.", need=[("flag", "p2")]),
        "flowers": I("Bouquet", 20, False, "Fit for a dressing room.", need=[("flag", "city_open")]),
        "trinket": I("Shiny trinket", 25, False, "Probably not stolen.", need=[("flag", "city_open")]),
        "book": I("Hardback book", 22, False, "Something thoughtful.", need=[("flag", "city_open")]),
        "grooming": I("Grooming kit", 24, False, "Only the best brushes.", need=[("flag", "pizzaplex")]),
        "pizza": I("Party pizza", 18, False, "Extra everything.", need=[("flag", "pizzaplex")]),
        "outfit": I("Sharp outfit", 120, True, "Charm +1.", need=[("flag", "gym_open")], stat="charm"),
        "suit": I("Tailored suit", 350, True, "Charm +1.", need=[("flag", "city_open")], stat="charm"),
        "grapple": I("Grapple line", 200, True, "Agility +1.", where="van", stat="agility"),
        "earpiece": I("Scanner earpiece", 220, True, "Wits +1.", where="van", stat="wits"),
    }

    def M(title, place, pay, steps, need=(), after=(), major=False, blocks=1, sets=(),
          risk=False, intro="", win="", bogo=False, deadly=False):
        return {"title": title, "place": place, "pay": pay, "steps": steps, "need": list(need),
                "after": list(after), "major": major, "blocks": blocks, "sets": list(sets),
                "risk": risk, "intro": intro, "win": win, "bogo": bogo, "deadly": deadly}

    # A step is (prompt, [(choice, stat or None, needed)]). None always works.
    MISSIONS = {
        "getaway": M("Trace the getaway driver", "zpd", 60, [
            ("The driver's car was registered under a fake name.", [("Compare the paperwork", "wits", 2), ("Charm the witness", "charm", 2)]),
            ("He's hiding behind a noodle stand.", [("Walk up and talk", "charm", 1), ("Block the exit", "strength", 1)])],
            need=[("item", "phone")], after=["chase"], major=True, sets=["p1"],
            intro="Judy wants the driver who dropped the charm. Call her when you're ready.",
            win="The driver says a buyer pays for charms like that one. He won't give a name."),
        "rematch": M("Rematch with the carrier", "zpd", 90, [
            ("The big carrier swings first.", [("Brace and hold him", "strength", 3)]),
            ("He reaches for the charm.", [("Wrench it away", "strength", 3), ("Trip him", "agility", 2)])],
            need=[("stat", "strength", 3)], after=["outmatched"], major=True, sets=["p2"], risk=True,
            intro="He's back, and this time you're ready.",
            win="He goes down. A smaller accomplice slips away too fast to follow. Tigress knows someone who could help with that."),
        "shipment": M("Mr. Big's stolen shipment", "estate", 150, [
            ("Flash offers to drive.", [("Call out the turns", "wits", 3), ("Lean into the corners", "agility", 2)]),
            ("The thieves bail at the docks.", [("Cut them off", "agility", 3), ("Hold the gate", "strength", 4)])],
            need=[("stat", "agility", 2)], after=["underside"], major=True, sets=["p3", "mansion"], risk=True, blocks=2,
            intro="Mr. Big wants his shipment back. He has arranged a driver.",
            win="Flash hits top speed and beams about it very slowly. The crates hold more charms."),
        "pizza_case": M("Survive the night at the Pizzaplex", "pizzaplex", 200, [
            ("Roxy is on the prowl, sniffing for a mate. Her ears swivel toward you.", [("Slip into a vent", "agility", 3), ("Lure her away with a noise", "wits", 3)]),
            ("Chica blocks the kitchen, far too interested in you.", [("Toss her a pizza and run", "agility", 3), ("Hold the door shut", "strength", 4)]),
            ("Freddy and Monty sit slumped on low power. The control room has the answer.", [("Trace the fault", "wits", 4), ("Force the panel", "strength", 4)])],
            need=[("night",), ("flag", "vanessa_brief")], after=["city_open"], major=True, sets=["pizzaplex"], deadly=True,
            intro="Vanessa locks the front doors behind you. 'Don't let them catch you.'",
            win="You pull a charm out of the control system. Roxy and Chica stop, blink and look mortified. Freddy and Monty finally start charging."),
        "concert": M("Concert security", "concert", 130, [
            ("A charm glints in the front row.", [("Calm the crowd", "charm", 3)]),
            ("The holder runs backstage.", [("Head them off", "agility", 3), ("Predict the exit", "wits", 3)])],
            after=["city_open"], major=True, sets=["concert"], intro="Gazelle's team wants extra security.",
            win="The show goes on. Gazelle asks to meet you."),
        "heist": M("The night market heist", "market", 100, [
            ("A cat in boots lifts a charm from a stall.", [("Follow across the awnings", "agility", 4)]),
            ("She draws you into a dead end.", [("See through the feint", "wits", 4), ("Talk it out", "charm", 4)])],
            need=[("night",)], after=["city_open"], major=True, sets=["kitty"], intro="Stalls keep getting robbed.",
            win="Kitty hands over the charm. 'It was giving me bad dreams anyway.'"),
        "mayor": M("Brief the mayor", "cityhall", 80, [
            ("The mayor wants proof, not rumors.", [("Lay out the evidence", "wits", 4), ("Speak plainly", "charm", 4)])],
            after=["concert", "kitty"], major=True, sets=["diane"], intro="Two cases now point the same way.",
            win="Mayor Foxington believes you, and asks Carmelita to join the case."),
        "exhibit": M("The museum theft", "cityhall", 200, [
            ("The alarm has been rewired.", [("Find the bypass", "wits", 4)]),
            ("Carmelita is pinned down.", [("Draw fire away", "agility", 4), ("Lift the shutter", "strength", 5)])],
            after=["carmelita"], major=True, sets=["p4"], risk=True, blocks=2,
            intro="A charm is on display tonight. Someone powerful wants it.",
            win="You save Carmelita, but the thief escapes, leaving a tuft of white wool behind."),
        "raid": M("Raid on Bellwether", "zpd", 400, [
            ("Her guards hold the stairs.", [("Break through", "strength", 5), ("Go over them", "agility", 5)]),
            ("She offers you a deal.", [("Turn her down", "charm", 5)]),
            ("The charms are in a puzzle vault.", [("Solve the lock", "wits", 5)])],
            need=[("allies", 3, 3)], after=["p4"], major=True, sets=["p5"], risk=True, blocks=2,
            win="Bellwether goes back in cuffs. The charms tug, all together, toward the old warehouse."),
        "confront": M("Something's bothering Nick", "zpd", 250, [
            ("Nick picks a fight in the middle of a stakeout.", [("Keep your eyes on the job", None, 0)]),
            ("The suspect bolts while he's talking.", [("Cover Judy", None, 0)])],
            need=[("level", "judy", 9), ("level", "bogo", 4), ("level", "clawhauser", 4)],
            after=["chase"], major=True, sets=["partner"], intro="Bogo sends all three of you out together.",
            win="Judy has to choose a partner for the case file. She writes your name."),
        # Judy's story quests
        "judy_tour": M("Judy's city tour", "zpd", 30, [("Judy wants to show you her Zootopia.", [("Ask about everything", None, 0)])],
            need=[("level", "judy", 2)], after=["chase"], major=True, sets=["j_tour"]),
        "judy_backup": M("Stakeout with Judy", "zpd", 80, [("The suspect spots you and bolts.", [("Head him off", "agility", 2), ("Read his route", "wits", 2)])],
            need=[("level", "judy", 4), ("night",)], after=["p1"], major=True, sets=["j_backup"], risk=True),
        "judy_pickup": M("Pick Judy up for the early shift", "apartment", 60, [("A traffic jam stands between you and the precinct.", [("Take the side streets", "wits", 3), ("Run for it", "agility", 3)])],
            need=[("level", "judy", 5)], after=["j_backup"], major=True, sets=["j_pickup"]),
        "judy_team": M("The warehouse district case", "zpd", 120, [("A charm smuggler has friends.", [("Cover Judy", "strength", 3), ("Talk them down", "charm", 3)])],
            need=[("level", "judy", 7)], after=["p3"], major=True, sets=["j_team"], risk=True),
        # Repeatable work
        "sweep": M("Parking sweep", "zpd", 20, [("Tickets won't write themselves.", [("Do it by the book", None, 0)])], after=["chase"], bogo=True),
        "patrol": M("Noise complaint", "zpd", 35, [("Neighbors are yelling.", [("Smooth it over", "charm", 2), ("Wait them out", None, 0)])], after=["chase"], bogo=True),
        "stakeout": M("Stakeout", "zpd", 60, [("A long night in a small car.", [("Spot the pattern", "wits", 3)])], after=["p1"], need=[("level", "bogo", 2)], blocks=2, bogo=True),
        "backup": M("Raid backup", "zpd", 120, [("The door is barred.", [("Break it in", "strength", 5)])], after=["p2"], need=[("level", "bogo", 4)], blocks=2, risk=True, bogo=True),
        "partners": M("Partner patrol", "zpd", 140, [("You and Judy take the north side.", [("Work as a team", None, 0)])], after=["partner"], bogo=True),
        "delivery": M("Delivery for Mr. Big", "estate", 70, [("Don't shake the box.", [("Take the back streets", "agility", 3), ("Take your time", None, 0)])], after=["underside"]),
        "escort": M("Escort for Mr. Big", "estate", 130, [("Someone is tailing you.", [("Lose them", "agility", 4), ("Stare them down", "strength", 4)])], after=["p3"], blocks=2, risk=True),
        "errand": M("DMV errand", "dmv", 45, [("One form. Seven windows.", [("Wait it out", None, 0)])], after=["p3"], blocks=2),
        "getaway_run": M("High-speed delivery with Flash", "dmv", 90, [("Flash floors it.", [("Navigate", "wits", 3)])], after=["p3"], risk=True),
    }

    # Dates open for romance characters at this level.
    DATE_LEVEL = 5
    # key: (name, cost, backdrop, time slots, what happens)
    DATES = {
        "movies": ("Movies", 25, "theater", (2, 3), "You share a tub of popcorn in the dark and argue about the ending."),
        "restaurant": ("Restaurant", 45, "restaurant", (1, 2, 3), "A corner table, good food and no hurry at all."),
        "park": ("The park", 0, "park", (0, 1, 2), "You walk the paths until you find a bench in the sun."),
        "icecream": ("Ice cream", 10, "icecream", (0, 1, 2), "You trade bites and lose track of whose cone is whose."),
        "stroll": ("Stroll in the city", 0, "zootopia", (0, 1, 2, 3), "You wander wherever the lights look interesting."),
        "arcade": ("Arcade", 20, "arcade", (1, 2, 3), "Tickets pile up. Someone gets very competitive."),
    }
    # A favorite date is worth one extra point.
    FAVORITES = {"judy": "stroll", "tigress": "park", "viper": "icecream", "gazelle": "restaurant",
                 "kitty": "stroll", "diane": "restaurant", "carmelita": "movies", "roxy": "arcade", "chica": "icecream",
                 "willow": "park", "nyx": "movies"}

    HINTS = [
        ("p1", "'Somebody pays well for odd jewelry. Start with whoever drove that car.'"),
        ("p2", "'Big fella came through. You'll want more muscle than you've got.'"),
        ("p3", "'A small gentleman lost something heavy.'"),
        ("concert", "'Pretty voice, pretty jewelry. Somebody's watching the stage.'"),
        ("kitty", "'Things vanish at the night market after dark.'"),
        ("diane", "'The top office listens to people with two good stories.'"),
        ("p4", "'Old things behind glass. Not for long.'"),
        ("p5", "'Little lamb, big plans. Don't climb her stairs alone.'"),
    ]

    # Map marker colors.
    MARK_COLORS = {"main": "#ffd34d", "unlock": "#6ee06e", "side": "#6ab8ff", "other": "#d68cff"}
    MARK_NAMES = [("main", "Main story"), ("unlock", "Unlock"), ("side", "Side mission"), ("other", "Group or mansion scene")]
    MISSION_MARKS = {"getaway": "main", "shipment": "main", "raid": "main",
                     "rematch": "unlock", "concert": "unlock", "heist": "unlock", "mayor": "unlock",
                     "exhibit": "unlock", "pizza_case": "unlock", "confront": "side",
                     "judy_tour": "side", "judy_backup": "side", "judy_pickup": "side", "judy_team": "side"}

    # Mansion rooms, bought through Mr. Big. They go in ITEMS so the shop screen can sell them.
    MOVERS = ["judy", "tigress", "viper", "gazelle", "kitty", "diane", "carmelita", "roxy", "chica", "willow", "nyx"]
    for who in MOVERS:
        ITEMS["bed_" + who] = I("%s's room" % CHARS[who]["name"], 300, True, "A room of her own.",
                                where="rooms", need=[("level", who, 10)])
    # key: (name, cost, what is needed first, who gets a scene there)
    AREAS = {
        "training": ("Training room", 900, ("flag", "p4"), ["tigress", "viper"]),
        "kitchen": ("Big kitchen", 700, ("flag", "pizzaplex"), ["chica"]),
        "garden": ("Garden", 600, ("flag", "city_open"), ["judy"]),
        "studio": ("Music studio", 900, ("flag", "concert"), ["gazelle", "roxy"]),
        "study": ("Study", 800, ("flag", "diane"), ["diane", "carmelita"]),
        "rooftop": ("Rooftop lookout", 700, ("flag", "kitty"), ["kitty"]),
        "infirmary": ("Sick bay", 700, ("flag", "gym_open"), ["willow"]),
        "lounge": ("Home bar", 800, ("flag", "underside"), ["nyx"]),
    }
    for key, (name, cost, need, owners) in AREAS.items():
        ITEMS[key] = I(name, cost, True, "An upgrade for the mansion.", where="rooms", need=[need])
    AREA_OF = dict((w, k) for k, a in AREAS.items() for w in a[3])

    # Group scenes: once each, everyone needs the level shown, and everyone gets closer.
    def G(title, place, slots, need):
        return {"title": title, "place": place, "slots": slots, "need": need}

    GROUPS = {
        "spar": G("Tigress and Viper spar", "gym", DAY, [("tigress", 3), ("viper", 3)]),
        "encore": G("Judy meets the pop star", "concert", (2,), [("judy", 3), ("gazelle", 3)]),
        "sloths": G("Flash and Priscilla on break", "dmv", (0, 1), [("flash", 2), ("priscilla", 1)]),
        "potluck": G("Precinct potluck", "zpd", DAY, [("judy", 3), ("clawhauser", 3), ("bogo", 3)]),
        "band": G("Pizzaplex band night", "pizzaplex", LATE, [("roxy", 3), ("chica", 3), ("freddy", 2), ("monty", 2)]),
    }
