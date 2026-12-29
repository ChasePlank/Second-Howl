# Blank private slots at levels 8, 9 and 10 for the mains.
# Full-screen art, if present: game/images/scenes/<key>_8.png, <key>_9.png and <key>_10.png

init python:
    PRIVATE_LEVELS = (8, 9, 10)

    # CG scenes (levels 6 to 10). The picture is the whole screen; no sprites on top.
    def start_cg(key, lvl, backdrop):
        clear_stage()
        store.cg_mode = True
        path = "images/scenes/%s_%d.png" % (key, lvl)
        renpy.scene()
        if renpy.loadable(path):
            renpy.show("cg", what=Image(path), at_list=[Transform(xysize=(1280, 720))])
        else:
            renpy.show("bg " + backdrop)

    def end_cg():
        store.cg_mode = False
        renpy.scene()

label private_judy_8:
    $ start_cg("judy", 8, "hotel")
    "[[Private slot: Judy, level 8]"
    $ end_cg()
    return

label private_judy_9:
    $ start_cg("judy", 9, "bedroom")
    "[[Private slot: Judy, level 9]"
    $ end_cg()
    return

label private_judy_10:
    $ start_cg("judy", 10, "bedroom")
    "[[Private slot: Judy, level 10]"
    $ end_cg()
    return

label private_tigress_8:
    $ start_cg("tigress", 8, "hotel")
    "[[Private slot: Tigress, level 8]"
    $ end_cg()
    return

label private_tigress_9:
    $ start_cg("tigress", 9, "bedroom")
    "[[Private slot: Tigress, level 9]"
    $ end_cg()
    return

label private_tigress_10:
    $ start_cg("tigress", 10, "bedroom")
    "[[Private slot: Tigress, level 10]"
    $ end_cg()
    return

label private_viper_8:
    $ start_cg("viper", 8, "hotel")
    "[[Private slot: Viper, level 8]"
    $ end_cg()
    return

label private_viper_9:
    $ start_cg("viper", 9, "bedroom")
    "[[Private slot: Viper, level 9]"
    $ end_cg()
    return

label private_viper_10:
    $ start_cg("viper", 10, "bedroom")
    "[[Private slot: Viper, level 10]"
    $ end_cg()
    return

label private_gazelle_8:
    $ start_cg("gazelle", 8, "hotel")
    "[[Private slot: Gazelle, level 8]"
    $ end_cg()
    return

label private_gazelle_9:
    $ start_cg("gazelle", 9, "bedroom")
    "[[Private slot: Gazelle, level 9]"
    $ end_cg()
    return

label private_gazelle_10:
    $ start_cg("gazelle", 10, "bedroom")
    "[[Private slot: Gazelle, level 10]"
    $ end_cg()
    return

label private_kitty_8:
    $ start_cg("kitty", 8, "hotel")
    "[[Private slot: Kitty Softpaws, level 8]"
    $ end_cg()
    return

label private_kitty_9:
    $ start_cg("kitty", 9, "bedroom")
    "[[Private slot: Kitty Softpaws, level 9]"
    $ end_cg()
    return

label private_kitty_10:
    $ start_cg("kitty", 10, "bedroom")
    "[[Private slot: Kitty Softpaws, level 10]"
    $ end_cg()
    return

label private_diane_8:
    $ start_cg("diane", 8, "hotel")
    "[[Private slot: Mayor Foxington, level 8]"
    $ end_cg()
    return

label private_diane_9:
    $ start_cg("diane", 9, "bedroom")
    "[[Private slot: Mayor Foxington, level 9]"
    $ end_cg()
    return

label private_diane_10:
    $ start_cg("diane", 10, "bedroom")
    "[[Private slot: Mayor Foxington, level 10]"
    $ end_cg()
    return

label private_carmelita_8:
    $ start_cg("carmelita", 8, "hotel")
    "[[Private slot: Carmelita, level 8]"
    $ end_cg()
    return

label private_carmelita_9:
    $ start_cg("carmelita", 9, "bedroom")
    "[[Private slot: Carmelita, level 9]"
    $ end_cg()
    return

label private_carmelita_10:
    $ start_cg("carmelita", 10, "bedroom")
    "[[Private slot: Carmelita, level 10]"
    $ end_cg()
    return

label private_roxy_8:
    $ start_cg("roxy", 8, "hotel")
    "[[Private slot: Roxy, level 8]"
    $ end_cg()
    return

label private_roxy_9:
    $ start_cg("roxy", 9, "bedroom")
    "[[Private slot: Roxy, level 9]"
    $ end_cg()
    return

label private_roxy_10:
    $ start_cg("roxy", 10, "bedroom")
    "[[Private slot: Roxy, level 10]"
    $ end_cg()
    return

label private_chica_8:
    $ start_cg("chica", 8, "hotel")
    "[[Private slot: Chica, level 8]"
    $ end_cg()
    return

label private_chica_9:
    $ start_cg("chica", 9, "bedroom")
    "[[Private slot: Chica, level 9]"
    $ end_cg()
    return

label private_chica_10:
    $ start_cg("chica", 10, "bedroom")
    "[[Private slot: Chica, level 10]"
    $ end_cg()
    return

label private_willow_8:
    $ start_cg("willow", 8, "hotel")
    "[[Private slot: Nurse Willow, level 8]"
    $ end_cg()
    return

label private_willow_9:
    $ start_cg("willow", 9, "bedroom")
    "[[Private slot: Nurse Willow, level 9]"
    $ end_cg()
    return

label private_willow_10:
    $ start_cg("willow", 10, "bedroom")
    "[[Private slot: Nurse Willow, level 10]"
    $ end_cg()
    return

label private_nyx_8:
    $ start_cg("nyx", 8, "hotel")
    "[[Private slot: Nyx, level 8]"
    $ end_cg()
    return

label private_nyx_9:
    $ start_cg("nyx", 9, "bedroom")
    "[[Private slot: Nyx, level 9]"
    $ end_cg()
    return

label private_nyx_10:
    $ start_cg("nyx", 10, "bedroom")
    "[[Private slot: Nyx, level 10]"
    $ end_cg()
    return

label private_krystal_8:
    $ start_cg("krystal", 8, "hotel")
    "[[Private slot: Krystal, level 8]"
    $ end_cg()
    return

label private_krystal_9:
    $ start_cg("krystal", 9, "bedroom")
    "[[Private slot: Krystal, level 9]"
    $ end_cg()
    return

label private_krystal_10:
    $ start_cg("krystal", 10, "bedroom")
    "[[Private slot: Krystal, level 10]"
    $ end_cg()
    return

label private_mal0_8:
    $ start_cg("mal0", 8, "hotel")
    "[[Private slot: Mal0, level 8]"
    $ end_cg()
    return

label private_mal0_9:
    $ start_cg("mal0", 9, "bedroom")
    "[[Private slot: Mal0, level 9]"
    $ end_cg()
    return

label private_mal0_10:
    $ start_cg("mal0", 10, "bedroom")
    "[[Private slot: Mal0, level 10]"
    $ end_cg()
    return
