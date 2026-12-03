import { useMemo, useState } from "react";
import { ArrowUp, ArrowDown, X, Shuffle, Search, FolderPlus, Plus, Layers, Hand, Dices } from "lucide-react";
import { AREAS, ALL_AREAS, areaOf } from "../data/areas";
import { topicsOf, getTopic } from "../data/topics";
import { useBank, filterBank, shuffle } from "../data/bank";
import { useStore } from "../store";
import { Modal, AreaPill, Lvl } from "./ui";

/* ---------- selector manual de preguntas con orden ---------- */
export function QuestionPicker({ open, onClose, initial = [], onDone, title = "Elegir preguntas a mano" }) {
  const [areas, setAreas] = useState(["mat"]);
  const [tema, setTema] = useState("");
  const [nivel, setNivel] = useState(0);
  const [text, setText] = useState("");
  const [onlyMine, setOnlyMine] = useState(false);
  const [sel, setSel] = useState(initial);
  const bank = useBank(ALL_AREAS.map((a) => a.id));
  const list = useMemo(() => filterBank(bank.items, { areas, temas: tema ? [tema] : [], niveles: nivel ? [nivel] : [], text, onlyMine }).slice(0, 300), [bank.items, areas, tema, nivel, text, onlyMine]);
  const toggle = (id) => setSel((s) => (s.includes(id) ? s.filter((x) => x !== id) : [...s, id]));
  const move = (i, d) => setSel((s) => { const a = s.slice(); const j = i + d; if (j < 0 || j >= a.length) return a; [a[i], a[j]] = [a[j], a[i]]; return a; });
  return (
    <Modal open={open} onClose={onClose} wide title={title}>
      <div className="picker">
        <div>
          <div className="row" style={{ marginBottom: 10 }}>
            <div className="chips">{ALL_AREAS.map((a) => <button key={a.id} className={areas.includes(a.id) ? "on" : ""} style={{ "--fc": a.color }} onClick={() => { setAreas([a.id]); setTema(""); }}>{a.corto}</button>)}</div>
          </div>
          <div className="row" style={{ marginBottom: 10 }}>
            <select className="inp" style={{ maxWidth: 260 }} value={tema} onChange={(e) => setTema(e.target.value)}>
              <option value="">Todos los temas</option>{topicsOf(areas[0]).map((t) => <option key={t.id} value={t.id}>{t.nombre}</option>)}
            </select>
            <div className="seg">{[0, 1, 2, 3].map((n) => <button key={n} className={nivel === n ? "on" : ""} onClick={() => setNivel(n)}>{n ? ["", "Básico", "Medio", "Avanzado"][n] : "Todos"}</button>)}</div>
            <label className="check"><input type="checkbox" checked={onlyMine} onChange={(e) => setOnlyMine(e.target.checked)} />Solo propias</label>
          </div>
          <div className="row" style={{ marginBottom: 10 }}>
            <Search size={16} /><input className="inp grow" placeholder="Buscar en enunciados y opciones…" value={text} onChange={(e) => setText(e.target.value)} />
            <button className="btn btn-ghost btn-sm" onClick={() => setSel((s) => [...s, ...list.filter((q) => !s.includes(q.id)).slice(0, 30).map((q) => q.id)])}>+ 30 visibles</button>
          </div>
          <p className="small muted">{bank.loading ? "Cargando banco…" : `${list.length} resultados (máx. 300 visibles)`}</p>
          <div className="picker-list">
            {list.map((q) => (
              <button key={q.id} className={`pick-row ${sel.includes(q.id) ? "on" : ""}`} onClick={() => toggle(q.id)}>
                <input type="checkbox" readOnly checked={sel.includes(q.id)} />
                <span>{q.q.length > 170 ? q.q.slice(0, 170) + "…" : q.q}<small>{getTopic(q.t)?.nombre || q.t} · {q.c} · <Lvl n={q.n} /> {q.own ? "· propia" : ""}</small></span>
              </button>
            ))}
          </div>
        </div>
        <div className="picker-sel">
          <div className="row between"><b>Seleccionadas ({sel.length})</b><div className="row">
            <button className="icon-btn" title="Mezclar" onClick={() => setSel((s) => shuffle(s))}><Shuffle size={16} /></button>
            <button className="icon-btn danger" title="Vaciar" onClick={() => setSel([])}><X size={16} /></button></div></div>
          <p className="small muted" style={{ margin: 0 }}>El orden de esta lista es el orden del juego.</p>
          <div className="col-items">
            {sel.map((id, i) => { const q = bank.byId[id]; return (
              <div className="col-item" key={id}><span className="num">{i + 1}</span><span>{q ? (q.q.length > 70 ? q.q.slice(0, 70) + "…" : q.q) : id}</span>
                <span className="acts"><button onClick={() => move(i, -1)}><ArrowUp size={13} /></button><button onClick={() => move(i, 1)}><ArrowDown size={13} /></button><button onClick={() => toggle(id)}><X size={13} /></button></span></div>); })}
            {!sel.length && <p className="muted small">Marca preguntas de la lista.</p>}
          </div>
          <button className="btn btn-pencil" disabled={!sel.length} onClick={() => { onDone(sel); onClose(); }}>Usar estas {sel.length} preguntas</button>
        </div>
      </div>
    </Modal>
  );
}

