"""Ciencias v5 (A): física y química con modelos, gráficas, tablas y experimentos. Poca fórmula."""
from base import Q
from figs import *

HM = "Con un modelo o dibujo: describe con tus palabras qué representa cada símbolo antes de leer las opciones."
HG = "Gráficas: lee ejes y unidades, identifica la tendencia y busca el punto exacto que pide la pregunta."
HI = "Indagación: ¿qué se cambia? ¿qué se mide? ¿qué se deja igual? La conclusión válida solo habla de lo que se midió."
HT = "Tablas de datos: compara fila por fila y busca el patrón (aumenta, disminuye, se mantiene) antes de concluir."
n = [0]
def C(c, t, lvl, q, opts, e, h, g=None):
    n[0] += 1; Q(f"c5-{n[0]:03d}", c, t, lvl, q, opts, e, h, g=g)

# --- Estados de la materia: modelos de partículas
g = svg(420, 150, box_particles(20, 20, 110, 100, [(.2, .8), (.4, .8), (.6, .8), (.8, .8), (.2, .6), (.4, .6), (.6, .6), (.8, .6)], BLUE, "Recipiente 1")
        + box_particles(155, 20, 110, 100, [(.15, .85), (.35, .75), (.55, .85), (.75, .8), (.3, .62), (.5, .66), (.7, .6), (.9, .7)], BLUE, "Recipiente 2")
        + box_particles(290, 20, 110, 100, [(.15, .2), (.7, .15), (.45, .5), (.85, .6), (.25, .7), (.6, .85), (.1, .45), (.9, .3)], BLUE, "Recipiente 3"), "Modelos de partículas de una misma sustancia")
C("UC", "c-mat", 1, "Los dibujos representan la misma sustancia en tres estados. ¿Cuál representa el estado gaseoso?", ["Recipiente 3", "Recipiente 1", "Recipiente 2", "Ninguno"],
  "En el gas las partículas están separadas y ocupan todo el recipiente; en el sólido están ordenadas y en el líquido juntas pero desordenadas.", HM, g)
C("EF", "c-mat", 2, "Si la sustancia pasa del recipiente 1 al recipiente 3 (de sólido a gas), ¿qué le ocurre a la distancia entre sus partículas y a su energía?", [
  "Aumentan ambas.", "Disminuyen ambas.", "La distancia aumenta y la energía disminuye.", "No cambian, porque es la misma sustancia."],
  "Al absorber energía, las partículas se mueven más y se separan.", "Más energía (calor) → más movimiento → más separación.", g)

# --- Circuitos
g = svg(420, 170, rect(20, 30, 160, 110) + battery(20, 85) + bulb(80, 30) + bulb(140, 30) + t(100, 160, "Circuito 1 (serie)")
        + rect(240, 30, 160, 110) + battery(240, 85) + line(300, 30, 300, 140) + line(360, 30, 360, 140) + bulb(300, 85) + bulb(360, 85) + t(320, 160, "Circuito 2 (paralelo)"), "Dos circuitos con pilas iguales y bombillos iguales")
C("EF", "c-elec", 2, "En los circuitos de la figura, las pilas y los bombillos son iguales. Si en cada circuito se funde un bombillo, ¿qué ocurre?", [
  "En el circuito 1 se apaga el otro bombillo; en el circuito 2 el otro sigue encendido.", "En ambos circuitos se apaga el otro bombillo.", "En ambos circuitos el otro bombillo sigue encendido.", "En el circuito 2 se apaga el otro bombillo; en el 1 sigue encendido."],
  "En serie hay un solo camino para la corriente: si se abre, todo se apaga. En paralelo cada bombillo tiene su propio camino.", "Serie = un solo camino (como luces navideñas viejas). Paralelo = caminos independientes (como las luces de una casa).", g)
C("EF", "c-elec", 3, "Con los circuitos de la figura (pilas y bombillos iguales), ¿en cuál brillan más los bombillos?", [
  "En el circuito 2, porque cada bombillo recibe el voltaje completo de la pila.", "En el circuito 1, porque la corriente pasa por los dos.", "Brillan igual en ambos.", "En el circuito 1, porque tiene menos cables."],
  "En serie el voltaje se reparte entre los bombillos; en paralelo cada uno recibe todo el voltaje de la pila.", "Serie: se reparte el voltaje. Paralelo: se reparte la corriente total, pero cada rama tiene el voltaje completo.", g)

