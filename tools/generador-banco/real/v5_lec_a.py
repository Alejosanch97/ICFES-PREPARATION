"""Lectura Crítica v5 (A): textos literarios. Los de autores clásicos son de dominio público."""
from lechelp import text, qs

x = text("l5-quijote", "Don Quijote de la Mancha (fragmento)", "literario", """
En un lugar de la Mancha, de cuyo nombre no quiero acordarme, no ha mucho tiempo que vivía un hidalgo de los de lanza en astillero, adarga antigua, rocín flaco y galgo corredor. Una olla de algo más vaca que carnero, salpicón las más noches, duelos y quebrantos los sábados, lentejas los viernes, algún palomino de añadidura los domingos, consumían las tres partes de su hacienda.

Frisaba la edad de nuestro hidalgo con los cincuenta años; era de complexión recia, seco de carnes, enjuto de rostro, gran madrugador y amigo de la caza.

En resolución, él se enfrascó tanto en su lectura, que se le pasaban las noches leyendo de claro en claro, y los días de turbio en turbio; y así, del poco dormir y del mucho leer, se le secó el celebro de manera que vino a perder el juicio.
""", genero="Miguel de Cervantes, 1605 (dominio público)")
qs(x, [
 ("A1", "l-local", 1, "Según el primer párrafo, ¿en qué gastaba el hidalgo la mayor parte de su dinero?", ["En la comida.", "En comprar libros.", "En sus caballos y perros.", "En la caza."], "El texto dice que la olla, el salpicón, las lentejas y demás comidas «consumían las tres partes de su hacienda»."),
 ("A1", "l-local", 2, "La expresión «frisaba la edad de nuestro hidalgo con los cincuenta años» significa que", ["tenía cerca de cincuenta años.", "tenía exactamente cincuenta años.", "aparentaba menos edad.", "había muerto a los cincuenta años."], "«Frisar» significa acercarse: rondaba los cincuenta."),
 ("A2", "l-literario", 2, "¿Qué relación de causa y efecto establece el último párrafo?", ["Leer mucho y dormir poco hizo que el hidalgo perdiera el juicio.", "Perder el juicio lo llevó a leer mucho.", "La caza le quitaba el sueño.", "Comer poco lo volvió loco."], "«Del poco dormir y del mucho leer, se le secó el celebro»: la lectura excesiva es la causa."),
 ("A2", "l-voces", 2, "La frase «de cuyo nombre no quiero acordarme» muestra que el narrador", ["decide qué información da al lector y lo hace de manera deliberada.", "olvidó el nombre del lugar por accidente.", "es el propio don Quijote.", "no conoce la región de la Mancha."], "«No quiero acordarme» indica una decisión del narrador, no un olvido: es un narrador que juega con el lector."),
 ("A3", "l-literario", 3, "La descripción «rocín flaco», «adarga antigua» y comidas sencillas presenta al hidalgo como un hombre", ["de pocos recursos, que conserva objetos de otra época.", "muy rico y poderoso.", "joven y aventurero.", "dedicado al comercio."], "Los objetos viejos y la dieta humilde muestran una nobleza empobrecida y anclada en el pasado."),
])

x = text("l5-golondrinas", "Rima LIII", "literario", """
Volverán las oscuras golondrinas
en tu balcón sus nidos a colgar,
y otra vez con el ala a sus cristales
jugando llamarán.

Pero aquellas que el vuelo refrenaban
tu hermosura y mi dicha a contemplar,
aquellas que aprendieron nuestros nombres...
ésas... ¡no volverán!
""", genero="Gustavo Adolfo Bécquer, 1871 (dominio público)")
qs(x, [
 ("A2", "l-literario", 2, "¿Qué contraste plantea el poema entre la primera y la segunda estrofa?", ["Lo que se repite en la naturaleza frente a un momento de amor que no regresará.", "El invierno frente al verano.", "Las golondrinas oscuras frente a las blancas.", "La ciudad frente al campo."], "La primera estrofa afirma que las golondrinas volverán; la segunda, introducida por «Pero», dice que las que fueron testigos del amor no volverán."),
 ("A2", "l-conect", 2, "La palabra «Pero» al inicio de la segunda estrofa", ["introduce una oposición a lo afirmado en la primera estrofa.", "agrega un ejemplo de la primera estrofa.", "expresa la causa de que vuelvan las golondrinas.", "concluye que el amor volverá."], "«Pero» marca contraste: las golondrinas volverán, pero no esas."),
 ("A3", "l-literario", 3, "En el poema, las golondrinas que «aprendieron nuestros nombres» simbolizan", ["los momentos compartidos por los enamorados, que ya pasaron.", "aves domesticadas por la pareja.", "a los vecinos del balcón.", "la llegada de la primavera."], "Las golondrinas personificadas representan el tiempo feliz del amor, irrepetible."),
 ("A3", "l-voces", 2, "¿A quién se dirige la voz poética?", ["A la persona amada, a quien habla de «tu balcón» y «tu hermosura».", "A las golondrinas.", "A los lectores en general.", "A sí mismo, sin interlocutor."], "El uso de «tu» muestra que habla a la persona amada."),
])

