"""Dependency-free SVG output."""

from __future__ import annotations

from collections.abc import Iterable
from html import escape
from pathlib import Path
from typing import TextIO

from .core import Circle


PALETTE = ("#fb7185", "#f59e0b", "#22d3ee", "#818cf8", "#c084fc")


def _write_header(stream: TextIO, view_radius: float, title: str) -> None:
    side = 2 * view_radius
    stream.write(
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'viewBox="{-view_radius:g} {-view_radius:g} {side:g} {side:g}" '
        'role="img" aria-labelledby="title description">\n'
    )
    stream.write(f"  <title id=\"title\">{escape(title)}</title>\n")
    stream.write(
        '  <desc id="description">A quasifuchsian Schottky group generated '
        'by iterated Möbius maps.</desc>\n'
    )
    stream.write('  <rect x="-100%" y="-100%" width="200%" height="200%" fill="#070b18"/>\n')
    stream.write('  <g transform="scale(1,-1)" fill="none" stroke-width="0.008">\n')


def write_svg(
    circles: Iterable[Circle],
    output: str | Path,
    *,
    min_radius: float = 0.001,
    view_radius: float = 5.75,
    title: str = "Indra's Pearls",
) -> int:
    """Write visible circles to an SVG and return the number rendered."""

    if min_radius < 0:
        raise ValueError("min_radius cannot be negative")
    if view_radius <= 0:
        raise ValueError("view_radius must be positive")

    rendered = 0
    with Path(output).open("w", encoding="utf-8", newline="\n") as stream:
        _write_header(stream, view_radius, title)
        for circle in circles:
            if circle.radius < min_radius:
                continue
            colour = PALETTE[circle.depth % len(PALETTE)]
            opacity = max(0.38, 0.96 - 0.045 * circle.depth)
            stream.write(
                f'    <circle cx="{circle.center.real:.9g}" '
                f'cy="{circle.center.imag:.9g}" r="{circle.radius:.9g}" '
                f'stroke="{colour}" stroke-opacity="{opacity:.3g}"/>\n'
            )
            rendered += 1
        stream.write("  </g>\n</svg>\n")
    return rendered
