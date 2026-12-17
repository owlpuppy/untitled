# untitled entities

import shutil, random
from enum import Enum, StrEnum

# === enums ===

class ArtType(StrEnum):
    PAINTING = 'painting'
    DRAWING = 'drawing'
    # can add more

class ArtTitle(Enum):
    PREFIX = ('beautiful', 'sticky', 'ephemeral', 'moody', 'experimental', 'untitled', 'aged', 'worn', 'bright')
    BASE = ('banana', 'cookie', 'tuna', 'brick', 'box', 'hat', 'shoe', 'marmalade', 'textbook', 'strainer', 'wall', 'tree')
    LINKAGE = ('in', 'of', 'from', 'as', 'with')
    EMOTION = ('sadness', 'anger', 'joy', 'jealousy', 'bliss', 'peace')

class FixedLocation(Enum):
    START = "intro"
    QUIT = "quit"
    LOSE = "lose"
    WIN = "win"
    SETUP = "setup"

    def __init__(self, value):
        self.location = value

class PlayerMood(Enum):
    GRRR = "grrr", -6, 0.5
    BLEGH = "blegh", -3, 0.40
    OKI = "oki", 1, 0.25
    COLON_THREE = ":3", 3, 0.15
    UWU = "uwu", 5, 0.05

    def __init__(self, value, weight, chance):
        self._value_ = value
        self.weight = weight
        self.chance = chance

# === game subclasses ===

class Artwork:
    #class variables
    min_value = 1
    max_value = 15

    def __init__(self, liked: PlayerMood, title: str, kind: ArtType, value: int) -> None:
        self.kind: ArtType = kind
        self.value: int = value
        self.liked: PlayerMood = liked
        self.title: str = title

    @classmethod
    def create(cls, liked: PlayerMood, mood: PlayerMood):
        words = []

        if random.random() < 0.73:
            words.append(random.choice(ArtTitle.PREFIX.value))

        words.append(random.choice(ArtTitle.BASE.value))

        if random.random() < 0.39:
            words.append(random.choice(ArtTitle.LINKAGE.value))
            words.append(random.choice(ArtTitle.EMOTION.value))

        if random.random() < 0.23:
            words.append(f'number {random.randint(1,19)}')

        weighted_max_value = cls.max_value - liked.weight if mood.weight < 1 else cls.max_value + liked.weight

        return cls(liked, " ".join(words).title(), random.choice(list(ArtType)).value, random.randint(cls.min_value, weighted_max_value))

    def is_liked(self) -> bool:
        if self.liked.weight < 1:
            return False
        return True

    # magic methods
    def __eq__(self, other) -> bool:
        if isinstance(other, Artwork):
            if (self.kind == other.kind and
                self.value == other.value and
                self.liked is other.liked and
                self.title == other.title):
                return True
        return False

    def __str__(self):
        return f"Title: {self.title}, Type: {self.kind}, Value: {self.value}, Liked: {self.liked.value}"

class ConfigSettings:
    def __init__(self) -> None:
        self.terminal_width: int = 120
        self.delay: int = 5
        self.set_width()

    # magic methods
    def __eq__ (self, other):
        if isinstance(other, ConfigSettings):
            if (self.terminal_width == other.terminal_width and
                self.delay == other.delay):
                return True
        return False

    def __str__(self):
        return f"TermWidth:{self.terminal_width}, Delay:{self.delay}"

    # configuration instance methods
    def set_delay(self) -> None:
        if self.delay > 7:
            self.delay = 1
        else:
            self.delay += 2

    def set_width(self) -> None:
        self.terminal_width = shutil.get_terminal_size().columns

class PlayerLocation:
    def __init__(self, current_location: str = FixedLocation.START.location,
                previous_location: str |None = None,
                visit_count: dict[str, int] | None = None) -> None:
        self.current = current_location
        self.previous = previous_location
        self.visit_count = visit_count if visit_count is not None else {current_location: 1}

    # magic methods
    def __eq__ (self, other) -> bool:
        if isinstance(other, PlayerLocation):
            if (self.current == other.current and
                self.previous == other.previous and
                self.visit_count == other.visit_count):
                return True
        return False

    def __str__(self):
        return f"CurrLocation:{self.current}, PrevLocation:{self.previous}, LocationVisits:{self.visit_count}"

    # move instance methods
    def update_visit_count(self) -> None:
        if self.current in self.visit_count:
            self.visit_count[self.current] += 1
        else:
            self.visit_count[self.current] = 1

    def move(self, new_location) -> None:
        self.previous = self.current
        self.current = new_location
        self.update_visit_count()

    def back(self) -> None:
        self.previous, self.current = self.current, self.previous
        self.update_visit_count()

