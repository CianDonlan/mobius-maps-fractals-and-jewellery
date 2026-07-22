# Method

## Mapping a circle

Let

```text
        az + b
T(z) =  ------
        cz + d
```

and let a circle have centre `p` and radius `r`. Define

```text
D = |cp + d|² - |c|²r².
```

When `D` is non-zero, the image is a circle with centre `q` and radius `s`:

```text
    (ap + b) conjugate(cp + d) - a conjugate(c) r²
q = ------------------------------------------------
                           D

    |ad - bc| r
s = -----------.
         |D|
```

If `D = 0`, the input circle passes through the pole `-d/c` and its image is a
line. The parameter set used here avoids that case; the implementations fail
explicitly instead of silently producing infinities.

## Traversing the group

The generators are labelled `a`, `A`, `b`, and `B`, where uppercase denotes an
inverse. A word is reduced by refusing to append the inverse of its final
symbol. For example, `aB` may be followed by `a`, `A`, or `B`, but not `b`.

There are four seed circles and three children per circle. A complete tree
through depth `d` therefore contains `2(3^(d+1) - 1)` circles. The historical
breadth-first implementation retained whole levels; the current versions use a
depth-first traversal and retain only the active path.

The SVG radius threshold affects output size only. All branches are still
calculated through the requested depth because a Möbius map does not guarantee
that child radii decrease monotonically.
