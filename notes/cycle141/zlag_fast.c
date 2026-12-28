#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <string.h>

// Reads a binary file of sequences: int32 n_seqs, int32 K, then for each seq: int32 L, int16[L]
// Outputs: for each band (0..3) and pair (a,b), kf and nt; plus 500 protein-reversal null rmsZ!
int main(int argc, char **argv) {
    if (argc < 3) return 1;
    FILE *f = fopen(argv[1], "rb");
    if (!f) { perror("open"); return 1; }
    int n_perms = atoi(argv[2]);
    int32_t n_seqs, K;
    if (fread(&n_seqs, 4, 1, f) != 1 || fread(&K, 4, 1, f) != 1) return 2;

    int32_t *lens = malloc(sizeof(int32_t) * n_seqs);
    int16_t **seqs = malloc(sizeof(int16_t*) * n_seqs);
    for (int s = 0; s < n_seqs; s++) {
        if (fread(&lens[s], 4, 1, f) != 1) return 3;
        seqs[s] = malloc(sizeof(int16_t) * lens[s]);
        if (fread(seqs[s], 2, lens[s], f) != (size_t)lens[s]) return 4;
    }
    fclose(f);

    int KK = K * K;
    int64_t *kf = calloc(4 * KK, sizeof(int64_t));
    int64_t *nt = calloc(4 * KK, sizeof(int64_t));
    // Per-sequence net_fwd = 2*kf - nt for exact protein-reversal permutation null!
    int32_t *seq_diff = NULL;
    if (n_perms > 0) seq_diff = calloc((size_t)n_seqs * 4 * KK, sizeof(int32_t));

    // Temp arrays for positions
    int maxL = 0;
    for (int s = 0; s < n_seqs; s++) if (lens[s] > maxL) maxL = lens[s];
    int *prev_pos = malloc(sizeof(int) * K);
    int *next_pos = malloc(sizeof(int) * K);
    int *d_prev = malloc(sizeof(int) * (size_t)maxL * K);

    for (int s = 0; s < n_seqs; s++) {
        int L = lens[s];
        int16_t *arr = seqs[s];
        for (int b = 0; b < K; b++) prev_pos[b] = -1;
        for (int i = 0; i < L; i++) {
            int a = arr[i];
            if (a >= 0 && a < K) {
                for (int b = 0; b < K; b++) d_prev[(size_t)i * K + b] = (prev_pos[b] >= 0) ? (i - prev_pos[b]) : -1;
                prev_pos[a] = i;
            }
        }
        for (int b = 0; b < K; b++) next_pos[b] = -1;
        int32_t *sd = n_perms > 0 ? (seq_diff + (size_t)s * 4 * KK) : NULL;
        for (int i = L - 1; i >= 0; i--) {
            int a = arr[i];
            if (a >= 0 && a < K) {
                for (int b = 0; b < K; b++) {
                    if (b == a) continue;
                    int dp = d_prev[(size_t)i * K + b];
                    int np = next_pos[b];
                    if (dp > 0 && np >= 0) {
                        int dn = np - i;
                        if (dn != dp) {
                            int fwd = (dn < dp) ? 1 : 0;
                            int dmin = fwd ? dn : dp;
                            int idx = a * K + b;
                            int sgn = fwd ? 1 : -1;
                            kf[0 * KK + idx] += fwd;
                            nt[0 * KK + idx] += 1;
                            if (sd) sd[0 * KK + idx] += sgn;
                            int band = (dmin == 1) ? 1 : (dmin <= 5 ? 2 : 3);
                            kf[band * KK + idx] += fwd;
                            nt[band * KK + idx] += 1;
                            if (sd) sd[band * KK + idx] += sgn;
                        }
                    }
                }
                next_pos[a] = i;
            }
        }
    }

    // Write binary output: kf[4*KK], nt[4*KK], then if n_perms>0: obs_rms[4], null_mean[4], null_max[4], null_p[4]
    FILE *out = fopen(argv[3], "wb");
    fwrite(kf, sizeof(int64_t), 4 * KK, out);
    fwrite(nt, sizeof(int64_t), 4 * KK, out);

    if (n_perms > 0) {
        double obs_rms[4], null_mean[4] = {0}, null_max[4] = {0}, null_p[4] = {0};
        int n_pairs = K * (K - 1) / 2;
        for (int band = 0; band < 4; band++) {
            double s2 = 0;
            for (int a = 0; a < K; a++) for (int b = a + 1; b < K; b++) {
                int64_t n = nt[band * KK + a * K + b];
                int64_t k = kf[band * KK + a * K + b];
                double z = n > 0 ? (2.0 * k - n) / sqrt((double)n) : 0.0;
                s2 += z * z;
            }
            obs_rms[band] = sqrt(s2 / n_pairs);
        }
        uint64_t rng = 12345678901234567ULL;
        int64_t *acc = malloc(sizeof(int64_t) * 4 * KK);
        for (int p = 0; p < n_perms; p++) {
            memset(acc, 0, sizeof(int64_t) * 4 * KK);
            for (int s = 0; s < n_seqs; s++) {
                rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17;
                int flip = (rng & 1) ? 1 : -1;
                int32_t *sd = seq_diff + (size_t)s * 4 * KK;
                for (int j = 0; j < 4 * KK; j++) acc[j] += flip * sd[j];
            }
            for (int band = 0; band < 4; band++) {
                double s2 = 0;
                for (int a = 0; a < K; a++) for (int b = a + 1; b < K; b++) {
                    int64_t n = nt[band * KK + a * K + b];
                    double z = n > 0 ? (double)acc[band * KK + a * K + b] / sqrt((double)n) : 0.0;
                    s2 += z * z;
                }
                double r = sqrt(s2 / n_pairs);
                null_mean[band] += r / n_perms;
                if (r > null_max[band]) null_max[band] = r;
                if (r >= obs_rms[band]) null_p[band] += 1.0 / n_perms;
            }
        }
        fwrite(obs_rms, sizeof(double), 4, out);
        fwrite(null_mean, sizeof(double), 4, out);
        fwrite(null_max, sizeof(double), 4, out);
        fwrite(null_p, sizeof(double), 4, out);
        free(acc);
    }
    fclose(out);
    return 0;
}
