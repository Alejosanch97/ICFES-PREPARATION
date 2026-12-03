"""Ciencias v5 (B): biología, ecología, genética, salud, CTS e indagación con datos."""
from base import Q
from figs import *
from v5_cie_a import HM, HG, HI, HT

n = [0]
def C(c, t, lvl, q, opts, e, h, g=None):
    n[0] += 1; Q(f"c5b-{n[0]:03d}", c, t, lvl, q, opts, e, h, g=g)

# --- Red trófica (modelo)
def node(x, y, s, c=GREEN): return rect(x - 46, y - 14, 92, 28, "#fff", c, 2, 8) + t(x, y + 5, s, 12)
g = svg(420, 260, node(80, 230, "Pasto") + node(250, 230, "Maíz") + node(60, 140, "Conejo") + node(200, 140, "Ratón") + node(340, 140, "Saltamontes", GOLD)
        + node(130, 50, "Zorro", RED) + node(310, 50, "Águila", RED)
        + arrow(80, 216, 64, 156) + arrow(250, 216, 205, 156) + arrow(260, 216, 330, 156) + arrow(60, 126, 120, 66) + arrow(200, 126, 140, 66) + arrow(210, 126, 300, 66) + arrow(340, 126, 315, 66), "Red trófica (la flecha va del alimento al que se lo come)")
C("UC", "c-eco", 1, "En la red trófica de la figura, ¿qué organismos son productores?", ["El pasto y el maíz.", "El conejo y el ratón.", "El zorro y el águila.", "El saltamontes."],
  "Los productores fabrican su alimento por fotosíntesis y están en la base de la red.", "Productores = plantas (base). Consumidores primarios = herbívoros. Secundarios = los que comen herbívoros.", g)
C("EF", "c-eco", 2, "Según la red trófica, si una plaga acaba con el maíz, ¿qué animales se verían afectados directamente primero?", ["El ratón y el saltamontes.", "El conejo y el zorro.", "Solo el águila.", "El pasto."],
  "Las flechas que salen del maíz llegan al ratón y al saltamontes: son los que se alimentan de él.", "Sigue las flechas que SALEN del organismo afectado: esos son los primeros en sentirlo.", g)
C("EF", "c-eco", 3, "En la red trófica, si desaparece el zorro, lo más probable a corto plazo es que", ["aumente la población de conejos y ratones.", "disminuya la población de conejos.", "aumente la población de zorros en otra zona.", "el pasto crezca más rápido."],
  "El zorro come conejos y ratones; sin su depredador, sus poblaciones tienden a aumentar.", "Quita un depredador: sus presas aumentan (y luego pueden acabar con las plantas).", g)

# --- Pirámide de energía
C("EF", "c-eco", 2, "En un ecosistema, los productores tienen 10.000 kJ de energía. Si en cada nivel trófico solo pasa cerca del 10 %, ¿cuánta energía llega a los consumidores secundarios?", ["100 kJ", "1.000 kJ", "10 kJ", "5.000 kJ"],
  "Productores 10.000 → primarios 1.000 → secundarios 100 kJ.", "Regla del 10 %: cada escalón de la pirámide recibe aproximadamente la décima parte del anterior.")

# --- Célula: modelo
g = svg(380, 220, f'<ellipse cx="190" cy="110" rx="170" ry="95" fill="#d6efe6" stroke="{GREEN}" stroke-width="3"/>' + rect(22, 18, 336, 184, "none", GREEN, 4, 30) + circle(190, 110, 30, "#f6e6cc") + t(190, 114, "1", 14)
        + f'<ellipse cx="100" cy="80" rx="28" ry="14" fill="#9ad18b" stroke="{GREEN}"/>' + t(100, 84, "2", 13) + f'<ellipse cx="280" cy="150" rx="22" ry="11" fill="#f2b705" stroke="{GOLD}"/>' + t(280, 154, "3", 13) + rect(240, 50, 70, 40, "#dfe7fb", BLUE, 1.5, 10) + t(275, 75, "4", 13), "Célula (los números señalan organelos)")
C("UC", "c-cel", 2, "La figura representa una célula con pared celular. El organelo 2, de color verde, es el responsable de la fotosíntesis. ¿Cuál es y qué tipo de célula es?", ["Cloroplasto; célula vegetal.", "Mitocondria; célula animal.", "Núcleo; célula bacteriana.", "Ribosoma; célula animal."],
  "La pared celular y los cloroplastos son característicos de las células vegetales.", "Pared celular + cloroplastos + vacuola grande = célula vegetal.", g)
