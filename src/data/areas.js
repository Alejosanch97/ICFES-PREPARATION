/* =====================================================================
   Las 5 pruebas de Saber 11 según los marcos de referencia del Icfes
   (Matemáticas 2019, Lectura Crítica, Sociales y Ciudadanas,
   Ciencias Naturales e Inglés) y los niveles de desempeño vigentes.
   ===================================================================== */
export const AREAS = [
  {
    id: "mat", nombre: "Matemáticas", corto: "Mate", color: "#2b59c3", soft: "#dfe7fb", glyph: "∑", preguntas: 50, peso: 3,
    lema: "Interpretar, plantear y argumentar con números, figuras y datos.",
    competencias: [
      { code: "IR", nombre: "Interpretación y representación", pct: 34, afirmacion: "Comprende y transforma la información cuantitativa y esquemática presentada en distintos formatos.", evidencias: ["Da cuenta de las características básicas de la información en series, gráficas, tablas y esquemas.", "Transforma la representación de una o más piezas de información."] },
      { code: "FE", nombre: "Formulación y ejecución", pct: 43, afirmacion: "Frente a un problema con información cuantitativa, plantea e implementa estrategias que lleven a soluciones adecuadas.", evidencias: ["Diseña planes para la solución de problemas.", "Ejecuta un plan de solución para un problema cuantitativo o esquemático."] },
      { code: "AR", nombre: "Argumentación", pct: 23, afirmacion: "Valida procedimientos y estrategias matemáticas utilizadas para dar solución a problemas.", evidencias: ["Plantea afirmaciones que sustentan o refutan una interpretación.", "Argumenta a favor o en contra de un procedimiento.", "Establece la validez o pertinencia de una solución propuesta."] },
    ],
    componentes: [{ n: "Álgebra y cálculo", pct: "35-40 %" }, { n: "Estadística", pct: "35-40 %" }, { n: "Geometría", pct: "20-35 %" }],
    contextos: ["Familiares o personales", "Laborales u ocupacionales", "Comunitarios o sociales", "Matemáticos o científicos"],
    niveles: [
      { n: 1, r: "0 – 35", d: "Lee información puntual en tablas o gráficas con escala explícita." },
      { n: 2, r: "36 – 50", d: "Compara y relaciona datos; extrae información local y global directa." },
      { n: 3, r: "51 – 70", d: "Hace transformaciones aritméticas y algebraicas sencillas: proporcionalidad, conversiones, áreas." },
      { n: 4, r: "71 – 100", d: "Resuelve y justifica con probabilidad, propiedades algebraicas, trigonometría y funciones." },
    ],
    claves: ["Calculadora NO se permite: estima y descarta opciones absurdas.", "Casi la mitad de la prueba es Formulación y ejecución: planear antes de operar.", "En Argumentación, ejecuta tú el procedimiento propuesto con números sencillos."],
  },
  {
    id: "lec", nombre: "Lectura Crítica", corto: "Lectura", color: "#c93b3b", soft: "#f8e0dc", glyph: "¶", preguntas: 41, peso: 3,
    lema: "Leer lo que dice, cómo se articula y qué tan válido es.",
    competencias: [
      { code: "A1", nombre: "Identifica y entiende contenidos locales", pct: 25, afirmacion: "Identifica y entiende los contenidos locales que conforman un texto.", evidencias: ["Entiende el significado de los elementos locales de un texto.", "Identifica eventos narrados explícitamente y los personajes involucrados."] },
      { code: "A2", nombre: "Comprende cómo se articulan las partes", pct: 42, afirmacion: "Comprende cómo se articulan las partes de un texto para darle un sentido global.", evidencias: ["Comprende la estructura formal y la función de sus partes.", "Identifica y caracteriza voces o situaciones.", "Comprende relaciones entre enunciados.", "Identifica ideas en un texto informativo.", "Identifica relaciones en textos discontinuos."] },
      { code: "A3", nombre: "Reflexiona y evalúa el contenido", pct: 33, afirmacion: "Reflexiona a partir de un texto y evalúa su contenido.", evidencias: ["Establece la validez e implicaciones de un enunciado.", "Relaciona un texto con otros textos.", "Reconoce contenidos valorativos.", "Reconoce estrategias discursivas.", "Contextualiza el texto."] },
    ],
    componentes: [{ n: "Literarios continuos (cuento, poema, teatro)", pct: "24 %" }, { n: "Informativos no filosóficos", pct: "30 %" }, { n: "Informativos filosóficos", pct: "30 %" }, { n: "Discontinuos (tablas, infografías, caricaturas)", pct: "≈16 %" }],
    contextos: ["Literal (¿qué dice?)", "Inferencial (¿cómo se relaciona?)", "Crítico (¿qué tan válido es?)"],
    niveles: [
      { n: 1, r: "0 – 35", d: "Identifica elementos literales en textos cortos y cotidianos." },
      { n: 2, r: "36 – 50", d: "Comprende relaciones locales y el sentido global en textos sencillos." },
      { n: 3, r: "51 – 65", d: "Infiere, reconoce voces, tesis y estructura en textos más complejos." },
      { n: 4, r: "66 – 100", d: "Evalúa argumentos, estrategias discursivas y relaciones entre textos." },
    ],
    claves: ["No mide conocimiento enciclopédico ni teorías filosóficas: todo está en el texto.", "42 % de la prueba es sentido global: conectores, estructura, voces.", "La opción correcta nunca dice más (ni menos) de lo que el texto permite."],
  },
  {
    id: "soc", nombre: "Sociales y Ciudadanas", corto: "Sociales", color: "#b8741a", soft: "#f6e6cc", glyph: "⚖", preguntas: 50, peso: 3,
    lema: "Pensar lo social desde conceptos, perspectivas y sistemas.",
    competencias: [
      { code: "PS", nombre: "Pensamiento social", pct: 30, afirmacion: "Comprende modelos conceptuales y dimensiones espaciales y temporales de eventos y problemáticas sociales.", evidencias: ["Identifica y usa conceptos sociales básicos.", "Conoce el Estado social de derecho, la organización del Estado y los mecanismos de participación.", "Localiza en tiempo y espacio eventos históricos y prácticas sociales."] },
      { code: "IP", nombre: "Interpretación y análisis de perspectivas", pct: 40, afirmacion: "Contextualiza y evalúa usos de fuentes y argumentos; comprende perspectivas de distintos actores.", evidencias: ["Inscribe una fuente en su contexto.", "Evalúa usos y límites de una fuente.", "Devela prejuicios e intenciones.", "Reconoce y compara perspectivas de actores."] },
      { code: "PR", nombre: "Pensamiento reflexivo y sistémico", pct: 30, afirmacion: "Evalúa usos sociales de las ciencias sociales y comprende que los problemas y sus soluciones involucran distintas dimensiones.", evidencias: ["Analiza modelos conceptuales en decisiones sociales.", "Relaciona dimensiones de una situación problemática.", "Analiza efectos de una intervención en distintas dimensiones."] },
    ],
    componentes: [{ n: "Competencias ciudadanas", pct: "60 %" }, { n: "Ciencias sociales", pct: "40 %" }],
    contextos: ["Historia y cultura", "Relaciones espaciales y ambientales", "Relaciones ético-políticas"],
    niveles: [
      { n: 1, r: "0 – 40", d: "Reconoce derechos ciudadanos en situaciones sencillas." },
      { n: 2, r: "41 – 55", d: "Reconoce deberes del Estado y factores que generan un conflicto." },
      { n: 3, r: "56 – 70", d: "Contextualiza fuentes y relaciona dimensiones de un problema." },
      { n: 4, r: "71 – 100", d: "Evalúa soluciones, modelos y perspectivas en problemas complejos." },
    ],
    claves: ["No evalúa tu opinión ni fechas memorizadas: evalúa cómo analizas.", "60 % es ciudadanía: mecanismos, Constitución, perspectivas.", "Las opciones extremas o que favorecen a un solo actor casi nunca son la correcta."],
  },
  {
    id: "cie", nombre: "Ciencias Naturales", corto: "Ciencias", color: "#17866b", soft: "#d8efe7", glyph: "⚗", preguntas: 58, peso: 3,
    lema: "Usar, explicar e indagar con biología, química, física y CTS.",
    competencias: [
      { code: "UC", nombre: "Uso comprensivo del conocimiento científico", pct: 30, afirmacion: "Asocia fenómenos naturales con conceptos e identifica sus características.", evidencias: ["Relaciona componentes de circuitos, energía, fuerzas y ondas.", "Establece relaciones entre fenómenos biológicos.", "Diferencia reacciones y hace cálculos con conservación de masa y carga."] },
      { code: "EF", nombre: "Explicación de fenómenos", pct: 30, afirmacion: "Explica cómo ocurren fenómenos con base en observaciones, patrones y conceptos; analiza efectos de recursos y tecnologías.", evidencias: ["Explica principios de salud individual y pública.", "Explica efectos de tecnologías y recursos.", "Elabora explicaciones con modelos de cinemática, termodinámica, ondas y circuitos."] },
      { code: "IN", nombre: "Indagación", pct: 40, afirmacion: "Comprende que a partir de la investigación científica se construyen explicaciones; deriva conclusiones de datos.", evidencias: ["Identifica variables y diseña experimentos.", "Interpreta tablas y gráficas.", "Diferencia evidencias de conclusiones.", "Plantea hipótesis basadas en evidencias."] },
    ],
    componentes: [{ n: "Biológico", pct: "30 %" }, { n: "Químico", pct: "30 %" }, { n: "Físico", pct: "30 %" }, { n: "Ciencia, tecnología y sociedad (CTS)", pct: "10 %" }],
    contextos: ["Entorno vivo", "Entorno físico", "Entorno químico", "CTS"],
    niveles: [
      { n: 1, r: "0 – 40", d: "Reconoce información explícita en tablas o gráficas de una sola variable." },
      { n: 2, r: "41 – 55", d: "Asocia datos con nociones básicas (velocidad, imantación, filtración)." },
      { n: 3, r: "56 – 70", d: "Interrelaciona leyes y teorías con dos o más variables; diferencia evidencia y conclusión." },
      { n: 4, r: "71 – 100", d: "Usa conceptos y modelos para resolver problemas y plantear preguntas de investigación." },
    ],
    claves: ["Indagación es el 40 %: variables, control, conclusiones de tablas.", "Lee los ejes y las unidades antes de mirar la curva.", "Usa g = 10 m/s² y K = °C + 273 para calcular rápido."],
  },
  {
    id: "ing", nombre: "Inglés", corto: "Inglés", color: "#6b4fbb", soft: "#e7e0f7", glyph: "Aa", preguntas: 55, peso: 1,
    lema: "Leer y usar la lengua: vocabulario, avisos, diálogos, gramática y textos.",
    competencias: [
      { code: "P1", nombre: "Parte 1 · Léxico", pct: null, afirmacion: "Relaciona descripciones con palabras (Pre A1–A1).", evidencias: ["Comprende definiciones sencillas de objetos, lugares y profesiones."] },
      { code: "P2", nombre: "Parte 2 · Avisos", pct: null, afirmacion: "Reconoce el propósito de un aviso y dónde aparece (Pre A1).", evidencias: ["Identifica el lugar de un letrero según su propósito."] },
      { code: "P3", nombre: "Parte 3 · Conversaciones", pct: null, afirmacion: "Completa conversaciones cortas con la respuesta pertinente (Pre A1–A2).", evidencias: ["Usa el lenguaje adecuado a la situación comunicativa."] },
      { code: "P4", nombre: "Parte 4 · Gramática (A1–A2)", pct: null, afirmacion: "Elige la palabra que completa un texto (gramática).", evidencias: ["Reconoce tiempos verbales, preposiciones y artículos."] },
      { code: "P5", nombre: "Parte 5 · Lectura literal", pct: null, afirmacion: "Comprende información explícita mediante paráfrasis (A2–B1).", evidencias: ["Selecciona la paráfrasis que responde la pregunta."] },
      { code: "P6", nombre: "Parte 6 · Lectura inferencial", pct: null, afirmacion: "Infiere intención del autor e ideas generales (B1).", evidencias: ["Identifica propósito, actitud y sentido global."] },
      { code: "P7", nombre: "Parte 7 · Gramática y léxico (B1)", pct: null, afirmacion: "Completa un texto eligiendo la palabra adecuada (B1).", evidencias: ["Usa colocaciones, conectores y estructuras complejas."] },
    ],
    componentes: [{ n: "Competencia lexical", pct: "P1" }, { n: "Competencia pragmática", pct: "P2–P3" }, { n: "Competencia gramatical", pct: "P4 · P7" }, { n: "Competencia lectora", pct: "P5 · P6" }],
    contextos: ["Personal y familiar", "Escolar y académico", "Noticias, redes y tecnología"],
    niveles: [
      { n: "Pre A1", r: "0 – 36", d: "Reconoce palabras simples en frases cortas sobre lo cotidiano." },
      { n: "A1", r: "37 – 57", d: "Comprende textos muy breves y vocabulario frecuente." },
      { n: "A2", r: "58 – 70", d: "Comprende textos cortos y gramática básica en contexto." },
      { n: "B1", r: "71 – 100", d: "Comprende ideas principales e infiere en textos claros." },
    ],
    claves: ["Pesa 1 (las demás pesan 3), pero sus 55 preguntas son las más «rápidas».", "Las partes 1–3 tienen 3 opciones: ¡un acierto al azar es 33 %!", "Lee primero la pregunta y luego busca en el texto."],
  },
];