x = text("l5-sorjuana", "Redondillas (fragmento)", "literario", """
Hombres necios que acusáis
a la mujer sin razón,
sin ver que sois la ocasión
de lo mismo que culpáis:

si con ansia sin igual
solicitáis su desdén,
¿por qué queréis que obren bien
si las incitáis al mal?

[…]

¿O cuál es más de culpar,
aunque cualquiera mal haga:
la que peca por la paga,
o el que paga por pecar?
""", genero="Sor Juana Inés de la Cruz, siglo XVII (dominio público)")
qs(x, [
 ("A3", "l-literario", 2, "¿Cuál es la crítica principal del poema?", ["Los hombres culpan a las mujeres de conductas que ellos mismos provocan.", "Las mujeres son las únicas culpables del mal.", "Los hombres deben pagar más impuestos.", "La sociedad debe prohibir el amor."], "La voz poética señala la doble moral masculina: acusan de lo que ellos causan."),
 ("A2", "l-literario", 3, "En la última estrofa, el juego de palabras «la que peca por la paga, o el que paga por pecar» sirve para", ["mostrar que quien paga por el pecado es al menos tan culpable como quien lo comete.", "afirmar que la mujer es la única culpable.", "explicar cómo se pagaban los salarios en la Colonia.", "elogiar a los hombres generosos."], "La inversión de las palabras (quiasmo) iguala o incluso invierte la culpa."),
 ("A3", "l-intertext", 3, "¿En cuál de los siguientes debates actuales podría citarse este poema?", ["Un debate sobre la doble moral y la desigualdad de género.", "Un debate sobre la contaminación de los ríos.", "Un debate sobre el precio de los libros.", "Un debate sobre la reforma tributaria."], "El poema cuestiona que se juzgue distinto a hombres y mujeres por la misma conducta."),
 ("A1", "l-voces", 2, "¿A quién se dirige directamente la voz del poema?", ["A los «hombres necios».", "A las mujeres.", "A Dios.", "A un juez."], "El primer verso es un vocativo: «Hombres necios que acusáis»."),
])

x = text("l5-rosa", "Cultivo una rosa blanca", "literario", """
Cultivo una rosa blanca
en julio como en enero,
para el amigo sincero
que me da su mano franca.

Y para el cruel que me arranca
el corazón con que vivo,
cardo ni ortiga cultivo:
cultivo la rosa blanca.
""", genero="José Martí, Versos sencillos, 1891 (dominio público)")
qs(x, [
 ("A2", "l-literario", 2, "¿Qué actitud expresa la voz poética frente a quien le hace daño?", ["Responde con la misma bondad que da al amigo.", "Busca venganza.", "Se aleja y no vuelve a hablarle.", "Le responde con cardos y ortigas."], "Para el cruel tampoco cultiva cardo ni ortiga: cultiva la misma rosa blanca."),
 ("A3", "l-literario", 2, "En el poema, el cardo y la ortiga representan", ["el rencor o la respuesta agresiva.", "las plantas que más le gustan.", "la amistad sincera.", "el paso de las estaciones."], "Son plantas que pinchan o irritan: simbolizan devolver el daño."),
 ("A2", "l-local", 1, "La expresión «en julio como en enero» indica que la voz poética cultiva la rosa", ["siempre, en todo momento.", "solo en verano.", "solo en invierno.", "dos veces al año."], "Nombrar meses opuestos del año significa «todo el tiempo»."),
 ("A3", "l-estruct", 2, "¿Cuál de los siguientes títulos alternativos resume mejor el sentido del poema?", ["La bondad sin condiciones.", "El jardín de julio.", "La venganza del poeta.", "Plantas de Cuba."], "El poema trata de ofrecer lo mismo al amigo y al enemigo: bondad incondicional."),
])

