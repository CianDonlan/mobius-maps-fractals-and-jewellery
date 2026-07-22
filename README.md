# Möbius Maps, Fractals & Jewellery

![A quasifuchsian Schottky group rendered as nested coloured circles](assets/indra-pearls.svg)

A dependency-free Python and C implementation of a fractal renderer built from
iterated Möbius transformations. The project revisits my 2024/25 BSc in
Mathematical Sciences thesis, *Möbius Maps, Fractals & Jewellery*, covering
Möbius maps, Schottky groups, fractal geometry, and the mathematical construction
known as Indra's pearl necklace.

The interesting engineering constraint is the growth of the construction tree:
each circle has three non-cancelling continuations, so a complete render through
depth `d` contains

```text
4(1 + 3 + 3² + ... + 3ᵈ) = 2(3ᵈ⁺¹ - 1)
```

circles. Both implementations traverse that tree depth-first and represent a
circle only by its complex centre and radius. This avoids storing sampled
perimeters or every level of an exponentially growing tree.

## Highlights

- Models Möbius maps directly as complex `2 × 2` matrices.
- Maps a full circle analytically from its centre and radius—no perimeter
  sampling is needed for the calculation.
- Generates reduced words in the Schottky group while preventing an immediate
  transformation/inverse cancellation.
- Streams accessible SVG output using only the Python standard library.
- Includes a portable C renderer with `O(depth)` traversal memory.
- Tests the circle-image formula against transformed boundary points, checks
  inverse maps, tree counts, and SVG validity.

## Run the Python version

Python 3.10 or later is sufficient; the renderer has no runtime dependencies.

```bash
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -e .
indras-pearls --depth 6 --output indra-pearls.svg
```

Or run it directly from a clone without installing:

```bash
PYTHONPATH=src python3 -m indras_pearls --depth 6 --output indra-pearls.svg
```

Increase `--depth` for more detail and use `--min-radius` to control how many
calculated circles are written to the SVG.

## Build the C version

```bash
make c-render
```

This compiles with a C11 compiler and writes `build/indra-pearls-c.svg`.

## Test both implementations

```bash
make verify
```

## How it works

For a Möbius map

```text
             az + b
T(z) =       ------       with ad - bc != 0,
             cz + d
```

the image of a circle is another circle unless the original passes through the
map's pole. The renderer uses the closed-form centre/radius equations described
in [the method note](docs/method.md), then applies the four generators `a`, `A`,
`b`, and `B`. Uppercase letters denote inverse generators.

The parameter set in this repository is the quasifuchsian example from the
thesis. Its limit set bends into a quasi-circle rather than the circular limit
set of the simpler Fuchsian example.

## Project layout

```text
src/indras_pearls/   Python model, traversal, SVG renderer, and CLI
c/                   Streaming C implementation
tests/               Standard-library unit tests
assets/              Reproducible example render
docs/                Method, development history, and thesis PDF
```

## Background and provenance

This repository is a cleaned, tested reconstruction of exploratory code written
during the thesis rather than a claim that the original notebooks were
production software. The development path—including approaches that did not
work—is documented in [development history](docs/development-history.md). The
full submitted report is available as
[Möbius Maps, Fractals & Jewellery](docs/cian-donlan-bsc-thesis.pdf).

The construction follows the mathematical ideas presented by David Mumford,
Caroline Series, and David Wright in *Indra's Pearls: The Vision of Felix
Klein* (Cambridge University Press, 2002/2006 editions).

## Before reuse

No open-source licence has yet been selected. Copyright remains with the author;
add an appropriate licence before inviting reuse or contributions.
