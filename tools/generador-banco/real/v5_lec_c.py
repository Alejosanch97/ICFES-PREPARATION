"""Lectura Crítica v5 (C): textos informativos, argumentativos y discontinuos."""
from lechelp import text, qs

x = text("l5-bostezo", "¿Por qué bostezamos?", "informativo", """
Bostezamos desde antes de nacer: las ecografías muestran fetos bostezando a las once semanas de gestación. Durante mucho tiempo se creyó que el bostezo servía para aumentar el oxígeno en la sangre, pero los experimentos no lo confirmaron: respirar aire con más oxígeno no reduce la cantidad de bostezos.

Hoy la hipótesis con más apoyo es otra: el bostezo ayudaría a enfriar el cerebro. Al abrir mucho la boca e inhalar profundamente, entra aire más frío y aumenta el flujo de sangre hacia la cabeza. Un estudio encontró que las personas bostezan menos cuando sostienen una compresa fría en la frente.

Queda un misterio: el contagio. Ver, oír o incluso leer sobre un bostezo puede provocarlo. Algunos investigadores lo relacionan con la empatía, porque es más contagioso entre amigos y familiares que entre desconocidos. ¿Bostezó mientras leía este texto? No es el único.
""")
qs(x, [
 ("A2", "l-estruct", 2, "¿Cómo se organiza la información del texto?", ["Presenta una hipótesis descartada, luego la hipótesis más aceptada y al final un aspecto sin resolver.", "Narra la historia de un científico.", "Compara el bostezo de humanos y animales.", "Da instrucciones para evitar bostezar."], "Párrafo 1: oxígeno (descartada). Párrafo 2: enfriar el cerebro. Párrafo 3: el misterio del contagio."),
 ("A3", "l-falacias", 3, "¿Qué evidencia presenta el texto en contra de la idea de que bostezamos por falta de oxígeno?", ["Que respirar aire con más oxígeno no reduce los bostezos.", "Que los fetos bostezan.", "Que bostezar es contagioso.", "Que la compresa fría reduce los bostezos."], "Si fuera por oxígeno, más oxígeno debería reducir los bostezos; no ocurre."),
 ("A2", "l-conect", 2, "En el segundo párrafo, la expresión «Hoy la hipótesis con más apoyo es otra» indica que", ["el autor pasa de una explicación descartada a una más aceptada actualmente.", "el autor está seguro de la causa del bostezo.", "nadie ha estudiado el bostezo.", "todas las hipótesis son igual de válidas."], "Marca el cambio a una hipótesis vigente, sin afirmar certeza total («con más apoyo»)."),
 ("A3", "l-intencion", 2, "La pregunta final «¿Bostezó mientras leía este texto?» tiene la intención de", ["involucrar al lector mostrando el contagio en su propia experiencia.", "evaluar si el lector entendió.", "criticar al lector por aburrirse.", "presentar una nueva hipótesis."], "Interpela al lector para ilustrar el fenómeno del contagio."),
])

x = text("l5-robotica", "Escuela rural gana concurso nacional de robótica", "informativo", """
Un equipo de cinco estudiantes de una escuela rural de Boyacá ganó el primer lugar en el Concurso Nacional de Robótica Escolar con un robot que mide la humedad del suelo y activa el riego solo cuando las plantas lo necesitan. El prototipo, construido con piezas recicladas y una tarjeta programable donada, permitió ahorrar hasta 40 % del agua en la huerta escolar durante tres meses de pruebas.

«Al principio no teníamos internet en la escuela; programábamos en la casa de un vecino», contó Valeria, de 15 años, líder del equipo. Su profesor de tecnología, Germán Rojas, aseguró que el proyecto nació de un problema real: «En verano la quebrada se seca y los papás tienen que racionar el agua».

El premio incluye una beca para un curso de programación y la invitación a representar al país en una feria internacional el próximo año. La gobernación anunció que estudiará instalar el sistema en otras escuelas del departamento.
""")
qs(x, [
 ("A1", "l-local", 1, "Según la noticia, ¿qué hace el robot ganador?", ["Mide la humedad del suelo y activa el riego cuando es necesario.", "Recoge la basura de la escuela.", "Conecta la escuela a internet.", "Cuida la quebrada en verano."], "Primer párrafo: mide la humedad y activa el riego solo cuando las plantas lo necesitan."),
 ("A2", "l-voces", 2, "¿Qué función cumplen las citas de Valeria y del profesor en la noticia?", ["Aportan testimonios directos sobre las dificultades y el origen del proyecto.", "Contradicen la información del primer párrafo.", "Explican cómo funciona la tarjeta programable.", "Presentan la opinión del periodista."], "Las citas dan voz a los protagonistas: cómo trabajaron y por qué surgió el proyecto."),
 ("A3", "l-falacias", 3, "¿Cuál de las siguientes conclusiones va MÁS ALLÁ de lo que dice la noticia?", ["El sistema ahorrará 40 % de agua en todas las escuelas de Colombia.", "El robot se probó durante tres meses.", "El equipo programaba en la casa de un vecino.", "La gobernación estudiará instalar el sistema en otras escuelas."], "El ahorro se midió en una huerta; generalizarlo a todo el país no se sigue del texto."),
 ("A2", "l-estruct", 2, "¿Qué información se presenta en el primer párrafo de la noticia?", ["Lo más importante: quién ganó, qué hizo y el resultado principal.", "Los detalles del premio.", "La opinión de la gobernación.", "La historia personal de Valeria."], "Estructura de pirámide invertida: lo esencial va primero."),
])

