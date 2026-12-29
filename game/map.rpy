# The drawn map. images/map.png is the background (1280x720, not clickable).
# Each place gets its own icon, images/map/<place>.png, at the spot listed below.
# Places without a spot yet are listed down the right side, so nothing is ever unreachable.

# place: (x, y) of the icon's center on the 1280x720 map, for example "zpd": (640, 300),
define MAP_SPOTS = {}
define MAP_ICON = 96        # icon width and height

screen map_pin(key, name):
    $ icon = "images/map/%s.png" % key
    $ go = Return(key) if place_open(key) else None
    vbox:
        spacing 2
        if renpy.loadable(icon):
            imagebutton:
                xalign 0.5
                idle Transform(icon, xysize=(MAP_ICON, MAP_ICON))
                hover Transform(icon, xysize=(MAP_ICON, MAP_ICON), matrixcolor=BrightnessMatrix(0.15))
                insensitive Transform(icon, xysize=(MAP_ICON, MAP_ICON), matrixcolor=SaturationMatrix(0.0) * BrightnessMatrix(-0.25))
                action go
        frame:
            xalign 0.5
            padding (6, 2)
            hbox:
                spacing 4
                textbutton name:
                    text_size 18
                    action go
                for kind in place_marks(key):
                    text "{b}{color=%s}!{/color}{/b}" % MARK_COLORS[kind] size 18 yalign 0.5
        for row in who_rows(key):
            hbox:
                xalign 0.5
                spacing 2
                for who in row:
                    use who_icon(who)

screen picture_map():
    add DynamicDisplayable(under_sky, Transform("images/map.png", xysize=(1280, 720)))
    for key, name in open_places():
        if key in MAP_SPOTS:
            fixed:
                xysize (0, 0)
                pos MAP_SPOTS[key]
                fixed:
                    fit_first True
                    anchor (0.5, 0.0)
                    pos (0, -MAP_ICON // 2)
                    use map_pin(key, name)

    $ unplaced = [(k, n) for k, n in open_places() if k not in MAP_SPOTS]
    if unplaced:
        frame:
            align (1.0, 0.5)
            padding (10, 10)
            viewport:
                xysize (250, 540)
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 8
                    for key, name in unplaced:
                        use map_pin(key, name)

    frame:
        align (0.0, 0.0)
        vbox:
            text "Day %d, %s   $%d" % (day, SLOTS[slot], money) size 22
            text forecast_line() size 18
            hbox:
                spacing 14
                for kind, label_text in MARK_NAMES:
                    text "{color=%s}!{/color} %s" % (MARK_COLORS[kind], label_text) size 16
    frame:
        align (0.0, 1.0)
        yoffset -30
        hbox:
            spacing 30
            textbutton "Wait" action Return("wait")
            textbutton "Back" action Rollback()
            if "phone" in inventory:
                textbutton "Phone" action Show("phone")
            if "mal0" in flags:
                textbutton "MalO app" action Return("mal0")
