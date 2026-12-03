import { useEffect, useMemo, useState } from "react";
import { Search, Star, Maximize2, RotateCw, Shuffle, X, ChevronLeft, ChevronRight } from "lucide-react";
import { TIPS, TIP_TYPES } from "../data/tips";
import { AREAS, ALL_AREAS, areaOf } from "../data/areas";
import { getTopic } from "../data/topics";
import { TipVisual } from "../components/TipVisual";

const FAV = "qn_fav_tips";
const areaName = (id) => (id === "gen" ? "General" : areaOf(id).nombre);
const areaColor = (id) => (id === "gen" ? "#1f2328" : areaOf(id).color);

function TipCard({ t, fav, onFav, onProject }) {
  const [flip, setFlip] = useState(false);
  const c = TIP_TYPES[t.tipo].c;
  return (
    <div className={`tip ${flip ? "flip" : ""}`}>
      <div className="tip-inner">
        <div className="tip-face" style={{ borderTop: `6px solid ${areaColor(t.area)}` }}>
          <div className="tt"><span className="pill" style={{ "--pc": c }}>{TIP_TYPES[t.tipo].n}</span><span className="small muted">{areaName(t.area)}</span></div>
          <h3>{t.titulo}</h3>
          <div className="tip-frase" style={{ "--tc": c }}>{t.frase}</div>
          {t.visual && <TipVisual k={t.visual} />}
          <div className="tip-acts">
            <button onClick={() => setFlip(true)}><RotateCw size={13} /> Explicación</button>
            <button onClick={() => onProject(t)}><Maximize2 size={13} /> Proyectar</button>
            <button onClick={() => onFav(t.id)} style={{ color: fav ? "#d29c00" : undefined }}><Star size={13} fill={fav ? "#f2b705" : "none"} /> {fav ? "Favorito" : "Guardar"}</button>
          </div>
        </div>
        <div className="tip-face tip-back">
          <h3 style={{ color: "#f2b705" }}>{t.frase}</h3>
          <p>{t.explica}</p>
          {t.ejemplo && <p className="ej">Ejemplo: {t.ejemplo}</p>}
          {t.tema && getTopic(t.tema) && <p className="small" style={{ opacity: .7 }}>Tema: {getTopic(t.tema).nombre}</p>}
          <div className="tip-acts"><button onClick={() => setFlip(false)}><RotateCw size={13} /> Volver</button><button onClick={() => onProject(t)}><Maximize2 size={13} /> Proyectar</button></div>
        </div>
      </div>
    </div>
  );
}