x = text("l5-fatal", "Lo fatal", "literario", """
Dichoso el árbol, que es apenas sensitivo,
y más la piedra dura porque esa ya no siente,
pues no hay dolor más grande que el dolor de ser vivo,
ni mayor pesadumbre que la vida consciente.

Ser, y no saber nada, y ser sin rumbo cierto,
y el temor de haber sido y un futuro terror...
Y el espanto seguro de estar mañana muerto,
y sufrir por la vida y por la sombra y por

lo que no conocemos y apenas sospechamos,
y la carne que tienta con sus frescos racimos,
y la tumba que aguarda con sus fúnebres ramos,
¡y no saber adónde vamos,
ni de dónde venimos!...
""", genero="Rubén Darío, 1905 (dominio público)")
qs(x, [
 ("A2", "l-literario", 2, "¿Por qué la voz poética considera «dichosos» al árbol y a la piedra?", ["Porque no tienen conciencia y, por eso, no sufren por su existencia.", "Porque viven más años que los humanos.", "Porque son más fuertes que los humanos.", "Porque no necesitan alimento."], "El texto dice que el mayor dolor es «la vida consciente»; árbol y piedra sienten poco o nada."),
 ("A3", "l-literario", 3, "¿Cuál es el tema central del poema?", ["La angustia del ser humano ante la conciencia de la muerte y la incertidumbre de su existencia.", "La belleza de la naturaleza.", "El amor no correspondido.", "La alegría de vivir sin preocupaciones."], "Las preguntas finales («adónde vamos, de dónde venimos») y el «espanto de estar mañana muerto» expresan angustia existencial."),
 ("A2", "l-literario", 3, "La repetición de la conjunción «y» al comienzo de muchos versos produce un efecto de", ["acumulación de angustias que se suman sin pausa.", "calma y orden.", "humor e ironía.", "diálogo entre dos personajes."], "La enumeración encadenada (polisíndeton) transmite agobio creciente."),
 ("A3", "l-intertext", 3, "Las preguntas «¿adónde vamos? ¿de dónde venimos?» se relacionan con preguntas propias de", ["la filosofía sobre el sentido de la existencia.", "la economía sobre el precio de los productos.", "la física sobre la velocidad.", "la geografía sobre las rutas de viaje."], "Son preguntas existenciales clásicas de la filosofía."),
])

x = text("l5-zorra", "La zorra y las uvas", "literario", """
Una zorra hambrienta vio unos racimos de uvas maduras colgando de una parra alta. Saltó una vez, y otra, y otra más, pero no logró alcanzarlos. Cansada, se sentó a mirar las uvas un largo rato. Al fin se levantó, se sacudió el polvo y, mientras se alejaba, dijo en voz alta para que la oyeran los pájaros: «Bah, de todos modos están verdes. No me gustan las uvas ácidas».

Moraleja: algunos desprecian lo que no pueden conseguir.
""", genero="Fábula tradicional atribuida a Esopo (versión libre)")
qs(x, [
 ("A2", "l-literario", 1, "¿Por qué la zorra dice que las uvas están verdes?", ["Para disimular que no pudo alcanzarlas.", "Porque realmente estaban verdes.", "Porque los pájaros se lo dijeron.", "Porque no tenía hambre."], "Al inicio se dice que las uvas estaban «maduras»: la zorra se justifica ante su fracaso."),
 ("A3", "l-literario", 2, "¿Cuál de las siguientes situaciones ilustra mejor la moraleja?", ["Un estudiante que no aprobó el examen de admisión dice que esa universidad nunca le interesó.", "Una persona que estudia mucho y aprueba un examen.", "Un niño que comparte sus dulces.", "Una atleta que entrena para ganar una carrera."], "Despreciar lo que no se logra para no reconocer el fracaso."),
 ("A2", "l-voces", 2, "El detalle «dijo en voz alta para que la oyeran los pájaros» sugiere que la zorra", ["quería quedar bien ante los demás.", "estaba enojada con los pájaros.", "quería pedir ayuda.", "hablaba sola por costumbre."], "Habla para que otros la oigan: le importa su imagen."),
 ("A1", "l-estruct", 1, "¿Qué función cumple la última oración del texto?", ["Presenta la enseñanza que deja la historia.", "Describe el lugar donde ocurre la historia.", "Introduce un nuevo personaje.", "Narra lo que pasó después."], "La moraleja es la conclusión enseñanza propia de la fábula."),
])

