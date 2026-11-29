import { useState } from "react";
import { Link, Navigate, useParams } from "react-router-dom";
import { ArrowLeft, Maximize, Minimize } from "lucide-react";
import { SIMS, getSim } from "../sims";
import { AREAS, areaOf } from "../data/areas";
import { getTopic, TOPICS } from "../data/topics";
import { PageHead } from "../components/ui";

export function Lab() {
  const [area, setArea] = useState("all");
  const list = SIMS.filter((s) => area === "all" || s.area === area);
  return (
    <div className="page">
      <PageHead kicker="Laboratorio virtual" title="Simulaciones para explicar" sub="Interactivas, pensadas para proyectar en el tablero: mueve deslizadores, predice con la clase y luego observa." />
      <div className="chips" style={{ marginBottom: 18 }}>
        <button className={area === "all" ? "on" : ""} onClick={() => setArea("all")}>Todas ({SIMS.length})</button>
        {AREAS.map((a) => <button key={a.id} className={area === a.id ? "on" : ""} style={{ "--fc": a.color }} onClick={() => setArea(a.id)}>{a.nombre} ({SIMS.filter((s) => s.area === a.id).length})</button>)}
      </div>
      <div className="grid gauto">
        {list.map((s) => { const a = areaOf(s.area); return (
          <Link key={s.id} to={`/app/lab/${s.id}`} className="sim-card">
            <div className="thumb" style={{ borderBottom: `6px solid ${a.color}` }}><small className="pill" style={{ "--pc": "#f2b705" }}>{a.corto}</small>{s.g}</div>
            <div className="b"><h3>{s.n}</h3><p>{s.d}</p></div>
          </Link>); })}
      </div>
    </div>
  );
}

export function SimPage() {
  const { simId } = useParams();
  const s = getSim(simId);
  const [big, setBig] = useState(false);
  if (!s) return <Navigate to="/app/lab" replace />;
  const a = areaOf(s.area);
  const C = s.C;
  const topics = TOPICS.filter((t) => t.sims.includes(s.id));
  return (
    <div className="page" style={big ? { maxWidth: "none" } : undefined}>
      <Link to="/app/lab" className="crumb"><ArrowLeft size={15} /> Laboratorio</Link>
      <PageHead kicker={`${a.nombre} · simulación`} title={s.n} sub={s.d} color={a.color}>
        <button className="btn btn-ghost" onClick={() => setBig(!big)}>{big ? <><Minimize size={16} /> Normal</> : <><Maximize size={16} /> Ancho completo</>}</button>
      </PageHead>
      <C />
      <div className="grid g3" style={{ marginTop: 20 }}>
        <div className="card soft"><h3 style={{ fontSize: "1rem" }}>🤔 1. Predecir</h3><p className="small" style={{ margin: "6px 0 0" }}>Antes de mover nada, pide a la clase que anticipe qué pasará y por qué. Anota las predicciones.</p></div>
        <div className="card soft"><h3 style={{ fontSize: "1rem" }}>👀 2. Observar</h3><p className="small" style={{ margin: "6px 0 0" }}>Cambia una sola variable a la vez. Pregunta: ¿qué cambió y qué se mantuvo igual?</p></div>
        <div className="card soft"><h3 style={{ fontSize: "1rem" }}>💡 3. Explicar</h3><p className="small" style={{ margin: "6px 0 0" }}>Conecta lo observado con la regla o el truco. Cierra con una pregunta tipo ICFES del tema.</p></div>
      </div>
      {topics.length > 0 && <p style={{ marginTop: 18 }}>Temas relacionados: {topics.map((t) => <Link key={t.id} className="chip" style={{ marginRight: 6 }} to={`/app/area/${t.area}/tema/${t.id}`}>{t.nombre}</Link>)}</p>}
    </div>
  );
}
