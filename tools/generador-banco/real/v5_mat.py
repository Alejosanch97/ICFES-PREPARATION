"""Matemáticas v5: preguntas con figura (geometría, plano, gráficas). Todas con figura SVG o gráfica."""
import math
from base import Q
from figs import *

HG = "Divide la figura en piezas conocidas y anota cada medida sobre el dibujo antes de operar."
HP = "Pitágoras: c² = a² + b². Busca el triángulo rectángulo escondido en la figura (escaleras, diagonales, alturas)."
HA = "Ángulos: en un triángulo suman 180°; los opuestos por el vértice son iguales; entre paralelas, los alternos internos son iguales."
HC = "En el plano: pendiente = cambio en y ÷ cambio en x. Cuenta cuadritos en la figura en lugar de adivinar."
HE = "Lee primero el título, los ejes y la escala. Luego ubica exactamente el dato que pide la pregunta."

# 1. Ventana: rectángulo + semicírculo
g = svg(300, 210, rect(70, 90, 160, 100, "#dfe7fb") + path("M70 90 A80 80 0 0 1 230 90", "#dfe7fb") + line(70, 90, 230, 90, GRAY, 1, "4 3")
        + t(150, 205, "160 cm") + t(248, 145, "100 cm", anchor="start"), "Ventana")
Q("m5-001", "FE", "m-geo", 2, "Una ventana tiene la forma de la figura: un rectángulo de 160 cm × 100 cm y un semicírculo encima. ¿Cuál es su área aproximada? (usa π ≈ 3,14)", [
  "26.048 cm²", "16.000 cm²", "36.096 cm²", "20.024 cm²"],
  "Rectángulo: 160 × 100 = 16.000. Semicírculo de radio 80: (3,14 × 80²) ÷ 2 = 10.048. Total = 26.048 cm².", HG, g=g)
Q("m5-002", "AR", "m-geo", 3, "Para la ventana de la figura (rectángulo de 160 × 100 cm y semicírculo), Pablo calcula el área del semicírculo como π × 160² ÷ 2. Su error es", [
  "usar el diámetro (160) como si fuera el radio; el radio es 80 cm.", "dividir entre 2, porque el semicírculo es un círculo completo.", "usar π en lugar de 2π.", "no tener en cuenta el rectángulo."],
  "El área del círculo usa el radio: π·r². Con r = 80 el semicírculo mide π·6.400/2.", HG, g=g)

# 2. Región sombreada: cuadrado menos círculo
g = svg(220, 220, rect(20, 20, 180, 180, "#c93b3b33") + circle(110, 110, 90, "#fff") + t(110, 214, "lado = 10 cm"), "Región sombreada")
Q("m5-003", "FE", "m-geo", 2, "La figura muestra un círculo inscrito en un cuadrado de 10 cm de lado. ¿Cuál es el área de la región sombreada (las esquinas)? (π ≈ 3,14)", [
  "21,5 cm²", "78,5 cm²", "100 cm²", "31,4 cm²"],
  "Cuadrado 100 − círculo (3,14 × 5²) = 100 − 78,5 = 21,5 cm².", "Sombreado = figura grande − figura pequeña. El diámetro del círculo inscrito es el lado del cuadrado.", g=g)

# 3. Escalera contra la pared
g = svg(260, 220, line(40, 200, 240, 200) + line(60, 20, 60, 200) + line(60, 40, 180, 200, BLUE, 4) + t(30, 120, "h") + t(120, 214, "1,2 m") + t(135, 110, "escalera 2 m", color=BLUE), "Escalera")
Q("m5-004", "FE", "m-geo", 2, "Una escalera de 2 m se apoya en una pared y su base queda a 1,2 m de la pared, como en la figura. ¿A qué altura h toca la pared?", [
  "1,6 m", "0,8 m", "3,2 m", "2,3 m"],
  "h² = 2² − 1,2² = 4 − 1,44 = 2,56 → h = 1,6 m.", HP, g=g)

# 4. Paralelas cortadas por una secante
g = svg(300, 200, line(20, 60, 280, 60) + line(20, 150, 280, 150) + line(90, 190, 220, 20, RED) + t(185, 52, "65°") + t(140, 172, "x") + t(285, 64, "L₁", anchor="start") + t(285, 154, "L₂", anchor="start"), "L₁ ∥ L₂")
Q("m5-005", "IR", "m-geo", 2, "En la figura, las rectas L₁ y L₂ son paralelas y una secante forma con L₁ un ángulo de 65°. ¿Cuánto mide el ángulo x?", [
  "115°", "65°", "25°", "130°"],
  "El ángulo x es suplementario del correspondiente de 65°: 180° − 65° = 115°.", HA, g=g)

