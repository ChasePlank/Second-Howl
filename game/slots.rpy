# Blank private slots at levels 8, 9 and 10 for the mains.
# Art, if present: game/images/scenes/<key>_8.png, <key>_9.png and <key>_10.png

init python:
    PRIVATE_LEVELS = (8, 9, 10)

    def slot_art(key, lvl, backdrop):
        path = "images/scenes/%s_%d.png" % (key, lvl)
        renpy.scene()
        renpy.show("bg " + backdrop)
        if renpy.loadable(path):
            renpy.show("slot_art", what=path, at_list=[Transform(xalign=0.5, yalign=1.0)])

label private_judy_8:
    $ slot_art("judy", 8, "hotel")
    "[[Private slot: Judy, level 8]"
    return

label private_judy_9:
    $ slot_art("judy", 9, "bedroom")
    "[[Private slot: Judy, level 9]"
    return

label private_judy_10:
    $ slot_art("judy", 10, "bedroom")
    "[[Private slot: Judy, level 10]"
    return

label private_tigress_8:
    $ slot_art("tigress", 8, "hotel")
    "[[Private slot: Tigress, level 8]"
    return

label private_tigress_9:
    $ slot_art("tigress", 9, "bedroom")
    "[[Private slot: Tigress, level 9]"
    return

label private_tigress_10:
    $ slot_art("tigress", 10, "bedroom")
    "[[Private slot: Tigress, level 10]"
    return

label private_viper_8:
    $ slot_art("viper", 8, "hotel")
    "[[Private slot: Viper, level 8]"
    return

label private_viper_9:
    $ slot_art("viper", 9, "bedroom")
    "[[Private slot: Viper, level 9]"
    return

label private_viper_10:
    $ slot_art("viper", 10, "bedroom")
    "[[Private slot: Viper, level 10]"
    return

label private_gazelle_8:
    $ slot_art("gazelle", 8, "hotel")
    "[[Private slot: Gazelle, level 8]"
    return

label private_gazelle_9:
    $ slot_art("gazelle", 9, "bedroom")
    "[[Private slot: Gazelle, level 9]"
    return

label private_gazelle_10:
    $ slot_art("gazelle", 10, "bedroom")
    "[[Private slot: Gazelle, level 10]"
    return

label private_kitty_8:
    $ slot_art("kitty", 8, "hotel")
    "[[Private slot: Kitty Softpaws, level 8]"
    return

label private_kitty_9:
    $ slot_art("kitty", 9, "bedroom")
    "[[Private slot: Kitty Softpaws, level 9]"
    return

label private_kitty_10:
    $ slot_art("kitty", 10, "bedroom")
    "[[Private slot: Kitty Softpaws, level 10]"
    return

label private_diane_8:
    $ slot_art("diane", 8, "hotel")
    "[[Private slot: Mayor Foxington, level 8]"
    return

label private_diane_9:
    $ slot_art("diane", 9, "bedroom")
    "[[Private slot: Mayor Foxington, level 9]"
    return

label private_diane_10:
    $ slot_art("diane", 10, "bedroom")
    "[[Private slot: Mayor Foxington, level 10]"
    return

label private_carmelita_8:
    $ slot_art("carmelita", 8, "hotel")
    "[[Private slot: Carmelita, level 8]"
    return

label private_carmelita_9:
    $ slot_art("carmelita", 9, "bedroom")
    "[[Private slot: Carmelita, level 9]"
    return

label private_carmelita_10:
    $ slot_art("carmelita", 10, "bedroom")
    "[[Private slot: Carmelita, level 10]"
    return

label private_roxy_8:
    $ slot_art("roxy", 8, "hotel")
    "[[Private slot: Roxy, level 8]"
    return

label private_roxy_9:
    $ slot_art("roxy", 9, "bedroom")
    "[[Private slot: Roxy, level 9]"
    return

label private_roxy_10:
    $ slot_art("roxy", 10, "bedroom")
    "[[Private slot: Roxy, level 10]"
    return

label private_chica_8:
    $ slot_art("chica", 8, "hotel")
    "[[Private slot: Chica, level 8]"
    return

label private_chica_9:
    $ slot_art("chica", 9, "bedroom")
    "[[Private slot: Chica, level 9]"
    return

label private_chica_10:
    $ slot_art("chica", 10, "bedroom")
    "[[Private slot: Chica, level 10]"
    return

label private_willow_8:
    $ slot_art("willow", 8, "hotel")
    "[[Private slot: Nurse Willow, level 8]"
    return

label private_willow_9:
    $ slot_art("willow", 9, "bedroom")
    "[[Private slot: Nurse Willow, level 9]"
    return

label private_willow_10:
    $ slot_art("willow", 10, "bedroom")
    "[[Private slot: Nurse Willow, level 10]"
    return

label private_nyx_8:
    $ slot_art("nyx", 8, "hotel")
    "[[Private slot: Nyx, level 8]"
    return

label private_nyx_9:
    $ slot_art("nyx", 9, "bedroom")
    "[[Private slot: Nyx, level 9]"
    return

label private_nyx_10:
    $ slot_art("nyx", 10, "bedroom")
    "[[Private slot: Nyx, level 10]"
    return
