#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

#define MAXN 10000001
static int32_t d_cnt[MAXN];
static int8_t mu[MAXN];
static int32_t spf[MAXN];

int main(void) {
    // Divisor count d(n) up to 10^6 (and 10^7)
    for (int i = 1; i < MAXN; i++) {
        for (int j = i; j < MAXN; j += i) d_cnt[j]++;
    }
    // Mobius function mu(n) via linear sieve up to 10^7
    mu[1] = 1;
    int *primes = (int*)malloc(sizeof(int) * 700000);
    int n_pr = 0;
    for (int i = 2; i < MAXN; i++) {
        if (!spf[i]) {
            spf[i] = i;
            primes[n_pr++] = i;
            mu[i] = -1;
        }
        for (int k = 0; k < n_pr; k++) {
            int p = primes[k];
            long long v = (long long)i * p;
            if (v >= MAXN) break;
            spf[v] = p;
            if (i % p == 0) { mu[v] = 0; break; }
            else { mu[v] = -mu[i]; }
        }
    }
    // Mertens M(n) zero-crossings: positions where M(n) == 0
    int32_t *m_zeros = (int32_t*)malloc(sizeof(int32_t) * 200000);
    int n_mz = 0;
    int64_t M = 0;
    for (int i = 1; i < MAXN; i++) {
        M += mu[i];
        if (M == 0) {
            if (n_mz < 200000) m_zeros[n_mz++] = i;
        }
    }
    FILE *fp = fopen("/workspace/axiom-zero/notes/cycle137/ls1_arith.bin", "wb");
    fwrite(d_cnt, sizeof(int32_t), 1000001, fp);
    fwrite(&n_mz, sizeof(int32_t), 1, fp);
    fwrite(m_zeros, sizeof(int32_t), n_mz, fp);
    fclose(fp);
    printf("Done LS1 C. M(1e7)=%lld, n_mertens_zeros=%d, d(720)=%d\n", (long long)M, n_mz, d_cnt[720]);
    free(primes); free(m_zeros);
    return 0;
}
