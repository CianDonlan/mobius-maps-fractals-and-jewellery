"""Command-line interface for the SVG generator."""

from __future__ import annotations

import argparse
from pathlib import Path

from .config import QUASIFUCHSIAN_SEEDS, QUASIFUCHSIAN_TRANSFORMS
from .core import expected_circle_count, iter_circles
from .render import write_svg


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Render a quasifuchsian Schottky group as SVG."
    )
    parser.add_argument("--depth", type=int, default=6, help="tree depth (default: 6)")
    parser.add_argument(
        "--min-radius",
        type=float,
        default=0.001,
        help="smallest circle written to SVG (default: 0.001)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("indra-pearls.svg"),
        help="output path (default: indra-pearls.svg)",
    )
    return parser


def main() -> int:
    args = build_parser().parse_args()
    circles = iter_circles(
        QUASIFUCHSIAN_SEEDS,
        QUASIFUCHSIAN_TRANSFORMS,
        args.depth,
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    rendered = write_svg(circles, args.output, min_radius=args.min_radius)
    generated = expected_circle_count(args.depth)
    print(f"generated {generated:,} circles; rendered {rendered:,} to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
