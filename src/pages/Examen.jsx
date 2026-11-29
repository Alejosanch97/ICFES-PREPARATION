import { useState } from "react";
import { AREAS, puntajeGlobal, nivelDe, EXAMEN } from "../data/areas";
import { tipsOf } from "../data/tips";
import { PageHead } from "../components/ui";

const PLAN = [
  ["8 semanas antes", "Diagnóstico: un mini simulacro de las 5 pruebas. Identifica los 3 temas más débiles por curso."],
  ["6 semanas", "Bloques por competencia: Formulación y ejecución en Mate, sentido global en Lectura, Indagación en Ciencias."],
  ["4 semanas", "Juegos semanales con colecciones de los temas débiles. Trucoteca al inicio de cada clase (5 minutos)."],
  ["2 semanas", "Simulacros cronometrados (2 min/pregunta). Revisión de errores con la explicación y el tip."],
  ["Última semana", "Repaso de trucos y trampas, estrategia de descarte y manejo del tiempo. ¡Dormir bien!"],
];

export function Examen() {
  const [p, setP] = useState({ lec: 65, mat: 65, soc: 60, cie: 60, ing: 70 });
  const g = puntajeGlobal(p);
  const set = (k, v) => setP((x) => ({ ...x, [k]: v }));
  const gain = (k) => puntajeGlobal({ ...p, [k]: Math.min(100, p[k] + 10) }) - g;
  return (
    <div className="page">
      <PageHead kicker="Saber 11 · cómo se calcula el 500" title="Guía del examen y puntaje" sub="Estructura, ponderaciones, niveles de desempeño y una calculadora para mostrarle a cada estudiante dónde rinde más su esfuerzo." />
      <div className="card" style={{ marginBottom: 20 }}>
        <div className="row between"><div><span className="kicker">Calculadora de puntaje global</span>
          <div className="global"><b>{g}</b><span className="muted">/ 500</span></div></div>
          <code style={{ fontSize: ".9rem" }}>((3·LC + 3·M + 3·SC + 3·CN + 1·I) ÷ 13) × 5</code></div>
        <div className="meter" style={{ margin: "12px 0 18px" }}><i style={{ width: (g / 500) * 100 + "%" }} /></div>
        <div className="calc">{AREAS.map((a) => { const nv = nivelDe(a.id, p[a.id]); return (
          <label key={a.id} style={{ "--gc": a.color }}><span className="small" style={{ fontWeight: 700 }}>{a.nombre} <span className="muted">×{a.peso}</span></span>
            <b>{p[a.id]}</b><input type="range" min={0} max={100} value={p[a.id]} onChange={(e) => set(a.id, Number(e.target.value))} />
            <span className="small muted">{typeof nv.n === "number" ? `Nivel ${nv.n}` : nv.n} · +10 → <b style={{ color: a.color, fontSize: ".9rem" }}>+{gain(a.id)}</b> global</span></label>); })}</div>
      </div>
      <div className="grid g2" style={{ alignItems: "start" }}>
        <div className="card">
          <h3 style={{ marginBottom: 10 }}>Estructura</h3>
          <table className="qtable"><thead><tr><th>Prueba</th><th>Preguntas</th><th>Peso</th></tr></thead>
            <tbody>{AREAS.map((a) => <tr key={a.id}><td style={{ textAlign: "left" }}><span className="pill" style={{ "--pc": a.color }}>{a.corto}</span> {a.nombre}</td><td>{a.preguntas}</td><td>{a.peso}</td></tr>)}
              <tr><td style={{ textAlign: "left" }}><b>Total</b></td><td><b>{EXAMEN.total}</b></td><td>13</td></tr></tbody></table>
          {EXAMEN.sesiones.map((s) => <p key={s.n} className="small" style={{ margin: "10px 0 0" }}><b>{s.n}:</b> {s.d}. {s.nota}</p>)}
          <p className="small muted">{EXAMEN.cuestionario}</p>
        </div>
        <div className="card">
          <h3 style={{ marginBottom: 10 }}>Plan de preparación sugerido</h3>
          <ol className="steps">{PLAN.map(([t, d]) => <li key={t}><b>{t}:</b> {d}</li>)}</ol>
        </div>
      </div>
      <h2 className="block-title">Niveles de desempeño por prueba</h2>
      <div className="grid g2">{AREAS.map((a) => (
        <div key={a.id} className="card soft" style={{ "--gc": a.color, borderTop: `6px solid ${a.color}` }}>
          <h3 style={{ marginBottom: 10 }}>{a.nombre}</h3>
          <div className="lvls">{a.niveles.map((n, i) => <div key={n.n} style={{ "--i": i + 1 }}><b>{typeof n.n === "number" ? `Nivel ${n.n}` : n.n}</b><span className="mono">{n.r}</span><small>{n.d}</small></div>)}</div>
        </div>))}</div>
      <h2 className="block-title">Estrategias para el día del examen</h2>
      <div className="grid g3">{tipsOf("gen").map((t) => <div key={t.id} className="card soft"><span className="kicker">{t.titulo}</span><h3 style={{ fontSize: "1.05rem", margin: "4px 0" }}>{t.frase}</h3><p className="small" style={{ margin: 0 }}>{t.explica}</p></div>)}</div>
    </div>
  );
}
