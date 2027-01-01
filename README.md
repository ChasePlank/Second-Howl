# Second Howl

A free, unofficial fan-made visual novel for adults (18+), built with Ren'Py. A male gray wolf with no memory starts a new life in Zootopia.

Not affiliated with or endorsed by Disney, DreamWorks or any other rights holder. All characters belong to their owners.

## Running it

1. Install the Ren'Py SDK from https://www.renpy.org.
2. Put this folder in your Ren'Py projects directory.
3. Select it in the launcher and press Launch Project.

## Chapter 1: Zootopia

- Main story: the charm mystery, from the starter chase to the jump through the portal
- Romance paths for ten characters, plus side characters and Judy's partner finale
- Stats, training, gifts, shop, phone, repeatable jobs, hospital and mansion
- Character jobs, phone message hints, seasonal events and family dinners

Chapter 2 (Hell), chapter 3 (Pizzaplex) and chapter 4 (digital circus) are not built yet. Pizzaplex content is switched off in `game/chapter3.rpy`.

## Where to edit

| File | What's in it |
| --- | --- |
| `game/data.rpy` | Characters, requirements, items, missions |
| `game/story.rpy` | Story events and finales |
| `game/judy.rpy` | Judy's arc and date lines |
| `game/cast_<name>.rpy` | Each character's scenes and date lines |
| `game/life.rpy` | Character jobs, phone messages, events, family dinner |
| `game/quests.rpy` | Personal quests |
| `game/intros.rpy` | First meetings, courier case, Tai Lung, raid backup |
| `game/minigames.rpy` | Patient files and pizza minigames |
| `game/replies.rpy` | Replies to phone messages |
| `game/slots.rpy` | Blank private slots |
| `game/stage.rpy` | Conversation display |
| `game/images.rpy` | Backdrops |

## Art files

Map icons are optional: `game/images/icon/<name>.png`, square. Mansion rooms use the backdrops `garden`, `training`, `kitchen`, `studio`, `study`, `rooftop`, `infirmary` and `lounge`. Events and dinner use `festival`, `snowfield`, `fairground`, `beach` and `diningroom`.

Backdrops never have characters in them.

## Relationship stages (main characters)

Levels 1 to 4 build up. Level 5 makes it official and unlocks dates. Level 6 is a light kiss and level 7 a full one. Levels 8, 9 and 10 each have a blank private slot.

Kiss and private scenes are full-screen pictures with no character sprites on top, only text: `game/images/scenes/<name>_6.png` through `_10.png`, 1280x720.

## Quest art

Backdrops: `temple`, `mountain_path`, `shrine`, `alley`, `tunnel`, `recital`, `dressing_room`, `street_night`, `docks`, `office_night`, `ballroom`, `dance_hall`, `night_rooftops`, `train_roof`, `raceway`, `roxy_room`, `willow_home`, `overlook`, `limo`, `portal_red`.

Characters in `game/images/char/`: `tai_lung`, `renzo`, `oogway`, `sly`, `puss`, `vox_arm`, `cub`, `widow`, `aide`, `patron`, `courier`. The stalker is drawn as a silhouette unless `stalker.png` is added.

Mal0 is SCP-1471 from the SCP Foundation wiki (CC BY-SA 3.0).
