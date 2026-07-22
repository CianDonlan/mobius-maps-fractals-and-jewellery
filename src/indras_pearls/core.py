"""Core geometry for iterated Möbius maps on circles."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterator, Mapping


@dataclass(frozen=True, slots=True)
class MobiusMap:
    """A Möbius map ``z -> (az + b) / (cz + d)``."""

    a: complex
    b: complex
    c: complex
    d: complex

    @property
    def determinant(self) -> complex:
        return self.a * self.d - self.b * self.c

    def apply(self, z: complex) -> complex:
        denominator = self.c * z + self.d
        if abs(denominator) < 1e-15:
            raise ZeroDivisionError("the point maps to infinity")
        return (self.a * z + self.b) / denominator

    def apply_circle(self, circle: "Circle") -> "Circle":
        """Map a circle without sampling points around its circumference.

        The formula is valid when the input circle does not pass through the
        map's pole. A circle through the pole maps to a straight line, which is
        outside the scope of this renderer.
        """

        p = circle.center
        r = circle.radius
        cp_d = self.c * p + self.d
        denominator = abs(cp_d) ** 2 - abs(self.c) ** 2 * r**2
        if abs(denominator) < 1e-14:
            raise ValueError("circle passes through the Möbius map's pole")

        numerator = (
            (self.a * p + self.b) * cp_d.conjugate()
            - self.a * self.c.conjugate() * r**2
        )
        center = numerator / denominator
        radius = abs(self.determinant) * r / abs(denominator)
        return Circle(center=center, radius=radius, word=circle.word, depth=circle.depth)


@dataclass(frozen=True, slots=True)
class Circle:
    center: complex
    radius: float
    word: str
    depth: int = 0

    def __post_init__(self) -> None:
        if self.radius <= 0:
            raise ValueError("a circle's radius must be positive")


INVERSE = {"a": "A", "A": "a", "b": "B", "B": "b"}


def allowed_symbols(last_symbol: str) -> tuple[str, ...]:
    """Return reduced-word continuations, excluding immediate cancellation."""

    try:
        inverse = INVERSE[last_symbol]
    except KeyError as exc:
        raise ValueError(f"unknown transformation symbol: {last_symbol!r}") from exc
    return tuple(symbol for symbol in INVERSE if symbol != inverse)


def iter_circles(
    seeds: tuple[Circle, ...],
    transforms: Mapping[str, MobiusMap],
    max_depth: int,
) -> Iterator[Circle]:
    """Yield the construction depth-first using only O(max_depth) stack space."""

    if max_depth < 0:
        raise ValueError("max_depth cannot be negative")

    stack = list(reversed(seeds))
    while stack:
        circle = stack.pop()
        yield circle
        if circle.depth == max_depth:
            continue

        children: list[Circle] = []
        for symbol in allowed_symbols(circle.word[-1]):
            mapped = transforms[symbol].apply_circle(circle)
            children.append(
                Circle(
                    center=mapped.center,
                    radius=mapped.radius,
                    word=circle.word + symbol,
                    depth=circle.depth + 1,
                )
            )
        stack.extend(reversed(children))


def expected_circle_count(max_depth: int, seed_count: int = 4) -> int:
    """Number of circles in a complete four-generator reduced-word tree."""

    if max_depth < 0:
        raise ValueError("max_depth cannot be negative")
    return seed_count * (3 ** (max_depth + 1) - 1) // 2
