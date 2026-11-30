import { useEffect, useState, useRef } from "react";
import { Link, useSearchParams } from "react-router-dom";
import { ArrowLeft, Plus, X } from "lucide-react";
import { SourceSetup, defaultSource } from "../components/Picker";
import { ContextBox, QChart } from "../components/Question";
import { areaOf } from "../data/areas";
import { getTopic } from "../data/topics";
import { Toast, L } from "../components/ui";

/* fuente inicial según la URL: ?area= &tema= &col= &sel=1 (selección del banco) */
export function useInitialSource() {
  const [sp] = useSearchParams();
  return useState(() => {
    if (sp.get("sel")) { try { const ids = JSON.parse(sessionStorage.getItem("qn_play_ids") || "[]"); if (ids.length) return defaultSource("mat", { mode: "manual", ids }); } catch { /* nada */ } }
    if (sp.get("col")) return defaultSource("mat", { mode: "coleccion", colId: sp.get("col") });
    return defaultSource(sp.get("area") || "mat", sp.get("tema") ? { temas: [sp.get("tema")] } : {});
  });
}

export function GameIntro({ title, em, kicker, rules, src, setSrc, min, recommended, children, onStart, canStart }) {
  return (
    <div className="page" style={{ maxWidth: 1300, paddingLeft: 40 }}>
      <Link to="/app/juegos" className="crumb"><ArrowLeft size={15} /> Juegos</Link>
      <div className="game-intro">
        <div className="game-title">
          <span className="kicker" style={{ color: "#f2b705" }}>{kicker}</span>
          <h1>{title} <em>{em}</em></h1>
          <ul>{rules.map((r) => <li key={r}>{r}</li>)}</ul>
        </div>
        <div className="setup">
          <SourceSetup src={src} setSrc={setSrc} min={min} recommended={recommended} />
          {children}
          <div><button className="btn btn-pencil btn-lg" disabled={!canStart} onClick={onStart}>¡A jugar! 🎬</button></div>
        </div>
      </div>
      <Toast />
    </div>
  );
}

export function TeamsSetup({ teams, setTeams, max = 6 }) {
  return (
    <div className="setup-row"><b>Equipos</b>
      <div className="teams">
        {teams.map((t, i) => (
          <div key={i} className="row" style={{ gap: 4 }}>
            <input className="inp" value={t} onChange={(e) => setTeams(teams.map((x, j) => (j === i ? e.target.value : x)))} />
            {teams.length > 1 && <button className="icon-btn" onClick={() => setTeams(teams.filter((_, j) => j !== i))}><X size={14} /></button>}
          </div>
        ))}
        {teams.length < max && <button className="btn btn-ghost btn-sm" onClick={() => setTeams([...teams, `Equipo ${teams.length + 1}`])}><Plus size={14} /> Equipo</button>}
      </div>
    </div>
  );
}
export const DEFAULT_TEAMS = ["Equipo Pitágoras", "Equipo Curie"];

export function Scoreboard({ teams, scores, turn, onAdj }) {
  return (
    <div className="scoreboard">
      {teams.map((t, i) => (
        <div key={i} className={`team ${turn === i ? "turn" : ""}`}><small>{t}</small><b>{scores[i] || 0}</b>
          {onAdj && <div className="adj"><button onClick={() => onAdj(i, -100)}>−</button><button onClick={() => onAdj(i, 100)}>+</button></div>}</div>
      ))}
    </div>
  );
}