x = text("l5-celulares", "¿Celulares fuera del aula?", "informativo", """
Varios países han prohibido los celulares en los colegios y los resultados parecen alentadores: menos distracción, más conversación en los descansos y menos casos de acoso por redes durante la jornada. Algunos rectores colombianos quieren copiar la medida. Antes de hacerlo, conviene hacerse una pregunta incómoda: ¿estamos prohibiendo el aparato o evitando la tarea de enseñar a usarlo?

El celular no desaparece cuando suena el timbre de salida. Los mismos estudiantes que no lo pueden usar en clase pasarán seis horas frente a la pantalla esa tarde, sin que nadie les haya enseñado a distinguir una noticia falsa, a proteger sus datos o a desconectarse. Una prohibición total resuelve el problema del colegio, no el del estudiante.

Propongo una salida intermedia: celulares guardados por defecto, pero clases específicas donde se usen con un propósito y con acompañamiento. La disciplina digital, como cualquier otra, se aprende practicando, no por ausencia.
""")
qs(x, [
 ("A3", "l-estruct", 2, "¿Cuál es la postura del autor?", ["Propone restringir el celular, pero usarlo en algunas clases para enseñar su buen uso.", "Defiende la prohibición total del celular en los colegios.", "Defiende el uso libre del celular en todas las clases.", "No toma ninguna postura."], "Plantea una «salida intermedia»: guardados por defecto y uso guiado en clases específicas."),
 ("A2", "l-conect", 2, "¿Qué función cumple el primer párrafo dentro del texto?", ["Reconoce los beneficios de la prohibición antes de cuestionarla.", "Presenta la conclusión del autor.", "Narra una experiencia personal.", "Define qué es un celular."], "Concede los resultados alentadores y luego plantea una «pregunta incómoda»."),
 ("A3", "l-falacias", 3, "La frase «una prohibición total resuelve el problema del colegio, no el del estudiante» sugiere que", ["el problema de fondo, el uso del celular fuera del colegio, sigue sin atenderse.", "los colegios no tienen problemas con los celulares.", "los estudiantes no usan el celular en la tarde.", "la prohibición es la mejor solución."], "El estudiante seguirá usando el celular sin haber aprendido a hacerlo bien."),
 ("A3", "l-falacias", 3, "¿Cuál de los siguientes datos fortalecería el argumento del autor?", ["Un estudio que muestra que los estudiantes que reciben educación digital reconocen mejor las noticias falsas.", "Un estudio que muestra que la prohibición mejora las notas.", "Una encuesta que dice que a los profesores no les gustan los celulares.", "El precio promedio de un celular en Colombia."], "El autor sostiene que enseñar el uso tiene beneficios; ese dato lo apoya."),
])