# 5. Ángulo exterior
g = svg(300, 190, poly([(40, 160), (200, 160), (120, 40)], "#dfe7fb") + line(200, 160, 280, 160) + t(70, 150, "50°") + t(120, 70, "70°") + t(225, 150, "y"), "Triángulo")
Q("m5-006", "FE", "m-geo", 2, "En el triángulo de la figura, dos ángulos interiores miden 50° y 70°. ¿Cuánto mide el ángulo exterior y?", [
  "120°", "60°", "110°", "130°"],
  "Ángulo exterior = suma de los dos interiores no adyacentes: 50° + 70° = 120°.", HA, g=g)

# 6. Triángulos semejantes (sombra)
g = svg(320, 200, line(10, 180, 310, 180) + line(60, 180, 60, 110, GOLD, 4) + line(60, 110, 140, 180, GRAY, 1, "4 3") + line(230, 180, 230, 40, INK, 5)
        + line(230, 40, 300, 180, GRAY, 1, "4 3") + t(45, 150, "1,5 m") + t(100, 195, "2 m") + t(265, 195, "8 m") + t(215, 110, "?"), "Persona y poste")
Q("m5-007", "FE", "m-sem", 2, "Una persona de 1,5 m proyecta una sombra de 2 m. A la misma hora, un poste proyecta una sombra de 8 m (figura). ¿Cuál es la altura del poste?", [
  "6 m", "10,7 m", "5,5 m", "4 m"],
  "1,5/2 = h/8 → h = 6 m.", "Misma hora = mismos ángulos = triángulos semejantes. Altura ÷ sombra es igual en ambos.", g=g)

# 7. Figura en L: perímetro y área
g = svg(260, 220, poly([(30, 30), (110, 30), (110, 120), (230, 120), (230, 190), (30, 190)], "#dfe7fb") + t(70, 24, "4 m") + t(18, 115, "8 m") + t(130, 210, "10 m") + t(245, 158, "3,5 m", anchor="start"), "Planta de un salón")
Q("m5-008", "FE", "m-geo", 2, "La planta de un salón tiene forma de L (figura): 8 m de alto a la izquierda, 10 m de base, 4 m de ancho en la parte superior y 3,5 m de alto a la derecha. ¿Cuántos metros de guardaescoba se necesitan para todo el perímetro?", [
  "36 m", "25,5 m", "40 m", "32 m"],
  "Los lados faltantes: horizontal superior derecha = 10 − 4 = 6 m; vertical interior = 8 − 3,5 = 4,5 m. Perímetro = 8 + 4 + 4,5 + 6 + 3,5 + 10 = 36 m.", "En figuras en L, los lados que faltan se hallan restando: lo que suman los tramos de un lado es igual al lado opuesto.", g=g)
Q("m5-009", "FE", "m-geo", 2, "Con las medidas del salón en forma de L (8 m a la izquierda, 10 m de base, 4 m arriba y 3,5 m a la derecha), ¿cuál es el área del piso?", [
  "53 m²", "80 m²", "35 m²", "62 m²"],
  "Divide en dos rectángulos: 4 × 8 = 32 y 6 × 3,5 = 21. Total 53 m².", HG, g=g)

# 8. Tanque cilíndrico
g = svg(220, 230, path("M50 50 L50 180 A60 18 0 0 0 170 180 L170 50", "#dfe7fb") + f'<ellipse cx="110" cy="50" rx="60" ry="18" fill="#fff" stroke="{INK}" stroke-width="2"/>' + line(110, 50, 170, 50, RED) + t(140, 44, "r = 1 m", 12, color=RED) + t(195, 120, "2 m"), "Tanque")
Q("m5-010", "FE", "m-geo", 3, "Un tanque cilíndrico tiene radio 1 m y altura 2 m (figura). ¿Cuántos litros caben aproximadamente? (π ≈ 3,14; 1 m³ = 1.000 L)", [
  "6.280 L", "3.140 L", "12.560 L", "628 L"],
  "V = π·r²·h = 3,14 × 1 × 2 = 6,28 m³ = 6.280 L.", "Volumen de cilindro = área de la base (π·r²) × altura. Luego convierte m³ a litros.", g=g)

