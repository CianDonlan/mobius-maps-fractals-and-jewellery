#include <complex.h>
#include <errno.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    double complex a, b, c, d;
} Mobius;

typedef struct {
    double complex center;
    double radius;
    char last;
    int depth;
} Circle;

static const char SYMBOLS[] = {'a', 'A', 'b', 'B'};
static const char *COLOURS[] = {
    "#fb7185", "#f59e0b", "#22d3ee", "#818cf8", "#c084fc"
};

static Mobius map_for(char symbol) {
    switch (symbol) {
        case 'a': return (Mobius){1.143, 0.8063 * I, -0.3801 * I, 1.143};
        case 'A': return (Mobius){-1.143, 0.8063 * I, -0.3801 * I, -1.143};
        case 'b': return (Mobius){1.959, 1.684, 1.684, 1.959};
        case 'B': return (Mobius){-1.959, 1.684, 1.684, -1.959};
        default:
            fprintf(stderr, "unknown transformation symbol: %c\n", symbol);
            exit(EXIT_FAILURE);
    }
}

static char inverse_of(char symbol) {
    switch (symbol) {
        case 'a': return 'A';
        case 'A': return 'a';
        case 'b': return 'B';
        case 'B': return 'b';
        default: return '\0';
    }
}

static int transform_circle(Circle input, char symbol, Circle *output) {
    const Mobius m = map_for(symbol);
    const double complex cp_d = m.c * input.center + m.d;
    const double denominator = pow(cabs(cp_d), 2.0)
                             - pow(cabs(m.c) * input.radius, 2.0);
    if (fabs(denominator) < 1e-14) {
        return 0;
    }

    const double complex numerator =
        (m.a * input.center + m.b) * conj(cp_d)
        - m.a * conj(m.c) * input.radius * input.radius;
    output->center = numerator / denominator;
    output->radius = cabs(m.a * m.d - m.b * m.c)
                   * input.radius / fabs(denominator);
    output->last = symbol;
    output->depth = input.depth + 1;
    return 1;
}

static void write_circle(FILE *stream, Circle circle) {
    double opacity = 0.96 - 0.045 * circle.depth;
    if (opacity < 0.38) opacity = 0.38;
    fprintf(
        stream,
        "    <circle cx=\"%.9g\" cy=\"%.9g\" r=\"%.9g\" "
        "stroke=\"%s\" stroke-opacity=\"%.3g\"/>\n",
        creal(circle.center), cimag(circle.center), circle.radius,
        COLOURS[circle.depth % 5], opacity
    );
}

static unsigned long long walk(
    FILE *stream,
    Circle circle,
    int max_depth,
    double min_radius
) {
    unsigned long long rendered = 0;
    if (circle.radius >= min_radius) {
        write_circle(stream, circle);
        rendered++;
    }
    if (circle.depth == max_depth) {
        return rendered;
    }

    const char excluded = inverse_of(circle.last);
    for (size_t i = 0; i < sizeof SYMBOLS; i++) {
        if (SYMBOLS[i] == excluded) continue;
        Circle child;
        if (transform_circle(circle, SYMBOLS[i], &child)) {
            rendered += walk(stream, child, max_depth, min_radius);
        }
    }
    return rendered;
}

static int parse_depth(const char *text, int *value) {
    char *end = NULL;
    errno = 0;
    long parsed = strtol(text, &end, 10);
    if (errno || *text == '\0' || *end != '\0' || parsed < 0 || parsed > 15) {
        return 0;
    }
    *value = (int)parsed;
    return 1;
}

static int parse_radius(const char *text, double *value) {
    char *end = NULL;
    errno = 0;
    double parsed = strtod(text, &end);
    if (errno || *text == '\0' || *end != '\0' || parsed < 0.0) {
        return 0;
    }
    *value = parsed;
    return 1;
}

static void usage(const char *program) {
    printf("Usage: %s [--depth 0..15] [--min-radius R] [--output FILE]\n", program);
}

int main(int argc, char **argv) {
    int depth = 8;
    double min_radius = 0.001;
    const char *output_path = "indra-pearls-c.svg";

    for (int i = 1; i < argc; i++) {
        if (strcmp(argv[i], "--help") == 0) {
            usage(argv[0]);
            return EXIT_SUCCESS;
        } else if (strcmp(argv[i], "--depth") == 0 && i + 1 < argc) {
            if (!parse_depth(argv[++i], &depth)) {
                fprintf(stderr, "invalid depth\n");
                return EXIT_FAILURE;
            }
        } else if (strcmp(argv[i], "--min-radius") == 0 && i + 1 < argc) {
            if (!parse_radius(argv[++i], &min_radius)) {
                fprintf(stderr, "invalid minimum radius\n");
                return EXIT_FAILURE;
            }
        } else if (strcmp(argv[i], "--output") == 0 && i + 1 < argc) {
            output_path = argv[++i];
        } else {
            fprintf(stderr, "unknown or incomplete option: %s\n", argv[i]);
            usage(argv[0]);
            return EXIT_FAILURE;
        }
    }

    FILE *stream = fopen(output_path, "w");
    if (stream == NULL) {
        perror(output_path);
        return EXIT_FAILURE;
    }
    fputs(
        "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"-5.75 -5.75 11.5 11.5\" "
        "role=\"img\" aria-labelledby=\"title description\">\n"
        "  <title id=\"title\">Indra's Pearls</title>\n"
        "  <desc id=\"description\">A quasifuchsian Schottky group generated by "
        "iterated Möbius maps.</desc>\n"
        "  <rect x=\"-100%\" y=\"-100%\" width=\"200%\" height=\"200%\" fill=\"#070b18\"/>\n"
        "  <g transform=\"scale(1,-1)\" fill=\"none\" stroke-width=\"0.008\">\n",
        stream
    );

    const Circle seeds[] = {
        {1.163 + 0.0 * I, 0.594, 'a', 0},
        {-1.163 + 0.0 * I, 0.594, 'A', 0},
        {0.0 + 3.006 * I, 2.630, 'b', 0},
        {0.0 - 3.006 * I, 2.630, 'B', 0}
    };
    unsigned long long rendered = 0;
    for (size_t i = 0; i < sizeof seeds / sizeof seeds[0]; i++) {
        rendered += walk(stream, seeds[i], depth, min_radius);
    }
    fputs("  </g>\n</svg>\n", stream);
    if (fclose(stream) != 0) {
        perror(output_path);
        return EXIT_FAILURE;
    }

    unsigned long long level_count = 4;
    unsigned long long generated = 4;
    for (int level = 1; level <= depth; level++) {
        level_count *= 3;
        generated += level_count;
    }
    printf(
        "generated %llu circles; rendered %llu to %s\n",
        generated, rendered, output_path
    );
    return EXIT_SUCCESS;
}