C("UC", "c-cel", 2, "En la célula de la figura, el organelo 1 contiene el material genético (ADN) y controla las funciones de la célula. ¿Cuál es?", ["El núcleo.", "La vacuola.", "La pared celular.", "El cloroplasto."],
  "El núcleo guarda el ADN y regula la actividad celular.", "Núcleo = centro de control (ADN). Mitocondria = energía. Cloroplasto = fotosíntesis.", g)

# --- Ósmosis (experimento con papas)
C("IN", "c-cel", 3, "Se colocan trozos iguales de papa en agua con distintas concentraciones de sal durante 1 hora y se mide su masa. ¿Qué explica que la papa pierda masa en agua muy salada?", [
  "El agua sale de las células de la papa hacia el medio más concentrado (ósmosis).", "La sal entra a la papa y la hace más liviana.", "La papa se disuelve en el agua salada.", "El agua salada calienta la papa."],
  "El agua se mueve por ósmosis desde donde hay menos soluto (dentro de la papa) hacia donde hay más (agua salada).", "Ósmosis: el AGUA va hacia donde hay más sal (más soluto).",
  {"type": "table", "title": "Cambio de masa de la papa después de 1 hora", "head": ["Concentración de sal (%)", "Cambio de masa (%)"], "rows": [[0, "+8"], [1, "+2"], [3, "−5"], [5, "−12"]]})
C("IN", "c-indag", 2, "En el experimento de la papa en agua salada, ¿cuál es la variable dependiente?", ["El cambio de masa de la papa.", "La concentración de sal.", "El tiempo (1 hora).", "El tamaño de los trozos."],
  "Lo que se mide como resultado es el cambio de masa.", HI)

# --- Fotosíntesis (Elodea)
C("IN", "c-cel", 2, "Se coloca una planta acuática a distintas distancias de una lámpara y se cuentan las burbujas de oxígeno por minuto. ¿Qué se concluye?", [
  "A mayor intensidad de luz (lámpara más cerca), mayor tasa de fotosíntesis.", "La luz no influye en la fotosíntesis.", "La planta produce más oxígeno lejos de la luz.", "Las burbujas son de dióxido de carbono."],
  "Cuanto más cerca de la lámpara, más burbujas de O₂: la luz favorece la fotosíntesis.", HT,
  {"type": "table", "title": "Burbujas de oxígeno por minuto", "head": ["Distancia a la lámpara (cm)", "Burbujas/min"], "rows": [[10, 40], [20, 25], [40, 12], [80, 4]]})
C("UC", "c-cel", 1, "¿Qué sustancias necesita una planta para hacer fotosíntesis?", ["Agua, dióxido de carbono y luz.", "Oxígeno y glucosa.", "Solo agua.", "Oxígeno y luz."],
  "6CO₂ + 6H₂O + luz → glucosa + 6O₂.", "Fotosíntesis: entra CO₂ + agua + luz; sale glucosa + O₂. La respiración hace lo contrario.")

# --- Genética
g = svg(260, 200, rect(80, 40, 160, 140) + line(160, 40, 160, 180) + line(80, 110, 240, 110) + t(120, 32, "A") + t(200, 32, "a") + t(68, 80, "A") + t(68, 150, "a") + t(120, 80, "AA") + t(200, 80, "Aa") + t(120, 150, "Aa") + t(200, 150, "aa"), "Cruce Aa × Aa")
C("UC", "c-gen", 2, "En el cuadro de Punnett de la figura, A (flor morada) domina sobre a (flor blanca). ¿Qué porcentaje de la descendencia tendrá flores moradas?", ["75 %", "25 %", "50 %", "100 %"],
  "AA, Aa y Aa tienen al menos un alelo dominante: 3 de 4 = 75 %.", "Fenotipo dominante = todas las casillas con al menos una letra mayúscula.", g)
C("EF", "c-gen", 3, "Dos padres de ojos cafés tienen un hijo de ojos azules (recesivo). ¿Cómo se explica?", ["Ambos padres son heterocigotos y le transmitieron cada uno el alelo recesivo.", "Uno de los padres tiene ojos azules escondidos.", "El hijo tuvo una mutación seguro.", "Los ojos azules son dominantes."],
  "Si ambos son Aa, hay 25 % de probabilidad de un hijo aa.", "Un hijo con rasgo recesivo de padres con rasgo dominante → ambos padres son portadores (heterocigotos).")
