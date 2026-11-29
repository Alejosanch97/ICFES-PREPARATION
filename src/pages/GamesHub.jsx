import { Link } from "react-router-dom";
import { PageHead } from "../components/ui";

const GAMES = [
  { to: "/jugar/millonario", n: "¿Quién quiere ser 500?", big: "$", d: "La escalera de 15 preguntas que suben de nivel, con comodines: 50:50, pregunta al salón y llama a un profe. Individual o por equipos." },
  { to: "/jugar/tablero", n: "Tablero ICFES", big: "▦", d: "Categorías por tema y valores de 100 a 500. Los equipos eligen casilla, responden y suman puntos. Ideal para repasos." },
  { to: "/jugar/ruleta", n: "Ruleta del saber", big: "◔", d: "Gira la ruleta de temas: la pregunta sale de la porción ganadora. Puntos dobles en la casilla dorada." },
  { to: "/jugar/duelo", n: "Duelo relámpago", big: "⚡", d: "Dos o más equipos contra el reloj. Tachen opciones para enseñar a descartar y ganen bonificación por rapidez." },
];

export function GamesHub() {
  return (
    <div className="page">
      <PageHead kicker="Para proyectar en el salón" title="Juegos" sub="En todos los juegos puedes elegir las preguntas: al azar con filtros, a mano en el orden que quieras o desde una de tus colecciones." />
      <div className="grid g2">{GAMES.map((g) => <Link key={g.to} to={g.to} className="game-hub-card"><span className="big">{g.big}</span><h3>{g.n}</h3><p>{g.d}</p><span className="btn btn-pencil btn-sm" style={{ alignSelf: "flex-start" }}>Configurar y jugar →</span></Link>)}</div>
    </div>
  );
}
