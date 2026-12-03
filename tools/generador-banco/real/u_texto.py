from base import Q, ctx
C, T = "AT", "u-texto"
HT = "UNAL: todo lo que preguntan sobre el texto se responde con el texto. Vuelve al párrafo exacto antes de elegir."
HI = "En la UNAL el texto es la excusa para preguntar de todo: identifica qué área pide la pregunta (química, mate, historia…) y usa el dato del texto."
HV = "Vocabulario: reemplaza la palabra por cada opción y lee la frase completa. Si cambia el sentido, descártala."

x = ctx("u-cacao", "El cacao: de bebida sagrada a barra de chocolate", "informativo", """
Mucho antes de convertirse en golosina, el cacao fue una bebida reservada a gobernantes y guerreros. Los olmecas, y después los mayas y los mexicas, molían sus semillas tostadas, las mezclaban con agua, maíz y ají, y obtenían una bebida amarga y espumosa. Para los mexicas, las semillas eran tan valiosas que se usaban como moneda: con cien de ellas, según algunas crónicas, podía comprarse un pavo.

Cuando los españoles llevaron el cacao a Europa en el siglo XVI, la bebida cambió de sabor. Se le añadió azúcar y canela, y se sirvió caliente. Durante casi tres siglos fue un lujo de la nobleza. Solo en el siglo XIX, con la invención de la prensa hidráulica, fue posible separar la manteca de cacao del resto de la semilla y producir chocolate sólido a gran escala.

El proceso empieza en el árbol. El cacao crece en climas cálidos y húmedos, entre los 20 grados de latitud norte y sur, generalmente por debajo de los 1.200 metros de altura. Sus frutos, llamados mazorcas, se abren a mano; las semillas, cubiertas por una pulpa blanca y dulce, se dejan fermentar entre cinco y siete días. Durante la fermentación, levaduras y bacterias transforman los azúcares de la pulpa en alcohol y luego en ácido acético; el calor que se produce, que puede superar los 45 °C, mata el germen de la semilla y desencadena las reacciones que darán origen al aroma. Después, las semillas se secan al sol hasta que pierden cerca de la mitad de su peso.

Colombia produce alrededor de 60.000 toneladas de cacao al año, la mayor parte en fincas familiares de Santander, Antioquia, Arauca y Huila. Aunque representa menos del 2 % de la producción mundial, el cacao colombiano es reconocido como «fino de sabor y aroma», una categoría que solo alcanza una pequeña parte del cacao del planeta y que se paga mejor. Para muchas regiones afectadas por el conflicto armado, además, el cacao se ha convertido en una alternativa legal a los cultivos ilícitos.

Sin embargo, el negocio está desequilibrado: de cada 100 pesos que paga un consumidor europeo por una barra de chocolate, al agricultor le llegan, en promedio, entre 6 y 7. El resto se queda en el transporte, la industria, la publicidad y la venta. Por eso, algunos productores han empezado a fabricar su propio chocolate: transformar el grano en el lugar de origen es, quizá, la forma más directa de que el valor se quede en el campo.
""")
Q("u-001", C, T, 1, "Por su contenido y estructura, el texto se puede clasificar principalmente como", [
  "expositivo, con un cierre argumentativo.", "narrativo, porque cuenta una historia de ficción.", "lírico, porque expresa sentimientos del autor.", "instructivo, porque enseña a preparar chocolate."],
  "Explica historia, proceso y economía del cacao; en el último párrafo toma posición sobre el desequilibrio del negocio.", HT, x)
Q("u-002", C, T, 1, "Según el texto, los mexicas usaban las semillas de cacao", [
  "como bebida de la élite y como moneda.", "solo como alimento para el pueblo.", "para fabricar chocolate sólido.", "como medicina contra la fiebre."],
  "El primer párrafo dice que la bebida era reservada a gobernantes y guerreros y que las semillas se usaban como moneda.", HT, x)
Q("u-003", C, T, 2, "En la expresión «la bebida cambió de sabor», el cambio se debió principalmente a", [
  "la adición de azúcar y canela en Europa.", "la fermentación de las semillas.", "la invención de la prensa hidráulica.", "el uso de ají en la mezcla."],
  "El segundo párrafo relaciona el cambio de sabor con el azúcar y la canela añadidos por los europeos.", HT, x)
