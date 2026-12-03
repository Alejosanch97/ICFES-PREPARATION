import { useState } from "react";
import { Link } from "react-router-dom";
import { Eye, EyeOff, Lightbulb, FolderPlus, Maximize2, BookOpen } from "lucide-react";
import { areaOf, compName } from "../data/areas";
import { getTopic } from "../data/topics";
import { contextOf } from "../data/bank";
import { AreaPill, Lvl, Pill, L } from "./ui";
import { addErrors } from "../data/repaso";


/* Figuras en cuadrícula (Análisis de la imagen · UNAL) */
function GridFig({ cells, n, label, axis, size = 92 }) {
  const c = size / n;
  return (
    <figure className="gridfig">
      <svg viewBox={`-4 -4 ${size + 8} ${size + 8}`} width={size + 8} height={size + 8}>
        {cells.map((v, i) => <rect key={i} x={(i % n) * c} y={Math.floor(i / n) * c} width={c} height={c} fill={v ? "#1f2328" : "#fff"} stroke="#9a9384" strokeWidth="1" />)}
        <rect x="0" y="0" width={size} height={size} fill="none" stroke="#1f2328" strokeWidth="2" />
        {axis === "v" && <line x1={size / 2} x2={size / 2} y1={-4} y2={size + 4} stroke="#c93b3b" strokeWidth="2.5" strokeDasharray="5 3" />}
        {axis === "h" && <line y1={size / 2} y2={size / 2} x1={-4} x2={size + 4} stroke="#c93b3b" strokeWidth="2.5" strokeDasharray="5 3" />}
      </svg>
      {label && <figcaption>{label}</figcaption>}
    </figure>
  );
}
function GridsChart({ g }) {
  return (
    <div className="qchart grids-chart">
      <div className="grids-row">{g.show.map((f, i) => <GridFig key={i} {...f} n={g.n} />)}<span className="grids-sep">→</span>
        {g.opts.map((cells, i) => <GridFig key={"o" + i} cells={cells} n={g.n} label={"Figura " + "ABCD"[i]} size={78} />)}</div>
    </div>
  );
}

/* ---------- gráficas y tablas embebidas en las preguntas ---------- */
export function QChart({ g, dark }) {
  if (!g) return null;
  if (g.type === "grids") return <GridsChart g={g} />;
  if (g.type === "svg") return <div className="qchart qsvg">{g.title && <p className="tt">{g.title}</p>}<div dangerouslySetInnerHTML={{ __html: g.svg }} /></div>;
  if (g.type === "table") {
    return (
      <div className="qchart">
        {g.title && <p className="tt">{g.title}</p>}
        <table className="qtable"><thead><tr>{g.head.map((h) => <th key={h}>{h}</th>)}</tr></thead>
          <tbody>{g.rows.map((r, i) => <tr key={i}>{r.map((c, j) => <td key={j}>{String(c).replace(".", ",")}</td>)}</tr>)}</tbody></table>
      </div>
    );
  }
  const W = 520, H = 220, pad = { l: 40, r: 12, t: 12, b: 34 };
  const max = Math.max(...g.values) * 1.15;
  const n = g.values.length, cw = (W - pad.l - pad.r) / n;
  const y = (v) => H - pad.b - (v / max) * (H - pad.t - pad.b);
  const ticks = 4, step = Math.ceil(max / ticks / 5) * 5 || 1;
  const ink = dark ? "#1f2328" : "#1f2328";
  return (
    <div className="qchart">
      {g.title && <p className="tt">{g.title}</p>}
      <svg viewBox={`0 0 ${W} ${H}`} role="img" aria-label={g.title}>
        {Array.from({ length: ticks + 1 }, (_, i) => i * step).filter((v) => v <= max).map((v) => (
          <g key={v}><line x1={pad.l} x2={W - pad.r} y1={y(v)} y2={y(v)} stroke="#e4dccb" /><text x={pad.l - 6} y={y(v) + 4} textAnchor="end" fontSize="11" fill="#7d7a72" fontFamily="IBM Plex Mono">{v}</text></g>
        ))}
        {g.type === "bar" && g.values.map((v, i) => (
          <g key={i}>
            <rect x={pad.l + i * cw + cw * .18} y={y(v)} width={cw * .64} height={H - pad.b - y(v)} fill={["#2b59c3", "#c93b3b", "#17866b", "#b8741a", "#6b4fbb"][i % 5]} rx="3" />
            <text x={pad.l + i * cw + cw / 2} y={y(v) - 5} textAnchor="middle" fontSize="12" fontWeight="700" fill={ink} fontFamily="IBM Plex Mono">{v}</text>
            <text x={pad.l + i * cw + cw / 2} y={H - pad.b + 16} textAnchor="middle" fontSize="11.5" fill={ink}>{g.labels[i]}</text>
          </g>
        ))}
        {g.type === "line" && (
          <>
            <polyline points={g.values.map((v, i) => `${pad.l + i * cw + cw / 2},${y(v)}`).join(" ")} fill="none" stroke="#2b59c3" strokeWidth="3" strokeLinejoin="round" />
            {g.values.map((v, i) => (
              <g key={i}><circle cx={pad.l + i * cw + cw / 2} cy={y(v)} r="5" fill="#fff" stroke="#2b59c3" strokeWidth="2.5" />
                <text x={pad.l + i * cw + cw / 2} y={y(v) - 10} textAnchor="middle" fontSize="11.5" fontWeight="700" fill={ink} fontFamily="IBM Plex Mono">{v}</text>
                <text x={pad.l + i * cw + cw / 2} y={H - pad.b + 16} textAnchor="middle" fontSize="11.5" fill={ink}>{g.labels[i]}</text></g>
            ))}
          </>
        )}
        <line x1={pad.l} x2={W - pad.r} y1={H - pad.b} y2={H - pad.b} stroke={ink} strokeWidth="1.5" />
      </svg>
      {g.unit && <p className="muted small" style={{ margin: "2px 0 0" }}>Unidad: {g.unit}</p>}
    </div>
  );
}

