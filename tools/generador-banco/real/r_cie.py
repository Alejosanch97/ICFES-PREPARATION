from base import Q, ctx
H_IND = "Indagación: identifica la variable que se CAMBIA (independiente), la que se MIDE (dependiente) y las que se mantienen IGUALES (controladas)."
H_GRA = "Lee los ejes y las unidades antes que la forma de la gráfica. Luego busca la tendencia: ¿sube, baja o se mantiene?"

Q("rc-001", "UC", "c-mat", 1, "En un modelo, las moléculas de agua están muy juntas y ordenadas en posiciones fijas. ¿En qué estado se encuentra el agua?", [
  "Sólido.", "Líquido.", "Gaseoso.", "Plasma."],
  "Partículas ordenadas y en posiciones fijas = sólido. En líquido se deslizan; en gas están muy separadas.",
  "Sólido: juntas y fijas. Líquido: juntas pero se mueven. Gas: separadas y rápidas.")
Q("rc-002", "IN", "c-sol", 2, "Un estudiante disuelve un sólido en agua a distintas temperaturas y mide cuántos gramos se disuelven. ¿Cuál es la variable independiente?", [
  "La temperatura del agua.", "La cantidad de sólido disuelto.", "El tipo de recipiente.", "El volumen de agua."],
  "El estudiante decide (cambia) la temperatura y mide la solubilidad.", H_IND,
  g={"type": "table", "title": "Solubilidad del sólido M", "head": ["Temperatura (°C)", "Gramos disueltos en 100 g de agua"], "rows": [[20, 30], [40, 45], [60, 62], [80, 80]]})
Q("rc-003", "EF", "c-sol", 2, "Según la tabla de solubilidad del sólido M (20 °C: 30 g; 40 °C: 45 g; 60 °C: 62 g; 80 °C: 80 g), si una solución saturada a 80 °C se enfría a 40 °C, ¿qué ocurre?", [
  "Se forman cristales: precipitan unos 35 g del sólido.", "No pasa nada, porque la masa se conserva.", "Se disuelve más sólido.", "El agua se evapora completamente."],
  "A 40 °C solo caben 45 g; los 80 − 45 = 35 g restantes se separan como sólido.",
  "Saturada + enfriar (si la solubilidad baja con la temperatura) = el exceso precipita.")
Q("rc-004", "EF", "c-din", 2, "Un bus se mueve con velocidad constante en línea recta y un pasajero deja caer una moneda. Para el pasajero, la moneda cae", [
  "verticalmente, justo debajo de su mano.", "hacia atrás del bus.", "hacia adelante del bus.", "en forma de espiral."],
  "La moneda tiene la misma velocidad horizontal que el bus y el pasajero; respecto a él cae en línea recta.",
  "Inercia: lo que va contigo conserva tu velocidad. Dentro de un vehículo a velocidad constante, todo cae como si estuvieras quieto.")
Q("rc-005", "UC", "c-reac", 2, "En la reacción 2H₂ + O₂ → 2H₂O, si reaccionan 4 moles de H₂ con suficiente oxígeno, ¿cuántos moles de agua se forman?", [
  "4 moles", "2 moles", "8 moles", "6 moles"],
  "La relación H₂ : H₂O es 2 : 2 = 1 : 1. Con 4 moles de H₂ se forman 4 moles de agua.",
  "Estequiometría: usa los coeficientes como receta. Relación entre lo que tienes y lo que buscas.")
Q("rc-006", "EF", "c-termo", 2, "Juan retira del fuego una olla con agua hirviendo. La temperatura del agua disminuye rápido al principio y luego más despacio. Esto se explica porque", [
  "la transferencia de calor es mayor cuando la diferencia de temperatura con el ambiente es mayor.", "el agua pierde masa a velocidad constante.", "el calor sale solo al principio.", "la olla genera frío."],
  "Al principio la diferencia agua-ambiente es grande y el calor fluye rápido; a medida que se iguala, el enfriamiento es más lento.",
  "El calor fluye de lo caliente a lo frío, y más rápido cuanto mayor es la diferencia de temperatura.")
Q("rc-007", "UC", "c-cel", 2, "En la síntesis de proteínas, la información del ADN se copia en ARN mensajero, que luego se traduce en una secuencia de aminoácidos. ¿En qué organelo ocurre la traducción?", [
  "En los ribosomas.", "En las mitocondrias.", "En los lisosomas.", "En la membrana celular."],
  "La transcripción ocurre en el núcleo y la traducción en los ribosomas.",
  "ADN → (transcripción, núcleo) → ARNm → (traducción, ribosoma) → proteína.")
