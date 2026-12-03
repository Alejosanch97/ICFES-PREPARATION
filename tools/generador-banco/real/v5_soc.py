"""Sociales v5: casos, fuentes (textos legales y documentos de dominio público), mapas de actores y datos."""
from base import Q, ctx
TIPS = {
 "s-const": "Ubica el artículo o principio constitucional que está en juego y pregúntate qué derecho protege.",
 "s-ramas": "Ejecutiva ejecuta, Legislativa hace leyes y controla, Judicial juzga. Los organismos de control vigilan (Procuraduría: conducta; Contraloría: dinero).",
 "s-mecan": "Tutela: derecho fundamental. Acción popular: derecho colectivo. Cumplimiento: norma que no se aplica. Petición: pedir información o una respuesta.",
 "s-econ": "Piensa en quién gana y quién pierde con la medida económica, a corto y a largo plazo.",
 "s-hist-col": "Ubica el periodo y la causa principal. Las opciones con fechas o actores de otra época suelen ser trampas.",
 "s-hist-mun": "Relaciona el proceso histórico con sus causas (económicas, políticas, sociales) y sus consecuencias.",
 "s-geo": "Relaciona el espacio con la actividad humana: relieve, clima y recursos condicionan cómo se vive.",
 "s-fuentes": "Pregunta quién escribió la fuente, cuándo, para quién y con qué interés. Distingue hecho de opinión.",
 "s-persp": "Haz la tabla: actor → qué quiere → por qué. La mejor respuesta reconoce los intereses de varios actores.",
 "s-sist": "Piensa en cadena: una decisión tiene efectos en varias dimensiones (económica, ambiental, social, política).",
 "s-conviv": "Las mejores soluciones son dialogadas, respetan los derechos de todos y no castigan a un solo lado.",
}
n = [0]
def S(c, t, lvl, q, o, e, x=None, h=None, g=None):
    n[0] += 1; Q(f"s5-{n[0]:03d}", c, t, lvl, q, o, e, h or TIPS[t], x, g)

# --- Constitución: Art. 1 y 13
x = ctx("s5-art1", "Constitución Política de Colombia (1991), artículos 1 y 13", "fuente", """
Artículo 1. Colombia es un Estado social de derecho, organizado en forma de República unitaria, descentralizada, con autonomía de sus entidades territoriales, democrática, participativa y pluralista, fundada en el respeto de la dignidad humana, en el trabajo y la solidaridad de las personas que la integran y en la prevalencia del interés general.

Artículo 13. Todas las personas nacen libres e iguales ante la ley, recibirán la misma protección y trato de las autoridades y gozarán de los mismos derechos, libertades y oportunidades sin ninguna discriminación por razones de sexo, raza, origen nacional o familiar, lengua, religión, opinión política o filosófica. El Estado promoverá las condiciones para que la igualdad sea real y efectiva y adoptará medidas en favor de grupos discriminados o marginados.
""")
S("PS", "s-const", 2, "Que Colombia sea una república «descentralizada, con autonomía de sus entidades territoriales» significa que", ["los departamentos y municipios pueden tomar ciertas decisiones y manejar recursos propios.", "cada departamento es un país independiente.", "todas las decisiones se toman en Bogotá.", "los municipios no tienen alcaldes."], "La descentralización reparte competencias entre el nivel nacional y los territorios.", x)
S("IP", "s-const", 3, "Una universidad pública reserva cupos para estudiantes de comunidades indígenas. Según el artículo 13, esta medida", ["es compatible con la Constitución, porque el Estado debe adoptar medidas en favor de grupos discriminados o marginados.", "es inconstitucional, porque todos deben recibir el mismo trato sin excepciones.", "solo es válida si la aprueba el presidente.", "viola la libertad de religión."], "El segundo inciso del artículo 13 permite acciones afirmativas para lograr igualdad real.", x)
S("PS", "s-const", 2, "La expresión «prevalencia del interés general» del artículo 1 significa que", ["cuando hay conflicto, el bien común se antepone al interés particular, respetando los derechos fundamentales.", "el interés de una persona siempre está por encima del de la comunidad.", "el gobierno puede hacer lo que quiera.", "las empresas privadas mandan sobre el Estado."], "Es un principio del Estado social de derecho, limitado por los derechos fundamentales.", x)

