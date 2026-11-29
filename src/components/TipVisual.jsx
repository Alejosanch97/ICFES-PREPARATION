/* Animaciones especiales para los trucos estrella de la Trucoteca (SVG + SMIL, sin librerías) */
const Y = "#f2b705", C = "#f3f0e6", R = "#ef6a5f", G = "#4cc38a", B = "#7aa2ff";
const t = (x, y, s, fill = C, size = 16, extra = {}) => <text x={x} y={y} fill={fill} fontSize={size} fontFamily="Archivo, sans-serif" fontWeight="800" textAnchor="middle" {...extra}>{s}</text>;
const fadeIn = (begin, dur = ".6s") => <animate attributeName="opacity" from="0" to="1" begin={begin} dur={dur} fill="freeze" />;

const V = {
  coca: () => (
    <svg viewBox="0 0 360 200">
      <polygon points="40,170 300,170 300,30" fill="none" stroke={C} strokeWidth="3" />
      <rect x="284" y="154" width="16" height="16" fill="none" stroke={C} strokeWidth="2" />
      <path d="M85 170 A 45 45 0 0 0 80 154" fill="none" stroke={Y} strokeWidth="3" />{t(98, 160, "θ", Y, 16)}
      <g opacity="0">{fadeIn("0.3s")}{t(325, 105, "CO", R, 18)}{t(325, 122, "opuesto", R, 10)}</g>
      <g opacity="0">{fadeIn("0.9s")}{t(170, 192, "CA · adyacente", B, 14)}</g>
      <g opacity="0">{fadeIn("1.5s")}{t(150, 88, "HI", G, 18, { transform: "rotate(-28 150 88)" })}</g>
      <g opacity="0">{fadeIn("2.2s")}
        <rect x="8" y="8" width="150" height="74" rx="10" fill="rgba(0,0,0,.35)" />
        {t(83, 30, "sen = CO/HI", R, 14)}{t(83, 52, "cos = CA/HI", B, 14)}{t(83, 74, "tan = CO/CA", Y, 14)}
      </g>
      <g opacity="0">{fadeIn("3s")}{t(225, 22, "¡Coca con Hielo!", Y, 15)}</g>
    </svg>
  ),
  mano: () => (
    <svg viewBox="0 0 360 190">
      {[0, 30, 45, 60, 90].map((a, i) => (
        <g key={a} opacity="0">{fadeIn(`${0.3 + i * 0.45}s`)}
          <rect x={20 + i * 66} y={60 - i * 8} width="44" height={90 + i * 8} rx="20" fill="none" stroke={C} strokeWidth="2.5" />
          {t(42 + i * 66, 40 - i * 8, `${a}°`, Y, 15)}
          {t(42 + i * 66, 115, `√${i}`, C, 18)}{t(42 + i * 66, 135, "—", C, 14)}{t(42 + i * 66, 152, "2", C, 16)}
        </g>
      ))}
      <g opacity="0">{fadeIn("2.8s")}{t(180, 182, "seno: lee de izquierda a derecha · coseno: al revés", Y, 12)}</g>
    </svg>
  ),
  pajaros: () => (
    <svg viewBox="0 0 360 200">
      {[0, 1, 2].map((i) => (
        <path key={i} d="M0 0 q 8 -10 16 0 q 8 -10 16 0" fill="none" stroke={Y} strokeWidth="3" transform={`translate(${30 + i * 40},${40 + (i % 2) * 18})`}>
          <animateTransform attributeName="transform" type="translate" values={`${30 + i * 40},${40 + (i % 2) * 18}; ${60 + i * 40},${30 + (i % 2) * 18}; ${30 + i * 40},${40 + (i % 2) * 18}`} dur={`${2 + i * .3}s`} repeatCount="indefinite" />
        </path>
      ))}
      {t(80, 110, "P · V", Y, 30)}{t(80, 134, "Pájaros Volando", C, 13)}
      {t(180, 116, "=", C, 30)}
      {[0, 1, 2].map((i) => (
        <g key={i}><ellipse cx="0" cy="0" rx="13" ry="8" fill={C}><animate attributeName="cx" values={`${220 + i * 30};${250 + i * 30};${220 + i * 30}`} dur={`${0.8 + i * .2}s`} repeatCount="indefinite" /><animate attributeName="cy" values="165;160;165" dur=".3s" repeatCount="indefinite" /></ellipse></g>
      ))}
      {t(280, 110, "n R T", Y, 30)}{t(280, 134, "Número de Ratones Trotando", C, 12)}
      <line x1="200" y1="176" x2="350" y2="176" stroke="rgba(255,255,255,.3)" />
    </svg>
  ),
  ohm: () => (
    <svg viewBox="0 0 360 200">
      <polygon points="180,18 320,182 40,182" fill="none" stroke={Y} strokeWidth="3" />
      <line x1="95" y1="118" x2="265" y2="118" stroke={Y} strokeWidth="3" />
      <line x1="180" y1="118" x2="180" y2="182" stroke={Y} strokeWidth="3" />
      {t(180, 96, "V", C, 40)}{t(132, 166, "I", C, 34)}{t(228, 166, "R", C, 34)}
      <g opacity="0">{fadeIn("0.6s")}{t(180, 70, "Vaca", Y, 12)}</g>
      <g opacity="0">{fadeIn("1.1s")}{t(120, 196, "Iguana", Y, 11)}{t(240, 196, "Rana", Y, 11)}</g>
      <circle r="22" fill="rgba(239,106,95,.45)"><animate attributeName="cx" values="180;132;228;180" dur="4.5s" repeatCount="indefinite" /><animate attributeName="cy" values="84;156;156;84" dur="4.5s" repeatCount="indefinite" /></circle>
      {t(330, 40, "tapa lo que buscas", C, 11)}
    </svg>
  ),
  pmat: () => (
    <svg viewBox="0 0 360 170">
      {["Profe", "Mete", "Al", "Tablero"].map((w, i) => (
        <g key={w} opacity="0">{fadeIn(`${0.3 + i * 0.6}s`)}
          <circle cx={50 + i * 87} cy="70" r="34" fill="none" stroke={C} strokeWidth="2.5" />
          {i === 0 && <><path d="M35 60 q 15 10 30 0 M35 80 q 15 -10 30 0" stroke={Y} strokeWidth="3" fill="none" /></>}
          {i === 1 && <line x1={137} y1="45" x2={137} y2="95" stroke={Y} strokeWidth="6" strokeDasharray="6 4" />}
          {i === 2 && <><line x1={208} y1="70" x2={222} y2="58" stroke={Y} strokeWidth="5" /><line x1={242} y1="58" x2={256} y2="70" stroke={Y} strokeWidth="5" /></>}
          {i === 3 && <><circle cx={302} cy="70" r="13" fill="none" stroke={Y} strokeWidth="3" /><circle cx={330} cy="70" r="13" fill="none" stroke={Y} strokeWidth="3" /></>}
          {t(50 + i * 87, 130, w, Y, 15)}{t(50 + i * 87, 150, ["Profase", "Metafase", "Anafase", "Telofase"][i], C, 12)}
        </g>
      ))}
    </svg>
  ),
  piramide: () => (
    <svg viewBox="0 0 360 200">
      {[["10.000", 300], ["1.000", 220], ["100", 140], ["10", 70]].map(([v, w], i) => (
        <g key={v} opacity="0">{fadeIn(`${0.3 + i * 0.6}s`)}
          <rect x={180 - w / 2} y={160 - i * 42} width={w} height="36" rx="6" fill={[G, "#3aa877", "#2f8a63", "#256f50"][i]} />
          {t(180, 184 - i * 42, `${v} kcal`, "#10201a", 15)}
          {i > 0 && t(180 + w / 2 + 30, 186 - i * 42, "÷10", Y, 13)}
        </g>
      ))}
      {t(180, 18, "Cada nivel recibe ~10 %", Y, 14)}
    </svg>
  ),
  escala: () => (
    <svg viewBox="0 0 360 190">
      <rect x="30" y="110" width="40" height="40" fill="none" stroke={C} strokeWidth="2.5" />{t(50, 172, "lado 1", C, 11)}{t(50, 100, "área 1", Y, 12)}
      <g opacity="0">{fadeIn("0.6s")}<rect x="110" y="70" width="80" height="80" fill="none" stroke={Y} strokeWidth="2.5" />
        {[0, 1].map((i) => <line key={i} x1={110 + 40 * (i + 1) - 40} y1="70" x2={110 + 40 * (i + 1) - 40} y2="150" stroke="rgba(242,183,5,.4)" />)}<line x1="150" y1="70" x2="150" y2="150" stroke="rgba(242,183,5,.4)" /><line x1="110" y1="110" x2="190" y2="110" stroke="rgba(242,183,5,.4)" />
        {t(150, 172, "lado ×2", C, 11)}{t(150, 60, "área ×4", Y, 13)}</g>
      <g opacity="0">{fadeIn("1.4s")}<rect x="225" y="30" width="120" height="120" fill="none" stroke={R} strokeWidth="2.5" />
        {[1, 2].map((i) => <g key={i}><line x1={225 + i * 40} y1="30" x2={225 + i * 40} y2="150" stroke="rgba(239,106,95,.4)" /><line x1="225" y1={30 + i * 40} x2="345" y2={30 + i * 40} stroke="rgba(239,106,95,.4)" /></g>)}
        {t(285, 172, "lado ×3", C, 11)}{t(285, 22, "área ×9", R, 13)}</g>
    </svg>
  ),
  semaforo: () => (
    <svg viewBox="0 0 360 180">
      <rect x="20" y="20" width="70" height="150" rx="16" fill="#111" />
      {[["#ef6a5f", "PERO · SIN EMBARGO", "contraste: frena"], ["#4cc38a", "ADEMÁS · TAMBIÉN", "adición: acelera"], [Y, "POR LO TANTO", "consecuencia: llega"]].map(([c, w, d], i) => (
        <g key={w}><circle cx="55" cy={52 + i * 44} r="16" fill={c} opacity=".25"><animate attributeName="opacity" values=".25;1;1;.25" keyTimes="0;.05;.3;.35" dur="4.5s" begin={`${i * 1.5}s`} repeatCount="indefinite" /></circle>
          {t(225, 50 + i * 44, w, c, 15)}{t(225, 66 + i * 44, d, C, 11)}</g>
      ))}
    </svg>
  ),
  factor: () => (
    <svg viewBox="0 0 360 170">
      {t(60, 40, "$100", C, 22)}
      <g opacity="0">{fadeIn("0.5s")}{t(150, 40, "× 1,5", G, 20)}{t(240, 40, "$150", C, 22)}</g>
      <g opacity="0">{fadeIn("1.3s")}{t(150, 90, "× 0,5", R, 20)}{t(240, 90, "$75", Y, 26)}</g>
      <g opacity="0">{fadeIn("2.1s")}{t(180, 140, "+50 % y −50 % ≠ 0 % → ¡baja 25 %!", Y, 15)}</g>
      <rect x="10" y="12" width="340" height="146" rx="12" fill="none" stroke="rgba(255,255,255,.15)" />
    </svg>
  ),
  inonat: () => (
    <svg viewBox="0 0 360 200">
      <polygon points="180,20 340,180 20,180" fill="none" stroke={Y} strokeWidth="2.5" />
      <line x1="72" y1="128" x2="288" y2="128" stroke={Y} strokeWidth="2" /><line x1="128" y1="74" x2="232" y2="74" stroke={Y} strokeWidth="2" />
      {t(180, 62, "AT", C, 22)}{t(180, 112, "ON", C, 22)}{t(180, 165, "IN", C, 22)}
      {t(300, 60, "7 o'clock", Y, 11)}{t(316, 112, "Monday", Y, 11)}{t(330, 160, "June · 2026", Y, 11)}
    </svg>
  ),
  mediana: () => (
    <svg viewBox="0 0 360 150">
      {[7, 2, 9, 4, 5].map((v, i) => {
        const order = [2, 4, 5, 7, 9].indexOf(v);
        return (<g key={v}><circle r="18" cx={50 + i * 65} cy="50" fill={order === 2 ? Y : "rgba(255,255,255,.12)"} stroke={C} strokeWidth="2">
          <animate attributeName="cx" values={`${50 + i * 65};${50 + order * 65}`} begin="0.8s" dur=".8s" fill="freeze" /></circle>
          <text fill={order === 2 ? "#1f2328" : C} fontSize="16" fontWeight="800" fontFamily="Archivo" textAnchor="middle" x={50 + i * 65} y="56"><animate attributeName="x" values={`${50 + i * 65};${50 + order * 65}`} begin="0.8s" dur=".8s" fill="freeze" />{v}</text></g>);
      })}
      <g opacity="0">{fadeIn("1.8s")}{t(180, 110, "1) ordena   2) mira al centro", Y, 15)}</g>
    </svg>
  ),
};

export function TipVisual({ k }) {
  const C_ = V[k];
  if (!C_) return null;
  return <div className="tip-visual"><C_ /></div>;
}
export const hasVisual = (k) => !!V[k];
