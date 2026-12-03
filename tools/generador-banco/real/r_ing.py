from base import Q, ctx
H1 = "Parte 1: imagina el objeto o la persona de la descripción y descarta las palabras de otra categoría."
H2 = "Parte 2: subraya la palabra clave del aviso y pregúntate dónde la verías."
H3 = "Parte 3: identifica la función de la frase (ofrecer, agradecer, invitar, quejarse) y elige la respuesta natural."
H4 = "Parte 4: mira las palabras de alrededor del espacio: tiempo verbal, preposición o pronombre que exige la oración."
H5 = "Parte 5: busca en el texto la frase que dice lo mismo con otras palabras (paráfrasis)."
H6 = "Parte 6: pregunta «¿qué piensa o siente el autor?» y elige la opción que el texto sugiere aunque no lo diga literal."
H7 = "Parte 7: lee la oración completa; revisa conectores, comparativos y colocaciones antes de elegir."

for i, (d, w, o) in enumerate([
  ("You wear these on your hands when it is cold.", "gloves", ["socks", "scarf", "belt"]),
  ("You put this around your waist to hold up your trousers.", "belt", ["tie", "gloves", "cap"]),
  ("People use this to carry books to school.", "backpack", ["wallet", "umbrella", "jacket"]),
  ("You can ride this on the road; it has two wheels and an engine.", "motorbike", ["bicycle", "truck", "boat"]),
  ("This person helps sick animals.", "vet", ["nurse", "farmer", "pilot"]),
]):
    Q(f"ri-{i+1:03d}", "P1", "i-p1", 1, f"Which word matches the description? «{d}»", [w] + o, f"«{d}» = {w}.", H1)
for i, (n, w, o) in enumerate([
  ("Please do not feed the animals.", "at a zoo", ["in a bank", "at a cinema"]),
  ("Mind the gap between the train and the platform.", "at a station", ["in a library", "at a hospital"]),
  ("Silence, please. Exams in progress.", "at a school", ["at a stadium", "in a restaurant"]),
  ("Take one tablet twice a day after meals.", "on a medicine box", ["on a bus", "on a menu"]),
]):
    Q(f"ri-{i+6:03d}", "P2", "i-p2", 1, f"Where can you see this notice? «{n}»", [w] + o, f"El aviso «{n}» se ve {w}.", H2)
for i, (a, r, o) in enumerate([
  ("Grandma, shall I carry those bags for you?", "That's very kind of you.", ["I'm not afraid!", "Yes, I'm hungry."]),
  ("How much is that umbrella?", "It's twenty dollars.", ["It's blue.", "It's very big."]),
  ("I'm going on holiday to Cartagena!", "Have a great time!", ["I like swimming!", "Did you understand?"]),
  ("It rained a lot last night.", "Yes, the streets are still wet.", ["No, I don't have an umbrella.", "It's my birthday."]),
  ("Would you mind closing the window?", "No, not at all.", ["Yes, I would like.", "I'm closing it yesterday."]),
]):
    Q(f"ri-{i+10:03d}", "P3", "i-p3", 2, f"Complete the conversation. A: «{a}» B: «___»", [r] + o, f"Respuesta pertinente: «{r}».", H3)

x = ctx("ri-c-lake", "A trip to the lake (Part 4)", "reading", """
Last summer my family and I went to a lake in the mountains. We left home very early, ___(1)___ the sun came up. The road was long, ___(2)___ the views were beautiful. When we arrived, my brother and I ran to the water, but it was ___(3)___ than we expected! In the afternoon, we rented a small boat and sailed ___(4)___ the lake. My father, ___(5)___ loves fishing, caught three fish. It was the ___(6)___ day of the holidays.
""")
for i, (n, r, o) in enumerate([
  (1, "before", ["after", "while"]), (2, "but", ["because", "so"]), (3, "much colder", ["most cold", "more cold much"]),
  (4, "across", ["between", "under"]), (5, "who", ["which", "where"]), (6, "best", ["better", "good"])]):
    Q(f"ri-{i+15:03d}", "P4", "i-p4", 2, f"Choose the correct word for gap ({n}).", [r] + o, f"Gap ({n}): «{r}».", H4, x)
x = ctx("ri-c-chef", "From the market to the kitchen", "reading", """
Valentina Ríos is a young chef from Popayán. When she was a child, she spent every Saturday at the market with her grandmother, who sold fruit and vegetables. "I learned the names of more than fifty fruits before I learned to read," she says.

At eighteen, Valentina moved to Bogotá to study cooking. The first years were hard: she worked in a restaurant kitchen at night and studied during the day. She often thought about going back home, but her grandmother told her on the phone: "The market will always be here. Your dream will not wait."

Today, Valentina has her own small restaurant. Every dish on the menu uses ingredients from local farmers, and every month she changes the menu according to the season. She does not want to open more restaurants. "If I grow too much," she explains, "I will stop knowing the farmers by their names, and that is the most important part of my work."
""")
Q("ri-021", "P5", "i-p5", 1, "Valentina learned about fruits", ["at the market with her grandmother.", "at a cooking school in Bogotá.", "in a restaurant kitchen."], "«spent every Saturday at the market with her grandmother».", H5, x)
Q("ri-022", "P5", "i-p5", 2, "During her first years in Bogotá, Valentina", ["worked at night and studied during the day.", "lived with her grandmother.", "had her own restaurant."], "«she worked in a restaurant kitchen at night and studied during the day».", H5, x)
Q("ri-023", "P5", "i-p5", 2, "The menu of Valentina's restaurant", ["changes every month.", "never changes.", "has only fruit."], "«every month she changes the menu according to the season».", H5, x)
Q("ri-024", "P6", "i-p6", 3, "What did Valentina's grandmother want her to do?", ["Continue studying and follow her dream.", "Come back to Popayán to sell fruit.", "Open many restaurants.", "Stop cooking."], "«The market will always be here. Your dream will not wait» = sigue tu sueño.", H6, x)
Q("ri-025", "P6", "i-p6", 3, "Why doesn't Valentina want to open more restaurants?", ["She values her personal relationship with the farmers.", "She doesn't have enough money.", "Her grandmother doesn't allow it.", "She wants to go back to Popayán."], "Dice que si crece dejaría de conocer a los campesinos por su nombre, y eso es lo más importante.", H6, x)
Q("ri-026", "P6", "i-p6", 3, "Which word best describes Valentina?", ["Determined", "Lazy", "Shy", "Careless"], "Trabajó de noche, estudió de día y no se rindió: determinada.", H6, x)
for i, (s, r, o) in enumerate([
  ("Although the test was difficult, most students ___ it.", "passed", ["pass", "had pass", "passing"]),
  ("If I ___ more time, I would learn to play the guitar.", "had", ["have", "will have", "having"]),
  ("She has lived in Medellín ___ 2019.", "since", ["for", "during", "from"]),
  ("I'm not used to ___ up so early.", "getting", ["get", "got", "gets"]),
]):
    Q(f"ri-{i+27:03d}", "P7", "i-p7", 3, f"Choose the word or phrase that best completes the sentence: «{s}»", [r] + o, f"Opción correcta: «{r}».", H7)
