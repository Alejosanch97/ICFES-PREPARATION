from core import *

B = Bank("soc", 1991)
R = B.rng
TIP_MEC = "Mecanismos: TUtela = TUs derechos fundamentales; acción POPULAR = derechos del PUEBLO (colectivos); acción de GRUPO = indemnización a un grupo; CUMPLIMIENTO = que se cumpla una ley; HABEAS CORPUS = libertad ante detención ilegal; PETICIÓN = pedir información o respuesta."

# ============ 1. MECANISMOS DE PROTECCIÓN ============
MEC = {"Acción de tutela": "proteger de forma inmediata un derecho fundamental vulnerado o amenazado",
       "Acción popular": "proteger derechos e intereses colectivos como el ambiente sano o el espacio público",
       "Acción de grupo": "obtener la reparación (indemnización) de un daño causado a un grupo de personas",
       "Acción de cumplimiento": "exigir que una autoridad cumpla una ley o un acto administrativo",
       "Habeas corpus": "recuperar la libertad de una persona detenida ilegalmente",
       "Derecho de petición": "solicitar información o una respuesta de una entidad, que debe contestar en un plazo legal"}
ESC = {"Acción de tutela": ["A un estudiante le niegan el cupo en el colegio público por tener el cabello largo, vulnerando su libre desarrollo de la personalidad.",
                            "Una EPS se niega a entregar un medicamento urgente a un paciente con riesgo para su vida.",
                            "Una joven es expulsada de su colegio por estar embarazada.",
                            "A un trabajador con discapacidad lo despiden sin autorización por su condición de salud.",
                            "Un colegio publica en carteleras las calificaciones y problemas familiares de una estudiante, afectando su intimidad."],
       "Acción popular": ["Una fábrica vierte desechos tóxicos en un río del que dependen varios barrios.",
                          "Un constructor invade un parque público con un edificio privado.",
                          "Una empresa de minería contamina el aire de todo un municipio.",
                          "Un andén peatonal es ocupado permanentemente por un parqueadero ilegal.",
                          "Se tala un bosque protegido que regula el agua de la región."],
       "Acción de grupo": ["Cien familias perdieron sus cultivos por un derrame de petróleo y quieren ser indemnizadas.",
                           "Doscientos pasajeros sufrieron daños por la caída de un puente mal construido y buscan reparación económica.",
                           "Los compradores de un conjunto residencial descubren graves fallas estructurales y exigen compensación al constructor.",
                           "Un grupo de pacientes resultó afectado por un medicamento defectuoso y busca indemnización."],
       "Acción de cumplimiento": ["Una ley obliga a los municipios a tener rampas en edificios públicos, pero la alcaldía no las construye.",
                                  "Un decreto ordena instalar semáforos sonoros para personas ciegas y la secretaría no lo cumple.",
                                  "Una norma exige que las entidades publiquen sus contratos en internet y una gobernación no lo hace.",
                                  "Un acuerdo municipal ordena crear una ruta escolar rural y la administración lo ignora."],
       "Habeas corpus": ["Una persona es detenida por la policía sin orden judicial y lleva tres días sin ser presentada ante un juez.",
                         "Un joven sigue en una estación de policía después de que un juez ordenó su libertad.",
                         "Detienen a una manifestante sin motivo legal y no informan a su familia dónde está."],
       "Derecho de petición": ["Un ciudadano quiere saber cuánto costó la remodelación del parque de su barrio.",
                               "Una madre solicita a la secretaría de educación información sobre los cupos escolares disponibles.",
                               "Un vecino pide a la alcaldía una copia del plan de obras para su vereda.",
                               "Un estudiante pide a su universidad explicación sobre el cobro de una matrícula."]}
for mec, escs in ESC.items():
    for e in escs:
        w = R.sample([m for m in MEC if m != mec], 3)
        B.add("PS", "s-mecan", 2, f"{e} ¿Qué mecanismo es el más adecuado?", mec, w, f"{mec}: sirve para {MEC[mec]}.", TIP_MEC)
for mec, fn in MEC.items():
    B.add("PS", "s-mecan", 1, f"¿Para qué sirve principalmente el mecanismo llamado «{mec.lower()}»?", f"Para {fn}.", [f"Para {MEC[m]}." for m in R.sample([m for m in MEC if m != mec], 3)], f"{mec}: {fn}.", TIP_MEC)

# ============ 2. MECANISMOS DE PARTICIPACIÓN ============
PART = {"Voto": "elegir gobernantes y representantes",
        "Plebiscito": "que el pueblo apruebe o rechace una decisión del presidente (ejecutivo)",
        "Referendo": "que el pueblo apruebe o derogue una norma (ley, ordenanza o reforma constitucional)",
        "Consulta popular": "que la ciudadanía decida sobre una pregunta de interés nacional, departamental o municipal",
        "Cabildo abierto": "reunión pública del concejo o JAL donde los ciudadanos discuten asuntos de interés de la comunidad",
        "Iniciativa popular legislativa": "que los ciudadanos presenten proyectos de ley o de acuerdo ante las corporaciones públicas",
        "Revocatoria del mandato": "retirar del cargo a un alcalde o gobernador que incumplió su programa"}
ESC2 = {"Plebiscito": ["El presidente quiere que los ciudadanos respalden o rechacen un acuerdo de paz firmado por su gobierno.", "El gobierno nacional pide a los ciudadanos aprobar una política de su programa antes de ejecutarla."],
        "Referendo": ["Un grupo de ciudadanos quiere que se derogue una ley que consideran injusta.", "Se propone que los ciudadanos aprueben directamente una reforma a la Constitución."],
        "Consulta popular": ["Un municipio pregunta a sus habitantes si están de acuerdo con que se permita la minería en su territorio.", "Una alcaldía pregunta a los ciudadanos si desean crear un área metropolitana."],
        "Cabildo abierto": ["Los vecinos quieren que el concejo escuche públicamente sus propuestas sobre el manejo de basuras.", "Los habitantes de una localidad piden una sesión pública para discutir la inseguridad del barrio."],
        "Iniciativa popular legislativa": ["Un movimiento recoge firmas para presentar al Congreso un proyecto de ley sobre protección animal.", "Ciudadanos presentan al concejo un proyecto de acuerdo para crear ciclovías."],
        "Revocatoria del mandato": ["Los ciudadanos consideran que su alcalde incumplió el programa de gobierno con el que fue elegido.", "Un gobernador no ha cumplido ninguna de sus promesas de campaña y los votantes quieren retirarlo."],
        "Voto": ["Cada cuatro años los ciudadanos eligen al presidente de la República.", "Los estudiantes eligen al personero estudiantil de su colegio."]}
for mec, escs in ESC2.items():
    for e in escs:
        B.add("PS", "s-mecan", 2, f"{e} ¿Qué mecanismo de participación corresponde a esta situación?", mec, R.sample([m for m in PART if m != mec], 3), f"{mec}: {PART[mec]}.", "Referendo = REForma normas. PLEbiscito = la PLEbe opina sobre una decisión del presidente. Consulta = una pregunta. Revocatoria = «¡fuera!» a alcalde/gobernador.")
for mec, fn in PART.items():
    B.add("PS", "s-mecan", 2, f"¿Cuál es la finalidad de «{mec.lower()}» como mecanismo de participación ciudadana?", fn[0].upper() + fn[1:] + ".", [PART[m][0].upper() + PART[m][1:] + "." for m in R.sample([m for m in PART if m != mec], 3)], f"{mec}: {fn}.", "Los mecanismos de participación están en el artículo 103 de la Constitución.")

# ============ 3. RAMAS Y ORGANISMOS ============
ORG = {"Congreso de la República": "hacer las leyes, reformar la Constitución y ejercer control político al gobierno",
       "Presidente de la República": "ser jefe de Estado, de gobierno y suprema autoridad administrativa",
       "Corte Constitucional": "guardar la integridad y supremacía de la Constitución",
       "Corte Suprema de Justicia": "ser el máximo tribunal de la jurisdicción ordinaria",
       "Consejo de Estado": "ser el tribunal supremo de lo contencioso administrativo",
       "Fiscalía General de la Nación": "investigar los delitos y acusar a los presuntos responsables ante los jueces",
       "Procuraduría General de la Nación": "vigilar la conducta de los servidores públicos y sancionarlos disciplinariamente",
       "Contraloría General de la República": "vigilar la gestión fiscal, es decir, el buen uso de los recursos públicos",
       "Defensoría del Pueblo": "promover y divulgar los derechos humanos y orientar a los ciudadanos para su defensa",
       "Registraduría Nacional del Estado Civil": "organizar las elecciones y llevar el registro civil y la identificación",
       "Consejo Nacional Electoral": "regular y vigilar la actividad electoral de partidos y campañas",
       "Banco de la República": "controlar la inflación y emitir la moneda (banco central)"}
