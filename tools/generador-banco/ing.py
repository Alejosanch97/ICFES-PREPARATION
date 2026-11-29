from core import *

B = Bank("ing", 55)
R = B.rng

# ============ PART 1 · vocabulary (descripción → palabra) ============
VOC = [
 ("You use this to cut paper.", "scissors"), ("You sleep on this.", "bed"), ("This person helps sick people in a hospital.", "nurse"), ("You wear these on your feet.", "shoes"),
 ("You can see films here.", "cinema"), ("You keep food cold in this.", "fridge"), ("This animal gives us milk.", "cow"), ("You use this to open a door.", "key"),
 ("People go here to borrow books.", "library"), ("This person flies a plane.", "pilot"), ("You need this when it rains.", "umbrella"), ("You put letters in this before sending them.", "envelope"),
 ("This is the first meal of the day.", "breakfast"), ("You use this to brush your teeth.", "toothbrush"), ("You can buy medicine here.", "pharmacy"), ("This person teaches students.", "teacher"),
 ("This is where planes take off and land.", "airport"), ("You wear this on your head.", "hat"), ("This fruit is yellow and long.", "banana"), ("You use this to call people.", "phone"),
 ("This person prepares food in a restaurant.", "chef"), ("You need this to take photos.", "camera"), ("It shows you the time on your wrist.", "watch"), ("You sit on this.", "chair"),
 ("This animal has a long neck.", "giraffe"), ("People swim in this.", "pool"), ("You use this to write on a board.", "marker"), ("This person repairs cars.", "mechanic"),
 ("You read news in this.", "newspaper"), ("You carry your books in this.", "backpack"), ("This person brings letters to your house.", "postman"), ("You keep money in this.", "wallet"),
 ("This place has many shops under one roof.", "mall"), ("You use this to dry your body after a shower.", "towel"), ("This is a very big ship that carries goods.", "cargo ship"), ("This person checks your teeth.", "dentist"),
 ("You put this on bread; it is made from milk.", "butter"), ("This vehicle has two wheels and no engine.", "bicycle"), ("You see stars and planets with this.", "telescope"), ("This person writes books.", "author"),
 ("You go here to see old and valuable objects.", "museum"), ("You need this to travel to another country.", "passport"), ("You use this to see in the dark.", "flashlight"), ("This animal can live in water and on land.", "frog"),
 ("This person protects people and catches criminals.", "police officer"), ("You use this to clean the floor.", "broom"), ("This is a day when you don't work or study.", "holiday"), ("This insect makes honey.", "bee"),
 ("You wear these to see better.", "glasses"), ("This person sells things in a store.", "shop assistant"), ("This vehicle takes sick people to hospital.", "ambulance"), ("This is the meal you eat at night.", "dinner"),
 ("You use this to send messages over the internet.", "email"), ("This person takes care of animals' health.", "vet"), ("You keep clothes in this.", "wardrobe"), ("This room is where you cook.", "kitchen"),
 ("This is frozen water.", "ice"), ("You plant flowers here.", "garden"), ("This person plays music in a band.", "musician"), ("You use these to eat soup.", "spoon"),
 ("This person designs buildings.", "architect"), ("This is a place where you can camp and see wild animals.", "national park"), ("This person works on a farm.", "farmer"), ("You can find sand and sea here.", "beach"),
 ("This is a hot drink made from beans.", "coffee"), ("You use this to carry shopping.", "bag"), ("This person helps you with legal problems.", "lawyer"), ("You look at yourself in this.", "mirror"),
 ("This person gives you a haircut.", "hairdresser"), ("You buy tickets here to travel by train.", "station"), ("This animal is the king of the jungle.", "lion"), ("You use this machine to wash clothes.", "washing machine"),
 ("This is a sport played with a ball and a net over it.", "volleyball"), ("This person reports the news on TV.", "journalist"), ("You write the things you have to buy on this.", "list"), ("This is the season after summer.", "autumn"),
]
WORDS = [w for _, w in VOC]
for d, w in VOC:
    B.add("P1", "i-p1", 1, f"Which word matches the description? «{d}»", w, R.sample([x for x in WORDS if x != w], 3), f"«{d}» = {w}.", "Parte 1: lee la descripción, imagina el objeto o la persona y busca la palabra. Descarta las que no son de la misma categoría (persona/lugar/objeto).")

