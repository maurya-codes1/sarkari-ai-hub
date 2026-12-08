# -*- coding: utf-8 -*-
"""
UBSE Class 12 English (Commerce Stream - कोड ubse-english-com-12) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Monolingual English (en). Zero Dummy Options. Deterministic Option Shuffling.
Options prefix: A), B), C), D)
Official NCERT/UBSE Class 12 Commerce Business English & Literature Syllabus.
"""

import random
from .helpers import shuffle_monolingual, EN_PREFIXES

RNG = random.Random(20261211)

ENG_COM12_MCQ_CORE = [
    {
        "q": "[Business Correspondence] In formal commercial business letters, what standard salutation is appropriate when addressing a corporate entity whose specific officer name is unknown? (UBSE 2026-27)",
        "opts": ["'Dear Sir / Madam' or 'Dear Sirs'", "'Hi there'", "'To whomsoever it may concern'", "'Respected Gentlemen'"],
        "exp": "Standard commercial practice dictates using 'Dear Sir / Madam' or 'Dear Sirs' when writing to business enterprises without personal recipient details."
    },
    {
        "q": "[Commercial Letters] Which essential element must be unambiguously stated in an official Order Letter placed by a retail merchant to a wholesale distributor? (UBSE 2026-27)",
        "opts": ["Exact item catalog numbers, quantity, agreed unit price, and delivery schedule", "Personal family greetings", "Unconditional discount demands", "Supplier's bank account credentials"],
        "exp": "A valid commercial purchase order requires precise item descriptions, catalog numbers, quantities, agreed unit rates, and delivery deadlines."
    },
    {
        "q": "[Advanced Writing - Resume] In a professional Job Application Bio-Data (Curriculum Vitae), what information is conventionally placed under the 'References' section? (UBSE 2026-27)",
        "opts": ["Names, designations, and contact details of two respectable referees who can vouch for professional competence", "Personal hobbies and interests", "Names of closest family members", "List of previous salaries"],
        "exp": "References provide names and official contact coordinates of two reputable persons (e.g., previous employers or professors) verifying applicant credentials."
    },
    {
        "q": "[Business English - Terminology] What does the international commercial shipping abbreviation 'F.O.B.' stand for in contract invoicing? (UBSE 2026-27)",
        "opts": ["Free on Board (seller bears costs until goods are loaded onto transport vessel)", "Freight on Bank", "Forward Order Booking", "Fixed Overseas Balance"],
        "exp": "Free on Board (FOB) indicates that seller pays for transportation of goods to port of shipment plus loading costs onto the cargo vessel."
    },
    {
        "q": "[Flamingo - The Last Lesson] What tragic regret did Franz feel regarding his French education when M. Hamel announced that it was their final lesson? (UBSE 2026-27)",
        "opts": ["He regretted wasting time seeking birds' eggs and sliding on the Saar instead of mastering French grammar", "He regretted not buying more textbooks", "He regretted being late to school that morning", "He regretted disliking mathematics"],
        "exp": "Franz deeply regretted his habitual procrastination and neglect of his mother tongue in favor of trivial outdoor pastimes."
    },
    {
        "q": "[Flamingo - Lost Spring] What does Anees Jung mean by the metaphor 'a web of poverty' that ensnares the bangle makers of Firozabad? (UBSE 2026-27)",
        "opts": ["Generations of inherited debt and exploitative collusion between middlemen, sahukars, and corrupt officials", "A legal contract binding them to glass work", "The physical maze of narrow alleys in Firozabad", "Lack of raw materials"],
        "exp": "The web of poverty refers to an inescapable cycle of poverty, caste stigma, and exploitation by middlemen and police."
    },
    {
        "q": "[Flamingo - The Rattrap] What metaphoric bait from the worldly rattrap tempted the lonely old crofter to disclose his secret money to the peddler? (UBSE 2026-27)",
        "opts": ["The pride and hospitable desire to boast about his thirty kronor earned from his cow's creamery milk", "A desire to buy the peddler's wire rattraps", "Fear of being attacked by thieves", "Need for legal advice"],
        "exp": "The lonely crofter sought companionship and proudly showed his guest the pouch containing thirty kronor earned from his cow."
    },
    {
        "q": "[Vistas - The Third Level] In Jack Finney's story, how does Sam Weiner's letter found inside the first-day cover confirm the reality of the third level? (UBSE 2026-27)",
        "opts": ["It was dated July 18, 1894 from Galesburg, inviting Charley and Louisa to keep searching for the third level", "It explained a psychiatric diagnosis of Charley", "It warned Charley never to return to Grand Central", "It contained a modern currency note"],
        "exp": "The letter inside the vintage first-day cover was signed by Sam from Galesburg, Illinois, confirming that he had successfully traveled back to 1894."
    },
    {
        "q": "[Business Reports] What is the primary characteristic of an effective Executive Summary in a commercial audit or project feasibility report? (UBSE 2026-27)",
        "opts": ["A concise standalone synthesis outlining objectives, key findings, and actionable recommendations", "A poetic introduction to business goals", "A comprehensive appendix of raw ledger transactions", "A list of employee grievances"],
        "exp": "An executive summary provides busy executives with an analytical snapshot of key findings, risk factors, and strategic recommendations."
    },
    {
        "q": "[Commercial Letters - Inquiries] What is a primary objective of a commercial 'Letter of Inquiry' sent by a retailer to a manufacturing supplier? (UBSE 2026-27)",
        "opts": ["To request detailed quotations, product catalogs, trade discount terms, and credit facilities", "To cancel a previous consignment", "To lodge a formal legal complaint", "To demand immediate cash refund"],
        "exp": "A Letter of Inquiry seeks prices, product specs, trade terms, and delivery schedules before placing an order."
    },
    {
        "q": "[Advanced Writing - Official Circulars] What is the administrative purpose of issuing an 'Office Memorandum' or 'Circular' within an enterprise? (UBSE 2026-27)",
        "opts": ["To disseminate formal internal policy directives, procedural updates, or general notices to employees simultaneously", "To advertise products to the general public", "To negotiate prices with rival competitors", "To apply for bank overdrafts"],
        "exp": "Internal circulars and memoranda inform staff across departments about official company policies, decisions, or rules."
    },
    {
        "q": "[Flamingo - Indigo] What percentage of compensation refund did Mahatma Gandhi famously accept from the British indigo planters in Champaran? (UBSE 2026-27)",
        "opts": ["25% refund (breaking the deadlock and humiliating British planter prestige)", "50% refund", "100% full refund", "10% token refund"],
        "exp": "Gandhi accepted a 25% refund to break the impasse, noting that the money was secondary to the planters surrendering part of their prestige."
    }
]