# --- Fuerzas en un bloque
g = svg(360, 170, line(20, 140, 340, 140) + rect(140, 90, 80, 50, "#f6e6cc") + arrow(220, 115, 300, 115, BLUE, 3, "F = 30 N") + arrow(140, 115, 80, 115, RED, 3, "f = 30 N") + arrow(180, 90, 180, 35, GREEN, 3, "N", 18, 0) + arrow(180, 140, 180, 165, INK, 3), "Fuerzas sobre una caja")
C("UC", "c-din", 2, "La figura muestra las fuerzas sobre una caja que se mueve hacia la derecha: la fuerza aplicada F y la fricción f son iguales. ¿Cómo es el movimiento de la caja?", [
  "Con velocidad constante.", "Cada vez más rápido.", "Cada vez más lento hasta detenerse.", "No se puede mover porque las fuerzas se anulan."],
  "Fuerza neta cero: la caja conserva su velocidad (primera ley de Newton). Fuerzas equilibradas no significa reposo.", "Fuerza neta = 0 → velocidad constante o reposo. Para acelerar hace falta fuerza neta.", g)

# --- Rayos de luz / espejos
g = svg(360, 180, line(180, 20, 180, 160, INK, 4) + line(180, 90, 60, 90, GRAY, 1, "4 3") + arrow(60, 30, 178, 88, GOLD, 3) + t(110, 50, "40°", 12) + t(195, 30, "espejo", anchor="start"), "Rayo que llega a un espejo plano")
C("UC", "c-ondas", 1, "Un rayo de luz llega a un espejo plano formando 40° con la línea perpendicular al espejo (figura). ¿Con qué ángulo se refleja?", [
  "40° respecto a la perpendicular, del mismo lado del rayo incidente.", "50° respecto a la perpendicular.", "80°, el doble del ángulo de llegada.", "Atraviesa el espejo sin desviarse."],
  "Ley de la reflexión: el ángulo de incidencia es igual al de reflexión. El rayo rebota del mismo lado del espejo.", "Reflexión: ángulo que llega = ángulo que sale, medidos desde la perpendicular (la normal).", g)

# --- Gráfica velocidad-tiempo
C("IR" if False else "EF", "c-cine", 2, "La gráfica muestra la velocidad de un carro durante 50 s. ¿En qué intervalo el carro frena?", [
  "Entre 40 y 50 s", "Entre 0 y 10 s", "Entre 10 y 30 s", "Entre 30 y 40 s"],
  "Entre 40 y 50 s la velocidad baja de 20 a 0 m/s: está frenando. Entre 10 y 30 s la velocidad es constante.", HG,
  {"type": "line", "title": "Velocidad del carro (m/s)", "labels": ["0 s", "10", "20", "30", "40", "50"], "values": [0, 20, 20, 20, 20, 0]})
C("EF", "c-cine", 2, "En la gráfica de velocidad del carro (0, 20, 20, 20, 20, 0 m/s cada 10 s), ¿qué ocurre entre los 10 y los 40 s?", [
  "Se mueve con velocidad constante de 20 m/s.", "Está detenido.", "Acelera constantemente.", "Se mueve hacia atrás."],
  "La velocidad no cambia: movimiento uniforme. Ojo: una línea horizontal en velocidad-tiempo NO significa reposo.", "No confundas gráficas: horizontal en posición-tiempo = quieto; horizontal en velocidad-tiempo = velocidad constante.",
  {"type": "line", "title": "Velocidad del carro (m/s)", "labels": ["0 s", "10", "20", "30", "40", "50"], "values": [0, 20, 20, 20, 20, 0]})

# --- Péndulo: experimento
C("IN", "c-indag", 2, "Un estudiante mide el tiempo de 10 oscilaciones de un péndulo con distintas longitudes de cuerda, usando siempre la misma masa. ¿Qué concluye con estos datos?", [
  "Al aumentar la longitud de la cuerda, el péndulo tarda más en oscilar.", "La masa determina el tiempo de oscilación.", "La longitud no afecta el tiempo de oscilación.", "Los péndulos cortos oscilan más despacio."],
  "Con la masa constante, al aumentar la longitud aumenta el tiempo. No se puede concluir nada de la masa porque no se varió.", HI,
  {"type": "table", "title": "Tiempo de 10 oscilaciones", "head": ["Longitud (cm)", "Tiempo (s)"], "rows": [[25, 10], [50, 14], [100, 20], [200, 28]]})
