#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>

#define MAX_LIMBS 24
#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif

typedef unsigned __int128 u128;

typedef struct {
    uint64_t d[MAX_LIMBS];
    int len;
} BigInt;

static uint64_t rng_state = 0x9e3779b97f4a7c15ULL;
static inline uint64_t xrand64(void) {
    uint64_t x = rng_state;
    x ^= x >> 12; x ^= x << 25; x ^= x >> 27;
    rng_state = x;
    return x * 0x2545F4914F6CDD1DULL;
}
static inline double urand(void) {
    return (double)(xrand64() >> 11) * (1.0 / 9007199254740992.0);
}

// Construct random BigInt with log_p(n) = P + u (accurate to ~52 bits, random lower bits)
static void make_random_big(BigInt *n, double log2_val) {
    memset(n->d, 0, sizeof(n->d));
    int M = (int)floor(log2_val);
    if (M < 53) {
        uint64_t v = (uint64_t)llround(exp2(log2_val));
        if (v < 2) v = 2;
        n->d[0] = v;
        n->len = 1;
        return;
    }
    double frac = log2_val - (double)M; // in [0, 1)
    // top 53 bits: floor(2^52 * 2^frac) in [2^52, 2^53 - 1]
    uint64_t top53 = (uint64_t)floor(exp2(52.0 + frac));
    if (top53 < (1ULL << 52)) top53 = (1ULL << 52);
    if (top53 >= (1ULL << 53)) top53 = (1ULL << 53) - 1;

    int total_bits = M + 1;
    int limbs = (total_bits + 63) / 64;
    if (limbs > MAX_LIMBS - 2) {
        fprintf(stderr, "ERROR: log2_val=%.1f exceeds MAX_LIMBS\n", log2_val);
        exit(1);
    }
    for (int i = 0; i < limbs; i++) n->d[i] = xrand64();

    // Place top53 at bits [M-52 .. M]
    int lo_bit = M - 52;
    int lo_limb = lo_bit / 64;
    int lo_off = lo_bit % 64;
    // Clear bits >= lo_bit
    if (lo_off == 0) {
        n->d[lo_limb] = 0;
    } else {
        n->d[lo_limb] &= ((1ULL << lo_off) - 1ULL);
    }
    for (int i = lo_limb + 1; i < MAX_LIMBS; i++) n->d[i] = 0;

    // OR in top53 shifted by lo_off
    n->d[lo_limb] |= (top53 << lo_off);
    if (lo_off > 11) { // top53 has 53 bits, so if lo_off + 53 > 64 (i.e. lo_off > 11)
        n->d[lo_limb + 1] |= (top53 >> (64 - lo_off));
    }
    n->len = limbs;
    while (n->len > 1 && n->d[n->len - 1] == 0) n->len--;
}

static inline uint64_t big_mod(const BigInt *n, uint64_t p) {
    uint64_t rem = 0;
    for (int i = n->len - 1; i >= 0; i--) {
        rem = (uint64_t)((((u128)rem << 64) | n->d[i]) % p);
    }
    return rem;
}

static inline void big_div(BigInt *n, uint64_t p) {
    uint64_t rem = 0;
    for (int i = n->len - 1; i >= 0; i--) {
        u128 val = ((u128)rem << 64) | n->d[i];
        n->d[i] = (uint64_t)(val / p);
        rem = (uint64_t)(val % p);
    }
    while (n->len > 1 && n->d[n->len - 1] == 0) n->len--;
}

