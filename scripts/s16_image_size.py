#!/usr/bin/env python3
"""Clasificación por |Im(μ)|: ¿el tamaño de la imagen predice la compatibilidad?"""

import numpy as np
import random
import time
from collections import Counter, defaultdict

N = 16
S = np.arange(N)

def build_Zn(n):
    return np.array([[(x + y) % n for y in range(n)] for x in range(n)], dtype=np.int64)

def build_Za_Zb(a, b):
    total = a * b
    t = np.zeros((total, total), dtype=np.int64)
    for x in range(total):
        xa, xb = x % a, x // a
        for y in range(total):
            ya, yb = y % a, y // b
            t[x, y] = (xa + ya) % a + (xb + yb) % b * a
    return t

def build_Za_Zb_Zc(a, b, c):
    total = a * b * c
    t = np.zeros((total, total), dtype=np.int64)
    for x in range(total):
        xa, xb, xc = x % a, (x // a) % b, x // (a * b)
        for y in range(total):
            ya, yb, yc = y % a, (y // a) % b, y // (a * b)
            t[x, y] = (xa + ya) % a + (xb + yb) % b * a + (xc + yc) % c * a * b
    return t

def build_Z2_4():
    t = np.zeros((16, 16), dtype=np.int64)
    for x in range(16):
        for y in range(16):
            t[x, y] = x ^ y
    return t

groups = {
    "Z/16":          build_Zn(16),
    "Z/8×Z/2":       build_Za_Zb(8, 2),
    "Z/4×Z/4":       build_Za_Zb(4, 4),
    "Z/4×Z/2×Z/2":   build_Za_Zb_Zc(4, 2, 2),
    "Z/2^4":         build_Z2_4(),
}
group_names = list(groups.keys())
group_arrays = [groups[g] for g in group_names]

def check_all(mu):
    results = np.zeros(5, dtype=np.int32)
    for gi, add in enumerate(group_arrays):
        a = S[:, None, None]
        x = S[None, :, None]
        y = S[None, None, :]
        lhs = mu[a, add[x, y]]
        rhs = add[mu[a, x], mu[a, y]]
        results[gi] = (lhs != rhs).sum()
    return results

# Muestreo aleatorio
print("=" * 60)
print("MUESTREO ALEATORIO (200,000 tablas)")
print("Clasificación por |Im(μ)|")
print("=" * 60)
random.seed(7)
N_SAMPLES = 200_000
t0 = time.time()
by_image_size = defaultdict(lambda: Counter())
image_sizes_seen = Counter()

for _ in range(N_SAMPLES):
    mu = np.zeros((N, N), dtype=np.int64)
    mu[1, :] = S
    mu[:, 1] = S
    for i in range(2, N):
        for j in range(i, N):
            v = random.randint(0, N - 1)
            mu[i, j] = v
            mu[j, i] = v
    img = set(mu.flatten().tolist())
    k = len(img)
    image_sizes_seen[k] += 1
    results = check_all(mu)
    n_compat = int((results == 0).sum())
    by_image_size[k][n_compat] += 1

print(f"Tiempo: {time.time()-t0:.1f}s\n")
print(f"{'|Im|':>5} {'par':>6} {'N tablas':>10} {'0 formas':>10} {'1 forma':>10} {'2 formas':>10} {'3 formas':>10} {'4 formas':>10} {'5 formas':>10}")
print("-" * 85)
for k in sorted(image_sizes_seen.keys()):
    total = image_sizes_seen[k]
    c = by_image_size[k]
    par = k / N
    print(f"{k:>5} {par:>6.3f} {total:>10} {c.get(0,0):>10} {c.get(1,0):>10} {c.get(2,0):>10} {c.get(3,0):>10} {c.get(4,0):>10} {c.get(5,0):>10}")

# Muestreo dirigido sin identidad
print("\n" + "=" * 60)
print("MUESTREO DIRIGIDO: |Im(μ)| = k fijo (sin identidad)")
print("=" * 60)
for k_target in [2, 3, 4, 5, 6, 8, 12, 16]:
    N_TRIALS = 50_000
    compat_counts = Counter()
    t0 = time.time()
    for _ in range(N_TRIALS):
        T = {0, 1} | set(random.sample(range(2, N), k_target - 2))
        T_arr = np.array(sorted(T), dtype=np.int64)
        mu = np.zeros((N, N), dtype=np.int64)
        for i in range(N):
            for j in range(i, N):
                v = T_arr[random.randint(0, len(T_arr) - 1)]
                mu[i, j] = v
                mu[j, i] = v
        mu[0, :] = 0
        mu[:, 0] = 0
        actual_img = set(mu.flatten().tolist())
        if len(actual_img) != k_target: continue
        results = check_all(mu)
        n_compat = int((results == 0).sum())
        compat_counts[n_compat] += 1
    elapsed = time.time() - t0
    total_valid = sum(compat_counts.values())
    print(f"\n  |Im|={k_target:2d} (sin identidad): {total_valid} tablas válidas ({elapsed:.1f}s)")
    if total_valid > 0:
        for n in sorted(compat_counts.keys(), reverse=True):
            if compat_counts[n] > 0:
                print(f"    {n} formas compatibles: {compat_counts[n]} ({100*compat_counts[n]/total_valid:.2f}%)")
    else:
        print("    (ninguna tabla válida)")   