Q("rc-008", "UC", "c-mat", 1, "El agua salada es una mezcla homogénea y la arena con agua es heterogénea porque", [
  "en el agua salada no se distinguen sus componentes, mientras que en la arena con agua sí.", "el agua salada tiene más componentes.", "la arena es un compuesto y la sal un elemento.", "el agua salada no se puede separar."],
  "Homogénea = una sola fase visible. Heterogénea = se distinguen sus componentes.",
  "Homo = igual (no ves partes). Hetero = diferente (ves partes).")
Q("rc-009", "EF", "c-ondas", 3, "Un estudiante camina frente a dos parlantes que emiten el mismo sonido y nota que en algunos puntos el sonido es más fuerte y en otros casi no se escucha. Esto se debe a", [
  "la interferencia entre las ondas de los dos parlantes.", "que los parlantes se apagan intermitentemente.", "la reflexión del sonido en el piso.", "que el sonido no viaja por el aire."],
  "Donde las ondas llegan en fase se suman (fuerte); donde llegan en contrafase se cancelan (débil).",
  "Dos fuentes iguales + zonas fuertes y débiles = interferencia constructiva y destructiva.")
Q("rc-010", "EF", "c-cine", 2, "Desde lo alto de un edificio un obrero deja caer un martillo y, al mismo tiempo, lanza horizontalmente un tornillo. Sin resistencia del aire, ¿cuál llega primero al suelo?", [
  "Llegan al mismo tiempo.", "El martillo, porque es más pesado.", "El tornillo, porque tiene más velocidad.", "El martillo, porque cae en línea recta."],
  "El movimiento vertical es independiente del horizontal; ambos caen con la misma aceleración desde la misma altura.",
  "En tiro horizontal, la velocidad horizontal NO cambia el tiempo de caída.")
Q("rc-011", "UC", "c-mat", 2, "El hielo seco (CO₂ sólido) pasa directamente a gas a temperatura ambiente. Este cambio de estado se llama", [
  "sublimación.", "fusión.", "evaporación.", "condensación."],
  "De sólido a gas sin pasar por líquido = sublimación.",
  "Fusión (s→l), solidificación (l→s), evaporación (l→g), condensación (g→l), sublimación (s→g).")
Q("rc-012", "IN", "c-indag", 2, "Se mide el tiempo que tarda en vaciarse un tanque con llaves de distinto diámetro. ¿Qué variable se debe mantener constante para que el experimento sea válido?", [
  "La cantidad inicial de agua en el tanque.", "El diámetro de la llave.", "El tiempo de vaciado.", "El número de mediciones."],
  "El diámetro se cambia, el tiempo se mide, y la cantidad inicial de agua debe ser igual en todos los ensayos.", H_IND)
Q("rc-013", "EF", "c-eco", 2, "En una red trófica marina, el plancton es comido por pequeños peces, que son comidos por atunes, que son comidos por tiburones. Si se pesca masivamente el atún, lo más probable es que", [
  "aumenten los peces pequeños y disminuyan los tiburones.", "aumenten los tiburones.", "disminuya el plancton por falta de atún.", "no cambie nada en la red."],
  "Sin su depredador, los peces pequeños aumentan; sin su presa, los tiburones disminuyen.",
  "Quita un eslabón: lo que se comía aumenta (hacia abajo) y lo que se lo comía disminuye (hacia arriba).")
Q("rc-014", "UC", "c-atom", 2, "Un átomo neutro de un metal pierde dos electrones. Ahora el átomo", [
  "es un ion positivo, porque tiene más protones que electrones.", "es un ion negativo, porque perdió carga.", "sigue siendo neutro.", "cambió de elemento."],
  "Al perder electrones (negativos), predomina la carga de los protones: catión (+2).",
  "Perder electrones = positivo (catión). Ganar electrones = negativo (anión). Los protones no cambian.")
Q("rc-015", "EF", "c-din", 2, "Un trabajador empuja una caja con una fuerza de 50 N y la caja se mueve con velocidad constante. ¿Cuánto vale la fuerza de fricción?", [
  "50 N, en sentido contrario al movimiento.", "0 N, porque la caja se mueve.", "Más de 50 N.", "Menos de 50 N."],
  "Velocidad constante → fuerza neta cero → fricción igual y opuesta a la fuerza aplicada.",
  "Velocidad constante (o reposo) = fuerzas equilibradas. ¡No hace falta una fuerza «neta» para seguir moviéndose!")
