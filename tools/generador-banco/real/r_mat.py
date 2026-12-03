from base import Q, ctx
H_ARG = "En Argumentación: ejecuta tú el procedimiento propuesto y verifica cada paso. La opción correcta da la RAZÓN verdadera, no solo «correcto/incorrecto»."
H_EST = "Antes de calcular, identifica el TOTAL (la base del porcentaje o del promedio). La mitad de los errores viene de usar la base equivocada."
H_GEO = "Divide la figura en piezas conocidas (rectángulos, triángulos, cuartos de círculo) y suma o resta áreas."

Q("rm-001", "AR", "m-est", 2, "Un candidato a la alcaldía quiere estimar su intención de voto. Una encuestadora llama por teléfono fijo a 800 personas de un solo barrio, elegidas al azar en ese barrio. ¿Por qué el resultado podría diferir mucho de la realidad?", [
  "Porque la muestra solo representa a un barrio y a quienes tienen teléfono fijo, no a todo el municipio.", "Porque 800 personas es un número demasiado grande para una encuesta.", "Porque elegir al azar siempre produce errores.", "Porque las encuestas telefónicas no permiten conocer la opinión de las personas."],
  "El problema es de representatividad: la muestra deja por fuera a otros barrios y a quienes no tienen teléfono fijo.",
  "Muestra sesgada = no representa a toda la población. Pregunta: ¿quién quedó por fuera?")
Q("rm-002", "FE", "m-geo", 2, "Una torta rectangular de 60 cm × 20 cm se divide con un corte por la diagonal y luego cada triángulo en dos partes iguales con un corte desde el vértice del ángulo recto hasta la mitad de la diagonal. ¿Cuál es el área de cada uno de los 4 trozos?", [
  "300 cm²", "600 cm²", "150 cm²", "1.200 cm²"],
  "Área total = 60 × 20 = 1.200 cm². Los cuatro trozos tienen igual área (cada mediana divide un triángulo en dos de igual área): 1.200 ÷ 4 = 300 cm².",
  "Si una figura se parte en piezas de igual área, divide el área total entre el número de piezas: no necesitas cada medida.")
Q("rm-003", "AR", "m-rac", 2, "Una empresa envía tres pedidos de 500 kg, 200 kg y 2 toneladas. Un empleado calcula el peso total así: 500 + 200 + 2 = 702 kg. Esta solución es", [
  "incorrecta, porque antes de sumar debe convertir las 2 toneladas a 2.000 kg; el total es 2.700 kg.", "correcta, porque se suman todos los valores dados.", "incorrecta, porque debió convertir todo a toneladas y el total sería 702 t.", "correcta, porque el kilogramo es la unidad más usada."],
  "Solo se suman magnitudes en la misma unidad: 500 + 200 + 2.000 = 2.700 kg.", H_ARG)
Q("rm-004", "FE", "m-geo", 3, "Un pintor divide un lienzo rectangular de 8 m × 5 m en tres regiones: un cuarto de círculo de radio 4 m en una esquina, un triángulo rectángulo de catetos 4 m y 3 m, y el resto. Para hallar el área del resto calcula: 40 − (π·16 ÷ 4) − (4 × 3). ¿Dónde está el error?", [
  "En el área del triángulo: debió dividir 4 × 3 entre 2.", "En el área del lienzo: debió multiplicar 8 × 5 × 2.", "En el cuarto de círculo: debió usar π·4 ÷ 4.", "No hay error: el procedimiento es correcto."],
  "El área del triángulo es (4 × 3)/2 = 6 m². Las demás partes del cálculo están bien.", H_GEO)
