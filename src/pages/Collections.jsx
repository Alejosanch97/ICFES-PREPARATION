import { useState } from "react";
import { Link } from "react-router-dom";
import { Plus, ArrowUp, ArrowDown, X, Trash2, Hand, Gamepad2, Timer, Share2, Pencil, Check, Shuffle } from "lucide-react";
import { useStore } from "../store";
import { AREAS, ALL_AREAS, areaOf } from "../data/areas";
import { useBank, shuffle } from "../data/bank";
import { QuestionPicker } from "../components/Picker";
import { PageHead } from "../components/ui";

function ColCard({ c, byId, mine }) {
  const { saveCollection, deleteCollection } = useStore();
  const [pick, setPick] = useState(false), [open, setOpen] = useState(false), [edit, setEdit] = useState(false), [name, setName] = useState(c.Nombre);
  const a = c.Area ? areaOf(c.Area) : null;
  const upd = (p) => saveCollection({ ...c, ...p });
  const move = (i, d) => { const it = c.items.slice(); const j = i + d; if (j < 0 || j >= it.length) return; [it[i], it[j]] = [it[j], it[i]]; upd({ items: it }); };
  const items = open ? c.items : c.items.slice(0, 5);
  return (
    <div className="col-card" style={{ "--gc": a?.color || "#1f2328" }}>
      <div className="row between">
        {edit ? <div className="row grow"><input className="inp grow" value={name} onChange={(e) => setName(e.target.value)} /><button className="icon-btn" onClick={() => { upd({ Nombre: name }); setEdit(false); }}><Check size={16} /></button></div>
          : <h3>{c.Nombre}</h3>}
        {mine && !edit && <button className="icon-btn" onClick={() => setEdit(true)} title="Renombrar"><Pencil size={15} /></button>}
      </div>
      <div className="row small muted">{a && <span className="pill" style={{ "--pc": a.color }}>{a.corto}</span>}<span>{c.items.length} preguntas</span>{c.Compartida && <span>· compartida</span>}{!mine && <span>· de {c.Email}</span>}</div>
      <div className="col-items">
        {items.map((id, i) => { const q = byId[id] || byId["own-" + id]; return (
          <div key={id + i} className="col-item"><span className="num">{i + 1}</span><span>{q ? (q.q.length > 80 ? q.q.slice(0, 80) + "…" : q.q) : <i className="muted">Pregunta no disponible ({id})</i>}</span>
            {mine && <span className="acts"><button onClick={() => move(i, -1)}><ArrowUp size={13} /></button><button onClick={() => move(i, 1)}><ArrowDown size={13} /></button><button onClick={() => upd({ items: c.items.filter((_, k) => k !== i) })}><X size={13} /></button></span>}</div>); })}
        {c.items.length > 5 && <button className="btn btn-ghost btn-sm" onClick={() => setOpen(!open)}>{open ? "Ver menos" : `Ver las ${c.items.length}`}</button>}
        {!c.items.length && <p className="muted small">Vacía. Agrega preguntas a mano o desde el banco.</p>}
      </div>
      <div className="row">
        {mine && <button className="btn btn-pencil btn-sm" onClick={() => setPick(true)}><Hand size={14} /> Editar preguntas</button>}
        {mine && <button className="btn btn-ghost btn-sm" onClick={() => upd({ items: shuffle(c.items) })}><Shuffle size={14} /> Mezclar</button>}
        <Link className="btn btn-sm" to={`/jugar/millonario?col=${c.Id}`}><Gamepad2 size={14} /> Millonario</Link>
        <Link className="btn btn-sm" to={`/jugar/tablero?col=${c.Id}`}><Gamepad2 size={14} /> Tablero</Link>
        <Link className="btn btn-sm" to={`/jugar/duelo?col=${c.Id}`}><Gamepad2 size={14} /> Duelo</Link>
        <Link className="btn btn-sm" to={`/app/simulacro?col=${c.Id}`}><Timer size={14} /> Simulacro</Link>
      </div>
      {mine && <div className="row between">
        <label className="check small"><input type="checkbox" checked={!!c.Compartida} onChange={(e) => upd({ Compartida: e.target.checked })} /><Share2 size={14} /> Compartir con los profes</label>
        <button className="icon-btn danger" onClick={() => confirm(`¿Borrar la colección «${c.Nombre}»?`) && deleteCollection(c.Id)}><Trash2 size={15} /></button></div>}
      <QuestionPicker open={pick} onClose={() => setPick(false)} initial={c.items} onDone={(ids) => upd({ items: ids })} title={`Preguntas de «${c.Nombre}»`} />
    </div>
  );
}

export function Collections() {
  const { collections, user, saveCollection } = useStore();
  const bank = useBank(ALL_AREAS.map((a) => a.id));
  const [name, setName] = useState(""), [area, setArea] = useState(""), [pick, setPick] = useState(false);
  const me = String(user?.Email).toLowerCase();
  const mine = collections.filter((c) => String(c.Email).toLowerCase() === me);
  const shared = collections.filter((c) => String(c.Email).toLowerCase() !== me);
  const create = (items = []) => { saveCollection({ Nombre: name.trim() || "Nueva colección", Area: area, items }); setName(""); };
  return (
    <div className="page" style={{ maxWidth: 1320 }}>
      <PageHead kicker="Se guardan en la hoja «Collections»" title="Colecciones" sub="Sets ordenados de preguntas para cada clase: «Repaso porcentajes 11A», «Simulacro de viernes», «Duelo de conectores». Úsalos en cualquier juego o simulacro, en el orden que tú definas." />
      <div className="card" style={{ marginBottom: 22 }}>
        <div className="row">
          <Plus size={18} /><input className="inp grow" placeholder="Nombre de la nueva colección" value={name} onChange={(e) => setName(e.target.value)} />
          <select className="inp" style={{ maxWidth: 200 }} value={area} onChange={(e) => setArea(e.target.value)}><option value="">Varias pruebas</option>{ALL_AREAS.map((a) => <option key={a.id} value={a.id}>{a.nombre}</option>)}</select>
          <button className="btn btn-pencil" onClick={() => setPick(true)}><Hand size={16} /> Crear eligiendo preguntas</button>
          <button className="btn btn-ghost" onClick={() => create([])}>Crear vacía</button>
        </div>
      </div>
      {mine.length === 0 && <div className="empty">Aún no tienes colecciones. Crea una arriba, o desde el banco selecciona preguntas y pulsa «A colección».</div>}
      <div className="grid g2" style={{ alignItems: "start" }}>{mine.map((c) => <ColCard key={c.Id} c={c} byId={bank.byId} mine />)}</div>
      {shared.length > 0 && (<><h2 className="block-title">Compartidas por otros profes</h2><div className="grid g2" style={{ alignItems: "start" }}>{shared.map((c) => <ColCard key={c.Id} c={c} byId={bank.byId} mine={user?.Rol === "admin"} />)}</div></>)}
      <QuestionPicker open={pick} onClose={() => setPick(false)} onDone={(ids) => create(ids)} title="Elige las preguntas de la nueva colección" />
    </div>
  );
}