SIT = {"Fiscalía General de la Nación": ["Se descubre una red de tráfico de armas y alguien debe investigar el delito.", "Una persona denuncia un robo y debe iniciarse la investigación penal."],
       "Procuraduría General de la Nación": ["Un alcalde llega embriagado a sus labores y desatiende sus funciones.", "Un funcionario público favorece a un amigo en un nombramiento, violando sus deberes."],
       "Contraloría General de la República": ["Una gobernación pagó por un hospital que nunca se terminó: se perdieron recursos públicos.", "Se sospecha que el dinero del Plan de Alimentación Escolar se gastó con sobrecostos."],
       "Defensoría del Pueblo": ["Una comunidad indígena pide orientación porque sus derechos humanos están siendo amenazados.", "Se requiere emitir una alerta temprana por riesgo de violaciones a los derechos humanos en una región."],
       "Corte Constitucional": ["Se demanda una ley porque podría ser contraria a la Constitución.", "Se debe revisar si un decreto de estado de excepción respeta la Constitución."],
       "Registraduría Nacional del Estado Civil": ["Se deben organizar las mesas y jurados para las próximas elecciones.", "Un joven cumple 18 años y debe tramitar su cédula de ciudadanía."],
       "Congreso de la República": ["Se discute y aprueba una nueva ley de educación.", "Los ministros son citados para un debate de control político."],
       "Banco de la República": ["Los precios suben rápidamente y se decide aumentar la tasa de interés para frenar la inflación.", "Se necesita emitir nuevos billetes de pesos colombianos."]}
for org, sits in SIT.items():
    for s in sits:
        B.add("PS", "s-ramas", 2, f"{s} ¿Qué entidad tiene la competencia principal en este caso?", org, R.sample([o for o in ORG if o != org], 3), f"{org}: {ORG[org]}.", "«La ConTRAloría cuida la PLATA (gestión fiscal); la PROcuraduría cuida el PROceder (conducta); la FISCALÍA persigue el delito».")
for org, fn in ORG.items():
    B.add("PS", "s-ramas", 1, f"¿Cuál es la función principal de la entidad «{org}»?", fn[0].upper() + fn[1:] + ".", [ORG[o][0].upper() + ORG[o][1:] + "." for o in R.sample([o for o in ORG if o != org], 3)], f"{org}: {fn}.", "Tres ramas: Legislativa (hace leyes), Ejecutiva (las ejecuta), Judicial (juzga). Más órganos autónomos: de control (Procuraduría, Contraloría, Defensoría) y electorales.")
RAMA = [("Congreso de la República", "Legislativa"), ("Gobernador", "Ejecutiva"), ("Alcalde", "Ejecutiva"), ("Concejo municipal", "Ninguna de las tres: es una corporación administrativa de elección popular en el municipio"),
        ("Corte Suprema de Justicia", "Judicial"), ("Ministerio de Educación", "Ejecutiva"), ("Fiscalía General de la Nación", "Judicial"), ("Senado", "Legislativa"), ("Jueces de la República", "Judicial"), ("Cámara de Representantes", "Legislativa"),
        ("Procuraduría General de la Nación", "Ninguna: es un órgano de control autónomo")]
opts_r = ["Legislativa", "Ejecutiva", "Judicial", "Ninguna: es un órgano de control autónomo", "Ninguna de las tres: es una corporación administrativa de elección popular en el municipio"]
for e, r in RAMA:
    B.add("PS", "s-ramas", 1, f"¿A qué rama del poder público pertenece «{e}»?", r, R.sample([o for o in opts_r if o != r], 3), f"{e}: {r}.", "Rama = la división clásica de Montesquieu: hacer leyes, ejecutarlas y juzgar.")

# ============ 4. CONSTITUCIÓN Y ESTADO SOCIAL DE DERECHO ============
CONST = [("La Constitución de 1991 define a Colombia como un Estado social de derecho. Esto significa que", "el Estado, además de someterse a la ley, debe garantizar condiciones materiales de vida digna para todos.", ["el Estado solo debe garantizar el orden público.", "las leyes están por encima de la Constitución.", "el gobierno puede actuar sin límites si busca el bienestar."]),
         ("La Constitución de 1991 reconoce que Colombia es un país pluriétnico y multicultural. Una consecuencia es que", "se reconocen derechos especiales a pueblos indígenas y afrodescendientes, como la consulta previa.", ["todos deben hablar solo español.", "se prohíben las religiones distintas a la católica.", "los resguardos indígenas pierden autonomía."]),
         ("Según la Constitución, el Estado colombiano es laico. Esto implica que", "no tiene religión oficial y garantiza la libertad de cultos.", ["prohíbe todas las religiones.", "la religión católica es obligatoria en los colegios públicos.", "los sacerdotes no pueden votar."]),
         ("La consulta previa es un derecho fundamental de los pueblos étnicos que consiste en", "ser consultados antes de que se adopten medidas o proyectos que los afecten directamente.", ["votar en las elecciones presidenciales.", "pagar menos impuestos.", "no prestar servicio militar."]),
         ("La Asamblea Nacional Constituyente de 1991 surgió, en parte, gracias al movimiento estudiantil de", "la «séptima papeleta», que propuso votar por una reforma constitucional.", ["la Revolución en Marcha.", "el Frente Nacional.", "el Bogotazo."]),
         ("La Constitución de 1886 fue reemplazada en 1991. Una diferencia importante es que la de 1991", "amplió los derechos fundamentales y creó mecanismos como la tutela.", ["eliminó las elecciones.", "estableció una religión oficial.", "centralizó todo el poder en el presidente."]),
         ("El derecho a la vida es un derecho fundamental. ¿Qué implica que sea «inviolable»?", "Que nadie puede ser privado arbitrariamente de él y que en Colombia no existe la pena de muerte.", ["Que solo se protege a los adultos.", "Que solo aplica en tiempos de paz.", "Que el Estado puede suspenderlo en emergencias."]),
         ("La descentralización administrativa, impulsada por la Constitución de 1991, busca", "dar más autonomía y recursos a departamentos y municipios.", ["que todo se decida en Bogotá.", "eliminar las alcaldías.", "que los municipios no elijan alcaldes."]),
         ("Los derechos de segunda generación (económicos, sociales y culturales) incluyen", "la educación, la salud y la vivienda digna.", ["el derecho a la vida y al voto.", "el derecho al ambiente sano y a la paz.", "solo el derecho a la propiedad."]),
         ("El derecho a un ambiente sano es un derecho", "colectivo, de tercera generación.", ["individual, de primera generación.", "exclusivo de los propietarios de tierras.", "que solo aplica en zonas urbanas."]),
         ("El principio de separación de poderes busca", "evitar la concentración del poder y garantizar controles mutuos.", ["que el presidente controle a los jueces.", "eliminar el Congreso.", "que un solo órgano haga y aplique las leyes."]),
         ("El personero estudiantil, figura creada por la Ley General de Educación, tiene como función", "promover el ejercicio de los derechos y deberes de los estudiantes.", ["calificar a los profesores.", "administrar el presupuesto del colegio.", "elegir al rector."]),
         ("La libertad de expresión tiene límites cuando", "se usa para vulnerar derechos de otros, por ejemplo con calumnias o incitación a la violencia.", ["se critica al gobierno.", "se publican opiniones impopulares.", "se escribe en redes sociales."]),
         ("La Constitución establece que la educación es un derecho y un servicio público. Esto implica que", "el Estado debe garantizar el acceso y vigilar la calidad, aunque existan colegios privados.", ["solo pueden existir colegios públicos.", "la educación es opcional para todos.", "los colegios privados están prohibidos."]),
         ("Un estado de excepción (como la conmoción interior) permite al presidente", "dictar decretos con fuerza de ley temporalmente, bajo control de la Corte Constitucional.", ["cerrar el Congreso indefinidamente.", "suspender todos los derechos fundamentales.", "cambiar la Constitución sin votación."])]