# 9. Plano cartesiano: pendiente
def grid(n=10, s=22, ox=30, oy=30):
    b = "".join(line(ox + i * s, oy, ox + i * s, oy + n * s, "#e4dccb", 1) + line(ox, oy + i * s, ox + n * s, oy + i * s, "#e4dccb", 1) for i in range(n + 1))
    return b
s = 22; ox = 30; oy = 30
P = lambda x, y: (ox + x * s, oy + (10 - y) * s)
(x1, y1), (x2, y2) = P(1, 2), P(7, 6)
g = svg(290, 290, grid() + line(*P(0, 0), *P(10, 0), INK, 1.5) + line(*P(0, 0), *P(0, 10), INK, 1.5) + line(x1, y1, x2, y2, BLUE, 3)
        + circle(x1, y1, 5, BLUE, BLUE) + circle(x2, y2, 5, BLUE, BLUE) + t(x1 - 6, y1 + 18, "A(1, 2)") + t(x2, y2 - 10, "B(7, 6)"), "Recta AB")
Q("m5-011", "IR", "m-coord", 2, "¿Cuál es la pendiente de la recta que pasa por A y B en la figura?", [
  "2/3", "3/2", "4", "6"],
  "m = (6 − 2)/(7 − 1) = 4/6 = 2/3.", HC, g=g)
Q("m5-012", "FE", "m-coord", 2, "¿Cuál es el punto medio del segmento AB de la figura, con A(1, 2) y B(7, 6)?", [
  "(4, 4)", "(3, 2)", "(8, 8)", "(6, 4)"],
  "Punto medio = ((1 + 7)/2, (2 + 6)/2) = (4, 4).", "Punto medio = promedio de las x y promedio de las y.", g=g)

# 10. Gráfica de distancia-tiempo
Q("m5-013", "IR", "m-lin", 2, "La gráfica muestra la distancia recorrida por Laura en su bicicleta. ¿En qué intervalo estuvo detenida?", [
  "Entre los minutos 20 y 30", "Entre los minutos 0 y 10", "Entre los minutos 30 y 40", "Nunca se detuvo"],
  "Entre 20 y 30 min la distancia se mantiene en 6 km: no avanza.", "En una gráfica distancia-tiempo, un tramo horizontal significa que el objeto está quieto.",
  g={"type": "line", "title": "Distancia recorrida (km)", "labels": ["0 min", "10", "20", "30", "40", "50"], "values": [0, 3, 6, 6, 10, 12]})
Q("m5-014", "FE", "m-lin", 2, "Según la gráfica de distancia de Laura (0, 3, 6, 6, 10, 12 km cada 10 minutos), ¿en qué tramo fue más rápida?", [
  "Entre los minutos 30 y 40", "Entre los minutos 0 y 10", "Entre los minutos 40 y 50", "Entre los minutos 20 y 30"],
  "Recorrió 4 km en 10 min entre 30 y 40, más que en cualquier otro tramo.", "Más rápido = la parte más empinada = mayor distancia en el mismo tiempo.",
  g={"type": "line", "title": "Distancia recorrida (km)", "labels": ["0 min", "10", "20", "30", "40", "50"], "values": [0, 3, 6, 6, 10, 12]})

# 11. Gráfica circular (pie)
def pie(vals, labels, colors, cx=110, cy=110, r=90):
    tot = sum(vals); a0 = -math.pi / 2; out = ""
    for v, lb, c in zip(vals, labels, colors):
        a1 = a0 + 2 * math.pi * v / tot
        x0, y0, x1_, y1_ = cx + r * math.cos(a0), cy + r * math.sin(a0), cx + r * math.cos(a1), cy + r * math.sin(a1)
        big = 1 if a1 - a0 > math.pi else 0
        out += f'<path d="M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 {big} 1 {x1_:.1f},{y1_:.1f} Z" fill="{c}" stroke="#fff" stroke-width="2"/>'
        am = (a0 + a1) / 2; out += t(cx + r * .62 * math.cos(am), cy + r * .62 * math.sin(am) + 4, lb, 12, color="#fff")
        a0 = a1
    return out
