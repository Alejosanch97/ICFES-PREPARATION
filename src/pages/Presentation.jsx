import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { ChevronLeft, ChevronRight, Maximize, Minimize, X, Timer } from "lucide-react";
import { AREA, compName } from "../data/areas";
import { getTopic, topicsOf } from "../data/topics";
import { TIPS, tipsOfTopic } from "../data/tips";
import { TipVisual } from "../components/TipVisual";
import { useBank, contextOf } from "../data/bank";
import { getSim } from "../sims";
import { QChart } from "../components/Question";
import { Logo, L } from "../components/ui";

function pickQuestions(items, tema) {
  const l = items.filter((q) => q.t === tema && !q.own);
  const out = [];
  [1, 2, 3].forEach((n) => { const c = l.filter((q) => q.n === n && !out.includes(q)); if (c.length) out.push(c[(n * 13 + l.length) % c.length]); });
  for (const q of l) { if (out.length >= 3) break; if (!out.includes(q)) out.push(q); }
  return out;
}

function buildDeck(t, a, qs) {
  const S = [{ k: "cover" }, { k: "eval" }, { k: "ideas", builds: t.ideas.length }, { k: "trick", builds: 1 }, { k: "ex", builds: t.ejemplo.pasos.length + 1 }];
  t.sims.forEach((id) => getSim(id) && S.push({ k: "sim", id }));
  qs.forEach((q, n) => S.push({ k: "q", q, n, builds: 2 }));
  S.push({ k: "traps", builds: t.trampas.length });
  S.push({ k: "descarte", tip: TIPS.filter((x) => (x.area === a.id || x.area === "gen") && (x.tipo === "descarte" || x.tipo === "examen"))[t.id.length % 4] || TIPS[0] });
  S.push({ k: "exit" });
  return S;
}

function Slide({ s, t, a, b, ctx }) {
  switch (s.k) {
    case "cover": return (<div className="sl sl-cover"><span className="glyph">{a.glyph}</span><span className="sl-k">{a.nombre} · Saber 11</span><h1>{t.nombre}</h1><p>{t.resumen}</p></div>);
    case "eval": return (<div className="sl"><span className="sl-k">¿Qué evalúa el ICFES aquí?</span><h2>Competencias en juego</h2>
      <div className="sl-comp">{t.comp.map((c) => { const cc = a.competencias.find((x) => x.code === c); return <div key={c}><b>{compName(a.id, c)}{cc?.pct ? ` · ${cc.pct} % de la prueba` : ""}</b><br />{cc?.afirmacion}</div>; })}</div></div>);
    case "ideas": return (<div className="sl"><span className="sl-k">Ideas clave</span><h2>Lo que hay que saber</h2>
      <ul className="sl-list">{t.ideas.map((x, i) => <li key={i} className={i < b ? "in" : ""}><i>{i + 1}</i>{x}</li>)}</ul></div>);
    case "trick": { const v = tipsOfTopic(t.id).find((x) => x.visual); return (<div className="sl sl-trick"><span className="sl-k" style={{ color: "#1f2328" }}>💡 El truco</span><div className="frase" style={v ? { fontSize: "2.1em" } : undefined}>{t.truco.f}</div>
      <div style={{ display: "flex", gap: "1em", alignItems: "flex-start" }}><p className={`exp ${b >= 1 ? "in" : ""}`} style={{ flex: 1 }}>{t.truco.e}</p>{v && <div style={{ width: "21em", flexShrink: 0 }}><TipVisual k={v.visual} /></div>}</div></div>); }
    case "ex": return (<div className="sl sl-ex"><span className="sl-k">Ejemplo resuelto</span><h2 style={{ fontSize: "1.35em" }}>{t.ejemplo.q}</h2>
      <ol>{t.ejemplo.pasos.map((p, i) => <li key={i} className={i < b ? "in" : ""}>{p}</li>)}</ol><span className={`sl-ans ${b > t.ejemplo.pasos.length ? "in" : ""}`}>✅ {t.ejemplo.r}</span></div>);
    case "sim": { const sim = getSim(s.id); const C = sim.C; return (<div className="sl sl-board" style={{ padding: "1.2em 1.6em" }}><span className="sl-k">🔬 Laboratorio · {sim.n}</span>
      <div style={{ fontSize: 13, flex: 1, overflow: "auto", marginTop: ".4em" }} onClick={(e) => e.stopPropagation()}><C compact /></div></div>); }
    case "q": { const q = s.q; const c = contextOf(q, ctx); return (<div className="sl sl-board"><span className="sl-k">Pregunta tipo ICFES {s.n + 1} · {["", "básica", "media", "avanzada"][q.n]} · {compName(q.area, q.c)}</span>
      {c && <div className="sl-ctx"><b>{c.ti}</b>{"\n"}{c.b}</div>}
      {q.g && <div style={{ fontSize: 10, maxWidth: "28em" }}><QChart g={q.g} /></div>}
      <div className="sl-q" style={{ fontSize: c || q.g ? ".9em" : "1.15em" }}>{q.q}</div>
      <div className="sl-opts">{q.o.map((o, i) => <div key={i} className={b >= 1 ? (i === q.k ? "ok" : "no") : ""}><span>{L[i]}</span>{o}</div>)}</div>
      {b >= 2 && <div className="sl-why">{q.e}{q.h && <span className="h">💡 {q.h}</span>}</div>}</div>); }
    case "traps": return (<div className="sl"><span className="sl-k">Ojo con estas trampas</span><h2>Errores que el ICFES espera que cometas</h2>
      <ul className="sl-list">{t.trampas.map((x, i) => <li key={i} className={i < b ? "in" : ""}><i style={{ borderColor: "#c93b3b", color: "#c93b3b" }}>✗</i>{x}</li>)}</ul></div>);
    case "descarte": return (<div className="sl sl-trick" style={{ background: "#fff" }}><span className="sl-k">Estrategia de examen</span><div className="frase" style={{ fontSize: "2.1em", color: a.color }}>{s.tip.frase}</div><p className="exp in">{s.tip.explica}</p></div>);
    case "exit": return (<div className="sl"><span className="sl-k">🎟️ Ticket de salida</span><h2>Antes de irte…</h2>
      <div className="sl-321"><div><b>3</b>ideas que aprendí hoy</div><div><b>2</b>trampas que ya no caigo</div><div><b>1</b>pregunta que todavía tengo</div></div></div>);
    default: return null;
  }
}

