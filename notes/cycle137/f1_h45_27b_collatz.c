#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

#define MAXN 10000001
static int32_t t_plus[MAXN];
static int32_t t_minus[MAXN];
static int32_t sig_plus[MAXN];
static int32_t sig_minus[MAXN];

static inline int in_minus_cycle(uint64_t x) {
    return (x == 1 || x == 5 || x == 17);
}

int main(void) {
    // 3n+1 total stopping time T_+(n) and first-drop time sig_+(n)
    t_plus[1] = 0;
    for (int n = 2; n < MAXN; n++) {
        uint64_t x = (uint64_t)n;
        int steps = 0;
        int dropped = 0;
        while (x != 1) {
            if (x < (uint64_t)n && t_plus[x] >= 0 && dropped) {
                steps += t_plus[x];
                break;
            }
            if (x & 1ULL) {
                x = 3ULL * x + 1ULL;
            } else {
                x >>= 1;
            }
            steps++;
            if (!dropped && x < (uint64_t)n) {
                sig_plus[n] = steps;
                dropped = 1;
                if (x < MAXN && t_plus[x] >= 0) {
                    steps += t_plus[x];
                    break;
                }
            }
        }
        t_plus[n] = steps;
    }

    // 3n-1 total stopping time to {1, 5, 17} and first-drop time sig_-(n)
    for (int i = 0; i < MAXN; i++) t_minus[i] = -1;
    t_minus[1] = 0; t_minus[5] = 0; t_minus[17] = 0;
    int max_iter_hits = 0;
    for (int n = 2; n < MAXN; n++) {
        if (t_minus[n] >= 0) { sig_minus[n] = 0; continue; }
        uint64_t x = (uint64_t)n;
        int steps = 0;
        int dropped = 0;
        while (!in_minus_cycle(x)) {
            if (x & 1ULL) {
                x = 3ULL * x - 1ULL;
            } else {
                x >>= 1;
            }
            steps++;
            if (steps > 100000) { max_iter_hits++; break; }
            if (!dropped && x < (uint64_t)n) {
                sig_minus[n] = steps;
                dropped = 1;
            }
            if (x < (uint64_t)n && t_minus[x] >= 0) {
                steps += t_minus[x];
                break;
            }
        }
        t_minus[n] = steps;
        if (!dropped) sig_minus[n] = steps;
    }

    FILE *fp = fopen("/workspace/axiom-zero/notes/cycle137/collatz_1e7.bin", "wb");
    fwrite(t_plus, sizeof(int32_t), MAXN, fp);
    fwrite(t_minus, sizeof(int32_t), MAXN, fp);
    fwrite(sig_plus, sizeof(int32_t), MAXN, fp);
    fwrite(sig_minus, sizeof(int32_t), MAXN, fp);
    fclose(fp);
    printf("Done. max_iter_hits=%d, T+(27)=%d, T-(27)=%d, T-(7)=%d\n",
           max_iter_hits, t_plus[27], t_minus[27], t_minus[7]);
    return 0;
}
