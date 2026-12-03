# Quinientos · Taller Saber 11 — Guía de instalación y uso

Plataforma para que los profes preparen el ICFES (Saber 11) de forma práctica y divertida:
presentaciones por tema, Trucoteca, simulaciones, juegos, simulacros y un banco de **2.523 preguntas**
(≈ 500 por prueba) con explicación y tip. Backend: **Google Apps Script + Google Sheets**.

---

## 1. Base de datos (Google Sheets + Apps Script)

1. Crea una Google Sheet llamada **QUINIENTOS ICFES**.
2. Menú **Extensiones → Apps Script**. Borra lo que haya en `Code.gs` y pega TODO el archivo `apps-script/Code.gs`. Guarda.
3. En el selector de funciones elige **`setupQuinientos`** y pulsa ▶ **Ejecutar** (acepta los permisos).
   Se crean las hojas `Users`, `Questions`, `Collections`, `Class_Log`, `Game_Scores` y `Simulacros`,
   con validaciones y un usuario de prueba: `profe@quinientos.app` / `icfes500`.
4. **Implementar → Nueva implementación → Tipo: Aplicación web**
   - Ejecutar como: **Yo**
   - Quién tiene acceso: **Cualquier usuario**
5. Copia la URL que termina en `/exec`.

> ⚠️ Cada vez que cambies `Code.gs`: **Implementar → Gestionar implementaciones → ✏️ → Versión: Nueva versión → Implementar**. La URL no cambia.

### Usuarios (hoja `Users`)

| User_Id | Nombre | Email | Password | Rol | Areas | Activo |
|---|---|---|---|---|---|---|
| U002 | Ana Gómez | ana@colegio.edu.co | clave123 | teacher | mat,cie | TRUE |

- `Rol`: `teacher` o `admin` (el admin puede editar/borrar preguntas y colecciones de todos).
- Para mayor seguridad, ejecuta una vez la función **`hashPasswords`**: convierte las claves a SHA-256.
- Otras utilidades en el editor: `clearSessions` (cierra todas las sesiones), `limpiarCache` (si editas la hoja a mano), `testQuinientos`.

## 2. Conectar el front

Elige **una** opción:

- **Vercel / Netlify (recomendado):** crea la variable de entorno `VITE_SCRIPT_URL` con la URL `/exec`.
- **En el código:** pega la URL en `src/api.js` → `export const SCRIPT_URL = "https://script.google.com/macros/s/…/exec";`

Si la URL está vacía, la app funciona en **modo demo** (todo se guarda en el navegador) con
`profe@quinientos.app` / `icfes500`.

## 3. Correr y desplegar

```bash
npm install
npm run dev        # http://localhost:3000
npm run build      # genera dist/
```

- **Vercel:** importa el repo → Framework *Vite* → Build `npm run build` → Output `dist`. `vercel.json` ya trae el rewrite para rutas.
- **Netlify:** Build `npm run build`, Publish `dist`. `public/_redirects` ya está incluido.

---

## 4. ¿Qué trae?

