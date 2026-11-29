import { Regla3, Porcentajes, Unitario, Funciones, Probabilidad, Mediana, Venn } from "./mat";
import { Gases, Circuitos, Punnett, Piramide, Balanceo, Proyectil } from "./cie";
import { Conectores, Linea, Mecanismos, Ramas, Tiempos } from "./hum";

export const SIMS = [
  { id: "porcentajes", area: "mat", n: "Porcentajes encadenados", g: "%", d: "Sube y baja precios: compara el factor real con el error de sumar porcentajes.", C: Porcentajes },
  { id: "regla3", area: "mat", n: "Regla de tres visual", g: "a:b", d: "Directa vs inversa con barras: qué se mantiene constante.", C: Regla3 },
  { id: "funciones", area: "mat", n: "Graficador de funciones", g: "f(x)", d: "Lineal, cuadrática y exponencial con deslizadores: pendiente, vértice y cortes.", C: Funciones },
  { id: "unitario", area: "mat", n: "Círculo unitario", g: "sen", d: "Arrastra el ángulo y mira cómo nacen seno, coseno y tangente.", C: Unitario },
  { id: "mediana", area: "mat", n: "Media vs mediana", g: "x̄", d: "Arrastra datos y agrega un atípico: ¿quién se mueve más?", C: Mediana },
  { id: "probabilidad", area: "mat", n: "Laboratorio de dados", g: "⚄⚃", d: "Lanza dos dados cientos de veces y compara con la teoría.", C: Probabilidad },
  { id: "venn", area: "mat", n: "Venn interactivo", g: "∩", d: "Total, A, B y A∩B: calcula «solo A» y «ninguno».", C: Venn },
  { id: "gases", area: "cie", n: "Gases ideales PV = nRT", g: "PV", d: "Moléculas que chocan: cambia T, V y n y observa la presión.", C: Gases },
  { id: "circuitos", area: "cie", n: "Circuitos serie y paralelo", g: "Ω", d: "Bombillos que brillan según la corriente. ¡Funde uno!", C: Circuitos },
  { id: "proyectil", area: "cie", n: "Tiro horizontal vs caída libre", g: "↘", d: "Dos esferas, mismo tiempo de caída.", C: Proyectil },
  { id: "balanceo", area: "cie", n: "Balanceador de ecuaciones", g: "⇌", d: "Ajusta coeficientes y cuenta átomos hasta que todo cuadre.", C: Balanceo },
  { id: "punnett", area: "cie", n: "Cuadro de Punnett", g: "Aa", d: "Cruza genotipos y obtén proporciones fenotípicas.", C: Punnett },
  { id: "piramide", area: "cie", n: "Pirámide energética", g: "10%", d: "Cuánta energía llega a cada nivel trófico.", C: Piramide },
  { id: "conectores", area: "lec", n: "Laboratorio de conectores", g: "pero", d: "Completa frases y descubre la familia de cada conector.", C: Conectores },
  { id: "mecanismos", area: "soc", n: "¿Qué mecanismo uso?", g: "⚖", d: "Árbol de decisión: tutela, acción popular, referendo, plebiscito…", C: Mecanismos },
  { id: "ramas", area: "soc", n: "Ramas del poder", g: "🏛", d: "Quién hace qué en el Estado colombiano.", C: Ramas },
  { id: "linea", area: "soc", n: "Línea del tiempo de Colombia", g: "1991", d: "Explora y juega a ordenar los hechos clave.", C: Linea },
  { id: "tiempos", area: "ing", n: "Máquina del tiempo verbal", g: "-ed", d: "Tiempos verbales en una línea con palabras pista.", C: Tiempos },
];
export const getSim = (id) => SIMS.find((s) => s.id === id);
