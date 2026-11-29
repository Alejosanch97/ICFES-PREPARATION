from core import *
from math import comb, perm, factorial, sqrt, gcd

B = Bank("mat", 2027)
R = B.rng
NOMBRES = ["Valentina", "Santiago", "Mariana", "Juan José", "Isabella", "Samuel", "Luciana", "Matías", "Sofía", "Emiliano", "Salomé", "Jerónimo", "Antonella", "Tomás", "Gabriela", "Martín", "Daniela", "Nicolás", "Camila", "Alejandro"]
def nom(): return R.choice(NOMBRES)

TIP_PORC = "Truco: multiplica por el FACTOR. Subir 20 % = ×1,2; bajar 15 % = ×0,85. Dos cambios seguidos se MULTIPLICAN, nunca se suman."
TIP_R3 = "Regla de tres: si una sube y la otra también → directa (cruza y divide). Si una sube y la otra baja → inversa (multiplica en línea)."
TIP_DESC = "Descarta primero las opciones imposibles: si el precio baja, la respuesta no puede ser mayor que el precio inicial."

# ---------- 1. aumentos / descuentos sucesivos (FE) ----------
prods = [("un celular", 850000), ("unos tenis", 240000), ("una bicicleta", 1200000), ("un portátil", 2400000), ("una chaqueta", 180000), ("un televisor", 1600000), ("un balón", 90000), ("una consola", 2000000)]
for i in range(22):
    p, base = R.choice(prods)
    base = base + R.choice([0, 20000, 40000, 60000]) * (1 if base > 100000 else 0)
    a = R.choice([10, 20, 25, 30, 40, 50]); b = R.choice([10, 15, 20, 25, 30])
    up_first = R.random() < 0.5
    fin = base * (1 + a / 100) * (1 - b / 100) if up_first else base * (1 - b / 100) * (1 + a / 100)
    naive = base * (1 + (a - b) / 100)
    w = [money(naive), money(base * (1 + a / 100) - base * b / 100 * 0 if False else base * (1 + a/100) * (b/100)), money(base * (1 - (a + b) / 100) if a + b < 100 else base * 0.5)]
    w = [x for x in w if x != money(fin)]
    while len(w) < 3: w.append(money(fin * R.choice([0.9, 1.1, 1.05])))
    orden = f"sube {a} % y luego, en una promoción, baja {b} %" if up_first else f"baja {b} % en temporada y luego sube {a} %"
    B.add("FE", "m-porc", 2, f"El precio de {p} era {money(base)}. Durante el mes el precio {orden}. ¿Cuál es el precio final?",
          money(fin), w,
          f"Se multiplican los factores: {fmt(base)} × {fmt(1 + a/100)} × {fmt(1 - b/100)} = {money(fin)}. Sumar y restar porcentajes ({a} − {b}) es el error típico.", TIP_PORC)

# ---------- 2. argumentación: subir y bajar el mismo % (AR) ----------
for a in [10, 20, 25, 30, 40, 50, 15, 5]:
    loss = a * a / 100
    B.add("AR", "m-porc", 3, f"Una tienda sube {a} % el precio de todos sus productos y una semana después los rebaja {a} %. Un cliente afirma que los precios volvieron a ser los originales. La afirmación es",
          f"incorrecta, porque el descuento se calcula sobre un precio mayor; el precio final queda {fmt(loss)} % por debajo del original.",
          [f"correcta, porque el aumento y el descuento son del mismo porcentaje y se cancelan.",
           f"incorrecta, porque el precio final queda {a} % por encima del original.",
           f"correcta, porque el {a} % de cualquier precio siempre es la misma cantidad de dinero."],
          f"Factor total: (1 + {a/100:.2f})(1 − {a/100:.2f}) = 1 − {(a/100)**2:.4f}. El precio baja {fmt(loss)} %.".replace(".", ","),
          "Prueba con 100: 100 → +a % → −a %. ¡Nunca regresa a 100!")

# ---------- 3. IVA (FE) ----------
for i in range(14):
    base = R.choice([50000, 80000, 120000, 200000, 350000, 420000, 600000, 1000000, 75000, 150000])
    iva = 19
    total = base * 1.19
    B.add("FE", "m-porc", 3, f"Una factura muestra un total de {money(total)}, que ya incluye el IVA del {iva} %. ¿Cuál era el precio del producto antes del impuesto?",
          money(base), [money(total * 0.81), money(total - total * 0.19 + 1000 * 0 + base * 0.02), money(total * 0.9)],
          f"Total = precio × 1,19 → precio = {fmt(total)} ÷ 1,19 = {money(base)}. Restar el 19 % del total ({money(total*0.81)}) es el error más frecuente.",
          "Para quitar un aumento se DIVIDE por el factor (÷1,19), no se resta el porcentaje.")

# ---------- 4. porcentaje de una parte con gráfica de barras (IR) ----------
temas_enc = [("deporte favorito", ["Fútbol", "Baloncesto", "Voleibol", "Natación", "Ciclismo"]),
             ("medio de transporte al colegio", ["Bus", "A pie", "Bicicleta", "Carro", "Moto"]),
             ("fruta preferida", ["Mango", "Fresa", "Banano", "Lulo", "Piña"]),
             ("red social más usada", ["Video", "Mensajería", "Fotos", "Foros", "Ninguna"])]
for i in range(18):
    tema, cats = R.choice(temas_enc)
    vals = [R.randint(2, 12) * 5 for _ in cats]
    tot = sum(vals)
    j = R.randrange(len(cats))
    p = vals[j] * 100 / tot
    g = {"type": "bar", "title": f"Encuesta: {tema}", "labels": cats, "values": vals, "unit": "estudiantes"}
    w = [pct(round(vals[j], 1)), pct(round(100 / len(cats), 1)), pct(round(vals[j] * 100 / max(vals), 1))]
    B.add("IR", "m-porc", 1 + (i % 2), f"La gráfica muestra los resultados de una encuesta a {tot} estudiantes sobre su {tema}. ¿Qué porcentaje de los encuestados eligió «{cats[j]}»?",
          pct(round(p, 1)), w, f"{vals[j]} de {tot}: {vals[j]} ÷ {tot} × 100 ≈ {fmt(round(p,1))} %.", "Parte ÷ total × 100. Lee primero el total de la gráfica (suma de barras).", g=g)

# ---------- 5. regla de tres directa (FE) ----------
rec = [("Para preparar {a} empanadas se necesitan {b} g de harina", "empanadas", "g de harina"),
       ("Una impresora imprime {a} páginas en {b} minutos", "páginas", "minutos"),
       ("Con {a} litros de gasolina un carro recorre {b} km", "litros", "km"),
       ("{a} cuadernos cuestan $ {b}", "cuadernos", "pesos")]
for i in range(16):
    t, u1, u2 = R.choice(rec)
    a = R.choice([4, 5, 6, 8, 10, 12]); k = R.choice([15, 20, 25, 30, 45, 50, 120, 3500])
    b = a * k; c = R.choice([x for x in [3, 7, 9, 14, 15, 18, 20, 24] if x != a])
    ans = c * k
    s = t.format(a=a, b=fmt(b))
    q = f"{s}. Manteniendo la proporción, ¿cuánto corresponde a {c} {u1}?"
    B.add("FE", "m-prop", 1, q, fmt(ans) + ("" if u2 == "pesos" else f" {u2}"), [fmt(round(a * b / c)) + ("" if u2 == "pesos" else f" {u2}"), fmt(b + (c - a) ) + ("" if u2 == "pesos" else f" {u2}"), fmt(ans + k) + ("" if u2 == "pesos" else f" {u2}")],
          f"Proporción directa: {fmt(b)} ÷ {a} = {fmt(k)} por unidad; × {c} = {fmt(ans)}.", TIP_R3)

# ---------- 6. regla de tres inversa (FE) ----------
for i in range(16):
    w1 = R.choice([4, 6, 8, 10, 12]); d1 = R.choice([6, 9, 10, 12, 15, 18])
    w2 = R.choice([x for x in [2, 3, 5, 9, 15, 20, 24] if x != w1 and (w1 * d1) % x == 0] or [w1 * 2])
    d2 = w1 * d1 / w2
    ctx = R.choice([("obreros", "construyen un muro", "días"), ("llaves iguales", "llenan un tanque", "horas"), ("máquinas", "empacan un pedido", "horas"), ("voluntarios", "limpian una playa", "horas")])
    B.add("FE", "m-prop", 2, f"{w1} {ctx[0]} {ctx[1]} en {d1} {ctx[2]}. Si todos trabajan al mismo ritmo, ¿cuánto tardarían {w2} {ctx[0]}?",
          f"{fmt(d2)} {ctx[2]}", [f"{fmt(round(d1 * w2 / w1, 2))} {ctx[2]}", f"{fmt(d1 + w1 - w2) if d1 + w1 - w2 > 0 else fmt(d1+1)} {ctx[2]}", f"{fmt(d2 * 2)} {ctx[2]}"],
          f"Más {ctx[0]} → menos tiempo (inversa). Trabajo total = {w1} × {d1} = {w1*d1}; tiempo = {w1*d1} ÷ {w2} = {fmt(d2)}.", TIP_R3)

