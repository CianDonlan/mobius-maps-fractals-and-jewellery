import cmath
import unittest

from indras_pearls.config import QUASIFUCHSIAN_SEEDS, QUASIFUCHSIAN_TRANSFORMS
from indras_pearls.core import allowed_symbols, expected_circle_count, iter_circles


class MobiusMapTests(unittest.TestCase):
    def test_circle_formula_matches_transformed_boundary_points(self) -> None:
        circle = QUASIFUCHSIAN_SEEDS[0]
        transform = QUASIFUCHSIAN_TRANSFORMS["b"]
        image = transform.apply_circle(circle)

        for step in range(16):
            z = circle.center + circle.radius * cmath.exp(2j * cmath.pi * step / 16)
            mapped = transform.apply(z)
            self.assertAlmostEqual(abs(mapped - image.center), image.radius, places=10)

    def test_declared_inverse_maps_round_trip(self) -> None:
        samples = (0j, 0.25 + 0.5j, -0.7 + 0.2j)
        for lower, upper in (("a", "A"), ("b", "B")):
            for z in samples:
                mapped = QUASIFUCHSIAN_TRANSFORMS[lower].apply(z)
                restored = QUASIFUCHSIAN_TRANSFORMS[upper].apply(mapped)
                self.assertAlmostEqual(restored.real, z.real, places=9)
                self.assertAlmostEqual(restored.imag, z.imag, places=9)


class TreeTests(unittest.TestCase):
    def test_immediate_inverse_is_excluded(self) -> None:
        self.assertEqual(allowed_symbols("a"), ("a", "b", "B"))
        self.assertEqual(allowed_symbols("B"), ("a", "A", "B"))

    def test_complete_tree_count(self) -> None:
        for depth in range(6):
            circles = list(
                iter_circles(
                    QUASIFUCHSIAN_SEEDS,
                    QUASIFUCHSIAN_TRANSFORMS,
                    depth,
                )
            )
            self.assertEqual(len(circles), expected_circle_count(depth))


if __name__ == "__main__":
    unittest.main()