x = text("l5-examen", "El último examen", "literario", """
Camila llegó al colegio a las seis y media, con dos lápices número 2 y un borrador nuevo que su abuela le había comprado en la papelería de la esquina. «Para que no se te borre la suerte», le había dicho, y Camila se había reído.

En el salón, el silencio pesaba como una cobija mojada. El profesor de matemáticas repartió los cuadernillos boca abajo y escribió la hora en el tablero. Cuando dio la señal, Camila leyó la primera pregunta tres veces sin entender nada. Sintió que el corazón le golpeaba la garganta.

Entonces recordó a su abuela, que no había terminado la primaria y que hacía cuentas de memoria en la tienda más rápido que cualquier calculadora. «Primero mira qué te piden, mija; después haces la cuenta». Camila respiró, subrayó la pregunta y volvió a empezar.

A la salida, no sabía si le había ido bien. Pero en el bolsillo, el borrador nuevo seguía casi intacto.
""")
qs(x, [
 ("A2", "l-literario", 2, "La comparación «el silencio pesaba como una cobija mojada» transmite", ["la tensión y la incomodidad que se sentía en el salón.", "que estaba haciendo frío.", "que los estudiantes tenían sueño.", "que el salón estaba sucio."], "Una cobija mojada es pesada y molesta: el silencio era opresivo."),
 ("A2", "l-literario", 3, "¿Qué papel cumple el recuerdo de la abuela en el momento del examen?", ["Le da a Camila una estrategia y la calma para seguir.", "La distrae del examen.", "Le recuerda que debe comprar útiles.", "La hace sentir culpable."], "El consejo «primero mira qué te piden» la ayuda a empezar de nuevo."),
 ("A3", "l-literario", 3, "El final, con el borrador «casi intacto», sugiere que Camila", ["respondió con seguridad, sin necesidad de borrar mucho.", "no respondió ninguna pregunta.", "perdió el borrador.", "copió las respuestas."], "Usar poco el borrador indica que no dudó ni corrigió mucho: le fue mejor de lo que creía."),
 ("A1", "l-voces", 1, "¿Quién narra la historia?", ["Un narrador en tercera persona que conoce lo que piensa y siente Camila.", "Camila, en primera persona.", "La abuela.", "El profesor de matemáticas."], "Se usa «Camila llegó», «sintió»: tercera persona con acceso a sus emociones."),
])

x = text("l5-entrevista", "La entrevista (escena teatral)", "literario", """
(Oficina pequeña. LUCÍA, 17 años, está sentada frente a DON ERNESTO, dueño de una panadería.)

DON ERNESTO.— ¿Y por qué quiere trabajar aquí, señorita?
LUCÍA.— Porque necesito el dinero para la universidad. (Pausa.) Y porque me gusta madrugar.
DON ERNESTO.— (Riendo.) Nadie dice que le gusta madrugar.
LUCÍA.— Yo sí. A las cuatro de la mañana la ciudad todavía no ha decidido cómo va a ser el día.
DON ERNESTO.— (La mira en silencio. Se levanta, toma un delantal y se lo extiende.) Mañana a las cuatro. Si llega a las cuatro y cinco, ya se decidió el día.
LUCÍA.— (Tomando el delantal.) Entonces llegaré a las tres y media.
""")
qs(x, [
 ("A2", "l-literario", 2, "¿Qué función cumplen los textos entre paréntesis?", ["Indican acciones, gestos y el lugar de la escena (acotaciones).", "Son lo que dicen los personajes en voz baja.", "Son comentarios del público.", "Explican el significado de las palabras."], "En el teatro, las acotaciones orientan la puesta en escena."),
 ("A2", "l-literario", 3, "¿Qué lleva a don Ernesto a contratar a Lucía?", ["Su respuesta original y su actitud muestran compromiso.", "Que necesita el dinero.", "Que es su sobrina.", "Que tiene experiencia en panaderías."], "Él se ríe, luego la mira en silencio impresionado por su frase sobre la ciudad, y le da el delantal."),
 ("A3", "l-literario", 3, "La frase «Si llega a las cuatro y cinco, ya se decidió el día» significa que", ["la puntualidad es una condición indispensable del trabajo.", "a las cuatro y cinco ya está de día.", "Lucía puede escoger su horario.", "don Ernesto cierra la panadería a esa hora."], "Retoma la metáfora de Lucía para advertir que llegar tarde no se acepta."),
 ("A1", "l-voces", 2, "¿Cuál es el tono de la conversación?", ["Amable y con algo de humor.", "Agresivo y tenso.", "Triste y melancólico.", "Indiferente y frío."], "Hay risas, ingenio y una respuesta final simpática de Lucía."),
])