# ---------- 7. directa o inversa (AR) ----------
pares = [("la velocidad de un bus y el tiempo que tarda en recorrer 100 km", "inversa", "a mayor velocidad, menos tiempo, y su producto (la distancia) es constante"),
         ("el número de boletas vendidas y el dinero recaudado (precio fijo)", "directa", "el cociente dinero/boletas (el precio) es constante"),
         ("el número de personas que comparten una pizza y la porción de cada una", "inversa", "el producto personas × porción (la pizza entera) es constante"),
         ("la cantidad de galones de pintura y el área que se puede pintar", "directa", "el área por galón es constante"),
         ("la edad de una persona y su estatura", "ninguna", "la estatura no crece en la misma proporción que la edad"),
         ("el lado de un cuadrado y su área", "ninguna", "el área crece con el cuadrado del lado, no en proporción constante"),
         ("el número de grifos iguales abiertos y el tiempo de llenado de un tanque", "inversa", "el producto grifos × tiempo es constante"),
         ("los kilos de arroz comprados y el precio pagado (precio por kilo fijo)", "directa", "el precio por kilo es constante"),
         ("el número de lados de un polígono regular y la medida de su ángulo interno", "ninguna", "el ángulo crece pero no de forma proporcional"),
         ("la cantidad de trabajadores y el salario total pagado (mismo salario c/u)", "directa", "el salario por trabajador es constante")]
for t, tipo, why in pares:
    ans = {"directa": f"Directamente proporcional, porque {why}.", "inversa": f"Inversamente proporcional, porque {why}.", "ninguna": f"No son proporcionales, porque {why}."}[tipo]
    alt = {"directa": "Directamente proporcional, porque cuando una magnitud aumenta, la otra también aumenta.",
           "inversa": "Inversamente proporcional, porque cuando una magnitud aumenta, la otra disminuye.",
           "ninguna": "No son proporcionales, porque ambas magnitudes cambian."}
    w = [v for k2, v in alt.items() if not (k2 == tipo)] + [alt[tipo].replace("porque", "solo porque")]
    B.add("AR", "m-prop", 3, f"¿Qué tipo de relación existe entre {t}?", ans, w,
          f"No basta con que «ambas aumenten»: debe ser constante el cociente (directa) o el producto (inversa). Aquí: {why}.",
          "Prueba la constancia: ¿y/x constante? directa. ¿x·y constante? inversa. Si nada es constante, no hay proporcionalidad.")

# ---------- 8. escalas de mapas (FE) ----------
for i in range(14):
    esc = R.choice([25000, 50000, 100000, 200000, 500000, 1000000])
    cm = R.choice([2, 3, 4.5, 6, 7.5, 8, 12])
    km = cm * esc / 100000
    B.add("FE", "m-prop", 2, f"En un mapa a escala 1 : {fmt(esc)}, la distancia entre dos municipios es {fmt(cm)} cm. ¿Cuál es la distancia real?",
          f"{fmt(km)} km", [f"{fmt(km * 10)} km", f"{fmt(km / 10)} km", f"{fmt(cm * esc / 1000)} km"],
          f"{fmt(cm)} cm × {fmt(esc)} = {fmt(cm*esc)} cm = {fmt(cm*esc/100)} m = {fmt(km)} km.", "1 km = 100.000 cm. Convierte al final, y revisa si el resultado es razonable.")

# ---------- 9. razón de áreas y volúmenes (AR) ----------
for i in range(14):
    k = R.choice([2, 3, Fraction(3, 2), Fraction(4, 3), 4, Fraction(5, 2)])
    figure = R.choice(["dos cuadrados", "dos fotografías semejantes", "dos terrenos rectangulares semejantes", "dos triángulos semejantes"])
    B.add("AR", "m-sem", 3, f"Las longitudes de {figure} están en razón {frac(k)} (la grande respecto a la pequeña). Alguien afirma que el área de la figura grande es {frac(k)} veces el área de la pequeña. La afirmación es",
          f"falsa, porque si las longitudes están en razón {frac(k)}, las áreas están en razón {frac(Fraction(k)**2)}.",
          [f"verdadera, porque en figuras semejantes todas las medidas conservan la misma razón.",
           f"falsa, porque las áreas están en razón {frac(Fraction(k)*2)}.",
           f"verdadera, porque el perímetro y el área crecen en la misma proporción."],
          f"Longitudes ×k → áreas ×k² → volúmenes ×k³. Aquí k = {frac(k)}, k² = {frac(Fraction(k)**2)}.", "Escala: lineal → k, área → k², volumen → k³. «Al cuadrado lo plano, al cubo lo que se llena».")
for i in range(10):
    k = R.choice([2, 3, 4]); v = R.choice([100, 250, 500, 125, 80])
    B.add("FE", "m-sem", 3, f"Un tanque cúbico tiene capacidad de {v} litros. Se construye otro tanque cúbico cuya arista mide {k} veces la del primero. ¿Cuál es su capacidad?",
          f"{fmt(v * k**3)} litros", [f"{fmt(v * k)} litros", f"{fmt(v * k**2)} litros", f"{fmt(v * 2 * k)} litros"],
          f"Volumen escala con k³ = {k**3}: {v} × {k**3} = {fmt(v*k**3)} L.", "Volumen → k³.")

# ---------- 10. interés simple vs compuesto (FE) ----------
for i in range(14):
    C = R.choice([1000000, 2000000, 500000, 3000000, 1500000]); r = R.choice([2, 3, 5, 10]); n = R.choice([2, 3])
    compuesto = R.random() < 0.6
    if compuesto:
        ans = C * (1 + r / 100) ** n; w = [C * (1 + r * n / 100), C * (r * n / 100), C * (1 + r / 100) * n]
        lab = "compuesto (los intereses se suman al capital cada periodo)"
        ex = f"Compuesto: {fmt(C)} × (1,{r:02d})^{n} = {money(ans)}."
    else:
        ans = C * (1 + r * n / 100); w = [C * (1 + r / 100) ** n * 1.0 + 1000, C * r * n / 100, C * (1 + r / 100)]
        lab = "simple (los intereses se calculan siempre sobre el capital inicial)"
        ex = f"Simple: {fmt(C)} × (1 + {r/100:.2f}×{n}) = {money(ans)}.".replace("0.", "0,")
    B.add("FE", "m-porc", 3, f"Se invierten {money(C)} a una tasa del {r} % mensual con interés {lab}. ¿Cuánto dinero habrá al cabo de {n} meses?",
          money(ans), [money(x) for x in w], ex, "Simple: C(1 + r·n). Compuesto: C(1 + r)ⁿ. El compuesto siempre gana a partir del segundo periodo.")

# ---------- 11. tasa de cambio (FE / AR) ----------
for i in range(12):
    tasa = R.choice([3900, 4000, 4100, 4200, 4350]); usd = R.choice([25, 40, 60, 120, 250, 15])
    B.add("FE", "m-porc", 1, f"Si 1 dólar equivale a {money(tasa)}, ¿cuántos pesos se necesitan para comprar un artículo de US$ {usd}?",
          money(usd * tasa), [money(usd * tasa / 10), money(tasa / usd), money(usd * tasa * 1.1)], f"{usd} × {fmt(tasa)} = {money(usd*tasa)}.", "Dólares → pesos: multiplica por la tasa. Pesos → dólares: divide.")
B.add("AR", "m-porc", 3, "Una persona invierte en dólares y gana 3 % en el mes; la tasa de cambio se mantiene constante. Un amigo dice que en pesos su ganancia también es del 3 %. ¿Es correcto?",
      "Sí, porque si la tasa no cambia, convertir a pesos multiplica inversión y ganancia por el mismo número, y la proporción se conserva.",
      ["No, porque en pesos la ganancia es 4.000 veces mayor que en dólares.", "No, porque se necesita saber el monto exacto invertido.", "Sí, porque el 3 % siempre es la misma cantidad de dinero en cualquier moneda."],
      "Un porcentaje es una razón: si ambos valores se multiplican por la misma tasa, la razón no cambia.", "Porcentaje = proporción. Multiplicar arriba y abajo por lo mismo no la altera.")