/* pregunta grande sobre tablero (pick, tachar con clic derecho, revelar) */
export function BigQuestion({ q, ctx, pick, setPick, reveal, hidden = [], struck = [], setStruck, locked, meta }) {
  const a = areaOf(q.area);
  return (
    <>
      <div className="gq">
        <div className="gq-meta"><span className="pill" style={{ "--pc": a.color }}>{a.nombre}</span>{getTopic(q.t) && <span className="pill">{getTopic(q.t).nombre}</span>}{meta}</div>
        <ContextBox q={q} ctx={ctx} dark />
        {q.g && <QChart g={q.g} dark />}
        <div className="gq-text">{q.q}</div>
      </div>
      <div className={`gq-opts ${q.o.length === 3 ? "n3" : ""}`}>
        {q.o.map((o, i) => {
          const cls = reveal ? (i === q.k ? "right" : i === pick ? "wrong" : "") : pick === i ? (locked ? "locked" : "picked") : "";
          return (
            <button key={i} disabled={hidden.includes(i) || (locked && !reveal)} className={`gopt ${cls} ${hidden.includes(i) ? "hidden" : ""} ${struck.includes(i) ? "struck" : ""}`}
              onClick={() => !reveal && setPick?.(i)} onContextMenu={(e) => { e.preventDefault(); setStruck?.(struck.includes(i) ? struck.filter((x) => x !== i) : [...struck, i]); }}>
              <span className="L">{L[i]}</span><span className="t">{o}</span>
            </button>
          );
        })}
      </div>
      {reveal && <div className="g-reveal"><b>{L[q.k]}. {q.o[q.k]}</b> — {q.e}{q.h && <div className="tip">💡 {q.h}</div>}</div>}
    </>
  );
}

export function useCountdown(seconds, running, onEnd, resetKey) {
  // "armed" evita que el contador dispare onEnd al abrir una pregunta nueva
  // (antes el estado arrancaba en 0 y revelaba la respuesta de inmediato).
  const [left, setLeft] = useState(seconds);
  const armed = useRef(false);
  useEffect(() => { setLeft(seconds); armed.current = false; }, [seconds, resetKey]);
  useEffect(() => {
    if (!running) return;
    if (left <= 0) { if (armed.current) { armed.current = false; onEnd?.(); } return; }
    armed.current = true;
    const t = setTimeout(() => setLeft((l) => l - 1), 1000);
    return () => clearTimeout(t);
  }, [running, left]); // eslint-disable-line
  return [left, setLeft];
}

export function TimeUp({ show }) {
  return show ? <div className="time-up">⏰ ¡Se acabó el tiempo! Pide las respuestas y luego muestra la correcta.</div> : null;
}

export const TIME_OPTS = [0, 30, 60, 90, 120, 150, 180, 240, 300];
export const fmtTime = (s) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`;
export const timeLabel = (n) => (!n ? "Sin tiempo" : n < 60 ? `${n} s por pregunta` : `${n / 60} min por pregunta`.replace(".5 min", " min 30 s").replace("1 min por", "1 min por"));

export function TimeSelect({ value, onChange, opts = TIME_OPTS, style }) {
  return <select className="inp" style={{ width: 200, ...style }} value={value} onChange={(e) => onChange(Number(e.target.value))}>{opts.map((n) => <option key={n} value={n}>{timeLabel(n)}{n === 120 ? " (como el ICFES)" : ""}</option>)}</select>;
}

/* Cronómetro en juego: tiempo grande, barra, pausa, +30 s y cambio de tiempo sin salir. */
export function TimerPanel({ left, secs, setLeft, setSecs, paused, setPaused, opts }) {
  if (!secs) return null;
  return (
    <div className="timer-panel">
      <div className={`timer-num ${left <= 10 ? "low" : ""}`}>⏱ {fmtTime(left)}{paused && <small> · en pausa</small>}</div>
      <div className={`timer-bar ${left <= 10 ? "low" : ""}`}><i style={{ width: Math.min(100, (left / secs) * 100) + "%" }} /></div>
      <div className="timer-tools">
        <button className="stage-btn" onClick={() => setPaused(!paused)}>{paused ? "▶ Seguir" : "⏸ Pausa"}</button>
        <button className="stage-btn" onClick={() => setLeft((l) => l + 30)}>+30 s</button>
        {setSecs && <TimeSelect value={secs} onChange={setSecs} opts={(opts || TIME_OPTS).filter(Boolean)} style={{ width: 190, padding: "6px 10px" }} />}
      </div>
    </div>
  );
}