g = svg(220, 220, pie([45, 25, 20, 10], ["Bus", "A pie", "Bici", "Carro"], [BLUE, GREEN, GOLD, RED]), "Cómo llegan 400 estudiantes al colegio (%)")
Q("m5-015", "IR", "m-est", 1, "La gráfica muestra cómo llegan al colegio 400 estudiantes (Bus 45 %, A pie 25 %, Bici 20 %, Carro 10 %). ¿Cuántos estudiantes llegan en bicicleta?", [
  "80", "20", "100", "40"],
  "20 % de 400 = 80.", HE, g=g)
Q("m5-016", "AR", "m-est", 2, "Con la misma gráfica (Bus 45 %, A pie 25 %, Bici 20 %, Carro 10 %), un estudiante afirma: «Más de la mitad de los estudiantes no usa vehículo con motor». La afirmación es", [
  "falsa, porque solo el 45 % (a pie y en bici) no usa motor.", "verdadera, porque a pie y en bici suman más del 50 %.", "verdadera, porque el bus es menos de la mitad.", "falsa, porque el carro es el 10 %."],
  "Sin motor: a pie 25 % + bici 20 % = 45 %, que es menos de la mitad.", "Antes de aceptar «más de la mitad», suma las categorías y compara con 50 %.", g=g)

# 12. Ruleta (probabilidad)
g = svg(220, 220, pie([3, 2, 1, 2], ["Rojo", "Azul", "Oro", "Azul"], [RED, BLUE, GOLD, BLUE]) + poly([(110, 8), (102, 26), (118, 26)], INK), "Ruleta dividida en 8 partes iguales")
Q("m5-017", "FE", "m-prob", 2, "La ruleta de la figura tiene 8 partes iguales: 3 rojas, 4 azules y 1 dorada. ¿Cuál es la probabilidad de que caiga en azul?", [
  "1/2", "1/4", "4/7", "3/8"],
  "4 de 8 partes son azules: 4/8 = 1/2.", "Probabilidad = partes favorables ÷ partes totales (solo si todas las partes son iguales).", g=g)

# 13. Sector circular
g = svg(220, 200, path("M110 170 L190 170 A80 80 0 0 0 110 90 Z", "#f6e6cc") + circle(110, 170, 80, "none", GRAY, 1) + t(160, 186, "r = 6 m") + t(128, 158, "90°", 12), "Jardín")
Q("m5-018", "FE", "m-geo", 2, "Un jardín tiene forma de cuarto de círculo de radio 6 m (figura). ¿Cuál es su área? (π ≈ 3,14)", [
  "28,26 m²", "113,04 m²", "9,42 m²", "18,84 m²"],
  "Cuarto de círculo: (3,14 × 36) ÷ 4 = 28,26 m².", "Sector = (ángulo ÷ 360°) × π·r². 90° es 1/4 del círculo.", g=g)

# 14. Trapecio
g = svg(280, 180, poly([(40, 150), (240, 150), (190, 50), (90, 50)], "#d6efe6") + line(90, 50, 90, 150, RED, 1.5, "4 3") + t(140, 44, "5 m") + t(140, 168, "10 m") + t(76, 104, "4 m", 12, color=RED), "Lote")
Q("m5-019", "FE", "m-geo", 2, "Un lote tiene forma de trapecio con bases de 10 m y 5 m y altura de 4 m (figura). ¿Cuál es su área?", [
  "30 m²", "60 m²", "20 m²", "40 m²"],
  "A = (B + b)/2 × h = (10 + 5)/2 × 4 = 30 m².", "Trapecio: promedio de las bases × altura.", g=g)

# 15. Rotación de un punto
(xa, ya) = P(3, 1)
g = svg(290, 290, grid() + line(*P(0, 0), *P(10, 0), INK, 1.5) + line(*P(0, 0), *P(0, 10), INK, 1.5) + poly([P(1, 1), P(3, 1), P(1, 4)], "#dfe7fb", BLUE) + t(xa + 14, ya + 4, "A") + t(P(1, 4)[0] - 10, P(1, 4)[1], "B"), "Triángulo en el plano")
Q("m5-020", "IR", "m-coord", 3, "El triángulo de la figura tiene vértices (1, 1), (3, 1) y (1, 4). Si se refleja respecto al eje y, ¿cuáles son las nuevas coordenadas del vértice A(3, 1)?", [
  "(−3, 1)", "(3, −1)", "(−3, −1)", "(1, 3)"],
  "Reflejar respecto al eje y cambia el signo de x: (3, 1) → (−3, 1).", "Reflexión en eje y: (x, y) → (−x, y). En eje x: (x, y) → (x, −y).", g=g)

