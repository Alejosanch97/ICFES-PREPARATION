import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { ArrowLeft, Eye, RotateCcw, SkipForward } from "lucide-react";
import { useBank, shuffle } from "../data/bank";
import { AREAS } from "../data/areas";
import { useStore } from "../store";
import { useSourceList, isOrdered } from "../components/Picker";
import { GameIntro, TeamsSetup, DEFAULT_TEAMS, Scoreboard, BigQuestion, useInitialSource, useCountdown } from "./common";
import { beep, confetti } from "../components/ui";

/* Duelo relámpago: todos los equipos responden la misma pregunta contra el reloj.
   Puntos: 100 por acierto + bonificación por tiempo restante; racha de 3 = +50. */
function scoreReveal(x, bonus) {
  const q = x.qs[x.i];
  const streak = x.streak.map((s, t) => (x.picks[t] === q.k ? s + 1 : 0));
  const scores = x.scores.map((s, t) => (x.picks[t] === q.k ? s + 100 + bonus + (streak[t] === 3 ? 50 : 0) : s));
  return { ...x, reveal: true, scores, streak, last: { bonus } };
}

export function Duel() {
  const bank = useBank(AREAS.map((a) => a.id));
  const { saveScore } = useStore();
  const [src, setSrc] = useInitialSource();
  const [teams, setTeams] = useState(DEFAULT_TEAMS);
  const [secs, setSecs] = useState(25), [rounds, setRounds] = useState(10);
  const list = useSourceList(src, bank);
  const [g, setG] = useState(null);
  const running = !!g && !g.over && !g.reveal;
  const [left, setLeft] = useCountdown(secs, running, () => setG((x) => (x && !x.reveal ? scoreReveal(x, 0) : x)));
  useEffect(() => { if (g?.reveal) beep("tick"); }, [g?.reveal]);
  useEffect(() => { if (g?.over) confetti(); }, [g?.over]);

  const start = () => { const qs = (isOrdered(src) ? list : shuffle(list)).slice(0, rounds); setG({ qs, i: 0, picks: {}, scores: teams.map(() => 0), streak: teams.map(() => 0), reveal: false, struck: [], over: false, last: null }); setLeft(secs); beep("ok"); };
  if (!g) return (
    <GameIntro kicker="Todos contra el reloj" title="Duelo" em="relámpago" src={src} setSrc={setSrc} min={3} recommended={rounds} canStart={list.length >= 3} onStart={start}
      rules={["Todos los equipos responden la MISMA pregunta: cada uno levanta su letra (A, B, C, D) y el profe la registra.", "100 puntos por acierto + bonificación por los segundos que sobren.", "Racha de 3 aciertos seguidos: +50.", "Clic derecho para tachar opciones mientras piensan: ¡entrena el descarte!"]}>
      <TeamsSetup teams={teams} setTeams={setTeams} />
      <div className="setup-row"><b>Partida</b><div className="row">
        <select className="inp" style={{ width: 150 }} value={rounds} onChange={(e) => setRounds(Number(e.target.value))}>{[5, 8, 10, 15, 20].map((n) => <option key={n} value={n}>{n} preguntas</option>)}</select>
        <select className="inp" style={{ width: 170 }} value={secs} onChange={(e) => setSecs(Number(e.target.value))}>{[15, 20, 25, 30, 45, 60].map((n) => <option key={n} value={n}>{n} s por pregunta</option>)}</select></div></div>
    </GameIntro>
  );

  const q = g.qs[g.i];
  const reveal = () => setG((x) => scoreReveal(x, Math.round((left / secs) * 50)));
  const next = () => {
    if (g.i === g.qs.length - 1) { setG({ ...g, over: true }); saveScore({ Juego: "Duelo", Equipo: teams.join(" vs "), Puntos: Math.max(...g.scores), Detalle_JSON: JSON.stringify(Object.fromEntries(teams.map((t, i) => [t, g.scores[i]]))) }); return; }
    setG({ ...g, i: g.i + 1, picks: {}, reveal: false, struck: [] }); setLeft(secs);
  };
  const win = g.scores.indexOf(Math.max(...g.scores));
  return (
    <div className="stage">
      <div className="stage-top"><Link to="/app/juegos" className="stage-btn"><ArrowLeft size={15} /> Salir</Link>
        <span className="pill" style={{ "--pc": "#f2b705" }}>Pregunta {g.i + 1} / {g.qs.length}</span><span className="grow" />
        <button className="stage-btn" onClick={() => setG(null)}><RotateCcw size={15} /> Reiniciar</button></div>
      <div className="stage-body">
        <Scoreboard teams={teams} scores={g.scores} />
        {g.over ? (<div className="over"><h2>🏆 ¡Gana {teams[win]}!</h2><strong>{g.scores[win]} pts</strong><div className="row mid"><button className="btn btn-pencil btn-lg" onClick={start}>Revancha</button><button className="btn btn-chalk" onClick={() => setG(null)}>Cambiar preguntas</button></div></div>) : (<>
          {!g.reveal && <div className={`timer-bar ${left <= 5 ? "low" : ""}`}><i style={{ width: (left / secs) * 100 + "%" }} /></div>}
          <BigQuestion q={q} ctx={bank.ctx} reveal={g.reveal} struck={g.struck} setStruck={(s) => setG({ ...g, struck: s })} meta={!g.reveal && <span className="pill" style={{ "--pc": "#f2b705" }}>⏱ {left} s</span>} />
          <div className="scoreboard">
            {teams.map((t, ti) => (
              <div key={ti} className="team" style={{ minWidth: 170 }}><small>{t}{g.streak[ti] >= 2 ? ` 🔥${g.streak[ti]}` : ""}</small>
                <div className="row mid" style={{ gap: 4, marginTop: 6 }}>{q.o.map((_, k) => (
                  <button key={k} disabled={g.reveal} onClick={() => setG({ ...g, picks: { ...g.picks, [ti]: k } })}
                    style={{ width: 34, height: 34, borderRadius: "50%", border: "2px solid #f2b705", fontWeight: 800, background: g.picks[ti] === k ? (g.reveal ? (k === q.k ? "#4cc38a" : "#ef6a5f") : "#f2b705") : "transparent", color: g.picks[ti] === k ? "#1d2b26" : "#f2b705" }}>{"ABCD"[k]}</button>))}</div></div>
            ))}
          </div>
          <div className="row mid">{!g.reveal ? <button className="btn btn-pencil btn-lg" onClick={reveal}><Eye size={18} /> Revelar ({Object.keys(g.picks).length}/{teams.length} respondieron)</button>
            : <><span style={{ color: "#f2b705", fontWeight: 700 }}>Bonificación por tiempo: +{g.last?.bonus ?? 0}</span><button className="btn btn-pencil btn-lg" onClick={next}><SkipForward size={18} /> {g.i === g.qs.length - 1 ? "Ver ganador" : "Siguiente"}</button></>}</div>
        </>)}
      </div>
    </div>
  );
}
