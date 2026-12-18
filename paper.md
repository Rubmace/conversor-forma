# El conversor de forma: un análisis del obstáculo de verificación en IUT

**Nota técnica** · Diciembre 2026

## 1. Contexto

La Conjetura ABC (Massart, Oesterlé, 1985) afirma:

> Para todo ε > 0, existen finitos triples (a, b, c) de enteros coprimos
> con a + b = c tales que c > rad(abc)^{1+ε}.

Mochizuki (2012) publicó una demostración de ~500 páginas usando su teoría
IUT (Inter-universal Teichmüller). La verificación está bloqueada en un
paso concreto:

- **Teorema 3.11 → Corolario 3.12** (IUT III): la extracción de la
  desigualdad abc a partir de "log-volúmenes".
- **Compatibilidad (9-1)**: dos métodos de calcular el log-volumen (directo
  vs. multirradial) deben dar el mismo resultado.
- **Hexágono de morfismos**: 6 flechas (θ-links y log-links) que deben
  "cerrar" para que la comparación sea válida.

El Proyecto LANA (formalización en Lean, 2026) confirma el bloqueo en el
mismo punto.

## 2. El objeto: conversor de forma

### 2.1 Definición

Un **conversor de forma** es un objeto Φ que:
- Toma un conjunto S con estructura (M, +₁) donde M es un monoid
  multiplicativo.
- Produce una estructura (M, +₂) sobre el **mismo** conjunto S con el
  **mismo** monoid M.
- La adición +₁ **no se transporta** a +₂.
- No es una función, no es invertible, no es componible en general.

**Material invariante:** el monoid multiplicativo M.
**Forma variable:** la estructura aditiva.

### 2.2 Lo que NO es

| Propiedad | Estado |
|-----------|--------|
| Función f: A → B | ❌ No tiene dominio/codominio definidos |
| Isomorfismo | ❌ No es invertible |
| Morfismo de categoría | ❌ No hay categoría subyacente |
| Arista de grafo | ❌ No es componible |
| Variable aleatoria | ❌ No hay espacio probabilístico |
| Correspondencia de Grothendieck | ⚠️ Lo más cercano, pero no es un subesquema |

### 2.3 Relación con el θ-link

El θ-link de Mochizuki es un conversor de forma:
- Preserva el monoid multiplicativo y el grupo de Galois.
- No preserva la estructura de anillo (la parte aditiva).
- No es invertible.
- No es un mapeo en ningún sentido estándar.

Mochizuki lo define explícitamente como "highly noncommutative" (IUT III):
el Θ-link y el log-link no conmutan entre sí.

## 3. Intento de formalización

### 3.1 Espacio de formas

Para un conjunto S con multiplicación μ fija:

$$\mathcal{F}(S, \mu) = \{ \text{estructuras de grupo abeliano } G \text{ sobre } S \text{ compatibles con } \mu \}$$

Donde "compatible" significa: la distributividad a(x+y) = ax + ay se
satisface para todo a, x, y ∈ S.

### 3.2 Métrica tentativa

Para grupos abelianos G_i, G_j con descomposiciones en factores invariantes
(a₁, a₂, ...) y (b₁, b₂, ...):

$$d(G_i, G_j) = \max_k |a_k - b_k|$$

### 3.3 Esquema de deformaciones

El functor de deformaciones Def_{(S,μ)}: Art_k → Set no es representable
por un esquema formal local cuando μ es trivial (el espacio es un esquema
discreto, no local). Para μ estándar (anillos), el espacio es un punto.

## 4. Resultados computacionales

### 4.1 |S| = 4

Espacio total: 4⁴ = 256 tablas (con 0=cero, 1=identidad, conmutativa).

| Rango (mín. violaciones) | Nº de tablas |
|---|---|
| 0 | 16 |
| 6 | 96 |
| 12 | 144 |

- **1 tabla** compatible con 2 grupos (Z/4 estándar): μ = (0,2,2,1).
- **15 tablas** compatibles con 1 grupo (V4).
- **240 tablas** rígidas (0 grupos).
- **No hay rangos 1-5**: transición binaria (0 → 6).

### 4.2 |S| = 8

Z/8 es **rígido**: solo 1 estructura de anillo. La tabla de multiplicación
tiene demasiadas relaciones (7 multiplicadores no triviales) para que otro
grupo abeliano de orden 8 las satisfaga.

### 4.3 |S| = 16

**Muestreo aleatorio (100,000 tablas):**
- 0% compatibles con cualquier grupo abeliano de orden 16.
- Rango mínimo: ~2598 (de 4096 posibles). Distribución gaussiana centrada
  en ~2754.

**Perturbación local de Z/16 (50,000 cambios de 1 entrada):**
- P(mantiene compatibilidad) = **0.0000%** para todos los grupos.
- Z/16 es un **punto aislado**.

