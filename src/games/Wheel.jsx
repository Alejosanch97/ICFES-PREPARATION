import { useMemo, useState } from "react";
import { Link } from "react-router-dom";
import { ArrowLeft, Eye, RotateCcw } from "lucide-react";
import { useBank } from "../data/bank";
import { AREAS, areaOf } from "../data/areas";
import { getTopic } from "../data/topics";
import { useStore } from "../store";
import { useSourceList } from "../components/Picker";
import { GameIntro, TeamsSetup, DEFAULT_TEAMS, Scoreboard, BigQuestion, useInitialSource, useCountdown } from "./common";
import { beep } from "../components/ui";

const PAL = ["#2b59c3", "#c93b3b", "#17866b", "#b8741a", "#6b4fbb", "#2f7f9e", "#a2456b", "#4d6b2a"];

export function Wheel() {
  const bank = useBank(AREAS.map((a) => a.id));
  const { saveScore } = useStore();
  const [src, setSrc] = useInitialSource();
  const [teams, setTeams] = useState(DEFAULT_TEAMS);
  const [secs, setSecs] = useState(40);
  const list = useSourceList(src, bank);
  const segs = useMemo(() => {
    const m = {}; list.forEach((q) => { const k = q.t || q.area; (m[k] = m[k] || []).push(q); });
    let keys = Object.keys(m).slice(0, 7);
    const out = keys.map((k, i) => ({ k, name: getTopic(k)?.nombre || areaOf(k).nombre, color: PAL[i % PAL.length], qs: m[k], x: 1 }));
    if (out.length) out.push({ k: "gold", name: "⭐ Doble", color: "#f2b705", qs: list, x: 2 });
    return out;
  }, [list]);
  const [g, setG] = useState(null);
  const [left] = useCountdown(g?.q ? secs : 0, !!g?.q && !g.reveal && secs > 0, () => setG((x) => ({ ...x, reveal: true })));

  if (!g) return (
    <GameIntro kicker="Por equipos" title="Ruleta del" em="saber" src={src} setSrc={setSrc} min={3} canStart={list.length >= 3} onStart={() => setG({ rot: 0, spinning: false, seg: null, q: null, used: [], scores: teams.map(() => 0), turn: 0 })}
      rules={["Cada porción de la ruleta es un tema de tus preguntas.", "La porción dorada vale el doble.", "Acierto = 100 puntos (200 en dorada).", "El turno pasa al siguiente equipo después de cada pregunta."]}>
      <TeamsSetup teams={teams} setTeams={setTeams} />
      <div className="setup-row"><b>Tiempo</b><select className="inp" style={{ width: 180 }} value={secs} onChange={(e) => setSecs(Number(e.target.value))}>{[0, 20, 30, 40, 60].map((n) => <option key={n} value={n}>{n ? `${n} s por pregunta` : "Sin tiempo"}</option>)}</select></div>
    </GameIntro>
  );

  const n = segs.length, ang = 360 / n;
  const spin = () => {
    const idx = Math.floor(Math.random() * n);
    const target = 360 * 6 + (360 - (idx * ang + ang / 2));
    const rot = g.rot - (g.rot % 360) + target;
    setG({ ...g, rot, spinning: true, seg: null, q: null, reveal: false, pick: null, struck: [] }); beep("spin");
    setTimeout(() => {
      const s = segs[idx]; const avail = s.qs.filter((q) => !g.used.includes(q.id)); const pool = avail.length ? avail : s.qs;
      const q = pool[Math.floor(Math.random() * pool.length)];
      setG((x) => ({ ...x, spinning: false, seg: s, q, used: [...x.used, q.id] })); beep("ok");
    }, 4300);
  };
  const award = (ok) => { setG((x) => ({ ...x, scores: x.scores.map((s, i) => (i === x.turn && ok ? s + 100 * x.seg.x : s)), turn: (x.turn + 1) % teams.length, q: null, seg: null })); if (ok) beep("win"); };
  const path = (i) => { const a0 = (i * ang - 90) * Math.PI / 180, a1 = ((i + 1) * ang - 90) * Math.PI / 180; return `M100 100 L${100 + 96 * Math.cos(a0)} ${100 + 96 * Math.sin(a0)} A96 96 0 ${ang > 180 ? 1 : 0} 1 ${100 + 96 * Math.cos(a1)} ${100 + 96 * Math.sin(a1)} Z`; };
  return (
    <div className="stage">
      <div className="stage-top"><Link to="/app/juegos" className="stage-btn"><ArrowLeft size={15} /> Salir</Link><span className="grow" />
        <button className="stage-btn" onClick={() => { saveScore({ Juego: "Ruleta", Equipo: teams.join(" vs "), Puntos: Math.max(...g.scores), Detalle_JSON: JSON.stringify(g.scores) }); setG(null); }}><RotateCcw size={15} /> Nueva partida</button></div>
      <div className="stage-body">
        <Scoreboard teams={teams} scores={g.scores} turn={g.turn} onAdj={(i, d) => setG((x) => ({ ...x, scores: x.scores.map((s, j) => (j === i ? s + d : s)) }))} />
        {!g.q ? (<>
          <div className="wheel-wrap">
            <div className="wheel-pin" />
            <svg viewBox="0 0 200 200" style={{ transform: `rotate(${g.rot}deg)` }}>
              {segs.map((s, i) => { const mid = (i + .5) * ang - 90, r = mid * Math.PI / 180; return (<g key={s.k}><path d={path(i)} fill={s.color} stroke="#1d2b26" strokeWidth="1.5" />
                <text x={100 + 58 * Math.cos(r)} y={100 + 58 * Math.sin(r)} fill={s.k === "gold" ? "#1f2328" : "#fff"} fontSize={n > 6 ? 6.2 : 7.5} fontWeight="800" textAnchor="middle" dominantBaseline="middle" transform={`rotate(${mid + 90} ${100 + 58 * Math.cos(r)} ${100 + 58 * Math.sin(r)})`}>{s.name.length > 18 ? s.name.slice(0, 17) + "…" : s.name}</text></g>); })}
            </svg>
            <div className="wheel-hub">500</div>
          </div>
          <button className="btn btn-pencil btn-lg" disabled={g.spinning} onClick={spin}>{g.spinning ? "Girando…" : `¡Girar! (turno de ${teams[g.turn]})`}</button>
        </>) : (<>
          <span className="pill" style={{ "--pc": g.seg.color === "#f2b705" ? "#f2b705" : "#f3f0e6" }}>{g.seg.name} · {100 * g.seg.x} pts · {teams[g.turn]}</span>
          {secs > 0 && !g.reveal && <div className={`timer-bar ${left <= 8 ? "low" : ""}`}><i style={{ width: (left / secs) * 100 + "%" }} /></div>}
          <BigQuestion q={g.q} ctx={bank.ctx} pick={g.pick} setPick={(i) => setG({ ...g, pick: i })} reveal={g.reveal} struck={g.struck || []} setStruck={(s) => setG({ ...g, struck: s })} />
          <div className="row mid">{!g.reveal ? <button className="btn btn-pencil btn-lg" onClick={() => setG({ ...g, reveal: true })}><Eye size={18} /> Revelar</button>
            : <><button className="btn btn-pencil" onClick={() => award(true)}>✓ Acertó {teams[g.turn]}</button><button className="btn btn-chalk" onClick={() => award(false)}>✗ No acertó</button></>}</div>
        </>)}
      </div>
    </div>
  );
}
