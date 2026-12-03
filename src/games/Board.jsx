import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { ArrowLeft, Eye, RotateCcw } from "lucide-react";
import { useBank, shuffle } from "../data/bank";
import { AREAS, ALL_AREAS, areaOf } from "../data/areas";
import { getTopic } from "../data/topics";
import { useStore } from "../store";
import { useSourceList, isOrdered } from "../components/Picker";
import { GameIntro, TeamsSetup, DEFAULT_TEAMS, Scoreboard, BigQuestion, useInitialSource, useCountdown, TimeUp, TimeSelect, TimerPanel } from "./common";
import { beep, confetti } from "../components/ui";

function buildBoard(list, ordered, cols, rows) {
  const src = ordered ? list : shuffle(list);
  const groups = {};
  src.forEach((q) => { const k = q.t || q.area; (groups[k] = groups[k] || []).push(q); });
  let keys = Object.keys(groups).sort((a, b) => groups[b].length - groups[a].length).slice(0, cols);
  if (keys.length < 2) { // un solo tema: repartir por nivel en columnas
    const all = src.slice(0, cols * rows); keys = [];
    const out = []; for (let c = 0; c < cols; c++) { const col = all.filter((_, i) => i % cols === c).slice(0, rows).sort((a, b) => a.n - b.n); if (col.length) out.push({ name: `Ronda ${c + 1}`, color: areaOf(col[0].area).color, cells: col.map((q) => ({ q, used: false })) }); }
    return out;
  }
  return keys.map((k) => { const qs = (ordered ? groups[k] : groups[k].slice().sort((a, b) => a.n - b.n)).slice(0, rows); return { name: getTopic(k)?.nombre || areaOf(k).nombre, color: areaOf(qs[0].area).color, cells: qs.map((q) => ({ q, used: false })) }; });
}