for q, a, w in CONST:
    B.add("PS", "s-const", 2, q, a, w, "Los principios de la Constitución de 1991: Estado social de derecho, democracia participativa, pluralismo y dignidad humana.", "Estado SOCIAL de derecho = no solo leyes, también garantías reales (salud, educación, vivienda).")
DERG = [("derecho al voto", "Primera generación (civiles y políticos)"), ("derecho a la libertad de expresión", "Primera generación (civiles y políticos)"), ("derecho a la salud", "Segunda generación (económicos, sociales y culturales)"),
        ("derecho a la educación", "Segunda generación (económicos, sociales y culturales)"), ("derecho a la paz", "Tercera generación (colectivos y del ambiente)"), ("derecho a un ambiente sano", "Tercera generación (colectivos y del ambiente)"),
        ("derecho a la vivienda digna", "Segunda generación (económicos, sociales y culturales)"), ("derecho a un debido proceso", "Primera generación (civiles y políticos)")]
gens = sorted(set(g for _, g in DERG)) + ["Cuarta generación (derechos de las máquinas)"]
for d, g in DERG:
    B.add("PS", "s-const", 1, f"El {d} se clasifica como un derecho de", g, [x for x in gens if x != g], f"{d}: {g}.", "1.ª gen: libertades (vida, voto). 2.ª: igualdad material (salud, educación). 3.ª: solidaridad (paz, ambiente).")

# ============ 5. ECONOMÍA ============
ECO = [("Si el Banco de la República sube la tasa de interés, lo más probable es que", "los créditos se encarezcan, baje el consumo y se frene la inflación.", ["los créditos se abaraten y aumente el consumo.", "suba la inflación.", "se emitan más billetes."]),
       ("Si el precio del café en el mercado internacional cae fuertemente, en Colombia es probable que", "disminuyan los ingresos de los caficultores y de las regiones cafeteras.", ["aumenten los ingresos de los caficultores.", "baje el precio de la gasolina.", "suban las exportaciones de café en valor."]),
       ("La inflación es", "el aumento generalizado y sostenido de los precios, que reduce el poder adquisitivo.", ["la disminución de los impuestos.", "el aumento de los salarios.", "la caída del desempleo."]),
       ("Cuando la oferta de un producto disminuye y la demanda se mantiene, el precio tiende a", "subir.", ["bajar.", "mantenerse igual siempre.", "volverse cero."]),
       ("El PIB (producto interno bruto) mide", "el valor de los bienes y servicios finales producidos en un país en un periodo.", ["la cantidad de dinero que tiene el gobierno.", "la deuda externa.", "el número de empleados públicos."]),
       ("La apertura económica de los años noventa en Colombia consistió en", "reducir aranceles y barreras para facilitar el comercio internacional.", ["cerrar las fronteras al comercio.", "nacionalizar todas las empresas.", "prohibir las importaciones."]),
       ("Un efecto posible de la apertura económica sobre la industria nacional fue", "mayor competencia de productos importados, que afectó a sectores poco competitivos.", ["la eliminación total de las importaciones.", "el fin de las exportaciones.", "la desaparición del comercio."]),
       ("Si el peso colombiano se devalúa frente al dólar, se ven favorecidos principalmente", "los exportadores, porque reciben más pesos por cada dólar vendido.", ["los importadores.", "quienes viajan al exterior.", "quienes tienen deudas en dólares."]),
       ("Un impuesto progresivo es aquel que", "cobra un porcentaje mayor a quienes tienen más ingresos.", ["cobra lo mismo a todos.", "solo pagan los pobres.", "no se paga."]),
       ("El desempleo estructural se relaciona con", "la falta de correspondencia entre las habilidades de los trabajadores y lo que demanda el mercado.", ["las vacaciones de fin de año.", "el cambio de trabajo voluntario.", "los días festivos."]),
       ("El índice de desarrollo humano (IDH) combina", "salud (esperanza de vida), educación e ingresos.", ["solo el PIB.", "solo la cantidad de población.", "el número de empresas."]),
       ("La economía informal se caracteriza por", "actividades sin registro, sin contrato ni seguridad social.", ["empresas que pagan todos los impuestos.", "empleos públicos.", "multinacionales."]),
       ("Un subsidio a la gasolina tiene como efecto", "mantener bajo el precio para los consumidores, con un costo para las finanzas públicas.", ["aumentar el precio de la gasolina.", "no costarle nada al Estado.", "eliminar la contaminación."]),
       ("El modelo de sustitución de importaciones buscaba", "producir dentro del país bienes que antes se importaban, protegiendo la industria nacional.", ["importar todo lo que se consume.", "eliminar la industria nacional.", "exportar materias primas sin procesar únicamente."]),
       ("La concentración de la tierra en pocas manos se relaciona históricamente en Colombia con", "conflictos agrarios y desigualdad en el campo.", ["mayor igualdad rural.", "el fin de los conflictos.", "la industrialización total."]),
       ("El salario mínimo se ajusta cada año teniendo en cuenta, entre otros factores,", "la inflación y la productividad.", ["el precio del oro únicamente.", "el clima.", "el número de partidos políticos."])]
for q, a, w in ECO:
    B.add("PS", "s-econ", 2, q, a, w, "En economía piensa en cadenas causa-efecto: tasa de interés → crédito → consumo → precios.", "Oferta ↓ + demanda = → precio ↑. Tasa de interés ↑ → consumo ↓ → inflación ↓. Peso devaluado → ganan exportadores.")
# ============ 6. HISTORIA DE COLOMBIA ============
HC = [("El Frente Nacional (1958-1974) fue", "un acuerdo en el que liberales y conservadores se alternaron la presidencia y se repartieron los cargos públicos.", ["una guerrilla de los años sesenta.", "un movimiento estudiantil.", "un tratado de libre comercio."], "Siglo XX"),
      ("Una consecuencia del Frente Nacional fue", "la exclusión de otras fuerzas políticas, lo que algunos relacionan con el surgimiento de guerrillas.", ["el fortalecimiento de muchos partidos nuevos.", "el fin del bipartidismo para siempre.", "la creación de la Constitución de 1991."], "Siglo XX"),
      ("El asesinato de Jorge Eliécer Gaitán el 9 de abril de 1948 desencadenó", "el Bogotazo y profundizó el periodo de La Violencia.", ["la independencia de Colombia.", "la Guerra de los Mil Días.", "la separación de Panamá."], "Siglo XX"),
      ("La Guerra de los Mil Días (1899-1902) enfrentó a", "liberales y conservadores.", ["Colombia y Perú.", "guerrillas y paramilitares.", "España y la Nueva Granada."], "Siglo XIX-XX"),
      ("La separación de Panamá (1903) estuvo influida por", "el interés de Estados Unidos en construir el canal interoceánico.", ["la guerra con Venezuela.", "la Constitución de 1991.", "el Frente Nacional."], "Siglo XX"),
      ("La masacre de las bananeras (1928) ocurrió en el contexto de", "una huelga de trabajadores contra la United Fruit Company.", ["una guerra civil entre partidos.", "una protesta estudiantil.", "la independencia de Panamá."], "Siglo XX"),
      ("El Grito de Independencia del 20 de julio de 1810 se asocia con", "el episodio del florero de Llorente en Santafé.", ["la batalla de Boyacá.", "la Constitución de 1886.", "el Bogotazo."], "Independencia"),
      ("La batalla de Boyacá (1819) fue decisiva porque", "abrió el camino a la independencia definitiva de la Nueva Granada frente a España.", ["unió a Colombia con España.", "inició la Guerra de los Mil Días.", "creó el Frente Nacional."], "Independencia"),
      ("La Regeneración, liderada por Rafael Núñez, dio origen a", "la Constitución centralista de 1886.", ["la Constitución de 1991.", "la Gran Colombia.", "el Frente Nacional."], "Siglo XIX"),
      ("El Acuerdo de Paz de 2016 se firmó entre", "el gobierno colombiano y las FARC-EP.", ["el gobierno y el ELN únicamente.", "Colombia y Venezuela.", "liberales y conservadores."], "Siglo XXI"),
      ("La «Revolución en Marcha» de Alfonso López Pumarejo (1934-1938) impulsó", "reformas sociales, laborales y agrarias, y una reforma constitucional en 1936.", ["la separación de Panamá.", "la Constitución de 1991.", "la apertura económica."], "Siglo XX"),
      ("El periodo conocido como «La Violencia» (aprox. 1946-1958) se caracterizó por", "enfrentamientos violentos entre seguidores de los partidos liberal y conservador, sobre todo en zonas rurales.", ["una guerra contra España.", "la lucha contra el narcotráfico.", "una revolución industrial."], "Siglo XX"),
      ("La Gran Colombia (1819-1831) estaba conformada por territorios de", "las actuales Colombia, Venezuela, Ecuador y Panamá.", ["Colombia, Perú y Bolivia.", "Colombia y México.", "solo Colombia y Venezuela."], "Independencia"),
      ("La abolición de la esclavitud en Colombia se decretó en", "1851, durante el gobierno de José Hilario López.", ["1810, con el grito de independencia.", "1991, con la Constitución.", "1948, tras el Bogotazo."], "Siglo XIX"),
      ("El desplazamiento forzado en Colombia ha generado", "crecimiento desordenado de las ciudades y pérdida de tierras y redes sociales de las víctimas.", ["mayor población rural.", "aumento de la producción agrícola.", "disminución de la pobreza urbana."], "Siglo XX-XXI")]
