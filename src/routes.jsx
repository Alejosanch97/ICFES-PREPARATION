import { createBrowserRouter, Navigate } from "react-router-dom";
import { RequireAuth } from "./store";
import { Landing } from "./pages/Landing";
import { Login } from "./pages/Login";
import { AppShell } from "./pages/AppShell";
import { Dashboard } from "./pages/Dashboard";
import { AreaPage } from "./pages/AreaPage";
import { TopicPage } from "./pages/TopicPage";
import { Presentation } from "./pages/Presentation";
import { Trucoteca } from "./pages/Trucoteca";
import { Lab, SimPage } from "./pages/Lab";
import { BankPage } from "./pages/BankPage";
import { MyQuestions } from "./pages/MyQuestions";
import { Collections } from "./pages/Collections";
import { Simulacro } from "./pages/Simulacro";
import { Examen } from "./pages/Examen";
import { GamesHub } from "./pages/GamesHub";
import { Millionaire } from "./games/Millionaire";
import { Board } from "./games/Board";
import { Wheel } from "./games/Wheel";
import { Duel } from "./games/Duel";
import { Cuadernillos } from "./pages/Cuadernillos";
import { Repaso } from "./pages/Repaso";

const guard = (el) => <RequireAuth>{el}</RequireAuth>;

export const router = createBrowserRouter([
  { path: "/", element: <Landing /> },
  { path: "/login", element: <Login /> },
  { path: "/presentar/:area/:tema", element: guard(<Presentation />) },
  { path: "/jugar/millonario", element: guard(<Millionaire />) },
  { path: "/jugar/tablero", element: guard(<Board />) },
  { path: "/jugar/ruleta", element: guard(<Wheel />) },
  { path: "/jugar/duelo", element: guard(<Duel />) },
  {
    path: "/app",
    element: guard(<AppShell />),
    children: [
      { index: true, element: <Dashboard /> },
      { path: "area/:area", element: <AreaPage /> },
      { path: "area/:area/tema/:tema", element: <TopicPage /> },
      { path: "trucos", element: <Trucoteca /> },
      { path: "lab", element: <Lab /> },
      { path: "lab/:simId", element: <SimPage /> },
      { path: "banco", element: <BankPage /> },
      { path: "mis-preguntas", element: <MyQuestions /> },
      { path: "colecciones", element: <Collections /> },
      { path: "simulacro", element: <Simulacro /> },
      { path: "examen", element: <Examen /> },
      { path: "juegos", element: <GamesHub /> },
      { path: "cuadernillos", element: <Cuadernillos /> },
      { path: "repaso", element: <Repaso /> },
    ],
  },
  { path: "*", element: <Navigate to="/" replace /> },
]);