export function Board() {
  const bank = useBank(ALL_AREAS.map((a) => a.id));
  const { saveScore } = useStore();
  const [src, setSrc] = useInitialSource();
  const [teams, setTeams] = useState(DEFAULT_TEAMS);
  const [cols, setCols] = useState(5), [rows, setRows] = useState(5), [secs, setSecs] = useState(120);
  const [paused, setPaused] = useState(false);
  const list = useSourceList(src, bank);
  const [g, setG] = useState(null);
  const [open, setOpen] = useState(null);
  const [left, setLeft] = useCountdown(open ? secs : 0, !!open && !open.reveal && !open.timeUp && !paused && secs > 0, () => { setOpen((o) => o && { ...o, timeUp: true }); beep("bad"); }, open ? open.c + "-" + open.r : "");
  const done = !!g && g.board.every((c) => c.cells.every((x) => x.used));
  useEffect(() => { if (done) { confetti(); beep("win"); } }, [done]);
  const start = () => { setG({ board: buildBoard(list, isOrdered(src), cols, rows), scores: teams.map(() => 0), turn: 0 }); beep("ok"); };

  if (!g) return (
    <GameIntro kicker="Por equipos" title="Tablero" em="ICFES" src={src} setSrc={setSrc} min={6} recommended={cols * rows} canStart={list.length >= 4} onStart={start}
      rules={["Cada columna es un tema; cada fila vale más (100 → 500) y es más difícil.", "El equipo de turno elige casilla; si falla, el profe puede dar rebote a otro equipo.", "Con selección manual o colección, las columnas respetan tu orden.", "Puedes ajustar puntos con + y − en el marcador."]}>
      <TeamsSetup teams={teams} setTeams={setTeams} />
      <div className="setup-row"><b>Tamaño</b><div className="row"><select className="inp" style={{ width: 130 }} value={cols} onChange={(e) => setCols(Number(e.target.value))}>{[3, 4, 5, 6].map((n) => <option key={n} value={n}>{n} columnas</option>)}</select>
        <select className="inp" style={{ width: 120 }} value={rows} onChange={(e) => setRows(Number(e.target.value))}>{[3, 4, 5].map((n) => <option key={n} value={n}>{n} filas</option>)}</select>
        <TimeSelect value={secs} onChange={setSecs} /></div></div>
    </GameIntro>
  );

  const award = (ti) => {
    const pts = (open.r + 1) * 100;
    setG((x) => { const board = x.board.map((c, ci) => (ci === open.c ? { ...c, cells: c.cells.map((cell, ri) => (ri === open.r ? { ...cell, used: true } : cell)) } : c)); const scores = x.scores.map((s, i) => (i === ti ? s + pts : s)); return { ...x, board, scores, turn: (x.turn + 1) % teams.length }; });
    if (ti != null) beep("ok"); setOpen(null);
  };
  const finished = g.board.every((c) => c.cells.every((x) => x.used));
  const maxCells = Math.max(...g.board.map((c) => c.cells.length));
  return (
    <div className="stage">
      <div className="stage-top">
        <Link to="/app/juegos" className="stage-btn"><ArrowLeft size={15} /> Salir</Link><span className="grow" />
        <button className="stage-btn" onClick={() => { saveScore({ Juego: "Tablero", Area: "", Equipo: teams.join(" vs "), Puntos: Math.max(...g.scores), Detalle_JSON: JSON.stringify(Object.fromEntries(teams.map((t, i) => [t, g.scores[i]]))) }); setG(null); }}><RotateCcw size={15} /> Nueva partida</button>
      </div>
      <div className="stage-body" style={{ justifyContent: "flex-start" }}>
        <Scoreboard teams={teams} scores={g.scores} turn={g.turn} onAdj={(i, d) => setG((x) => ({ ...x, scores: x.scores.map((s, j) => (j === i ? s + d : s)) }))} />
        {finished && <h2 style={{ color: "#f2b705", fontSize: "2.4rem" }}>🏆 ¡Gana {teams[g.scores.indexOf(Math.max(...g.scores))]}!</h2>}
        {!open && (
          <div className="board-grid" style={{ gridTemplateColumns: `repeat(${g.board.length}, 1fr)` }}>
            {g.board.map((c) => <div key={c.name} className="board-cat" style={{ background: c.color, color: "#fff" }}>{c.name}</div>)}
            {Array.from({ length: maxCells }, (_, r) => g.board.map((c, ci) => c.cells[r] ? <button key={ci + "-" + r} className="board-cell" disabled={c.cells[r].used} onClick={() => { setOpen({ c: ci, r, reveal: false, pick: null, struck: [] }); setPaused(false); beep("tick"); }}>{(r + 1) * 100}</button> : <span key={ci + "-" + r} />))}
          </div>
        )}
        {open && (() => { const q = g.board[open.c].cells[open.r].q; return (<>
          <div className="row mid"><span className="pill" style={{ "--pc": "#f2b705" }}>{g.board[open.c].name} · {(open.r + 1) * 100} pts · turno de {teams[g.turn]}</span></div>
          {secs > 0 && !open.reveal && !open.timeUp && <TimerPanel left={left} secs={secs} setLeft={setLeft} setSecs={setSecs} paused={paused} setPaused={setPaused} />}<TimeUp show={open.timeUp && !open.reveal} />
          <BigQuestion q={q} ctx={bank.ctx} pick={open.pick} setPick={(i) => setOpen({ ...open, pick: i })} reveal={open.reveal} struck={open.struck} setStruck={(s) => setOpen({ ...open, struck: s })} />
          <div className="row mid">
            {!open.reveal ? <button className="btn btn-pencil btn-lg" onClick={() => { setOpen({ ...open, reveal: true }); beep(open.pick === q.k ? "ok" : "tick"); }}><Eye size={18} /> Ya respondieron · Mostrar respuesta</button>
              : <>{teams.map((t, i) => <button key={i} className="btn btn-pencil" onClick={() => award(i)}>+{(open.r + 1) * 100} a {t}</button>)}<button className="btn btn-chalk" onClick={() => award(null)}>Nadie acertó</button></>}
          </div></>); })()}
      </div>
    </div>
  );
}