for q, a, w, per in HC:
    B.add("PS", "s-hist-col", 2, q, a, w, f"Ubica el hecho en su contexto ({per}) y relaciona causas y consecuencias.", "Línea del tiempo exprés: 1810 grito → 1819 Boyacá → 1886 Constitución centralista → 1899 Mil Días → 1903 Panamá → 1948 Bogotazo → 1958 Frente Nacional → 1991 nueva Constitución → 2016 Acuerdo de Paz.")
ORDEN = [("Bogotazo", 1948), ("Frente Nacional", 1958), ("Constitución de 1991", 1991), ("Separación de Panamá", 1903), ("Guerra de los Mil Días", 1899), ("Batalla de Boyacá", 1819), ("Acuerdo de Paz con las FARC", 2016), ("Abolición de la esclavitud", 1851)]
for i in range(10):
    s = R.sample(ORDEN, 3); good = sorted(s, key=lambda x: x[1])
    perms = [s, s[::-1], [s[1], s[0], s[2]], [s[2], s[0], s[1]], [s[0], s[2], s[1]]]
    perms = [p for p in perms if p != good]
    B.add("PS", "s-hist-col", 2, f"¿Cuál es el orden cronológico correcto de estos hechos: {', '.join(x[0] for x in s)}?", " → ".join(x[0] for x in good), [" → ".join(x[0] for x in p) for p in perms], " → ".join(f"{x[0]} ({x[1]})" for x in good), "Ancla los hechos en siglos: XIX (independencia, Mil Días), XX (Bogotazo, Frente Nacional), XXI (Acuerdo de Paz).")

# ============ 7. HISTORIA UNIVERSAL ============
HU = [("La Revolución Francesa (1789) difundió ideas como", "la soberanía popular y los derechos del hombre y del ciudadano.", ["el poder absoluto del rey.", "la esclavitud como derecho.", "el fin de las constituciones."]),
      ("La Revolución Industrial (siglo XVIII-XIX) transformó la sociedad porque", "introdujo máquinas y fábricas, impulsó la urbanización y creó la clase obrera.", ["eliminó el trabajo en las ciudades.", "acabó con el comercio.", "devolvió la economía a la agricultura de subsistencia."]),
      ("La Guerra Fría (1947-1991) fue", "una rivalidad política, económica e ideológica entre Estados Unidos y la Unión Soviética sin guerra directa entre ellos.", ["una guerra en la Antártida.", "una guerra entre Colombia y Perú.", "un conflicto entre Francia e Inglaterra en la Edad Media."]),
      ("La caída del Muro de Berlín (1989) simbolizó", "el fin de la división de Alemania y el declive del bloque soviético.", ["el inicio de la Segunda Guerra Mundial.", "la creación de la Unión Soviética.", "la independencia de Estados Unidos."]),
      ("Una causa de la Primera Guerra Mundial fue", "la competencia imperialista y el sistema de alianzas entre potencias europeas.", ["la invención de internet.", "la Revolución Francesa.", "la caída del Muro de Berlín."]),
      ("El Holocausto fue", "el genocidio sistemático de judíos y otros grupos por el régimen nazi.", ["una revolución industrial.", "un tratado de paz.", "una epidemia medieval."]),
      ("La Ilustración (siglo XVIII) defendía", "la razón, la ciencia y la crítica al absolutismo.", ["la obediencia ciega al rey.", "la superstición.", "la eliminación de la educación."]),
      ("La Declaración Universal de los Derechos Humanos (1948) surgió como respuesta a", "las atrocidades de la Segunda Guerra Mundial.", ["la Revolución Industrial.", "la conquista de América.", "la Guerra Fría únicamente."]),
      ("El proceso de descolonización en África y Asia después de 1945 consistió en", "la independencia de colonias frente a potencias europeas.", ["la colonización de Europa por África.", "la creación de nuevos imperios europeos.", "la unificación de todos los países africanos."]),
      ("La globalización se caracteriza por", "la intensa integración económica, tecnológica y cultural entre países.", ["el aislamiento total de los países.", "el fin del comercio internacional.", "la desaparición de internet."]),
      ("El apartheid en Sudáfrica fue", "un sistema de segregación racial legalizado.", ["una guerra mundial.", "un sistema de igualdad racial.", "un modelo económico de libre mercado."]),
      ("La Revolución Rusa de 1917 llevó a", "la creación de un Estado socialista que luego formó la Unión Soviética.", ["el regreso del zar.", "la democracia liberal en Rusia.", "la unión de Rusia con Estados Unidos."])]
for q, a, w in HU:
    B.add("PS", "s-hist-mun", 2, q, a, w, "En historia universal, relaciona el hecho con sus causas y su legado.", "No memorices fechas exactas: ICFES pide relacionar hechos con procesos (causas, consecuencias, cambios y continuidades).")

# ============ 8. GEOGRAFÍA ============
GEO = [("La región Andina concentra la mayor parte de la población colombiana. Una razón geográfica es", "su clima templado y frío de montaña, favorable históricamente para asentamientos y agricultura.", ["que es la región más plana del país.", "que tiene clima desértico.", "que no tiene ríos."]),
       ("La región del Pacífico colombiano se caracteriza por", "altas precipitaciones, gran biodiversidad y población mayoritariamente afrodescendiente.", ["ser un desierto.", "tener las ciudades más grandes del país.", "tener nieves perpetuas."]),
       ("La Orinoquía (Llanos Orientales) es reconocida por", "sus extensas sabanas y la ganadería extensiva.", ["sus glaciares.", "sus selvas de manglar.", "su desierto."]),
       ("La región Caribe tiene como actividades económicas importantes", "el comercio portuario, el turismo y la ganadería.", ["la explotación de glaciares.", "la caficultura de alta montaña exclusivamente.", "la pesca en el océano Pacífico."]),
       ("El río Magdalena ha sido importante históricamente porque", "fue la principal vía de comunicación entre el interior y el Caribe.", ["nace en la Amazonía.", "desemboca en el Pacífico.", "es el más corto del país."]),
       ("La Amazonía colombiana es estratégica porque", "regula el clima, alberga gran biodiversidad y captura carbono.", ["es la zona más poblada.", "tiene clima desértico.", "es la principal productora de café."]),
       ("Colombia tiene costas en", "el mar Caribe y el océano Pacífico.", ["solo en el Caribe.", "el Atlántico sur y el Índico.", "el Pacífico y el Índico."]),
       ("Los pisos térmicos en Colombia se explican principalmente por", "la variación de la temperatura con la altitud en las cordilleras.", ["la distancia al Polo Norte.", "las estaciones del año.", "la cercanía a Europa."]),
       ("La deforestación en el arco amazónico está asociada principalmente con", "la ampliación de la frontera agropecuaria, la ganadería y los cultivos ilícitos.", ["el turismo de playa.", "la construcción de metros.", "la pesca artesanal."]),
       ("Colombia no tiene cuatro estaciones porque", "está ubicada en la zona ecuatorial, cerca de la línea del Ecuador.", ["está en el hemisferio sur.", "no tiene montañas.", "tiene un solo río."]),
       ("El fenómeno de El Niño en Colombia suele causar", "sequías y aumento de temperaturas en varias regiones.", ["lluvias torrenciales en todo el país.", "nevadas en la costa.", "terremotos."]),
       ("La urbanización acelerada sin planificación puede generar", "asentamientos informales en zonas de riesgo y déficit de servicios públicos.", ["más bosques.", "menos población urbana.", "mejores servicios automáticamente."])]
