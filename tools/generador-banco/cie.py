from core import *
from math import sqrt
from fractions import Fraction

B = Bank("cie", 1105)
R = B.rng
G = 10

# =================== FÍSICA ===================
# 1. MRU
for i in range(14):
    v = R.choice([5, 8, 10, 15, 20, 25, 30]); t = R.choice([4, 6, 10, 12, 20, 30])
    k = i % 3
    if k == 0:
        B.add("UC", "c-cine", 1, f"Un ciclista se mueve con rapidez constante de {v} m/s durante {t} s. ¿Qué distancia recorre?", f"{v*t} m", [f"{v+t} m", f"{fmt(round(v/t,2))} m", f"{v*t*2} m"], f"d = v·t = {v}·{t} = {v*t} m.", "Triángulo «D-V-T»: tapa lo que buscas. d = v·t, v = d/t, t = d/v.")
    elif k == 1:
        d = v * t
        B.add("UC", "c-cine", 1, f"Un bus recorre {d} m en {t} s con rapidez constante. ¿Cuál es su rapidez?", f"{v} m/s", [f"{d*t} m/s", f"{fmt(round(t/d,3))} m/s", f"{v*2} m/s"], f"v = d/t = {d}/{t} = {v} m/s.", "Para pasar km/h → m/s divide por 3,6; m/s → km/h multiplica por 3,6.")
    else:
        kmh = v * 3.6
        B.add("UC", "c-cine", 2, f"Un carro viaja a {fmt(kmh)} km/h. ¿A cuántos m/s equivale?", f"{v} m/s", [f"{fmt(round(kmh*3.6,1))} m/s", f"{fmt(kmh*1000)} m/s", f"{fmt(round(kmh/60,1))} m/s"], f"{fmt(kmh)} ÷ 3,6 = {v} m/s.", "km/h → m/s: ÷3,6 (porque 1000 m / 3600 s).")
# 2. MRUA y caída libre
for i in range(16):
    k = i % 4
    if k == 0:
        v0 = R.choice([0, 2, 5, 10]); a = R.choice([2, 3, 4, 5]); t = R.choice([3, 4, 5, 6])
        B.add("UC", "c-cine", 2, f"Un carro parte con velocidad de {v0} m/s y acelera uniformemente a {a} m/s². ¿Qué velocidad tiene a los {t} s?", f"{v0+a*t} m/s", [f"{a*t} m/s" if v0 else f"{a+t} m/s", f"{v0*t+a} m/s", f"{fmt(v0*t+0.5*a*t*t)} m/s"], f"v = v₀ + at = {v0} + {a}·{t} = {v0+a*t} m/s.", "MRUA: v = v₀ + a·t; d = v₀t + ½at².")
    elif k == 1:
        t = R.choice([1, 2, 3, 4])
        B.add("UC", "c-cine", 2, f"Se deja caer una piedra desde el reposo (g = 10 m/s², sin rozamiento). ¿Qué distancia ha caído a los {t} s?", f"{5*t*t} m", [f"{10*t} m", f"{10*t*t} m", f"{5*t} m"], f"d = ½gt² = 5·{t}² = {5*t*t} m.", "Caída libre: en 1 s cae 5 m, en 2 s 20 m, en 3 s 45 m (crece con t²).")
    elif k == 2:
        h = R.choice([5, 20, 45, 80])
        t = int(sqrt(2 * h / G))
        B.add("EF", "c-cine", 3, f"Dos esferas, una de 1 kg y otra de 5 kg, se sueltan al mismo tiempo desde {h} m de altura en el vacío. ¿Qué ocurre?", f"Llegan al mismo tiempo ({t} s), porque la aceleración de caída no depende de la masa.",
              ["Llega primero la de 5 kg, porque pesa más.", "Llega primero la de 1 kg, porque es más liviana.", "La de 5 kg llega 5 veces más rápido."], "Sin aire, todos los cuerpos caen con g. Galileo lo mostró; en la Luna, un martillo y una pluma cayeron juntos.", "En el vacío la masa NO importa para la caída.")
    else:
        v = R.choice([10, 20, 30])
        B.add("EF", "c-cine", 3, f"Se lanza una pelota verticalmente hacia arriba con {v} m/s. En el punto más alto, ¿cuál es su velocidad y su aceleración? (g = 10 m/s²)", "Velocidad 0 m/s y aceleración 10 m/s² hacia abajo.", ["Velocidad 0 m/s y aceleración 0 m/s².", f"Velocidad {v} m/s y aceleración 0.", "Velocidad 10 m/s hacia abajo y aceleración 0."],
              "En el punto más alto se detiene un instante, pero la gravedad sigue actuando.", "Trampa clásica: velocidad cero NO significa aceleración cero.")
# 3. Dinámica
for i in range(18):
    k = i % 6
    m = R.choice([2, 4, 5, 10, 20, 50]); a = R.choice([2, 3, 4, 5])
    if k == 0:
        B.add("UC", "c-din", 1, f"¿Qué fuerza neta se necesita para que un cuerpo de {m} kg acelere a {a} m/s²?", f"{m*a} N", [f"{m+a} N", f"{fmt(round(m/a,2))} N", f"{m*a*10} N"], f"F = m·a = {m}·{a} = {m*a} N.", "F = m·a → «FUMA». Si la fuerza neta es cero, la velocidad no cambia.")
    elif k == 1:
        F1 = R.choice([30, 40, 50, 80]); F2 = R.choice([10, 20, 25])
        B.add("UC", "c-din", 2, f"Sobre una caja de {m} kg actúan dos fuerzas horizontales opuestas: {F1} N a la derecha y {F2} N a la izquierda. ¿Cuál es su aceleración?", f"{fmt(round((F1-F2)/m,2))} m/s² a la derecha", [f"{fmt(round((F1+F2)/m,2))} m/s² a la derecha", f"{fmt(round(F1/m,2))} m/s² a la derecha", f"{fmt(round((F1-F2)*m,2))} m/s² a la derecha"],
              f"F neta = {F1} − {F2} = {F1-F2} N; a = {F1-F2}/{m} = {fmt(round((F1-F2)/m,2))} m/s².", "Fuerzas opuestas se restan; en la misma dirección se suman.")
    elif k == 2:
        planeta, gp = R.choice([("la Luna", 1.6), ("Marte", 3.7), ("Júpiter", 24.8)])
        B.add("UC", "c-din", 2, f"Un astronauta tiene una masa de {m*4} kg en la Tierra. ¿Qué ocurre con su masa y su peso en {planeta} (g ≈ {fmt(gp)} m/s²)?", f"Su masa sigue siendo {m*4} kg y su peso es ≈ {fmt(round(m*4*gp))} N.", [f"Su masa cambia a {fmt(round(m*4*gp/10))} kg y su peso no cambia.", f"Masa y peso siguen iguales: {m*4} kg.", f"Su masa y su peso valen {fmt(round(m*4*gp))} N."],
              "La masa (cantidad de materia) no cambia; el peso P = m·g depende del lugar.", "Masa ≠ peso. Masa en kg (siempre igual), peso en N (depende de g).")
    elif k == 3:
        B.add("EF", "c-din", 2, "Un pasajero va de pie en un bus que frena bruscamente. El pasajero se va hacia adelante porque", "tiende a conservar su estado de movimiento (inercia).", ["el bus lo empuja hacia adelante.", "aparece una fuerza hacia adelante sobre el pasajero.", "la gravedad aumenta al frenar."],
              "Primera ley de Newton (inercia): sin fuerza que lo detenga, el cuerpo sigue moviéndose.", "Inercia: «los cuerpos son perezosos para cambiar lo que vienen haciendo».") if i == 3 else B.add("EF", "c-din", 2, f"Un patinador empuja una pared con 50 N. ¿Qué fuerza ejerce la pared sobre el patinador?", "50 N en dirección opuesta.", ["0 N, porque la pared no se mueve.", "Menos de 50 N, porque la pared es más pesada.", "100 N en la misma dirección."], "Tercera ley: acción y reacción, iguales y opuestas, en cuerpos distintos.", "Acción-reacción actúan en CUERPOS DIFERENTES, por eso no se anulan.") if i == 9 else B.add("EF", "c-din", 3, f"Una caja de {m} kg se desliza con velocidad constante sobre un piso cuando se empuja con 40 N. ¿Cuánto vale la fuerza de rozamiento?", "40 N", ["0 N", f"{m*10} N", f"{40+m} N"], "Velocidad constante → aceleración cero → fuerza neta cero: el rozamiento equilibra el empuje.", "Velocidad constante = fuerzas equilibradas (no significa que no haya fuerzas).")
    elif k == 4:
        k_ = R.choice([100, 200, 250, 500]); x = R.choice([0.02, 0.05, 0.1, 0.2])
        B.add("UC", "c-din", 2, f"Un resorte de constante {k_} N/m se estira {fmt(x)} m. ¿Qué fuerza ejerce?", f"{fmt(round(k_*x,2))} N", [f"{fmt(round(k_/x,2))} N", f"{fmt(round(k_*x*x,3))} N", f"{fmt(round(k_+x,2))} N"], f"Ley de Hooke: F = k·x = {k_}·{fmt(x)} = {fmt(round(k_*x,2))} N.", "Hooke: el estiramiento es proporcional a la fuerza (hasta el límite elástico).")
    else:
        B.add("UC", "c-din", 2, "Un libro está en reposo sobre una mesa. ¿Qué fuerzas actúan sobre él?", "Su peso hacia abajo y la fuerza normal de la mesa hacia arriba, de igual magnitud.", ["Solo su peso.", "Ninguna, porque está en reposo.", "Solo la normal, porque la mesa lo sostiene."], "En reposo, la fuerza neta es cero, pero sí hay fuerzas: peso y normal.", "Reposo ≠ ausencia de fuerzas.")
# 4. Energía
for i in range(18):
    k = i % 6
    m = R.choice([1, 2, 4, 5, 10]); h = R.choice([5, 10, 20, 45, 80]); v = int(sqrt(2 * G * h))
    if k == 0:
        B.add("UC", "c-ener", 2, f"¿Cuál es la energía potencial gravitatoria de un objeto de {m} kg a {h} m del suelo? (g = 10 m/s²)", f"{m*G*h} J", [f"{m*h} J", f"{m*G*h*2} J", f"{fmt(m*G*h/2)} J"], f"Ep = mgh = {m}·10·{h} = {m*G*h} J.", "Ep = m·g·h (altura) — Ec = ½·m·v² (velocidad).")
    elif k == 1:
        vv = R.choice([2, 4, 6, 10])
        B.add("UC", "c-ener", 2, f"¿Cuál es la energía cinética de un cuerpo de {m} kg que se mueve a {vv} m/s?", f"{fmt(0.5*m*vv*vv)} J", [f"{m*vv} J", f"{m*vv*vv} J", f"{fmt(0.5*m*vv)} J"], f"Ec = ½mv² = ½·{m}·{vv}² = {fmt(0.5*m*vv*vv)} J.", "Si la velocidad se duplica, la energía cinética se CUADRUPLICA.")
    elif k == 2:
        B.add("EF", "c-ener", 3, f"Una esfera se suelta desde {h} m de altura sin rozamiento. ¿Con qué rapidez llega al suelo? (g = 10 m/s²)", f"{v} m/s", [f"{G*h} m/s", f"{2*G*h} m/s", f"{fmt(round(sqrt(G*h),1))} m/s"], f"mgh = ½mv² → v = √(2gh) = √{2*G*h} = {v} m/s.", "Conservación: lo que pierde en Ep lo gana en Ec. ¡La masa se cancela!")
    elif k == 3:
        B.add("EF", "c-ener", 2, "En una montaña rusa sin rozamiento, el carro tiene la mayor rapidez", "en el punto más bajo del recorrido.", ["en el punto más alto.", "a mitad de la primera subida.", "siempre igual en todo el recorrido."], "Punto más bajo = mínima Ep = máxima Ec.", "Energía mecánica constante: abajo rápido, arriba lento.")
    elif k == 4:
        W = R.choice([600, 1200, 1500, 3000]); t = R.choice([10, 20, 30, 60])
        B.add("UC", "c-ener", 2, f"Un motor realiza un trabajo de {W} J en {t} s. ¿Cuál es su potencia?", f"{fmt(W/t)} W", [f"{W*t} W", f"{fmt(round(t/W,3))} W", f"{W} W"], f"P = W/t = {W}/{t} = {fmt(W/t)} W.", "Potencia = rapidez con que se transfiere energía: P = W/t (vatios = J/s).")
    else:
        disp = R.choice([("un bombillo LED", "eléctrica → luminosa y térmica"), ("un panel solar", "luminosa (radiante) → eléctrica"), ("una licuadora", "eléctrica → mecánica (cinética)"), ("una represa hidroeléctrica", "potencial gravitatoria → cinética → eléctrica"), ("una pila", "química → eléctrica"), ("el cuerpo al correr", "química → mecánica y térmica")])
        others = ["eléctrica → química", "térmica → nuclear", "mecánica → química", "luminosa → potencial gravitatoria", "cinética → química"]
        B.add("UC", "c-ener", 1, f"¿Qué transformación de energía ocurre principalmente en {disp[0]}?", disp[1], R.sample(others, 3), f"En {disp[0]}: {disp[1]}.", "La energía no se crea ni se destruye, se transforma. Siempre hay algo de calor «perdido».")