x = text("l5-resena", "Reseña: «La ciudad de los ríos invisibles»", "informativo", """
La nueva novela gráfica de un colectivo de ilustradores de Medellín cuenta la historia de Simón, un niño que descubre que debajo de su barrio corre una quebrada canalizada hace cincuenta años. Con dibujos en tinta azul que se vuelven más intensos a medida que la quebrada «despierta», el libro mezcla fantasía y memoria urbana.

Su mayor acierto es mostrar cómo la ciudad cambió sin que nadie lo notara: los mapas antiguos aparecen como hojas sueltas dentro de la historia y el lector puede comparar el antes y el después. Su punto débil es el final, que resuelve en dos páginas un conflicto construido durante cien. Aun así, es una lectura recomendada para jóvenes y adultos que quieran mirar su barrio con otros ojos.
""")
qs(x, [
 ("A3", "l-estruct", 2, "¿Qué valoración general hace el autor de la reseña sobre el libro?", ["Positiva, aunque señala un defecto en el final.", "Totalmente negativa.", "Totalmente positiva, sin ningún defecto.", "No da ninguna opinión."], "Destaca su acierto, critica el final y termina recomendándolo."),
 ("A2", "l-conect", 2, "La expresión «Aun así» en el último párrafo indica que", ["a pesar del defecto mencionado, el autor recomienda el libro.", "el defecto hace que no lo recomiende.", "el autor cambia de tema.", "el libro tiene un final excelente."], "«Aun así» es concesivo: mantiene la recomendación pese a la crítica."),
 ("A1", "l-local", 2, "Según la reseña, ¿qué recurso permite al lector comparar la ciudad antes y después?", ["Los mapas antiguos que aparecen como hojas sueltas.", "La tinta azul de los dibujos.", "El final del libro.", "Los diálogos de Simón."], "Lo dice explícitamente en el segundo párrafo."),
 ("A3", "l-intencion", 2, "¿Cuál es el propósito de una reseña como esta?", ["Describir y valorar una obra para orientar a posibles lectores.", "Narrar la vida de los autores.", "Vender el libro con descuento.", "Explicar cómo se canaliza una quebrada."], "Una reseña informa y evalúa una obra."),
])

x = text("l5-ruido", "Carta a la alcaldía sobre el ruido", "informativo", """
Señores Alcaldía Local:

Los vecinos del barrio San Martín nos dirigimos a ustedes para informar un problema que lleva más de seis meses. Desde la apertura de tres discotecas en la calle 12, el ruido se extiende hasta las tres de la mañana, incluso entre semana. Hemos medido con una aplicación hasta 85 decibeles dentro de algunas viviendas, cuando la norma para zonas residenciales en la noche es de 55.

No pedimos el cierre de los establecimientos, que generan empleo en el barrio. Pedimos que se cumpla el horario autorizado y que se exija aislamiento acústico, como ya ocurre en otras localidades. Adjuntamos 120 firmas y los registros de las mediciones.

Atentamente,
Junta de Acción Comunal, barrio San Martín
""")
qs(x, [
 ("A2", "l-intencion", 2, "¿Cuál es la intención de la carta?", ["Solicitar a la autoridad que haga cumplir normas sobre ruido y horario.", "Pedir el cierre de las discotecas.", "Invitar a la alcaldía a una fiesta.", "Felicitar a los dueños de las discotecas."], "Piden que se cumpla el horario y se exija aislamiento acústico."),
 ("A3", "l-falacias", 3, "¿Qué estrategia usan los vecinos para dar fuerza a su solicitud?", ["Presentan datos medidos, comparan con la norma y adjuntan firmas.", "Amenazan con demandar.", "Insultan a los dueños de las discotecas.", "Apelan solo a sus sentimientos."], "85 dB frente a 55 dB de la norma, más 120 firmas y registros."),
 ("A3", "l-voces", 3, "La frase «No pedimos el cierre de los establecimientos, que generan empleo en el barrio» muestra que los vecinos", ["reconocen el interés económico de otros actores y proponen una solución equilibrada.", "están de acuerdo con el ruido.", "trabajan en las discotecas.", "no tienen ninguna propuesta."], "Anticipan una objeción y muestran que buscan una salida que no perjudique el empleo."),
 ("A1", "l-local", 1, "Según la carta, ¿cuál es el límite de ruido nocturno para zonas residenciales?", ["55 decibeles.", "85 decibeles.", "120 decibeles.", "3 decibeles."], "Lo dice el primer párrafo."),
])

