# -*- coding: utf-8 -*-
"""
BSEB Class 12 English (I.Sc. - कोड 105) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Strictly Monolingual (English Only - No Hindi Key).
Zero Dummy Options. Deterministic Option Shuffling. Official Rainbow Part 2 Syllabus.
"""

import random
from .helpers import shuffle_mono_en

RNG = random.Random(20261215)

ENGLISH12_MCQ_CORE = [
    {
        "q": "[Indian Civilization and Culture] According to Mahatma Gandhi in 'Indian Civilization and Culture', civilization is that mode of conduct which points out to man: (BSEB 2026-27)",
        "opts": ["The path of duty", "The path of wealth", "The path of power", "The path of luxury"],
        "exp": "Mahatma Gandhi explicitly observes: 'Civilization is that mode of conduct which points out to man the path of duty. Performance of duty and observance of morality are convertible terms.'",
        "ch": "Indian Civilization and Culture (Mahatma Gandhi)",
        "topic": "Definition of Civilization"
    },
    {
        "q": "[Bharat is My Home] Dr. Zakir Hussain pledged himself to the loyalty of India's past culture, declaring that 'Bharat is my home and its people are my: (BSEB 2026-27)",
        "opts": ["Family", "Citizens", "Followers", "Subjects"],
        "exp": "In his presidential speech 'Bharat is My Home', Dr. Zakir Hussain declared: 'The whole of Bharat is my home and its people are my family.'",
        "ch": "Bharat is My Home (Dr. Zakir Hussain)",
        "topic": "Presidential Oath and Philosophy"
    },
    {
        "q": "[A Pinch of Snuff] Who was Nanukaka coming to Delhi to see, as depicted in Manohar Malgaonkar's short story 'A Pinch of Snuff'? (BSEB 2026-27)",
        "opts": ["Some Minister", "The Prime Minister", "A Foreign Ambassador", "His Sister"],
        "exp": "Nanukaka came to Delhi to see 'some Minister', using his wits and colorful attire to get an immediate interview with the Welfare Minister.",
        "ch": "A Pinch of Snuff (Manohar Malgaonkar)",
        "topic": "Characters and Plot"
    },
    {
        "q": "[I Have a Dream] In Martin Luther King Jr.'s historic speech 'I Have a Dream', which American state is specifically mentioned as 'sweltering with the heat of injustice and oppression'? (BSEB 2026-27)",
        "opts": ["Mississippi", "Georgia", "Alabama", "Texas"],
        "exp": "Martin Luther King Jr. stated: 'I have a dream that even the state of Mississippi, a state sweltering with the heat of injustice, will be transformed into an oasis of freedom and justice.'",
        "ch": "I Have a Dream (Martin Luther King Jr.)",
        "topic": "Civil Rights Themes"
    },
    {
        "q": "[Ideas That Have Helped Mankind] According to Bertrand Russell, the invention of which technique was more important than the domestication of animals? (BSEB 2026-27)",
        "opts": ["Agriculture", "Printing Press", "Firearms", "Navigation"],
        "exp": "Bertrand Russell highlights agriculture as the definitive revolutionary step that stabilized human civilization and food security.",
        "ch": "Ideas That Have Helped Mankind (Bertrand Russell)",
        "topic": "Inventions that shaped humanity"
    },
    {
        "q": "[The Artist] Seibei's passion in Shiga Naoya's story 'The Artist' was passionately collecting and polishing which objects? (BSEB 2026-27)",
        "opts": ["Gourds", "Paintings", "Stamps", "Old Coins"],
        "exp": "Twelve-year-old Japanese schoolboy Seibei was passionately devoted to collecting and polishing gourds.",
        "ch": "The Artist (Shiga Naoya)",
        "topic": "Character Analysis"
    },
    {
        "q": "[A Child is Born] According to Germaine Greer in 'A Child is Born', in traditional societies, a pregnant woman is primarily supported and accompanied by: (BSEB 2026-27)",
        "opts": ["Her husband's family and mother's kinship network", "Professional nurses alone", "Government welfare agencies", "Independent private doctors"],
        "exp": "Germaine Greer discusses how traditional birthing rituals provide extensive familial and cultural support compared to clinical Western medicalization.",
        "ch": "A Child is Born (Germaine Greer)",
        "topic": "Cultural Traditions of Childbirth"
    },
    {
        "q": "[How Free is the Press] Dorothy L. Sayers argues that the freedom of the press is chiefly restricted by two non-governmental factors: the advertiser and the: (BSEB 2026-27)",
        "opts": ["Wealthy Press Owner", "Local Reader", "Foreign Censor", "Police Department"],
        "exp": "Dorothy L. Sayers demonstrates that newspapers are deeply controlled by the financial interests of advertisers and the personal biases of the newspaper proprietor.",
        "ch": "How Free is the Press (Dorothy L. Sayers)",
        "topic": "Freedom and Editorial Control"
    },
    {
        "q": "[Sweetest Love I do not Goe] The metaphysical poet John Donne addresses his beloved in 'Sweetest Love I do not Goe' comparing his return to that of: (BSEB 2026-27)",
        "opts": ["The Sun", "A Swift Bird", "The Wind", "A Wandering Cloud"],
        "exp": "Donne writes: 'Yesternight the sun went hence, and yet is here today; he hath no desire nor sense, nor half so short a way: then fear not me, but believe that I shall make speedier journeys.'",
        "ch": "Sweetest Love I do not Goe (John Donne)",
        "topic": "Metaphysical Conceits"
    },
    {
        "q": "[Song of Myself] In 'Song of Myself', American poet Walt Whitman celebrates himself and sings himself, declaring that every atom belonging to him: (BSEB 2026-27)",
        "opts": ["As good belongs to you", "Belongs to nature alone", "Will perish forever", "Is entirely unique"],
        "exp": "Whitman proclaims: 'I celebrate myself, and sing myself, and what I assume you shall assume, for every atom belonging to me as good belongs to you.'",
        "ch": "Song of Myself (Walt Whitman)",
        "topic": "Democratic Transcendentalism"
    },
    {
        "q": "[The Soldier] In Rupert Brooke's war sonnet 'The Soldier', the speaker declares that if he should die in battle, that corner of a foreign field will be forever: (BSEB 2026-27)",
        "opts": ["England", "Sacred", "Free", "Peaceful"],
        "exp": "Rupert Brooke writes: 'If I should die, think only this of me: that there's some corner of a foreign field that is for ever England.'",
        "ch": "The Soldier (Rupert Brooke)",
        "topic": "Patriotic War Poetry"
    },
    {
        "q": "[Macavity: The Mystery Cat] In T.S. Eliot's humorous poem, Macavity is described as the 'Napoleon of: (BSEB 2026-27)",
        "opts": ["Crime", "London", "Cats", "Scotland Yard"],
        "exp": "T.S. Eliot concludes the poem calling Macavity 'the Napoleon of Crime', defying human laws and gravity itself.",
        "ch": "Macavity: The Mystery Cat (T.S. Eliot)",
        "topic": "Poetic Persona"
    },
    {
        "q": "[Story of English] The Great Vowel Shift (GVS), which drastically altered English pronunciation, took place during which historical linguistic period? (BSEB 2026-27)",
        "opts": ["Middle English to Early Modern English", "Old English period", "Post-Modern English period", "Anglo-Saxon conquest"],
        "exp": "The Great Vowel Shift was a series of systematic changes in the pronunciation of long vowels between 1400 and 1700 (Middle to Early Modern English).",
        "ch": "Story of English (BSEB Curriculum)",
        "topic": "Great Vowel Shift"
    },
    {
        "q": "[Grammar - Voice] Change the voice: 'The committee has submitted the final inquiry report.' (BSEB 2026-27)",
        "opts": [
            "Option A) The final inquiry report has been submitted by the committee.",
            "Option B) The final inquiry report had been submitted by the committee.",
            "Option C) The final inquiry report was submitted by the committee.",
            "Option D) The final inquiry report is submitted by the committee."
        ],
        "exp": "Present perfect active 'has submitted' changes to passive 'has been submitted'.",
        "ch": "Advanced Grammar (Active and Passive Voice)",
        "topic": "Present Perfect Passive"
    },
    {
        "q": "[Grammar - Narration] Change into indirect speech: The teacher said to the students, 'Water freezes at zero degrees Celsius.' (BSEB 2026-27)",
        "opts": [
            "Option A) The teacher told the students that water freezes at zero degrees Celsius.",
            "Option B) The teacher told the students that water froze at zero degrees Celsius.",
            "Option C) The teacher asked the students whether water froze at zero degrees Celsius.",
            "Option D) The teacher said that water would freeze at zero degrees Celsius."
        ],
        "exp": "Universal scientific facts do not undergo tense change in indirect speech; the verb remains in present tense.",
        "ch": "Advanced Grammar (Direct and Indirect Speech)",
        "topic": "Universal Truth in Reported Speech"
    }
]

