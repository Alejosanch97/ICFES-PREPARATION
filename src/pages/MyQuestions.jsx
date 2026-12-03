import { useMemo, useState } from "react";
import { Plus, Upload, Trash2, Pencil, Download, FolderPlus, FileText, Table2 } from "lucide-react";
import { useStore } from "../store";
import { isDemo } from "../api";
import { AREAS, ALL_AREAS, areaOf } from "../data/areas";
import { topicsOf, getTopic } from "../data/topics";
import { fromSheet } from "../data/bank";
import { PageHead, L } from "../components/ui";
import { CollectModal } from "../components/Picker";

const EMPTY = { Area: "mat", Competencia: "FE", Tema: "m-porc", Nivel: 2, Contexto: "", Pregunta: "", Opcion_A: "", Opcion_B: "", Opcion_C: "", Opcion_D: "", Correcta: "A", Explicacion: "", Tip: "", Etiquetas: "" };

const EJ_BLOQUE = `TEMA: m-porc
NIVEL: 2
P: Un celular de $ 500.000 tiene 20 % de descuento. ¿Cuánto se paga?
A) $ 480.000
B) $ 400.000 *
C) $ 100.000
D) $ 520.000
E: 500.000 × 0,8 = 400.000
T: Descontar 20 % = multiplicar por 0,8
---
P: ¿Qué conector expresa contraste?
A) además
B) por lo tanto
C) sin embargo *
D) porque
E: «Sin embargo» opone dos ideas.`;
const EJ_TABLA = `Pregunta | A | B | C | D | Correcta | Explicación | Tip
¿Cuánto es el 25 % de 80? | 15 | 20 | 25 | 40 | B | 80 ÷ 4 = 20 | 25 % = un cuarto
¿Unidad SI de fuerza? | joule | newton | vatio | pascal | B | 1 N = 1 kg·m/s² |`;

/* --- parser de carga rápida: bloques «P: / A) / *» o tabla (| o tabulaciones de Excel) --- */
export function parseQuick(text, base) {
  const out = [], errs = [];
  const t = text.trim();
  if (!t) return { out, errs };
  const isBlock = /^\s*(P|PREGUNTA)\s*:/im.test(t) || /^\s*[A-D]\s*[).]/m.test(t);
  if (isBlock) {
    t.split(/\n\s*-{3,}\s*\n|\n\s*\n(?=\s*(?:P|PREGUNTA|TEMA|NIVEL|CTX|CONTEXTO)\s*:)/i).forEach((blk, bi) => {
      const q = { ...base, Pregunta: "", Opcion_A: "", Opcion_B: "", Opcion_C: "", Opcion_D: "", Explicacion: "", Tip: "", Contexto: "", Correcta: "" };
      blk.split("\n").map((l) => l.trim()).filter(Boolean).forEach((l) => {
        let m;
        if ((m = l.match(/^(P|PREGUNTA)\s*:\s*(.*)$/i))) q.Pregunta = m[2];
        else if ((m = l.match(/^([A-D])\s*[).:-]\s*(.*)$/i))) { let v = m[2]; if (/\*\s*$/.test(v)) { v = v.replace(/\s*\*\s*$/, ""); q.Correcta = m[1].toUpperCase(); } q["Opcion_" + m[1].toUpperCase()] = v; }
        else if ((m = l.match(/^(E|EXPLICACI[OÓ]N)\s*:\s*(.*)$/i))) q.Explicacion = m[2];
        else if ((m = l.match(/^(T|TIP|TRUCO)\s*:\s*(.*)$/i))) q.Tip = m[2];
        else if ((m = l.match(/^(R|RESPUESTA|CORRECTA)\s*:\s*([A-D])/i))) q.Correcta = m[2].toUpperCase();
        else if ((m = l.match(/^TEMA\s*:\s*(.*)$/i))) q.Tema = m[1];
        else if ((m = l.match(/^NIVEL\s*:\s*([1-3])/i))) q.Nivel = Number(m[1]);
        else if ((m = l.match(/^(CTX|CONTEXTO)\s*:\s*(.*)$/i))) q.Contexto = m[2];
        else if ((m = l.match(/^(AREA|ÁREA)\s*:\s*(mat|lec|soc|cie|ing)/i))) q.Area = m[2].toLowerCase();
        else if (q.Pregunta && !q.Opcion_A) q.Pregunta += "\n" + l;
        else if (q.Contexto && !q.Pregunta) q.Contexto += "\n" + l;
      });
      if (!q.Pregunta) return;
      if (!q.Opcion_A || !q.Opcion_B) errs.push(`Bloque ${bi + 1}: faltan opciones A y B.`);
      else if (!q.Correcta) errs.push(`Bloque ${bi + 1}: marca la correcta con * al final o escribe «R: B».`);
      else out.push(q);
    });
  } else {
    t.split("\n").forEach((line, li) => {
      if (!line.trim()) return;
      const c = line.split(line.includes("\t") ? "\t" : "|").map((s) => s.trim());
      if (/^pregunta$/i.test(c[0])) return;
      if (c.length < 6) { errs.push(`Línea ${li + 1}: se esperan al menos 6 columnas (Pregunta | A | B | C | D | Correcta).`); return; }
      const corr = (c[5] || "").toUpperCase().slice(0, 1);
      if (!"ABCD".includes(corr) || !corr) { errs.push(`Línea ${li + 1}: la columna «Correcta» debe ser A, B, C o D.`); return; }
      out.push({ ...base, Pregunta: c[0], Opcion_A: c[1], Opcion_B: c[2], Opcion_C: c[3], Opcion_D: c[4], Correcta: corr, Explicacion: c[6] || "", Tip: c[7] || "", Contexto: "" });
    });
  }
  return { out, errs };
}

