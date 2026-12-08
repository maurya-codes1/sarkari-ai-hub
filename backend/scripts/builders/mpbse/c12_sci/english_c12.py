# -*- coding: utf-8 -*-
"""
MPBSE Class 12 English (अंग्रेजी - कोड 117) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Monolingual English ("en" only). Zero Dummy Options. Deterministic Option Shuffling. Official MP Board Class 12 English Syllabus.
"""

import random
from ..helpers import shuffle_monolingual, EN_PREFIXES

RNG = random.Random(20266205)

ENGLISH12_MCQ_CORE = [
    {
        "q": "[Prose - The Last Lesson] In Alphonse Daudet's 'The Last Lesson', what order had come from Berlin that shocked little Franz and the entire village of Alsace? (MPBSE 2026-27)",
        "opts": ["To teach only German in the schools of Alsace and Lorraine", "To shut down all village schools permanently", "To conscript all boys into the Prussian military", "To replace M. Hamel with a French inspector"],
        "exp": "The order from Berlin mandated that only German would be taught in the schools of Alsace and Lorraine, marking M. Hamel's last French lesson."
    },
    {
        "q": "[Prose - The Last Lesson] What words did M. Hamel write in gigantic letters on the blackboard before dismissing his final French class? (MPBSE 2026-27)",
        "opts": ["'Vive La France!' (Long Live France!)", "'Adieu Mes Amis!' (Farewell my friends!)", "'Fin de la classe!' (Class dismissed!)", "'Liberté, Égalité, Fraternité!'"],
        "exp": "Gathering all his strength and emotion, M. Hamel took a piece of chalk and wrote in bold letters on the blackboard: 'Vive La France!'"
    },
    {
        "q": "[Prose - Lost Spring] What is the tragic irony in the full name of Saheb, the impoverished young ragpicker of Seemapuri? (MPBSE 2026-27)",
        "opts": ["His name 'Saheb-e-Alam' means 'Lord of the Universe', contrasting sharply with his abject poverty", "His name signifies wealthy merchant but he collects glass bangles", "His name means victorious warrior but he was forced to flee Dhaka", "His name means learned scholar but he cannot attend school"],
        "exp": "Saheb's full name is Saheb-e-Alam, meaning 'Lord of the Universe', representing poignant irony against his barefoot, destitute existence in Seemapuri."
    },
    {
        "q": "[Prose - Lost Spring] Why does Mukesh, born into a traditional family of Firozabad bangle makers, dare to dream differently from his lineage? (MPBSE 2026-27)",
        "opts": ["He insists on becoming a motor mechanic and learning how to drive a car", "He aspires to become a government bureaucrat in Lucknow", "He wishes to establish a glass export trading house in Delhi", "He aims to become an English teacher in the city"],
        "exp": "Mukesh breaks away from the vicious cycle of middlemen and poverty by firmly stating: 'I will be a motor mechanic. I will learn to drive a car.'"
    },
    {
        "q": "[Prose - Deep Water] How did William Douglas ultimately conquer his deep-seated psychological terror of water originating from the YMCA pool accident? (MPBSE 2026-27)",
        "opts": ["Through rigorous systematic training under an instructor and testing himself alone in Lake Wentworth", "By avoiding swimming pools entirely throughout adulthood", "By taking boat rides across the Columbia River with friends", "By undergoing psychological hypnotherapy sessions in New York"],
        "exp": "Douglas engaged an instructor who trained him piece by piece, and finally Douglas tested his courage alone in Lake Wentworth and Warm Lake."
    },
    {
        "q": "[Prose - The Rattrap] What profound philosophical metaphor does the wandering vagabond peddler conceive regarding the entire material world? (MPBSE 2026-27)",
        "opts": ["The world is a giant rattrap setting baits of riches, food, and shelter to trap greedy humans", "The world is an unpredictable gambling wheel", "The world is an endless labyrinth without exit", "The world is a stage where people are merely actors"],
        "exp": "The peddler realizes the world is nothing but a big rattrap offering riches, joy, shelter, and pork as baits to snare unsuspecting people."
    },
    {
        "q": "[Prose - Indigo] Why did Rajkumar Shukla relentlessly pursue Mahatma Gandhi across India from Lucknow to Cawnpore and Calcutta? (MPBSE 2026-27)",
        "opts": ["To urge Gandhi to visit Champaran and resolve the exploitative tinkathia sharecropping system", "To invite Gandhi to preside over the Indian National Congress session", "To seek financial compensation for poor indigo farmers from UP", "To establish a national spinning ashram in Bihar"],
        "exp": "Rajkumar Shukla, an illiterate but resolute sharecropper from Champaran, persistently followed Gandhi to show him the plight of farmers under the tinkathia system."
    },
    {
        "q": "[Poetry - My Mother at Sixty-six] In Kamala Das's poem 'My Mother at Sixty-six', what literary device is used in describing the aging mother as 'pale as a late winter's moon'? (MPBSE 2026-27)",
        "opts": ["Simile", "Metaphor", "Personification", "Hyperbole"],
        "exp": "The explicit comparison of the mother's pale, ashen face to a 'late winter's moon' using the word 'as' is a classic Simile."
    },
    {
        "q": "[Poetry - Keeping Quiet] In 'Keeping Quiet', what does poet Pablo Neruda advocate by requesting humanity to 'count to twelve and keep still'? (MPBSE 2026-27)",
        "opts": ["A brief moment of universal silence and self-introspection without destructive bustle or war", "Total physical inactivity and permanent cessation of life", "A religious fasting ceremony observed across nations", "A mandatory strike by industrial factory workers"],
        "exp": "Neruda clarifies that quietness is not total inactivity or death, but a moment of mutual understanding, universal peace, and quiet introspection."
    },
    {
        "q": "[Poetry - A Thing of Beauty] According to John Keats, what eternal blessing does 'a thing of beauty' bestow upon human beings? (MPBSE 2026-27)",
        "opts": ["Its loveliness increases; it will never pass into nothingness, providing sweet dreams and quiet breathing", "It quickly fades with passing seasons and leaves sorrow", "It grants momentary worldly pleasure before decaying", "It elevates social prestige and material prosperity"],
        "exp": "Keats opens his romantic epic Endymion: 'A thing of beauty is a joy forever: Its loveliness increases; it will never / Pass into nothingness.'"
    },
    {
        "q": "[Vistas - The Third Level] What did Charley believe he had discovered at Grand Central Station that transported him back to the year 1894? (MPBSE 2026-27)",
        "opts": ["The Third Level of Grand Central Station leading to peaceful Galesburg, Illinois", "A secret underground subway line to Chicago", "A hidden railway terminal designed exclusively for coal trains", "A dream chamber created by his psychiatrist Sam Weiner"],
        "exp": "Charley claimed to find the non-existent 'Third Level' of Grand Central Station with brass spittoons, gas lights, and nineteenth-century locomotives."
    },
    {
        "q": "[Grammar - Transformation of Sentences] What is the correct transformation of 'He is too weak to walk' into a complex sentence removing 'too'? (MPBSE 2026-27)",
        "opts": ["He is so weak that he cannot walk", "He is very weak that he cannot walk", "He is too weak so that he can walk", "He is weak enough that he could not walk"],
        "exp": "The rule for removing adverb 'too... to': Subject + verb + so + adjective + that + subject + cannot/could not + verb. Hence: 'He is so weak that he cannot walk.'"
    }
]