C("UC", "c-gen", 2, "Una característica que aparece en una persona porque está en su ADN y la heredó de sus padres es", ["el grupo sanguíneo.", "una cicatriz.", "el idioma que habla.", "el bronceado por el sol."],
  "El grupo sanguíneo está determinado genéticamente; las otras son adquiridas por el ambiente o el aprendizaje.", "Heredado (genes) vs. adquirido (ambiente, experiencias). Lo adquirido no se transmite a los hijos.")

# --- Sistema inmune / vacunas
C("EF", "c-cel", 2, "Las vacunas protegen contra enfermedades porque", ["entrenan al sistema inmune con una forma inofensiva del microorganismo para que produzca defensas.", "matan directamente a todos los microorganismos del cuerpo.", "son antibióticos.", "reemplazan los glóbulos blancos."],
  "La vacuna genera memoria inmunológica sin causar la enfermedad.", "Vacuna = entrenamiento del sistema inmune. Antibiótico = medicamento contra bacterias (no sirve contra virus).")
C("EF", "c-cts", 3, "Un paciente con gripe (causada por un virus) pide antibióticos. El médico se los niega porque", ["los antibióticos actúan contra bacterias, no contra virus, y su mal uso favorece bacterias resistentes.", "los antibióticos son peligrosos para todo el mundo.", "la gripe no es una enfermedad.", "los virus son más grandes que las bacterias."],
  "Los antibióticos no afectan a los virus; usarlos sin necesidad genera resistencia bacteriana.", "Virus → antivirales o vacunas. Bacterias → antibióticos.")

# --- Evolución / selección natural
C("EF", "c-evo", 3, "En una isla, las aves con picos más fuertes sobrevivieron mejor durante una sequía en la que solo quedaron semillas duras. Años después, la mayoría de aves tienen picos fuertes. Esto es un ejemplo de", ["selección natural.", "herencia de caracteres adquiridos.", "mutación provocada por la sequía.", "creación de una nueva especie en un año."],
  "Los individuos con rasgos ventajosos sobreviven y se reproducen más, y esos rasgos aumentan en la población.", "Selección natural: variación + ambiente que «elige» + herencia. El individuo no cambia por necesidad.")
C("EF", "c-evo", 3, "Una bacteria resistente a un antibiótico se vuelve más común en un hospital que usa mucho ese antibiótico. ¿Por qué?", ["El antibiótico elimina a las bacterias sensibles y las resistentes sobreviven y se reproducen.", "El antibiótico enseña a las bacterias a resistir.", "Las bacterias sensibles se convierten en resistentes al tocar el antibiótico.", "Las bacterias resistentes vienen del exterior."],
  "Es selección natural: el antibiótico es la presión que favorece a las resistentes.", "En evolución, el ambiente no crea el rasgo: selecciona a quien ya lo tenía.")

# --- Ciclo del agua / carbono
C("UC", "c-eco", 2, "¿Qué proceso del ciclo del carbono devuelve CO₂ a la atmósfera?", ["La respiración de los seres vivos.", "La fotosíntesis.", "La formación de nubes.", "La absorción de agua por las raíces."],
  "La respiración y la combustión liberan CO₂; la fotosíntesis lo absorbe.", "Fotosíntesis saca CO₂ del aire. Respiración y combustión lo devuelven.")

# --- Indagación: semillas y temperatura
C("IN", "c-indag", 2, "Se siembran 20 semillas en cada uno de cuatro recipientes a distinta temperatura y se cuenta cuántas germinan. ¿Qué conclusión es válida?", [
  "En este experimento, la mayor germinación ocurrió a 25 °C.", "Las semillas germinan mejor a 40 °C.", "La temperatura no influye en la germinación.", "Todas las plantas crecen mejor a 25 °C."],
  "A 25 °C germinaron 18 de 20. Concluir sobre «todas las plantas» va más allá de los datos.", "Conclusión válida = habla solo de lo medido (estas semillas, estas temperaturas).",
  {"type": "table", "title": "Germinación de 20 semillas de fríjol", "head": ["Temperatura (°C)", "Semillas germinadas"], "rows": [[10, 3], [18, 11], [25, 18], [40, 5]]})