| Sección | Para qué sirve |
|---|---|
| **Panel** | Cuenta regresiva al examen, las 5 pruebas, pregunta y truco del día, diario de clases. |
| **Las 5 pruebas** | Competencias y % según los marcos del Icfes, niveles de desempeño, temas, simulaciones y trucos de cada prueba. |
| **Temas (59)** | Ideas clave, truco, ejemplo resuelto paso a paso, trampas, simulación y todas sus preguntas. Botón **Presentar**. |
| **Presentación** | Diapositivas con revelado por clic: portada → qué evalúa → ideas → truco → ejemplo → laboratorio → 3 preguntas tipo ICFES → trampas → estrategia → ticket de salida. Teclas: `→`/espacio avanza, `←` retrocede, `F` pantalla completa, `Esc` salir. |
| **Trucoteca (141)** | Mnemotecnias (*Coca con Hielo*, *Pájaros Volando*, *P de Podio*, *TUtela*…), atajos, descarte y trampas. Tarjetas que se voltean, modo proyectar y favoritos. |
| **Laboratorio (18)** | Simulaciones interactivas: porcentajes, regla de tres, funciones, círculo unitario, dados, media/mediana, Venn, gases, circuitos, tiro horizontal, balanceo, Punnett, pirámide, conectores, mecanismos, ramas del poder, línea del tiempo, tiempos verbales. |
| **Juegos (4)** | ¿Quién quiere ser 500?, Tablero ICFES, Ruleta del saber y Duelo relámpago. |
| **Simulacro** | Personalizado o *Mini Saber 11* proporcional, con cronómetro, hoja de respuestas, resultados por prueba/competencia/tema y puntaje global estimado. |
| **Banco** | 2.523 preguntas + las de los profes. Filtros, modo práctica (con ✕ para **tachar** opciones), proyectar, seleccionar y exportar CSV. |
| **Mis preguntas** | Formulario completo (con contexto/lectura) y **carga rápida**. |
| **Colecciones** | Sets ordenados para cada clase, compartibles entre profes. |
| **Guía y puntaje 500** | Estructura del examen, calculadora del puntaje global y plan de preparación. |

### Elegir las preguntas de los juegos (no todo al azar)

En todos los juegos y en el simulacro hay tres modos:

1. **Al azar con filtros** — área, temas y nivel.
2. **Elegir a mano** — selector con buscador; el orden de la lista es el orden del juego.
3. **Una colección** — tus sets guardados (opcionalmente mezclados).

Desde el **Banco** también puedes marcar preguntas y pulsar **Jugar con estas**.

---

## 5. Carga rápida de preguntas

Ve a **Mis preguntas → Carga rápida**. Se detecta el formato automáticamente.

**Formato en bloques** (ideal para escribir en Word o WhatsApp). Separa preguntas con `---`.
Marca la correcta con `*` al final o con `R: B`.

```
TEMA: m-porc
NIVEL: 2
P: Un celular de $ 500.000 tiene 20 % de descuento. ¿Cuánto se paga?
A) $ 480.000
B) $ 400.000 *
C) $ 100.000
D) $ 520.000
E: 500.000 × 0,8 = 400.000
T: Descontar 20 % = multiplicar por 0,8
---
CTX: (opcional) Texto o situación que acompaña la pregunta
P: ¿Qué conector expresa contraste?
A) además
B) por lo tanto
C) sin embargo *
D) porque
```

Líneas opcionales: `AREA:` (mat · lec · soc · cie · ing), `TEMA:`, `NIVEL:` (1 · 2 · 3), `CTX:`, `E:` explicación, `T:` truco.

**Formato tabla** (copiado de Excel/Sheets con tabulaciones, o separado por `|`):

```
Pregunta | A | B | C | D | Correcta | Explicación | Tip
¿Cuánto es el 25 % de 80? | 15 | 20 | 25 | 40 | B | 80 ÷ 4 = 20 | 25 % = un cuarto
```

También puedes descargar la **Plantilla CSV** y pegar filas directamente en la hoja `Questions`
(luego ejecuta `limpiarCache` o espera 10 minutos).

### Códigos de tema

**Matemáticas** (`AREA: mat`)

| Código TEMA | Tema |
|---|---|
| `m-porc` | Porcentajes y variación |
| `m-prop` | Proporcionalidad y regla de tres |
| `m-rac` | Racionales, notación científica y estimación |
| `m-lin` | Función lineal y razón de cambio |
| `m-ecu` | Ecuaciones, sistemas y procedimientos |
| `m-fun` | Cuadráticas, exponenciales y logaritmos |
| `m-suc` | Sucesiones y patrones |
| `m-geo` | Áreas, perímetros y volúmenes |
| `m-sem` | Semejanza, Pitágoras, Tales y escalas |
| `m-trig` | Trigonometría |
| `m-coord` | Plano cartesiano y transformaciones |
| `m-est` | Estadística descriptiva |
| `m-conteo` | Conteo, combinaciones y permutaciones |
| `m-prob` | Probabilidad |
| `m-conj` | Conjuntos y diagramas de Venn |