x = text("l5-lenguas", "Las lenguas que nadie escucha", "informativo", """
En Colombia se hablan cerca de 65 lenguas indígenas, además del español, el creole de San Andrés y el palenquero de San Basilio. Varias de ellas tienen menos de cien hablantes, casi todos mayores. Cuando muere la última persona que habla una lengua, no solo se pierden palabras: se pierde una manera de nombrar las plantas medicinales, de contar las estrellas, de entender el parentesco.

Hay quien piensa que el problema se resolvería grabando a los últimos hablantes y guardando las grabaciones en un archivo. Es útil, pero insuficiente: una lengua no vive en un archivo, vive en las conversaciones de la cocina, en los juegos de los niños, en las canciones de trabajo. Por eso las experiencias más exitosas son las que llevan la lengua a la escuela comunitaria y crean motivos para usarla cada día.

La Constitución de 1991 reconoce que las lenguas de los grupos étnicos son oficiales en sus territorios. Convertir ese reconocimiento en vida cotidiana es la tarea pendiente.
""")
qs(x, [
 ("A2", "l-estruct", 2, "¿Cuál es la idea principal del texto?", ["Las lenguas indígenas en riesgo solo sobreviven si se usan en la vida diaria, no basta con archivarlas.", "Colombia tiene 65 lenguas indígenas.", "Las grabaciones son la mejor forma de salvar una lengua.", "El español es la única lengua oficial de Colombia."], "El texto argumenta que la lengua vive en el uso cotidiano."),
 ("A3", "l-falacias", 3, "¿Qué postura refuta el autor en el segundo párrafo?", ["Que basta con grabar a los últimos hablantes para salvar una lengua.", "Que las lenguas indígenas son importantes.", "Que la Constitución reconoce las lenguas.", "Que hay pocas personas que hablan algunas lenguas."], "«Es útil, pero insuficiente»: refuta que archivar sea suficiente."),
 ("A3", "l-local", 2, "Según el texto, ¿qué se pierde cuando muere la última persona que habla una lengua?", ["Una manera particular de entender y nombrar el mundo.", "Solo un conjunto de palabras.", "El derecho al voto de la comunidad.", "Las plantas medicinales."], "Se pierde «una manera de nombrar las plantas…, de contar las estrellas, de entender el parentesco»."),
 ("A2", "l-conect", 2, "La expresión «Por eso» en el segundo párrafo introduce", ["una consecuencia de la idea de que la lengua vive en el uso cotidiano.", "un ejemplo de lengua extinta.", "una objeción al autor.", "una pregunta."], "Como la lengua vive en las conversaciones, las mejores experiencias la llevan a la escuela."),
])

x = text("l5-marti", "Nuestra América (fragmento)", "informativo", """
Cree el aldeano vanidoso que el mundo entero es su aldea, y con tal que él quede de alcalde, o le mortifique al rival que le quitó la novia, o le crezcan en la alcancía los ahorros, ya da por bueno el orden universal, sin saber de los gigantes que llevan siete leguas en las botas y le pueden poner la bota encima, ni de la pelea de los cometas en el cielo, que van por el aire dormidos engullendo mundos. Lo que quede de aldea en América ha de despertar. Estos tiempos no son para acostarse con el pañuelo a la cabeza, sino con las armas de almohada, como los varones de Juan de Castellanos: las armas del juicio, que vencen a las otras. Trincheras de ideas valen más que trincheras de piedra.
""", genero="José Martí, 1891 (dominio público)")
qs(x, [
 ("A2", "l-literario", 2, "¿Qué critica Martí con la figura del «aldeano vanidoso»?", ["A quien solo se preocupa por sus asuntos pequeños e ignora los peligros del mundo.", "A los campesinos que viven en aldeas.", "A los alcaldes de los pueblos.", "A quienes ahorran dinero."], "El aldeano da por bueno el mundo mientras sus intereses estén bien, sin ver las amenazas."),
 ("A3", "l-literario", 3, "La frase «Trincheras de ideas valen más que trincheras de piedra» propone que", ["el pensamiento y la conciencia son la mejor defensa de los pueblos.", "hay que construir murallas en las fronteras.", "la guerra es la única salida.", "las ideas no sirven para defenderse."], "Las «armas del juicio» vencen a las otras."),
 ("A3", "l-intertext", 3, "Los «gigantes que llevan siete leguas en las botas» pueden interpretarse, en el contexto de finales del siglo XIX, como", ["potencias extranjeras con capacidad de dominar a los países de América Latina.", "personajes de cuentos infantiles.", "los cometas del cielo.", "los vecinos de la aldea."], "Martí advertía sobre el expansionismo de las potencias de su época."),
 ("A2", "l-intencion", 2, "¿Cuál es la intención principal del fragmento?", ["Llamar a los pueblos americanos a despertar y prepararse con ideas.", "Describir la vida en una aldea.", "Contar la historia de Juan de Castellanos.", "Explicar el movimiento de los cometas."], "«Lo que quede de aldea en América ha de despertar»."),
])

