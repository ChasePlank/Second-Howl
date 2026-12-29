# Weather. A short forecast is kept a few days ahead; it shifts where people go.

default forecast = {}

define CALM_DAYS = 5        # the opening days are always clear
define RAIN_CHANCE = 20     # percent
define STORM_CHANCE = 7

init python:
    WEATHER_NAMES = {"clear": "Clear", "rain": "Rain", "storm": "Storm"}
    OUTDOOR = ("park", "night_rooftops", "raceway", "market")

    # Where someone goes instead when it rains. Anyone not listed goes home from an outdoor spot.
    # Tigress and Krystal like the rain and head out into it.
    RAIN_PLANS = {
        "judy": {"park": "icecream"},
        "tigress": {"restaurant": "park"},
        "gazelle": {"park": "restaurant"},
        "willow": {"park": "willow_home"},
        "kitty": {"night_rooftops": "museum", "market": "bar"},
        "roxy": {"raceway": "arcade"},
        "krystal": {"park": "dojo", "market": "park"},
        "mal0": {"park": "mansion"},
        "rita": {"market": "shop"},
        "flash": {"raceway": "dmv"},
        "priscilla": {"park": "dmv"},
        "freddy": {"park": "pizzaplex"},
        "vanessa": {"park": "pizzaplex"},
    }

    def ensure_forecast():
        for d in range(1, store.day + 4):
            if d not in store.forecast:
                roll = renpy.random.randint(1, 100)
                if d <= CALM_DAYS:
                    kind = "clear"
                elif roll <= STORM_CHANCE and store.forecast.get(d - 1) != "storm":
                    kind = "storm"
                elif roll <= STORM_CHANCE + RAIN_CHANCE:
                    kind = "rain"
                else:
                    kind = "clear"
                store.forecast[d] = kind

    def weather_on(d):
        return store.forecast.get(d, "clear")

    def weathered(who, place):
        today = weather_on(store.day)
        if today == "rain":
            plans = RAIN_PLANS.get(who, {})
            if place in plans:
                return plans[place]
            if place in OUTDOOR:
                return "home"
        elif today == "storm":
            # Work and home are indoors. Nobody goes anywhere else.
            indoors = [CHARS[who]["place"], "home", "mansion", "apartment", "willow_home", "estate", "temple", "hospital"]
            if who == "krystal":
                indoors.append("dojo")
            if place in OUTDOOR or place not in indoors:
                return "home"
        return place

    def forecast_line():
        return "Today: %s   Tomorrow: %s" % (WEATHER_NAMES[weather_on(store.day)], WEATHER_NAMES[weather_on(store.day + 1)])