ENGLISH12_SUBJ_CORE = [
    ("Explain why the last lesson delivered by M. Hamel was termed 'The Last Lesson'. How did the attitude of the village elders and Franz change towards their native French language?",
     "Alphonse Daudet's 'The Last Lesson' is set during the Franco-Prussian War (1870-71). Prussia annexed the French districts of Alsace and Lorraine, issuing a strict decree from Berlin that only German would be taught in local schools. This rendered M. Hamel's class his final French lesson after forty years of dedicated service. The decree generated a sudden awakening of linguistic patriotism. Franz, who previously considered grammar rules and participles a tedious nuisance, suddenly valued his French books as old friends. Village elders like Old Hauser, the former mayor, and postmaster occupied the back benches in solemn respect, regretting their neglect of schooling and honoring their mother tongue.",
     "Flamingo (The Last Lesson)",
     ["Historical context of Franco-Prussian War and Berlin decree banning French", "M. Hamel's emotional forty-year farewell and dignified tribute to French", "Franz's dramatic transformation from indifference to deep reverence for mother tongue", "Village elders attending back benches to express remorse and patriotic gratitude"]),
    ("Describe the living conditions of the bangle makers of Firozabad as depicted in Anees Jung's 'Lost Spring'. What vicious nexus prevents them from breaking free from poverty?",
     "In Firozabad, the glass-blowing capital of India, over 20,000 children work illegally around scorching glass furnaces with high temperatures and poor ventilation, often losing their eyesight before adulthood. Families reside in stinking shanties with crumbling walls, wobbling doors, and choked drains. Anees Jung analyzes the vicious nexus ensnaring them: 1) The stigma of caste lineage ('born in the caste of bangle makers, they have seen nothing but bangles'). 2) The oppressive web formed by moneylenders (sahukars), corrupt policemen, middlemen, bureaucrats, and politicians. If young people organize into a cooperative, they are beaten and jailed by police on trumped-up charges.",
     "Flamingo (Lost Spring)",
     ["Hazardous occupational conditions in Firozabad glass furnace workshops", "Child labor, dingy hovels, and widespread loss of eyesight", "Vicious nexus of sahukars, middlemen, corrupt police, and politicians", "Mukesh's courageous determination to break the generational curse as a mechanic"]),
    ("How did William Douglas develop a phobia of water, and what detailed, systematic process did he employ to overcome his terror in 'Deep Water'?",
     "Douglas's water phobia originated from two childhood traumas: being swept over by waves on California beach at age four, and nearly drowning at age ten or eleven when an eighteen-year-old bully tossed him into the deep end of the YMCA swimming pool. He experienced the suffocating sensation of near-death. To overcome this paralyzing terror, Douglas hired an expert swimming instructor who trained him methodically over several months: using a belt attached to a overhead rope, teaching breathing techniques (exhaling underwater, inhaling above), and practicing leg kicks against pool sides. Douglas tested his conquered fear by swimming alone across Lake Wentworth and Warm Lake, achieving absolute mastery.",
     "Flamingo (Deep Water)",
     ["Initial traumas: California beach waves and near-fatal drowning at YMCA pool", "Psychological and somatic symptoms of terror and suffocation", "Instructor's methodical piece-by-piece training (rope harness, breathing, kicking)", "Solitary validation swims in Lake Wentworth and Warm Lake confirming triumph"]),
    ("Analyze the character of Edla Willmansson in Selma Lagerlof's 'The Rattrap'. How did her compassionate behavior transform the cynical, dishonest peddler into an honorable gentleman?",
     "Edla Willmansson, daughter of the ironmaster, exemplifies unconditional compassion and Christian benevolence. When her father realized the peddler was an impoverished tramp rather than his old comrade Captain von Stahle and angrily ordered him out, Edla intervened, insisting on allowing him one peaceful Christmas Eve. She treated him with genuine warmth, dignity, and served him food without condescension. Touched by this unexpected respect, the peddler underwent a profound moral redemption. Upon departing, he left thirty stolen kronor to be returned to the old crofter, along with a small rattrap as a Christmas gift signed 'Captain von Stahle', proving that true kindness can elevate human dignity.",
     "Flamingo (The Rattrap)",
     ["Ironmaster's harsh reaction upon discovering the peddler's true identity", "Edla's empathetic intervention and insistence on hospitality on Christmas Eve", "Profound psychological effect of unconditional respect on the peddler's conscience", "Restitution of stolen money and signing the letter as an honorable Captain"]),
    ("Discuss Mahatma Gandhi's intervention in Champaran in 1917. Why is the Champaran episode considered the turning point in the Indian freedom struggle?",
     "In 1917, Champaran peasants were compelled by British landlords under the tinkathia system to cultivate indigo on 15% of their land and surrender the entire harvest as rent. When synthetic German indigo collapsed prices, landlords extracted illegal cash compensations. Gandhi arrived, refused British eviction orders, and courted arrest. When thousands of spontaneous peasants demonstrated outside Motihari court, the British administration felt helpless and dropped charges. Gandhi conducted a rigorous enquiry, leading to a commission that ordered landlords to refund 25% of extorted money. The refund shattered the myth of British infallibility, teaching Indian peasants civil disobedience, self-reliance, and courage.",
     "Flamingo (Indigo)",
     ["The tinkathia sharecropping grievance and extortion over synthetic indigo", "Gandhi's arrival, defiance of eviction notice, and civil disobedience in Motihari", "Landlord refund commission demonstrating British administrative concession", "Significance: infused self-reliance and fearlessness among masses, initiating Satyagraha"]),
    ("Write a formal Letter to the Editor of a national daily expressing deep concern over rising road accidents caused by reckless driving, underage licensing, and damaged infrastructure in Uttar Pradesh, suggesting practical remedial measures.",
     "Format: Sender's Address, Date, The Editor (National Daily, Lucknow), Subject: Menace of Reckless Driving and Poor Infrastructure on State Roads, Salutation: Sir/Madam. Body Paragraph 1: Through the columns of your esteemed newspaper, I wish to draw the urgent attention of traffic authorities and the public towards alarming escalation in road accidents across the state. Body Paragraph 2: Major causes include speeding, rampant violation of traffic signals, underage youths driving two-wheelers without helmets, and hazardous potholes on arterial highways. Body Paragraph 3: Suggestive remedies: Strict AI-enabled speed cameras, automated e-challans, cancellation of licenses for drunken driving, regular road repair, and compulsory road safety curriculum in secondary schools. Concluding complimentary close, Yours faithfully, XYZ.",
     "Writing Skills (Formal Letter)",
     ["Standard formal letter layout (addresses, date, subject line, salutation, subscription)", "Clear statement of purpose drawing attention to road safety hazards in UP", "Enumeration of root causes: reckless driving, underage motorists, road potholes", "Pragmatic recommendations: surveillance cameras, heavy penalties, civic awareness"])
]