x = text("l5-jamaica", "Carta de Jamaica (fragmento)", "informativo", """
Yo deseo más que otro alguno ver formarse en América la más grande nación del mundo, menos por su extensión y riquezas que por su libertad y gloria. […] Nosotros somos un pequeño género humano; poseemos un mundo aparte, cercado por dilatados mares, nuevo en casi todas las artes y ciencias, aunque en cierto modo viejo en los usos de la sociedad civil. […] Es una idea grandiosa pretender formar de todo el Nuevo Mundo una sola nación con un solo vínculo que ligue sus partes entre sí y con el todo. Ya que tiene un origen, una lengua, unas costumbres y una religión, debería, por consiguiente, tener un solo gobierno que confederase los diferentes Estados que hayan de formarse; mas no es posible, porque climas remotos, situaciones diversas, intereses opuestos, caracteres desemejantes dividen a la América.
""", genero="Simón Bolívar, 1815 (dominio público)")
qs(x, [
 ("A2", "l-filo", 2, "¿Por qué desea Bolívar que América sea «la más grande nación del mundo»?", ["Por su libertad y gloria, más que por su tamaño o riqueza.", "Por su extensión territorial.", "Por sus riquezas minerales.", "Por su poder militar."], "«Menos por su extensión y riquezas que por su libertad y gloria»."),
 ("A3", "l-falacias", 3, "Según el texto, ¿qué impide formar una sola nación en todo el Nuevo Mundo?", ["Las diferencias de clima, situación, intereses y caracteres entre las regiones.", "Que no comparten una lengua.", "Que tienen religiones distintas.", "Que España lo prohíbe."], "«Mas no es posible, porque climas remotos, situaciones diversas, intereses opuestos… dividen a la América»."),
 ("A2", "l-conect", 2, "La palabra «mas» en la última oración tiene el mismo sentido que", ["pero.", "además.", "más.", "porque."], "«Mas» sin tilde es un conector adversativo equivalente a «pero»."),
 ("A3", "l-intertext", 3, "Las ideas de este fragmento se relacionan con el proyecto histórico de", ["la integración de los países latinoamericanos (como el Congreso de Panamá de 1826).", "la Revolución Industrial en Inglaterra.", "la conquista española.", "la creación de la Unión Europea en 1993."], "Bolívar impulsó la unión de las nuevas repúblicas, por ejemplo en el Congreso Anfictiónico de Panamá."),
])

x = text("l5-microplasticos", "Microplásticos: lo que no se ve", "informativo", """
Los microplásticos son fragmentos de plástico de menos de cinco milímetros. Algunos se fabrican así, como las microesferas que antes tenían ciertos exfoliantes; la mayoría resulta de la degradación de objetos más grandes: bolsas, botellas, redes de pesca e incluso fibras sintéticas que se desprenden de la ropa en cada lavado.

Se han encontrado en el agua de la llave, en la sal de mesa, en la nieve de las montañas y en la sangre humana. Lo que todavía no se sabe con certeza es cuánto daño causan al organismo. Los estudios en animales muestran inflamación y alteraciones, pero los efectos en las personas aún están en investigación.

Mientras la ciencia responde, los expertos coinciden en una medida de sentido común: reducir el plástico de un solo uso. No elimina el problema, pero lo frena en su origen.
""")
qs(x, [
 ("A1", "l-local", 1, "Según el texto, ¿de dónde proviene la mayoría de los microplásticos?", ["De la degradación de objetos de plástico más grandes.", "De los exfoliantes.", "De la sal de mesa.", "De la nieve de las montañas."], "«La mayoría resulta de la degradación de objetos más grandes»."),
 ("A3", "l-falacias", 3, "¿Cuál afirmación es coherente con el texto?", ["Se sabe que los microplásticos están en el cuerpo humano, pero sus efectos en las personas aún se investigan.", "Está demostrado que los microplásticos causan cáncer en humanos.", "Los microplásticos no llegan al cuerpo humano.", "Los microplásticos son inofensivos."], "El texto distingue entre lo comprobado (presencia) y lo incierto (daño en humanos)."),
 ("A2", "l-estruct", 2, "¿Qué función cumple el último párrafo?", ["Propone una medida práctica mientras hay incertidumbre científica.", "Presenta datos sobre la sangre humana.", "Define qué es un microplástico.", "Critica a los científicos."], "«Mientras la ciencia responde…» propone reducir el plástico de un solo uso."),
 ("A2", "l-local", 2, "La expresión «lo frena en su origen» se refiere a que reducir el plástico de un solo uso", ["evita que se produzcan nuevos microplásticos.", "elimina los microplásticos ya existentes.", "cura a las personas afectadas.", "limpia los océanos."], "Actuar en el origen = evitar que se generen más."),
])