C("IN", "c-indag", 3, "En el experimento de las semillas, un compañero dice que con un solo recipiente por temperatura los resultados son poco confiables. ¿Qué mejoraría el diseño?", [
  "Repetir el experimento con varios recipientes por temperatura y comparar los promedios.", "Usar menos semillas.", "Medir solo la temperatura más alta.", "Cambiar el tipo de semilla en cada recipiente."],
  "Las repeticiones (réplicas) reducen el efecto del azar.", "Más repeticiones = resultados más confiables. Cambiar varias cosas a la vez = resultados inútiles.")

# --- Gráfica: población de bacterias
C("IN", "c-cel", 2, "La gráfica muestra el número de bacterias en un cultivo. ¿Qué ocurre después de la hora 6?", ["La población deja de crecer porque se agotan los nutrientes o el espacio.", "Las bacterias se reproducen más rápido.", "Las bacterias mueren todas de inmediato.", "El cultivo se contamina con virus."],
  "Tras crecer rápido, la población se estabiliza en 800: el medio tiene recursos limitados.", HG,
  {"type": "line", "title": "Bacterias (miles)", "labels": ["0 h", "2", "4", "6", "8", "10"], "values": [10, 80, 400, 800, 810, 800]})

# --- Contaminación de un río (datos)
C("IN", "c-cts", 3, "Se mide el oxígeno disuelto en un río antes y después de una fábrica. ¿Qué hipótesis es razonable?", [
  "La fábrica podría estar vertiendo sustancias que reducen el oxígeno del agua.", "La fábrica produce oxígeno.", "Los peces producen menos oxígeno río abajo.", "El oxígeno no cambia a lo largo del río."],
  "El oxígeno baja de 8 a 3 mg/L justo después de la fábrica y se recupera lejos de ella.", "Hipótesis razonable: explica el patrón de los datos sin afirmar más de lo que muestran.",
  {"type": "table", "title": "Oxígeno disuelto en el río", "head": ["Punto de muestreo", "Oxígeno (mg/L)"], "rows": [["1 km antes de la fábrica", 8], ["Junto a la fábrica", 3], ["2 km después", 4], ["10 km después", 7]]})

# --- Sistema digestivo / órganos
C("UC", "c-cel", 1, "¿En qué órgano se absorbe la mayor parte de los nutrientes de los alimentos?", ["El intestino delgado.", "El estómago.", "El esófago.", "El intestino grueso."],
  "Las vellosidades del intestino delgado absorben los nutrientes hacia la sangre.", "Boca (mastica), estómago (digiere con ácido), intestino delgado (absorbe nutrientes), intestino grueso (absorbe agua).")

# --- Respiración y ejercicio
C("IN", "c-cel", 2, "Un estudiante mide su frecuencia respiratoria en reposo y después de correr. ¿Por qué aumenta al hacer ejercicio?", ["Los músculos necesitan más oxígeno para producir energía y eliminan más CO₂.", "Los pulmones se hacen más grandes.", "El corazón deja de bombear sangre.", "El cuerpo necesita menos oxígeno."],
  "La respiración celular aumenta con el ejercicio: más demanda de O₂ y más producción de CO₂.", HT,
  {"type": "table", "title": "Respiraciones por minuto", "head": ["Momento", "Respiraciones/min"], "rows": [["En reposo", 16], ["Después de caminar", 22], ["Después de correr", 38]]})

# --- Biodiversidad / especies invasoras
C("EF", "c-eco", 3, "En un lago se introdujo un pez que no es nativo y que no tiene depredadores allí. ¿Qué consecuencia es más probable?", ["Que su población crezca mucho y desplace a especies nativas.", "Que desaparezca en pocos días.", "Que aumente la diversidad del lago para siempre.", "Que se convierta en presa de las plantas."],
  "Sin depredadores ni competidores, las especies invasoras crecen sin control y afectan a las nativas.", "Especie invasora + sin depredadores = explosión de población y daño a las nativas (como el pez león o el hipopótamo en Colombia).")

# --- Tecnología: paneles solares (CTS)
C("EF", "c-cts", 2, "Un colegio instala paneles solares. ¿Cuál es una ventaja ambiental de esta decisión?", ["Reduce la emisión de gases de efecto invernadero al usar menos energía de combustibles fósiles.", "Produce energía también de noche sin baterías.", "Elimina por completo la contaminación del colegio.", "No requiere ningún mantenimiento."],
  "La energía solar no emite CO₂ al generarse; las demás opciones son exageraciones o errores.", "En CTS, desconfía de opciones absolutas («elimina por completo», «nunca», «ningún»).")

