/* =====================================================================
   CUADERNILLOS REALES · el profe sube el PDF (Icfes, UNAL o propio),
   lo proyecta y marca las respuestas del grupo con 2 min por pregunta.
   El PDF se guarda SOLO en este navegador (IndexedDB): no se sube a la
   hoja ni al repositorio. La clave de respuestas sí se guarda aquí.
   ===================================================================== */
import { useEffect, useMemo, useRef, useState } from "react";
import { FileText, Upload, Link2, Play, Trash2, Pencil, ChevronLeft, ChevronRight, Eye, Flag, Save, RotateCcw, Maximize2, KeyRound, Pause } from "lucide-react";
import { ALL_AREAS, areaOf } from "../data/areas";
import { useStore } from "../store";
import { PageHead, Modal, confetti, beep } from "../components/ui";
import { useCountdown, TIME_OPTS, timeLabel, fmtTime } from "../games/common";

/* ---------- claves incluidas (extraídas de las tablas de respuestas de los cuadernillos del Icfes) ---------- */
const PRESETS = [
  { id: "icfes-cie-2", nombre: "Icfes · Ciencias Naturales (cuadernillo 2)", area: "cie", clave: "BCBCCBDACABAAACDDDDAACAABAABCADBBADCDDACBDDAAACCB" },
  { id: "icfes-soc-2", nombre: "Icfes · Sociales y Ciudadanas (cuadernillo 2)", area: "soc", clave: "BADBCCBCCCACCDBACDDCCCBBCABCADCCCDDCBCCBCCDCBADCD" },
  { id: "icfes-lec-2", nombre: "Icfes · Lectura Crítica (cuadernillo 2)", area: "lec", clave: "BBCDBACBCCCBDBBDBBCBCACCBCBCABDBBCDCDBABCACDCCAAC" },
];

/* ---------- almacenamiento ---------- */
const LS = "qn_cuadernillos", LS_RUN = "qn_cuad_run_";
const loadList = () => { try { return JSON.parse(localStorage.getItem(LS)) || []; } catch { return []; } };
const saveList = (l) => { try { localStorage.setItem(LS, JSON.stringify(l)); } catch { /* sin espacio */ } };
const loadRun = (id) => { try { return JSON.parse(localStorage.getItem(LS_RUN + id)); } catch { return null; } };
const saveRun = (id, r) => { try { localStorage.setItem(LS_RUN + id, JSON.stringify(r)); } catch { /* */ } };

function idb() {
  return new Promise((res, rej) => {
    const r = indexedDB.open("quinientos-pdf", 1);
    r.onupgradeneeded = () => r.result.createObjectStore("pdf");
    r.onsuccess = () => res(r.result); r.onerror = () => rej(r.error);
  });
}
const pdfPut = async (id, blob) => { const db = await idb(); return new Promise((res, rej) => { const t = db.transaction("pdf", "readwrite"); t.objectStore("pdf").put(blob, id); t.oncomplete = res; t.onerror = () => rej(t.error); }); };
const pdfGet = async (id) => { const db = await idb(); return new Promise((res) => { const q = db.transaction("pdf").objectStore("pdf").get(id); q.onsuccess = () => res(q.result || null); q.onerror = () => res(null); }); };
const pdfDel = async (id) => { const db = await idb(); db.transaction("pdf", "readwrite").objectStore("pdf").delete(id); };

/* Acepta «ABCD…», «1A 2B 3C», «1. A», con saltos de línea. Devuelve un string de letras ('?' si falta). */
export function parseClave(txt, n) {
  const s = String(txt || "").toUpperCase();
  const pairs = [...s.matchAll(/(\d{1,3})\s*[.):-]?\s*([A-H])/g)];
  if (pairs.length >= 2) {
    const out = Array(Math.max(n || 0, ...pairs.map((m) => Number(m[1])))).fill("?");
    pairs.forEach((m) => { out[Number(m[1]) - 1] = m[2]; });
    return out.join("");
  }
  return s.replace(/[^A-H?]/g, "");
}
/* Enlaces de Google Drive → vista incrustable */
const embedUrl = (u) => {
  const m = String(u).match(/drive\.google\.com\/file\/d\/([^/]+)/);
  return m ? `https://drive.google.com/file/d/${m[1]}/preview` : u;
};