# 5. Circuitos
for i in range(20):
    k = i % 5
    if k == 0:
        V = R.choice([6, 9, 12, 24, 120]); Rr = R.choice([2, 3, 4, 6, 10, 20])
        B.add("UC", "c-elec", 1, f"Una resistencia de {Rr} Ω se conecta a una fuente de {V} V. ¿Qué corriente circula?", f"{fmt(round(V/Rr,2))} A", [f"{V*Rr} A", f"{fmt(round(Rr/V,2))} A", f"{V+Rr} A"], f"Ohm: I = V/R = {V}/{Rr} = {fmt(round(V/Rr,2))} A.", "Triángulo V arriba, I y R abajo: «Vaca sobre Iguana y Rana». V = I·R.")
    elif k == 1:
        r1, r2, r3 = R.choice([2, 3, 4, 6]), R.choice([2, 4, 6, 8]), R.choice([1, 2, 5])
        B.add("UC", "c-elec", 2, f"Tres resistencias de {r1} Ω, {r2} Ω y {r3} Ω se conectan en serie. ¿Cuál es la resistencia equivalente?", f"{r1+r2+r3} Ω", [f"{fmt(round(1/(1/r1+1/r2+1/r3),2))} Ω", f"{r1*r2*r3} Ω", f"{fmt(round((r1+r2+r3)/3,2))} Ω"], f"Serie: R = {r1} + {r2} + {r3} = {r1+r2+r3} Ω.", "Serie: se suman (un solo camino). Paralelo: el equivalente es MENOR que la menor.")
    elif k == 2:
        r1, r2 = R.choice([(6, 3), (4, 4), (12, 6), (10, 10), (6, 12), (20, 5)])
        B.add("UC", "c-elec", 2, f"Dos resistencias de {r1} Ω y {r2} Ω se conectan en paralelo. ¿Cuál es la resistencia equivalente?", f"{fmt(round(r1*r2/(r1+r2),2))} Ω", [f"{r1+r2} Ω", f"{fmt(round((r1+r2)/2,2))} Ω", f"{r1*r2} Ω"], f"Paralelo (dos): R = (R₁·R₂)/(R₁ + R₂) = {r1*r2}/{r1+r2} = {fmt(round(r1*r2/(r1+r2),2))} Ω.", "Dos en paralelo: «producto sobre suma».")
    elif k == 3:
        B.add("EF", "c-elec", 3, "Dos bombillos idénticos están en serie con una pila. Si uno se funde, ¿qué pasa con el otro?", "Se apaga, porque el circuito queda abierto y deja de circular corriente.", ["Brilla el doble, porque recibe toda la energía.", "Sigue igual, porque cada bombillo tiene su propia corriente.", "Brilla menos, pero sigue encendido."], "En serie hay un solo camino: si se interrumpe, no hay corriente.", "Serie = luces de navidad antiguas: se daña una y se apagan todas.") if i == 3 else B.add("EF", "c-elec", 3, "En una casa, los electrodomésticos se conectan en paralelo. ¿Por qué?", "Porque así cada uno recibe el mismo voltaje y funciona aunque otro se apague.", ["Porque así la corriente total es menor.", "Porque en paralelo la resistencia total aumenta.", "Porque así todos comparten la misma corriente."], "En paralelo cada rama tiene el voltaje de la fuente y es independiente.", "Paralelo: mismo voltaje, corrientes que se reparten.") if i == 8 else B.add("EF", "c-elec", 3, "Al agregar un bombillo idéntico en paralelo a otro que ya estaba conectado a una pila ideal, el brillo del primero", "no cambia, porque su voltaje sigue siendo el de la pila.", ["disminuye a la mitad.", "aumenta, porque la resistencia total baja.", "se apaga."], "En paralelo cada bombillo tiene el voltaje completo; la pila entrega más corriente total.", "Paralelo con fuente ideal: añadir ramas no cambia el brillo de las demás.") if i == 13 else B.add("EF", "c-elec", 3, "Al agregar un tercer bombillo idéntico EN SERIE con otros dos, el brillo de cada bombillo", "disminuye, porque aumenta la resistencia total y baja la corriente.", ["aumenta, porque hay más bombillos.", "no cambia.", "aumenta solo en el bombillo nuevo."], "Más resistencias en serie → menos corriente → menos potencia en cada uno.", "Serie: más bombillos = menos brillo cada uno.")
    else:
        P = R.choice([100, 1000, 1500, 2000]); h = R.choice([2, 3, 5]); d = 30
        kwh = P * h * d / 1000
        B.add("UC", "c-elec", 2, f"Una plancha de {P} W se usa {h} horas diarias durante {d} días. ¿Cuánta energía consume?", f"{fmt(kwh)} kWh", [f"{fmt(P*h*d)} kWh", f"{fmt(kwh/d)} kWh", f"{fmt(P*h/1000)} kWh"], f"E = P·t = {P} W × {h*d} h = {fmt(P*h*d)} Wh = {fmt(kwh)} kWh.", "El recibo de luz cobra kWh = potencia (kW) × horas.")
# 6. Ondas
for i in range(16):
    k = i % 4
    if k == 0:
        f = R.choice([2, 5, 10, 50, 100, 440]); lam = R.choice([0.5, 0.75, 1, 2, 3])
        B.add("UC", "c-ondas", 2, f"Una onda tiene frecuencia de {f} Hz y longitud de onda de {fmt(lam)} m. ¿Cuál es su rapidez?", f"{fmt(f*lam)} m/s", [f"{fmt(round(f/lam,2))} m/s", f"{fmt(round(lam/f,4))} m/s", f"{fmt(f+lam)} m/s"], f"v = λ·f = {fmt(lam)}·{f} = {fmt(f*lam)} m/s.", "v = λ·f. Si la onda pasa a otro medio, cambia v y λ, pero la frecuencia NO cambia.")
    elif k == 1:
        B.add("EF", "c-ondas", 3, "Cuando un sonido pasa del aire al agua, ¿qué característica permanece igual?", "La frecuencia.", ["La velocidad.", "La longitud de onda.", "La velocidad y la longitud de onda."], "La frecuencia la fija la fuente; el medio cambia v y λ.", "Frecuencia = «el ADN de la onda», no cambia de medio.")
    elif k == 2:
        B.add("UC", "c-ondas", 2, R.choice(["¿Qué característica del sonido determina que sea agudo o grave?", "Un sonido más agudo que otro tiene mayor"]), "La frecuencia (mayor frecuencia = más agudo).", ["La amplitud.", "La velocidad.", "El timbre."], "Tono ↔ frecuencia; intensidad (volumen) ↔ amplitud; timbre ↔ forma de la onda.", "Agudo = Alta frecuencia. Fuerte = mucha Amplitud.") if i % 8 == 2 else B.add("UC", "c-ondas", 2, "¿Qué propiedad del sonido aumenta cuando subimos el volumen de un parlante?", "La amplitud (intensidad).", ["La frecuencia.", "La longitud de onda.", "La velocidad del sonido."], "Volumen ↔ amplitud.", "Fuerte = Amplitud.")
    else:
        fen = R.choice([("Una cuchara parece «quebrada» dentro de un vaso con agua.", "Refracción"), ("Escuchamos a alguien que habla detrás de una pared, aunque no lo vemos.", "Difracción"), ("Al gritar frente a una montaña se escucha el eco.", "Reflexión"), ("La sirena de una ambulancia suena más aguda cuando se acerca.", "Efecto Doppler"), ("Un prisma separa la luz blanca en colores.", "Dispersión (refracción)"), ("Dos ondas se superponen y se anulan en ciertos puntos.", "Interferencia")])
        opts = ["Refracción", "Difracción", "Reflexión", "Efecto Doppler", "Interferencia", "Polarización"]
        B.add("UC", "c-ondas", 2, f"{fen[0]} ¿Qué fenómeno ondulatorio explica esto?", fen[1], [o for o in R.sample(opts, 4) if o not in fen[1]][:3], f"{fen[1]}.", "Refracción = cambio de medio; Reflexión = rebote; Difracción = rodea obstáculos; Doppler = fuente en movimiento.")
# 7. Termodinámica / presión / densidad
for i in range(22):
    k = i % 7
    if k == 0:
        m = R.choice([100, 200, 500, 1000]); c = 1; dT = R.choice([10, 20, 30, 50])
        B.add("UC", "c-termo", 2, f"¿Cuánto calor se necesita para calentar {m} g de agua de 20 °C a {20+dT} °C? (c = 1 cal/g·°C)", f"{fmt(m*dT)} cal", [f"{fmt(m*(20+dT))} cal", f"{fmt(m+dT)} cal", f"{fmt(m*dT*4.18)} cal"], f"Q = m·c·ΔT = {m}·1·{dT} = {fmt(m*dT)} cal.", "Q = m·c·ΔT → «¡QUE MiCe deltaT!». ΔT es la DIFERENCIA de temperaturas.")
    elif k == 1:
        C = R.choice([0, 25, 37, 100, -20])
        B.add("UC", "c-termo", 1, f"¿A cuántos kelvin equivalen {C} °C?", f"{C+273} K", [f"{C-273} K", f"{C*273} K", f"{C+32} K"], f"K = °C + 273 = {C+273} K.", "Kelvin = Celsius + 273. No existen kelvin negativos.")
    elif k == 2:
        B.add("EF", "c-termo", 3, "Mientras el agua hierve a nivel del mar, su temperatura se mantiene en 100 °C aunque se siga calentando. Esto ocurre porque", "la energía se usa para romper las interacciones entre moléculas (cambio de fase), no para subir la temperatura.", ["el agua pierde calor igual de rápido.", "el termómetro no puede medir más de 100 °C.", "el vapor enfría el agua líquida."],
              "Durante un cambio de fase la temperatura es constante (calor latente).", "Meseta en la gráfica T vs t = cambio de fase.")
    elif k == 3:
        rho = R.choice([1000, 1030]); h = R.choice([2, 5, 10, 20])
        B.add("UC", "c-termo", 2, f"¿Qué presión hidrostática soporta un buzo a {h} m de profundidad en agua de densidad {fmt(rho)} kg/m³? (g = 10 m/s²)", f"{fmt(rho*G*h)} Pa", [f"{fmt(rho*h)} Pa", f"{fmt(rho*G*h*10)} Pa", f"{fmt(rho*G/h)} Pa"], f"P = ρgh = {fmt(rho)}·10·{h} = {fmt(rho*G*h)} Pa.", "Cada 10 m de agua ≈ 1 atmósfera extra.")
    elif k == 4:
        m = R.choice([200, 500, 270, 790]); V = R.choice([100, 250, 50])
        rho = m / V
        mat = "flota" if rho < 1 else "se hunde"
        B.add("UC", "c-termo", 2, f"Un objeto de {m} g ocupa {V} cm³. Si el agua tiene densidad 1 g/cm³, ¿qué ocurre al ponerlo en agua?", f"{mat.capitalize()}, porque su densidad es {fmt(round(rho,2))} g/cm³.", [f"{'Se hunde' if mat == 'flota' else 'Flota'}, porque su densidad es {fmt(round(rho,2))} g/cm³.", "Flota siempre, porque todo objeto pequeño flota.", f"Se hunde, porque su masa es mayor que {V} g." if m > V else "Flota, porque su masa es menor que 1 kg."],
              f"ρ = m/V = {m}/{V} = {fmt(round(rho,2))} g/cm³. {'Menor' if rho<1 else 'Mayor'} que la del agua.", "Flota si ρ_objeto < ρ_líquido. No depende solo del peso.")
    elif k == 5:
        B.add("EF", "c-termo", 3, "En Bogotá (2.600 m) el agua hierve a unos 92 °C y en Cartagena a 100 °C. ¿Por qué?", "Porque en Bogotá la presión atmosférica es menor, y el agua necesita menos energía para hervir.", ["Porque en Bogotá hace más frío.", "Porque el agua de Bogotá tiene menos sales.", "Porque en Bogotá hay más oxígeno."], "El punto de ebullición baja cuando baja la presión externa.", "Más altura → menos presión → hierve antes (y la comida tarda más en cocinarse).")
    else:
        B.add("EF", "c-termo", 2, "¿Por qué una cuchara metálica se siente más fría que una de madera a la misma temperatura?", "Porque el metal conduce mejor el calor y lo extrae más rápido de la mano.", ["Porque el metal está a menor temperatura.", "Porque la madera produce calor.", "Porque el metal tiene más masa."], "La sensación térmica depende de la conductividad, no solo de la temperatura.", "Conducción: metales rápido, madera/plástico lento.")

