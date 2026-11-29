import { useMemo, useState } from "react";
import { Seg, SimLayout, Readout } from "./kit";

const Y = "#f2b705", C = "#f3f0e6", R = "#ef6a5f", G = "#4cc38a";

/* ---------- Laboratorio de conectores ---------- */
const FAM = { contraste: ["sin embargo", "no obstante", "pero", "aunque"], causa: ["porque", "ya que", "puesto que"], consecuencia: ["por lo tanto", "por eso", "en consecuencia"], adición: ["además", "asimismo", "también"], ejemplo: ["por ejemplo", "como"], conclusión: ["en conclusión", "en síntesis"] };
const FCOL = { contraste: "#ef6a5f", causa: "#7aa2ff", consecuencia: "#f2b705", adición: "#4cc38a", ejemplo: "#c79bff", conclusión: "#ffa65c" };
const FRASES = [
  ["La ciudad construyó nuevas ciclovías", "contraste", "los accidentes de ciclistas no disminuyeron"],
  ["Las abejas polinizan muchos cultivos", "consecuencia", "su desaparición afectaría la producción de alimentos"],
  ["El río se desbordó", "causa", "llovió sin parar durante una semana"],
  ["El reciclaje reduce la basura", "adición", "genera empleo para muchas familias"],
  ["Colombia tiene frutas exóticas", "ejemplo", "el lulo, la pitahaya y la guanábana"],
  ["Los datos muestran un aumento sostenido de la temperatura", "conclusión", "el calentamiento es medible"],
];
export function Conectores({ compact }) {
  const [i, setI] = useState(0);
  const [pick, setPick] = useState(null);
  const [a, fam, b] = FRASES[i];
  const all = useMemo(() => Object.entries(FAM).flatMap(([f, l]) => l.slice(0, 2).map((w) => [w, f])), []);
  const ok = pick && pick[1] === fam;
  return (
    <SimLayout compact={compact}
      stage={<div style={{ padding: 18 }}>
        <p style={{ fontFamily: "Newsreader, serif", fontSize: 24, color: C, lineHeight: 1.5, textAlign: "center" }}>
          {a}, <span style={{ padding: "2px 12px", borderRadius: 8, background: pick ? FCOL[pick[1]] : "rgba(255,255,255,.1)", color: pick ? "#1d2b26" : Y, fontWeight: 700 }}>{pick ? pick[0] : "______"}</span> {b}.
        </p>
        {pick && <p style={{ textAlign: "center", fontWeight: 800, fontSize: 18, color: ok ? G : R }}>{ok ? `✓ Correcto: relación de ${fam}` : `✗ «${pick[0]}» expresa ${pick[1]}; aquí la relación es de ${fam}`}</p>}
        <div style={{ display: "flex", gap: 6, flexWrap: "wrap", justifyContent: "center", marginTop: 14 }}>
          {Object.entries(FCOL).map(([f, c]) => <span key={f} style={{ fontSize: 12, padding: "3px 10px", borderRadius: 99, background: c, color: "#1d2b26", fontWeight: 700 }}>{f}</span>)}
        </div>
      </div>}
      panel={<><div className="sim-tiles">{all.map(([w, f]) => <button key={w} className={`sim-tile ${pick?.[0] === w ? (f === fam ? "ok" : "no") : ""}`} onClick={() => setPick([w, f])} style={{ borderLeft: `5px solid ${FCOL[f]}` }}>{w}</button>)}</div>
        <button className="btn btn-pencil btn-sm" onClick={() => { setI((i + 1) % FRASES.length); setPick(null); }}>Siguiente frase →</button></>}
      note="Semáforo: PERO frena (contraste), ADEMÁS acelera (suma), POR LO TANTO llega (consecuencia), PORQUE devuelve (causa)." />
  );
}