# ============ PART 2 · notices (¿dónde lo ves?) ============
SIGNS = [("Please keep your seatbelt fastened while the sign is on.", "on a plane", ["in a supermarket", "in a classroom"]),
 ("Quiet please. Students are taking exams.", "at a school", ["at a football stadium", "at a concert"]), ("Please wash your hands before returning to work.", "in a restaurant kitchen", ["on a bus", "in a library"]),
 ("Fresh bread every morning from 6 a.m.", "at a bakery", ["at a bank", "at a hospital"]), ("Do not feed the animals.", "at a zoo", ["at a cinema", "in a hotel room"]),
 ("Mind the gap between the train and the platform.", "at a train station", ["at a swimming pool", "in a museum"]), ("Visiting hours: 2 p.m. to 6 p.m.", "at a hospital", ["at a beach", "in a park"]),
 ("No diving. Shallow water.", "at a swimming pool", ["in a library", "at an airport"]), ("Please return books by the due date.", "in a library", ["at a gas station", "in a restaurant"]),
 ("Take one ticket and wait for your number.", "at a bank", ["at a beach", "on a mountain"]), ("Check-out time is 12 noon.", "in a hotel", ["at a school", "at a gym"]),
 ("Turn off your mobile phone before the film starts.", "at a cinema", ["in a supermarket", "at a bus stop"]), ("Please do not touch the paintings.", "in a museum", ["in a kitchen", "at a zoo"]),
 ("Baggage claim, carousel 4.", "at an airport", ["at a hospital", "in a classroom"]), ("Today's special: chicken soup and rice.", "at a restaurant", ["at a pharmacy", "at a bank"]),
 ("Take two tablets every eight hours after meals.", "on a medicine box", ["on a bus ticket", "on a restaurant menu"]), ("Pay here. Cash or card.", "at a supermarket checkout", ["in a classroom", "in a forest"]),
 ("Lifeguard on duty from 9 a.m. to 5 p.m.", "at a beach", ["at a library", "at a cinema"]), ("Please put your trays here when you finish.", "in a school canteen", ["at a train station", "on a plane"]),
 ("Lockers available. Bring your own padlock.", "at a gym", ["at a restaurant", "at a post office"]), ("Stamps and parcels sold here.", "at a post office", ["at a zoo", "at a gym"]),
 ("Danger! Falling rocks.", "on a mountain road", ["in a supermarket", "in a classroom"]), ("Self-service: fill your tank and pay inside.", "at a gas station", ["at a museum", "at a school"]),
 ("Sale! 50% off all jackets.", "in a clothes shop", ["at a hospital", "at an airport gate"]), ("Exit only. No entry.", "at a car park", ["in a book", "on a medicine box"]),
 ("Please stand on the right.", "on an escalator", ["in a swimming pool", "in a bedroom"]), ("Keep off the grass.", "in a park", ["on a plane", "in a bank"]),
 ("Gate closes 20 minutes before departure.", "at an airport", ["at a cinema", "at a zoo"]), ("Children under 12 must be with an adult.", "at an amusement park", ["at an office", "at a bank"]),
 ("Out of order. Please use the stairs.", "on a lift (elevator)", ["on a sandwich", "on a bicycle"]), ("Ring the bell for service.", "at a hotel reception", ["on a beach", "in a forest"]),
 ("Fitting rooms: maximum 3 items.", "in a clothes shop", ["at a hospital", "at a school"]), ("Platform 2: trains to the city centre.", "at a train station", ["at a bakery", "at a gym"]),
 ("Please recycle your plastic bottles here.", "next to a recycling bin", ["on a medicine box", "on a menu"]), ("Shoes must be removed before entering the play area.", "at a children's play centre", ["at a car park", "at a post office"]),
 ("Last entry 30 minutes before closing time.", "at a museum", ["on a bus", "in a kitchen"]), ("Seats reserved for elderly and pregnant passengers.", "on a bus", ["in a classroom", "at a beach"]),
 ("Fire exit. Keep clear.", "in a public building", ["on a food label", "on a passport"]), ("Best before: 12/05.", "on a food package", ["on a train", "on a door"]),
 ("Speed limit 30 km/h. School zone.", "on a road near a school", ["in a library", "at a pharmacy"]), ("Free Wi-Fi for customers. Ask for the password.", "at a café", ["on a mountain", "in a hospital room"]),
 ("Please wear a helmet at all times.", "at a construction site", ["in a cinema", "at a restaurant"]), ("No pets allowed, except guide dogs.", "at a supermarket entrance", ["at a dog park", "at a vet"]),
 ("Ticket valid for one journey only.", "on a bus or metro ticket", ["on a shampoo bottle", "on a school notebook"]),
]
for t, place, wr in SIGNS:
    B.add("P2", "i-p2", 1, f"Where can you see this notice? «{t}»", place, wr, f"El aviso «{t}» aparece {place.replace('on a ', 'en un ').replace('at a ', 'en un ').replace('in a ', 'en un ') if False else 'en: ' + place}.", "Parte 2: subraya la palabra CLAVE del aviso (seatbelt → avión, platform → estación, tablets → medicina).", nopts=3)

# ============ PART 3 · conversations ============
CONV = [("Would you like some more juice?", "No, thanks. I'm fine.", ["Yes, I like juice.", "It's on the table."]),
 ("How long have you lived here?", "For about five years.", ["Since next week.", "It's very long."]), ("Can you help me with my homework?", "Sure, what do you need?", ["Yes, I did it.", "It was easy."]),
 ("I failed my maths exam.", "Oh no! Don't worry, you can try again.", ["Congratulations!", "That's a good idea."]), ("What time does the film start?", "At half past seven.", ["It's a comedy.", "For two hours."]),
 ("Do you mind if I open the window?", "Not at all. Go ahead.", ["Yes, it's a window.", "I don't have a window."]), ("Let's go to the beach this weekend.", "Great idea! I'll bring sandwiches.", ["I went last year.", "The beach is blue."]),
 ("How was your trip to Cartagena?", "Amazing! The weather was perfect.", ["By plane.", "Next month."]), ("Excuse me, is this seat free?", "Yes, please sit down.", ["It costs nothing.", "I'm free on Monday."]),
 ("Thank you so much for the present!", "You're welcome. I'm glad you like it.", ["Yes, it's a present.", "Me too."]), ("Have you ever been to London?", "No, but I'd love to go.", ["Yes, I go tomorrow.", "London is big."]),
 ("I'm sorry I'm late.", "That's OK. We haven't started yet.", ["You're welcome.", "I'm late too."]), ("What does your brother look like?", "He's tall and has curly hair.", ["He likes football.", "He's fine, thanks."]),
 ("Could I speak to Mr. Pérez, please?", "I'm afraid he's out. Can I take a message?", ["Yes, he speaks Spanish.", "I'm Mr. Pérez's car."]), ("What's the weather like today?", "It's cloudy and a bit cold.", ["I like the weather.", "It's Monday."]),
 ("Shall we take a taxi or the bus?", "The bus is cheaper. Let's take it.", ["I don't have a car.", "Yes, please."]), ("How often do you go to the gym?", "Three times a week.", ["For one hour.", "Last Saturday."]),
 ("Is there a bank near here?", "Yes, there's one next to the pharmacy.", ["Yes, I have money.", "No, I don't work there."]), ("I've got a terrible headache.", "Why don't you take a rest?", ["Me too, it's great.", "I'm happy for you."]),
 ("Whose bag is this?", "I think it's Ana's.", ["It's a red bag.", "It's in the bag."]), ("What are you going to do after school?", "I'm going to study for the test.", ["I did my homework.", "I like school."]),
 ("Do you know where my keys are?", "Did you check your jacket?", ["Yes, they are keys.", "I don't like keys."]), ("How much is this T-shirt?", "It's 30,000 pesos.", ["It's medium.", "It's cotton."]),
 ("Why are you so happy?", "I passed my driving test!", ["Because I'm sad.", "Yes, I am."]), ("Can I borrow your pen?", "Of course, here you are.", ["Yes, I borrowed it.", "It's my pen."]),
 ("What do you do?", "I'm a nurse at the city hospital.", ["I'm fine.", "I do it every day."]), ("Would you rather watch a film or play a game?", "I'd rather watch a film.", ["Yes, I would.", "I watched it."]),
 ("I can't find the remote control.", "Have you looked under the sofa?", ["The TV is new.", "I can't either control it."]), ("Are you coming to the party tonight?", "I'm not sure. I have to ask my parents.", ["I came yesterday.", "It's a party."]),
 ("How do you spell your surname?", "S-Á-N-C-H-E-Z.", ["It's Sánchez family.", "My surname is long."]), ("Did you enjoy the concert?", "Yes, it was fantastic!", ["Yes, I will enjoy it.", "No, I don't have one."]),
 ("Where were you born?", "In a small town near Tunja.", ["In 2008.", "Because my parents lived there."]), ("Could you turn the music down, please?", "Oh, sorry. Is that better?", ["Yes, I like music.", "It's down there."]),
 ("What's your favourite subject?", "Biology. I love learning about animals.", ["My school is big.", "I have six subjects."]), ("I'm thinking of learning French.", "That's a good idea. It's a beautiful language.", ["I'm French.", "Yes, I think."]),
 ("How are you getting to the airport?", "My dad is going to drive me.", ["At six o'clock.", "It's far."]), ("Do you need anything from the shop?", "Yes, could you get some milk?", ["I need a shop.", "It's closed yesterday."]),
 ("What happened to your arm?", "I fell off my bike.", ["It's my left arm.", "It's going to be OK tomorrow."]), ("May I come in?", "Yes, please. Take a seat.", ["Yes, you came.", "I'm in."]),
 ("It's so hot in here!", "Shall I switch on the fan?", ["Yes, it's cold.", "I'm not here."]), ("When is your birthday?", "On the fifteenth of March.", ["I'm sixteen.", "At my house."]),
 ("Do you want to order now?", "Yes, I'll have the fish, please.", ["Yes, I ordered.", "The menu is long."]), ("I'm really nervous about the interview.", "You'll be fine. You've prepared a lot.", ["Me too, I like interviews.", "Congratulations on the interview."]),
 ("Which bus goes to the centre?", "Number 14. It stops right there.", ["It's a red bus.", "I go by bus."]), ("Have you finished the project?", "Not yet. I need one more day.", ["Yes, I'll finish it.", "The project is interesting."]),
 ("Is it OK to take photos here?", "Yes, but no flash, please.", ["Yes, it's a photo.", "I don't have photos."]), ("What do you usually have for breakfast?", "Eggs and arepa, and a cup of hot chocolate.", ["At seven.", "In the kitchen."]),
 ("Can you recommend a good book?", "Try 'The Little Prince'. It's short and beautiful.", ["I read a book.", "Books are expensive."]), ("How tall are you?", "About one metre seventy.", ["I'm fifteen.", "I'm fine."]),
 ("Why don't we study together tomorrow?", "Good idea. Shall we meet at the library?", ["Because it's tomorrow.", "We studied."]),
]
for a, good, wr in CONV:
    B.add("P3", "i-p3", 2, f"Complete the conversation. A: «{a}» B: «___»", good, wr, f"La respuesta debe ser pertinente a lo que dijo A: «{good}».", "Parte 3: identifica la FUNCIÓN de la frase (ofrecer, pedir permiso, disculparse, preguntar frecuencia) y busca la respuesta natural. «How often» → frecuencia; «How long» → duración.", nopts=3)

