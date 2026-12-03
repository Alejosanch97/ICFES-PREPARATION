from base import Q, ctx
H_ARG = "Separa el argumento de la conclusión: ¿qué razón da la persona? La opción correcta identifica la razón o el supuesto, no si estás de acuerdo."
H_MEC = "Mecanismo según el problema: derecho fundamental vulnerado → tutela; norma que no se cumple → acción de cumplimiento; derecho colectivo → acción popular; información → derecho de petición."
H_PER = "Tabla mental de actores: ¿qué quiere cada uno y por qué? La mejor solución atiende los intereses de varios, no de uno solo."

Q("rs-001", "IP", "s-fuentes", 2, "Una persona defiende el vegetarianismo diciendo: «Comer carne es dañino porque los animales sufren al ser sacrificados». ¿Qué tipo de razón usa?", [
  "Una razón ética, basada en el sufrimiento de los animales.", "Una razón de salud, basada en los efectos de la carne en el cuerpo.", "Una razón económica, basada en el precio de la carne.", "Una razón ambiental, basada en las emisiones de la ganadería."],
  "El argumento se apoya en el sufrimiento animal, que es una consideración moral.", H_ARG)
Q("rs-002", "IP", "s-persp", 2, "Los vecinos de un barrio se oponen a que en él se construyan viviendas de interés social, argumentando que «bajará el valor de sus casas». ¿Cuál es el principal interés que expresan?", [
  "Proteger su patrimonio económico.", "Garantizar el derecho a la vivienda de otras familias.", "Mejorar la seguridad del barrio.", "Conservar las zonas verdes."],
  "La razón dada es el valor de sus propiedades, un interés económico.", H_PER)
Q("rs-003", "PR", "s-conviv", 3, "Un padre de familia exige que el colegio despida a un docente por su orientación sexual. Según la Constitución de 1991, esta exigencia", [
  "es contraria al derecho a la igualdad y a la no discriminación.", "es válida porque los padres eligen la educación de sus hijos.", "es válida si la mayoría de padres está de acuerdo.", "es un asunto que solo decide el docente."],
  "El artículo 13 prohíbe la discriminación; la orientación sexual no afecta la idoneidad profesional.",
  "Si una opción permite discriminar por lo que una persona ES (y no por lo que HACE), casi siempre es incorrecta.")
Q("rs-004", "PS", "s-hist-col", 3, "¿Cuál es el orden cronológico correcto de estos magnicidios en Colombia? (1) Rafael Uribe Uribe, (2) Jorge Eliécer Gaitán, (3) Luis Carlos Galán, (4) Álvaro Gómez Hurtado.", [
  "1, 2, 3, 4", "2, 1, 3, 4", "1, 3, 2, 4", "2, 3, 1, 4"],
  "Uribe Uribe (1914), Gaitán (1948), Galán (1989), Gómez Hurtado (1995).",
  "Ancla fechas clave: 1914 (inicio de la I Guerra Mundial), 1948 (Bogotazo), 1989-1995 (narcoterrorismo y años 90).")
Q("rs-005", "PR", "s-sist", 3, "Un municipio propone legalizar la venta de un producto para quitarle el negocio a grupos ilegales. ¿Qué dimensión del problema NO está considerando la propuesta?", [
  "Los efectos en la salud pública de un mayor acceso al producto.", "La dimensión económica del negocio ilegal.", "La seguridad frente a los grupos ilegales.", "El control del Estado sobre el mercado."],
  "La propuesta se centra en lo económico y la seguridad; deja de lado la salud pública.",
  "Pensamiento sistémico: lista las dimensiones (económica, política, social, ambiental, salud, cultural) y mira cuál falta.")
Q("rs-006", "IP", "s-persp", 2, "La asamblea de un edificio estudia ampliar el horario del gimnasio hasta las 11 p. m. ¿Cuál de los siguientes residentes probablemente se opondría?", [
  "Una familia cuyo apartamento queda junto al gimnasio y duerme temprano.", "Un residente que trabaja hasta las 8 p. m. y quiere hacer ejercicio.", "El administrador, que cobra una cuota por el uso del gimnasio.", "Un deportista que entrena dos veces al día."],
  "Quien se ve afectado por el ruido nocturno tiene un interés opuesto a la ampliación.", H_PER)