/* ---------- Línea del tiempo de Colombia ---------- */
const EVENTOS = [[1810, "Grito de independencia", "Florero de Llorente en Santafé."], [1819, "Batalla de Boyacá", "Independencia definitiva de la Nueva Granada."], [1851, "Abolición de la esclavitud", "Gobierno de José Hilario López."], [1886, "Constitución de 1886", "Centralista, de la Regeneración (Núñez)."], [1899, "Guerra de los Mil Días", "Liberales vs conservadores (1899-1902)."], [1903, "Separación de Panamá", "Interés de EE. UU. en el canal."], [1928, "Masacre de las bananeras", "Huelga contra la United Fruit Company."], [1948, "Bogotazo", "Asesinato de Gaitán; se agudiza La Violencia."], [1958, "Frente Nacional", "Alternancia liberal-conservadora (1958-1974)."], [1991, "Constitución de 1991", "Estado social de derecho, tutela, pluriétnico."], [2016, "Acuerdo de Paz", "Gobierno y FARC-EP."]];
export function Linea({ compact }) {
  const [mode, setMode] = useState("ver");
  const [sel, setSel] = useState(7);
  const [quiz, setQuiz] = useState(() => [...EVENTOS].sort(() => Math.random() - .5).slice(0, 5));
  const [order, setOrder] = useState([]);
  const X = (y) => 30 + ((y - 1800) / 230) * 460;
  const correct = [...quiz].sort((a, b) => a[0] - b[0]);
  const done = order.length === quiz.length;
  const ok = done && order.every((e, i) => e[0] === correct[i][0]);
  return (
    <SimLayout compact={compact}
      stage={mode === "ver" ? (<svg viewBox="0 0 520 260">
        <line x1="20" y1="140" x2="500" y2="140" stroke={C} strokeWidth="3" />
        {[1800, 1850, 1900, 1950, 2000].map((y) => <text key={y} x={X(y)} y="165" fill="rgba(255,255,255,.4)" fontSize="11" textAnchor="middle">{y}</text>)}
        {EVENTOS.map(([y, n], i) => (<g key={y} onClick={() => setSel(i)} style={{ cursor: "pointer" }}>
          <line x1={X(y)} y1="140" x2={X(y)} y2={i % 2 ? 110 : 120} stroke={i === sel ? Y : "rgba(255,255,255,.5)"} />
          <circle cx={X(y)} cy="140" r={i === sel ? 9 : 6} fill={i === sel ? Y : C} />
          <text x={X(y)} y={i % 2 ? 100 : 114} fill={i === sel ? Y : "rgba(255,255,255,.65)"} fontSize="10.5" textAnchor="middle" fontWeight="700">{y}</text></g>))}
        <rect x="40" y="190" width="440" height="56" rx="10" fill="rgba(255,255,255,.07)" />
        <text x="260" y="214" fill={Y} fontSize="17" textAnchor="middle" fontWeight="800">{EVENTOS[sel][0]} · {EVENTOS[sel][1]}</text>
        <text x="260" y="236" fill={C} fontSize="13" textAnchor="middle">{EVENTOS[sel][2]}</text>
      </svg>) : (<div style={{ padding: 16, color: C }}>
        <p style={{ fontWeight: 700 }}>Toca los hechos en orden cronológico:</p>
        <div className="sim-tiles">{quiz.map((e) => <button key={e[0]} disabled={order.includes(e)} className={`sim-tile ${order.includes(e) ? "on" : ""}`} onClick={() => setOrder([...order, e])}>{e[1]}</button>)}</div>
        <ol style={{ marginTop: 14 }}>{order.map((e, i) => <li key={e[0]} style={{ color: done ? (e[0] === correct[i][0] ? G : R) : C }}>{e[1]} {done && `(${e[0]})`}</li>)}</ol>
        {done && <p style={{ fontWeight: 900, fontSize: 20, color: ok ? G : R }}>{ok ? "¡Perfecto! 🎉" : "Revisa el orden"}</p>}
      </div>)}
      panel={<><Seg value={mode} onChange={setMode} options={[["ver", "Explorar"], ["reto", "Reto de orden"]]} />
        {mode === "reto" && <button className="btn btn-pencil btn-sm" onClick={() => { setQuiz([...EVENTOS].sort(() => Math.random() - .5).slice(0, 5)); setOrder([]); }}>Nuevo reto</button>}
        <Readout items={[["Hechos", EVENTOS.length], ["Siglos", "XIX · XX · XXI"]]} /></>}
      note="El ICFES no pide fechas exactas: pide ubicar procesos y relacionar causas y consecuencias. Ancla cada hecho a su siglo." />
  );
}

/* ---------- ¿Qué mecanismo uso? (árbol de decisión) ---------- */
const TREE = {
  q: "¿Qué necesitas?", o: [
    ["Proteger un derecho", { q: "¿De quién es el derecho?", o: [
      ["De una persona (fundamental)", { q: "¿La persona está detenida ilegalmente?", o: [["Sí", { r: "Habeas corpus", d: "Se resuelve en 36 horas. Protege la libertad." }], ["No", { r: "Acción de tutela", d: "Derechos fundamentales. El juez decide en 10 días." }]] }],
      ["De la comunidad (colectivo)", { r: "Acción popular", d: "Ambiente sano, espacio público, moralidad administrativa." }],
      ["De un grupo que ya sufrió un daño y pide plata", { r: "Acción de grupo", d: "Indemnización a un grupo de personas afectadas." }]] }],
    ["Que una autoridad cumpla una ley", { r: "Acción de cumplimiento", d: "Exige aplicar una ley o acto administrativo." }],
    ["Pedir información o respuesta", { r: "Derecho de petición", d: "La entidad debe responder en el plazo legal (15 días hábiles por regla general)." }],
    ["Participar en decisiones", { q: "¿Qué tipo de decisión?", o: [
      ["Aprobar o derogar una norma", { r: "Referendo", d: "REForma normas." }], ["Respaldar una decisión del presidente", { r: "Plebiscito", d: "La PLEbe opina sobre el ejecutivo." }],
      ["Responder una pregunta local o nacional", { r: "Consulta popular", d: "Ej.: ¿minería en el municipio?" }], ["Sacar a un alcalde o gobernador", { r: "Revocatoria del mandato", d: "Por incumplir el programa." }],
      ["Discutir en público con el concejo", { r: "Cabildo abierto", d: "Sesión abierta de concejo o JAL." }], ["Proponer una ley", { r: "Iniciativa popular legislativa", d: "Ciudadanos presentan proyectos." }]] }],
  ] };
