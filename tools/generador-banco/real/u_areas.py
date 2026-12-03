from base import Q, ctx
HM = "UNAL no permite calculadora: simplifica, factoriza y estima antes de operar. Muchas opciones se descartan por signo o tamaño."
HC = "Ciencias UNAL mezcla química, física y biología con un mismo contexto: identifica primero qué ley o concepto se está pidiendo."
HS = "Sociales UNAL incluye lógica y filosofía: en lógica traduce a símbolos (p, q) y aplica la regla; en historia ubica el siglo antes de elegir."

M = [
 ("La suma del mínimo común múltiplo y el máximo común divisor de 18 y 30 es", "96", ["48", "90", "540"], "mcm(18, 30) = 90 y MCD = 6 → 90 + 6 = 96.", 1),
 ("La expresión log₂ 8 + log₂ 4 − log₂ 2 es igual a", "4", ["10", "5", "3"], "3 + 2 − 1 = 4.", 2),
 ("¿Cuántos números enteros cumplen x² ≤ 10?", "7", ["3", "6", "10"], "x ∈ {−3, −2, −1, 0, 1, 2, 3}: son 7.", 2),
 ("Se tienen billetes de $ 2.000 y $ 5.000; en total son 40 billetes y suman $ 140.000. ¿Cuántos billetes de $ 5.000 hay?", "20", ["15", "25", "28"], "Si todos fueran de 2.000: 80.000; faltan 60.000; cada billete de 5.000 aporta 3.000 más → 20.", 2),
 ("Si f(x) = 2x + 3 y g(x) = x² − 1, entonces f(g(2)) es igual a", "9", ["7", "24", "48"], "g(2) = 3; f(3) = 9.", 2),
 ("La ecuación de la recta que pasa por (0, 3) y es perpendicular a y = 2x − 1 es", "y = −x/2 + 3", ["y = 2x + 3", "y = x/2 + 3", "y = −2x + 3"], "Pendiente perpendicular = −1/2; corte en 3.", 3),
 ("El producto de las soluciones de 2x² − 7x + 3 = 0 es", "3/2", ["7/2", "−3/2", "3"], "Producto de raíces = c/a = 3/2.", 3),
 ("El vértice de la parábola y = −2(x − 1)² + 5 es", "(1, 5), y la parábola abre hacia abajo", ["(−1, 5), y abre hacia arriba", "(1, −5), y abre hacia abajo", "(5, 1), y abre hacia arriba"], "Forma y = a(x − h)² + k: vértice (h, k) = (1, 5); a < 0 abre hacia abajo.", 2),
 ("Una herencia se repartió así: 1/3 a los hijos, 1/4 a los hermanos y el resto, $ 50.000.000, a una fundación. ¿Cuál era el valor total?", "$ 120.000.000", ["$ 100.000.000", "$ 150.000.000", "$ 85.000.000"], "1/3 + 1/4 = 7/12; resto 5/12 = 50 millones → total = 120 millones.", 2),
 ("El área de un triángulo equilátero de lado 6 cm es", "9√3 cm²", ["18 cm²", "36 cm²", "18√3 cm²"], "A = (√3/4)·l² = (√3/4)·36 = 9√3.", 3),
 ("Un cubo contiene exactamente una esfera de radio 5 cm. El volumen del cubo es", "1.000 cm³", ["125 cm³", "500 cm³", "250 cm³"], "El lado del cubo es el diámetro: 10 cm → 10³ = 1.000 cm³.", 2),
 ("¿Cuántas soluciones tiene la ecuación 2 sen x = 1 en el intervalo [0, 2π)?", "2", ["1", "4", "0"], "sen x = 1/2 en x = π/6 y x = 5π/6.", 3),
 ("Una moneda está cargada: la probabilidad de cara es el doble que la de sello. ¿Cuál es la probabilidad de sello?", "1/3", ["1/2", "2/3", "1/4"], "p + 2p = 1 → p = 1/3.", 2),
 ("¿Cuántos subconjuntos de 2 elementos tiene un conjunto de 6 elementos?", "15", ["12", "30", "36"], "C(6, 2) = 6·5/2 = 15.", 2),
 ("Si −2 ≤ x ≤ 3, entonces x² está entre", "0 y 9", ["4 y 9", "−4 y 9", "0 y 4"], "x² es mínimo en x = 0 (vale 0) y máximo en x = 3 (vale 9).", 3),
 ("La distancia entre los puntos (−1, 2) y (5, 10) es", "10", ["14", "8", "√28"], "√(6² + 8²) = √100 = 10.", 1),
 ("Una sustancia se reduce a la tercera parte cada hora. Si al inicio hay 81 g, después de 3 horas quedan", "3 g", ["27 g", "9 g", "1 g"], "81 → 27 → 9 → 3.", 2),
 ("El minutero de un reloj mide 12 cm. ¿Qué distancia recorre su punta en 15 minutos?", "6π cm", ["12π cm", "3π cm", "24π cm"], "15 min = 1/4 de vuelta: (2π·12)/4 = 6π cm.", 2),
 ("En un curso, el promedio de 20 estudiantes es 3,5. Si llega un estudiante nuevo con nota 4,55, el nuevo promedio es", "3,55", ["4,0", "3,6", "3,5"], "(70 + 4,55)/21 = 74,55/21 = 3,55.", 3),
 ("Si m es entero negativo y n entero positivo, ¿cuál expresión es siempre positiva?", "n − m", ["m − n", "m·n", "m + n"], "n − m = n + |m| > 0. Las demás pueden ser negativas.", 2),
]
for i, (q, r, o, e, n) in enumerate(M):
    Q(f"u-{41+i:03d}", "MA", "u-mat", n, q, [r] + o, e, HM)

