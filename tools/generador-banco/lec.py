from core import *

B = Bank("lec", 41)
R = B.rng
TIP_LOCAL = "Para preguntas locales: vuelve al párrafo exacto. La respuesta correcta dice lo mismo con otras palabras (paráfrasis)."
TIP_GLOBAL = "Sentido global: pregúntate «¿de qué trata TODO el texto?». Descarta opciones que solo hablan de un detalle."
TIP_CRIT = "Lectura crítica: identifica la postura del autor y sus razones. La opción correcta no inventa ni exagera."

# ============ A. TEXTOS ORIGINALES (escritos para la plataforma) ============
TEXTOS = [
("t-rio", "El río que aprendió a callar", "literario", "Cuento", [
 "Cuando era niña, el río que pasaba detrás de la casa de mi abuela hablaba todo el día. Bajaba cargado de piedras redondas que chocaban entre sí como dientes de un animal enorme, y por las noches su voz se metía por las rendijas de la ventana. Mi abuela decía que el río contaba lo que veía en la montaña.",
 "Volví treinta años después. El camino estaba pavimentado y donde antes había guayabos ahora se levantaban bodegas de techos grises. Busqué el río y lo encontré convertido en un hilo marrón que se arrastraba sin ruido entre bolsas plásticas.",
 "—Ya no habla —le dije a un muchacho que pescaba sin esperanza.",
 "—Sí habla —me respondió sin mirarme—, lo que pasa es que ahora nadie se queda callado para oírlo.",
 "Me senté en una piedra hasta que oscureció. Al principio solo escuché los camiones. Después, muy bajito, algo parecido a un quejido."],
 [("A1", 1, "En el primer párrafo, la expresión «como dientes de un animal enorme» se usa para", "describir el sonido de las piedras al chocar en la corriente.", ["indicar que en el río vivían animales peligrosos.", "mostrar que la abuela tenía miedo del río.", "explicar por qué la narradora no dormía."]),
  ("A1", 1, "Según el texto, cuando la narradora regresa, el río", "se ha reducido a un hilo de agua sucia y silenciosa.", ["sigue igual de caudaloso que antes.", "fue desviado para construir bodegas.", "se secó completamente."]),
  ("A2", 2, "La respuesta del muchacho («ahora nadie se queda callado para oírlo») cambia el sentido del relato porque", "traslada la responsabilidad del silencio del río a las personas que ya no prestan atención.", ["demuestra que el muchacho no conoce el río.", "confirma que el río ya no tiene agua.", "muestra que la narradora está equivocada sobre su infancia."]),
  ("A2", 2, "En el cuento, el contraste entre el primer y el segundo párrafo sirve para", "mostrar la transformación del paisaje con el paso del tiempo.", ["explicar cómo se construye una carretera.", "describir la vida diaria de la abuela.", "presentar al muchacho que pesca."]),
  ("A3", 3, "¿Cuál de los siguientes enunciados interpreta mejor el final del cuento?", "El río, aunque deteriorado, todavía «habla» para quien decide escucharlo con atención.", ["El río se recuperará cuando se vayan los camiones.", "La narradora imaginó todo porque estaba cansada.", "El quejido proviene de los pescadores del lugar."]),
  ("A3", 3, "Un lector afirma que el cuento es, en el fondo, una crítica ambiental. ¿Qué elemento del texto apoya esta lectura?", "La descripción del río convertido en un hilo marrón entre bolsas plásticas.", ["El recuerdo de la casa de la abuela.", "El hecho de que la narradora vuelva treinta años después.", "La conversación con el muchacho que pesca sin esperanza, porque no pesca nada."])]),
("t-algoritmo", "¿Quién elige lo que vemos?", "informativo", "Columna de opinión", [
 "Cada vez que abrimos una aplicación de videos creemos que elegimos libremente qué ver. Sin embargo, la mayor parte de lo que aparece en la pantalla ha sido seleccionado por un algoritmo cuyo objetivo no es informarnos ni educarnos, sino mantenernos el mayor tiempo posible frente al dispositivo.",
 "Los defensores de estas plataformas argumentan que el algoritmo simplemente «nos conoce»: nos muestra lo que nos gusta. Pero gustar no es lo mismo que convenir. Un sistema que aprende que nos atrae la indignación nos mostrará más motivos para indignarnos; uno que detecta nuestra inseguridad nos ofrecerá cuerpos y vidas imposibles.",
 "No se trata de satanizar la tecnología. Se trata de recuperar una pregunta elemental: ¿quién se beneficia de nuestra atención? Mientras no la hagamos, seguiremos confundiendo la comodidad con la libertad.",
 "Por eso propongo algo modesto: que en los colegios se enseñe a leer los algoritmos como se enseña a leer un poema o un contrato. No para dejar de usarlos, sino para usarlos sabiendo quién está del otro lado."],
 [("A2", 2, "¿Cuál es la tesis principal del autor?", "Los algoritmos de las plataformas seleccionan contenidos para retener nuestra atención, no para nuestro beneficio, y debemos aprender a leerlos críticamente.", ["La tecnología es dañina y debe prohibirse en los colegios.", "Los algoritmos nos conocen y por eso nos muestran lo que nos conviene.", "Las aplicaciones de videos son más útiles que los poemas y los contratos."]),
  ("A2", 2, "En el segundo párrafo, el autor presenta la postura de los defensores de las plataformas para", "refutarla, señalando que lo que nos gusta no siempre nos conviene.", ["apoyarla con nuevos ejemplos.", "demostrar que el algoritmo es neutral.", "cambiar de tema hacia la educación."]),
  ("A1", 1, "En el texto, la expresión «satanizar la tecnología» significa", "presentar la tecnología como algo completamente malo.", ["usar la tecnología con fines religiosos.", "mejorar la tecnología.", "estudiar la historia de la tecnología."]),
  ("A3", 3, "¿Cuál de los siguientes enunciados DEBILITARÍA el argumento del autor?", "Un estudio que demuestre que los algoritmos priorizan contenidos educativos aunque generen menos tiempo de uso.", ["Una encuesta que muestre que los jóvenes pasan muchas horas en las plataformas.", "Un informe sobre aumento de ansiedad asociada al uso de redes.", "Una entrevista a un ingeniero que admite que se busca maximizar el tiempo de pantalla."]),
  ("A3", 3, "La propuesta del último párrafo se caracteriza por ser", "moderada: busca formar usuarios críticos sin eliminar el uso de la tecnología.", ["radical: exige cerrar las plataformas.", "contradictoria con todo lo dicho antes.", "irrelevante, porque no se relaciona con la tesis."]),
  ("A3", 3, "La frase «seguiremos confundiendo la comodidad con la libertad» es una estrategia discursiva que busca", "provocar en el lector una reflexión sobre su propia relación con la tecnología.", ["dar un dato estadístico.", "describir objetivamente cómo funciona un algoritmo.", "citar la voz de una autoridad experta."])]),
("t-caverna", "La sombra y la luz", "filosofico", "Texto filosófico (exposición)", [
 "En uno de sus diálogos más conocidos, Platón imagina a unos prisioneros encadenados desde niños en el fondo de una caverna. Solo pueden mirar la pared, donde ven sombras proyectadas por objetos que otros transportan frente a un fuego. Como nunca han visto otra cosa, creen que esas sombras son la realidad.",
 "Si uno de ellos fuera liberado y obligado a salir, la luz del sol le dolería en los ojos; al principio preferiría volver a las sombras. Solo con el tiempo podría ver los objetos reales y, finalmente, el sol mismo, que para Platón representa la idea del Bien.",
 "Lo más inquietante de la alegoría es su final: si el liberado regresara a contar lo que vio, sus antiguos compañeros se burlarían de él y quizá intentarían matarlo. Conocer, sugiere Platón, no es solo un acto intelectual; también exige valor, porque desafía lo que los demás dan por cierto."],
 [("A1", 1, "Según el texto, los prisioneros creen que las sombras son la realidad porque", "nunca han visto otra cosa desde niños.", ["el fuego les impide pensar.", "los obligan a decir que son reales.", "las sombras son más bonitas que los objetos."]),
  ("A2", 2, "En la alegoría, el sol representa", "la idea del Bien, la verdad más alta.", ["el fuego de la caverna.", "a los prisioneros que se burlan.", "el dolor de aprender."]),
  ("A2", 2, "El dolor en los ojos del prisionero liberado simboliza", "la dificultad e incomodidad que implica abandonar las creencias habituales.", ["un castigo por haber escapado.", "que el sol es peligroso.", "que la verdad no existe."]),
  ("A3", 3, "¿Qué situación actual ilustra mejor la idea final del texto?", "Una científica que presenta evidencia contraria a una creencia popular y es rechazada por su comunidad.", ["Un estudiante que memoriza fechas para un examen.", "Una persona que prefiere el cine a la lectura.", "Un grupo que va de excursión a una cueva."]),
  ("A3", 3, "Para el autor del texto, la alegoría muestra que conocer «exige valor». Esta afirmación es", "una interpretación del final de la alegoría, en la que el liberado enfrenta el rechazo de los demás.", ["un dato histórico sobre la vida de Platón.", "una cita textual de Platón.", "una contradicción con el resto de la alegoría."])]),
("t-tabla-lectura", "Hábitos de lectura en un colegio", "discontinuo", "Infografía (tabla)", [
 "Encuesta a 400 estudiantes de 9.° a 11.°. Pregunta: ¿cuántos libros completos (no escolares) leíste el último año?",
 "Ninguno: 38 % · Uno o dos: 34 % · Tres a cinco: 18 % · Más de cinco: 10 %.",
 "Motivo principal para no leer (solo quienes respondieron «ninguno»): falta de tiempo 41 %, prefiero videos o redes 33 %, no encuentro libros que me gusten 19 %, otro 7 %.",
 "Nota: el 72 % de quienes leyeron más de cinco libros afirmó que en su casa hay alguien que lee con frecuencia."],
 [("A1", 1, "Según la infografía, ¿qué porcentaje de los estudiantes leyó al menos un libro no escolar?", "62 %", ["38 %", "34 %", "10 %"]),
  ("A2", 2, "¿Aproximadamente cuántos estudiantes respondieron «ninguno» y dijeron que prefieren videos o redes?", "Unos 50 estudiantes.", ["Unos 132 estudiantes.", "Unos 152 estudiantes.", "Unos 33 estudiantes."]),
  ("A3", 3, "A partir de la nota final, alguien concluye que tener lectores en casa CAUSA que los jóvenes lean más. Esta conclusión es", "apresurada, porque los datos muestran una asociación pero no prueban una relación de causa.", ["correcta, porque el 72 % es mayoría.", "correcta, porque así lo afirma la encuesta.", "incorrecta, porque los datos muestran lo contrario."]),
  ("A2", 2, "La información sobre los motivos para no leer se refiere", "solo al 38 % que no leyó ningún libro.", ["a los 400 estudiantes.", "a quienes leyeron más de cinco libros.", "a los profesores del colegio."]),
  ("A3", 3, "¿Cuál propuesta es MÁS coherente con los datos de la encuesta?", "Crear espacios de lectura en familia y ampliar la oferta de libros cercanos a los intereses juveniles.", ["Prohibir los celulares en todos los hogares.", "Aumentar las tareas escolares para reducir el tiempo libre.", "Eliminar la biblioteca porque pocos estudiantes leen."])]),
("t-poema", "Inventario de la ausencia", "literario", "Poema", [
 "Quedan en la casa tus zapatos / mirando hacia la puerta, / como perros fieles / que no entienden la noticia.",
 "Queda tu taza con el borde gastado / donde aún se asoma, / si la tomo con cuidado, / la forma exacta de tu boca.",
 "Queda el reloj, que sigue / con su terquedad de insecto / contando un tiempo / que ya no es de nadie.",
 "Y quedo yo, el último objeto, / sin saber a qué cajón pertenezco."],
 [("A1", 1, "En el poema, los zapatos se comparan con", "perros fieles que esperan sin comprender.", ["un reloj que cuenta el tiempo.", "una taza gastada.", "un cajón vacío."]),
  ("A2", 2, "El tema central del poema es", "el dolor por la ausencia de un ser querido, expresado a través de sus objetos.", ["la limpieza y el orden de una casa.", "la vida de las mascotas.", "el funcionamiento de los relojes."]),
  ("A2", 2, "La repetición de «Queda/Quedan» al inicio de las estrofas tiene la función de", "construir un inventario que enfatiza todo lo que permanece tras la partida.", ["indicar que el poeta se va a mudar.", "describir una tienda de objetos usados.", "mostrar que nada ha cambiado."]),
  ("A3", 3, "En el último verso, el hablante lírico se describe como «el último objeto» porque", "siente que, sin la otra persona, ha perdido su lugar y su sentido.", ["es un mueble de la casa.", "quiere guardar las cosas en cajones.", "es el único que sabe la hora."]),
  ("A1", 2, "La expresión «terquedad de insecto» atribuida al reloj sugiere", "una insistencia mecánica e indiferente.", ["que el reloj está dañado.", "que hay insectos en la casa.", "que el reloj es muy pequeño."])]),
("t-agua-bogota", "¿Quién paga el agua de la ciudad?", "informativo", "Artículo de divulgación", [
 "El agua que sale de los grifos de muchas ciudades andinas no nace en los embalses, sino en los páramos que los rodean. Estos ecosistemas de alta montaña funcionan como esponjas: sus musgos y frailejones retienen la humedad de la niebla y de la lluvia y la liberan lentamente durante el año.",
 "Durante décadas, los habitantes urbanos pagaron por el tratamiento y el transporte del agua, pero no por su origen. Los campesinos que viven en las zonas altas, en cambio, enfrentaron restricciones para cultivar o criar ganado sin recibir compensación.",
 "Algunos municipios han empezado a implementar los llamados «pagos por servicios ambientales»: una parte de la tarifa urbana se destina a familias rurales que conservan el páramo. Los críticos señalan que estos pagos son bajos y temporales; los defensores responden que son el primer reconocimiento de una deuda histórica."],
 [("A1", 1, "Según el texto, los páramos funcionan «como esponjas» porque", "retienen la humedad y la liberan lentamente.", ["absorben la contaminación de la ciudad.", "producen la lluvia de la región.", "almacenan el agua en embalses."]),
  ("A2", 2, "¿Cuál es la relación entre el segundo y el tercer párrafo?", "El segundo plantea una situación injusta y el tercero presenta un mecanismo que intenta corregirla.", ["El tercero contradice los datos del segundo.", "Ambos describen el funcionamiento biológico del páramo.", "El segundo es la conclusión del tercero."]),
  ("A2", 2, "En el texto se presentan dos voces sobre los pagos por servicios ambientales:", "la de los críticos, que los consideran insuficientes, y la de los defensores, que los ven como un primer reconocimiento.", ["la de los campesinos y la de los frailejones.", "la de los embalses y la de los acueductos.", "solo la del autor, que los rechaza."]),
  ("A3", 3, "La expresión «deuda histórica» implica que", "durante mucho tiempo la ciudad se benefició del páramo sin compensar a quienes lo cuidaban.", ["los campesinos deben dinero a la ciudad.", "los páramos se formaron hace mucho tiempo.", "el agua es más cara que antes."]),
  ("A3", 3, "¿Cuál de las siguientes preguntas NO puede responderse con la información del texto?", "¿Cuánto dinero exacto recibe cada familia rural por conservar el páramo?", ["¿Qué función cumplen los frailejones?", "¿Qué critican algunos de los pagos ambientales?", "¿Quiénes enfrentaron restricciones para cultivar?"])]),
("t-kant", "Atrévete a pensar", "filosofico", "Texto filosófico (exposición)", [
 "A finales del siglo XVIII, el filósofo Immanuel Kant definió la Ilustración como la salida del ser humano de su «minoría de edad». Esta minoría no se refiere a los años, sino a la incapacidad de servirse del propio entendimiento sin la guía de otro.",
 "Lo interesante es que, para Kant, esta minoría es culpable: no se debe a falta de inteligencia, sino a falta de decisión y de valor. Es cómodo, dice, tener un libro que piense por mí, un consejero que tenga conciencia por mí, un médico que decida mi dieta. No necesito esforzarme si otros lo hacen.",
 "Por eso su lema fue Sapere aude: «atrévete a servirte de tu propio entendimiento». Pensar por uno mismo no significa despreciar a los expertos, sino no renunciar a examinar sus razones."],
 [("A1", 1, "Según el texto, la «minoría de edad» de la que habla Kant es", "la incapacidad de usar el propio entendimiento sin la guía de otro.", ["la condición de ser menor de 18 años.", "la falta de educación formal.", "una enfermedad mental."]),
  ("A2", 2, "Kant considera que esa minoría es «culpable» porque", "se debe a la falta de decisión y valor, no a la falta de inteligencia.", ["las personas son poco inteligentes.", "los médicos y consejeros engañan a la gente.", "los libros contienen errores."]),
  ("A2", 2, "Los ejemplos del libro, el consejero y el médico se usan para ilustrar", "la comodidad de delegar en otros las decisiones que podríamos tomar nosotros.", ["profesiones que Kant consideraba inútiles.", "que no se debe leer libros.", "que la salud es lo más importante."]),
  ("A3", 3, "¿Cuál actitud se acerca MÁS al lema Sapere aude según el texto?", "Escuchar a un experto y luego evaluar por cuenta propia si sus argumentos son sólidos.", ["Rechazar toda opinión de los expertos.", "Seguir siempre la opinión de la mayoría.", "Evitar leer para no ser influenciado."]),
  ("A3", 3, "La última frase del texto busca", "prevenir una interpretación extrema del lema, aclarando que pensar por sí mismo no implica despreciar el saber de otros.", ["contradecir a Kant.", "resumir la biografía de Kant.", "introducir un tema nuevo sin relación."])]),
("t-carta", "Carta a la rectora", "informativo", "Carta (texto argumentativo)", [
 "Señora rectora: le escribimos como representantes del consejo estudiantil para solicitar que el descanso de la jornada se amplíe de 20 a 30 minutos.",
 "Sabemos que el horario académico es apretado. Sin embargo, durante el descanso actual más de la mitad del tiempo se pierde en la fila de la cafetería, de modo que muchos estudiantes regresan a clase sin haber comido. Esto afecta la concentración, como lo han notado los mismos profesores de las horas siguientes.",
 "Proponemos compensar los diez minutos reduciendo cinco minutos la jornada de dirección de grupo y cinco minutos el cambio de clase de la última hora, que hoy es más largo de lo necesario.",
 "Confiamos en que esta solicitud será estudiada con el mismo interés por el bienestar estudiantil que usted ha demostrado en otras ocasiones."],
 [("A2", 2, "El propósito principal de la carta es", "solicitar la ampliación del descanso proponiendo cómo compensar el tiempo.", ["quejarse de la comida de la cafetería.", "pedir que se eliminen las clases de la última hora.", "felicitar a la rectora por su gestión."]),
  ("A2", 2, "La expresión «Sabemos que el horario académico es apretado» funciona en el texto como", "una concesión que reconoce un posible argumento en contra antes de responderlo.", ["la tesis de la carta.", "una amenaza a la rectora.", "una conclusión."]),
  ("A1", 1, "Según la carta, el problema del descanso actual es que", "gran parte del tiempo se pierde en la fila de la cafetería.", ["los profesores no permiten comer.", "la cafetería cierra temprano.", "dura más de lo necesario."]),
  ("A3", 3, "La última frase de la carta es una estrategia que busca", "generar buena disposición en la destinataria apelando a su interés previo por los estudiantes.", ["presentar un dato estadístico nuevo.", "exigir una respuesta inmediata.", "criticar decisiones anteriores de la rectora."]),
  ("A3", 3, "¿Qué información fortalecería MÁS la solicitud?", "Un registro de cuántos minutos esperan en promedio los estudiantes en la fila.", ["La opinión de un estudiante de otro colegio.", "La historia de la construcción de la cafetería.", "El menú de la cafetería de la semana."])]),
("t-teatro", "La herencia", "literario", "Fragmento teatral", [
 "MADRE. (Doblando una camisa que no está arrugada.) Tu padre quería que la finca fuera para los dos.",
 "LUCÍA. Papá quería muchas cosas, mamá. También quería que Andrés volviera.",
 "MADRE. Andrés volvió.",
 "LUCÍA. Volvió para el entierro. Y volvió con abogado.",
 "MADRE. (Deja la camisa.) No hables así de tu hermano.",
 "LUCÍA. ¿Y cómo quieres que hable? Yo me quedé ordeñando las vacas a las cuatro de la mañana durante ocho años. Él mandaba postales.",
 "MADRE. (Silencio largo. Vuelve a tomar la camisa.) Las postales eran bonitas."],
 [("A1", 1, "Según el diálogo, Lucía", "se quedó trabajando en la finca durante ocho años.", ["vive en la ciudad con su hermano.", "es abogada.", "envió postales a su madre."]),
  ("A2", 2, "La acotación «Doblando una camisa que no está arrugada» sugiere que la madre", "está nerviosa y busca ocupar las manos para evitar el conflicto.", ["es muy ordenada con la ropa.", "va a regalar la camisa a Lucía.", "no ha escuchado la conversación."]),
  ("A2", 2, "El conflicto principal del fragmento es", "la tensión entre los hermanos por la herencia y el reconocimiento del esfuerzo de Lucía.", ["la venta de las vacas de la finca.", "la enfermedad de la madre.", "la pérdida de unas postales."]),
  ("A3", 3, "La última intervención de la madre («Las postales eran bonitas») produce un efecto de", "ironía dolorosa, pues evita responder al reclamo de Lucía y defende indirectamente a Andrés.", ["alegría, porque recuerda un buen momento.", "acuerdo total con Lucía.", "humor, porque se burla de Andrés."]),
  ("A2", 3, "Cuando Lucía dice «Y volvió con abogado», da a entender que Andrés", "regresó con intereses económicos sobre la herencia.", ["estudió derecho en la ciudad.", "quería ayudar a su madre con un juicio.", "trajo a un amigo al entierro."])]),
("t-sueño", "Dormir no es perder el tiempo", "informativo", "Texto expositivo", [
 "Durante mucho tiempo se pensó que dormir era un estado pasivo, una pausa en la que el cerebro simplemente se apagaba. Hoy sabemos que ocurre lo contrario: mientras dormimos, el cerebro consolida recuerdos, elimina desechos metabólicos y regula emociones.",
 "En la adolescencia, además, el reloj biológico se desplaza: el cuerpo produce melatonina, la hormona que induce el sueño, más tarde que en la infancia o la adultez. Por eso a muchos jóvenes les cuesta dormirse antes de la medianoche, y despertarse a las cinco de la mañana equivale, biológicamente, a que un adulto se levante a las tres.",
 "Varias investigaciones han encontrado que retrasar el inicio de la jornada escolar se asocia con mejor asistencia y rendimiento. Sin embargo, la medida enfrenta obstáculos prácticos: transporte, horarios laborales de los padres y uso de las instalaciones."],
 [("A1", 1, "Según el texto, durante el sueño el cerebro", "consolida recuerdos, elimina desechos y regula emociones.", ["se apaga por completo.", "produce solamente melatonina.", "deja de recibir sangre."]),
  ("A2", 2, "La comparación «equivale a que un adulto se levante a las tres» tiene la función de", "hacer comprensible el desfase biológico del sueño adolescente.", ["criticar a los adultos que madrugan.", "recomendar que los adultos duerman menos.", "explicar qué es la melatonina."]),
  ("A2", 2, "El último párrafo presenta", "evidencia a favor de retrasar la jornada y, a la vez, las dificultades para hacerlo.", ["solo argumentos en contra de cambiar el horario.", "la conclusión de que dormir es inútil.", "una historia personal del autor."]),
  ("A3", 3, "¿Qué conclusión se puede derivar del texto?", "El cansancio de muchos adolescentes en las primeras horas no se explica solo por pereza, sino por factores biológicos.", ["Los adolescentes deberían dormir durante las clases.", "La melatonina es dañina para los jóvenes.", "Todos los colegios ya cambiaron su horario."]),
  ("A1", 1, "En el texto, la palabra «consolida» puede reemplazarse sin cambiar el sentido por", "afianza.", ["olvida.", "divide.", "imagina."])]),
("t-caricatura", "Caricatura: la reunión", "discontinuo", "Caricatura (descripción)", [
 "Viñeta única. Una mesa larga en una sala de juntas. Sentados, seis hombres de traje y corbata, todos con la misma cara sonriente, sostienen un cartel que dice: «COMITÉ PARA LA DIVERSIDAD». En una esquina, una mujer de servicio barre el piso y piensa (en una nube): «Ojalá algún día me inviten… aunque sea a opinar»."],
 [("A2", 2, "El efecto humorístico de la caricatura surge principalmente de", "la contradicción entre el nombre del comité y la falta de diversidad de sus integrantes.", ["el número de personas sentadas a la mesa.", "el hecho de que la mujer esté barriendo.", "el tamaño del cartel."]),
  ("A3", 3, "¿Qué crítica plantea la caricatura?", "Que algunas instituciones hablan de diversidad sin incluir realmente a las personas afectadas en las decisiones.", ["Que las reuniones de trabajo son muy largas.", "Que los trabajadores de servicio no deben opinar.", "Que la diversidad es un tema poco importante."]),
  ("A1", 1, "El pensamiento de la mujer expresa", "su deseo de ser tenida en cuenta en las decisiones.", ["su molestia por tener que barrer.", "su intención de renunciar.", "su acuerdo con el comité."]),
  ("A3", 3, "Que todos los hombres tengan «la misma cara sonriente» es un recurso que sugiere", "homogeneidad: el comité está compuesto por personas iguales entre sí.", ["que son familiares.", "que están felices con la mujer.", "que el dibujante no sabía dibujar caras."])]),
("t-mill", "El daño a otros", "filosofico", "Texto filosófico (exposición)", [
 "En su ensayo Sobre la libertad, John Stuart Mill propuso un criterio que hoy se conoce como el «principio del daño»: la única razón legítima para limitar la libertad de una persona contra su voluntad es evitar que dañe a otros. Su propio bien, físico o moral, no es justificación suficiente.",
 "Para Mill, podemos aconsejar, persuadir o incluso suplicar a alguien que no haga algo que lo perjudica, pero no obligarlo. Un adulto que decide practicar un deporte peligroso, por ejemplo, ejerce un derecho sobre su propia vida.",
 "El principio parece sencillo, pero su aplicación genera debates: ¿qué cuenta como daño? ¿Las ofensas? ¿Los costos que mis decisiones imponen al sistema de salud? Mill dejó la regla; las sociedades siguen discutiendo sus fronteras."],
 [("A1", 1, "Según el principio del daño, se puede limitar la libertad de alguien", "solo para evitar que dañe a otras personas.", ["para protegerlo de sí mismo.", "cuando su conducta es inmoral.", "cuando la mayoría lo decide."]),
  ("A2", 2, "El ejemplo del deporte peligroso se usa para ilustrar", "que las decisiones que solo afectan a uno mismo deben respetarse.", ["que los deportes deben prohibirse.", "que Mill practicaba deportes extremos.", "que el Estado debe pagar los accidentes."]),
  ("A3", 3, "¿Cuál de las siguientes medidas sería MÁS difícil de justificar con el principio de Mill?", "Prohibir a un adulto comer alimentos poco saludables en su casa.", ["Prohibir conducir en estado de embriaguez.", "Multar a quien contamina un río.", "Sancionar a quien agrede a otra persona."]),
  ("A3", 3, "Las preguntas del último párrafo muestran que", "el concepto de «daño» es ambiguo y su delimitación sigue en discusión.", ["Mill no creía en la libertad.", "el principio ya no se usa.", "las ofensas son siempre daños."]),
  ("A2", 2, "En el texto, el autor adopta frente a Mill una actitud", "expositiva y reflexiva: presenta su idea y señala sus problemas de aplicación.", ["de rechazo absoluto.", "de burla.", "de indiferencia total."])]),
("t-mito", "El origen del maíz (relato inspirado en tradiciones orales)", "literario", "Relato mítico", [
 "Dicen los mayores que al principio los hombres comían raíces amargas y se peleaban por ellas. Una mujer anciana, a la que nadie escuchaba porque hablaba despacio, subió al cerro a pedirle a la Madre Tierra un alimento que no causara guerras.",
 "La Tierra le respondió que el alimento existía, pero que solo crecería donde la gente trabajara junta: uno cava, otro siembra, otro espanta a los pájaros, otro cosecha. Si alguien lo acaparaba, la mazorca se secaría.",
 "La anciana bajó con una semilla dorada en la mano. Desde entonces el maíz se siembra en minga, y cuando una cosecha se pierde, los mayores no preguntan por la lluvia, sino por la comunidad."],
 [("A1", 1, "Según el relato, la anciana subió al cerro para", "pedir un alimento que no causara guerras.", ["castigar a los hombres.", "buscar raíces amargas.", "esconderse de la comunidad."]),
  ("A2", 2, "La condición que impone la Madre Tierra muestra que el maíz está asociado con", "el trabajo colectivo y la cooperación.", ["la riqueza individual.", "la lluvia abundante.", "la guerra entre pueblos."]),
  ("A3", 3, "La frase final («no preguntan por la lluvia, sino por la comunidad») sugiere que", "para esta tradición, el éxito de la cosecha depende tanto de las relaciones sociales como de la naturaleza.", ["la lluvia no es necesaria para el maíz.", "los mayores no saben nada de agricultura.", "las cosechas nunca se pierden."]),
  ("A2", 2, "El detalle de que a la anciana «nadie escuchaba porque hablaba despacio» aporta al relato", "la idea de que la sabiduría puede venir de quienes la comunidad ignora.", ["una crítica a las personas mayores.", "una explicación del clima.", "una descripción del cerro."]),
  ("A3", 3, "Este relato cumple principalmente una función", "explicativa y normativa: explica un origen y transmite un valor comunitario.", ["publicitaria.", "científica, con datos verificables.", "humorística."])]),
("t-ia-escuela", "La calculadora y el ensayo", "informativo", "Columna de opinión", [
 "Cuando aparecieron las calculadoras de bolsillo, muchos profesores temieron que los estudiantes olvidaran cómo multiplicar. Hoy, con las herramientas que redactan textos en segundos, el temor se repite con los ensayos.",
 "La comparación es útil, pero incompleta. La calculadora resuelve una operación cuyo resultado es único; un ensayo, en cambio, no tiene una respuesta correcta: su valor está en el proceso de ordenar ideas, dudar, elegir una palabra y no otra. Delegar ese proceso no es ahorrar tiempo, es saltarse el aprendizaje.",
 "Eso no significa que la escuela deba prohibir estas herramientas, algo por lo demás imposible. Significa que debe cambiar lo que evalúa: menos productos finales y más borradores, conversaciones y defensas orales donde el estudiante muestre que entiende lo que firma."],
 [("A2", 2, "Según el autor, la comparación entre la calculadora y las herramientas de redacción es «incompleta» porque", "un ensayo no tiene una única respuesta correcta y su valor está en el proceso de pensar.", ["las calculadoras son más antiguas.", "los ensayos son más largos que las operaciones.", "los profesores nunca temieron a las calculadoras."]),
  ("A2", 2, "¿Cuál es la postura del autor?", "La escuela no debe prohibir estas herramientas, sino transformar la evaluación para valorar el proceso.", ["Las herramientas de redacción deben prohibirse en todos los colegios.", "Los ensayos ya no son necesarios.", "Las calculadoras deberían prohibirse también."]),
  ("A1", 1, "La expresión «muestre que entiende lo que firma» se refiere a que el estudiante", "demuestre comprensión del texto que presenta como propio.", ["firme todos sus trabajos.", "aprenda caligrafía.", "use herramientas de firma digital."]),
  ("A3", 3, "El autor usa la expresión «algo por lo demás imposible» para", "reforzar que la prohibición no es una opción realista.", ["mostrar que está de acuerdo con prohibir.", "introducir un dato científico.", "cambiar de tema."]),
  ("A3", 3, "¿Con cuál de estos enunciados estaría de acuerdo el autor?", "Una defensa oral de un ensayo puede revelar si el estudiante comprendió lo que escribió.", ["La única forma de evaluar es con exámenes escritos.", "Si un texto está bien escrito, el estudiante aprendió.", "Las herramientas de redacción siempre producen errores."])]),
("t-aristoteles", "La virtud como término medio", "filosofico", "Texto filosófico (exposición)", [
 "Aristóteles sostenía que la virtud moral es un hábito que nos inclina a elegir el término medio entre dos extremos viciosos: uno por exceso y otro por defecto. El valor, por ejemplo, está entre la temeridad, que se lanza a cualquier peligro, y la cobardía, que huye de todos.",
 "Este medio no es un promedio matemático igual para todos, sino «relativo a nosotros» y a las circunstancias. Lo que es valiente para un soldado puede ser temerario para un niño. Por eso la virtud requiere prudencia: la capacidad de deliberar bien sobre lo que conviene en cada caso.",
 "Además, para Aristóteles nadie es virtuoso por hacer una buena acción aislada. «Una golondrina no hace verano», escribió: la virtud se forma practicándola, como se aprende a tocar la cítara tocándola."],
 [("A1", 1, "Según el texto, el valor es el término medio entre", "la temeridad y la cobardía.", ["la prudencia y la virtud.", "el exceso y la golondrina.", "el soldado y el niño."]),
  ("A2", 2, "La afirmación de que el medio es «relativo a nosotros» significa que", "depende de la persona y de la situación, no es igual para todos.", ["cada uno puede decidir qué es bueno sin reflexionar.", "es un promedio matemático exacto.", "no existe la virtud."]),
  ("A2", 2, "La frase «una golondrina no hace verano» se usa para ilustrar que", "la virtud es un hábito que se forma con la práctica repetida, no una acción aislada.", ["las aves migran en verano.", "las buenas acciones no sirven.", "el verano es la mejor estación para ser virtuoso."]),
  ("A3", 3, "¿Qué situación ilustra mejor la idea aristotélica de virtud?", "Una persona que, tras años de practicar la honestidad, actúa honestamente incluso cuando nadie la ve.", ["Alguien que dona dinero una sola vez para aparecer en las noticias.", "Una persona que nunca se arriesga a nada.", "Un estudiante que memoriza la definición de virtud."]),
  ("A3", 3, "Según el texto, la prudencia es necesaria porque", "permite identificar el término medio adecuado en cada circunstancia.", ["evita cualquier tipo de riesgo.", "reemplaza a todas las demás virtudes.", "es un promedio matemático."])]),
("t-noticia", "Concejo aprueba ciclovía permanente en la avenida central", "informativo", "Noticia", [
 "Con 12 votos a favor y 5 en contra, el Concejo municipal aprobó ayer la construcción de una ciclovía permanente de 4,5 kilómetros sobre la avenida central, que reducirá de tres a dos los carriles para vehículos.",
 "La secretaria de Movilidad explicó que la obra busca disminuir la accidentalidad de ciclistas, que aumentó un 18 % el último año. «Una ciudad que cuida a quien pedalea, cuida a todos», dijo.",
 "Comerciantes de la zona expresaron preocupación por la pérdida de parqueaderos frente a sus locales. «Nadie nos consultó», afirmó el presidente de la asociación de comerciantes, quien anunció que pedirá una audiencia pública.",
 "La obra comenzará en marzo y tendrá un costo estimado de 9.800 millones de pesos."],
 [("A1", 1, "Según la noticia, ¿cuántos concejales votaron en contra?", "Cinco.", ["Doce.", "Diecisiete.", "Dos."]),
  ("A2", 2, "En la noticia se presentan las voces de", "la secretaria de Movilidad y el presidente de la asociación de comerciantes.", ["solo los ciclistas afectados.", "el alcalde y el gobernador.", "únicamente el periodista."]),
  ("A3", 3, "La frase «Una ciudad que cuida a quien pedalea, cuida a todos» es", "una opinión de la secretaria citada textualmente, no un dato verificable.", ["un dato estadístico sobre accidentalidad.", "la conclusión del periodista.", "una ley aprobada por el Concejo."]),
  ("A2", 2, "El dato del aumento del 18 % de la accidentalidad cumple la función de", "justificar la decisión de construir la ciclovía.", ["criticar a los comerciantes.", "explicar el costo de la obra.", "describir la avenida central."]),
  ("A3", 3, "El reclamo «Nadie nos consultó» cuestiona principalmente", "el proceso de participación en la decisión, más que la obra en sí misma.", ["la seguridad de los ciclistas.", "el número de kilómetros de la ciclovía.", "la fecha de inicio de la obra."])]),
("t-sartre", "Condenados a ser libres", "filosofico", "Texto filosófico (exposición)", [
 "Para el existencialismo de Jean-Paul Sartre, en el ser humano «la existencia precede a la esencia». A diferencia de un cuchillo, que fue diseñado con un propósito antes de existir, el ser humano primero existe y luego se define por lo que hace.",
 "De allí se sigue una consecuencia incómoda: no hay naturaleza humana fija ni destino que nos excuse. Somos responsables de lo que elegimos, incluso cuando elegimos no elegir. Sartre lo expresó así: estamos «condenados a ser libres».",
 "Esta libertad produce angustia, y para escapar de ella solemos recurrir a la «mala fe»: decir «no tuve opción», «así soy yo» o «eso me tocó», como si fuéramos objetos y no sujetos."],
 [("A1", 1, "En el texto, el ejemplo del cuchillo sirve para mostrar que", "los objetos tienen un propósito antes de existir, a diferencia del ser humano.", ["los seres humanos son herramientas.", "los cuchillos son peligrosos.", "la esencia del ser humano es fija."]),
  ("A2", 2, "La expresión «condenados a ser libres» resulta paradójica porque", "une la idea de castigo con la de libertad: no podemos renunciar a elegir.", ["Sartre estuvo en la cárcel.", "la libertad no existe.", "los seres humanos son objetos."]),
  ("A3", 3, "Según el texto, ¿cuál de estas expresiones sería un ejemplo de «mala fe»?", "«No es mi culpa ser impuntual; así soy yo.»", ["«Decidí estudiar medicina y asumo lo que implica.»", "«Me equivoqué y voy a reparar el daño.»", "«Elegí no ir a la fiesta porque tenía examen.»"]),
  ("A2", 2, "Para Sartre, la libertad produce angustia porque", "implica una responsabilidad total sobre nuestras elecciones.", ["nos obliga a obedecer a otros.", "es un castigo divino.", "la naturaleza humana es fija."]),
  ("A3", 3, "Un crítico podría objetar a la postura descrita que", "las condiciones sociales y económicas limitan realmente las opciones de muchas personas.", ["los cuchillos no tienen propósito.", "el ser humano no existe.", "la angustia es una enfermedad."])]),
("t-grafica-agua", "Consumo de agua por hogar", "discontinuo", "Gráfica (datos)", [
 "Consumo promedio mensual de agua por hogar en un barrio (m³): Enero 14 · Febrero 13 · Marzo 15 · Abril 11 · Mayo 10 · Junio 12.",
 "En abril la empresa de acueducto inició una campaña de ahorro con sanciones a quienes superaran 12 m³.",
 "Pie de gráfica: «La campaña redujo el consumo de manera definitiva»."],
 [("A1", 1, "¿En qué mes se registró el menor consumo promedio?", "Mayo.", ["Abril.", "Febrero.", "Junio."]),
  ("A2", 2, "Comparando marzo con mayo, el consumo promedio", "disminuyó 5 m³.", ["aumentó 5 m³.", "disminuyó 2 m³.", "se mantuvo igual."]),
  ("A3", 3, "La afirmación del pie de gráfica («de manera definitiva») es cuestionable porque", "en junio el consumo volvió a subir y los datos solo cubren tres meses después de la campaña.", ["en abril el consumo aumentó.", "la campaña empezó en enero.", "los datos muestran que nunca bajó el consumo."]),
  ("A3", 3, "¿Qué información adicional permitiría evaluar mejor el efecto de la campaña?", "El consumo de los mismos meses en años anteriores sin campaña.", ["El nombre del gerente del acueducto.", "El color de las facturas.", "El número de calles del barrio."])]),
]
for tid, title, kind, genre, paras, qs in TEXTOS:
    B.context(tid, title, "\n\n".join(paras), kind, genero=genre)
    tema = {"literario": "l-literario", "informativo": "l-estruct", "filosofico": "l-filo", "discontinuo": "l-disc"}[kind]
    for comp, n, q, a, w in qs:
        tip = {"A1": TIP_LOCAL, "A2": TIP_GLOBAL, "A3": TIP_CRIT}[comp]
        tt = tema if comp != "A1" else "l-local"
        if comp == "A3" and kind == "informativo": tt = "l-intencion"
        B.add(comp, tt, n, q, a, w, "La opción correcta se apoya directamente en el texto; las demás agregan, exageran o contradicen lo que dice.", tip, ctx=tid)