const EMPTY = { nombre: "", area: "", n: 40, letras: "ABCD", clave: "", url: "", mpq: 120 };

export function Cuadernillos() {
  const [list, setList] = useState(loadList);
  const [edit, setEdit] = useState(null);     // cuadernillo en edición (o EMPTY)
  const [run, setRun] = useState(null);       // cuadernillo abierto
  useEffect(() => saveList(list), [list]);

  if (run) return <Sesion cuad={run} onExit={() => setRun(null)} />;
  return (
    <div className="page">
      <PageHead kicker="Preguntas reales, hoja de respuestas interactiva" title="Cuadernillos reales"
        sub="Sube el PDF de un cuadernillo (Icfes, UNAL o del colegio), proyéctalo y marca las respuestas del grupo con 2 minutos por pregunta. Al final, la plataforma califica con la clave y te dice qué preguntas reforzar.">
        <button className="btn btn-pencil" onClick={() => setEdit({ ...EMPTY })}><Upload size={16} /> Nuevo cuadernillo</button>
      </PageHead>

      <div className="note-box">🔒 El PDF se guarda <b>solo en este navegador</b> (no se sube a la hoja ni al repositorio). En otro computador vuelve a cargarlo o usa un enlace de Google Drive del colegio.</div>

      {list.length === 0 ? (
        <div className="card empty-cuad">
          <FileText size={40} />
          <h3>Aún no tienes cuadernillos</h3>
          <p className="muted">Crea uno con «Nuevo cuadernillo». Para los cuadernillos del Icfes de Ciencias, Sociales y Lectura Crítica ya tenemos la clave lista.</p>
          <button className="btn btn-pencil" onClick={() => setEdit({ ...EMPTY })}><Upload size={16} /> Nuevo cuadernillo</button>
        </div>
      ) : (
        <div className="grid gauto">
          {list.map((c) => {
            const a = c.area ? areaOf(c.area) : null; const r = loadRun(c.id);
            const done = r ? Object.keys(r.ans || {}).length : 0;
            return (
              <div key={c.id} className="card cuad-card" style={{ "--gc": a?.color || "#1f2328" }}>
                <span className="kicker">{a ? a.nombre : "Varias pruebas"}</span>
                <h3>{c.nombre}</h3>
                <p className="small muted" style={{ margin: "4px 0 10px" }}>{c.n} preguntas · {timeLabel(c.mpq)} · {c.clave.replace(/\?/g, "").length >= c.n ? "✓ con clave" : "sin clave completa"} · {c.url ? "enlace" : c.hasPdf ? "PDF en este navegador" : "sin PDF"}</p>
                {done > 0 && <div className="cuad-prog"><i style={{ width: (done / c.n) * 100 + "%" }} /><span>{done}/{c.n} marcadas</span></div>}
                <div className="row" style={{ marginTop: 10 }}>
                  <button className="btn btn-pencil btn-sm" onClick={() => setRun(c)}><Play size={14} /> {done ? "Continuar" : "Abrir"}</button>
                  <button className="btn btn-ghost btn-sm" onClick={() => setEdit(c)}><Pencil size={14} /> Editar</button>
                  <button className="btn btn-ghost btn-sm" onClick={() => { if (confirm(`¿Borrar «${c.nombre}»?`)) { setList((l) => l.filter((x) => x.id !== c.id)); pdfDel(c.id); localStorage.removeItem(LS_RUN + c.id); } }}><Trash2 size={14} /></button>
                </div>
              </div>
            );
          })}
        </div>
      )}

      <h2 className="block-title">¿Cómo se usa en clase?</h2>
      <div className="grid g3">
        <div className="card soft"><b>1. Crea el cuadernillo</b><p className="small">Sube el PDF o pega el enlace de Drive, escribe cuántas preguntas tiene y pega la clave (o usa una incluida).</p></div>
        <div className="card soft"><b>2. Proyecta y marca</b><p className="small">A la izquierda el PDF, a la derecha la hoja de respuestas. Corre el reloj (2 min por pregunta), el grupo responde y tú marcas la burbuja.</p></div>
        <div className="card soft"><b>3. Revela y califica</b><p className="small">Con «Mostrar respuesta» ves si acertaron. Al final, «Terminar y calificar» da el puntaje, los errores y lo guarda en la hoja Simulacros.</p></div>
      </div>

      {edit && <Editor init={edit} onClose={() => setEdit(null)} onSave={async (c, file) => {
        if (file) { await pdfPut(c.id, file); c.hasPdf = true; }
        setList((l) => (l.some((x) => x.id === c.id) ? l.map((x) => (x.id === c.id ? c : x)) : [c, ...l]));
        setEdit(null);
      }} />}
    </div>
  );
}