# ============ PART 4 · grammar cloze (3 options) ============
G4 = [("My sister ___ in a bank. She is a cashier.", "works", ["work", "working"], "Presente simple 3.ª persona: + s."),
 ("We ___ to the museum last Sunday.", "went", ["go", "goes"], "Pasado simple: last Sunday."), ("Look! The baby ___.", "is sleeping", ["sleeps", "slept"], "Presente continuo: «Look!» indica acción en curso."),
 ("There ___ some milk in the fridge.", "is", ["are", "be"], "Milk es incontable → is."), ("There ___ three apples on the table.", "are", ["is", "be"], "Plural → are."),
 ("She is ___ than her brother.", "taller", ["tall", "tallest"], "Comparativo: adjetivo corto + er + than."), ("This is the ___ day of my life!", "best", ["good", "better"], "Superlativo de good: the best."),
 ("I ___ never ___ sushi.", "have / eaten", ["has / eaten", "have / ate"], "Presente perfecto: have + participio."), ("You ___ wear a helmet when you ride a motorbike. It's the law.", "must", ["can", "might"], "Obligación: must."),
 ("He ___ swim very well; he has won many medals.", "can", ["must", "should"], "Habilidad: can."), ("You look tired. You ___ go to bed early.", "should", ["must not", "can't"], "Consejo: should."),
 ("I'm going ___ visit my grandmother tomorrow.", "to", ["for", "at"], "Futuro con going to + verbo."), ("The class starts ___ 7 o'clock.", "at", ["in", "on"], "Hora → at."),
 ("My birthday is ___ June.", "in", ["on", "at"], "Mes → in."), ("We have English class ___ Monday.", "on", ["in", "at"], "Día → on."),
 ("___ you like pizza?", "Do", ["Are", "Does"], "Pregunta en presente simple con you → Do."), ("___ she live near here?", "Does", ["Do", "Is"], "She → Does."),
 ("They ___ watching TV when the phone rang.", "were", ["was", "are"], "Pasado continuo: they were + -ing."), ("How ___ water do you drink every day?", "much", ["many", "long"], "Incontable → how much."),
 ("How ___ brothers do you have?", "many", ["much", "often"], "Contable plural → how many."), ("This book was ___ by Gabriel García Márquez.", "written", ["wrote", "write"], "Voz pasiva: was + participio."),
 ("If it rains, we ___ stay at home.", "will", ["would", "are"], "Primer condicional: if + presente, will + verbo."), ("I don't have ___ money.", "any", ["some", "a"], "Negativa → any."),
 ("Can I have ___ water, please?", "some", ["any", "an"], "Ofrecimiento/petición → some."), ("She ___ to school by bus every day.", "goes", ["go", "going"], "3.ª persona: goes."),
 ("I ___ my keys. I can't find them!", "have lost", ["lose", "am losing"], "Presente perfecto con resultado actual."), ("My parents ___ married for twenty years.", "have been", ["are", "were being"], "For + periodo → presente perfecto."),
 ("He is interested ___ science.", "in", ["on", "at"], "Interested in."), ("We ___ go to the party because we were sick.", "couldn't", ["can't", "mustn't"], "Pasado de can (negativo): couldn't."),
 ("Be quiet! The baby ___ to sleep.", "is trying", ["tries", "tried"], "Acción en este momento → presente continuo."), ("Paula is ___ intelligent girl.", "an", ["a", "the"], "Vocal (i) → an."),
 ("I live ___ Medellín.", "in", ["on", "at"], "Ciudad → in."), ("___ is your favourite singer?", "Who", ["What", "Where"], "Persona → who."),
 ("___ did you go on holiday? — To Santa Marta.", "Where", ["When", "Who"], "Lugar → where."), ("She speaks English very ___.", "well", ["good", "better"], "Adverbio de good → well."),
 ("The museum is ___ the bank and the park.", "between", ["among", "on"], "Entre dos → between."), ("My father ___ coffee every morning.", "drinks", ["drink", "drinking"], "Hábito, 3.ª persona."),
 ("I'm not as fast ___ my friend.", "as", ["than", "like"], "as + adj + as."), ("They ___ in Cali since 2015.", "have lived", ["live", "lived"], "Since → presente perfecto."),
 ("Don't ___ the dog. It's sleeping.", "wake", ["waking", "woke"], "Imperativo negativo: Don't + verbo base."), ("What ___ you doing yesterday at 8 p.m.?", "were", ["did", "are"], "Pasado continuo pregunta."),
 ("This phone is ___ expensive than that one.", "more", ["most", "much"], "Adjetivo largo → more ... than."), ("Elephants are the ___ land animals.", "biggest", ["bigger", "big"], "Superlativo."),
 ("I usually ___ up at six.", "get", ["gets", "getting"], "I + verbo base."), ("He said that he ___ tired.", "was", ["is being", "be"], "Estilo indirecto: is → was."),
 ("The windows ___ cleaned every week.", "are", ["is", "be"], "Pasiva presente plural."), ("I'd like ___ a doctor in the future.", "to be", ["be", "being"], "Would like + to + verbo."),
 ("She enjoys ___ novels.", "reading", ["read", "to reads"], "Enjoy + -ing."), ("My mother made me ___ my room.", "clean", ["to clean", "cleaning"], "Make + objeto + verbo base."),
 ("It's ___ hot to play football.", "too", ["very much", "enough"], "too + adjetivo + to."), ("He isn't old ___ to drive.", "enough", ["too", "so"], "adjetivo + enough."),
 ("We arrived ___ the airport at 6 p.m.", "at", ["to", "in"], "Arrive at (lugar específico)."), ("I've known her ___ ten years.", "for", ["since", "during"], "For + periodo."),
 ("I've known her ___ 2019.", "since", ["for", "from"], "Since + punto en el tiempo."), ("The children ___ playing in the park now.", "are", ["is", "was"], "Plural, ahora → are."),
 ("Neither Ana ___ Luis came to class.", "nor", ["or", "and"], "Neither ... nor."), ("This is the man ___ helped me.", "who", ["which", "where"], "Pronombre relativo para personas: who."),
 ("That's the house ___ I was born.", "where", ["which", "who"], "Lugar → where."), ("I have two cats. ___ names are Luna and Sol.", "Their", ["There", "They're"], "Posesivo → their."),
]
for q, a, w, ex in G4:
    B.add("P4", "i-p4", 1 if len(q) < 40 else 2, f"Choose the correct option: «{q}»", a, w, ex, "Parte 4: mira las palabras «pista» alrededor del espacio (yesterday → pasado; since/for → presente perfecto; Look! → continuo).", nopts=3)