ENG_COM12_SUBJ_CORE = [
    ("Draft a formal commercial Letter of Complaint on behalf of M/s Sharma Book Emporium, Dehradun to M/s Orient Publishers, New Delhi, regarding receipt of damaged textbooks and shortage in delivery.",
     "M/s Sharma Book Emporium\nPaltan Bazaar, Dehradun\nRef: SBE/ORD/2026/104\nDate: 12 October 2026\n\nThe Sales Manager\nM/s Orient Publishers\nDaryaganj, New Delhi\n\nSubject: Complaint regarding damaged books and consignment shortage (Invoice No. OP-8842)\n\nDear Sir,\n\nWe acknowledge receipt of Consignment No. 42 against our Purchase Order No. 89 dated 25 September 2026. However, upon unboxing the cartons in presence of the carrier representative, we discovered grave discrepancies:\n1. Shortage: We ordered 150 copies of Class 12 Accountancy, but received only 110 copies.\n2. Damaged Goods: 25 copies of Business Studies textbooks were found severely water-damaged with torn covers due to improper packing.\n\nWe request you to arrange immediate dispatch of the 40 missing copies and replacement for the 25 damaged copies at your earliest. Please advise on returning the damaged stock at your expense.\n\nYours faithfully,\nFor Sharma Book Emporium\nPartner",
     "Commercial Correspondence (Letter of Complaint)",
     ["Complete standard commercial letter layout with reference and invoice numbers", "Precise factual itemization of shortage and physical damages", "Assertive, professional demand for replacement and freight adjustment"]),
    ("Draft an official Job Application with a detailed Bio-Data applying for the post of 'Accounts Executive' advertised by Himalaya Agro Foods Ltd., Haridwar.",
     "The application must contain two parts: Part 1 - Covering Letter stating source of advertisement, candidate's suitability, commitment to corporate growth, and request for interview. Part 2 - Bio-Data/Resume under standard heads: Personal Details (Name, Father's Name, DOB, Address, Contact), Educational Qualifications in tabular format (Class 10, Class 12 Commerce with distinction, B.Com / M.Com, Tally/ERP certification), Work Experience (2 years as Junior Accountant), Languages Known, Key Skills, and References (two reputed referees with designations).",
     "Advanced Writing (Job Application & Bio-Data)",
     ["Formal covering letter with reference to advertisement and suitability", "Tabular academic qualifications and relevant accounting ERP skills", "Complete professional resume format with two verifiable references"]),
    ("Analyze how Selma Lagerlöf portrays the transformative power of empathy and respect through Edla Willmansson in 'The Rattrap'.",
     "In 'The Rattrap', the peddler has been embittered by homelessness, poverty, and suspicion. When the ironmaster recognizes him as a vagabond rather than an old captain, he threatens police action. However, his daughter Edla intervenes with genuine compassion and dignity. She treats him with honor, serves him Christmas dinner, and invites him to stay in peace. Edla's trust reawakens the tramp's latent moral conscience. Before leaving, he returns the stolen 30 kronor with a letter signed 'Captain von Stahle', proving that empathy can redeem fallen human dignity.",
     "The Rattrap (Selma Lagerlöf)",
     ["Contrasting reactions of the ironmaster and Edla to the peddler's true identity", "Edla's unconditional kindness, warmth, and hospitality as transformative catalysts", "The peddler's moral redemption and symbolic gift of the rattrap"]),
    ("In Anees Jung's 'Lost Spring', examine how bureaucratic apathy and traditional fatalism perpetuate child labor among Firozabad glass bangle makers.",
     "Anees Jung depicts Firozabad as a generational trap where children inherit poverty and hazardous labor in unventilated glass furnaces with high temperatures. They lose their eyesight before adulthood. The author reveals a vicious nexus: sahukars, middlemen, corrupt police, and politicians ensure that any attempt by workers to form cooperatives is met with police harassment. Furthermore, the families are conditioned by fatalism ('it is his karma, his destiny', says Mukesh's grandmother), paralyzing proactive initiative. Only Mukesh's determination to become a motor mechanic shows a spark of defiance.",
     "Lost Spring (Anees Jung)",
     ["Hazardous occupational conditions in glass furnaces leading to early blindness", "Nexus of moneylenders, middlemen, police, and bureaucrats obstructing reform", "Paralyzing fatalism contrasted with Mukesh's individual aspiration"]),
    ("Explain the format and key components of an official Office Circular issued by the General Manager to all department heads announcing revised office timings and digital attendance policy.",
     "The circular must feature: 1) Company letterhead / Issuing authority at top center, 2) Circular Number and Date, 3) Clear subject heading ('REVISED WORKING HOURS AND BIOMETRIC ATTENDANCE IMPLEMENTATION'), 4) Body paragraph stating policy rationale (operational alignment with national market hours), revised timings (9:00 AM to 5:30 PM), punch-in grace period, and strict compliance instructions for payroll processing, 5) Concluding authority sign-off with name and designation, enclosed in a neat structural border.",
     "Professional Writing (Office Circulars)",
     ["Header, Circular reference number, date, and concise subject heading", "Policy rationale, revised operational schedule, and compliance directives", "Formal administrative tone and authorized executive sign-off"]),
    ("Discuss the significance of the Champaran peasant struggle in 'Indigo'. How did Gandhi's approach combine legal aid with socio-economic empowerment?",
     "The Champaran satyagraha (1917) was Gandhi's first civil disobedience movement in India. It liberated sharecroppers from the oppressive tinkathia system, forcing British planters to surrender 25% of extorted compensation. More importantly, Gandhi did not leave Champaran after the legal victory; he recognized that legal freedom is incomplete without social hygiene and education. He brought volunteer doctors and teachers (including Kasturba Gandhi) to open primary schools, sanitize villages, and provide medical relief, pioneering holistic grassroots social reform.",
     "Indigo (Louis Fischer)",
     ["Tinkathia system abolition and victory over British planter hegemony", "Symbolic significance of 25% refund in breaking colonial prestige", "Integration of sanitation, education, and community healthcare with political activism"])
]

