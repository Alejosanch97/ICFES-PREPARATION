import { useState } from "react";
import { Link } from "react-router-dom";
import { ArrowLeft, Users, Phone, Lightbulb, Flag, RotateCcw } from "lucide-react";
import { useBank, shuffle } from "../data/bank";
import { AREAS, ALL_AREAS } from "../data/areas";
import { useStore } from "../store";
import { useSourceList, isOrdered } from "../components/Picker";
import { GameIntro, BigQuestion, useInitialSource } from "./common";
import { beep, confetti, L } from "../components/ui";

const PUNTOS = [10, 20, 30, 50, 75, 100, 130, 160, 200, 250, 300, 350, 400, 450, 500];
const PROFES = ["la profe de Matemáticas", "el profe de Química", "la coordinadora", "el profe de Sociales", "la profe de Inglés", "el rector", "la profe de Lectura"];

function ladderOf(list, ordered) {
  if (ordered) return list.slice(0, 15);
  const s = shuffle(list), used = new Set();
  const take = (lv, k) => { const out = []; for (const q of s) { if (out.length >= k) break; if (lv.includes(q.n) && !used.has(q.id)) { used.add(q.id); out.push(q); } } return out; };
  let l = [...take([1], 5), ...take([2, 1], 5), ...take([3, 2], 5)];
  for (const q of s) { if (l.length >= 15) break; if (!used.has(q.id)) { used.add(q.id); l.push(q); } }
  return l;
}

