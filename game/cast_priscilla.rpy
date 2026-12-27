# Priscilla is an NPC: no levels. She talks one word per click.

init python:
    def say_priscilla(what, **kwargs):
        voice = speaker("priscilla", "Priscilla")
        for word in what.split():
            renpy.say(voice, word, **kwargs)
