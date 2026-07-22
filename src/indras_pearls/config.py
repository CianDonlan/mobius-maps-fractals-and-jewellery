"""Parameters for the quasifuchsian example used in the thesis."""

from .core import Circle, MobiusMap


QUASIFUCHSIAN_TRANSFORMS = {
    "a": MobiusMap(1.143, 0.8063j, -0.3801j, 1.143),
    "A": MobiusMap(-1.143, 0.8063j, -0.3801j, -1.143),
    "b": MobiusMap(1.959, 1.684, 1.684, 1.959),
    "B": MobiusMap(-1.959, 1.684, 1.684, -1.959),
}

QUASIFUCHSIAN_SEEDS = (
    Circle(1.163 + 0j, 0.594, "a"),
    Circle(-1.163 + 0j, 0.594, "A"),
    Circle(0 + 3.006j, 2.630, "b"),
    Circle(0 - 3.006j, 2.630, "B"),
)