/* ---------- agregar preguntas a una colección ---------- */
export function CollectModal({ ids, onClose }) {
  const { collections, user, addToCollection, saveCollection } = useStore();
  const mine = collections.filter((c) => String(c.Email).toLowerCase() === String(user?.Email).toLowerCase());
  const [name, setName] = useState("");
  if (!ids) return null;
  return (
    <Modal open={!!ids} onClose={onClose} title={`Agregar ${ids.length} pregunta${ids.length > 1 ? "s" : ""} a una colección`}>
      <div className="form">
        {mine.map((c) => (
          <button key={c.Id} className="pick-row" style={{ gridTemplateColumns: "auto 1fr auto" }} onClick={() => { addToCollection(c.Id, ids); onClose(); }}>
            <Layers size={18} style={{ color: areaOf(c.Area).color }} /><span><b>{c.Nombre}</b><small>{c.items.length} preguntas</small></span><Plus size={18} />
          </button>
        ))}
        {!mine.length && <p className="muted">Aún no tienes colecciones. Crea la primera:</p>}
        <div className="row"><input className="inp grow" placeholder="Nueva colección: p. ej. «Repaso porcentajes 11B»" value={name} onChange={(e) => setName(e.target.value)} />
          <button className="btn btn-pencil" disabled={!name.trim()} onClick={() => { saveCollection({ Nombre: name.trim(), Area: "", items: ids }); onClose(); }}><FolderPlus size={16} /> Crear</button></div>
      </div>
    </Modal>
  );
}