# ============ PART 7 · cloze B1 (4 options) ============
G7 = [("Although it was raining, they ___ to go for a walk.", "decided", ["decide", "deciding", "had decide"]),
 ("If I ___ more money, I would travel around the world.", "had", ["have", "will have", "would have"]), ("By the time we arrived, the film ___ already started.", "had", ["has", "was", "have"]),
 ("She asked me where I ___.", "lived", ["live", "do live", "am living"]), ("I wish I ___ play the guitar.", "could", ["can", "will", "am able"]),
 ("The new bridge ___ next year.", "will be built", ["will build", "builds", "is building"]), ("He's used to ___ up early.", "getting", ["get", "got", "gets"]),
 ("You'd better ___ an umbrella; it looks like rain.", "take", ["to take", "taking", "took"]), ("I'm looking forward to ___ you again.", "seeing", ["see", "saw", "be seeing"]),
 ("The more you practise, the ___ you get.", "better", ["good", "best", "well"]), ("She has been working here ___ she finished university.", "since", ["for", "during", "while"]),
 ("Unless you study, you ___ pass the exam.", "won't", ["will", "would", "don't"]), ("It was ___ a beautiful day that we went to the beach.", "such", ["so", "very", "too"]),
 ("The film was ___ boring that I fell asleep.", "so", ["such", "very", "too much"]), ("I'd rather you ___ smoke in the house.", "didn't", ["don't", "won't", "not"]),
 ("Scientists ___ that the planet is getting warmer.", "have warned", ["has warned", "warning", "are warn"]), ("The museum, ___ was built in 1823, is the oldest in the city.", "which", ["who", "where", "what"]),
 ("If she had studied, she ___ the test.", "would have passed", ["would pass", "will pass", "passed"]), ("Despite ___ tired, he kept running.", "being", ["be", "was", "he was"]),
 ("We need to reduce the ___ of plastic we use.", "amount", ["number", "many", "few"]), ("The number of tourists ___ increased this year.", "has", ["have", "are", "were"]),
 ("He apologised ___ being late.", "for", ["of", "about", "to"]), ("She succeeded ___ finding a job.", "in", ["on", "at", "to"]),
 ("Many species are in danger of ___ extinct.", "becoming", ["become", "became", "to become"]), ("It's important ___ young people to vote.", "for", ["to", "of", "that"]),
 ("I can't afford ___ a new phone.", "to buy", ["buying", "buy", "bought"]), ("The teacher made us ___ the essay again.", "write", ["to write", "writing", "wrote"]),
 ("They suggested ___ a meeting on Friday.", "having", ["to have", "have", "had"]), ("Hardly ___ the bell rung when the students left.", "had", ["has", "did", "was"]),
 ("She speaks English ___ she had lived in London.", "as if", ["even", "unless", "so that"]), ("We left early ___ we wouldn't miss the bus.", "so that", ["because of", "although", "unless"]),
 ("___ of the two options is good for me.", "Neither", ["None", "Nobody", "Nothing"]), ("Coffee is grown in Colombia, ___ is famous worldwide.", "which", ["that", "who", "where"]),
 ("The project must ___ by Friday.", "be finished", ["finish", "finished", "be finishing"]), ("I haven't seen him ___ ages.", "for", ["since", "from", "during"]),
 ("She is the only person ___ knows the password.", "who", ["which", "whom", "whose"]), ("He told me ___ to worry.", "not", ["don't", "no", "doesn't"]),
 ("Social media can have both positive and negative ___ on teenagers.", "effects", ["affects", "affected", "effective"]), ("The company is trying to ___ its carbon emissions.", "reduce", ["reduction", "reducing", "reduced"]),
 ("Deforestation ___ to the loss of many habitats.", "leads", ["lead", "leading", "is lead"]), ("Recycling helps to ___ natural resources.", "save", ["spend", "waste", "lose"]),
 ("She is ___ in learning Japanese.", "interested", ["interesting", "interest", "interests"]), ("The lecture was really ___; everyone paid attention.", "interesting", ["interested", "interest", "interestingly"]),
 ("Our team ___ the match by two goals.", "won", ["beat", "earned", "gained"]), ("Can you ___ me your notes from yesterday?", "lend", ["borrow", "loan of", "take"]),
 ("I'm going to ___ a photo of the sunset.", "take", ["make", "do", "have"]), ("Please ___ your homework before you watch TV.", "do", ["make", "take", "have"]),
 ("The price of food has ___ a lot this year.", "risen", ["raised", "rose", "rised"]), ("He ___ his hand to ask a question.", "raised", ["rose", "risen", "rised"]),
 ("If I were you, I ___ talk to the teacher.", "would", ["will", "am", "should have"]), ("The festival takes ___ every August.", "place", ["part", "time", "care"]),
 ("Many young people ___ part in volunteer programmes.", "take", ["make", "do", "have"]), ("She ran out ___ money before the end of the trip.", "of", ["from", "off", "with"]),
 ("You should look ___ the word in a dictionary.", "up", ["for", "after", "into"]), ("Who will look ___ the dog while we're away?", "after", ["up", "for", "into"]),
 ("Turn ___ the lights when you leave the room.", "off", ["on", "up", "in"]), ("Their plane was delayed ___ the storm.", "because of", ["because", "although", "so"]),
 ("The more trees we plant, the ___ the air will be.", "cleaner", ["clean", "cleanest", "more clean"]), ("Not only ___ she sing, but she also plays the piano.", "does", ["is", "has", "do"]),
 ("___ he was young, he lived in the countryside.", "When", ["While", "During", "For"]), ("I fell asleep ___ the film.", "during", ["while", "for", "when"]),
 ("Tickets can ___ online.", "be bought", ["buy", "bought", "be buying"]), ("I'd like to know what time ___.", "the train leaves", ["does the train leave", "leaves the train", "the train does leave"]),
 ("Climate change is one of the biggest ___ facing humanity.", "challenges", ["challenging", "challenged", "challenge's"]), ("Water ___ at 100 °C at sea level.", "boils", ["boil", "is boiling", "boiled"]),
 ("Online classes allow students to learn at their own ___.", "pace", ["piece", "peace", "place"]), ("The teacher gave us some useful ___ for the exam.", "advice", ["advices", "advise", "an advice"]),
 ("There are fewer ___ in the park than last year.", "people", ["peoples", "person", "persons'"]), ("I'll call you as soon as I ___ home.", "get", ["will get", "got", "am getting"]),
 ("They have lived here ___ they were children.", "since", ["for", "ago", "from"]), ("The flight was cancelled; ___, we had to stay another night.", "therefore", ["however", "although", "despite"]),
 ("She studied hard; ___, she didn't pass.", "however", ["therefore", "so", "because"]), ("Plastic waste ___ in the ocean harms marine life.", "found", ["finding", "finds", "to find"]),
]
for q, a, w in G7:
    B.add("P7", "i-p7", 3 if any(k in q for k in ["had", "Hardly", "Not only", "wish", "rather"]) else 2, f"Choose the word or phrase that best completes the sentence: «{q}»", a, w, f"Opción correcta: «{a}».", "Parte 7 (B1): revisa la estructura completa de la oración: conectores (although, despite, unless), condicionales y colocaciones (make/do/take).")