# ============ B. CONECTORES ============
REL = {"adición": ["además", "asimismo", "también", "incluso"], "contraste": ["sin embargo", "no obstante", "pero", "aunque"], "causa": ["porque", "ya que", "puesto que", "debido a que"],
       "consecuencia": ["por lo tanto", "por eso", "en consecuencia", "así que"], "ejemplificación": ["por ejemplo", "como", "tal es el caso de", "verbigracia"], "conclusión": ["en conclusión", "en síntesis", "en resumen", "finalmente"],
       "condición": ["si", "siempre que", "con tal de que", "en caso de que"], "reformulación": ["es decir", "o sea", "esto es", "en otras palabras"]}
PARES = [
 ("La biblioteca amplió su horario", "pocos estudiantes la visitan en la noche", "contraste"), ("El río se desbordó", "las lluvias fueron intensas durante una semana", "causa"),
 ("Las lluvias fueron intensas durante una semana", "el río se desbordó", "consecuencia"), ("El reciclaje reduce la basura", "genera empleo en las comunidades", "adición"),
 ("Muchos animales usan herramientas", "los cuervos doblan alambres para sacar comida", "ejemplificación"), ("El plan es costoso", "es la única opción viable", "contraste"),
 ("El equipo no entrenó", "perdió el partido", "consecuencia"), ("La fotosíntesis produce oxígeno", "absorbe dióxido de carbono", "adición"),
 ("El examen fue difícil", "la mayoría lo aprobó", "contraste"), ("La empresa cerró", "no podía pagar sus deudas", "causa"),
 ("Los datos muestran un aumento de la temperatura", "el cambio climático es una realidad medible", "conclusión"), ("Ahorramos agua", "cerramos la llave al cepillarnos", "condición"),
 ("El texto es una sátira", "critica algo mediante la burla", "reformulación"), ("Las abejas polinizan los cultivos", "su desaparición afectaría la producción de alimentos", "consecuencia"),
 ("El metro es rápido", "es más económico que el taxi", "adición"), ("Se canceló el concierto", "la tormenta eléctrica", "causa"),
 ("La ciudad tiene muchos parques", "pocos están bien iluminados", "contraste"), ("Hay frutas tropicales en Colombia", "el lulo, la guanábana y la pitahaya", "ejemplificación"),
 ("Estudió todos los días", "obtuvo un puntaje alto", "consecuencia"), ("El autor defiende la educación pública", "considera que garantiza igualdad de oportunidades", "causa"),
 ("Las redes conectan a las personas", "pueden aislarlas", "contraste"), ("El volcán está activo", "las autoridades evacuaron la zona", "consecuencia"),
 ("La democracia requiere participación", "los ciudadanos deben informarse antes de votar", "conclusión"), ("La sal se disuelve en agua", "el aceite no", "contraste"),
 ("Podrás salir", "termines la tarea", "condición"), ("El ensayo analiza tres causas", "la pobreza, la violencia y la falta de educación", "ejemplificación"),
 ("Los páramos regulan el agua", "son fundamentales para las ciudades", "consecuencia"), ("El proyecto es innovador", "es sostenible", "adición"),
 ("No llegó a la reunión", "su bus se varó", "causa"), ("El protagonista es valiente", "a veces duda", "contraste"),
 ("La obra fue un éxito", "se agotaron las boletas en un día", "causa"), ("La inflación sube", "el dinero alcanza para menos", "consecuencia"),
 ("La lectura amplía el vocabulario", "mejora la escritura", "adición"), ("El poema usa metáforas", "compara sin usar «como»", "reformulación"),
 ("Llovió toda la noche", "la carretera estaba seca en la mañana", "contraste"), ("Se recogieron 300 firmas", "la propuesta llegará al concejo", "consecuencia"),
 ("Muchos inventos surgieron por accidente", "la penicilina", "ejemplificación"), ("El agua hierve a menor temperatura en la montaña", "allí la presión atmosférica es menor", "causa"),
 ("Los argumentos son débiles", "la tesis del autor no se sostiene", "conclusión"), ("Iremos al parque", "no llueva", "condición"),
]
for a, b, rel in PARES:
    good = R.choice(REL[rel])
    others = [R.choice(REL[r]) for r in R.sample([r for r in REL if r != rel], 3)]
    if rel == "condición":
        sent = f"«{good.capitalize()} ___»".replace("___", "")
    B.add("A2", "l-conect", 2, f"¿Qué conector completa mejor el enunciado? «{a} ___ {b}.»", good, others, f"La relación entre las dos ideas es de {rel}; «{good}» expresa esa relación.", "Ponle «semáforo» a los conectores: PERO/SIN EMBARGO = freno (contraste); ADEMÁS = acelerador (suma); POR LO TANTO = llegada (consecuencia); PORQUE = reversa (causa).")
    B.add("A2", "l-conect", 2, f"En el enunciado «{a}, {good} {b}», el conector «{good}» establece una relación de", rel, R.sample([r for r in REL if r != rel], 3), f"«{good}» es un conector de {rel}.", "Pregunta qué hace la segunda idea con la primera: ¿la suma, la contradice, la explica o es su resultado?")