C("IN", "c-indag", 3, "El mismo estudiante quiere saber si la masa afecta el tiempo de oscilación del péndulo. ¿Qué debe hacer?", [
  "Usar varias masas distintas con la misma longitud de cuerda y el mismo ángulo inicial.", "Cambiar a la vez la masa y la longitud.", "Usar una sola masa y repetir la medición.", "Medir solo con la cuerda más larga y la masa más pesada."],
  "Para estudiar un factor se cambia solo ese factor y se controlan los demás.", HI)

# --- Gas en jeringa
g = svg(380, 130, rect(30, 40, 220, 50, "#fff") + rect(150, 45, 8, 40, INK, INK) + line(158, 65, 330, 65, INK, 4) + box_particles(32, 42, 116, 46, [(.1, .3), (.3, .7), (.5, .2), (.7, .6), (.9, .4), (.2, .5), (.6, .8), (.8, .2)], RED) + arrow(345, 65, 300, 65, BLUE, 3, "empujar", 0, -10), "Jeringa tapada con aire")
C("EF", "c-sol", 2, "Una jeringa con aire tiene la punta tapada (figura). Si se empuja el émbolo sin que cambie la temperatura, ¿qué ocurre con la presión del aire?", [
  "Aumenta, porque las mismas partículas chocan más seguido con las paredes al tener menos espacio.", "Disminuye, porque el aire se comprime.", "No cambia, porque la cantidad de aire es la misma.", "Se vuelve cero, porque el aire se convierte en líquido."],
  "A temperatura constante, si el volumen disminuye la presión aumenta (Boyle): más choques por unidad de área.", "Gases: menos espacio → más choques → más presión (a temperatura constante).", g)

# --- Calentamiento de agua: curva
C("IN", "c-termo", 2, "Se calienta agua y se registra su temperatura cada 2 minutos. ¿Qué ocurre a partir del minuto 8?", [
  "El agua está hirviendo y la energía se usa para el cambio de estado.", "El mechero se apagó.", "El agua dejó de recibir calor.", "El termómetro llegó a su límite."],
  "La temperatura se mantiene en 92 °C (punto de ebullición en una ciudad alta) mientras hierve.", "Una meseta en una curva de calentamiento = cambio de estado.",
  {"type": "line", "title": "Temperatura del agua (°C)", "labels": ["0 min", "2", "4", "6", "8", "10", "12"], "values": [18, 40, 62, 84, 92, 92, 92]})
C("EF", "c-termo", 3, "En Bogotá el agua hierve a unos 92 °C y en Cartagena a 100 °C. Esto se debe a que en Bogotá", [
  "la presión atmosférica es menor por la altura.", "el agua tiene más sales.", "hace más frío.", "el aire tiene más oxígeno."],
  "A mayor altitud, menor presión atmosférica, y el agua hierve a menor temperatura.", "Ebullición depende de la presión: menos presión → hierve a menor temperatura (por eso las ollas a presión cocinan más rápido).")

# --- Ondas en cuerda
C("UC", "c-ondas", 2, "Dos ondas en una cuerda tienen la misma velocidad; la onda A tiene el doble de frecuencia que la onda B. ¿Cómo es la longitud de onda de A?", [
  "La mitad de la de B.", "El doble de la de B.", "Igual a la de B.", "Cuatro veces la de B."],
  "v = λ·f. Si v es igual y f se duplica, λ se reduce a la mitad.", "v = λ × f: si la velocidad es fija, frecuencia y longitud de onda son inversamente proporcionales.")

# --- Energía en montaña rusa (tabla)
C("IN", "c-ener", 3, "La tabla muestra la energía de un vagón en distintos puntos de una montaña rusa. ¿Qué se puede concluir?", [
  "Parte de la energía se transforma en calor por fricción, porque la energía mecánica total disminuye.", "La energía mecánica se conserva perfectamente.", "La energía cinética siempre es mayor que la potencial.", "El vagón gana energía a medida que avanza."],
  "Suma Ep + Ec: 1.000, 950, 900. La energía mecánica disminuye: se disipa por fricción.", HT,
  {"type": "table", "title": "Energía del vagón (J)", "head": ["Punto", "Potencial", "Cinética", "Total"], "rows": [["A (alto)", 1000, 0, 1000], ["B (medio)", 500, 450, 950], ["C (bajo)", 0, 900, 900]]})