/* =====================================================================
   SECCIÓN EXTRA: Examen de admisión de la Universidad Nacional (UNAL).
   No suma al puntaje global del Saber 11; aparece en banco, juegos,
   colecciones y simulacros como una «prueba» más.
   ===================================================================== */
export const UNAL = {
  id: "unal", nombre: "Admisión UNAL", corto: "UNAL", color: "#3f5f2a", soft: "#e3ead6", glyph: "⌘", preguntas: 120, peso: "—", extra: true,
  lema: "Un solo texto, muchas disciplinas: leer, calcular, razonar y ver.",
  competencias: [
    { code: "AT", nombre: "Análisis textual", pct: 33, afirmacion: "Comprende textos largos y responde preguntas de lectura, vocabulario y de otras áreas a partir de ellos.", evidencias: ["Identifica tipo de texto, intención y tesis.", "Interpreta vocabulario, conectores y relaciones gramaticales.", "Usa datos del texto para resolver problemas de ciencias, matemáticas y sociales."] },
    { code: "MA", nombre: "Matemáticas", pct: 17, afirmacion: "Resuelve problemas de aritmética, álgebra, geometría, trigonometría, funciones y probabilidad sin calculadora.", evidencias: ["Opera con potencias, logaritmos y radicales.", "Resuelve ecuaciones, sistemas e inecuaciones.", "Interpreta funciones y figuras geométricas."] },
    { code: "CN", nombre: "Ciencias naturales", pct: 17, afirmacion: "Aplica conceptos de química, física y biología.", evidencias: ["Nomenclatura, estequiometría y redox.", "Cinemática, dinámica y energía.", "Célula, microorganismos y ecología."] },
    { code: "CS", nombre: "Ciencias sociales y filosofía", pct: 17, afirmacion: "Relaciona historia, geografía, economía, filosofía y lógica.", evidencias: ["Ubica procesos históricos de Colombia y del mundo.", "Interpreta fenómenos geográficos y económicos.", "Aplica reglas de lógica proposicional."] },
    { code: "AI", nombre: "Análisis de la imagen", pct: 17, afirmacion: "Visualiza y transforma figuras en el plano y en el espacio.", evidencias: ["Superpone figuras.", "Aplica simetrías y rotaciones.", "Reconoce figuras iguales y diferentes."] },
  ],
  componentes: [{ n: "Análisis textual", pct: "40 preg." }, { n: "Matemáticas", pct: "20 preg." }, { n: "Ciencias naturales", pct: "20 preg." }, { n: "Ciencias sociales", pct: "20 preg." }, { n: "Análisis de la imagen", pct: "20 preg." }],
  contextos: ["120 preguntas", "3 h 30 min", "Sin calculadora", "4 opciones por pregunta"],
  niveles: [
    { n: "Por reforzar", r: "0 – 40", d: "Responde preguntas literales; le falta método en matemáticas e imagen." },
    { n: "En camino", r: "41 – 60", d: "Comprende el texto y resuelve problemas de un paso." },
    { n: "Competitivo", r: "61 – 80", d: "Integra áreas y resuelve problemas de varios pasos." },
    { n: "Alto", r: "81 – 100", d: "Domina las cinco áreas con rapidez y precisión." },
  ],
  claves: ["Son 120 preguntas en 3 h 30 min: menos de 2 minutos por pregunta.", "El texto largo del inicio trae preguntas de TODAS las áreas: léelo con atención una sola vez.", "Análisis de la imagen se entrena: practica giros, simetrías y superposiciones."],
};
export const ALL_AREAS = [...AREAS, UNAL];

