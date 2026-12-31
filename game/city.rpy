# Free roam: map, locations, phone, shop and missions

default where = ""

screen hud():
    frame:
        align (1.0, 0.0)
        vbox:
            text "Day %d, %s" % (day, SLOTS[slot])
            text "$[money]"

screen who_icon(who):
    button:
        xysize (44, 44)
        padding (0, 0)
        action Show("contact", who=who)
        add icon_for(who)

screen city_map():
    # A drawn map takes over as soon as images/map.png exists.
    if renpy.loadable("images/map.png"):
        use picture_map
    else:
        use grid_map

screen grid_map():
    frame:
        align (0.5, 0.3)
        padding (24, 10)
        vbox:
            spacing 8
            hbox:
                spacing 20
                text "Zootopia"
                for kind, label_text in MARK_NAMES:
                    text "{color=%s}!{/color} %s" % (MARK_COLORS[kind], label_text) size 18 yalign 0.5
                text "Day %d, %s   $%d" % (day, SLOTS[slot], money) yalign 0.5
            text forecast_line() size 18
            viewport:
                xysize (1180, 560)
                mousewheel True
                scrollbars "vertical"
                draggable True
                vpgrid:
                    cols 4
                    spacing 10
                    for key, name in open_places():
                        vbox:
                            xsize 285
                            spacing 2
                            hbox:
                                spacing 6
                                # Locked places have no action, so they show grayed out.
                                textbutton name:
                                    text_size 22
                                    action (Return(key) if place_open(key) else None)
                                for kind in place_marks(key):
                                    text "{b}{color=%s}!{/color}{/b}" % MARK_COLORS[kind] yalign 0.5
                            # Who is there right now, alphabetical, in rows of four.
                            for row in who_rows(key):
                                hbox:
                                    spacing 4
                                    for who in row:
                                        use who_icon(who)
            hbox:
                spacing 40
                textbutton "Wait" action Return("wait")
                textbutton "Back" action Rollback()
                if "phone" in inventory:
                    textbutton "Phone" action Show("phone")
                if "mal0" in flags:
                    textbutton "MalO app" action Return("mal0")

screen contact(who):
    modal True
    zorder 20
    frame:
        align (0.5, 0.5)
        xsize 620
        padding (30, 20)
        vbox:
            spacing 8
            text CHARS[who]["name"]
            if CHARS[who]["kind"] == "rival":
                text "Rival" size 20
            elif CHARS[who]["kind"] != "npc":
                text "Level %d of %d" % (level(who), cap(who)) size 20
                text "Next: " + next_needs(who) size 20
            text "Right now: " + where_is(who) size 20
            if (who, "gift") in known:
                text "Favorite gift: " + ITEMS[CHARS[who]["gift"]]["name"] size 20
            if (who, "date") in known:
                text "Favorite date: " + DATES[FAVORITES[who]][0] size 20
            textbutton "Close" action Hide("contact")

screen phone():
    modal True
    zorder 10
    default tab = "contacts"
    default page = "main"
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
                textbutton "Journal" action SetScreenVariable("tab", "journal")
                textbutton "Stats" action SetScreenVariable("tab", "stats")
                textbutton ("Messages (%d)" % unanswered() if unanswered() else "Messages") action SetScreenVariable("tab", "messages")
                textbutton "Gallery" action SetScreenVariable("tab", "gallery")
                textbutton "Close" action Hide("phone")
            viewport:
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 8
                    if tab == "contacts":
                        for who in sorted(met, key=lambda w: CHARS[w]["name"]):
                            if CHARS[who]["kind"] not in ("rival", "npc"):
                                textbutton "%s: level %d of %d" % (CHARS[who]["name"], level(who), cap(who)) action Show("contact", who=who)
                                text "Next: " + next_needs(who) size 18
                        if level("judy") >= 7 and "partner" not in flags:
                            text "Something's bothering Nick."
                    elif tab == "journal":
                        hbox:
                            spacing 30
                            for key, title in (("main", "Main"), ("bonds", "Relationships"), ("side", "Side missions")):
                                textbutton title action SetScreenVariable("page", key)
                        for heading, where_line, needs in journal(page):
                            text heading
                            if where_line:
                                text where_line size 18
                            if needs:
                                text needs size 18
                        if not journal(page):
                            text "Nothing here yet."
                    elif tab == "messages":
                        if not messages:
                            text "No messages yet."
                        for sent, sender, body in messages:
                            $ lvl = message_level(sender, body)
                            text "%s, day %d" % (CHARS[sender]["name"], sent)
                            text body size 18
                            for mine, answer in chats.get((sender, lvl), []):
                                text "You: " + mine size 18 xpos 40
                                text answer size 18
                            if chat_open(sender, lvl):
                                for option, warm in chat_options(sender, lvl):
                                    textbutton option:
                                        xpos 40
                                        text_size 18
                                        action Function(send_reply, sender, lvl, warm)
                            null height 12
                    elif tab == "gallery":
                        if not seen_scenes:
                            text "Scenes you unlock show up here."
                        for scene_label, title in seen_scenes:
                            textbutton title action Replay(scene_label, scope={"player_name": player_name}, locked=False)
                    else:
                        for s in STATS:
                            text "%s: %d" % (s.title(), stats[s])
                        if "room" in flags:
                            text "Rent: $%d, due day %d" % (RENT, rent_due)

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
    if where == "mal0":
        $ where = ""
        call mal0_app
        jump city

label location:
    call story_events
    $ renpy.scene()
    # The first walk into the temple grounds passes through both courtyards.
    if where == "temple" and "temple_walk" not in flags:
        call temple_walk
    $ renpy.show("bg " + where)
    call mansion_events
    call lived_in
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
    elif verb == "job":
        call do_job(target)
    elif verb == "pool":
        call pool
    elif verb == "pond":
        call pond_walk
        $ renpy.pause()
    elif verb == "dinner":
        call family_dinner
    elif verb == "group":
        call run_group(target)
    elif verb == "sleep":
        scene bg black
        "You sleep."
        $ sleep_until_morning()
    elif verb == "shop":
        call screen shop(target)
    elif verb == "shifu":
        $ raise_stat("strength")
        $ train("agility")
        "Shifu runs you until your legs argue."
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
    # Talking with Gazelle happens in her dressing room under the stage.
    if who == "gazelle" and where == "concert":
        scene bg dressing_room with dissolve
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
    if m.get("lines_in"):
        call play_lines(m["lines_in"])
    if m.get("game"):
        call expression m["game"]
        $ won = _return
    if key == "rematch":
        $ stage("goat", "player")
    while won and step < len(m["steps"]):
        $ prompt = m["steps"][step][0]
        # Roxy and Chica show their hunting art while they are after you.
        if key == "pizza_case":
            if step < 2:
                $ outfit = "hunt"
                $ stage(("roxy", "chica")[step], "player")
            else:
                $ outfit = None
                $ clear_stage()
        "[prompt]"
        $ pick = renpy.display_menu(step_choices(key, step))
        if pick == "quit":
            $ outfit = None
            $ clear_stage()
            return
        $ won = stat_check(*pick)
        $ step += 1

    if key == "pizza_case":
        $ outfit = None
        $ clear_stage()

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
        if m.get("lines_win"):
            call play_lines(m["lines_win"])
            $ clear_stage()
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

label temple_walk:
    $ flags.add("temple_walk")
    scene bg temple_outer with dissolve
    "Red pillars, pink blossoms, and mountains that don't look like they belong this close to a city."
    scene bg temple_middle with dissolve
    "Through the first courtyard and into the next. It gets quieter the further in you go."
    scene bg temple with dissolve
    return