for q, a, w in GEO:
    B.add("PS", "s-geo", 2, q, a, w, "Relaciona la característica del espacio (relieve, clima, recursos) con las prácticas humanas.", "Geografía ICFES = espacio + sociedad: ¿cómo influye el territorio en la gente y la gente en el territorio?")

# ============ 9. FUENTES Y PREJUICIOS ============
FUENTES = [("una carta escrita por un soldado durante la Guerra de los Mil Días", "Primaria"), ("un libro de historia escrito en 2020 sobre la Guerra de los Mil Días", "Secundaria"),
           ("una fotografía del Bogotazo tomada en 1948", "Primaria"), ("una enciclopedia que resume la independencia", "Secundaria"), ("el texto original de la Constitución de 1991", "Primaria"),
           ("un artículo académico que analiza la Constitución de 1991", "Secundaria"), ("una entrevista a una víctima del conflicto armado", "Primaria"), ("un documental que interpreta los hechos con base en archivos", "Secundaria"),
           ("el diario personal de una líder sindical de los años 30", "Primaria"), ("una reseña de un libro sobre el Frente Nacional", "Secundaria")]
for f, t in FUENTES:
    B.add("IP", "s-fuentes", 1, f"Para una investigación histórica, {f} se considera, en general, una fuente", t.lower(), [x for x in ["primaria", "secundaria", "terciaria", "ficticia"] if x != t.lower()], f"Fuente {t.lower()}: {'testimonio directo de la época' if t == 'Primaria' else 'interpreta o analiza fuentes primarias'}.", "Primaria = «estuvo ahí» (documento de la época). Secundaria = «habla sobre» (análisis posterior).")
PREJ = [("«Los jóvenes de hoy no tienen valores ni interés por nada.»", "una generalización que atribuye a todo un grupo una característica negativa sin evidencia."),
        ("«Las personas de esa región son perezosas.»", "un estereotipo que descalifica a un grupo por su origen."),
        ("«Las mujeres no saben manejar dinero.»", "un prejuicio de género que generaliza sin fundamento."),
        ("«Los campesinos no entienden de tecnología.»", "un estereotipo que subestima a un grupo social."),
        ("«Los migrantes vienen a quitarnos el trabajo.»", "una generalización que culpa a un grupo de un problema complejo."),
        ("«Los que viven en barrios populares son peligrosos.»", "un estigma que asocia pobreza con delincuencia sin evidencia."),
        ("«Los indígenas viven en el pasado.»", "un prejuicio que niega la diversidad y contemporaneidad de los pueblos indígenas."),
        ("«Los mayores no pueden aprender cosas nuevas.»", "un estereotipo por edad sin fundamento.")]
for e, a in PREJ:
    B.add("IP", "s-fuentes", 2, f"En un debate alguien afirma: {e} Esta afirmación es problemática porque constituye", a, ["un dato estadístico verificado.", "una fuente primaria confiable.", "una opinión imparcial basada en estudios."], "Un prejuicio generaliza sobre un grupo sin evidencia y puede discriminar.", "Señales de prejuicio: «todos», «nunca», «esa gente», «los de…». Busca la generalización.")
USO = [("Para demostrar que la mayoría de colombianos apoya una reforma, un político cita una encuesta hecha solo entre militantes de su partido.", "La muestra no es representativa de la población colombiana, por lo que no sirve para esa conclusión."),
       ("Un estudiante quiere saber cómo vivían los obreros en 1920 y usa como única fuente una película de 2015.", "La película es una interpretación posterior; conviene contrastarla con fuentes de la época."),
       ("Un artículo afirma que una empresa no contamina y su única fuente es un informe pagado por la misma empresa.", "Hay conflicto de interés: la fuente podría no ser imparcial."),
       ("Para explicar la historia de una vereda, un investigador entrevista solo al hacendado más rico.", "Solo recoge una perspectiva; debería incluir otras voces de la comunidad."),
       ("Una noticia viral cita «un estudio de Harvard» sin enlace, autor ni fecha.", "La fuente no es verificable; no puede comprobarse su existencia ni contenido.")]
for t, a in USO:
    B.add("IP", "s-fuentes", 3, f"{t} ¿Cuál es la principal limitación del uso de esta fuente?", a, ["No hay ninguna limitación: la fuente es suficiente.", "La fuente es demasiado reciente para ser útil.", "La fuente es primaria y por eso es falsa."], "Evalúa: ¿quién la produjo?, ¿con qué interés?, ¿es representativa?, ¿se puede verificar?", "Pregunta de oro: ¿quién lo dice, con qué interés y con qué evidencia?")

# ============ 10. PERSPECTIVAS DE ACTORES ============
CASOS = [
 ("Una empresa minera quiere explotar oro en un municipio. La alcaldía ve ingresos por regalías; los campesinos temen por el agua; un grupo de jóvenes desempleados espera trabajo; una organización ambiental advierte sobre daños al páramo.",
  [("¿Cuál actor prioriza principalmente la dimensión económica del proyecto?", "La alcaldía, por los ingresos de regalías.", ["Los campesinos, por el agua.", "La organización ambiental.", "Ninguno de los actores."]),
   ("¿Qué preocupación comparten los campesinos y la organización ambiental?", "Los posibles efectos del proyecto sobre el agua y el ecosistema.", ["El aumento de regalías.", "La falta de empleo juvenil.", "El precio internacional del oro."]),
   ("¿Qué propuesta tendría MÁS probabilidad de ser aceptada por la mayoría de actores?", "Un estudio de impacto ambiental independiente, con consulta a la comunidad y compromisos de empleo local.", ["Iniciar la explotación de inmediato sin consultar.", "Prohibir cualquier actividad económica en el municipio.", "Que la empresa decida sola sin participación."])]),
 ("En un barrio se propone convertir un lote baldío en un parqueadero. Los comerciantes lo apoyan porque atraería clientes; las madres comunitarias piden un parque infantil; la junta de acción comunal propone un salón comunal; la policía advierte que el lote es usado para delinquir.",
  [("¿Qué tienen en común todas las propuestas?", "Todas buscan darle un uso al lote, aunque con intereses distintos.", ["Todas buscan beneficiar solo a los comerciantes.", "Ninguna propone cambiar el lote.", "Todas son ilegales."]),
   ("La preocupación de la policía se relaciona principalmente con la dimensión", "de seguridad del barrio.", ["ambiental exclusivamente.", "religiosa.", "deportiva."]),
   ("¿Qué solución integra mejor los intereses en juego?", "Diseñar un espacio mixto (parque y salón comunal) con iluminación, concertado en un cabildo con la comunidad.", ["Vender el lote al mejor postor.", "Dejar el lote abandonado.", "Construir el parqueadero sin consultar."])]),
 ("Un colegio quiere prohibir los celulares durante toda la jornada. Algunos docentes lo apoyan para mejorar la concentración; varios padres temen no poder comunicarse con sus hijos; los estudiantes dicen que los usan para consultar en clase; el psicólogo menciona el ciberacoso.",
  [("¿Cuál argumento se basa en la comunicación familiar?", "El de los padres, que temen no poder contactar a sus hijos.", ["El de los docentes, por la concentración.", "El del psicólogo, por el ciberacoso.", "El de los estudiantes, para consultar."]),
   ("¿Qué medida responde a varias perspectivas a la vez?", "Permitir el celular solo en actividades pedagógicas y emergencias, con acuerdos construidos con estudiantes y padres.", ["Prohibirlo totalmente sin excepciones.", "Permitirlo sin ninguna regla.", "Expulsar a quien lo use."]),
   ("La postura del psicólogo aporta a la discusión la dimensión", "de convivencia y bienestar emocional.", ["económica.", "geográfica.", "jurídica internacional."])]),
 ("Una comunidad indígena se opone a una carretera que atravesaría su territorio sagrado. El gobierno departamental argumenta que la vía reducirá los costos de transporte de los campesinos; los comerciantes la apoyan; una ONG recuerda el derecho a la consulta previa.",
  [("¿Qué derecho fundamental de la comunidad indígena está en juego?", "La consulta previa sobre proyectos que afectan su territorio.", ["El derecho al voto.", "La libertad de prensa.", "El derecho al habeas corpus."]),
   ("La postura del gobierno departamental se basa principalmente en", "los beneficios económicos y de movilidad para la región.", ["la protección del territorio sagrado.", "la libertad religiosa.", "la consulta previa."]),
   ("Desde la Constitución de 1991, ¿qué debe ocurrir antes de construir la carretera?", "Realizar la consulta previa con la comunidad indígena.", ["Nada, porque prima el interés económico.", "Solo consultar a los comerciantes.", "Un referendo nacional."])]),
 ("En una ciudad se propone restringir la circulación de carros particulares (pico y placa más estricto). Los ambientalistas lo apoyan por la calidad del aire; los taxistas lo apoyan por menos tráfico; los dueños de carros se oponen; los comerciantes temen menos clientes.",
  [("¿Qué actores coinciden en apoyar la medida, aunque por razones diferentes?", "Ambientalistas (aire) y taxistas (tráfico).", ["Dueños de carros y comerciantes.", "Comerciantes y ambientalistas.", "Todos se oponen."]),
   ("¿Qué medida complementaria disminuiría la oposición de los dueños de carros?", "Mejorar el transporte público y las ciclovías como alternativa real.", ["Aumentar los impuestos a la gasolina sin alternativas.", "Prohibir los taxis.", "Eliminar el transporte público."]),
   ("La preocupación de los comerciantes evidencia que la medida tiene efectos en la dimensión", "económica.", ["exclusivamente ambiental.", "religiosa.", "deportiva."])]),
 ("Tras el Acuerdo de Paz, en una vereda conviven excombatientes en reincorporación, víctimas del conflicto y nuevos colonos. Las víctimas piden verdad y reparación; los excombatientes, garantías de seguridad y proyectos productivos; los colonos, títulos de tierra.",
  [("¿Qué buscan principalmente las víctimas según el caso?", "Verdad y reparación.", ["Títulos de tierra.", "Proyectos productivos para excombatientes.", "Nuevas elecciones."]),
   ("¿Qué iniciativa favorecería la convivencia entre los grupos?", "Espacios de diálogo y proyectos productivos conjuntos acompañados por el Estado.", ["Separar físicamente a los grupos para siempre.", "Ignorar las demandas de las víctimas.", "Prohibir la llegada de colonos."]),
   ("La demanda de los colonos se relaciona principalmente con", "el acceso formal a la tierra.", ["la justicia transicional.", "la libertad de cultos.", "el habeas corpus."])])]