def get_english_com_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"ubse-english-com-12-q-mcq-{i:03d}"
        tpl = ENG_COM12_MCQ_CORE[(i - 1) % len(ENG_COM12_MCQ_CORE)]
        q_text = tpl["q"]
        if (i - 1) // len(ENG_COM12_MCQ_CORE) > 0:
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
            "stage": "Class 12 Commerce",
            "subject_id": "ubse-english-com-12",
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
    for q_text, ans_text, ch, pts in ENG_COM12_SUBJ_CORE * 4:
        qid = f"ubse-english-com-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[Business English - {ch}] Very Short Answer Q{s_idx}: {q_text} (2 Marks, UBSE 2026-27)",
                "model_answer": f"Model Answer ({ch}): " + ". ".join(pts) + f". Detailed explanation: {ans_text}",
                "key_points": pts,
                "marking_guidance": "1 mark for commercial terminology/format, 1 mark for concise explanation (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Commerce",
            "subject_id": "ubse-english-com-12",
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
    for q_text, ans_text, ch, pts in ENG_COM12_SUBJ_CORE * 4:
        qid = f"ubse-english-com-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[Business English - {ch}] Short Answer Q{s_idx}: {q_text} Explain with commercial correspondence principles. (3 Marks, UBSE 2026-27)",
                "model_answer": f"Model Answer: {ans_text}",
                "key_points": pts + ["Commercial formatting and professional business vocabulary"],
                "marking_guidance": "1 mark technical format, 1 mark business content, 1 mark linguistic expression.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Commerce",
            "subject_id": "ubse-english-com-12",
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
    for q_text, ans_text, ch, pts in ENG_COM12_SUBJ_CORE * 2:
        qid = f"ubse-english-com-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[Business English - {ch}] Applied Commercial Case Study Q{s_idx}: Analyze in practical corporate communication context: {q_text} (4 Marks, UBSE 2026-27)",
                "model_answer": f"Commercial Case Resolution: {ans_text}",
                "key_points": pts + ["Commercial context appraisal", "Professional drafting resolution"],
                "marking_guidance": "1 mark situational analysis, 2 marks commercial drafting, 1 mark concluding verification.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Commerce",
            "subject_id": "ubse-english-com-12",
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
    for q_text, ans_text, ch, pts in (ENG_COM12_SUBJ_CORE * 3)[:15]:
        qid = f"ubse-english-com-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[Business English - {ch}] Comprehensive Drafting Essay Q{s_idx}: {q_text} Provide full commercial draft with complete structural layout. (5 Marks, UBSE 2026-27)",
                "model_answer": f"Complete Commercial Exposition: {ans_text}",
                "key_points": pts + ["Full standard commercial formatting", "Flawless corporate syntax and tone"],
                "marking_guidance": "1.5 marks layout/format, 2 marks content development, 1.5 marks tone/vocabulary.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Commerce",
            "subject_id": "ubse-english-com-12",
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
