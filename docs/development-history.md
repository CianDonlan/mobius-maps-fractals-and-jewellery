# Development history

The original work was exploratory and moved through several representations:

1. Sample thousands of perimeter points for every circle, transform every
   point, and plot the resulting arrays with NumPy and Matplotlib.
2. Reconstruct transformed circles from three boundary points.
3. Carry only a centre and radius through each Möbius map.
4. Compare breadth-first and depth-first traversal as the number of circles
   grows by a factor of three at each level.
5. Port the centre/radius breadth-first calculation to C and emit SVG for the
   highest-detail thesis figures.

The submitted report records a depth-15 C render. Its appendix implementation
allocated every circle at every level and stored a transformation-history
string in every record, so memory still grew exponentially. The implementation
in this repository keeps the analytical circle representation but fixes the
traversal: it streams a depth-first walk and stores only the current call stack.

The Python version was similarly reconstructed from the mathematical formula,
split into small modules, stripped of plotting dependencies, and covered by
tests. The original notebooks remain in the private source archive; they are
not required to reproduce this repository's output.

This distinction matters when discussing the project: the thesis demonstrates
the research and original experimentation, while this repository is a later
portfolio-quality refactor of that work.
