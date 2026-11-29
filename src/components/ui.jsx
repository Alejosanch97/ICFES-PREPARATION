import { useEffect } from "react";
import { X, Check, AlertTriangle } from "lucide-react";
import { areaOf } from "../data/areas";
import { useStore } from "../store";

/* Logo: "500" donde los ceros son burbujas de la hoja de respuestas */
export function Logo({ size = 40, light = false }) {
  return (
    <svg className="logo500" width={size * 1.9} height={size} viewBox="0 0 76 40" aria-hidden>
      <rect x="0" y="0" width="76" height="40" rx="11" fill={light ? "#f3f0e6" : "#1f2328"} />
      <text x="7" y="30" fontFamily="Archivo, Arial Black, sans-serif" fontWeight="900" fontSize="27" fill="#f2b705">5</text>
      <circle cx="38" cy="20" r="10" fill="none" stroke={light ? "#1f2328" : "#f3f0e6"} strokeWidth="3" />
      <circle cx="61" cy="20" r="10" fill="#c93b3b" />
      <circle cx="61" cy="20" r="4" fill={light ? "#f3f0e6" : "#1f2328"} opacity=".25" />
    </svg>
  );
}
export function Brand({ light, size = 34 }) {
  return (
    <span className={`brand ${light ? "light" : ""}`}>
      <Logo size={size} light={light} />
      <span className="brand-txt"><b>Quinientos</b><small>Taller Saber 11</small></span>
    </span>
  );
}

export function Scribble({ color = "#f2b705" }) {
  return (
    <svg viewBox="0 0 200 14" preserveAspectRatio="none" aria-hidden>
      <path d="M2 9 C 40 2, 70 13, 110 6 S 180 4, 198 8" fill="none" stroke={color} strokeWidth="5" strokeLinecap="round" />
    </svg>
  );
}

export function PageHead({ kicker, title, sub, children, color }) {
  return (
    <header className="page-head">
      <div>
        {kicker && <span className="kicker">{kicker}</span>}
        <h1><span className="scribble">{title}<Scribble color={color || "#f2b705"} /></span></h1>
        {sub && <p>{sub}</p>}
      </div>
      {children && <div className="row">{children}</div>}
    </header>
  );
}

export function Modal({ open, onClose, children, wide, title }) {
  useEffect(() => {
    if (!open) return;
    const k = (e) => e.key === "Escape" && onClose?.();
    window.addEventListener("keydown", k);
    document.body.style.overflow = "hidden";
    return () => { window.removeEventListener("keydown", k); document.body.style.overflow = ""; };
  }, [open, onClose]);
  if (!open) return null;
  return (
    <div className="modal-bg" onMouseDown={(e) => e.target === e.currentTarget && onClose?.()}>
      <div className={`modal ${wide ? "wide" : ""}`}>
        {title && <h3 className="modal-title">{title}</h3>}
        <button className="modal-x" onClick={onClose} aria-label="Cerrar"><X size={22} /></button>
        {children}
      </div>
    </div>
  );
}

export const Pill = ({ children, color }) => <span className="pill" style={color ? { "--pc": color } : undefined}>{children}</span>;
export const AreaPill = ({ area }) => { const a = areaOf(area); return <Pill color={a.color}>{a.corto}</Pill>; };
export const Lvl = ({ n }) => <span className="lvl" title={["", "Básico", "Medio", "Avanzado"][n]}>{[1, 2, 3].map((i) => <i key={i} className={i <= n ? "on" : ""} />)}</span>;
export const LEVEL = { 1: "Básico", 2: "Medio", 3: "Avanzado" };

export function Toast() {
  const { toast } = useStore();
  if (!toast) return null;
  return <div className={`toast ${toast.kind === "bad" ? "bad" : ""}`} key={toast.t}>{toast.kind === "bad" ? <AlertTriangle size={18} /> : <Check size={18} />}{toast.msg}</div>;
}

/* efectos de sonido sin archivos */
let AC;
export function beep(kind = "ok") {
  try {
    AC = AC || new (window.AudioContext || window.webkitAudioContext)();
    const seq = { ok: [[523, 0], [659, .09], [784, .18]], bad: [[220, 0], [170, .16]], tick: [[880, 0]], win: [[523, 0], [659, .12], [784, .24], [1046, .36]], spin: [[440, 0]], buzz: [[300, 0], [300, .08]] }[kind] || [[440, 0]];
    seq.forEach(([f, t]) => {
      const o = AC.createOscillator(), g = AC.createGain();
      o.type = kind === "bad" || kind === "buzz" ? "sawtooth" : "triangle"; o.frequency.value = f;
      g.gain.setValueAtTime(.0001, AC.currentTime + t); g.gain.exponentialRampToValueAtTime(.12, AC.currentTime + t + .02); g.gain.exponentialRampToValueAtTime(.0001, AC.currentTime + t + .2);
      o.connect(g); g.connect(AC.destination); o.start(AC.currentTime + t); o.stop(AC.currentTime + t + .25);
    });
  } catch { /* sin audio */ }
}

export function confetti() {
  const cv = document.createElement("canvas");
  Object.assign(cv.style, { position: "fixed", inset: 0, width: "100vw", height: "100vh", pointerEvents: "none", zIndex: 9999 });
  document.body.appendChild(cv);
  const ctx = cv.getContext("2d"); cv.width = innerWidth; cv.height = innerHeight;
  const cols = ["#f2b705", "#c93b3b", "#2b59c3", "#17866b", "#6b4fbb", "#f3f0e6"];
  const P = Array.from({ length: 180 }, () => ({ x: innerWidth / 2, y: innerHeight * .35, vx: (Math.random() - .5) * 17, vy: -Math.random() * 16 - 4, r: Math.random() * 7 + 4, c: cols[Math.floor(Math.random() * 6)], a: Math.random() * 6, circ: Math.random() < .4 }));
  let t = 0;
  const loop = () => {
    ctx.clearRect(0, 0, cv.width, cv.height);
    P.forEach((p) => { p.vy += .4; p.x += p.vx; p.y += p.vy; p.a += .2; ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.a); ctx.fillStyle = p.c;
      if (p.circ) { ctx.beginPath(); ctx.arc(0, 0, p.r / 2, 0, 7); ctx.fill(); } else ctx.fillRect(-p.r / 2, -p.r / 4, p.r, p.r / 2); ctx.restore(); });
    if (++t < 170) requestAnimationFrame(loop); else cv.remove();
  };
  loop();
}

export const L = "ABCD";