Q("u-004", C, T, 2, "Según el texto, la invención que permitió producir chocolate sólido a gran escala fue importante porque", [
  "permitió separar la manteca de cacao del resto de la semilla.", "permitió sembrar cacao en Europa.", "hizo innecesaria la fermentación.", "abarató el azúcar."],
  "Es la relación causa-efecto explícita del segundo párrafo.", HT, x)
Q("u-005", C, T, 2, "Del texto se puede inferir que el cacao NO se cultiva naturalmente en", [
  "las zonas altas y frías de los Andes, por encima de 2.500 metros.", "las regiones cálidas de Santander y Huila.", "zonas tropicales húmedas.", "países cercanos a la línea del Ecuador."],
  "El texto dice que crece en climas cálidos y húmedos, generalmente por debajo de 1.200 m.", HT, x)
Q("u-006", C, T, 3, "Durante la fermentación descrita, el paso de azúcar a alcohol y luego a ácido acético es un ejemplo de", [
  "cambios químicos producidos por microorganismos.", "cambios físicos de estado.", "una mezcla homogénea que se separa.", "una reacción nuclear."],
  "Se forman sustancias nuevas (alcohol, ácido acético) gracias a levaduras y bacterias: cambio químico.", HI, x)
Q("u-007", C, T, 3, "La fermentación libera calor y puede superar los 45 °C. Por lo tanto, se trata de un proceso", [
  "exotérmico.", "endotérmico.", "isotérmico.", "adiabático."],
  "Un proceso que libera calor al entorno es exotérmico.", "Exo = sale (libera calor). Endo = entra (absorbe calor).", x)
Q("u-008", C, T, 2, "Si un lote de semillas fermentadas pesa 800 kg y durante el secado pierde «cerca de la mitad de su peso», el peso final aproximado será", [
  "400 kg", "600 kg", "200 kg", "1.600 kg"],
  "La mitad de 800 kg es 400 kg.", HI, x)
Q("u-009", C, T, 3, "Si Colombia produce 60.000 toneladas y eso representa cerca del 1,2 % de la producción mundial, la producción mundial es aproximadamente", [
  "5 millones de toneladas.", "720 toneladas.", "500.000 toneladas.", "50 millones de toneladas."],
  "60.000 ÷ 0,012 = 5.000.000 t.", "Si conoces la parte y el porcentaje: total = parte ÷ (porcentaje/100).", x)
Q("u-010", C, T, 2, "Según el texto, de una barra de chocolate que cuesta 4 euros en Europa, al agricultor le llegan aproximadamente", [
  "entre 0,24 y 0,28 euros.", "entre 2,4 y 2,8 euros.", "4 euros.", "entre 6 y 7 euros."],
  "6 % y 7 % de 4 euros = 0,24 y 0,28 euros.", HI, x)
Q("u-011", C, T, 1, "En la oración «el negocio está desequilibrado», la palabra «desequilibrado» puede reemplazarse sin alterar el sentido por", [
  "inequitativo.", "inestable.", "desordenado.", "excesivo."],
  "El texto se refiere a una distribución injusta del dinero, no a inestabilidad ni desorden.", HV, x)
Q("u-012", C, T, 2, "La expresión «Sin embargo», al inicio del último párrafo, establece una relación de", [
  "contraste entre el valor del cacao colombiano y lo poco que recibe el agricultor.", "causa entre la producción y el precio.", "ejemplo de lo dicho antes.", "conclusión de todo el texto."],
  "Después de resaltar la calidad del cacao, el autor introduce un aspecto negativo: contraste.", "Sin embargo, no obstante, pero = contraste (luz roja).", x)
Q("u-013", C, T, 3, "La intención del autor en el último párrafo es", [
  "proponer que transformar el cacao en su lugar de origen ayuda a que el valor se quede en el campo.", "criticar a los consumidores europeos.", "explicar cómo se fabrica la publicidad del chocolate.", "demostrar que el cacao colombiano es el mejor del mundo."],
  "El párrafo describe un problema y cierra con una posible solución («quizá, la forma más directa…»).", HT, x)