# =================== QUÍMICA ===================
MM = {"H₂O": 18, "CO₂": 44, "NaCl": 58.5, "O₂": 32, "CH₄": 16, "NH₃": 17, "C₆H₁₂O₆": 180, "H₂SO₄": 98, "CaCO₃": 100, "NaOH": 40}
for i in range(16):
    s = R.choice(list(MM)); mm = MM[s]; n = R.choice([0.5, 1, 2, 3, 0.25, 5])
    if i % 2 == 0:
        B.add("UC", "c-reac", 2, f"¿Cuántos moles hay en {fmt(mm*n)} g de {s}? (masa molar = {fmt(mm)} g/mol)", f"{fmt(n)} mol", [f"{fmt(mm*n*mm)} mol", f"{fmt(round(mm/(mm*n),3))} mol", f"{fmt(n*2)} mol"], f"n = m/M = {fmt(mm*n)}/{fmt(mm)} = {fmt(n)} mol.", "n = m/M → «la masa entre la molar». 1 mol = 6,02×10²³ partículas.")
    else:
        B.add("UC", "c-reac", 2, f"¿Cuántas moléculas hay aproximadamente en {fmt(n)} mol de {s}?", f"{fmt(round(n*6.02,2))} × 10²³", [f"{fmt(round(6.02/n,2))} × 10²³", f"{fmt(n*mm)} × 10²³", f"{fmt(round(n*6.02,2))} × 10²⁰"], f"N = n·Nₐ = {fmt(n)}·6,02×10²³.", "Número de Avogadro: 6,02 × 10²³ (una «docena» gigante).")
reacs = [("2H₂ + O₂ → 2H₂O", {"H₂": 2, "O₂": 1, "H₂O": 2}, {"H₂": 2, "O₂": 32, "H₂O": 18}),
         ("N₂ + 3H₂ → 2NH₃", {"N₂": 1, "H₂": 3, "NH₃": 2}, {"N₂": 28, "H₂": 2, "NH₃": 17}),
         ("CH₄ + 2O₂ → CO₂ + 2H₂O", {"CH₄": 1, "O₂": 2, "CO₂": 1, "H₂O": 2}, {"CH₄": 16, "O₂": 32, "CO₂": 44, "H₂O": 18}),
         ("C₃H₈ + 5O₂ → 3CO₂ + 4H₂O", {"C₃H₈": 1, "O₂": 5, "CO₂": 3, "H₂O": 4}, {"C₃H₈": 44, "O₂": 32, "CO₂": 44, "H₂O": 18}),
         ("CaCO₃ → CaO + CO₂", {"CaCO₃": 1, "CaO": 1, "CO₂": 1}, {"CaCO₃": 100, "CaO": 56, "CO₂": 44}),
         ("2Na + Cl₂ → 2NaCl", {"Na": 2, "Cl₂": 1, "NaCl": 2}, {"Na": 23, "Cl₂": 71, "NaCl": 58.5})]
for i in range(24):
    eq, co, mm = R.choice(reacs)
    sp = list(co); a, b = R.sample(sp, 2)
    na = R.choice([1, 2, 3, 4, 6])
    nb = Fraction(na) * co[b] / co[a]
    k = i % 3
    if k == 0:
        B.add("UC", "c-reac", 2, f"Según la reacción balanceada {eq}, ¿cuántos moles de {b} se relacionan con {na} mol de {a}?", f"{frac(nb)} mol", [f"{na} mol" if nb != na else f"{na*2} mol", f"{frac(Fraction(na)*co[a]/co[b])} mol" if Fraction(na)*co[a]/co[b] != nb else f"{frac(nb+1)} mol", f"{frac(nb*2)} mol"], f"Relación molar {co[a]} {a} : {co[b]} {b} → {na}·{co[b]}/{co[a]} = {frac(nb)} mol.", "Estequiometría: los COEFICIENTES son la receta en moles, no en gramos.")
    elif k == 1:
        tot_r = sum(co[s] * mm[s] for s in sp if eq.index(s) < eq.index("→")); tot_p = sum(co[s] * mm[s] for s in sp if eq.index(s) > eq.index("→"))
        B.add("EF", "c-reac", 3, f"En la reacción {eq}, ¿qué se cumple respecto a la masa?", f"La masa total de reactivos es igual a la de productos ({fmt(tot_r)} g por cada «receta» de moles).", ["La masa de productos es mayor porque se forman sustancias nuevas.", "La masa de reactivos es mayor porque parte se pierde como energía.", "La masa solo se conserva si los coeficientes son iguales."], "Ley de Lavoisier: la masa se conserva en una reacción química.", "«Nada se pierde, todo se transforma». Cuenta átomos a cada lado: deben ser iguales.")
    else:
        B.add("EF", "c-reac", 2, f"¿Por qué la ecuación {eq} está balanceada?", "Porque hay el mismo número de átomos de cada elemento en reactivos y productos.", ["Porque hay el mismo número de moléculas a cada lado.", "Porque los coeficientes suman lo mismo a cada lado.", "Porque todos los coeficientes son números pares."], "Balancear = conservar átomos (y carga).", "Balanceo: cuenta átomos, no moléculas. Ajusta primero el elemento que aparece en menos sustancias.")
tipos = [("A + B → AB", "síntesis (combinación)"), ("AB → A + B", "descomposición"), ("A + BC → AC + B", "desplazamiento simple"), ("AB + CD → AD + CB", "doble desplazamiento"), ("CH₄ + 2O₂ → CO₂ + 2H₂O", "combustión"), ("HCl + NaOH → NaCl + H₂O", "neutralización")]
for patt, name in tipos:
    for rep in range(2):
        B.add("UC", "c-reac", 1, f"¿Qué tipo de reacción química representa el esquema {patt}?", name, [n for p, n in R.sample(tipos, 4) if n != name][:3], f"{patt} es una reacción de {name}.", "Síntesis: se juntan. Descomposición: se separan. Desplazamiento: «cambio de pareja».") if rep == 0 else None
# soluciones
for i in range(16):
    k = i % 4
    if k == 0:
        n = R.choice([0.5, 1, 2, 0.2]); V = R.choice([0.5, 1, 2, 0.25])
        B.add("UC", "c-sol", 2, f"Se disuelven {fmt(n)} mol de NaCl en agua hasta completar {fmt(V)} L de solución. ¿Cuál es la molaridad?", f"{fmt(round(n/V,2))} M", [f"{fmt(round(n*V,2))} M", f"{fmt(round(V/n,2))} M", f"{fmt(n)} M" if n/V != n else f"{fmt(n*2)} M"], f"M = n/V = {fmt(n)}/{fmt(V)} = {fmt(round(n/V,2))} mol/L.", "Molaridad = moles de soluto ÷ LITROS de solución (convierte mL → L).")
    elif k == 1:
        C1 = R.choice([2, 4, 6, 10]); V1 = R.choice([50, 100, 200]); V2 = V1 * R.choice([2, 4, 5])
        B.add("UC", "c-sol", 3, f"Se toman {V1} mL de una solución {C1} M y se diluyen con agua hasta {V2} mL. ¿Cuál es la nueva concentración?", f"{fmt(round(C1*V1/V2,2))} M", [f"{fmt(C1*V2/V1)} M", f"{C1} M", f"{fmt(round(C1*(V2-V1)/V2,2))} M"], f"C₁V₁ = C₂V₂ → C₂ = {C1}·{V1}/{V2} = {fmt(round(C1*V1/V2,2))} M.", "Al diluir, los moles de soluto NO cambian: C₁V₁ = C₂V₂.")
    elif k == 2:
        p = R.choice([1, 2, 3, 4, 5, 9, 10, 11, 12, 13])
        lab = "ácida" if p < 7 else "básica"
        B.add("UC", "c-sol", 1, f"Una sustancia tiene pH = {p}. ¿Cómo se clasifica?", f"Es {lab}.", [f"Es {'básica' if p < 7 else 'ácida'}.", "Es neutra.", f"Es {lab} solo si está caliente."], "pH < 7 ácido; = 7 neutro; > 7 básico.", "«Ácido Abajo del 7». Cada unidad de pH = factor 10 en [H⁺].")
    else:
        p1, p2 = sorted(R.sample([1, 2, 3, 4, 5, 6], 2))
        B.add("EF", "c-sol", 3, f"La solución A tiene pH {p1} y la solución B pH {p2}. ¿Cuántas veces es mayor la concentración de H⁺ en A que en B?", f"{fmt(10**(p2-p1))} veces", [f"{p2-p1} veces", f"{fmt(round(p2/p1,2))} veces", f"{2**(p2-p1)} veces"], f"[H⁺] = 10^−pH: 10^{p2-p1} = {fmt(10**(p2-p1))}.", "Escala logarítmica: 1 unidad de pH = 10 veces; 2 unidades = 100 veces.")
