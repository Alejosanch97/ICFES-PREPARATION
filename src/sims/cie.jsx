import { useEffect, useRef, useState } from "react";
import { Slider, Readout, Seg, n2, SimLayout } from "./kit";

const Y = "#f2b705", C = "#f3f0e6", R = "#ef6a5f", G = "#4cc38a", B = "#7aa2ff", GR = "rgba(255,255,255,.12)";

/* ---------- Gases ideales PV = nRT ---------- */
export function Gases({ compact }) {
  const [T, setT] = useState(300), [V, setV] = useState(10), [n, setN] = useState(1);
  const P = (n * 0.082 * T) / V;
  const cv = useRef(null), parts = useRef([]);
  useEffect(() => {
    const k = Math.round(n * 18);
    while (parts.current.length < k) parts.current.push({ x: Math.random(), y: Math.random(), a: Math.random() * 6.28 });
    parts.current.length = k;
  }, [n]);
  useEffect(() => {
    let raf; const ctx = cv.current.getContext("2d");
    const loop = () => {
      const w = cv.current.width, h = cv.current.height, boxW = 60 + V * 14, sp = Math.sqrt(T) / 900;
      ctx.clearRect(0, 0, w, h);
      ctx.strokeStyle = "#f3f0e6"; ctx.lineWidth = 3; ctx.strokeRect(20, 30, boxW, h - 60);
      ctx.fillStyle = "#f2b705"; ctx.fillRect(20 + boxW - 6, 30, 12, h - 60);
      parts.current.forEach((p) => { p.x += Math.cos(p.a) * sp; p.y += Math.sin(p.a) * sp * 1.6;
        if (p.x < 0 || p.x > 1) { p.a = Math.PI - p.a; p.x = Math.max(0, Math.min(1, p.x)); }
        if (p.y < 0 || p.y > 1) { p.a = -p.a; p.y = Math.max(0, Math.min(1, p.y)); }
        ctx.beginPath(); ctx.arc(28 + p.x * (boxW - 20), 38 + p.y * (h - 76), 5, 0, 7); ctx.fillStyle = T > 450 ? "#ef6a5f" : T < 200 ? "#7aa2ff" : "#4cc38a"; ctx.fill(); });
      raf = requestAnimationFrame(loop);
    };
    loop(); return () => cancelAnimationFrame(raf);
  }, [T, V]);
  return (
    <SimLayout compact={compact}
      stage={<div style={{ position: "relative" }}><canvas ref={cv} width="520" height="260" style={{ width: "100%" }} />
        <div style={{ position: "absolute", right: 12, top: 12, textAlign: "right" }}><div style={{ color: Y, fontFamily: "var(--f-d)", fontWeight: 900, fontSize: 28 }}>P = {n2(P)} atm</div><div style={{ color: C, fontSize: 13, opacity: .7 }}>Pájaros Volando = Número de Ratones Trotando</div></div></div>}
      panel={<><Slider label="Temperatura T" value={T} min={100} max={600} step={10} onChange={setT} unit=" K" />
        <Slider label="Volumen V" value={V} min={2} max={24} onChange={setV} unit=" L" />
        <Slider label="Moles n" value={n} min={0.5} max={3} step={0.5} onChange={setN} unit=" mol" />
        <Readout items={[["P (atm)", n2(P)], ["T (°C)", T - 273], ["PV", n2(P * V)]]} /></>}
      note="Boyle: si T fija, al bajar V sube P. Charles: si P fija, V crece con T (en kelvin). Más moléculas o más rápidas = más choques = más presión." />
  );
}

