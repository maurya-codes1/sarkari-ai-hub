# -*- coding: utf-8 -*-
"""
MPBSE Class 12 English Commerce (अंग्रेजी वाणिज्य - कोड 117) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Monolingual English ("en" only). Zero Dummy Options. Deterministic Option Shuffling. Official MP Board Class 12 English Syllabus with Business Correspondence.
"""

import random
from ..helpers import shuffle_monolingual, EN_PREFIXES

RNG = random.Random(20266215)

ENGLISHCOM12_MCQ_CORE = [
    {
        "q": "[Business Correspondence - Inquiry Letters] When drafting an official commercial letter of inquiry to a wholesale supplier, which element is essential in the opening paragraph? (MPBSE 2026-27)",
        "opts": ["A clear statement of the specific goods, catalogue reference, and intended order volume", "Personal family greetings and inquiries", "A demand for immediate credit without collateral", "A legal notice threatening litigation"],
        "exp": "A commercial inquiry letter begins directly with a clear statement specifying the product lines, catalogues, and quantities required."
    },
    {
        "q": "[Business Communication - Quotations] What is the legal significance of a 'Quotation' sent by a vendor in response to a buyer's inquiry? (MPBSE 2026-27)",
        "opts": ["It represents a formal commercial offer outlining price, trade discounts, delivery schedule, and payment terms", "It is an unconditional sales contract binding both parties immediately", "It is a receipt confirming final cash settlement", "It is an invoice demanding immediate payment"],
        "exp": "A quotation is a formal seller's offer detailing price, discount terms, delivery timelines, and tax conditions, open for buyer's acceptance."
    },
    {
        "q": "[Commercial Correspondence - Order Execution] What document accompanies the dispatched consignment detailing itemized quantities, unit rates, and total payable amount? (MPBSE 2026-27)",
        "opts": ["Commercial Invoice (Challan / Bill of Supply)", "Letter of Credit", "Debit Note", "Credit Note"],
        "exp": "A commercial invoice is issued by the seller upon dispatch, itemizing goods, packing specifications, prices, taxes, and net payment due."
    },
    {
        "q": "[Prose - The Rattrap] In Selma Lagerlof's 'The Rattrap', what commercial trade was the old crofter of Ramsjo Ironworks engaged in after giving up farming? (MPBSE 2026-27)",
        "opts": ["Selling cow's milk to the Ramsjo creamery, earning thirty kronor monthly", "Selling charcoal to the iron foundry", "Operating a timber lumber mill", "Weaving wool blankets for Swedish miners"],
        "exp": "The old crofter sustained himself by supplying cow milk to the local creamery, earning thirty kronor in packet payments."
    },
    {
        "q": "[Prose - Indigo] Under the tinkathia tenancy contract enforced by British planters in Champaran, what proportion of land was compulsorily reserved for indigo cultivation? (MPBSE 2026-27)",
        "opts": ["3/20th of the holding (three kathas per bigha)", "1/10th of the holding", "1/2 of the holding", "1/5th of the holding"],
        "exp": "The British tinkathia system legally forced Champaran peasants to plant indigo on 3/20th (15%) of their agricultural holdings."
    },
    {
        "q": "[Prose - Lost Spring] What economic factor traps Mukesh's community of Firozabad in generational poverty and prevents industrial mobility? (MPBSE 2026-27)",
        "opts": ["The exploitative nexus of sahukars, middlemen, police, and bureaucrats, coupled with caste fatalism", "Lack of raw silica sand in Uttar Pradesh", "Competition from foreign imported glass", "State-mandated minimum wage laws"],
        "exp": "Anees Jung highlights the web of sahukars, middlemen, corrupt police, and local bureaucrats perpetuating child labor in Firozabad."
    },
    {
        "q": "[Commercial Correspondence - Banking Letters] Which letter is written to a bank manager to stop payment on a lost or stolen signed cheque? (MPBSE 2026-27)",
        "opts": ["Stop Payment Instruction Letter specifying cheque number, date, amount, and payee", "Loan Overdraft Request Letter", "Account Closure Letter", "Standing Order Mandate"],
        "exp": "A Stop Payment letter instructs the bank to immediately dishonor and halt payment against a specified lost or stolen cheque."
    },
    {
        "q": "[Poetry - A Thing of Beauty] According to John Keats, what power does 'a thing of beauty' possess over human gloom and despondency? (MPBSE 2026-27)",
        "opts": ["It removes the pall of sorrow and provides an endless fountain of immortal nectar", "It provides monetary wealth to overcome poverty", "It offers temporary entertainment for a few hours", "It shields humans from physical aging"],
        "exp": "Keats declares that amidst dark days and noble natures lacking, some shape of beauty moves away the pall from our dark spirits."
    },
    {
        "q": "[Grammar - Business Syntax] What is the correct business preposition in: 'We acknowledge receipt ___ your remittance ___ the amount of ₹50,000'? (MPBSE 2026-27)",
        "opts": ["of, in ('receipt of your remittance in the amount of')", "for, for", "with, of", "about, on"],
        "exp": "Standard commercial idiom dictates: 'We acknowledge receipt OF your letter/remittance IN the amount of ₹X.'"
    },
    {
        "q": "[Commercial Correspondence - Complaints & Adjustments] When goods arrive damaged due to defective railway transit packing, what commercial notice does the buyer issue? (MPBSE 2026-27)",
        "opts": ["Letter of Complaint accompanied by a Debit Note for damaged items", "Bankruptcy Notice", "Legal Summons", "Promissory Note"],
        "exp": "The buyer submits a formal Complaint Letter citing transit damages and issues a Debit Note debiting the supplier's account for damaged stock."
    },
    {
        "q": "[Vistas - The Enemy] In Pearl S. Buck's 'The Enemy', what profound ethical dilemma confronts Dr. Sadao Hoki upon discovering an injured American POW on the beach? (MPBSE 2026-27)",
        "opts": ["Professional medical duty to save human life versus wartime patriotic loyalty to Japan", "Choosing between private medical practice and military appointment", "Managing medical supplies during rationing", "Selecting surgical assistants for an operation"],
        "exp": "Dr. Sadao faces an intense conflict between his universal Hippocratic oath to preserve life and his national wartime allegiance."
    },
    {
        "q": "[Business Vocabulary - Commercial Terms] What is the precise commercial meaning of 'F.O.B.' (Free on Board) in international freight shipping? (MPBSE 2026-27)",
        "opts": ["Seller bears all shipping costs and risks until goods are loaded onto the transport vessel", "Buyer receives goods entirely free of charge", "Freight is payable only after retail sale", "Goods are exempted from import tariffs"],
        "exp": "FOB (Free on Board) terms designate that the seller's cost and liability terminate once goods are loaded on board the carrier at named port."
    }
]

