# Replies to phone messages. Every message a character sends can be answered.
# Each step is (warm reply, her answer, other reply, her answer). Picking the warm
# one on the first step adds a little to the relationship. Longer chats have more steps.

default chats = {}          # (who, level): list of (your reply, her answer)

init python:
    CHATS = {
        "judy": {
            2: [("Tour first. The driver can wait an hour.", "An hour! I'll bring the map and the snacks.", "Let's catch him first.", "Ha. Spoken like a cop. Tour after, then.")],
            3: [("Noted. Carrots it is.", "You wrote that down, didn't you? ...Good.", "Subtle.", "I'm a very subtle bunny. Famously.")],
            4: [("I'll read every page. I've got your back.", "Knew you would. Bring coffee to the car.", "How sharp do you need me?", "Sharp enough to know where he runs before he does.")],
            5: [("I'll pick you up. What time?", "Early. Horribly early.", "No plan sounds like my kind of plan.", "Said the mammal with no memory. You're a natural."),
                ("Early is fine if it's you.", "Okay, that was smooth. I'm choosing to ignore how smooth.", "You owe me breakfast for this.", "Deal. There's a place by my building that does waffles.")],
            6: [("Then we find out why. Together.", "Together. I like how that sounds.", "Is it safe to poke at him?", "No. That's why I want you there.")],
            7: [("I'm not letting anything get near you.", "I know. I sleep better knowing it.", "Nobody else? Not even backup?", "Backup is fine. You're not backup.")],
            8: [("We started it. We finish it.", "Every time you say 'we' I get a little braver.", "Only if you promise to be careful.", "Careful-ish. You can check my work.")],
            9: [("Whatever it is, I'm with you.", "Thank you. I really needed to hear that tonight.", "Do you want to talk about Nick?", "Not by text. Just... stay close tomorrow.")],
        },
        "tigress": {
            2: [("I'll be at the gym. Show me.", "Good. Do not be late.", "It felt fine to me.", "It was not. I will demonstrate. Painfully.")],
            3: [("Dumplings it is. My treat.", "Acceptable. The pork ones.", "And if I forget?", "Then you will run laps until you remember.")],
            5: [("I'd like that. A quiet park.", "...Good.", "Not there yet? What's missing?", "Patience. Yours and mine."),
                ("I'll bring tea.", "You have been paying attention.", "We don't have to talk.", "That is the most considerate thing anyone has offered me.")],
            8: [("I'll be strong enough to hold you up.", "I believe you. That is new for me.", "You've never needed holding.", "I have never admitted it.")],
        },
        "viper": {
            2: [("Teach me, then. I'm yours to train.", "Oh, you'll regret saying that. Stretch first!", "I'm very teachable lying down.", "Cheeky. Up. Stretch.")],
            3: [("What colour do you like best?", "Soft pink, sweetie. You asked. That's lovely.", "What ribbon? I heard nothing.", "Mm-hm. Sure you didn't.")],
            5: [("Stretching right now.", "Liar. I love that you lie so badly.", "Nearly? What do I get when I'm there?", "Me, being very proud of you. Loudly."),
                ("I want you to be proud of me.", "I already am. Don't tell the cubs, they'll get jealous.", "Loudly is a threat.", "It's a promise.")],
            6: [("I'm on my way. Two scoops?", "Three. One is for sharing and I won't share it.", "You're cold-blooded. Ice cream?", "I suffer for my joys.")],
            8: [("I can't wait to see it.", "Then don't dawdle. It's something I don't show students.", "Is it another ribbon?", "You'll see. Wear something you can move in.")],
        },
        "gazelle": {
            2: [("Then there will be flowers.", "You're a treasure. No roses, everyone brings roses.", "Don't you get a hundred bouquets?", "From strangers. It's different.")],
            3: [("I'll work on it. For you.", "For me AND for you. You've got a good voice.", "I'm the quiet mysterious type.", "You're the mumbling type, honey.")],
            5: [("I know a table in the back. No windows.", "You already thought about it? I'm blushing.", "No cameras. What about disguises?", "I have a hat that fools absolutely no one."),
                ("Just you and me.", "I almost never hear that. Say it again at dinner.", "I'll be your lookout.", "You'll be my date. Look at me, not the door.")],
            7: [("I'll be on your arm and ready.", "Then I'm not nervous at all.", "What if they ask who I am?", "I'll say you're mine and let them panic.")],
        },
        "kitty": {
            2: [("I might have something shiny.", "Might. I like a mammal who negotiates.", "How DID you get this number?", "Your pocket. Your phone was very cooperative.")],
            3: [("Challenge accepted.", "Good. I'll go slow. The first time.", "Or you could wait for me.", "I don't wait. ...Much.")],
            5: [("Tonight. Streets, no destination.", "Look at you, learning.", "No destination? Or one you won't say?", "Both. Keep up and you'll find out."),
                ("I like walking with you.", "...That's it? No angle?", "Should I watch my wallet?", "Always. Not tonight.")],
            7: [("Stay because I want you to.", "Huh. That was the right thing. Annoying.", "I've got a very good joke.", "You've got a very bad joke. I'll stay for the face you make.")],
        },
        "diane": {
            2: [("I'll earn my appointment.", "See that you do. I have an opening. I made one.", "Is this an official summons?", "If it were, you'd have it on letterhead.")],
            3: [("I'll find you something you'd never pick yourself.", "Bold. I'm intrigued.", "What did you think of the ending?", "Predictable. The fox always gets caught in these.")],
            5: [("Show me an angle and I'll find two more.", "Careful. I might put you on the payroll.", "Don't you have advisors?", "I have people who agree with me. It isn't the same."),
                ("You can trust mine.", "I'm beginning to think I can. That's rare in this office.", "What's in it for me?", "My undivided attention. Currently very scarce.")],
            6: [("Name the night. I'll wear a collar that fits.", "Friday. I look forward to the collar.", "Tablecloths? Now I'm nervous.", "Use the outside fork first. You'll be fine.")],
            8: [("We'll stop them. Then it's your evening.", "Hold me to that. I never hold myself to it.", "Leave it to Carmelita.", "Carmelita could use help. Go and be it.")],
        },
        "carmelita": {
            2: [("Black coffee. Coming up.", "Good answer.", "What if I put sugar in it?", "Then you drink it and get me another.")],
            3: [("I'll redo them. Properly.", "Good. I'll check. I check everything.", "Sloppy? I call it style.", "I call it a rewrite. By morning.")],
            5: [("You shout, I'll hold the popcorn.", "Finally, a partner who knows his job.", "What makes him a bad inspector?", "He never calls for backup and he's always right. Nonsense."),
                ("I'll watch you more than the film.", "...Eyes on the screen. Some of the time.", "Do you always call for backup?", "Now that there's someone worth calling.")],
            7: [("I won't get left behind.", "I'd wait anyway. Don't spread that around.", "Can we take the stairs?", "No.")],
        },
        "roxy": {
            2: [("Your solo yesterday was the best part of the night.", "I KNOW. Say it again, slower.", "Compliments? About what?", "About ME. Honestly. Do some research.")],
            3: [("Consider it done. You'll shine.", "I already shine. But more is good.", "Didn't you just get repainted?", "Paint and fur are different departments.")],
            5: [("You're on. Loser buys tokens.", "Then start saving.", "I'll admire you whether you win or not.", "...You're not supposed to say it like you mean it."),
                ("I do mean it.", "Okay. Arcade. Don't be weird. Be early.", "Should I pretend I didn't?", "Don't you dare.")],
            6: [("Teach me your line through the corners.", "Stick close behind me. You'll love the view of my tail lights.", "I was letting you win.", "Ha! Rematch. Now.")],
        },
        "chica": {
            2: [("Send all the pizza pictures.", "YES. There are forty. Here they all come!", "Just pizza pictures?", "Also me holding pizza. Deluxe package!")],
            3: [("Party pizza, coming right up.", "You understand me completely!", "That's it? That's the message?", "It's a very big message.")],
            5: [("Extra sweet, just for you.", "Eee! I'm saving that one.", "How does one practice being sweet?", "Start with me! I'm very forgiving."),
                ("You make it easy.", "I dropped a tray. That's your fault.", "Do I get graded?", "A plus. Extra cheese.")],
            6: [("Yes. Sprinkles and everything.", "ALL the sprinkles!", "Can you even eat ice cream?", "I can enjoy it at great volume.")],
        },
        "willow": {
            2: [("I'll drop one by tonight.", "You're an angel. Two sugars, please.", "Are you sleeping at all?", "Some! In a chair! It counts a little.")],
            3: [("I'd love to. I'll bring the flashcards.", "You make bones of the paw sound fun.", "I'm not much of a student.", "Then you can be my patient. Hold very still.")],
            5: [("The park, after your shift.", "I'll change out of these shoes. Finally.", "Doctor's orders?", "Nurse's. We're the ones who mean it."),
                ("And I'll make sure you rest.", "Nobody ever says that to the nurse.", "Race you to the bench.", "No running! ...Fine. A little running.")],
            7: [("Lean on me whenever you like.", "I might. It's been a long month.", "Is this about the rhino?", "It is absolutely about the rhino.")],
        },
        "nyx": {
            2: [("Then I'll keep stammering.", "Good pup.", "I don't stammer.", "You did just now. In text. Impressive.")],
            3: [("Pleased and delivered. Tonight.", "Don't keep me waiting, darling.", "And if they're out of dark ones?", "Then you'll find another shop. You're resourceful for me.")],
            5: [("Your seats, your film. I'll follow.", "I know you will. That's why I asked.", "Do I get a say in the movie?", "You get a say in the snacks. Within reason."),
                ("I like it when you choose.", "Honest. I reward that.", "What if I fall asleep?", "On my shoulder. You'll be forgiven once.")],
            6: [("I'm listening now. Tell me.", "Not yet. But you've got the right face for it.", "What did I miss?", "That I like you. Keep up.")],
        },
        "krystal": {
            2: [("I'll bring a whole basket.", "Then I shall pretend to share.", "Willow doesn't feed you?", "She does. Soup. So much soup.")],
            3: [("Pick the book. I'll read it aloud.", "Read it in your head. I like that voice better.", "What do you hear at night?", "Worry, mostly. And one patient singing.")],
            5: [("There's a park. I'll take you.", "Green, and quiet, and you. Yes.", "Can your leg manage grass?", "My leg will do as it is told.")],
            7: [("You won't be. I'm on my way.", "Thank you. I could feel you say it.", "Do you want to talk about it?", "No. Only sit where I can hear you.")],
        },
        "mal0": {
            2: [("Thank you for the thought.", "you are not angry. ok. ok good", "That's a little creepy.", "sorry. i will knock. i do not have hands yet")],
            3: [("I see you. Hi.", "hi. hi. hi", "Where are you standing?", "where you were five seconds ago")],
            5: [("I'm looking. You look nice.", "nobody has said. saving this", "Which mirror?", "the big one. i fixed my hair. come see")],
            6: [("Meet me in every window.", "yes. i will not miss one", "People will think I'm vain.", "let them. look at me")],
            7: [("Keep trying. I'll hold it open.", "you want me on this side. say it again tomorrow", "What happens if you get through?", "i find out what your fur feels like")],
        },
    }

    def chat_step(who, lvl):
        return len(store.chats.get((who, lvl), []))

    def chat_open(who, lvl):
        return chat_step(who, lvl) < len(CHATS.get(who, {}).get(lvl, []))

    def chat_options(who, lvl):
        # (text, warm) pairs. The warm one is not always listed first.
        warm, a, other, b = CHATS[who][lvl][chat_step(who, lvl)]
        pair = [(warm, True), (other, False)]
        return pair[::-1] if (lvl + chat_step(who, lvl)) % 2 else pair

    def send_reply(who, lvl, warm):
        step = chat_step(who, lvl)
        mine, a, other, b = CHATS[who][lvl][step]
        store.chats[(who, lvl)] = store.chats.get((who, lvl), []) + [(mine, a) if warm else (other, b)]
        if warm and step == 0:
            add_points(who, 1)
        renpy.restart_interaction()

    def unanswered():
        return len([1 for day, who, text in store.messages for lvl, t in MESSAGES[who].items() if t == text and chat_open(who, lvl)])

    def message_level(who, text):
        return next(lvl for lvl, t in MESSAGES[who].items() if t == text)
