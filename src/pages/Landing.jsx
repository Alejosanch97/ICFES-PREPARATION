import { Link } from "react-router-dom";
import { Presentation, Sparkles, FlaskConical, Gamepad2, Library, Layers, Timer, PencilLine, ArrowRight } from "lucide-react";
import { Brand } from "../components/ui";
import { AREAS } from "../data/areas";
import { useStore } from "../store";
import { TOPICS } from "../data/topics";
import { TIPS } from "../data/tips";
import { SIMS } from "../sims";

const FEATS = [
  [Presentation, "#2b59c3", "Presentaciones por tema", `${TOPICS.length} temas con idea clave, truco, ejemplo resuelto paso a paso, trampas y preguntas tipo ICFES para proyectar.`],
  [Sparkles, "#6b4fbb", "Trucoteca", `${TIPS.length} mnemotecnias, atajos y estrategias de descarte: «Coca con Hielo», «Pájaros Volando», «P de Podio»…`],
  [FlaskConical, "#17866b", "Laboratorio", `${SIMS.length} simulaciones: gases, circuitos, círculo unitario, Punnett, conectores, mecanismos de participación…`],
  [Gamepad2, "#c93b3b", "Juegos para el salón", "¿Quién quiere ser 500?, Tablero, Ruleta y Duelo relámpago, con preguntas que TÚ eliges."],
  [Library, "#b8741a", "+2.000 preguntas", "≈ 400 por prueba, sin repetidas, alineadas a competencias del Icfes, con explicación y tip en cada una."],
  [Layers, "#1f2328", "Colecciones", "Arma sets ordenados para tu clase y úsalos en juegos y simulacros."],
  [PencilLine, "#2b59c3", "Carga rápida", "Pega preguntas desde Excel o con un formato simple: llegan a tu Google Sheet."],
  [Timer, "#17866b", "Simulacros", "Con cronómetro, hoja de respuestas y resultados por competencia."],
];

const SHEET = [["1", 2], ["2", 0], ["3", 3], ["4", 1], ["5", 2], ["6", 0], ["7", 3]];

export function Landing() {
  const { session } = useStore();
  return (
    <div className="land">
      <nav className="land-nav">
        <Brand />
        <Link className="btn btn-ink" to={session ? "/app" : "/login"}>{session ? "Ir al panel" : "Entrar"} <ArrowRight size={16} /></Link>
      </nav>
      <section className="land-hero">
        <div>
          <span className="kicker">Taller para profes · Saber 11</span>
          <h1>Que el ICFES se prepare <span className="hl">jugando</span>, rumbo al <em>500</em>.</h1>
          <p>Todo lo que un profe necesita para explicar de nuevo cada tema de las cinco pruebas de forma práctica: presentaciones, trucos memorables, simulaciones, juegos y un banco gigante de preguntas tipo ICFES.</p>
          <div className="row">
            <Link className="btn btn-pencil btn-lg" to={session ? "/app" : "/login"}>Empezar ahora <ArrowRight size={18} /></Link>
            <a className="btn btn-ghost btn-lg" href="#que">Ver qué trae</a>
          </div>
          <div className="land-stats">
            <div><b>+2.000</b><span>preguntas con tip</span></div>
            <div><b>{TOPICS.length}</b><span>temas presentables</span></div>
            <div><b>{TIPS.length}</b><span>trucos</span></div>
            <div><b>{SIMS.length}</b><span>simulaciones</span></div>
            <div><b>4</b><span>juegos de salón</span></div>
          </div>
        </div>
        <div style={{ position: "relative" }}>
          <div className="sheet">
            {SHEET.map(([n, k], i) => (
              <div className="sheet-row" key={n}><span>{n}</span>{"ABCD".split("").map((L, j) => <span key={L} className={`bub ${j === k ? "on" : ""}`} style={{ "--d": `${0.3 + i * 0.25}s` }}>{L}</span>)}</div>
            ))}
            <div className="row between" style={{ marginTop: 14 }}>
              {AREAS.map((a) => <span key={a.id} className="pill" style={{ "--pc": a.color }}>{a.corto}</span>)}
            </div>
          </div>
          <svg className="pencil-deco" viewBox="0 0 300 40" aria-hidden>
            <polygon points="0,20 40,4 40,36" fill="#f4d9b0" /><polygon points="0,20 14,14.4 14,25.6" fill="#1f2328" />
            <rect x="40" y="4" width="200" height="32" fill="#f2b705" /><rect x="40" y="4" width="200" height="10" fill="#f7c93a" /><rect x="40" y="26" width="200" height="10" fill="#d29c00" />
            <rect x="240" y="4" width="22" height="32" fill="#b9b9b9" /><rect x="262" y="4" width="34" height="32" rx="6" fill="#f4b4ab" />
            <text x="120" y="25" fontFamily="Archivo" fontWeight="900" fontSize="12" fill="#1f2328">N.º 2 · SABER 11</text>
          </svg>
        </div>
      </section>

      <section className="land-sec" id="que">
        <h2>Una caja de herramientas completa</h2>
        <div className="grid g4">{FEATS.map(([I, c, t, d]) => <div className="feat" key={t} style={{ "--fc": c }}><div className="ico"><I size={22} /></div><h3>{t}</h3><p>{d}</p></div>)}</div>
      </section>

      <section className="land-board">
        <h2>Las cinco pruebas, como las describe el Icfes</h2>
        <div className="grid g3" style={{ position: "relative", zIndex: 1 }}>
          {AREAS.map((a) => (
            <div key={a.id} style={{ borderLeft: `6px solid ${a.color}`, paddingLeft: 14 }}>
              <h3 style={{ color: "#f2b705", fontSize: "1.2rem" }}>{a.nombre} · {a.preguntas} preguntas</h3>
              <p style={{ color: "rgba(243,240,230,.8)", margin: "6px 0" }}>{a.lema}</p>
              <p style={{ color: "rgba(243,240,230,.6)", margin: 0, fontSize: ".86rem" }}>{a.competencias.length > 3 ? "7 partes, de Pre A1 a B1" : a.competencias.map((c) => `${c.nombre} (${c.pct} %)`).join(" · ")}</p>
            </div>
          ))}
          <div style={{ borderLeft: "6px solid #f2b705", paddingLeft: 14 }}>
            <h3 style={{ color: "#f2b705", fontSize: "1.2rem" }}>Puntaje global (0–500)</h3>
            <p style={{ color: "rgba(243,240,230,.8)", margin: "6px 0" }}>((3·LC + 3·M + 3·SC + 3·CN + Inglés) ÷ 13) × 5</p>
            <p style={{ color: "rgba(243,240,230,.6)", margin: 0, fontSize: ".86rem" }}>Dos sesiones de 4 h 30 min cada una.</p>
          </div>
        </div>
      </section>
      <footer className="land-foot">Quinientos · Taller Saber 11 — hecho para que los profes enseñen distinto. Preguntas originales inspiradas en los marcos de referencia públicos del Icfes.</footer>
    </div>
  );
}
