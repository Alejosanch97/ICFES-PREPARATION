from base import Q, ctx
A = "lec"

# ---------- 1. Literario ----------
x = ctx("rl-cine", "La última función del cine Royal", "literario", """
El día que anunciaron el cierre del cine Royal, mi padre se puso la chaqueta de los domingos, aunque era martes. «Hay que despedirse de los lugares como de las personas», dijo, y no volvió a hablar en todo el camino.

La taquilla seguía oliendo a crispetas viejas y a lluvia. Don Arcadio, el proyeccionista, nos recibió con la misma linterna con la que durante cuarenta años había señalado las butacas libres. Ya no quedaban butacas que señalar: casi todas estaban rotas o vendidas a un restaurante del centro. Nos sentamos en la fila siete, la única entera, como si alguien la hubiera guardado para nosotros.

La película era una de vaqueros que mi padre había visto de niño. Él no miraba la pantalla; miraba el haz de luz que salía de la cabina y atravesaba el polvo del aire. «Ahí está todo», murmuró. Yo pensé que se refería a la película. Años después entendí que hablaba de otra cosa: de su madre que lo llevaba los sábados, del primer beso en la oscuridad, de los domingos en que el país parecía caber en una sala de barrio.

Cuando se encendieron las luces, don Arcadio apagó el proyector con una lentitud de sacerdote. Nadie aplaudió. Afuera, un letrero nuevo ya anunciaba: «Próximamente: parqueadero».
""")
Q("rl-001", "A1", "l-literario", 1, "En el primer párrafo, el hecho de que el padre se ponga «la chaqueta de los domingos, aunque era martes» sugiere que", [
  "él considera la visita al cine una ocasión especial y solemne.", "él no sabía en qué día de la semana estaba.", "el cine exigía ropa formal para entrar.", "la familia solo tenía ropa de domingo."],
  "La ropa de domingo en un martes marca la importancia del momento; la frase siguiente («hay que despedirse de los lugares como de las personas») lo confirma.",
  "En textos literarios, un detalle «raro» casi siempre es un símbolo: pregúntate qué emoción o valor representa.", x)
Q("rl-002", "A2", "l-literario", 2, "La expresión «Ahí está todo», dicha por el padre mientras mira el haz de luz, se refiere principalmente a", [
  "los recuerdos y vivencias que el cine guarda para él.", "la película de vaqueros que estaba en la pantalla.", "el polvo acumulado en la sala abandonada.", "la cabina en la que trabajaba don Arcadio."],
  "El narrador aclara que «años después» entendió que su padre hablaba de su madre, el primer beso y los domingos: memorias, no la película.",
  "Cuando el narrador corrige su propia interpretación («yo pensé… años después entendí»), la respuesta está en la corrección.", x)
Q("rl-003", "A2", "l-voces", 2, "¿Desde qué perspectiva se narra el texto?", [
  "La de un hijo que recuerda una experiencia vivida con su padre.", "La de don Arcadio, que cuenta el cierre del cine.", "La de un narrador que no participa en los hechos y lo sabe todo.", "La del padre, que recuerda su infancia."],
  "El narrador usa primera persona («mi padre», «nos sentamos», «yo pensé») y participa en los hechos como hijo.",
  "Busca pronombres: «yo/mi/nos» = narrador protagonista o testigo. Luego pregunta: ¿quién es en la historia?", x)
Q("rl-004", "A2", "l-literario", 3, "La comparación «apagó el proyector con una lentitud de sacerdote» le da a la escena un tono", [
  "ceremonial, como si se cerrara un rito.", "humorístico, porque ridiculiza al proyeccionista.", "de suspenso, porque anticipa un peligro.", "técnico, porque explica cómo funciona un proyector."],
  "La imagen del sacerdote asocia el gesto con un ritual: es el final solemne de algo valioso.",
  "Comparaciones (como, igual que, con… de): traslada las cualidades del segundo término al primero.", x)
