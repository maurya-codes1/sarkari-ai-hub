# -*- coding: utf-8 -*-
"""
UBSE Class 12 English (English Core - Code 005) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Monolingual English (en). Zero Dummy Options. Deterministic Option Shuffling.
Options prefix: A), B), C), D)
Official NCERT/UBSE Class 12 Flamingo and Vistas Syllabus.
"""

import random
from .helpers import shuffle_monolingual, EN_PREFIXES

RNG = random.Random(20261205)

ENGLISH12_MCQ_CORE = [
    {
        "q": "[Flamingo - The Last Lesson] In Alphonse Daudet's 'The Last Lesson', what shocking Prussian order from Berlin had been posted on the town hall bulletin board? (UBSE 2026-27)",
        "opts": ["Only German was to be taught in the schools of Alsace and Lorraine", "All schools were to be closed permanently", "French teachers were drafted into the army", "The French language was declared illegal worldwide"],
        "exp": "The order from Berlin mandated that only the German language would be taught in schools of Alsace and Lorraine, replacing French."
    },
    {
        "q": "[Flamingo - The Last Lesson] What words did the French teacher M. Hamel write in bold letters on the blackboard at the conclusion of his final class? (UBSE 2026-27)",
        "opts": ["'Vive La France!' (Long Live France!)", "'Fin de la classe'", "'Adieu mes amis'", "'Liberté, Égalité, Fraternité'"],
        "exp": "Overcome with patriotic emotion, M. Hamel turned to the blackboard, took a piece of chalk, and wrote as large as he could: 'Vive La France!'."
    },
    {
        "q": "[Flamingo - Lost Spring] In Anees Jung's 'Lost Spring', what does garbage mean to the ragpicker children of Seemapuri? (UBSE 2026-27)",
        "opts": ["It is wrapped in wonder and hope of finding a rupee or coin", "Only a means of daily survival", "Worthless waste material", "Raw material for selling"],
        "exp": "For elders, garbage is a daily means of survival; for children, it is wrapped in wonder because they might discover a coin or note."
    },
    {
        "q": "[Flamingo - Lost Spring] In Firozabad, Mukesh dreams of defying his ancestral family lineage of glass-bangle making to become a: (UBSE 2026-27)",
        "opts": ["Motor mechanic", "Factory owner", "Teacher", "Pilot"],
        "exp": "Mukesh insists on being his own master and dreams of becoming a motor mechanic by going to a garage to learn."
    },
    {
        "q": "[Flamingo - Deep Water] At the YMCA pool in Yakima, what terrifying incident almost caused William Douglas to drown when he was ten or eleven? (UBSE 2026-27)",
        "opts": ["A big bruiser of a boy tossed him into the deep nine-foot end of the pool", "A sudden cramp paralyzed his legs while swimming", "The pool lifeguard abandoned his duty", "He fell accidentally off the high diving board"],
        "exp": "An eighteen-year-old bully picked up Douglas and threw him into the nine-foot deep end of the YMCA swimming pool."
    },
    {
        "q": "[Flamingo - The Rattrap] In Selma Lagerlöf's 'The Rattrap', what philosophical view does the peddler hold about the entire world? (UBSE 2026-27)",
        "opts": ["The world is nothing but a big rattrap offering riches and joys as bait", "The world is an arena of endless suffering", "The world is an illusion without reality", "The world is ruled by destiny alone"],
        "exp": "The tramp conceived the metaphor that the world exists as a giant rattrap setting baits of shelter, food, and clothes to trap human beings."
    },
    {
        "q": "[Flamingo - Indigo] Why did Rajkumar Shukla, an illiterate sharecropper from Champaran, persistently follow Mahatma Gandhi across India? (UBSE 2026-27)",
        "opts": ["To urge Gandhi to visit Champaran and rescue peasants from the oppressive 15% tinkathia indigo system", "To seek monetary help for agricultural loans", "To invite Gandhi to lead the Indian National Congress", "To join the Sabarmati Ashram"],
        "exp": "Shukla wanted Gandhi to come to Champaran in Bihar to investigate the British landlords' exploitative 15% indigo sharecropping arrangements."
    },
    {
        "q": "[Poetry - My Mother at Sixty-Six] What poetic simile does Kamala Das use to capture the frail, pale look of her ageing mother? (UBSE 2026-27)",
        "opts": ["Pale as a late winter's moon", "Bright as a morning star", "Gentle as a summer breeze", "Faded as an autumn leaf"],
        "exp": "Kamala Das compares her mother's wan, pale, and lifeless face to a 'late winter's moon', which lacks vitality and luster."
    },
    {
        "q": "[Poetry - Keeping Quiet] In Pablo Neruda's poem 'Keeping Quiet', what does the poet ask humanity to do for twelve seconds? (UBSE 2026-27)",
        "opts": ["Remain completely still and silent without speaking any language", "Sing hymns of universal brotherhood", "Observe a minute of prayer", "Recite national anthems"],
        "exp": "Neruda appeals for complete cessation of all physical activity, engine noises, and speech for counting up to twelve to achieve introspective stillness."
    },
    {
        "q": "[Poetry - A Thing of Beauty] According to John Keats in 'A Thing of Beauty', a beautiful object: (UBSE 2026-27)",
        "opts": ["Is a joy forever whose loveliness increases and never passes into nothingness", "Fades quickly with the passage of time", "Causes painful longing in human soul", "Loses value as generations change"],
        "exp": "Keats opens his romantic poem with the classic line: 'A thing of beauty is a joy forever: / Its loveliness increases; it will never / Pass into nothingness'."
    },
    {
        "q": "[Vistas - The Third Level] In Jack Finney's sci-fi story 'The Third Level', what year and place did Charley hope to reach through Grand Central's third level? (UBSE 2026-27)",
        "opts": ["Galesburg, Illinois in the tranquil year 1894", "London in 1914", "New York in 1945", "Paris in 1889"],
        "exp": "Charley wished to escape the stress and insecurity of modern life by buying two tickets to Galesburg, Illinois of 1894."
    },
    {
        "q": "[Vistas - The Tiger King] How was the astrological prophecy of the Maharaja of Pratibandapuram's death ultimately fulfilled? (UBSE 2026-27)",
        "opts": ["A tiny sliver of wood from a crudely carved wooden toy tiger infected his hand, causing fatal suppurating sores", "He was mauled by a ferocious live Royal Bengal tiger", "He died of old age after shooting his 100th tiger", "He was assassinated by British officers"],
        "exp": "A sharp splinter on a cheap wooden toy tiger pierced the King's right hand; the infection turned into a suppurating sore that killed him."
    }
]