# --- Tutela (Art. 86)
x = ctx("s5-art86", "Constitución Política, artículo 86 (acción de tutela)", "fuente", """
Toda persona tendrá acción de tutela para reclamar ante los jueces, en todo momento y lugar, mediante un procedimiento preferente y sumario, por sí misma o por quien actúe a su nombre, la protección inmediata de sus derechos constitucionales fundamentales, cuando quiera que éstos resulten vulnerados o amenazados por la acción o la omisión de cualquier autoridad pública. […] En ningún caso podrán transcurrir más de diez días entre la solicitud de tutela y su resolución.
""")
S("PS", "s-mecan", 2, "Según el artículo 86, ¿quién puede interponer una tutela?", ["Cualquier persona, por sí misma o por medio de alguien que actúe a su nombre.", "Solo los abogados.", "Solo los mayores de edad con cédula.", "Solo los alcaldes."], "«Toda persona… por sí misma o por quien actúe a su nombre».", x)
S("IP", "s-mecan", 3, "A un paciente con cáncer la EPS le niega un tratamiento ordenado por su médico. ¿Por qué la tutela es el mecanismo adecuado?", ["Porque está en riesgo un derecho fundamental (la vida y la salud) y se necesita protección inmediata.", "Porque es la única forma de cambiar una ley.", "Porque la tutela se usa para elegir funcionarios.", "Porque protege derechos colectivos como el ambiente."], "La tutela protege derechos fundamentales de forma rápida (máximo 10 días).", x)
S("PS", "s-mecan", 2, "Las expresiones «preferente y sumario» y «no más de diez días» muestran que la tutela busca ser", ["un mecanismo rápido de protección.", "un proceso largo y detallado.", "una forma de elegir representantes.", "un trámite opcional para los jueces."], "Preferente (va primero) y sumario (breve).", x)

# --- Declaración de 1789
x = ctx("s5-1789", "Declaración de los Derechos del Hombre y del Ciudadano (Francia, 1789) — fragmento", "fuente", """
Artículo 1. Los hombres nacen y permanecen libres e iguales en derechos. Las distinciones sociales solo pueden fundarse en la utilidad común.
Artículo 3. El principio de toda soberanía reside esencialmente en la nación. Ningún cuerpo ni ningún individuo puede ejercer autoridad que no emane expresamente de ella.
Artículo 16. Toda sociedad en la cual no esté asegurada la garantía de los derechos ni determinada la separación de poderes, carece de Constitución.
""", genero="Dominio público · traducción libre")
S("PS", "s-hist-mun", 2, "El artículo 3 de la Declaración se oponía directamente a", ["la monarquía absoluta, en la que el rey concentraba el poder por derecho divino.", "la democracia representativa.", "la separación de poderes.", "la libertad de expresión."], "Afirmar que la soberanía reside en la nación niega que el poder provenga del rey.", x)
S("IP", "s-fuentes", 3, "El artículo 16 se relaciona con un principio de la Constitución colombiana de 1991, que es", ["la separación de las ramas del poder público y la garantía de los derechos.", "la religión oficial del Estado.", "el voto exclusivo de los propietarios.", "el centralismo político."], "La Constitución de 1991 organiza el poder en ramas independientes y consagra derechos.", x)
S("IP", "s-fuentes", 3, "Un historiador señala que, aunque la Declaración decía que «los hombres nacen libres e iguales», en 1789 las mujeres no podían votar y en las colonias francesas existía la esclavitud. Esta observación muestra que", ["los principios proclamados en un documento no siempre se aplicaron a todos en su época.", "la Declaración era un documento falso.", "en 1789 no existía la esclavitud.", "las mujeres votaban en Francia desde 1789."], "Analizar una fuente exige contrastarla con su contexto histórico.", x)