export function Presentation() {
  const { area, tema } = useParams();
  const nav = useNavigate();
  const a = AREA[area], t = getTopic(tema);
  const bank = useBank(a ? [area] : []);
  const qs = useMemo(() => (t ? pickQuestions(bank.items, tema) : []), [bank.items, tema, t]);
  const deck = useMemo(() => (t ? buildDeck(t, a, qs) : []), [t, a, qs]);
  const [i, setI] = useState(0), [b, setB] = useState(0), [fs, setFs] = useState(false), [sec, setSec] = useState(0);
  const box = useRef(null), [scale, setScale] = useState(16);
  useEffect(() => { const x = setInterval(() => setSec((s) => s + 1), 1000); return () => clearInterval(x); }, []);
  useEffect(() => { const fit = () => setScale(Math.min(window.innerWidth - 20, (window.innerHeight - 64) * 16 / 9) / 50); fit(); window.addEventListener("resize", fit); return () => window.removeEventListener("resize", fit); }, []);
  const next = useCallback(() => { const s = deck[i]; if (s?.builds && b < s.builds) setB(b + 1); else if (i < deck.length - 1) { setI(i + 1); setB(0); } }, [deck, i, b]);
  const prev = useCallback(() => { if (b > 0) setB(b - 1); else if (i > 0) { setI(i - 1); setB(0); } }, [i, b]);
  const toggleFs = () => { if (!document.fullscreenElement) box.current?.requestFullscreen?.(); else document.exitFullscreen?.(); };
  useEffect(() => { const f = () => setFs(!!document.fullscreenElement); document.addEventListener("fullscreenchange", f); return () => document.removeEventListener("fullscreenchange", f); }, []);
  useEffect(() => {
    const k = (e) => {
      if (["INPUT", "TEXTAREA", "SELECT"].includes(e.target.tagName) || e.target.type === "range") return;
      if (["ArrowRight", "PageDown", " "].includes(e.key)) { e.preventDefault(); next(); }
      if (["ArrowLeft", "PageUp"].includes(e.key)) { e.preventDefault(); prev(); }
      if (e.key === "f" || e.key === "F") toggleFs();
      if (e.key === "Escape" && !document.fullscreenElement) nav(`/app/area/${area}/tema/${tema}`);
    };
    window.addEventListener("keydown", k); return () => window.removeEventListener("keydown", k);
  }, [next, prev, nav, area, tema]);
  if (!a || !t) return null;
  const s = deck[Math.min(i, deck.length - 1)];
  return (
    <div className="present" ref={box} style={{ "--gc": a.color }}>
      <div className="present-bar">
        <button onClick={() => nav(`/app/area/${area}/tema/${tema}`)} title="Salir (Esc)"><X size={18} /></button>
        <Logo size={22} light />
        <b>{t.nombre}</b>
        <div className="present-dots">{deck.map((_, k) => <button key={k} className={k === i ? "on" : k < i ? "done" : ""} onClick={() => { setI(k); setB(0); }} />)}</div>
        <span className="mono"><Timer size={14} /> {String(Math.floor(sec / 60)).padStart(2, "0")}:{String(sec % 60).padStart(2, "0")}</span>
        <select value={tema} onChange={(e) => { nav(`/presentar/${area}/${e.target.value}`); setI(0); setB(0); }}>{topicsOf(area).map((x) => <option key={x.id} value={x.id}>{x.nombre}</option>)}</select>
        <button onClick={toggleFs} title="Pantalla completa (F)">{fs ? <Minimize size={18} /> : <Maximize size={18} />}</button>
      </div>
      <div className="present-stage" onClick={(e) => { if (e.target.closest("button, input, select, .sim")) return; next(); }}>
        <div className="slide" key={i} style={{ fontSize: scale + "px" }}>
          <Slide s={s} t={t} a={a} b={b} ctx={bank.ctx} />
          <span className="slide-num">{i + 1} / {deck.length}</span>
          {s.builds > 0 && b < s.builds && <span className="slide-more">clic o → para revelar</span>}
        </div>
      </div>
      <button className="present-nav l" onClick={prev}><ChevronLeft /></button>
      <button className="present-nav r" onClick={next}><ChevronRight /></button>
    </div>
  );
}