// Compute n = (a * n + r) / p, where r is small signed int and a*n + r == 0 (mod p)
static inline void big_mul_add_div(BigInt *n, uint64_t a, int64_t r, uint64_t p) {
    // First multiply by a
    uint64_t carry = 0;
    for (int i = 0; i < n->len; i++) {
        u128 prod = (u128)n->d[i] * a + carry;
        n->d[i] = (uint64_t)prod;
        carry = (uint64_t)(prod >> 64);
    }
    if (carry) {
        if (n->len >= MAX_LIMBS) { fprintf(stderr, "OVERFLOW!\n"); exit(2); }
        n->d[n->len++] = carry;
    }
    // Add signed r
    if (r > 0) {
        uint64_t add = (uint64_t)r;
        for (int i = 0; i < n->len && add; i++) {
            u128 s = (u128)n->d[i] + add;
            n->d[i] = (uint64_t)s;
            add = (uint64_t)(s >> 64);
        }
        if (add) n->d[n->len++] = add;
    } else if (r < 0) {
        uint64_t sub = (uint64_t)(-r);
        for (int i = 0; i < n->len && sub; i++) {
            if (n->d[i] >= sub) {
                n->d[i] -= sub;
                sub = 0;
            } else {
                n->d[i] = (uint64_t)((((u128)1 << 64) + n->d[i]) - sub);
                sub = 1;
            }
        }
    }
    // Divide by p
    big_div(n, p);
}

// Compute stopping time to n <= stop_thresh for map:
// map_id:
//   0: 3-adic (4n +- 1)/3, stop_thresh=1 (n==1)
//   1: 5-adic (6n + r)/5, r in {-2,-1,+1,+2} nearest mult of 5
//   2: 7-adic (8n + r)/7, r in {-3,-2,-1,+1,+2,+3} nearest mult of 7
//   3: 2-adic (3n + 1)/2 (standard Collatz)
//   4: 2-adic (3n - 1)/2 (minus Collatz)
static int run_trajectory(BigInt *n, int map_id, uint64_t stop_thresh, int max_steps) {
    uint64_t p, a;
    if (map_id == 0) { p = 3; a = 4; }
    else if (map_id == 1) { p = 5; a = 6; }
    else if (map_id == 2) { p = 7; a = 8; }
    else if (map_id == 3) { p = 2; a = 3; }
    else { p = 2; a = 3; }

    int steps = 0;
    // BigInt phase while len > 2
    while (n->len > 2 && steps < max_steps) {
        uint64_t rem = big_mod(n, p);
        if (rem == 0) {
            big_div(n, p);
        } else {
            int64_t r = 0;
            if (map_id == 0) { // (4n +- 1)/3: 4*1-1=3, 4*2+1=9
                r = (rem == 1) ? -1 : +1;
            } else if (map_id == 1) { // (6n + r)/5: 6n == n mod 5, so r = -rem if rem<=2 else 5-rem
                r = (rem <= 2) ? -(int64_t)rem : (int64_t)(5 - rem);
            } else if (map_id == 2) { // (8n + r)/7: 8n == n mod 7, so r = -rem if rem<=3 else 7-rem
                r = (rem <= 3) ? -(int64_t)rem : (int64_t)(7 - rem);
            } else if (map_id == 3) {
                r = +1;
            } else {
                r = -1;
            }
            big_mul_add_div(n, a, r, p);
        }
        steps++;
    }
    // Fast u128 phase
    u128 v = n->d[0];
    if (n->len == 2) v |= ((u128)n->d[1] << 64);
    while (v > stop_thresh && steps < max_steps) {
        uint64_t rem = (uint64_t)(v % p);
        if (rem == 0) {
            v /= p;
        } else {
            int64_t r = 0;
            if (map_id == 0) r = (rem == 1) ? -1 : +1;
            else if (map_id == 1) r = (rem <= 2) ? -(int64_t)rem : (int64_t)(5 - rem);
            else if (map_id == 2) r = (rem <= 3) ? -(int64_t)rem : (int64_t)(7 - rem);
            else if (map_id == 3) r = +1;
            else r = -1;
            v = (u128)((v * a) + (u128)r) / p; // safe since v > stop_thresh >= 1 and a*v+r > 0
            // Note: for signed r < 0 in u128:
            // Wait: casting negative int64_t to u128 wraps! Fix explicitly:
        }
        steps++;
    }
    return steps;
}