function Editor({ init, onClose, onSave }) {
  const [f, setF] = useState({ ...EMPTY, ...init });
  const [file, setFile] = useState(null);
  const [claveTxt, setClaveTxt] = useState(init.clave || "");
  const clave = parseClave(claveTxt, f.n);
  const set = (k, v) => setF((x) => ({ ...x, [k]: v }));
  const usePreset = (id) => { const p = PRESETS.find((x) => x.id === id); if (!p) return; setF((x) => ({ ...x, nombre: x.nombre || p.nombre, area: p.area, n: p.clave.length })); setClaveTxt(p.clave); };
  const ok = f.nombre.trim() && f.n > 0 && (file || f.url || init.hasPdf);
  return (
    <Modal open onClose={onClose} wide title={init.id ? "Editar cuadernillo" : "Nuevo cuadernillo"}>
      <div className="setup" style={{ boxShadow: "none", border: 0, padding: 0 }}>
        <div className="setup-row"><b>Clave incluida</b><select className="inp" defaultValue="" onChange={(e) => usePreset(e.target.value)}><option value="">— Opcional: usar una clave que ya tenemos —</option>{PRESETS.map((p) => <option key={p.id} value={p.id}>{p.nombre} · {p.clave.length} preguntas</option>)}</select></div>
        <div className="setup-row"><b>Nombre</b><input className="inp" value={f.nombre} onChange={(e) => set("nombre", e.target.value)} placeholder="Ej.: Icfes 2025 · Sesión 1 · Matemáticas" /></div>
        <div className="setup-row"><b>Prueba</b><select className="inp" value={f.area} onChange={(e) => set("area", e.target.value)}><option value="">Varias pruebas</option>{ALL_AREAS.map((a) => <option key={a.id} value={a.id}>{a.nombre}</option>)}</select></div>
        <div className="setup-row"><b>Preguntas</b><div className="row"><input className="inp" type="number" min={1} max={300} style={{ width: 110 }} value={f.n} onChange={(e) => set("n", Math.max(1, Number(e.target.value) || 1))} />
          <select className="inp" style={{ width: 200 }} value={f.letras} onChange={(e) => set("letras", e.target.value)}><option value="ABCD">Opciones A – D</option><option value="ABC">Opciones A – C</option><option value="ABCDEFGH">Opciones A – H (Inglés parte 1)</option></select>
          <select className="inp" style={{ width: 230 }} value={f.mpq} onChange={(e) => set("mpq", Number(e.target.value))}>{TIME_OPTS.map((n) => <option key={n} value={n}>{timeLabel(n)}{n === 120 ? " (como el ICFES)" : ""}</option>)}</select></div></div>
        <div className="setup-row"><b>PDF</b><div style={{ display: "flex", flexDirection: "column", gap: 8 }}>
          <label className="btn btn-ghost btn-sm" style={{ alignSelf: "flex-start" }}><Upload size={14} /> {file ? file.name : init.hasPdf ? "Cambiar PDF (ya hay uno guardado)" : "Elegir PDF del computador"}<input type="file" accept="application/pdf" hidden onChange={(e) => setFile(e.target.files?.[0] || null)} /></label>
          <div className="row"><Link2 size={16} /><input className="inp" value={f.url} onChange={(e) => set("url", e.target.value)} placeholder="…o pega un enlace (Google Drive del colegio o página del Icfes)" /></div></div></div>
        <div className="setup-row"><b>Clave</b><div>
          <textarea className="inp" rows={3} value={claveTxt} onChange={(e) => setClaveTxt(e.target.value)} placeholder="Pega la clave: «BCBCCBDA…» o «1A 2C 3B…». Puedes dejarla vacía y llenarla después." style={{ fontFamily: "var(--f-m, monospace)" }} />
          <p className="small muted" style={{ margin: "4px 0 0" }}>Leída: {clave.length} respuestas{clave.length && clave.length !== f.n ? ` (el cuadernillo tiene ${f.n})` : ""}. {clave.slice(0, 30)}{clave.length > 30 ? "…" : ""}</p></div></div>
        <div className="row" style={{ justifyContent: "flex-end" }}>
          <button className="btn btn-ghost" onClick={onClose}>Cancelar</button>
          <button className="btn btn-pencil" disabled={!ok} onClick={() => onSave({ ...f, id: init.id || "c" + Date.now().toString(36), clave, hasPdf: !!(init.hasPdf || file) }, file)}><Save size={16} /> Guardar</button>
        </div>
        {!ok && <p className="small muted" style={{ margin: 0 }}>Para guardar: nombre, número de preguntas y un PDF o un enlace.</p>}
      </div>
    </Modal>
  );
}