Q("rm-005", "IR", "m-est", 1, "En una encuesta sobre intención de voto se obtuvieron estos resultados. ¿Qué porcentaje de los encuestados votaría por el candidato G?", [
  "20 %", "4.500 %", "45 %", "25 %"],
  "Total = 2.000 + 5.000 + 4.500 + 7.000 + 3.500 = 22.500. 4.500 / 22.500 = 0,2 = 20 %.", H_EST,
  g={"type": "table", "title": "Intención de voto", "head": ["Candidato", "Votos"], "rows": [["E", "2.000"], ["F", "5.000"], ["G", "4.500"], ["H", "7.000"], ["I", "3.500"]]})
Q("rm-006", "AR", "m-est", 2, "Con los datos de la tabla de intención de voto (E 2.000, F 5.000, G 4.500, H 7.000, I 3.500), un periodista afirma: «H ganará con mayoría absoluta». La afirmación es", [
  "falsa, porque H tiene 7.000 de 22.500 votos, es decir, menos de la mitad.", "verdadera, porque H es el candidato con más votos.", "verdadera, porque 7.000 es más que la suma de E y F.", "falsa, porque F tiene más votos que H."],
  "Mayoría absoluta = más del 50 %. 7.000/22.500 ≈ 31 %: es mayoría relativa, no absoluta.",
  "Mayoría relativa = el que más tiene. Mayoría absoluta = más de la mitad del total.")
Q("rm-007", "FE", "m-porc", 2, "Una camiseta cuesta $ 60.000 con IVA del 19 % incluido. ¿Cuál es su precio sin IVA, aproximadamente?", [
  "$ 50.420", "$ 48.600", "$ 71.400", "$ 41.000"],
  "Precio con IVA = base × 1,19 → base = 60.000 ÷ 1,19 ≈ 50.420. Restar el 19 % de 60.000 es el error típico.",
  "Quitar un impuesto ya incluido: DIVIDE por el factor (1,19). Nunca restes el 19 % al total.")
Q("rm-008", "IR", "m-lin", 2, "La gráfica muestra el nivel de agua de un tanque durante 5 horas. ¿Entre qué horas el nivel bajó más rápido?", [
  "Entre la hora 3 y la hora 4", "Entre la hora 0 y la hora 1", "Entre la hora 1 y la hora 2", "Entre la hora 4 y la hora 5"],
  "Las caídas son: 0→1: 20; 1→2: 10; 2→3: 0; 3→4: 40; 4→5: 10. La mayor está entre 3 y 4.",
  "«Más rápido» = mayor cambio en el mismo intervalo = la parte más empinada de la gráfica.",
  g={"type": "line", "title": "Nivel del tanque (litros)", "labels": ["0 h", "1 h", "2 h", "3 h", "4 h", "5 h"], "values": [120, 100, 90, 90, 50, 40]})
Q("rm-009", "FE", "m-prob", 2, "En una bolsa hay 4 balotas rojas, 6 azules y 10 blancas. Si se saca una al azar, ¿cuál es la probabilidad de que NO sea blanca?", [
  "1/2", "1/4", "3/10", "2/3"],
  "No blancas = 4 + 6 = 10 de 20 → 10/20 = 1/2.",
  "Probabilidad = casos favorables ÷ casos totales. «NO es» = 1 − P(sí es) cuando es más fácil.")
Q("rm-010", "FE", "m-conteo", 3, "Un restaurante ofrece un menú con 3 sopas, 4 platos fuertes y 2 postres. Un cliente elige una sopa, un plato fuerte y un postre. ¿Cuántos menús diferentes puede armar?", [
  "24", "9", "12", "48"],
  "Principio multiplicativo: 3 × 4 × 2 = 24.",
  "Elecciones independientes que se hacen TODAS: se multiplican. Si se elige una U otra: se suman.")
Q("rm-011", "AR", "m-conteo", 3, "Para formar un comité de 2 personas entre 5 candidatos, Laura dice que hay 20 comités posibles porque 5 × 4 = 20. Su razonamiento es", [
  "incorrecto, porque en un comité el orden no importa y cada pareja la contó dos veces; hay 10 comités.", "correcto, porque hay 5 opciones para el primero y 4 para el segundo.", "incorrecto, porque son 5 + 4 = 9 comités.", "incorrecto, porque son 5 × 5 = 25 comités."],
  "Ana-Beto y Beto-Ana son el mismo comité: 20 ÷ 2 = 10.",
  "¿Importa el orden? Presidente y secretario: sí (permutación). Comité o grupo: no (combinación, divide por las repeticiones).")