# --- Clasificación de seres vivos
C("UC", "c-cel", 2, "Un organismo es unicelular, no tiene núcleo definido y se reproduce por división. ¿A qué grupo pertenece?", ["Bacterias (procariotas).", "Hongos.", "Plantas.", "Animales."],
  "Sin núcleo definido = procariota; las bacterias son procariotas unicelulares.", "Procariota = sin núcleo (bacterias). Eucariota = con núcleo (hongos, plantas, animales, protistas).")

# --- Experimento: crecimiento de plantas con fertilizante
C("IN", "c-indag", 3, "Un agricultor dice que su fertilizante hace crecer más las plantas. Para comprobarlo, ¿qué grupo control necesita?", [
  "Plantas iguales en las mismas condiciones, pero sin fertilizante.", "Plantas con el doble de fertilizante.", "Plantas de otra especie con fertilizante.", "Plantas sin agua ni fertilizante."],
  "El grupo control es idéntico excepto por la variable que se estudia (el fertilizante).", "Grupo control = todo igual MENOS lo que quieres probar.")

# --- Lectura de gráfico de barras: especies por región
C("IN", "c-eco", 2, "La gráfica muestra el número de especies de aves registradas en cuatro zonas. ¿Qué zona tiene mayor biodiversidad de aves?", ["Bosque húmedo", "Páramo", "Ciudad", "Cultivo de palma"],
  "El bosque húmedo tiene 320 especies, mucho más que las otras zonas.", HG,
  {"type": "bar", "title": "Especies de aves registradas", "labels": ["Bosque húmedo", "Páramo", "Ciudad", "Cultivo de palma"], "values": [320, 90, 60, 45], "unit": "especies"})
C("EF", "c-eco", 3, "Con los datos de especies de aves (bosque 320, páramo 90, ciudad 60, palma 45), ¿qué explica que el cultivo de palma tenga tan pocas especies?", ["Es un monocultivo con poca variedad de alimento y refugio.", "En la palma hace demasiado frío.", "Las aves no pueden volar sobre cultivos.", "La palma produce oxígeno tóxico."],
  "Un monocultivo reemplaza la vegetación diversa, reduciendo hábitats y alimento.", "Más variedad de plantas = más hábitats = más especies de animales.")

# --- Lluvia ácida
C("EF", "c-cts", 3, "Cerca de una zona industrial, las estatuas de mármol se desgastan más rápido. ¿Qué lo explica?", ["La lluvia ácida, producida por gases como el SO₂, reacciona con el carbonato del mármol.", "El viento es más fuerte cerca de las industrias.", "Las fábricas producen oxígeno que oxida el mármol.", "El mármol se derrite por el calor de las fábricas."],
  "Los óxidos de azufre y nitrógeno forman ácidos con el agua de lluvia, que atacan el carbonato de calcio.", "Ácido + carbonato → reacción (burbujas de CO₂). Por eso el vinagre «come» el mármol.")

# --- Microscopio / escala
C("UC", "c-cel", 1, "Al observar una muestra con un microscopio de ocular 10× y objetivo 40×, el aumento total es", ["400×", "50×", "40×", "4.000×"],
  "Aumento total = ocular × objetivo = 10 × 40 = 400×.", "Aumento total del microscopio = aumento del ocular × aumento del objetivo.")

# --- Reproducción / mitosis
C("UC", "c-cel", 2, "Una célula de la piel se divide por mitosis. Las células resultantes", ["son idénticas a la célula original y tienen el mismo número de cromosomas.", "tienen la mitad de los cromosomas.", "son gametos.", "son de otra especie."],
  "La mitosis produce dos células genéticamente iguales; la meiosis produce gametos con la mitad de cromosomas.", "Mitosis = copias iguales (crecer y reparar). Meiosis = gametos con la mitad (reproducción sexual).")

# --- Indagación: confiabilidad de una afirmación publicitaria
C("IN", "c-cts", 3, "Un anuncio dice: «Nuestro jugo mejora la memoria: 9 de 10 personas que lo tomaron se sintieron más concentradas». ¿Qué le falta a esta afirmación para ser científicamente confiable?", [
  "Un grupo control que no tomara el jugo y una medición objetiva de la memoria.", "Más publicidad.", "Que el jugo sea más barato.", "Que lo diga un actor famoso."],
  "Sin grupo control ni medición objetiva, «sentirse concentrado» puede deberse a otros factores (efecto placebo).", "Desconfía de las conclusiones sin grupo control, con muestras pequeñas o basadas en opiniones.")
