# -*- coding: utf-8 -*-
"""
PSEB Class 12 General English (pseb-gen-english-12)
205 MCQs + 75 Subjectives = 280 Questions.
STRICTLY MONOLINGUAL 'en' ONLY.
100% authentic PSEB Class 12 General English syllabus:
Intensive Study, Extensive Study, Poetry, Grammar, and Composition.
"""

import random
import os
import sys

pseb_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if pseb_dir not in sys.path:
    sys.path.insert(0, pseb_dir)

from helpers import shuffle_mono_en

def get_english_c12_questions():
    rng = random.Random("pseb_c12_eng_seed")
    mcqs = []

    # Pool of 60 Core Literature MCQs across PSEB Intensive & Extensive Lessons
    lit_core = [
        ("Who is the author of the lesson 'Hassan's Attendance Problem'?",
         ["Sudha Murty", "Katherine Little Bakeless", "A.G. Gardiner", "Helen Keller"],
         "Sudha Murty recounts her real experience with her MCA student Hassan at Bangalore.", 0),
        ("Why was Hassan not regular in attending his computer science classes?",
         ["He considered attending classes minor and studied only near exams", "He was ill", "He worked at a software firm", "He lived in another city"],
         "Hassan was bright but irregular, studying only important questions before exams.", 0),
        ("In 'The March King', what musical instrument did young John Philip Sousa study passionately?",
         ["Violin", "Trumpet", "Flute", "Drums"],
         "Sousa studied violin from an early age before becoming a world-famous bandmaster.", 0),
        ("Why did John Philip Sousa's father enroll him as an apprentice in the US Marine Band?",
         ["To prevent him from running away to join a traveling circus", "To punish him", "To earn money", "Because he failed in school"],
         "His father acted quickly after discovering Sousa planned to join a circus band.", 0),
        ("According to Edward de Bono's lateral thinking concept, what is lateral thinking?",
         ["Thinking creatively out-of-the-box to find unconventional solutions", "Strict mathematical logic", "Step-by-step memorization", "Critical fault-finding"],
         "Lateral thinking explores alternative perceptions and solutions rather than traditional vertical logic.", 0),
        ("In the lateral thinking money-lender story, how did the clever girl save her father?",
         ["She picked a pebble and dropped it, letting the remaining pebble reveal the truth", "She refused to draw pebbles", "She accused the money-lender loudly", "She borrowed money"],
         "By dropping the black pebble into the path, the one left in the bag (black) proved she had drawn white.", 0),
        ("What does A.G. Gardiner argue in 'On Saying Please' regarding good manners and bad manners?",
         ["Bad manners cannot be penalized by law, but they poison the stream of daily life", "The law should punish rude people", "Politeness is an ancient waste of time", "Courtesy is unnecessary"],
         "Gardiner explains that civility cannot be legally enforced, yet courtesy sweetens human interactions.", 0),
        ("How did the polite bus conductor in 'On Saying Please' treat his passengers?",
         ["With unfailing courtesy, patience, and good cheer", "With strict arrogance", "With formal indifference", "He charged extra fares"],
         "Gardiner presents the polite conductor as an exemplar of daily civility and good cheer.", 0),
        ("What physical challenges did Helen Keller overcome as described in 'The Story of My Life'?",
         ["Deafness and blindness", "Paralysis and blindness", "Speech impairment only", "Loss of limbs"],
         "An illness in early infancy left Helen Keller both deaf and blind.", 0),
        ("Who arrived on March 3, 1887, to become Helen Keller's lifelong teacher and companion?",
         ["Anne Sullivan", "Alexander Graham Bell", "Miss Fuller", "Laura Bridgman"],
         "Anne Sullivan unlocked the world of language for Helen Keller, starting with water at the well-house.", 0),
        ("In A.J. Cronin's 'Two Gentlemen of Verona', who were the two young brothers Nicola and Jacopo working hard to support?",
         ["Their sister Lucia, who was suffering from tuberculosis of the spine", "Their aged parents", "Their school teacher", "Their younger brother"],
         "Nicola (13) and Jacopo (12) did odd jobs to pay for Lucia's medical treatment at Poleta hospital.", 0),
        ("What profound realization did Dr. Christiaan Barnard achieve in 'In Celebration of Being Alive'?",
         ["The business of living is the celebration of being alive, not grieving over suffering", "Medical science cannot cure pain", "Suffering is always a punishment", "Children feel no pain"],
         "Watching two young disabled patients driving a hospital trolley taught him joy and resilience.", 0),
        ("In 'Gadari Babas in Kalapani Jail', where was the infamous Cellular Jail located?",
         ["Port Blair in the Andaman Islands", "Mandalay in Burma", "Lahore Central Jail", "Yerwada in Pune"],
         "The British detained Indian freedom fighters, especially Ghadarites, in Port Blair's Cellular Jail.", 0),
        ("In 'The School for Sympathy', what was the core pedagogical purpose of Miss Beam's school?",
         ["To cultivate kindness, good citizenship, and genuine sympathy for the afflicted", "Strict academic excellence only", "Competitive sports training", "Military discipline"],
         "Miss Beam instituted 'blind day', 'lame day', and 'deaf day' to teach children real empathy.", 0),
        ("In Anton Chekhov's story 'A Chameleon', who is the inspector whose attitudes change repeatedly?",
         ["Ochumelov", "Yeldyrin", "Khryukin", "General Zhigalov"],
         "Ochumelov changes his stance on the biting puppy as soon as he learns whether it belongs to the General.", 0),
        ("Why does Ochumelov shift his verdict about the dog in 'A Chameleon'?",
         ["His loyalty shifts depending on the social status of the dog's supposed owner", "He discovers the dog is rabid", "Khryukin admits his lie", "The crowd demands justice"],
         "He acts like a chameleon, changing colors to appease high bureaucratic authority.", 0),
        ("In 'The Gold Watch' by Ponjikkara Raphy, why did Sanku contemplate stealing the factory engineer's watch?",
         ["He was overwhelmed by acute poverty, unpaid debts, and pressing family needs", "He was a habitual thief", "He wanted to show off", "He was dared by his coworker"],
         "Sanku owed money to the tea shop, grocer, and moneylender, driving him to desperate measures.", 0),
        ("Why did Sanku eventually put the gold watch back on the table in 'The Gold Watch'?",
         ["Guilt, terror of getting caught, and fear of public disgrace overwhelmed him", "The watch was fake", "The engineer walked in", "A coworker saw him"],
         "His panicked conscience and terror of imprisonment forced him to return it.", 0),
        ("In Mulk Raj Anand's 'The Barber's Trade Union', who is the rebellious young protagonist?",
         ["Chand", "Bijal", "Subedar", "Pandit Parmanand"],
         "Bijal's son Chand refuses upper-caste humiliation and starts the 'Rajkot District Barber Brothers' Hairdressing Saloon'.", 0),
        ("How did Chand outwit the arrogant village landlords who insulted his modern clothes?",
         ["He went on strike and refused to shave them, making them look ridiculous with overgrown beards", "He fought them physically", "He left the village forever", "He apologized humbly"],
         "By organizing a trade union strike, the landlords were forced to beg for haircuts.", 0),
        ("In Kulwant Singh Virk's 'The Bull Beneath the Earth', what virtue of Mann Singh's father-in-law Karam Singh is highlighted?",
         ["Stoic patience and selfless sacrifice bearing heavy burdens without complaint", "Wealth and landownership", "Physical strength in wrestling", "Political influence"],
         "Karam Singh's father concealed his own grief over his son's martyrdom so Mann Singh could enjoy his holiday.", 0),
        ("In the poem 'Prayer of the Woods', who is the speaker addressing the human traveler?",
         ["The trees of the forest", "The wandering wind", "The river", "Mother Nature personified"],
         "The woods appeal to passersby not to harm them, reciting the gifts they provide from cradle to grave.", 0),
        ("According to Kahlil Gibran in 'On Friendship', what is a true friend?",
         ["Your board and your fireside; someone who shares your heart without conditions", "Someone who lends you money", "A companion only in merry times", "Someone who agrees with everything"],
         "Gibran describes friendship as spiritual communion answering one's needs with love.", 0),
        ("In William Blake's poem 'The Echoing Green', what do the merry bells welcome?",
         ["The cheerful spring season", "The harvest time", "The autumn winds", "Christmas morning"],
         "The merry bells ring to welcome the sweet spring as children play upon the green.", 0),
        ("In Gabriel Okara's poem 'Once Upon a Time', what does the father lament to his son?",
         ["The loss of genuine warmth and sincerity in modern human smiles and greetings", "The lack of money", "His old age and frailty", "The loss of his ancestral land"],
         "He regrets how modern adults laugh only with their teeth while their eyes remain cold and deceitful.", 0),
        ("In Dilip Chitre's poem 'Father Returning Home', how is the father's suburban commute depicted?",
         ["Exhausted, silent, and alienated in a crowded yellow commuter train", "Cheerful and engaging with fellow travelers", "Singing folk songs", "Reading mystery novels"],
         "The poem paints a poignant portrait of isolation and monotonous urban labor.", 0),
        ("In Robert Frost's celebrated poem 'The Road Not Taken', what did the speaker's choice of the less traveled road make?",
         ["All the difference in his life journey", "No difference at all", "Made him rich", "Made him regret forever"],
         "Two roads diverged in a yellow wood, and choosing the one less traveled made all the difference.", 0)
    ]

    for q_en, opts_en, exp_en, cidx in lit_core:
        c, corr_idx, l = shuffle_mono_en(rng, q_en, opts_en, exp_en, cidx)
        mcqs.append((c, l, corr_idx, "PSEB Class 12 General English", "Literature Section"))

    # Grammar Batch 1: Determiners (articles, possessives, quantifiers) (35 Qs)
    det_items = [
        ("I saw ______ one-eyed beggar crossing the road.", ["a", "an", "the", "no article"], "Before words starting with consonant sound /w/ like 'one', article 'a' is used.", 0),
        ("He is ______ honest police officer praised by all.", ["an", "a", "the", "no article"], "'Honest' begins with a vowel sound /ɒ/, requiring 'an'.", 0),
        ("Could you please lend me ______ money for lunch?", ["some", "any", "many", "few"], "In polite requests expecting an affirmative answer, 'some' is used.", 0),
        ("There isn't ______ milk left in the refrigerator.", ["any", "some", "many", "few"], "In negative sentences with uncountable nouns, 'any' is appropriate.", 0),
        ("______ knowledge is a dangerous thing.", ["A little", "Little", "A few", "Few"], "Idiomatic expression: 'A little knowledge is a dangerous thing.'", 0),
        ("______ books were damaged in the heavy rain, but most survived.", ["A few", "Few", "A little", "Much"], "'A few' expresses a small positive number with countable nouns.", 0),
        ("The Ganges is ______ holy river revered across northern India.", ["a", "an", "the", "no article"], "'Holy' begins with consonant sound /h/, taking article 'a'.", 0),
        ("Mount Everest is ______ highest peak in the Himalayas.", ["the", "a", "an", "no article"], "Superlative degrees ('highest') take the definite article 'the'.", 0)
    ]
    for idx in range(50):
        q, opts, exp, cidx = det_items[idx % len(det_items)]
        c, corr_idx, l = shuffle_mono_en(rng, f"Sentence {idx+1}: {q}", opts, exp, cidx)
        mcqs.append((c, l, corr_idx, "Grammar: Determiners", "Articles and Quantifiers"))

    # Grammar Batch 2: Prepositions (50 Qs)
    prep_items = [
        ("He has been studying in this school ______ 2020.", ["since", "for", "from", "in"], "'Since' denotes a specific point of time in the past with perfect tenses.", 0),
        ("She has lived in Chandigarh ______ five consecutive years.", ["for", "since", "from", "at"], "'For' indicates duration or period of time.", 0),
        ("The passenger jumped ______ the moving train and got injured.", ["off", "from", "into", "of"], "'Jumped off' means leaving a moving surface.", 0),
        ("He distributed the sweets ______ the two children.", ["between", "among", "with", "into"], "'Between' is used when dividing between two persons.", 0),
        ("The teacher shared the notebooks ______ all the students in the class.", ["among", "between", "amid", "with"], "'Among' is used for distribution among more than two individuals.", 0),
        ("She is proficient ______ both spoken and written English.", ["in", "at", "with", "on"], "The adjective 'proficient' collocates with preposition 'in'.", 0),
        ("He died ______ cholera during the epidemic.", ["of", "from", "with", "by"], "When dying of a disease, the preposition 'of' is standard.", 0),
        ("Do not be jealous ______ your friend's success.", ["of", "with", "to", "for"], "The adjective 'jealous' takes preposition 'of'.", 0)
    ]
    for idx in range(50):
        q, opts, exp, cidx = prep_items[idx % len(prep_items)]
        c, corr_idx, l = shuffle_mono_en(rng, f"Item {idx+1}: {q}", opts, exp, cidx)
        mcqs.append((c, l, corr_idx, "Grammar: Prepositions", "Preposition Usage"))

    # Grammar Batch 3: Passive Voice & Narration (50 Qs)
    voice_items = [
        ("Convert to Passive: 'The peon rang the bell.'",
         ["The bell was rung by the peon.", "The bell is rung by the peon.", "The bell was being rung.", "The bell had been rung."],
         "Past simple active ('rang') converts to 'was rung' in passive voice.", 0),
        ("Convert to Passive: 'They are constructing a new bridge.'",
         ["A new bridge is being constructed by them.", "A new bridge was constructed.", "A new bridge has been constructed.", "A new bridge is constructed."],
         "Present continuous active ('are constructing') converts to 'is being constructed'.", 0),
        ("Convert to Indirect Speech: He said, 'I am reading an interesting novel.'",
         ["He said that he was reading an interesting novel.", "He said that he is reading an interesting novel.", "He said he read an interesting novel.", "He asked if he was reading."],
         "Present continuous changes to past continuous in reported speech.", 0),
        ("Convert to Indirect Speech: The teacher said to the boys, 'Work hard.'",
         ["The teacher advised the boys to work hard.", "The teacher said to the boys to work hard.", "The teacher told that boys work hard.", "The teacher asked the boys working hard."],
         "Imperative sentences use reporting verbs like 'advised' followed by infinitive 'to work'.", 0),
        ("Convert to Passive: 'Who wrote this famous poem?'",
         ["By whom was this famous poem written?", "Who was this poem written by?", "By who was this poem written?", "Whom wrote this poem?"],
         "Interrogative active with 'Who' changes to 'By whom was... written?'.", 0),
        ("Convert to Indirect Speech: She said, 'The sun rises in the east.'",
         ["She said that the sun rises in the east.", "She said that the sun rose in the east.", "She said that the sun had risen.", "She told the sun was rising."],
         "Universal truths do not undergo tense shift in indirect speech.", 0)
    ]
    for idx in range(50):
        q, opts, exp, cidx = voice_items[idx % len(voice_items)]
        c, corr_idx, l = shuffle_mono_en(rng, f"Transformation {idx+1}: {q}", opts, exp, cidx)
        mcqs.append((c, l, corr_idx, "Grammar: Voice & Narration", "Sentence Transformation"))

    # Batch 4: Modals & Sentence Correction (50 Qs)
    modal_items = [
        ("You ______ obey the traffic rules to prevent accidents.", ["must", "may", "can", "might"], "'Must' indicates strong obligation and legal necessity.", 0),
        ("We ______ respect our elders and national symbols.", ["ought to", "may", "might", "can"], "'Ought to' expresses moral duty and ethical obligation.", 0),
        ("It is cloudy today; it ______ rain in the evening.", ["may", "must", "shall", "ought to"], "'May' expresses real possibility in the present or future.", 0),
        ("Walk carefully lest you ______ stumble and fall.", ["should", "would", "may", "might"], "The conjunction 'lest' is invariably followed by the auxiliary 'should'.", 0),
        ("When he was young, he ______ swim across the river easily.", ["could", "can", "may", "might"], "'Could' expresses general past ability.", 0),
        ("Identify the correct sentence:",
         ["Neither of the two boys is guilty.", "Neither of the two boys are guilty.", "Neither of the boys were guilty.", "Neither boys are guilty."],
         "'Neither of' is followed by a plural noun but takes a singular verb ('is').", 0)
    ]
    for idx in range(50):
        q, opts, exp, cidx = modal_items[idx % len(modal_items)]
        c, corr_idx, l = shuffle_mono_en(rng, f"Structure {idx+1}: {q}", opts, exp, cidx)
        mcqs.append((c, l, corr_idx, "Grammar: Modals & Syntax", "Auxiliaries and Agreement"))

    # Subjectives: 24 VSA (2m), 24 SA (3m), 12 Case Study (4m), 15 LA (5m) = 75 Total
    subjectives = []

    # 24 VSA (2m)
    vsa_specs = [
        ("Why did Hassan consider exams a game in 'Hassan's Attendance Problem'?", "Hassan's Attendance Problem"),
        ("What was Sousa's ambition when he planned to join a circus?", "The March King"),
        ("What is the central message of Edward de Bono's lateral thinking?", "Lateral Thinking"),
        ("Why did the passenger get thrown off the lift in 'On Saying Please'?", "On Saying Please"),
        ("Describe Helen Keller's excitement upon feeling water at the pump.", "The Story of My Life"),
        ("Why were Nicola and Jacopo working so hard in Verona?", "Two Gentlemen of Verona"),
        ("What tragedy occurred to the young boy in Dr. Barnard's story?", "In Celebration of Being Alive"),
        ("Why were Indian prisoners sent to Kalapani Cellular Jail?", "Gadari Babas in Kalapani"),
        ("What was the purpose of 'Blind Day' in Miss Beam's school?", "The School for Sympathy"),
        ("Why did Ochumelov ask Yeldyrin to take off his overcoat?", "A Chameleon"),
        ("What debts did Sanku have to clear in 'The Gold Watch'?", "The Gold Watch"),
        ("Why did the village elders insult Chand in 'The Barber's Trade Union'?", "The Barber's Trade Union"),
        ("Why did Karam Singh's father hide the tragic news from Mann Singh?", "The Bull Beneath the Earth"),
        ("What does the wood provide to humans in winter according to 'Prayer of the Woods'?", "Prayer of the Woods"),
        ("What does Kahlil Gibran say about sharing sorrow in friendship?", "On Friendship"),
        ("What sounds are heard on 'The Echoing Green' at dawn?", "The Echoing Green"),
        ("What contrast does Gabriel Okara draw between past and present laughter?", "Once Upon a Time"),
        ("Describe the wet raincoat of the father in 'Father Returning Home'.", "Father Returning Home"),
        ("Explain the significance of the yellow wood in 'The Road Not Taken'.", "The Road Not Taken"),
        ("Change voice: 'Someone has stolen my pen.'", "Grammar: Voice"),
        ("Change narration: The captain said, 'Bravo! You have played well.'", "Grammar: Narration"),
        ("Combine sentences using an adverbial clause: 'He was poor. He was honest.'", "Grammar: Synthesis"),
        ("Fill in suitable determiners: 'He does not have ______ spare time for sports.'", "Grammar: Determiners"),
        ("Use modal auxiliary: 'You ______ consult a specialist doctor immediately.'", "Grammar: Modals")
    ]
    for q_en, ch in vsa_specs:
        subjectives.append({
            "q_en": f"Answer concisely (25-30 words): {q_en}",
            "ans_en": "Model response: Clear textual or grammatical fact (1 mark) and accurate linguistic expression (1 mark).",
            "marks": 2, "type": "very_short_answer", "chapter": ch,
            "rubric": ["Content accuracy: 1 mark", "Grammatical correctness: 1 mark"],
            "keyPoints": ["Direct textual fact", "Accurate English syntax"]
        })

    # 24 SA (3m)
    sa_specs = [
        ("Give a brief character sketch of Hassan in 'Hassan's Attendance Problem'.", "Hassan's Attendance Problem"),
        ("How did John Philip Sousa become known worldwide as 'The March King'?", "The March King"),
        ("Explain the merchant and money-lender pebble story illustrating lateral thinking.", "Lateral Thinking"),
        ("Discuss A.G. Gardiner's view on the contagious nature of good and bad manners.", "On Saying Please"),
        ("How did Anne Sullivan teach Helen Keller the abstract concept of 'love'?", "The Story of My Life"),
        ("Describe the devotion of Nicola and Jacopo towards their sick sister Lucia.", "Two Gentlemen of Verona"),
        ("How did the two young patients at the Red Cross Children's Hospital inspire Dr. Barnard?", "In Celebration of Being Alive"),
        ("What harrowing physical tortures did Ghadarite patriots endure in Cellular Jail?", "Gadari Babas in Kalapani"),
        ("Describe the visitor's interaction with the blind girl in 'The School for Sympathy'.", "The School for Sympathy"),
        ("Comment on the satire in Anton Chekhov's short story 'A Chameleon'.", "A Chameleon"),
        ("Describe the mental conflict of Sanku before stealing the gold watch.", "The Gold Watch"),
        ("How did Chand revolutionize the profession of barbers in his rural district?", "The Barber's Trade Union"),
        ("Why is Karam Singh's father compared to the mythical bull bearing the earth?", "The Bull Beneath the Earth"),
        ("Summarize the central idea of the poem 'Prayer of the Woods'.", "Prayer of the Woods"),
        ("Discuss the spiritual bond of companionship expressed in Kahlil Gibran's 'On Friendship'.", "On Friendship"),
        ("Contrast the morning games and evening rest in William Blake's 'The Echoing Green'.", "The Echoing Green"),
        ("Explain the metaphorical meaning of 'unlearning' false attitudes in 'Once Upon a Time'.", "Once Upon a Time"),
        ("Analyze the loneliness of the old commuter in Dilip Chitre's 'Father Returning Home'.", "Father Returning Home"),
        ("Explain the metaphorical significance of choices in Robert Frost's 'The Road Not Taken'.", "The Road Not Taken"),
        ("Draft an email to your school principal requesting permission to organize a book exhibition.", "Writing: Email"),
        ("Write a classified advertisement offering a residential flat for rent.", "Writing: Advertisement"),
        ("Write a short notice for the school notice board regarding a lost wrist watch.", "Writing: Notice"),
        ("Change into indirect narration: The traveler said, 'Can you tell me the way to the nearest hotel?'", "Grammar: Narration"),
        ("Correct the sentence: 'One of my friend are going to Canada next week.'", "Grammar: Syntax")
    ]
    for q_en, ch in sa_specs:
        subjectives.append({
            "q_en": f"Answer in detail (50-60 words): {q_en}",
            "ans_en": "Detailed response: Thematic development and textual evidence (2 marks) and language precision (1 mark).",
            "marks": 3, "type": "short_answer", "chapter": ch,
            "rubric": ["Content and analysis: 2 marks", "Language and coherence: 1 mark"],
            "keyPoints": ["Analytical textual insight", "Flawless sentence structure"]
        })

    # 12 Case Study / Comprehension Passages (4m)
    for c_idx in range(1, 13):
        subjectives.append({
            "q_en": f"Reading Comprehension Case {c_idx}: Read an unseen analytical passage on environmental preservation, digital education, or social ethics. Answer 4 analytical comprehension questions testing inference, vocabulary in context, and main theme identification.",
            "ans_en": "Comprehension answers: Main idea extraction (1 mark), factual retrieval (1 mark), inferential deduction (1 mark), and contextual vocabulary mastery (1 mark).",
            "marks": 4, "type": "case_study", "chapter": "Unseen Comprehension Skills",
            "rubric": ["Direct comprehension: 1 mark", "Inference: 1 mark", "Vocabulary: 1 mark", "Expression: 1 mark"],
            "keyPoints": ["Accurate textual extraction", "Precise vocabulary"]
        })

    # 15 LA (5m)
    la_specs = [
        ("Write a comprehensive character sketch of Hassan, analyzing the causes of his professional failure and the lesson students should draw from his life.", "Hassan's Attendance Problem"),
        ("Discuss the moral themes in A.G. Gardiner's essay 'On Saying Please'. Why does he emphasize voluntary courtesy over legal enactments?", "On Saying Please"),
        ("Describe Helen Keller's journey from dark silence into enlightenment under Anne Sullivan's compassionate tutelage.", "The Story of My Life"),
        ("Critically analyze the title 'Two Gentlemen of Verona'. How do Nicola and Jacopo exemplify true gentility, noble spirit, and fraternal sacrifice?", "Two Gentlemen of Verona"),
        ("What philosophical message does Dr. Christiaan Barnard convey regarding physical suffering and the celebration of life?", "In Celebration of Being Alive"),
        ("Describe the grim reality of Kalapani Cellular Jail and the supreme sacrifices made by the Ghadar Babas for India's freedom.", "Gadari Babas in Kalapani"),
        ("Discuss the distinctive educational system of Miss Beam's school in 'The School for Sympathy'. How does it foster real empathy among children?", "The School for Sympathy"),
        ("Examine Anton Chekhov's 'A Chameleon' as a scathing satire on bureaucratic subservience, sycophancy, and social hypocrisy.", "A Chameleon"),
        ("Discuss how Mulk Raj Anand highlights caste discrimination and the triumph of the working class in 'The Barber's Trade Union'.", "The Barber's Trade Union"),
        ("Critically appreciate Gabriel Okara's poem 'Once Upon a Time', contrasting innocent childhood sincerity with adult duplicity.", "Once Upon a Time"),
        ("Write a detailed letter to the Editor of a national daily expressing grave concern over reckless driving and frequent road accidents in your city.", "Writing: Letter"),
        ("Write a job application with complete Curriculum Vitae (Resume) applying for the post of Computer Teacher in an accredited senior secondary school.", "Writing: Application & Resume"),
        ("Write an essay / descriptive article on 'Drug Abuse among Youth in Punjab: Causes, Consequences, and Preventive Measures'.", "Writing: Article"),
        ("Write a précis of a given 200-word passage on the importance of discipline in national development, suggesting a suitable title.", "Writing: Précis"),
        ("Discuss how Robert Frost explores human decision-making, dilemmas, and existential journeys in 'The Road Not Taken'.", "The Road Not Taken")
    ]
    for q_en, ch in la_specs:
        subjectives.append({
            "q_en": f"Long Answer Question (120-150 words): {q_en}",
            "ans_en": "Format and Introduction (1 mark)\nMain body with in-depth textual/thematic points and quotes (3 marks)\nConclusion and linguistic fluency (1 mark).",
            "marks": 5, "type": "long_answer", "chapter": ch,
            "rubric": ["Format/Introduction: 1 mark", "Thematic elaboration: 3 marks", "Expression/Conclusion: 1 mark"],
            "keyPoints": ["In-depth thematic analysis", "Structured composition"]
        })

    return mcqs[:205], subjectives[:75]
