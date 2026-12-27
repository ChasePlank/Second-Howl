# Backdrops. Drop art at game/images/bg/<name>.png (1280x720) and it's used automatically.

init python:
    for name, color in [
        ("black", "#000000"),
        ("street_old", "#2b2b33"),
        ("zootopia", "#3f6f8f"),
        ("zpd", "#4a4a5e"),
        ("shop", "#6b5a3f"),
        ("cityhall", "#5a5a70"),
        ("gym", "#5f4040"),
        ("hospital", "#7f9f9f"),
        ("dojo", "#40604a"),
        ("van", "#4f4436"),
        ("bar", "#33203a"),
        ("estate", "#2f2f2f"),
        ("dmv", "#66665a"),
        ("concert", "#4a2f5f"),
        ("market", "#2a2a55"),
        ("pizzaplex", "#6a2a6a"),
        ("apartment", "#6f5560"),
        ("warehouse", "#2a2420"),
        ("mansion", "#31504a"),
        ("bedroom", "#503848"),
        ("hotel", "#4a4038"),
        ("theater", "#2a1a2a"),
        ("restaurant", "#4a2a1a"),
        ("park", "#3a6a3a"),
        ("icecream", "#7a5a6a"),
        ("arcade", "#1a1a5a"),
        ("garden", "#3f6b35"),
        ("training", "#5a3a30"),
        ("kitchen", "#7a6a48"),
        ("studio", "#2f2f55"),
        ("study", "#4a3a2a"),
        ("rooftop", "#20304a"),
    ]:
        path = "images/bg/%s.png" % name
        renpy.image("bg " + name, path if renpy.loadable(path) else Solid(color))
