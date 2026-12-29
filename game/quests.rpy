# Personal quests: one at level 4 (needed for level 5) and one at level 8 (needed for level 9).
# Each quest is data. A line is (who, text); who None is narration. Special lines:
#   ("bg", name)  ("stage", "judy player")  ("think", who, text)  ("flag", name)

init -1 python:
    # Names for people who aren't on the contact list.
    NAMES = {"sly": "Sly", "puss": "Puss", "tai_lung": "Tai Lung", "goat": "Goat thug", "vox_arm": "A hand from the portal",
             "stalker": "Stalker", "widow": "Widow", "cub": "Little student", "courier": "Hazel", "guard": "Guard",
             "bellwether": "Bellwether", "patron": "Patron", "aide": "Aide", "player": "You"}

    def person(key):
        return CHARS[key]["name"] if key in CHARS else NAMES.get(key, key.title())

    def add_quest(who, lvl, title, place, steps, intro, win, need=(), after=(), game=None):
        key = "q_%s_%d" % (who, lvl)
        MISSIONS[key] = M(title, place, 40 if lvl == 4 else 80, steps, need=[("level", who, lvl)] + list(need),
                          after=list(after), major=True, sets=[key])
        MISSIONS[key].update({"quest": who, "quest_level": lvl, "lines_in": intro, "lines_win": win, "game": game})
        MISSION_MARKS[key] = "side"
        GATES.setdefault(who, {}).setdefault(lvl + 1, []).append(("flag", key))

    P = "player"

    add_quest("tigress", 4, "The stolen scroll", "gym", [
        ("The thief's tracks split in a back alley.", [("Follow the scuffed bricks", "wits", 3), ("Run down both", "agility", 3)]),
        ("The thief clutches the scroll and squares up.", [("Block the way out", "strength", 4), ("Snatch it mid-swing", "agility", 4)])],
        [("bg", "alley"), ("stage", "tigress viper player"), ("tigress", "A scroll has been taken from the hall where I trained."),
         ("viper", "She means she's upset, sweetie. So we're all going.")],
        [("bg", "mountain_path"), ("The scroll's seal points up a long mountain path. Tigress doesn't slow once.", None),
         ("bg", "temple"), ("tigress", "Master Shifu trained us here. I learned to hit things very hard."),
         ("viper", "She was the serious one. Still is."), (P, "Did you like it here?"),
         ("tigress", "I liked being good at something. Today I like that you came.")],
        need=[("flag", "viper")], after=["gym_open"])

    add_quest("tigress", 8, "Master Shifu", "gym", [
        ("Shifu circles you in silence, looking for a weak point.", [("Hold your stance", "strength", 5), ("Answer him honestly", "charm", 3), ("Wait, and say nothing", None, 0)])],
        [("bg", "shrine"), ("stage", "tigress oogway player"), ("tigress", "I want you to meet the ones who raised me."),
         ("oogway", "Ah. I have seen this one before. Not yet, but I have."),
         ("oogway", "You two will be very good together. Very good indeed."),
         ("stage", "shifu tigress oogway player"), ("shifu", "Together? TOGETHER? Master, who is this? Stand up straight!"),
         ("tigress", "He is not going to hit you. Probably.")],
        [("stage", "shifu tigress oogway player"), ("shifu", "Hm. Good feet. Honest eyes. Poor posture, which can be fixed."),
         ("shifu", "...Very well. I accept it. Come and train whenever you like."),
         ("oogway", "And come sit with me when you have a question that running will not answer."),
         ("tigress", "He accepted you. I have seen him take years to accept a new chair."),
         ("flag", "shifu"), ("Your map now shows the Temple.", None)],
        after=["gym_open"])

    add_quest("viper", 4, "The missing student", "dojo", [
        ("A tiny ribbon end is caught on a drain grate.", [("Lift the grate", "strength", 3), ("Squeeze past it", "agility", 3)]),
        ("The tunnel forks. Something is sniffling.", [("Listen carefully", "wits", 3), ("Call out gently", "charm", 2)])],
        [("bg", "dojo"), ("viper", "One of my littles never got home after class. Come with me. Quickly.")],
        [("bg", "tunnel"), ("stage", "viper cub player"), ("cub", "I wanted to practice where nobody could laugh."),
         ("viper", "Oh, sweetheart. In my class, we laugh with you or not at all."),
         ("viper", "Thank you. I was calm for him. I wasn't calm at all.")],
        after=["viper"])

    add_quest("viper", 8, "The last recital", "dojo", [
        ("The music sticks right before her entrance.", [("Fix the player", "wits", 4), ("Clap out the beat yourself", "charm", 4)])],
        [("bg", "recital"), ("viper", "I stopped performing this one years ago. My father used to sit front row."),
         (P, "Then I'll sit front row.")],
        [("She moves like the ribbon is part of her. The whole room forgets to breathe.", None),
         ("viper", "I looked for you every turn. You were there every time.")],
        after=["viper"])

    add_quest("gazelle", 4, "Night watch", "concert", [
        ("Someone slips along the wall under her window.", [("Creep up behind him", "agility", 3), ("Cut off his way out", "wits", 3)])],
        [("bg", "dressing_room"), ("gazelle", "These letters know what I wore. What I ate. When I turned out the light."),
         ("gazelle", "Would you keep an eye out tonight? And if you see him... make him stop.")],
        [("bg", "street_night"), ("stage", "stalker player"), ("You switch on your light. The shape freezes.", None),
         ("stalker", "Okay, okay. You didn't see me. Right? We can both say you didn't."),
         ("stalker", "Or help me. Just get me one of her scarves. Who would know?"),
         (P, "I would. No."), (P, "Run home. If there's one more letter, I bring the police."),
         ("He drops the envelope and bolts.", None), ("bg", "dressing_room"), ("stage", "gazelle player"),
         ("gazelle", "He's gone? ...I think I'm going to sleep tonight. Stay until I do?")],
        need=[("night",)], after=["gazelle"])

    add_quest("gazelle", 8, "The secret show", "concert", [
        ("A passerby squints at her and reaches for a phone.", [("Distract them with a story", "charm", 5), ("Step into the shot", "agility", 4)])],
        [("bg", "street_night"), ("gazelle", "One song on a corner. A hat, a borrowed guitar, and no name.")],
        [("Nine strangers stop to listen. One drops a button in the hat.", None),
         ("gazelle", "A button! They liked the song, not me. You have no idea how that feels.")],
        after=["gazelle"])

    add_quest("kitty", 4, "Giving it back", "market", [
        ("The locket went to a fence who doesn't do returns.", [("Lift it from his case", "agility", 4), ("Talk him into it", "charm", 4)])],
        [("kitty", "I took a locket off an old woman once. I was hungry. It looked like silver."),
         ("kitty", "Turns out it held the only picture of her husband. I want to put it back. Help me?")],
        [("bg", "apartment"), ("stage", "widow kitty player"), ("widow", "That's him. Oh, that's him. I'd started to forget his chin."),
         ("kitty", "I'm the one who took it."), ("widow", "And you're the one who brought it home. Sit. I'll make tea."),
         ("kitty", "Don't look at me like that. My eyes are doing something.")],
        after=["kitty"])

    add_quest("kitty", 8, "Sent to collect", "market", [
        ("A blade flicks your way, more warning than attack.", [("Don't flinch", "strength", 5), ("Step aside", "agility", 6)]),
        ("He wants to know why he should walk away.", [("Point out she's been giving things back", "charm", 5), ("Find the hole in his contract", "wits", 6)])],
        [("bg", "docks"), ("stage", "puss kitty player"), ("puss", "Hello, Kitty. Someone is paying very well for an old debt."),
         ("kitty", "Of all the swords for hire. You."), ("puss", "I am the best. It would be an insult to send another.")],
        [("puss", "You return things now? And he helps you?"), ("kitty", "He does."),
         ("puss", "Then tell my client I could not find you. It will be my first failure. Very tragic."),
         ("kitty", "We'll talk about us some other day."), ("puss", "Some other day."),
         ("stage", "kitty player"), ("kitty", "Don't ask yet. I'll tell you when I can do it properly.")],
        after=["kitty"])

    add_quest("diane", 4, "The Crimson Paw memo", "cityhall", [
        ("The memo came from a printer inside the building.", [("Check the print logs", "wits", 4), ("Charm the night clerk", "charm", 4)]),
        ("The culprit makes for the shredder.", [("Get there first", "agility", 4), ("Hold the door", "strength", 4)])],
        [("bg", "office_night"), ("diane", "Someone sent me a draft headline. \"Mayor is the Crimson Paw.\""),
         (P, "Is it true?"), ("diane", "It was. I stopped. I'd like the chance to tell it my own way.")],
        [("stage", "aide diane player"), ("aide", "Ms. Bellwether said the city deserved to know."),
         ("diane", "Ms. Bellwether deserves very many things. Clean out your desk."),
         ("stage", "diane player"), ("diane", "You know the worst of it now, and you're still standing here.")],
        after=["diane"])

    add_quest("diane", 8, "The gala", "cityhall", [
        ("A donor steers her toward a side room to ask a favor.", [("Cut in for a dance", "charm", 6), ("Spot his hidden recorder", "wits", 6)])],
        [("bg", "ballroom"), ("diane", "Stay close tonight. In that collar, you almost look official.")],
        [("The donor leaves early, without his favor or his recording.", None),
         ("diane", "One dance. Not for the cameras. There are none behind this pillar, I checked.")],
        after=["diane"])

    add_quest("carmelita", 4, "Salsa night", "zpd", [
        ("The band speeds up.", [("Keep up on your feet", "agility", 3), ("Follow her lead with a grin", "charm", 3)])],
        [("bg", "dance_hall"), ("carmelita", "You bought this? ...It fits. Don't make that face."),
         ("carmelita", "Off duty. If you say \"inspector\" once, you dance alone.")],
        [("By the last song she's laughing, hair loose, and she hasn't checked the door once.", None),
         ("carmelita", "I haven't done that in years. Keep it between us.")],
        need=[("item", "salsa_dress")], after=["carmelita"])

    add_quest("carmelita", 8, "The one that got away", "zpd", [
        ("He's over the rooftops toward the station.", [("Jump the gap", "agility", 7), ("Take the fire escape shortcut", "wits", 7)]),
        ("Three night trains are about to leave.", [("Read the departure board", "wits", 6)]),
        ("The train leans hard into a bend.", [("Hold on", "strength", 6)])],
        [("bg", "night_rooftops"), ("carmelita", "Sly Cooper. My one open file. He's boarding the night train."),
         (P, "You know him?"), ("carmelita", "I loved him. He loved stealing more. Run.")],
        [("bg", "train_roof"), ("stage", "sly carmelita player"), ("sly", "Still chasing me, Carm?"),
         ("Her paw is inches from his collar when your feet go out from under you.", None),
         ("stage", "carmelita player"), ("She doesn't even look back at him. She catches you with both hands.", None),
         ("stage", "sly carmelita player"), ("sly", "Huh. You never let go of the case for me."),
         ("carmelita", "Get off my train, Cooper."), ("stage", "carmelita player"),
         ("carmelita", "Don't you ever scare me like that again. ...He can wait. You couldn't.")],
        after=["carmelita"])

    add_quest("roxy", 4, "The grand race", "pizzaplex", [
        ("Her tyre blows on lap two.", [("Change it fast", "strength", 4), ("Reroute her through the pit lane", "wits", 4)])],
        [("bg", "raceway"), ("roxy", "The grand trophy. Mine. I just need a pit crew. NOT that I need one.")],
        [("roxy", "WINNER! Did you see? Of course you saw."), ("roxy", "...Half of that was you. Tell anyone and I'll deny it.")],
        after=["pizzaplex"])

    add_quest("roxy", 8, "Solo night", "pizzaplex", [
        ("She won't look up from the floor.", [("Sit down beside her and wait", None, 0), ("Tell her what you actually like about her", "charm", 3)])],
        [("bg", "roxy_room"), ("Her solo starts in ten minutes. You find her in her room with the lights off.", None),
         ("roxy", "Go away. What if I'm not the best? What if I'm just loud?")],
        [("roxy", "You didn't tell me I'm the best."), (P, "You don't have to be, to go out there."),
         ("She takes a long breath, fixes her hair and holds out her hand.", None),
         ("roxy", "Walk me to the stage. Stand where I can see you.")],
        after=["pizzaplex"])

    add_quest("chica", 4, "A new supplier", "estate", [
        ("The job: slip into a rival's depot and copy their delivery ledger.", [("Climb in by the roof", "agility", 4), ("Time the guard's rounds", "wits", 4)]),
        ("A flashlight sweeps your way.", [("Freeze behind the flour sacks", None, 0), ("Bluff as the night baker", "charm", 4)])],
        [("bg", "estate"), ("stage", "mrbig chica player"), ("chica", "My pizza place says no more deliveries. NO MORE. This is an emergency!"),
         ("mrbig", "I know a distributor. First, a small errand. Quietly.")],
        [("bg", "estate"), ("mrbig", "Clean work. My cousin will deliver. Daily."),
         ("chica", "DAILY?! You did that for me? Nobody's ever broken in anywhere for my dinner!")],
        need=[("flag", "mrbig")], after=["pizzaplex"])

    add_quest("chica", 8, "Made for Chica", "pizzaplex", [],
        [("bg", "kitchen"), ("This one you make yourself. She has promised not to peek. She is peeking.", None)],
        [("chica", "You remembered all of it. The pepperoni. The extra everything."),
         ("chica", "It's going on the menu. It's called The [player_name]. I love it so much.")],
        after=["pizzaplex"], game="pizza_game")

    add_quest("willow", 4, "Short-staffed", "hospital", [],
        [("bg", "hospital"), ("willow", "Oh! You came. Two nurses are out and the charts are in a heap."),
         ("willow", "Could you match each file to its patient? Please and thank you!")],
        [("willow", "Every one! I might actually sit down tonight."), ("willow", "Stay and have bad coffee with me?")],
        after=["gym_open"], game="files_game")

    add_quest("willow", 8, "House call", "willow_home", [
        ("The soup is on the stove.", [("Follow the recipe", "wits", 3), ("Add love and hope", None, 0)])],
        [("bg", "willow_home"), ("willow", "I called in. I'm very, very sick. Cough. Could you come take care of me?")],
        [("You tuck the blanket around her and put on a film.", None),
         ("think", "willow", "I feel wonderful. I just wanted one night where somebody looks after me."),
         ("willow", "Cough. More soup, please. And the crackers. And you, over here."),
         ("think", "willow", "He believes me completely. I'm never telling him."),
         (P, "Better?"), ("willow", "So much better. It's a medical miracle.")],
        after=["gym_open"])

    add_quest("nyx", 4, "No means no", "bar", [
        ("A regular is telling the room she's playing hard to get. He heads behind the counter.", [("Watch her work", None, 0), ("Hold the door for her", "strength", 2)])],
        [("bg", "bar"), ("stage", "nyx patron player"), ("patron", "Come on, one kiss. You smiled at me Tuesday."),
         ("nyx", "I was thinking about closing time. No."), ("patron", "You don't mean that.")],
        [("Before he finishes the thought he's airborne, then outside.", None), ("stage", "nyx player"),
         ("nyx", "I don't need saving, darling. You stayed out of my way and looked ready anyway."),
         ("nyx", "That I like.")],
        after=["chase"])

    add_quest("nyx", 8, "Her night off", "bar", [
        ("She hands you the keys and tells you nothing.", [("Trust her and drive", None, 0)])],
        [("bg", "overlook"), ("nyx", "One night off a month. I don't share it. You're coming.")],
        [("nyx", "No counter, no crowd. Just me, and I decide what happens next."),
         ("nyx", "Next, you put your head here and tell me about your week. All of it.")],
        after=["chase"])

    add_quest("krystal", 4, "Back on her feet", "hospital", [
        ("She tries to stand and her leg gives.", [("Catch her and hold her steady", "strength", 4), ("Count the steps with her", "charm", 3), ("Stay beside her and wait", None, 0)])],
        [("bg", "hospital"), ("stage", "krystal willow player"), ("willow", "The leg's knit. Now she has to trust it, and she's very stubborn."),
         ("krystal", "I am sitting right here."), ("willow", "Yes, sweetheart. That's the problem.")],
        [("Ten steps to the window. She takes an eleventh just to prove something.", None),
         ("willow", "Discharged! I'm so proud I could cry. I'm going to, a little."),
         ("krystal", "There is a school here that practices with staves. I will rebuild my strength there."),
         ("Krystal is out of the hospital. Look for her at the dojo, and around town. Her ship still needs work.", None)],
        after=["krystal"])

    add_quest("krystal", 8, "Her ship", "hospital", [],
        [("bg", "crash_site"), ("stage", "krystal player"), ("The last panel is on. The engine turns over, and the whole ship hums.", None),
         (P, "It's yours. It'll take you anywhere you want."),
         ("She walks once around it with her paw on the hull, and doesn't climb in.", None)],
        [("krystal", "I thought that when she flew again, I would go. I had it all planned, those first weeks."),
         ("krystal", "You mended the one thing that could take me away from you. No one has ever given me such a gift."),
         ("krystal", "I want to stay. Not because I cannot leave. Because I can."),
         ("krystal", "I have been sleeping in your house like a guest. May I call it home?"), (P, "It already is."),
         ("She keeps the ship, and unpacks the last bag she had left in it.", None)],
        need=[("flag", "ship_hull"), ("flag", "ship_engine"), ("flag", "ship_computer"), ("flag", "mansion")], after=["krystal"])

    # Repairing Krystal's ship, once she is on her feet. They show under her in the journal.
    def add_repair(key, title, steps, intro, win, need):
        MISSIONS[key] = M(title, "hospital", 0, steps, need=need, after=["q_krystal_4"], major=True, sets=[key], intro=intro, win=win)
        MISSIONS[key].update({"quest": "krystal", "quest_level": 4})
        MISSION_MARKS[key] = "side"

    add_repair("ship_hull", "Ship repairs: the hull", [("The torn plate is heavier than it looks.", [("Lift it into place", "strength", 5), ("Rig a pulley", "wits", 5)])],
        "The ship still lies behind the hospital. Tigress looks at the torn plate and rolls her shoulders.",
        "The hull is whole again.", [("level", "tigress", 5)])
    add_repair("ship_engine", "Ship repairs: the engine", [("Nothing in Zootopia quite fits it.", [("Work out an adapter", "wits", 5), ("Force the fitting", "strength", 6)])],
        "You haul the new parts out to the crash site.",
        "The engine coughs, then purrs.", [("item", "engine_parts")])
    add_repair("ship_computer", "Ship repairs: the flight computer", [("The board is scorched and half the pins are bent.", [("Trace each circuit", "wits", 6), ("Solder with a steady paw", "agility", 6)])],
        "Kitty drops a suspiciously clean circuit board in your paw. 'Don't ask.'",
        "Every light on the console comes up green.", [("level", "kitty", 6)])

    add_quest("mal0", 4, "Who took the picture?", "pizzaplex", [
        ("The security monitors flicker one after another.", [("Match the time stamps", "wits", 4), ("Chase her from screen to screen", "agility", 4)])],
        [("bg", "pizzaplex"), ("Your phone buzzes: a picture of you, taken from inside the camera system.", None),
         ("stage", "roxy vanessa player"), ("vanessa", "There's nothing on these cameras."),
         ("roxy", "Then your cameras are blind. I told you. Tall, skull face, fantastic hair.")],
        [("Every screen settles on the same frame: her, one hand against the glass.", None), ("stage", "mal0 player"),
         ("mal0", "you came looking"), (P, "Why me?"), ("mal0", "you woke up with nobody. i was nobody too")],
        after=["mal0", "pizzaplex"])

    add_quest("mal0", 8, "A way through", "mansion", [
        ("Her hand presses the mirror from the other side. The glass bends.", [("Hold on and pull", "strength", 6), ("Talk to her so she doesn't lose her way", "charm", 6)])],
        [("bg", "mansion"), ("stage", "roxy mal0 player"), ("roxy", "I can see all of her, back past the wall. She's stuck about an arm's length in."),
         ("roxy", "And she's scared you're going to say no."), (P, "I'm saying yes."),
         ("roxy", "Then reach a little left. Your other left. THERE.")],
        [("The mirror goes soft as water. She steps out, ducks under the lamp and stands on your floor.", None),
         ("stage", "mal0 player"), ("mal0", "...hi."),
         ("It's the first time you've heard her. Her hand is warm, and much bigger than yours.", None)],
        after=["mal0"])

    # Characters are linked: each quest needs progress with someone else.
    # key: (who, level, why, a line in the quest's opening)
    LINKS = {
        "judy_backup": ("tigress", 3, "she teaches you a takedown", "Tigress's takedown is fresh in your arms."),
        "judy_team": ("tigress", 6, "she trains you for trouble like this", "You've been drilling with Tigress for exactly this."),
        "q_tigress_4": ("viper", 3, "she trained at the same hall", ("viper", "That scroll taught me too, you know.")),
        "q_tigress_8": ("viper", 6, "she'll back you both up with Shifu", ("viper", "I'll soften him up first. He can never say no to me.")),
        "q_viper_4": ("tigress", 3, "they trained together and search as a pair", ("tigress", "We learned to track together. You take the left. I will take the right.")),
        "q_viper_8": ("gazelle", 6, "she sings for the recital", ("gazelle", "Live music, just for you. No charge and no cameras.")),
        "q_gazelle_4": ("tigress", 3, "she teaches you to watch and wait", ("tigress", "Stay still. Let him think you are asleep. Then he is yours.")),
        "q_gazelle_8": ("kitty", 6, "she can slip her past the cameras", ("kitty", "Three cameras on that block, all looking the other way. You're welcome.")),
        "q_kitty_4": ("nyx", 3, "she knows the fence", ("nyx", "Your fence drinks at my bar. He's in the back booth, darling.")),
        "q_kitty_8": ("carmelita", 6, "she has a file on who hired him", ("carmelita", "I pulled the client's file. You did not get this from me.")),
        "q_diane_4": ("kitty", 3, "she gets you into the records", ("kitty", "The records room? Door's open. It wasn't a minute ago.")),
        "q_diane_8": ("carmelita", 6, "she runs security for the gala", ("carmelita", "I have every exit. You watch her.")),
        "q_carmelita_4": ("nyx", 3, "she teaches you to salsa", ("nyx", "Hips, darling. I didn't spend an evening on you for you to stand like that.")),
        "q_carmelita_8": ("kitty", 6, "she knows how a thief thinks", ("kitty", "He won't take the street. A good thief goes up. Head for the rooftops.")),
        "q_roxy_4": ("chica", 3, "she joins the pit crew", ("chica", "Pit crew reporting! I brought wrenches and pretzels!")),
        "q_roxy_8": ("gazelle", 6, "she knows about stage fright", ("gazelle", "I still shake before every show. Tell her that. Then stand where she can see you.")),
        "q_chica_8": ("roxy", 6, "she knows Chica's secret favorite", ("roxy", "Never skimp on the cheese. You didn't hear it from me.")),
        "q_willow_4": ("tigress", 3, "she helps lift the patients", ("tigress", "Point at whatever needs lifting.")),
        "q_willow_8": ("viper", 6, "she shares her soup recipe", ("viper", "My soup cures anything, sweetie. Even things people haven't really got.")),
        "q_nyx_4": ("judy", 3, "she has dealt with this regular before", ("judy", "That one again? I'm off duty, but I can stay in the corner.")),
        "q_krystal_4": ("willow", 4, "she is the nurse on the case", ("willow", "I wrote out her exercises. Then I wrote them out again, neater.")),
        "q_mal0_4": ("roxy", 5, "her eyes can see what cameras miss", ("roxy", "Good thing you know someone with the best eyes in the city.")),
        "q_mal0_8": ("roxy", 7, "she can see where Mal0 is behind the glass", ("roxy", "Good thing you brought me. Nobody else can see through that wall.")),
        "q_nyx_8": ("willow", 6, "she talks her into a night off", ("willow", "I told her she looked tired. She didn't even argue with me.")),
    }
    for key, (who, lvl, why, line) in LINKS.items():
        MISSIONS[key]["need"].append(("level", who, lvl))
        if isinstance(line, tuple):
            MISSIONS[key]["lines_in"] = MISSIONS[key]["lines_in"] + [line]
        else:
            MISSIONS[key]["intro"] = (MISSIONS[key]["intro"] + " " + line).strip()

# Plays a list of scripted lines.
label play_lines(lines):
    $ queue = list(lines)
    while queue:
        $ entry = queue.pop(0)
        if entry[0] == "bg":
            $ clear_stage()
            $ renpy.scene()
            $ renpy.show("bg " + entry[1])
        elif entry[0] == "stage":
            $ stage(*entry[1].split())
        elif entry[0] == "flag":
            $ set_flag(entry[1])
        elif entry[0] == "think":
            $ renpy.say(voice_of(entry[1]), "{i}(%s){/i}" % entry[2])
        elif entry[1] is None:
            $ renpy.say(None, entry[0])
        else:
            $ renpy.say(voice_of(entry[0]), entry[1])
    return