# ============ C. FALACIAS ============
FAL = {"ad hominem": "ataca a la persona y no a su argumento", "hombre de paja": "distorsiona la postura del otro para refutarla fácilmente", "falsa dicotomía": "presenta solo dos opciones cuando existen más",
       "pendiente resbaladiza": "supone sin pruebas una cadena de consecuencias cada vez peores", "apelación a la mayoría (ad populum)": "considera algo verdadero porque mucha gente lo cree",
       "falsa autoridad": "se apoya en alguien que no es experto en el tema", "generalización apresurada": "saca una conclusión general de pocos casos", "post hoc (falsa causa)": "asume que algo causó otra cosa solo porque ocurrió antes",
       "apelación a la emoción": "busca convencer con sentimientos en lugar de razones", "petición de principio": "da por probado lo que debería demostrar"}
EJ = [
 ("No le hagan caso a la propuesta de reciclaje de Camilo: él ni siquiera tiene buenas notas.", "ad hominem"),
 ("¿Cómo vas a creerle al concejal sobre impuestos si se divorció dos veces?", "ad hominem"),
 ("La economista dice que hay que revisar el gasto, pero ella vive en un barrio rico, así que no sabe nada.", "ad hominem"),
 ("Los que quieren regular las redes sociales quieren que nadie pueda expresarse libremente.", "hombre de paja"),
 ("Mi hermano dice que deberíamos comer menos azúcar; o sea, quiere que nunca más celebremos un cumpleaños.", "hombre de paja"),
 ("Quienes piden revisar el uniforme quieren que cada uno venga vestido como quiera, sin ninguna norma.", "hombre de paja"),
 ("O apoyas todas las decisiones del gobierno o estás en contra del país.", "falsa dicotomía"),
 ("O estudias medicina o vas a ser un fracasado.", "falsa dicotomía"),
 ("Si no compramos el celular más caro, tendremos uno que no sirve para nada.", "falsa dicotomía"),
 ("Si permitimos que los estudiantes usen el celular en el descanso, después lo usarán en clase, luego no aprenderán nada y terminarán sin trabajo.", "pendiente resbaladiza"),
 ("Si dejamos que la tienda abra los domingos, pronto abrirá las 24 horas y nadie volverá a descansar.", "pendiente resbaladiza"),
 ("Si legalizamos ese cambio de horario, mañana pedirán eliminar las clases.", "pendiente resbaladiza"),
 ("Este champú debe ser el mejor: es el más vendido del país.", "apelación a la mayoría (ad populum)"),
 ("Todo el mundo cree que esa dieta funciona, así que debe ser cierto.", "apelación a la mayoría (ad populum)"),
 ("Millones de personas siguen ese horóscopo; algo de verdad tendrá.", "apelación a la mayoría (ad populum)"),
 ("Un famoso futbolista dice que este suplemento cura la gripa, así que funciona.", "falsa autoridad"),
 ("Mi tío, que es abogado, dice que las vacunas son peligrosas.", "falsa autoridad"),
 ("Una actriz recomendó invertir en esa criptomoneda, entonces es segura.", "falsa autoridad"),
 ("Conocí a dos turistas de ese país que fueron groseros; todos allá son groseros.", "generalización apresurada"),
 ("Probé un libro de ciencia ficción y no me gustó; ese género es aburrido.", "generalización apresurada"),
 ("Mi vecino fuma y vivió 90 años, así que fumar no hace daño.", "generalización apresurada"),
 ("Desde que llegó el nuevo profesor, llueve más; él trae mala suerte.", "post hoc (falsa causa)"),
 ("Me puse la camiseta roja y ganamos; esa camiseta hace ganar al equipo.", "post hoc (falsa causa)"),
 ("Tomé el remedio casero y a los siete días se me quitó la gripa; el remedio me curó.", "post hoc (falsa causa)"),
 ("Si no donas ahora, imagina la tristeza de estos niños que te miran esperando.", "apelación a la emoción"),
 ("Debes votar por este candidato: piensa en tus padres y en todo lo que sufrieron.", "apelación a la emoción"),
 ("Esta ley es justa porque es correcta.", "petición de principio"),
 ("El libro dice la verdad porque en el libro está escrito que todo lo que dice es cierto.", "petición de principio"),
 ("Él es el mejor líder porque nadie lidera mejor que él.", "petición de principio"),
 ("Nadie ha demostrado que los fantasmas no existen; por lo tanto, existen.", "petición de principio"),
]
for ej, f in EJ:
    w = R.sample([x for x in FAL if x != f], 3)
    B.add("A3", "l-falacias", 3, f"«{ej}» ¿Qué falla presenta este argumento?", f"{f[0].upper()+f[1:]}: {FAL[f]}.", [f"{x[0].upper()+x[1:]}: {FAL[x]}." for x in w], f"Es una falacia de {f}: {FAL[f]}.", "Falacia = argumento que «parece» bueno pero falla. Pregunta: ¿ataca la idea o a la persona? ¿hay más opciones? ¿pocos casos?")
    B.add("A3", "l-falacias", 2, f"¿Por qué el siguiente razonamiento NO es válido? «{ej}»", f"Porque {FAL[f]}.", [f"Porque {FAL[x]}." for x in w], f"{f}: {FAL[f]}.", "Para evaluar un argumento, separa la CONCLUSIÓN de las RAZONES y pregunta si las razones realmente la sostienen.")

