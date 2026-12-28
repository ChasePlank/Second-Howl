# Two small games. Each returns True on success.

init python:
    # (name, how you know them)
    PATIENTS = [
        ("Mr. Horns", "A rhino. Sprained left ankle. Hates needles."),
        ("Mrs. Plume", "A peacock. Peanut allergy. Sore throat."),
        ("Little Pip", "A young otter. Fever. Carries a toy boat."),
        ("Old Tuck", "A tortoise. Back pain. Takes his tablets at night."),
    ]
    CHARTS = [
        ["Do not give nut snacks. Lozenges as needed.", "Temperature 39. Keep the toy boat within reach.",
         "Ice and wrap the ankle. Explain before any injection.", "Evening dose due. Extra pillow behind the shell."],
        ["Gargle twice daily. Read every food label.", "Fluids every hour. Parent is waiting outside.",
         "No weight on the left foot.", "Heat pad. Medication after dark."],
    ]
    ORDER = (1, 2, 0, 3)   # which patient each chart in a set belongs to

screen files_screen(chart, number, right):
    modal True
    frame:
        align (0.5, 0.3)
        xsize 900
        padding (30, 20)
        vbox:
            spacing 14
            text "Chart %d of 4     Matched so far: %d" % (number, right)
            frame:
                xfill True
                padding (20, 14)
                text chart
            text "Whose is it?" size 20
            for i, (name, about) in enumerate(PATIENTS):
                textbutton "%s: %s" % (name, about):
                    text_size 20
                    action Return(i)

label files_game:
    $ charts = renpy.random.choice(CHARTS)
    $ order = list(zip(charts, ORDER))
    $ renpy.random.shuffle(order)
    $ number = 0
    $ right = 0
    while number < 4:
        $ chart, owner = order[number]
        call screen files_screen(chart, number + 1, right)
        if _return == owner:
            $ right += 1
        $ number += 1
    if right >= 3:
        return True
    willow "Oh dear, a couple of these are swapped. Let's try again another time."
    return False

init python:
    # (question, [(choice, correct)])
    PIZZA = [
        ("Start with the size.", [("Party size", True), ("Personal size", False), ("One elegant slice", False)]),
        ("Cheese?", [("Extra, then extra", True), ("A light sprinkle", False), ("None, it's healthier", False)]),
        ("Main topping? Think about what she said after kissing you.", [("Anchovies", False), ("Pepperoni", True), ("Plain lettuce", False)]),
        ("A finishing touch?", [("Everything left in the fridge, with sprinkles of joy", True), ("One basil leaf", False), ("Nothing at all", False)]),
    ]

label pizza_game:
    $ step = 0
    $ right = 0
    while step < len(PIZZA):
        $ question, answers = PIZZA[step]
        $ good = renpy.display_menu([(question, None)] + answers)
        if good:
            $ right += 1
        $ step += 1
    if right >= 3:
        return True
    chica "It's... very nice! Can we try again? I believe in you and also I'm still hungry."
    return False