export const AREA = Object.fromEntries(ALL_AREAS.map((a) => [a.id, a]));
export const areaOf = (id) => AREA[id] || AREAS[0];
export const compName = (area, code) => areaOf(area).competencias.find((c) => c.code === code)?.nombre || code;

/* Puntaje global oficial: ((3·LC + 3·M + 3·SC + 3·CN + 1·I) / 13) × 5 */
export function puntajeGlobal({ lec = 0, mat = 0, soc = 0, cie = 0, ing = 0 }) {
  return Math.round(((3 * (lec + mat + soc + cie) + ing) / 13) * 5);
}
export function nivelDe(areaId, p) {
  const a = areaOf(areaId);
  for (const n of a.niveles) { const [lo, hi] = n.r.split("–").map((x) => Number(x.trim())); if (p >= lo && p <= hi) return n; }
  return a.niveles[0];
}

export const EXAMEN = {
  sesiones: [
    { n: "Sesión 1 (mañana)", d: "4 h 30 min", nota: "El orden de las pruebas lo define el cuadernillo de cada aplicación." },
    { n: "Sesión 2 (tarde)", d: "4 h 30 min", nota: "Entre sesiones hay que salir del sitio y regresar." },
  ],
  total: 254,
  cuestionario: "Además hay un cuestionario sociodemográfico que NO afecta el puntaje.",
};