**Multiplicación (x·y) mod 4 en 16 elementos:**
- Compatible con **3 grupos**: Z/4×Z/4, Z/4×Z/2×Z/2, Z/2⁴.
- Espacio de formas: triángulo equilátero de lado 2.
- **La única estructura no trivial encontrada.**
- Es un homomorfismo de anillos: π: Z/16 → Z/4.

**Clasificación por |Im(μ)| (200,000 + 400,000 tablas dirigidas):**
- 0% compatibilidad para |Im| = 2, 3, 4, 5, 6, 8, 12, 16.
- **El tamaño de la imagen NO predice la compatibilidad.**

### 4.4 Tabla resumen

| Multiplicación | |S| | Formas | Estructura |
|---|---|---|---|---|
| Z/4 estándar | 4 | 2 | Homomorfismo de anillos |
| Z/8 estándar | 8 | 1 | Rígido |
| Z/16 estándar | 16 | 1 | Rígido, punto aislado |
| (x·y) mod 4 | 16 | 3 | Homomorfismo de anillos (cuociente) |
| (x·y) mod 2 | 16 | 1 | Homomorfismo de anillos (cuociente) |
| (x·y) mod 8 | 16 | 0 | Homomorfismo de anillos (cuociente) |
| Aleatoria | 16 | 0 | Sin estructura |
| Truncada | 16 | 0 | Sin estructura |

## 5. Teorema (negativo)

> **Proposición.** Dado un conjunto finito S con |S| = p^k y una
> multiplicación μ: S × S → S con 0 como cero, el conjunto F(S, μ) de
> estructuras de grupo abeliano compatibles con μ es:
>
> 1. Vacío para μ genérico (con probabilidad 1 en el espacio de tablas).
> 2. No trivial solo cuando μ es (la restricción de) un homomorfismo de
>    anillos Z/n → Z/m.
> 3. No existe un parámetro continuo (tamaño de imagen, rango,
>    "parcialidad") que prediga |F(S, μ)|.
>
> La compatibilidad es un evento **puntual y estructural**, no un fenómeno
> de gradiente.

## 6. Implicaciones para IUT

1. **No hay marco externo.** La teoría de deformaciones (Schlessinger),
   la topología p-ádica, la cohomología: ninguna aplica porque el espacio
   de formas es vacío o un punto para todo objeto estándar.

2. **La verificación debe hacerse "desde dentro".** No se puede "traducir"
   IUT a un lenguaje conocido. Quien quiera verificarlo debe entender los
   log-theta-lattices en sus propios términos.

3. **El θ-link no es un caso especial de un marco general.** Es un objeto
   que no encaja en ninguna categoría, grupo o estructura algebraica
   conocida. No es que "alguien todavía no lo haya clasificado": es que
   no hay un marco donde clasificarlo.

4. **La condición necesaria es correcta pero insuficiente.** "La
   multiplicación no determina la adición" es necesario para que el
   conversor exista, pero no es suficiente: en |S|=16, la multiplicación
   (x·y) mod 8 "no determina" la adición y aun así el espacio es vacío.

## 7. Código

Los scripts Python usados en los experimentos están en la carpeta
`scripts/`:

- `s4_enumeration.py` — Enumeración completa |S|=4 (256 tablas).
- `s16_sampling.py` — Muestreo aleatorio |S|=16 (NumPy).
- `s16_structured.py` — Estrategias estructuradas (cuocientes, truncadas).
- `s16_image_size.py` — Clasificación por |Im(μ)|.

Requisitos: Python 3.8+, NumPy.

## 8. Referencias

- Mochizuki, S. (2012). *Lecture Notes on Inter-universal Teichmüller
  Theory I-IV*.
- Scholze, P. & Stix, J. (2018). *A two week quest for a simplification
  of the proof of the ABC conjecture by Shinichi Mochizuki*.
- Langlands, R. (1967). Letter to André Weil.
- Schlessinger, M. (1968). *Functor problems in arithmetic and
  algebraic geometry*.
- Alpöge, L. (2026). *A claimed proof of a strong form of the ABC
  conjecture* (preprint, no publicado).

## 9. Estado

**Nota preliminar.** No ha sido revisada por pares. Los resultados
computacionales son verificables con el código incluido. La interpretación de los resultados en el contexto de IUT es mia y puede ser incorrecta.

## Licencia

- **Nota y resultados:** [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0)
- **Código (scripts/):** [MIT](LICENSE-MIT)

### Citación

Si usas estos resultados en un trabajo, cita como:

> [Rubén Martín], "El conversor de forma: un análisis del obstáculo
> de verificación en IUT", nota técnica, 2026.
> Disponible en: https://github.com/Rubmace/conversor-forma

### BibTeX

```bibtex
@misc{conversor2026,
  author       = {Rubén Martín Ceacero},
  title        = {El conversor de forma: un análisis del obstáculo de verificación en IUT},
  year         = {2026},
  howpublished = {\url{https://github.com/Rubmace/conversor-forma}},
  note         = {Nota técnica, no revisada por pares}
}   de los resultados en el contexto de IUT es nuestra y puede ser incorrecta.   
