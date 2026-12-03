import { useEffect, useMemo, useState } from "react";
import { useNavigate, useSearchParams } from "react-router-dom";
import { Search, FolderPlus, Gamepad2, X, Download } from "lucide-react";
import { AREAS, ALL_AREAS, areaOf } from "../data/areas";
import { topicsOf } from "../data/topics";
import { useBank, filterBank } from "../data/bank";
import { QuestionCard, ProjectedQuestion } from "../components/Question";
import { CollectModal } from "../components/Picker";
import { PageHead, L } from "../components/ui";

const PAGE = 15;

export function BankPage() {
  const [sp] = useSearchParams();
  const nav = useNavigate();
  const [area, setArea] = useState(sp.get("area") || "mat");
  const [temas, setTemas] = useState([]), [comps, setComps] = useState([]), [niveles, setNiveles] = useState([]);
  const [text, setText] = useState(""), [onlyMine, setOnlyMine] = useState(false), [onlyReal, setOnlyReal] = useState(false), [mode, setMode] = useState("practice");
  const [page, setPage] = useState(1);
  const [sel, setSel] = useState([]);
  const [collect, setCollect] = useState(null);
  const [proj, setProj] = useState(null);
  const bank = useBank([area]);
  const a = areaOf(area);
  useEffect(() => { setTemas([]); setComps([]); setPage(1); }, [area]);
  useEffect(() => setPage(1), [temas, comps, niveles, text, onlyMine]);
  const list = useMemo(() => filterBank(bank.items, { temas, comps, niveles, text, onlyMine, onlyReal }), [bank.items, temas, comps, niveles, text, onlyMine, onlyReal]);
  const cnt = (fn) => bank.items.filter(fn).length;
  const tog = (arr, set, v) => set(arr.includes(v) ? arr.filter((x) => x !== v) : [...arr, v]);
  const shown = list.slice((page - 1) * PAGE, page * PAGE);
  const pages = Math.ceil(list.length / PAGE);
  const play = () => { sessionStorage.setItem("qn_play_ids", JSON.stringify(sel)); nav("/jugar/millonario?sel=1"); };
  const exportCsv = () => {
    const rows = [["Area", "Tema", "Competencia", "Nivel", "Pregunta", "A", "B", "C", "D", "Correcta", "Explicacion", "Tip"]].concat(
      list.map((q) => [q.area, q.t, q.c, q.n, q.q, q.o[0], q.o[1], q.o[2] || "", q.o[3] || "", L[q.k], q.e, q.h || ""]));
    const csv = rows.map((r) => r.map((c) => `"${String(c ?? "").replace(/"/g, '""')}"`).join(",")).join("\n");
    const url = URL.createObjectURL(new Blob(["﻿" + csv], { type: "text/csv" }));
    const el = document.createElement("a"); el.href = url; el.download = `banco-${area}.csv`; el.click(); URL.revokeObjectURL(url);
  };
  return (
    <div className="page" style={{ maxWidth: 1400 }}>
      <PageHead kicker="Banco de preguntas tipo ICFES" title="Banco de preguntas" sub="Filtra por prueba, tema, competencia y nivel. Practica, revela la respuesta con su explicación y tip, proyecta en el tablero o arma colecciones para tus juegos." color={a.color}>
        <button className="btn btn-ghost" onClick={exportCsv}><Download size={16} /> Exportar CSV</button>
      </PageHead>
      <div className="chips" style={{ marginBottom: 16 }}>{ALL_AREAS.map((x) => <button key={x.id} className={area === x.id ? "on" : ""} style={{ "--fc": x.color }} onClick={() => setArea(x.id)}>{x.nombre}</button>)}</div>
      <div className="bank-layout">
        <aside className="filters">
          <div className="card"><h4>Tema</h4><div className="filter-list">{topicsOf(area).map((t) => <label key={t.id}><input type="checkbox" checked={temas.includes(t.id)} onChange={() => tog(temas, setTemas, t.id)} />{t.nombre}<small>{cnt((q) => q.t === t.id)}</small></label>)}</div></div>
          <div className="card"><h4>{area === "ing" ? "Parte" : "Competencia"}</h4><div className="filter-list">{a.competencias.map((c) => <label key={c.code}><input type="checkbox" checked={comps.includes(c.code)} onChange={() => tog(comps, setComps, c.code)} />{c.nombre}<small>{cnt((q) => q.c === c.code)}</small></label>)}</div></div>
          <div className="card"><h4>Nivel</h4><div className="filter-list">{[1, 2, 3].map((n) => <label key={n}><input type="checkbox" checked={niveles.includes(n)} onChange={() => tog(niveles, setNiveles, n)} />{["", "Básico", "Medio", "Avanzado"][n]}<small>{cnt((q) => q.n === n)}</small></label>)}</div>
            <label className="check" style={{ marginTop: 10 }}><input type="checkbox" checked={onlyMine} onChange={(e) => setOnlyMine(e.target.checked)} />Solo preguntas de profes</label>
            <label className="check"><input type="checkbox" checked={onlyReal} onChange={(e) => setOnlyReal(e.target.checked)} />Solo «tipo examen real» ({cnt((q) => q.r)})</label></div>
        </aside>
        <div>
          <div className="bank-bar">
            <Search size={18} /><input className="inp" placeholder="Buscar palabras en la pregunta u opciones…" value={text} onChange={(e) => setText(e.target.value)} />
            <div className="seg"><button className={mode === "practice" ? "on" : ""} onClick={() => setMode("practice")}>Practicar</button><button className={mode === "answers" ? "on" : ""} onClick={() => setMode("answers")}>Ver respuestas</button></div>
            <span className="small muted">{bank.loading ? "Cargando…" : `${list.length} preguntas`}</span>
            <button className="btn btn-ghost btn-sm" onClick={() => setSel([...new Set([...sel, ...shown.map((q) => q.id)])])}>Seleccionar página</button>
          </div>
          <div className="bank-list">
            {shown.map((q, i) => <QuestionCard key={q.id + mode} q={q} ctx={bank.ctx} index={(page - 1) * PAGE + i + 1} mode={mode} onCollect={setCollect} onProject={(x) => setProj(list.indexOf(x))} selected={sel.includes(q.id)} onSelect={(x) => tog(sel, setSel, x.id)} />)}
            {!bank.loading && !list.length && <div className="empty">No hay preguntas con esos filtros.</div>}
          </div>
          {pages > 1 && (
            <div className="row mid" style={{ marginTop: 20 }}>
              <button className="btn btn-ghost btn-sm" disabled={page === 1} onClick={() => { setPage(page - 1); window.scrollTo(0, 0); }}>← Anterior</button>
              <span className="mono">{page} / {pages}</span>
              <button className="btn btn-ghost btn-sm" disabled={page === pages} onClick={() => { setPage(page + 1); window.scrollTo(0, 0); }}>Siguiente →</button>
            </div>
          )}
        </div>
      </div>
      {sel.length > 0 && (
        <div className="sel-bar"><b>{sel.length} seleccionadas</b>
          <button className="btn btn-pencil btn-sm" onClick={() => setCollect(sel)}><FolderPlus size={14} /> A colección</button>
          <button className="btn btn-sm" onClick={play}><Gamepad2 size={14} /> Jugar con estas</button>
          <button className="btn btn-chalk btn-sm" onClick={() => setSel([])}><X size={14} /></button></div>
      )}
      <CollectModal ids={collect} onClose={() => { setCollect(null); }} />
      {proj != null && list[proj] && <ProjectedQuestion q={list[proj]} ctx={bank.ctx} onClose={() => setProj(null)} onPrev={proj > 0 ? () => setProj(proj - 1) : null} onNext={proj < list.length - 1 ? () => setProj(proj + 1) : null} />}
    </div>
  );
}
