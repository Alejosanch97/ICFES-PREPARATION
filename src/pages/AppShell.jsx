import { useEffect, useState } from "react";
import { NavLink, Outlet, useLocation, useNavigate } from "react-router-dom";
import { LayoutDashboard, Sparkles, FlaskConical, Gamepad2, Library, PencilLine, Layers, Timer, Gauge, FileText, Repeat, LogOut, Menu, X, RefreshCw } from "lucide-react";
import { useStore } from "../store";
import { isDemo } from "../api";
import { Brand, Toast } from "../components/ui";
import { AREAS, ALL_AREAS } from "../data/areas";
import { dueCount } from "../data/repaso";

export function AppShell() {
  const { user, logout, syncing, refresh } = useStore();
  const [open, setOpen] = useState(false);
  const loc = useLocation();
  const nav = useNavigate();
  useEffect(() => { setOpen(false); window.scrollTo(0, 0); }, [loc.pathname]);
  const first = (user?.Nombre || "Profe").split(" ")[0];
  const [due, setDue] = useState(dueCount);
  useEffect(() => { const f = () => setDue(dueCount()); window.addEventListener("qn-repaso", f); return () => window.removeEventListener("qn-repaso", f); }, []);
  return (
    <div className={`shell ${open ? "open" : ""}`}>
      <aside className="side">
        <button className="side-brand" onClick={() => nav("/app")}><Brand light /></button>
        <div className="side-user">
          <span className="avatar">{first[0]}</span>
          <div><b>{user?.Nombre || "Profe"}</b><small>{isDemo ? "Modo demo (navegador)" : user?.Rol === "admin" ? "Administrador" : "Docente"}</small></div>
        </div>
        <nav>
          <NavLink end to="/app"><LayoutDashboard size={18} /> Panel</NavLink>
          <span className="side-label">Las 5 pruebas + UNAL</span>
          <div className="side-areas" style={{ display: "flex", flexDirection: "column", gap: 2 }}>
            {ALL_AREAS.map((a) => (
              <NavLink key={a.id} to={`/app/area/${a.id}`} style={{ "--gc": a.color }}><span className="dot">{a.glyph}</span>{a.nombre}</NavLink>
            ))}
          </div>
          <span className="side-label">Para la clase</span>
          <NavLink to="/app/trucos"><Sparkles size={18} /> Trucoteca</NavLink>
          <NavLink to="/app/lab"><FlaskConical size={18} /> Laboratorio</NavLink>
          <NavLink to="/app/juegos"><Gamepad2 size={18} /> Juegos</NavLink>
          <NavLink to="/app/simulacro"><Timer size={18} /> Simulacro</NavLink>
          <NavLink to="/app/cuadernillos"><FileText size={18} /> Cuadernillos reales</NavLink>
          <NavLink to="/app/repaso"><Repeat size={18} /> Repasar errores{due > 0 && <span className="nav-badge">{due}</span>}</NavLink>
          <span className="side-label">Preguntas</span>
          <NavLink to="/app/banco"><Library size={18} /> Banco (+2.000)</NavLink>
          <NavLink to="/app/mis-preguntas"><PencilLine size={18} /> Mis preguntas</NavLink>
          <NavLink to="/app/colecciones"><Layers size={18} /> Colecciones</NavLink>
          <span className="side-label">El examen</span>
          <NavLink to="/app/examen"><Gauge size={18} /> Guía y puntaje 500</NavLink>
        </nav>
        {!isDemo && <button className="sync" style={{ background: "none", border: 0 }} onClick={refresh}><RefreshCw size={12} className={syncing ? "spin" : ""} /> {syncing ? "Sincronizando…" : "Sincronizar con la hoja"}</button>}
        <button className="side-out" onClick={() => { logout(); nav("/"); }}><LogOut size={17} /> Salir</button>
      </aside>
      <div className="main">
        <div className="topbar">
          <button onClick={() => setOpen((o) => !o)} aria-label="Menú">{open ? <X /> : <Menu />}</button>
          <Brand light size={28} />
        </div>
        <Outlet />
      </div>
      <div className="side-scrim" onClick={() => setOpen(false)} />
      <Toast />
    </div>
  );
}