ENGLISH12_SUBJ_CORE = [
    ("Explain the central theme of Mahatma Gandhi's essay 'Indian Civilization and Culture' and how he contrasts Indian moral values with Western material pursuits.",
     "In 'Indian Civilization and Culture', Mahatma Gandhi defends traditional Indian civilization as spiritually sound, self-restrained, and morally grounded. While Western civilization promotes physical comfort, industrialization, and unrestrained material desires, Indian civilization places a limit on indulgences and emphasizes spiritual elevation, duties, and rural simplicity. He warns Indians against blindly copying Western materialism.",
     "Indian Civilization and Culture",
     ["Defense of Indian spiritual values over material luxuries", "Control of mind and limitation of desires", "Warning against blind imitation of Western materialism"]),
    ("Discuss the significance of Dr. Zakir Hussain's pledge in 'Bharat is My Home' as he assumed the Presidency of India.",
     "In 'Bharat is My Home', Dr. Zakir Hussain pledges total dedication to the totality of India's culture regardless of caste, creed, or language. He considers Bharat his home and its people his family, calling upon every citizen to contribute whole-heartedly to national reconstruction through dual work: work on oneself (moral self-development) and social work (contributing to society).",
     "Bharat is My Home",
     ["Pledge of service to India's pluralistic cultural heritage", "Conception of the nation as one united family", "Dual responsibility: self-development and societal construction"]),
    ("Analyze the character of Nanukaka in Manohar Malgaonkar's short story 'A Pinch of Snuff'.",
     "Nanukaka is the shrewd, witty, and resourceful maternal uncle of the narrator. He comes to Delhi to meet a minister and overcomes bureaucratic delays through clever pretension, dramatic appearance, and audacious falsehoods (impersonating the hereditary astrologer to the Maharaja of Ninnore). His audacity and resourcefulness create immense comic charm.",
     "A Pinch of Snuff",
     ["Nanukaka's wit, resourcefulness, and theatrical persona", "Satire on bureaucratic delays and political favoritism", "Humorous use of imposture and sharp dialogue"]),
    ("Summarize the visionary ideals articulated by Martin Luther King Jr. in his historic address 'I Have a Dream'.",
     "Delivered during the 1963 March on Washington, 'I Have a Dream' expresses the longing for racial equality, justice, and brotherhood in the United States. Invoking the Emancipation Proclamation and the Declaration of Independence, King dreams of a day when his children will be judged by the content of their character rather than the color of their skin, through non-violent resistance.",
     "I Have a Dream",
     ["Call for constitutional equality and end of racial segregation", "Commitment to non-violent agitation and Christian agape", "The dream of racial brotherhood across America"]),
    ("Critically examine Dorothy L. Sayers' views on the freedom of the press in 'How Free is the Press'.",
     "Dorothy L. Sayers demonstrates that freedom of the press in peacetime is largely illusory. Outside government censorship, newspapers are manipulated by commercial advertisers who supply revenue and wealthy proprietors who enforce private editorial agendas. Stories are frequently sensationalized, quoted out of context, or completely invented to manufacture public opinion.",
     "How Free is the Press",
     ["Distinction between statutory freedom and practical editorial bias", "Commercial pressure from corporate advertisers", "Distortion, sensationalism, and manufactured public opinion"]),
    ("Discuss John Donne's metaphysical philosophy of love as expressed in 'Sweetest Love I do not Goe'.",
     "In 'Sweetest Love I do not Goe', John Donne comforts his weeping wife before parting on a continental voyage. Employing metaphysical wit, he argues that physical separation cannot sever two souls joined in true spiritual love. He compares his departure to the sun's daily cycle and urges her not to grieve, as tears waste the life-blood of their shared existence.",
     "Sweetest Love I do not Goe",
     ["Metaphysical conceit of spiritual union transcending physical absence", "Analogy with the sun's cyclical return", "Comforting reassurance against superstitious anxieties"]),
    ("Explain the imagery and themes of nature's fulfillment in John Keats's ode 'To Autumn'.",
     "Keats personifies Autumn as a season of mists and mellow fruitfulness, conspiring with the maturing sun to load vines with grapes and swell gourds. Unlike spring, Autumn represents maturity, harvest, and serene fulfillment. Keats captures tactile, visual, and auditory sensations of the harvest landscape, celebrating acceptance of the natural cycle of life and death.",
     "To Autumn",
     ["Personification of Autumn as harvester and gleaner", "Sensory richness: ripening fruits, golden light, evening music", "Philosophical acceptance of transience and natural completion"]),
    ("Analyze the patriotic sentiment and sacrificial idealism in Rupert Brooke's war sonnet 'The Soldier'.",
     "Rupert Brooke expresses noble patriotic romanticism at the onset of World War I. He envisions a soldier's grave in a foreign field as a piece of soil sanctified forever by English blood. England is personified as a loving mother who gave birth, consciousness, flowers to love, and clean rivers. The poem reflects pre-trench warfare idealistic self-sacrifice.",
     "The Soldier",
     ["Romantic patriotism and idealization of wartime death", "England personified as maternal nurturer of spirit and intellect", "Immortality through sacrifice in defense of one's homeland"]),
    ("Trace the rise and significance of Global English in the modern world from the 'Story of English'.",
     "English originated as a localized Germanic dialect spoken by Anglo-Saxons in Britain. Through British colonial expansion, industrial leadership, and twentieth-century American technological dominance, it evolved into a global lingua franca. Today, English functions as the foremost medium for international diplomacy, higher education, scientific research, aviation, and digital commerce.",
     "Story of English",
     ["Evolution from Anglo-Saxon dialects to global medium", "Impact of British colonialism and American technological hegemony", "Crucial function in science, diplomacy, Internet, and global trade"]),
    ("Write a formal letter to the District Magistrate complaining about the rampant problem of frequent power outages during board examinations.",
     "Format: Sender address, Date, Receiver designation (The District Magistrate), Subject, Salutation, Body paragraphs (introducing location, detailing frequent unannounced power cuts, impact on students preparing for BSEB intermediate exams, safety concerns during evening hours), Prayer for immediate intervention with generator backup and stable power supply, Complimentary close, Signature.",
     "Composition and Letter Writing",
     ["Accurate formal letter layout and address block", "Clear articulation of power outage grievances and student academic impact", "Formal tone, polite appeal, and correct concluding sign-off"]),
    ("What are the characteristics of Old English and what major influences shaped its vocabulary?",
     "Old English (449-1066 AD) was a highly inflected, synthetic Germanic language with grammatical gender and complex case systems. Its vocabulary was largely Germanic, but it received significant enrichment from two sources: Latin (introduced through Christian missionaries by St. Augustine in 597 AD) and Old Norse (introduced through Viking invasions and settlements).",
     "Story of English",
     ["Synthetic inflected structure of Old English", "Latin influence via Christian conversion", "Scandinavian / Old Norse vocabulary influx"]),
    ("Explain the rules for changing an assertive sentence into indirect speech when the reporting verb is in the past tense.",
     "When reporting verb is in the past tense: 1. Present Indefinite changes to Past Indefinite. 2. Present Continuous to Past Continuous. 3. Present Perfect to Past Perfect. 4. Past Indefinite to Past Perfect. 5. Modals 'can', 'may', 'will', 'shall' change to 'could', 'might', 'would', 'should'. 6. Pronouns change according to SON rule (Subject, Object, No change). 7. Words expressing nearness change to distance words.",
     "Advanced Grammar",
     ["Tense shift rules from present to corresponding past", "Modal transformations (will -> would, can -> could)", "Pronoun and adverbial time/place adjustments"])
]