x = text("l5-biblioteca", "Reglamento de la biblioteca escolar", "informativo", """
1. El préstamo de libros es de 8 días hábiles y puede renovarse una vez, siempre que nadie haya reservado el libro.
2. Cada estudiante puede tener máximo 3 libros prestados al mismo tiempo.
3. Las enciclopedias y diccionarios son solo de consulta en sala.
4. Por cada día de retraso en la devolución, el estudiante no podrá pedir libros durante 2 días.
5. Los libros perdidos o dañados deben reponerse con un ejemplar igual o equivalente.
6. Los computadores pueden usarse por turnos de 45 minutos, con reserva previa.
""")
qs(x, [
 ("A1", "l-local", 2, "Sara devolvió un libro con 3 días de retraso. Según el reglamento, ¿qué ocurre?", ["No podrá pedir libros durante 6 días.", "Debe pagar una multa.", "Debe reponer el libro.", "No pasa nada si lo devuelve en buen estado."], "Regla 4: 2 días de suspensión por cada día de retraso → 3 × 2 = 6 días."),
 ("A2", "l-local", 2, "Tomás tiene 3 libros prestados y quiere llevarse un diccionario a su casa. ¿Puede hacerlo?", ["No: los diccionarios son solo de consulta en sala y además ya tiene el máximo de libros.", "Sí, porque los diccionarios no cuentan.", "Sí, si lo devuelve en 8 días.", "Sí, si hace una reserva."], "Reglas 2 y 3 lo impiden."),
 ("A2", "l-local", 2, "¿En qué caso NO se puede renovar un préstamo?", ["Cuando otra persona reservó el libro.", "Cuando el libro es una novela.", "Cuando el estudiante tiene un solo libro.", "Cuando el préstamo es de 8 días."], "Regla 1: puede renovarse «siempre que nadie haya reservado el libro»."),
])

x = text("l5-entrevista2", "Entrevista: «La ciencia también se hace con preguntas sencillas»", "informativo", """
— ¿Cómo empezó a interesarse por los murciélagos?
— Por miedo. De niña, en la finca de mis abuelos en el Tolima, me decían que chupaban sangre. Un día un profesor me explicó que la mayoría come insectos o frutas y que algunas especies polinizan plantas. El miedo se volvió curiosidad.

— ¿Qué le diría a un estudiante que cree que la ciencia no es para él?
— Que la ciencia empieza con una pregunta que uno no puede dejar de hacerse. Yo no sabía nada de genética; sabía que quería entender por qué los murciélagos de un lado del río eran distintos a los del otro lado. Lo demás lo aprendí después.

— ¿Y el miedo a equivocarse?
— Equivocarse es parte del método. Un experimento que falla también te dice algo.
""")
qs(x, [
 ("A2", "l-voces", 2, "¿Qué cambio de actitud describe la entrevistada frente a los murciélagos?", ["Pasó del miedo a la curiosidad gracias a la explicación de un profesor.", "Pasó de la curiosidad al miedo.", "Siempre les tuvo miedo.", "Nunca se interesó por ellos."], "«El miedo se volvió curiosidad»."),
 ("A3", "l-estruct", 2, "¿Qué idea defiende la entrevistada sobre la ciencia?", ["Que comienza con preguntas genuinas y que los conocimientos se pueden aprender en el camino.", "Que solo es para personas con mucho conocimiento previo.", "Que equivocarse invalida un experimento.", "Que los murciélagos son peligrosos."], "Lo explica en sus respuestas segunda y tercera."),
 ("A3", "l-falacias", 3, "La afirmación «un experimento que falla también te dice algo» significa que", ["los resultados inesperados también aportan información.", "los experimentos nunca fallan.", "hay que repetir un experimento hasta que salga bien.", "los errores no tienen importancia."], "Un fallo descarta posibilidades: también es conocimiento."),
])

# --------- Discontinuos ---------
x = text("l5-pantallas", "Tabla: horas diarias frente a pantallas", "discontinuo", """
Una encuesta a 1.200 estudiantes de un municipio preguntó cuántas horas al día pasan frente a pantallas (celular, televisor, computador) fuera del colegio, y cuántas horas duermen.
""", g={"type": "table", "title": "Promedio de horas al día", "head": ["Grado", "Pantallas", "Sueño", "Lectura"], "rows": [["6.º", "3,1", "9,2", "0,8"], ["8.º", "4,4", "8,1", "0,5"], ["10.º", "5,6", "7,0", "0,4"], ["11.º", "6,2", "6,5", "0,3"]]})
qs(x, [
 ("A1", "l-disc", 1, "Según la tabla, ¿qué grado pasa más horas frente a pantallas?", ["11.º", "6.º", "8.º", "10.º"], "11.º tiene 6,2 horas, el valor más alto."),
 ("A2", "l-disc", 2, "¿Qué tendencia muestra la tabla a medida que aumenta el grado?", ["Aumentan las horas de pantalla y disminuyen las de sueño y lectura.", "Aumentan las horas de sueño.", "Todas las actividades aumentan.", "No hay ninguna tendencia."], "Pantallas: 3,1 → 6,2; sueño: 9,2 → 6,5; lectura: 0,8 → 0,3."),
 ("A3", "l-falacias", 3, "Un periodista concluye: «Las pantallas hacen que los estudiantes duerman menos». Según la tabla, esta conclusión", ["no está demostrada: la tabla muestra que ambas cosas cambian juntas, pero no que una cause la otra.", "está demostrada por los datos.", "es falsa porque los estudiantes duermen más.", "es correcta porque la encuesta tiene 1.200 estudiantes."], "Correlación no implica causalidad; otros factores (como las tareas) podrían influir."),
 ("A3", "l-disc", 2, "¿Qué dato adicional ayudaría a saber si las pantallas afectan el sueño?", ["Comparar el sueño de estudiantes del mismo grado con mucho y poco uso de pantallas.", "El número de televisores por casa.", "El nombre de los colegios.", "La edad de los profesores."], "Comparar dentro del mismo grado aísla el efecto de las pantallas."),
])