# --- Bolívar
x = ctx("s5-bolivar", "Simón Bolívar, Carta de Jamaica (1815) — fragmento", "fuente", """
Yo deseo más que otro alguno ver formarse en América la más grande nación del mundo, menos por su extensión y riquezas que por su libertad y gloria. […] Es una idea grandiosa pretender formar de todo el Nuevo Mundo una sola nación con un solo vínculo que ligue sus partes entre sí y con el todo. […] mas no es posible, porque climas remotos, situaciones diversas, intereses opuestos, caracteres desemejantes dividen a la América.
""", genero="Dominio público")
S("PS", "s-hist-col", 2, "La Carta de Jamaica fue escrita en 1815, en un momento en que", ["los españoles habían recuperado buena parte de sus territorios y Bolívar estaba en el exilio.", "Colombia ya era una república consolidada.", "se firmaba la Constitución de 1991.", "comenzaba la Conquista de América."], "En 1815 ocurría la Reconquista española; Bolívar escribió desde Jamaica.", x)
S("IP", "s-fuentes", 3, "¿Qué tipo de fuente es este documento para un historiador?", ["Una fuente primaria, escrita por un protagonista del proceso de independencia.", "Una fuente secundaria escrita por un historiador moderno.", "Un artículo periodístico actual.", "Una novela de ficción."], "Fue escrita por Bolívar en la época de los hechos.", x)
S("PR", "s-sist", 3, "Bolívar menciona «climas remotos, situaciones diversas, intereses opuestos» como obstáculos para la unión. Esto muestra que identificaba", ["factores geográficos, económicos y sociales que dificultaban la integración.", "solo factores religiosos.", "solo la oposición de España.", "que no existían obstáculos."], "Clima (geográfico), intereses (económico-políticos) y caracteres (sociales).", x)

# --- Caso: páramo y minería (actores)
x = ctx("s5-paramo", "Caso: minería cerca del páramo", "caso", """
Una empresa obtuvo un título minero para extraer oro cerca de un páramo que abastece de agua a dos ciudades. La alcaldía calcula que las regalías financiarían un hospital. Los campesinos temen que se contaminen los nacimientos de agua. Un grupo de jóvenes desempleados ve la posibilidad de trabajar en la mina. Una organización ambiental recuerda que la ley prohíbe la minería en los páramos delimitados, pero el límite del páramo aún está en discusión.
""")
S("IP", "s-persp", 2, "¿Qué actor tiene un interés principalmente social y económico de corto plazo en la mina?", ["Los jóvenes desempleados, que buscan trabajo.", "Los campesinos, que temen por el agua.", "La organización ambiental.", "Las ciudades que reciben el agua."], "Para ellos la mina significa empleo inmediato.", x)
S("PR", "s-sist", 3, "¿Por qué la delimitación del páramo es clave en este conflicto?", ["Porque de ella depende si la minería está prohibida legalmente en esa zona.", "Porque define el precio del oro.", "Porque determina cuántos jóvenes trabajarán.", "Porque fija las regalías del hospital."], "La ley prohíbe la minería en páramos delimitados: el límite define la legalidad.", x)
S("PR", "s-persp", 3, "¿Cuál solución tiene en cuenta los intereses de más actores?", ["Delimitar técnicamente el páramo, prohibir la minería dentro de él y crear programas de empleo alternativo para los jóvenes.", "Permitir la minería sin restricciones.", "Prohibir cualquier actividad económica en el municipio.", "Dejar que la empresa decida dónde explotar."], "Protege el agua, cumple la ley y atiende el problema de empleo.", x)