// Clean u128 helper without signed-cast bug
static int run_trajectory_clean(BigInt *n, int map_id, uint64_t stop_thresh, int max_steps) {
    uint64_t p, a;
    if (map_id == 0) { p = 3; a = 4; }
    else if (map_id == 1) { p = 5; a = 6; }
    else if (map_id == 2) { p = 7; a = 8; }
    else { p = 2; a = 3; }

    int steps = 0;
    while (n->len > 2 && steps < max_steps) {
        uint64_t rem = big_mod(n, p);
        if (rem == 0) {
            big_div(n, p);
        } else {
            int64_t r = 0;
            if (map_id == 0) r = (rem == 1) ? -1 : +1;
            else if (map_id == 1) r = (rem <= 2) ? -(int64_t)rem : (int64_t)(5 - rem);
            else if (map_id == 2) r = (rem <= 3) ? -(int64_t)rem : (int64_t)(7 - rem);
            else if (map_id == 3) r = +1;
            else r = -1;
            big_mul_add_div(n, a, r, p);
        }
        steps++;
    }
    u128 v = n->d[0];
    if (n->len == 2) v |= ((u128)n->d[1] << 64);
    while (v > stop_thresh && steps < max_steps) {
        // Guard against u128 overflow if v grows near 2^124
        if (v > ((u128)1 << 120)) {
            n->d[0] = (uint64_t)v;
            n->d[1] = (uint64_t)(v >> 64);
            n->len = 2;
            uint64_t rem = big_mod(n, p);
            if (rem == 0) big_div(n, p);
            else {
                int64_t r = 0;
                if (map_id == 0) r = (rem == 1) ? -1 : +1;
                else if (map_id == 1) r = (rem <= 2) ? -(int64_t)rem : (int64_t)(5 - rem);
                else if (map_id == 2) r = (rem <= 3) ? -(int64_t)rem : (int64_t)(7 - rem);
                else if (map_id == 3) r = +1;
                else r = -1;
                big_mul_add_div(n, a, r, p);
            }
            steps++;
            while (n->len > 2 && steps < max_steps) {
                uint64_t rem2 = big_mod(n, p);
                if (rem2 == 0) big_div(n, p);
                else {
                    int64_t r = 0;
                    if (map_id == 0) r = (rem2 == 1) ? -1 : +1;
                    else if (map_id == 1) r = (rem2 <= 2) ? -(int64_t)rem2 : (int64_t)(5 - rem2);
                    else if (map_id == 2) r = (rem2 <= 3) ? -(int64_t)rem2 : (int64_t)(7 - rem2);
                    else if (map_id == 3) r = +1;
                    else r = -1;
                    big_mul_add_div(n, a, r, p);
                }
                steps++;
            }
            v = n->d[0];
            if (n->len == 2) v |= ((u128)n->d[1] << 64);
            continue;
        }
        uint64_t rem = (uint64_t)(v % p);
        if (rem == 0) {
            v /= p;
        } else {
            int64_t r = 0;
            if (map_id == 0) r = (rem == 1) ? -1 : +1;
            else if (map_id == 1) r = (rem <= 2) ? -(int64_t)rem : (int64_t)(5 - rem);
            else if (map_id == 2) r = (rem <= 3) ? -(int64_t)rem : (int64_t)(7 - rem);
            else if (map_id == 3) r = +1;
            else r = -1;
            if (r >= 0) v = (v * a + (uint64_t)r) / p;
            else v = (v * a - (uint64_t)(-r)) / p;
        }
        steps++;
    }
    return steps;
}