x = text("l5-dengue", "Infografía: el dengue en 4 pasos", "discontinuo", """
INFOGRAFÍA — ¿CÓMO SE TRANSMITE EL DENGUE?
1. El mosquito Aedes aegypti pica a una persona enferma y se infecta con el virus.
2. El mosquito pone sus huevos en agua limpia estancada: llantas, floreros, tanques destapados.
3. Después de 8 a 12 días, el mosquito infectado puede transmitir el virus al picar a otra persona.
4. Síntomas: fiebre alta, dolor detrás de los ojos y en las articulaciones. ¡No te automediques!

LO QUE PUEDES HACER: lava y tapa los tanques, voltea recipientes, cambia el agua de los floreros cada 3 días. Si tienes síntomas, ve al centro de salud.
""")
qs(x, [
 ("A1", "l-disc", 1, "Según la infografía, ¿dónde pone sus huevos el mosquito?", ["En agua limpia estancada.", "En agua sucia de los ríos.", "En la piel de las personas.", "En las plantas secas."], "Paso 2."),
 ("A2", "l-disc", 2, "¿Por qué se recomienda cambiar el agua de los floreros cada 3 días?", ["Para eliminar los huevos y larvas antes de que se conviertan en mosquitos.", "Para que las flores duren más.", "Porque el virus vive en las flores.", "Para que el agua no huela mal."], "El agua estancada es criadero; cambiarla interrumpe el ciclo."),
 ("A3", "l-intencion", 2, "¿Cuál es el propósito principal de la infografía?", ["Informar cómo se transmite el dengue y promover acciones de prevención.", "Vender repelentes.", "Explicar la historia del mosquito.", "Recomendar medicamentos para la fiebre."], "Combina información sobre la transmisión con recomendaciones."),
 ("A3", "l-disc", 3, "La advertencia «¡No te automediques!» se relaciona con", ["el riesgo de tomar medicamentos sin orientación médica ante síntomas como la fiebre.", "la prohibición de usar repelentes.", "el ciclo de vida del mosquito.", "la limpieza de los tanques."], "Ante síntomas, la infografía remite al centro de salud."),
])

x = text("l5-carica2", "Caricatura: el progreso", "discontinuo", """
Descripción de la caricatura: Un hombre con casco y motosierra está de pie sobre el último árbol de un bosque talado. Sostiene un cartel que dice «¡Progreso!». Detrás de él se ve una fábrica que expulsa humo oscuro. En una esquina, un niño con tapabocas pregunta: «Papá, ¿y dónde vamos a respirar el progreso?».
""")
qs(x, [
 ("A3", "l-disc", 2, "¿Qué critica la caricatura?", ["Una idea de progreso que destruye la naturaleza y afecta la salud.", "El trabajo de los leñadores.", "El uso de tapabocas.", "Las preguntas de los niños."], "El contraste entre «¡Progreso!» y el bosque talado y el humo es la crítica."),
 ("A3", "l-intertext", 3, "¿En cuál de los siguientes debates se inscribe la caricatura?", ["Desarrollo económico frente a protección del ambiente.", "Precio de la madera en el mercado.", "Seguridad laboral con motosierras.", "Educación de los niños en las ciudades."], "Plantea la tensión entre crecimiento industrial y ambiente."),
 ("A2", "l-literario", 2, "La pregunta del niño tiene un tono", ["irónico, porque muestra que el «progreso» no se puede respirar.", "alegre, porque celebra la fábrica.", "neutral, porque solo pide información.", "científico, porque explica la contaminación."], "La pregunta revela con ironía la contradicción del cartel."),
])

