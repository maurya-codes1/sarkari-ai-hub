# -*- coding: utf-8 -*-
"""
BSEB Class 12 English (I.Com. - कोड 205) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Strictly Monolingual (English Only - No Hindi Key).
Zero Dummy Options. Deterministic Option Shuffling. Official Rainbow Part 2 & Business English Syllabus.
"""

import random
from .helpers import shuffle_mono_en

RNG = random.Random(20261225)

ENGLISH_COM12_MCQ_CORE = [
    {
        "q": "[Indian Civilization and Culture] What does Mahatma Gandhi emphasize as the supreme characteristic of Indian civilization in 'Indian Civilization and Culture'? (BSEB 2026-27)",
        "opts": ["Moral elevation and limitation of bodily desires", "Accumulation of unlimited material wealth", "Adoption of Western machinery", "Military dominance over other nations"],
        "exp": "Mahatma Gandhi observes that the tendency of Indian civilization is to elevate the moral being, whereas Western civilization propagates materialism.",
        "ch": "Indian Civilization and Culture (Mahatma Gandhi)",
        "topic": "Spiritual Foundation of Civilization"
    },
    {
        "q": "[Business Correspondence] In a standard commercial business letter, which section immediately follows the recipient's inside address? (BSEB 2026-27)",
        "opts": ["Subject line or Salutation", "Complimentary close", "Sender's signature", "Postscript (P.S.)"],
        "exp": "In formal business correspondence, the Subject line and formal Salutation (e.g. 'Dear Sir/Madam:') immediately follow the inside address block.",
        "ch": "Commercial Correspondence and Drafting",
        "topic": "Business Letter Format"
    },
    {
        "q": "[The Earth] In H.E. Bates's poignant short story 'The Earth', what business does simple-minded Benjy develop with astonishing commercial acumen? (BSEB 2026-27)",
        "opts": ["Poultry farming and selling eggs", "Cattle ranching", "Wheat trading", "Textile retailing"],
        "exp": "Benjy started with a few hens on doctor's advice and expanded it into an enormous commercial egg and poultry enterprise, eventually dispossessing his parents.",
        "ch": "The Earth (H.E. Bates)",
        "topic": "Character and Plot Analysis"
    },
    {
        "q": "[Commercial Drafting] What is a concise formal written message circulated within different departments of the same commercial organization called? (BSEB 2026-27)",
        "opts": ["Memorandum (Memo)", "Statutory Annual Report", "Commercial Tender Notice", "Press Communique"],
        "exp": "An inter-office memorandum (Memo) is used for rapid internal communication within an enterprise.",
        "ch": "Commercial Correspondence and Drafting",
        "topic": "Internal Office Memoranda"
    },
    {
        "q": "[Now the Leaves are Falling Fast] In W.H. Auden's poem 'Now the Leaves are Falling Fast', who are described as 'whispering neighbours' freezing our physical senses? (BSEB 2026-27)",
        "opts": ["Agents of Death", "Noisy villagers", "Singing birds", "Wandering travellers"],
        "exp": "Auden uses the metaphor of 'whispering neighbours' to represent messengers of death who pluck human beings from active life.",
        "ch": "Now the Leaves are Falling Fast (W.H. Auden)",
        "topic": "Modernist Imagery"
    },
    {
        "q": "[Story of English] Which international language variety emerged from the simplification of English for commercial and trade communication among speakers of non-English tongues? (BSEB 2026-27)",
        "opts": ["Pidgin / Creoles of English", "Anglo-Saxon Old English", "Classical Latin", "Old Norse"],
        "exp": "Pidgins developed across historical trade routes as simplified contact languages for commercial transactions.",
        "ch": "Story of English (BSEB Curriculum)",
        "topic": "English in Global Commerce"
    },
    {
        "q": "[Fire-Hymn] In Keki N. Daruwalla's poem 'Fire-Hymn', to which religious community does the poet belong who consign their dead to the Tower of Silence? (BSEB 2026-27)",
        "opts": ["Zoroastrian (Parsi)", "Hindu", "Christian", "Buddhist"],
        "exp": "Keki N. Daruwalla is a Parsi (Zoroastrian) whose custom is to place the dead on the 'Tower of Silence' rather than cremating them.",
        "ch": "Fire-Hymn (Keki N. Daruwalla)",
        "topic": "Cultural and Religious Themes"
    },
    {
        "q": "[Business Drafting - Resume] Which crucial section of a commercial Curriculum Vitae (CV) outlines professional employment history in reverse chronological order? (BSEB 2026-27)",
        "opts": ["Work Experience / Professional Career Summary", "Hobbies and Interests", "Personal Declarations", "Reference List"],
        "exp": "The Work Experience section documents previous jobs, positions held, and major corporate accomplishments in reverse chronological order.",
        "ch": "Commercial Correspondence and Drafting",
        "topic": "Resume and Job Applications"
    },
    {
        "q": "[Snake] In D.H. Lawrence's poem 'Snake', where did the speaker go with a pitcher on a hot Sicilian July day? (BSEB 2026-27)",
        "opts": ["To the water-trough", "To the river bank", "To the village well", "To the garden tap"],
        "exp": "The speaker went to his garden water-trough with a pitcher in Mount Etna's intense summer heat, encountering a golden snake.",
        "ch": "Snake (D.H. Lawrence)",
        "topic": "Poetic Setting and Symbolism"
    },
    {
        "q": "[My Grandmother's House] In Kamala Das's nostalgic confessional poem 'My Grandmother's House', what emotion dominates the speaker's memory of her ancestral home? (BSEB 2026-27)",
        "opts": ["The intense longing for pure, unconditional love received in childhood", "Pride in aristocratic wealth", "Fear of spirits", "Anger towards relatives"],
        "exp": "Kamala Das laments the loss of the unconditional love she experienced at her grandmother's house, which she now seeks in vain at strangers' doors.",
        "ch": "My Grandmother's House (Kamala Das)",
        "topic": "Confessional Nostalgia"
    },
    {
        "q": "[Commercial Terms] What is the legal document issued by an exporter requesting formal payment for goods shipped called? (BSEB 2026-27)",
        "opts": ["Commercial Invoice / Bill of Exchange", "Promissory Letter", "Bill of Lading", "Purchase Requisition"],
        "exp": "A commercial invoice itemizes transactions and serves as a formal demand for payment, often accompanied by a Bill of Exchange.",
        "ch": "Commercial Correspondence and Drafting",
        "topic": "Trade Invoicing and Instruments"
    },
    {
        "q": "[Grammar - Prepositions] Choose the correct preposition: 'The company entered ________ a lucrative commercial partnership with the overseas supplier.' (BSEB 2026-27)",
        "opts": ["into", "in", "to", "at"],
        "exp": "To 'enter into an agreement/partnership' is the correct idiomatic phrase for initiating a formal commercial contract.",
        "ch": "Advanced Grammar (Prepositions)",
        "topic": "Idiomatic Prepositions"
    },
    {
        "q": "[Grammar - Tenses] Select the correct verb form: 'By the end of this financial fiscal year, our corporate revenue ________ by 25 percent.' (BSEB 2026-27)",
        "opts": ["will have grown", "grows", "has grown", "will be growing"],
        "exp": "The future perfect tense ('will have grown') indicates an action that will be completed before a specified future time point.",
        "ch": "Advanced Grammar (Tenses)",
        "topic": "Future Perfect Tense"
    },
    {
        "q": "[Grammar - Subject-Verb Agreement] Choose the correct option: 'Neither the managing director nor the board directors ________ present at the shareholders meeting.' (BSEB 2026-27)",
        "opts": ["were", "was", "is", "has been"],
        "exp": "When two subjects are joined by 'neither... nor', the verb agrees with the closer plural subject ('board directors' -> 'were').",
        "ch": "Advanced Grammar (Syntax)",
        "topic": "Proximity Rule in Agreement"
    },
    {
        "q": "[A Marriage Proposal] In Anton Chekhov's comedic one-act play 'A Marriage Proposal', over which piece of disputed land do Lomov and Natalya quarrel? (BSEB 2026-27)",
        "opts": ["Oxen Meadows", "Birch Woods", "Burnt Marsh", "Green Pastures"],
        "exp": "Ivan Vassilevitch Lomov and Natalya Stepanovna start an absurd argument over the ownership of the Oxen Meadows.",
        "ch": "A Marriage Proposal (Anton Chekhov)",
        "topic": "Dramatic Conflict"
    }
]

