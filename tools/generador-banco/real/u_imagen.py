"""Análisis de la imagen (UNAL): figuras en cuadrícula generadas y verificadas por código."""
import random
from base import QK
N = 4
rnd = random.Random(500)
key = lambda g: "".join(map(str, g))
def rand_grid(p=0.45):
    while True:
        g = [1 if rnd.random() < p else 0 for _ in range(N * N)]
        if 4 <= sum(g) <= 11: return g
def at(g, r, c): return g[r * N + c]
def rot(g): return [at(g, N - 1 - c, r) for r in range(N) for c in range(N)]      # 90° horario
def flipv(g): return [at(g, r, N - 1 - c) for r in range(N) for c in range(N)]     # eje vertical
def fliph(g): return [at(g, N - 1 - r, c) for r in range(N) for c in range(N)]     # eje horizontal
def OR(a, b): return [x | y for x, y in zip(a, b)]
def XOR(a, b): return [x ^ y for x, y in zip(a, b)]
def mutate(g):
    h = g[:]; i = rnd.randrange(N * N); h[i] ^= 1; return h

def build(id, n, q, figs, correct, distract, e, h):
    opts, seen = [correct], {key(correct)}
    pool = distract[:]
    while len(opts) < 4:
        d = pool.pop(0) if pool else mutate(correct)
        if key(d) not in seen and sum(d) > 0: opts.append(d); seen.add(key(d))
    order = list(range(4)); rnd.shuffle(order)
    grids = [opts[i] for i in order]; k = order.index(0)
    QK(id, "AI", "u-img", n, q, ["Figura A", "Figura B", "Figura C", "Figura D"], k, e, h,
       g={"type": "grids", "n": N, "show": figs, "opts": grids})

i = 101
H_SUP = "Superposición: una casilla queda sombreada si está sombreada en CUALQUIERA de las figuras. Revisa casilla por casilla, fila por fila."
for _ in range(5):
    a, b = rand_grid(.3), rand_grid(.3); c = OR(a, b)
    build(f"u-{i:03d}", 2, "Identifique la figura que resulta al superponer las dos figuras de la izquierda (las casillas sombreadas de ambas se conservan).",
          [{"label": "Figura 1", "cells": a}, {"label": "Figura 2", "cells": b}], c, [XOR(a, b), a, mutate(c), b],
          "Al superponer se conservan todas las casillas sombreadas de las dos figuras.", H_SUP); i += 1
H_SIM = "Simetría respecto a un eje: cada casilla se refleja a la misma distancia al otro lado del eje, como en un espejo."
for j in range(5):
    a = rand_grid(); vert = j % 2 == 0
    c = flipv(a) if vert else fliph(a)
    build(f"u-{i:03d}", 2, f"Identifique la figura que se obtiene al reflejar la figura de la izquierda respecto a un eje {'vertical' if vert else 'horizontal'}.",
          [{"label": "Modelo", "cells": a, "axis": "v" if vert else "h"}], c, [fliph(a) if vert else flipv(a), rot(a), rot(rot(a)), mutate(c)],
          f"Cada casilla cambia de lado respecto al eje {'vertical (izquierda ↔ derecha)' if vert else 'horizontal (arriba ↔ abajo)'}.", H_SIM); i += 1
H_ROT = "Rotación de 90° horario: la fila de arriba pasa a ser la columna de la derecha. Sigue una casilla «ancla» (por ejemplo, una esquina)."
for j in range(5):
    a = rand_grid(); times = [1, 1, 2, 3, 1][j]; c = a
    for _ in range(times): c = rot(c)
    nombre = {1: "90° en el sentido de las manecillas del reloj", 2: "180°", 3: "90° en sentido contrario a las manecillas del reloj"}[times]
    build(f"u-{i:03d}", 3, f"Identifique la figura que se obtiene al girar la figura de la izquierda {nombre}.",
          [{"label": "Modelo", "cells": a}], c, [flipv(a), fliph(a), rot(c), rot(rot(c)), mutate(c)],
          f"Girar {nombre} lleva cada casilla a la posición que indica la rotación; las reflexiones (espejo) no son giros.", H_ROT); i += 1
H_DIF = "«No es igual al modelo»: las figuras iguales son el modelo GIRADO. La diferente es la que solo se obtiene con un espejo o cambiando casillas."
for j in range(5):
    while True:
        a = rand_grid()
        rots = [a, rot(a), rot(rot(a)), rot(rot(rot(a)))]
        m = flipv(a)
        if len({key(r) for r in rots}) == 4 and key(m) not in {key(r) for r in rots}: break
    # correcta = la reflejada (no es igual); distractores = rotaciones
    build(f"u-{i:03d}", 3, "Identifique la figura que NO es igual al modelo de la izquierda (las demás son el modelo girado).",
          [{"label": "Modelo", "cells": a}], m, [rots[1], rots[2], rots[3]],
          "Tres opciones son el modelo girado; la correcta es su imagen en espejo, que ningún giro produce.", H_DIF); i += 1
