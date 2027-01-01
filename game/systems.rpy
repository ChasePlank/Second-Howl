# Game rules. No dialogue here, so these can be tested on their own.

default day = 1
default slot = 0
default money = 0
default stats = {"strength": 1, "agility": 1, "charm": 1, "wits": 1}
default levels = {}
default points = {}
default met = set()
default inventory = {}
default flags = set()
default talked = {}
default gifted = {}
default dated = {}
default known = set()
default seen_scenes = []
default groups_done = set()
default scene_queue = []

init python:
    def level(who):
        return store.levels.get(who, 1)

    def cap(who):
        return MAX_LEVEL[CHARS[who]["kind"]]

    def set_flag(flag):
        store.flags.add(flag)

    def met_need(cond):
        kind = cond[0]
        if kind == "flag":
            return cond[1] in store.flags
        if kind == "stat":
            return store.stats[cond[1]] >= cond[2]
        if kind == "level":
            return level(cond[1]) >= cond[2]
        if kind == "item":
            return cond[1] in store.inventory
        if kind == "night":
            return store.slot == 3
        if kind == "allies":
            return len([w for w, c in CHARS.items() if c["kind"] == "main" and level(w) >= cond[2]]) >= cond[1]
        return False

    def all_met(conds):
        return all(met_need(c) for c in conds)

    def describe(cond):
        kind = cond[0]
        if kind == "stat":
            return "%s %d" % (cond[1].title(), cond[2])
        if kind == "level":
            return "%s level %d" % (CHARS[cond[1]]["name"], cond[2])
        if kind == "item":
            return ITEMS[cond[1]]["name"]
        if kind == "night":
            return "go at night"
        if kind == "allies":
            return "%d main characters at level %d" % (cond[1], cond[2])
        if kind == "flag":
            for m in MISSIONS.values():
                if cond[1] in m["sets"]:
                    return m["title"]
        return "story progress"

    def pass_time(blocks=1):
        store.day += (store.slot + blocks) // len(SLOTS)
        store.slot = (store.slot + blocks) % len(SLOTS)

    def points_needed(who):
        return 2 + level(who) // 3

    def next_needs(who):
        if level(who) >= cap(who):
            return "Max level"
        out = []
        short = points_needed(who) - store.points.get(who, 0)
        if short > 0:
            out.append("%d more time(s) together" % short)
        out += [describe(c) for c in GATES.get(who, {}).get(level(who) + 1, []) if not met_need(c)]
        return ", ".join(out) or "Visit them"

    def try_level_up(who):
        if level(who) >= cap(who) or store.points.get(who, 0) < points_needed(who):
            return False
        if not all_met(GATES.get(who, {}).get(level(who) + 1, [])):
            return False
        store.points[who] = 0
        store.levels[who] = level(who) + 1
        note = "%s is now level %d" % (CHARS[who]["name"], store.levels[who])
        if deliver_message(who, store.levels[who]) and "phone" in store.inventory:
            note += ". New message from %s" % CHARS[who]["name"]
        renpy.notify(note)
        if who == "judy" and store.levels[who] >= APARTMENT_LEVEL:
            set_flag("apartment")
        if who == "willow" and store.levels[who] >= APARTMENT_LEVEL:
            set_flag("home_willow")
        store.scene_queue.append((who, store.levels[who]))
        return True

    def add_points(who, amount=1):
        store.met.add(who)
        if CHARS[who]["kind"] == "rival" or level(who) >= cap(who):
            return
        # Points stop at the threshold while a requirement is unmet.
        store.points[who] = min(store.points.get(who, 0) + amount, points_needed(who))
        try_level_up(who)

    def can_talk(who):
        return store.talked.get(who) != store.day

    def spend_time_with(who):
        store.talked[who] = store.day
        add_points(who, 1)
        pass_time(1)

    def can_gift(who):
        item = CHARS[who]["gift"]
        return bool(item) and store.inventory.get(item, 0) > 0 and store.gifted.get(who) != store.day

    def give_gift(who):
        store.inventory[CHARS[who]["gift"]] -= 1
        store.gifted[who] = store.day
        store.known.add((who, "gift"))
        add_points(who, 2)

    def can_date(who):
        return (CHARS[who]["kind"] == "main" and level(who) >= DATE_LEVEL
                and store.dated.get(who) != store.day)

    def date_choices(who):
        out = []
        for key, (name, cost, backdrop, slots, text) in DATES.items():
            sky = weather_on(store.day)
            if (key == "park" and sky != "clear") or (key == "stroll" and sky == "storm"):
                continue
            if store.slot in slots and (cost == 0 or store.money >= cost):
                out.append(("%s ($%d)" % (name, cost) if cost else name, key))
        out.append(("Never mind", "back"))
        return out

    def go_on_date(who, key):
        store.money -= DATES[key][1]
        store.dated[who] = store.day
        if FAVORITES.get(who) == key:
            store.known.add((who, "date"))
        add_points(who, 3 if FAVORITES.get(who) == key else 2)
        pass_time(1)

    def price(key):
        base = ITEMS[key]["price"]
        return base

    def can_buy(key):
        item = ITEMS[key]
        if item["once"] and key in store.inventory:
            return False
        return store.money >= price(key) and all_met(item["need"])

    def buy(key):
        if not can_buy(key):
            return
        item = ITEMS[key]
        store.money -= price(key)
        store.inventory[key] = store.inventory.get(key, 0) + 1
        if item["stat"]:
            raise_stat(item["stat"])
        renpy.notify("Bought: " + item["name"])

    def raise_stat(name):
        store.stats[name] = min(STAT_MAX, store.stats[name] + 1)

    def train(name):
        raise_stat(name)
        pass_time(1)

    def success_chance(stat, needed):
        # Meeting the requirement is guaranteed; being short lowers the odds.
        if stat is None:
            return 100
        short = needed - store.stats[stat]
        if short <= 0:
            return 100
        return {1: 65, 2: 35}.get(short, 0)

    def stat_check(stat, needed):
        return renpy.random.randint(1, 100) <= success_chance(stat, needed)

    def mission_visible(key):
        m = MISSIONS[key]
        if not all(f in store.flags for f in m["after"]):
            return False
        # Personal quests stay out of sight until the level that starts them.
        if m.get("quest") and level(m["quest"]) < m["quest_level"]:
            return False
        return not (m["major"] and m["sets"][0] in store.flags)

    def mission_pay(key):
        m = MISSIONS[key]
        pay = m["pay"]
        if m["bogo"]:
            pay = pay * (100 + 25 * (level("bogo") - 1)) // 100
            if "partner" in store.flags:
                pay = pay * 3 // 2
        return pay

    def finish_mission(key, won):
        m = MISSIONS[key]
        pass_time(m["blocks"])
        if won:
            store.money += mission_pay(key)
            for f in m["sets"]:
                set_flag(f)
            if m["bogo"]:
                add_points("bogo")
        elif m["risk"]:
            # Knocked out: wake up in hospital the next morning.
            if store.slot != 0:
                store.day += 1
                store.slot = 0
            set_flag("gym_open")

    def lives_at_mansion(who):
        # Krystal moves in when she chooses to stay, without waiting for level 10.
        # Krystal has nowhere else to go, so she moves in once she is healed.
        if who == "krystal":
            return "mansion" in store.flags and "q_krystal_4" in store.flags
        return "mansion" in store.flags and CHARS[who]["kind"] == "main" and level(who) >= cap(who)

    def home_of(who):
        # Where this character is right now.
        if who == "krystal":
            # The hospital around the clock until healed, then out and about.
            if "q_krystal_4" not in store.flags:
                return "hospital"
            if store.slot == 3 and "mansion" in store.flags:
                return "mansion"
        if who == "mal0" and "q_mal0_8" not in store.flags:
            return "mansion"
        place = SCHEDULE[who][store.slot]
        if place:
            place = weathered(who, place)
            # Someone with a house on the map goes there when the weather sends them home.
            if place == "home":
                place = dict((w, spot) for spot, w in HOME_SPOTS.items()).get(who, "home")
        if place and lives_at_mansion(who) and place in ("home", home_address(who)):
            return "mansion"
        return place

    def home_address(who):
        # The slot spent sleeping: morning for night workers, night for everyone else.
        # Krystal and Mal0 have no home of their own to swap for the mansion.
        if who not in MOVERS or who in ("krystal", "mal0"):
            return None
        return SCHEDULE[who][0] if SCHEDULE[who][3] in ("bar", "hospital", "pizzaplex", "market") else SCHEDULE[who][3]

    def present(place):
        out = []
        for who, c in CHARS.items():
            if who == "nick" and "partner" in store.flags:
                continue
            if c["flag"] not in store.flags:
                continue
            # Until she can use reflections, Mal0 is only on the phone.
            if who == "mal0" and level(who) < 5:
                continue
            # A closed place (a home you haven't been invited to) shows nobody.
            if home_of(who) == place and place_open(place):
                out.append(who)
        return out

    def sleep_here(place):
        # Evenings and nights only: the cot first, then the rented room, then the mansion.
        if store.slot < 2:
            return False
        if place == "zpd":
            return "cot" in store.flags and "room_found" not in store.flags
        return place in ("rented_room", "mansion")

    def sleep_until_morning():
        store.day += 1
        store.slot = 0

    def moved_out(place):
        return place in HOME_SPOTS and lives_at_mansion(HOME_SPOTS[place])

    def open_places():
        return [(k, n) for k, n, f in PLACES if not moved_out(k) and (f in store.flags or k not in HIDDEN)]

    def place_open(key):
        # Outdoor spots shut during a storm.
        if key in OUTDOOR and weather_on(store.day) == "storm":
            return False
        return not moved_out(key) and any(k == key and f in store.flags for k, n, f in PLACES)

    def place_name(key):
        return dict((k, n) for k, n, f in PLACES)[key]

    def next_hint():
        for flag, words in HINTS:
            if flag not in store.flags:
                return words
        return "'You've heard everything I've got.'"

    def location_choices(place):
        out = []
        for who in present(place):
            name = CHARS[who]["name"]
            if CHARS[who]["kind"] == "npc":
                out.append(("Talk to %s" % name, ("talk", who)))
            else:
                out.append((("Spend time with %s" if can_talk(who) else "Say hi to %s") % name, ("talk", who)))
            if can_date(who):
                out.append(("Ask %s on a date" % name, ("date", who)))
            if can_gift(who):
                out.append(("Give %s: %s" % (name, ITEMS[CHARS[who]["gift"]]["name"]), ("gift", who)))
        for who in present(place):
            if job_ready(who, place):
                title, stat, needed, pay, scenes = JOBS[who]
                chance = success_chance(stat, needed)
                odds = "" if chance == 100 else ", %d%% chance" % chance
                out.append(("Job with %s: %s ($%d%s)" % (CHARS[who]["name"], title, pay, odds), ("job", who)))
        if place == "mansion" and dinner_ready():
            out.append(("{color=%s}Family dinner{/color}" % MARK_COLORS["other"], ("dinner", None)))
        for key, m in MISSIONS.items():
            if m["place"] == place and mission_visible(key):
                kind = mission_mark(key)
                mark = "{color=%s}!{/color} " % MARK_COLORS[kind] if kind else ""
                if all_met(m["need"]):
                    out.append(("%s%s ($%d)" % (mark, m["title"], mission_pay(key)), ("mission", key)))
                else:
                    needs = ", ".join(describe(c) for c in m["need"] if not met_need(c))
                    # A value of None shows as a caption that can't be picked.
                    out.append(("%s%s - needs %s" % (mark, m["title"], needs), None))
        for key, g in GROUPS.items():
            if g["place"] == place and group_visible(key):
                if group_ready(key):
                    out.append(("{color=%s}Group:{/color} %s" % (MARK_COLORS["other"], g["title"]), ("group", key)))
                else:
                    needs = ", ".join("%s level %d" % (CHARS[w]["name"], n) for w, n in g["need"] if level(w) < n)
                    out.append(("Group: %s - needs %s" % (g["title"], needs), None))
        if place == "estate" and "mansion" in store.flags:
            out.append(("Talk renovations with Mr. Big", ("shop", "rooms")))
        if place == "mansion" and pool_open():
            out.append(("Go out to the pool", ("pool", None)))
        if place == "park":
            out.append(("Walk down to the pond", ("pond", None)))
        extra = {
            "shop": [("Browse the shop", ("shop", "shop"))],
            "gym": [("Train strength", ("train", "strength"))],
            "dojo": [("Train agility", ("train", "agility"))],
            "zpd": [("Study case files (wits)", ("train", "wits"))],
            "temple": [("Train with Renzo (strength and agility)", ("renzo", None)), ("Sit with Oogway (wits)", ("train", "wits"))],
            "bar": [("Mingle (charm)", ("train", "charm")), ("Ask Nyx what's going around", ("hint", None))],
            "warehouse": [("Open the door", ("door", None))],
        }
        out += extra.get(place, [])
        if sleep_here(place):
            out.append(("Sleep until morning", ("sleep", None)))
        out.append(("Back to the map", ("back", None)))
        return out

    def step_choices(key, step):
        out = []
        for label_text, stat, need in MISSIONS[key]["steps"][step][1]:
            chance = success_chance(stat, need)
            shown = label_text if chance == 100 else "%s (%d%% chance)" % (label_text, chance)
            out.append((shown, (stat, need)))
        out.append(("Back out", "quit"))
        return out
