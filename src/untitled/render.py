# untitled render

from .entities import ArtType, FixedLocation, PlayerMood, Artwork, ConfigSettings, PlayerLocation, PlayerStats, Player

# helper functions

def get_data_by_type(player: Player, data_type: str) -> str:
    return_data = ''
    match data_type:
        case 'catalog':
            if player.works:
                return_data += '\n----- start catalog\n'
                return_data += '\n'.join(f"{i+1}. {work}" for i, work in enumerate(player.works))
                return_data += '\n----- end catalog\n'
            else:
                return_data += "\n>> no finished works found <<\n"
        case 'sold':
            if player.sold_works:
                return_data += '\n----- start sold catalog\n'
                return_data += '\n'.join(f"{i+1}. {work[0]}, sold for: {work[1]}" for i, work in enumerate(player.sold_works))
                return_data += '\n----- end sold catalog\n'
            else:
                return_data += "\n>> no sold works found <<\n"
        case _:
            raise ValueError(f'{type} not recognized')

    return return_data

# main functions

def game_status(player: Player, node: dict) -> str:
    status_response = ''

    status_text, status_type = node.get('status', {}).get('text'), node.get('status', {}).get('type')

    if status_type is not None:
        match status_type:
            case 'game_stats':
                energy = f'[Energy: {player.stats.energy}/{player.stats.max_energy}]'
                evilcoin = f'[Evilcoin: {player.evilcoin}]'
                mood = f'[Mood: {player.stats.mood.value}]'
                awake_hours, awake_minutes = divmod(player.stats.time_awake, 60) if player.stats.time_awake > 0 else (0, 0)
                time_awake = f'[Awake: {awake_hours}h:{awake_minutes}m]'
                tired = 'very tired!' if player.is_very_tired() else 'tired!' if player.is_tired() else ' '
                status_response += f'{energy} {evilcoin} {time_awake} {mood} {tired} [{player.location.current}]'
            case 'setup_stats':
                status_response += f'[delay: {player.settings.delay} sec] [terminal width: {player.settings.terminal_width}]'
            case 'win_stats':
                energy = f'[Energy: {player.stats.energy}/{player.stats.max_energy}/{player.crit_energy}]'
                evilcoin = f'[Evilcoin: {player.evilcoin}]'
                mood = f'[Mood: {player.stats.mood.value}]'
                awake_hours, awake_minutes = divmod(player.stats.time_awake, 60) if player.stats.time_awake > 0 else (0, 0)
                time_awake = f'[Awake: {awake_hours}h:{awake_minutes}m]'
                tired = 'very tired!' if player.is_very_tired() else 'tired!' if player.is_tired() else ''
                status_response += f'{energy} {evilcoin} {time_awake} {mood} {tired}\n'
            case _:
                raise ValueError(f"status type in {player.location} is not valid")

    if status_text is not None:
        status_response += status_text

    if player.status is not None:
        status_response += f" {player.status}"

    return status_response

def story_content(player: Player, node: dict) -> str:
    story_text = node.get('text')
    story_type = node.get('story_type')

    if story_type is not None and isinstance(story_text, list):
        match story_type:
            case 'time_awake':
                index = 0
                if player.is_tired():
                    index += 1
                if player.is_very_tired():
                    index += 1
                if index in range(len(story_text)):
                    return story_text[index]
                return story_text[-1] if index != 0 else story_text[0]
            case 'random':
                return random.choice(story_text)
            case _:
                raise ValueError(f'{story_type} not recognized')
    return story_text

def show_data(player: Player, node: dict) -> str:
    data_types = node.get('data_type')

    if data_types is None:
        return ''

    if not isinstance(data_types, list):
        return get_data_by_type(player, data_types)

    all_data = ''
    for data_type in data_types:
        all_data += get_data_by_type(player, data_type)

    return all_data

def game_commands(node: dict) -> str:
    command_type = 'show'
    command_response = 'type to quit, setup  (x to cancel)'
    if 'commands' in node:
        command_type = node['commands'].get('type')
        match command_type:
            case 'hide':
                command_response = ''
            case _:
                raise ValueError(f'{command_type} not recognized')

    return command_response

def refresh_story(player: Player, node: dict) -> tuple[str, bool]:
    head_separator = "="
    div_separator = "-"
    story_to_screen = f"""{head_separator * player.settings.terminal_width}
untitled
{head_separator * player.settings.terminal_width}
{game_status(player, node)}
{div_separator * player.settings.terminal_width}

{story_content(player, node)}
{show_data(player, node)}
{div_separator * player.settings.terminal_width}
{game_commands(node)}
"""

    if not node.get("choices"):
        story_to_screen += "\n*** THE END ***\n"
        return (story_to_screen, False)

    for choice, description in node["choices"].items():
        story_to_screen += f"\n[{choice}] {description['text']}"

    return (story_to_screen, True)