# ============ PART 5 y 6 · lectura ============
READ = [
("r-coffee", "Coffee farmers and climate", [
 "Colombia is famous for its coffee, which grows on the slopes of the Andes. For more than a century, small family farms have produced most of the country's coffee. However, farmers say the weather has become less predictable.",
 "Rain sometimes comes too early, when the coffee plants are flowering, and the flowers fall. In other years, long dry periods make the beans smaller. Higher temperatures have also helped a pest called the coffee berry borer to move up the mountains, where it was not common before.",
 "Some farmers are planting new varieties that resist disease and heat. Others grow trees between the coffee plants to give shade and keep the soil wet. 'We cannot control the climate,' says Rosa, a farmer from Huila, 'but we can change the way we work.'"],
 [("P5", 1, "Most of Colombia's coffee is produced by", "small family farms.", ["large international companies.", "the government."]),
  ("P5", 1, "When rain comes too early,", "the coffee flowers fall.", ["the beans become bigger.", "the pest disappears."]),
  ("P5", 2, "The coffee berry borer is now found", "higher in the mountains than before.", ["only at sea level.", "in fewer places than before."]),
  ("P5", 2, "Farmers plant trees between coffee plants to", "give shade and keep the soil wet.", ["sell the wood.", "attract more pests."]),
  ("P6", 3, "What is Rosa's attitude towards climate change?", "Practical: she believes farmers can adapt their methods.", ["Hopeless: she thinks nothing can be done.", "Indifferent: she says it does not affect her.", "Angry: she blames the government."]),
  ("P6", 3, "What is the main purpose of the text?", "To explain how climate change affects coffee farmers and how they respond.", ["To advertise a coffee brand.", "To describe how to prepare coffee.", "To compare Colombian and Brazilian coffee."])]),
("r-library", "The night library", [
 "In a small town in the north of Colombia, the public library used to close at 5 p.m. Most students could not use it because they worked in the afternoons to help their families.",
 "Two years ago, a group of volunteers decided to open the library from 6 to 10 p.m. At first only a few people came. Now, more than sixty students visit every night. They do homework, borrow books and use the computers.",
 "'Before, I did my homework on my phone in the street because there was light there,' says Andrés, 16. 'Now I have a quiet place and people who help me.' The town council has promised to pay for a night librarian next year."],
 [("P5", 1, "Before the change, many students couldn't use the library because", "they worked in the afternoons.", ["it was too far away.", "it had no books."]),
  ("P5", 1, "Who started opening the library at night?", "A group of volunteers.", ["The town council.", "The students' parents."]),
  ("P5", 2, "How many students visit the library each night now?", "More than sixty.", ["Only a few.", "About six."]),
  ("P6", 2, "Why did Andrés do his homework in the street?", "Because he needed light and had no other place.", ["Because he liked the noise.", "Because the library was open there.", "Because his teacher told him to."]),
  ("P6", 3, "What can we infer about the project?", "It has been successful enough to get official support.", ["It will close next year.", "Students don't like it.", "It only helps adults."])]),
("r-sloth", "The slowest mammal", [
 "Sloths live in the tropical forests of Central and South America, including Colombia. They spend almost all their lives hanging upside down in trees, and they move so slowly that algae grow on their fur, giving it a green colour.",
 "Their slowness is not laziness: it is a strategy. Sloths eat leaves, which give them very little energy, so they save energy by moving very little and keeping a low body temperature. The green algae also help them hide from eagles and jaguars.",
 "Sloths come down to the ground only about once a week, which is the most dangerous moment of their lives. Unfortunately, the destruction of forests and illegal pet trade are making their survival more difficult."],
 [("P5", 1, "Why is the sloth's fur sometimes green?", "Because algae grow on it.", ["Because it eats green leaves.", "Because it paints itself."]),
  ("P5", 2, "Sloths move slowly mainly because", "their food gives them little energy.", ["they are lazy.", "they are always sick."]),
  ("P6", 2, "According to the text, the algae are useful because they", "help sloths hide from predators.", ["give sloths food.", "make sloths faster.", "keep sloths warm."]),
  ("P6", 3, "The word 'strategy' in paragraph 2 suggests that slowness is", "an adaptation that helps them survive.", ["a disease.", "a temporary problem.", "something they learn from humans."]),
  ("P5", 2, "When are sloths in the most danger?", "When they come down to the ground.", ["When they sleep in trees.", "When it rains."])]),
("r-email", "An email to a friend", [
 "Hi Laura! How are you? Guess what — I finally got the scholarship for the exchange programme! I'm leaving for Canada in August and I'll stay with a host family in Toronto for five months.",
 "I'm really excited, but also a bit nervous. My English is OK, but people there speak so fast! My host family has two kids and a dog, so I think I'll practise a lot. I've also heard the winter is extremely cold, so my mum wants to buy me the biggest coat in the world, haha.",
 "Before I go, let's meet for a farewell coffee. Are you free next Saturday? Write soon! Love, Camila."],
 [("P5", 1, "Camila is writing to", "tell her friend good news and invite her to meet.", ["ask for money.", "complain about Canada."]),
  ("P5", 1, "How long will Camila stay in Toronto?", "Five months.", ["Two months.", "One year."]),
  ("P6", 2, "Why is Camila nervous?", "She worries about understanding people who speak fast.", ["She doesn't like dogs.", "She has never travelled by plane.", "She didn't get the scholarship."]),
  ("P6", 3, "The phrase 'the biggest coat in the world' is used to", "exaggerate in a funny way how worried her mother is about the cold.", ["describe a real coat she bought.", "complain about her mother.", "explain the weather in Colombia."]),
  ("P5", 2, "What does Camila suggest at the end?", "Meeting for a farewell coffee.", ["Going to Canada together.", "Calling her host family."])]),
("r-screens", "Teenagers and screens", [
 "A recent survey of 2,000 teenagers found that they spend an average of seven hours a day looking at screens, not including schoolwork. Many said they check their phones within five minutes of waking up.",
 "Experts are worried about the effects on sleep. The blue light from screens can delay the production of melatonin, the hormone that tells our body it is time to sleep. Teenagers who use their phones in bed sleep, on average, one hour less than those who don't.",
 "However, the researchers also point out that not all screen time is the same. Video calls with family, creating music or learning a language online can be positive. 'The question is not how many hours,' says one psychologist, 'but what you do with them and what you stop doing because of them.'"],
 [("P5", 1, "According to the survey, teenagers spend about how many hours a day on screens (not including schoolwork)?", "Seven.", ["Five.", "Two."]),
  ("P5", 2, "Blue light from screens can", "delay the hormone that helps us sleep.", ["make us sleep earlier.", "improve our eyesight."]),
  ("P6", 3, "What is the psychologist's main point?", "The quality and impact of screen time matter more than the number of hours.", ["Teenagers should never use screens.", "Seven hours is a healthy amount.", "Video calls are dangerous."]),
  ("P6", 2, "The word 'However' at the start of paragraph 3 introduces", "a different perspective that balances the previous concerns.", ["an example of the same problem.", "the conclusion of the survey.", "a new survey."]),
  ("P6", 3, "Which title best summarises the text?", "Screen time: not just a question of hours", ["Why teenagers love phones", "How to make music online", "The history of melatonin"])]),
("r-festival", "The flower festival", [
 "Every August, the city of Medellín celebrates the Feria de las Flores. The most famous event is the 'Desfile de Silleteros', when farmers from Santa Elena carry huge flower arrangements on their backs through the streets.",
 "These arrangements, called 'silletas', can weigh more than 70 kilos. The tradition comes from a time when farmers carried flowers, and sometimes people, down the mountains to sell in the city. Today, it is a symbol of the region's identity and was declared part of the nation's cultural heritage.",
 "Thousands of tourists visit the city during the festival, which also includes concerts, classic car parades and horse shows."],
 [("P5", 1, "When does the Feria de las Flores take place?", "In August.", ["In December.", "In March."]),
  ("P5", 2, "What are 'silletas'?", "Large flower arrangements carried on the back.", ["Chairs for tourists.", "Traditional dances."]),
  ("P5", 2, "In the past, farmers carried flowers down the mountains to", "sell them in the city.", ["decorate churches.", "give them to tourists."]),
  ("P6", 3, "Why is the Desfile de Silleteros important today?", "It represents the cultural identity of the region.", ["It is the only event of the festival.", "It is a sports competition.", "It is a modern invention."]),
  ("P6", 2, "The last paragraph mainly", "lists other activities of the festival.", ["explains how to make a silleta.", "criticises tourists.", "describes the weather."])]),
]
for rid, ti, paras, qs in READ:
    B.context(rid, ti, "\n\n".join(paras), "reading")
    for part, n, q, a, w in qs:
        B.add(part, "i-p5" if part == "P5" else "i-p6", n, q, a, w, "La respuesta está en el texto (P5: literal, paráfrasis) o se deduce de él (P6: inferencia, intención del autor).",
              "Parte 5: busca la frase del texto que dice lo mismo con otras palabras. Parte 6: pregunta «¿por qué el autor dice esto?».", ctx=rid, nopts=3 if part == "P5" else 4)