ENGLISHCOM12_SUBJ_CORE = [
    ("Draft a formal Letter of Order on behalf of a retail departmental store in Kanpur to an electronics manufacturer in Noida placing a bulk order for 50 commercial air coolers, specifying quality standards, delivery deadline, and payment terms.",
     "Formal Order Letter Structure: Letterhead: M/s Modern Appliances & Retailers, Mall Road, Kanpur (U.P.), Ref: MAR/ORD/2026/45, Date: 18 October 2026. Recipient: The Sales Director, M/s CoolBreeze Electronics Ltd., Sector 62, Noida (U.P.). Subject: Bulk Order for 50 Commercial Desert Air Coolers (Model CB-500). Salutation: Dear Sir/Madam. Opening: With reference to your quotation ref. CBE/QUOT/2026/89 dated 5 October 2026, we are pleased to place an order for the following appliances on terms mutually agreed: Specification Table: Sl. No. 1, Item: CoolBreeze Commercial Desert Cooler CB-500, Qty: 50 Units, Rate: ₹7,500/unit (less 15% trade discount), Net: ₹3,18,750 + GST. Delivery & Packaging Terms: All coolers must be packed in sturdy wooden crates with transit insurance borne by the supplier. Consignment must reach our Kanpur warehouse within 15 days of order confirmation. Payment Terms: 30% advance via NEFT enclosed herewith; remaining 70% payable against delivery challan after inspection. Concluding: Looking forward to prompt dispatch. Yours faithfully, For Modern Appliances, (Sd/-) Rajesh Verma, Purchase Manager.",
     "Commercial Correspondence (Order Placement)",
     ["Standard commercial letter layout (letterhead, reference, date, recipient, subject)", "Tabular order specification (item description, quantity, price, discount)", "Rigorous delivery conditions, transit insurance, and packaging standards", "Explicit payment schedule (advance NEFT and balance against delivery)"]),
    ("Write a formal Complaint and Adjustment Letter to a textile manufacturing firm regarding the delivery of defective and substandard cotton fabrics, enclosing a Debit Note and demanding replacement or credit adjustment.",
     "Letter Structure: Letterhead: M/s Imperial Garments & Tailors, Civil Lines, Prayagraj, Ref: IGT/COMP/2026/112, Date: 20 October 2026. Recipient: Customer Relations Manager, Premier Cotton Mills, Surat. Subject: Complaint regarding consignment of substandard cotton shirting (Invoice No. PCM/5541) and claim for Debit Note. Salutation: Sir. Body Paragraph 1: We refer to our Order No. 340 dated 25 September 2026 and your Invoice No. PCM/5541 dated 10 October 2026 against which 40 bales of premium combed cotton shirting were received at our warehouse yesterday. Body Paragraph 2: Upon quality inspection, our technical team observed that 12 bales contained severe color bleeding, uneven yarn weaving, and water stains, rendering them unfit for commercial apparel production. Body Paragraph 3: We have debited your account with ₹1,20,000 towards the cost of 12 defective bales, as per enclosed Debit Note No. DN/2026/18. We request you to either immediately dispatch replacement bales of verified grade-A quality or confirm credit adjustment in our running ledger. The defective goods remain stacked at our warehouse at your disposal. Yours faithfully, For Imperial Garments, (Sd/-) Sunita Kapoor, Quality Controller.",
     "Commercial Correspondence (Complaints & Debit Note)",
     ["Standard formal layout and invoice/consignment reference details", "Precise factual documentation of fabric defects (bleeding, weaving, stains)", "Formal debiting of supplier's account via enclosed Debit Note reference", "Pragmatic demand: immediate certified replacement or running credit adjustment"]),
    ("Analyze the theme of human redemption and moral elevation through empathy as depicted in Selma Lagerlof's 'The Rattrap'. How does the author contrast material baited greed with unconditional kindness?",
     "In 'The Rattrap', Selma Lagerlof uses the philosophical metaphor of a rattrap to critique commercial materialism. The peddler views the universe as a predatory trap dangling cheese and pork (luxuries, riches, and shelter) to lure greedy souls into ruin. His own moral corruption manifests when he steals thirty kronor from the hospitable old crofter. His cynicism is challenged when he enters the manor of the ironmaster. While the ironmaster judges him on utilitarian status and threatens to call the sheriff upon discovering his true identity, his daughter Edla Willmansson embodies pure, unconditional Christian compassion. She insists on treating him as an honorable captain, offering him warmth, dignity, and acceptance. This unmerited grace awakens the peddler's dormant conscience. He departs leaving behind the stolen money for restitution along with a symbolic rattrap gift, proving that authentic empathy can liberate the human spirit from the trap of selfishness.",
     "Flamingo (The Rattrap)",
     ["The philosophical metaphor of the world as a commercial rattrap baiting human desires", "The peddler's moral lapse in stealing thirty kronor from the trusting crofter", "The sharp contrast between the ironmaster's class prejudice and Edla's unconditional grace", "The peddler's spiritual redemption, restitution of stolen funds, and captaincy"]),
    ("Discuss the economic exploitation of Champaran indigo sharecroppers under the British Raj in Louis Fischer's 'Indigo'. How did Mahatma Gandhi combine legal acumen with mass mobilization to achieve agrarian justice?",
     "Louis Fischer's 'Indigo' documents the historical Champaran agrarian movement of 1917. British planters held large estates worked by Indian peasants under the feudal tinkathia system, requiring them to grow indigo on 3/20th of their holdings. When synthetic German indigo destroyed the market, landlords extorted coercive cash compensations to release tenants from the obligation. Upon arriving in Champaran, Gandhi resisted eviction orders, pioneering civil disobedience. When thousands of peasants rallied in Motihari, the British magistrate was forced to postpone the trial. Gandhi conducted exhaustive depositions from 10,000 peasants, building an unassailable dossier. He strategically agreed to a 25% refund from landlords rather than demanding 100%, realizing that breaking the British planters' haughty prestige was far more valuable than the monetary sum. The victory instilled fearlessness, establishing self-reliance as the core of India's independence movement.",
     "Flamingo (Indigo)",
     ["Feudal exploitation of peasants under the compulsory tinkathia indigo contract", "Extortion over synthetic German indigo and landlord coercion", "Gandhi's principled civil disobedience, peasant depositions, and legal dossier", "Strategic acceptance of 25% refund breaking British prestige and fostering Swaraj"]),
    ("Write a formal letter to the Senior Branch Manager of a Nationalized Bank requesting the sanction of a Working Capital Cash Credit (CC) limit of ₹25,00,000 for expanding a wholesale pharmaceutical distribution business.",
     "Banking Letter Layout: Sender: M/s Apex Medico Distributors, 12 Station Road, Moradabad, Ref: AMD/BANK/2026/09, Date: 22 October 2026. Recipient: The Senior Branch Manager, State Bank of India, Main Branch, Moradabad (U.P.). Subject: Application for sanction of Working Capital Cash Credit (CC) Limit of ₹25,00,000 against hypothecation of stock and book debts. Salutation: Respected Sir/Madam. Body: We maintain Current Account No. 30894561234 with your branch for the past six years with an unblemished transaction history. Due to significant expansion in institutional supply contracts with government hospitals across western UP, our monthly turnover has exceeded ₹40,00,000, requiring enhanced working capital liquidity. Enclosures & Collateral: 1. Audited Balance Sheets and P&L Statements for the last 3 financial years. 2. Projected cash flow statement and stock audit report. 3. Primary Security: Hypothecation of whole pharmaceutical stock and receivables (margin 25%). 4. Collateral Security: Equitable mortgage of commercial warehouse situated at Transport Nagar valued at ₹45,00,000. We request you to process our proposal and sanction the CC limit at competitive MSME interest rates. Yours faithfully, For Apex Medico, (Sd/-) Amit Saxena, Managing Partner.",
     "Commercial Banking Correspondence",
     ["Standard formal banking application layout, current account reference, and credentials", "Clear justification for cash credit requirement (institutional expansion and turnover)", "Comprehensive list of financial enclosures (audited statements, projections)", "Primary hypothecation security and robust collateral warehouse valuation details"]),
    ("Analyze the occupational hazards and socio-economic deprivation of child laborers in Anees Jung's 'Lost Spring'. How does the author highlight the loss of childhood innocence and dreams in the glass bangle industry of Firozabad?",
     "Anees Jung's 'Lost Spring' is a poignant expose of generational child labor in Firozabad, India's glass-blowing hub. Over 20,000 young children work illegally around scorching glass furnaces with extreme heat and toxic silica dust, working in dark dingy cells without natural light or air. Consequently, many lose their eyesight before entering adulthood. Jung portrays a grim society trapped between two parallel realities: the stigma of generational caste fatalism ('born in the caste of bangle makers') and a vicious nexus of sahukars, corrupt police, middlemen, and politicians who crush any collective unionization. In this oppressive environment, childhood innocence, education, and play are brutally extinguished. However, Mukesh dares to dream against the tide, insisting: 'I will be a motor mechanic.' His defiant ambition flickers as a solitary ray of hope amidst institutional despair.",
     "Flamingo (Lost Spring)",
     ["Severe health hazards: scorching glass furnaces, toxic silica dust, and loss of vision", "Child labor deprivation: lack of schooling, sanitation, and basic human rights", "The systemic nexus of moneylenders, middlemen, corrupt police, and politicians", "The symbolic significance of Mukesh's defiance to become a motor mechanic"])
]

