# Core systems: time, stats, checks, money, levels, shop

default day = 1
default slot = 0
default money = 0
default stats = {"strength": 1, "agility": 1, "charm": 1, "wits": 1}
default levels = {"judy": 1, "clawhauser": 1, "bogo": 1}
default points = {"judy": 0, "clawhauser": 0, "bogo": 0}
default met = set()
default inventory = {}
default unlocked = {"zpd", "shop"}

init python:
    SLOTS = ["Morning", "Noon", "Evening", "Night"]
    NAMES = {"judy": "Judy", "clawhauser": "Clawhauser", "bogo": "Chief Bogo"}
    MAX_LEVEL = {"judy": 10, "clawhauser": 5, "bogo": 5}

    # key: (name, unlocked)
    PLACES = [
        ("zpd", "ZPD Precinct"),
        ("shop", "Shop"),
        ("cityhall", "City Hall"),
        ("gym", "Gym"),
        ("apartment", "Judy's Apartment"),
        ("warehouse", "Abandoned Warehouse"),
    ]

    # key: (name, price, buy_once, description)
    ITEMS = {
        "phone": ("Phone", 50, True, "Tracks who you've met, their level and what they need."),
        "carrots": ("Carrot bundle", 10, False, "Fresh from the market. A thoughtful gift."),
        "donuts": ("Box of donuts", 12, False, "Someone at the front desk would love these."),
    }

    def pass_time(blocks=1):
        store.day += (store.slot + blocks) // len(SLOTS)
        store.slot = (store.slot + blocks) % len(SLOTS)

    def success_chance(stat, needed):
        # Meeting the requirement is guaranteed; being short lowers the odds.
        short = needed - store.stats[stat]
        if short <= 0:
            return 100
        return {1: 65, 2: 35}.get(short, 0)

    def stat_check(stat, needed):
        return renpy.random.randint(1, 100) <= success_chance(stat, needed)

    def add_points(who, amount=1):
        # Level N needs N points to reach N+1. Tune per character later.
        store.met.add(who)
        if store.levels[who] >= MAX_LEVEL[who]:
            return
        store.points[who] += amount
        if store.points[who] >= store.levels[who]:
            store.points[who] = 0
            store.levels[who] += 1
            renpy.notify("%s is now level %d" % (NAMES[who], store.levels[who]))

    def buy(key):
        name, price, once, desc = ITEMS[key]
        if store.money < price or (once and key in store.inventory):
            return
        store.money -= price
        store.inventory[key] = store.inventory.get(key, 0) + 1
        renpy.notify("Bought: " + name)
