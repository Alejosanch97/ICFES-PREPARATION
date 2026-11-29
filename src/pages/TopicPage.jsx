import { useMemo, useState } from "react";
import { Link, Navigate, useParams } from "react-router-dom";
import { ArrowLeft, Presentation, Gamepad2, CheckCircle2, FolderPlus, Timer, Lightbulb, Eye } from "lucide-react";
import { AREA, compName } from "../data/areas";
import { getTopic } from "../data/topics";
import { tipsOfTopic, TIP_TYPES } from "../data/tips";
import { useBank } from "../data/bank";
import { getSim } from "../sims";
import { useStore } from "../store";
import { QuestionCard, ProjectedQuestion } from "../components/Question";
import { CollectModal } from "../components/Picker";
import { TipVisual } from "../components/TipVisual";
import { PageHead, Lvl } from "../components/ui";

export function TopicPage() {
  const { area, tema } = useParams();
  const a = AREA[area], t = getTopic(tema);
  const { logClass } = useStore();
  const bank = useBank(a ? [area] : []);
  const [steps, setSteps] = useState(0);
  const [lvl, setLvl] = useState(0);
  const [limit, setLimit] = useState(8);
  const [collect, setCollect] = useState(null);
  const [proj, setProj] = useState(null);
  const qs = useMemo(() => bank.items.filter((q) => q.t === tema && (!lvl || q.n === lvl)), [bank.items, tema, lvl]);
  if (!a || !t) return <Navigate to="/app" replace />;
  const tips = tipsOfTopic(tema);
  const vis = tips.find((x) => x.visual);
  return (
    <div className="page" style={{ "--gc": a.color }}>
      <Link to={`/app/area/${area}`} className="crumb"><ArrowLeft size={15} /> {a.nombre}</Link>
      <PageHead kicker={`${a.nombre} · ${t.comp.map((c) => compName(area, c)).join(" · ")}`} title={t.nombre} sub={t.resumen} color={a.color}>
        <Link className="btn btn-pencil" to={`/presentar/${area}/${tema}`}><Presentation size={16} /> Presentar</Link>
        <Link className="btn" to={`/jugar/millonario?area=${area}&tema=${tema}`}><Gamepad2 size={16} /> Jugar</Link>
      </PageHead>

      <div className="topic-layout">
        <div style={{ display: "flex", flexDirection: "column", gap: 18 }}>
          <div className="card">
            <h3 style={{ marginBottom: 12 }}>Ideas clave</h3>
            <ul className="ideas">{t.ideas.map((x, i) => <li key={i}><span className="bub">{i + 1}</span><span>{x}</span></li>)}</ul>
          </div>
          <div className="trick-big">
            <span className="kicker"><Lightbulb size={14} /> El truco para recordarlo</span>
            <h3>{t.truco.f}</h3><p>{t.truco.e}</p>
            {vis && <TipVisual k={vis.visual} />}
          </div>
          <div className="card">
            <div className="row between"><h3>Ejemplo resuelto paso a paso</h3><button className="btn btn-ghost btn-sm" onClick={() => setSteps(steps > t.ejemplo.pasos.length ? 0 : steps + 1)}><Eye size={14} /> {steps > t.ejemplo.pasos.length ? "Reiniciar" : "Siguiente paso"}</button></div>
            <p className="qtext" style={{ marginTop: 10 }}>{t.ejemplo.q}</p>
            <ol className="steps">{t.ejemplo.pasos.map((p, i) => <li key={i} style={{ opacity: i < steps ? 1 : .15 }}>{p}</li>)}</ol>
            {steps > t.ejemplo.pasos.length && <div className="answer">✅ {t.ejemplo.r}</div>}
          </div>
          <div className="card">
            <h3 style={{ marginBottom: 6 }}>Trampas que pone el ICFES</h3>
            <ul className="traps" style={{ margin: 0 }}>{t.trampas.map((x) => <li key={x}>{x}</li>)}</ul>
          </div>
          {t.sims.map((id) => { const s = getSim(id); if (!s) return null; const C = s.C; return (
            <div key={id}><h3 className="block-title" style={{ marginTop: 6 }}>🔬 {s.n}</h3><C compact /></div>); })}

          <h2 className="block-title" style={{ marginBottom: 6 }}>Preguntas de este tema <small>{qs.length} disponibles</small></h2>
          <div className="row" style={{ marginBottom: 8 }}>
            <div className="seg">{[0, 1, 2, 3].map((n) => <button key={n} className={lvl === n ? "on" : ""} onClick={() => setLvl(n)}>{n ? <><Lvl n={n} /> {["", "Básico", "Medio", "Avanzado"][n]}</> : "Todas"}</button>)}</div>
            <button className="btn btn-ghost btn-sm" onClick={() => setCollect(qs.map((q) => q.id))}><FolderPlus size={14} /> Guardar todas en una colección</button>
          </div>
          <div className="bank-list">{qs.slice(0, limit).map((q, i) => <QuestionCard key={q.id} q={q} ctx={bank.ctx} index={i + 1} onCollect={setCollect} onProject={(x) => setProj(qs.indexOf(x))} />)}</div>
          {qs.length > limit && <button className="btn btn-ghost" style={{ alignSelf: "center" }} onClick={() => setLimit(limit + 10)}>Ver 10 más</button>}
        </div>

        <aside className="sticky-side">
          <div className="card">
            <h3 style={{ marginBottom: 10 }}>Para la clase</h3>
            <div style={{ display: "flex", flexDirection: "column", gap: 8 }}>
              <Link className="btn btn-pencil" to={`/presentar/${area}/${tema}`}><Presentation size={16} /> Proyectar presentación</Link>
              <Link className="btn" to={`/jugar/millonario?area=${area}&tema=${tema}`}><Gamepad2 size={16} /> ¿Quién quiere ser 500?</Link>
              <Link className="btn" to={`/jugar/tablero?area=${area}&tema=${tema}`}><Gamepad2 size={16} /> Tablero por equipos</Link>
              <Link className="btn" to={`/app/simulacro?area=${area}&tema=${tema}`}><Timer size={16} /> Mini simulacro</Link>
              <button className="btn btn-ghost" onClick={() => logClass({ Area: area, Tema: t.nombre, Recurso: "Tema", Notas: "" })}><CheckCircle2 size={16} /> Marcar como dictado</button>
            </div>
          </div>
          {tips.length > 0 && (
            <div className="card soft">
              <h3 style={{ marginBottom: 8 }}>Trucos relacionados</h3>
              {tips.map((x) => <div key={x.id} style={{ padding: "8px 0", borderBottom: "1px dashed var(--line)" }}><span className="pill" style={{ "--pc": TIP_TYPES[x.tipo].c }}>{TIP_TYPES[x.tipo].n}</span><p style={{ margin: "4px 0 0", fontWeight: 700 }}>{x.frase}</p><p className="small muted" style={{ margin: 0 }}>{x.explica}</p></div>)}
            </div>
          )}
        </aside>
      </div>
      <CollectModal ids={collect} onClose={() => setCollect(null)} />
      {proj != null && qs[proj] && <ProjectedQuestion q={qs[proj]} ctx={bank.ctx} onClose={() => setProj(null)} onPrev={proj > 0 ? () => setProj(proj - 1) : null} onNext={proj < qs.length - 1 ? () => setProj(proj + 1) : null} />}
    </div>
  );
}