# gases
for i in range(18):
    k = i % 4
    if k == 0:
        P1 = R.choice([1, 2, 3]); V1 = R.choice([2, 4, 6, 12]); P2 = R.choice([x for x in [1, 2, 3, 4, 6] if x != P1])
        B.add("UC", "c-sol", 2, f"Un gas ocupa {V1} L a {P1} atm. Si la temperatura es constante y la presión cambia a {P2} atm, ¿qué volumen ocupa?", f"{fmt(round(P1*V1/P2,2))} L", [f"{fmt(round(P2*V1/P1,2))} L", f"{V1} L", f"{fmt(V1+P2-P1)} L"], f"Boyle: P₁V₁ = P₂V₂ → V₂ = {P1}·{V1}/{P2} = {fmt(round(P1*V1/P2,2))} L.", "PV = nRT → «Pájaros Volando = Número de Ratones Trotando». Si T fija: PV constante (Boyle).")
    elif k == 1:
        T1 = R.choice([200, 300, 250]); V1 = R.choice([2, 3, 4]); T2 = T1 * R.choice([2, 1.5])
        B.add("UC", "c-sol", 2, f"Un globo tiene {V1} L a {T1} K. Si a presión constante se calienta hasta {fmt(T2)} K, ¿qué volumen tendrá?", f"{fmt(V1*T2/T1)} L", [f"{fmt(round(V1*T1/T2,2))} L", f"{V1} L", f"{fmt(V1+(T2-T1)/100)} L"], f"Charles: V/T constante → V₂ = {V1}·{fmt(T2)}/{T1} = {fmt(V1*T2/T1)} L.", "Charles: a más temperatura (en KELVIN), más volumen. ¡Siempre usa kelvin!")
    elif k == 2:
        n = R.choice([1, 2, 0.5]); T = 273; P = 1
        B.add("UC", "c-sol", 3, f"Usando PV = nRT con R = 0,082 atm·L/mol·K, ¿qué volumen ocupan {fmt(n)} mol de gas a 1 atm y 273 K?", f"{fmt(round(n*0.082*273,1))} L", [f"{fmt(round(0.082*273/n,1))} L", f"{fmt(round(n*0.082,3))} L", f"{fmt(round(n*0.082*273*2,1))} L"], f"V = nRT/P = {fmt(n)}·0,082·273/1 ≈ {fmt(round(n*0.082*273,1))} L.", "A condiciones normales (0 °C, 1 atm), 1 mol de gas ≈ 22,4 L.")
    else:
        B.add("EF", "c-sol", 3, "Un desodorante en aerosol advierte «no exponer al calor». Desde la teoría de gases, la razón es que", "al aumentar la temperatura a volumen constante, la presión interna aumenta y el envase puede explotar.", ["al calentarse el gas pierde masa.", "el calor reduce la presión dentro del envase.", "las moléculas se mueven más lento con el calor."], "Gay-Lussac: P/T constante a volumen fijo.", "Envase rígido + calor = más choques de moléculas = más presión.")
# átomo y tabla periódica
elems = [("Na", 11, 23), ("Cl", 17, 35), ("O", 8, 16), ("C", 6, 12), ("Mg", 12, 24), ("Ca", 20, 40), ("Fe", 26, 56), ("K", 19, 39), ("N", 7, 14), ("Al", 13, 27), ("S", 16, 32), ("F", 9, 19)]
for i in range(18):
    s, Z, A = R.choice(elems)
    k = i % 3
    if k == 0:
        B.add("UC", "c-atom", 1, f"Un átomo neutro de {s} tiene número atómico Z = {Z} y número másico A = {A}. ¿Cuántos neutrones tiene?", str(A - Z), [str(A), str(Z), str(A + Z)], f"n = A − Z = {A} − {Z} = {A-Z}.", "Z = protones (= electrones si es neutro). A = protones + neutrones. «A menos Z = neutrones».")
    elif k == 1:
        q = R.choice([1, 2, -1, -2])
        ion = f"{s}{'' if abs(q)==1 else abs(q)}{'+' if q>0 else '−'}"
        B.add("UC", "c-atom", 2, f"El ion {ion} proviene de un átomo con Z = {Z}. ¿Cuántos electrones tiene el ion?", str(Z - q), [str(Z + q), str(Z), str(A - Z)], f"Carga positiva = perdió electrones; negativa = ganó. e⁻ = {Z} − ({q}) = {Z-q}.", "Catión (+) PIERDE electrones; anión (−) GANA. «El + es pobre en electrones».")
    else:
        pares = [("Na", "Cl", "iónico"), ("C", "H", "covalente"), ("O", "O", "covalente apolar"), ("K", "F", "iónico"), ("Fe", "Fe", "metálico"), ("H", "O", "covalente polar"), ("Mg", "O", "iónico"), ("N", "N", "covalente apolar")]
        a, b, t = R.choice(pares)
        B.add("UC", "c-atom", 2, f"¿Qué tipo de enlace se espera entre {a} y {b}?", f"Enlace {t}", [f"Enlace {x}" for x in ["iónico", "covalente polar", "metálico", "covalente apolar", "por puente de hidrógeno"] if x not in t][:3], "Metal + no metal (gran diferencia de electronegatividad) → iónico; no metales → covalente; metal + metal → metálico.", "Iónico = «uno roba»; covalente = «comparten»; metálico = «mar de electrones».")
tend = [("¿Qué elemento es más electronegativo: flúor o sodio?", "Flúor", ["Sodio", "Son iguales", "Depende de la temperatura"], "La electronegatividad aumenta hacia arriba y a la derecha (el F es el máximo)."),
        ("¿Qué átomo tiene mayor radio: potasio (K) o cloro (Cl)?", "Potasio", ["Cloro", "Ambos iguales", "No se puede saber"], "El radio aumenta hacia abajo y hacia la izquierda."),
        ("Los elementos del grupo 1 (alcalinos) tienden a", "perder un electrón y formar iones +1.", ["ganar un electrón y formar iones −1.", "no reaccionar.", "compartir tres electrones."], "Tienen 1 electrón de valencia."),
        ("Los gases nobles casi no reaccionan porque", "tienen su capa de valencia completa (octeto).", ["son muy pesados.", "son metales.", "tienen muchos protones."], "Regla del octeto."),
        ("Los halógenos (grupo 17) tienden a", "ganar un electrón para completar el octeto.", ["perder siete electrones.", "formar iones +2.", "no formar compuestos."], "Tienen 7 electrones de valencia."),
        ("Al bajar en un grupo de la tabla periódica, la energía de ionización", "disminuye, porque el electrón externo está más lejos del núcleo.", ["aumenta.", "no cambia.", "se vuelve cero."], "Más capas → más apantallamiento."),
        ("En la tabla periódica, los periodos (filas) indican", "el número de niveles de energía ocupados.", ["el número de electrones de valencia.", "la masa atómica.", "la cantidad de neutrones."], "Periodo = niveles; grupo = electrones de valencia (A)."),
        ("Un elemento con configuración que termina en 3s² pertenece al", "periodo 3, grupo 2 (alcalinotérreos).", ["periodo 2, grupo 3.", "periodo 3, grupo 1.", "periodo 2, grupo 2."], "El último nivel indica el periodo y los electrones de valencia el grupo.")]
for q, a, w, ex in tend:
    B.add("UC", "c-atom", 2, q, a, w, ex, "Tendencias: electronegatividad y energía de ionización ↗ (arriba-derecha); radio ↙ (abajo-izquierda). «El flúor es el rey avaro».")
# mezclas y separación
sep = [("agua y arena", "Filtración", "la arena no se disuelve y queda en el papel filtro"), ("agua y sal disuelta (recuperar la sal)", "Evaporación", "el agua se evapora y la sal queda"),
       ("agua y aceite", "Decantación (embudo de separación)", "son inmiscibles y tienen densidades diferentes"), ("limaduras de hierro y azufre", "Imantación", "solo el hierro es atraído por el imán"),
       ("alcohol y agua", "Destilación", "tienen distinto punto de ebullición"), ("pigmentos de una tinta", "Cromatografía", "los pigmentos avanzan a distinta velocidad en el papel"),
       ("granos de arroz y piedras pequeñas", "Tamizado", "tienen distinto tamaño"), ("glóbulos y plasma de la sangre", "Centrifugación", "la rotación separa por densidad")]
for i in range(16):
    m, met, why = sep[i % len(sep)]
    if i < 8:
        B.add("IN", "c-mat", 2, f"Un estudiante debe separar {m}. ¿Qué método es el más adecuado?", met, [s[1] for s in R.sample(sep, 4) if s[1] != met][:3], f"{met}: {why}.", "Pregúntate: ¿qué propiedad los diferencia? tamaño → tamiz/filtro; densidad → decantar/centrifugar; ebullición → destilar; magnetismo → imán.")
    else:
        B.add("EF", "c-mat", 2, f"¿Por qué la {met.lower()} sirve para separar {m}?", f"Porque {why}.", [f"Porque {s[2]}." for s in R.sample(sep, 4) if s[1] != met][:3], f"La separación aprovecha una diferencia de propiedades: {why}.", "Mezcla = se separa por métodos físicos. Compuesto = solo por métodos químicos.")
clasif = [("agua (H₂O)", "Compuesto"), ("oxígeno (O₂)", "Elemento"), ("aire", "Mezcla homogénea"), ("ensalada de frutas", "Mezcla heterogénea"), ("agua con sal disuelta", "Mezcla homogénea"), ("hierro (Fe)", "Elemento"), ("dióxido de carbono", "Compuesto"), ("agua con aceite", "Mezcla heterogénea"), ("bronce", "Mezcla homogénea"), ("azúcar (C₁₂H₂₂O₁₁)", "Compuesto")]
for s, c in clasif:
    B.add("UC", "c-mat", 1, f"¿Cómo se clasifica {s}?", c, [x for x in ["Elemento", "Compuesto", "Mezcla homogénea", "Mezcla heterogénea"] if x != c], f"{s}: {c.lower()}.", "Elemento = un tipo de átomo. Compuesto = elementos unidos en proporción fija. Mezcla = se juntan sin reaccionar.")
for fen, t in [("oxidación de un clavo", "químico"), ("derretir hielo", "físico"), ("quemar papel", "químico"), ("disolver azúcar en agua", "físico"), ("cocinar un huevo", "químico"), ("romper un vidrio", "físico"), ("fermentar jugo de uva", "químico"), ("evaporar alcohol", "físico"), ("digerir alimentos", "químico"), ("doblar un alambre", "físico")]:
    B.add("UC", "c-mat", 1, f"«{fen[0].upper()+fen[1:]}» es un cambio", f"{t}, porque {'se forman sustancias nuevas' if t == 'químico' else 'no se forman sustancias nuevas'}.", [f"{'físico' if t == 'químico' else 'químico'}, porque {'no se forman sustancias nuevas' if t == 'químico' else 'se forman sustancias nuevas'}.", f"{'físico' if t=='químico' else 'químico'}, porque cambia de forma.", "nuclear, porque cambia la energía."], f"Cambio {t}.", "Pista de cambio químico: gas, color, olor, luz o calor nuevos, y NO se puede revertir fácilmente.")

# =================== BIOLOGÍA ===================
# Genética (Punnett)
rasgos = [("semillas lisas", "semillas rugosas", "R"), ("flores moradas", "flores blancas", "P"), ("pelaje negro", "pelaje café", "N"), ("ojos oscuros", "ojos claros", "A"), ("tallo alto", "tallo enano", "T")]
crosses = [("Aa", "aa"), ("Aa", "Aa"), ("AA", "aa"), ("AA", "Aa")]
for i in range(24):
    dom, rec, L = R.choice(rasgos); p1, p2 = R.choice(crosses)
    l = L.lower(); g1 = p1.replace("A", L).replace("a", l); g2 = p2.replace("A", L).replace("a", l)
    off = [a + b for a in g1 for b in g2]
    pr = Fraction(sum(1 for o in off if L not in o), 4)
    pd = 1 - pr
    k = i % 2
    if k == 0:
        B.add("UC", "c-gen", 2, f"En una especie, {dom} ({L}) domina sobre {rec} ({l}). Si se cruzan individuos {g1} × {g2}, ¿qué proporción de la descendencia tendrá {rec}?", f"{frac(pr)} ({fmt(float(pr)*100)} %)", [f"{frac(x)} ({fmt(float(x)*100)} %)" for x in [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(0), Fraction(1)] if x != pr][:3],
              f"Punnett {g1}×{g2}: {', '.join(off)} → {sum(1 for o in off if L not in o)}/4 son {l}{l}.", "El recesivo solo se ve en doble dosis (aa). Haz siempre el cuadro de Punnett 2×2.")
    else:
        B.add("UC", "c-gen", 3, f"Se cruzan dos plantas {g1} × {g2} ({L} = {dom}, dominante). ¿Qué proporción de la descendencia muestra el fenotipo dominante?", f"{frac(pd)}", [frac(x) for x in [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1), Fraction(0)] if x != pd][:3], f"Dominante = tiene al menos un {L}: {sum(1 for o in off if L in o)}/4.", "Fenotipo = lo que se ve. Genotipo = las letras. AA y Aa se ven igual.")