for ctx, qs in CASOS:
    cid = B.context(f"caso-{len(B.ctx)+1}", "Situación", ctx, "caso")
    for q, a, w in qs:
        B.add("IP", "s-persp", 2 if "dimensión" in q else 3, q, a, w, "Identifica qué gana o pierde cada actor; las buenas soluciones integran varias perspectivas.", "Tabla mental: ACTOR | ¿QUÉ QUIERE? | ¿POR QUÉ? | ¿QUÉ TEME? — y busca la opción que dialoga con todos.", ctx=cid)

# ============ 11. PENSAMIENTO SISTÉMICO ============
SIS = [("Para reducir accidentes, una ciudad baja el límite de velocidad a 50 km/h.", "Ambiental: menos emisiones y ruido; económica: viajes algo más largos para transportadores."),
       ("Un municipio decide prohibir la pesca durante la época de reproducción de los peces.", "Ambiental: recuperación de las especies; económica: pérdida temporal de ingresos de los pescadores."),
       ("El gobierno sube los impuestos a las bebidas azucaradas.", "Salud: posible reducción del consumo de azúcar; económica: aumento de precios para consumidores y efecto en productores."),
       ("Se construye una represa para generar energía.", "Energética: más electricidad; social y ambiental: inundación de tierras y desplazamiento de comunidades."),
       ("Un colegio implementa la jornada única.", "Educativa: más tiempo de aprendizaje; económica y social: necesidad de alimentación escolar y ajuste de horarios familiares."),
       ("Se prohíbe la venta ambulante en el centro de la ciudad.", "Urbana: andenes despejados; social y económica: pérdida de ingresos de vendedores informales."),
       ("Se fumigan cultivos ilícitos con químicos desde el aire.", "Política: presión contra el narcotráfico; ambiental y de salud: posible daño a cultivos lícitos, agua y personas."),
       ("Una ciudad crea un sistema de bicicletas públicas.", "Ambiental: menos contaminación; de salud: más actividad física; urbana: necesidad de infraestructura segura.")]
alts = ["Solo tiene efectos positivos en todas las dimensiones.", "No tiene ningún efecto económico ni social.", "Solo afecta la dimensión religiosa de la población.", "Solo tiene efectos en otros países."]
for t, a in SIS:
    B.add("PR", "s-sist", 3, f"{t} ¿Qué efectos en distintas dimensiones podría tener esta medida?", a, R.sample(alts, 3), "Toda intervención social tiene efectos en varias dimensiones (económica, ambiental, política, cultural), a veces opuestos.", "Pensamiento sistémico: «toda medida tiene un costo y un beneficio». Busca la opción con DOS dimensiones y efectos mixtos.")
    B.add("PR", "s-sist", 2, f"{t} Un analista dice que la medida «solo tiene beneficios». ¿Por qué este análisis es incompleto?", "Porque no considera los efectos negativos o costos que la medida puede tener en otras dimensiones.", ["Porque la medida no tiene ningún beneficio.", "Porque el analista no es experto.", "Porque todas las medidas son malas."], "Un análisis sistémico pondera beneficios y costos.", "Desconfía de las opciones que ven una sola cara del problema.")
MODELOS = [("Un gobierno aplica un modelo de libre mercado reduciendo la intervención estatal en la economía. Un efecto esperado es", "mayor competencia y eficiencia, pero con riesgo de aumentar desigualdades si no hay políticas sociales.", ["la eliminación de toda desigualdad.", "el control total de precios por el Estado.", "el fin del comercio."]),
           ("Un modelo de desarrollo sostenible propone", "satisfacer las necesidades actuales sin comprometer las de las futuras generaciones.", ["explotar todos los recursos lo más rápido posible.", "detener toda actividad económica.", "crecer sin considerar el ambiente."]),
           ("El enfoque de desarrollo humano evalúa el progreso de un país principalmente por", "la ampliación de las capacidades y oportunidades de las personas.", ["el número de rascacielos.", "el tamaño del ejército.", "solo el crecimiento del PIB."]),
           ("Una política de economía circular busca", "reducir, reutilizar y reciclar para disminuir residuos y uso de materias primas.", ["aumentar los productos desechables.", "producir sin límites.", "importar toda la basura."])]
for q, a, w in MODELOS:
    B.add("PR", "s-sist", 3, q, a, w, "Los modelos conceptuales (libre mercado, desarrollo sostenible, desarrollo humano) orientan decisiones sociales con ventajas y riesgos.", "Modelos: pregunta ¿qué prioriza? y ¿a quién puede dejar por fuera?")

# ============ 12. CONVIVENCIA Y CIUDADANÍA ============
CONV = [("Dos estudiantes discuten por el uso de la cancha en el descanso. ¿Qué acción favorece una solución pacífica?", "Dialogar con un mediador y acordar turnos para el uso de la cancha.", ["Que el más fuerte decida.", "Prohibir el uso de la cancha a ambos para siempre.", "Ignorar el conflicto."]),
        ("Un compañero es objeto de burlas constantes por su acento regional. La actitud más coherente con el respeto a la diversidad es", "rechazar las burlas y reconocer el valor de la diversidad cultural.", ["reírse para no quedar mal con el grupo.", "pedirle que cambie su acento.", "no meterse porque no es problema propio."]),
        ("En el gobierno escolar, el consejo directivo es la instancia que", "toma decisiones sobre el funcionamiento del colegio con participación de la comunidad educativa.", ["califica a los estudiantes.", "elige al presidente de la República.", "reemplaza a los padres."]),
        ("La justicia restaurativa, frente a una falta en el colegio, propone", "que quien causó el daño lo reconozca y lo repare, restableciendo las relaciones.", ["castigar sin escuchar a nadie.", "expulsar siempre al responsable.", "ignorar la falta."]),
        ("En una asamblea se toma una decisión por mayoría, pero un grupo minoritario no está de acuerdo. En una democracia, este grupo", "debe respetar la decisión, pero conserva el derecho a expresar su desacuerdo y a seguir proponiendo.", ["pierde todos sus derechos.", "puede impedir por la fuerza que se cumpla.", "debe abandonar la comunidad."]),
        ("El ciberacoso entre estudiantes vulnera principalmente", "la dignidad, la intimidad y el buen nombre de la víctima.", ["el derecho al voto.", "la libertad de cultos.", "el derecho a la propiedad."]),
        ("Un vecino pone música a alto volumen todas las noches. Antes de acudir a la policía, una acción adecuada es", "conversar con él respetuosamente o acudir a un conciliador de la comunidad.", ["dañarle su equipo de sonido.", "insultarlo en redes sociales.", "poner música más fuerte."]),
        ("La tolerancia en una sociedad pluralista implica", "respetar formas de vida y creencias diferentes, dentro del marco de los derechos humanos.", ["aceptar cualquier conducta, incluso si viola derechos.", "imponer una sola forma de pensar.", "evitar todo contacto con quien piensa diferente."])]