Q("rm-012", "IR", "m-est", 2, "La tabla muestra las notas de 20 estudiantes. ¿Cuál es la mediana?", [
  "3,5", "3,0", "4,0", "3,7"],
  "Con 20 datos ordenados, la mediana es el promedio de los datos 10.º y 11.º. Acumulado: 3,0 → 6; 3,5 → 12. Los datos 10 y 11 son 3,5.",
  "Mediana con tabla de frecuencias: haz la columna de ACUMULADA y busca la posición del centro.",
  g={"type": "table", "title": "Notas del examen", "head": ["Nota", "N.º de estudiantes"], "rows": [["3,0", 6], ["3,5", 6], ["4,0", 6], ["4,5", 2]]})
Q("rm-013", "FE", "m-est", 2, "Con la tabla de notas (3,0: 6; 3,5: 6; 4,0: 6; 4,5: 2), ¿cuál es el promedio del grupo?", [
  "3,6", "3,75", "3,5", "4,0"],
  "(3·6 + 3,5·6 + 4·6 + 4,5·2)/20 = (18 + 21 + 24 + 9)/20 = 72/20 = 3,6.",
  "Promedio ponderado: multiplica cada valor por su frecuencia, suma y divide entre el total de datos (no entre el número de filas).",
  g={"type": "table", "title": "Notas del examen", "head": ["Nota", "N.º de estudiantes"], "rows": [["3,0", 6], ["3,5", 6], ["4,0", 6], ["4,5", 2]]})
Q("rm-014", "FE", "m-sem", 2, "Un poste de 6 m proyecta una sombra de 4 m. A la misma hora, un edificio proyecta una sombra de 18 m. ¿Cuál es la altura del edificio?", [
  "27 m", "12 m", "24 m", "16 m"],
  "Triángulos semejantes: 6/4 = h/18 → h = 27 m.",
  "Sombras a la misma hora = triángulos semejantes: altura/sombra es constante.")
Q("rm-015", "FE", "m-trig", 3, "Una rampa debe subir 1 m de altura con un ángulo de inclinación de 30°. ¿Cuál debe ser la longitud de la rampa?", [
  "2 m", "1 m", "√3 m", "0,5 m"],
  "sen 30° = altura / rampa = 1/2 → rampa = 1 ÷ 0,5 = 2 m.",
  "Triángulo 30-60-90: el cateto opuesto a 30° es la MITAD de la hipotenusa.")
Q("rm-016", "IR", "m-lin", 2, "Una empresa de taxis cobra según la tabla. ¿Qué expresión permite calcular el costo C de un recorrido de x km?", [
  "C = 1.500x + 4.000", "C = 4.000x + 1.500", "C = 5.500x", "C = 1.500x"],
  "Cada km adicional suma 1.500 y con 0 km se pagan 4.000 (banderazo): C = 1.500x + 4.000.",
  "Mira cuánto aumenta por cada unidad (pendiente) y cuánto vale en x = 0 (valor inicial).",
  g={"type": "table", "title": "Tarifa", "head": ["Km recorridos", "Costo ($)"], "rows": [[0, "4.000"], [2, "7.000"], [4, "10.000"], [6, "13.000"]]})
Q("rm-017", "AR", "m-lin", 3, "Con la tarifa de taxi C = 1.500x + 4.000, Pedro afirma: «Un viaje de 8 km cuesta el doble que uno de 4 km». La afirmación es", [
  "falsa, porque el banderazo se cobra una sola vez: 8 km cuestan 16.000 y 4 km cuestan 10.000.", "verdadera, porque 8 es el doble de 4.", "verdadera, porque la tarifa es lineal.", "falsa, porque 8 km cuestan el triple."],
  "Una función lineal con valor inicial distinto de 0 NO es proporcional: duplicar x no duplica C.",
  "Lineal ≠ proporcional. Solo es proporcional si la recta pasa por el origen (b = 0).")