Q("rl-005", "A3", "l-literario", 3, "El letrero final «Próximamente: parqueadero» funciona en el relato como", [
  "un contraste irónico entre el valor afectivo del cine y su reemplazo por un uso puramente práctico.", "una información para que el lector sepa dónde estacionar.", "una prueba de que el padre estaba de acuerdo con el cierre.", "un anuncio de la próxima película que proyectará el Royal."],
  "Después de una escena cargada de memoria, el letrero muestra con ironía que el lugar se convierte en algo sin significado emocional.",
  "Los finales cortos y secos suelen ser irónicos: compáralos con todo lo anterior.", x)
Q("rl-006", "A1", "l-local", 1, "Según el texto, ¿por qué se sentaron en la fila siete?", [
  "Porque era la única fila que seguía entera.", "Porque era la fila favorita del padre desde niño.", "Porque don Arcadio la había reservado para ellos.", "Porque desde allí se veía mejor el haz de luz."],
  "El texto dice: «la única entera». Lo de «como si alguien la hubiera guardado» es una impresión, no un hecho.",
  "«Como si» introduce una suposición, no un hecho: no la confundas con la causa real.", x)

# ---------- 2. Informativo / ensayo ----------
x = ctx("rl-calor", "Islas de calor: cuando la ciudad se cocina a sí misma", "informativo", """
Quien camina al mediodía por una avenida sin árboles y luego entra a un parque arborizado siente una diferencia que no es imaginaria: la temperatura puede variar varios grados en pocas cuadras. Los urbanistas llaman a este fenómeno «isla de calor urbana».

La explicación es sencilla. El asfalto y el concreto absorben la radiación solar durante el día y la liberan lentamente durante la noche; además, los edificios altos dificultan la circulación del viento y los motores y aires acondicionados expulsan calor adicional. En cambio, la vegetación da sombra y, al transpirar, enfría el aire que la rodea.

Sin embargo, sería un error pensar que basta con sembrar árboles. Un árbol joven tarda años en ofrecer sombra suficiente, y en barrios densos no siempre hay espacio para él. Por eso, varias ciudades combinan estrategias: techos pintados de colores claros, pavimentos que reflejan más luz, corredores verdes que conectan parques y normas que obligan a las nuevas construcciones a dejar zonas permeables.

El problema no es solo de comodidad. Las olas de calor afectan sobre todo a adultos mayores, a trabajadores que pasan el día en la calle y a familias que viven en viviendas sin ventilación. En otras palabras, el calor urbano también es un asunto de equidad: no todos los habitantes de una ciudad tienen la misma sombra.
""")
Q("rl-007", "A2", "l-estruct", 2, "¿Cuál de los siguientes enunciados sintetiza mejor el texto?", [
  "Las islas de calor urbanas se explican por los materiales y el diseño de las ciudades, requieren estrategias combinadas y afectan más a ciertos grupos.", "Sembrar árboles es la única solución real para enfriar las ciudades.", "Los aires acondicionados son la principal causa del calentamiento global.", "Los parques son lugares agradables para caminar al mediodía."],
  "Una buena síntesis recoge causa (materiales, viento, motores), soluciones combinadas y la dimensión de equidad. Las demás toman un detalle o lo contradicen.",
  "Para «sintetiza mejor»: la opción debe cubrir TODOS los párrafos, no solo uno.", x)
Q("rl-008", "A2", "l-conect", 2, "La expresión «Sin embargo», al inicio del tercer párrafo, introduce", [
  "una objeción a la idea de que sembrar árboles sea suficiente.", "un ejemplo de cómo funcionan los árboles.", "una consecuencia de las islas de calor.", "una conclusión del texto."],
  "Antes se dijo que la vegetación enfría; «sin embargo» advierte que eso solo no basta (contraste/objeción).",
  "Semáforo: «sin embargo, pero, no obstante» = luz ROJA, viene un contraste con lo anterior.", x)
Q("rl-009", "A3", "l-estruct", 3, "En el último párrafo, el autor afirma que el calor urbano «también es un asunto de equidad» porque", [
  "sus efectos recaen con más fuerza sobre personas con menos recursos o más expuestas.", "todas las personas sufren el calor de la misma manera.", "los árboles se siembran solo en los barrios ricos.", "la equidad depende del clima de cada ciudad."],
  "El autor menciona adultos mayores, trabajadores en la calle y viviendas sin ventilación: grupos más vulnerables.",
  "Cuando el autor dice «en otras palabras», está reformulando: la respuesta resume lo que acaba de decir.", x)