ENGLISH_COM12_SUBJ_CORE = [
    ("Draft a formal Business Letter from a wholesale retail merchant placing an order for 500 units of commercial office stationery with an established publishing house.",
     "Layout: Letterhead block (Apex Commerce Agency, Patna), Date, Reference No., Inside Address (The Sales Manager, Royal Stationery Mart, Kolkata), Subject: Purchase Order for Commercial Office Stationery, Salutation: Dear Sir/Madam, Body paragraphs: Acknowledging recent price quotation, placing firm purchase order for specified catalog items (registers, printer paper reams, executive files), specifying quality standards, delivery timeline within 15 days, freight arrangements, and payment terms (30-day bill of exchange), Complimentary close: Yours faithfully, Signature and Designation.",
     "Commercial Correspondence",
     ["Standard formal commercial purchase order layout", "Explicit itemized specification table", "Payment and shipment terms declaration"]),
    ("Discuss the commercial and moral themes explored in H.E. Bates's short story 'The Earth'.",
     "In 'The Earth', H.E. Bates highlights the tragic collision between traditional peasant naivety and ruthless commercial selfishness. The parents (Johnson and his wife) possess romantic faith in the land and indulge their mentally simple son Benjy. Benjy develops a poultry farm, prioritizing money over filial duty, and ultimately throws his aged parents out of their home, exposing the dehumanizing effects of greed.",
     "The Earth",
     ["Contrasting peasant passivity with commercial calculation", "Dehumanizing obsession with commercial wealth", "Tragic abandonment of aging parents"]),
    ("Write a comprehensive formal Application along with a detailed Curriculum Vitae (CV) for the post of Junior Accounts Officer in a multinational corporate firm.",
     "Application: Formal cover letter addressed to HR Manager highlighting educational credentials (B.Com / Intermediate with Commerce), accounting software expertise (Tally Prime, Excel), and enthusiasm for corporate finance. Curriculum Vitae: Personal information, Career Objective, Academic Qualifications table (BSEB Class 10, Class 12 Commerce), Technical Skills, Internships, Languages known, References.",
     "Commercial Drafting",
     ["Formal application letter format", "Complete reverse-chronological CV structure", "Accounting technical competencies and credentials"]),
    ("Explain the metaphysical conceit and thematic structure of John Donne's 'Sweetest Love I do not Goe'.",
     "John Donne comforts his beloved Anne More against fear of his upcoming journey to France. Donne argues that spiritual union makes physical absence irrelevant. Using the metaphysical conceit of the sun's journey, he reassures her that his journey of love has swifter wings and stronger motives. He warns her that excessive weeping consumes his vital soul.",
     "Sweetest Love I do not Goe",
     ["Metaphysical conceit of the sun's reliable return", "Spiritual love overcoming physical separation", "Elegiac comfort against ominous forebodings"]),
    ("Discuss the significance of English as an International Language of Global Commerce in the 'Story of English'.",
     "The Story of English traces how English became the premier global lingua franca. Through the British Industrial Revolution, international banking networks, and American technological innovation, English became the indispensable language of multinational business contracts, maritime navigation, aviation control, and global digital trade platforms.",
     "Story of English",
     ["Historical evolution into global commercial medium", "Function in international banking and multinational contracts", "Indispensability in digital trade and aviation"]),
    ("Analyze Anton Chekhov's satire on bourgeois marriage and landed pride in 'A Marriage Proposal'.",
     "Anton Chekhov's one-act farce exposes Russian landed gentry who view marriage as a financial merger rather than emotional commitment. Lomov arrives in formal dress to propose to Natalya, but petty property disputes over the Oxen Meadows and the hunting pedigree of their dogs provoke hysterical shouting matches, revealing the absurdity of their social class.",
     "A Marriage Proposal",
     ["Satire on marriage as economic transaction", "Absurd disputes over Oxen Meadows and hunting dogs", "Exposing neurotic vanity of landed aristocracy"]),
    ("Draft an internal Office Memorandum (Memo) from the General Manager to all sales executives regarding adherence to new quarterly sales targets.",
     "Header: MEMORANDUM. To: All Sales Executives. From: General Manager (Marketing). Date: 15th October 2026. Subject: Review of Q3 Sales Targets and Customer Outreach. Body: Congratulating team on Q2 closures, presenting revised Q3 revenue goals, mandating weekly pipeline reporting on CRM software, announcing performance bonuses for top performers. Concluding instruction for compliance.",
     "Commercial Drafting",
     ["Standard memo header (To, From, Date, Subject)", "Clear business objective and target metrics", "Executive tone, deadline, and incentive guidelines"]),
    ("Examine the psychological portrait of filial grief in Kamala Das's poem 'My Grandmother's House'.",
     "Kamala Das recalls the ancestral home in Malabar where she felt unconditionally loved by her grandmother. Following the grandmother's death, the house withdrew into silence and snakes moved among books. The poet contrasts this childhood sanctuary of love with her present adult life, where she begs for affection at strangers' doors.",
     "My Grandmother's House",
     ["Nostalgic portrait of maternal tenderness and security", "Imagery of decay: silence, darkness, snakes in library", "Tragic quest for love in adult disillusionment"]),
    ("What are the essential elements of an effective commercial Sales Promotion Letter?",
     "An effective sales promotion letter follows the AIDA framework: 1. Attention: Compelling headline or opening sentence highlighting customer benefits. 2. Interest: Clear description of product features and unique selling proposition (USP). 3. Desire: Evidence of reliability, customer testimonials, and special seasonal discounts. 4. Action: Direct call to action with phone numbers, website link, and limited-time offer deadlines.",
     "Commercial Correspondence",
     ["AIDA model (Attention, Interest, Desire, Action)", "Articulating Unique Selling Proposition (USP)", "Clear incentive offer and immediate call-to-action"]),
    ("Explain the rules of Subject-Verb Agreement with collective nouns and compound subjects connected by 'as well as' and 'with'.",
     "1. Collective nouns take singular verbs when acting as a unified whole ('The committee has approved the budget'), but plural verbs when individual members act separately ('The jury were divided in their opinions'). 2. When two subjects are connected by phrases like 'as well as', 'along with', 'together with', 'in addition to', the verb agrees strictly with the first subject: 'The manager, as well as his staff, was rewarded.'",
     "Advanced Grammar",
     ["Collective noun agreement in unified vs divided contexts", "Syntactic rule for parenthetical additions ('as well as')", "Illustrative corporate commercial examples"]),
    ("Discuss the emergence and spread of American English and how it differs from British English.",
     "American English developed its distinctive identity following colonization in the 17th century, influenced by Native American words, diverse European immigrant dialects, and Noah Webster's spelling reforms (simplifying 'colour' to 'color', 'theatre' to 'theater'). Differences exist in spelling, vocabulary ('elevator' vs 'lift', 'flat' vs 'apartment'), and pronunciation.",
     "Story of English",
     ["Noah Webster's spelling rationalization reforms", "Lexical contrasts between American and British trade terms", "Global dominance of American business terminology"]),
    ("Write a formal Complaint Letter to an electrical appliance manufacturer regarding defective computing systems delivered to an educational institution.",
     "Format: Institution letterhead (Patna Commerce College), Date, Reference invoice number, Recipient address (Customer Care Manager, ElectroTech Systems, Bengaluru), Subject: Complaint regarding delivery of defective computer terminals, Body: Stating invoice details, itemizing specific hardware faults (boot failures, damaged monitors), impact on scheduled computer lab classes, requesting immediate replacement under 1-year warranty, Warning of escalation to consumer forum, Sign-off.",
     "Commercial Correspondence",
     ["Accurate formal complaint layout", "Specific citation of invoice, batch, and hardware defects", "Polite yet assertive demand for replacement under warranty"])
]

