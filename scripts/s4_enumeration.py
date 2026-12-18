#!/usr/bin/env python3
"""Rango de multiplicación para |S| = 4. Enumeración completa (256 tablas)."""

from itertools import product
from collections import Counter

S = [0, 1, 2, 3]

# Grupos abelianos de orden 4
add_Z4 = [[(x + y) % 4 for y in S] for x in S]
add_V4 = [
    [0, 1, 2, 3],
    [1, 0, 3, 2],
    [2, 3, 0, 1],
    [3, 2, 1, 0],
]
groups = {"Z/4": add_Z4, "Z/2×Z/2": add_V4}

def build_table(m22, m23, m32, m33):
    mu = [[0]*4 for _ in range(4)]
    for x in S:
        mu[1][x] = x
        mu[x][1] = x
    mu[2][2] = m22
    mu[2][3] = m23
    mu[3][2] = m32
    mu[3][3] = m33
    return mu

def check_distributivity(mu, add):
    violations = 0
    for a in S:
        for x in S:
            for y in S:
                if mu[a][add[x][y]] != add[mu[a][x]][mu[a][y]]:
                    violations += 1
    return violations

results = []
for m22, m23, m32, m33 in product(S, repeat=4):
    mu = build_table(m22, m23, m32, m33)
    row = {"mu": (m22, m23, m32, m33)}
    for name, add in groups.items():
        row[name] = check_distributivity(mu, add)
    results.append(row)

print(f"Total de tablas: {len(results)}\n")

compat_count = Counter()
for r in results:
    n_compat = sum(1 for g in groups if r[g] == 0)
    compat_count[n_compat] += 1

print("Distribución (nº de grupos compatibles):")
for n in sorted(compat_count, reverse=True):
    print(f"  {n} grupos compatibles: {compat_count[n]} tablas")

print("\n--- Ejemplos ---")
print("\nRígidas (0 grupos compatibles):")
count = 0
for r in results:
    if sum(1 for g in groups if r[g] == 0) == 0:
        print(f"  μ = {r['mu']}  (violaciones: Z/4={r['Z/4']}, V4={r['Z/2×Z/2']})")
        count += 1
        if count >= 5: break

print("\nCon 1 grupo compatible:")
count = 0
for r in results:
    if sum(1 for g in groups if r[g] == 0) == 1:
        which = [g for g in groups if r[g] == 0][0]
        print(f"  μ = {r['mu']}  (compatible con {which})")
        count += 1
        if count >= 5: break

print("\nCon 2 grupos compatibles (no rígidas):")
count = 0
for r in results:
    if sum(1 for g in groups if r[g] == 0) == 2:
        print(f"  μ = {r['mu']}  (compatible con ambos)")
        count += 1
        if count >= 5: break

print("\n--- Distribución del 'rango' (mín. violaciones) ---")
ranks = Counter()
for r in results:
    rank = min(r[g] for g in groups)
    ranks[rank] += 1
for rank in sorted(ranks):
    bar = "█" * (ranks[rank] // 5)
    print(f"  rango={rank:3d}: {ranks[rank]:3d} tablas  {bar}")   
