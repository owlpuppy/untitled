# untitled engine

import sys, os, errno, tomllib, time, re
from pathlib import Path
from .entities import ArtType, Artwork, Player, FixedLocation
from .actions import game_action
from .render import game_status, refresh_story
from .common import get_player_input, logger, CANCEL_REQUEST

# helper functions

def load_toml(file: str = '') -> dict:
    if file == '':
        raise ValueError("no file given to load")

    toml_path = Path(__file__).parent / f"{file}.toml"

    if not toml_path.is_file():
        raise FileNotFoundError(errno.ENOENT, os.strerror(errno.ENOENT), toml_path)

    with open(toml_path, "rb") as f:
        return tomllib.load(f)

# primary function

def start_game() -> None:
    story = load_toml("story")
    player = Player.start_playing()

    while True:
        player.update_mood()
        if player.is_overworked():
            player.lose("You went too long without sleep.")
        if player.won_by_value():
            player.win("Your body of work is of great value!")

        node = story[player.location]
        display_story, keep_playing = refresh_story(player, node)

        print("\033[H\033[J", end="")
        print(display_story)
        if keep_playing == False:
            break

        entered = get_player_input("Choose an option:")
        reply = None

        if entered in node["choices"]:
            chosen = node["choices"][entered]
            target = chosen.get("target")
            travel = chosen.get("travel")
            reply = game_action(player, chosen.get("action"), chosen.get("responses"))
            if target is not None:
                if target in story:
                    player.move(target)
                    match travel:
                        case "short":
                            player.add_time_awake(3, 9)
                        case "long":
                            player.add_time_awake(20, 35)
                        case _:
                            if travel is not None:
                                logger.error(f"{travel} used as option, not implemented")
                elif target == '<< prev >>':
                    player.back()
                else:
                    logger.error(f"{target} used as location, not implemented")
                    reply = "! missing location, move cancelled"
        else:
            match entered:
                case 'quit':
                    player.quit()
                case 'setup':
                    if player.location != FixedLocation.SETUP.location:
                        player.setup()
                    else:
                        reply = ">> already in setup <<"
                case None:
                    reply = CANCEL_REQUEST
                case _:
                  reply = ">> try again <<"

        if reply is not None:
            print(f"\n{reply}")
            time.sleep(player.settings.delay)