# --- Densidad y flotación
C("IN", "c-mat", 2, "Se miden la masa y el volumen de cuatro objetos. ¿Cuáles flotarán en agua (densidad 1 g/cm³)?", [
  "P y R", "Q y S", "Solo S", "Todos"],
  "Densidades: P = 0,5; Q = 2,5; R = 0,8; S = 1,5 g/cm³. Flotan los de densidad menor que 1.", "Densidad = masa ÷ volumen. Menor que la del líquido → flota.",
  {"type": "table", "title": "Objetos", "head": ["Objeto", "Masa (g)", "Volumen (cm³)"], "rows": [["P", 20, 40], ["Q", 50, 20], ["R", 40, 50], ["S", 30, 20]]})

# --- Imán y clavos
C("IN", "c-elec", 2, "Un estudiante enrolla alambre alrededor de un clavo, lo conecta a pilas y cuenta cuántos clips levanta. ¿Qué concluye?", [
  "A más vueltas de alambre, más fuerte es el electroimán.", "El número de pilas no importa.", "El clavo levanta menos clips con más vueltas.", "Los clips son atraídos por el plástico del alambre."],
  "Con las pilas constantes, al aumentar las vueltas aumenta el número de clips.", HI,
  {"type": "table", "title": "Electroimán (con 2 pilas)", "head": ["Vueltas de alambre", "Clips levantados"], "rows": [[10, 3], [20, 6], [30, 9], [40, 12]]})

# --- Química: reacción y masa
g = svg(380, 140, rect(30, 30, 120, 80, "#fff") + t(90, 60, "vinagre +", 12) + t(90, 78, "bicarbonato", 12) + t(90, 130, "Antes: 150 g") + rect(230, 30, 120, 80, "#fff") + t(290, 60, "burbujas ↑", 12) + t(290, 78, "(frasco abierto)", 11) + t(290, 130, "Después: 145 g"), "Reacción en un frasco abierto")
C("EF", "c-reac", 2, "Un estudiante mezcla vinagre y bicarbonato en un frasco abierto sobre una balanza. Antes la masa era 150 g y después 145 g (figura). ¿Cómo se explica?", [
  "Se formó un gas (CO₂) que escapó del frasco; la masa total del sistema cerrado se habría conservado.", "La reacción destruyó 5 g de materia.", "La balanza está dañada.", "El vinagre se evaporó por completo."],
  "La ley de conservación de la masa se cumple en sistemas cerrados; aquí el gas producido salió del frasco.", "Si la masa «desaparece» en una reacción, busca un gas que escapó.", g)
C("IN", "c-reac", 3, "¿Qué cambio en el experimento del vinagre y el bicarbonato permitiría comprobar la conservación de la masa?", [
  "Hacer la reacción en un recipiente cerrado (por ejemplo, con un globo en la boca del frasco).", "Usar más vinagre.", "Pesar solo el bicarbonato.", "Hacer el experimento más rápido."],
  "En un sistema cerrado el gas no escapa y la masa antes y después debe ser la misma.", HI)

# --- pH
C("UC", "c-sol", 1, "La tabla muestra el pH de algunas sustancias. ¿Cuál es la más ácida?", [
  "Jugo de limón", "Leche", "Agua pura", "Jabón"],
  "Menor pH = más ácida. El limón tiene pH 2.", "Escala de pH: 0-7 ácido (más ácido cuanto más bajo), 7 neutro, 7-14 básico.",
  {"type": "table", "title": "pH de sustancias de la casa", "head": ["Sustancia", "pH"], "rows": [["Jugo de limón", 2], ["Leche", "6,5"], ["Agua pura", 7], ["Jabón", 10], ["Blanqueador", 13]]})
C("EF", "c-sol", 2, "Una persona con acidez estomacal toma una sustancia para aliviarla. Según la tabla de pH (limón 2, leche 6,5, agua 7, jabón 10, blanqueador 13), el antiácido debe ser", [
  "una sustancia ligeramente básica que neutralice el ácido, nunca algo como el blanqueador.", "jugo de limón, porque es ácido.", "blanqueador, porque es el más básico.", "agua, porque tiene pH 7."],
  "Para neutralizar un ácido se usa una base suave y segura para el cuerpo (como el bicarbonato o el hidróxido de magnesio).", "Ácido + base → neutralización. Pero en preguntas de salud, descarta opciones peligrosas aunque «químicamente» encajen.")