Cq = [
 ("El número de oxidación del hidrógeno en el agua (H₂O) es", "+1", ["−1", "0", "+2"], "El oxígeno tiene −2 y la molécula es neutra: 2(+1) + (−2) = 0.", 1),
 ("En una reacción redox, el agente oxidante es la sustancia que", "gana electrones y se reduce.", ["pierde electrones y se oxida.", "no cambia su número de oxidación.", "siempre es un metal."], "El oxidante oxida a otro tomando sus electrones; él se reduce.", 2),
 ("¿Cuál de los siguientes compuestos tiene enlaces con mayor carácter iónico?", "NaCl", ["CH₄", "H₂O", "CO₂"], "Mayor diferencia de electronegatividad (metal + no metal) → mayor carácter iónico.", 2),
 ("¿Cuántos moles hay en 36 g de agua? (H = 1, O = 16)", "2", ["18", "1", "36"], "Masa molar = 18 g/mol; 36/18 = 2 mol.", 1),
 ("Un elemento de la tabla periódica con configuración que termina en 3s¹ pertenece al grupo de los", "metales alcalinos.", ["halógenos.", "gases nobles.", "metales de transición."], "Un electrón en el último nivel s → grupo 1, alcalinos (sodio).", 2),
 ("En un mismo periodo de la tabla periódica, de izquierda a derecha, el radio atómico", "disminuye.", ["aumenta.", "no cambia.", "se duplica."], "Más protones en el mismo nivel atraen más a los electrones: el átomo se contrae.", 2),
 ("Una solución tiene pH = 3. Se puede afirmar que es", "ácida.", ["básica.", "neutra.", "un gas."], "pH < 7: ácida.", 1),
 ("Si la velocidad de un cuerpo se triplica, su energía cinética", "se multiplica por 9.", ["se triplica.", "se multiplica por 6.", "no cambia."], "Ec = ½mv²: (3v)² = 9v².", 2),
 ("Un cuerpo de 2 kg cae libremente desde 20 m (g = 10 m/s²). Su velocidad al llegar al suelo es", "20 m/s", ["10 m/s", "40 m/s", "200 m/s"], "v = √(2gh) = √400 = 20 m/s.", 2),
 ("La aceleración de la gravedad en la superficie de un planeta depende de", "su masa y su radio.", ["solo su temperatura.", "su distancia al Sol.", "la masa del objeto que cae."], "g = GM/r²: depende de la masa y el radio del planeta.", 3),
 ("El impulso que recibe una pelota es igual a", "el cambio de su cantidad de movimiento.", ["su energía cinética.", "su masa por su aceleración.", "su peso."], "I = F·Δt = Δp.", 2),
 ("Un satélite en órbita circular con rapidez constante", "tiene aceleración dirigida hacia el centro de la órbita.", ["no tiene aceleración.", "tiene aceleración en la dirección de su movimiento.", "no está sometido a ninguna fuerza."], "Cambia la dirección de la velocidad: aceleración centrípeta.", 3),
 ("La fijación del nitrógeno atmosférico en el suelo la realizan principalmente", "bacterias.", ["hongos.", "plantas sin ayuda.", "insectos."], "Bacterias como Rhizobium convierten N₂ en compuestos aprovechables.", 2),
 ("La malaria es causada por un", "protozoo (Plasmodium) transmitido por mosquitos.", ["virus transmitido por el aire.", "hongo presente en el agua.", "bacteria del suelo."], "El agente es Plasmodium; el vector es el mosquito Anopheles.", 2),
 ("En el ciclo lítico de un virus, a diferencia del lisogénico,", "la célula huésped se destruye al liberar los nuevos virus.", ["el material viral se integra y permanece latente.", "el virus no se reproduce.", "la célula se divide normalmente."], "Lítico = lisis (ruptura) de la célula.", 3),
 ("Los organismos quimioautótrofos obtienen energía de", "reacciones químicas con sustancias inorgánicas.", ["la luz solar.", "comer otros organismos.", "la descomposición de cadáveres."], "Producen su alimento sin luz, oxidando compuestos inorgánicos.", 3),
 ("En las plantas con flor, la unión del gameto masculino con el femenino se llama", "fecundación.", ["polinización.", "germinación.", "fotosíntesis."], "La polinización transporta el polen; la fecundación es la unión de gametos.", 1),
 ("Las grasas que no se usan como energía se almacenan principalmente en", "el tejido adiposo.", ["los huesos.", "la sangre.", "las neuronas."], "El tejido adiposo es la reserva energética de grasas.", 1),
 ("Cuando el aire húmedo se enfría y el vapor se condensa, el proceso", "libera calor al entorno.", ["absorbe calor del entorno.", "no implica intercambio de calor.", "aumenta la cantidad de vapor."], "La condensación es exotérmica: libera el calor latente.", 3),
 ("Una persona en el ecuador gira con la Tierra (radio ≈ 6.400 km) una vez cada 24 h. Su rapidez aproximada es", "1.670 km/h", ["267 km/h", "40.000 km/h", "6.400 km/h"], "2π·6.400/24 ≈ 40.200/24 ≈ 1.675 km/h.", 3),
]
for i, (q, r, o, e, n) in enumerate(Cq):
    Q(f"u-{61+i:03d}", "CN", "u-cie", n, q, [r] + o, e, HC)