Q("rs-007", "PR", "s-persp", 3, "Una constructora quiere edificar cerca de un humedal y unos ambientalistas se oponen. ¿Cuál solución integra mejor los intereses de ambos?", [
  "Construir con un diseño que respete la franja de protección del humedal, con estudios de impacto y seguimiento ambiental.", "Prohibir cualquier construcción en el municipio.", "Permitir la construcción sin restricciones porque genera empleo.", "Trasladar el humedal a otra zona."],
  "Las soluciones integradoras permiten la actividad económica y protegen el ecosistema.", H_PER)
Q("rs-008", "PS", "s-const", 2, "La Constitución Política de Colombia puede reformarse mediante", [
  "acto legislativo del Congreso, referendo o asamblea nacional constituyente.", "decreto del presidente de la República.", "sentencia de cualquier juez.", "acuerdo de los gobernadores."],
  "El artículo 374 establece esas tres vías de reforma.",
  "Truco: la Constitución se reforma por «CRA»: Congreso (acto legislativo), Referendo, Asamblea constituyente.")
Q("rs-009", "PS", "s-mecan", 2, "Un ciudadano quiere que el Congreso estudie un proyecto de ley que él y otros ciudadanos redactaron para reformar el sistema de salud. ¿Qué mecanismo debe usar?", [
  "La iniciativa popular legislativa.", "La acción de tutela.", "La revocatoria del mandato.", "El derecho de petición."],
  "La iniciativa popular permite a los ciudadanos presentar proyectos de ley con el respaldo de firmas.", H_MEC)
Q("rs-010", "PS", "s-ramas", 3, "Un presidente muy popular quiere quedarse un periodo más y sus seguidores proponen cambiar la Constitución. ¿Qué principio se pone en riesgo?", [
  "La alternancia en el poder, propia de la democracia.", "La autonomía de las universidades.", "La libertad de cultos.", "El derecho a la educación."],
  "La reelección indefinida concentra el poder y debilita la alternancia y el equilibrio entre ramas.",
  "Popularidad no es igual a legitimidad constitucional: las reglas de juego protegen a las minorías también.")
Q("rs-011", "PS", "s-ramas", 2, "El alcalde de un municipio contrató con un amigo suyo sin cumplir los requisitos legales. ¿Qué entidad debe investigarlo disciplinariamente?", [
  "La Procuraduría General de la Nación.", "La Registraduría Nacional.", "El Banco de la República.", "El Consejo Nacional Electoral."],
  "La Procuraduría vigila la conducta de los servidores públicos (disciplinario). La Contraloría vigila el uso de los recursos (fiscal).",
  "ConTRAloría = plata (fiscal). PROcuraduría = PROceder del funcionario (disciplinario). Fiscalía = delitos (penal).")
Q("rs-012", "PS", "s-const", 3, "El estado de excepción en Colombia es una medida que", [
  "permite al gobierno tomar medidas extraordinarias y temporales ante una grave crisis, con control del Congreso y de la Corte Constitucional.", "suspende la Constitución de manera indefinida.", "elimina los derechos fundamentales de los ciudadanos.", "permite al presidente cerrar el Congreso."],
  "Es temporal y controlado; los derechos fundamentales no pueden suspenderse.",
  "Opciones con «indefinida», «elimina», «cerrar» suelen ser extremas: la Constitución siempre pone límites.")
Q("rs-013", "PS", "s-ramas", 2, "¿Cuál de las siguientes es una forma de control político del Congreso sobre el Gobierno?", [
  "La moción de censura a un ministro.", "La sentencia de una tutela.", "La elección del procurador por voto popular.", "La expedición de decretos por el presidente."],
  "Con la moción de censura el Congreso puede separar a un ministro de su cargo.",
  "Control político = el Legislativo vigila al Ejecutivo (debates, citaciones, moción de censura).")
Q("rs-014", "IP", "s-fuentes", 3, "Un artículo afirma: «Todos los jóvenes de hoy son irresponsables, como lo demuestra mi sobrino». ¿Cuál es la debilidad de este argumento?", [
  "Generaliza a partir de un solo caso.", "Usa datos estadísticos falsos.", "Ataca a la persona en lugar de sus ideas.", "Apela a la autoridad de un experto."],
  "Es una generalización apresurada: de un caso particular concluye algo sobre todo un grupo.",
  "Generalización apresurada: «todos/siempre/nunca» a partir de uno o pocos ejemplos.")
