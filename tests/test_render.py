import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from indras_pearls.config import QUASIFUCHSIAN_SEEDS, QUASIFUCHSIAN_TRANSFORMS
from indras_pearls.core import iter_circles
from indras_pearls.render import write_svg


class SvgTests(unittest.TestCase):
    def test_renderer_writes_valid_svg(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "pearls.svg"
            count = write_svg(
                iter_circles(
                    QUASIFUCHSIAN_SEEDS,
                    QUASIFUCHSIAN_TRANSFORMS,
                    max_depth=2,
                ),
                output,
                min_radius=0,
            )
            root = ET.parse(output).getroot()

        self.assertEqual(root.tag, "{http://www.w3.org/2000/svg}svg")
        self.assertEqual(count, 52)


if __name__ == "__main__":
    unittest.main()
