import { useEffect, useMemo, useState } from "react";
import { useSearchParams } from "react-router-dom";
import { Timer, Flag, ChevronLeft, ChevronRight, Save, RotateCcw, Play, Zap } from "lucide-react";
import { AREAS, areaOf, compName, puntajeGlobal, nivelDe } from "../data/areas";
import { getTopic } from "../data/topics";
import { useBank, shuffle } from "../data/bank";
import { useStore } from "../store";
import { SourceSetup, defaultSource, useSourceList, isOrdered } from "../components/Picker";
import { ContextBox, QChart, QuestionCard } from "../components/Question";
import { PageHead, L, confetti } from "../components/ui";

const REAL = { mat: 50, lec: 41, soc: 50, cie: 58, ing: 55 };

export function Simulacro() {
  const [sp] = useSearchParams();
  const { saveSimulacro } = useStore();
  const bank = useBank(AREAS.map((a) => a.id));
  const [src, setSrc] = useState(() => defaultSource(sp.get("area") || "mat", sp.get("col") ? { mode: "coleccion", colId: sp.get("col") } : sp.get("tema") ? { temas: [sp.get("tema")] } : {}));
  const [n, setN] = useState(20), [mpq, setMpq] = useState(2), [grupo, setGrupo] = useState(""), [mini, setMini] = useState(false);
  const pool = useSourceList(src, bank);
  const [exam, setExam] = useState(null);
  const [left, setLeft] = useState(0);

  const start = () => {
    let qs;
    if (mini) {
      const tot = Object.values(REAL).reduce((s, x) => s + x, 0);
      qs = AREAS.flatMap((a) => shuffle(bank.items.filter((q) => q.area === a.id && !q.own)).slice(0, Math.max(1, Math.round((n * REAL[a.id]) / tot))));
    } else qs = isOrdered(src) ? pool.slice(0, n) : shuffle(pool).slice(0, n);
    setExam({ qs, ans: {}, mark: [], i: 0, done: false, t0: Date.now() });
    setLeft(Math.round(qs.length * mpq * 60));
  };
  useEffect(() => { if (!exam || exam.done) return; const t = setInterval(() => setLeft((l) => { if (l <= 1) { clearInterval(t); setExam((e) => ({ ...e, done: true })); return 0; } return l - 1; }), 1000); return () => clearInterval(t); }, [exam?.done, !!exam]); // eslint-disable-line

  const res = useMemo(() => {
    if (!exam?.done) return null;
    const by = (key) => { const m = {}; exam.qs.forEach((q, i) => { const k = key(q); m[k] = m[k] || { ok: 0, n: 0, area: q.area }; m[k].n++; if (exam.ans[i] === q.k) m[k].ok++; }); return m; };
    const ok = exam.qs.filter((q, i) => exam.ans[i] === q.k).length;
    const areas = by((q) => q.area), comps = by((q) => q.area + "|" + q.c), temas = by((q) => q.t);
    const pts = Object.fromEntries(Object.entries(areas).map(([a, v]) => [a, Math.round((v.ok / v.n) * 100)]));
    const all5 = AREAS.every((a) => pts[a.id] != null);
    return { ok, pct: Math.round((ok / exam.qs.length) * 100), areas, comps, temas, pts, global: all5 ? puntajeGlobal(pts) : null };
  }, [exam]);
  useEffect(() => { if (res && res.pct >= 80) confetti(); }, [res]);

  if (!exam) return (
    <div className="page">
      <PageHead kicker="Con cronómetro y hoja de respuestas" title="Simulacro" sub="Arma un simulacro con las preguntas que quieras: al azar con filtros, elegidas a mano o desde una colección. Al final verás resultados por prueba, competencia y tema." />
      <div className="setup">
        <div className="setup-row"><b>Tipo</b><div className="chips">
          <button className={!mini ? "on" : ""} onClick={() => setMini(false)}>Personalizado</button>
          <button className={mini ? "on" : ""} onClick={() => setMini(true)}><Zap size={14} /> Mini Saber 11 (las 5 pruebas en proporción real)</button></div></div>
        {!mini && <SourceSetup src={src} setSrc={setSrc} min={3} />}
        <div className="setup-row"><b>N.º de preguntas</b><div className="row"><input type="range" min={5} max={mini ? 120 : Math.max(5, Math.min(120, pool.length))} value={n} onChange={(e) => setN(Number(e.target.value))} /><b className="mono">{mini ? n : Math.min(n, pool.length)}</b></div></div>
        <div className="setup-row"><b>Tiempo</b><div className="chips">{[1, 1.5, 2, 2.5, 3].map((m) => <button key={m} className={mpq === m ? "on" : ""} onClick={() => setMpq(m)}>{String(m).replace(".", ",")} min / pregunta</button>)}</div></div>
        <div className="setup-row"><b>Grupo</b><input className="inp" style={{ maxWidth: 320 }} value={grupo} onChange={(e) => setGrupo(e.target.value)} placeholder="Ej.: 11A o nombre del estudiante" /></div>
        <p className="small muted" style={{ margin: 0 }}>Referencia real: unos 2 minutos por pregunta (cada sesión del examen dura 4 h 30 min).</p>
        <div><button className="btn btn-pencil btn-lg" disabled={!mini && pool.length < 3} onClick={start}><Play size={18} /> Empezar simulacro</button></div>
      </div>
    </div>
  );

  if (exam.done && res) return (
    <div className="page">
      <PageHead kicker={`Simulacro · ${grupo || "sin grupo"}`} title="Resultados" />
      <div className="result-hero">
        <div className="score">{res.global ?? res.pct}<small style={{ fontSize: "1.2rem", color: "#f3f0e6" }}>{res.global != null ? " / 500" : " %"}</small></div>
        <div><h2 style={{ color: "#f3f0e6" }}>{res.ok} de {exam.qs.length} correctas</h2>
          <p style={{ color: "rgba(243,240,230,.75)", marginBottom: 0 }}>{res.global != null ? "Puntaje global estimado con la fórmula oficial ((3·LC+3·M+3·SC+3·CN+I)/13)×5 usando el % de aciertos de cada prueba." : "Porcentaje de aciertos. Es una estimación de práctica, no un puntaje oficial."}</p>
          <div className="row" style={{ marginTop: 14 }}><button className="btn btn-pencil" onClick={() => saveSimulacro({ Grupo: grupo, Areas: Object.keys(res.areas).join(","), Preguntas: exam.qs.length, Correctas: res.ok, Puntaje: res.global ?? res.pct, Detalle_JSON: JSON.stringify(res.pts) })}><Save size={16} /> Guardar en la hoja</button>
            <button className="btn btn-chalk" onClick={() => setExam(null)}><RotateCcw size={16} /> Nuevo simulacro</button></div></div>
      </div>
      <div className="grid g2" style={{ marginTop: 20, alignItems: "start" }}>
        <div className="card"><h3 style={{ marginBottom: 12 }}>Por prueba</h3><div className="bars">{Object.entries(res.areas).map(([a, v]) => { const p = Math.round((v.ok / v.n) * 100); const nv = nivelDe(a, p); return (
          <div className="bar-row" key={a} style={{ "--gc": areaOf(a).color }}><span>{areaOf(a).nombre} <span className="muted small">· {typeof nv.n === "number" ? `nivel ${nv.n}` : nv.n}</span></span><span className="track"><i style={{ width: p + "%" }} /></span><b className="mono">{p}</b></div>); })}</div></div>
        <div className="card"><h3 style={{ marginBottom: 12 }}>Por competencia</h3><div className="bars">{Object.entries(res.comps).map(([k, v]) => { const [a, c] = k.split("|"); const p = Math.round((v.ok / v.n) * 100); return (
          <div className="bar-row" key={k} style={{ "--gc": areaOf(a).color }}><span className="small">{compName(a, c)}</span><span className="track"><i style={{ width: p + "%" }} /></span><b className="mono">{v.ok}/{v.n}</b></div>); })}</div></div>
      </div>
      <div className="card" style={{ marginTop: 16 }}><h3 style={{ marginBottom: 12 }}>Por tema (lo que hay que reforzar arriba)</h3><div className="bars">{Object.entries(res.temas).sort((x, y) => x[1].ok / x[1].n - y[1].ok / y[1].n).map(([t, v]) => (
        <div className="bar-row" key={t} style={{ "--gc": areaOf(v.area).color }}><span className="small">{getTopic(t)?.nombre || t}</span><span className="track"><i style={{ width: (v.ok / v.n) * 100 + "%" }} /></span><b className="mono">{v.ok}/{v.n}</b></div>))}</div></div>
      <h2 className="block-title">Revisión de errores</h2>
      <div className="bank-list">{exam.qs.map((q, i) => exam.ans[i] !== q.k && <div key={q.id}><p className="small"><b>Pregunta {i + 1}</b> · respondiste {exam.ans[i] != null ? L[exam.ans[i]] : "nada"}</p><QuestionCard q={q} ctx={bank.ctx} mode="answers" /></div>)}</div>
    </div>
  );

  const q = exam.qs[exam.i];
  const set = (p) => setExam((e) => ({ ...e, ...p }));
  const mm = String(Math.floor(left / 60)).padStart(2, "0"), ss = String(left % 60).padStart(2, "0");
  return (
    <div className="page" style={{ maxWidth: 1300 }}>
      <div className="row between" style={{ marginBottom: 14 }}>
        <h2>Pregunta {exam.i + 1} <span className="muted">/ {exam.qs.length}</span></h2>
        <div className="row"><span className="btn" style={{ background: left < 120 ? "#fbe1dd" : "#fff", fontFamily: "var(--f-m)" }}><Timer size={16} /> {mm}:{ss}</span>
          <button className="btn btn-red" onClick={() => confirm("¿Terminar y calificar?") && set({ done: true })}><Flag size={16} /> Terminar</button></div>
      </div>
      <div className="exam">
        <div className="qcard" style={{ "--gc": areaOf(q.area).color }}>
          <div className="qcard-head"><span className="pill" style={{ "--pc": areaOf(q.area).color }}>{areaOf(q.area).nombre}</span><span className="grow" />
            <label className="check small"><input type="checkbox" checked={exam.mark.includes(exam.i)} onChange={() => set({ mark: exam.mark.includes(exam.i) ? exam.mark.filter((x) => x !== exam.i) : [...exam.mark, exam.i] })} />Marcar para revisar</label></div>
          <ContextBox q={q} ctx={bank.ctx} />{q.g && <QChart g={q.g} />}
          <div className="qtext">{q.q}</div>
          <div className="opts">{q.o.map((o, k) => <button key={k} className={`opt ${exam.ans[exam.i] === k ? "picked" : ""}`} onClick={() => set({ ans: { ...exam.ans, [exam.i]: k } })}><span className={`bub ${exam.ans[exam.i] === k ? "on" : ""}`}>{L[k]}</span>{o}</button>)}</div>
          <div className="row between">
            <button className="btn btn-ghost" disabled={exam.i === 0} onClick={() => set({ i: exam.i - 1 })}><ChevronLeft size={16} /> Anterior</button>
            {exam.i < exam.qs.length - 1 ? <button className="btn btn-pencil" onClick={() => set({ i: exam.i + 1 })}>Siguiente <ChevronRight size={16} /></button> : <button className="btn btn-red" onClick={() => set({ done: true })}><Flag size={16} /> Calificar</button>}
          </div>
        </div>
        <div className="exam-sheet"><h4>HOJA DE RESPUESTAS</h4>
          <div className="sheet-grid">{exam.qs.map((_, k) => <button key={k} className={`${exam.ans[k] != null ? "ans" : ""} ${k === exam.i ? "cur" : ""} ${exam.mark.includes(k) ? "mark" : ""}`} onClick={() => set({ i: k })}>{k + 1}{exam.ans[k] != null ? L[exam.ans[k]] : ""}</button>)}</div>
          <p className="small muted" style={{ marginBottom: 0 }}>{Object.keys(exam.ans).length} respondidas · {exam.mark.length} marcadas</p></div>
      </div>
    </div>
  );
}