# 16. Cuadrado inscrito en círculo
g = svg(220, 220, circle(110, 110, 90, "#fff6d6") + poly([(110, 20), (200, 110), (110, 200), (20, 110)], "#dfe7fb") + line(20, 110, 200, 110, RED, 1.5, "4 3") + t(110, 104, "diámetro 10 cm", 12, color=RED), "Cuadrado inscrito")
Q("m5-021", "FE", "m-geo", 3, "Un cuadrado está inscrito en un círculo de 10 cm de diámetro (figura). ¿Cuál es el área del cuadrado?", [
  "50 cm²", "100 cm²", "25 cm²", "78,5 cm²"],
  "La diagonal del cuadrado es 10 cm. Área = d²/2 = 100/2 = 50 cm².", "Si conoces la diagonal de un cuadrado, su área es diagonal² ÷ 2.", g=g)

# 17. Área en cuadrícula
g = svg(290, 290, grid() + poly([P(1, 1), P(8, 1), P(5, 7)], "#f8e0dc", RED), "Triángulo en una cuadrícula (cada cuadro = 1 cm)")
Q("m5-022", "FE", "m-geo", 1, "En la cuadrícula, cada cuadro mide 1 cm. ¿Cuál es el área del triángulo con vértices (1, 1), (8, 1) y (5, 7)?", [
  "21 cm²", "42 cm²", "24 cm²", "28 cm²"],
  "Base = 7, altura = 6. Área = 7 × 6 ÷ 2 = 21 cm².", "En cuadrícula, cuenta la base horizontal y la altura vertical. ¡No olvides dividir entre 2!", g=g)

# 18. Parábola: lectura del vértice
Q("m5-023", "IR", "m-fun", 2, "La tabla muestra la altura de un balón pateado hacia arriba. ¿Cuál es su altura máxima y en qué momento ocurre?", [
  "20 m, a los 2 s", "15 m, a los 1 s", "20 m, a los 4 s", "15 m, a los 3 s"],
  "La altura crece hasta 20 m en t = 2 s y luego disminuye simétricamente: es el vértice de la parábola.", "En una parábola los valores son simétricos alrededor del vértice: búscalo en el centro de la simetría.",
  g={"type": "line", "title": "Altura del balón (m)", "labels": ["0 s", "1 s", "2 s", "3 s", "4 s"], "values": [0, 15, 20, 15, 0]})

# 19. Sistema por gráfica
g = svg(290, 290, grid() + line(*P(0, 0), *P(10, 0), INK, 1.5) + line(*P(0, 0), *P(0, 10), INK, 1.5) + line(*P(0, 8), *P(8, 0), BLUE, 3) + line(*P(0, 2), *P(8, 6), RED, 3)
        + t(P(1, 8)[0] + 10, P(1, 8)[1], "Plan A", 12, color=BLUE) + t(P(8, 6)[0], P(8, 6)[1] - 10, "Plan B", 12, color=RED), "Dos rectas")
Q("m5-024", "IR", "m-ecu", 2, "En la figura, la recta azul pasa por (0, 8) y (8, 0) y la roja por (0, 2) y (8, 6). ¿En qué punto se cortan?", [
  "(4, 4)", "(2, 6)", "(6, 2)", "(4, 6)"],
  "Azul: y = 8 − x; roja: y = 2 + x/2. Igualando: 8 − x = 2 + x/2 → x = 4, y = 4.", "El punto de corte de dos rectas es la solución del sistema. Verifica que cumpla ambas ecuaciones.", g=g)

# 20. Barras dobles
Q("m5-025", "IR", "m-est", 2, "La gráfica compara los puntajes promedio en Matemáticas de dos colegios entre 2022 y 2025. ¿En qué año fue mayor la diferencia entre ellos?", [
  "2023", "2022", "2024", "2025"],
  "Diferencias: 2022: 4; 2023: 10; 2024: 3; 2025: 6. La mayor es en 2023.", HE,
  g={"type": "table", "title": "Puntaje promedio en Matemáticas", "head": ["Año", "Colegio A", "Colegio B"], "rows": [[2022, 58, 54], [2023, 62, 52], [2024, 60, 57], [2025, 65, 59]]})

