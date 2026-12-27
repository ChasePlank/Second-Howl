# Free roam: map, locations, phone, shop and missions

default where = "zpd"

screen hud():
    frame:
        align (1.0, 0.0)
        vbox:
            text "Day [day], [SLOTS[slot]]"
            text "$[money]"

screen city_map():
    use hud
    frame:
        align (0.5, 0.5)
        padding (40, 20)
        vbox:
            spacing 6
            text "Zootopia"
            hbox:
                spacing 60
                for column in (open_places()[0::2], open_places()[1::2]):
                    vbox:
                        spacing 4
                        for key, name in column:
                            # Locked places have no action, so they show grayed out.
                            textbutton name action (Return(key) if place_open(key) else None)
            hbox:
                spacing 40
                textbutton "Wait" action Return("wait")
                if "phone" in inventory:
                    textbutton "Phone" action Show("phone")

screen phone():
    modal True
    zorder 10
    default tab = "contacts"
    frame:
        align (0.5, 0.5)
        xsize 900
        ysize 600
        padding (30, 20)
        vbox:
            spacing 10
            hbox:
                spacing 30
                textbutton "Contacts" action SetScreenVariable("tab", "contacts")
                textbutton "Missions" action SetScreenVariable("tab", "missions")
                textbutton "Stats" action SetScreenVariable("tab", "stats")
                textbutton "Close" action Hide("phone")
            viewport:
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 8
                    if tab == "contacts":
                        for who in sorted(met):
                            if CHARS[who]["kind"] not in ("rival", "npc"):
                                text "%s: level %d of %d" % (CHARS[who]["name"], level(who), cap(who))
                                text "Next: " + next_needs(who) size 18
                        if level("judy") >= 7 and "partner" not in flags:
                            text "Something's bothering Nick."
                    elif tab == "missions":
                        for key, m in MISSIONS.items():
                            if m["major"] and mission_visible(key):
                                text m["title"]
                                text "Where: " + place_name(m["place"]) size 18
                                if m["need"]:
                                    text "Needs: " + ", ".join(describe(c) for c in m["need"]) size 18
                    else:
                        for s in STATS:
                            text "%s: %d" % (s.title(), stats[s])

screen shop(where_sold):
    modal True
    use hud
    frame:
        align (0.5, 0.5)
        xsize 900
        ysize 600
        padding (30, 20)
        vbox:
            spacing 8
            textbutton "Leave" action Return()
            viewport:
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 6
                    for key, item in ITEMS.items():
                        # The mansion and other gated items stay hidden until available.
                        if item["where"] == where_sold and all_met(item["need"]):
                            if item["once"] and key in inventory:
                                text "%s (owned)" % item["name"]
                            else:
                                textbutton "%s - $%d" % (item["name"], price(key)):
                                    action (Function(buy, key) if can_buy(key) else None)
                            text item["desc"] size 18

label city:
    call story_events
    scene bg zootopia
    call screen city_map
    $ where = _return
    if where == "wait":
        $ pass_time(1)
        jump city

label location:
    call story_events
    $ renpy.scene()
    $ renpy.show("bg " + where)
    $ pick = renpy.display_menu(location_choices(where))
    $ verb, target = pick

    if verb == "back":
        jump city
    elif verb == "talk":
        call talk(target)
    elif verb == "date":
        call date(target)
    elif verb == "gift":
        $ give_gift(target)
        $ gift_name = CHARS[target]["name"]
        "[gift_name] is pleased."
    elif verb == "mission":
        call run_mission(target)
    elif verb == "shop":
        call screen shop(target)
    elif verb == "train":
        $ train(target)
        "You put in the work."
    elif verb == "hint":
        $ hint = next_hint()
        $ stage("nyx", "player")
        nyx "[hint]"
        $ clear_stage()
    elif verb == "door":
        jump chapter_end
    jump location

label talk(who):
    $ npc = CHARS[who]["kind"] == "npc"
    $ voice = {"flash": say_flash, "priscilla": say_priscilla}.get(who) or speaker(who, CHARS[who]["name"])
    if npc:
        $ line = renpy.random.choice(CHARS[who]["lines"])
    else:
        $ line = CHARS[who]["lines"][min(2, (level(who) - 1) * 3 // cap(who))]
    $ stage(who, "player")
    $ renpy.say(voice, line)
    $ clear_stage()
    if not npc and can_talk(who):
        $ spend_time_with(who)
    return

label date(who):
    $ pick = renpy.display_menu(date_choices(who))
    if pick == "back":
        return
    $ date_name, date_cost, backdrop, date_slots, date_text = DATES[pick]
    $ go_on_date(who, pick)
    $ renpy.scene()
    $ renpy.show("bg " + backdrop)
    $ stage(who, "player")
    "[date_text]"
    if renpy.has_label("date_" + who):
        call expression "date_" + who pass (pick)
    else:
        $ voice = speaker(who, CHARS[who]["name"])
        $ line = CHARS[who]["lines"][min(2, (level(who) - 1) * 3 // cap(who))]
        $ renpy.say(voice, line)
    $ clear_stage()
    return

label run_mission(key):
    $ m = MISSIONS[key]
    if renpy.has_label("intro_" + key):
        call expression "intro_" + key
    $ intro = m["intro"]
    if intro:
        "[intro]"
    $ step = 0
    $ won = True
    while won and step < len(m["steps"]):
        $ prompt = m["steps"][step][0]
        "[prompt]"
        $ pick = renpy.display_menu(step_choices(key, step))
        if pick == "quit":
            return
        $ won = stat_check(*pick)
        $ step += 1

    # Dying on a deadly mission rewinds to before you started. Train and retry.
    if not won and m["deadly"]:
        scene bg black
        "They catch you. You don't walk out."
        "You're back at the entrance, as if the night never started."
        return

    $ finish_mission(key, won)
    if won:
        $ win = m["win"] or "Job done."
        "[win]"
        $ pay_text = "You earned $%d." % mission_pay(key)
        "[pay_text]"
        if renpy.has_label("win_" + key):
            call expression "win_" + key
            $ clear_stage()
        if key == "confront":
            call nick_leaves
    elif m["risk"]:
        "Everything goes black."
        "You wake up in a hospital bed the next morning. No pay, but you can try again."
        $ where = "hospital"
    else:
        "It goes sideways. No pay this time, but you can try again."
    return