# --- Solubilidad gráfica
C("IN", "c-sol", 2, "La tabla muestra cuántos gramos de dos sales se disuelven en 100 g de agua. ¿Cuál afirmación es correcta?", [
  "La solubilidad de la sal X aumenta mucho con la temperatura, mientras que la de Y casi no cambia.", "Ambas sales se disuelven igual a cualquier temperatura.", "La sal Y es más soluble que la X a 80 °C.", "La temperatura disminuye la solubilidad de X."],
  "X pasa de 20 a 110 g; Y de 36 a 38 g.", HT,
  {"type": "table", "title": "Gramos disueltos en 100 g de agua", "head": ["Temperatura (°C)", "Sal X", "Sal Y"], "rows": [[20, 20, 36], [40, 45, 37], [60, 75, 37], [80, 110, 38]]})

# --- Tabla periódica: tendencias
C("UC", "c-atom", 2, "Los elementos litio (Li), sodio (Na) y potasio (K) están en el mismo grupo de la tabla periódica. Esto significa que", [
  "tienen el mismo número de electrones en su último nivel y propiedades químicas parecidas.", "tienen la misma masa atómica.", "tienen el mismo número de protones.", "son gases nobles."],
  "Los elementos de un mismo grupo tienen igual número de electrones de valencia: reaccionan de forma similar.", "Grupo (columna) = misma familia, mismo comportamiento químico. Periodo (fila) = mismo número de niveles.")
C("UC", "c-atom", 2, "Un átomo tiene 11 protones, 12 neutrones y 11 electrones. ¿Cuál es su número de masa?", [
  "23", "11", "12", "34"],
  "Número de masa = protones + neutrones = 11 + 12 = 23.", "Z (número atómico) = protones. A (número de masa) = protones + neutrones. Los electrones no cuentan en la masa.")

# --- Mezclas y separación
C("UC", "c-mat", 2, "Para separar una mezcla de agua, arena y sal, ¿cuál es el orden más adecuado de métodos?", [
  "Filtrar para retirar la arena y luego evaporar el agua para obtener la sal.", "Evaporar y luego filtrar.", "Usar un imán y luego decantar.", "Destilar la arena y filtrar la sal."],
  "La arena no se disuelve: se filtra. La sal sí está disuelta: se recupera evaporando el agua.", "Primero separa lo que NO está disuelto (filtrar, decantar); luego lo disuelto (evaporar, destilar).")

# --- Calor específico
C("IN", "c-termo", 3, "Se calientan 100 g de agua y 100 g de arena con la misma fuente durante 5 minutos. El agua sube 10 °C y la arena 45 °C. ¿Qué explica la diferencia?", [
  "El agua necesita más energía que la arena para aumentar su temperatura (mayor calor específico).", "La arena recibió más calor.", "El agua no absorbe calor.", "La arena tiene más masa."],
  "Recibieron la misma energía y la misma masa; el agua se calienta menos porque tiene mayor calor específico.", "Por eso en la playa la arena quema y el mar está fresco: el agua «guarda» mejor el calor.")

# --- Presión en líquidos
g = svg(300, 200, path("M40 20 L40 180 L260 180 L260 20", "#dfe7fb") + circle(100, 60, 5, RED, RED) + t(115, 64, "A", anchor="start") + circle(160, 110, 5, RED, RED) + t(175, 114, "B", anchor="start") + circle(220, 160, 5, RED, RED) + t(235, 164, "C", anchor="start"), "Tanque con agua")
C("EF", "c-termo", 2, "En el tanque con agua de la figura, ¿en qué punto es mayor la presión del agua?", [
  "En C, porque es el más profundo.", "En A, porque está más arriba.", "Es igual en los tres puntos.", "En B, porque está en el centro."],
  "La presión en un líquido aumenta con la profundidad: P = ρ·g·h.", "Más profundidad → más agua encima → más presión (por eso duelen los oídos al bucear).", g)

# --- Sonido: medios
C("IN", "c-ondas", 2, "La tabla muestra la velocidad del sonido en distintos materiales. ¿Qué se puede concluir?", [
  "El sonido viaja más rápido en los sólidos y líquidos que en los gases.", "El sonido viaja igual en todos los materiales.", "El sonido no viaja en los sólidos.", "El sonido viaja más rápido en el aire."],
  "Aire 340, agua 1.500, acero 5.900 m/s.", HT,
  {"type": "table", "title": "Velocidad del sonido", "head": ["Material", "Velocidad (m/s)"], "rows": [["Aire", 340], ["Agua", "1.500"], ["Madera", "3.800"], ["Acero", "5.900"]]})