Q("u-014", C, T, 2, "Las regiones de Santander, Antioquia, Arauca y Huila pertenecen, respectivamente, a las regiones naturales", [
  "Andina, Andina, Orinoquía y Andina.", "Caribe, Pacífica, Amazonía y Andina.", "Andina, Caribe, Orinoquía y Amazonía.", "Orinoquía, Andina, Andina y Pacífica."],
  "Santander, Antioquia y Huila están en la región Andina; Arauca está en la Orinoquía (aunque Antioquia toca el Caribe, se clasifica como andina).", HI, x)
Q("u-015", C, T, 2, "Que el cacao sea una «alternativa legal a los cultivos ilícitos» se relaciona con políticas de", [
  "sustitución de cultivos y desarrollo rural.", "industrialización de las ciudades.", "protección de la propiedad intelectual.", "control de la inflación."],
  "Reemplazar cultivos ilícitos por legales es la idea de los programas de sustitución.", HI, x)
Q("u-016", C, T, 3, "Del texto se deduce correctamente que", [
  "el valor de un producto aumenta a medida que se transforma y se comercializa.", "el agricultor es quien más gana en la cadena del chocolate.", "el cacao se consume hoy igual que en la época mexica.", "Colombia es el mayor productor mundial de cacao."],
  "La mayor parte del precio final queda en transporte, industria, publicidad y venta, es decir, en las etapas de transformación y comercialización.", HT, x)
Q("u-017", C, T, 2, "De las siguientes afirmaciones: (1) el cacao colombiano es escaso en el mercado mundial; (2) el cacao colombiano tiene una calidad reconocida. Es correcto afirmar que", [
  "ambas se pueden sustentar con el texto.", "solo (1) se sustenta con el texto.", "solo (2) se sustenta con el texto.", "ninguna se sustenta con el texto."],
  "Menos del 2 % de la producción mundial (1) y categoría «fino de sabor y aroma» (2).", "Evalúa cada afirmación por separado, con una ✓ o ✗, antes de mirar las opciones.", x)
Q("u-018", C, T, 2, "Teniendo en cuenta que el cacao llegó a Europa en el siglo XVI y que el chocolate sólido surgió en el XIX, el cacao fue «un lujo de la nobleza» durante aproximadamente", [
  "tres siglos.", "un siglo.", "cinco siglos.", "diez años."],
  "Del siglo XVI al XIX hay cerca de tres siglos, como dice el texto.", HI, x)
Q("u-019", C, T, 3, "La relación «semillas de cacao : moneda» es análoga a", [
  "sal : salario.", "chocolate : dulce.", "árbol : fruto.", "café : bebida."],
  "La sal se usó como forma de pago en Roma (de ahí «salario»): un bien usado como dinero.", "Analogías: expresa la relación en una frase («X se usó como Y») y pruébala en cada opción.", x)
Q("u-020", C, T, 3, "El calor de la fermentación «mata el germen de la semilla». Esto implica que, después de fermentadas, las semillas", [
  "ya no pueden germinar para dar una nueva planta.", "germinan más rápido.", "se convierten en frutos.", "pierden todo su sabor."],
  "Sin germen vivo, la semilla no puede originar una planta.", HT, x)

x = ctx("u-memoria", "¿Recordamos o reconstruimos?", "informativo", """
Solemos imaginar la memoria como un archivo: guardamos un recuerdo en un cajón y, cuando lo necesitamos, lo sacamos tal como estaba. La psicología del último siglo ha mostrado que esta imagen es engañosa. Cada vez que recordamos algo, no lo leemos: lo reconstruimos. Tomamos fragmentos —una imagen, un olor, una frase— y rellenamos los vacíos con lo que sabemos, con lo que esperamos o con lo que otros nos han contado.

En un experimento clásico, varias personas vieron el video de un choque entre dos carros. Después, a unas se les preguntó a qué velocidad iban los carros cuando «se tocaron», y a otras, cuando «se estrellaron». Quienes escucharon «se estrellaron» calcularon velocidades más altas y, una semana más tarde, muchos aseguraban haber visto vidrios rotos, aunque en el video no había ninguno.

Este carácter reconstructivo no es un defecto. Una memoria que guardara todo con exactitud sería lenta y poco útil; recordar es, ante todo, una herramienta para actuar en el presente y anticipar el futuro. Pero tiene consecuencias serias: en los juicios, el testimonio de un testigo seguro de sí mismo puede ser tan falible como el de uno que duda. La confianza con la que recordamos no garantiza la exactitud de lo que recordamos.
""")
Q("u-021", C, T, 1, "La idea principal del texto es que", [
  "la memoria reconstruye los recuerdos en lugar de conservarlos intactos.", "la memoria funciona como un archivo perfecto.", "los testigos siempre mienten en los juicios.", "los videos de choques son poco confiables."],
  "El primer párrafo plantea la tesis y los demás la ilustran y extraen consecuencias.", HT, x)