# ============ D. FIGURAS LITERARIAS ============
FIG = {"metáfora": "identifica un elemento con otro sin usar nexo comparativo", "símil o comparación": "compara usando «como», «cual» o «parece»", "personificación": "atribuye cualidades humanas a objetos o animales",
       "hipérbole": "exagera para dar énfasis", "anáfora": "repite palabras al inicio de versos o frases", "antítesis": "contrapone ideas opuestas", "oxímoron": "une en una expresión dos términos contradictorios",
       "ironía": "dice lo contrario de lo que quiere dar a entender", "onomatopeya": "imita sonidos con palabras", "sinestesia": "mezcla sensaciones de distintos sentidos"}
FEJ = [("Tus ojos son dos luceros.", "metáfora"), ("La vida es un río que va a dar a la mar.", "metáfora"), ("Su voz era miel para el público.", "metáfora"), ("El silencio era una losa sobre la casa.", "metáfora"),
       ("Corría como el viento.", "símil o comparación"), ("Sus manos, frías como el mármol.", "símil o comparación"), ("La ciudad parecía un hormiguero.", "símil o comparación"),
       ("El viento susurraba secretos a los árboles.", "personificación"), ("La luna nos miraba con tristeza.", "personificación"), ("El reloj se burlaba de mi impaciencia.", "personificación"), ("Las olas acariciaban la playa.", "personificación"),
       ("Te lo he dicho un millón de veces.", "hipérbole"), ("Tengo tanta hambre que me comería una vaca.", "hipérbole"), ("Lloró ríos de lágrimas.", "hipérbole"),
       ("Verde que te quiero verde, verde viento, verdes ramas.", "anáfora"), ("Sin tu voz, sin tu risa, sin tu mano, sin nada.", "anáfora"),
       ("Es tan corto el amor y tan largo el olvido.", "antítesis"), ("Unos nacen para reír, otros para llorar.", "antítesis"),
       ("Era un silencio ensordecedor.", "oxímoron"), ("Una dulce tortura.", "oxímoron"), ("La soledad sonora del bosque.", "oxímoron"),
       ("¡Qué día tan hermoso!, dijo mientras caía el aguacero.", "ironía"), ("Excelente: perdimos el bus otra vez.", "ironía"),
       ("El tic-tac del reloj no me dejaba dormir.", "onomatopeya"), ("Se oía el miau del gato en el tejado.", "onomatopeya"),
       ("Un verde chillón y estridente.", "sinestesia"), ("Escuchaba el color de la tarde.", "sinestesia"), ("Un sabor áspero de despedida.", "sinestesia")]
