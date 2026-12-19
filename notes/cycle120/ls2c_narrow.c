#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>

typedef unsigned __int128 u128;

static int stop_time_1(u128 n, int max_steps) {
    int steps = 0;
    while (n > 1 && steps < max_steps) {
        int r = (int)(n % 3);
        if (r == 0) n /= 3;
        else if (r == 1) n = (4 * n - 1) / 3;
        else n = (4 * n + 1) / 3;
        steps++;
    }
    return steps;
}

static uint64_t rng_state = 0xdeadbeefcafebabeULL;
static uint64_t xrand64(void) {
    uint64_t x = rng_state;
    x ^= x >> 12; x ^= x << 25; x ^= x >> 27;
    rng_state = x;
    return x * 0x2545F4914F6CDD1DULL;
}
static double urand(void) {
    return (double)(xrand64() >> 11) * (1.0 / 9007199254740992.0);
}

int main(int argc, char **argv) {
    // mode 0: real map stopping at n==1
    // mode 1: narrow-landing Markov walk: reflects at x < log3(4) (or stops when |x - log3(5)| < eps)
    // Wait: better — exact discrete-funnel Markov walk: starts at x = P + u, steps -1 (p=1/3) or +(log3(4)-1) (p=2/3),
    // stops when x <= log3(10) AND |x - log3(5)| < eps (if it drops below log3(5)-eps without hitting, reflect/bounce up by +(log3(4)-1) like small integers bouncing around!)
    int mode = atoi(argv[1]);
    int P_exp = atoi(argv[2]);
    int n_bins = 256;
    int per_bin = 20000;
    double eps = (argc > 3) ? atof(argv[3]) : 0.005;

    double log3_4 = log(4.0) / log(3.0);
    double log3_5 = log(5.0) / log(3.0);
    double step_up = log3_4 - 1.0;

    printf("bin,u_mid,mean_steps\n");
    for (int b = 0; b < n_bins; b++) {
        double u0 = (double)b / n_bins;
        double u1 = (double)(b + 1) / n_bins;
        double u_mid = 0.5 * (u0 + u1);
        double sum_s = 0.0;
        if (mode == 0) {
            long double lo = powl(3.0L, (long double)P_exp + u0);
            long double hi = powl(3.0L, (long double)P_exp + u1);
            long double span = hi - lo;
            for (int j = 0; j < per_bin; j++) {
                u128 n = (u128)(lo + span * (long double)urand());
                if (n < 2) n = 2;
                sum_s += stop_time_1(n, 20000);
            }
        } else {
            // Narrow-landing Markov walk: when x <= 2.5, if |x - log3(5)| < eps stop!
            // If x < 1.0, bounce back up (x += step_up) mimicking small integers staying >= 1.
            for (int j = 0; j < per_bin; j++) {
                double x = (double)P_exp + u_mid;
                int s = 0;
                while (s < 20000) {
                    if (fabs(x - log3_5) < eps) break;
                    if (x < 1.0) {
                        x += step_up;
                    } else if (urand() < (1.0 / 3.0)) {
                        x -= 1.0;
                    } else {
                        x += step_up;
                    }
                    s++;
                }
                sum_s += s;
            }
        }
        printf("%d,%.8f,%.6f\n", b, u_mid, sum_s / per_bin);
    }
    return 0;
}