# 21. Escala de un plano
g = svg(300, 160, rect(30, 30, 160, 90, "#f6e6cc") + t(110, 22, "8 cm") + t(205, 80, "4,5 cm", anchor="start") + t(150, 150, "Escala 1 : 250"), "Plano de una cancha")
Q("m5-026", "FE", "m-prop", 2, "En un plano a escala 1 : 250, una cancha mide 8 cm × 4,5 cm (figura). ¿Cuáles son sus medidas reales?", [
  "20 m × 11,25 m", "2 m × 1,125 m", "200 m × 112,5 m", "32 m × 18 m"],
  "8 × 250 = 2.000 cm = 20 m; 4,5 × 250 = 1.125 cm = 11,25 m.", "Escala: multiplica cada medida del plano por el factor y convierte cm a m (÷ 100).", g=g)

# 22. Trigonometría con figura
g = svg(280, 200, line(20, 180, 260, 180) + line(220, 180, 220, 40, INK, 4) + line(60, 180, 220, 40, GOLD, 2, "6 4") + t(85, 172, "30°") + t(140, 195, "60 m") + t(235, 115, "h", anchor="start"), "Edificio")
Q("m5-027", "FE", "m-trig", 3, "Desde un punto a 60 m de la base de un edificio, se ve su parte más alta con un ángulo de elevación de 30° (figura). ¿Cuál es la altura aproximada del edificio? (tan 30° ≈ 0,58)", [
  "34,8 m", "30 m", "103,4 m", "51,9 m"],
  "tan 30° = h/60 → h = 60 × 0,58 = 34,8 m.", "Ángulo de elevación + distancia horizontal → usa la tangente (opuesto/adyacente).", g=g)

# 23. Probabilidad con tabla de doble entrada
Q("m5-028", "FE", "m-prob", 3, "La tabla muestra los estudiantes de grado 11 según si practican deporte. Si se elige al azar a una mujer, ¿cuál es la probabilidad de que practique deporte?", [
  "3/5", "18/60", "18/50", "1/2"],
  "Hay 18 + 12 = 30 mujeres; 18 practican deporte: 18/30 = 3/5.", "Si dice «si se elige una mujer», el total ya no es todo el grupo: es solo la fila de mujeres.",
  g={"type": "table", "title": "Estudiantes de grado 11", "head": ["", "Practica deporte", "No practica", "Total"], "rows": [["Hombres", 20, 10, 30], ["Mujeres", 18, 12, 30], ["Total", 38, 22, 60]]})

# 24. Diagrama de cajas simplificado / rango
Q("m5-029", "IR", "m-est", 2, "La tabla muestra el tiempo (en minutos) que 5 estudiantes tardan en llegar al colegio. Si Pedro, que vive muy lejos, tarda 75 minutos y se agrega a los datos, ¿qué medida cambia MÁS?", [
  "El promedio", "La mediana", "La moda", "Ninguna cambia"],
  "Sin Pedro: datos 10, 15, 15, 20, 25 → promedio 17, mediana 15. Con Pedro: promedio 26,7 y mediana 17,5. El promedio es muy sensible a valores extremos.", "Un dato atípico (muy grande o muy pequeño) mueve mucho el promedio y poco la mediana.",
  g={"type": "bar", "title": "Minutos para llegar al colegio", "labels": ["Ana", "Beto", "Caro", "Dani", "Eva"], "values": [10, 15, 15, 20, 25], "unit": "minutos"})

# 25. Perímetro de figura compuesta con semicírculos
g = svg(300, 170, rect(70, 40, 160, 90, "#dfe7fb", INK, 0) + line(70, 40, 230, 40) + line(70, 130, 230, 130) + path("M70 40 A45 45 0 0 0 70 130") + path("M230 40 A45 45 0 0 1 230 130") + t(150, 34, "100 m") + t(150, 150, "diámetro de cada curva: 60 m", 12), "Pista atlética")
Q("m5-030", "FE", "m-geo", 3, "Una pista tiene dos rectas de 100 m y dos curvas semicirculares de 60 m de diámetro (figura). ¿Cuál es la longitud de una vuelta? (π ≈ 3,14)", [
  "388,4 m", "294,2 m", "576,8 m", "320 m"],
  "Las dos semicircunferencias forman una circunferencia: 3,14 × 60 = 188,4 m. Más las rectas: 188,4 + 200 = 388,4 m.", "Dos semicírculos iguales = un círculo completo. Perímetro del círculo = π × diámetro.", g=g)