# P1 inversa
for d, w in VOC:
    B.add("P1", "i-p1", 1, f"What is the best description of «{w}»?", d, [x for x, y in R.sample(VOC, 4) if y != w][:3], f"{w}: {d}", "Asocia palabras por categorías: profesiones, lugares, objetos de la casa, animales.")
G4b = [("I ___ my homework yet.", "haven't finished", ["didn't finish", "don't finish"], "Yet en negativa → presente perfecto."), ("She ___ to Brazil twice.", "has been", ["went", "is going"], "Experiencia sin tiempo definido → presente perfecto."),
 ("When I was a child, I ___ play in the river.", "used to", ["use to", "am used to"], "Hábito pasado: used to."), ("He ___ breakfast when I called him.", "was having", ["had", "has"], "Acción en progreso interrumpida → pasado continuo."),
 ("We ___ dinner at 8 p.m. tonight. We've booked a table.", "are having", ["have", "had"], "Plan acordado → presente continuo con valor futuro."), ("I think it ___ rain tomorrow.", "will", ["is", "was"], "Predicción con think → will."),
 ("___ a lot of traffic in Bogotá.", "There is", ["There are", "It has"], "Traffic es incontable."), ("Whose phone is this? It's ___.", "mine", ["my", "me"], "Pronombre posesivo: mine."),
 ("My friends and ___ went to the cinema.", "I", ["me", "my"], "Sujeto → I."), ("Can you give ___ the salt, please?", "me", ["I", "my"], "Objeto → me."),
 ("The shop is open ___ Monday to Saturday.", "from", ["since", "at"], "from ... to."), ("She ___ like spicy food.", "doesn't", ["don't", "isn't"], "She → doesn't."),
 ("It's the ___ expensive restaurant in town.", "most", ["more", "much"], "Superlativo adjetivo largo."), ("He drives very ___.", "carefully", ["careful", "care"], "Adverbio de modo: -ly."),
 ("I was born ___ 2009.", "in", ["on", "at"], "Año → in."), ("Let's meet ___ the weekend.", "at", ["in", "of"], "At the weekend (inglés británico)."),
 ("How ___ does the trip take? — About two hours.", "long", ["much", "many"], "Duración → how long."), ("There aren't ___ eggs left.", "any", ["some", "no"], "Negativa → any."),
 ("___ you ever seen snow?", "Have", ["Did", "Do"], "Experiencia → Have you ever...?"), ("They didn't ___ the bus.", "catch", ["caught", "catches"], "Didn't + verbo base."),
 ("This T-shirt is ___ small for me.", "too", ["enough", "very much"], "Too + adj = demasiado."), ("Look at those clouds! It ___ rain.", "is going to", ["will", "rains"], "Evidencia presente → going to."),
 ("My grandparents ___ in a farm.", "live", ["lives", "living"], "Plural → verbo base."), ("Carlos is the boy ___ father is a doctor.", "whose", ["who", "which"], "Posesivo relativo → whose."),
 ("I don't like coffee, and ___ does my sister.", "neither", ["either", "so"], "Acuerdo negativo: neither does."), ("I love chocolate, and so ___ my brother.", "does", ["is", "has"], "Acuerdo positivo: so does."),
 ("Students ___ use their phones during the exam.", "mustn't", ["don't have to", "needn't to"], "Prohibición → mustn't."), ("You ___ bring food; there will be lunch.", "don't have to", ["mustn't", "can't"], "Falta de obligación → don't have to."),
 ("This is ___ easiest exercise.", "the", ["a", "an"], "Superlativo con the."), ("I bought ___ umbrella yesterday.", "an", ["a", "the"], "Vocal → an.")]