for ej, f in FEJ:
    B.add("A2", "l-literario", 2, f"En la expresión «{ej}» predomina la figura literaria llamada", f, R.sample([x for x in FIG if x != f], 3), f"{f}: {FIG[f]}.", "Metáfora = «es» (sin «como»). Símil = con «como». Personificación = cosas que actúan como personas. Hipérbole = exageración.")

# ============ E. VOCABULARIO EN CONTEXTO ============
VOC = [("La decisión del juez fue <ecuánime>: escuchó a ambas partes sin favorecer a ninguna.", "imparcial", ["rápida", "severa", "confusa"]),
       ("El ministro dio una respuesta <ambigua>, que cada periodista interpretó de forma distinta.", "con varios sentidos posibles", ["muy clara", "agresiva", "muy breve"]),
       ("Tras la sequía, los campesinos estaban <exhaustos>.", "agotados", ["contentos", "enojados", "distraídos"]),
       ("El científico fue <escéptico> ante los resultados y pidió repetir el experimento.", "dudoso hasta tener más pruebas", ["entusiasta", "indiferente", "temeroso"]),
       ("Su discurso fue tan <prolijo> que el público se aburrió.", "extenso y detallado en exceso", ["corto", "gracioso", "ofensivo"]),
       ("La empresa intentó <eludir> el pago de impuestos.", "evitar", ["aumentar", "calcular", "anunciar"]),
       ("El conflicto se volvió <crónico>: llevaba décadas sin resolverse.", "prolongado en el tiempo", ["violento", "repentino", "olvidado"]),
       ("Era un hombre <taciturno>; casi nunca hablaba en las reuniones.", "callado", ["alegre", "violento", "hablador"]),
       ("La propuesta fue <efímera>: duró apenas una semana.", "de corta duración", ["exitosa", "costosa", "permanente"]),
       ("El ensayo <refuta> la idea de que la tecnología siempre es neutral.", "contradice con argumentos", ["apoya", "resume", "ignora"]),
       ("El autor adopta un tono <mordaz> para criticar a los políticos.", "irónico y punzante", ["neutral", "dulce", "triste"]),
       ("La ley busca <mitigar> los efectos del cambio climático.", "atenuar", ["aumentar", "ignorar", "medir"]),
       ("La novela tiene un final <verosímil>, aunque sorprendente.", "creíble", ["imposible", "aburrido", "feliz"]),
       ("El pueblo vivía en la <penuria> tras la crisis.", "escasez extrema", ["abundancia", "celebración", "tranquilidad"]),
       ("Sus palabras <exacerbaron> el enojo de los asistentes.", "intensificaron", ["calmaron", "explicaron", "ocultaron"]),
       ("La profesora fue <tajante>: no habría más prórrogas.", "firme y categórica", ["dudosa", "amable", "graciosa"]),
       ("Los testimonios <corroboran> la versión de la víctima.", "confirman", ["niegan", "complican", "reemplazan"]),
       ("El documental <soslaya> el papel de las mujeres en la historia.", "deja de lado", ["destaca", "explica", "exagera"]),
       ("Fue un acto <deliberado>, no un accidente.", "intencional", ["casual", "rápido", "inofensivo"]),
       ("El paisaje <inhóspito> del desierto dificultó la expedición.", "poco acogedor", ["hermoso", "fértil", "poblado"]),
       ("El informe es <exhaustivo>: no deja ningún aspecto sin analizar.", "completo y minucioso", ["superficial", "breve", "erróneo"]),
       ("Su postura fue <conciliadora> y logró un acuerdo.", "que busca poner de acuerdo", ["agresiva", "indiferente", "confusa"]),
       ("El candidato hizo promesas <quiméricas>.", "irrealizables", ["sencillas", "honestas", "cumplidas"]),
       ("La crítica fue <implacable> con la película.", "dura, sin piedad", ["generosa", "tímida", "breve"]),
       ("El texto tiene un propósito <didáctico>.", "de enseñar", ["de entretener", "de vender", "de ofender"]),
       ("El gobierno <promulgó> la nueva ley.", "publicó oficialmente", ["derogó", "discutió", "rechazó"])]
for s, a, w in VOC:
    word = s[s.index("<") + 1:s.index(">")]
    B.add("A1", "l-local", 1 if len(word) < 8 else 2, f"En el enunciado «{s.replace('<', '').replace('>', '')}», la palabra «{word}» significa", a, w, f"El contexto da la pista: «{word}» = {a}.", "Vocabulario: no necesitas saber la palabra; reemplázala por cada opción y mira cuál conserva el sentido de la oración.")

# ============ F. TIPO DE TEXTO / INTENCIÓN ============
TIPOS = [("¡Nuevo yogur Vital! Más proteína, menos azúcar. Tu cuerpo lo agradecerá.", "persuadir al lector para que compre un producto.", ["informar sobre la historia del yogur.", "narrar una experiencia personal.", "explicar un proceso científico."]),
         ("El corazón humano tiene cuatro cavidades: dos aurículas y dos ventrículos. La sangre entra por las aurículas y sale por los ventrículos.", "explicar o informar sobre un tema.", ["convencer de una opinión.", "entretener con una historia.", "expresar sentimientos íntimos."]),
         ("Creo que la jornada única debe implementarse en todos los colegios, porque reduce el tiempo que los jóvenes pasan sin supervisión.", "defender una postura con argumentos.", ["describir un lugar.", "narrar un cuento.", "dar instrucciones."]),
         ("Paso 1: lave las manos. Paso 2: mezcle la harina con el agua. Paso 3: amase durante diez minutos.", "dar instrucciones para realizar una tarea.", ["argumentar a favor de cocinar.", "narrar la vida de un panadero.", "criticar la comida rápida."]),
         ("Aquella mañana, Rosa abrió la ventana y vio que el pueblo había desaparecido bajo la niebla.", "narrar un acontecimiento.", ["explicar qué es la niebla.", "convencer de visitar el pueblo.", "dar instrucciones."]),
         ("Señor alcalde: los vecinos del barrio solicitamos la instalación de un semáforo en la calle 12, donde han ocurrido tres accidentes este año.", "solicitar formalmente una acción a una autoridad.", ["narrar un accidente.", "describir el barrio.", "expresar emociones sobre el tráfico."]),
         ("Pienso en ti y el día se me hace largo; la casa entera respira tu nombre.", "expresar sentimientos (función expresiva/poética).", ["informar datos.", "persuadir a comprar algo.", "dar instrucciones."]),
         ("Según el DANE, el desempleo bajó 0,8 puntos en el último trimestre.", "informar un dato citando su fuente.", ["persuadir con emociones.", "narrar una ficción.", "dar una orden."]),
         ("Lo que hace falta en esta ciudad no son más puentes, sino más ciudadanos que respeten las normas que ya existen.", "expresar una opinión crítica sobre un problema.", ["describir un puente.", "dar instrucciones de tránsito.", "narrar un viaje."]),
         ("La casa era pequeña, de paredes azules descascaradas, con un patio donde crecía un limonero torcido.", "describir un lugar.", ["argumentar.", "dar instrucciones.", "informar estadísticas."])]
for t, a, w in TIPOS:
    B.add("A3", "l-intencion", 1, f"«{t}» La intención comunicativa principal de este fragmento es", a, w, "Identifica para qué fue escrito: ¿informar, convencer, narrar, describir, instruir, expresar?", "Las 3 preguntas de oro: ¿QUÉ dice? ¿CÓMO lo dice? ¿PARA QUÉ lo dice?")

