/* =====================================================================
   BANCO DE PREGUNTAS · carga perezosa por área (cada JSON es un chunk)
   Formato compacto de cada ítem:
     id, c (competencia), t (tema), n (nivel 1-3), q (enunciado),
     o (opciones), k (índice correcto), e (explicación), h (tip),
     x (id de contexto/texto), g (gráfica/tabla para dibujar)
   ===================================================================== */
import { useEffect, useMemo, useState } from "react";
import { useStore } from "../../store";

const loaders = {
  mat: () => import("./mat.json"),
  lec: () => import("./lec.json"),
  soc: () => import("./soc.json"),
  cie: () => import("./cie.json"),
  ing: () => import("./ing.json"),
  unal: () => import("./unal.json"),
};
export const AREA_IDS = Object.keys(loaders);

const cache = {};
const pending = {};
export function loadArea(a) {
  if (cache[a]) return Promise.resolve(cache[a]);
  if (!pending[a]) {
    pending[a] = loaders[a]().then((m) => {
      const d = m.default || m;
      const items = d.items.map((it) => ({ ...it, area: a }));
      cache[a] = { items, ctx: d.ctx || {} };
      return cache[a];
    });
  }
  return pending[a];
}
export const loadAll = () => Promise.all(AREA_IDS.map(loadArea));

/* Convierte una fila de la hoja "Questions" al mismo formato */
export function fromSheet(r) {
  const opts = ["A", "B", "C", "D"].map((L) => String(r["Opcion_" + L] ?? "").trim());
  const keep = opts.map((o, i) => [o, i]).filter(([o]) => o !== "");
  const correct = Math.max(0, "ABCD".indexOf(String(r.Correcta || "A").toUpperCase()));
  const k = Math.max(0, keep.findIndex(([, i]) => i === correct));
  return {
    id: "own-" + r.Id, sheetId: r.Id, own: true, area: String(r.Area || "mat"), c: r.Competencia || "", t: r.Tema || "",
    n: Number(r.Nivel) || 2, q: String(r.Pregunta || ""), o: keep.map(([o]) => o), k, e: r.Explicacion || "", h: r.Tip || "",
    cx: r.Contexto ? String(r.Contexto) : "", autor: r.Autor || "", tags: r.Etiquetas || "",
  };
}

/* Hook: carga las áreas pedidas y mezcla las preguntas propias */
export function useBank(areas = AREA_IDS, { includeMine = true } = {}) {
  const { myQuestions } = useStore();
  const key = areas.join(",");
  const [state, setState] = useState(() => ({ loading: !areas.every((a) => cache[a]) }));
  useEffect(() => {
    let alive = true;
    Promise.all(areas.map(loadArea)).then(() => alive && setState({ loading: false }));
    return () => { alive = false; };
  }, [key]); // eslint-disable-line
  return useMemo(() => {
    const items = [], ctx = {};
    areas.forEach((a) => { if (cache[a]) { items.push(...cache[a].items); Object.assign(ctx, cache[a].ctx); } });
    const mine = includeMine ? myQuestions.map(fromSheet).filter((q) => areas.includes(q.area)) : [];
    const all = [...mine, ...items];
    const byId = Object.fromEntries(all.map((q) => [q.id, q]));
    return { loading: state.loading, items: all, ctx, byId, mine };
  }, [state.loading, key, myQuestions, includeMine]); // eslint-disable-line
}

/* Texto/contexto asociado a una pregunta (del banco o propio) */
export function contextOf(q, ctx) {
  if (q.cx) return { ti: "Contexto", b: q.cx, ty: "texto" };
  if (q.x && ctx[q.x]) return ctx[q.x];
  if (q.x) { for (const a of AREA_IDS) if (cache[a]?.ctx[q.x]) return cache[a].ctx[q.x]; }
  return null;
}

/* utilidades */
export function shuffle(arr, seed = Date.now()) {
  const a = arr.slice(); let s = seed % 2147483647 || 1;
  const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
  return a;
}
export function filterBank(items, { areas, temas, comps, niveles, text, onlyMine, onlyReal } = {}) {
  const t = (text || "").trim().toLowerCase();
  return items.filter((q) =>
    (!areas?.length || areas.includes(q.area)) && (!temas?.length || temas.includes(q.t)) && (!comps?.length || comps.includes(q.c)) &&
    (!niveles?.length || niveles.includes(q.n)) && (!onlyMine || q.own) && (!onlyReal || q.r) && (!t || (q.q + " " + q.o.join(" ")).toLowerCase().includes(t)));
}
