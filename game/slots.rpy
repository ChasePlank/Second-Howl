# Blank private slots: level 6 (relationship) and level 9 (love).
# Art, if present: game/images/scenes/<key>_6.png and <key>_9.png

init python:
    def slot_art(key, lvl, backdrop):
        path = "images/scenes/%s_%d.png" % (key, lvl)
        renpy.scene()
        renpy.show("bg " + backdrop)
        if renpy.loadable(path):
            renpy.show("slot_art", what=path, at_list=[Transform(xalign=0.5, yalign=1.0)])

label scene_judy_6:
    $ slot_art("judy", 6, "hotel")
    "[[Private slot: Judy, level 6]"
    return

label scene_judy_9:
    $ slot_art("judy", 9, "bedroom")
    "[[Private slot: Judy, level 9]"
    return

label scene_tigress_6:
    $ slot_art("tigress", 6, "hotel")
    "[[Private slot: Tigress, level 6]"
    return

label scene_tigress_9:
    $ slot_art("tigress", 9, "bedroom")
    "[[Private slot: Tigress, level 9]"
    return

label scene_viper_6:
    $ slot_art("viper", 6, "hotel")
    "[[Private slot: Viper, level 6]"
    return

label scene_viper_9:
    $ slot_art("viper", 9, "bedroom")
    "[[Private slot: Viper, level 9]"
    return

label scene_gazelle_6:
    $ slot_art("gazelle", 6, "hotel")
    "[[Private slot: Gazelle, level 6]"
    return

label scene_gazelle_9:
    $ slot_art("gazelle", 9, "bedroom")
    "[[Private slot: Gazelle, level 9]"
    return

label scene_kitty_6:
    $ slot_art("kitty", 6, "hotel")
    "[[Private slot: Kitty Softpaws, level 6]"
    return

label scene_kitty_9:
    $ slot_art("kitty", 9, "bedroom")
    "[[Private slot: Kitty Softpaws, level 9]"
    return

label scene_diane_6:
    $ slot_art("diane", 6, "hotel")
    "[[Private slot: Mayor Foxington, level 6]"
    return

label scene_diane_9:
    $ slot_art("diane", 9, "bedroom")
    "[[Private slot: Mayor Foxington, level 9]"
    return

label scene_carmelita_6:
    $ slot_art("carmelita", 6, "hotel")
    "[[Private slot: Carmelita, level 6]"
    return

label scene_carmelita_9:
    $ slot_art("carmelita", 9, "bedroom")
    "[[Private slot: Carmelita, level 9]"
    return

label scene_roxy_6:
    $ slot_art("roxy", 6, "hotel")
    "[[Private slot: Roxy, level 6]"
    return

label scene_roxy_9:
    $ slot_art("roxy", 9, "bedroom")
    "[[Private slot: Roxy, level 9]"
    return

label scene_chica_6:
    $ slot_art("chica", 6, "hotel")
    "[[Private slot: Chica, level 6]"
    return

label scene_chica_9:
    $ slot_art("chica", 9, "bedroom")
    "[[Private slot: Chica, level 9]"
    return

label scene_willow_6:
    $ slot_art("willow", 6, "hotel")
    "[[Private slot: Nurse Willow, level 6]"
    return

label scene_willow_9:
    $ slot_art("willow", 9, "bedroom")
    "[[Private slot: Nurse Willow, level 9]"
    return

label scene_nyx_6:
    $ slot_art("nyx", 6, "hotel")
    "[[Private slot: Nyx, level 6]"
    return

label scene_nyx_9:
    $ slot_art("nyx", 9, "bedroom")
    "[[Private slot: Nyx, level 9]"
    return