/* ---------- Circuitos serie / paralelo ---------- */
export function Circuitos({ compact }) {
  const [mode, setMode] = useState("serie");
  const [V, setV] = useState(12), [r1, setR1] = useState(4), [r2, setR2] = useState(4), [off, setOff] = useState(false);
  const Req = mode === "serie" ? r1 + r2 : off ? r1 : (r1 * r2) / (r1 + r2);
  const I = off && mode === "serie" ? 0 : V / Req;
  const i1 = mode === "serie" ? I : V / r1, i2 = mode === "serie" ? I : off ? 0 : V / r2;
  const p1 = i1 * i1 * r1, p2 = i2 * i2 * r2;
  const glow = (p) => Math.min(1, p / 40);
  const Bulb = ({ x, y, p, lbl, broken }) => (<g><circle cx={x} cy={y} r={30} fill={`rgba(242,183,5,${broken ? 0 : glow(p)})`} filter={p > 2 ? "url(#gl)" : undefined} /><circle cx={x} cy={y} r="18" fill={broken ? "#555" : `rgba(255,236,150,${.25 + glow(p) * .75})`} stroke={C} strokeWidth="2" />
    {broken && <path d={`M${x - 8} ${y - 8} L${x + 8} ${y + 8} M${x + 8} ${y - 8} L${x - 8} ${y + 8}`} stroke={R} strokeWidth="3" />}<text x={x} y={y + 46} fill={C} fontSize="12" textAnchor="middle">{lbl}</text></g>);
  return (
    <SimLayout compact={compact}
      stage={<svg viewBox="0 0 520 280"><defs><filter id="gl"><feGaussianBlur stdDeviation="6" /></filter></defs>
        <rect x="30" y="110" width="24" height="60" rx="4" fill={Y} /><text x="42" y="196" fill={C} fontSize="12" textAnchor="middle">{V} V</text>
        {mode === "serie" ? (<>
          <polyline points="42,110 42,50 480,50 480,230 42,230 42,170" fill="none" stroke={C} strokeWidth="3" />
          <Bulb x={200} y={50} p={p1} lbl={`R₁ = ${r1} Ω`} /><Bulb x={340} y={50} p={p2} lbl={`R₂ = ${r2} Ω`} broken={off} />
        </>) : (<>
          <polyline points="42,110 42,50 440,50 440,230 42,230 42,170" fill="none" stroke={C} strokeWidth="3" />
          <line x1="250" y1="50" x2="250" y2="230" stroke={C} strokeWidth="3" />
          <Bulb x={250} y={110} p={p1} lbl={`R₁ = ${r1} Ω`} /><Bulb x={440} y={140} p={p2} lbl={`R₂ = ${r2} Ω`} broken={off} />
        </>)}
        {I > 0 && <circle r="5" fill={G}><animateMotion dur={`${Math.max(.6, 6 / I)}s`} repeatCount="indefinite" path="M42 110 L42 50 L480 50 L480 230 L42 230 Z" /></circle>}
      </svg>}
      panel={<><Seg value={mode} onChange={setMode} options={[["serie", "Serie"], ["paralelo", "Paralelo"]]} />
        <Slider label="Fuente V" value={V} min={3} max={24} onChange={setV} unit=" V" />
        <Slider label="R₁" value={r1} min={1} max={20} onChange={setR1} unit=" Ω" />
        <Slider label="R₂" value={r2} min={1} max={20} onChange={setR2} unit=" Ω" />
        <label className="check" style={{ color: C }}><input type="checkbox" checked={off} onChange={(e) => setOff(e.target.checked)} />Fundir el bombillo 2</label>
        <Readout items={[["R equivalente", `${n2(Req)} Ω`], ["I total", `${n2(I)} A`], ["P₁ / P₂", `${n2(p1, 1)} / ${n2(p2, 1)} W`]]} /></>}
      note={mode === "serie" ? "Serie: un solo camino. R se suman y si un bombillo se funde, se apagan todos." : "Paralelo: mismo voltaje en cada rama. Si uno se funde, el otro sigue igual."} />
  );
}

