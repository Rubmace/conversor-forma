#!/usr/bin/env python3
"""Estrategias estructuradas: cuocientes, truncadas, perturbación dirigida."""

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

# Estrategia 1: Cuocientes
print("=" * 60)
print("ESTRATEGIA 1: CUOCIENTES μ(x,y) = (x mod n)*(y mod n) mod n")
print("=" * 60)
for n in [2, 4, 8]:
    mu = np.zeros((N, N), dtype=np.int64)
    for x in range(N):
        for y in range(N):
            mu[x, y] = (x % n) * (y % n) % n
    results = {name: check_distributivity(mu, add) for name, add in groups.items()}
    n_compat = sum(1 for v in results.values() if v == 0)
    print(f"\n  n={n}:")
    for name, v in results.items():
        marker = "✅" if v == 0 else "❌"
        print(f"    {marker} {name:<15} {v:5d} violaciones")
    print(f"    → {n_compat} grupos compatibles")

# Estrategia 2: Truncada
print("\n" + "=" * 60)
print("ESTRATEGIA 2: TRUNCADA μ(x,y) = x*y si x,y<k, else 0")
print("=" * 60)
for k in [2, 4, 8]:
    mu = np.zeros((N, N), dtype=np.int64)
    for x in range(k):
        for y in range(k):
            mu[x, y] = (x * y) % k
    results = {name: check_distributivity(mu, add) for name, add in groups.items()}
    n_compat = sum(1 for v in results.values() if v == 0)
    print(f"\n  k={k}:")
    for name, v in results.items():
        marker = "✅" if v == 0 else "❌"
        print(f"    {marker} {name:<15} {v:5d} violaciones")
    print(f"    → {n_compat} grupos compatibles")

# Estrategia 3: (x*y) mod 4
print("\n" + "=" * 60)
print("ESTRATEGIA 3: μ(x,y) = (x*y) mod 4")
print("=" * 60)
mu = np.zeros((N, N), dtype=np.int64)
for x in range(N):
    for y in range(N):
        mu[x, y] = (x * y) % 4
results = {name: check_distributivity(mu, add) for name, add in groups.items()}
n_compat = sum(1 for v in results.values() if v == 0)
print(f"\n  μ(x,y) = (x*y) mod 4:")
for name, v in results.items():
    marker = "✅" if v == 0 else "❌"
    print(f"    {marker} {name:<15} {v:5d} violaciones")
print(f"  → {n_compat} grupos compatibles")

# Estrategia 5: Perturbar Z/16 en k entradas
print("\n" + "=" * 60)
print("ESTRATEGIA 5: PERTURBAR Z/16 EN k ENTRADAS (k=2,3,4,5)")
print("=" * 60)
random.seed(123)
mu_std = np.array([(a * b) % 16 for a in range(16) for b in range(16)]).reshape(16, 16)
free_entries = [(i, j) for i in range(2, 16) for j in range(i, 16)]
print(f"Entradas libres: {len(free_entries)}\n")

for k_perturb in [2, 3, 4, 5]:
    N_TRIALS = 20_000
    found = 0
    t0 = time.time()
    for _ in range(N_TRIALS):
        mu = mu_std.copy()
        idx = random.sample(range(len(free_entries)), k_perturb)
        for idx_i in idx:
            i, j = free_entries[idx_i]
            new_val = random.randint(0, 15)
            if new_val != mu[i, j]:
                mu[i, j] = new_val
                mu[j, i] = new_val
        v_z16 = check_distributivity(mu, groups["Z/16"])
        if v_z16 != 0: continue
        for name, add in groups.items():
            if name == "Z/16": continue
            v = check_distributivity(mu, add)
            if v == 0:
                found += 1
                print(f"\n  ¡HIT! k={k_perturb}: compatible con Z/16 Y {name}")
                break
    print(f"  k={k_perturb}: {found}/{N_TRIALS} hits  ({time.time()-t0:.1f}s)")   