# --- Caso: migración
x = ctx("s5-migra", "Caso: llegada de familias migrantes", "caso", """
En un municipio de frontera han llegado en los últimos dos años cerca de 3.000 personas migrantes. Los colegios públicos tienen salones con 45 estudiantes. Algunos comerciantes contratan migrantes con salarios más bajos. Una parte de la comunidad dice que «nos quitan el trabajo»; otra parte organiza comedores comunitarios. La alcaldía pide recursos al gobierno nacional.
""")
S("IP", "s-persp", 2, "La afirmación «nos quitan el trabajo» refleja principalmente", ["una preocupación económica de algunos habitantes por la competencia laboral.", "un análisis estadístico del desempleo.", "la postura oficial de la alcaldía.", "la opinión de los migrantes."], "Expresa temor por el empleo, no es un dato comprobado.", x)
S("PR", "s-sist", 3, "¿Qué dimensión del problema se evidencia en los salones con 45 estudiantes?", ["La presión sobre los servicios públicos, como la educación.", "La dimensión religiosa.", "La dimensión ambiental.", "La dimensión deportiva."], "El aumento de población exige más cupos escolares.", x)
S("IP", "s-fuentes", 3, "Para evaluar si los migrantes realmente aumentaron el desempleo local, ¿qué información sería más útil?", ["Las cifras de desempleo del municipio antes y después de la llegada, comparadas con municipios similares.", "Las opiniones de los vecinos en redes sociales.", "El número de comedores comunitarios.", "La cantidad de estudiantes por salón."], "Para pasar de opinión a evidencia se necesitan datos comparables.", x)

# --- Datos: población urbana y rural
S("PS", "s-geo", 2, "La tabla muestra la población urbana y rural de Colombia en distintos años. ¿Qué proceso refleja?", ["Urbanización: la mayoría de la población pasó a vivir en las ciudades.", "Ruralización: la población se fue al campo.", "Disminución de la población total.", "Estabilidad: nada cambió."], "La proporción urbana pasa de 39 % a 77 %.", None, None,
  {"type": "table", "title": "Población de Colombia (% aproximado)", "head": ["Año", "Urbana", "Rural"], "rows": [[1951, "39 %", "61 %"], [1973, "59 %", "41 %"], [1993, "71 %", "29 %"], [2018, "77 %", "23 %"]]})
S("PR", "s-sist", 3, "Con el proceso de urbanización que muestra la tabla (de 39 % urbano en 1951 a 77 % en 2018), ¿qué problema es más probable que hayan enfrentado las ciudades?", ["Crecimiento de barrios sin servicios públicos y presión sobre la vivienda.", "Falta de trabajadores en las ciudades.", "Abandono de las ciudades.", "Exceso de tierras cultivables en las ciudades."], "La llegada masiva de población genera asentamientos informales.", None, None,
  {"type": "table", "title": "Población de Colombia (% aproximado)", "head": ["Año", "Urbana", "Rural"], "rows": [[1951, "39 %", "61 %"], [1973, "59 %", "41 %"], [1993, "71 %", "29 %"], [2018, "77 %", "23 %"]]})

# --- Economía: precios del café
S("PS", "s-econ", 2, "La tabla muestra el precio internacional del café y la producción colombiana. Si el precio cae a la mitad y la producción se mantiene, ¿qué ocurre con los ingresos de los caficultores?", ["Disminuyen aproximadamente a la mitad.", "Se duplican.", "No cambian.", "Aumentan un poco."], "Ingreso ≈ precio × cantidad: si el precio cae a la mitad con igual cantidad, el ingreso cae a la mitad.", None, None,
  {"type": "table", "title": "Café colombiano (datos hipotéticos)", "head": ["Año", "Precio (USD/libra)", "Producción (millones de sacos)"], "rows": [[2021, "2,0", 12], [2022, "1,0", 12]]})
