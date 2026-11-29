/* Piezas comunes para las simulaciones */
export function Slider({ label, value, min, max, step = 1, onChange, fmt = (v) => v, unit = "" }) {
  return (
    <div className="ctl">
      <label>{label}<b>{fmt(value)}{unit}</b></label>
      <input type="range" min={min} max={max} step={step} value={value} onChange={(e) => onChange(Number(e.target.value))} />
    </div>
  );
}
export const Readout = ({ items }) => <div className="readout">{items.map(([k, v]) => <div key={k}><small>{k}</small><b>{v}</b></div>)}</div>;
export const Seg = ({ value, options, onChange }) => <div className="seg">{options.map(([v, l]) => <button key={v} className={value === v ? "on" : ""} onClick={() => onChange(v)}>{l}</button>)}</div>;
export const n2 = (x, d = 2) => (Math.round(x * 10 ** d) / 10 ** d).toLocaleString("es-CO", { maximumFractionDigits: d });
export const money = (x) => "$ " + Math.round(x).toLocaleString("es-CO");
export function SimLayout({ stage, panel, note, compact }) {
  return (
    <div className={`sim ${compact ? "compact" : ""}`}>
      <div className="sim-grid">
        <div className="sim-stage">{stage}</div>
        <div className="sim-panel">{panel}{note && <div className="note">{note}</div>}</div>
      </div>
    </div>
  );
}