function Sesion({ cuad, onExit }) {
  const { saveSimulacro } = useStore();
  const [src, setSrc] = useState(cuad.url ? embedUrl(cuad.url) : null);
  const [r, setR] = useState(() => loadRun(cuad.id) || { ans: {}, shown: [], mark: [], i: 0, done: false });
  const [secs, setSecs] = useState(cuad.mpq || 120);
  const [paused, setPaused] = useState(false);
  const [timeUp, setTimeUp] = useState(false);
  const [grupo, setGrupo] = useState("");
  const frame = useRef(null);
  const L = cuad.letras || "ABCD";
  const i = r.i, n = cuad.n, key = cuad.clave || "";
  const k = key[i] && key[i] !== "?" ? key[i] : null;
  const shown = r.shown.includes(i);

  useEffect(() => { let url; if (!cuad.url) pdfGet(cuad.id).then((b) => { if (b) { url = URL.createObjectURL(b); setSrc(url); } }); return () => url && URL.revokeObjectURL(url); }, [cuad.id, cuad.url]);
  useEffect(() => saveRun(cuad.id, r), [cuad.id, r]);
  useEffect(() => { setTimeUp(false); setPaused(false); }, [i]);
  const [left, setLeft] = useCountdown(secs, !r.done && !shown && !timeUp && !paused && secs > 0, () => { setTimeUp(true); beep("bad"); }, i);

  const go = (j) => setR((x) => ({ ...x, i: Math.max(0, Math.min(n - 1, j)) }));
  const pick = (L1) => setR((x) => ({ ...x, ans: { ...x.ans, [i]: x.ans[i] === L1 ? undefined : L1 } }));
  const show = () => { setR((x) => ({ ...x, shown: [...new Set([...x.shown, i])] })); if (k) beep(r.ans[i] === k ? "ok" : "bad"); };
  const toggleMark = () => setR((x) => ({ ...x, mark: x.mark.includes(i) ? x.mark.filter((m) => m !== i) : [...x.mark, i] }));
  const res = useMemo(() => {
    const withKey = [...Array(n).keys()].filter((j) => key[j] && key[j] !== "?");
    const ok = withKey.filter((j) => r.ans[j] === key[j]);
    const bad = withKey.filter((j) => r.ans[j] && r.ans[j] !== key[j]);
    const blank = [...Array(n).keys()].filter((j) => !r.ans[j]);
    return { withKey: withKey.length, ok: ok.length, bad, blank, pct: withKey.length ? Math.round((ok.length / withKey.length) * 100) : 0 };
  }, [r.ans, key, n]);
  useEffect(() => { if (r.done && res.pct >= 80) confetti(); }, [r.done]); // eslint-disable-line

  if (r.done) return (
    <div className="page">
      <PageHead kicker={`Cuadernillo · ${cuad.nombre}`} title="Resultados" />
      <div className="result-hero">
        <div className="score">{res.withKey ? res.pct : "—"}<small style={{ fontSize: "1.2rem", color: "#f3f0e6" }}>{res.withKey ? " %" : ""}</small></div>
        <div><h2 style={{ color: "#f3f0e6" }}>{res.withKey ? `${res.ok} de ${res.withKey} correctas` : "Sin clave: no se puede calificar"}</h2>
          <p style={{ color: "rgba(243,240,230,.75)" }}>{res.blank.length} sin responder · {r.mark.length} marcadas para revisar</p>
          <div className="row"><input className="inp" style={{ maxWidth: 220 }} value={grupo} onChange={(e) => setGrupo(e.target.value)} placeholder="Grupo (ej.: 11A)" />
            <button className="btn btn-pencil" disabled={!res.withKey} onClick={() => saveSimulacro({ Grupo: grupo, Areas: "cuadernillo:" + cuad.nombre, Preguntas: res.withKey, Correctas: res.ok, Puntaje: res.pct, Detalle_JSON: JSON.stringify({ ans: r.ans, clave: key }) })}><Save size={16} /> Guardar en la hoja</button>
            <button className="btn btn-chalk" onClick={() => setR({ ans: {}, shown: [], mark: [], i: 0, done: false })}><RotateCcw size={16} /> Empezar de nuevo</button>
            <button className="btn btn-chalk" onClick={onExit}>Volver</button></div></div>
      </div>
      <div className="card" style={{ marginTop: 18 }}>
        <h3>Hoja de respuestas calificada</h3>
        <div className="sheet-grid big">{[...Array(n).keys()].map((j) => { const kk = key[j]; const a = r.ans[j]; const st = !kk || kk === "?" ? "" : !a ? "blank" : a === kk ? "ok" : "bad"; return (
          <button key={j} className={`sheet-cell ${st}`} onClick={() => setR((x) => ({ ...x, done: false, i: j }))} title="Ir a la pregunta">
            <b>{j + 1}</b><span>{a || "–"}</span>{st === "bad" && <small>→ {kk}</small>}</button>); })}</div>
        {res.bad.length > 0 && <p style={{ marginTop: 12 }}><b>Para repasar:</b> preguntas {res.bad.map((j) => j + 1).join(", ")}.</p>}
      </div>
    </div>
  );

  return (
    <div className="cuad-run">
      <div className="cuad-pdf">
        {src ? <iframe ref={frame} title={cuad.nombre} src={src} /> : <div className="cuad-nopdf"><FileText size={40} /><p>No hay PDF guardado en este navegador para este cuadernillo.</p><p className="small muted">Edita el cuadernillo y vuelve a elegir el archivo, o agrega un enlace.</p></div>}
      </div>
      <aside className="cuad-sheet">
        <div className="row between"><button className="btn btn-ghost btn-sm" onClick={onExit}><ChevronLeft size={14} /> Salir</button>
          {src && <button className="btn btn-ghost btn-sm" onClick={() => frame.current?.requestFullscreen?.()}><Maximize2 size={14} /> PDF grande</button>}</div>
        <span className="kicker" style={{ marginTop: 6 }}>{cuad.nombre}</span>
        <div className="cuad-q">Pregunta <b>{i + 1}</b> <span className="muted">de {n}</span></div>

        {secs > 0 && !shown && (timeUp
          ? <div className="cuad-timeup">⏰ ¡Se acabó el tiempo! Marca la respuesta del grupo.</div>
          : <div className="cuad-timer"><b className={left <= 10 ? "low" : ""}>{fmtTime(left)}</b><div className="tb"><i style={{ width: Math.min(100, (left / secs) * 100) + "%" }} /></div>
            <div className="row" style={{ gap: 6 }}><button className="btn btn-ghost btn-sm" onClick={() => setPaused(!paused)}>{paused ? <><Play size={13} /> Seguir</> : <><Pause size={13} /> Pausa</>}</button>
              <button className="btn btn-ghost btn-sm" onClick={() => setLeft((l) => l + 30)}>+30 s</button>
              <select className="inp" style={{ width: 150, padding: "4px 8px" }} value={secs} onChange={(e) => setSecs(Number(e.target.value))}>{TIME_OPTS.map((t) => <option key={t} value={t}>{timeLabel(t).replace(" por pregunta", "")}</option>)}</select></div></div>)}

        <div className="cuad-bubbles">{[...L].map((x) => {
          const st = shown && k ? (x === k ? "ok" : r.ans[i] === x ? "bad" : "") : "";
          return <button key={x} className={`bub ${r.ans[i] === x ? "on" : ""} ${st}`} onClick={() => pick(x)}>{x}</button>; })}</div>

        {shown && (k ? <div className={`cuad-verdict ${r.ans[i] === k ? "ok" : "bad"}`}>{r.ans[i] === k ? "✓ ¡Correcto!" : r.ans[i] ? `✗ Era la ${k}` : `Respuesta correcta: ${k}`}</div>
          : <div className="cuad-verdict">Este cuadernillo no tiene clave para esta pregunta.</div>)}

        <div className="row" style={{ gap: 6, flexWrap: "wrap" }}>
          {!shown && <button className="btn btn-pencil" onClick={show}><Eye size={16} /> Mostrar respuesta</button>}
          <button className={`btn btn-ghost btn-sm ${r.mark.includes(i) ? "on" : ""}`} onClick={toggleMark}><Flag size={14} /> {r.mark.includes(i) ? "Marcada" : "Revisar luego"}</button>
        </div>
        <div className="row between">
          <button className="btn btn-ghost" disabled={i === 0} onClick={() => go(i - 1)}><ChevronLeft size={16} /> Anterior</button>
          <button className="btn btn-ink" disabled={i === n - 1} onClick={() => go(i + 1)}>Siguiente <ChevronRight size={16} /></button>
        </div>

        <div className="sheet-grid">{[...Array(n).keys()].map((j) => (
          <button key={j} className={`sheet-cell ${j === i ? "cur" : ""} ${r.ans[j] ? "has" : ""} ${r.mark.includes(j) ? "mk" : ""}`} onClick={() => go(j)}><b>{j + 1}</b><span>{r.ans[j] || ""}</span></button>))}</div>
        <p className="small muted" style={{ margin: 0 }}>{Object.values(r.ans).filter(Boolean).length} de {n} marcadas{key ? "" : " · sin clave"} <KeyRound size={12} /></p>
        <button className="btn btn-pencil" onClick={() => { if (confirm("¿Terminar y calificar?")) setR((x) => ({ ...x, done: true })); }}>Terminar y calificar</button>
      </aside>
    </div>
  );
}
