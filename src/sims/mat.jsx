import { useMemo, useState, useEffect, useRef } from "react";
import { Slider, Readout, Seg, n2, money, SimLayout } from "./kit";

const Y = "#f2b705", C = "#f3f0e6", R = "#ef6a5f", G = "#4cc38a", B = "#7aa2ff", GR = "rgba(255,255,255,.12)";

/* ---------- Regla de tres visual ---------- */
export function Regla3({ compact }) {
  const [mode, setMode] = useState("directa");
  const [a, setA] = useState(4), [b, setB] = useState(12), [c, setC] = useState(6);
  const x = mode === "directa" ? (b * c) / a : (a * b) / c;
  const labels = mode === "directa" ? ["cuadernos", "miles de $"] : ["obreros", "días"];
  const max = Math.max(b, x) * 1.1;
  const bar = (v, col, y, lbl) => (<g><rect x="110" y={y} width={(v / max) * 360} height="26" rx="6" fill={col} /><text x="104" y={y + 18} fill={C} fontSize="13" textAnchor="end">{lbl}</text><text x={116 + (v / max) * 360} y={y + 18} fill={C} fontSize="13" fontWeight="700">{n2(v)}</text></g>);
  return (
    <SimLayout compact={compact}
      stage={<svg viewBox="0 0 520 260">
        <text x="20" y="28" fill={Y} fontSize="15" fontWeight="800">{mode === "directa" ? "Más con más → cruza y divide" : "Más con menos → multiplica en línea"}</text>
        {bar(a, B, 50, `${labels[0]} A`)}{bar(b, B, 84, `${labels[1]} A`)}{bar(c, Y, 140, `${labels[0]} B`)}{bar(x, G, 174, `${labels[1]} B = ?`)}
        <text x="260" y="238" fill={C} fontSize="16" textAnchor="middle" fontFamily="IBM Plex Mono">{mode === "directa" ? `x = (${b} × ${c}) ÷ ${a} = ${n2(x)}` : `x = (${a} × ${b}) ÷ ${c} = ${n2(x)}`}</text>
      </svg>}
      panel={<><Seg value={mode} onChange={setMode} options={[["directa", "Directa"], ["inversa", "Inversa"]]} />
        <Slider label={`${labels[0]} (situación A)`} value={a} min={1} max={20} onChange={setA} />
        <Slider label={`${labels[1]} (situación A)`} value={b} min={1} max={40} onChange={setB} />
        <Slider label={`${labels[0]} (situación B)`} value={c} min={1} max={20} onChange={setC} />
        <Readout items={[["Constante", mode === "directa" ? `${n2(b / a)} por unidad` : `${a * b} (producto)`], ["Resultado", n2(x)]]} /></>}
      note={mode === "directa" ? "Directa: el COCIENTE se mantiene. Si duplicas una, la otra se duplica." : "Inversa: el PRODUCTO se mantiene. Más obreros → menos días."} />
  );
}

/* ---------- Porcentajes encadenados ---------- */
export function Porcentajes({ compact }) {
  const [p, setP] = useState(500000);
  const [ch, setCh] = useState([20, -10, -15]);
  const set = (i, v) => setCh((c) => c.map((x, j) => (j === i ? v : x)));
  const steps = ch.reduce((acc, r) => [...acc, acc[acc.length - 1] * (1 + r / 100)], [p]);
  const real = steps[steps.length - 1], naive = p * (1 + ch.reduce((s, x) => s + x, 0) / 100);
  const max = Math.max(...steps, naive) * 1.1;
  return (
    <SimLayout compact={compact}
      stage={<svg viewBox="0 0 520 260">
        {steps.map((v, i) => { const h = (v / max) * 180; return (<g key={i}><rect x={30 + i * 100} y={210 - h} width="70" height={h} rx="6" fill={i === steps.length - 1 ? G : B} />
          <text x={65 + i * 100} y={202 - h} fill={C} fontSize="11.5" textAnchor="middle" fontFamily="IBM Plex Mono">{money(v)}</text>
          <text x={65 + i * 100} y="232" fill={Y} fontSize="13" textAnchor="middle" fontWeight="800">{i === 0 ? "inicio" : `${ch[i - 1] > 0 ? "+" : ""}${ch[i - 1]} %`}</text></g>); })}
        <rect x="430" y={210 - (naive / max) * 180} width="70" height={(naive / max) * 180} rx="6" fill="none" stroke={R} strokeWidth="2.5" strokeDasharray="6 4" />
        <text x="465" y="232" fill={R} fontSize="12" textAnchor="middle" fontWeight="800">sumando %</text>
        <text x="465" y={202 - (naive / max) * 180} fill={R} fontSize="11.5" textAnchor="middle" fontFamily="IBM Plex Mono">{money(naive)}</text>
      </svg>}
      panel={<><Slider label="Precio inicial" value={p} min={50000} max={2000000} step={10000} onChange={setP} fmt={money} />
        {ch.map((v, i) => <Slider key={i} label={`Cambio ${i + 1}`} value={v} min={-50} max={50} onChange={(x) => set(i, x)} unit=" %" />)}
        <Readout items={[["Factor total", n2(real / p, 4)], ["Cambio real", `${n2((real / p - 1) * 100)} %`], ["Si sumas (error)", `${ch.reduce((s, x) => s + x, 0)} %`]]} /></>}
      note="Los cambios porcentuales se MULTIPLICAN. La barra roja punteada muestra el error de sumar porcentajes." />
  );
}

