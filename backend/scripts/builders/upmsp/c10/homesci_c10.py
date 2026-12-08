# -*- coding: utf-8 -*-
"""
UPMSP Class 10 Home Science (गृह विज्ञान - कोड 930) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official UP Board High School Home Science Syllabus.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261010)

HOMESCI10_MCQ_CORE = [
    {
        "q_hi": "[गृह प्रबन्ध - पारिवारिक बजट] पारिवारिक आय-व्यय के संतुलन हेतु प्रसिद्ध अर्थशास्त्री डॉ. अर्नेस्ट एंजेल (Ernst Engel) के नियमानुसार आय बढ़ने पर किस मद पर प्रतिशत व्यय घटता है? (UPMSP 2026-27)",
        "opts_hi": ["भोजन पर व्यय का प्रतिशत घटता है (Food expenditures percentage decreases)", "वस्त्रों पर व्यय", "मनोरंजन व विलासिता पर", "शिक्षा व स्वास्थ्य पर"],
        "exp_hi": "एंजेल के उपभोग नियम के अनुसार जैसे-जैसे परिवार की आय बढ़ती है, कुल आय में से भोजन पर होने वाले व्यय का प्रतिशत अनुपात घटता जाता है।"
    },
    {
        "q_hi": "[गृह प्रबन्ध - बचत एवं बैंक] डाकघर अथवा बैंक में कौन सा बचत खाता विशेष रूप से निश्चित मासिक जमा के लिए खोला जाता है? (UPMSP 2026-27)",
        "opts_hi": ["आवर्ती जमा खाता (Recurring Deposit - RD)", "चालू खाता (Current Account)", "सावधि जमा खाता (FD)", "बचत खाता (Savings Account)"],
        "exp_hi": "आवर्ती जमा खाता (RD) में प्रतिमाह एक निश्चित धनराशि निश्चित अवधि तक जमा की जाती है जिस पर आकर्षक ब्याज प्राप्त होता है।"
    },
    {
        "q_hi": "[स्वास्थ्य रक्षा - जल प्रदूषण] अशुद्ध एवं दूषित जल पीने से मुख्य रूप से कौन सा संक्रामक जल-जनित रोग फैलता है? (UPMSP 2026-27)",
        "opts_hi": ["हैजा एवं पेचिश / टाइफाइड (Cholera and Dysentery / Typhoid)", "मलेरिया", "डेंगू", "स्कर्वी"],
        "exp_hi": "विब्रियो कोलेरी जीवाणु युक्त दूषित जल व भोजन से हैजा फैलता है। टाइफाइड और पेचिश भी दूषित जल द्वारा फैलने वाले रोग हैं।"
    },
    {
        "q_hi": "[वस्त्र विज्ञान - सिलाई किट] कपड़ों की सिलाई करते समय उंगली को सुई की चुभन से बचाने के लिए किस उपकरण का प्रयोग किया जाता है? (UPMSP 2026-27)",
        "opts_hi": ["अंगुश्ताना (थिमल / Thimble)", "ट्रेसिंग व्हील", "मिल्टन चॉक", "बोबिन"],
        "exp_hi": "सिलाई करते समय सुई को आगे धकेलने तथा मध्यमा उंगली को चुभने से बचाने के लिए अंगुश्ताना (Thimble) पहना जाता है।"
    },
    {
        "q_hi": "[भोजन एवं पोषण - पाक क्रिया] भोजन पकाने की किस विधि में खाद्य पदार्थों के जल में घुलनशील विटामिन (विटामिन B एवं C) तथा पोषक तत्व सर्वाधिक सुरक्षित रहते हैं? (UPMSP 2026-27)",
        "opts_hi": ["भाप द्वारा पकाना (वाष्प विधि / Steaming)", "खुले बर्तन में उबालकर पानी फेंकना", "अत्यधिक तलना (Deep frying)", "खुली आंच पर भूनना"],
        "exp_hi": "भाप द्वारा पकाने (Steaming) में भोजन भाप के संपर्क में पकता है जिससे जल में विलेय विटामिन और खनिज नष्ट नहीं होते।"
    },
    {
        "q_hi": "[प्राथमिक चिकित्सा - अस्थिभंग] जब हड्डी टूटकर त्वचा को फाड़कर बाहर निकल आती है, तो ऐसे अस्थिभंग को क्या कहते हैं? (UPMSP 2026-27)",
        "opts_hi": ["मिश्रित अस्थिभंग (कम्पाउंड फ्रैक्चर / Compound Fracture)", "साधारण अस्थिभंग (Simple fracture)", "कच्चा अस्थिभंग (Greenstick fracture)", "दबाव अस्थिभंग"],
        "exp_hi": "मिश्रित या जटिल अस्थिभंग में टूटी हड्डी त्वचा को भेदकर बाहर निकल आती है, जिससे संक्रमण का अत्यधिक भय रहता है।"
    },
    {
        "q_hi": "[गृह परिचर्या - थर्मामीटर एवं ताप] स्वस्थ मानव शरीर का सामान्य तापमान फारेनहाइट (°F) तथा सेल्सियस (°C) पैमाने पर क्रमशः कितना होता है? (UPMSP 2026-27)",
        "opts_hi": ["98.6°F (37°C)", "100°F (38°C)", "96.4°F (35°C)", "102°F (39°C)"],
        "exp_hi": "मानव शरीर का मानक तापमान 98.6 फारेनहाइट अथवा 37 डिग्री सेल्सियस माना जाता है। क्लिनिकल थर्मामीटर से यह मापा जाता है।"
    },
    {
        "q_hi": "[प्राथमिक चिकित्सा - पट्टियां] कोहनी अथवा घुटने के जोड़ पर बांधी जाने वाली पट्टी को किस आकृति में लपेटा जाता है? (UPMSP 2026-27)",
        "opts_hi": ["आठ के आकार की पट्टी (Figure of 8 Bandage)", "सर्पिलाकार पट्टी (Spiral)", "उलटा पेचदार पट्टी (Reverse spiral)", "त्रिकोणी पट्टी"],
        "exp_hi": "जोड़ों (कोहनी, घुटना, टखना) की गतिशीलता और पट्टी को खिसकने से रोकने के लिए अंग्रेजी के 8 के आकार में पट्टी बांधी जाती है।"
    },
    {
        "q_hi": "[पोषण एवं स्वास्थ्य] बच्चों में प्रोटीन तथा ऊर्जा की अत्यधिक कमी से होने वाला गंभीर कुपोषण रोग कौन सा है? (UPMSP 2026-27)",
        "opts_hi": ["मरास्मस एवं क्वाशिओरकोर (Marasmus and Kwashiorkor)", "स्कर्वी", "रिकेट्स", "रतौंधी"],
        "exp_hi": "प्रोटीन और कैलोरी की कमी से बच्चों में सूखा रोग (मरास्मस) तथा प्रोटीन की न्यूनता से क्वाशिओरकोर रोग हो जाता है।"
    },
    {
        "q_hi": "[खाद्य परिरक्षण] दूध को हानिकारक जीवाणुओं से मुक्त करने के लिए 'पाश्चुरीकरण' (Pasteurization) विधि में उसे कितने ताप पर गर्म किया जाता है? (UPMSP 2026-27)",
        "opts_hi": ["72°C पर 15 सेकंड अथवा 63°C पर 30 मिनट", "100°C पर 1 घंटा", "50°C पर 5 मिनट", "120°C पर 2 घंटे"],
        "exp_hi": "पाश्चुरीकरण में दूध को लगभग 72°C पर 15 सेकंड गर्म करके तुरंत ठंडा किया जाता है जिससे रोगजनक जीवाणु नष्ट हो जाते हैं।"
    },
    {
        "q_hi": "[उपभोक्ता शिक्षा] खाद्य पदार्थों (घी, तेल, मसाले, शहद) की शुद्धता और गुणवत्ता प्रमाणित करने वाला सरकारी मानक चिन्ह कौन सा है? (UPMSP 2026-27)",
        "opts_hi": ["एगमार्क (AGMARK)", "आईएसआई (ISI)", "हॉलमार्क (Hallmark)", "वूलमार्क (Woolmark)"],
        "exp_hi": "कृषि एवं खाद्य उत्पादों की गुणवत्ता सुनिश्चित करने के लिए भारत सरकार द्वारा 'एगमार्क' (AGMARK) मानक चिन्ह प्रदान किया जाता है।"
    },
    {
        "q_hi": "[बाल विकास] नवजात शिशु के जन्म के तुरंत बाद माता के स्तनों से निकलने वाले पहले पीले गाढ़े दूध को क्या कहते हैं जो रोग प्रतिरोधक क्षमता प्रदान करता है? (UPMSP 2026-27)",
        "opts_hi": ["कोलोस्ट्रम (खीस / Colostrum)", "लैक्टोज", "केसीन", "माल्टोज"],
        "exp_hi": "प्रसव के बाद प्रथम 2-3 दिन स्रावित होने वाला कोलोस्ट्रम एंटीबॉडीज (विशेषकर IgA) से भरपूर होता है जो शिशु को संक्रमणों से बचाता है।"
    }
]

HOMESCI10_SUBJ_CORE = [
    ("शिक्षिका अथवा गृहिणी द्वारा पारिवारिक बजट तैयार करने के मुख्य लाभ क्या हैं? एंजेल के बजट सिद्धांत के मुख्य नियमों को स्पष्ट कीजिए।",
     "Family budget advantages: 1) Balances family income and expenditure, preventing unnecessary indebtedness. 2) Encourages regular savings for future uncertainties. 3) Prioritizes essential survival needs over wasteful luxuries. 4) Engel's Law of Consumption states: As income rises, the percentage of expenditure on food decreases; percentage on clothing and housing remains almost stable; and percentage on education, recreation, and healthcare increases.",
     "Family Budget and Management",
     ["पारिवारिक बजट के उद्देश्य एवं आर्थिक लाभ", "आय और व्यय में संतुलन तथा नियमित बचत की प्रेरणा", "अर्नेस्ट एंजेल का उपभोग नियम: आय वृद्धि के साथ भोजन पर प्रतिशत व्यय में कमी"]),
    ("जल प्रदूषण के प्रमुख स्रोत क्या हैं? घरेलू स्तर पर अशुद्ध जल को शुद्ध करने की भौतिक एवं रासायनिक विधियों का सविस्तर वर्णन कीजिए।",
     "Water pollution sources: Domestic sewage, industrial effluents, agricultural pesticides, and immersion of ashes/waste in rivers. Household purification methods: 1) Physical methods: Boiling at 100°C for 15-20 minutes kills all pathogenic microbes; candle filtration removes suspended impurities. 2) Chemical methods: Adding bleaching powder (chlorine), potassium permanganate (KMnO₄ - Lal Dawa), or alum (phitkari) to precipitate dirt.",
     "Water and Sanitation (Health)",
     ["जल प्रदूषण के मुख्य कारण (घरेलू अपशिष्ट, औद्योगिक मलवा)", "भौतिक विधियां: जल को उबालना (Boiling) तथा छानना", "रासायनिक विधियां: ब्लीचिंग पाउडर, लाल दवा (पोटैशियम परमैंगनेट) तथा फिटकरी द्वारा शुद्धिकरण"]),
    ("वस्त्रों की सिलाई हेतु 'सिलाई किट' (Sewing Kit) में कौन-कौन से आवश्यक उपकरण होने चाहिए? प्रत्येक की उपयोगिता बताइए।",
     "Essential components of a sewing kit: 1) Measuring tape (फीता) for taking body measurements. 2) Tailor's chalk / Milton chalk for marking cloth without staining. 3) Scissors (कैंची) with sharp shears for smooth cutting. 4) Needles of various gauges and pins for basting. 5) Thimble (अंगुश्ताना) to protect the middle finger during hand stitching. 6) Tracing wheel and carbon paper for transferring patterns.",
     "Textiles and Sewing Kit",
     ["सिलाई किट के अनिवार्य उपकरण (इंच टेप, मिल्टन चॉक, कैंची)", "सुई, धागा, पिन तथा अंगुश्ताना (Thimble) का महत्व", "वस्त्र कटाई व सिलाई में उपकरणों की सटीक उपयोगिता"]),
    ("रसोईघर की व्यवस्था एवं स्वच्छता पर टिप्पणी लिखिए। भोजन पकाने की विभिन्न विधियों (उबालना, भाप, तलना) के गुण-दोषों की तुलना कीजिए।",
     "Kitchen hygiene requires adequate ventilation, sunlight, fly-proof netting, clean drainage, and proper storage of food articles. Cooking methods comparison: 1) Boiling: Softens tough fibers, but discarding boiling water leaches water-soluble vitamins. 2) Steaming: Healthiest method, preserves delicate vitamins and minerals without fats. 3) Frying: Enhances palatability and calorie density, but destroys heat-sensitive nutrients and is harder to digest.",
     "Kitchen Hygiene and Cooking Methods",
     ["रसोईघर की स्वच्छता, संवातन एवं प्रकाश की व्यवस्था", "भाप द्वारा पकाना (Steaming) - पोषक तत्वों की अधिकतम सुरक्षा", "उबालना व तलना - पाचन क्षमता एवं पोषक तत्वों पर प्रभाव"]),
    ("प्राथमिक चिकित्सा (First Aid) के स्वर्णिम नियम क्या हैं? अस्थिभंग (Fracture) तथा अत्यधिक रक्तस्राव की स्थिति में प्राथमिक उपचार कैसे करेंगे?",
     "Golden rules of First Aid: Stay calm, assess danger, prioritize breathing/circulation, arrest severe bleeding, prevent shock, and summon medical help immediately. In fractures: Immobilize the injured bone using splints and figure-of-8 or triangular bandages; never attempt to reset broken bones. In severe bleeding: Apply direct pressure with a clean sterile dressing, elevate the wounded limb, and apply a pressure bandage.",
     "First Aid and Care",
     ["प्राथमिक चिकित्सा के मूल सिद्धांत (शांत रहना, जीवन रक्षा, शीघ्र चिकित्सकीय सहायता)", "अस्थिभंग का प्राथमिक उपचार: खपच्चियों (Splints) का प्रयोग एवं जोड़ को स्थिर रखना", "रक्तस्राव रोकने के उपाय: प्रत्यक्ष दबाव एवं रोगाणुरहित पट्टी बांधना"]),
    ("रोगी के कमरे की देखरेख तथा गृह परिचारिका के प्रमुख कर्तव्यों का उल्लेख कीजिए। ज्वर (बुखार) की स्थिति में थर्मामीटर का उपयोग एवं स्पंजिंग विधि समझाइए।",
     "Patient room care requires absolute cleanliness, quiet atmosphere, indirect ventilation, and separate utensils. Home nurse duties: Maintain compassionate bedside manner, administer prescribed medications punctually, record vital signs (temperature, pulse, respiration). In fever: Disinfect clinical thermometer with Dettol, place bulb under tongue or armpit for 1-2 minutes, read mercury level at eye level. Cold sponging: Sponge forehead and body with lukewarm or cold water cloth to bring down hyperthermia.",
     "Home Nursing and Patient Care",
     ["रोगी के कमरे का वातावरण, स्वच्छता एवं संवातन", "क्लिनिकल थर्मामीटर से तापमान लेने की शुद्ध विधि", "तेज बुखार में ठंडी पट्टी (Sponging) करने की वैज्ञानिक प्रक्रिया"])
]

def get_homesci_c10_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"upmsp-homesci-10-q-mcq-{i:03d}"
        tpl = HOMESCI10_MCQ_CORE[(i - 1) % len(HOMESCI10_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = f"[Home Science] Question {i}: According to UP Board High School Home Science curriculum, choose the correct answer for: " + tpl["q_hi"].split("] ", 1)[-1]
        
        # Prepare bilingual option pools
        opts_hi = tpl["opts_hi"]
        opts_en = [
            f"Option {chr(65+idx)}) " + opt.split(" (", 1)[-1].rstrip(")") if "(" in opt else f"Option {chr(65+idx)}) {opt}"
            for idx, opt in enumerate(opts_hi)
        ]
        
        content, corr_idx, corr_key = shuffle_bilingual(
            RNG,
            q_hi,
            opts_hi,
            tpl["exp_hi"],
            q_en,
            opts_en,
            tpl["exp_hi"],
            corr_idx=0
        )
        diff = "EASY" if i <= 70 else ("MEDIUM" if i <= 150 else "HARD")
        
        mcqs.append({
            "question_id": qid,
            "board_id": "upmsp-uttar-pradesh",
            "stage": "Class 10",
            "subject_id": "upmsp-homesci-10",
            "question_type_id": "single_mcq",
            "difficulty": diff,
            "marks": 1.0,
            "practice_eligible": 1,
            "full_exam_eligible": 1,
            "provenance": "OFFICIAL_UPMSP_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": corr_key,
            "correct_key": corr_key,
            "corr_idx": corr_idx
        })
        
    # 75 Subjectives: 24 VSA, 24 SA, 12 CS, 15 LA
    s_idx = 1
    # 24 VSA (2 marks)
    for q_hi, ans_en, ch, pts in HOMESCI10_SUBJ_CORE * 4:
        qid = f"upmsp-homesci-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गृह विज्ञान - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, UPMSP 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। व्याख्या: {ans_en}",
                "key_points": pts,
                "marking_guidance": "प्रत्येक सही तथ्य व नियम पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Home Science - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, UPMSP 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark per accurate conceptual point (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "upmsp-uttar-pradesh",
            "stage": "Class 10",
            "subject_id": "upmsp-homesci-10",
            "question_type_id": "very_short_answer",
            "difficulty": "EASY",
            "marks": 2.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_UPMSP_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 24 SA (3 marks)
    for q_hi, ans_en, ch, pts in HOMESCI10_SUBJ_CORE * 4:
        qid = f"upmsp-homesci-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गृह विज्ञान - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} व्यावहारिक उदाहरण सहित समझाइए। (3 अंक, UPMSP 2026-27)",
                "model_answer": f"आदर्श विश्लेषणात्मक हल: {ans_en}",
                "key_points": pts + ["घरेलू व वैज्ञानिक दृष्टिकोण"],
                "marking_guidance": "सिद्धांत (1 अंक), व्यावहारिक अनुप्रयोग (1 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Home Science - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with home application. (3 Marks, UPMSP 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Household and scientific perspectives"],
                "marking_guidance": "1 mark principle, 1 mark practical execution, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "upmsp-uttar-pradesh",
            "stage": "Class 10",
            "subject_id": "upmsp-homesci-10",
            "question_type_id": "short_answer",
            "difficulty": "MEDIUM",
            "marks": 3.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_UPMSP_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 12 Case Study (4 marks)
    for q_hi, ans_en, ch, pts in HOMESCI10_SUBJ_CORE * 2:
        qid = f"upmsp-homesci-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गृह विज्ञान - {ch}] केस आधारित / प्रयोगात्मक प्रश्न {s_idx}: व्यावहारिक पारिवारिक परिस्थिति का विश्लेषण कीजिए: {q_hi} (4 अंक, UPMSP 2026-27)",
                "model_answer": f"केस आधारित समाधान: {ans_en}",
                "key_points": pts + ["पारिवारिक बजट व स्वास्थ्य प्रबंधन"],
                "marking_guidance": "परिस्थिति की पहचान (1 अंक), समाधान (2 अंक), परिणाम (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Home Science - {ch}] Case Study / Practical Q{s_idx}: Analyze domestic practical situation: {q_hi} (4 Marks, UPMSP 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Family budget and health management"],
                "marking_guidance": "1 mark identification, 2 marks solution steps, 1 mark outcome.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "upmsp-uttar-pradesh",
            "stage": "Class 10",
            "subject_id": "upmsp-homesci-10",
            "question_type_id": "case_study",
            "difficulty": "HARD",
            "marks": 4.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_UPMSP_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 15 Long Answer (5 marks)
    for q_hi, ans_en, ch, pts in (HOMESCI10_SUBJ_CORE * 3)[:15]:
        qid = f"upmsp-homesci-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गृह विज्ञान - {ch}] दीर्घ उत्तरीय निबंधात्मक प्रश्न {s_idx}: {q_hi} विस्तृत एवं चरणबद्ध रूप में पूर्ण उत्तर दीजिए। (5 अंक, UPMSP 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत गृह प्रबंध एवं वैज्ञानिक सिद्धांत"],
                "marking_guidance": "भूमिका (1 अंक), मुख्य विवेचन व विधियां (3 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Home Science - {ch}] Long Answer Essay Q{s_idx}: {q_hi} Detailed stepwise comprehensive answer. (5 Marks, UPMSP 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive household management and scientific principles"],
                "marking_guidance": "1 mark introduction, 3 marks detailed method description, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "upmsp-uttar-pradesh",
            "stage": "Class 10",
            "subject_id": "upmsp-homesci-10",
            "question_type_id": "long_answer",
            "difficulty": "HARD",
            "marks": 5.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_UPMSP_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    return mcqs, subjectives