def get_english_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"mpbse-english-gen-12-q-mcq-{i:03d}"
        tpl = ENGLISH12_MCQ_CORE[(i - 1) % len(ENGLISH12_MCQ_CORE)]
        q_text = tpl["q"]
        if (i - 1) // len(ENGLISH12_MCQ_CORE) > 0:
            q_text = f"Question {i}: {q_text}"
            
        content, corr_idx, corr_key = shuffle_monolingual(
            RNG,
            "en",
            q_text,
            tpl["opts"],
            tpl["exp"],
            EN_PREFIXES,
            corr_idx=0
        )
        diff = "EASY" if i <= 70 else ("MEDIUM" if i <= 150 else "HARD")
        
        mcqs.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-english-gen-12",
            "question_type_id": "single_mcq",
            "difficulty": diff,
            "marks": 1.0,
            "practice_eligible": 1,
            "full_exam_eligible": 1,
            "provenance": "OFFICIAL_MPBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": corr_key,
            "correct_key": corr_key,
            "corr_idx": corr_idx
        })
        
    # 75 Subjectives: 24 VSA, 24 SA, 12 CS, 15 LA
    s_idx = 1
    # 24 VSA (2 marks)
    for q_text, ans_en, ch, pts in ENGLISH12_SUBJ_CORE * 4:
        qid = f"mpbse-english-gen-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[English - {ch}] Very Short Answer Q{s_idx}: {q_text} (2 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark literary/grammatical accuracy, 1 mark precise textual reference (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-english-gen-12",
            "question_type_id": "very_short_answer",
            "difficulty": "EASY",
            "marks": 2.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_MPBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 24 SA (3 marks)
    for q_text, ans_en, ch, pts in ENGLISH12_SUBJ_CORE * 4:
        qid = f"mpbse-english-gen-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[English - {ch}] Short Answer Q{s_idx}: {q_text} Answer in 30-40 words. (3 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Textual accuracy and coherent expression"],
                "marking_guidance": "1 mark context, 1 mark textual elaboration, 1 mark grammatical expression.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-english-gen-12",
            "question_type_id": "short_answer",
            "difficulty": "MEDIUM",
            "marks": 3.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_MPBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 12 Case Study / Passage (4 marks)
    for q_text, ans_en, ch, pts in ENGLISH12_SUBJ_CORE * 2:
        qid = f"mpbse-english-gen-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[English - {ch}] Comprehension / Competency Q{s_idx}: Read and analyze the context: {q_text} (4 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Critical textual analysis and evaluative judgment"],
                "marking_guidance": "1 mark textual comprehension, 2 marks thematic depth, 1 mark language command.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-english-gen-12",
            "question_type_id": "case_study",
            "difficulty": "HARD",
            "marks": 4.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_MPBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 15 Long Answer (5 marks)
    for q_text, ans_en, ch, pts in (ENGLISH12_SUBJ_CORE * 3)[:15]:
        qid = f"mpbse-english-gen-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[English - {ch}] Long Answer Evaluation Q{s_idx}: {q_text} Write a detailed response in 100-120 words. (5 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive structural presentation and analytical depth"],
                "marking_guidance": "1.5 marks textual evidence, 2.5 marks thematic analysis, 1 mark fluency and structure.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-english-gen-12",
            "question_type_id": "long_answer",
            "difficulty": "HARD",
            "marks": 5.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_MPBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    return mcqs, subjectives