/* ---------- Círculo unitario / triángulo ---------- */
export function Unitario({ compact }) {
  const [deg, setDeg] = useState(30);
  const r = deg * Math.PI / 180, cx = 150, cy = 150, R0 = 110;
  const x = Math.cos(r), y = Math.sin(r);
  const px = cx + R0 * x, py = cy - R0 * y;
  const notable = { 0: ["0", "1", "0"], 30: ["1/2", "√3/2", "√3/3"], 45: ["√2/2", "√2/2", "1"], 60: ["√3/2", "1/2", "√3"], 90: ["1", "0", "∄"] }[deg];
  return (
    <SimLayout compact={compact}
      stage={<svg viewBox="0 0 520 300">
        <line x1="20" y1={cy} x2="290" y2={cy} stroke={GR} /><line x1={cx} y1="20" x2={cx} y2="285" stroke={GR} />
        <circle cx={cx} cy={cy} r={R0} fill="none" stroke="rgba(255,255,255,.3)" strokeWidth="2" />
        <polygon points={`${cx},${cy} ${px},${cy} ${px},${py}`} fill="rgba(242,183,5,.12)" />
        <line x1={cx} y1={cy} x2={px} y2={py} stroke={G} strokeWidth="3.5" />
        <line x1={px} y1={cy} x2={px} y2={py} stroke={R} strokeWidth="3.5" />
        <line x1={cx} y1={cy} x2={px} y2={cy} stroke={B} strokeWidth="3.5" />
        <circle cx={px} cy={py} r="7" fill={Y} />
        <path d={`M ${cx + 28} ${cy} A 28 28 0 0 0 ${cx + 28 * Math.cos(r)} ${cy - 28 * Math.sin(r)}`} fill="none" stroke={Y} strokeWidth="2.5" />
        <text x={cx + 36} y={cy - 8} fill={Y} fontSize="13">{deg}°</text>
        <text x="330" y="50" fill={R} fontSize="18" fontWeight="800">sen θ = CO/HI = {n2(y, 3)}</text>
        <text x="330" y="84" fill={B} fontSize="18" fontWeight="800">cos θ = CA/HI = {n2(x, 3)}</text>
        <text x="330" y="118" fill={Y} fontSize="18" fontWeight="800">tan θ = CO/CA = {Math.abs(x) < 1e-6 ? "∄" : n2(y / x, 3)}</text>
        <text x="330" y="160" fill={C} fontSize="14">sen² + cos² = {n2(x * x + y * y, 3)}</text>
        {notable && <text x="330" y="200" fill={G} fontSize="14">Valor exacto: sen {notable[0]} · cos {notable[1]}</text>}
        <text x="330" y="250" fill={C} fontSize="13" opacity=".7">«Coca con Hielo, Cola con Hielo, Coca-Cola»</text>
      </svg>}
      panel={<><Slider label="Ángulo θ" value={deg} min={0} max={90} onChange={setDeg} unit="°" />
        <div className="sim-tiles">{[0, 30, 45, 60, 90].map((a) => <button key={a} className={`sim-tile ${deg === a ? "on" : ""}`} onClick={() => setDeg(a)}>{a}°</button>)}</div>
        <Readout items={[["Opuesto (rojo)", n2(y, 3)], ["Adyacente (azul)", n2(x, 3)], ["Hipotenusa (verde)", "1"]]} /></>}
      note="Con hipotenusa 1, el cateto opuesto ES el seno y el adyacente ES el coseno. Prueba los ángulos notables." />
  );
}

