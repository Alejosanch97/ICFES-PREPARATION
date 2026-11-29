import { createContext, useCallback, useContext, useEffect, useState } from "react";
import { Navigate, useLocation } from "react-router-dom";
import { apiGet, apiPost } from "./api";

const Ctx = createContext(null);
const KEY = "qn_session";
const CACHE = "qn_boot";

const parseCol = (c) => {
  let items = [];
  try { items = JSON.parse(c.Items_JSON || "[]"); } catch { items = []; }
  return { ...c, items, Compartida: c.Compartida === true || String(c.Compartida).toUpperCase() === "TRUE" };
};

export function StoreProvider({ children }) {
  const [session, setSession] = useState(() => {
    try { const s = JSON.parse(localStorage.getItem(KEY) || "null"); return s && s.exp > Date.now() ? s : null; } catch { return null; }
  });
  // arranque instantáneo: lo último que se descargó queda en caché local
  const boot = (() => { try { return JSON.parse(localStorage.getItem(CACHE) || "null") || {}; } catch { return {}; } })();
  const [myQuestions, setMyQuestions] = useState(boot.questions || []);
  const [collections, setCollections] = useState((boot.collections || []).map(parseCol));
  const [syncing, setSyncing] = useState(false);
  const [toast, setToast] = useState(null);

  const notify = useCallback((msg, kind = "ok") => { setToast({ msg, kind, t: Date.now() }); }, []);
  useEffect(() => { if (!toast) return; const t = setTimeout(() => setToast(null), 3200); return () => clearTimeout(t); }, [toast]);

  const login = async (email, password) => {
    const r = await apiPost({ action: "login", email, password });
    if (r.status !== "success") throw new Error(r.message || "No se pudo entrar");
    const s = { token: r.token, user: r.user, exp: Date.now() + 7 * 24 * 3600e3 };
    localStorage.setItem(KEY, JSON.stringify(s));
    setSession(s);
    return s;
  };
  const logout = () => { localStorage.removeItem(KEY); localStorage.removeItem(CACHE); setSession(null); setMyQuestions([]); setCollections([]); };

  const refresh = useCallback(async () => {
    if (!session) return;
    setSyncing(true);
    try {
      const r = await apiGet({ action: "bootstrap", token: session.token });
      if (r.status === "success") {
        setMyQuestions(r.questions || []);
        setCollections((r.collections || []).map(parseCol));
        try { localStorage.setItem(CACHE, JSON.stringify({ questions: r.questions || [], collections: r.collections || [] })); } catch { /* lleno */ }
      } else if (/token|sesi/i.test(r.message || "")) logout();
    } catch { /* sin conexión: seguimos con la caché */ }
    setSyncing(false);
  }, [session]); // eslint-disable-line

  useEffect(() => { refresh(); }, [refresh]);

  const token = session?.token;
  const post = async (payload, okMsg) => {
    const r = await apiPost({ ...payload, token }).catch((e) => ({ status: "error", message: e.message }));
    if (r.status === "success") { if (okMsg) notify(okMsg); } else notify(r.message || "Error", "bad");
    return r;
  };

  /* ---- preguntas propias (UI optimista) ---- */
  const saveQuestion = async (q) => {
    const r = await post({ action: "question_save", question: q }, q.Id ? "Pregunta actualizada" : "Pregunta guardada en tu hoja");
    if (r.status === "success") refresh();
    return r;
  };
  const bulkQuestions = async (list) => {
    const r = await post({ action: "question_bulk", questions: list }, `${list.length} preguntas cargadas`);
    if (r.status === "success") refresh();
    return r;
  };
  const deleteQuestion = async (id) => {
    setMyQuestions((qs) => qs.filter((q) => q.Id !== id));
    const r = await post({ action: "question_delete", id }, "Pregunta borrada");
    refresh();
    return r;
  };

  /* ---- colecciones ---- */
  const saveCollection = async (c) => {
    const tmp = { ...c, Id: c.Id || "tmp-" + Date.now(), Email: session?.user?.Email };
    setCollections((cs) => (c.Id ? cs.map((x) => (x.Id === c.Id ? { ...x, ...tmp } : x)) : [...cs, tmp]));
    const r = await post({ action: "collection_save", collection: c }, c.Id ? "Colección actualizada" : "Colección creada");
    refresh();
    return r;
  };
  const deleteCollection = async (id) => {
    setCollections((cs) => cs.filter((c) => c.Id !== id));
    const r = await post({ action: "collection_delete", id }, "Colección borrada");
    refresh();
    return r;
  };
  const addToCollection = async (colId, ids) => {
    const c = collections.find((x) => x.Id === colId);
    if (!c) return;
    const items = [...c.items, ...ids.filter((i) => !c.items.includes(i))];
    return saveCollection({ ...c, items });
  };

  const logClass = (entry) => post({ action: "log_save", entry }, "Clase registrada en tu diario");
  const saveScore = (score) => apiPost({ action: "score_save", token, score }).catch(() => {});
  const saveSimulacro = (simulacro) => post({ action: "simulacro_save", simulacro }, "Simulacro guardado");

  return (
    <Ctx.Provider value={{ session, user: session?.user, token, login, logout, refresh, syncing, myQuestions, collections, saveQuestion, bulkQuestions, deleteQuestion, saveCollection, deleteCollection, addToCollection, logClass, saveScore, saveSimulacro, notify, toast }}>
      {children}
    </Ctx.Provider>
  );
}

export const useStore = () => useContext(Ctx);

export function RequireAuth({ children }) {
  const { session } = useStore();
  const loc = useLocation();
  if (!session) return <Navigate to="/login" state={{ from: loc.pathname }} replace />;
  return children;
}