export function Millionaire() {
  const bank = useBank(ALL_AREAS.map((a) => a.id));
  const { saveScore } = useStore();
  const [src, setSrc] = useInitialSource();
  const [player, setPlayer] = useState("");
  const list = useSourceList(src, bank);
  const [g, setG] = useState(null);
  const start = () => { const qs = ladderOf(list, isOrdered(src)); setG({ qs, prizes: PUNTOS.slice(PUNTOS.length - qs.length), safe: qs.length >= 10 ? [4, 9] : [Math.floor(qs.length / 2) - 1], lvl: 0, pick: null, lock: false, reveal: false, over: null, hidden: [], poll: null, phone: null, tip: false, used: {}, struck: [] }); beep("ok"); };

  if (!g) return (
    <GameIntro kicker="Juego individual o por equipos" title="¿Quién quiere ser" em="500?" src={src} setSrc={setSrc} min={5} recommended={15} canStart={list.length >= 5} onStart={start}
      rules={["15 preguntas que suben de nivel (o las tuyas, en tu orden).", "Puntos seguros en la 5 y en la 10.", "Comodines: 50:50, pregunta al salón, llama a un profe y ¡el truco!", "Clic derecho en una opción para tacharla y enseñar a descartar."]}>
      <div className="setup-row"><b>Jugador / equipo</b><input className="inp" style={{ maxWidth: 320 }} value={player} onChange={(e) => setPlayer(e.target.value)} placeholder="Ej.: Valentina o 11B" /></div>
    </GameIntro>
  );

  const q = g.qs[g.lvl], last = g.qs.length - 1;
  const set = (p) => setG((x) => ({ ...x, ...p }));
  const save = (pts) => saveScore({ Juego: "Millonario", Area: [...new Set(g.qs.map((x) => x.area))].join(","), Equipo: player || "Jugador", Puntos: pts, Detalle_JSON: JSON.stringify({ alcanzo: g.lvl + 1, total: g.qs.length }) });
  const lockIn = () => {
    if (g.pick == null || g.lock) return;
    set({ lock: true }); beep("tick");
    setTimeout(() => {
      const ok = g.pick === q.k; beep(ok ? "ok" : "bad"); setG((x) => ({ ...x, reveal: true }));
      setTimeout(() => {
        if (ok && g.lvl === last) { confetti(); beep("win"); setG((x) => ({ ...x, over: { won: g.prizes[last], msg: "¡500 PUNTOS! ¡Listo para el ICFES! 🏆" } })); save(g.prizes[last]); }
        else if (ok) setG((x) => ({ ...x, lvl: x.lvl + 1, pick: null, lock: false, reveal: false, hidden: [], poll: null, phone: null, tip: false, struck: [] }));
        else { const s = [...g.safe].reverse().find((s) => s < g.lvl); const won = s != null ? g.prizes[s] : 0; setG((x) => ({ ...x, over: { won, msg: "¡Uy! Respuesta incorrecta." } })); save(won); }
      }, ok ? 1500 : 3200);
    }, 1500);
  };
  const fifty = () => { const wrong = q.o.map((_, i) => i).filter((i) => i !== q.k).sort(() => Math.random() - .5).slice(0, q.o.length === 3 ? 1 : 2); set({ hidden: wrong, used: { ...g.used, fifty: 1 } }); beep("tick"); };
  const ask = () => {
    const acc = [.75, .6, .45][Math.min(2, Math.floor(g.lvl / 5))]; const opts = q.o.map((_, i) => i).filter((i) => !g.hidden.includes(i));
    const poll = q.o.map(() => 0); let rest = 100 - Math.round(acc * 100 * (.8 + Math.random() * .4)); poll[q.k] = 100 - rest;
    opts.filter((i) => i !== q.k).forEach((i, k, arr) => { const v = k === arr.length - 1 ? rest : Math.round(Math.random() * rest); poll[i] = v; rest -= v; });
    set({ poll, used: { ...g.used, ask: 1 } }); beep("tick");
  };
  const phone = () => { const sure = Math.random() < [.9, .75, .6][Math.min(2, Math.floor(g.lvl / 5))]; const opts = q.o.map((_, i) => i).filter((i) => !g.hidden.includes(i)); const guess = sure ? q.k : opts[Math.floor(Math.random() * opts.length)];
    set({ phone: { who: PROFES[Math.floor(Math.random() * PROFES.length)], letter: L[guess], conf: sure ? "Estoy bastante seguro" : "No estoy 100 % seguro, pero creo" }, used: { ...g.used, phone: 1 } }); beep("tick"); };
  const walk = () => { const won = g.lvl > 0 ? g.prizes[g.lvl - 1] : 0; set({ over: { won, msg: "¡Te retiraste con tus puntos!" } }); save(won); };

  return (
    <div className="mil">
      <div className="mil-main stage">
        <div className="stage-top">
          <Link to="/app/juegos" className="stage-btn"><ArrowLeft size={15} /> Salir</Link>
          <div className="lifelines">
            <button disabled={g.used.fifty || g.lock || g.over} onClick={fifty} title="50:50">50:50</button>
            <button disabled={g.used.ask || g.lock || g.over} onClick={ask} title="Pregunta al salón"><Users size={18} /></button>
            <button disabled={g.used.phone || g.lock || g.over} onClick={phone} title="Llama a un profe"><Phone size={18} /></button>
            <button disabled={g.used.tip || g.lock || g.over || !q?.h} onClick={() => set({ tip: true, used: { ...g.used, tip: 1 } })} title="Comodín Trucoteca"><Lightbulb size={18} /></button>
          </div>
          <span className="grow" />
          <button className="stage-btn" disabled={g.lock || g.over} onClick={walk}><Flag size={15} /> Retirarse</button>
        </div>
        <div className="stage-body">
          {g.over ? (
            <div className="over"><h2>{g.over.msg}</h2><p>{player || "Jugador"} se lleva</p><strong>{g.over.won} pts</strong>
              {!g.over.msg.startsWith("¡500") && q && <div className="g-reveal" style={{ maxWidth: 800 }}><b>Respuesta correcta: {L[q.k]}. {q.o[q.k]}</b><br />{q.e}</div>}
              <div className="row mid"><button className="btn btn-pencil btn-lg" onClick={start}><RotateCcw size={18} /> Otra vez</button><button className="btn btn-chalk" onClick={() => setG(null)}>Cambiar preguntas</button></div></div>
          ) : (<>
            {g.poll && <div className="poll">{g.poll.map((v, i) => <div key={i}><small>{v}%</small><span style={{ height: v + "%" }} /><b>{L[i]}</b></div>)}</div>}
            {g.phone && <div className="phone-bubble">📞 <b>{g.phone.who}:</b> «{g.phone.conf} que es la <b>{g.phone.letter}</b>».</div>}
            {g.tip && <div className="phone-bubble" style={{ background: "rgba(242,183,5,.18)" }}>💡 {q.h}</div>}
            <BigQuestion q={q} ctx={bank.ctx} pick={g.pick} setPick={(i) => set({ pick: i })} reveal={g.reveal} hidden={g.hidden} struck={g.struck} setStruck={(s) => set({ struck: s })} locked={g.lock}
              meta={<span className="pill" style={{ "--pc": "#f2b705" }}>Pregunta {g.lvl + 1} por {g.prizes[g.lvl]} pts</span>} />
            <div style={{ minHeight: 56 }}>{g.pick != null && !g.lock && <button className="btn btn-pencil btn-lg" onClick={lockIn}>¿Respuesta final? 🔒</button>}{g.lock && !g.reveal && <span style={{ fontSize: "2rem" }}>⏳</span>}</div>
          </>)}
        </div>
      </div>
      <ol className="mil-ladder">{g.prizes.map((p, i) => ({ p, i })).reverse().map(({ p, i }) => <li key={i} className={`${i === g.lvl && !g.over ? "now" : ""} ${i < g.lvl ? "done" : ""} ${g.safe.includes(i) ? "safe" : ""}`}><span>{i + 1}</span>{p} pts</li>)}</ol>
    </div>
  );
}