/* ---------- Cuadro de Punnett ---------- */
export function Punnett({ compact }) {
  const [p1, setP1] = useState("Aa"), [p2, setP2] = useState("Aa");
  const cells = [...p1].flatMap((a) => [...p2].map((b) => [a, b].sort((x, y) => (x === "A" ? -1 : 1)).join("")));
  const dom = cells.filter((c) => c.includes("A")).length;
  const G3 = ["AA", "Aa", "aa"];
  return (
    <SimLayout compact={compact}
      stage={<svg viewBox="0 0 520 280">
        {[...p2].map((b, j) => <text key={"t" + j} x={190 + j * 110} y="40" fill={Y} fontSize="28" fontWeight="900" textAnchor="middle">{b}</text>)}
        {[...p1].map((a, i) => <text key={"l" + i} x="110" y={110 + i * 110} fill={Y} fontSize="28" fontWeight="900" textAnchor="middle">{a}</text>)}
        {cells.map((c, k) => { const i = Math.floor(k / 2), j = k % 2; const d = c.includes("A"); return (<g key={k}>
          <rect x={135 + j * 110} y={55 + i * 110} width="105" height="105" rx="10" fill={d ? "rgba(76,195,138,.25)" : "rgba(239,106,95,.25)"} stroke={d ? G : R} strokeWidth="2.5" />
          <text x={187 + j * 110} y={118 + i * 110} fill={C} fontSize="30" fontWeight="900" textAnchor="middle">{c}</text></g>); })}
        <text x="400" y="110" fill={G} fontSize="15" fontWeight="800">Dominante: {dom}/4</text>
        <text x="400" y="140" fill={R} fontSize="15" fontWeight="800">Recesivo: {4 - dom}/4</text>
        <text x="400" y="180" fill={C} fontSize="13">{G3.map((g) => `${g}: ${cells.filter((c) => c === g).length}`).join("  ")}</text>
      </svg>}
      panel={<><div className="ctl"><label>Padre 1</label><div className="sim-tiles">{G3.map((g) => <button key={g} className={`sim-tile ${p1 === g ? "on" : ""}`} onClick={() => setP1(g)}>{g}</button>)}</div></div>
        <div className="ctl"><label>Padre 2</label><div className="sim-tiles">{G3.map((g) => <button key={g} className={`sim-tile ${p2 === g ? "on" : ""}`} onClick={() => setP2(g)}>{g}</button>)}</div></div>
        <Readout items={[["Fenotipo dom.", `${dom * 25} %`], ["Fenotipo rec.", `${(4 - dom) * 25} %`]]} /></>}
      note="A domina sobre a. El rasgo recesivo solo aparece en aa. Aa × Aa → 3:1 en fenotipo y 1:2:1 en genotipo." />
  );
}

/* ---------- Pirámide energética ---------- */
export function Piramide({ compact }) {
  const [E, setE] = useState(10000), [pct, setPct] = useState(10), [lv, setLv] = useState(4);
  const vals = Array.from({ length: lv }, (_, i) => E * Math.pow(pct / 100, i));
  const names = ["Productores", "Consumidores 1°", "Consumidores 2°", "Consumidores 3°", "Consumidores 4°"];
  return (
    <SimLayout compact={compact}
      stage={<svg viewBox="0 0 520 280">
        {vals.map((v, i) => { const w = 460 - i * (380 / lv); return (<g key={i}>
          <rect x={260 - w / 2} y={240 - i * 52} width={w} height="44" rx="8" fill={["#2f8a63", "#3aa877", "#4cc38a", "#7fd6aa", "#b5e8cc"][i]} />
          <text x="260" y={268 - i * 52} fill="#10201a" fontSize="14" fontWeight="800" textAnchor="middle">{names[i]}: {n2(v, 1)} kcal</text></g>); })}
      </svg>}
      panel={<><Slider label="Energía de productores" value={E} min={1000} max={100000} step={1000} onChange={setE} unit=" kcal" />
        <Slider label="% que pasa de nivel" value={pct} min={5} max={20} onChange={setPct} unit=" %" />
        <Slider label="Niveles tróficos" value={lv} min={2} max={5} onChange={setLv} />
        <Readout items={[["Llega al tope", `${n2(vals[vals.length - 1], 1)} kcal`], ["Se pierde", `${n2(100 - (vals[vals.length - 1] / E) * 100, 2)} %`]]} /></>}
      note="La energía se pierde como calor en cada nivel (respiración, movimiento). Por eso hay pocos depredadores tope." />
  );
}

