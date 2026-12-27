# Second Howl

A free, unofficial fan-made visual novel for adults (18+), built with Ren'Py. A wolf with no memory starts a new life in Zootopia.

Not affiliated with or endorsed by Disney, DreamWorks or any other rights holder. All characters belong to their owners.

## Running it

1. Install the Ren'Py SDK from https://www.renpy.org.
2. Put this folder in your Ren'Py projects directory.
3. Select it in the launcher and press Launch Project.

## Chapter 1: Zootopia

- Main story: the charm mystery, from the starter chase to the warehouse door
- Romance paths for nine characters, plus side characters and Judy's partner finale
- Mega Pizzaplex side mission
- Stats, training, gifts, shop, phone, repeatable jobs, hospital and mansion

Chapter 2 (Hell) is not built yet.

## Where to edit

| File | What's in it |
| --- | --- |
| `game/data.rpy` | Characters, requirements, items, missions |
| `game/story.rpy` | Story events and finales |
| `game/judy.rpy` | Judy's arc and date lines |
| `game/cast_<name>.rpy` | Each character's scenes and date lines |
| `game/slots.rpy` | Blank private slots |
| `game/stage.rpy` | Conversation display |
| `game/images.rpy` | Backdrops |

## Art files

Map icons are optional: `game/images/icon/<name>.png`, square. Mansion rooms use the backdrops `garden`, `training`, `kitchen`, `studio`, `study`, `rooftop`, `infirmary` and `lounge`.

## Relationship stages (main characters)

Levels 1 to 4 build up. Level 5 makes it official and unlocks dates. Level 6 is a light kiss and level 7 a full one. Levels 8, 9 and 10 each have a blank private slot, with optional art at `game/images/scenes/<name>_8.png`, `_9.png` and `_10.png`.