Q("rl-010", "A1", "l-local", 1, "Según el texto, ¿cuál de las siguientes NO es una causa de las islas de calor?", [
  "La transpiración de la vegetación.", "La absorción de radiación por el asfalto.", "Los edificios que bloquean el viento.", "El calor que expulsan motores y aires acondicionados."],
  "La transpiración de las plantas ENFRÍA el aire; las otras tres son causas mencionadas.",
  "En preguntas con NO, marca cada opción con ✓ o ✗ según el texto; la respuesta es la única ✗.", x)
Q("rl-011", "A3", "l-intencion", 2, "La intención principal del autor es", [
  "explicar un fenómeno urbano y mostrar que su solución exige varias medidas.", "convencer a los lectores de mudarse a barrios con parques.", "narrar su experiencia caminando por la ciudad.", "denunciar a las empresas constructoras."],
  "El texto es expositivo-argumentativo: explica causas y propone que las soluciones deben combinarse.",
  "Intención = verbo: ¿narrar, explicar, convencer, denunciar? Mira qué hace la mayoría del texto.", x)
Q("rl-012", "A3", "l-falacias", 3, "¿Cuál de las siguientes afirmaciones contradice lo planteado en el texto?", [
  "Basta con sembrar árboles en cada calle para resolver el problema del calor urbano.", "Los pavimentos claros pueden ayudar a reducir el calor.", "Los adultos mayores son vulnerables a las olas de calor.", "La vegetación ayuda a enfriar el aire."],
  "El tercer párrafo dice explícitamente que «sería un error pensar que basta con sembrar árboles».",
  "Contradicción = la opción dice lo contrario de una idea explícita del autor. Busca frases como «sería un error».", x)

# ---------- 3. Filosófico ----------
x = ctx("rl-castigo", "¿Para qué sirve castigar?", "filosofico", """
Existen dos maneras clásicas de justificar el castigo. La primera mira hacia atrás: castigamos porque alguien hizo algo malo y merece pagar por ello; la pena es una respuesta justa a la falta cometida. La segunda mira hacia adelante: castigamos para evitar que el daño se repita, ya sea porque el castigado aprende o porque los demás, al verlo, se abstienen de imitarlo.

Cada posición tiene un punto débil. Si solo importa el merecimiento, podríamos castigar aunque el castigo no produjera ningún bien, lo que parece una venganza con buenas maneras. Si solo importa la utilidad, podríamos castigar a un inocente siempre que eso asustara a los demás, lo que resulta inaceptable.

Por eso, muchos pensadores proponen una combinación: solo puede castigarse a quien es culpable, pero la pena debe tener además un propósito razonable, como reparar el daño o proteger a la comunidad. Así, el merecimiento pone el límite y la utilidad da la dirección.
""")
Q("rl-013", "A2", "l-filo", 2, "Según el texto, la diferencia entre las dos justificaciones del castigo es que", [
  "una se basa en lo que la persona hizo y la otra en las consecuencias futuras del castigo.", "una castiga a los culpables y la otra a los inocentes.", "una es antigua y la otra es moderna.", "una la defienden los jueces y la otra los profesores."],
  "Mirar «hacia atrás» = merecimiento por la falta; mirar «hacia adelante» = prevenir daños futuros.",
  "En textos filosóficos, ubica las POSTURAS y qué criterio usa cada una. Haz una tabla de dos columnas.", x)
Q("rl-014", "A3", "l-filo", 3, "El autor considera que justificar el castigo solo por su utilidad es problemático porque", [
  "permitiría castigar a un inocente si con ello se intimida a otros.", "nunca produce ningún beneficio para la sociedad.", "convierte el castigo en una venganza.", "impide que los culpables reparen el daño."],
  "Esa es la debilidad que el texto atribuye a la postura utilitaria; la «venganza con buenas maneras» es la crítica a la otra postura.",
  "Cuidado con cruzar las críticas: cada objeción del texto va dirigida a una postura específica.", x)