/* ---------- Balanceador de ecuaciones ---------- */
const RX = [
  { n: "Formación de agua", r: [["H₂", { H: 2 }], ["O₂", { O: 2 }]], p: [["H₂O", { H: 2, O: 1 }]], ok: [2, 1, 2] },
  { n: "Combustión del metano", r: [["CH₄", { C: 1, H: 4 }], ["O₂", { O: 2 }]], p: [["CO₂", { C: 1, O: 2 }], ["H₂O", { H: 2, O: 1 }]], ok: [1, 2, 1, 2] },
  { n: "Síntesis de amoníaco", r: [["N₂", { N: 2 }], ["H₂", { H: 2 }]], p: [["NH₃", { N: 1, H: 3 }]], ok: [1, 3, 2] },
  { n: "Sal de mesa", r: [["Na", { Na: 1 }], ["Cl₂", { Cl: 2 }]], p: [["NaCl", { Na: 1, Cl: 1 }]], ok: [2, 1, 2] },
  { n: "Combustión del propano", r: [["C₃H₈", { C: 3, H: 8 }], ["O₂", { O: 2 }]], p: [["CO₂", { C: 1, O: 2 }], ["H₂O", { H: 2, O: 1 }]], ok: [1, 5, 3, 4] },
  { n: "Óxido de hierro", r: [["Fe", { Fe: 1 }], ["O₂", { O: 2 }]], p: [["Fe₂O₃", { Fe: 2, O: 3 }]], ok: [4, 3, 2] },
];
export function Balanceo({ compact }) {
  const [k, setK] = useState(0);
  const rx = RX[k];
  const [co, setCo] = useState(rx.ok.map(() => 1));
  const all = [...rx.r, ...rx.p];
  const count = (side, off) => { const t = {}; side.forEach(([, at], i) => Object.entries(at).forEach(([e, c]) => (t[e] = (t[e] || 0) + c * co[i + off]))); return t; };
  const L_ = count(rx.r, 0), Rr = count(rx.p, rx.r.length);
  const els = [...new Set([...Object.keys(L_), ...Object.keys(Rr)])];
  const balanced = els.every((e) => L_[e] === Rr[e]);
  const change = (i, d) => setCo((c) => c.map((x, j) => (j === i ? Math.max(1, Math.min(9, x + d)) : x)));
  return (
    <SimLayout compact={compact}
      stage={<div style={{ padding: 10 }}>
        <div style={{ display: "flex", flexWrap: "wrap", gap: 10, alignItems: "center", justifyContent: "center", fontFamily: "var(--f-d)", fontSize: 26, fontWeight: 800, color: C }}>
          {all.map(([f], i) => (<span key={i} style={{ display: "inline-flex", alignItems: "center", gap: 6 }}>
            {i === rx.r.length && <span style={{ color: Y, margin: "0 8px" }}>→</span>}
            {i > 0 && i !== rx.r.length && <span>+</span>}
            <span style={{ display: "inline-flex", flexDirection: "column", alignItems: "center" }}><button className="sim-tile" style={{ padding: "0 10px" }} onClick={() => change(i, 1)}>▲</button><b style={{ color: Y, fontSize: 30 }}>{co[i]}</b><button className="sim-tile" style={{ padding: "0 10px" }} onClick={() => change(i, -1)}>▼</button></span>{f}</span>))}
        </div>
        <table style={{ margin: "18px auto 0", color: C, borderCollapse: "collapse", fontFamily: "IBM Plex Mono" }}>
          <thead><tr><th style={{ padding: "4px 14px" }}>Átomo</th><th style={{ padding: "4px 14px" }}>Reactivos</th><th style={{ padding: "4px 14px" }}>Productos</th></tr></thead>
          <tbody>{els.map((e) => <tr key={e} style={{ color: L_[e] === Rr[e] ? G : R }}><td style={{ padding: "4px 14px", textAlign: "center" }}>{e}</td><td style={{ textAlign: "center" }}>{L_[e] || 0}</td><td style={{ textAlign: "center" }}>{Rr[e] || 0}</td></tr>)}</tbody>
        </table>
        <p style={{ textAlign: "center", fontFamily: "var(--f-d)", fontWeight: 900, fontSize: 22, color: balanced ? G : R }}>{balanced ? "¡Balanceada! ✓" : "Aún no está balanceada"}</p>
      </div>}
      panel={<><div className="ctl"><label>Reacción</label><select value={k} onChange={(e) => { const v = Number(e.target.value); setK(v); setCo(RX[v].ok.map(() => 1)); }}>{RX.map((r, i) => <option key={i} value={i}>{r.n}</option>)}</select></div>
        <button className="btn btn-chalk btn-sm" onClick={() => setCo(rx.ok)}>Mostrar solución</button></>}
      note="Ajusta los coeficientes (no los subíndices). Truco: empieza por el elemento que aparece en menos sustancias y deja H y O para el final." />
  );
}

