# Jobs with each main, phone messages, special events and family dinner

default messages = []          # (day, who, text), newest first
default jobbed = {}
default dinner_day = 0
default next_event_day = 7
default event_count = 0
default events_seen = set()

init python:
    MAINS = ["judy", "tigress", "viper", "gazelle", "kitty", "diane", "carmelita", "roxy", "chica", "willow", "nyx", "krystal", "mal0"]

    # who: (job, stat, needed, pay, [(narration, her line), ...])
    JOBS = {
        "judy": ("Walk the beat", "wits", 2, 45, [("You and Judy work your way down a busy block.", "Three lost tourists and one runaway melon. Good shift."),
                                                  ("She lets you take the lead on a fender bender.", "You listened to both of them first. Who taught you that? Oh. Me.")]),
        "tigress": ("Spar", "strength", 3, 40, [("She puts you on the mat four times. You put her there once.", "Once is more than last week."),
                                                ("You hold the pads while she works.", "You did not flinch. Good.")]),
        "viper": ("Help teach class", "agility", 3, 40, [("Six cubs, one ribbon and no order at all.", "You're a natural, sweetie. They only bit you twice."),
                                                         ("You demonstrate a roll. It mostly works.", "Lovely! Now do it on purpose.")]),
        "gazelle": ("Run sound check", "charm", 3, 70, [("You stand in the back row and call out the levels.", "Tell me the truth. Too much echo?"),
                                                        ("You keep the crew laughing through a long rehearsal.", "They actually like coming in now. That's your fault.")]),
        "kitty": ("Test a security system", "agility", 4, 75, [("A shop owner pays you both to break in politely.", "Twelve seconds. You're getting quieter."),
                                                               ("She picks the lock while you watch the street.", "A good lookout is hard to find. Don't let it go to your head.")]),
        "diane": ("Assist at city hall", "charm", 4, 75, [("You get a feuding committee to agree on a bench.", "You did in an hour what took them a season."),
                                                          ("You sort her papers and catch a forged signature.", "Sharp eyes. I'd have had to hire a thief to spot that.")]),
        "carmelita": ("Work a cold case", "wits", 4, 70, [("The two of you pin string across an entire wall.", "There. The gap in the timeline. You saw it too?"),
                                                          ("You go through old witness statements over coffee.", "You read every page. Nobody reads every page.")]),
        "roxy": ("Practice on the raceway", "agility", 4, 60, [("You run laps until the lights flicker.", "Almost kept up. Almost!"),
                                                               ("You time her solos and give notes.", "Fine, the second one was better. Don't get used to being right.")]),
        "chica": ("Cook for Chica", "strength", 2, 50, [("You knead and bake while she cheers from the counter.", "You made that? For me? I'm naming a slice after you."),
                                                       ("You haul flour and fill a tray. She 'tests' half of it.", "Quality control! You passed!")]),
        "willow": ("Help on the night ward", "wits", 2, 45, [("You fold blankets and keep a scared patient talking.", "He fell asleep. You have a kind voice, you know that?"),
                                                             ("You restock the cabinets while she checks charts.", "Every label facing front. Oh, you're wonderful.")]),
        "krystal": ("Practice staff forms", "agility", 3, 50, [("She knows where you'll step before you do. You try not thinking.", "Better! For a moment your mind was beautifully empty."),
                                                              ("You hold the target while she spins the staff.", "You did not even blink. You trust me.")]),
        "nyx": ("Tend the bar", "charm", 3, 55, [("You pour, mostly into the glass. Nyx watches from the corner.", "Keep smiling like that and they'll tip. I'll allow it."),
                                                 ("A rowdy table gets loud. You talk them down.", "Handled. I was almost disappointed. I like throwing them out.")]),
    }

    # who: {level reached: message}. Each one hints at what she likes or needs next.
    MESSAGES = {
        "judy": {2: "Hi! It's Judy. That driver won't find himself, and I still owe you a proper city tour.",
                 3: "If you're ever at the market, I can't walk past a bundle of carrots. Just saying.",
                 4: "Stakeout coming up. Brush up at the case files first? I need you sharp.",
                 5: "I love just walking the city with you. No plan. Also, come get me some morning.",
                 6: "Mr. Big's people are upset about something. That case could open doors for us.",
                 7: "Warehouse district next. I want you covering me, nobody else.",
                 8: "That museum business isn't finished. See it through with me?",
                 9: "Nick's been strange. Whatever's coming, I need to face it with you."},
        "tigress": {2: "This is Tigress. Your stance is weak. Train your strength.",
                    3: "Dumplings are acceptable after training. I am not asking.",
                    5: "Stronger. You are not there yet. If you wish to take me somewhere, a park is quiet.",
                    8: "One more step in your strength. I want a partner who can truly hold me."},
        "viper": {2: "Viper here! Work on that agility, sweetie. I can't teach a statue.",
                  3: "Saw the prettiest silk ribbon today. Hint, hint.",
                  5: "Faster! You're nearly there. Keep stretching.",
                  6: "It's so warm out. Somebody should take me for ice cream.",
                  8: "One last push on that agility and I'll show you something special."},
        "gazelle": {2: "It's Gazelle. Fresh flowers in a dressing room make any night better.",
                    3: "You're sweet, but speak up! A little more charm and you'll own any room.",
                    5: "Dinner somewhere quiet? A real table, no cameras.",
                    7: "The next party is all press. Polish that charm for me."},
        "kitty": {2: "Don't ask how I got this number. Shiny things are nice.",
                  3: "If you want to follow where I go, get quicker.",
                  5: "Walk with me some night. Just streets, no destination.",
                  7: "Quick isn't enough. Say something that makes me stay."},
        "diane": {2: "Mayor Foxington. A candidate for my time should be able to charm a room.",
                  3: "I've finished my book. A thoughtful replacement would not go unnoticed.",
                  5: "I need someone who sees the angles. Sharpen those wits.",
                  6: "I'm free for dinner, the good sort with tablecloths.",
                  8: "That collector must be stopped before I can think of anything else."},
        "carmelita": {2: "Carmelita. Coffee. Black. I'm not saying it twice.",
                      3: "Your reports are sloppy. Use your wits and read the files.",
                      5: "A movie with a bad inspector in it. I want to shout at him with you.",
                      7: "My next chase is over rooftops. Be agile or be left behind."},
        "roxy": {2: "It's Roxy. Obviously. Work on your compliments. A lot more charm.",
                 3: "My fur deserves a proper grooming kit. Just a thought!",
                 5: "Arcade. You and me. I'm going to win and you're going to admire it.",
                 6: "You're slow on the track. Fix that."},
        "chica": {2: "Chica here! You got a phone! Now I can send you pizza pictures!",
                  3: "Party pizza. That's the whole message.",
                  5: "Practice being sweet! Extra charm, extra cheese!",
                  6: "Ice cream after the show? Say yes!"},
        "willow": {2: "It's Willow! A good coffee gets me through the night shift.",
                   3: "I've been studying. Would you study with me? Sharpen those wits.",
                   5: "I need fresh air. A walk in the park would be perfect.",
                   7: "Some of my patients are heavy to lift. I could use a strong pair of arms."},
        "nyx": {2: "Nyx. You're cute when you stammer. Practice your charm so I can enjoy it less.",
                3: "Cherries, darling. The dark ones. Bring them and look pleased about it.",
                5: "Take me to an old movie. I'll choose the seats.",
                6: "You miss things people say. Sharpen those wits before I tell you more."},
    }

    MESSAGES["krystal"] = {2: "It's Krystal. Willow lent me this device. The fruit here is wonderful, when I can get it.",
                           3: "I hear the whole ward at night. A clever mind nearby would quiet them. Read with me?",
                           5: "I have walked nowhere but a hallway for weeks. Is there somewhere with grass?",
                           7: "I dreamed of Cerinia. I would like not to be alone tonight."}
    MESSAGES["mal0"] = {2: "[image: you, asleep on the new sofa] you forgot the blanket",
                        3: "[image: your front hall, a tall shape by the stairs] do you see me",
                        5: "[image: the hall mirror] look in the glass",
                        6: "walk with me tonight. i'll be in the windows",
                        7: "i can almost feel the door handle"}

    def voice_of(who):
        return slow_speaker(who, person(who)) if who in ("flash", "priscilla") else speaker(who, person(who))

    def deliver_message(who, lvl):
        text = MESSAGES.get(who, {}).get(lvl)
        if text:
            store.messages.insert(0, (store.day, who, text))
            return True
        return False

    def job_ready(who, place):
        # Jobs happen where they work. Krystal's is staff practice at the dojo.
        work = "dojo" if who == "krystal" else CHARS[who]["place"]
        return (who in JOBS and place == work and who in present(place)
                and level(who) >= 2 and store.jobbed.get(who) != store.day)

    def dinner_guests():
        return [w for w in MAINS if lives_at_mansion(w)]

    def dinner_ready():
        return len(dinner_guests()) >= 3 and store.slot >= 2 and store.dinner_day != store.day

    def event_companions():
        return [w for w in MAINS if w in store.met and CHARS[w]["flag"] in store.flags
                and (w != "mal0" or "q_mal0_8" in store.flags)]