/* ---------- Graficador de funciones ---------- */
export function Funciones({ compact }) {
  const [tipo, setTipo] = useState("lineal");
  const [a, setA] = useState(1), [b, setB] = useState(0), [c, setC] = useState(0);
  const f = (x) => tipo === "lineal" ? a * x + b : tipo === "cuadratica" ? a * x * x + b * x + c : c + a * Math.pow(b <= 0 ? 1.0001 : b, x);
  const W = 500, H = 300, sc = 25, ox = W / 2, oy = H / 2;
  const pts = [];
  for (let px = 0; px <= W; px += 3) { const x = (px - ox) / sc, y = f(x); if (Math.abs(y) < 40) pts.push(`${px},${oy - y * sc}`); }
  const vx = tipo === "cuadratica" && a !== 0 ? -b / (2 * a) : null;
  return (
    <SimLayout compact={compact}
      stage={<svg viewBox={`0 0 ${W} ${H}`}>
        {Array.from({ length: 21 }, (_, i) => <line key={"v" + i} x1={i * sc} y1="0" x2={i * sc} y2={H} stroke={GR} />)}
        {Array.from({ length: 13 }, (_, i) => <line key={"h" + i} x1="0" y1={i * sc} x2={W} y2={i * sc} stroke={GR} />)}
        <line x1="0" y1={oy} x2={W} y2={oy} stroke="rgba(255,255,255,.5)" /><line x1={ox} y1="0" x2={ox} y2={H} stroke="rgba(255,255,255,.5)" />
        <polyline points={pts.join(" ")} fill="none" stroke={Y} strokeWidth="3.5" />
        {vx != null && Math.abs(f(vx)) < 12 && <circle cx={ox + vx * sc} cy={oy - f(vx) * sc} r="6" fill={R} />}
        <circle cx={ox} cy={oy - f(0) * sc} r="5" fill={G} />
        <text x="10" y="20" fill={C} fontSize="15" fontFamily="IBM Plex Mono">{tipo === "lineal" ? `y = ${a}x ${b >= 0 ? "+" : "−"} ${Math.abs(b)}` : tipo === "cuadratica" ? `y = ${a}x² ${b >= 0 ? "+" : "−"} ${Math.abs(b)}x ${c >= 0 ? "+" : "−"} ${Math.abs(c)}` : `y = ${a}·${b}ˣ ${c >= 0 ? "+" : "−"} ${Math.abs(c)}`}</text>
      </svg>}
      panel={<><Seg value={tipo} onChange={(t) => { setTipo(t); setA(1); setB(t === "exponencial" ? 2 : 0); setC(0); }} options={[["lineal", "Lineal"], ["cuadratica", "Cuadrática"], ["exponencial", "Exponencial"]]} />
        <Slider label={tipo === "lineal" ? "m (pendiente)" : "a"} value={a} min={-4} max={4} step={0.5} onChange={setA} />
        <Slider label={tipo === "lineal" ? "b (corte con y)" : tipo === "exponencial" ? "base" : "b"} value={b} min={tipo === "exponencial" ? 0.5 : -6} max={tipo === "exponencial" ? 3 : 6} step={0.5} onChange={setB} />
        {tipo !== "lineal" && <Slider label="c (desplazamiento)" value={c} min={-5} max={5} step={0.5} onChange={setC} />}
        <Readout items={[["Corte con y", n2(f(0))], ...(vx != null ? [["Vértice", `(${n2(vx)}, ${n2(f(vx))})`]] : []), ...(tipo === "lineal" ? [["Corte con x", a ? n2(-b / a) : "—"]] : [])]} /></>}
      note={tipo === "lineal" ? "m > 0 sube, m < 0 baja. b es el valor inicial (cargo fijo)." : tipo === "cuadratica" ? "a > 0 abre arriba (☺ mínimo), a < 0 abre abajo (☹ máximo). Vértice en x = −b/2a." : "Base > 1 crece; entre 0 y 1 decrece. Multiplica siempre por lo mismo."} />
  );
}

