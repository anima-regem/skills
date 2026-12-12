import unittest
from io import BytesIO

from PIL import Image

from costume_overlap import overlap, read_mask


def mask(start, value=255):
    image = Image.new("L", (6, 3))
    image.paste(value, (start, 1, start + 2, 2))
    data = BytesIO()
    image.save(data, format="PNG")
    return read_mask(data)


class CostumeOverlapTest(unittest.TestCase):
    def test_shared_and_union_pixels(self):
        self.assertEqual(overlap(mask(1), mask(1)), (2, 2))
        self.assertEqual(overlap(mask(1), mask(2)), (1, 3))
        self.assertEqual(overlap(mask(1), mask(3)), (0, 4))

    def test_rejects_unusable_masks(self):
        for start, value in [(0, 255), (1, 127), (1, 0)]:
            with self.assertRaises(ValueError):
                mask(start, value)
        with self.assertRaises(ValueError):
            overlap(mask(1), mask(1).crop((0, 0, 5, 3)))


if __name__ == "__main__":
    unittest.main()