Q("u-022", C, T, 2, "El experimento del choque se usa en el texto para", [
  "ilustrar cómo una palabra puede modificar un recuerdo.", "demostrar que los carros iban muy rápido.", "criticar a los conductores imprudentes.", "explicar cómo se graban los videos."],
  "El cambio de «se tocaron» a «se estrellaron» alteró lo que las personas recordaban.", "Los ejemplos en un texto expositivo sirven para APOYAR la tesis: conecta el ejemplo con la idea principal.", x)
Q("u-023", C, T, 2, "Según el texto, recordar es «ante todo, una herramienta para actuar en el presente». Esto significa que la memoria", [
  "sirve más para orientar nuestras acciones que para guardar el pasado con exactitud.", "solo sirve para recordar el pasado.", "no tiene ninguna utilidad práctica.", "funciona igual que una cámara de video."],
  "El autor justifica el carácter reconstructivo por su utilidad para actuar y anticipar.", HT, x)
Q("u-024", C, T, 3, "De la frase «La confianza con la que recordamos no garantiza la exactitud de lo que recordamos» se concluye que", [
  "un testigo muy seguro puede estar equivocado.", "los testigos inseguros siempre dicen la verdad.", "la confianza hace que la memoria sea exacta.", "nadie debe declarar en un juicio."],
  "Confianza y exactitud son independientes: estar seguro no implica tener razón.", HT, x)
Q("u-025", C, T, 2, "La palabra «falible» en el último párrafo significa", [
  "que puede equivocarse.", "que es falso a propósito.", "que es muy débil.", "que no se puede comprobar."],
  "Falible = que puede fallar o errar. No implica mentir a propósito.", HV, x)
Q("u-026", C, T, 3, "¿Cuál de las siguientes situaciones ilustra mejor la tesis del texto?", [
  "Dos hermanos recuerdan de manera distinta la misma fiesta de su infancia, y cada uno incluye detalles que le contaron después.", "Una persona olvida dónde dejó las llaves.", "Un estudiante memoriza una tabla de multiplicar.", "Una cámara de seguridad graba un robo."],
  "Muestra la reconstrucción con información posterior; las demás hablan de olvido, memorización o registros externos.", "Para «ilustra mejor», busca el caso que tenga TODOS los elementos de la idea, no solo el tema.", x)
Q("u-027", C, T, 2, "El texto se organiza principalmente como", [
  "una idea común, su refutación con evidencia y las consecuencias de la nueva idea.", "una narración cronológica de la historia de la psicología.", "una comparación entre dos tipos de memoria.", "una lista de instrucciones para mejorar la memoria."],
  "Inicia con la imagen del archivo, la refuta con el experimento y termina con sus consecuencias.", HT, x)
Q("u-028", C, T, 3, "¿Cuál de las siguientes afirmaciones contradice el texto?", [
  "Una memoria perfecta, que guardara todo con exactitud, sería más útil para la vida diaria.", "Recordar implica rellenar vacíos.", "Las preguntas pueden influir en los recuerdos.", "Los recuerdos pueden incluir detalles que no ocurrieron."],
  "El autor afirma que una memoria exacta sería «lenta y poco útil».", HT, x)