# ============ G. TESIS / ARGUMENTOS EN PÁRRAFOS BREVES ============
PARR = [
 ("Los colegios deberían enseñar finanzas personales. Muchos jóvenes terminan el bachillerato sin saber qué es un interés o cómo funciona una tarjeta de crédito, y las deudas tempranas pueden afectar su vida durante años.", "Los colegios deberían enseñar finanzas personales.", ["Las tarjetas de crédito son peligrosas.", "Los jóvenes no saben qué es un interés.", "Las deudas afectan la vida durante años."]),
 ("Aunque el teletrabajo ahorra tiempo de transporte, también difumina los límites entre la vida laboral y la personal. Por eso, más que celebrarlo sin matices, conviene regularlo.", "El teletrabajo debe regularse porque, pese a sus ventajas, afecta los límites entre trabajo y vida personal.", ["El teletrabajo ahorra tiempo de transporte.", "El teletrabajo debe eliminarse.", "La vida personal es más importante que el trabajo."]),
 ("Se dice que los videojuegos vuelven violentos a los jóvenes. Sin embargo, los estudios más amplios no han encontrado una relación causal sólida; lo que sí muestran es que el contexto familiar influye mucho más.", "La idea de que los videojuegos causan violencia no está respaldada por la evidencia más amplia.", ["Los videojuegos vuelven violentos a los jóvenes.", "La familia no influye en la conducta.", "Los estudios sobre videojuegos son inútiles."]),
 ("La biblioteca pública es más que un depósito de libros: es uno de los pocos espacios donde cualquier persona puede estar sin tener que comprar nada. En ciudades cada vez más privatizadas, ese valor es enorme.", "La biblioteca pública es valiosa como espacio abierto y gratuito para todos.", ["Las bibliotecas deben vender libros.", "Las ciudades están privatizadas.", "Los libros son caros."]),
 ("Prohibir los plásticos de un solo uso sin ofrecer alternativas accesibles castiga sobre todo a los pequeños comerciantes. La medida es necesaria, pero debe acompañarse de apoyo para la transición.", "La prohibición de plásticos de un solo uso es necesaria, pero debe ir acompañada de apoyo a los comerciantes.", ["Los plásticos de un solo uso deben seguir usándose.", "Los pequeños comerciantes contaminan más.", "Las alternativas al plástico son baratas."]),
 ("Muchos creen que ser bilingüe confunde a los niños pequeños. La investigación sugiere lo contrario: los niños bilingües suelen desarrollar mayor flexibilidad mental, aunque al principio mezclen palabras.", "Ser bilingüe no perjudica a los niños; incluso puede favorecer su flexibilidad mental.", ["Los niños bilingües mezclan palabras.", "El bilingüismo confunde a los niños.", "Los niños deben aprender un solo idioma."]),
 ("El turismo masivo genera ingresos, pero también encarece la vivienda para los habitantes locales y transforma barrios enteros en escenografías. Una ciudad que solo piensa en el visitante termina expulsando a quien la habita.", "El turismo masivo, pese a sus ingresos, puede perjudicar a los habitantes locales si no se planifica.", ["El turismo debe prohibirse.", "Los turistas son malas personas.", "La vivienda es barata en las ciudades turísticas."]),
 ("Leer en papel y en pantalla no es lo mismo. Varios estudios indican que en textos largos y complejos la comprensión es mayor en papel, quizá porque la lectura digital invita a saltar y escanear.", "La comprensión de textos largos tiende a ser mayor en papel que en pantalla.", ["Las pantallas dañan la vista.", "Nadie debería leer en digital.", "Escanear textos es una buena técnica."])]
for p, a, w in PARR:
    B.add("A2", "l-estruct", 2, f"«{p}» ¿Cuál es la tesis (idea principal que defiende el autor) de este fragmento?", a, w, "La tesis es la postura que el autor defiende; los demás enunciados son datos o argumentos que la apoyan.", "La tesis suele aparecer al inicio o al final, y a menudo después de un «sin embargo» o un «por eso».")
    B.add("A3", "l-estruct", 3, f"«{p}» Uno de los enunciados del fragmento que funciona como ARGUMENTO (y no como tesis) es", R.choice([x for x in w if x not in ["Los colegios deberían enseñar finanzas personales."]][:1]) if False else "un dato o razón que el autor usa para sostener su postura.", ["la postura principal del autor.", "una opinión contraria que el autor apoya.", "una conclusión ajena al tema."], "Los argumentos son las razones que sostienen la tesis.", "Tesis = QUÉ defiende. Argumento = POR QUÉ lo defiende.") if False else None

# ============ H. DISCONTINUOS GENERADOS ============
encuestas = [("Uso diario de redes sociales (estudiantes de 11.°)", ["Menos de 1 h", "1 a 3 h", "3 a 5 h", "Más de 5 h"]), ("Lugar preferido para estudiar", ["Casa", "Biblioteca", "Colegio", "Café"]), ("Fuente principal de noticias", ["Redes sociales", "Televisión", "Radio", "Prensa digital"])]
for i in range(18):
    ti, cats = R.choice(encuestas)
    vals = [R.randint(5, 40) for _ in cats]; tot = sum(vals); vals = [round(v * 100 / tot) for v in vals]; vals[-1] = 100 - sum(vals[:-1])
    if min(vals) <= 0: continue
    g = {"type": "bar", "title": ti, "labels": cats, "values": vals, "unit": "%"}
    j = max(range(len(cats)), key=lambda k: vals[k]); m = min(range(len(cats)), key=lambda k: vals[k])
    if i % 3 == 0:
        B.add("A1", "l-disc", 1, f"Según la gráfica «{ti}», ¿cuál fue la opción más elegida?", cats[j], [c for c in cats if c != cats[j]], f"La barra más alta es «{cats[j]}» ({vals[j]} %).", "En textos discontinuos, lee el título y las etiquetas antes de mirar las barras.", g=g)
    elif i % 3 == 1:
        B.add("A2", "l-disc", 2, f"Según la gráfica «{ti}», ¿cuál afirmación es correcta?", f"«{cats[j]}» supera a «{cats[m]}» en {vals[j]-vals[m]} puntos porcentuales.", [f"«{cats[m]}» es la opción más elegida.", f"Todas las opciones tienen el mismo porcentaje.", f"«{cats[j]}» fue elegida por el {vals[j]+10} % de los encuestados."], "Compara barras restando sus valores.", "Puntos porcentuales = diferencia entre dos porcentajes.", g=g)
    else:
        B.add("A3", "l-disc", 3, f"A partir de la gráfica «{ti}», alguien concluye que «la mayoría de los jóvenes del país piensa igual». Esta conclusión es", "apresurada, porque la gráfica no indica cuántas personas ni de dónde se encuestó, y no puede generalizarse al país.", ["correcta, porque una gráfica siempre representa a todo el país.", "correcta, porque la barra más alta supera el 50 % en todos los casos.", "incorrecta, porque las gráficas no sirven para concluir nada."], "Para generalizar se necesita una muestra representativa.", "Desconfía de conclusiones que van más allá de la muestra.", g=g)

# ============ I. RELACIONES INTERTEXTUALES ============
INTER = [
 ("Texto 1: «La ciudad moderna nos aísla; vivimos rodeados de gente pero solos.» Texto 2: «Las redes digitales han creado nuevas comunidades que antes eran imposibles.»", "Presentan visiones opuestas sobre la conexión entre las personas en la vida contemporánea.", ["Ambos defienden la vida en el campo.", "El texto 2 apoya completamente al texto 1.", "Ambos hablan solo de arquitectura."]),
 ("Texto 1: «El trabajo infantil priva a los niños de educación.» Texto 2: «En algunas comunidades rurales, ayudar en el cultivo familiar es parte de la formación de los niños.»", "El texto 2 matiza al texto 1 al distinguir entre explotación y participación formativa en contextos culturales específicos.", ["Ambos defienden la explotación laboral.", "El texto 1 habla de economía y el 2 de matemáticas.", "No tienen ninguna relación temática."]),
 ("Texto 1: Un poema que compara el mar con una madre que acoge. Texto 2: Una noticia sobre la contaminación por plásticos en el océano.", "Ambos tratan del mar, pero el primero lo idealiza poéticamente y el segundo informa sobre su deterioro.", ["Ambos son textos científicos.", "El poema refuta los datos de la noticia.", "La noticia es una metáfora del poema."]),
 ("Texto 1: «La historia la escriben los vencedores.» Texto 2: Un archivo de testimonios de campesinos desplazados recopilado por una comisión de memoria.", "El texto 2 puede leerse como un esfuerzo por incluir voces que el relato oficial suele omitir, como advierte el texto 1.", ["El texto 2 confirma que solo existen los relatos de los vencedores.", "Ambos niegan la importancia de la historia.", "El texto 1 es un testimonio campesino."]),
 ("Texto 1: Platón desconfía de los poetas porque imitan apariencias. Texto 2: Aristóteles sostiene que la tragedia permite una purificación (catarsis) de las emociones.", "Representan valoraciones distintas del arte: uno lo considera engañoso y el otro le reconoce una función positiva.", ["Ambos prohíben el arte.", "Los dos opinan exactamente lo mismo.", "Ninguno habla del arte."]),
 ("Texto 1: «El progreso tecnológico siempre mejora la vida humana.» Texto 2: Un relato distópico donde la vigilancia digital elimina la privacidad.", "El texto 2 cuestiona la confianza absoluta en la tecnología que plantea el texto 1.", ["El texto 2 es un manual técnico.", "Ambos celebran la vigilancia.", "El texto 1 es una ficción distópica."])]
for t, a, w in INTER:
    B.add("A3", "l-intertext", 3, f"{t} ¿Cuál es la relación entre los dos textos?", a, w, "Compara tema, postura y tipo de texto de ambos.", "Relación entre textos: ¿se apoyan, se contradicen, se complementan o uno matiza al otro?")