x = text("l5-guapi", "La maestra que llegó en lancha", "literario", """
La maestra llegó a Guapi un martes de lluvia, con una maleta de cartón y una caja de libros envuelta en plástico. Los niños la vieron bajar de la lancha y apostaron cuánto iba a durar: nadie había aguantado más de un año en la escuela del río.

Los primeros meses fueron difíciles. El techo goteaba sobre los pupitres y en temporada de pesca la mitad del salón se iba con sus padres. La maestra no se quejó. Empezó a dar clase en el muelle, donde los niños esperaban las canoas, y escribió las tablas de multiplicar con tiza en las tablas del embarcadero.

Al tercer año, los mismos niños que habían apostado le construyeron una biblioteca con madera que el río dejaba en la orilla. Le pusieron un letrero torcido: «Aquí se presta todo menos la maestra».
""")
qs(x, [
 ("A2", "l-literario", 2, "¿Qué estrategia usó la maestra frente a la ausencia de los niños en temporada de pesca?", ["Llevar la clase al lugar donde ellos estaban: el muelle.", "Castigar a quienes faltaban.", "Cerrar la escuela durante la pesca.", "Pedir a los padres que no pescaran."], "Dio clase en el muelle y escribió las tablas en el embarcadero."),
 ("A2", "l-literario", 3, "El cambio de actitud de los niños se evidencia en que", ["pasaron de apostar cuánto duraría a construirle una biblioteca.", "siguieron yendo a pescar.", "pidieron otra maestra.", "dejaron de leer."], "El contraste entre el inicio (apuesta) y el final (biblioteca) muestra el cambio."),
 ("A3", "l-literario", 3, "El letrero «Aquí se presta todo menos la maestra» expresa", ["el cariño de los niños y su deseo de que ella no se vaya.", "que la biblioteca no presta libros.", "una queja contra la maestra.", "que la maestra trabaja en otra escuela."], "Con humor, los niños dicen que ella no se va de allí: la valoran."),
 ("A1", "l-local", 2, "En el segundo párrafo hay un juego de palabras entre", ["«tablas» de multiplicar y «tablas» de madera del embarcadero.", "«río» y «reír».", "«lancha» y «mancha».", "«techo» y «hecho»."], "La misma palabra «tablas» con dos significados distintos."),
 ("A3", "l-intertext", 3, "Este relato podría usarse para iniciar una discusión sobre", ["los retos de la educación rural y el compromiso docente.", "la pesca industrial en el Pacífico.", "la construcción de puertos.", "la contaminación de los mares."], "El tema es la escuela en una zona rural apartada y la labor de la maestra."),
])