Q("rs-015", "PR", "s-econ", 3, "Un país en crisis decide aumentar los aranceles a las importaciones para proteger su industria. ¿Qué efecto NO deseado podría tener esta medida?", [
  "El aumento de precios para los consumidores y posibles represalias comerciales de otros países.", "El aumento de la producción nacional.", "La protección del empleo en la industria local.", "El fortalecimiento de las empresas nacionales."],
  "Las demás son efectos buscados; el aumento de precios y las represalias son efectos no deseados.",
  "Proteccionismo: protege a productores locales, pero puede encarecer bienes y provocar respuestas de otros países.")
Q("rs-016", "PS", "s-econ", 2, "La inflación es el aumento generalizado y sostenido de los precios. Si la inflación anual es del 10 % y el salario sube 5 %, el poder adquisitivo de los trabajadores", [
  "disminuye.", "aumenta.", "se mantiene igual.", "se duplica."],
  "Si los precios suben más que el salario, con el mismo dinero se compran menos cosas.",
  "Poder adquisitivo = salario vs. precios. Si los precios corren más rápido, pierdes.")
Q("rs-017", "PS", "s-hist-mun", 2, "La Revolución Industrial se inició en Inglaterra en el siglo XVIII. Una de sus consecuencias sociales fue", [
  "la migración masiva del campo a las ciudades y el surgimiento de la clase obrera.", "la desaparición de las fábricas.", "el fin de la monarquía en Inglaterra.", "la disminución de la población urbana."],
  "Las fábricas atrajeron trabajadores del campo; nacieron la clase obrera y nuevos problemas urbanos.",
  "Revolución Industrial → máquina de vapor → fábricas → ciudades → clase obrera → sindicatos.")
Q("rs-018", "PS", "s-hist-mun", 3, "La crisis económica de 1929 en Estados Unidos afectó a países como Colombia principalmente porque", [
  "cayeron las exportaciones y los precios de productos como el café.", "Colombia era una colonia de Estados Unidos.", "se cerró el Canal de Panamá.", "Colombia tenía la misma moneda que Estados Unidos."],
  "Colombia dependía de exportar café a Estados Unidos; la caída de la demanda golpeó su economía.",
  "Economías dependientes de un producto y un comprador sienten primero las crisis del comprador.")
Q("rs-019", "PS", "s-geo", 2, "En las grandes ciudades muchas personas se trasladan a vivir a la periferia y viajan cada día al centro. Una consecuencia de este fenómeno es", [
  "el aumento de los tiempos de desplazamiento y de la congestión vial.", "la disminución del uso del transporte.", "el crecimiento de las zonas rurales alejadas.", "la reducción de la contaminación."],
  "Vivir lejos del lugar de trabajo implica viajes largos y más tráfico.",
  "Geografía urbana: piensa en flujos diarios (casa ↔ trabajo) y sus efectos en transporte y ambiente.")
Q("rs-020", "IP", "s-persp", 3, "Un estudio dice que el 30 % de las mujeres en un país ha sufrido violencia física. Una organización propone campañas educativas; un congresista propone aumentar las penas. ¿Qué tienen en común ambas propuestas?", [
  "Buscan reducir la violencia contra las mujeres, pero desde enfoques distintos: prevención y sanción.", "Ambas buscan castigar a los agresores.", "Ambas ignoran el problema.", "Ambas son medidas económicas."],
  "Una actúa antes (prevención educativa) y la otra después (sanción penal): mismo fin, distinto enfoque.", H_PER)
Q("rs-021", "PS", "s-mecan", 2, "A un estudiante le niegan el cupo en un colegio público porque su familia es desplazada. ¿Qué mecanismo es más adecuado para proteger su derecho?", [
  "La acción de tutela.", "La acción popular.", "El referendo.", "La consulta popular."],
  "Se vulnera un derecho fundamental (educación de un menor, igualdad): procede la tutela.", H_MEC)
Q("rs-022", "IP", "s-fuentes", 3, "Para estudiar cómo vivían los indígenas del siglo XVI, un estudiante solo usa crónicas escritas por conquistadores españoles. ¿Cuál es la principal limitación de sus fuentes?", [
  "Presentan una sola perspectiva, la de los conquistadores, que puede estar sesgada.", "Son demasiado recientes.", "Están escritas en otro idioma.", "No mencionan a los indígenas."],
  "Las crónicas reflejan los intereses y prejuicios de quienes las escribieron; faltan otras voces.",
  "Para evaluar una fuente pregunta: ¿quién la escribió, cuándo, para quién y con qué interés?")