/* ---------- fuente de preguntas para juegos y simulacros ---------- */
export function SourceSetup({ src, setSrc, min = 1, recommended }) {
  const { collections } = useStore();
  const [pick, setPick] = useState(false);
  const allAreas = ALL_AREAS.map((a) => a.id);
  const bank = useBank(allAreas);
  const set = (p) => setSrc((s) => ({ ...s, ...p }));
  const list = useSourceList(src, bank);
  const toggleArea = (id) => set({ areas: src.areas.includes(id) ? (src.areas.length > 1 ? src.areas.filter((x) => x !== id) : src.areas) : [...src.areas, id], temas: [] });
  const temaOpts = src.areas.flatMap((a) => topicsOf(a));
  return (
    <>
      <div className="setup-row"><b>Preguntas</b>
        <div className="src-tabs">
          <button className={src.mode === "filtro" ? "on" : ""} onClick={() => set({ mode: "filtro" })}><b><Dices size={16} /> Al azar con filtros</b><small>Área, tema y nivel</small></button>
          <button className={src.mode === "manual" ? "on" : ""} onClick={() => set({ mode: "manual" })}><b><Hand size={16} /> Elegir a mano</b><small>Tú decides cuáles y en qué orden</small></button>
          <button className={src.mode === "coleccion" ? "on" : ""} onClick={() => set({ mode: "coleccion" })}><b><Layers size={16} /> Una colección</b><small>Tus sets guardados</small></button>
        </div>
      </div>
      {src.mode === "filtro" && (
        <>
          <div className="setup-row"><b>Áreas</b><div className="chips">{ALL_AREAS.map((a) => <button key={a.id} className={src.areas.includes(a.id) ? "on" : ""} style={{ "--fc": a.color }} onClick={() => toggleArea(a.id)}>{a.nombre}</button>)}</div></div>
          <div className="setup-row"><b>Temas</b><div className="chips">
            <button className={!src.temas.length ? "on" : ""} onClick={() => set({ temas: [] })}>Todos</button>
            {temaOpts.map((t) => <button key={t.id} className={src.temas.includes(t.id) ? "on" : ""} style={{ "--fc": areaOf(t.area).color }} onClick={() => set({ temas: src.temas.includes(t.id) ? src.temas.filter((x) => x !== t.id) : [...src.temas, t.id] })}>{t.nombre}</button>)}
          </div></div>
          <div className="setup-row"><b>Nivel</b><div className="chips">{[1, 2, 3].map((n) => <button key={n} className={src.niveles.includes(n) ? "on" : ""} onClick={() => set({ niveles: src.niveles.includes(n) ? (src.niveles.length > 1 ? src.niveles.filter((x) => x !== n) : src.niveles) : [...src.niveles, n].sort() })}>{["", "Básico", "Medio", "Avanzado"][n]}</button>)}
            <label className="check" style={{ marginLeft: 8 }}><input type="checkbox" checked={src.includeMine} onChange={(e) => set({ includeMine: e.target.checked })} />Incluir preguntas de los profes</label></div></div>
        </>
      )}
      {src.mode === "manual" && (
        <div className="setup-row"><b>Selección</b><div className="row">
          <button className="btn btn-pencil" onClick={() => setPick(true)}><Hand size={16} /> {src.ids.length ? `Editar selección (${src.ids.length})` : "Abrir selector"}</button>
          {src.ids.length > 0 && <span className="small muted">Se usarán en el orden elegido.</span>}</div></div>
      )}
      {src.mode === "coleccion" && (
        <div className="setup-row"><b>Colección</b><div className="row">
          <select className="inp" style={{ maxWidth: 380 }} value={src.colId} onChange={(e) => set({ colId: e.target.value })}>
            <option value="">— Elige una colección —</option>{collections.map((c) => <option key={c.Id} value={c.Id}>{c.Nombre} ({c.items.length})</option>)}
          </select>
          <label className="check"><input type="checkbox" checked={src.shuffle} onChange={(e) => set({ shuffle: e.target.checked })} />Mezclar orden</label>
          {!collections.length && <span className="small muted">Crea colecciones en «Colecciones» o desde el banco.</span>}</div></div>
      )}
      <p className={list.length < min ? "small" : "small muted"} style={{ margin: 0, color: list.length < min ? "var(--red)" : undefined }}>
        {bank.loading ? "Cargando banco…" : `${list.length} preguntas disponibles${recommended ? ` · se recomiendan ${recommended}` : ""}${list.length < min ? ` · se necesitan al menos ${min}` : ""}`}
      </p>
      <QuestionPicker open={pick} onClose={() => setPick(false)} initial={src.ids} onDone={(ids) => set({ ids })} />
    </>
  );
}

export const defaultSource = (area = "mat", extra = {}) => ({ mode: "filtro", areas: [area], temas: [], niveles: [1, 2, 3], includeMine: true, ids: [], colId: "", shuffle: false, ...extra });

export function useSourceList(src, bank) {
  const { collections } = useStore();
  return useMemo(() => {
    if (src.mode === "manual") return src.ids.map((id) => bank.byId[id]).filter(Boolean);
    if (src.mode === "coleccion") {
      const c = collections.find((x) => x.Id === src.colId);
      const l = c ? c.items.map((id) => bank.byId[id] || bank.byId["own-" + id]).filter(Boolean) : [];
      return src.shuffle ? shuffle(l) : l;
    }
    const pool = filterBank(bank.items, { areas: src.areas, temas: src.temas, niveles: src.niveles }).filter((q) => src.includeMine || !q.own);
    return pool;
  }, [src, bank.items, bank.byId, collections]);
}
/* ¿la lista debe respetar el orden? (manual o colección sin mezclar) */
export const isOrdered = (src) => src.mode === "manual" || (src.mode === "coleccion" && !src.shuffle);