# ---------- 12. notación científica (FE) ----------
for i in range(14):
    a = R.choice([1.2, 2.5, 3, 4.8, 6, 7.5, 9]); m = R.randint(3, 9); b = R.choice([2, 3, 4, 5, 1.5]); n = R.randint(2, 6)
    op = R.choice(["×", "÷"])
    if op == "×":
        v = a * b; e = m + n
    else:
        v = a / b; e = m - n
    while v >= 10: v /= 10; e += 1
    while v < 1: v *= 10; e -= 1
    ans = f"{fmt(round(v, 2))} × 10^{e}"
    w = [f"{fmt(round(v, 2))} × 10^{m*n if op=='×' else m+n}", f"{fmt(round(v*10, 2))} × 10^{e}", f"{fmt(round(v, 2))} × 10^{e+1}"]
    B.add("FE", "m-rac", 2, f"¿Cuál es el resultado de ({fmt(a)} × 10^{m}) {op} ({fmt(b)} × 10^{n}) expresado en notación científica?",
          ans, w, f"Opera las mantisas ({fmt(a)} {op} {fmt(b)}) y los exponentes ({'se suman' if op=='×' else 'se restan'}); luego ajusta para que la mantisa esté entre 1 y 10.", "Multiplicar → exponentes se SUMAN. Dividir → se RESTAN. Mantisa siempre entre 1 y 10.")

# ---------- 13. fracciones en contexto (FE) ----------
for i in range(14):
    tot = R.choice([120, 180, 240, 360, 480, 600]); f1 = R.choice([Fraction(1, 3), Fraction(1, 4), Fraction(2, 5), Fraction(1, 6)]); f2 = R.choice([Fraction(1, 2), Fraction(1, 3), Fraction(3, 4)])
    gast1 = tot * f1; rest = tot - gast1; gast2 = rest * f2; queda = rest - gast2
    if queda != int(queda) or gast1 != int(gast1): continue
    B.add("FE", "m-rac", 2, f"{nom()} recibió $ {fmt(tot*1000)}. Gastó {frac(f1)} en transporte y {frac(f2)} de lo que le quedaba en comida. ¿Cuánto dinero le sobró?",
          money(queda * 1000), [money((tot - tot * f1 - tot * f2) * 1000) if tot - tot*f1 - tot*f2 > 0 else money(tot*100), money(gast2 * 1000), money(rest * 1000)],
          f"Transporte: {frac(f1)}·{fmt(tot*1000)} = {fmt(gast1*1000)}. Quedan {fmt(rest*1000)}; comida: {frac(f2)} de eso = {fmt(gast2*1000)}. Sobra {money(queda*1000)}.",
          "Ojo con «de lo que le quedaba»: la segunda fracción se aplica al RESTO, no al total.")

# ---------- 14. función lineal: tarifa (IR) ----------
servicios = [("un taxi", "km recorrido", "banderazo"), ("un plan de datos", "GB adicional", "cargo fijo"), ("un parqueadero", "hora", "valor de ingreso"), ("una lavandería", "kilo de ropa", "cargo de servicio")]
for i in range(16):
    s, u, fijo_n = R.choice(servicios)
    fijo = R.choice([3000, 4500, 5000, 8000, 12000]); var = R.choice([800, 1200, 1500, 2000, 2500])
    x = R.choice([5, 8, 10, 12, 15])
    if i % 2 == 0:
        B.add("IR", "m-lin", 1, f"El costo de {s} tiene un {fijo_n} de {money(fijo)} más {money(var)} por cada {u}. Si x es la cantidad de unidades, ¿qué expresión representa el costo C?",
              f"C = {fmt(var)}x + {fmt(fijo)}", [f"C = {fmt(fijo)}x + {fmt(var)}", f"C = ({fmt(fijo)} + {fmt(var)})x", f"C = {fmt(var)}x − {fmt(fijo)}"],
              f"Lo fijo no se multiplica por x; lo que cambia por unidad sí: C = {fmt(var)}x + {fmt(fijo)}.", "Forma y = mx + b: m (pendiente) = lo que cambia por unidad; b = lo fijo, el punto de partida.")
    else:
        B.add("FE", "m-lin", 1, f"El costo de {s} tiene un {fijo_n} de {money(fijo)} más {money(var)} por cada {u}. ¿Cuánto se paga por {x} unidades?",
              money(fijo + var * x), [money(var * x), money((fijo + var) * x), money(fijo * x + var)], f"{fmt(fijo)} + {fmt(var)}×{x} = {money(fijo+var*x)}.", "Primero lo variable (× unidades), luego suma lo fijo.")

# ---------- 15. pendiente entre dos puntos / razón de cambio (FE, IR) ----------
for i in range(16):
    x1 = R.randint(0, 4); x2 = x1 + R.randint(2, 6); m = R.choice([-3, -2, 2, 3, 4, 5, Fraction(1, 2), Fraction(-3, 2)]); b = R.randint(-5, 10)
    y1 = m * x1 + b; y2 = m * x2 + b
    if Fraction(y1).denominator != 1 or Fraction(y2).denominator != 1 or min(y1, y2) < 0: continue
    ctxs = [("Una vela se consume con el tiempo", "horas", "cm de altura"), ("El nivel de un tanque cambia", "minutos", "litros"), ("La temperatura de un congelador cambia", "minutos", "°C"), ("Un ahorro crece", "semanas", "miles de pesos")]
    c = R.choice(ctxs)
    B.add("FE", "m-lin", 2, f"{c[0]} de forma lineal: a los {x1} {c[1]} marca {fmt(y1)} {c[2]} y a los {x2} {c[1]} marca {fmt(y2)} {c[2]}. ¿Cuál es la razón de cambio?",
          f"{frac(m)} {c[2]} por cada {c[1][:-1] if c[1].endswith('s') else c[1]}", [f"{frac(Fraction(x2 - x1, (y2 - y1) or 1))} {c[2]} por cada {c[1][:-1]}", f"{frac(Fraction(y2 + y1, x2 + x1))} {c[2]} por cada {c[1][:-1]}", f"{frac(-m)} {c[2]} por cada {c[1][:-1]}"],
          f"m = (y₂ − y₁)/(x₂ − x₁) = ({fmt(y2)} − {fmt(y1)})/({x2} − {x1}) = {frac(m)}.", "Pendiente = «lo que sube sobre lo que corre». Si baja, es negativa.")

# temperatura vs altitud (IR) estilo cuadernillo
for i in range(10):
    cada = R.choice([100, 150, 200]); baja = R.choice([1, 2]); h0 = R.choice([0, 500, 1000, 2000]); t0 = R.choice([20, 24, 28, 30])
    b0 = t0 + baja * h0 / cada
    B.add("IR", "m-lin", 2, f"Por cada {cada} m que se asciende, la temperatura baja {baja} °C. A {fmt(h0)} m de altitud la temperatura es {t0} °C. ¿Qué expresión da la temperatura T en función de la altitud A (en metros)?",
          f"T = −{fmt(Fraction(baja, cada))}·A + {fmt(b0)}" if baja/cada != 0 else "", [f"T = {fmt(Fraction(baja, cada))}·A + {fmt(b0)}", f"T = −{cada}·A + {t0}", f"T = −{fmt(Fraction(baja,cada))}·A + {t0}"],
          f"Pendiente −{baja}/{cada} (baja). Para hallar el corte: {t0} = −{baja}/{cada}·{fmt(h0)} + b → b = {fmt(b0)}.", "Verifica con un punto conocido: reemplaza A y mira si da la temperatura dada.")