Q("rs-023", "PR", "s-sist", 3, "Un municipio construyó una vía que acortó el viaje a la capital. Meses después, aumentó el precio de la tierra y muchos campesinos vendieron sus fincas. Esta situación muestra que", [
  "una obra puede tener efectos económicos y sociales no previstos además de su propósito inicial.", "las vías siempre perjudican a los campesinos.", "el precio de la tierra no depende de la infraestructura.", "los campesinos no necesitan vías."],
  "La vía cumplió su objetivo, pero generó efectos en cadena: valorización y cambios en la propiedad.",
  "Piensa en cadena: acción → efecto esperado → efectos secundarios (no previstos).")
Q("rs-024", "PS", "s-const", 2, "Que Colombia sea un «Estado social de derecho» significa que", [
  "el Estado no solo respeta la ley, sino que debe garantizar condiciones de vida digna para todos.", "el Estado solo se encarga de la seguridad.", "las leyes dependen de la voluntad del presidente.", "los ciudadanos no tienen deberes."],
  "Lo «social» agrega la obligación de garantizar derechos como salud, educación y vivienda.",
  "Estado de derecho = todos bajo la ley. Estado SOCIAL de derecho = además, el Estado debe garantizar dignidad.")
Q("rs-025", "PR", "s-conviv", 2, "En un colegio, dos grupos de estudiantes discuten por el uso de la cancha en el descanso. ¿Cuál es la solución más adecuada?", [
  "Acordar entre ambos grupos un horario rotativo de uso, con mediación de un docente.", "Que el grupo más grande use siempre la cancha.", "Prohibir el uso de la cancha.", "Que gane quien llegue primero cada día."],
  "Una solución negociada y equitativa atiende los intereses de ambos grupos.",
  "En conflictos, la mejor respuesta suele ser: diálogo + acuerdo + mediador. Evita las que dan todo a un lado.")
Q("rs-026", "PS", "s-hist-col", 2, "La Constitución de 1991 reemplazó a la Constitución de", [
  "1886.", "1863.", "1821.", "1948."],
  "La Constitución de 1886 (centralista y confesional) rigió hasta 1991.",
  "1886 → 1991: «de un Estado centralista y confesional a uno descentralizado, pluralista y social».")
Q("rs-027", "IP", "s-persp", 2, "Ante el cierre de una fábrica, el gerente dice que «no es rentable», el sindicato dice que «se pierden 300 empleos» y el alcalde dice que «bajarán los impuestos que recibe el municipio». ¿Qué tienen en común las tres perspectivas?", [
  "Todas se refieren a consecuencias económicas, desde intereses distintos.", "Todas defienden el cierre de la fábrica.", "Todas son perspectivas ambientales.", "Ninguna se relaciona con la economía."],
  "Rentabilidad, empleo e impuestos son dimensiones económicas vistas desde cada actor.", H_PER)
Q("rs-028", "PS", "s-geo", 2, "La región natural colombiana caracterizada por grandes llanuras, ganadería extensiva y la cuenca del río Orinoco es", [
  "la Orinoquía.", "la región Andina.", "la región Pacífica.", "la región Caribe."],
  "La Orinoquía (Llanos Orientales) está definida por la cuenca del Orinoco.",
  "Regiones naturales de Colombia: Caribe, Pacífica, Andina, Orinoquía, Amazonía e Insular.")
Q("rs-029", "PR", "s-sist", 3, "Una comunidad quiere reducir la basura que llega al relleno sanitario. ¿Cuál de las siguientes medidas atiende el problema desde su origen?", [
  "Promover la reducción del consumo de empaques y la separación en la fuente.", "Construir un relleno sanitario más grande.", "Quemar la basura en las afueras del pueblo.", "Llevar la basura a otro municipio."],
  "Las otras opciones solo trasladan o esconden el problema; reducir y separar actúa en la causa.",
  "Pregunta clave: ¿la medida ataca la CAUSA o solo el SÍNTOMA?")
Q("rs-030", "PS", "s-mecan", 3, "Los habitantes de un barrio quieren que se proteja un parque que la alcaldía planea convertir en parqueadero. ¿Qué mecanismo protege este derecho colectivo?", [
  "La acción popular.", "La acción de tutela.", "La revocatoria del mandato.", "El hábeas corpus."],
  "El espacio público y el ambiente sano son derechos colectivos: se protegen con la acción popular.", H_MEC)