export function Trucoteca() {
  const [area, setArea] = useState("all");
  const [tipo, setTipo] = useState("all");
  const [q, setQ] = useState("");
  const [onlyFav, setOnlyFav] = useState(false);
  const [fav, setFav] = useState(() => { try { return JSON.parse(localStorage.getItem(FAV) || "[]"); } catch { return []; } });
  const [proj, setProj] = useState(null);
  const toggleFav = (id) => setFav((f) => { const n = f.includes(id) ? f.filter((x) => x !== id) : [...f, id]; localStorage.setItem(FAV, JSON.stringify(n)); return n; });
  const list = useMemo(() => TIPS.filter((t) => (area === "all" || t.area === area) && (tipo === "all" || t.tipo === tipo) && (!onlyFav || fav.includes(t.id)) &&
    (!q || (t.titulo + t.frase + t.explica + t.ejemplo).toLowerCase().includes(q.toLowerCase()))), [area, tipo, q, onlyFav, fav]);
  const idx = proj ? list.findIndex((x) => x.id === proj.id) : -1;
  useEffect(() => {
    if (!proj) return;
    const k = (e) => { if (e.key === "Escape") setProj(null); if (e.key === "ArrowRight" && idx < list.length - 1) setProj(list[idx + 1]); if (e.key === "ArrowLeft" && idx > 0) setProj(list[idx - 1]); };
    window.addEventListener("keydown", k); return () => window.removeEventListener("keydown", k);
  }, [proj, idx, list]);
  return (
    <div className="page">
      <section className="tips-hero">
        {["Coca con Hielo", "PV = nRT", "P de Podio", "FAPA", "VSH", "PMAT", "TUtela", "Sube sobre corre", "ES · COMO · VIVE"].map((w, i) => <span key={w} className="floating" style={{ top: `${(i * 23) % 90}%`, left: `${(i * 31) % 95}%`, animationDelay: `${-i * 2}s` }}>{w}</span>)}
        <span className="kicker" style={{ color: "rgba(243,240,230,.6)" }}>{TIPS.length} trucos · mnemotecnias · atajos · descarte · trampas</span>
        <h1>La Trucoteca</h1>
        <p>Frases pegajosas, atajos de cálculo y estrategias para descartar opciones. Voltea las tarjetas para ver la explicación, proyéctalas en el tablero y guarda tus favoritas.</p>
        <button className="btn btn-pencil" onClick={() => setProj(list[Math.floor(Math.random() * list.length)])} disabled={!list.length}><Shuffle size={16} /> Truco al azar para la clase</button>
      </section>
      <div className="bank-bar">
        <Search size={18} /><input className="inp" placeholder="Busca: seno, tutela, conectores, moles…" value={q} onChange={(e) => setQ(e.target.value)} />
        <label className="check"><input type="checkbox" checked={onlyFav} onChange={(e) => setOnlyFav(e.target.checked)} />Solo favoritos ({fav.length})</label>
      </div>
      <div className="row" style={{ marginBottom: 10 }}>
        <div className="chips"><button className={area === "all" ? "on" : ""} onClick={() => setArea("all")}>Todas</button><button className={area === "gen" ? "on" : ""} onClick={() => setArea("gen")}>Generales</button>
          {ALL_AREAS.map((a) => <button key={a.id} className={area === a.id ? "on" : ""} style={{ "--fc": a.color }} onClick={() => setArea(a.id)}>{a.nombre}</button>)}</div>
      </div>
      <div className="row" style={{ marginBottom: 20 }}>
        <div className="chips"><button className={tipo === "all" ? "on" : ""} onClick={() => setTipo("all")}>Todos los tipos</button>
          {Object.entries(TIP_TYPES).map(([k, v]) => <button key={k} className={tipo === k ? "on" : ""} style={{ "--fc": v.c }} onClick={() => setTipo(k)}>{v.n}</button>)}</div>
        <span className="muted small">{list.length} trucos</span>
      </div>
      {list.length ? <div className="tips-grid">{list.map((t) => <TipCard key={t.id} t={t} fav={fav.includes(t.id)} onFav={toggleFav} onProject={setProj} />)}</div> : <div className="empty">No hay trucos con esos filtros.</div>}

      {proj && (
        <div className="tip-project">
          <button className="stage-btn" style={{ position: "absolute", top: 18, right: 18 }} onClick={() => setProj(null)}><X size={16} /> Cerrar</button>
          <span className="pill" style={{ "--pc": "#f2b705", marginBottom: 18 }}>{TIP_TYPES[proj.tipo].n} · {areaName(proj.area)}</span>
          <h2 key={proj.id} style={{ animation: "slidein .4s" }}>{proj.frase}</h2>
          {proj.visual && <TipVisual k={proj.visual} />}
          <p>{proj.explica}</p>
          {proj.ejemplo && <p style={{ color: "#f2b705", fontFamily: "var(--f-r)", fontStyle: "italic" }}>{proj.ejemplo}</p>}
          <div className="row" style={{ marginTop: 20 }}>
            <button className="stage-btn" disabled={idx <= 0} onClick={() => setProj(list[idx - 1])}><ChevronLeft size={16} /> Anterior</button>
            <button className="stage-btn" onClick={() => setProj(list[Math.floor(Math.random() * list.length)])}><Shuffle size={16} /> Al azar</button>
            <button className="stage-btn" disabled={idx >= list.length - 1} onClick={() => setProj(list[idx + 1])}>Siguiente <ChevronRight size={16} /></button>
          </div>
        </div>
      )}
    </div>
  );
}