Q("u-029", C, T, 2, "En «no lo leemos: lo reconstruimos», los dos puntos introducen", [
  "una aclaración que corrige la idea anterior.", "una enumeración de ejemplos.", "una cita textual.", "una pregunta retórica."],
  "Tras negar que «leamos» el recuerdo, se aclara lo que realmente hacemos.", "Los dos puntos anuncian: explicación, enumeración, cita o conclusión. Mira qué viene después.", x)
Q("u-030", C, T, 3, "Un abogado podría usar el texto para argumentar que", [
  "el testimonio de un testigo no debería ser la única prueba en un juicio.", "los testigos deben ser castigados por equivocarse.", "los videos nunca sirven como prueba.", "la memoria de los jueces es mejor que la de los testigos."],
  "Si la memoria es reconstructiva y la confianza no garantiza exactitud, conviene apoyar el testimonio con otras pruebas.", HT, x)

# ---- Verbal sin texto ----
for i, (q, r, o, e) in enumerate([
  ("Libro es a biblioteca como cuadro es a", "museo", ["pintor", "marco", "color"], "Lugar donde se guardan y exhiben: libros en la biblioteca, cuadros en el museo."),
  ("Tregua es a guerra como descanso es a", "trabajo", ["sueño", "paz", "vacaciones"], "Una tregua es una pausa en la guerra; un descanso es una pausa en el trabajo."),
  ("Heraldo es a mensaje como cartero es a", "correspondencia", ["casa", "bicicleta", "ciudad"], "El heraldo lleva mensajes; el cartero lleva correspondencia."),
]):
    Q(f"u-{31+i:03d}", C, "u-verbal", 2, q, [r] + o, e, "Analogías: forma una oración con el primer par («X sirve para / es parte de / se guarda en Y») y aplícala a las opciones.")
for i, (q, r, o) in enumerate([
  ("El antónimo de «efímero» es", "perdurable", ["breve", "fugaz", "pasajero"]),
  ("El antónimo de «prolijo» es", "descuidado", ["esmerado", "extenso", "minucioso"]),
  ("Un sinónimo de «exiguo» es", "escaso", ["abundante", "extraño", "exacto"]),
]):
    Q(f"u-{34+i:03d}", C, "u-verbal", 2, q, [r] + o, f"Respuesta: «{r}».", "Antónimo = significado opuesto. Ojo: las otras opciones suelen ser SINÓNIMOS para confundirte.")
Q("u-037", C, "u-verbal", 2, "En la oración «Aunque llovía, salieron a correr», la palabra «aunque» expresa", [
  "concesión.", "causa.", "consecuencia.", "tiempo."],
  "«Aunque» presenta un obstáculo que no impide la acción: concesión.", "Conectores concesivos: aunque, a pesar de que, si bien. Hay obstáculo pero la acción ocurre.")
Q("u-038", C, "u-verbal", 3, "¿En cuál de las siguientes oraciones hay un error de concordancia?", [
  "La mayoría de los estudiantes llegaron tarde y el grupo de profesores estaban molestos.", "Los estudiantes llegaron tarde.", "El grupo de profesores estaba molesto.", "Cada uno de los asistentes recibió un certificado."],
  "«El grupo… estaban» es incorrecto: el núcleo «grupo» es singular. («La mayoría de… llegaron» se acepta.)", "Concordancia: busca el NÚCLEO del sujeto (grupo, cada uno) y concuerda el verbo con él.")
Q("u-039", C, "u-verbal", 2, "Completa la oración con la opción adecuada: «El investigador ______ sus hipótesis antes de publicar los resultados.»", [
  "corroboró", "corrompió", "colaboró", "corrió"],
  "Corroborar = confirmar con pruebas.", "Parónimos (palabras parecidas): lee la oración con cada una y piensa en su significado exacto.")
Q("u-040", C, "u-verbal", 3, "La palabra «panhelénico» está formada por «pan-» (todo) y «helénico» (griego). Por lo tanto, una celebración panhelénica es aquella que", [
  "reúne a todos los pueblos griegos.", "rechaza todo lo griego.", "se celebra con pan.", "es exclusiva de una ciudad griega."],
  "Pan- (todo) + helénico (griego) = de todos los griegos.", "Etimología: separa prefijo y raíz. Pan = todo; poli = muchos; mono = uno; anti = contra.")