# --- Energías renovables (CTS)
C("PR" if False else "EF", "c-cts", 2, "Un municipio de La Guajira quiere generar electricidad. Por sus condiciones de viento fuerte y constante y mucho sol, la opción más adecuada es", [
  "parques eólicos y paneles solares.", "una hidroeléctrica.", "una planta de carbón.", "una planta geotérmica."],
  "La Guajira es una zona seca con mucho viento y radiación solar; no tiene grandes ríos para una hidroeléctrica.", "Elige la fuente de energía según el recurso disponible en el territorio.")

# --- Caída libre con aire
C("EF", "c-din", 2, "Se dejan caer al mismo tiempo, desde la misma altura, una hoja de papel extendida y otra igual hecha una bola. ¿Cuál llega primero y por qué?", [
  "La bola, porque experimenta menos resistencia del aire.", "La hoja extendida, porque es más liviana.", "Llegan al mismo tiempo, porque tienen la misma masa.", "La hoja extendida, porque tiene más superficie."],
  "Tienen la misma masa; la diferencia es la resistencia del aire, que es mayor en la hoja extendida.", "Si la masa es igual y cambia la forma, la diferencia la produce el aire, no el peso.")

# --- Conductores
C("IN", "c-elec", 1, "Un estudiante conecta distintos objetos en un circuito con un bombillo para ver si conducen la electricidad. ¿Qué materiales son conductores según los resultados?", [
  "La cuchara y el clip", "El borrador y la regla", "Todos", "Ninguno"],
  "El bombillo enciende solo con la cuchara (metal) y el clip (metal).", HT,
  {"type": "table", "title": "¿Enciende el bombillo?", "head": ["Objeto", "Material", "Bombillo"], "rows": [["Cuchara", "Metal", "Enciende"], ["Borrador", "Caucho", "No enciende"], ["Clip", "Metal", "Enciende"], ["Regla", "Plástico", "No enciende"]]})

# --- Velocidad de reacción
C("IN", "c-reac", 2, "Se agrega una pastilla efervescente entera y otra triturada a vasos con agua a la misma temperatura. La triturada se disuelve en 30 s y la entera en 90 s. ¿Qué factor explica la diferencia?", [
  "La superficie de contacto.", "La temperatura del agua.", "La cantidad de agua.", "La masa de la pastilla."],
  "Se cambió solo el tamaño de las partículas (más superficie expuesta → reacción más rápida).", HI)
C("IN", "c-reac", 3, "Para estudiar el efecto de la temperatura en la velocidad de disolución de la pastilla efervescente, ¿qué diseño es correcto?", [
  "Pastillas enteras iguales en vasos con la misma cantidad de agua a 10 °C, 25 °C y 50 °C.", "Una pastilla entera en agua fría y una triturada en agua caliente.", "Pastillas en agua caliente con distinta cantidad de agua.", "Una pastilla en agua caliente, repitiendo tres veces."],
  "Solo debe variar la temperatura; forma de la pastilla y cantidad de agua se mantienen.", HI)

# --- Movimiento circular
g = svg(260, 220, circle(130, 110, 80, "none", GRAY, 1.5) + circle(210, 110, 9, BLUE, BLUE) + line(130, 110, 210, 110, GRAY, 1, "4 3") + t(130, 210, "Vista desde arriba"), "Piedra girando con una cuerda")
C("EF", "c-din", 3, "Una piedra gira atada a una cuerda (figura). Si la cuerda se rompe en el punto mostrado, ¿hacia dónde se mueve la piedra (vista desde arriba)?", [
  "En línea recta, tangente al círculo en ese punto.", "Hacia el centro del círculo.", "Alejándose del centro en dirección de la cuerda.", "Siguiendo la curva del círculo."],
  "Sin la fuerza centrípeta de la cuerda, la piedra sigue en línea recta con la velocidad que tenía: tangente a la trayectoria.", "Si desaparece la fuerza hacia el centro, el objeto sale por la tangente (como el barro de una rueda).", g)