/* ---------- Tiro horizontal y caída libre ---------- */
export function Proyectil({ compact }) {
  const [h, setH] = useState(45), [v, setV] = useState(10), [t, setT] = useState(0), [run, setRun] = useState(false);
  const tf = Math.sqrt(2 * h / 10), xf = v * tf;
  useEffect(() => { if (!run) return; let raf, t0 = performance.now(); const loop = (now) => { const tt = Math.min(tf, (now - t0) / 1000); setT(tt); if (tt < tf) raf = requestAnimationFrame(loop); else setRun(false); }; raf = requestAnimationFrame(loop); return () => cancelAnimationFrame(raf); }, [run, tf]);
  const sx = 460 / Math.max(xf, 20), sy = 220 / 80;
  const X = (x) => 40 + x * sx, Yy = (y) => 250 - y * sy;
  const x = v * t, y = h - 5 * t * t;
  return (
    <SimLayout compact={compact}
      stage={<svg viewBox="0 0 520 280">
        <rect x="0" y={Yy(h)} width="40" height={250 - Yy(h)} fill="#3a4a42" /><line x1="0" y1="250" x2="520" y2="250" stroke={C} strokeWidth="2" />
        <path d={Array.from({ length: 31 }, (_, i) => { const tt = (tf * i) / 30; return `${i ? "L" : "M"}${X(v * tt)} ${Yy(h - 5 * tt * tt)}`; }).join(" ")} fill="none" stroke="rgba(242,183,5,.4)" strokeDasharray="5 5" strokeWidth="2" />
        <circle cx={X(0)} cy={Yy(h - 5 * t * t)} r="8" fill={B} opacity=".75" />
        <circle cx={X(x)} cy={Yy(y)} r="11" fill={Y} />
        <text x={X(xf)} y="270" fill={G} fontSize="13" textAnchor="middle">{n2(xf)} m</text>
        <text x="50" y="24" fill={C} fontSize="13">Azul: caída libre · Amarilla: tiro horizontal — ¡llegan al mismo tiempo!</text>
      </svg>}
      panel={<><Slider label="Altura" value={h} min={5} max={80} step={5} onChange={(x) => { setH(x); setT(0); }} unit=" m" />
        <Slider label="Velocidad horizontal" value={v} min={0} max={30} onChange={(x) => { setV(x); setT(0); }} unit=" m/s" />
        <button className="btn btn-pencil" onClick={() => { setT(0); setRun(true); }}>▶ Lanzar</button>
        <Readout items={[["Tiempo de caída", `${n2(tf)} s`], ["Alcance", `${n2(xf)} m`], ["v al llegar", `${n2(Math.hypot(v, 10 * tf))} m/s`]]} /></>}
      note="El tiempo de caída solo depende de la altura (t = √(2h/g)). La velocidad horizontal no cambia: es un MRU." />
  );
}