x = text("l5-mercado", "Crónica: el mercado despierta", "literario", """
A las cuatro de la mañana, la plaza de mercado todavía huele a noche. Los bultos de papa se descargan de los camiones como si fueran soldados cansados; las bananas llegan amarillas de sueño y las rosas, envueltas en papel periódico, parecen recién salidas de una conversación secreta.

Doña Marlén abre su puesto de frutas desde hace treinta y dos años. Conoce a sus clientes por lo que compran: «Usted es la del mango biche con sal», le dice a una enfermera que sale del turno. Dice que el mercado es como un reloj: si un día no llega el señor de los aguacates, sabe que algo pasó en la carretera.

Cuando el sol entra por las tejas rotas, la plaza ya grita precios, nombres y chistes. Nadie diría que dos horas antes todo era silencio.
""")
qs(x, [
 ("A2", "l-literario", 2, "¿Qué recurso predomina en el primer párrafo?", ["La personificación de los objetos (bultos «cansados», bananas «con sueño»).", "Los datos estadísticos.", "Las citas de expertos.", "Las preguntas retóricas."], "Atribuye cualidades humanas a cosas para dar vida a la escena."),
 ("A2", "l-local", 2, "Cuando doña Marlén dice que el mercado «es como un reloj», quiere decir que", ["todo ocurre con una rutina tan exacta que cualquier cambio revela un problema.", "en el mercado venden relojes.", "el mercado abre siempre tarde.", "los clientes llegan apurados."], "Si alguien no llega, ella sabe que «algo pasó»: la regularidad es tal que se notan las ausencias."),
 ("A3", "l-estruct", 2, "¿Cómo está organizada la crónica?", ["Sigue el paso del tiempo desde la madrugada hasta que entra el sol.", "Compara dos mercados distintos.", "Presenta un problema y su solución.", "Expone argumentos a favor y en contra."], "Va de las cuatro de la mañana al momento en que la plaza «grita»."),
 ("A3", "l-intencion", 2, "La intención principal del autor es", ["retratar la vida cotidiana del mercado y de quienes trabajan en él.", "convencer de comprar en supermercados.", "denunciar el mal estado de las tejas.", "informar los precios de las frutas."], "Es una crónica descriptiva, centrada en personajes y ambiente."),
])

x = text("l5-poesia", "Rima XXI", "literario", """
¿Qué es poesía?, dices mientras clavas
en mi pupila tu pupila azul.
¿Qué es poesía? ¿Y tú me lo preguntas?
Poesía... eres tú.
""", genero="Gustavo Adolfo Bécquer, 1871 (dominio público)")
qs(x, [
 ("A2", "l-literario", 2, "¿Qué responde la voz poética a la pregunta «¿Qué es poesía?»?", ["Que la persona amada es la poesía misma.", "Que la poesía es un conjunto de reglas.", "Que no sabe qué es la poesía.", "Que la poesía es el color azul."], "El último verso identifica la poesía con la persona que pregunta."),
 ("A3", "l-literario", 3, "La pregunta «¿Y tú me lo preguntas?» expresa", ["sorpresa de que justamente la persona amada pregunte algo que ella misma encarna.", "molestia porque no quiere responder.", "duda sobre el significado de la palabra.", "una pregunta que espera una respuesta científica."], "Es una pregunta retórica: le parece obvio porque la poesía es ella."),
 ("A1", "l-voces", 1, "¿Quién formula la pregunta inicial «¿Qué es poesía?»?", ["La persona amada.", "La voz poética.", "Un profesor.", "Un narrador externo."], "«Dices»: la pregunta la hace el tú del poema."),
])

x = text("l5-bus", "Inventario del bus de las seis", "literario", """
Un señor que duerme abrazado a su maleta.
Una niña que cuenta postes con los dedos.
Un vendedor de dulces que promete «solo por hoy»
y lo promete todos los días.
Una ventana que llora la lluvia de otros barrios.
Y yo, que anoto todo esto
porque si no lo escribo
el bus se lleva también la ciudad.
""")
qs(x, [
 ("A2", "l-literario", 2, "¿Qué estructura tiene el poema?", ["Una enumeración de escenas observadas en el bus que termina con la voz poética.", "Un diálogo entre dos pasajeros.", "Una narración con planteamiento, nudo y desenlace.", "Una lista de instrucciones para usar el bus."], "Es un «inventario»: cada verso añade un elemento hasta llegar al «yo»."),
 ("A3", "l-literario", 3, "Los versos «promete “solo por hoy” / y lo promete todos los días» tienen un tono", ["irónico.", "trágico.", "solemne.", "científico."], "La contradicción entre «solo por hoy» y «todos los días» produce ironía."),
 ("A3", "l-literario", 3, "¿Por qué escribe la voz poética, según los últimos versos?", ["Para conservar lo que ve antes de que se pierda.", "Para entretenerse mientras llega a su casa.", "Para denunciar al vendedor.", "Porque es un trabajo del colegio."], "«Si no lo escribo / el bus se lleva también la ciudad»: escribir es preservar."),
])
