# Conversation display. The speaker is large and bright, everyone else small and dim.
# With nobody speaking (arrival, narration, choices) everyone is normal.
# The player stands on the right. Switches are instant: no animation.
# Character art: game/images/char/<key>.png (player.png for the player).

default on_stage = []
default cg_mode = False
# A passing expression: moods[key] = "worried" uses images/char/<key>_worried.png.
default moods = {}

init -1 python:
    from functools import partial

    def char_image(key):
        path = "images/char/%s.png" % key
        # Some characters warm up: images/char/<key>_warm.png takes over once you are official.
        if level(key) >= 5 and renpy.loadable("images/char/%s_warm.png" % key):
            path = "images/char/%s_warm.png" % key
        if store.outfit and renpy.loadable("images/char/%s_%s.png" % (key, store.outfit)):
            path = "images/char/%s_%s.png" % (key, store.outfit)
        mood = store.moods.get(key)
        if mood and renpy.loadable("images/char/%s_%s.png" % (key, mood)):
            path = "images/char/%s_%s.png" % (key, mood)
        if renpy.loadable(path):
            return Image(path)
        name = person(key)
        # The stalker is only ever a silhouette.
        if key == "stalker":
            return Fixed(Solid("#08080a"), xysize=(360, 600))
        return Fixed(Solid("#8a8f99"), Text(name, align=(0.5, 0.4)), xysize=(360, 600))

    def positions(keys):
        # key: (x center, y of feet, zoom)
        others = [k for k in keys if k != "player"]
        if len(keys) > 6:
            # A full table: two rows side by side, player at the right end of the front row.
            line = others + (["player"] if "player" in keys else [])
            half = len(line) // 2
            zoom = 0.5 if len(line) <= 12 else 0.42
            out = {}
            for row, feet in ((line[:half], 320), (line[half:], 650)):
                for i, k in enumerate(row):
                    out[k] = ((i + 0.5) / len(row), feet, zoom)
            return out
        zoom = 0.75 if len(keys) > 4 else 1.0
        if len(keys) > 4:
            line = others + (["player"] if "player" in keys else [])
            return dict((k, ((i + 0.5) / len(line), 720, zoom)) for i, k in enumerate(line))
        xs = {}
        if "player" in keys:
            xs["player"] = 0.82
            left, right = others, []
        else:
            left, right = others[::2], others[1::2]
        step = min(0.3, 0.62 / max(1, len(left) - 1))
        for i, k in enumerate(left):
            xs[k] = 0.18 + step * i
        for i, k in enumerate(right):
            xs[k] = 0.82 - 0.3 * i
        return dict((k, (x, 720, zoom)) for k, x in xs.items())

    def draw_stage(speaker=None):
        for key, (x, feet, zoom) in positions(store.on_stage).items():
            active = speaker is None or key == speaker
            look = Transform(
                xpos=x, xanchor=0.5, ypos=feet, yanchor=1.0,
                zoom=zoom * (1.0 if active else 0.85),
                matrixcolor=IdentityMatrix() if active else SaturationMatrix(0.5) * BrightnessMatrix(-0.13))
            # Mal0 is see-through until she can step into the world.
            if key == "mal0" and "q_mal0_8" not in store.flags:
                look = Transform(
                    xpos=x, xanchor=0.5, ypos=feet, yanchor=1.0, alpha=0.55,
                    zoom=zoom * (1.0 if active else 0.85))
            renpy.show("cast_" + key, what=char_image(key), at_list=[look], zorder=2 if active else 1)

    def stage(*keys):
        clear_stage()
        if store.cg_mode:
            return
        store.on_stage = list(keys)
        draw_stage()

    def clear_stage():
        for key in store.on_stage:
            renpy.hide("cast_" + key)
        store.on_stage = []

    def focus(key, event, **kwargs):
        if store.cg_mode:
            return
        if event == "end":
            # Line over: back to normal until the next speaker.
            if key in store.on_stage:
                draw_stage()
            return
        if event != "begin":
            return
        if key not in store.on_stage:
            store.on_stage = store.on_stage + [key]
        draw_stage(key)

    def speaker(key, name):
        return Character(name, callback=partial(focus, key))

    # Slow talkers (the sloths): every word is its own bubble and needs a click.
    def slow_speaker(key, name):
        def say(what, **kwargs):
            voice = speaker(key, name)
            for word in what.split():
                renpy.say(voice, word, **kwargs)
        return say