for q, a, w, ex in G4b:
    B.add("P4", "i-p4", 2, f"Choose the correct option: «{q}»", a, w, ex, "Parte 4: identifica el tiempo verbal por las palabras clave (yet, ever, used to, tonight, when).", nopts=3)
CONV2 = [("I've just won the school chess tournament!", "Wow, congratulations! Well done!", ["Sorry to hear that.", "I play chess."]), ("Do you fancy going for a pizza?", "Sounds great. What time?", ["I'm a pizza.", "No, I fancy."]),
 ("Can you tell me the way to the station?", "Go straight ahead and turn left at the corner.", ["It's a big station.", "Yes, I can tell."]), ("I'm afraid I've broken your glass.", "Don't worry, it's only a glass.", ["Thank you very much.", "I'm afraid too."]),
 ("Would you mind closing the door?", "Of course not.", ["Yes, I'm closing.", "I mind the door."]), ("What's the matter? You look upset.", "I've lost my wallet.", ["Nothing is the matter of fact.", "I look at you."]),
 ("How about watching a documentary tonight?", "Good idea. Which one?", ["About an hour.", "It's tonight."]), ("Is it far from here?", "No, it's a five-minute walk.", ["Yes, it's here.", "It's very near far."]),
 ("I don't feel like cooking tonight.", "Why don't we order something?", ["Me neither, I cook.", "I like cooking too."]), ("Sorry, I didn't catch your name.", "It's Daniela.", ["I didn't catch it either.", "My name is late."]),
 ("Shall I help you with those bags?", "That's very kind of you, thanks.", ["Yes, they're bags.", "I shall."]), ("How was the exam?", "Easier than I expected.", ["At 10 a.m.", "In room 3."]),
 ("Can I pay by card?", "Yes, of course. Insert it here.", ["I don't have a car.", "It's a card."]), ("We're out of milk.", "I'll buy some on my way home.", ["The milk is white.", "We are out of the house."]), ("Nice to meet you.", "Nice to meet you, too.", ["You're welcome.", "See you yesterday."])]
for a, good, wr in CONV2:
    B.add("P3", "i-p3", 2, f"Complete the conversation. A: «{a}» B: «___»", good, wr, f"Respuesta natural: «{good}».", "Parte 3: aprende las respuestas a fórmulas: Would you mind...? → Not at all / Of course not. How about...? → Good idea!", nopts=3)
