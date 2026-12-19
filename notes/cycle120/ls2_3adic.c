#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>

typedef unsigned __int128 u128;

// 3-adic 5-map:
// n % 3 == 0 -> n / 3
// n % 3 == 1 -> (5*n + 1) / 3
// n % 3 == 2 -> (5*n + 2) / 3
// Stop when n <= 100 (or max_steps)
static int stop_time(u128 n, int max_steps, int *odd_steps_out) {
    int steps = 0, up = 0;
    while (n > 100 && steps < max_steps) {
        int r = (int)(n % 3);
        if (r == 0) {
            n /= 3;
        } else {
            n = (5 * n + (u128)r) / 3;
            up++;
        }
        steps++;
    }
    *odd_steps_out = up;
    return steps;
}

// xorshift64*
static uint64_t rng_state = 0x9e3779b97f4a7c15ULL;
static uint64_t xrand64(void) {
    uint64_t x = rng_state;
    x ^= x >> 12;
    x ^= x << 25;
    x ^= x >> 27;
    rng_state = x;
    return x * 0x2545F4914F6CDD1DULL;
}

int main(int argc, char **argv) {
    int P_exp = (argc > 1) ? atoi(argv[1]) : 28; // base 3^P_exp
    int n_bins = (argc > 2) ? atoi(argv[2]) : 512;
    int per_bin = (argc > 3) ? atoi(argv[3]) : 400;

    // Compute 3^P_exp in u128
    u128 base = 1;
    for (int i = 0; i < P_exp; i++) base *= 3;

    double ln3 = log(3.0);
    double log3_base = (double)P_exp;

    printf("# P_exp=%d n_bins=%d per_bin=%d\n", P_exp, n_bins, per_bin);
    printf("bin,u_mid,mean_steps,mean_up,n_cap\n");

    for (int b = 0; b < n_bins; b++) {
        double u0 = (double)b / n_bins;
        double u1 = (double)(b + 1) / n_bins;
        double sum_s = 0.0, sum_up = 0.0;
        int n_cap = 0;
        // Sample per_bin integers in [3^(P_exp + u0), 3^(P_exp + u1))
        long double lo = powl(3.0L, (long double)P_exp + u0);
        long double hi = powl(3.0L, (long double)P_exp + u1);
        long double span = hi - lo;
        for (int j = 0; j < per_bin; j++) {
            double frac = (double)(xrand64() >> 11) * (1.0 / 9007199254740992.0);
            u128 n = (u128)(lo + span * (long double)frac);
            if (n < 101) n = 101;
            int up = 0;
            int s = stop_time(n, 200000, &up);
            if (s >= 200000) n_cap++;
            sum_s += s;
            sum_up += up;
        }
        printf("%d,%.8f,%.6f,%.6f,%d\n", b, 0.5*(u0+u1), sum_s/per_bin, sum_up/per_bin, n_cap);
    }
    return 0;
}