gen_conc = [("Si dos padres de ojos oscuros tienen un hijo de ojos claros (recesivo), los padres deben ser", "ambos heterocigotos (Aa).", ["ambos homocigotos dominantes (AA).", "uno AA y otro aa.", "ambos aa."], "Para que salga aa, cada padre aporta un a."),
            ("El daltonismo es un rasgo recesivo ligado al cromosoma X. ¿Por qué es más frecuente en hombres?", "Porque los hombres tienen un solo X y basta un alelo recesivo para manifestarlo.", ["Porque el cromosoma Y causa daltonismo.", "Porque las mujeres no tienen cromosoma X.", "Porque los hombres tienen dos X."], "XY: no hay otro X que compense."),
            ("Una persona con sangre tipo AB puede tener genotipo", "IᴬIᴮ (codominancia).", ["ii.", "IᴬIᴬ.", "Iᴬi."], "A y B son codominantes; O es recesivo (ii)."),
            ("El ADN se encuentra principalmente en", "el núcleo de las células eucariotas.", ["la membrana celular.", "los ribosomas exclusivamente.", "la pared celular."], "En eucariotas el ADN está en el núcleo (y algo en mitocondrias/cloroplastos)."),
            ("Si una hebra de ADN tiene la secuencia ATG-CCA, la hebra complementaria es", "TAC-GGT.", ["ATG-CCA.", "UAC-GGU.", "GCA-TTG."], "A-T y C-G. En ARN, la U reemplaza a la T."),
            ("La meiosis es importante porque", "produce gametos con la mitad de cromosomas y genera variabilidad genética.", ["produce células idénticas para crecer.", "duplica el número de cromosomas.", "solo ocurre en bacterias."], "Meiosis: 2n → n, con entrecruzamiento."),
            ("Una mutación en una célula de la piel de un adulto", "no se hereda a sus hijos, porque no ocurre en células reproductoras.", ["siempre se hereda.", "se hereda solo a las hijas.", "se transmite por contacto."], "Solo se heredan mutaciones en la línea germinal."),
            ("Un cruce dihíbrido AaBb × AaBb produce la proporción fenotípica", "9:3:3:1.", ["3:1.", "1:2:1.", "1:1:1:1."], "Proporción mendeliana clásica para dos genes independientes.")]
for q, a, w, ex in gen_conc:
    B.add("EF", "c-gen", 3, q, a, w, ex, "Mendel: dominante (mayúscula) tapa al recesivo (minúscula). Recesivo visible = homocigoto.")
# Ecología
for i in range(14):
    E = R.choice([10000, 20000, 50000, 100000])
    nivel = R.choice([2, 3, 4])
    B.add("UC", "c-eco", 2, f"Los productores de un ecosistema fijan {fmt(E)} kcal. Si en cada nivel trófico solo pasa cerca del 10 % de la energía, ¿cuánta llega al nivel {nivel} (contando a los productores como nivel 1)?", f"{fmt(E/10**(nivel-1))} kcal", [f"{fmt(E/10/nivel)} kcal", f"{fmt(E*0.9**(nivel-1))} kcal", f"{fmt(E/10)} kcal" if nivel != 2 else f"{fmt(E/100)} kcal"], f"Se divide entre 10 en cada paso: {fmt(E)} → … → {fmt(E/10**(nivel-1))}.", "Regla del 10 %: por eso hay pocos depredadores tope. La energía fluye, la materia se recicla.")
redes = [("En un lago, las algas son comidas por pequeños crustáceos, que son comidos por peces, que a su vez son comidos por garzas. Si se pescan casi todos los peces,", "aumentarían los crustáceos y disminuirían las algas; las garzas disminuirían.", ["disminuirían los crustáceos y aumentarían las garzas.", "no cambiaría nada, porque las algas son productoras.", "aumentarían las garzas por tener más espacio."]),
         ("En un cultivo se eliminan con veneno todos los sapos que comían insectos. Lo más probable es que", "aumente la población de insectos y aumente el daño al cultivo.", ["disminuyan los insectos.", "aumenten los sapos.", "el cultivo crezca más."]),
         ("Si en un bosque se extinguen los polinizadores (abejas, colibríes),", "disminuiría la reproducción de muchas plantas con flor y de los animales que dependen de ellas.", ["aumentarían las plantas con flor.", "solo se afectarían las abejas.", "aumentaría la cantidad de frutos."]),
         ("Los hongos y bacterias que descomponen la hojarasca del bosque son importantes porque", "devuelven nutrientes al suelo para que los usen los productores.", ["producen el oxígeno del bosque.", "son los consumidores terciarios.", "eliminan la energía del ecosistema."]),
         ("Una especie invasora sin depredadores llega a una isla. Lo más probable es que", "su población crezca rápido y compita con las especies nativas.", ["se extinga de inmediato.", "beneficie a todas las especies nativas.", "no tenga ningún efecto."]),
         ("La relación entre una garrapata y un perro es de", "parasitismo: la garrapata se beneficia y el perro se perjudica.", ["mutualismo: ambos se benefician.", "comensalismo: ninguno se afecta.", "depredación: el perro se come a la garrapata."]),
         ("Los líquenes son una asociación entre un hongo y un alga en la que ambos se benefician. Es un ejemplo de", "mutualismo.", ["parasitismo.", "competencia.", "depredación."]),
         ("Una sustancia tóxica que no se degrada se acumula en un ecosistema. ¿En qué organismos se encontrará la mayor concentración?", "En los depredadores tope (biomagnificación).", ["En los productores.", "En los descomponedores.", "Se reparte igual en todos."]),
         ("La deforestación de una cuenca hídrica puede causar", "más erosión del suelo, sedimentos en los ríos y menor regulación del agua.", ["más lluvias en la zona.", "más biodiversidad.", "suelos más fértiles."]),
         ("En el ciclo del carbono, las plantas", "toman CO₂ en la fotosíntesis y lo liberan en la respiración.", ["solo liberan CO₂.", "no participan.", "convierten el CO₂ en nitrógeno."])]
for q, a, w in redes:
    B.add("EF", "c-eco", 3, q, a, w, "Piensa en cadena: si quitas un eslabón, lo que comía AUMENTA y lo que lo comía DISMINUYE.", "Efecto dominó en redes tróficas: sigue las flechas «quién se come a quién».")
# célula y organismos
org = [("mitocondria", "respiración celular (produce ATP)"), ("cloroplasto", "fotosíntesis"), ("ribosoma", "síntesis de proteínas"), ("núcleo", "contiene el ADN y controla la célula"), ("membrana celular", "regula lo que entra y sale"), ("aparato de Golgi", "empaca y modifica proteínas"), ("lisosoma", "digestión celular"), ("vacuola", "almacenamiento de agua y sustancias"), ("pared celular", "da rigidez y soporte a la célula vegetal")]
for i, (o, f) in enumerate(org):
    B.add("UC", "c-cel", 1, f"¿Cuál es la función principal de {('la ' if o.split()[0][-1] == 'a' else 'el ')}{o}?", f.capitalize(), [x[1].capitalize() for x in R.sample(org, 4) if x[0] != o][:3], f"{o}: {f}.", "Mitocondria = «la central eléctrica»; ribosoma = «la fábrica de proteínas»; cloroplasto = «el panel solar».")
fisio = [("Durante el ejercicio intenso, la frecuencia respiratoria aumenta porque", "los músculos necesitan más oxígeno y deben eliminar más CO₂.", ["los pulmones se hacen más pequeños.", "el corazón deja de bombear.", "la sangre necesita menos oxígeno."]),
         ("La insulina, producida por el páncreas, cumple la función de", "disminuir la glucosa en la sangre facilitando su entrada a las células.", ["aumentar la glucosa en la sangre.", "digerir proteínas.", "transportar oxígeno."]),
         ("Una célula colocada en agua destilada (hipotónica) tiende a", "ganar agua e hincharse por ósmosis.", ["perder agua y arrugarse.", "no cambiar.", "ganar sal."]),
         ("Los glóbulos rojos transportan oxígeno gracias a", "la hemoglobina.", ["la insulina.", "los anticuerpos.", "la clorofila."]),
         ("Las vacunas protegen porque", "estimulan al sistema inmune a producir memoria contra un patógeno.", ["matan directamente a todas las bacterias.", "son antibióticos.", "eliminan los virus del ambiente."]),
         ("Los antibióticos no sirven contra la gripa porque", "la gripa es causada por un virus y los antibióticos actúan contra bacterias.", ["la gripa es un hongo.", "los antibióticos son vacunas.", "los virus son más grandes que las bacterias."]),
         ("La fotosíntesis puede resumirse como", "CO₂ + H₂O + luz → glucosa + O₂.", ["glucosa + O₂ → CO₂ + H₂O.", "O₂ + luz → CO₂.", "glucosa → alcohol + CO₂."]),
         ("La respiración celular y la fotosíntesis se relacionan porque", "los productos de una son los reactivos de la otra.", ["ocurren solo en animales.", "ambas producen oxígeno.", "ambas consumen glucosa."]),
         ("En la digestión, la mayor parte de los nutrientes se absorben en", "el intestino delgado.", ["el estómago.", "el esófago.", "el intestino grueso."]),
         ("El sistema nervioso y el endocrino se parecen en que ambos", "coordinan funciones del cuerpo, uno con impulsos y otro con hormonas.", ["usan solo hormonas.", "son exclusivos de las plantas.", "producen glóbulos rojos."]),
         ("Las plantas abren sus estomas para", "intercambiar gases (entra CO₂, sale O₂ y vapor de agua).", ["absorber agua del suelo.", "producir semillas.", "atrapar insectos."]),
         ("Un organismo unicelular sin núcleo definido es", "procariota, como una bacteria.", ["eucariota, como un hongo.", "una célula vegetal.", "un virus."])]
for q, a, w in fisio:
    B.add("EF", "c-cel", 2, q, a, w, "Relaciona estructura con función: cada órgano o molécula existe para algo concreto.", "Para fisiología: pregunta «¿qué necesita la célula?» (oxígeno, glucosa, agua) y sigue el camino.")
# evolución
evo = [("En una población de polillas, las oscuras sobrevivieron más cuando los árboles se ennegrecieron por el hollín. Esto ilustra", "la selección natural.", ["la herencia de caracteres adquiridos.", "la generación espontánea.", "la mutación dirigida."]),
       ("Las bacterias resistentes a antibióticos aumentan cuando se usan mal los medicamentos porque", "el antibiótico elimina a las sensibles y las resistentes sobreviven y se reproducen.", ["el antibiótico crea la resistencia a propósito.", "las bacterias aprenden a resistir.", "las bacterias resistentes son más grandes."]),
       ("Las alas de un murciélago y el brazo humano tienen huesos similares. Son estructuras", "homólogas, evidencia de un ancestro común.", ["análogas, sin relación evolutiva.", "vestigiales.", "idénticas en función."]),
       ("Según Darwin, la variación entre individuos de una especie es importante porque", "sobre ella actúa la selección natural.", ["no tiene ningún efecto.", "impide la evolución.", "solo ocurre en humanos."]),
       ("Los fósiles en capas de roca más profundas generalmente son", "más antiguos que los de capas superiores.", ["más recientes.", "de la misma edad.", "artificiales."]),
       ("Lamarck proponía que las jirafas alargaron el cuello por estirarlo. La biología actual rechaza esto porque", "los rasgos adquiridos durante la vida no se heredan genéticamente.", ["las jirafas nunca tuvieron cuello corto.", "el cuello no tiene genes.", "Darwin y Lamarck dijeron lo mismo."]),
       ("Una población de pinzones se separa en dos islas con alimentos distintos. Con el tiempo es probable que", "se formen especies diferentes (especiación).", ["se vuelvan idénticas.", "se extingan de inmediato.", "dejen de reproducirse."]),
       ("La resistencia de insectos a un pesticida es un ejemplo de", "evolución por selección natural en poco tiempo.", ["herencia de caracteres adquiridos.", "mutualismo.", "extinción masiva."])]