G7b = [("The government plans to ___ taxes on sugary drinks.", "increase", ["increasing", "increased", "increase of"]), ("Many animals are ___ because their habitats are being destroyed.", "endangered", ["dangerous", "endanger", "danger"]),
 ("He has a good ___ of humour.", "sense", ["feeling", "sensation", "mind"]), ("She made a ___ to study every day.", "decision", ["decide", "decisive", "decided"]),
 ("I'm not sure ___ to accept the job or not.", "whether", ["if not", "unless", "that"]), ("Only by working together ___ solve this problem.", "can we", ["we can", "we could not", "can"]),
 ("The concert was cancelled ___ the bad weather.", "due to", ["because", "although", "so that"]), ("She didn't come to the party, ___ she had promised.", "even though", ["because", "so", "despite"]),
 ("I would have helped you if you ___ me.", "had asked", ["asked", "have asked", "would ask"]), ("The report ___ by the students next week.", "will be presented", ["will present", "presents", "is presenting"]),
 ("Renewable energy sources, ___ solar and wind, are becoming cheaper.", "such as", ["as such", "like as", "for instance of"]), ("Exercise is good for your health; ___, it improves your mood.", "moreover", ["however", "therefore", "instead"]),
 ("The teacher asked us ___ quiet.", "to be", ["be", "being", "that be"]), ("I regret ___ him the truth.", "not telling", ["not to tell", "don't tell", "no telling"]),
 ("Fast fashion has a huge impact ___ the environment.", "on", ["in", "at", "for"]), ("Millions of people ___ by the floods last year.", "were affected", ["affected", "are affecting", "have affect"]),
 ("Our school is ___ a recycling campaign this month.", "running", ["making", "doing of", "taking"]), ("You can't ___ a book by its cover.", "judge", ["judgement", "judging", "judged"]),
 ("He's ___ careful driver that he has never had an accident.", "such a", ["so", "such", "so a"]), ("Hardly anyone ___ the answer.", "knew", ["didn't know", "not knew", "knows not"]),
 ("Learning a language takes time and ___.", "effort", ["efforts of", "effortless", "efforting"]), ("If you heat ice, it ___.", "melts", ["will melted", "melted", "melting"]),
 ("By 2050, scientists believe sea levels ___ significantly.", "will have risen", ["have risen", "rise", "rising"]), ("He denied ___ the window.", "breaking", ["to break", "break", "broke"]),
 ("I'd prefer ___ at home tonight.", "to stay", ["staying at", "stay", "stayed"]), ("She's the ___ talented student in the class.", "most", ["more", "much", "very"]),
 ("Bees play a key ___ in pollination.", "role", ["roll", "rule", "row"]), ("These shoes are made ___ recycled plastic.", "from", ["by", "of by", "with of"]),
 ("Without water, plants ___ survive.", "can't", ["can", "mustn't", "needn't"]), ("Let me know if you ___ any help.", "need", ["will need", "needed to", "needing"])]
for q, a, w in G7b:
    B.add("P7", "i-p7", 2, f"Choose the word or phrase that best completes the sentence: «{q}»", a, w, f"Opción correcta: «{a}».", "Parte 7: memoriza colocaciones frecuentes: impact ON, role IN, due TO, made FROM, such AS.")
READ2 = [
("r-bike", "Cycling to school", [
 "In Bogotá, more and more students cycle to school. The city has more than 550 kilometres of bike lanes, one of the largest networks in Latin America. On Sundays, many main roads close to cars for the 'Ciclovía', and thousands of families ride, run or skate.",
 "Students say cycling saves them money and time, especially during rush hour. 'The bus takes me 50 minutes; on my bike I arrive in 25,' says Mateo, 15. However, some parents are worried about safety. They say there are not enough bike lanes near schools and that some drivers do not respect cyclists.",
 "The city is now testing 'bike trains': groups of students who ride together with an adult guide."],
 [("P5", 1, "How many kilometres of bike lanes does Bogotá have?", "More than 550.", ["About 50.", "Exactly 25."]), ("P5", 2, "What happens on Sundays?", "Some main roads close to cars.", ["Bikes are not allowed.", "Schools are open."]),
  ("P6", 2, "Why does Mateo prefer his bike?", "It is faster than the bus for him.", ["It is cheaper than walking.", "His parents don't let him take the bus.", "He doesn't like his school."]),
  ("P6", 3, "What is the purpose of 'bike trains'?", "To make cycling to school safer.", ["To replace the buses.", "To organise races.", "To teach adults how to ride."]), ("P5", 2, "Some parents worry because", "there are not enough bike lanes near schools.", ["bikes are too expensive.", "students arrive too early."])]),
("r-robot", "A robot in the classroom?", [
 "Imagine a classroom where a robot helps the teacher. In some schools in South Korea and Japan, robots already teach vocabulary, tell stories and even check if students are paying attention.",
 "Supporters say robots never get tired and can give each student individual practice. Critics answer that learning is not only about information: students also need empathy, encouragement and someone who understands when they are sad.",
 "Most experts agree that technology works best as a tool for teachers, not as a replacement. As one teacher put it, 'A robot can repeat a word a hundred times, but it cannot see the moment a student finally understands.'"],
 [("P5", 1, "In some schools in Asia, robots", "teach vocabulary and tell stories.", ["replace all teachers.", "cook for students."]), ("P6", 2, "What do critics think robots cannot offer?", "Empathy and emotional support.", ["Individual practice.", "Information.", "Repetition."]),
  ("P6", 3, "What is the conclusion of most experts?", "Robots should support teachers, not replace them.", ["Robots should replace teachers soon.", "Technology has no place in schools.", "Teachers should learn to be robots."]),
  ("P6", 3, "The teacher's quote suggests that teachers are valuable because they", "notice human moments of learning.", ["can repeat words more times.", "know more vocabulary.", "work longer hours."]), ("P5", 2, "Supporters say robots", "never get tired.", ["understand feelings.", "are cheap."])]),
("r-arepa", "The story of the arepa", [
 "The arepa is a round, flat bread made from corn. Long before the Spanish arrived, indigenous peoples in what is now Colombia and Venezuela were already cooking it on clay plates called 'budares'.",
 "Today there are more than 70 kinds of arepas in Colombia. In Antioquia they are usually thin and without salt; on the Caribbean coast, the 'arepa de huevo' is fried with an egg inside; in Boyacá, some arepas are sweet and contain cheese.",
 "Both Colombians and Venezuelans claim the arepa as their own, but many historians say it belongs to the shared heritage of the region."],
 [("P5", 1, "Arepas are made from", "corn.", ["wheat.", "rice."]), ("P5", 2, "Who first cooked arepas?", "Indigenous peoples of the region.", ["Spanish colonists.", "Modern chefs."]),
  ("P5", 2, "The 'arepa de huevo' is typical of", "the Caribbean coast.", ["Antioquia.", "Boyacá."]), ("P6", 3, "What do many historians think about the origin of the arepa?", "It is part of a shared regional heritage.", ["It is only Colombian.", "It is only Venezuelan.", "It came from Spain."]),
  ("P6", 2, "The second paragraph mainly shows", "the variety of arepas in different regions.", ["how to cook a budare.", "the history of Venezuela.", "why arepas are unhealthy."])]),
]
for rid, ti, paras, qs in READ2:
    B.context(rid, ti, "\n\n".join(paras), "reading")
    for part, n, q, a, w in qs:
        B.add(part, "i-p5" if part == "P5" else "i-p6", n, q, a, w, "La respuesta se apoya en el texto.", "Lee primero las preguntas y luego busca en el texto: ahorrarás tiempo.", ctx=rid, nopts=3 if part == "P5" else 4)

print("ing", B.dump("out/ing.json"))