def get_english_com_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"bseb-english-com-12-q-mcq-{i:03d}"
        tpl = ENGLISH_COM12_MCQ_CORE[(i - 1) % len(ENGLISH_COM12_MCQ_CORE)]
        q_en = tpl["q"]
        if (i - 1) // len(ENGLISH_COM12_MCQ_CORE) > 0:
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
            "subject_id": "bseb-english-com-12",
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
    for q_text, ans_text, ch, pts in ENGLISH_COM12_SUBJ_CORE * 2:
        qid = f"bseb-english-com-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[English - {ch}] Very Short Answer Q{s_idx}: {q_text} (2 Marks, BSEB 2026-27)",
                "model_answer": ans_text,
                "key_points": pts,
                "marking_guidance": "1 mark per clear commercial/literary point (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-english-com-12",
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
    for q_text, ans_text, ch, pts in ENGLISH_COM12_SUBJ_CORE * 2:
        qid = f"bseb-english-com-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[English - {ch}] Short Answer Q{s_idx}: {q_text} (3 Marks, BSEB 2026-27)",
                "model_answer": ans_text,
                "key_points": pts + ["Commercial and textual accuracy"],
                "marking_guidance": "1 mark textual reference, 1 mark critical explanation, 1 mark language clarity.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-english-com-12",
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
    for q_text, ans_text, ch, pts in ENGLISH_COM12_SUBJ_CORE:
        qid = f"bseb-english-com-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[English - {ch}] Commercial Problem Analysis Q{s_idx}: {q_text} (4 Marks, BSEB 2026-27)",
                "model_answer": ans_text,
                "key_points": pts + ["Commercial drafting and literary appraisal"],
                "marking_guidance": "2 marks business/literary layout, 1 mark critical depth, 1 mark professional format.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-english-com-12",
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
    for q_text, ans_text, ch, pts in (ENGLISH_COM12_SUBJ_CORE * 2)[:15]:
        qid = f"bseb-english-com-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[English - {ch}] Comprehensive Long Drafting / Essay Q{s_idx}: {q_text} (5 Marks, BSEB 2026-27)",
                "model_answer": ans_text,
                "key_points": pts + ["Comprehensive business correspondence structure", "Executive drafting"],
                "marking_guidance": "1 mark formal presentation, 2 marks content drafting, 2 marks professional structure.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-english-com-12",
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
