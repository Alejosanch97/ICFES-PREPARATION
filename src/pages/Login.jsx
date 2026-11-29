import { useState } from "react";
import { Link, useLocation, useNavigate } from "react-router-dom";
import { LogIn } from "lucide-react";
import { useStore } from "../store";
import { isDemo } from "../api";
import { Brand } from "../components/ui";

const EQ = ["PV = nRT", "sen²θ + cos²θ = 1", "C(n,k) = n!/(k!(n−k)!)", "V = I·R", "aₙ = a₁ + (n−1)d", "Q = m·c·ΔT", "x̄ = Σx / n", "F = m·a", "log₂ 8 = 3", "(3·LC+3·M+3·SC+3·CN+I)/13·5"];

export function Login() {
  const { login } = useStore();
  const nav = useNavigate();
  const loc = useLocation();
  const [email, setEmail] = useState(isDemo ? "profe@quinientos.app" : "");
  const [pass, setPass] = useState(isDemo ? "icfes500" : "");
  const [err, setErr] = useState(""), [busy, setBusy] = useState(false);
  const submit = async (e) => {
    e.preventDefault(); setBusy(true); setErr("");
    try { await login(email, pass); nav(loc.state?.from || "/app", { replace: true }); } catch (x) { setErr(x.message); }
    setBusy(false);
  };
  return (
    <div className="login">
      <div className="login-art">
        {EQ.map((e, i) => <span key={e} className="chalk-eq" style={{ top: `${8 + i * 9}%`, left: `${(i * 37) % 70}%`, transform: `rotate(${(i % 3) - 1 * 4}deg)` }}>{e}</span>)}
        <Link to="/"><Brand light /></Link>
        <div style={{ position: "relative" }}>
          <h2>Cada clase,<br />un paso más<br />cerca del <span style={{ color: "#f2b705" }}>500</span>.</h2>
          <p style={{ color: "rgba(243,240,230,.75)", maxWidth: 420 }}>Entra con el usuario que tu coordinación creó en la hoja <b>Users</b> de Google Sheets.</p>
        </div>
        <small style={{ opacity: .5 }}>Lápiz N.º 2 · burbuja completa · sin tachones</small>
      </div>
      <div className="login-box">
        <form className="card form" onSubmit={submit}>
          <h2 style={{ fontSize: "1.7rem" }}>Entrar al taller</h2>
          {isDemo && <div className="demo-note">🧪 <b>Modo demo</b>: los datos se guardan solo en este navegador. Usuario <code>profe@quinientos.app</code> · clave <code>icfes500</code>.</div>}
          <label><span>Correo</span><input type="email" required value={email} onChange={(e) => setEmail(e.target.value)} placeholder="profe@colegio.edu.co" /></label>
          <label><span>Contraseña</span><input type="password" required value={pass} onChange={(e) => setPass(e.target.value)} /></label>
          {err && <p style={{ color: "var(--red)", margin: 0, fontWeight: 600 }}>{err}</p>}
          <button className="btn btn-pencil btn-lg" disabled={busy}><LogIn size={18} /> {busy ? "Entrando…" : "Entrar"}</button>
        </form>
      </div>
    </div>
  );
}
