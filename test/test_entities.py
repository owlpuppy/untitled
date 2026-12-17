# untitled/test/test_entities
#

import shutil, unittest
from untitled.entities import ArtType, FixedLocation, PlayerMood, Artwork, ConfigSettings, PlayerLocation, PlayerStats, Player

class TestEntities(unittest.TestCase):
    def test_artwork_entity(self):
        works1 = [Artwork(PlayerMood.OKI, "One", ArtType.DRAWING, 18),
                Artwork(PlayerMood.BLEGH, "Yuck", ArtType.DRAWING, 7),
                Artwork(PlayerMood.OKI, "One1", ArtType.DRAWING, 18),
                Artwork(PlayerMood.COLON_THREE, "One", ArtType.PAINTING, 18),
                Artwork(PlayerMood.GRRR, "One", ArtType.PAINTING, 18),
                Artwork(PlayerMood.OKI, "Wooden Shoe of Value Number 5", ArtType.DRAWING, 22),
                Artwork(PlayerMood.UWU, "6 Blocks", ArtType.DRAWING, 2)]
        works2 = [Artwork(PlayerMood.OKI, "One", ArtType.DRAWING, 18),
                Artwork(PlayerMood.BLEGH, "Yuck", ArtType.DRAWING, 7),
                Artwork(PlayerMood.OKI, "One1", ArtType.DRAWING, 18),
                Artwork(PlayerMood.COLON_THREE, "One", ArtType.PAINTING, 18),
                Artwork(PlayerMood.GRRR, "One", ArtType.PAINTING, 18),
                Artwork(PlayerMood.OKI, "Wooden Shoe of Value Number 5", ArtType.DRAWING, 22),
                Artwork(PlayerMood.UWU, "6 Blocks", ArtType.DRAWING, 2)]
        self.assertListEqual(works1, works2)

    def test_artwork_to_string(self):
        works = [Artwork(PlayerMood.GRRR, "One", ArtType.DRAWING, 22),
                Artwork(PlayerMood.BLEGH, "Hmm", ArtType.DRAWING, 7),
                Artwork(PlayerMood.OKI, "One1", ArtType.DRAWING, 18),
                Artwork(PlayerMood.COLON_THREE, "One", ArtType.PAINTING, 9),
                Artwork(PlayerMood.GRRR, "One", ArtType.DRAWING, 6),
                Artwork(PlayerMood.OKI, "Wooden Shoe of Value Number 5", ArtType.DRAWING, 22),
                Artwork(PlayerMood.UWU, "6 Blocks", ArtType.DRAWING, 2)]

        string_works = ["Title: One, Type: drawing, Value: 22, Liked: grrr",
                        "Title: Hmm, Type: drawing, Value: 7, Liked: blegh",
                        "Title: One1, Type: drawing, Value: 18, Liked: oki",
                        "Title: One, Type: painting, Value: 9, Liked: :3",
                        "Title: One, Type: drawing, Value: 6, Liked: grrr",
                        "Title: Wooden Shoe of Value Number 5, Type: drawing, Value: 22, Liked: oki",
                        "Title: 6 Blocks, Type: drawing, Value: 2, Liked: uwu"]

        works_to_string = list(map(str, works))
#       self.assertEqual(repr(string_works[1]), repr(works_to_string[1]))
        self.assertListEqual(string_works, works_to_string)

    def test_config_class(self):
        config_settings = ConfigSettings()
        new_config_settings = ConfigSettings()
        delay_sequence = [5, 7, 1, 3, 5, 7, 1, 3]
        self.assertEqual(config_settings, new_config_settings)
        for num in delay_sequence:
            self.assertEqual(str(config_settings), str(new_config_settings))
            config_settings.set_width()
            new_config_settings.set_width()
            expected = shutil.get_terminal_size().columns
            self.assertEqual(config_settings.terminal_width, new_config_settings.terminal_width, expected)
            self.assertEqual(config_settings.delay, new_config_settings.delay, num)
            config_settings.set_delay()
            new_config_settings.set_delay()

    def test_player_location(self):
        location_objects = [PlayerLocation(),
            PlayerLocation("help", "studio"),
            PlayerLocation("help", "studio", {"help": 1, "studio": 1}),
            PlayerLocation(None, "studio", {"studio": 10}),
            PlayerLocation("one", "two", {"three": 4})]
        location_strings = ["CurrLocation:intro, PrevLocation:None, LocationVisits:{'intro': 1}",
            "CurrLocation:help, PrevLocation:studio, LocationVisits:{'help': 1}",
            "CurrLocation:help, PrevLocation:studio, LocationVisits:{'help': 1, 'studio': 1}",
            "CurrLocation:None, PrevLocation:studio, LocationVisits:{'studio': 10}",
            "CurrLocation:one, PrevLocation:two, LocationVisits:{'three': 4}"]
        for i in range(len(location_objects) - 1):
            self.assertEqual(str(location_objects[i]), location_strings[i])

    def test_player_back(self):
        location_matches = [(PlayerLocation('studio', 'home', {'studio': 2}), PlayerLocation('home', 'studio', {'studio': 1})),
                            (PlayerLocation('home', 'door', {'home': 2}), PlayerLocation('door', 'home', {'home': 1})),
                            (PlayerLocation('why', 'me',  {'why': 2}), PlayerLocation('me', 'why',  {'why': 1}))]
        for location_match in location_matches:
            original, reversed = location_match
            reversed.back()
            self.assertEqual(original, reversed)

    def test_player_move(self):
        locations_to_move = [(PlayerLocation(), PlayerLocation()),
                            (PlayerLocation('home'), PlayerLocation('home')),
                            (PlayerLocation('store', 'intro'), PlayerLocation('store', 'intro')),
                            (PlayerLocation('space', 'home', {'intro': 1}), PlayerLocation('space', 'home', {'intro': 1})),
                            (PlayerLocation('space', 'home', {'intro': 1, 'studio': 2}), PlayerLocation('space', 'home', {'intro': 1, 'studio': 2}))]
        new_locations = ['chili', 'cookware', 'banana', 'crazy']
        for location in locations_to_move:
            location_left, location_right = location
            self.assertEqual(location_left, location_right)
            for new_location in new_locations:
                location_left.move(new_location)
                location_right.move(new_location)
                self.assertEqual(location_left, location_right)

if __name__ == "__main__":
    unittest.main()
