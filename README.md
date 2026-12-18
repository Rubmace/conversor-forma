# El conversor de forma

> ⚠️ Nota técnica, no revisada por pares.

Análisis del obstáculo de verificación en la teoría IUT de Mochizuki.
Demostramos computacionalmente que no existe un parámetro continuo que
prediga la existencia de estructuras de forma no triviales.

## Resumen

Partiendo de la Conjetura ABC, identificamos el obstáculo central en la verificación de la teoría IUT de Mochizuki:
la compatibilidad (9-1) y la no-conmutatividad del hexágono de morfismos.
Formalizamos el objeto subyacente como "conversor de forma" y demostramos
computacionalmente que **no existe un parámetro continuo que prediga la
existencia de estructuras de forma no triviales**. El fenómeno solo aparece
en multiplicaciones que son (restricciones de) homomorfismos de anillos,
y no en ninguna generalización natural.


## Estructura

- [paper.md](paper.md) — Nota completa (secciones, teorema, resultados)
- [scripts/](scripts/) — Código Python (reproducir resultados)

## Requisitos

Python 3.8+, NumPy.

## Ejecutar

```bash
pip install numpy
python scripts/s16_sampling.py   