for q, a, w in evo:
    B.add("EF", "c-evo", 3, q, a, w, "Selección natural: hay variación → algunos sobreviven más → heredan esa variación.", "VSH: Variación, Selección, Herencia. Los individuos no evolucionan: evolucionan las POBLACIONES.")

# =================== INDAGACIÓN ===================
exps = [("cómo influye la cantidad de luz en el crecimiento de plantas de frijol", "la cantidad de luz", "la altura de las plantas", "el tipo de suelo, la cantidad de agua y la especie"),
        ("si la temperatura del agua afecta el tiempo que tarda en disolverse una pastilla efervescente", "la temperatura del agua", "el tiempo de disolución", "el volumen de agua y el tipo de pastilla"),
        ("cómo afecta la altura de lanzamiento el rebote de una pelota", "la altura desde la que se suelta", "la altura del rebote", "la pelota y el tipo de piso"),
        ("si la concentración de sal afecta la flotación de un huevo", "la concentración de sal", "si el huevo flota o se hunde", "el volumen de agua y el tamaño del huevo"),
        ("cómo influye la masa colgada en el estiramiento de un resorte", "la masa colgada", "el estiramiento del resorte", "el resorte usado"),
        ("si el tipo de fertilizante cambia la producción de tomates", "el tipo de fertilizante", "la cantidad de tomates producidos", "la luz, el agua y la variedad de tomate"),
        ("cómo afecta la longitud de un péndulo su periodo de oscilación", "la longitud del péndulo", "el periodo", "la masa y el ángulo inicial"),
        ("si la música influye en la concentración de los estudiantes al resolver un test", "el tipo de música", "el puntaje en el test", "el test, la hora y el tiempo disponible"),
        ("cómo cambia la velocidad de una reacción con el tamaño de las partículas de un sólido", "el tamaño de las partículas", "la velocidad de la reacción", "la temperatura y la concentración del ácido"),
        ("si el pH del suelo afecta la germinación de semillas de maíz", "el pH del suelo", "el porcentaje de germinación", "la temperatura, el agua y el tipo de semilla")]
for desc, ind, dep, ctrl in exps:
    B.add("IN", "c-indag", 2, f"Un grupo quiere saber {desc}. ¿Cuál es la variable independiente?", ind[0].upper() + ind[1:], [dep[0].upper() + dep[1:], ctrl[0].upper() + ctrl[1:], "El número de veces que se repite el experimento"], f"La independiente es la que el investigador cambia a propósito: {ind}.", "Independiente = la que YO cambio. Dependiente = la que MIDO. Controladas = las que dejo IGUALES.")
    B.add("IN", "c-indag", 2, f"Un grupo quiere saber {desc}. ¿Qué variables deben mantenerse constantes para que el experimento sea válido?", ctrl[0].upper() + ctrl[1:], [ind[0].upper() + ind[1:], dep[0].upper() + dep[1:], "Ninguna, todas deben cambiar"], "Si cambian varias cosas a la vez, no se sabe cuál causó el efecto.", "Experimento justo: cambia UNA sola variable a la vez.")
    B.add("IN", "c-indag", 1, f"En una investigación sobre {desc}, la variable dependiente es", dep, [ind, ctrl, "la hipótesis"], f"Se mide {dep}.", "La dependiente «depende» de lo que cambias: va en el eje Y de la gráfica.")
# conclusiones a partir de tablas (generadas)
for i in range(16):
    xs = [10, 20, 30, 40, 50]
    k = R.choice([1, 2, 3]); b = R.randint(2, 10)
    trend = R.choice(["sube", "baja", "pico"])
    if trend == "sube": ys = [b + k * j + R.choice([0, 1]) for j in range(5)]
    elif trend == "baja": ys = [b + 20 - k * j * 2 for j in range(5)]
    else: ys = [b, b + 6, b + 12, b + 7, b + 1]
    var = R.choice([("Temperatura (°C)", "Actividad de una enzima (unidades)"), ("Luz (horas/día)", "Altura de la planta (cm)"), ("Concentración de sal (g/L)", "Peces sobrevivientes"), ("Fertilizante (g)", "Producción (kg)")])
    g = {"type": "table", "title": "Resultados del experimento", "head": [var[0], var[1]], "rows": [[x, y] for x, y in zip(xs, ys)]}
    if trend == "sube":
        ans = f"Al aumentar {var[0].split(' (')[0].lower()}, aumenta {var[1].split(' (')[0].lower()} en el intervalo estudiado."
    elif trend == "baja":
        ans = f"Al aumentar {var[0].split(' (')[0].lower()}, disminuye {var[1].split(' (')[0].lower()} en el intervalo estudiado."
    else:
        ans = f"{var[1].split(' (')[0]} aumenta hasta un valor máximo cerca de 30 y luego disminuye."
    w = [f"Al aumentar {var[0].split(' (')[0].lower()}, {var[1].split(' (')[0].lower()} se mantiene constante.", f"{var[1].split(' (')[0]} aumentará indefinidamente si se sigue aumentando {var[0].split(' (')[0].lower()}.", f"{var[0].split(' (')[0]} depende de {var[1].split(' (')[0].lower()}.",
         f"Al aumentar {var[0].split(' (')[0].lower()}, {'disminuye' if trend == 'sube' else 'aumenta'} {var[1].split(' (')[0].lower()}."]
    w = [x for x in w if x != ans]
    B.add("IN", "c-indag", 3 if trend == "pico" else 2, "Según los datos de la tabla, ¿qué conclusión es válida?", ans, R.sample(w, 3), "Una conclusión válida describe lo que muestran los datos SIN extrapolar más allá del rango medido.", "Cuidado con las conclusiones que prometen «siempre» o «indefinidamente»: los datos solo hablan del rango medido.", g=g)
ind_gen = [("¿Cuál es la principal razón para repetir un experimento varias veces?", "Aumentar la confiabilidad de los resultados y reducir el efecto de errores aleatorios.", ["Obtener el resultado que se espera.", "Cambiar varias variables a la vez.", "Gastar todos los materiales."]),
           ("Un estudiante afirma: «las plantas crecen más con música clásica» tras probar con una sola planta. ¿Qué le falta a su investigación?", "Un grupo control sin música y más plantas (réplicas).", ["Usar música más fuerte.", "Cambiar el tipo de planta en cada prueba.", "Medir la planta solo al final."]),
           ("En un experimento sobre un medicamento, a un grupo se le da el medicamento y a otro un placebo. El grupo con placebo es el", "grupo control.", ["grupo experimental.", "grupo dependiente.", "grupo independiente."]),
           ("Una hipótesis científica debe ser", "comprobable mediante observación o experimentación.", ["siempre verdadera.", "una opinión personal.", "imposible de refutar."]),
           ("Una investigación encontró que en los meses en que se venden más helados también hay más ahogamientos. ¿Qué se puede concluir?", "Que ambas variables están correlacionadas, posiblemente por una tercera (el calor), no que una cause la otra.", ["Que los helados causan ahogamientos.", "Que los ahogamientos aumentan la venta de helados.", "Que no existe ninguna relación."]),
           ("¿Qué pregunta puede responderse con un experimento científico?", "¿El tipo de suelo afecta la velocidad de germinación del frijol?", ["¿Cuál es la planta más bonita?", "¿Deberíamos sembrar más flores?", "¿Es justo cortar árboles?"]),
           ("Un modelo científico (como el modelo atómico) es", "una representación que explica y predice fenómenos y puede cambiar con nueva evidencia.", ["una verdad absoluta que nunca cambia.", "una opinión sin pruebas.", "lo mismo que una ley."]),
           ("Para comparar la rapidez de crecimiento de dos especies de bacterias, lo más adecuado es", "cultivarlas en el mismo medio y temperatura y contar colonias cada hora.", ["cultivarlas en medios distintos.", "medir solo una vez al final.", "cultivar solo una de ellas."])]
for q, a, w in ind_gen:
    B.add("IN", "c-indag", 2, q, a, w, "La ciencia se basa en evidencia replicable y en comparar contra un control.", "Correlación no es causalidad. Sin grupo control no hay conclusión.")

# =================== CTS ===================
cts = [("¿Cuál es una consecuencia negativa del uso excesivo de fertilizantes químicos cerca de ríos?", "Eutrofización: exceso de algas que reduce el oxígeno del agua y mata peces.", ["Aumento del oxígeno del agua.", "Disminución de las algas.", "Agua más potable."]),
       ("La minería ilegal con mercurio afecta la salud humana principalmente porque", "el mercurio se acumula en los peces y llega a las personas que los consumen.", ["el mercurio es un nutriente esencial.", "el mercurio se evapora sin efectos.", "solo afecta a las plantas."]),
       ("Reemplazar bombillos incandescentes por LED es beneficioso porque", "producen la misma luz con menos energía y menos calor desperdiciado.", ["producen más calor.", "consumen más energía pero duran menos.", "no necesitan electricidad."]),
       ("Una ventaja de los paneles solares frente a una planta de carbón es que", "no emiten gases de efecto invernadero mientras generan electricidad.", ["funcionan igual de noche.", "no requieren materiales para fabricarse.", "producen energía nuclear."]),
       ("El aumento de CO₂ en la atmósfera se relaciona con", "el aumento del efecto invernadero y el calentamiento global.", ["la disminución de la temperatura global.", "la capa de ozono más gruesa.", "la reducción de la acidez de los océanos."]),
       ("Para potabilizar agua en una zona rural sin acueducto, una medida segura y básica es", "filtrarla y hervirla durante al menos un minuto.", ["dejarla al sol una hora en un recipiente oscuro sin tapar.", "agregarle azúcar.", "congelarla."]),
       ("¿Por qué no se debe mezclar cloro (hipoclorito) con amoníaco al limpiar?", "Porque reaccionan y producen gases tóxicos (cloraminas).", ["Porque se pierde el color.", "Porque se vuelven agua.", "Porque se enfrían demasiado."]),
       ("El uso de bolsas plásticas de un solo uso es problemático porque", "tardan cientos de años en degradarse y afectan ecosistemas marinos.", ["se degradan en una semana.", "aumentan la fertilidad del suelo.", "son alimento para los peces."]),
       ("Una represa hidroeléctrica genera energía renovable, pero puede", "inundar ecosistemas y desplazar comunidades.", ["producir lluvia ácida.", "emitir más CO₂ que el carbón.", "agotar el agua del planeta."]),
       ("El uso de cascos y cinturones de seguridad reduce lesiones porque", "aumentan el tiempo y el área del impacto, reduciendo la fuerza sobre el cuerpo.", ["eliminan la inercia.", "hacen más lento el vehículo.", "aumentan la masa del pasajero."]),
       ("La resistencia antimicrobiana es un problema de salud pública que se agrava cuando", "se usan antibióticos sin prescripción o se suspende el tratamiento antes de tiempo.", ["se lavan las manos.", "se vacuna la población.", "se toma agua potable."]),
       ("Los transgénicos resistentes a plagas generan debate porque", "pueden reducir pesticidas, pero hay preocupaciones sobre biodiversidad y dependencia de semillas.", ["no tienen ningún efecto.", "son siempre peligrosos para la salud.", "son plantas naturales sin modificar."])]
for q, a, w in cts:
    B.add("EF", "c-cts", 2, q, a, w, "En CTS busca la opción que equilibra beneficios y riesgos con base en evidencia científica.", "Las opciones extremas («siempre», «ningún efecto») casi nunca son la respuesta en CTS.")

# vida media
for i in range(10):
    m0 = R.choice([80, 160, 200, 400, 64]); th = R.choice([5, 8, 10, 30]); n = R.choice([2, 3, 4])
    B.add("UC", "c-cts", 3, f"Un isótopo tiene vida media de {th} años. Si hay {m0} g, ¿cuánto quedará después de {th*n} años?", f"{fmt(m0/2**n)} g", [f"{fmt(m0/(2*n))} g", f"{fmt(max(m0 - th*n, 1))} g", f"{fmt(m0/2)} g"], f"{n} vidas medias: {m0}/2^{n} = {fmt(m0/2**n)} g.", "Vida media: cada periodo queda la MITAD. 3 vidas medias → 1/8.")