for q, a, w in CONV:
    B.add("IP", "s-conviv", 2, q, a, w, "Las competencias ciudadanas valoran el diálogo, la mediación y el respeto por los derechos de todos.", "En convivencia, la opción correcta casi siempre incluye DIÁLOGO + RESPETO + REPARACIÓN, nunca la fuerza ni la indiferencia.")

# ============ 13. GENERADOR DE PERSPECTIVAS ============
DIMS = ["económica", "ambiental", "social", "cultural", "política", "de salud", "de seguridad", "educativa"]
ESCEN = [
 ("la construcción de un aeropuerto en una zona de humedales", [("la gobernación", "atraer turismo e inversión", "económica"), ("los ambientalistas", "proteger las aves migratorias del humedal", "ambiental"), ("los pescadores artesanales", "conservar su fuente de sustento", "económica"), ("los vecinos", "evitar el ruido de los aviones", "de salud")]),
 ("la legalización de los mototaxis en un municipio", [("los mototaxistas", "formalizar su trabajo y tener ingresos estables", "económica"), ("la secretaría de movilidad", "reducir la accidentalidad", "de seguridad"), ("las empresas de buses", "evitar la competencia", "económica"), ("los usuarios rurales", "tener transporte barato y rápido", "social")]),
 ("el cierre de una escuela rural con pocos estudiantes", [("la secretaría de educación", "reducir costos concentrando estudiantes en otra sede", "económica"), ("las familias", "evitar que los niños caminen dos horas a otra escuela", "educativa"), ("la docente", "conservar su trabajo y el vínculo con la vereda", "social"), ("los líderes comunitarios", "mantener la escuela como centro de la vida comunitaria", "cultural")]),
 ("la prohibición de las corridas de toros", [("los defensores de los animales", "evitar el maltrato animal", "ambiental"), ("los aficionados taurinos", "preservar una tradición que consideran cultural", "cultural"), ("los trabajadores de la plaza", "no perder su empleo", "económica"), ("el concejo municipal", "responder a la presión ciudadana y a la ley", "política")]),
 ("la instalación de cámaras de vigilancia con reconocimiento facial en el centro", [("la policía", "identificar delincuentes más rápido", "de seguridad"), ("organizaciones de derechos humanos", "proteger la privacidad de los ciudadanos", "política"), ("los comerciantes", "reducir los robos a sus locales", "económica"), ("los jóvenes", "evitar ser vigilados y estigmatizados", "social")]),
 ("un proyecto de turismo masivo en una isla habitada por una comunidad raizal", [("los inversionistas", "obtener ganancias con hoteles", "económica"), ("la comunidad raizal", "proteger su territorio, su lengua y sus costumbres", "cultural"), ("los biólogos marinos", "proteger los arrecifes de coral", "ambiental"), ("los jóvenes de la isla", "conseguir empleo sin tener que migrar", "económica")]),
 ("el aumento del precio del pasaje de transporte público", [("la empresa operadora", "cubrir sus costos y mantener el servicio", "económica"), ("los estudiantes", "poder pagar el transporte para ir a clase", "educativa"), ("la alcaldía", "evitar protestas y mantener las finanzas", "política"), ("los trabajadores informales", "no gastar una parte mayor de sus ingresos", "social")]),
 ("la erradicación forzada de cultivos de coca en una vereda", [("el gobierno nacional", "cumplir metas de lucha antidrogas", "política"), ("los campesinos cultivadores", "no perder su único ingreso sin alternativas", "económica"), ("los líderes sociales", "promover la sustitución voluntaria con proyectos productivos", "social"), ("la población de la zona", "evitar enfrentamientos violentos", "de seguridad")]),
 ("la construcción de un relleno sanitario cerca de un barrio", [("la empresa de aseo", "disponer la basura de la ciudad a menor costo", "económica"), ("los vecinos", "evitar malos olores y enfermedades", "de salud"), ("los recicladores", "ser incluidos en la gestión de residuos", "social"), ("la autoridad ambiental", "evitar la contaminación del agua subterránea", "ambiental")]),
 ("la eliminación del uniforme en un colegio", [("los estudiantes", "expresar su identidad con su ropa", "cultural"), ("algunos padres", "evitar gastos en ropa de marca", "económica"), ("las directivas", "mantener la identidad institucional", "educativa"), ("los orientadores", "prevenir la discriminación por la apariencia", "social")]),
 ("la ampliación de una vía sobre un bosque urbano", [("los conductores", "reducir los trancones", "económica"), ("los colectivos ambientales", "conservar los árboles y la fauna urbana", "ambiental"), ("los vecinos mayores", "mantener un espacio para caminar", "de salud"), ("la constructora", "ejecutar un contrato rentable", "económica")]),
 ("una reforma que exige presentar la cédula digital para votar", [("la Registraduría", "modernizar y reducir el fraude", "política"), ("los adultos mayores rurales", "no quedar excluidos por falta de acceso tecnológico", "social"), ("los partidos de oposición", "garantizar que no se restrinja la participación", "política"), ("las empresas de tecnología", "obtener contratos de implementación", "económica")]),
 ("la llegada masiva de migrantes a una ciudad fronteriza", [("los migrantes", "acceder a trabajo, salud y educación", "social"), ("algunos trabajadores locales", "no ver reducidos sus salarios por la competencia", "económica"), ("el hospital público", "atender la demanda con recursos suficientes", "de salud"), ("la alcaldía", "pedir apoyo del gobierno nacional", "política")]),
 ("la instalación de un parque eólico en La Guajira", [("las empresas de energía", "producir energía renovable rentable", "económica"), ("comunidades wayuu", "ser consultadas y respetar sus territorios sagrados", "cultural"), ("el gobierno", "cumplir metas de transición energética", "política"), ("ornitólogos", "evitar la muerte de aves por las turbinas", "ambiental")]),
 ("la regulación de plataformas de domicilios", [("los repartidores", "tener seguridad social y pagos justos", "social"), ("las plataformas", "mantener un modelo flexible y rentable", "económica"), ("los restaurantes", "reducir las comisiones que pagan", "económica"), ("el Ministerio del Trabajo", "garantizar derechos laborales", "política")]),
]