export function MyQuestions() {
  const { myQuestions, user, saveQuestion, bulkQuestions, deleteQuestion } = useStore();
  const [f, setF] = useState(EMPTY);
  const [busy, setBusy] = useState(false);
  const [quick, setQuick] = useState("");
  const [qBase, setQBase] = useState({ Area: "mat", Tema: "m-porc", Competencia: "FE", Nivel: 2 });
  const [filter, setFilter] = useState("all"), [mineOnly, setMineOnly] = useState(false);
  const [collect, setCollect] = useState(null);
  const set = (k, v) => setF((x) => ({ ...x, [k]: v }));
  const setArea = (a) => setF((x) => ({ ...x, Area: a, Tema: topicsOf(a)[0]?.id || "", Competencia: areaOf(a).competencias[0].code }));
  const parsed = useMemo(() => parseQuick(quick, qBase), [quick, qBase]);
  const save = async (e) => {
    e.preventDefault(); setBusy(true);
    const r = await saveQuestion(f);
    setBusy(false);
    if (r.status === "success") setF({ ...EMPTY, Area: f.Area, Tema: f.Tema, Competencia: f.Competencia, Nivel: f.Nivel });
  };
  const sendQuick = async () => { if (!parsed.out.length) return; setBusy(true); const r = await bulkQuestions(parsed.out); setBusy(false); if (r.status === "success") setQuick(""); };
  const template = () => {
    const rows = ["Area,Competencia,Tema,Nivel,Contexto,Pregunta,Opcion_A,Opcion_B,Opcion_C,Opcion_D,Correcta,Explicacion,Tip,Etiquetas", 'mat,FE,m-porc,2,,"¿Cuánto es el 20 % de 150?",20,30,40,50,B,"150 × 0,2 = 30","10 % es correr la coma",porcentajes'];
    const url = URL.createObjectURL(new Blob(["﻿" + rows.join("\n")], { type: "text/csv" }));
    const el = document.createElement("a"); el.href = url; el.download = "plantilla-preguntas-quinientos.csv"; el.click(); URL.revokeObjectURL(url);
  };
  const shown = myQuestions.filter((q) => (filter === "all" || q.Area === filter) && (!mineOnly || String(q.Autor).toLowerCase() === String(user?.Email).toLowerCase()));
  const a = areaOf(f.Area);
  return (
    <div className="page" style={{ maxWidth: 1320 }}>
      <PageHead kicker="Se guardan en la hoja «Questions»" title="Mis preguntas" sub="Las preguntas que escribas aquí quedan en tu Google Sheet, las ven todos los profes y aparecen automáticamente en el banco, los juegos, las colecciones y los simulacros.">
        <button className="btn btn-ghost" onClick={template}><Download size={16} /> Plantilla CSV</button>
      </PageHead>
      {isDemo && <div className="demo-note">🧪 Modo demo: las preguntas se guardan solo en este navegador. Pega la URL de tu Apps Script en <code>src/api.js</code> para guardarlas en Google Sheets.</div>}
      <div className="myq-grid">
        <form className="card form" onSubmit={save} style={{ "--gc": a.color }}>
          <h3 className="row"><Plus size={18} /> {f.Id ? "Editar pregunta" : "Nueva pregunta"}</h3>
          <div className="form-row">
            <label><span>Prueba</span><select value={f.Area} onChange={(e) => setArea(e.target.value)}>{ALL_AREAS.map((x) => <option key={x.id} value={x.id}>{x.nombre}</option>)}</select></label>
            <label><span>Tema</span><select value={f.Tema} onChange={(e) => set("Tema", e.target.value)}>{topicsOf(f.Area).map((t) => <option key={t.id} value={t.id}>{t.nombre}</option>)}</select></label>
          </div>
          <div className="form-row">
            <label><span>{f.Area === "ing" ? "Parte" : "Competencia"}</span><select value={f.Competencia} onChange={(e) => set("Competencia", e.target.value)}>{a.competencias.map((c) => <option key={c.code} value={c.code}>{c.code} · {c.nombre}</option>)}</select></label>
            <label><span>Nivel</span><select value={f.Nivel} onChange={(e) => set("Nivel", Number(e.target.value))}><option value={1}>Básico</option><option value={2}>Medio</option><option value={3}>Avanzado</option></select></label>
          </div>
          <label><span>Contexto o texto (opcional: lectura, tabla, situación)</span><textarea rows={3} value={f.Contexto} onChange={(e) => set("Contexto", e.target.value)} placeholder="Pega aquí el texto, la situación o los datos que comparten varias preguntas…" /></label>
          <label><span>Enunciado</span><textarea required rows={3} value={f.Pregunta} onChange={(e) => set("Pregunta", e.target.value)} placeholder="Una tienda sube 20 % el precio y luego lo rebaja 20 %. El precio final…" /></label>
          {["A", "B", "C", "D"].map((k) => (
            <label key={k} className={`opt-in ${f.Correcta === k ? "ok" : ""}`}>
              <button type="button" className={`bub ${f.Correcta === k ? "ok" : ""}`} onClick={() => set("Correcta", k)} title="Marcar como correcta">{k}</button>
              <input required={k < "C"} value={f["Opcion_" + k]} onChange={(e) => set("Opcion_" + k, e.target.value)} placeholder={`Opción ${k}${k > "B" ? " (opcional en Inglés partes 1-5)" : ""}`} />
            </label>
          ))}
          <p className="small muted" style={{ margin: 0 }}>Toca la burbuja para marcar la correcta (ahora: <b>{f.Correcta}</b>).</p>
          <label><span>Explicación (se muestra al revelar)</span><textarea rows={2} value={f.Explicacion} onChange={(e) => set("Explicacion", e.target.value)} /></label>
          <label><span>Tip o truco</span><input value={f.Tip} onChange={(e) => set("Tip", e.target.value)} placeholder="Ej.: Subir y bajar el mismo % nunca regresa al inicio" /></label>
          <div className="row"><button className="btn btn-pencil" disabled={busy}>{busy ? "Guardando…" : f.Id ? "Guardar cambios" : "Guardar pregunta"}</button>{f.Id && <button type="button" className="btn btn-ghost" onClick={() => setF(EMPTY)}>Cancelar edición</button>}</div>
        </form>

        <div className="card form">
          <h3 className="row"><Upload size={18} /> Carga rápida</h3>
          <p className="small muted" style={{ margin: 0 }}>Pega muchas preguntas a la vez. Se detecta solo el formato: <b>bloques</b> (P:, A), B)… y * en la correcta) o <b>tabla</b> copiada de Excel/Sheets o separada por <code>|</code>.</p>
          <div className="form-row">
            <label><span>Prueba</span><select value={qBase.Area} onChange={(e) => setQBase({ ...qBase, Area: e.target.value, Tema: topicsOf(e.target.value)[0].id, Competencia: areaOf(e.target.value).competencias[0].code })}>{ALL_AREAS.map((x) => <option key={x.id} value={x.id}>{x.nombre}</option>)}</select></label>
            <label><span>Tema por defecto</span><select value={qBase.Tema} onChange={(e) => setQBase({ ...qBase, Tema: e.target.value })}>{topicsOf(qBase.Area).map((t) => <option key={t.id} value={t.id}>{t.nombre}</option>)}</select></label>
            <label><span>Nivel</span><select value={qBase.Nivel} onChange={(e) => setQBase({ ...qBase, Nivel: Number(e.target.value) })}><option value={1}>Básico</option><option value={2}>Medio</option><option value={3}>Avanzado</option></select></label>
          </div>
          <div className="row"><button type="button" className="btn btn-ghost btn-sm" onClick={() => setQuick(EJ_BLOQUE)}><FileText size={14} /> Ejemplo en bloques</button><button type="button" className="btn btn-ghost btn-sm" onClick={() => setQuick(EJ_TABLA)}><Table2 size={14} /> Ejemplo en tabla</button></div>
          <textarea rows={11} value={quick} onChange={(e) => setQuick(e.target.value)} placeholder={EJ_BLOQUE} style={{ fontFamily: "var(--f-m)", fontSize: ".85rem" }} />
          <code className="fmt">{"Formato en bloques (separa preguntas con ---):\nP: enunciado   A) …   B) … *   C) …   D) …\nE: explicación   T: truco   (opcionales: TEMA:, NIVEL:, CTX:, AREA:)\n\nFormato tabla: Pregunta | A | B | C | D | Correcta | Explicación | Tip"}</code>
          {(parsed.out.length > 0 || parsed.errs.length > 0) && (
            <div className="preview-list">
              {parsed.out.map((q, i) => <div key={i}>✅ <b>{q.Pregunta.slice(0, 90)}</b> → {q.Correcta}) {q["Opcion_" + q.Correcta]} <span className="muted">· {getTopic(q.Tema)?.nombre || q.Tema}</span></div>)}
              {parsed.errs.map((e, i) => <div key={"e" + i} className="err">⚠️ {e}</div>)}
            </div>
          )}
          <button type="button" className="btn btn-ink" onClick={sendQuick} disabled={busy || !parsed.out.length}>Subir {parsed.out.length || ""} preguntas</button>
        </div>
      </div>

      <div className="row between" style={{ marginTop: 30 }}>
        <h2 className="block-title" style={{ margin: 0 }}>Preguntas guardadas ({myQuestions.length})</h2>
        <div className="row">
          <div className="chips"><button className={filter === "all" ? "on" : ""} onClick={() => setFilter("all")}>Todas</button>{ALL_AREAS.map((x) => <button key={x.id} className={filter === x.id ? "on" : ""} style={{ "--fc": x.color }} onClick={() => setFilter(x.id)}>{x.corto}</button>)}</div>
          <label className="check"><input type="checkbox" checked={mineOnly} onChange={(e) => setMineOnly(e.target.checked)} />Solo mías</label>
          {shown.length > 0 && <button className="btn btn-ghost btn-sm" onClick={() => setCollect(shown.map((q) => "own-" + q.Id))}><FolderPlus size={14} /> Todas a colección</button>}
        </div>
      </div>
      <div style={{ display: "flex", flexDirection: "column", gap: 8, marginTop: 14 }}>
        {shown.length === 0 && <div className="empty">Aún no hay preguntas aquí. ¡Escribe la primera o pega varias con la carga rápida!</div>}
        {shown.map((r) => { const q = fromSheet(r); const ar = areaOf(q.area); const mine = String(r.Autor).toLowerCase() === String(user?.Email).toLowerCase() || user?.Rol === "admin"; return (
          <article key={r.Id} className="myq-item">
            <span className="area-dot" style={{ "--gc": ar.color }}>{ar.glyph}</span>
            <div><b>{q.q}</b><small>{getTopic(q.t)?.nombre || q.t} · {q.c} · ✅ {L[q.k]}) {q.o[q.k]} · {r.Autor}</small></div>
            <button className="icon-btn" title="Agregar a colección" onClick={() => setCollect([q.id])}><FolderPlus size={16} /></button>
            {mine ? <div className="row" style={{ gap: 6 }}>
              <button className="icon-btn" title="Editar" onClick={() => { setF({ ...EMPTY, ...r, Nivel: Number(r.Nivel) || 2 }); window.scrollTo({ top: 0, behavior: "smooth" }); }}><Pencil size={16} /></button>
              <button className="icon-btn danger" title="Borrar" onClick={() => confirm("¿Borrar esta pregunta?") && deleteQuestion(r.Id)}><Trash2 size={16} /></button></div> : <span />}
          </article>); })}
      </div>
      <CollectModal ids={collect} onClose={() => setCollect(null)} />
    </div>
  );
}