# =================== EXTRA ===================
for i in range(12):
    m1, d1 = R.choice([20, 30, 40, 50]), R.choice([1, 1.5, 2, 3]); d2 = R.choice([0.5, 1, 2, 2.5, 4])
    m2 = m1 * d1 / d2
    B.add("UC", "c-din", 3, f"En un balancín, un niño de {m1} kg se sienta a {fmt(d1)} m del punto de apoyo. ¿A qué distancia debe sentarse del otro lado un niño de {fmt(round(m2,1))} kg para equilibrarlo?", f"{fmt(d2)} m", [f"{fmt(round(d1*m2/m1,2))} m" if round(d1*m2/m1,2)!=d2 else f"{fmt(d2*2)} m", f"{fmt(d1)} m" if d1 != d2 else f"{fmt(d1+1)} m", f"{fmt(round(m1/m2,2))} m"], f"Torques iguales: {m1}·{fmt(d1)} = {fmt(round(m2,1))}·d → d = {fmt(d2)} m.", "Palanca: fuerza × brazo = fuerza × brazo. El más pesado se sienta más cerca.")
for i in range(10):
    m1, v1, m2 = R.choice([1, 2, 3, 4]), R.choice([2, 3, 4, 6]), R.choice([1, 2, 3, 4])
    vf = m1 * v1 / (m1 + m2)
    B.add("UC", "c-din", 3, f"Un carrito de {m1} kg a {v1} m/s choca con otro de {m2} kg en reposo y quedan pegados. ¿Con qué velocidad se mueven juntos?", f"{fmt(round(vf,2))} m/s", [f"{v1} m/s", f"{fmt(round(m1*v1/m2,2))} m/s", f"{fmt(round(v1/2,2))} m/s" if round(v1/2,2)!=round(vf,2) else f"{fmt(round(vf*1.5,2))} m/s"], f"Cantidad de movimiento: {m1}·{v1} = ({m1}+{m2})·v → v = {fmt(round(vf,2))} m/s.", "En choques, la cantidad de movimiento (p = m·v) se conserva.")
for i in range(10):
    h = R.choice([5, 20, 45, 80]); v = R.choice([2, 5, 10]); t = (2 * h / G) ** 0.5
    B.add("UC", "c-cine", 3, f"Una pelota rueda por una mesa de {h} m de alto y sale horizontalmente a {v} m/s. ¿A qué distancia horizontal del borde cae? (g = 10 m/s²)", f"{fmt(round(v*t,2))} m", [f"{fmt(v*h)} m", f"{fmt(round(v/t,2))} m", f"{fmt(round(h/v,2))} m"], f"t = √(2h/g) = {fmt(round(t,2))} s; x = v·t = {fmt(round(v*t,2))} m.", "Tiro horizontal: el tiempo de caída solo depende de la ALTURA. Horizontal = MRU, vertical = caída libre.")
for i in range(10):
    ms = R.choice([10, 20, 25, 30, 50]); mt = R.choice([100, 200, 250, 500])
    B.add("UC", "c-sol", 2, f"Se disuelven {ms} g de azúcar en agua hasta obtener {mt} g de solución. ¿Cuál es el porcentaje masa/masa?", f"{fmt(round(ms*100/mt,2))} %", [f"{fmt(round(ms*100/(mt+ms),2))} %", f"{fmt(round(mt/ms,2))} %", f"{fmt(ms)} %" if ms*100/mt != ms else f"{fmt(ms*2)} %"], f"% m/m = soluto/solución × 100 = {ms}/{mt}×100.", "Soluto + solvente = solución. El % se calcula sobre la SOLUCIÓN.")
fis_c = [
 ("Un astronauta en la Estación Espacial flota porque", "está en caída libre continua alrededor de la Tierra junto con la estación.", ["no hay gravedad en el espacio.", "la estación lo empuja hacia arriba.", "su masa se vuelve cero."]),
 ("Al patear un balón en el espacio vacío (sin rozamiento), el balón", "sigue moviéndose en línea recta con velocidad constante.", ["se detiene enseguida.", "regresa al pie.", "acelera sin parar."]),
 ("Un imán atrae un clip, pero no atrae una moneda de cobre. Esto se debe a que", "el cobre no es un material ferromagnético.", ["la moneda es más pesada.", "el cobre tiene carga negativa.", "los imanes solo atraen plástico."]),
 ("Al frotar un globo con el cabello, el globo se pega a la pared porque", "queda cargado eléctricamente y polariza la pared, generando atracción.", ["se magnetiza.", "pierde masa.", "el aire lo empuja."]),
 ("La luz viaja desde el Sol hasta la Tierra en unos 8 minutos; el sonido de una explosión solar no llega porque", "el sonido necesita un medio material y en el espacio casi no hay.", ["el sonido es más rápido que la luz.", "el Sol no produce sonidos.", "la atmósfera lo refleja totalmente."]),
 ("Durante una tormenta primero se ve el relámpago y luego se oye el trueno porque", "la luz viaja mucho más rápido que el sonido.", ["el trueno ocurre después.", "el sonido viaja más rápido.", "el ojo es más rápido que el oído."]),
 ("Un cuchillo afilado corta mejor que uno sin filo porque", "con la misma fuerza, el área es menor y la presión es mayor.", ["tiene más masa.", "la fuerza aumenta.", "el filo reduce la presión."]),
 ("Las raquetas de nieve evitan hundirse porque", "reparten el peso en un área mayor y reducen la presión.", ["disminuyen el peso.", "aumentan la presión.", "calientan la nieve."]),
 ("Un barco de acero flota aunque el acero es más denso que el agua porque", "su forma desplaza un volumen de agua cuyo peso iguala el peso del barco (Arquímedes).", ["el acero pierde densidad en el mar.", "el agua salada es más densa que el acero.", "los motores lo sostienen."]),
 ("En un día caluroso, los rieles del tren tienen pequeñas separaciones porque", "los metales se dilatan con el calor.", ["los metales se contraen con el calor.", "así pesan menos.", "evitan la corrosión."]),
 ("Un espejo plano forma una imagen", "virtual, del mismo tamaño y a la misma distancia detrás del espejo.", ["real e invertida.", "más pequeña y real.", "más grande y virtual."]),
 ("Una lupa (lente convergente) permite ver objetos agrandados porque", "desvía los rayos de luz hacia un punto (refracción) formando una imagen virtual ampliada.", ["refleja la luz como un espejo.", "absorbe la luz.", "produce luz propia."]),
 ("Un generador eléctrico transforma", "energía mecánica en energía eléctrica mediante inducción electromagnética.", ["energía eléctrica en mecánica.", "energía química en luminosa.", "energía nuclear en sonora."]),
 ("La corriente eléctrica en un cable metálico se debe al movimiento de", "electrones.", ["protones.", "neutrones.", "núcleos completos."]),
 ("En un termo, el vacío entre las paredes reduce la pérdida de calor por", "conducción y convección.", ["radiación únicamente.", "evaporación.", "fusión."]),
 ("Un ventilador no enfría el aire de la habitación, pero nos refresca porque", "aumenta la evaporación del sudor, que extrae calor de la piel.", ["produce aire frío.", "reduce la temperatura del cuarto.", "elimina el calor del aire."]),
 ("Si se duplica la distancia entre dos cargas, la fuerza eléctrica entre ellas", "se reduce a la cuarta parte.", ["se reduce a la mitad.", "se duplica.", "no cambia."]),
 ("Un objeto en movimiento circular uniforme tiene aceleración porque", "su velocidad cambia de dirección constantemente (aceleración centrípeta).", ["su rapidez aumenta.", "no actúan fuerzas.", "su masa cambia."]),
 ("Un paracaidista alcanza una velocidad constante (terminal) cuando", "la resistencia del aire iguala a su peso.", ["su peso se vuelve cero.", "deja de actuar la gravedad.", "la resistencia del aire es nula."]),
 ("Dos cuerdas de guitarra de igual material y tensión: la más corta produce un sonido", "más agudo (mayor frecuencia).", ["más grave.", "más fuerte siempre.", "igual."]),
]
for q, a, w in fis_c:
    B.add("EF", R.choice(["c-din", "c-ondas", "c-termo", "c-elec"]) if False else ("c-ondas" if any(x in q for x in ["luz", "sonido", "espejo", "lupa", "guitarra", "relámpago"]) else "c-elec" if any(x in q for x in ["imán", "globo", "corriente", "cargas", "generador"]) else "c-termo" if any(x in q for x in ["rieles", "termo", "ventilador", "presión", "raquetas", "cuchillo", "barco"]) else "c-din"), 2, q, a, w, "Explica con el principio físico, no con la intuición cotidiana.", "Para fenómenos: identifica la ley (Newton, Arquímedes, conservación) y aplícala paso a paso.")
qui_c = [
 ("Al abrir una gaseosa salen burbujas porque", "al bajar la presión disminuye la solubilidad del CO₂ en el líquido.", ["el CO₂ reacciona con el aire.", "aumenta la temperatura.", "el agua se evapora."]),
 ("El azúcar se disuelve más rápido en agua caliente porque", "las moléculas se mueven más rápido y aumentan los choques con el soluto.", ["el agua caliente tiene más masa.", "el azúcar se derrite.", "el agua fría es más densa."]),
 ("Un catalizador acelera una reacción porque", "disminuye la energía de activación sin consumirse.", ["aumenta la cantidad de productos al final.", "se consume completamente.", "eleva la temperatura."]),
 ("La sal se esparce en carreteras con hielo porque", "disminuye el punto de congelación del agua.", ["aumenta el punto de congelación.", "calienta el asfalto.", "reacciona con el hielo produciendo fuego."]),
 ("El agua es buen disolvente de sustancias iónicas porque", "es una molécula polar que rodea e separa los iones.", ["es apolar.", "tiene carga neta positiva.", "es un metal líquido."]),
 ("El aceite no se mezcla con agua porque", "el aceite es apolar y el agua es polar («lo semejante disuelve a lo semejante»).", ["el aceite es más denso.", "el agua es apolar.", "el aceite tiene carga."]),
 ("La lluvia ácida se forma principalmente por", "óxidos de azufre y nitrógeno que reaccionan con el agua atmosférica.", ["exceso de oxígeno.", "vapor de agua puro.", "el ozono."]),
 ("Un antiácido calma la acidez estomacal porque", "es una base que neutraliza el exceso de ácido clorhídrico.", ["es un ácido más fuerte.", "aumenta el ácido.", "elimina el agua del estómago."]),
 ("Un isótopo de un elemento se diferencia de otro isótopo del mismo elemento en", "el número de neutrones.", ["el número de protones.", "el número atómico.", "el símbolo químico."]),
 ("En la reacción de combustión de la madera, el oxígeno actúa como", "comburente.", ["combustible.", "catalizador.", "producto."]),
 ("Los metales conducen bien la electricidad porque", "tienen electrones libres que se mueven fácilmente.", ["tienen muchos neutrones.", "son muy densos.", "no tienen electrones."]),
 ("Cuando el hierro se oxida, su masa", "aumenta, porque se combina con oxígeno del aire.", ["disminuye.", "no cambia.", "se vuelve cero."]),
 ("Un indicador de pH como el repollo morado cambia de color porque", "su estructura cambia según la concentración de H⁺.", ["se calienta.", "absorbe sal.", "pierde agua."]),
 ("En una cocina de gas, la llama azul indica", "una combustión completa con suficiente oxígeno.", ["una combustión incompleta.", "ausencia de oxígeno.", "presencia de agua."]),
 ("El monóxido de carbono (CO) es peligroso en espacios cerrados porque", "se une a la hemoglobina e impide el transporte de oxígeno.", ["huele muy fuerte.", "es un nutriente.", "aumenta el oxígeno en sangre."]),
]
for q, a, w in qui_c:
    B.add("EF", "c-sol" if any(x in q for x in ["disuelve", "pH", "antiácido", "gaseosa", "sal", "disolvente", "aceite", "lluvia"]) else "c-reac", 2, q, a, w, "En química conceptual, pregúntate qué pasa con las partículas (moléculas, iones, electrones).", "«Lo semejante disuelve a lo semejante»: polar con polar, apolar con apolar.")