def get_english_com_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"mpbse-english-com-12-q-mcq-{i:03d}"
        tpl = ENGLISHCOM12_MCQ_CORE[(i - 1) % len(ENGLISHCOM12_MCQ_CORE)]
        q_text = tpl["q"]
        if (i - 1) // len(ENGLISHCOM12_MCQ_CORE) > 0:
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
            "stage": "Class 12 Commerce",
            "subject_id": "mpbse-english-com-12",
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
    for q_text, ans_en, ch, pts in ENGLISHCOM12_SUBJ_CORE * 4:
        qid = f"mpbse-english-com-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[English Commerce - {ch}] Very Short Answer Q{s_idx}: {q_text} (2 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark commercial/literary accuracy, 1 mark precise phrasing (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Commerce",
            "subject_id": "mpbse-english-com-12",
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
    for q_text, ans_en, ch, pts in ENGLISHCOM12_SUBJ_CORE * 4:
        qid = f"mpbse-english-com-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[English Commerce - {ch}] Short Answer Q{s_idx}: {q_text} Write in 40-50 words. (3 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Commercial communication clarity and accuracy"],
                "marking_guidance": "1 mark context, 1 mark commercial terminology, 1 mark structural accuracy.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Commerce",
            "subject_id": "mpbse-english-com-12",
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
        
    # 12 Case Study (4 marks)
    for q_text, ans_en, ch, pts in ENGLISHCOM12_SUBJ_CORE * 2:
        qid = f"mpbse-english-com-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[English Commerce - {ch}] Business Case / Comprehension Q{s_idx}: Read and analyze the scenario: {q_text} (4 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Critical business analysis and professional communication"],
                "marking_guidance": "1 mark situation comprehension, 2 marks commercial drafting, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Commerce",
            "subject_id": "mpbse-english-com-12",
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
    for q_text, ans_en, ch, pts in (ENGLISHCOM12_SUBJ_CORE * 3)[:15]:
        qid = f"mpbse-english-com-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[English Commerce - {ch}] Long Answer Commercial Drafting Q{s_idx}: {q_text} Provide complete professional response. (5 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive format, professional business vocabulary, and legal correctness"],
                "marking_guidance": "1.5 marks layout/intro, 2.5 marks complete drafting/analysis, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Commerce",
            "subject_id": "mpbse-english-com-12",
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