S = [
 ("«Si estudio, apruebo. No aprobé. Luego, no estudié.» Este razonamiento corresponde a la regla", "modus tollens.", ["modus ponens.", "silogismo disyuntivo.", "falacia de afirmar el consecuente."], "p → q, ¬q ⊢ ¬p es modus tollens.", 2),
 ("La negación de «Todos los estudiantes leyeron el libro» es", "Algunos estudiantes no leyeron el libro.", ["Ningún estudiante leyó el libro.", "Todos los estudiantes no leyeron el libro.", "Algunos estudiantes leyeron el libro."], "La negación de «todos son» es «alguno no es».", 2),
 ("La negación de «Algunas personas no son amables» es", "Todas las personas son amables.", ["Ninguna persona es amable.", "Algunas personas son amables.", "Todas las personas no son amables."], "La negación de «algún no es» es «todos son».", 3),
 ("«Si llueve, la calle se moja. La calle está mojada. Luego, llovió.» Este razonamiento es", "inválido, porque la calle pudo mojarse por otra causa (afirmación del consecuente).", ["válido por modus ponens.", "válido por modus tollens.", "válido porque la conclusión es verdadera."], "Afirmar el consecuente no garantiza el antecedente.", 3),
 ("El filósofo griego que sistematizó por primera vez la lógica fue", "Aristóteles.", ["Platón.", "Heráclito.", "Descartes."], "Aristóteles escribió el Órganon y formuló el silogismo.", 1),
 ("El empirismo sostiene que el conocimiento proviene principalmente de", "la experiencia sensible.", ["la razón pura sin experiencia.", "la revelación divina.", "la tradición."], "Empirismo (Locke, Hume): la experiencia es la fuente del conocimiento.", 1),
 ("El lema ilustrado «Sapere aude» (atrévete a pensar por ti mismo) se asocia con", "Immanuel Kant.", ["Sócrates.", "Tomás de Aquino.", "Karl Marx."], "Kant lo usó en «¿Qué es la Ilustración?» (1784).", 2),
 ("La primera provincia de la Nueva Granada que declaró la independencia absoluta de España fue", "Cartagena (1811).", ["Santa Fe (1810).", "Popayán (1819).", "Tunja (1813)."], "Cartagena declaró la independencia absoluta el 11 de noviembre de 1811.", 3),
 ("La insurrección de los Comuneros (1781) tuvo como causa principal", "el aumento de impuestos ordenado por la Corona.", ["la abolición de la esclavitud.", "una disputa religiosa.", "la invasión de Inglaterra."], "Las reformas fiscales borbónicas aumentaron tributos como la alcabala.", 2),
 ("La principal actividad económica de la Nueva Granada durante la Colonia fue", "la minería de oro.", ["la industria textil mecanizada.", "la exportación de petróleo.", "el turismo."], "El oro fue el principal producto de exportación colonial.", 2),
 ("El emperador romano que convirtió el cristianismo en religión oficial del Imperio fue", "Teodosio I.", ["Nerón.", "Julio César.", "Augusto."], "Teodosio lo oficializó con el Edicto de Tesalónica (380). Constantino lo había legalizado antes (313).", 3),
 ("La escritura cuneiforme y la rueda se atribuyen a los", "sumerios.", ["egipcios.", "griegos.", "mayas."], "Mesopotamia (Sumeria), hacia el 3500 a. C.", 2),
 ("Los vientos alisios soplan", "desde los trópicos hacia la zona ecuatorial.", ["desde los polos hacia el ecuador, solo en invierno.", "de la tierra al mar únicamente de noche.", "en dirección norte-sur en todo el planeta."], "Los alisios van de las altas presiones subtropicales a las bajas presiones ecuatoriales.", 3),
 ("La hora oficial de un país depende principalmente de", "su ubicación en longitud (husos horarios).", ["su latitud.", "su altitud.", "su número de habitantes."], "Cada 15° de longitud corresponde a una hora de diferencia.", 2),
 ("Ordenadas de norte a sur, las siguientes ciudades colombianas son", "Santa Marta, Bucaramanga, Bogotá, Pasto.", ["Pasto, Bogotá, Bucaramanga, Santa Marta.", "Bogotá, Santa Marta, Pasto, Bucaramanga.", "Bucaramanga, Santa Marta, Pasto, Bogotá."], "Santa Marta (Caribe) → Bucaramanga → Bogotá → Pasto (sur).", 2),
 ("Un tratado de libre comercio busca principalmente", "reducir o eliminar aranceles entre los países firmantes.", ["prohibir las importaciones.", "unificar la moneda de los países.", "eliminar las fronteras políticas."], "TLC = eliminar barreras arancelarias al comercio.", 1),
 ("Un país obtiene más divisas cuando", "sus exportaciones superan a sus importaciones.", ["importa más de lo que exporta.", "cierra su comercio exterior.", "imprime más billetes."], "La balanza comercial positiva ingresa divisas.", 2),
 ("En la relación entre idea y predicable, «tiene tres lados» respecto a «triángulo» es", "un propio (característica que siempre lo acompaña).", ["un accidente.", "un género.", "una especie."], "Tener tres lados es una propiedad necesaria del triángulo (propio). «Dibujado en papel» sería accidente.", 3),
 ("Los reinos helenísticos surgieron tras la muerte de", "Alejandro Magno.", ["Julio César.", "Pericles.", "Carlomagno."], "Sus generales dividieron el imperio en reinos (Ptolemaico, Seléucida, Antigónida).", 2),
 ("Que la conquista de América aparezca en algunos textos escolares como una «epopeya» muestra que", "la historia también se construye desde la perspectiva de quien la narra.", ["los hechos históricos no ocurrieron.", "solo existe una versión válida de la historia.", "la memoria colectiva nunca cambia."], "Llamarla epopeya exalta a los conquistadores e invisibiliza a los pueblos indígenas: es una perspectiva.", 3),
]
for i, (q, r, o, e, n) in enumerate(S):
    Q(f"u-{81+i:03d}", "CS", "u-soc", n, q, [r] + o, e, HS)