# ============ J. MÁS TEXTOS ============
TEXTOS2 = [
("t-bus", "Ruta 47", "literario", "Cuento breve", [
 "Todos los días a las 6:10 subía al bus una señora con un canasto de arepas. Nunca supe su nombre. Le decía «buenos días, mijo» al conductor, se sentaba en la primera silla y miraba por la ventana como quien revisa que la ciudad siga en su sitio.",
 "Un lunes no subió. Tampoco el martes. El conductor, que en tres años no le había dirigido la palabra a nadie, empezó a frenar en la esquina de la panadería aunque no hubiera nadie esperando.",
 "El jueves, en esa esquina, subió una muchacha con el mismo canasto. «Mi abuela le manda saludos», dijo. El conductor arrancó sin responder, pero vi por el espejo que se le habían aguado los ojos."],
 [("A1", 1, "¿Quién narra la historia?", "Un pasajero que observa lo que ocurre en el bus.", ["La señora de las arepas.", "El conductor del bus.", "La nieta de la señora."]),
  ("A2", 2, "Que el conductor frenara «aunque no hubiera nadie esperando» revela que", "había desarrollado un vínculo con la señora, aunque no lo expresara con palabras.", ["el bus tenía una falla en los frenos.", "estaba obligado por la empresa a detenerse.", "quería comprar arepas en la panadería."]),
  ("A2", 2, "El narrador del cuento es", "un narrador testigo, en primera persona, que cuenta lo que ve.", ["un narrador omnisciente que conoce todos los pensamientos.", "la protagonista que habla de sí misma.", "un narrador en segunda persona."]),
  ("A3", 3, "El tema central del cuento es", "los lazos silenciosos que se forman en la rutina cotidiana.", ["la mala calidad del transporte público.", "la receta de las arepas.", "la historia de una panadería."]),
  ("A1", 2, "La expresión «como quien revisa que la ciudad siga en su sitio» describe a la señora como alguien", "atenta y familiarizada con su entorno.", ["perdida en la ciudad.", "que trabaja como inspectora.", "con miedo a los cambios."])]),
("t-encuesta-sesgo", "Encuesta en la puerta del gimnasio", "informativo", "Texto expositivo", [
 "Una marca de bebidas deportivas publicó que «el 85 % de los colombianos hace ejercicio al menos tres veces por semana». El dato proviene de una encuesta realizada a 300 personas a la salida de gimnasios de dos ciudades.",
 "El problema no es que la cifra sea falsa para esa muestra, sino que la muestra no representa a la población. Preguntar a la salida de un gimnasio cuánto ejercicio hace la gente es como preguntar en un estadio si a la gente le gusta el fútbol.",
 "A esto se le llama sesgo de selección. No implica necesariamente mala intención, pero sí invita a una pregunta que todo lector debería hacerse ante una estadística: ¿a quién le preguntaron?"],
 [("A1", 1, "Según el texto, la encuesta de la marca se hizo a", "300 personas a la salida de gimnasios de dos ciudades.", ["todos los colombianos.", "300 deportistas profesionales.", "personas elegidas al azar en todo el país."]),
  ("A2", 2, "La comparación con el estadio de fútbol sirve para", "ilustrar por qué la muestra elegida produce un resultado sesgado.", ["mostrar que el fútbol es más popular que el gimnasio.", "criticar a los aficionados al fútbol.", "proponer encuestas en estadios."]),
  ("A3", 3, "Según el autor, el sesgo de selección", "no implica necesariamente mala intención, pero sí invalida la generalización.", ["es siempre un engaño deliberado.", "hace que el dato sea falso para la muestra.", "solo ocurre en encuestas deportivas."]),
  ("A3", 3, "¿Qué cambio haría más confiable la encuesta?", "Seleccionar al azar personas de distintas regiones, edades y condiciones.", ["Encuestar a 3.000 personas en los mismos gimnasios.", "Hacer la encuesta dentro de los gimnasios.", "Preguntar solo a deportistas famosos."]),
  ("A2", 2, "La pregunta final del texto («¿a quién le preguntaron?») funciona como", "una recomendación práctica para leer críticamente estadísticas.", ["una crítica personal a la marca.", "un dato adicional de la encuesta.", "el inicio de una historia."])]),
("t-locke", "El origen de la propiedad", "filosofico", "Texto filosófico (exposición)", [
 "John Locke sostuvo que, en el estado de naturaleza, la tierra y sus frutos pertenecían en común a todos. ¿Cómo entonces algo se vuelve propiedad privada? Su respuesta fue el trabajo: cada persona es dueña de su propio cuerpo y, al mezclar su trabajo con algo de la naturaleza, lo hace suyo.",
 "Quien recoge manzanas de un árbol silvestre las convierte en suyas por el esfuerzo de recogerlas. Pero Locke puso límites: solo es legítimo apropiarse de lo que se puede usar antes de que se eche a perder, y siempre que quede «suficiente y de igual calidad» para los demás.",
 "Críticos posteriores señalaron que con la invención del dinero, que no se pudre, esos límites se debilitaron, y la acumulación dejó de tener freno natural."],
 [("A1", 1, "Según Locke, algo de la naturaleza se convierte en propiedad privada cuando", "una persona mezcla su trabajo con ello.", ["el Estado lo asigna.", "se compra con dinero.", "se hereda de los padres."]),
  ("A2", 2, "Los límites que plantea Locke buscan", "evitar el desperdicio y garantizar que otros también puedan acceder a los recursos.", ["impedir cualquier propiedad privada.", "aumentar la acumulación.", "proteger a los árboles silvestres."]),
  ("A3", 3, "Según los críticos mencionados, el dinero debilitó los límites de Locke porque", "permite acumular riqueza sin que se eche a perder.", ["las manzanas se volvieron más caras.", "eliminó el trabajo humano.", "hizo que la tierra fuera común otra vez."]),
  ("A3", 3, "¿Qué situación contradice la condición de dejar «suficiente y de igual calidad» para los demás?", "Una empresa que cerca todas las fuentes de agua de una región.", ["Un campesino que siembra su parcela.", "Una persona que recoge frutas para su consumo.", "Un pescador que pesca lo que su familia come."]),
  ("A2", 2, "El ejemplo de las manzanas se usa para", "ilustrar de manera concreta la teoría del trabajo como origen de la propiedad.", ["explicar cómo cultivar manzanos.", "mostrar que Locke era agricultor.", "criticar a quienes recogen frutas."])]),
("t-infog-sueno", "Infografía: horas de sueño recomendadas", "discontinuo", "Infografía", [
 "Edad 6-12 años: 9 a 12 horas · Edad 13-18 años: 8 a 10 horas · Adultos 18-64 años: 7 a 9 horas · Mayores de 65: 7 a 8 horas.",
 "Señales de falta de sueño: dificultad para concentrarse, irritabilidad, más accidentes, menor rendimiento.",
 "Recomendación destacada en rojo: «Apaga las pantallas 1 hora antes de dormir»."],
 [("A1", 1, "Según la infografía, ¿cuántas horas de sueño se recomiendan para un estudiante de 16 años?", "Entre 8 y 10 horas.", ["Entre 7 y 9 horas.", "Entre 9 y 12 horas.", "Entre 7 y 8 horas."]),
  ("A2", 2, "La recomendación destacada en rojo se relaciona con el resto de la infografía porque", "propone una acción para evitar las señales de falta de sueño.", ["indica la cantidad de horas de los adultos.", "contradice las horas recomendadas.", "no tiene relación con el tema."]),
  ("A3", 3, "¿Qué información de la infografía podría usarse en un argumento para retrasar la hora de entrada al colegio?", "Que los adolescentes necesitan entre 8 y 10 horas y que la falta de sueño reduce el rendimiento.", ["Que los mayores de 65 duermen de 7 a 8 horas.", "Que hay que apagar las pantallas.", "Que los niños de 6 años duermen más."]),
  ("A2", 2, "La infografía está organizada principalmente por", "rangos de edad.", ["tipos de pantallas.", "países.", "horarios escolares."])]),
("t-columna-humor", "Manual para no leer las instrucciones", "informativo", "Columna humorística (ironía)", [
 "Querido lector: si usted es de los que arma el mueble y después descubre que le sobran seis tornillos, felicitaciones. Pertenece a una tradición nacional orgullosa: la de quienes creen que las instrucciones son para gente sin talento.",
 "¿Para qué leer el folleto del medicamento si el vecino ya nos dijo cuántas pastillas tomar? ¿Para qué leer el contrato si el vendedor sonríe tanto? La lectura, ese hábito sospechoso, solo trae complicaciones.",
 "Así que siga así. No lea. Y cuando el mueble se desarme con la visita, no se preocupe: siempre podrá culpar al fabricante."],
 [("A3", 3, "La intención real del autor es", "criticar con ironía la costumbre de no leer instrucciones, folletos y contratos.", ["recomendar sinceramente no leer.", "vender muebles.", "explicar cómo armar un mueble."]),
  ("A2", 2, "La expresión «ese hábito sospechoso» referida a la lectura es", "irónica: el autor dice lo contrario de lo que piensa.", ["una definición literal de la lectura.", "un dato científico.", "una opinión sincera del autor."]),
  ("A3", 3, "Los ejemplos del medicamento y el contrato aportan al texto", "situaciones en las que no leer puede tener consecuencias graves, reforzando la crítica.", ["datos estadísticos sobre accidentes.", "consejos médicos.", "información sobre muebles."]),
  ("A1", 1, "Según el primer párrafo, a quienes les sobran tornillos el autor los «felicita» porque", "pertenecen, irónicamente, a la «tradición» de no leer instrucciones.", ["armaron bien el mueble.", "ahorraron dinero.", "son carpinteros profesionales."])]),
]
for tid, title, kind, genre, paras, qs in TEXTOS2:
    B.context(tid, title, "\n\n".join(paras), kind, genero=genre)
    tema = {"literario": "l-voces", "informativo": "l-intencion", "filosofico": "l-filo", "discontinuo": "l-disc"}[kind]
    for comp, n, q, a, w in qs:
        tip = {"A1": TIP_LOCAL, "A2": TIP_GLOBAL, "A3": TIP_CRIT}[comp]
        B.add(comp, tema if comp != "A1" else "l-local", n, q, a, w, "La respuesta correcta se sostiene con el texto; las demás exageran, contradicen o se salen del tema.", tip, ctx=tid)

# ============ K. MÁS CONECTORES ============
PARES2 = [("El café de Colombia es reconocido", "su producción enfrenta problemas por el clima", "contraste"), ("Se apagó la luz", "el transformador explotó", "causa"),
 ("Los estudiantes leyeron el cuento", "escribieron un final alternativo", "adición"), ("La ley fue aprobada", "entrará en vigencia en enero", "consecuencia"),
 ("Hay animales en peligro de extinción", "el oso de anteojos y la danta", "ejemplificación"), ("El autor critica el consumismo", "propone una vida más sencilla", "adición"),
 ("No había agua en el barrio", "los vecinos organizaron una olla comunitaria", "consecuencia"), ("La obra es extensa", "se lee con facilidad", "contraste"),
 ("El puente se cerró", "presentaba grietas en su estructura", "causa"), ("Todos los argumentos apuntan a lo mismo", "la reforma es necesaria", "conclusión"),
 ("Los manglares filtran el agua", "protegen la costa de tormentas", "adición"), ("Puedes participar en el concurso", "seas mayor de 15 años", "condición"),
 ("La migración de aves es un fenómeno complejo", "intervienen el clima, la comida y la reproducción", "causa"), ("El texto usa un lenguaje técnico", "está dirigido a especialistas", "reformulación"),
 ("El experimento falló", "los investigadores aprendieron mucho", "contraste"), ("El carro consume poco combustible", "contamina menos", "consecuencia"),
 ("Las tortugas regresan a la playa donde nacieron", "las cardonas en La Guajira", "ejemplificación"), ("El nivel del mar sube", "los glaciares se derriten", "causa"),
 ("La cosecha fue abundante", "los precios bajaron", "consecuencia"), ("Es un candidato joven", "tiene mucha experiencia", "contraste"),
 ("El documental muestra paisajes", "entrevista a las comunidades", "adición"), ("Se analizaron cinco variables", "edad, sexo, región, ingreso y escolaridad", "ejemplificación"),
 ("Usaremos el auditorio", "la rectoría lo autorice", "condición"), ("El poema es un soneto", "tiene catorce versos", "reformulación"),
 ("La tienda subió los precios", "las ventas no disminuyeron", "contraste"), ("Las pruebas fueron concluyentes", "el medicamento será aprobado", "consecuencia"),
 ("Las vacunas previenen enfermedades", "han salvado millones de vidas", "adición"), ("La autora usa varios recursos", "la ironía, la hipérbole y la metáfora", "ejemplificación"),
 ("No se pudo jugar el partido", "la cancha estaba inundada", "causa"), ("El acuerdo beneficia a ambas partes", "debería firmarse pronto", "conclusión")]
for a, b, rel in PARES2:
    good = R.choice(REL[rel])
    others = [R.choice(REL[r]) for r in R.sample([r for r in REL if r != rel], 3)]
    B.add("A2", "l-conect", 2, f"¿Qué conector completa mejor el enunciado? «{a} ___ {b}.»", good, others, f"Relación de {rel}: «{good}».", "Lee la oración con cada conector: solo uno conserva la lógica entre las dos ideas.")
    B.add("A2", "l-conect", 3, f"Si en «{a}, {good} {b}» se reemplaza «{good}» por «{R.choice([x for x in REL[rel] if x != good])}», el sentido", "se mantiene, porque ambos conectores expresan la misma relación.", ["cambia por completo, porque expresan relaciones opuestas.", "se vuelve una pregunta.", "pasa a expresar una condición."], f"Ambos son conectores de {rel}.", "Familias de conectores: si dos son de la misma familia, son intercambiables.")

# ============ L. VOCES Y NARRADORES ============
NARR = [("«Caminé hasta el puerto sin saber que esa sería la última vez que vería a mi padre.»", "Narrador protagonista en primera persona.", ["Narrador omnisciente en tercera persona.", "Narrador testigo en tercera persona.", "Narrador en segunda persona."]),
        ("«Marta sonreía, pero por dentro pensaba en la carta que había escondido, y su hermano, sin saberlo, temía lo mismo.»", "Narrador omnisciente, que conoce los pensamientos de varios personajes.", ["Narrador protagonista.", "Narrador testigo que solo ve lo exterior.", "Narrador en segunda persona."]),
        ("«Tú abres la puerta, tú miras el pasillo vacío, tú sabes que alguien estuvo aquí.»", "Narrador en segunda persona.", ["Narrador omnisciente.", "Narrador protagonista en primera persona.", "Narrador testigo."]),
        ("«Desde mi ventana vi a los vecinos discutir; no supe por qué, pero ella salió llorando.»", "Narrador testigo en primera persona.", ["Narrador omnisciente.", "Narrador protagonista de la discusión.", "Narrador en segunda persona."]),
        ("«El detective entró a la sala. Miró el reloj. Encendió un cigarrillo. Nadie dijo nada.»", "Narrador objetivo (cámara), que solo describe acciones externas.", ["Narrador omnisciente que revela pensamientos.", "Narrador protagonista.", "Narrador en segunda persona."])]
for t, a, w in NARR:
    B.add("A2", "l-voces", 2, f"{t} ¿Qué tipo de narrador presenta el fragmento?", a, w, "Mira la persona gramatical (yo, tú, él) y cuánto sabe el narrador.", "Narrador: ¿quién cuenta? (yo/tú/él) y ¿cuánto sabe? (todo, solo lo que ve, solo lo externo).")
