/* =====================================================================
   REPASAR MIS ERRORES · repetición espaciada (sistema de cajas de Leitner)
   Cada pregunta fallada entra a la caja 0 y vuelve a aparecer al día siguiente.
   Si se acierta, sube de caja y se aleja: 1 → 3 → 7 → 14 → 30 días.
   Si se falla, vuelve a la caja 0. Al acertar en la última caja, se da por dominada.
   Se guarda en este navegador (localStorage).
   ===================================================================== */
const KEY = "qn_repaso";
export const INTERVALOS = [1, 3, 7, 14, 30];
const DAY = 864e5;
const load = () => { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch { return {}; } };
const save = (m) => { try { localStorage.setItem(KEY, JSON.stringify(m)); window.dispatchEvent(new Event("qn-repaso")); } catch { /* sin espacio */ } };
export const hoy = () => { const d = new Date(); d.setHours(0, 0, 0, 0); return d.getTime(); };

export function addErrors(qs, origen = "") {
  const m = load(); let n = 0;
  qs.forEach((q) => {
    if (!q?.id) return;
    const prev = m[q.id];
    m[q.id] = { id: q.id, area: q.area, box: 0, due: hoy() + DAY, fallos: (prev?.fallos || 0) + 1, origen: origen || prev?.origen || "", added: prev?.added || Date.now() };
    if (!prev) n++;
  });
  save(m); return n;
}
export function grade(id, ok) {
  const m = load(); const it = m[id]; if (!it) return null;
  if (ok) {
    if (it.box >= INTERVALOS.length - 1) { delete m[id]; save(m); return "dominada"; }
    it.box += 1; it.due = hoy() + INTERVALOS[it.box] * DAY;
  } else { it.box = 0; it.due = hoy() + DAY; it.fallos += 1; }
  save(m); return it.box;
}
export const remove = (id) => { const m = load(); delete m[id]; save(m); };
export const clearAll = () => save({});
export const all = () => Object.values(load());
export const dueNow = () => all().filter((x) => x.due <= Date.now());
export const dueCount = () => dueNow().length;
