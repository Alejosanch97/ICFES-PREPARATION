import { useEffect, useMemo, useState } from "react";
import { Link } from "react-router-dom";
import { Gamepad2, Sparkles, Timer, Library, PencilLine, ArrowRight, CalendarDays, Lightbulb } from "lucide-react";
import { useStore } from "../store";
import { apiGet, isDemo } from "../api";
import { AREAS, ALL_AREAS, areaOf } from "../data/areas";
import { topicsOf } from "../data/topics";
import { TIPS, TIP_TYPES } from "../data/tips";
import { useBank } from "../data/bank";
import { QuestionCard } from "../components/Question";
import { CollectModal } from "../components/Picker";

const dayKey = () => Math.floor(Date.now() / 864e5);

function Countdown() {
  const [date, setDate] = useState(() => localStorage.getItem("qn_exam_date") || "");
  const [now, setNow] = useState(Date.now());
  useEffect(() => { const t = setInterval(() => setNow(Date.now()), 60000); return () => clearInterval(t); }, []);
  const diff = date ? new Date(date + "T07:00:00").getTime() - now : 0;
  const d = Math.max(0, Math.floor(diff / 864e5)), h = Math.max(0, Math.floor((diff % 864e5) / 36e5));
  return (
    <div>
      {date && diff > 0 ? (
        <div className="count"><div><b>{d}</b><small>días</small></div><div><b>{h}</b><small>horas</small></div><div><b>{Math.ceil(d / 7)}</b><small>semanas</small></div></div>
      ) : <p style={{ margin: "14px 0 0" }}>Configura la fecha del examen para ver la cuenta regresiva.</p>}
      <label className="row" style={{ marginTop: 12, fontSize: ".85rem", color: "rgba(243,240,230,.7)" }}><CalendarDays size={16} /> Fecha del examen:
        <input type="date" value={date} onChange={(e) => { setDate(e.target.value); localStorage.setItem("qn_exam_date", e.target.value); }} style={{ background: "rgba(255,255,255,.1)", border: "1px solid rgba(255,255,255,.25)", color: "#fff", borderRadius: 8, padding: "4px 8px" }} />
      </label>
    </div>
  );
}

export function Dashboard() {
  const { user, token, myQuestions, collections } = useStore();
  const bank = useBank(ALL_AREAS.map((a) => a.id));
  const [log, setLog] = useState([]);
  const [collect, setCollect] = useState(null);
  useEffect(() => { apiGet({ action: "log", token }).then((r) => r.status === "success" && setLog((r.log || []).slice(-6).reverse())).catch(() => {}); }, [token]);
  const counts = useMemo(() => Object.fromEntries(AREAS.map((a) => [a.id, bank.items.filter((q) => q.area === a.id).length])), [bank.items]);
  const qotd = useMemo(() => { const l = bank.items.filter((q) => !q.own && q.n >= 2); return l.length ? l[(dayKey() * 7919) % l.length] : null; }, [bank.items]);
  const tip = TIPS[(dayKey() * 31) % TIPS.length];
  const first = (user?.Nombre || "Profe").split(" ")[0];
  return (
    <div className="page">
      <div className="hello">
        <div className="hello-card">
          <span className="kicker" style={{ color: "#f2b705" }}>Panel del profe</span>
          <h1>¡Hola, {first}! ¿Qué preparamos hoy?</h1>
          <p>Elige una prueba, proyecta una presentación, lanza un juego con tus propias preguntas o arma un simulacro.</p>
          <Countdown />
        </div>
        <div className="grid g2">
          {[[Gamepad2, "Jugar", "/app/juegos", "#c93b3b"], [Sparkles, "Trucoteca", "/app/trucos", "#6b4fbb"], [Timer, "Simulacro", "/app/simulacro", "#17866b"], [PencilLine, "Subir preguntas", "/app/mis-preguntas", "#2b59c3"]].map(([I, t, to, c]) => (
            <Link key={t} to={to} className="feat" style={{ "--fc": c, display: "flex", flexDirection: "column", justifyContent: "space-between" }}>
              <div className="ico"><I size={22} /></div><h3 style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>{t} <ArrowRight size={18} /></h3>
            </Link>
          ))}
        </div>
      </div>
      {isDemo && <div className="demo-note">🧪 Estás en <b>modo demo</b>: lo que guardes queda en este navegador. Conecta tu Apps Script (ver <code>GUIA.md</code>) para que todo quede en Google Sheets.</div>}

      <h2 className="block-title">Las 5 pruebas <small>pesos: LC, M, SC y CN ×3 · Inglés ×1</small></h2>
      <div className="grid gauto">
        {AREAS.map((a) => (
          <Link to={`/app/area/${a.id}`} key={a.id} className="area-card" style={{ "--gc": a.color }}>
            <div className="top"><div><span className="kicker" style={{ color: "rgba(255,255,255,.8)" }}>{a.preguntas} preguntas · peso {a.peso}</span><h3>{a.nombre}</h3></div><span className="glyph">{a.glyph}</span></div>
            <div className="body">
              <p>{a.lema}</p>
              {a.competencias[0].pct != null && <div className="dist">{a.competencias.map((c, i) => <i key={c.code} style={{ width: `${c.pct}%`, "--o": 1 - i * 0.25 }} title={`${c.nombre} ${c.pct}%`} />)}</div>}
              <div className="mini-stats"><span><b>{counts[a.id] || "…"}</b> preguntas</span><span><b>{topicsOf(a.id).length}</b> temas</span></div>
            </div>
          </Link>
        ))}
      </div>

      <div className="grid g2" style={{ marginTop: 26, alignItems: "start" }}>
        <div>
          <h2 className="block-title" style={{ marginTop: 0 }}>Pregunta del día</h2>
          {qotd ? <QuestionCard q={qotd} ctx={bank.ctx} onCollect={setCollect} /> : <div className="empty">Cargando banco…</div>}
        </div>
        <div>
          <h2 className="block-title" style={{ marginTop: 0 }}>Truco del día</h2>
          <div className="trick-big" style={{ background: "#fff", borderTop: `8px solid ${TIP_TYPES[tip.tipo].c}` }}>
            <span className="kicker"><Lightbulb size={14} /> {TIP_TYPES[tip.tipo].n} · {tip.area === "gen" ? "General" : areaOf(tip.area).nombre}</span>
            <h3>{tip.frase}</h3><p>{tip.explica}</p>
            <Link className="btn btn-ghost btn-sm" style={{ marginTop: 12 }} to="/app/trucos">Ver toda la Trucoteca <ArrowRight size={14} /></Link>
          </div>
          <h2 className="block-title">Tu actividad</h2>
          <div className="card soft">
            <div className="mini-stats" style={{ marginBottom: 10 }}><span><b>{myQuestions.length}</b> preguntas de profes</span><span><b>{collections.length}</b> colecciones</span></div>
            {log.length ? log.map((l) => <div key={l.Id} className="small" style={{ padding: "6px 0", borderBottom: "1px dashed var(--line)" }}><b>{l.Tema}</b> · {l.Recurso} <span className="muted">· {new Date(l.Fecha).toLocaleDateString("es-CO")}</span></div>)
              : <p className="muted small" style={{ margin: 0 }}>Cuando marques un tema como «dictado» aparecerá aquí tu diario de clases.</p>}
            <Link className="btn btn-ghost btn-sm" style={{ marginTop: 12 }} to="/app/banco"><Library size={14} /> Abrir el banco</Link>
          </div>
        </div>
      </div>
      <CollectModal ids={collect} onClose={() => setCollect(null)} />
    </div>
  );
}