export function Mecanismos({ compact }) {
  const [path, setPath] = useState([]);
  let node = TREE; const crumbs = []; path.forEach((i) => { crumbs.push(node.o[i][0]); node = node.o[i][1]; });
  return (
    <SimLayout compact={compact}
      stage={<div style={{ padding: 20, color: C, minHeight: 260 }}>
        <div style={{ fontSize: 12, opacity: .6, marginBottom: 10 }}>{["Inicio", ...crumbs].join("  →  ")}</div>
        {node.r ? (<div style={{ textAlign: "center", paddingTop: 20 }}><div style={{ fontFamily: "var(--f-d)", fontWeight: 900, fontSize: 40, color: Y }}>{node.r}</div><p style={{ fontSize: 18 }}>{node.d}</p></div>)
          : (<><h3 style={{ fontSize: 26, marginBottom: 14 }}>{node.q}</h3><div style={{ display: "grid", gap: 10 }}>{node.o.map(([l], i) => <button key={l} className="sim-tile" style={{ fontSize: 16, padding: "12px 16px", textAlign: "left" }} onClick={() => setPath([...path, i])}>{l} →</button>)}</div></>)}
      </div>}
      panel={<><button className="btn btn-chalk btn-sm" disabled={!path.length} onClick={() => setPath(path.slice(0, -1))}>← Atrás</button><button className="btn btn-pencil btn-sm" onClick={() => setPath([])}>Empezar de nuevo</button></>}
      note="TUtela = TUs derechos · POPULAR = del PUEBLO · GRUPO = la plata · REFerendo = REForma normas · PLEbiscito = la PLEbe opina." />
  );
}

/* ---------- Ramas del poder y organismos ---------- */
const RAMAS = [
  { n: "Legislativa", c: "#7aa2ff", items: [["Congreso (Senado + Cámara)", "Hace las leyes, reforma la Constitución y hace control político."], ["Asambleas y concejos", "Corporaciones administrativas territoriales (no son rama legislativa en sentido estricto)."]] },
  { n: "Ejecutiva", c: "#f2b705", items: [["Presidente", "Jefe de Estado, de gobierno y suprema autoridad administrativa."], ["Ministerios", "Dirigen sectores (educación, salud…)."], ["Gobernadores y alcaldes", "Ejecutan en departamentos y municipios."]] },
  { n: "Judicial", c: "#4cc38a", items: [["Corte Constitucional", "Guarda la Constitución; revisa leyes y tutelas."], ["Corte Suprema", "Máximo tribunal ordinario."], ["Consejo de Estado", "Máximo tribunal de lo contencioso administrativo."], ["Fiscalía", "Investiga delitos y acusa ante los jueces."]] },
  { n: "Órganos de control", c: "#ef6a5f", items: [["Procuraduría", "Vigila la CONDUCTA de los servidores (disciplinaria)."], ["Contraloría", "Vigila la PLATA pública (gestión fiscal)."], ["Defensoría del Pueblo", "Promueve y defiende los derechos humanos."]] },
  { n: "Organización electoral", c: "#c79bff", items: [["Registraduría", "Organiza elecciones, registro civil y cédulas."], ["Consejo Nacional Electoral", "Vigila partidos y campañas."]] },
];
export function Ramas({ compact }) {
  const [s, setS] = useState([3, 1]);
  const it = RAMAS[s[0]].items[s[1]];
  return (
    <SimLayout compact={compact}
      stage={<div style={{ padding: 14 }}>
        <div style={{ display: "grid", gridTemplateColumns: "repeat(5, 1fr)", gap: 8 }}>
          {RAMAS.map((r, i) => (<div key={r.n} style={{ display: "flex", flexDirection: "column", gap: 6 }}>
            <div style={{ background: r.c, color: "#1d2b26", fontWeight: 900, fontFamily: "var(--f-d)", borderRadius: 10, padding: "8px 6px", textAlign: "center", fontSize: 13 }}>{r.n}</div>
            {r.items.map(([n], j) => <button key={n} onClick={() => setS([i, j])} className={`sim-tile ${s[0] === i && s[1] === j ? "on" : ""}`} style={{ fontSize: 12, padding: "6px 6px" }}>{n}</button>)}
          </div>))}
        </div>
        <div style={{ marginTop: 16, background: "rgba(255,255,255,.07)", borderRadius: 12, padding: 14, borderLeft: `6px solid ${RAMAS[s[0]].c}` }}>
          <div style={{ fontFamily: "var(--f-d)", fontWeight: 900, fontSize: 22, color: Y }}>{it[0]}</div><div style={{ color: C, fontSize: 16 }}>{it[1]}</div>
        </div>
      </div>}
      panel={<Readout items={[["Ramas", "3"], ["Control", "Procuraduría · Contraloría · Defensoría"]]} />}
      note="ConTRAloría = la PLATA · PROcuraduría = el PROceder · FISCALÍA = el delito (y es rama judicial)." />
  );
}