Q("rl-015", "A2", "l-filo", 3, "La frase «el merecimiento pone el límite y la utilidad da la dirección» significa que", [
  "solo se castiga a quien es culpable, y el castigo debe buscar un fin provechoso.", "el castigo debe ser lo más útil posible, sin importar la culpa.", "el merecimiento y la utilidad son la misma cosa.", "no es necesario castigar si el daño ya ocurrió."],
  "El párrafo final explica la combinación: culpabilidad como condición (límite) y propósito razonable (dirección).",
  "Las frases-resumen del final de un texto filosófico condensan la tesis: tradúcela parte por parte.", x)
Q("rl-016", "A3", "l-falacias", 3, "¿Cuál de los siguientes casos ilustra mejor la postura que «mira hacia atrás»?", [
  "Un juez impone una multa a un conductor porque violó la norma, aunque la multa no cambie su conducta.", "Un colegio sanciona a un estudiante para que los demás no copien en los exámenes.", "Una ciudad instala cámaras para prevenir robos futuros.", "Un entrenador deja en la banca a un jugador para que mejore su disciplina."],
  "La multa se justifica solo por la falta cometida (merecimiento), no por sus efectos futuros. Las otras opciones buscan prevenir o enseñar.",
  "Para «ilustra mejor»: aplica la definición del texto a cada caso, como un filtro.", x)
Q("rl-017", "A3", "l-filo", 2, "¿Cuál es la tesis del autor?", [
  "Una justificación adecuada del castigo combina el merecimiento con un propósito útil.", "El castigo nunca está justificado.", "Solo la utilidad justifica el castigo.", "Castigar es siempre una forma de venganza."],
  "La tesis aparece en el último párrafo, después de criticar cada postura por separado.",
  "Estructura frecuente: postura A, postura B, críticas, y al final la propuesta del autor = tesis.", x)

# ---------- 4. Discontinuo (infografía) ----------
x = ctx("rl-motos", "Infografía: siniestros viales en una ciudad (año 2025)", "discontinuo", """
La siguiente infografía resume los siniestros viales reportados en una ciudad colombiana durante 2025.

• Vehículos registrados: 1.200.000. De ellos, 480.000 son motocicletas (40 %).
• Personas fallecidas en siniestros viales: 300.
• Distribución de fallecidos por tipo de usuario: motociclistas 54 %, peatones 30 %, ciclistas 9 %, ocupantes de carro 7 %.
• Hora con más siniestros: entre las 6:00 p. m. y las 9:00 p. m.
• Mensaje de la campaña: «El casco no es para la policía, es para tu cabeza».
""", g={"type": "bar", "title": "Fallecidos por tipo de usuario (%)", "labels": ["Motociclistas", "Peatones", "Ciclistas", "Ocupantes de carro"], "values": [54, 30, 9, 7], "unit": "%"})
Q("rl-018", "A1", "l-disc", 1, "Según la infografía, ¿cuántas personas que iban en motocicleta murieron en 2025?", [
  "162", "54", "240", "480"],
  "54 % de 300 = 0,54 × 300 = 162.",
  "En infografías: identifica el TOTAL al que se aplica el porcentaje (aquí, los 300 fallecidos, no los vehículos).", x)
Q("rl-019", "A2", "l-disc", 2, "Al comparar los datos, es correcto afirmar que los motociclistas", [
  "representan una proporción de fallecidos mayor que la proporción de motos en el parque automotor.", "son la mayoría de los vehículos registrados en la ciudad.", "mueren menos que los peatones.", "causan el 54 % de los siniestros."],
  "Las motos son 40 % de los vehículos, pero los motociclistas son 54 % de los fallecidos. La infografía no dice quién causa los siniestros.",
  "Cuidado con el salto «fallecidos» → «causantes»: la infografía solo informa víctimas.", x)