x = text("l5-encuesta", "Gráfica: ¿por qué no leen más los jóvenes?", "discontinuo", """
Se preguntó a 500 jóvenes de 14 a 18 años cuál es la principal razón por la que no leen más libros por gusto. Cada joven escogió una sola respuesta.
""", g={"type": "bar", "title": "Principal razón para no leer más (%)", "labels": ["No tengo tiempo", "Prefiero redes y videos", "Los libros son caros", "No sé qué leer", "No me gusta leer"], "values": [34, 28, 12, 16, 10], "unit": "% de jóvenes"})
qs(x, [
 ("A1", "l-disc", 1, "¿Cuántos jóvenes respondieron que no saben qué leer?", ["80", "16", "50", "160"], "16 % de 500 = 80."),
 ("A3", "l-disc", 3, "Una biblioteca quiere aumentar la lectura con la menor inversión. Según la gráfica, ¿qué estrategia atiende a más jóvenes que la de regalar libros?", ["Ofrecer recomendaciones personalizadas de lectura.", "Bajar el precio de los libros.", "Cerrar las redes sociales.", "Obligar a leer en el colegio."], "«No sé qué leer» (16 %) es mayor que «los libros son caros» (12 %)."),
 ("A3", "l-falacias", 3, "¿Cuál de las siguientes conclusiones NO se puede sacar de la gráfica?", ["Los jóvenes que usan redes leen menos que los que no las usan.", "Solo el 10 % dice que no le gusta leer.", "La falta de tiempo es la razón más común.", "Los factores económicos no son la razón principal."], "La gráfica no compara cuánto leen quienes usan redes y quienes no."),
])

x = text("l5-etiqueta", "Etiqueta nutricional de una bebida", "discontinuo", """
INFORMACIÓN NUTRICIONAL — Bebida de frutas (botella de 400 mL)
Tamaño de porción: 200 mL · Porciones por envase: 2
Por porción: Energía 90 kcal · Azúcares totales 22 g · Sodio 15 mg · Vitamina C 30 % del valor diario
Sello frontal: «ALTO EN AZÚCARES»
Recomendación de la OMS: consumir menos de 50 g de azúcares añadidos al día (idealmente menos de 25 g).
""")
qs(x, [
 ("A2", "l-disc", 2, "Si una persona se toma la botella completa, ¿cuántos gramos de azúcar consume?", ["44 g", "22 g", "200 g", "50 g"], "La botella tiene 2 porciones de 22 g: 44 g."),
 ("A3", "l-disc", 3, "Según la etiqueta y la recomendación de la OMS, ¿qué se puede afirmar de tomarse la botella completa?", ["Casi alcanza el límite máximo diario de azúcar recomendado.", "Es una bebida sin azúcar.", "Aporta muy poco azúcar.", "Supera tres veces el límite recomendado."], "44 g está muy cerca de 50 g y supera el ideal de 25 g."),
 ("A3", "l-intencion", 2, "¿Para qué sirve el sello frontal «ALTO EN AZÚCARES»?", ["Advertir de manera rápida al consumidor sobre un exceso de un nutriente.", "Promocionar el sabor de la bebida.", "Indicar que tiene vitamina C.", "Informar el precio."], "Los sellos de advertencia buscan decisiones informadas."),
 ("A2", "l-falacias", 3, "Un anuncio dice: «Nuestra bebida es saludable porque tiene vitamina C». ¿Por qué este argumento es incompleto?", ["Porque omite que la bebida es alta en azúcares.", "Porque la vitamina C es dañina.", "Porque no dice el tamaño de la botella.", "Porque las bebidas no tienen vitaminas."], "Destaca un aspecto positivo y calla uno negativo relevante."),
])

x = text("l5-agua", "Cartel de campaña: el agua que no ves", "discontinuo", """
CARTEL — «EL AGUA QUE NO VES»
• Para producir una camiseta de algodón se necesitan unos 2.700 litros de agua.
• Para producir 1 kg de carne de res: unos 15.000 litros.
• Para producir una taza de café: unos 140 litros.
• Una ducha de 10 minutos usa unos 100 litros.
«Ahorrar agua no es solo cerrar la llave. Es pensar en lo que compras.»
""")
qs(x, [
 ("A2", "l-disc", 2, "¿Qué significa «el agua que no ves», según el cartel?", ["El agua usada para producir los productos que consumimos.", "El agua subterránea.", "El agua que se evapora en la ducha.", "El agua contaminada."], "Los datos hablan del agua necesaria para producir camisetas, carne y café."),
 ("A2", "l-disc", 2, "Según los datos del cartel, producir una camiseta de algodón gasta aproximadamente lo mismo que", ["27 duchas de 10 minutos.", "1 ducha de 10 minutos.", "una taza de café.", "1 kg de carne."], "2.700 ÷ 100 = 27 duchas."),
 ("A3", "l-intencion", 3, "La frase final del cartel busca que el lector", ["amplíe su idea de ahorro de agua e incluya sus decisiones de consumo.", "deje de ducharse.", "deje de comprar ropa por completo.", "solo cierre la llave al cepillarse."], "«Es pensar en lo que compras»: amplía el concepto de ahorro."),
])