S("PR", "s-econ", 3, "Un país depende casi totalmente de exportar un solo producto agrícola. ¿Cuál es el principal riesgo?", ["Que una caída del precio internacional o una mala cosecha afecte gravemente toda su economía.", "Que tenga demasiados productos para vender.", "Que su moneda valga demasiado.", "Que no necesite importar nada."], "Depender de un producto concentra el riesgo: falta diversificación.")
S("PS", "s-econ", 2, "Cuando el banco central sube las tasas de interés para controlar la inflación, ¿qué efecto busca?", ["Que se reduzcan el crédito y el consumo, y así bajen las presiones sobre los precios.", "Que las personas pidan más préstamos.", "Que suban los precios.", "Que aumente la cantidad de dinero en circulación."], "Crédito más caro → menos gasto → menos presión inflacionaria.")

# --- Historia de Colombia
S("PS", "s-hist-col", 2, "El Frente Nacional (1958-1974) fue un acuerdo en el que", ["los partidos liberal y conservador se alternaron la presidencia y repartieron los cargos públicos.", "se prohibieron todos los partidos políticos.", "se aprobó la Constitución de 1991.", "Colombia se independizó de España."], "Fue un pacto bipartidista para terminar la Violencia, que excluyó a otras fuerzas políticas.")
S("PR", "s-hist-col", 3, "Una crítica frecuente al Frente Nacional es que", ["cerró la participación política a movimientos distintos de los dos partidos tradicionales.", "permitió demasiados partidos.", "eliminó las elecciones presidenciales.", "convirtió a Colombia en una monarquía."], "Al repartir el poder entre dos partidos, excluyó otras expresiones políticas.")
S("PS", "s-hist-col", 2, "El periodo conocido como «La Violencia» en Colombia se intensificó tras", ["el asesinato de Jorge Eliécer Gaitán en 1948.", "la independencia en 1819.", "la Constitución de 1991.", "la separación de Panamá en 1903."], "El 9 de abril de 1948 (Bogotazo) intensificó la violencia bipartidista.")
S("PS", "s-hist-col", 2, "La separación de Panamá de Colombia en 1903 estuvo relacionada con", ["el interés de Estados Unidos en construir el canal interoceánico.", "la Constitución de 1991.", "la guerra de los Mil Días únicamente.", "la creación del Frente Nacional."], "Estados Unidos apoyó la separación para controlar la construcción del canal.")
S("PS", "s-hist-col", 3, "La Constitución de 1991 surgió, entre otras razones, por", ["un movimiento ciudadano y estudiantil (la «séptima papeleta») que pidió una Asamblea Constituyente.", "una orden del rey de España.", "la separación de Panamá.", "la firma del Frente Nacional."], "La séptima papeleta en 1990 impulsó la Asamblea Nacional Constituyente.")

# --- Historia universal
S("PS", "s-hist-mun", 2, "La Guerra Fría (1947-1991) se caracterizó por", ["la rivalidad entre Estados Unidos y la Unión Soviética sin enfrentamiento militar directo entre ellos.", "una guerra mundial con bombardeos constantes entre ambas potencias.", "la alianza entre Estados Unidos y la Unión Soviética.", "el fin de las armas nucleares."], "Fue un conflicto ideológico, político y económico con guerras indirectas.")
S("PS", "s-hist-mun", 3, "¿Qué consecuencia tuvo la caída del Muro de Berlín en 1989?", ["La reunificación de Alemania y el debilitamiento del bloque soviético.", "El inicio de la Segunda Guerra Mundial.", "La creación de la Unión Soviética.", "La independencia de Colombia."], "Marcó el fin simbólico de la Guerra Fría.")
S("PS", "s-hist-mun", 2, "La Revolución Francesa (1789) difundió ideas como", ["la soberanía popular, la igualdad ante la ley y los derechos del ciudadano.", "el derecho divino de los reyes.", "la esclavitud como institución legítima.", "el poder absoluto de la Iglesia."], "Influyó en las independencias americanas.")