Q("rl-020", "A3", "l-disc", 3, "¿Qué propósito cumple el mensaje «El casco no es para la policía, es para tu cabeza»?", [
  "Persuadir a los motociclistas de usar el casco por su propia seguridad y no por evitar multas.", "Informar cuántos motociclistas usan casco.", "Criticar a la policía por imponer multas.", "Explicar por qué hay más siniestros en la noche."],
  "El eslogan cambia la razón para usar el casco: de la obligación externa al autocuidado. Es persuasivo.",
  "Los lemas de campaña son persuasivos: pregúntate qué conducta quieren cambiar y por qué razón.", x)
Q("rl-021", "A3", "l-disc", 3, "¿Cuál de las siguientes conclusiones NO puede sacarse de la infografía?", [
  "La mayoría de los siniestros de la noche los causan motociclistas sin casco.", "Entre peatones y ciclistas suman el 39 % de los fallecidos.", "Las motocicletas son menos de la mitad de los vehículos registrados.", "Los ocupantes de carro son el grupo con menos fallecidos."],
  "La infografía no relaciona la hora con el tipo de vehículo ni con el uso de casco. Las otras tres se verifican con los datos.",
  "Conclusión válida = sale SOLO de los datos. Si necesitas «inventar» un cruce de datos, no se puede concluir.", x)

# ---------- 5. Caricatura ----------
x = ctx("rl-carica", "Caricatura: la reunión virtual", "discontinuo", """
Descripción de la caricatura: Una familia de cuatro personas está sentada a la mesa del comedor. Cada uno mira la pantalla de su celular. En la pared hay un cuadro que dice «Hogar, dulce hogar». El perro, debajo de la mesa, sostiene en la boca una tableta en la que se lee: «¿Alguien quiere salir a caminar? (1 me gusta)».
""")
Q("rl-022", "A2", "l-disc", 2, "¿Cuál de los siguientes enunciados describe mejor la caricatura?", [
  "Critica con humor que la tecnología reemplace la comunicación directa en la familia.", "Muestra una familia feliz que comparte la cena.", "Promueve el uso de tabletas para las mascotas.", "Informa sobre el número de celulares que hay en un hogar."],
  "El contraste entre «Hogar, dulce hogar» y todos mirando pantallas, más el perro pidiendo atención por una red social, es una crítica humorística.",
  "Caricatura = crítica + humor. Busca el CONTRASTE (letrero vs. lo que pasa) y ahí está el mensaje.", x)
Q("rl-023", "A3", "l-intertext", 3, "¿En cuál de los siguientes contextos se inscribe mejor la caricatura?", [
  "Un debate sobre el uso excesivo de los dispositivos móviles en la vida cotidiana.", "Una campaña de adopción de mascotas.", "Un informe sobre el precio de los celulares.", "Una discusión sobre los horarios de comida en Colombia."],
  "El tema de fondo es cómo los dispositivos afectan la convivencia; ese es el debate al que pertenece.",
  "Para «contexto»: no te quedes en los objetos (perro, mesa), busca el TEMA que discute la imagen.", x)
Q("rl-024", "A3", "l-intencion", 2, "El detalle del perro que publica «¿Alguien quiere salir a caminar? (1 me gusta)» sugiere que", [
  "hasta la mascota debe recurrir a una pantalla para que la familia le preste atención.", "los perros saben usar redes sociales.", "la familia saca al perro a caminar todos los días.", "el perro está enfermo y necesita ayuda."],
  "Es una exageración humorística: la única forma de llamar la atención es la pantalla, y aun así tiene apenas un «me gusta».",
  "En humor gráfico la exageración no se toma literal: pregúntate qué EXAGERA y qué quiere mostrar.", x)

