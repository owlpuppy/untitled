# untitled/test/test_entities
#

import unittest
from untitled.entities import Artwork, ArtType, ArtTitle, PlayerMood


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


if __name__ == "__main__":
    unittest.main()
