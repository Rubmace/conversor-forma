#!/usr/bin/env python3
"""Rango de multiplicación para |S| = 16. Muestreo aleatorio + perturbación local."""

import numpy as np
import random
import time
from collections import Counter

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

def check_distributivity(mu, add):
    a = S[:, None, None]
    x = S[None, :, None]
    y = S[None, None, :]
    lhs = mu[a, add[x, y]]
    rhs = add[mu[a, x], mu[a, y]]
    return int((lhs != rhs).sum())

# Muestreo aleatorio
print("=" * 60)
print("MUESTREO ALEATORIO (100,000 tablas)")
print("=" * 60)

random.seed(42)
N_SAMPLES = 100_000
t0 = time.time()
compat_counts = Counter()
ranks = []

for _ in range(N_SAMPLES):
    mu = np.zeros((N, N), dtype=np.int64)
    mu[1, :] = S
    mu[:, 1] = S
    for i in range(2, N):
        for j in range(i, N):
            v = random.randint(0, N - 1)
            mu[i, j] = v
            mu[j, i] = v
    row_ranks = [check_distributivity(mu, add) for add in groups.values()]
    n_compat = sum(1 for v in row_ranks if v == 0)
    compat_counts[n_compat] += 1
    ranks.append(min(row_ranks))

print(f"Tiempo: {time.time()-t0:.1f}s\n")
print("Distribución (nº de grupos compatibles):")
for n in sorted(compat_counts, reverse=True):
    print(f"  {n} grupos: {compat_counts[n]} / {N_SAMPLES} ({100*compat_counts[n]/N_SAMPLES:.4f}%)")

print(f"\nRango mínimo (mín. violaciones):")
rank_dist = Counter(ranks)
for r in sorted(rank_dist):
    print(f"  rango={r:3d}: {rank_dist[r]:5d}  {'█' * (rank_dist[r] // 2000)}")

# Perturbación local
print("\n" + "=" * 60)
print("PERTURBACIÓN LOCAL DE Z/16")
print("=" * 60)

mu_std = np.array([(a * b) % 16 for a in range(16) for b in range(16)]).reshape(16, 16)
print(f"\nZ/16 estándar:")
for name, add in groups.items():
    print(f"  con {name}: {check_distributivity(mu_std, add)} violaciones")

keeps = Counter()
breaks = Counter()
N_PERTURB = 50_000
t0 = time.time()

for _ in range(N_PERTURB):
    i = random.randint(2, 15)
    j = random.randint(i, 15)
    old = mu_std[i, j]
    new = random.randint(0, 15)
    if new == old: continue
    mu_std[i, j] = new
    mu_std[j, i] = new
    for name, add in groups.items():
        v = check_distributivity(mu_std, add)
        if v == 0: keeps[name] += 1
        else: breaks[name] += 1
    mu_std[i, j] = old
    mu_std[j, i] = old

print(f"\nTiempo: {time.time()-t0:.1f}s, {N_PERTURB} perturbaciones\n")
print("Probabilidad de que una perturbación MANTENGA compatibilidad:")
print(f"{'Grupo':<15} {'Mantiene':>10} {'Rompe':>10} {'P(mantiene)':>12}")
print("-" * 50)
for name in groups:
    total = keeps[name] + breaks[name]
    p = 100 * keeps[name] / total if total > 0 else 0
    print(f"{name:<15} {keeps[name]:>10} {breaks[name]:>10} {p:>11.4f}%")   