# ---------- 6. Columna de opinión ----------
x = ctx("rl-tareas", "Menos tareas, más preguntas", "informativo", """
Cada noche, millones de estudiantes repiten en sus casas ejercicios que ya hicieron en clase. Los padres se convierten en profesores improvisados y las familias discuten por cuadernos sin terminar. Defensores de las tareas dirán que crean hábitos de estudio. Puede ser. Pero un hábito que se cumple con fastidio y a medianoche difícilmente forma disciplina; forma, más bien, la costumbre de copiar.

No propongo eliminar todo trabajo fuera del aula. Propongo cambiar su naturaleza. En lugar de veinte ejercicios idénticos, una pregunta que obligue a observar el barrio, entrevistar a un abuelo o leer una noticia y discutirla en clase. Una tarea así no se puede copiar del compañero, porque nadie tiene el mismo abuelo.

Los países con mejores resultados en las pruebas internacionales no son, por cierto, los que más tareas asignan. Quizá sea hora de medir el aprendizaje por la calidad de las preguntas y no por el peso de las mochilas.
""")
Q("rl-025", "A3", "l-estruct", 2, "¿Cuál es la tesis que defiende el autor?", [
  "Las tareas deben transformarse en actividades significativas en lugar de ejercicios repetitivos.", "Las tareas deben eliminarse por completo.", "Las tareas crean hábitos de estudio valiosos.", "Los padres deben ayudar más a sus hijos con las tareas."],
  "El autor aclara «No propongo eliminar… Propongo cambiar su naturaleza».",
  "Cuidado con la tesis «exagerada»: si el autor dice «no propongo X», la opción X es la trampa.", x)
Q("rl-026", "A3", "l-falacias", 3, "¿Cuál de los siguientes enunciados expresa un juicio de valor presente en el texto?", [
  "«un hábito que se cumple con fastidio y a medianoche difícilmente forma disciplina».", "«millones de estudiantes repiten en sus casas ejercicios».", "«los padres se convierten en profesores improvisados».", "«una pregunta que obligue a observar el barrio»."],
  "Es una valoración del autor sobre lo que forma o no disciplina; las otras opciones describen hechos o propuestas.",
  "Juicio de valor = opinión que califica (bueno/malo, difícilmente, mejor). Un hecho se puede verificar.", x)
Q("rl-027", "A2", "l-voces", 3, "En el primer párrafo, la expresión «Puede ser» muestra que el autor", [
  "concede parcialmente el argumento contrario antes de refutarlo.", "está totalmente de acuerdo con los defensores de las tareas.", "no tiene una opinión sobre el tema.", "cambia de tema bruscamente."],
  "Es una concesión: acepta por un momento la idea del otro y enseguida la discute con «Pero…».",
  "Estrategia de concesión: «Es cierto que…/Puede ser… pero…». Lo importante viene después del pero.", x)
Q("rl-028", "A3", "l-falacias", 3, "El dato sobre los países con mejores resultados se usa en el texto para", [
  "apoyar la idea de que más tareas no garantizan mejor aprendizaje.", "demostrar que las tareas son la causa del bajo rendimiento.", "mostrar que en esos países no existen las tareas.", "comparar el peso de las mochilas entre países."],
  "El autor lo usa como evidencia a favor de su tesis, aunque no prueba una causa (sería un salto lógico afirmarlo).",
  "Distingue «apoya» de «demuestra»: un dato correlacional apoya una idea pero no prueba causalidad.", x)
Q("rl-029", "A3", "l-falacias", 3, "¿Cuál de las siguientes afirmaciones debilitaría la propuesta del autor?", [
  "Un estudio muestra que las tareas de investigación en casa aumentan la desigualdad, porque no todos los estudiantes tienen apoyo familiar.", "Muchos estudiantes copian las tareas de sus compañeros.", "Los padres discuten con sus hijos por los cuadernos.", "Las pruebas internacionales evalúan la comprensión."],
  "La propuesta (entrevistar, observar, investigar en casa) depende del entorno familiar; si eso aumenta la desigualdad, la propuesta pierde fuerza.",
  "«Debilita» = un dato que ataca un supuesto de la propuesta. Pregúntate: ¿qué necesita ser cierto para que la propuesta funcione?", x)
Q("rl-030", "A1", "l-local", 2, "En el texto, la palabra «naturaleza» en «cambiar su naturaleza» puede reemplazarse, sin cambiar el sentido, por", [
  "carácter.", "paisaje.", "ecología.", "origen."],
  "Aquí «naturaleza» significa la esencia o carácter de las tareas, no el medio ambiente.",
  "Vocabulario en contexto: reemplaza cada opción en la frase y lee en voz alta. La que conserva el sentido gana.", x)