export function ContextBox({ q, ctx, dark }) {
  const c = contextOf(q, ctx || {});
  const [open, setOpen] = useState(false);
  if (!c) return null;
  if (dark) return <div className="gq-ctx">{c.ti && <h5>{c.ti}{c.genero ? ` · ${c.genero}` : ""}</h5>}{c.b}{c.g && <QChart g={c.g} dark />}</div>;
  return (
    <div className={`ctxbox ${open ? "open" : ""}`} style={{ "--gc": areaOf(q.area).color }}>
      <h5>{c.ti}{c.genero ? ` · ${c.genero}` : ""}</h5>{c.b}{c.g && <QChart g={c.g} />}
      {String(c.b).length > 700 && <div><button className="btn btn-ghost btn-sm" style={{ marginTop: 8 }} onClick={() => setOpen(!open)}>{open ? "Ver menos" : "Ver texto completo"}</button></div>}
    </div>
  );
}

/* ---------- tarjeta de pregunta (banco, temas, simulacro) ---------- */
export function QuestionCard({ q, ctx, index, onCollect, onProject, mode = "practice", selected, onSelect, showMeta = true }) {
  const [pick, setPick] = useState(null);
  const [struck, setStruck] = useState([]);
  const [show, setShow] = useState(mode === "answers");
  const a = areaOf(q.area);
  const topic = getTopic(q.t);
  const revealed = show || pick != null;
  const toggleStrike = (i, e) => { e.stopPropagation(); setStruck((s) => (s.includes(i) ? s.filter((x) => x !== i) : [...s, i])); };
  return (
    <article className="qcard" style={{ "--gc": a.color, borderColor: selected ? a.color : undefined, boxShadow: selected ? `0 3px 0 ${a.color}` : undefined }}>
      {showMeta && (
        <div className="qcard-head">
          {onSelect && <input type="checkbox" checked={!!selected} onChange={() => onSelect(q)} style={{ width: 18, height: 18, accentColor: a.color }} title="Seleccionar" />}
          {index != null && <span className="mono muted">#{index}</span>}
          <AreaPill area={q.area} />{q.r && <span className="badge-real">Tipo examen real</span>}
          {q.c && <Pill color={a.color}>{q.c} · {compName(q.area, q.c).split(" ").slice(0, 3).join(" ")}</Pill>}
          {topic && <span className="small muted">{topic.nombre}</span>}
          {q.own && <Pill color="#b8741a">Propia</Pill>}
          <span className="grow" />
          <Lvl n={q.n} />
        </div>
      )}
      <ContextBox q={q} ctx={ctx} />
      {q.g && <QChart g={q.g} />}
      <div className="qtext">{q.q}</div>
      <div className="opts">
        {q.o.map((o, i) => {
          const cls = revealed ? (i === q.k ? "right" : i === pick ? "wrong" : "") : pick === i ? "picked" : "";
          return (
            <button key={i} className={`opt ${cls} ${struck.includes(i) && !revealed ? "struck" : ""}`} disabled={revealed && mode !== "answers"} onClick={() => { if (revealed) return; setPick(i); if (i !== q.k && mode === "practice") addErrors([q], "banco"); }}>
              <span className={`bub ${revealed ? (i === q.k ? "ok" : i === pick ? "no" : "") : pick === i ? "on" : ""}`}>{L[i]}</span>
              <span className="t">{o}</span>
              {!revealed && <span className="x" role="button" title="Tachar (descartar)" onClick={(e) => toggleStrike(i, e)}>✕</span>}
            </button>
          );
        })}
      </div>
      {revealed && (
        <>
          <div className="reveal"><b>Respuesta: {L[q.k]}.</b> {q.e}</div>
          {q.h && <div className="tipline"><Lightbulb size={18} style={{ flexShrink: 0, color: "#d29c00" }} /> <span>{q.h}</span></div>}
        </>
      )}
      <div className="row">
        <button className="btn btn-ghost btn-sm" onClick={() => { setShow(!show); if (show) setPick(null); }}>{revealed ? <><EyeOff size={15} /> Ocultar</> : <><Eye size={15} /> Ver respuesta</>}</button>
        {onProject && <button className="btn btn-ghost btn-sm" onClick={() => onProject(q)}><Maximize2 size={15} /> Proyectar</button>}
        {onCollect && <button className="btn btn-ghost btn-sm" onClick={() => onCollect([q.id])}><FolderPlus size={15} /> A colección</button>}
        {topic && <Link className="btn btn-ghost btn-sm" to={`/app/area/${q.area}/tema/${q.t}`}><BookOpen size={15} /> Tema</Link>}
        <span className="grow" />
        {!revealed && <span className="small muted">Tip: toca ✕ para tachar opciones</span>}
      </div>
    </article>
  );
}

/* ---------- vista proyectada (pantalla completa en tablero) ---------- */
export function ProjectedQuestion({ q, ctx, onClose, onPrev, onNext }) {
  const [pick, setPick] = useState(null);
  const [show, setShow] = useState(false);
  const [struck, setStruck] = useState([]);
  const a = areaOf(q.area);
  return (
    <div className="present" style={{ background: "var(--board)" }}>
      <div className="stage" style={{ minHeight: "100%" }}>
        <div className="stage-top">
          <button className="stage-btn" onClick={onClose}>✕ Cerrar</button>
          <span className="pill" style={{ "--pc": a.color }}>{a.nombre}</span>
          <span className="grow" />
          {onPrev && <button className="stage-btn" onClick={() => { onPrev(); setPick(null); setShow(false); setStruck([]); }}>← Anterior</button>}
          {onNext && <button className="stage-btn" onClick={() => { onNext(); setPick(null); setShow(false); setStruck([]); }}>Siguiente →</button>}
          <button className={`stage-btn ${show ? "on" : ""}`} onClick={() => setShow(!show)}>{show ? "Ocultar" : "Revelar"} respuesta</button>
        </div>
        <div className="stage-body" key={q.id}>
          <div className="gq">
            <ContextBox q={q} ctx={ctx} dark />
            {q.g && <QChart g={q.g} dark />}
            <div className="gq-text">{q.q}</div>
          </div>
          <div className={`gq-opts ${q.o.length === 3 ? "n3" : ""}`}>
            {q.o.map((o, i) => (
              <button key={i} className={`gopt ${show ? (i === q.k ? "right" : i === pick ? "wrong" : "") : pick === i ? "picked" : ""} ${struck.includes(i) ? "struck" : ""}`}
                onClick={() => setPick(i)} onContextMenu={(e) => { e.preventDefault(); setStruck((s) => (s.includes(i) ? s.filter((x) => x !== i) : [...s, i])); }}>
                <span className="L">{L[i]}</span><span className="t">{o}</span>
              </button>
            ))}
          </div>
          {show && <div className="g-reveal"><b>{L[q.k]}.</b> {q.e}{q.h && <div className="tip">💡 {q.h}</div>}</div>}
          <p className="small" style={{ opacity: .5 }}>Clic derecho sobre una opción para tacharla y enseñar a descartar.</p>
        </div>
      </div>
    </div>
  );
}