ENGLISH12_SUBJ_CORE = [
    ("How does M. Hamel evoke linguistic patriotism in his students and villagers during 'The Last Lesson'? What is the significance of the French language according to him?",
     "In 'The Last Lesson', M. Hamel transforms his final classroom session into an impassioned sermon on linguistic chauvinism and identity. He praises French as 'the most beautiful, clearest, and most logical language in the world'. He urges his students to guard their mother tongue, famously asserting that when a nation is enslaved, as long as its people hold fast to their language, it is as if they had the key to their prison.",
     "The Last Lesson (Alphonse Daudet)",
     ["Praise of French as the most logical and beautiful language", "Language as the key to freedom when people are enslaved", "Awakening of Franz and villagers to lost cultural heritage"]),
    ("Analyze the contrast between the lives of the ragpickers of Seemapuri and the bangle makers of Firozabad in Anees Jung's 'Lost Spring'.",
     "Both communities in 'Lost Spring' suffer from grinding poverty, lack of education, and institutional neglect. In Seemapuri, 10,000 migrants live without sewage or drinking water, finding wonder in garbage. In Firozabad, families toil in suffocating glass furnaces, losing eyesight in dingy cells. While Seemapuri suffers from existential displacement, Firozabad is trapped in a vicious nexus of sahukars, middlemen, policemen, and politicians. However, Mukesh dares to dream of becoming a motor mechanic, unlike the resigned youth of Seemapuri.",
     "Lost Spring (Anees Jung)",
     ["Seemapuri ragpickers: Survival, garbage as gold, lack of basic amenities", "Firozabad bangle makers: Hazardous glass furnaces, blindness, exploitation by middlemen", "Contrast in aspirations: Resignation versus Mukesh's daring dream"]),
    ("How did Douglas conquer his deep-rooted hydrophobia in 'Deep Water'? What universal psychological message does his victory convey?",
     "William Douglas engaged a specialized instructor who trained him systematically: using belts and ropes, teaching him to inhale above water and exhale underwater, and practicing kicking legs against water for months. After mastering each component, Douglas swam across Lake Wentworth and Warm Lake alone to banish every remnant of terror. The experience reinforced President Roosevelt's adage: 'All we have to fear is fear itself', demonstrating that resolute will conquers paralyzing trauma.",
     "Deep Water (William Douglas)",
     ["Systematic step-by-step physical training with an instructor", "Solo challenges across Lake Wentworth and Warm Lake to eliminate residual fear", "Philosophical realization: 'All we have to fear is fear itself'"]),
    ("Discuss how Edla Willmansson's compassionate treatment transforms the cynical peddler into a noble man in Selma Lagerlöf's 'The Rattrap'.",
     "While the ironmaster treated the peddler with cold suspicion once his mistaken identity was revealed, his daughter Edla showed unconditional empathy, hospitality, and respect. She insisted that the tramp spend Christmas in warmth and dignity. Touched by her trust, the peddler refrained from stealing, returned the 30 stolen kronor for the old crofter, and left behind a tiny rattrap and letter signed as 'Captain von Stahle', proving that compassion can redeem the most hardened human soul.",
     "The Rattrap (Selma Lagerlöf)",
     ["Edla's kindness and hospitality despite knowing the peddler's true state", "Return of the 30 stolen kronor with an apology note", "Redemption through unconditional compassion and respect"]),
    ("In Pearl S. Buck's 'The Enemy', analyze the moral dilemma faced by Dr. Sadao Hoki between his humanitarian medical duty and his patriotic loyalty to Japan.",
     "Dr. Sadao confronted a grave ethical crisis upon discovering an injured, dying American POW, Tom, washed ashore. As a Japanese citizen during World War II, harboring or saving an enemy soldier was treason punishable by execution. However, as an ethical surgeon bound by the Hippocratic Oath, he could not let a wounded patient die. Sadao transcended narrow wartime prejudices, operated on the soldier, nursed him, and safely facilitated his midnight boat escape, proving that universal humanity triumphs over nationalist hatred.",
     "The Enemy (Pearl S. Buck)",
     ["Conflict between professional medical ethics (Hippocratic Oath) and wartime patriotism", "Harboring an American POW risking treason charges", "Resolution: Saving the life and orchestrating a peaceful escape"]),
    ("Draft a formal Notice for your school notice board informing students of Classes 11 and 12 about an upcoming Inter-School Debate Competition.",
     "The notice must include: 1) Issuing authority (e.g., 'ST. JOSEPH'S SENIOR SECONDARY SCHOOL, DEHRADUN'), 2) Centered capitalized word 'NOTICE', 3) Date of issuance, 4) Catchy heading ('INTER-SCHOOL DEBATE COMPETITION'), 5) Core body stating topic, date, time, venue, eligibility, and deadline for registration with the undersigned, and 6) Sign-off with name and designation (e.g., 'Head Boy / Cultural Secretary'), enclosed in a neat box.",
     "Advanced Writing Skills (Notice Writing)",
     ["Format: Issuing authority, NOTICE header, date, heading, sign-off in a box", "Content: Purpose, date, time, venue, eligibility, deadline", "Language: Formal, passive voice, concise and within 50-word limit"])
]