ESCEN += [
 ("la peatonalización de la calle principal de un pueblo", [("los comerciantes", "aumentar las ventas con más peatones", "económica"), ("los transportadores", "no perder la ruta de buses", "económica"), ("los adultos mayores", "caminar seguros sin carros", "de salud"), ("la alcaldía", "revitalizar el centro histórico", "cultural")]),
 ("la implementación de la jornada laboral de cuatro días", [("los trabajadores", "tener más tiempo para su familia", "social"), ("los empresarios", "no perder productividad", "económica"), ("el Ministerio del Trabajo", "mejorar las condiciones laborales", "política"), ("los psicólogos laborales", "reducir el estrés y el agotamiento", "de salud")]),
 ("la construcción de una cárcel en las afueras de un municipio", [("el Ministerio de Justicia", "reducir el hacinamiento carcelario", "política"), ("los vecinos", "evitar la inseguridad y la desvalorización de sus casas", "de seguridad"), ("las familias de los presos", "visitarlos más cerca", "social"), ("los comerciantes locales", "aprovechar la llegada de nuevos empleos", "económica")]),
 ("la prohibición del fracking en una región petrolera", [("las petroleras", "aumentar la producción de gas y petróleo", "económica"), ("los campesinos", "proteger los acuíferos de la contaminación", "ambiental"), ("el gobierno regional", "mantener las regalías", "económica"), ("los científicos", "evaluar los riesgos sísmicos y del agua", "ambiental")]),
 ("la creación de un parque nacional en territorio colono", [("Parques Nacionales", "conservar la biodiversidad", "ambiental"), ("las familias colonas", "no ser desalojadas de sus fincas", "social"), ("los guías turísticos", "desarrollar ecoturismo", "económica"), ("las comunidades indígenas vecinas", "ser reconocidas como cuidadoras del territorio", "cultural")]),
 ("la regulación del consumo de comida chatarra en las tiendas escolares", [("los nutricionistas", "reducir la obesidad infantil", "de salud"), ("los tenderos escolares", "no perder sus ventas", "económica"), ("los estudiantes", "poder elegir qué comer", "social"), ("la secretaría de educación", "cumplir la ley de alimentación saludable", "política")]),
 ("la reubicación de una comunidad que vive en zona de alto riesgo por deslizamientos", [("la oficina de gestión del riesgo", "evitar una tragedia", "de seguridad"), ("las familias", "conservar sus casas y vecinos", "social"), ("la alcaldía", "encontrar terrenos y recursos para la reubicación", "económica"), ("los líderes comunitarios", "garantizar que la comunidad participe en la decisión", "política")]),
 ("la enseñanza obligatoria de una lengua indígena en los colegios de un departamento", [("los pueblos indígenas", "revitalizar su lengua y su cultura", "cultural"), ("algunos padres", "priorizar el inglés por oportunidades laborales", "educativa"), ("la gobernación", "cumplir con la protección de la diversidad cultural", "política"), ("los docentes", "recibir formación para enseñarla", "educativa")]),
 ("la venta de una empresa pública de energía a un grupo privado", [("el gobierno local", "obtener recursos para inversión social", "económica"), ("el sindicato", "proteger los empleos y salarios", "social"), ("los usuarios", "evitar alzas en las tarifas", "económica"), ("los veedores ciudadanos", "garantizar transparencia en la venta", "política")]),
 ("un plan para recuperar el río que atraviesa la ciudad", [("la empresa de acueducto", "tratar las aguas residuales", "ambiental"), ("las industrias", "no asumir costos altos de tratamiento", "económica"), ("los habitantes ribereños", "recuperar espacios de recreación", "social"), ("los pescadores", "volver a pescar en el río", "económica")]),
]
for tema, actores in ESCEN:
    ctxt = f"Se discute {tema}. " + " ".join(f"{a[0][0].upper()+a[0][1:]} busca {a[1]}." for a in actores)
    cid = B.context(f"esc-{len(B.ctx)+1}", "Situación", ctxt, "caso")
    for ac, interes, dim in actores:
        others = [x for x in actores if x[0] != ac]
        B.add("IP", "s-persp", 2, f"Según la situación, ¿cuál es el interés principal de {ac}?", interes[0].upper() + interes[1:] + ".", [o[1][0].upper() + o[1][1:] + "." for o in others], f"{ac}: {interes}.", "Relee la situación y asocia cada actor con lo que BUSCA.", ctx=cid)
        dw = [d for d in DIMS if d != dim and d not in [o[2] for o in others]][:3]
        if len(dw) < 3: dw = [d for d in DIMS if d != dim][:3]
        B.add("PR", "s-sist", 2, f"La posición de {ac} en esta situación privilegia principalmente la dimensión", dim, R.sample(dw, 3), f"{ac} busca {interes}: dimensión {dim}.", "Dimensiones: económica (plata), ambiental (naturaleza), social (bienestar de grupos), cultural (identidad), política (poder y normas).", ctx=cid)
    a1, a2 = R.sample(actores, 2)
    B.add("IP", "s-persp", 3, f"¿Por qué podría surgir un conflicto entre {a1[0]} y {a2[0]}?", f"Porque {a1[0]} busca {a1[1]}, mientras {a2[0]} busca {a2[1]}, y ambos intereses pueden chocar.", [f"Porque ambos buscan exactamente lo mismo.", f"Porque ninguno tiene intereses en la situación.", f"Porque {a1[0]} y {a2[0]} no están involucrados."], "Un conflicto aparece cuando los intereses de los actores son incompatibles o compiten por el mismo recurso.", "Conflicto = intereses que chocan. Identifica qué recurso o valor está en disputa.", ctx=cid)

# ============ 14. DERECHOS VULNERADOS ============
DV = [("Una empresa despide a una trabajadora por ser madre soltera.", "Derecho a la igualdad y a no ser discriminada"), ("A un periodista lo amenazan por publicar una investigación sobre corrupción.", "Libertad de prensa y de expresión"),
      ("Un colegio niega la matrícula a un niño porque su familia es migrante.", "Derecho a la educación"), ("La policía revisa el celular de un joven sin orden judicial.", "Derecho a la intimidad"),
      ("Un juez condena a una persona sin permitirle presentar pruebas ni abogado.", "Derecho al debido proceso"), ("A una comunidad le contaminan el agua del río del que se abastece.", "Derecho a un ambiente sano"),
      ("Un hospital se niega a atender una urgencia porque el paciente no tiene dinero.", "Derecho a la salud y a la vida"), ("A un grupo se le prohíbe reunirse pacíficamente en una plaza para expresar su opinión.", "Derecho de reunión y manifestación pacífica"),
      ("Una persona es obligada a practicar una religión en su lugar de trabajo.", "Libertad de cultos y de conciencia"), ("A un ciudadano le impiden votar por su forma de vestir.", "Derecho a participar en la conformación del poder político"),
      ("Un medio publica datos falsos que dañan la reputación de una persona.", "Derecho a la honra y al buen nombre"), ("Una niña es obligada a trabajar en una mina en lugar de ir a la escuela.", "Derechos de los niños: protección contra la explotación y derecho a la educación")]
names = [d for _, d in DV]
for t, d in DV:
    B.add("PS", "s-const", 2, f"{t} ¿Qué derecho se vulnera principalmente?", d, R.sample([x for x in names if x != d], 3), f"Se vulnera: {d.lower()}.", "Identifica qué le quitaron o impidieron a la persona: eso es el derecho vulnerado.")

# ============ 15. MÁS MEDIDAS (SISTÉMICO) ============
MED = [("Prohibir el uso de leña para cocinar en zonas rurales", "Ambiental y de salud: menos humo y deforestación; económica y cultural: costos de nuevas cocinas y cambio de prácticas tradicionales."),
       ("Construir un metro en una ciudad grande", "Movilidad y ambiental: viajes más rápidos y menos emisiones; económica: alto costo y años de obras que afectan comercios."),
       ("Subsidiar la matrícula universitaria a estudiantes de bajos ingresos", "Educativa y social: más acceso y movilidad social; fiscal: mayor gasto público que debe financiarse."),
       ("Cerrar las minas ilegales en una región", "Ambiental y de seguridad: menos contaminación y menos financiación de grupos ilegales; económica: pérdida de ingresos de quienes vivían de la minería."),
       ("Aumentar el salario mínimo por encima de la inflación", "Social: mayor poder adquisitivo de los trabajadores; económica: posible aumento de costos para pequeñas empresas e informalidad."),
       ("Crear zonas de reserva campesina", "Social y económica: acceso a tierra para campesinos; política: tensiones con grandes propietarios y otros actores."),
       ("Imponer un peaje urbano en el centro de la ciudad", "Ambiental y de movilidad: menos tráfico; económica y social: costo adicional para conductores y posible efecto en comercios."),
       ("Reemplazar las clases presenciales por virtuales en zonas rurales", "Educativa: acceso a contenidos; social: exclusión de quienes no tienen internet ni computador.")]
for t, a in MED:
    B.add("PR", "s-sist", 3, f"Se propone: {t.lower()}. ¿Qué análisis considera las distintas dimensiones de la medida?", a, R.sample(alts, 3), "Un buen análisis sistémico reconoce efectos positivos y negativos en distintas dimensiones.", "Busca la opción que nombra al menos dos dimensiones con efectos mixtos.")
    B.add("PR", "s-sist", 3, f"Se propone: {t.lower()}. ¿Qué medida complementaria reduciría sus efectos negativos?", "Acompañarla con apoyos o alternativas para los grupos que resultarían afectados.", ["Aplicarla de inmediato sin consultar a nadie.", "Ocultar sus costos a la población.", "Eliminar cualquier mecanismo de seguimiento."], "Las políticas públicas mejoran cuando prevén compensaciones a los afectados.", "Una buena política pública: objetivo claro + atención a los afectados + seguimiento.")

print("soc", B.dump("out/soc.json"))
