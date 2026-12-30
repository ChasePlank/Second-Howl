# Backdrops. Drop art at game/images/bg/<name>.png (1280x720) and it's used automatically.

# Rain and storms dim the same backdrop art, and storms add lightning,
# so no extra pictures are needed. Turn the numbers up or down to taste.
default persistent.no_lightning = False

define RAIN_DIM = "#0a123059"       # the last two digits are how strong it is
define STORM_DIM = "#05081c99"
define LIGHTNING = "#e8f0ff80"
# Time of day, by slot: morning and noon are untouched, evening is warm, night is blue.
define TIME_DIM = (None, None, "#4a200a38", "#040a2850")

init -1 python:
    def lightning_frame(st):
        # (flash is on, seconds until this changes). A double flicker every 6 to 11 seconds or so.
        turn, into = divmod(st, 9.0)
        start = 3.0 + (int(turn) * 37 % 50) / 10.0
        marks = (start, start + 0.08, start + 0.2, start + 0.32, 9.0)
        for i, mark in enumerate(marks):
            if into < mark:
                return i in (1, 3), max(0.02, mark - into)
        return False, 0.02

    # Backdrops already drawn as night scenes get no extra evening or night shade.
    NIGHT_ART = ("street_night", "night_rooftops", "overlook", "office_night", "train_roof", "festival")

    def under_sky(st, at, art, timed=True):
        sky = store.forecast.get(store.day, "clear")
        shade = TIME_DIM[store.slot] if timed else None
        if sky == "clear" and not shade:
            return renpy.displayable(art), 0.5
        layers = [art]
        if shade:
            layers.append(Solid(shade))
        if sky != "clear":
            layers.append(Solid(RAIN_DIM if sky == "rain" else STORM_DIM))
            # Optional drawn rain, full screen with a clear background.
            if renpy.loadable("images/overlay/rain.png"):
                layers.append(Transform("images/overlay/rain.png", xysize=(1280, 720)))
        wait = 0.5
        if sky == "storm" and not persistent.no_lightning:
            flash, wait = lightning_frame(st)
            if flash:
                layers.append(Solid(LIGHTNING))
            wait = min(wait, 0.5)
        return Fixed(*layers, xysize=(1280, 720)), wait

init python:
    for name, color in [
        ("black", "#000000"),
        ("street_old", "#2b2b33"),
        ("zootopia", "#3f6f8f"),
        ("zootopia_2", "#3f6f8f"),
        ("zootopia_3", "#3f6f8f"),
        ("zpd_outside", "#46607a"),
        ("zpd", "#4a4a5e"),
        ("shop", "#6b5a3f"),
        ("cityhall", "#5a5a70"),
        ("gym", "#5f4040"),
        ("hospital", "#7f9f9f"),
        ("dojo", "#40604a"),
        ("bar", "#33203a"),
        ("estate", "#2f2f2f"),
        ("estate_hall", "#2f2a2a"),
        ("ice_cellar", "#10303f"),
        ("dmv", "#66665a"),
        ("concert", "#4a2f5f"),
        ("market", "#2a2a55"),
        ("pizzaplex", "#6a2a6a"),
        ("apartment", "#6f5560"),
        ("warehouse", "#2a2420"),
        ("warehouse_ritual", "#3a1414"),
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
        ("infirmary", "#5a7a7a"),
        ("lounge", "#3a1f33"),
        ("diningroom", "#4a2f22"),
        ("festival", "#1d1440"),
        ("snowfield", "#9fb8cc"),
        ("fairground", "#8a5a2a"),
        ("beach", "#3a9ab0"),
        ("alley", "#35302c"),
        ("mountain_path", "#6a7a5a"),
        ("temple_outer", "#8a3a2a"),
        ("temple_middle", "#8a3a2a"),
        ("temple", "#8a3a2a"),
        ("shrine", "#a08a5a"),
        ("tunnel", "#20302a"),
        ("recital", "#5a2a4a"),
        ("dressing_room", "#6a3a5a"),
        ("street_night", "#151a30"),
        ("museum", "#8a8578"),
        ("night_rooftops", "#0f1630"),
        ("docks", "#1a3040"),
        ("office_night", "#232a35"),
        ("ballroom", "#7a5a2a"),
        ("dance_hall", "#7a2a30"),
        ("train_yard", "#3a3530"),
        ("train_roof", "#1c2038"),
        ("raceway", "#444444"),
        ("roxy_room", "#3a1a3f"),
        ("willow_home", "#8a6a5a"),
        ("overlook", "#241a3a"),
        ("limo", "#101014"),
        ("portal_red", "#7a0f14"),
        ("crash_site", "#2a2030"),
        ("cot", "#3a3a48"),
        ("rented_room", "#5a4638"),
    ]:
        path = "images/bg/%s.png" % name
        # Until it has art of its own, the ritual uses the plain warehouse.
        if name == "warehouse_ritual" and not renpy.loadable(path):
            path = "images/bg/warehouse.png"
        art = path if renpy.loadable(path) else Solid(color)
        # Scenes outside Zootopia's weather are left as drawn.
        if name not in ("black", "street_old", "portal_red"):
            art = DynamicDisplayable(under_sky, art, timed=name not in NIGHT_ART)
        renpy.image("bg " + name, art)

    # The pool, the park pond and each resident's own room. A room with no
    # art of its own uses the bedroom until there is one.
    for name, color, outdoor in [("pool", "#2a7a9a", True), ("park_pond", "#3a6a5a", True)] + [
            ("room_" + w, "#503848", False) for w in
            ("judy", "tigress", "viper", "gazelle", "kitty", "diane", "carmelita",
             "roxy", "chica", "willow", "nyx", "krystal", "mal0")]:
        path = "images/bg/%s.png" % name
        if not renpy.loadable(path):
            path = None if outdoor else "images/bg/bedroom.png"
        art = path if path and renpy.loadable(path) else Solid(color)
        renpy.image("bg " + name, DynamicDisplayable(under_sky, art))