/* ---------- Laboratorio de probabilidad (dados) ---------- */
export function Probabilidad({ compact }) {
  const [counts, setCounts] = useState(Array(13).fill(0));
  const [n, setN] = useState(0);
  const [target, setTarget] = useState(7);
  const roll = (k) => { const c = counts.slice(); for (let i = 0; i < k; i++) c[1 + Math.ceil(Math.random() * 6) + Math.ceil(Math.random() * 6) - 1]++; setCounts(c); setN(n + k); };
  const theo = (s) => (6 - Math.abs(7 - s)) / 36;
  const max = Math.max(...counts.slice(2).map((v) => v / Math.max(n, 1)), .18);
  return (
    <SimLayout compact={compact}
      stage={<svg viewBox="0 0 520 280">
        {Array.from({ length: 11 }, (_, i) => i + 2).map((s, i) => { const fr = n ? counts[s] / n : 0, h = (fr / max) * 200, ht = (theo(s) / max) * 200; return (
          <g key={s} onClick={() => setTarget(s)} style={{ cursor: "pointer" }}>
            <rect x={20 + i * 45} y={230 - h} width="34" height={h} rx="4" fill={s === target ? Y : B} />
            <line x1={18 + i * 45} x2={56 + i * 45} y1={230 - ht} y2={230 - ht} stroke={R} strokeWidth="3" />
            <text x={37 + i * 45} y="250" fill={C} fontSize="13" textAnchor="middle" fontWeight="700">{s}</text>
            <text x={37 + i * 45} y="268" fill="rgba(255,255,255,.5)" fontSize="10" textAnchor="middle">{6 - Math.abs(7 - s)}/36</text></g>); })}
        <text x="20" y="22" fill={C} fontSize="13">Barras: frecuencia simulada · línea roja: probabilidad teórica</text>
      </svg>}
      panel={<><div className="row"><button className="btn btn-pencil btn-sm" onClick={() => roll(1)}>Lanzar 1</button><button className="btn btn-pencil btn-sm" onClick={() => roll(10)}>×10</button><button className="btn btn-pencil btn-sm" onClick={() => roll(500)}>×500</button><button className="btn btn-chalk btn-sm" onClick={() => { setCounts(Array(13).fill(0)); setN(0); }}>Reiniciar</button></div>
        <Readout items={[["Lanzamientos", n], [`P teórica (${target})`, `${6 - Math.abs(7 - target)}/36`], [`Frecuencia (${target})`, n ? n2(counts[target] / n, 3) : "—"]]} /></>}
      note="Con pocos lanzamientos los resultados varían; con muchos se acercan a la teoría (ley de los grandes números). Toca una barra para elegir la suma." />
  );
}

