# Conversation display. The speaker is large and bright, everyone else small and dim.
# The player stands on the right. Switches are instant: no animation.
# Character art: game/images/char/<key>.png (player.png for the player).

default on_stage = []

init -1 python:
    from functools import partial

    def char_image(key):
        path = "images/char/%s.png" % key
        if renpy.loadable(path):
            return path
        name = "You" if key == "player" else CHARS.get(key, {}).get("name", key.title())
        return Fixed(Solid("#8a8f99"), Text(name, align=(0.5, 0.4)), xysize=(360, 600))

    def positions(keys):
        others = [k for k in keys if k != "player"]
        out = {}
        if "player" in keys:
            out["player"] = 0.85
            left = others
            right = []
        else:
            left = others[::2]
            right = others[1::2]
        step = min(0.3, 0.62 / max(1, len(left) - 1))
        for i, k in enumerate(left):
            out[k] = 0.08 + step * i
        for i, k in enumerate(right):
            out[k] = 0.92 - 0.3 * i
        return out

    def draw_stage(speaker=None):
        for key, x in positions(store.on_stage).items():
            active = key == speaker
            look = Transform(
                xalign=x, yalign=1.0,
                zoom=1.0 if active else 0.85,
                matrixcolor=IdentityMatrix() if active else SaturationMatrix(0.4) * BrightnessMatrix(-0.3))
            renpy.show("cast_" + key, what=char_image(key), at_list=[look], zorder=2 if active else 1)

    def stage(*keys):
        clear_stage()
        store.on_stage = list(keys)
        draw_stage()

    def clear_stage():
        for key in store.on_stage:
            renpy.hide("cast_" + key)
        store.on_stage = []

    def focus(key, event, **kwargs):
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