**Lectura Crítica** (`AREA: lec`)

| Código TEMA | Tema |
|---|---|
| `l-local` | Vocabulario en contexto y contenido local |
| `l-conect` | Conectores y relaciones entre enunciados |
| `l-estruct` | Estructura, tesis y argumentos |
| `l-voces` | Voces, narradores y personajes |
| `l-literario` | Textos literarios y lenguaje figurado |
| `l-disc` | Textos discontinuos |
| `l-filo` | Textos filosóficos |
| `l-falacias` | Validez de argumentos y falacias |
| `l-intencion` | Intención, estrategias discursivas y valoraciones |
| `l-intertext` | Relaciones entre textos y contexto |

**Sociales y Ciudadanas** (`AREA: soc`)

| Código TEMA | Tema |
|---|---|
| `s-const` | Constitución de 1991 y Estado social de derecho |
| `s-ramas` | Ramas del poder y organismos de control |
| `s-mecan` | Mecanismos de participación y protección |
| `s-econ` | Economía y modelos |
| `s-hist-col` | Historia de Colombia |
| `s-hist-mun` | Historia universal |
| `s-geo` | Geografía y espacio |
| `s-fuentes` | Fuentes, prejuicios y argumentos |
| `s-persp` | Perspectivas de actores sociales |
| `s-sist` | Pensamiento sistémico |
| `s-conviv` | Convivencia, conflicto y diversidad |

**Ciencias Naturales** (`AREA: cie`)

| Código TEMA | Tema |
|---|---|
| `c-cine` | Cinemática |
| `c-din` | Dinámica y fuerzas |
| `c-ener` | Energía y conservación |
| `c-elec` | Circuitos eléctricos |
| `c-ondas` | Ondas, sonido y luz |
| `c-termo` | Calor, temperatura y presión |
| `c-mat` | Materia, mezclas y separación |
| `c-atom` | Átomo, tabla periódica y enlaces |
| `c-reac` | Reacciones y estequiometría |
| `c-sol` | Soluciones, gases y pH |
| `c-cel` | Célula y organismos |
| `c-gen` | Genética y herencia |
| `c-eco` | Ecología y ecosistemas |
| `c-evo` | Evolución |
| `c-indag` | Indagación y diseño experimental |
| `c-cts` | Ciencia, tecnología y sociedad |

**Inglés** (`AREA: ing`)

| Código TEMA | Tema |
|---|---|
| `i-p1` | Part 1 · Vocabulary |
| `i-p2` | Part 2 · Notices |
| `i-p3` | Part 3 · Conversations |
| `i-p4` | Part 4 · Grammar cloze (A1–A2) |
| `i-p5` | Part 5 · Literal reading |
| `i-p6` | Part 6 · Inferential reading |
| `i-p7` | Part 7 · Grammar & vocabulary (B1) |

**Competencias:** Mat `IR` `FE` `AR` · Lectura `A1` `A2` `A3` · Sociales `PS` `IP` `PR` · Ciencias `UC` `EF` `IN` · Inglés `P1`…`P7`.

---

## 6. Sobre el banco de preguntas

- Las preguntas son **originales**, escritas y generadas para la plataforma siguiendo los marcos de
  referencia públicos del Icfes (competencias, afirmaciones, evidencias y tipos de texto). No son copias
  de cuadernillos oficiales.
- Matemáticas y Ciencias usan familias paramétricas: los números cambian pero el cálculo y los
  distractores (errores típicos) se generan con la respuesta verificada.
- Lectura incluye textos literarios, informativos, filosóficos y discontinuos escritos para la app.
- Para regenerar o ampliar el banco: `tools/generador-banco/` (Python 3):

