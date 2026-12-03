import { useEffect, useMemo, useState } from "react";
import { Link } from "react-router-dom";
import { RotateCcw, Trash2, CheckCircle2, Lightbulb, ChevronRight, Repeat } from "lucide-react";
import { ALL_AREAS, areaOf } from "../data/areas";
import { getTopic } from "../data/topics";
import { useBank } from "../data/bank";
import { ContextBox, QChart } from "../components/Question";
import { PageHead, L, beep, confetti } from "../components/ui";
import { all, dueNow, grade, remove, clearAll, INTERVALOS } from "../data/repaso";

const fecha = (t) => new Date(t).toLocaleDateString("es-CO", { weekday: "short", day: "numeric", month: "short" });
const CAJAS = ["Mañana", "En 3 días", "En 1 semana", "En 2 semanas", "En 1 mes"];

export function Repaso() {
  const bank = useBank(ALL_AREAS.map((a) => a.id));
  const [tick, setTick] = useState(0);
  useEffect(() => { const f = () => setTick((t) => t + 1); window.addEventListener("qn-repaso", f); return () => window.removeEventListener("qn-repaso", f); }, []);
  const lista = useMemo(() => all().filter((x) => bank.byId[x.id]), [tick, bank.byId]); // eslint-disable-line
  const [area, setArea] = useState("");
  const pendientes = useMemo(() => dueNow().filter((x) => bank.byId[x.id] && (!area || x.area === area)).sort((a, b) => a.box - b.box || a.due - b.due), [tick, bank.byId, area]); // eslint-disable-line
  const [sesion, setSesion] = useState(null); // { ids, i, pick, ok: 0 }

  if (sesion) {
    const id = sesion.ids[sesion.i]; const q = bank.byId[id];
    if (!q) return null;
    const a = areaOf(q.area); const picked = sesion.pick != null;
    const elegir = (k) => { if (picked) return; const ok = k === q.k; beep(ok ? "ok" : "bad"); grade(id, ok); setSesion({ ...sesion, pick: k, ok: sesion.ok + (ok ? 1 : 0) }); };
    const fin = sesion.i === sesion.ids.length - 1;
    return (
      <div className="page" style={{ maxWidth: 980 }}>
        <div className="row between" style={{ marginBottom: 12 }}>
          <span className="kicker"><Repeat size={14} /> Repaso · {sesion.i + 1} de {sesion.ids.length}</span>
          <button className="btn btn-ghost btn-sm" onClick={() => setSesion(null)}>Salir del repaso</button>
        </div>
        <div className="qcard" style={{ "--gc": a.color }}>
          <div className="qcard-head"><span className="pill" style={{ "--pc": a.color }}>{a.nombre}</span><span className="small muted">{getTopic(q.t)?.nombre}</span></div>
          <ContextBox q={q} ctx={bank.ctx} />{q.g && <QChart g={q.g} />}
          <div className="qtext">{q.q}</div>
          <div className="opts">{q.o.map((o, k) => (
            <button key={k} className={`opt ${picked ? (k === q.k ? "right" : k === sesion.pick ? "wrong" : "") : ""}`} onClick={() => elegir(k)}>
              <span className={`bub ${picked ? (k === q.k ? "ok" : k === sesion.pick ? "no" : "") : ""}`}>{L[k]}</span><span>{o}</span></button>))}</div>
          {picked && (
            <>
              <div className="reveal"><b>{sesion.pick === q.k ? "¡Bien! Esta pregunta se aleja en el calendario de repaso." : `Era la ${L[q.k]}. Volverá mañana.`}</b> {q.e}</div>
              {q.h && <div className="tipline"><Lightbulb size={18} style={{ flexShrink: 0, color: "#d29c00" }} /> <span>{q.h}</span></div>}
            </>)}
          {picked && <div className="row" style={{ justifyContent: "flex-end", marginTop: 12 }}>
            {fin ? <button className="btn btn-pencil" onClick={() => { if (sesion.ok === sesion.ids.length) confetti(); setSesion(null); }}>Terminar repaso ({sesion.ok}/{sesion.ids.length} bien)</button>
              : <button className="btn btn-pencil" onClick={() => setSesion({ ...sesion, i: sesion.i + 1, pick: null })}>Siguiente <ChevronRight size={16} /></button>}</div>}
        </div>
      </div>
    );
  }

  const porCaja = INTERVALOS.map((_, b) => lista.filter((x) => x.box === b).length);
  return (
    <div className="page">
      <PageHead kicker="Repetición espaciada" title="Repasar mis errores"
        sub="Cada pregunta que se falla en el simulacro o al practicar en el banco vuelve aquí al día siguiente. Si se acierta, se aleja (3 días, 1 semana, 2 semanas, 1 mes); si se falla, vuelve a empezar. Así se aprende lo que de verdad cuesta.">
        <button className="btn btn-pencil" disabled={!pendientes.length} onClick={() => setSesion({ ids: pendientes.slice(0, 20).map((x) => x.id), i: 0, pick: null, ok: 0 })}><Repeat size={16} /> Repasar ahora ({Math.min(20, pendientes.length)})</button>
      </PageHead>

      <div className="kpis">
        <div className="card"><b className="big-n">{pendientes.length}</b><span>para repasar hoy</span></div>
        <div className="card"><b className="big-n">{lista.length}</b><span>preguntas en la cola</span></div>
        {porCaja.map((c, b) => <div key={b} className="card soft"><b className="big-n" style={{ fontSize: "1.5rem" }}>{c}</b><span>caja {b + 1} · {CAJAS[b].toLowerCase()}</span></div>)}
      </div>

      <div className="chips" style={{ margin: "14px 0" }}>
        <button className={!area ? "on" : ""} onClick={() => setArea("")}>Todas</button>
        {ALL_AREAS.map((a) => <button key={a.id} className={area === a.id ? "on" : ""} style={{ "--fc": a.color }} onClick={() => setArea(a.id)}>{a.corto}</button>)}
      </div>

      {lista.length === 0 ? (
        <div className="card empty-cuad"><CheckCircle2 size={40} /><h3>No hay errores en la cola</h3>
          <p className="muted">Presenta un <Link to="/app/simulacro">simulacro</Link> o practica en el <Link to="/app/banco">banco</Link>: las preguntas que se fallen aparecerán aquí para repasarlas en días espaciados.</p></div>
      ) : (
        <div className="card">
          <div className="row between"><h3 style={{ margin: 0 }}>En la cola</h3>
            <button className="btn btn-ghost btn-sm" onClick={() => confirm("¿Vaciar toda la cola de repaso?") && clearAll()}><RotateCcw size={14} /> Vaciar cola</button></div>
          <table className="rep-table"><thead><tr><th>Pregunta</th><th>Prueba</th><th>Fallos</th><th>Caja</th><th>Próximo repaso</th><th /></tr></thead>
            <tbody>{lista.filter((x) => !area || x.area === area).sort((a, b) => a.due - b.due).map((x) => { const q = bank.byId[x.id]; const a = areaOf(x.area); return (
              <tr key={x.id}><td className="small">{q.q.slice(0, 90)}{q.q.length > 90 ? "…" : ""}</td><td><span className="pill" style={{ "--pc": a.color }}>{a.corto}</span></td>
                <td className="mono">{x.fallos}</td><td className="mono">{x.box + 1}/5</td><td className={x.due <= Date.now() ? "due" : "small"}>{x.due <= Date.now() ? "¡Hoy!" : fecha(x.due)}</td>
                <td><button className="btn btn-ghost btn-sm" title="Quitar" onClick={() => remove(x.id)}><Trash2 size={14} /></button></td></tr>); })}</tbody></table>
        </div>
      )}
      <p className="small muted" style={{ marginTop: 14 }}>La cola se guarda en este navegador. Úsala en el computador del salón para el repaso del grupo, o que cada estudiante la use en su propio equipo.</p>
    </div>
  );
}