# --- Combustión
C("EF", "c-reac", 2, "Una vela encendida se cubre con un vaso de vidrio y después de unos segundos se apaga. ¿Por qué?", [
  "Se consume el oxígeno dentro del vaso, que es necesario para la combustión.", "El vidrio enfría la llama.", "La vela se queda sin cera.", "El vaso produce dióxido de carbono por sí mismo."],
  "La combustión necesita combustible, calor y oxígeno (triángulo del fuego).", "Triángulo del fuego: combustible + oxígeno + calor. Quita uno y el fuego se apaga.")

# --- Efecto invernadero (CTS + gráfica)
C("IN", "c-cts", 3, "La gráfica muestra la concentración de CO₂ en la atmósfera y la temperatura promedio global. Un estudiante concluye que «el CO₂ es la única causa del aumento de temperatura». Esta conclusión", [
  "no se puede sacar solo de la gráfica: muestra que ambas variables aumentan juntas, pero no prueba que sea la única causa.", "es correcta porque ambas aumentan.", "es incorrecta porque la temperatura disminuye.", "es correcta porque el CO₂ es un gas."],
  "Una correlación no demuestra por sí sola una causa única; se necesitan otros estudios.", "Correlación ≠ causalidad. «Única causa» es una conclusión demasiado fuerte para una sola gráfica.",
  {"type": "table", "title": "Datos globales aproximados", "head": ["Año", "CO₂ (ppm)", "Variación de temperatura (°C)"], "rows": [[1960, 317, "0,0"], [1980, 339, "0,3"], [2000, 370, "0,6"], [2020, 414, "1,0"]]})

# --- Vectores
C("UC", "c-din", 2, "Dos personas empujan una caja: una con 40 N hacia el norte y otra con 30 N hacia el este. ¿Cuál es la magnitud de la fuerza resultante?", [
  "50 N", "70 N", "10 N", "35 N"],
  "Las fuerzas son perpendiculares: √(40² + 30²) = 50 N.", "Fuerzas perpendiculares se suman con Pitágoras, no aritméticamente.")

# --- Presión y área
C("EF", "c-din", 2, "¿Por qué es más fácil caminar sobre la arena con zapatos planos que con tacones delgados?", [
  "Con zapatos planos el peso se reparte en un área mayor y la presión es menor.", "Los zapatos planos pesan menos.", "Los tacones aumentan la fricción.", "Con tacones el peso de la persona aumenta."],
  "P = F/A: misma fuerza (peso) sobre más área → menos presión → se hunde menos.", "Presión = fuerza ÷ área. Por eso los cuchillos afilados cortan y los camiones tienen muchas llantas.")

# --- Electrólisis / descomposición
C("UC", "c-reac", 2, "Al descomponer agua con corriente eléctrica se obtiene el doble de volumen de hidrógeno que de oxígeno. Esto se relaciona con que", [
  "la fórmula del agua, H₂O, tiene dos átomos de hidrógeno por cada átomo de oxígeno.", "el hidrógeno es más pesado que el oxígeno.", "el oxígeno se pierde en el aire.", "la corriente produce más hidrógeno que oxígeno de forma aleatoria."],
  "2H₂O → 2H₂ + O₂: relación de volúmenes 2 : 1.", "Los subíndices y coeficientes de la fórmula te dicen las proporciones de lo que se produce.")

# --- Magnetismo / brújula
C("UC", "c-elec", 1, "Una brújula colocada cerca de un cable que lleva corriente cambia de dirección. Esto muestra que", [
  "la corriente eléctrica produce un campo magnético.", "el cable está hecho de imán.", "la brújula está dañada.", "la corriente atrae el vidrio de la brújula."],
  "Experimento de Oersted: toda corriente eléctrica genera un campo magnético a su alrededor.", "Electricidad y magnetismo están conectados: corriente → campo magnético; imán en movimiento → corriente.")

# --- Gráfica de enfriamiento comparativa
C("IN", "c-termo", 3, "Se ponen dos tazas iguales de café caliente: una tapada y otra destapada, y se mide la temperatura cada 5 minutos. ¿Qué conclusión es válida?", [
  "La taza tapada pierde calor más lentamente.", "La taza destapada conserva mejor el calor.", "Ambas se enfrían igual.", "La tapa calienta el café."],
  "A los 20 min: tapada 62 °C, destapada 48 °C.", HT,
  {"type": "table", "title": "Temperatura del café (°C)", "head": ["Minuto", "Tapada", "Destapada"], "rows": [[0, 85, 85], [5, 79, 74], [10, 73, 64], [15, 67, 55], [20, 62, 48]]})