# --- Geografía
S("PS", "s-geo", 2, "¿Por qué en las zonas andinas colombianas se cultivan productos distintos según la altura (pisos térmicos)?", ["Porque la temperatura disminuye con la altitud y cada cultivo necesita un clima diferente.", "Porque la ley lo ordena.", "Porque las montañas tienen suelos iguales.", "Porque la latitud cambia con la altura."], "A más altura, menos temperatura: café en zona templada, papa en zona fría.")
S("PR", "s-geo", 3, "Una ciudad construida en la ladera de una montaña con lluvias intensas debe priorizar", ["estudios de riesgo de deslizamientos y control de la construcción en zonas inestables.", "la construcción de playas.", "la siembra de cultivos de desierto.", "la eliminación de árboles en las laderas."], "Ladera + lluvia = riesgo de remoción en masa.")
S("PS", "s-geo", 2, "El fenómeno de El Niño en Colombia suele producir", ["sequías y aumento de temperatura en gran parte del país.", "más lluvias en todo el territorio.", "nevadas en la costa.", "terremotos."], "El Niño reduce las lluvias; La Niña las aumenta.")

# --- Convivencia y ciudadanía
x = ctx("s5-manual", "Caso: el manual de convivencia", "caso", """
El consejo directivo de un colegio propone prohibir el cabello largo en los hombres y los tintes de colores en todos los estudiantes. El argumento es que «la presentación personal refleja disciplina». Un grupo de estudiantes responde que el manual no puede limitar el libre desarrollo de la personalidad. Algunos padres apoyan la norma; otros dicen que la decisión debió consultarse con la comunidad educativa.
""")
S("IP", "s-conviv", 3, "Según la Constitución y la jurisprudencia colombiana, ¿qué derecho invocan los estudiantes?", ["El libre desarrollo de la personalidad.", "El derecho a la propiedad.", "El derecho al voto.", "La libertad de empresa."], "Varias sentencias de la Corte han protegido la apariencia personal en los colegios.", x)
S("PR", "s-conviv", 3, "¿Cuál sería el procedimiento más adecuado para resolver la discusión?", ["Abrir un proceso de participación con estudiantes, padres y docentes antes de modificar el manual.", "Que el rector decida solo.", "Expulsar a los estudiantes que protestan.", "Dejar el tema sin resolver."], "El manual de convivencia se construye con participación de la comunidad educativa.", x)
S("IP", "s-persp", 2, "El argumento «la presentación personal refleja disciplina» supone que", ["existe una relación directa entre la apariencia y el comportamiento.", "el cabello largo es ilegal.", "los estudiantes no tienen derechos.", "la disciplina no importa."], "Es un supuesto que podría cuestionarse con evidencia.", x)

# --- Fuente: plan de desarrollo
x = ctx("s5-plan", "Fragmento de un plan de desarrollo municipal (ficticio)", "fuente", """
«Durante los próximos cuatro años, la administración invertirá el 40 % del presupuesto en vías, porque las carreteras en buen estado permiten que los campesinos saquen sus productos y reducen los costos de transporte. Con esto, esperamos aumentar los ingresos de las familias rurales en un 15 %.»
""")
S("IP", "s-fuentes", 2, "¿Cuál es el supuesto del que parte el plan?", ["Que mejores vías bastarán para aumentar los ingresos de los campesinos.", "Que los campesinos no producen nada.", "Que el transporte es gratuito.", "Que las vías empeoran la economía."], "El plan supone una relación directa vía → ingresos.", x)
S("PR", "s-sist", 3, "¿Qué efecto no previsto podría tener la inversión en vías?", ["El aumento del precio de la tierra y la presión para vender fincas a grandes compradores.", "Que los campesinos no puedan sacar sus productos.", "Que disminuya el comercio.", "Que se reduzca el presupuesto de vías."], "Las vías valorizan la tierra; esto puede desplazar a pequeños propietarios.", x)
S("IP", "s-fuentes", 3, "Un concejal critica el plan diciendo que el 15 % de aumento en ingresos «es una cifra sin sustento». ¿Qué le pediría al alcalde para evaluar la afirmación?", ["Los estudios o datos que permitieron calcular ese 15 %.", "Su opinión personal sobre los campesinos.", "Que retire las vías del plan.", "Que cambie el porcentaje del presupuesto."], "Evaluar una cifra exige conocer su fuente y método.", x)