Q("rc-016", "EF", "c-ondas", 2, "El sonido viaja a unos 340 m/s en el aire y a unos 1.500 m/s en el agua. Un buzo escucha un sonido producido a 3.000 m bajo el agua. ¿Cuánto tarda en llegarle?", [
  "2 s", "8,8 s", "0,5 s", "20 s"],
  "t = d/v = 3.000 / 1.500 = 2 s.",
  "Triángulo D-V-T: t = d ÷ v. Usa la velocidad del medio por donde viaja la onda.")
Q("rc-017", "EF", "c-ondas", 2, "Un rayo de luz pasa del aire al agua y se desvía. Este fenómeno se llama", [
  "refracción.", "reflexión.", "difracción.", "dispersión."],
  "Al cambiar de medio, la luz cambia su velocidad y se desvía: refracción.",
  "Reflexión = rebota. Refracción = atraviesa y se desvía (el lápiz «quebrado» en el vaso).")
Q("rc-018", "EF", "c-ener", 3, "En un salto bungee, la persona cae, la cuerda se estira y la detiene. En el punto más bajo, la energía de la persona está principalmente en forma de", [
  "energía potencial elástica de la cuerda.", "energía cinética.", "energía potencial gravitacional máxima.", "energía térmica únicamente."],
  "En el punto más bajo la velocidad es cero (sin cinética) y la cuerda está máximamente estirada.",
  "Sigue la energía: arriba gravitacional → cayendo cinética → abajo elástica. Lo que es cero en un punto te ayuda a descartar.")
Q("rc-019", "UC", "c-din", 3, "Se lanza una piedra hacia arriba. Ignorando el aire, ¿qué fuerza actúa sobre ella mientras sube?", [
  "Solo el peso, dirigido hacia abajo.", "Una fuerza hacia arriba que disminuye.", "El peso y una fuerza hacia arriba iguales.", "Ninguna fuerza."],
  "Una vez soltada, solo actúa la gravedad. La «fuerza del lanzamiento» no acompaña a la piedra.",
  "Error clásico: creer que algo que sube lleva una fuerza hacia arriba. Solo tiene velocidad hacia arriba.")
Q("rc-020", "UC", "c-cel", 2, "Los lisosomas contienen enzimas digestivas. Si una célula tuviera lisosomas que no funcionan, lo más probable es que", [
  "acumule desechos y materiales que no puede degradar.", "no pueda producir energía.", "no pueda dividirse.", "pierda su membrana."],
  "La función de los lisosomas es digerir materiales; sin ellos, los desechos se acumulan.",
  "Asocia organelo-función: mitocondria (energía), ribosoma (proteínas), lisosoma (digestión), núcleo (ADN).")
Q("rc-021", "IN", "c-termo", 2, "La tabla muestra la densidad del aire a distintas alturas. ¿Qué se concluye?", [
  "A mayor altura hay menos partículas de aire por unidad de volumen.", "El aire es más denso en las montañas.", "La densidad no depende de la altura.", "A mayor altura hay más oxígeno."],
  "La densidad disminuye con la altura: hay menos partículas en el mismo volumen.", H_GRA,
  g={"type": "table", "title": "Densidad del aire", "head": ["Altura (m)", "Densidad (kg/m³)"], "rows": [["0", "1,23"], ["1.000", "1,11"], ["2.600", "0,95"], ["5.000", "0,74"]]})
Q("rc-022", "EF", "c-termo", 2, "Tres objetos de igual volumen —uno de madera, uno de aluminio y uno de hierro— se sumergen en agua. ¿Cuál experimenta mayor empuje mientras están completamente sumergidos?", [
  "Los tres experimentan el mismo empuje.", "El de hierro.", "El de madera.", "El de aluminio."],
  "El empuje depende del volumen sumergido y de la densidad del líquido, no del material del objeto.",
  "Arquímedes: empuje = peso del líquido desalojado. Mismo volumen sumergido → mismo empuje.")
Q("rc-023", "IN", "c-indag", 3, "Una estudiante quiere saber si la concentración de sal afecta la germinación de semillas de fríjol. ¿Cuál diseño es el más adecuado?", [
  "Varios grupos de semillas iguales, regados con distintas concentraciones de sal, en las mismas condiciones de luz y temperatura, incluido un grupo con agua sin sal.", "Un solo grupo de semillas regado con agua muy salada.", "Semillas de distintas plantas regadas con la misma agua.", "Dos grupos en lugares diferentes con distinta agua."],
  "Un buen diseño cambia solo la variable estudiada, controla las demás e incluye un grupo control.", H_IND)