int main(int argc, char **argv) {
    // Usage: padic_big <map_id> <P> <N_samples> <stop_thresh> <max_steps> <seed> <bins_out_csv_or_none> k1 k2 ...
    if (argc < 8) {
        fprintf(stderr, "Usage: %s map_id P N stop_thresh max_steps seed bins_csv k1 [k2 ...]\n", argv[0]);
        return 1;
    }
    int map_id = atoi(argv[1]);
    int P = atoi(argv[2]);
    int N = atoi(argv[3]);
    uint64_t stop_thresh = (uint64_t)strtoull(argv[4], NULL, 10);
    int max_steps = atoi(argv[5]);
    rng_state = (uint64_t)strtoull(argv[6], NULL, 10);
    const char *bins_csv = argv[7];

    int nk = argc - 8;
    int ks[64];
    for (int i = 0; i < nk && i < 64; i++) ks[i] = atoi(argv[8 + i]);

    double p_val = (map_id == 0) ? 3.0 : (map_id == 1) ? 5.0 : (map_id == 2) ? 7.0 : 2.0;
    double log2_p = log2(p_val);

    // Allocate arrays for u and T
    double *us = (double *)malloc(sizeof(double) * N);
    double *Ts = (double *)malloc(sizeof(double) * N);

    // 4096 bins for full FFT spectrum
    int NBINS = 4096;
    double *bin_sum = (double *)calloc(NBINS, sizeof(double));
    int *bin_cnt = (int *)calloc(NBINS, sizeof(int));

    int timeouts = 0;
    double sum_u = 0.0, sum_T = 0.0, sum_uu = 0.0, sum_uT = 0.0;
    BigInt n;
    for (int j = 0; j < N; j++) {
        // Stratified u in [0, 1)
        double u = ((double)j + urand()) / (double)N;
        double log2_val = ((double)P + u) * log2_p;
        make_random_big(&n, log2_val);
        int s = run_trajectory_clean(&n, map_id, stop_thresh, max_steps);
        if (s >= max_steps) timeouts++;
        us[j] = u;
        Ts[j] = (double)s;
        sum_u += u; sum_T += (double)s;
        sum_uu += u * u; sum_uT += u * (double)s;
        int b = (int)(u * NBINS);
        if (b >= NBINS) b = NBINS - 1;
        bin_sum[b] += (double)s;
        bin_cnt[b]++;
    }

    // OLS linear detrend: T_hat = alpha + beta * u
    double mean_u = sum_u / N;
    double mean_T = sum_T / N;
    double beta = (sum_uT - N * mean_u * mean_T) / (sum_uu - N * mean_u * mean_u);
    double alpha = mean_T - beta * mean_u;

    double var_resid = 0.0;
    for (int j = 0; j < N; j++) {
        double r = Ts[j] - (alpha + beta * us[j]);
        var_resid += r * r;
    }
    double std_resid = sqrt(var_resid / N);
    // Theoretical MC noise floor for unbinned Fourier amplitude: E[A_k] = sqrt(pi) * std_resid / sqrt(N)
    double se_amp = sqrt(2.0) * std_resid / sqrt((double)N); // Rayleigh scale: E[A] = sqrt(pi/2)*se_amp, wait: Var(C_k) = (2/N)*var_resid, so std(C_k) = std_resid * sqrt(2/N), E[A_k] = sqrt(pi/2)*std(C_k) = sqrt(pi/N)*std_resid

    printf("META map=%d P=%d N=%d stop=%llu timeouts=%d meanT=%.3f slope=%.3f std_resid=%.3f mc_noise=%.5f\n",
           map_id, P, N, (unsigned long long)stop_thresh, timeouts, mean_T, beta, std_resid,
           sqrt(M_PI / (double)N) * std_resid);

    // Exact unbinned Fourier projection for target k's
    for (int i = 0; i < nk; i++) {
        int k = ks[i];
        double C = 0.0, S = 0.0;
        double two_pi_k = 2.0 * M_PI * (double)k;
        for (int j = 0; j < N; j++) {
            double r = Ts[j] - (alpha + beta * us[j]);
            double ang = two_pi_k * us[j];
            C += r * cos(ang);
            S += r * sin(ang);
        }
        C *= 2.0 / N;
        S *= 2.0 / N;
        double A = sqrt(C * C + S * S);
        double phase = atan2(S, C);
        printf("HARM k=%d A=%.6f C=%.6f S=%.6f phase=%.5f snr=%.2f\n",
               k, A, C, S, phase, A / (sqrt(M_PI / (double)N) * std_resid));
    }

    if (strcmp(bins_csv, "none") != 0) {
        FILE *fp = fopen(bins_csv, "w");
        fprintf(fp, "bin,u_mid,mean_T,count\n");
        for (int b = 0; b < NBINS; b++) {
            double mT = (bin_cnt[b] > 0) ? (bin_sum[b] / bin_cnt[b]) : mean_T;
            fprintf(fp, "%d,%.8f,%.6f,%d\n", b, (b + 0.5) / NBINS, mT, bin_cnt[b]);
        }
        fclose(fp);
    }

    free(us); free(Ts); free(bin_sum); free(bin_cnt);
    return 0;
}