/* ---------- Media vs mediana ---------- */
export function Mediana({ compact }) {
  const [data, setData] = useState([2, 3, 3, 4, 5, 6, 7]);
  const svg = useRef(null);
  const drag = useRef(null);
  const sorted = [...data].sort((a, b) => a - b), n = data.length;
  const med = n % 2 ? sorted[(n - 1) / 2] : (sorted[n / 2 - 1] + sorted[n / 2]) / 2;
  const mean = data.reduce((s, x) => s + x, 0) / n;
  const freq = {}; data.forEach((v) => (freq[v] = (freq[v] || 0) + 1)); const mf = Math.max(...Object.values(freq)); const moda = Object.keys(freq).filter((k) => freq[k] === mf && mf > 1);
  const X = (v) => 30 + v * 23;
  const onMove = (e) => { if (drag.current == null) return; const r = svg.current.getBoundingClientRect(); const px = ((e.clientX - r.left) / r.width) * 520; const v = Math.max(0, Math.min(20, Math.round((px - 30) / 23))); setData((d) => d.map((x, i) => (i === drag.current ? v : x))); };
  const stack = {};
  return (
    <SimLayout compact={compact}
      stage={<svg viewBox="0 0 520 240" ref={svg} onPointerMove={onMove} onPointerUp={() => (drag.current = null)} onPointerLeave={() => (drag.current = null)} style={{ touchAction: "none" }}>
        <line x1="30" y1="170" x2="490" y2="170" stroke={C} strokeWidth="2" />
        {Array.from({ length: 21 }, (_, i) => <g key={i}><line x1={X(i)} y1="165" x2={X(i)} y2="175" stroke={C} /><text x={X(i)} y="192" fill="rgba(255,255,255,.6)" fontSize="10" textAnchor="middle">{i}</text></g>)}
        {data.map((v, i) => { stack[v] = (stack[v] || 0) + 1; return <circle key={i} cx={X(v)} cy={170 - 16 * stack[v]} r="10" fill={Y} stroke="#1d2b26" strokeWidth="2" style={{ cursor: "grab" }} onPointerDown={() => (drag.current = i)} />; })}
        <line x1={X(mean)} y1="40" x2={X(mean)} y2="170" stroke={R} strokeWidth="3" /><text x={X(mean)} y="34" fill={R} fontSize="13" textAnchor="middle" fontWeight="800">media {n2(mean)}</text>
        <line x1={X(med)} y1="60" x2={X(med)} y2="170" stroke={G} strokeWidth="3" strokeDasharray="6 4" /><text x={X(med)} y="226" fill={G} fontSize="13" textAnchor="middle" fontWeight="800">mediana {n2(med)}</text>
      </svg>}
      panel={<><div className="row"><button className="btn btn-pencil btn-sm" onClick={() => setData((d) => [...d, 19])}>+ dato atípico (19)</button><button className="btn btn-chalk btn-sm" onClick={() => setData((d) => d.length > 2 ? d.slice(0, -1) : d)}>− quitar último</button></div>
        <Readout items={[["Media", n2(mean)], ["Mediana", n2(med)], ["Moda", moda.length ? moda.join(", ") : "—"], ["Rango", sorted[n - 1] - sorted[0]]]} />
        <p className="small chalk">Ordenados: {sorted.join(", ")}</p></>}
      note="Arrastra los puntos. Agrega un dato atípico: la media (roja) se mueve mucho; la mediana (verde) casi no." />
  );
}

/* ---------- Diagrama de Venn ---------- */
export function Venn({ compact }) {
  const [T, setT] = useState(40), [A, setA] = useState(22), [Bv, setB] = useState(15), [AB, setAB] = useState(6);
  const ab = Math.min(AB, A, Bv); const onlyA = A - ab, onlyB = Bv - ab, none = T - (A + Bv - ab);
  return (
    <SimLayout compact={compact}
      stage={<svg viewBox="0 0 520 280">
        <rect x="20" y="20" width="480" height="240" rx="14" fill="none" stroke="rgba(255,255,255,.3)" /><text x="34" y="44" fill={C} fontSize="13">Total U = {T}</text>
        <circle cx="210" cy="145" r="90" fill="rgba(122,162,255,.25)" stroke={B} strokeWidth="2.5" /><circle cx="310" cy="145" r="90" fill="rgba(242,183,5,.22)" stroke={Y} strokeWidth="2.5" />
        <text x="165" y="150" fill={C} fontSize="26" fontWeight="800" textAnchor="middle">{onlyA}</text><text x="260" y="150" fill={C} fontSize="26" fontWeight="800" textAnchor="middle">{ab}</text><text x="355" y="150" fill={C} fontSize="26" fontWeight="800" textAnchor="middle">{onlyB}</text>
        <text x="170" y="80" fill={B} fontSize="14" fontWeight="800">A</text><text x="345" y="80" fill={Y} fontSize="14" fontWeight="800">B</text>
        <text x="460" y="245" fill={none < 0 ? R : G} fontSize="20" fontWeight="800" textAnchor="end">ninguno: {none}</text>
      </svg>}
      panel={<><Slider label="Total" value={T} min={10} max={80} onChange={setT} /><Slider label="|A|" value={A} min={0} max={60} onChange={setA} /><Slider label="|B|" value={Bv} min={0} max={60} onChange={setB} /><Slider label="|A ∩ B|" value={AB} min={0} max={40} onChange={setAB} />
        <Readout items={[["|A ∪ B|", A + Bv - ab], ["Solo A", onlyA], ["Solo B", onlyB]]} /></>}
      note={none < 0 ? "⚠️ Imposible: la unión supera al total. Revisa los datos." : "|A ∪ B| = |A| + |B| − |A ∩ B|. Llena siempre primero el centro."} />
  );
}
