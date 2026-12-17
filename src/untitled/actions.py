# untitled actions

import random, re
from enum import Enum, StrEnum
from .entities import ArtType, FixedLocation, PlayerMood, Artwork, ConfigSettings, PlayerLocation, PlayerStats, Player
from .common import get_player_input, get_player_input_as_int, logger, CANCEL_REQUEST

class GameAction(StrEnum):
    DRINK_COFFEE = 'drink_coffee'
    CREATE = 'create'
    NAP = "nap",
    DELETE_WORK = 'delete_work'
    REWORK_WORK = 'rework_work'
    SELL_WORK = 'sell_work'
    SET_WIDTH = 'set_width'
    SET_DELAY = 'set_delay'

# helper functions

def get_response(responses: dict | None, response_type: str) -> str | tuple[str, str]:
    response = responses.get(response_type) if isinstance(responses, dict) else None

    if response is None:
       response = response_type
       logger.error(f"responses are missing, used type")

    match response_type:
        case "success" | "caution" | "fail":
            return  random.choice(response) if isinstance(response, list) else response
        case "error":
            return f'>> {random.choice(response)} <<' if isinstance(response, list) else f'>> {response} <<'
        case "lose":
            if isinstance(response, list):
                if len(response) == 2:
                   return tuple(response)
                logger.error('lose response must have exactly 2 values, used type for both')
            return (response, response)
        case _:
            # used in code, should raise an error
            logger.error(f"{response_type} is not a valid response type")
            raise ValueError(f"{response_type} is not a valid response type")

# main functions

def game_action(player: Player, action: str | None, responses: dict | None) -> str | None:
    if action == None:
        return None

    match action:
        case GameAction.DRINK_COFFEE.value:
            # random fail
            if random.random() < 0.01:
                return get_response(responses, "fail")
            # drink coffee
            player.stats.add_energy(5, 19)
            player.stats.add_time_awake(1, 5)

            if player.is_chill():
                return get_response(responses, "success")

            if player.is_wired():
                return get_response(responses, "caution")

            response, status = get_response(responses, "lose")
            player.lose(status)
            return response

        case GameAction.CREATE.value:
            player.stats.use_energy(5, 20)
            player.stats.add_time_awake(30, 69)

            if player.is_drained():
                response, status = responses["lose"]
                player.lose(status)
                return response

            if random.random() < player.stats.mood.chance:
                return get_response(responses, "fail")

            player.create()
            # used all your energy
            if random.random() < 0.005:
                player.stats.energy = 0;
                response = get_response(responses, "caution")
                return response.replace("<< artwork title >>", player.works[-1].title)
            # regular response
            response = get_response(responses, "success")
            response = response.replace("<< artwork title >>", player.works[-1].title)
            response = response.replace("<< player mood >>", player.stats.mood.value)
            return response

        case GameAction.NAP.value:
            # not tired, no sleep
            if not player.is_tired():
                return get_response(responses, "error")
            # 5% failure chance to sleep
            if random.random() < 0.05:
                player.stats.add_time_awake(3, 9)
                return get_response(responses, "fail")
            # nap
            player.stats.time_awake = 0
            player.stats.raise_mood()
            player.stats.add_energy(10, 19)
            player.update_tired_weight(4, 69)

            if player.is_chill():
                return get_response(responses, "success")

            if player.is_wired():
                return get_response(responses, "caution")

            response, status = get_response(responses, "lose")
            player.lose(status)
            return response

        case GameAction.DELETE_WORK.value:
            if not player.works:
                return get_response(responses, "error")

            entered = get_player_input_as_int("Which one?")

            if entered is None:
                return CANCEL_REQUEST
            if entered is False:
                return get_response(responses, "error")

            index = entered - 1
            # isn't a work
            if not (0 <= index < len(player.works)):
                return get_response(responses, "error")
            # random loss
            if random.random() < 0.001:
                response, status = get_response(responses, "lose")
                player.lose(status)
                return response
            # random fail
            if random.random() < 0.01:
                player.stats.add_time_awake(2, 5)
                return get_response(responses, "fail")
            # removal action
            player.stats.add_time_awake(3, 7)
            del player.works[index]
            # mistake trap
            if player.is_very_tired() or player.is_grumpy():
                works_remaining = len(player.works)
                if random.random() < 0.05 and works_remaining > 0:
                    mistake = random.randint(0, works_remaining -1) if works_remaining > 1 else 0
                    del player.works[mistake]
                    return get_response(responses, "caution")
            return get_response(responses, "success")

        case GameAction.REWORK_WORK.value:
            if not player.works:
                return get_response(responses, "error")

            entered = get_player_input_as_int("Which one?")

            if entered is None:
                return CANCEL_REQUEST
            if entered is False:
                return get_response(responses, "error")

            index = entered - 1

            if not (0 <= index < len(player.works)):
                return get_response(responses, "error")

            player.stats.use_energy(5, 10)
            player.stats.add_time_awake(15, 42)
            to_edit = player.works[index]
            liked_index = player.stats.mood_list.index(to_edit.liked)
            # too much energy used
            if player.is_drained():
                response, status = responses["lose"]
                player.lose(status)
                return response
            # random failure
            if random.random() < 0.05:
               return get_response(responses, "fail")
            # going to rework based on mood

            # this makes even more sense I promise
            to_edit.liked = player.stats.mood_list[liked_index - (1 if bad else -1)] if ((liked_index > 0) if (bad := (random.random() < player.stats.mood.chance)) else (liked_index < (len(player.stats.mood_list) - 1))) else player.stats.mood_list[(0 if bad else -1)]
            new_min, new_max = (to_edit.min_value, to_edit.value - 1) if (to_edit.is_liked() if bad else (not to_edit.is_liked())) else (to_edit.value + 1, to_edit.max_value - (player.stats.mood.weight if bad else player.stats.mood.weight * -1))
            to_edit.value = random.randint(new_min, new_max) if new_min < new_max else new_min
            return get_response(responses, "caution") if bad else get_response(responses, "success")

        case GameAction.SELL_WORK.value:
            if not player.works:
                return get_response(responses, "error")

            entered = get_player_input_as_int("Which one?")

            if entered is None:
                return CANCEL_REQUEST
            if entered is False:
                return get_response(responses, "error")

            index = entered - 1

            if not (0 <= index < len(player.works)):
                return get_response(responses, "error")

            player.stats.use_energy(3, 10)
            player.stats.add_time_awake(10, 19)

            if player.is_drained():
                response, status = responses["lose"]
                player.lose(status)
                return response

            if random.random() < 0.25:
                return get_response(responses, "fail")

            work_value = player.works[index].value

            if random.random() < player.stats.mood.chance:
                sold_for = (sold_for * player.stats.mood.chance) // 1
                response = get_response(responses, "caution")
            else:
                sold_for = work_value
                response = get_response(responses, "success")
            player.sell(index, sold_for)
            return response.replace("<< sale_amount >>", str(sold_for))

        case GameAction.SET_WIDTH.value:
            player.settings.set_width()

        case GameAction.SET_DELAY.value:
            player.settings.set_delay()

        case _:
            raise ValueError(f"{action} is not defined")