VOCES = [("En un artículo se lee: «Según el ministro, la medida "+"«traerá prosperidad»; sin embargo, los gremios advierten que aumentará el desempleo».", "Se contrastan la voz del ministro y la de los gremios, con posiciones opuestas.", ["Solo aparece la voz del autor.", "El ministro y los gremios están de acuerdo.", "La voz principal es la de los desempleados."]),
         ("En una crónica: «"+"“Aquí nunca llegó el Estado”, dice doña Rosa mientras cocina. El último censo, sin embargo, registra una escuela y un puesto de salud en la vereda».", "La voz testimonial de doña Rosa se contrasta con un dato oficial.", ["Doña Rosa y el censo dicen lo mismo.", "Solo habla el periodista.", "El censo es la voz de doña Rosa."]),
         ("En un ensayo: «Algunos dirán que el arte no sirve para nada. A ellos les respondo que tampoco sirve para nada la risa, y nadie quiere vivir sin ella».", "El autor anticipa una voz contraria para refutarla.", ["El autor está de acuerdo en que el arte no sirve.", "No hay ninguna voz distinta a la del autor.", "La voz contraria es la del autor."])]
for t, a, w in VOCES:
    B.add("A2", "l-voces", 3, f"{t} ¿Cómo se relacionan las voces presentes en el fragmento?", a, w, "Identifica quién habla en cada parte y qué postura tiene.", "Las comillas, los «según» y los «dice» marcan voces distintas a la del autor.")

# ============ M. MÁS FALACIAS ============
EJ2 = [("Si el alcalde no puede arreglar los huecos, tampoco podrá manejar la seguridad; mejor que renuncie.", "generalización apresurada"),
       ("Esa teoría la propuso alguien que nunca fue a la universidad, así que no puede ser cierta.", "ad hominem"),
       ("Las personas que no reciclan odian el planeta.", "hombre de paja"),
       ("Si no apruebas este examen, nunca entrarás a la universidad, no tendrás trabajo y vivirás en la calle.", "pendiente resbaladiza"),
       ("Todos mis amigos ya tienen ese celular; debe ser el mejor.", "apelación a la mayoría (ad populum)"),
       ("Un cantante famoso afirma que la Tierra es plana; eso hay que tenerlo en cuenta.", "falsa autoridad"),
       ("Después de instalar la antena, varios vecinos se enfermaron: la antena los enfermó.", "post hoc (falsa causa)"),
       ("Piensa en los animalitos sufriendo: no hay ningún argumento que valga contra eso.", "apelación a la emoción"),
       ("O cancelamos el paseo o alguien se va a accidentar.", "falsa dicotomía"),
       ("El candidato miente porque es un mentiroso.", "petición de principio")]
for ej, f in EJ2:
    w = R.sample([x for x in FAL if x != f], 3)
    B.add("A3", "l-falacias", 3, f"«{ej}» ¿Qué tipo de falacia comete este argumento?", f[0].upper()+f[1:], [x[0].upper()+x[1:] for x in w], f"{f}: {FAL[f]}.", "Aprende 5 falacias reina: ad hominem, hombre de paja, falsa dicotomía, generalización apresurada y post hoc.")

# ============ N. FORTALECER / DEBILITAR ============
FD = [("Los estudiantes que desayunan rinden más en las primeras clases.", "Un estudio con 2.000 estudiantes encontró mejores puntajes matutinos en quienes desayunaron, controlando el nivel socioeconómico.", "Un estudiante que no desayunó obtuvo la mejor nota del curso."),
      ("Las ciclovías reducen la accidentalidad de ciclistas.", "En tres ciudades, los accidentes de ciclistas bajaron un 30 % en las vías donde se construyeron ciclovías.", "Un ciclista sufrió un accidente en una ciclovía recién construida."),
      ("Leer en voz alta a los niños mejora su vocabulario.", "Niños a quienes se les leyó a diario durante un año mostraron mayor vocabulario que un grupo comparable sin lectura.", "A un niño le leían todas las noches y aun así tenía poco vocabulario."),
      ("El uso de pantallas antes de dormir afecta la calidad del sueño.", "Un experimento mostró que la luz azul retrasa la producción de melatonina en adolescentes.", "Una persona usa el celular antes de dormir y dice dormir bien."),
      ("Plantar árboles en la ciudad reduce la temperatura de las calles.", "Mediciones térmicas muestran calles arborizadas hasta 4 °C más frescas que calles sin árboles.", "Una calle con árboles registró un día muy caluroso.")]
for tesis, fuerte, debil in FD:
    B.add("A3", "l-falacias", 3, f"Un autor sostiene: «{tesis}» ¿Qué evidencia FORTALECE más esta afirmación?", fuerte, [debil, "La opinión de un famoso que está de acuerdo.", "Una frase célebre sobre el tema."], "La evidencia fuerte es sistemática, amplia y comparativa; un caso aislado no prueba ni refuta una tendencia.", "Un solo caso (anécdota) NO fortalece ni debilita una afirmación general tanto como un estudio amplio.")
    B.add("A3", "l-falacias", 3, f"Un autor sostiene: «{tesis}» Alguien responde con este caso: «{debil}» ¿Es una buena refutación?", "No, porque un caso aislado no invalida una tendencia general basada en muchos datos.", ["Sí, porque un solo contraejemplo demuestra que la afirmación es falsa.", "Sí, porque los casos personales son la mejor evidencia.", "No, porque el caso fortalece la afirmación."], "Las afirmaciones sobre tendencias admiten excepciones.", "Afirmación general ≠ afirmación universal («siempre/todos»). Solo las universales caen con un contraejemplo.")

# ============ O. RESUMEN Y TÍTULO POR TEXTO ============
RES = {"t-rio": ("Una mujer vuelve al río de su infancia, lo encuentra deteriorado y descubre que aún «habla» para quien lo escucha.", "Memoria y deterioro de un río"),
 "t-algoritmo": ("Los algoritmos priorizan retener nuestra atención y la escuela debería enseñar a leerlos críticamente.", "Lo que el algoritmo elige por nosotros"),
 "t-caverna": ("La alegoría de la caverna muestra que conocer implica liberarse de creencias cómodas y exige valor ante los demás.", "Salir de la caverna: el costo de conocer"),
 "t-tabla-lectura": ("La mayoría de los estudiantes encuestados lee poco, por falta de tiempo o preferencia por pantallas, y los lectores frecuentes suelen tener lectores en casa.", "Cuánto y por qué leen los estudiantes"),
 "t-poema": ("Un hablante enumera los objetos que deja una persona ausente y se siente él mismo sin lugar.", "Lo que queda cuando alguien se va"),
 "t-agua-bogota": ("El agua urbana depende de los páramos y algunos municipios empiezan a pagar a campesinos por conservarlos, en medio de debates.", "El páramo, origen olvidado del agua"),
 "t-kant": ("Kant llama a pensar por uno mismo, superando la comodidad de delegar el juicio en otros.", "La valentía de pensar por cuenta propia"),
 "t-carta": ("El consejo estudiantil pide ampliar el descanso y propone cómo compensar el tiempo.", "Solicitud para ampliar el descanso"),
 "t-teatro": ("Una madre y su hija discuten, con tensión contenida, la herencia y la ausencia del hermano.", "Lo que se dice y se calla de una herencia"),
 "t-sueño": ("El sueño cumple funciones vitales y el reloj biológico adolescente justifica revisar los horarios escolares, aunque haya obstáculos.", "Por qué los adolescentes necesitan dormir más tarde"),
 "t-caricatura": ("Un comité «para la diversidad» formado por hombres idénticos excluye a quien podría aportar otra mirada.", "La diversidad que no se sienta a la mesa"),
 "t-mill": ("El principio del daño limita la libertad solo para proteger a otros, aunque definir el «daño» sigue en debate.", "Hasta dónde llega mi libertad"),
 "t-mito": ("El maíz llega como regalo condicionado al trabajo comunitario, y su cosecha depende de la unión del pueblo.", "La semilla que exige trabajar juntos"),
 "t-ia-escuela": ("Las herramientas de redacción no deben prohibirse, pero sí obligan a evaluar el proceso de pensar y no solo el producto.", "Evaluar el proceso en tiempos de máquinas que escriben"),
 "t-aristoteles": ("La virtud es un hábito de elegir el término medio adecuado, guiado por la prudencia y formado con la práctica.", "La virtud se practica"),
 "t-noticia": ("El Concejo aprobó una ciclovía para reducir accidentes, mientras comerciantes reclaman falta de consulta.", "Ciclovía aprobada entre apoyos y reclamos"),
 "t-sartre": ("Para Sartre, el ser humano se define por sus elecciones y es plenamente responsable de ellas, aunque intente escapar con la mala fe.", "La libertad que no podemos evitar"),
 "t-grafica-agua": ("El consumo bajó tras una campaña de ahorro, pero los datos no permiten afirmar un efecto definitivo.", "¿Funcionó la campaña de ahorro de agua?"),
 "t-bus": ("Un conductor silencioso revela su afecto por una pasajera cuando ella deja de subir al bus.", "Los afectos de la rutina"),
 "t-encuesta-sesgo": ("Una estadística deportiva es engañosa porque la muestra no representa a la población: sesgo de selección.", "¿A quién le preguntaron?"),
 "t-locke": ("Locke funda la propiedad en el trabajo con límites de uso y suficiencia, que el dinero luego debilitó.", "Trabajo, propiedad y sus límites"),
 "t-infog-sueno": ("La infografía indica horas de sueño por edad, señales de falta de sueño y recomienda apagar pantallas.", "Cuánto dormir según la edad"),
 "t-columna-humor": ("Con ironía, el autor critica la costumbre de no leer instrucciones, folletos y contratos.", "Elogio irónico de no leer")}
keys = list(RES)
for k in keys:
    if k not in B.ctx: continue
    resumen, titulo = RES[k]
    otros = [RES[x] for x in R.sample([x for x in keys if x != k], 3)]
    B.add("A2", "l-estruct", 2, "¿Cuál es el mejor resumen del texto?", resumen, [o[0] for o in otros], "Un buen resumen recoge la idea global del texto, no un detalle ni otro tema.", TIP_GLOBAL, ctx=k)
    B.add("A2", "l-estruct", 2, "¿Qué título sería más adecuado para el texto?", titulo, [o[1] for o in otros], "El título adecuado anticipa el tema central y la postura del texto.", "El mejor título es el que podría ir sobre TODO el texto, no sobre un párrafo.", ctx=k)

VOC2 = [("La sequía fue tan <pertinaz> que los ríos desaparecieron.", "persistente", ["breve", "suave", "inesperada"]),
        ("El escritor tiene un estilo <conciso>: dice mucho en pocas palabras.", "breve y preciso", ["confuso", "extenso", "vulgar"]),
        ("Su actitud <altruista> lo llevó a donar sus ahorros.", "generosa con los demás", ["egoísta", "tímida", "agresiva"]),
        ("El testigo dio una versión <incoherente> de los hechos.", "sin lógica ni conexión", ["muy detallada", "creíble", "breve"]),
        ("Los manifestantes exigieron <reivindicaciones> laborales.", "reclamos de derechos", ["vacaciones", "castigos", "disculpas"]),
        ("El científico formuló una hipótesis <plausible>.", "razonable, admisible", ["absurda", "comprobada", "secreta"]),
        ("El pueblo es <autóctono> de esta región.", "originario del lugar", ["extranjero", "nómada", "moderno"]),
        ("Fue una decisión <unánime> del jurado.", "de todos sin excepción", ["dividida", "secreta", "apresurada"]),
        ("El documento tiene un carácter <vinculante>.", "obligatorio de cumplir", ["opcional", "informal", "antiguo"]),
        ("La obra <satiriza> a la élite política.", "critica burlándose", ["elogia", "ignora", "describe con neutralidad"]),
        ("La ponente fue muy <elocuente>.", "capaz de expresarse con fluidez y persuasión", ["callada", "desordenada", "aburrida"]),
        ("El barrio sufrió un <hacinamiento> grave.", "exceso de personas en poco espacio", ["abandono total", "inundación", "silencio"]),
        ("La propuesta parece <utópica>.", "ideal pero difícil de realizar", ["práctica", "peligrosa", "antigua"]),
        ("El análisis fue <somero>.", "superficial", ["profundo", "extenso", "técnico"]),
        ("El funcionario actuó con <negligencia>.", "descuido en sus deberes", ["rapidez", "honestidad", "valentía"])]
for s_, a, w in VOC2:
    word = s_[s_.index("<") + 1:s_.index(">")]
    B.add("A1", "l-local", 2, f"En «{s_.replace('<', '').replace('>', '')}», la palabra «{word}» puede reemplazarse por", a, w, f"«{word}» = {a}.", "Reemplaza la palabra por cada opción: la correcta conserva el sentido de toda la oración.")

print("lec", B.dump("out/lec.json"))
