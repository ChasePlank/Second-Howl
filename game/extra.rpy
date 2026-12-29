# Map markers, who's where, group scenes and mansion events

init python:
    def mission_mark(key):
        return MISSION_MARKS.get(key)

    def who_rows(place):
        if not place_open(place):
            return []
        here = sorted((w for w in present(place) if w in store.met), key=lambda w: CHARS[w]["name"])
        return [here[i:i + 4] for i in range(0, len(here), 4)]

    def where_is(who):
        for key, name, flag in PLACES:
            if flag in store.flags and who in present(key):
                return name
        return "On your phone" if who == "mal0" else "At home" if home_of(who) else "Not around"

    # Journal pages: (title, where, what you still need)
    def journal(page):
        out = []
        def entry(m, who=None):
            link = LINKS.get(next((k for k, v in MISSIONS.items() if v is m), None))
            unmet = [describe(c) + (" (%s)" % link[2] if link and c == ("level", link[0], link[1]) else "")
                     for c in m["need"] if not met_need(c)]
            title = "%s: %s" % (CHARS[who]["name"], m["title"]) if who else m["title"]
            return (title, "Where: " + place_name(m["place"]), "Needs: " + ", ".join(unmet) if unmet else "Ready")
        if page == "bonds":
            for who in sorted((w for w in MAINS if w in store.met), key=lambda w: CHARS[w]["name"]):
                if CHARS[who]["flag"] not in store.flags:
                    continue
                mine = [k for k, m in MISSIONS.items() if m.get("quest") == who or (who == "judy" and k.startswith("judy_"))]
                open_now = [k for k in mine if mission_visible(k)]
                for k in open_now:
                    out.append(entry(MISSIONS[k], who))
                if not open_now:
                    ahead = [MISSIONS[k]["quest_level"] for k in mine if MISSIONS[k].get("quest") and k not in store.flags]
                    if ahead:
                        out.append(("%s: next quest at level %d" % (CHARS[who]["name"], min(ahead)), "", ""))
        else:
            for k, m in MISSIONS.items():
                if m.get("quest") or k.startswith("judy_") or not mission_visible(k):
                    continue
                is_main = m["major"] and MISSION_MARKS.get(k) in ("main", "unlock")
                if is_main == (page == "main"):
                    out.append(entry(m))
        return out

    def icon_for(who):
        path = "images/icon/%s.png" % who
        if renpy.loadable(path):
            return Transform(path, xysize=(44, 44))
        return Fixed(Solid("#8a8f99"), Text(CHARS[who]["name"][:3], size=16, align=(0.5, 0.5)), xysize=(44, 44))

    def group_visible(key):
        g = GROUPS[key]
        return (key not in store.groups_done and store.slot in g["slots"]
                and all(w in store.met and CHARS[w]["flag"] in store.flags for w, n in g["need"]))

    def group_ready(key):
        return all(level(w) >= n for w, n in GROUPS[key]["need"])

    def mansion_pending():
        out = []
        if "mansion" not in store.flags:
            return out
        seen = set(label for label, title in store.seen_scenes)
        for who in present("mansion"):
            name = CHARS[who]["name"]
            area = AREA_OF.get(who)
            wanted = [("mansion_first_" + who, name + " sees the mansion", True),
                      ("mansion_room_" + who, name + "'s room", "bed_" + who in store.inventory),
                      ("mansion_area_" + who, name + ": " + (AREAS[area][0] if area else ""), area in store.inventory)]
            out += [(label, title) for label, title, ready in wanted if ready and label not in seen]
        return out

    def place_marks(place):
        if not place_open(place):
            return []
        found = set()
        for key, m in MISSIONS.items():
            if m["place"] == place and mission_visible(key) and mission_mark(key):
                # "go at night" missions are marked early so players know to come back.
                if all_met([c for c in m["need"] if c[0] != "night"]):
                    found.add(mission_mark(key))
        if any(g["place"] == place and group_visible(k) and group_ready(k) for k, g in GROUPS.items()):
            found.add("other")
        if place == "mansion" and (mansion_pending() or (dinner_ready() and store.dinner_day == 0)):
            found.add("other")
        return [kind for kind, name in MARK_NAMES if kind in found]

label mansion_events:
    if where == "mansion":
        $ waiting = mansion_pending()
        while waiting:
            $ next_label, next_title = waiting.pop(0)
            $ seen_scenes.append((next_label, next_title))
            scene bg mansion
            call expression next_label
        scene bg mansion
    return

label run_group(key):
    $ groups_done.add(key)
    $ seen_scenes.append(("group_" + key, GROUPS[key]["title"]))
    call expression "group_" + key
    python:
        pass_time(1)
        for who, needed in GROUPS[key]["need"]:
            add_points(who, 2)
    return
