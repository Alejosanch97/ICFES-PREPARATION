/* =====================================================================
   QUINIENTOS · conexión con Google Apps Script
   👉 Pega aquí la URL de tu Web App (termina en /exec)
      o configúrala en Vercel/Netlify como VITE_SCRIPT_URL.
   ===================================================================== */
export const SCRIPT_URL = "https://script.google.com/macros/s/AKfycbwVAqsd1zO0IcOVPi49OZPpdgmPRw3UMZBl21T0kbvDqFZwIUdvckys6YW1YViAmj2l/exec";

const URL_ = (import.meta.env.VITE_SCRIPT_URL || SCRIPT_URL || "").trim();
export const isDemo = !URL_;

/* GET: lectura simple con query params (sin headers = sin preflight CORS) */
export async function apiGet(params) {
  if (isDemo) return demo.get(params);
  const qs = new URLSearchParams(params).toString();
  const res = await fetch(`${URL_}?${qs}`, { method: "GET", redirect: "follow" });
  return res.json();
}

/* POST: el body va como texto plano → sin preflight CORS */
export async function apiPost(payload) {
  if (isDemo) return demo.post(payload);
  const res = await fetch(URL_, { method: "POST", redirect: "follow", body: JSON.stringify(payload) });
  return res.json();
}

/* ---------------------------------------------------------------------
   MODO DEMO: si SCRIPT_URL está vacío, todo funciona con localStorage.
   Login demo → usuario: profe@quinientos.app · clave: icfes500
   ------------------------------------------------------------------- */
const LS = (k, v) => {
  try {
    if (v === undefined) return JSON.parse(localStorage.getItem(k) || "null");
    localStorage.setItem(k, JSON.stringify(v));
  } catch { return null; }
};
const uid = (p) => p + Date.now().toString(36).toUpperCase() + Math.floor(Math.random() * 1296).toString(36).toUpperCase();
const demo = {
  async get(p) {
    const qs = LS("qn_demo_q") || [];
    const cols = LS("qn_demo_c") || [];
    if (p.action === "bootstrap") return { status: "success", questions: qs, collections: cols };
    if (p.action === "questions") return { status: "success", questions: qs };
    if (p.action === "collections") return { status: "success", collections: cols };
    if (p.action === "log") return { status: "success", log: LS("qn_demo_log") || [] };
    if (p.action === "scores") return { status: "success", scores: LS("qn_demo_scores") || [] };
    if (p.action === "simulacros") return { status: "success", simulacros: LS("qn_demo_sim") || [] };
    return { status: "success", demo: true };
  },
  async post(p) {
    if (p.action === "login") {
      if (String(p.email).trim().toLowerCase() === "profe@quinientos.app" && p.password === "icfes500")
        return { status: "success", token: "demo", user: { Nombre: "Profe Demo", Email: "profe@quinientos.app", Rol: "admin", Areas: "mat,lec,soc,cie,ing" } };
      return { status: "error", message: "Correo o contraseña incorrectos (demo: profe@quinientos.app / icfes500)" };
    }
    const q = LS("qn_demo_q") || [];
    const now = new Date().toISOString();
    if (p.action === "question_save") {
      const item = { ...p.question, Id: p.question.Id || uid("Q"), Autor: "profe@quinientos.app", Activa: true, Actualizado: now };
      if (!item.Creado) item.Creado = now;
      const i = q.findIndex((x) => x.Id === item.Id);
      if (i >= 0) q[i] = { ...q[i], ...item }; else q.push(item);
      LS("qn_demo_q", q);
      return { status: "success", question: item };
    }
    if (p.action === "question_bulk") {
      const items = (p.questions || []).map((x, i) => ({ ...x, Id: uid("Q") + i, Autor: "profe@quinientos.app", Activa: true, Creado: now }));
      LS("qn_demo_q", q.concat(items));
      return { status: "success", saved: items.length, ids: items.map((x) => x.Id) };
    }
    if (p.action === "question_delete") { LS("qn_demo_q", q.filter((x) => x.Id !== p.id)); return { status: "success" }; }
    const cols = LS("qn_demo_c") || [];
    if (p.action === "collection_save") {
      const c = p.collection;
      const item = { Id: c.Id || uid("C"), Nombre: c.Nombre, Area: c.Area || "", Descripcion: c.Descripcion || "", Items_JSON: JSON.stringify(c.items || []), Color: c.Color || "", Compartida: !!c.Compartida, Email: "profe@quinientos.app", Actualizado: now };
      const i = cols.findIndex((x) => x.Id === item.Id);
      if (i >= 0) cols[i] = { ...cols[i], ...item }; else cols.push({ ...item, Creado: now });
      LS("qn_demo_c", cols);
      return { status: "success", collection: item };
    }
    if (p.action === "collection_delete") { LS("qn_demo_c", cols.filter((x) => x.Id !== p.id)); return { status: "success" }; }
    const push = (key, obj) => { const arr = LS(key) || []; arr.push({ ...obj, Fecha: now }); LS(key, arr.slice(-200)); return { status: "success" }; };
    if (p.action === "log_save") return push("qn_demo_log", { ...p.entry, Id: uid("L") });
    if (p.action === "score_save") return push("qn_demo_scores", { ...p.score, Id: uid("S") });
    if (p.action === "simulacro_save") return push("qn_demo_sim", { ...p.simulacro, Id: uid("M") });
    if (p.action === "password_change") return { status: "error", message: "En modo demo no se puede cambiar la contraseña." };
    return { status: "error", message: "Acción desconocida" };
  },
};