Q("rc-024", "UC", "c-reac", 3, "En la reacción CH₄ + 2O₂ → CO₂ + 2H₂O, las masas molares son CH₄ = 16 g/mol, O₂ = 32 g/mol. ¿Cuántos gramos de O₂ se necesitan para quemar 32 g de CH₄?", [
  "128 g", "64 g", "32 g", "256 g"],
  "32 g de CH₄ = 2 mol → necesitan 4 mol de O₂ = 4 × 32 = 128 g.",
  "Gramos → moles → relación de coeficientes → gramos. Nunca compares gramos directamente.")
Q("rc-025", "IN", "c-elec", 3, "La gráfica muestra la resistencia de un material a distintas temperaturas. ¿Qué se puede concluir?", [
  "La resistencia del material aumenta al aumentar la temperatura.", "La resistencia disminuye con la temperatura.", "La resistencia no cambia.", "El material no conduce electricidad."],
  "Los valores de resistencia crecen a medida que sube la temperatura.", H_GRA,
  g={"type": "line", "title": "Resistencia del material (Ω)", "labels": ["0 °C", "20 °C", "40 °C", "60 °C", "80 °C"], "values": [10, 12, 14, 16, 18]})
Q("rc-026", "IN", "c-mat", 2, "Un estudiante mide masa y volumen de tres líquidos: agua (100 g, 100 mL), etanol (79 g, 100 mL) y aceite (92 g, 100 mL). Si los vierte en un mismo vaso sin mezclarlos, ¿qué orden tendrán de abajo hacia arriba?", [
  "Agua, aceite, etanol.", "Etanol, aceite, agua.", "Aceite, agua, etanol.", "Agua, etanol, aceite."],
  "Densidades: agua 1,00; aceite 0,92; etanol 0,79 g/mL. El más denso queda abajo. (En la realidad el etanol se mezcla con el agua; el ejercicio supone capas.)",
  "Densidad = masa ÷ volumen. El más denso se hunde; el menos denso flota arriba.")
Q("rc-027", "IN", "c-termo", 3, "Se calienta un sólido y se registra su temperatura. Entre los minutos 4 y 8 la temperatura se mantiene en 80 °C aunque se sigue calentando. ¿Qué ocurre en ese intervalo?", [
  "El sólido se está fundiendo: la energía se usa en el cambio de estado.", "La estufa se apagó.", "El sólido dejó de absorber calor.", "El termómetro se dañó."],
  "Durante un cambio de estado la temperatura permanece constante; el calor rompe las uniones entre partículas.",
  "Meseta en una curva de calentamiento = cambio de estado (punto de fusión o de ebullición).",
  g={"type": "line", "title": "Calentamiento de un sólido (°C)", "labels": ["0", "2", "4", "6", "8", "10", "12"], "values": [20, 50, 80, 80, 80, 100, 120]})
Q("rc-028", "EF", "c-elec", 2, "Según la ley de Coulomb, si la distancia entre dos cargas se duplica, la fuerza entre ellas", [
  "se reduce a la cuarta parte.", "se reduce a la mitad.", "se duplica.", "no cambia."],
  "F es inversamente proporcional al cuadrado de la distancia: (2)² = 4 → F/4.",
  "Inverso al cuadrado: distancia ×2 → fuerza ÷4; distancia ×3 → fuerza ÷9.")
Q("rc-029", "EF", "c-ener", 2, "Un vagón de montaña rusa parte del reposo a 20 m de altura. Sin fricción, ¿en qué punto tendrá mayor velocidad?", [
  "En el punto más bajo del recorrido.", "En el punto más alto.", "A 10 m de altura.", "Tendrá la misma velocidad en todos los puntos."],
  "Donde la energía potencial es mínima, la cinética es máxima (la energía mecánica se conserva).",
  "Conservación: Ep + Ec = constante. Más abajo → menos Ep → más Ec → más velocidad.")
Q("rc-030", "UC", "c-gen", 2, "En las arvejas, el color amarillo (A) domina sobre el verde (a). Al cruzar dos plantas Aa, ¿qué proporción de la descendencia será verde?", [
  "1/4", "1/2", "3/4", "0"],
  "Aa × Aa → AA, Aa, Aa, aa. Solo aa es verde: 1 de 4.",
  "Cuadro de Punnett 2 × 2: 1 AA : 2 Aa : 1 aa → fenotipo 3 dominante : 1 recesivo.")
