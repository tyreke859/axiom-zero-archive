#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>

typedef unsigned __int128 u128;

// 3-adic 4-map:
// n % 3 == 0 -> n / 3
// n % 3 == 1 -> (4*n - 1) / 3
// n % 3 == 2 -> (4*n + 1) / 3
// Stop when n <= 1 (or <= 3 to avoid any small cycle; let's check <= 10)
static int stop_time(u128 n, int max_steps) {
    int steps = 0;
    while (n > 10 && steps < max_steps) {
        int r = (int)(n % 3);
        if (r == 0) n /= 3;
        else if (r == 1) n = (4 * n - 1) / 3;
        else n = (4 * n + 1) / 3;
        steps++;
    }
    return steps;
}

static uint64_t rng_state = 0x123456789abcdef0ULL;
static uint64_t xrand64(void) {
    uint64_t x = rng_state;
    x ^= x >> 12;
    x ^= x << 25;
    x ^= x >> 27;
    rng_state = x;
    return x * 0x2545F4914F6CDD1DULL;
}
static double urand(void) {
    return (double)(xrand64() >> 11) * (1.0 / 9007199254740992.0);
}

int main(int argc, char **argv) {
    int mode = (argc > 1) ? atoi(argv[1]) : 0; // 0 = real 3-adic 4-map, 1 = matched i.i.d. Markov walk
    int P_exp = (argc > 2) ? atoi(argv[2]) : 22;
    int n_bins = (argc > 3) ? atoi(argv[3]) : 256;
    int per_bin = (argc > 4) ? atoi(argv[4]) : 20000;

    double log3_4 = log(4.0) / log(3.0);
    double step_up = log3_4 - 1.0;
    double stop_thresh = log(10.0) / log(3.0);

    printf("# mode=%d P_exp=%d n_bins=%d per_bin=%d\n", mode, P_exp, n_bins, per_bin);
    printf("bin,u_mid,mean_steps,n_cap\n");

    for (int b = 0; b < n_bins; b++) {
        double u0 = (double)b / n_bins;
        double u1 = (double)(b + 1) / n_bins;
        double sum_s = 0.0;
        int n_cap = 0;
        if (mode == 0) {
            long double lo = powl(3.0L, (long double)P_exp + u0);
            long double hi = powl(3.0L, (long double)P_exp + u1);
            long double span = hi - lo;
            for (int j = 0; j < per_bin; j++) {
                u128 n = (u128)(lo + span * (long double)urand());
                if (n < 11) n = 11;
                int s = stop_time(n, 20000);
                if (s >= 20000) n_cap++;
                sum_s += s;
            }
        } else {
            double u_mid = 0.5 * (u0 + u1);
            for (int j = 0; j < per_bin; j++) {
                double x = (double)P_exp + u_mid;
                int s = 0;
                while (x > stop_thresh && s < 20000) {
                    if (urand() < (1.0 / 3.0)) x -= 1.0;
                    else x += step_up;
                    s++;
                }
                if (s >= 20000) n_cap++;
                sum_s += s;
            }
        }
        printf("%d,%.8f,%.6f,%d\n", b, 0.5*(u0+u1), sum_s/per_bin, n_cap);
    }
    return 0;
}