label do_job(who):
    $ title, stat, needed, pay, scenes = JOBS[who]
    $ jobbed[who] = day
    scene expression "bg " + home_of(who)
    if renpy.random.randint(1, 100) <= success_chance(stat, needed):
        $ narration, line = renpy.random.choice(scenes)
        $ voice = voice_of(who)
        "[narration]"
        $ stage(who, "player")
        $ renpy.say(voice, line)
        $ clear_stage()
        $ money += pay
        "You earn $[pay]."
        $ add_points(who, 1)
    else:
        "It doesn't go well today. More [stat] would help."
    $ pass_time(1)
    return

# Special events. The first showing of each pulls you in. Repeats ask first.
init python:
    # key: (name, backdrop, opening line)
    EVENTS = [
        ("lantern", "Lantern Festival", "festival", "Paper lanterns fill the sky over the whole city. There is no staying home tonight."),
        ("snow", "Tundratown Snow Day", "snowfield", "A train-full of neighbors sweeps you off to Tundratown before you can argue."),
        ("fair", "Harvest Fair", "fairground", "The Harvest Fair takes over every road out of your door."),
        ("beach", "Sahara Square Beach Day", "beach", "It is far too hot to be anywhere but the beach, and somebody has your towel."),
    ]
    EVENT_LINES = {
        "judy": {"lantern": "We did this with fireflies back home. I like this better.", "snow": "Snowball rules: there are none. Run!", "fair": "I can judge a carrot stand from fifty paces.", "beach": "I packed a schedule. Fine, take it away from me."},
        "tigress": {"lantern": "I will release one. Do not ask what I wished.", "snow": "Your snow fort has no discipline. I will fix it.", "fair": "The strength game is rigged. I will win it regardless.", "beach": "I am relaxing. This is my relaxed face."},
        "viper": {"lantern": "Oh, look at all of them! Hold me up higher, sweetie.", "snow": "Cold blood! You're my scarf today.", "fair": "I could loop every ring toss in one go.", "beach": "Warm sand. I may never get up."},
        "gazelle": {"lantern": "In a crowd this size, nobody is looking at me. It's lovely.", "snow": "I haven't built a snow animal since I was little.", "fair": "Funnel cake, before my manager sees.", "beach": "Big hat, big glasses. Call me anything but Gazelle."},
        "kitty": {"lantern": "All those little lights and nobody guarding their pockets. Relax, I'm off duty.", "snow": "My boots are wet. You owe me boots.", "fair": "I'll win you that bear honestly. Watch how strange it looks.", "beach": "I don't do water. I do shade, and you."},
        "diane": {"lantern": "I'm supposed to give a speech. Let's be briefly impossible to find.", "snow": "I have excellent aim. Don't tell the press.", "fair": "I'm judging pies. I'll need a very honest assistant.", "beach": "No memos until sunset. Confiscate my phone."},
        "carmelita": {"lantern": "Crowds, open flames... I'm not working. I'm not.", "snow": "You hit me first. That's assault on an inspector.", "fair": "That vendor's scale is off. ...Later. I'll deal with it later.", "beach": "One hour of doing nothing. Time me."},
        "roxy": {"lantern": "Which lantern looks most like me? Choose carefully.", "snow": "Snow in the joints is not glamorous!", "fair": "Photo booth. Six strips. No arguments.", "beach": "Waterproof paint. Mostly. Stay close."},
        "chica": {"lantern": "Do they serve food under the lanterns? They do!", "snow": "There's a pizza shape in the snow. I licked it. Don't.", "fair": "I'm entering the pie contest as a judge AND a fan.", "beach": "Sandwiches! Emphasis on the sand, sadly."},
        "willow": {"lantern": "I wished for a quiet ward and a happy you.", "snow": "Mittens on, both of you. I mean both mittens.", "fair": "I brought bandages. And tickets! Mostly tickets.", "beach": "Sunscreen first. Hold still, please."},
        "nyx": {"lantern": "Pretty. Now stand here, where the light is good on you.", "snow": "I'm cold. You'll be fixing that. Arm, please.", "fair": "Win me something large. You'll carry it.", "beach": "You may bring me a drink. With the little umbrella."},
    }
    EVENT_LINES["krystal"] = {"lantern": "On Cerinia we sent lights up for those we missed. Hold this one with me.", "snow": "I can hear where you're aiming. You will not hit me.", "fair": "I promise not to read the guessing-game man's mind. Twice.", "beach": "Sun, sand and nobody chasing me. I could stay."}
    EVENT_LINES["mal0"] = {"lantern": "so many lights. i only took a picture of one thing", "snow": "footprints. look. those are mine", "fair": "photo booth. this time we're both in it", "beach": "warm. i didn't know what warm was"}