/* ---------- Máquina del tiempo verbal ---------- */
const TENSES = [
  { n: "Present simple", f: "I work / She works", s: "every day, usually, always", ex: "She goes to school by bus.", pos: [50], kind: "hábito" },
  { n: "Present continuous", f: "I am working", s: "now, Look!, at the moment", ex: "Look! It is raining.", pos: [50], kind: "ahora" },
  { n: "Past simple", f: "I worked / went", s: "yesterday, last…, ago", ex: "We went to the museum last Sunday.", pos: [20], kind: "terminado" },
  { n: "Past continuous", f: "I was working", s: "while, when + past", ex: "I was cooking when you called.", pos: [15, 28], kind: "en progreso" },
  { n: "Present perfect", f: "I have worked", s: "ever, never, yet, already, since, for", ex: "I have lived here since 2019.", pos: [22, 50], kind: "pasado → hoy" },
  { n: "Future (will)", f: "I will work", s: "tomorrow, I think…, probably", ex: "I think it will rain.", pos: [80], kind: "predicción" },
  { n: "Going to", f: "I am going to work", s: "plans, evidence", ex: "Look at those clouds! It's going to rain.", pos: [75], kind: "plan / evidencia" },
];
export function Tiempos({ compact }) {
  const [i, setI] = useState(4);
  const t = TENSES[i];
  const X = (p) => 30 + p * 4.6;
  return (
    <SimLayout compact={compact}
      stage={<svg viewBox="0 0 520 250">
        <line x1="20" y1="120" x2="500" y2="120" stroke={C} strokeWidth="3" markerEnd="url(#ar)" />
        <defs><marker id="ar" markerWidth="10" markerHeight="10" refX="6" refY="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill={C} /></marker></defs>
        <text x={X(10)} y="150" fill="rgba(255,255,255,.5)" fontSize="13" textAnchor="middle">PAST</text><text x={X(50)} y="150" fill={Y} fontSize="13" textAnchor="middle" fontWeight="800">NOW</text><text x={X(90)} y="150" fill="rgba(255,255,255,.5)" fontSize="13" textAnchor="middle">FUTURE</text>
        <line x1={X(50)} y1="100" x2={X(50)} y2="140" stroke={Y} strokeWidth="2" strokeDasharray="4 3" />
        {t.pos.length === 2 ? <rect x={X(t.pos[0])} y="108" width={X(t.pos[1]) - X(t.pos[0])} height="24" rx="12" fill="rgba(242,183,5,.5)" /> : <circle cx={X(t.pos[0])} cy="120" r="12" fill={Y} />}
        <text x="260" y="40" fill={Y} fontSize="22" textAnchor="middle" fontWeight="900">{t.n}</text>
        <text x="260" y="66" fill={C} fontSize="15" textAnchor="middle" fontFamily="IBM Plex Mono">{t.f}</text>
        <text x="260" y="190" fill={G} fontSize="15" textAnchor="middle">Pistas: {t.s}</text>
        <text x="260" y="220" fill={C} fontSize="15" textAnchor="middle" fontStyle="italic">«{t.ex}»</text>
      </svg>}
      panel={<div className="sim-tiles">{TENSES.map((x, k) => <button key={x.n} className={`sim-tile ${k === i ? "on" : ""}`} onClick={() => setI(k)}>{x.n}</button>)}</div>}
      note="Antes de mirar las opciones, busca la palabra pista (yesterday, since, now, tomorrow) cerca del espacio en blanco." />
  );
}