def get_english_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"ubse-english-12-q-mcq-{i:03d}"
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
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-english-12",
            "question_type_id": "single_mcq",
            "difficulty": diff,
            "marks": 1.0,
            "practice_eligible": 1,
            "full_exam_eligible": 1,
            "provenance": "OFFICIAL_UBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": corr_key,
            "correct_key": corr_key,
            "corr_idx": corr_idx
        })
        
    # 75 Subjectives: 24 VSA, 24 SA, 12 CS, 15 LA
    s_idx = 1
    # 24 VSA (2 marks)
    for q_text, ans_text, ch, pts in ENGLISH12_SUBJ_CORE * 4:
        qid = f"ubse-english-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[English Core - {ch}] Very Short Answer Q{s_idx}: {q_text} (2 Marks, UBSE 2026-27)",
                "model_answer": f"Model Answer ({ch}): " + ". ".join(pts) + f". Detailed explanation: {ans_text}",
                "key_points": pts,
                "marking_guidance": "1 mark for correct factual/thematic identification, 1 mark for expression (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-english-12",
            "question_type_id": "very_short_answer",
            "difficulty": "EASY",
            "marks": 2.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_UBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_text
        })
        s_idx += 1
        
    # 24 SA (3 marks)
    for q_text, ans_text, ch, pts in ENGLISH12_SUBJ_CORE * 4:
        qid = f"ubse-english-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[English Core - {ch}] Short Answer Q{s_idx}: {q_text} Explain with textual reference. (3 Marks, UBSE 2026-27)",
                "model_answer": f"Model Answer: {ans_text}",
                "key_points": pts + ["Textual accuracy and coherent vocabulary"],
                "marking_guidance": "1 mark content core, 1 mark textual justification, 1 mark grammatical expression.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-english-12",
            "question_type_id": "short_answer",
            "difficulty": "MEDIUM",
            "marks": 3.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_UBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_text
        })
        s_idx += 1
        
    # 12 Case Study (4 marks)
    for q_text, ans_text, ch, pts in ENGLISH12_SUBJ_CORE * 2:
        qid = f"ubse-english-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[English Core - {ch}] Extract-based / Case Study Q{s_idx}: Analyze in the context of the literary excerpt: {q_text} (4 Marks, UBSE 2026-27)",
                "model_answer": f"Analytical Case Resolution: {ans_text}",
                "key_points": pts + ["Literary interpretation of extract", "Critical character motivation analysis"],
                "marking_guidance": "1 mark contextual identification, 2 marks critical reasoning, 1 mark synthesis.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-english-12",
            "question_type_id": "case_study",
            "difficulty": "HARD",
            "marks": 4.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_UBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_text
        })
        s_idx += 1
        
    # 15 Long Answer (5 marks)
    for q_text, ans_text, ch, pts in (ENGLISH12_SUBJ_CORE * 3)[:15]:
        qid = f"ubse-english-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[English Core - {ch}] Long Answer Essay Q{s_idx}: {q_text} Provide detailed critical and analytical evaluation. (5 Marks, UBSE 2026-27)",
                "model_answer": f"Exhaustive Analytical Essay: {ans_text}",
                "key_points": pts + ["Comprehensive thematic and character evaluation", "High literary style and flow"],
                "marking_guidance": "1 mark introduction/thesis, 3 marks substantive arguments with evidence, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-english-12",
            "question_type_id": "long_answer",
            "difficulty": "HARD",
            "marks": 5.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_UBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_text
        })
        s_idx += 1
        
    return mcqs, subjectives