label special_event:
    $ key, event_name, backdrop, opening = EVENTS[event_count % len(EVENTS)]
    $ next_event_day = day + 10
    $ event_count += 1
    scene expression "bg " + backdrop
    if key in events_seen:
        $ going = renpy.display_menu([("%s is back. Are you going?" % event_name, None), ("Go", True), ("Not this time", False)])
        if not going:
            return
    else:
        "[opening]"
    $ events_seen.add(key)
    $ who = renpy.display_menu([("Who do you bring to the %s?" % event_name, None)] + [(CHARS[w]["name"], w) for w in event_companions()])
    $ voice = voice_of(who)
    $ line = EVENT_LINES[who][key]
    $ companion = CHARS[who]["name"]
    $ stage(who, "player")
    $ renpy.say(voice, line)
    "You and [companion] stay until the last lights go out."
    $ clear_stage()
    $ pass_time(1)
    $ add_points(who, 6)
    return

# Family dinner: everyone who lives at the mansion, shown side by side.
init python:
    DINNER_LINES = {
        "judy": ["Okay, everyone say one good thing about today. I'll start!", "Somebody else has to do dishes. I have the chart right here."],
        "tigress": ["The rice is correct.", "I will sit here. Near the door. Habit."],
        "viper": ["Has everyone had enough? You, more. Eat.", "No sulking at the table, sweeties."],
        "gazelle": ["Nobody has asked me for a photo in an hour. Heaven.", "I'll sing for seconds."],
        "kitty": ["Check your pockets. Kidding. Mostly.", "I saved the best chair. For me."],
        "diane": ["I move that dessert be served first. All in favor?", "No city business tonight. Ask me Monday."],
        "carmelita": ["Who moved my holster? It was right there.", "This is good. Don't make me say it twice."],
        "roxy": ["So who cooked? Because I set the table beautifully.", "Look at me when I'm telling a story."],
        "chica": ["Please tell me there's extra. Of the extra!", "Is anyone going to finish that?"],
        "willow": ["Everybody drink some water, please.", "I love this. Everyone home and nobody hurt."],
        "nyx": ["I'm pouring. You'll have what I give you.", "Look at this table. You've been busy, darling."],
    }
    DINNER_LINES["krystal"] = ["Someone is thinking about seconds. Several someones.", "A full table. I had forgotten the sound."]
    DINNER_LINES["mal0"] = ["i have a chair", "[[She takes a picture of the whole table and looks at it for a long time.]"]
    # (first, her line, second, her reply): used when both are at the table.
    DINNER_PAIRS = [
        ("judy", "I still can't believe I'm passing you the salt.", "gazelle", "Believe it. And pass it back."),
        ("tigress", "Your tail is in my bowl.", "viper", "My tail is keeping your bowl company."),
        ("carmelita", "I know that look. What did you take?", "kitty", "Only your dinner roll. Arrest me."),
        ("roxy", "Tell them I'm the best dancer here.", "chica", "You're the best dancer here who isn't me!"),
        ("willow", "Could you take it easy on him tonight? He's still bruised.", "nyx", "I'll be gentle, honey. Since you asked so nicely."),
        ("diane", "Officer, I assume off-duty means off the record?", "judy", "Depends what you say, Mayor."),
        ("krystal", "You worried about me all shift. I could hear it.", "willow", "Then eat your greens and I'll think about something else."),
        ("kitty", "Stop appearing behind my chair.", "mal0", "you stop taking forks"),
    ]

label family_dinner:
    $ dinner_day = day
    scene bg diningroom
    $ guests = dinner_guests()
    $ stage(*(guests + ["player"]))
    "Everyone finds a seat. It takes a while."
    $ pairs = [p for p in DINNER_PAIRS if p[0] in guests and p[2] in guests]
    if pairs:
        $ a, a_line, b, b_line = renpy.random.choice(pairs)
        $ renpy.say(voice_of(a), a_line)
        $ renpy.say(voice_of(b), b_line)
    $ speakers = renpy.random.sample(guests, min(5, len(guests)))
    while speakers:
        $ who = speakers.pop(0)
        $ renpy.say(voice_of(who), renpy.random.choice(DINNER_LINES[who]))
    "By the time the plates are cleared, nobody wants to get up."
    $ clear_stage()
    $ pass_time(1)
    return
