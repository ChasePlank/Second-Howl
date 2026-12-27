# Free roam: map, locations, phone and shop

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
        padding (40, 30)
        vbox:
            spacing 12
            text "Zootopia"
            for key, name in PLACES:
                # A locked place has no action, so Ren'Py shows it grayed out.
                textbutton name action (Return(key) if key in unlocked else None)
            null height 10
            if "phone" in inventory:
                textbutton "Phone" action ShowMenu("phone")
            textbutton "Wait" action Return("wait")

screen phone():
    tag menu
    frame:
        align (0.5, 0.5)
        padding (40, 30)
        vbox:
            spacing 10
            text "Contacts"
            for who in sorted(met):
                text "%s: level %d of %d" % (NAMES[who], levels[who], MAX_LEVEL[who])
                if levels[who] < MAX_LEVEL[who]:
                    text "   Next: %d more point(s)" % (levels[who] - points[who]) size 18
            text "Strength %d  Agility %d  Charm %d  Wits %d" % (stats["strength"], stats["agility"], stats["charm"], stats["wits"])
            textbutton "Close" action Return()

screen shop():
    use hud
    frame:
        align (0.5, 0.5)
        padding (40, 30)
        vbox:
            spacing 8
            text "Shop"
            for key in ITEMS:
                $ name, price, once, desc = ITEMS[key]
                $ owned = once and key in inventory
                textbutton ("%s - owned" % name if owned else "%s - $%d" % (name, price)):
                    action (Function(buy, key) if not owned and money >= price else None)
                text desc size 18
            textbutton "Leave" action Return()

label city:
    scene bg zootopia
    call screen city_map
    if _return == "wait":
        $ pass_time(1)
    elif _return == "zpd":
        jump zpd
    elif _return == "shop":
        call screen shop
    jump city

label zpd:
    scene bg precinct
    menu:
        "ZPD Precinct"
        "Chat with Judy" if slot < 3:
            judy "Settling in okay? Tell me how it's going."
            $ add_points("judy")
            $ pass_time(1)
        "Chat with Clawhauser":
            claw "Pull up a chair! I have so much to tell you."
            $ add_points("clawhauser")
            $ pass_time(1)
        "Give Judy carrots" if inventory.get("carrots", 0) and slot < 3:
            $ inventory["carrots"] -= 1
            judy "For me? That's sweet."
            $ add_points("judy", 2)
        "Give Clawhauser donuts" if inventory.get("donuts", 0):
            $ inventory["donuts"] -= 1
            claw "You are my new favorite."
            $ add_points("clawhauser", 2)
        "Ask Chief Bogo for work":
            call patrol
        "Back to the map":
            jump city
    jump zpd

label patrol:
    $ job = renpy.random.choice(["a parking sweep", "a lost kit", "a noise complaint"])
    bogo "I've got [job]. Don't make me regret this."
    menu:
        "Take the careful route":
            $ won = True
            $ pay = 15
        "Improvise (wits, pays more)":
            $ chance = success_chance("wits", 2)
            "Success chance: [chance]%%"
            $ won = stat_check("wits", 2)
            $ pay = 30
        "Not now":
            return
    $ pass_time(1)
    if won:
        $ money += pay
        "Job done. You earned $[pay]."
        $ add_points("bogo")
    else:
        "It goes sideways. No pay this time."
    return