class PlayerStats:
    # class variables
    max_energy: int = 50
    mood_list = list(PlayerMood)

    def __init__(self, energy, crit_energy, time_awake: int = 0, mood: PlayerMood = PlayerMood.OKI) -> None:
        self.energy: int = energy
        self.crit_energy: int = crit_energy
        self.time_awake: int = time_awake
        self.mood: PlayerMood = mood

    @ classmethod
    def new_game(cls):
        energy = random.randint(10, 35)
        crit_energy = random.randint(60, 75)
        return cls(energy, crit_energy)

    #magic methods
    def __eq__(self, other) -> bool:
        if (self.max_energy == other.max_energy and
            self.energy == other.energy and
            self.crit_energy == other.crit_energy and
            self.time_awake == other.time_awake and
            self.mood is other.mood and
            self.mood_list == other.mood_list):
            return True
        return False

    def __str__(self):
        response = (f"Energy:{self.energy}, MaxEnergy:{self.max_energy}, CritEnergy:{self.crit_energy}, "
            f"TimeAwake:{self.time_awake}, Mood:{self.mood}, Moods:{[mood.value[0] for mood in self.mood_list]}")
        return response

    #get data instance methods
    def get_mood_range(self) -> tuple[int, int, int]:
        return 0, len(self.mood_list) - 1, self.mood_list.index(self.mood)

    # change data instance methods
    def raise_mood(self) -> None:
        low, high, current = self.get_mood_range()
        if current < high:
            self.mood = self.mood_list[current + 1]

    def lower_mood(self) -> None:
        low, high, current = self.get_mood_range()
        if current > low:
            self.mood = self.mood_list[current - 1]

    def add_energy(self, low: int, high: int) -> None:
        # better mood adds more
        weighted_high = high + self.mood.weight
        if weighted_high <= low:
            weighted_high = low + 2
        self.energy += random.randint(low, weighted_high)

    def use_energy(self, low: int, high: int) -> None:
        # better mood uses less
        weighted_high = high - self.mood.weight
        if weighted_high <= low:
            weighted_high = low + 1
        self.energy -= random.randint(low, weighted_high)

    def add_time_awake(self, low: int, high: int) -> None:
        # better mood adds less
        weighted_high = high - self.mood.weight
        if weighted_high <= low:
            weighted_high = low + 2
        self.time_awake += random.randint(low, weighted_high)

# === main classes ===

class Player:
    def __init__(self, tired_weight: int, win_value: int, evilcoin: int) -> None:
        self.works: list[Artwork] = []
        self.sold_works: list[tuple[Artwork, int]] = []
        self.tired_weight = tired_weight
        self.win_value: int = win_value
        self.stats: PlayerStats = PlayerStats.new_game()
        self.location: PlayerLocation = PlayerLocation()
        self.settings: ConfigSettings = ConfigSettings()
        self.evilcoin = evilcoin
        self.status = None

    @classmethod
    def start_playing(cls):
        tired_weight = random.randint(-69, 69)
        win_value = random.randint(250, 500)
        evilcoin = random.randint(25, 75)
        return cls(tired_weight, win_value, evilcoin)

    # magic methods
    def __str__(self):
        response = (f"Works:{self.works}, SoldWorks:{self.sold_works}, "
                    f"TiredWeight:{self.tired_weight}, WinValue:{self.win_value}, "
                    f"Stats:{self.stats}, Location:{self.location}, Settings:{self.settings}, "
                    f"Evilcoin:{self.evilcoin}, Status:{self.status}")
        return response

    # mechanic instance methods
    def won_by_value(self) -> bool:
        if self.works:
            total_value = sum(work.value for work in self.works)
            if total_value >= self.win_value:
                return True
        return False

    def is_tired(self) -> bool:
        if self.stats.time_awake > (480 + self.tired_weight):
            return True
        return False

    def is_very_tired(self) -> bool:
        if self.stats.time_awake > (960 + self.tired_weight):
            return True
        return False

    def is_grumpy(self) -> bool:
        if self.stats.mood is PlayerMood.GRRR:
            return True
        return False

    def is_overworked(self) -> bool:
        if self.stats.time_awake > (1440 + self.tired_weight):
            return True
        return False

    def is_chill(self) -> bool:
        if self.stats.energy <= self.stats.max_energy:
            return True
        return False

    def is_wired(self) -> bool:
        if self.stats.max_energy < self.stats.energy < self.stats.crit_energy:
            return True
        return False

    def is_drained(self) -> bool:
        if self.stats.energy < 0:
            return True
        return False

    def update_mood(self) -> None:
        if self.works:
            liked_overall = sum((work.liked.weight * work.value) for work in self.works) / sum((work.value) for work in self.works)
            self.stats.mood = min(PlayerMood, key=lambda mood: abs(mood.weight - liked_overall))
        else:
            self.stats.mood = PlayerMood.OKI

        if self.is_tired():
            self.stats.lower_mood()

        if self.is_very_tired():
            self.stats.lower_mood()

    def update_tired_weight(self, low: int, high: int) -> None:
        if self.stats.mood.weight < 1:
            self.tired_weight -= random.randint(low, high)
        else:
            self.tired_weight += random.randint(low, high)

        if self.tired_weight > self.stats.energy:
            self.tired_weight = self.stats.energy

    # event instance methods
    def lose(self, reason) -> None:
        self.status = reason if self.status is None else f"{self.status} {reason}"
        self.location.move(FixedLocation.LOSE.location)

    def win(self, reason) -> None:
        self.status = reason if self.status is None else f"{self.status} {reason}"
        self.location.move(FixedLocation.WIN.location)

    def quit(self) -> None:
        self.location.move(FixedLocation.QUIT.location)

    def setup(self) -> None | str:
        if self.location.current != FixedLocation.SETUP.location:
            self.location.move(FixedLocation.SETUP.location)
            return None
        return ">> already in setup <<"

    # action instance methods
    def create(self) -> None:
        mood_list = self.stats.mood_list
        match self.stats.mood:
            case PlayerMood.GRRR:
                mood_list = mood_list[:-2]
            case PlayerMood.BLEGH:
                mood_list = mood_list[:-1]
            case PlayerMood.OKI:
                mood_list = mood_list[1:-1]
            case _:
                mood_list = mood_list[1:]
        self.works.append(Artwork.create(random.choice(mood_list), self.stats.mood))

    def sell(self, index: int, amount: int | None = None):
        if not (0 <= index < len(self.works)):
            raise ValueError(f"work index {index} is out of range")
        if amount is None:
            amount = self.works[index].value
        self.sold_works.append((self.works.pop(index), amount))
        self.evilcoin += amount
