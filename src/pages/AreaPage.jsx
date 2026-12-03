import { useMemo } from "react";
import { Link, Navigate, useParams } from "react-router-dom";
import { ArrowLeft, Presentation, Gamepad2, Timer, Library, Sparkles, KeyRound } from "lucide-react";
import { AREA } from "../data/areas";
import { topicsOf } from "../data/topics";
import { tipsOf, TIP_TYPES } from "../data/tips";
import { useBank } from "../data/bank";
import { SIMS } from "../sims";

export function AreaPage() {
  const { area } = useParams();
  const a = AREA[area];
  const bank = useBank(a ? [area] : []);
  const byTema = useMemo(() => { const m = {}; bank.items.forEach((q) => (m[q.t] = (m[q.t] || 0) + 1)); return m; }, [bank.items]);
  const byComp = useMemo(() => { const m = {}; bank.items.forEach((q) => (m[q.c] = (m[q.c] || 0) + 1)); return m; }, [bank.items]);
  if (!a) return <Navigate to="/app" replace />;
  const topics = topicsOf(area);
  const tips = tipsOf(area).slice(0, 6);
  const sims = SIMS.filter((s) => s.area === area);
  return (
    <div className="page" style={{ "--gc": a.color }}>
      <Link to="/app" className="crumb"><ArrowLeft size={15} /> Panel</Link>
      <section className="area-hero">
        <span className="big-glyph">{a.glyph}</span>
        <span className="kicker" style={{ color: "rgba(255,255,255,.8)" }}>{a.extra ? `Sección extra · ${a.preguntas} preguntas · no suma al global del Saber 11` : `Prueba de ${a.nombre} · ${a.preguntas} preguntas · peso ${a.peso} en el global`}</span>
        <h1>{a.nombre}</h1>
        <p>{a.lema}</p>
        <div className="row" style={{ marginTop: 14 }}>
          <Link className="btn btn-pencil" to={`/app/banco?area=${area}`}><Library size={16} /> Banco ({bank.items.length || "…"})</Link>
          <Link className="btn" to={`/jugar/millonario?area=${area}`}><Gamepad2 size={16} /> Jugar</Link>
          <Link className="btn" to={a.extra ? "/app/simulacro?unal=1" : `/app/simulacro?area=${area}`}><Timer size={16} /> {a.extra ? "Simulacro completo" : "Simulacro"}</Link>
        </div>
      </section>

      <div className="grid g2" style={{ alignItems: "start" }}>
        <div className="card">
          <h3 style={{ marginBottom: 6 }}>{area === "ing" ? "Partes de la prueba" : "Competencias que evalúa"}</h3>
          {a.competencias.map((c) => (
            <div className="comp" key={c.code}>
              <div className="pct">{c.pct != null ? `${c.pct}%` : c.code}</div>
              <div><h4>{c.nombre} <span className="mono muted">· {byComp[c.code] || 0} preguntas</span></h4><p>{c.afirmacion}</p><ul>{c.evidencias.map((e) => <li key={e}>{e}</li>)}</ul></div>
            </div>
          ))}
        </div>
        <div style={{ display: "flex", flexDirection: "column", gap: 16 }}>
          <div className="card">
            <h3 style={{ marginBottom: 10 }}>Niveles de desempeño</h3>
            <div className="lvls">{a.niveles.map((n, i) => <div key={n.n} style={{ "--i": i + 1 }}><b>{typeof n.n === "number" ? `Nivel ${n.n}` : n.n}</b><span className="mono">{n.r}</span><small>{n.d}</small></div>)}</div>
          </div>
          <div className="card">
            <h3 style={{ marginBottom: 10 }}>{area === "lec" ? "Tipos de texto" : "Componentes y contenidos"}</h3>
            {a.componentes.map((c) => <div key={c.n} className="row between" style={{ padding: "6px 0", borderBottom: "1px dashed var(--line)" }}><span>{c.n}</span><b className="mono">{c.pct}</b></div>)}
            <p className="small muted" style={{ marginBottom: 0 }}>Contextos: {a.contextos.join(" · ")}</p>
          </div>
          <div className="trick-big">
            <span className="kicker"><KeyRound size={14} /> Claves para el profe</span>
            <ul style={{ margin: "8px 0 0", paddingLeft: 18 }}>{a.claves.map((c) => <li key={c} style={{ marginBottom: 4 }}>{c}</li>)}</ul>
          </div>
        </div>
      </div>

      <h2 className="block-title">Temas para explicar <small>cada uno con presentación, truco, ejemplo y preguntas</small></h2>
      <div className="grid gauto">
        {topics.map((t) => (
          <Link key={t.id} to={`/app/area/${area}/tema/${t.id}`} className="topic-card" style={{ "--gc": a.color }}>
            <span className="count-q">{byTema[t.id] || 0} preg.</span>
            <div className="row" style={{ gap: 4 }}>{t.comp.map((c) => <span key={c} className="pill" style={{ "--pc": a.color }}>{c}</span>)}</div>
            <h3>{t.nombre}</h3>
            <p>{t.resumen}</p>
            <div className="trick">💡 {t.truco.f}</div>
            <div className="row"><span className="btn btn-ghost btn-sm"><Presentation size={14} /> Presentar</span></div>
          </Link>
        ))}
      </div>

      {sims.length > 0 && (<>
        <h2 className="block-title">Simulaciones de {a.nombre}</h2>
        <div className="grid gauto">{sims.map((s) => <Link key={s.id} to={`/app/lab/${s.id}`} className="sim-card"><div className="thumb">{s.g}</div><div className="b"><h3>{s.n}</h3><p>{s.d}</p></div></Link>)}</div>
      </>)}

      <h2 className="block-title"><Sparkles size={20} /> Trucos estrella <Link to="/app/trucos" className="small muted" style={{ fontWeight: 600 }}>ver todos →</Link></h2>
      <div className="grid g3">{tips.map((t) => (
        <div key={t.id} className="card soft" style={{ borderLeft: `6px solid ${TIP_TYPES[t.tipo].c}` }}>
          <span className="kicker">{TIP_TYPES[t.tipo].n}</span><h3 style={{ fontSize: "1.05rem", margin: "4px 0" }}>{t.frase}</h3><p className="small" style={{ margin: 0 }}>{t.explica}</p>
        </div>))}
      </div>
    </div>
  );
}