Q("rm-018", "FE", "m-porc", 3, "La población de un pueblo era 5.000 habitantes y aumentó 10 % el primer año y 10 % el segundo año. ¿Cuántos habitantes tiene al final?", [
  "6.050", "6.000", "5.500", "6.100"],
  "5.000 × 1,1 × 1,1 = 6.050. Sumar 20 % (6.000) es el error típico: el segundo aumento se calcula sobre 5.500.",
  "Porcentajes sucesivos: multiplica factores. 1,1 × 1,1 = 1,21 → aumento total del 21 %.")
Q("rm-019", "IR", "m-est", 3, "La gráfica muestra el número de libros leídos por estudiantes de grado 11. ¿Cuál afirmación es correcta?", [
  "La mayoría de estudiantes leyó 2 libros o menos.", "El promedio es exactamente 3 libros.", "La moda es 4 libros.", "Ningún estudiante leyó más de 3 libros."],
  "0: 5, 1: 12, 2: 15 → 32 de 50 estudiantes leyeron 2 o menos. Moda = 2 (15 estudiantes).",
  "Moda = la barra más alta (el valor, no la frecuencia). Mayoría = más de la mitad del total.",
  g={"type": "bar", "title": "Libros leídos en el año", "labels": ["0", "1", "2", "3", "4"], "values": [5, 12, 15, 10, 8], "unit": "estudiantes"})
Q("rm-020", "FE", "m-ecu", 2, "En una función de teatro entraron 120 personas y se recaudaron $ 1.560.000. La boleta de adulto cuesta $ 15.000 y la de estudiante $ 10.000. ¿Cuántos adultos entraron?", [
  "72", "48", "60", "104"],
  "Si todos fueran estudiantes: 1.200.000. Sobran 360.000; cada adulto aporta 5.000 más: 360.000 ÷ 5.000 = 72.",
  "Truco «todos son del barato»: la diferencia ÷ (precio caro − precio barato) = cantidad de caros.")
Q("rm-021", "FE", "m-prop", 2, "En un mapa con escala 1 : 200.000, dos pueblos están a 7 cm. ¿Cuál es la distancia real?", [
  "14 km", "1,4 km", "140 km", "28 km"],
  "7 × 200.000 = 1.400.000 cm = 14.000 m = 14 km.",
  "Escala: multiplica y convierte. cm → km: divide por 100.000.")
Q("rm-022", "AR", "m-prop", 2, "Si 4 máquinas empacan un pedido en 9 horas, un supervisor dice que 6 máquinas lo harán en 13,5 horas. El supervisor", [
  "se equivoca: es una relación inversa y 6 máquinas tardan 6 horas.", "acierta, porque 9 × 6 ÷ 4 = 13,5.", "se equivoca: tardan 9 horas porque el pedido es el mismo.", "acierta, porque más máquinas implican más horas."],
  "Más máquinas → menos tiempo (inversa): 4 × 9 = 36 máquinas·hora; 36 ÷ 6 = 6 h.",
  "¿Más con más o más con menos? Si es más con menos, el producto es constante.")
Q("rm-023", "FE", "m-geo", 2, "Una piscina tiene forma de prisma rectangular de 10 m de largo, 4 m de ancho y 1,5 m de profundidad. ¿Cuántos litros de agua caben? (1 m³ = 1.000 L)", [
  "60.000 L", "6.000 L", "60 L", "600.000 L"],
  "V = 10 × 4 × 1,5 = 60 m³ = 60.000 L.",
  "Volumen de prisma = largo × ancho × alto. Luego convierte: 1 m³ = 1.000 litros.")