# --- Ramas del poder / organismos
S("PS", "s-ramas", 2, "¿Qué entidad vigila que los recursos públicos se gasten correctamente?", ["La Contraloría General de la República.", "La Fiscalía General de la Nación.", "La Registraduría Nacional.", "El Consejo de Estado."], "La Contraloría ejerce el control fiscal.")
S("PS", "s-ramas", 2, "¿Qué entidad investiga y acusa a las personas que cometen delitos?", ["La Fiscalía General de la Nación.", "La Procuraduría General de la Nación.", "La Defensoría del Pueblo.", "La Contraloría."], "La Fiscalía investiga delitos y acusa ante los jueces.")
S("PS", "s-ramas", 3, "La Defensoría del Pueblo tiene como función principal", ["promover y divulgar los derechos humanos y orientar a las personas para que los ejerzan.", "juzgar a los congresistas.", "aprobar el presupuesto nacional.", "dirigir la Policía."], "Es parte del Ministerio Público, enfocada en derechos humanos.")
S("PR", "s-ramas", 3, "Si el presidente pudiera nombrar a todos los magistrados de las altas cortes sin intervención de otras ramas, ¿qué principio se debilitaría?", ["El equilibrio de poderes, porque la rama judicial perdería independencia.", "La libertad de cultos.", "El derecho a la educación.", "La descentralización administrativa."], "Los pesos y contrapesos evitan que una rama controle a otra.")

# --- Mecanismos de participación
S("PS", "s-mecan", 2, "Los ciudadanos de un municipio quieren decidir si se permite la minería en su territorio. ¿Qué mecanismo les permite pronunciarse?", ["La consulta popular.", "La acción de tutela.", "El habeas corpus.", "La moción de censura."], "La consulta popular somete una pregunta de interés general a votación.")
S("PS", "s-mecan", 2, "Una entidad no aplica una ley que ordena instalar rampas para personas con discapacidad en edificios públicos. ¿Qué mecanismo es adecuado?", ["La acción de cumplimiento.", "El referendo.", "La revocatoria del mandato.", "El cabildo abierto."], "Busca que una autoridad cumpla una norma que no está aplicando.")
S("PS", "s-mecan", 2, "Los habitantes de un barrio quieren discutir públicamente con el concejo municipal un tema que los afecta. ¿Qué mecanismo pueden usar?", ["El cabildo abierto.", "La tutela.", "El plebiscito nacional.", "La acción de cumplimiento."], "El cabildo abierto es una reunión pública del concejo con participación de los ciudadanos.")

# --- Fuentes: gráfica y opinión
S("IP", "s-fuentes", 3, "Un político publica: «Desde que soy alcalde, los robos bajaron 20 %». ¿Qué información adicional se necesita para evaluar su afirmación?", ["Si los robos también bajaron en ciudades vecinas y si cambió la forma de registrar denuncias.", "El partido político del alcalde.", "Cuántos años tiene el alcalde.", "Cuántos seguidores tiene en redes."], "Hay que descartar otras causas y cambios en la medición antes de atribuirle el resultado.")
S("IP", "s-fuentes", 2, "¿Cuál de las siguientes afirmaciones es un hecho y no una opinión?", ["La Constitución de 1991 fue redactada por una Asamblea Nacional Constituyente.", "La Constitución de 1991 es la mejor de América.", "Los constituyentes de 1991 fueron muy valientes.", "La Constitución de 1991 debería reformarse."], "Es un dato verificable; las otras son valoraciones.")