# ---------- 16. sistemas 2x2 (FE) ----------
for i in range(16):
    pa = R.choice([8000, 10000, 12000, 15000]); pn = R.choice([4000, 5000, 6000, 7000])
    if pn >= pa: pn = pa // 2
    a = R.randint(20, 80); n = R.randint(20, 90); T = a + n; D = a * pa + n * pn
    B.add("FE", "m-ecu", 3, f"A una función de teatro entraron {T} personas y se recaudaron {money(D)}. La boleta de adulto cuesta {money(pa)} y la de niño {money(pn)}. ¿Cuántos adultos asistieron?",
          str(a), [str(n), str(T // 2), str(a + 5)], f"x + y = {T}; {fmt(pa)}x + {fmt(pn)}y = {fmt(D)}. Despejando: x = ({fmt(D)} − {fmt(pn)}·{T})/({fmt(pa)} − {fmt(pn)}) = {a}.",
          "Truco del «todos son niños»: si los {T} fueran niños se recaudaría {T}×precio niño; la diferencia con lo real ÷ (diferencia de precios) = adultos.".format(T=T))

# ---------- 17. planteamiento de ecuaciones (IR) ----------
plant = [("La edad de un padre es el triple de la de su hijo y entre los dos suman {s} años.", "x + 3x = {s}", ["3x = {s}", "x + 3 = {s}", "3(x + {s}) = x"], lambda s: s % 4 == 0),
         ("Un número aumentado en su mitad da {s}.", "x + x/2 = {s}", ["x/2 = {s}", "2x + x = {s}", "x + 1/2 = {s}"], lambda s: s % 3 == 0),
         ("El perímetro de un rectángulo es {s} cm y el largo mide 4 cm más que el ancho.", "2x + 2(x + 4) = {s}", ["x(x + 4) = {s}", "x + (x + 4) = {s}", "4x + 4 = 2·{s}"], lambda s: (s - 8) % 4 == 0),
         ("Tres números consecutivos suman {s}.", "x + (x + 1) + (x + 2) = {s}", ["3x = {s} + 1", "x(x + 1)(x + 2) = {s}", "x + 2x + 3x = {s}"], lambda s: s % 3 == 0),
         ("Ana tiene $ {s} mil más que Beto y entre los dos tienen $ 100 mil.", "x + (x + {s}) = 100", ["x + {s} = 100", "2x = 100 + {s}", "x − {s} = 100"], lambda s: s % 2 == 0)]
for i in range(15):
    t, good, bads, ok = plant[i % len(plant)]
    s = R.choice([n for n in range(24, 120) if ok(n)])
    B.add("IR", "m-ecu", 2, f"{t.format(s=s)} Si x representa la cantidad desconocida principal, ¿qué ecuación modela la situación?",
          good.format(s=s), [b.format(s=s) for b in bads], "Traduce frase por frase: «el triple» = 3x, «su mitad» = x/2, «más que» = +.", "Lee la frase en voz alta reemplazando x por un número de prueba: si la ecuación cumple, es la buena.")

# ---------- 18. cuadrática: lanzamiento (FE) ----------
for i in range(14):
    v = R.choice([10, 20, 30, 40]); h0 = R.choice([0, 5, 15, 20])
    tmax = v / 10; hmax = h0 + v * tmax - 5 * tmax**2
    B.add("FE", "m-fun", 3, f"La altura (en m) de un balón lanzado hacia arriba está dada por h(t) = −5t² + {v}t + {h0}, con t en segundos. ¿Cuál es la altura máxima?",
          f"{fmt(hmax)} m", [f"{fmt(h0 + v)} m", f"{fmt(tmax)} m", f"{fmt(hmax + 5*tmax)} m"], f"Vértice: t = −b/(2a) = {v}/10 = {fmt(tmax)} s; h({fmt(tmax)}) = {fmt(hmax)} m.",
          "Vértice de una parábola: t = −b/2a. Si a < 0 es un máximo (parábola triste ☹).")

# ---------- 19. exponencial (FE) ----------
for i in range(14):
    n0 = R.choice([100, 200, 500, 50, 1000]); per = R.choice([2, 3, 4, 6]); hrs = per * R.choice([3, 4, 5])
    k = hrs // per
    B.add("FE", "m-fun", 2, f"Una población de bacterias inicia con {n0} individuos y se duplica cada {per} horas. ¿Cuántas habrá después de {hrs} horas?",
          fmt(n0 * 2 ** k), [fmt(n0 * 2 * k), fmt(n0 * 2 ** hrs) if n0 * 2 ** hrs < 10**12 else fmt(n0*k*k), fmt(n0 + 2 * hrs)],
          f"Hay {hrs}/{per} = {k} duplicaciones: {n0} × 2^{k} = {fmt(n0*2**k)}.", "Exponencial = multiplica siempre por lo mismo. Cuenta cuántas veces se repite el periodo.")
for i in range(10):
    V = R.choice([40000000, 60000000, 80000000, 50000000]); r = R.choice([10, 15, 20]); n = R.choice([2, 3])
    B.add("FE", "m-fun", 3, f"Un carro de {money(V)} se deprecia {r} % cada año sobre su valor del año anterior. ¿Cuál será su valor dentro de {n} años?",
          money(V * (1 - r / 100) ** n), [money(V * (1 - r * n / 100)), money(V * (r / 100) ** n), money(V - V * r / 100)],
          f"{fmt(V)} × (1 − {r/100:.2f})^{n} = {money(V*(1-r/100)**n)}.".replace("0.", "0,"), "Depreciación porcentual anual = exponencial decreciente: ×(1 − r)ⁿ.")

# ---------- 20. logaritmos (FE) ----------
for b, x in [(2, 8), (2, 32), (3, 81), (10, 1000), (10, 0.01), (5, 125), (2, 64), (4, 16), (10, 100000), (3, 27), (2, 1 / 8), (9, 3)]:
    import math
    v = round(math.log(x, b), 6)
    vs = frac(Fraction(v).limit_denominator(10))
    B.add("FE", "m-fun", 2, f"¿Cuál es el valor de log₍{b}₎({fmt(x) if x >= 1 else frac(Fraction(x).limit_denominator(1000))})?",
          vs, [frac(Fraction(x).limit_denominator(1000) / b) if x >= 1 else str(-int(1/x)), str(int(x * b)) if x*b<10**6 else "1", frac(Fraction(v).limit_denominator(10) + 1)],
          f"log_b(x) responde: ¿a qué exponente elevo {b} para obtener {fmt(x) if x>=1 else frac(Fraction(x).limit_denominator(1000))}? → {b}^{vs}.", "Logaritmo = «¿cuántas veces multiplico la base?». log₂8 = 3 porque 2·2·2 = 8.")

# ---------- 21. sucesiones (FE / IR) ----------
for i in range(16):
    if i % 2 == 0:
        a1 = R.randint(2, 15); d = R.choice([3, 4, 5, 6, 7, -2]); n = R.choice([20, 25, 30, 50])
        seq = [a1 + d * k for k in range(4)]
        B.add("FE", "m-suc", 2, f"En la sucesión {', '.join(map(str, seq))}, … ¿cuál es el término que ocupa la posición {n}?",
              str(a1 + (n - 1) * d), [str(a1 + n * d), str(a1 * n), str(d * n)], f"aₙ = a₁ + (n − 1)d = {a1} + {n-1}·{d} = {a1+(n-1)*d}.", "Progresión aritmética: a₁ + (n − 1)·d. El «−1» es porque el primer término no suma d.")
    else:
        a1 = R.choice([1, 2, 3, 5]); r = R.choice([2, 3]); n = R.choice([6, 7, 8])
        seq = [a1 * r**k for k in range(4)]
        B.add("IR", "m-suc", 2, f"Observa el patrón {', '.join(map(str, seq))}, … ¿Qué expresión da el término general aₙ?",
              f"aₙ = {a1}·{r}^(n−1)" if a1 != 1 else f"aₙ = {r}^(n−1)", [f"aₙ = {a1} + {r}(n − 1)", f"aₙ = {a1}·{r}ⁿ", f"aₙ = {r}n + {a1}"],
              f"Cada término se multiplica por {r}: geométrica con a₁ = {a1}, razón {r}.", "Si se SUMA lo mismo → aritmética. Si se MULTIPLICA → geométrica.")

# ---------- 22. Pitágoras (FE) ----------
triples = [(3, 4, 5), (5, 12, 13), (6, 8, 10), (8, 15, 17), (9, 12, 15), (7, 24, 25), (12, 16, 20), (20, 21, 29)]
for i in range(16):
    a, b, c = R.choice(triples); k = R.choice([1, 1, 2, 0.5]) if c * 0.5 == int(c * 0.5) else 1
    a, b, c = a * k, b * k, c * k
    tipo = i % 3
    if tipo == 0:
        q = f"Una escalera de {fmt(c)} m se apoya en una pared vertical. Su base queda a {fmt(a)} m de la pared. ¿A qué altura toca la pared?"; ans = b; w = [c - a, a + b - c + 1 if a + b - c + 1 != b else c, sqrt(c**2 + a**2)]
    elif tipo == 1:
        q = f"Un parque rectangular mide {fmt(a)} m por {fmt(b)} m. ¿Cuánto mide el camino diagonal que lo cruza?"; ans = c; w = [a + b, (a + b) / 2, a * b / 10]
    else:
        q = f"Una cometa está atada con una cuerda tensa de {fmt(c)} m. Su sombra queda justo debajo, a {fmt(b)} m del niño. ¿A qué altura vuela?"; ans = a; w = [c - b, sqrt(c**2 + b**2), c / 2]
    B.add("FE", "m-sem", 2, q, f"{fmt(round(ans,2))} m", [f"{fmt(round(x, 2))} m" for x in w], f"Pitágoras: c² = a² + b². Con {fmt(a)}, {fmt(b)}, {fmt(c)}: {fmt(a**2)} + {fmt(b**2)} = {fmt(c**2)}.",
          "Ternas famosas: 3-4-5, 5-12-13, 8-15-17 (y sus múltiplos). ¡Reconocerlas ahorra tiempo!")

# ---------- 23. áreas y volúmenes (FE) ----------
for i in range(16):
    t = i % 4
    if t == 0:
        r = R.choice([1, 2, 3, 5]); h = R.choice([10, 20, 30]); V = 3.14 * r * r * h
        B.add("FE", "m-geo", 2, f"Un tanque cilíndrico tiene radio {r} m y altura {h} m. Usando π ≈ 3,14, ¿cuál es su volumen?",
              f"{fmt(round(V,2))} m³", [f"{fmt(round(2*3.14*r*h,2))} m³", f"{fmt(round(3.14*r*h,2))} m³", f"{fmt(round(3.14*(2*r)**2*h,2))} m³"], f"V = πr²h = 3,14·{r}²·{h} = {fmt(round(V,2))} m³.", "Cilindro = área de la base (πr²) × altura. Si te dan el diámetro, ¡divídelo entre 2!")
    elif t == 1:
        l, a, h = R.choice([(20, 10, 5), (40, 25, 30), (50, 30, 20), (30, 30, 30)])
        B.add("FE", "m-geo", 2, f"Una pecera tiene forma de caja de {l} cm × {a} cm × {h} cm. ¿Cuántos litros caben en ella? (1 L = 1.000 cm³)",
              f"{fmt(l*a*h/1000)} L", [f"{fmt(l*a*h/100)} L", f"{fmt(l*a*h)} L", f"{fmt(2*(l*a+l*h+a*h)/1000)} L"], f"V = {l}·{a}·{h} = {fmt(l*a*h)} cm³ = {fmt(l*a*h/1000)} L.", "1 litro = 1 dm³ = 1.000 cm³. 1 m³ = 1.000 L.")
    elif t == 2:
        L = R.choice([8, 10, 12, 14]); r = L / 2
        A = L * L - 3.14 * r * r
        B.add("FE", "m-geo", 3, f"En un cuadrado de {L} cm de lado se dibuja el círculo más grande posible. Con π ≈ 3,14, ¿cuál es el área de la región del cuadrado que queda fuera del círculo?",
              f"{fmt(round(A,2))} cm²", [f"{fmt(round(L*L-3.14*L*L,2)) if L*L-3.14*L*L>0 else fmt(round(3.14*r*r,2))} cm²", f"{fmt(round(L*L - 2*3.14*r,2))} cm²", f"{fmt(round(L*L/4,2))} cm²"],
              f"Cuadrado − círculo = {L}² − 3,14·{fmt(r)}² = {fmt(round(A,2))} cm². El radio es la mitad del lado.", "Áreas «sombreadas»: grande − pequeña.")
    else:
        n = R.choice([5, 6, 8, 10, 12])
        B.add("FE", "m-geo", 2, f"¿Cuánto mide cada ángulo interno de un polígono regular de {n} lados?",
              f"{fmt(180*(n-2)/n)}°", [f"{fmt(360/n)}°", f"{fmt(180*(n-2))}°", f"{fmt(180*n/(n+2))}°"], f"Suma = 180°(n − 2) = {180*(n-2)}°; cada uno = {180*(n-2)}/{n} = {fmt(180*(n-2)/n)}°.", "Suma de ángulos internos: 180·(n − 2). Triángulo 180, cuadrilátero 360, pentágono 540…")

# perímetro vs área (AR)
for i in range(8):
    a, b = R.choice([(4, 9), (3, 12), (2, 18), (6, 6), (1, 36)])
    c, d = R.choice([(p, q) for p, q in [(4, 9), (3, 12), (2, 18), (6, 6), (1, 36)] if (p, q) != (a, b)])
    B.add("AR", "m-geo", 3, f"Dos jardines rectangulares miden {a} m × {b} m y {c} m × {d} m. Alguien afirma: «como tienen la misma área, necesitan la misma cantidad de cerca». ¿Es cierto?",
          f"No, porque aunque ambas áreas son 36 m², los perímetros son {2*(a+b)} m y {2*(c+d)} m.", ["Sí, porque área y perímetro son proporcionales.", "Sí, porque ambos son rectángulos.", f"No, porque las áreas son distintas: {a*b} m² y {c*d+1} m²."],
          "Área igual NO implica perímetro igual. El cuadrado es el rectángulo de menor perímetro para un área dada.", "Contraejemplo rápido: 1×36 y 6×6 tienen la misma área, ¡pero cercas muy distintas!")

# ---------- 24. trigonometría (FE / IR) ----------
ang = {30: (0.5, 0.866, 0.577), 45: (0.707, 0.707, 1.0), 60: (0.866, 0.5, 1.732)}
for i in range(18):
    a = R.choice([30, 45, 60]); s, c, t = ang[a]
    tipo = i % 3
    if tipo == 0:
        d = R.choice([10, 20, 30, 50])
        B.add("FE", "m-trig", 2, f"Desde un punto ubicado a {d} m de la base de un edificio se observa su parte más alta con un ángulo de elevación de {a}°. (tan {a}° ≈ {fmt(t)}). ¿Cuál es la altura aproximada del edificio?",
              f"{fmt(round(d*t,1))} m", [f"{fmt(round(d*s,1))} m", f"{fmt(round(d/t,1))} m", f"{fmt(round(d*c,1))} m"], f"tan θ = opuesto/adyacente → h = {d}·tan {a}° ≈ {fmt(round(d*t,1))} m.", "CO·HI, CA·HI, CO·CA: «Coca con Hielo, Cola con Hielo, Coca-Cola» → sen = CO/HI, cos = CA/HI, tan = CO/CA.")
    elif tipo == 1:
        h = R.choice([4, 6, 10, 12])
        B.add("FE", "m-trig", 2, f"Una rampa de {h} m de longitud forma un ángulo de {a}° con el piso (sen {a}° ≈ {fmt(s)}). ¿A qué altura llega?",
              f"{fmt(round(h*s,2))} m", [f"{fmt(round(h*c,2))} m", f"{fmt(round(h*t,2))} m", f"{fmt(round(h/s,2))} m"], f"La rampa es la hipotenusa: altura = {h}·sen {a}° ≈ {fmt(round(h*s,2))} m.", "La hipotenusa siempre está frente al ángulo recto y es el lado más largo.")
    else:
        B.add("IR", "m-trig", 3, f"En un triángulo rectángulo, el ángulo θ mide {a}°. Si el cateto opuesto a θ mide x y la hipotenusa mide 2x·sen({90-a}°)/cos({90-a}°)·0 + h, ¿qué razón corresponde a cos θ?",
              "cateto adyacente / hipotenusa", ["cateto opuesto / hipotenusa", "cateto opuesto / cateto adyacente", "hipotenusa / cateto adyacente"], "cos θ = CA/HI (Cola con Hielo).", "Coca con Hielo (sen), Cola con Hielo (cos), Coca-Cola (tan).") if False else None
for i in range(8):
    angs = R.choice([(30, 60), (40, 80), (35, 75), (45, 60), (50, 70)])
    A, Bn = angs; C = 180 - A - Bn; lado = R.choice([2, 5, 10])
    B.add("IR", "m-trig", 3, f"En un triángulo, el lado a = {lado} cm está frente a un ángulo de {A}°, y el ángulo opuesto al lado b mide {Bn}°. ¿Qué expresión permite calcular b?",
          f"b = {lado}·sen {Bn}° / sen {A}°", [f"b = {lado}·sen {A}° / sen {Bn}°", f"b = {lado}·sen {C}° / sen {A}°", f"b = {lado}·cos {Bn}° / cos {A}°"],
          f"Ley del seno: a/sen A = b/sen B → b = a·sen B/sen A.", "Ley del seno: cada lado ÷ seno del ángulo OPUESTO da lo mismo. Empareja lado con su ángulo de enfrente.")
# identidades
idents = [("sen²θ + cos²θ", "1", ["0", "tan²θ", "2senθcosθ"]), ("tan θ", "sen θ / cos θ", ["cos θ / sen θ", "1 / sen θ", "sen θ · cos θ"]),
          ("1 + tan²θ", "sec²θ", ["csc²θ", "cos²θ", "1"]), ("sen(2θ)", "2 senθ cosθ", ["2 senθ", "sen²θ − cos²θ", "senθ + cosθ"]),
          ("cos²θ − sen²θ", "cos(2θ)", ["sen(2θ)", "1", "−1"]), ("1 − cos²θ", "sen²θ", ["cos²θ", "tan²θ", "1"]), ("sen(90° − θ)", "cos θ", ["sen θ", "−sen θ", "tan θ"]),
          ("1 + cot²θ", "csc²θ", ["sec²θ", "tan²θ", "sen²θ"])]
for e, a_, w_ in idents:
    B.add("FE", "m-trig", 2, f"¿A qué expresión es equivalente {e}?", a_, w_, f"Identidad trigonométrica fundamental: {e} = {a_}.", "«Sencillo más Cosillo es Uno»: sen² + cos² = 1. Divide todo entre cos² y sale 1 + tan² = sec².")

# ---------- 25. plano cartesiano (FE / IR) ----------
for i in range(16):
    x1, y1, x2, y2 = R.randint(-6, 4), R.randint(-5, 5), R.randint(-2, 8), R.randint(-4, 7)
    t = i % 4
    if t == 0:
        dx, dy = R.choice([(3, 4), (6, 8), (5, 12), (8, 6)]); x2, y2 = x1 + dx, y1 + dy
        B.add("FE", "m-coord", 2, f"¿Cuál es la distancia entre los puntos A({x1}, {y1}) y B({x2}, {y2})?", str(int(sqrt(dx*dx+dy*dy))), [str(dx + dy), str(abs(dx - dy)), str(dx*dx+dy*dy)],
              f"d = √(Δx² + Δy²) = √({dx}² + {dy}²) = {int(sqrt(dx*dx+dy*dy))}.", "La distancia es Pitágoras disfrazado: Δx y Δy son los catetos.")
    elif t == 1:
        B.add("FE", "m-coord", 1, f"¿Cuál es el punto medio del segmento con extremos ({x1}, {y1}) y ({x2}, {y2})?", f"({fmt((x1+x2)/2)}, {fmt((y1+y2)/2)})", [f"({fmt((x2-x1)/2)}, {fmt((y2-y1)/2)})", f"({x1+x2}, {y1+y2})", f"({fmt((x1+y1)/2)}, {fmt((x2+y2)/2)})"],
              "Punto medio = promedio de las x y promedio de las y.", "Punto medio = «el promedio de las coordenadas».")
    elif t == 2:
        eje = R.choice(["x", "y", "origen"])
        res = {"x": (x1, -y1), "y": (-x1, y1), "origen": (-x1, -y1)}[eje]
        w = [str(v) for k2, v in {"x": (x1, -y1), "y": (-x1, y1), "origen": (-x1, -y1), "id": (y1, x1)}.items() if k2 != eje]
        B.add("IR", "m-coord", 2, f"El punto P({x1}, {y1}) se refleja respecto {'al eje ' + eje if eje != 'origen' else 'al origen'}. ¿Cuáles son las coordenadas de su imagen?",
              str(res).replace(" ", " "), [x.replace(" ", " ") for x in w], "Reflexión en eje x: cambia el signo de y. En eje y: cambia el de x. En el origen: cambian ambos.", "Reflejar en el eje x = «x se queda, y cambia de signo».")
    else:
        dx, dy = R.randint(-5, 5), R.randint(-5, 5)
        if dx == 0 and dy == 0: dx = 3
        B.add("FE", "m-coord", 1, f"Se traslada el punto ({x1}, {y1}) aplicando el vector ({dx}, {dy}). ¿Cuál es el punto resultante?", f"({x1+dx}, {y1+dy})", [f"({x1-dx}, {y1-dy})", f"({x1*dx}, {y1*dy})", f"({x1+dy}, {y1+dx})"],
              "Traslación: se suman las componentes del vector.", "Traslación = sumar el vector, componente a componente.")

# ---------- 26. media, mediana, moda (FE / IR / AR) ----------
for i in range(22):
    n = R.choice([5, 6, 7, 8, 9])
    data = sorted(R.choice(range(1, 21)) for _ in range(n))
    med = (data[n // 2] if n % 2 else (data[n // 2 - 1] + data[n // 2]) / 2)
    mean = sum(data) / n
    medida = i % 3
    ctxt = R.choice(["las notas (sobre 20) de un quiz", "los goles por partido de un equipo", "las horas de sueño registradas (×0,5) por un estudiante", "las ventas diarias (en unidades) de una tienda"])
    shuffled = data[:]; R.shuffle(shuffled)
    if medida == 0:
        B.add("FE", "m-est", 1, f"Los datos {', '.join(map(str, shuffled))} corresponden a {ctxt}. ¿Cuál es la mediana?", fmt(med), [fmt(shuffled[n // 2]), fmt(round(mean, 2)), fmt((data[0] + data[-1]) / 2) if (data[0] + data[-1]) / 2 != med else fmt(med + 1)],
              f"Ordenados: {', '.join(map(str, data))}. La mediana es {'el promedio de los dos datos centrales' if n % 2 == 0 else 'el dato central'}: {fmt(med)}.", "Mediana: ¡PRIMERO ORDENA! Luego mira al centro. Con cantidad par, promedia los dos del medio.")
    elif medida == 1:
        B.add("FE", "m-est", 1, f"Los datos {', '.join(map(str, shuffled))} corresponden a {ctxt}. ¿Cuál es el promedio (media)?", fmt(round(mean, 2)), [fmt(med) if med != round(mean, 2) else fmt(med + 1), fmt(sum(data)), fmt(round(sum(data) / (n - 1), 2))],
              f"Suma = {sum(data)}; ÷ {n} = {fmt(round(mean,2))}.", "Media = suma ÷ cantidad. Verifica que el promedio quede entre el menor y el mayor dato.")
    else:
        B.add("FE", "m-est", 1, f"¿Cuál es el rango de los datos {', '.join(map(str, shuffled))}?", str(data[-1] - data[0]), [str(data[-1]), str(n), str(shuffled[-1] - shuffled[0]) if shuffled[-1]-shuffled[0] != data[-1]-data[0] else str(data[-1]-data[0]+2)],
              f"Rango = mayor − menor = {data[-1]} − {data[0]} = {data[-1]-data[0]}.", "Rango = máximo − mínimo. Mide qué tan dispersos están los extremos.")
# nota necesaria (FE)
for i in range(12):
    notas = [round(R.uniform(2.5, 4.8), 1) for _ in range(3)]; meta = R.choice([3.5, 4.0, 3.8, 4.2])
    need = round(meta * 4 - sum(notas), 1)
    if not (0 < need <= 5): continue
    B.add("FE", "m-est", 2, f"{nom()} tiene notas de {', '.join(fmt(x) for x in notas)} en tres evaluaciones con igual peso. ¿Qué nota necesita en la cuarta para que su promedio sea {fmt(meta)}?",
          fmt(need), [fmt(round(meta * 3 - sum(notas) + meta, 1) + 0.3 if round(meta * 3 - sum(notas) + meta, 1) == need else round(meta*3-sum(notas)+meta,1)), fmt(round(sum(notas) / 3, 1)), fmt(round(meta + (meta - sum(notas)/3), 1)) if round(meta + (meta - sum(notas)/3), 1) != need else fmt(need + 0.4)],
          f"Necesita sumar {fmt(meta)}×4 = {fmt(meta*4)}. Lleva {fmt(round(sum(notas),1))}; le faltan {fmt(need)}.", "Truco: promedio deseado × número total de notas = suma que necesitas.")
# media vs mediana (AR)
for i in range(10):
    base = sorted(R.randint(1, 3) * 1000000 for _ in range(6)); out = R.choice([20000000, 30000000, 50000000])
    sal = base + [out]
    mean = sum(sal) / 7; med = sorted(sal)[3]
    B.add("AR", "m-est", 3, f"En una pequeña empresa los salarios mensuales son: {', '.join(money(x) for x in sal)}. El gerente dice que «el salario típico es {money(mean)}». ¿Por qué esta afirmación es engañosa?",
          f"Porque el promedio se infla por un salario muy alto; la mediana ({money(med)}) representa mejor al empleado típico.",
          ["Porque el promedio siempre es menor que la mediana.", "Porque para hallar el salario típico hay que sumar todos los salarios.", f"Porque el salario típico es el mayor: {money(out)}."],
          f"Un dato atípico (outlier) arrastra la media. Media ≈ {money(mean)}, mediana = {money(med)}.", "Con datos extremos (salarios, precios de casas) la mediana es más representativa que la media.")
# promedio ponderado (AR) estilo cuadernillo
for i in range(8):
    a1, b1 = R.randint(55, 70), R.randint(55, 70); n1, n2 = R.choice([(10, 30), (40, 10), (15, 45), (20, 20)])
    B.add("AR", "m-est", 3, f"El grupo A ({n1} estudiantes) obtuvo promedio {a1} y el grupo B ({n2} estudiantes) obtuvo promedio {b1}. Una persona dice que el promedio de todos es ({a1} + {b1})/2. Esta afirmación es",
          "correcta solo si ambos grupos tienen la misma cantidad de estudiantes; en otro caso se debe ponderar por el tamaño de cada grupo." if n1 != n2 else "correcta, porque ambos grupos tienen la misma cantidad de estudiantes.",
          ["correcta, porque el promedio de promedios siempre es el promedio total.", "incorrecta, porque se deben sumar los dos promedios.", "incorrecta, porque se necesita conocer la nota de cada estudiante para cualquier comparación."] if n1 != n2 else ["incorrecta, porque los promedios nunca se pueden promediar.", "incorrecta, porque se debe ponderar por la nota máxima.", "correcta, porque el promedio de promedios siempre es el promedio total."],
          f"Promedio total = ({n1}·{a1} + {n2}·{b1})/{n1+n2} = {fmt(round((n1*a1+n2*b1)/(n1+n2),2))}.", "Promedio de promedios solo funciona con grupos del MISMO tamaño. Si no, pondera.")

# ---------- 27. conteo (FE) ----------
for i in range(14):
    a, b, c = R.randint(2, 6), R.randint(2, 5), R.randint(2, 4)
    thing = R.choice([("camisas", "pantalones", "pares de zapatos", "atuendos"), ("entradas", "platos fuertes", "postres", "menús"), ("colores", "tamaños", "materiales", "diseños de maleta")])
    B.add("FE", "m-conteo", 1, f"Se tienen {a} {thing[0]}, {b} {thing[1]} y {c} {thing[2]}. ¿Cuántos {thing[3]} distintos se pueden formar eligiendo uno de cada tipo?",
          str(a * b * c), [str(a + b + c), str(a * b + c), str((a + b + c) * 2)], f"Principio multiplicativo: {a}·{b}·{c} = {a*b*c}.", "«Y» (uno de cada) → MULTIPLICA. «O» (uno u otro) → SUMA.")
for i in range(10):
    L = R.choice([2, 3]); D = R.choice([2, 3, 4])
    total = 26**L * 10**D if R.random() < 0.5 else 0
    rep = R.random() < 0.5
    n = 10
    if rep:
        ans = 10**D
        B.add("FE", "m-conteo", 2, f"¿Cuántas claves de {D} dígitos (del 0 al 9) se pueden formar si los dígitos SÍ se pueden repetir?", fmt(ans), [fmt(perm(10, D)), fmt(10 * D), fmt(comb(10, D))], f"10 opciones en cada posición: 10^{D} = {fmt(ans)}.", "Con repetición: nᵏ. Sin repetición y con orden: n·(n−1)·…")
    else:
        ans = perm(10, D)
        B.add("FE", "m-conteo", 2, f"¿Cuántas claves de {D} dígitos (del 0 al 9) se pueden formar si NO se puede repetir ningún dígito?", fmt(ans), [fmt(10**D), fmt(comb(10, D)), fmt(10 * D)], f"10·9·… ({D} factores) = {fmt(ans)}.", "Sin repetición: cada posición tiene una opción menos que la anterior.")
# combinaciones/permutaciones (FE / AR)
for i in range(16):
    n = R.randint(5, 10); k = R.randint(2, 4)
    orden = i % 2 == 0
    if orden:
        B.add("FE", "m-conteo", 2, f"En una carrera participan {n} atletas. ¿De cuántas maneras se pueden repartir las medallas de oro, plata y bronce?" if k == 3 else f"De un grupo de {n} estudiantes se eligen presidente{' y vicepresidente' if k == 2 else ', vicepresidente, secretario y tesorero'}. ¿Cuántas maneras hay?",
              fmt(perm(n, k)), [fmt(comb(n, k)), fmt(n**k), fmt(n * k)], f"Importa el orden (cargos distintos): P({n},{k}) = {fmt(perm(n,k))}.", "«P de Podio»: si los puestos son distintos, importa el orden → permutación.")
    else:
        B.add("FE", "m-conteo", 2, f"De un grupo de {n} estudiantes se debe escoger un comité de {k} personas (sin cargos). ¿Cuántos comités diferentes se pueden formar?",
              fmt(comb(n, k)), [fmt(perm(n, k)), fmt(n * k), fmt(comb(n, k) * 2)], f"No importa el orden: C({n},{k}) = {n}!/({k}!·{n-k}!) = {fmt(comb(n,k))}.", "«C de Comité»: si el grupo no tiene cargos, el orden no importa → combinación.")
for i in range(8):
    a, ka, b, kb = R.randint(4, 7), 2, R.randint(3, 6), R.choice([2, 3])
    if kb > b: kb = 2
    B.add("FE", "m-conteo", 3, f"Un colegio envía {ka + kb} estudiantes a un foro: {ka} de décimo (hay {a} preparados) y {kb} de once (hay {b} preparados). ¿Cuántos grupos distintos pueden formarse?",
          str(comb(a, ka) * comb(b, kb)), [str(comb(a, ka) + comb(b, kb)), str(comb(a + b, ka + kb)), str(a * b)], f"C({a},{ka})·C({b},{kb}) = {comb(a,ka)}·{comb(b,kb)} = {comb(a,ka)*comb(b,kb)}.", "Dos elecciones independientes («y») → se multiplican las combinaciones.")

# ---------- 28. probabilidad (FE / AR) ----------
for i in range(18):
    r, a, v = R.randint(2, 8), R.randint(2, 8), R.randint(1, 6); T = r + a + v
    t = i % 3
    if t == 0:
        B.add("FE", "m-prob", 1, f"Una bolsa tiene {r} balotas rojas, {a} azules y {v} verdes. Si se saca una al azar, ¿cuál es la probabilidad de que NO sea roja?",
              frac(Fraction(a + v, T)), [frac(Fraction(r, T)), frac(Fraction(a + v, r)), frac(Fraction(1, 3))], f"Casos favorables {a+v} / posibles {T}.", "Probabilidad del complemento: P(no A) = 1 − P(A).")
    elif t == 1:
        p = Fraction(r, T) * Fraction(r - 1, T - 1)
        B.add("FE", "m-prob", 3, f"Una bolsa tiene {r} balotas rojas y {T - r} de otros colores. Se sacan dos, una tras otra, SIN devolver la primera. ¿Cuál es la probabilidad de que ambas sean rojas?",
              frac(p), [frac(Fraction(r, T) ** 2), frac(Fraction(2 * r, T)), frac(Fraction(r - 1, T - 1))], f"({r}/{T})·({r-1}/{T-1}) = {frac(p)}.", "Sin reposición: el segundo cociente pierde una balota arriba y abajo.")
    else:
        B.add("FE", "m-prob", 2, f"Se lanzan dos dados de seis caras. ¿Cuál es la probabilidad de que la suma sea {(s:=R.choice([5,6,7,8,9,10]))}?",
              frac(Fraction(6 - abs(7 - s), 36)), [frac(Fraction(1, 11)), frac(Fraction(s, 36)), frac(Fraction(1, 6)) if s != 7 else frac(Fraction(1, 12))], f"Hay {6-abs(7-s)} pares que suman {s} de 36 posibles.", "Dos dados: 36 resultados. El 7 es la suma más probable (6 formas).")
B.add("AR", "m-prob", 3, "Se lanza una moneda 5 veces y sale cara las 5. Alguien afirma que en el sexto lanzamiento es más probable que salga sello. La afirmación es",
      "falsa, porque los lanzamientos son independientes y la probabilidad sigue siendo 1/2.", ["verdadera, porque los resultados tienden a equilibrarse.", "verdadera, porque ya salieron muchas caras.", "falsa, porque ahora es más probable que salga cara."],
      "La moneda no tiene memoria: falacia del jugador.", "Eventos independientes: el pasado no cambia la probabilidad futura.")
for k in [2, 3, 4, 5]:
    a, b = 7 + k, 4 + k
    def ways(t, s):
        return sum(1 for x in range(1, 7) for y in range(1, 7) if 2 + x + y == t) if False else sum(1 for x in range(1, 7) for y in range(1, 7) if k + x + y == t)
    wa, wb = ways(a, 0), ways(b, 0)
    if wa == wb: continue
    best, worst = (a, b) if wa > wb else (b, a)
    B.add("AR", "m-prob", 3, f"En una rifa se suman los números de tres balotas (del 1 al 6, con reposición). En la primera salió {k}. ¿Por qué es más probable que gane quien escogió {best} que quien escogió {worst}?",
          f"Porque con las dos balotas restantes hay {max(wa,wb)} formas de completar {best} y solo {min(wa,wb)} de completar {worst}.", [f"Porque {max(a,b)} es mayor y los números grandes son más probables.", "Porque es más probable seguir obteniendo números pares.", "Porque las dos balotas restantes favorecen siempre los números cercanos a 18."],
          "Cuenta los pares (x, y) que completan cada suma.", "Cuando hay suma de dados/balotas: haz la tabla de pares y cuenta.")

# ---------- 29. conjuntos (FE) ----------
for i in range(14):
    A_, B_, both = R.randint(15, 40), R.randint(12, 35), R.randint(3, 10); none = R.randint(0, 10); T = A_ + B_ - both + none
    act = R.choice([("fútbol", "música"), ("inglés", "francés"), ("Netflix", "YouTube"), ("matemáticas", "física")])
    q = R.choice([0, 1])
    if q == 0:
        B.add("FE", "m-conj", 2, f"De {T} estudiantes, {A_} practican {act[0]}, {B_} {act[1]} y {both} ambas. ¿Cuántos no practican ninguna?", str(none), [str(abs(T - A_ - B_)) if abs(T - A_ - B_) != none else str(none + both), str(both), str(T - A_ - B_ + 2*both)],
              f"|A∪B| = {A_} + {B_} − {both} = {A_+B_-both}; ninguno = {T} − {A_+B_-both} = {none}.", "Unión: suma y resta la intersección (no la cuentes dos veces).")
    else:
        B.add("FE", "m-conj", 2, f"De {T} estudiantes, {A_} prefieren {act[0]}, {B_} {act[1]} y {both} ambos. ¿Cuántos prefieren SOLO {act[0]}?", str(A_ - both), [str(A_), str(A_ + both), str(A_ + B_ - both)],
              f"Solo A = {A_} − {both} = {A_-both}.", "En el Venn, llena SIEMPRE primero la intersección.")

# ---------- 30. lectura de tablas / gráficas de línea (IR) ----------
meses = ["Ene", "Feb", "Mar", "Abr", "May", "Jun"]
for i in range(16):
    vals = [R.randint(20, 90) for _ in meses]
    diffs = [vals[j + 1] - vals[j] for j in range(5)]
    j = max(range(5), key=lambda k: diffs[k])
    g = {"type": "line", "title": "Ventas mensuales (millones de $)", "labels": meses, "values": vals, "unit": "millones"}
    if i % 2 == 0:
        B.add("IR", "m-est", 2, "La gráfica muestra las ventas de una empresa en el primer semestre. ¿Entre qué meses se presentó el mayor aumento?",
              f"Entre {meses[j]} y {meses[j+1]}", [f"Entre {meses[k]} y {meses[k+1]}" for k in sorted(range(5), key=lambda k: diffs[k])[:3] if k != j],
              f"El mayor aumento es {diffs[j]} millones ({vals[j]} → {vals[j+1]}).", "Mayor aumento = segmento más empinado hacia arriba, no el punto más alto.", g=g)
    else:
        mx = max(vals); mn = min(vals)
        B.add("IR", "m-est", 1, "Según la gráfica de ventas, ¿cuál fue la diferencia entre el mes de mayores ventas y el de menores ventas?",
              f"{mx - mn} millones", [f"{mx} millones", f"{round(sum(vals)/6)} millones", f"{abs(vals[-1]-vals[0]) if abs(vals[-1]-vals[0]) != mx-mn else mx-mn+5} millones"], f"{mx} − {mn} = {mx-mn}.", "Lee los ejes: unidad y escala antes de responder.", g=g)

# ---------- 31. argumentación de procedimientos (AR) ----------
procs = [("Para calcular el 15 % de 80.000, Carlos calcula el 10 % (8.000), luego la mitad de eso (4.000) y suma ambos.", True, "10 % + 5 % = 15 %; 8.000 + 4.000 = 12.000."),
         ("Para calcular el 25 % de una cantidad, Laura la divide entre 4.", True, "25 % = 1/4."),
         ("Para hallar el área de un círculo de diámetro 10, Pedro calcula π·10².", False, "Debe usar el radio (5): π·5² = 25π."),
         ("Para convertir 3 m² a cm², Sara multiplica por 100.", False, "1 m² = 10.000 cm²; se multiplica por 100²."),
         ("Para resolver 2(x + 3) = 14, Andrés divide entre 2 y luego resta 3.", True, "x + 3 = 7 → x = 4."),
         ("Para saber cuánto subió un precio de 50 a 60, Juana calcula 10/60 × 100.", False, "La variación se calcula respecto al valor INICIAL: 10/50 = 20 %."),
         ("Para promediar 4 notas de igual peso, Felipe suma las notas y divide entre 4.", True, "Es la definición de media."),
         ("Para hallar la probabilidad de sacar dos ases seguidos sin reposición, Ana calcula (4/52)².", False, "Sin reposición: (4/52)·(3/51)."),
         ("Para calcular un descuento del 20 % y luego otro del 10 %, Luis aplica un descuento total del 30 %.", False, "0,8·0,9 = 0,72 → descuento real del 28 %."),
         ("Para hallar el volumen de una caja, Tomás multiplica largo, ancho y alto.", True, "V = l·a·h."),
         ("Para calcular la pendiente entre (1, 3) y (4, 9), Marta calcula (9 − 3)/(4 − 1).", True, "m = 6/3 = 2."),
         ("Para hallar la mediana de 7, 2, 9, 4, 5, Diego toma el dato del centro: 9.", False, "Primero se ordena: 2, 4, 5, 7, 9 → mediana 5."),
         ("Para saber cuántos saludos hay entre 6 personas (todos se saludan una vez), Eva calcula 6·5.", False, "Cada saludo se contó dos veces: 6·5/2 = 15."),
         ("Para convertir 72 km/h a m/s, Iván divide entre 3,6.", True, "72/3,6 = 20 m/s."),
         ("Para hallar el 120 % de 50, Nora multiplica 50 por 1,2.", True, "120 % = 1,2 → 60.")]
for t, ok, why in procs:
    B.add("AR", "m-ecu" if "x" in t else ("m-prob" if "probabilidad" in t else "m-porc"), 3, f"{t} ¿El procedimiento es válido?",
          f"{'Sí' if ok else 'No'}, porque {why[0].lower() + why[1:]}", [f"{'No' if ok else 'Sí'}, porque {w}" for w in ["los porcentajes siempre se calculan sobre el resultado final.", "el procedimiento siempre funciona sin importar los datos.", "se necesitan más datos para decidir."]],
          why, "En preguntas de «¿es válido?», ejecuta tú el procedimiento con números sencillos y compara.")

# ---------- 32. estimación / aproximación (FE) ----------
for i in range(12):
    a = R.choice([198, 302, 49, 1999, 4.98, 51]); b = R.choice([21, 39, 12, 9.8, 49])
    ex_ = a * b
    B.add("FE", "m-rac", 1, f"Sin calculadora, ¿cuál es la mejor estimación de {fmt(a)} × {fmt(b)}?", fmt(round(ex_, -1 if ex_ > 100 else 0)), [fmt(round(ex_ * 10, -1)), fmt(round(ex_ / 10, 0)), fmt(round(ex_ * 0.6, -1))],
          f"Redondea: {fmt(round(a, -1) if a > 20 else round(a))} × {fmt(round(b, -1) if b > 20 else round(b))} ≈ {fmt(round(a, -1 if a > 20 else 0) * round(b, -1 if b > 20 else 0))}. El valor exacto es {fmt(round(ex_,2))}.",
          "Estima antes de calcular: redondear y comparar órdenes de magnitud elimina opciones absurdas en segundos.")

print("mat", B.dump("out/mat.json"))