Q("rm-024", "IR", "m-coord", 2, "Los puntos A(1, 2), B(5, 2) y C(5, 5) son vértices de un triángulo. ¿Cuál es la longitud del lado AC?", [
  "5", "7", "4", "3"],
  "AB = 4 (horizontal) y BC = 3 (vertical). AC es la hipotenusa: √(4² + 3²) = 5.",
  "Distancia entre puntos = Pitágoras con Δx y Δy. El triángulo 3-4-5 aparece muchísimo.")
Q("rm-025", "AR", "m-prob", 3, "Al lanzar dos dados, Camilo dice: «Es igual de probable sacar suma 7 que suma 12». Su afirmación es", [
  "falsa, porque la suma 7 se obtiene de 6 formas y la suma 12 de 1 forma, de 36 posibles.", "verdadera, porque cada suma es un solo resultado.", "verdadera, porque los dados no tienen memoria.", "falsa, porque la suma 12 es más probable."],
  "P(7) = 6/36 = 1/6; P(12) = 1/36. Las sumas centrales son más probables.",
  "Haz la tabla 6 × 6 de los dados: las sumas del centro (7) tienen más casillas.")
Q("rm-026", "FE", "m-fun", 3, "Una pelota se lanza hacia arriba y su altura es h(t) = −5t² + 30t (h en metros, t en segundos). ¿Cuál es la altura máxima?", [
  "45 m", "30 m", "3 m", "90 m"],
  "Vértice en t = −30/(2·−5) = 3 s; h(3) = −45 + 90 = 45 m.",
  "Máximo de una parábola: t = −b/2a y luego reemplaza ese t en la función.")
Q("rm-027", "IR", "m-porc", 2, "En una gráfica circular sobre deportes favoritos de 200 estudiantes, el sector del fútbol mide 144°. ¿Cuántos estudiantes prefieren fútbol?", [
  "80", "144", "72", "40"],
  "144° de 360° = 0,4 → 0,4 × 200 = 80.",
  "Grados → porcentaje: divide entre 360. 90° = 25 %, 180° = 50 %, 36° = 10 %.")
Q("rm-028", "FE", "m-suc", 2, "Con palillos se forman cuadrados en fila: 1 cuadrado usa 4 palillos, 2 cuadrados usan 7, 3 cuadrados usan 10. ¿Cuántos palillos se necesitan para 20 cuadrados?", [
  "61", "80", "60", "63"],
  "Cada cuadrado nuevo agrega 3 palillos: P(n) = 3n + 1 → P(20) = 61.",
  "En patrones: encuentra lo que se agrega cada vez (d) y lo inicial. Verifica con n = 1.")
Q("rm-029", "AR", "m-est", 3, "Dos cursos tienen el mismo promedio en un examen (3,5). En el curso A las notas van de 3,3 a 3,7 y en el B van de 1,0 a 5,0. ¿Cuál afirmación es correcta?", [
  "Las notas del curso A son más homogéneas que las del curso B.", "Los dos cursos tuvieron exactamente el mismo desempeño.", "El curso B tiene mejores estudiantes.", "El curso A tiene un promedio mayor."],
  "Mismo promedio no implica misma dispersión: el rango de A (0,4) es mucho menor que el de B (4,0).",
  "El promedio solo dice el centro. Para comparar grupos mira también la dispersión (rango, desviación).")
Q("rm-030", "FE", "m-rac", 2, "Sara gastó 2/5 de su sueldo en arriendo y 1/3 de lo que le quedó en mercado. Si le sobraron $ 800.000, ¿cuál es su sueldo?", [
  "$ 2.000.000", "$ 1.200.000", "$ 3.000.000", "$ 1.500.000"],
  "Le quedan 3/5; gasta 1/3 de eso (1/5) → sobra 2/5 del sueldo = 800.000 → sueldo = 2.000.000.",
  "«De lo que le quedó»: la segunda fracción se aplica al RESTO, no al total.")