bio_c = [
 ("La biodiversidad de Colombia es muy alta en parte porque", "tiene gran variedad de climas y ecosistemas por su ubicación tropical y las cordilleras.", ["tiene una sola región climática.", "no tiene montañas.", "está lejos del ecuador."]),
 ("Los páramos son estratégicos para el agua del país porque", "su vegetación (frailejones, musgos) retiene y regula el agua que alimenta ríos.", ["producen petróleo.", "son desiertos.", "no reciben lluvia."]),
 ("Los manglares protegen las costas porque", "sus raíces reducen la erosión y sirven de criadero a muchas especies.", ["aumentan el oleaje.", "no tienen fauna.", "contaminan el mar."]),
 ("Un organismo autótrofo es aquel que", "produce su propio alimento, por ejemplo por fotosíntesis.", ["se alimenta de otros.", "descompone materia muerta.", "no necesita energía."]),
 ("La transpiración en plantas ayuda a", "transportar agua y minerales desde las raíces hasta las hojas.", ["producir semillas.", "atraer polinizadores.", "absorber oxígeno del suelo."]),
 ("En la herencia, un gen es", "un segmento de ADN con información para una característica.", ["una célula completa.", "una proteína del citoplasma.", "un órgano."]),
 ("La homeostasis es", "la capacidad del organismo de mantener sus condiciones internas estables.", ["el crecimiento del cuerpo.", "la reproducción celular.", "la digestión de grasas."]),
 ("El sudor ayuda a regular la temperatura corporal porque", "al evaporarse absorbe calor de la piel.", ["calienta la piel.", "aumenta el metabolismo.", "detiene la circulación."]),
 ("Un virus se diferencia de una bacteria en que", "necesita una célula hospedera para reproducirse.", ["tiene núcleo.", "es una célula completa.", "hace fotosíntesis."]),
 ("Los anticuerpos son producidos por", "linfocitos (glóbulos blancos).", ["glóbulos rojos.", "plaquetas.", "neuronas."]),
 ("Las plaquetas participan principalmente en", "la coagulación de la sangre.", ["el transporte de oxígeno.", "la defensa contra virus.", "la digestión."]),
 ("Una dieta con exceso de azúcares y poco ejercicio aumenta el riesgo de", "obesidad y diabetes tipo 2.", ["anemia por falta de hierro únicamente.", "daltonismo.", "resfriado común."]),
 ("Las neuronas transmiten información mediante", "impulsos eléctricos y sustancias químicas (neurotransmisores).", ["hormonas en la sangre exclusivamente.", "glóbulos rojos.", "ondas de sonido."]),
 ("En la reproducción asexual, los descendientes son", "genéticamente idénticos al progenitor.", ["siempre diferentes.", "resultado de dos padres.", "producto de meiosis."]),
 ("La clorofila es verde porque", "refleja la luz verde y absorbe principalmente la roja y la azul.", ["absorbe la luz verde.", "produce luz verde.", "contiene cobre."]),
 ("Los corales se blanquean cuando el agua se calienta porque", "expulsan las algas simbióticas que les dan color y alimento.", ["se llenan de arena.", "crecen más rápido.", "absorben más luz."]),
 ("La sucesión ecológica después de un incendio es", "el proceso gradual de recolonización del ecosistema por especies.", ["la extinción permanente de todas las especies.", "un cambio de clima global.", "la migración de animales al mar."]),
 ("La capacidad de carga de un ecosistema es", "el número máximo de individuos de una especie que el ambiente puede sostener.", ["la masa total de rocas.", "la cantidad de agua de lluvia.", "la velocidad del viento."]),
]
for q, a, w in bio_c:
    B.add("UC", "c-eco" if any(x in q for x in ["biodiversidad", "páramo", "manglar", "corales", "sucesión", "capacidad de carga"]) else "c-cel", 2, q, a, w, "Relaciona el concepto biológico con su función en el organismo o ecosistema.", "Estructura ↔ función: todo en biología «sirve para algo».")
for i in range(14):
    hip = R.choice([("la luz roja hace crecer más a las plantas que la luz azul", "Dos grupos de plantas iguales, uno con luz roja y otro con luz azul, con igual agua, suelo y temperatura, midiendo la altura cada semana.", ["Una planta con luz roja durante un día.", "Dos plantas de especies distintas, una con luz roja y otra con luz azul.", "Un grupo con luz roja y abono, y otro con luz azul sin abono."]),
                    ("el detergente mata a las bacterias de una superficie", "Cultivar muestras de superficies lavadas con detergente y sin detergente, en el mismo medio y temperatura, y contar colonias.", ["Lavar una superficie y observarla a simple vista.", "Cultivar solo muestras lavadas con detergente.", "Usar detergentes distintos en superficies distintas sin control."]),
                    ("la cafeína aumenta la frecuencia cardiaca", "Medir la frecuencia de un grupo antes y después de tomar café, y compararla con un grupo que toma un placebo igual en apariencia.", ["Preguntar a las personas si sienten el corazón acelerado.", "Medir solo a una persona después del café.", "Dar café a un grupo y té a otro, sin medir antes."]),
                    ("la sal disminuye el tiempo de ebullición del agua", "Calentar volúmenes iguales de agua con y sin sal en la misma estufa y recipiente, midiendo el tiempo hasta hervir.", ["Calentar agua con sal en una olla y sin sal en otra estufa.", "Calentar solo agua con sal.", "Usar distintos volúmenes de agua para cada prueba."]),
                    ("la temperatura afecta la velocidad de fermentación de la levadura", "Mezclar igual cantidad de levadura, azúcar y agua en botellas a 10 °C, 25 °C y 40 °C, midiendo el gas producido con globos.", ["Una botella a 25 °C.", "Botellas con distinta cantidad de azúcar a la misma temperatura.", "Botellas a distintas temperaturas con distinta levadura."])])
    B.add("IN", "c-indag", 3, f"Un estudiante quiere poner a prueba la hipótesis de que {hip[0]}. ¿Qué diseño experimental es el más adecuado?", hip[1], hip[2], "Buen diseño = grupo control + una sola variable cambiada + medición objetiva + réplicas.", "Busca la opción que tenga COMPARACIÓN (control) y que cambie solo UNA cosa.")
for i in range(12):
    t0 = R.choice([20, 22, 25]); rate = R.choice([2, 3, 4, 5])
    rows = [[m, t0 + rate * m] for m in range(0, 10, 2)]
    pred = t0 + rate * 12
    g = {"type": "table", "title": "Temperatura de un líquido al calentarlo", "head": ["Tiempo (min)", "Temperatura (°C)"], "rows": rows}
    B.add("IN", "c-indag", 2, "Si la tendencia de la tabla se mantiene, ¿qué temperatura se espera a los 12 minutos?", f"{pred} °C", [f"{t0 + rate * 10} °C", f"{t0 + 12} °C", f"{rows[-1][1] * 2} °C"], f"Sube {rate} °C cada minuto: {t0} + {rate}·12 = {pred} °C.", "Para predecir: halla cuánto cambia por unidad (pendiente) y extrapola con cuidado.", g=g)

preg_inv = [("Porcentaje de germinación de semillas de frijol con distintas cantidades de agua diaria", ["Agua (mL/día)", "Germinación (%)"], "¿Cómo influye la cantidad de agua diaria en la germinación de semillas de frijol?", ["¿Qué tipo de suelo es mejor para el frijol?", "¿El frijol crece más rápido que el maíz?", "¿Cuánta luz necesita el frijol?"]),
            ("Tiempo de oxidación de una manzana cortada a diferentes temperaturas", ["Temperatura (°C)", "Tiempo hasta oscurecer (min)"], "¿Cómo afecta la temperatura la velocidad de oxidación de la manzana?", ["¿Qué fruta se oxida más rápido?", "¿El limón evita la oxidación?", "¿La manzana tiene vitamina C?"]),
            ("Número de bacterias en leche guardada a diferentes temperaturas tras 24 h", ["Temperatura (°C)", "Bacterias (millones/mL)"], "¿Cómo influye la temperatura de almacenamiento en el crecimiento de bacterias en la leche?", ["¿Qué marca de leche es mejor?", "¿La leche hervida sabe diferente?", "¿Cuántos días dura la leche abierta?"]),
            ("Distancia recorrida por un carrito al soltarlo desde rampas de distinta inclinación", ["Inclinación (°)", "Distancia (cm)"], "¿Cómo influye la inclinación de la rampa en la distancia que recorre el carrito?", ["¿Qué carrito es más pesado?", "¿El color del carrito influye en su velocidad?", "¿Las ruedas de goma son mejores?"]),
            ("Frecuencia cardiaca de estudiantes después de correr distintos minutos", ["Tiempo corriendo (min)", "Pulsaciones por minuto"], "¿Cómo cambia la frecuencia cardiaca según el tiempo de ejercicio?", ["¿Quién corre más rápido en el curso?", "¿El ejercicio es bueno para la salud?", "¿Qué deporte prefieren los estudiantes?"])]
for ti, head, good, bad in preg_inv:
    for rep in range(3):
        rows = [[x, R.randint(10, 90)] for x in sorted(R.sample(range(5, 60, 5), 5))]
        g = {"type": "table", "title": ti, "head": head, "rows": rows}
        B.add("IN", "c-indag", 2, f"La tabla muestra datos de una investigación ({ti.lower()}, registro {rep+1}). ¿Qué pregunta de investigación se puede responder con estos datos?", good, bad, "La pregunta debe relacionar exactamente las dos variables de la tabla.", "La buena pregunta de investigación nombra la variable independiente y la dependiente que aparecen en los datos.", g=g)
errores = [("Para probar si un abono funciona, Laura pone abono a una planta en el patio soleado y deja sin abono otra en un cuarto oscuro.", "Cambió dos variables a la vez (abono y luz), por lo que no puede saber cuál causó la diferencia."),
           ("Para medir si una pelota rebota más en cemento que en pasto, Juan la deja caer desde 1 m en cemento y desde 2 m en pasto.", "No mantuvo constante la altura de caída."),
           ("Para saber si un jabón elimina gérmenes, Ana lava sus manos y concluye que funcionó porque las siente limpias.", "No hizo una medición objetiva ni comparó con un control."),
           ("Para comparar dos marcas de pilas, Pedro usa una en un control de TV y otra en una linterna, y mide cuánto duran.", "Usó aparatos distintos, que consumen energía diferente."),
           ("Un grupo prueba si la música mejora la memoria con 2 estudiantes: uno con música y otro sin ella.", "La muestra es demasiado pequeña y las diferencias individuales pueden explicar el resultado."),
           ("Para estudiar la evaporación, Sofía pone 100 mL de agua en un vaso estrecho al sol y 100 mL en un plato ancho a la sombra.", "Cambió la superficie expuesta y la exposición al sol al mismo tiempo.")]
alts = ["No repitió el experimento con distintos colores de recipiente.", "Debió usar más variables al mismo tiempo para tener más información.", "El error es que midió con instrumentos del laboratorio.", "No hay ningún error: el diseño es correcto.", "Debió hacer el experimento de noche."]
for t, err in errores:
    for rep in range(2):
        B.add("IN", "c-indag", 3, f"{t} ¿Cuál es el principal problema del diseño{' experimental' if rep else ''}?", err, R.sample(alts, 3), "Un experimento válido cambia una sola variable, mide objetivamente y tiene control y réplicas.", "Busca la variable «colada»: lo que cambió sin que el investigador lo quisiera.")

print("cie", B.dump("out/cie.json"))