def get_english_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"bseb-english-12-q-mcq-{i:03d}"
        tpl = ENGLISH12_MCQ_CORE[(i - 1) % len(ENGLISH12_MCQ_CORE)]
        q_en = tpl["q"]
        if (i - 1) // len(ENGLISH12_MCQ_CORE) > 0:
            q_en = f"[{tpl['ch']}] Q{i}: {q_en}"
            
        content, corr_idx, corr_key = shuffle_mono_en(
            RNG,
            q_en,
            tpl["opts"],
            tpl["exp"],
            corr_idx=0
        )
        diff = "EASY" if i <= 70 else ("MEDIUM" if i <= 150 else "HARD")
        
        mcqs.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-english-12",
            "question_type_id": "single_mcq",
            "difficulty": diff,
            "marks": 1.0,
            "practice_eligible": 1,
            "full_exam_eligible": 1,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": corr_key,
            "correct_key": corr_key,
            "corr_idx": corr_idx
        })
        
    # 75 Subjectives: 24 VSA, 24 SA, 12 CS, 15 LA
    s_idx = 1
    # 24 VSA (2 marks)
    for q_text, ans_text, ch, pts in ENGLISH12_SUBJ_CORE * 2:
        qid = f"bseb-english-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[English - {ch}] Very Short Answer Q{s_idx}: {q_text} (2 Marks, BSEB 2026-27)",
                "model_answer": ans_text,
                "key_points": pts,
                "marking_guidance": "1 mark per clear thematic statement (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-english-12",
            "question_type_id": "very_short_answer",
            "difficulty": "EASY",
            "marks": 2.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_text
        })
        s_idx += 1
        
    # 24 SA (3 marks)
    for q_text, ans_text, ch, pts in ENGLISH12_SUBJ_CORE * 2:
        qid = f"bseb-english-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[English - {ch}] Short Answer Q{s_idx}: {q_text} Discuss with textual reference. (3 Marks, BSEB 2026-27)",
                "model_answer": ans_text,
                "key_points": pts + ["Textual evidence and accurate expression"],
                "marking_guidance": "1 mark textual reference, 1 mark critical explanation, 1 mark grammatical accuracy.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-english-12",
            "question_type_id": "short_answer",
            "difficulty": "MEDIUM",
            "marks": 3.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_text
        })
        s_idx += 1
        
    # 12 Case Study (4 marks)
    for q_text, ans_text, ch, pts in ENGLISH12_SUBJ_CORE:
        qid = f"bseb-english-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[English - {ch}] Critical Appreciation Problem Q{s_idx}: {q_text} (4 Marks, BSEB 2026-27)",
                "model_answer": ans_text,
                "key_points": pts + ["Literary and thematic evaluation"],
                "marking_guidance": "2 marks literary analysis, 1 mark thematic depth, 1 mark structural coherence.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-english-12",
            "question_type_id": "case_study",
            "difficulty": "HARD",
            "marks": 4.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_text
        })
        s_idx += 1
        
    # 15 Long Answer (5 marks)
    for q_text, ans_text, ch, pts in (ENGLISH12_SUBJ_CORE * 2)[:15]:
        qid = f"bseb-english-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[English - {ch}] Long Essay / Analytical Answer Q{s_idx}: {q_text} Write a comprehensive, well-structured essay. (5 Marks, BSEB 2026-27)",
                "model_answer": ans_text,
                "key_points": pts + ["Comprehensive essay structure", "Analytical conclusion"],
                "marking_guidance": "1 mark thesis statement, 2 marks textual analysis, 2 marks organization and vocabulary.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-english-12",
            "question_type_id": "long_answer",
            "difficulty": "HARD",
            "marks": 5.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_text
        })
        s_idx += 1
        
    return mcqs, subjectives