```bash
cd tools/generador-banco && mkdir -p out
for f in mat cie lec soc ing; do python3 $f.py; done
python3 build_bank.py      # escribe src/data/bank/*.json
python3 real/build_real.py # agrega las preguntas «tipo examen real» y genera unal.json
```

> Si cambias los generadores, los ids pueden moverse y algunas colecciones apuntarían a otras preguntas.


---

## 7. Novedades: tipo examen real, UNAL y cuadernillos

- **Preguntas «tipo examen real»** (150 nuevas, 30 por prueba): originales, modeladas sobre los tipos de
  pregunta, competencias y trampas de los cuadernillos liberados. En el Banco se filtran con
  «Solo tipo examen real» y llevan una etiqueta verde. Fuente: `tools/generador-banco/real/r_*.py`.
- **Admisión UNAL** (sección extra, 120 preguntas originales): análisis textual con dos textos largos
  interdisciplinarios, matemáticas, ciencias, sociales/filosofía/lógica y análisis de la imagen (figuras en
  cuadrícula generadas y verificadas por código). Tiene página propia, 6 temas con presentación, trucos y
  el **Simulacro UNAL completo** (120 preguntas · 3 h 30 min). No suma al puntaje global del Saber 11.
- **Cuadernillos reales** (menú «Cuadernillos reales»): el profe sube el PDF de un cuadernillo o pega un
  enlace de Drive, lo proyecta y marca las respuestas del grupo con 2 min por pregunta (pausa, +30 s,
  cambio de tiempo). «Mostrar respuesta» revela la clave y «Terminar y calificar» da el resultado y lo
  guarda en la hoja Simulacros. El PDF se guarda solo en ese navegador (IndexedDB); no va al repositorio.
  Incluye las claves de los cuadernillos 2 del Icfes de Ciencias, Sociales y Lectura Crítica.
- **Apps Script:** para que los profes puedan crear preguntas propias de UNAL, vuelve a desplegar
  `Code.gs` (ahora acepta el área `unal`).


---

## 8. Versión 5: banco depurado y más parecido al examen

- **Depuración automática** (`tools/generador-banco/real/build_real.py`): de cada plantilla generada se
  conservan máximo 2 variantes (3 en Inglés) y se limitan los temas que estaban inflados (conectores
  sueltos, perspectivas, sistémico, cinemática). Las explicaciones genéricas ahora empiezan con la
  respuesta correcta.
- **Lectura Crítica: 70 textos** (41 nuevos): literarios clásicos de dominio público (Cervantes, Bécquer,
  Sor Juana, Martí, Darío, Esopo), filosóficos en traducción libre (Platón, Epicuro, Séneca, Descartes,
  Hobbes, Rousseau, Hume, Wollstonecraft, Thoreau, Pascal, Mill, Bacon), informativos originales
  (noticia, columna, reseña, carta, entrevista, divulgación, reglamento) y discontinuos (tablas,
  infografías, caricaturas, etiquetas, carteles). Cada pregunta tiene explicación propia.
- **Ciencias: ~80 situaciones nuevas** con modelos (partículas, circuitos, fuerzas, rayos, red trófica,
  célula, Punnett), gráficas, tablas y diseño experimental.
- **Matemáticas: 30 preguntas con figura** (áreas compuestas, Pitágoras, ángulos, semejanza, plano
  cartesiano, gráficas, ruletas, sectores).
- **Sociales: ~50 preguntas nuevas** con fuentes (Constitución arts. 1, 13 y 86; Declaración de 1789;
  Carta de Jamaica), casos con actores, datos y mecanismos de participación.
- **Simulacro con tiempo por pregunta**: cronómetro de la pregunta actual, promedio por prueba, las
  preguntas donde más se demoraron y alerta de respuestas apresuradas.
- **Repasar mis errores** (menú): repetición espaciada (1, 3, 7, 14 y 30 días). Entran las preguntas
  falladas en simulacros y al practicar en el banco. Se guarda en el navegador.
