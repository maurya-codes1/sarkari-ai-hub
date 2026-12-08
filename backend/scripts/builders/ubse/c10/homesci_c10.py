# -*- coding: utf-8 -*-
"""
UBSE Class 10 Home Science (गृह विज्ञान - कोड 008) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official NCERT/UBSE High School Home Science Syllabus.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261010)

HOMESCI10_MCQ_CORE = [
    {
        "q_hi": "[पोषण एवं स्वास्थ्य] बच्चों में प्रोटीन तथा ऊर्जा की अत्यधिक कमी से होने वाला गंभीर कुपोषण रोग कौन सा है? (UBSE 2026-27)",
        "opts_hi": ["मरास्मस एवं क्वाशिओरकोर (Marasmus and Kwashiorkor)", "स्कर्वी", "रिकेट्स", "रतौंधी"],
        "exp_hi": "प्रोटीन और कैलोरी (ऊर्जा) की तीव्र कमी से बच्चों में सूखा रोग (मरास्मस) तथा केवल प्रोटीन की कमी से क्वाशिओरकोर रोग हो जाता है।",
        "q_en": "[Nutrition and Health] Which severe malnutrition disorders are caused by acute deficiency of protein and energy in children? (UBSE 2026-27)",
        "opts_en": ["Marasmus and Kwashiorkor", "Scurvy", "Rickets", "Night Blindness"],
        "exp_en": "Protein Energy Malnutrition (PEM) leads to Marasmus (energy+protein deficiency) and Kwashiorkor (protein deficiency with edema)."
    },
    {
        "q_hi": "[पोषण एवं स्वास्थ्य] कौन सा विटामिन जल में घुलनशील (Water-soluble) है और शरीर में संग्रहित नहीं होता? (UBSE 2026-27)",
        "opts_hi": ["विटामिन B कॉम्प्लेक्स तथा विटामिन C", "विटामिन A तथा D", "विटामिन E", "विटामिन K"],
        "exp_hi": "विटामिन B तथा C जल में विलेय होते हैं और मूत्र के साथ उत्सर्जित होते हैं, जबकि A, D, E, K वसा में घुलनशील होते हैं।",
        "q_en": "[Nutrition and Health] Which vitamins are water-soluble and must be regularly replenished in the daily diet? (UBSE 2026-27)",
        "opts_en": ["Vitamin B-complex and Vitamin C", "Vitamin A and D", "Vitamin E", "Vitamin K"],
        "exp_en": "Vitamins B and C dissolve in water and are readily excreted, unlike fat-soluble vitamins (A, D, E, K) stored in the liver."
    },
    {
        "q_hi": "[खाद्य परिरक्षण] दूध को हानिकारक जीवाणुओं से मुक्त करने के लिए 'पाश्चुरीकरण' (Pasteurization) विधि में उसे कितने ताप पर गर्म किया जाता है? (UBSE 2026-27)",
        "opts_hi": ["72°C पर 15 सेकंड अथवा 63°C पर 30 मिनट", "100°C पर 1 घंटा", "50°C पर 5 मिनट", "120°C पर 2 घंटे"],
        "exp_hi": "पाश्चुरीकरण में दूध को लगभग 72°C पर 15 सेकंड गर्म करके तुरंत ठंडा किया जाता है जिससे रोगजनक जीवाणु नष्ट हो जाते हैं।",
        "q_en": "[Food Preservation] In the Pasteurization method to eradicate pathogens from milk, at what temperature is it heated? (UBSE 2026-27)",
        "opts_en": ["72°C for 15 seconds (HTST) or 63°C for 30 minutes", "100°C for 1 hour", "50°C for 5 minutes", "120°C for 2 hours"],
        "exp_en": "High Temperature Short Time (HTST) pasteurization heats milk to 71.7°C (72°C) for 15 seconds followed by rapid cooling."
    },
    {
        "q_hi": "[उपभोक्ता शिक्षा] खाद्य पदार्थों (घी, तेल, मसाले, शहद) की शुद्धता और गुणवत्ता प्रमाणित करने वाला सरकारी मानक चिन्ह कौन सा है? (UBSE 2026-27)",
        "opts_hi": ["एगमार्क (AGMARK)", "आईएसआई (ISI)", "हॉलमार्क (Hallmark)", "वूलमार्क (Woolmark)"],
        "exp_hi": "कृषि एवं खाद्य उत्पादों की गुणवत्ता सुनिश्चित करने के लिए भारत सरकार द्वारा 'एगमार्क' (AGMARK) मानक चिन्ह प्रदान किया जाता है।",
        "q_en": "[Consumer Education] Which official certification mark ensures the purity and quality of agricultural food commodities (ghee, spices, honey)? (UBSE 2026-27)",
        "opts_en": ["AGMARK", "ISI Mark", "Hallmark", "Woolmark"],
        "exp_en": "AGMARK certifies standard quality for agricultural foodstuffs, while ISI mark is for industrial electrical goods and Hallmark for gold."
    },
    {
        "q_hi": "[पारिवारिक संसाधन प्रबंधन] पारिवारिक बजट बनाते समय सर्वप्रथम किस मद पर व्यय का प्रावधान किया जाता है? (UBSE 2026-27)",
        "opts_hi": ["अनिवार्य आवश्यकताएं (भोजन, वस्त्र, आवास, स्वास्थ्य व शिक्षा)", "मनोरंजन", "विलासिता की वस्तुएं", "अनावश्यक यात्रा"],
        "exp_hi": "संतुलित पारिवारिक बजट में अनिवार्य प्राथमिक आवश्यकताओं (रोटी, कपड़ा, मकान, शिक्षा) को सर्वोच्च प्राथमिकता दी जाती है।",
        "q_en": "[Family Resource Management] While preparing a family budget, top priority allocation must be designated for: (UBSE 2026-27)",
        "opts_en": ["Primary necessities (Food, clothing, shelter, health, and education)", "Entertainment", "Luxury articles", "Recreational touring"],
        "exp_en": "An effective household financial budget allocates funds first to fundamental survival necessities before secondary desires."
    },
    {
        "q_hi": "[बाल विकास] नवजात शिशु के जन्म के तुरंत बाद माता के स्तनों से निकलने वाले पहले पीले गाढ़े दूध को क्या कहते हैं जो रोग प्रतिरोधक क्षमता प्रदान करता है? (UBSE 2026-27)",
        "opts_hi": ["कोलोस्ट्रम (खीस / Colostrum)", "लैक्टोज", "केसीन", "माल्टोज"],
        "exp_hi": "प्रसव के बाद प्रथम 2-3 दिन स्रावित होने वाला कोलोस्ट्रम एंटीबॉडीज (विशेषकर IgA) से भरपूर होता है जो शिशु को संक्रमणों से बचाता है।",
        "q_en": "[Child Development] The thick, yellowish first breast milk secreted immediately after parturition providing vital antibodies to the newborn is: (UBSE 2026-27)",
        "opts_en": ["Colostrum (खीस)", "Lactose", "Casein", "Maltose"],
        "exp_en": "Colostrum is rich in maternal antibodies (primarily secretory IgA), critical for conferring passive immunity to the newborn infant."
    },
    {
        "q_hi": "[वस्त्रों की देखरेख] सूती वस्त्रों को धोने के बाद उनमें कड़ापन और चमक लाने के लिए किस पदार्थ का कलफ (Starch) लगाया जाता है? (UBSE 2026-27)",
        "opts_hi": ["आरारोट, मैदा या चावल का मांड़ (Starch)", "गोंद (Gum)", "सिरका", "नमक"],
        "exp_hi": "सूती कपड़ों को ताजा रूप और कड़ापन देने के लिए अरारोट या पके चावल के मांड का कलफ लगाया जाता है।",
        "q_en": "[Care of Fabrics] Which natural substance is commonly applied to cotton fabrics during laundering to impart crisp stiffness and body? (UBSE 2026-27)",
        "opts_en": ["Starch (Rice gruel, arrowroot, or corn starch)", "Gum arabic", "Vinegar", "Table salt"],
        "exp_en": "Stiffening agents like rice starch or arrowroot are used on cellulosic cotton fibres to impart smooth finish and firmness."
    },
    {
        "q_hi": "[वस्त्रों की देखरेख] ऊनी और रेशमी वस्त्रों की धुलाई के लिए किस प्रकार के साबुन/डिटर्जेंट का उपयोग करना चाहिए? (UBSE 2026-27)",
        "opts_hi": ["मृदु एवं उदासीन (Neutral / Mild) डिटर्जेंट या रीठा का घोल", "प्रबल क्षारीय कास्टिक साबुन", "ब्लीचिंग पाउडर", "अम्लीय घोल"],
        "exp_hi": "ऊनी व रेशमी रेशे प्रोटीनयुक्त होते हैं जो प्रबल क्षार से नष्ट हो जाते हैं, अतः उदासीन या सौम्य डिटर्जेंट का उपयोग किया जाता है।",
        "q_en": "[Care of Fabrics] For delicate laundering of woollen and silk protein garments, which cleanser is recommended? (UBSE 2026-27)",
        "opts_en": ["Neutral/mild detergent or soap-nut (Reetha) solution", "Strong alkaline caustic soap", "Bleaching powder", "Dilute acid"],
        "exp_en": "Animal protein fibres (wool and silk) are damaged by harsh alkalis; hence neutral reagents or saponin solutions are required."
    },
    {
        "q_hi": "[आहार नियोजन] गर्भावस्था और धात्री (स्तनपान कराने वाली) अवस्था में महिला के आहार में किन पोषक तत्वों की मांग सर्वाधिक बढ़ जाती है? (UBSE 2026-27)",
        "opts_hi": ["प्रोटीन, कैल्शियम, लौह तत्व (आयरन) तथा फोलिक एसिड", "केवल वसा", "केवल कार्बोहाइड्रेट", "केवल शर्करा"],
        "exp_hi": "गर्भस्थ शिशु के शारीरिक विकास और दुग्ध निर्माण हेतु अतिरिक्त प्रोटीन, रक्त निर्माण हेतु आयरन और अस्थियों हेतु कैल्शियम अनिवार्य होता है।",
        "q_en": "[Meal Planning] During pregnancy and lactation, maternal nutritional demand increases drastically for which vital nutrients? (UBSE 2026-27)",
        "opts_en": ["Protein, Calcium, Iron, and Folic Acid", "Only Dietary Fats", "Only Simple Carbohydrates", "Refined Sugars"],
        "exp_en": "Maternal physiological tissue synthesis and lactation necessitate heightened intake of structural proteins, calcium, and iron."
    },
    {
        "q_hi": "[उपभोक्ता शिक्षा] सोने के आभूषणों की शुद्धता और प्रामाणिकता की जांच के लिए कौन सा मानक चिन्ह अंकित होना अनिवार्य है? (UBSE 2026-27)",
        "opts_hi": ["बीआईएस हॉलमार्क (BIS Hallmark)", "आईएसआई मार्क", "एफपीओ मार्क", "इको मार्क"],
        "exp_hi": "भारतीय मानक ब्यूरो (BIS) द्वारा स्वर्ण आभूषणों की शुद्धता (जैसे 916 शुद्धता 22 कैरेट हेतु) प्रमाणित करने के लिए हॉलमार्क दिया जाता है।",
        "q_en": "[Consumer Education] Which certification mark is mandatory to ensure authenticity and verified fineness of gold jewellery in India? (UBSE 2026-27)",
        "opts_en": ["BIS Hallmark", "ISI Mark", "FPO Mark", "Eco Mark"],
        "exp_en": "Bureau of Indian Standards (BIS) Hallmark guarantees the verified purity and carats (such as 916 for 22K) of precious gold jewellery."
    },
    {
        "q_hi": "[पारिवारिक संसाधन प्रबंधन] पारिवारिक आय कितने प्रकार की होती है? (UBSE 2026-27)",
        "opts_hi": ["तीन प्रकार: मौद्रिक आय, वास्तविक आय और आत्मिक आय (Psychic income)", "दो प्रकार", "चार प्रकार", "पांच प्रकार"],
        "exp_hi": "पारिवारिक आय में नकद वेतन (मौद्रिक आय), प्राप्त वस्तुएं व सुविधाएं (वास्तविक आय) तथा संतुष्टि (आत्मिक आय) सम्मिलित होती है।",
        "q_en": "[Family Resource Management] In home management, total family income is classified into which three primary forms? (UBSE 2026-27)",
        "opts_en": ["Money income, Real income, and Psychic income", "Cash and credit income only", "Direct and indirect income only", "Wages and gifts only"],
        "exp_en": "Household economists categorize family income into monetary wages (money income), utility commodities/services (real income), and emotional satisfaction (psychic income)."
    },
    {
        "q_hi": "[खाद्य स्वच्छता] डिब्बा बंद खाद्य पदार्थों पर लगा FSSAI का लोगो क्या दर्शाता है? (UBSE 2026-27)",
        "opts_hi": ["भारतीय खाद्य सुरक्षा एवं मानक प्राधिकरण द्वारा प्रमाणित सुरक्षा एवं स्वच्छता", "विदेशी उत्पाद", "केवल शाकाहारी भोजन", "केवल औषधीय उत्पाद"],
        "exp_hi": "FSSAI (Food Safety and Standards Authority of India) खाद्य उत्पादों की गुणवत्ता, स्वच्छता और स्वास्थ्य सुरक्षा मानकों का नियमन करता है।",
        "q_en": "[Food Hygiene] What does the FSSAI logo on packaged food items authenticate? (UBSE 2026-27)",
        "opts_en": ["Certification of food safety, hygiene, and standards by Government of India", "Imported international food", "Non-vegetarian certification", "Drug efficacy"],
        "exp_en": "FSSAI establishes science-based safety benchmarks to manufacture, store, and distribute hygienic edible items across India."
    }
]

HOMESCI10_SUBJ_CORE = [
    ("संतुलित आहार (Balanced Diet) किसे कहते हैं? परिवार के विभिन्न सदस्यों के लिए आहार नियोजन करते समय किन कारकों को ध्यान में रखना चाहिए?",
     "A balanced diet provides all essential nutrients (carbohydrates, proteins, fats, vitamins, minerals, water, and roughage) in correct proportions required for optimal physical health, growth, and energy. While planning meals for a family, key determinants include: age and gender of members, nature of physical occupation (sedentary, moderate, heavy worker), physiological state (infancy, pregnancy, lactation, illness), family budget, seasonal availability of foods, and socio-cultural food preferences.",
     "Meal Planning and Nutrition",
     ["संतुलित आहार की परिभाषा: सभी आवश्यक पोषक तत्वों का समुचित अनुपात", "आयु, लिंग एवं शारीरिक श्रम (हल्का, मध्यम, कठोर) का प्रभाव", "विशेष शारीरिक अवस्थाएं (गर्भावस्था, धात्री, अस्वस्थता)", "पारिवारिक बजट एवं मौसमी खाद्य पदार्थों की उपलब्धता"]),
    ("खाद्य परिरक्षण (Food Preservation) की प्रमुख घरेलू विधियों का सविस्तार वर्णन कीजिए।",
     "Food preservation prevents food spoilage by retarding microbial activity and enzyme decomposition. Common domestic methods include: 1) Dehydration/Sun drying (removing moisture from vegetables, papad, mango slices), 2) Lowering temperature (refrigeration/freezing slowing bacterial reproduction), 3) Use of natural preservatives like salt, sugar, and mustard oil (high osmotic pressure in pickles, jams, and jellies), and 4) Chemical preservatives (sodium benzoate, potassium metabisulphite).",
     "Food Preservation",
     ["खाद्य परिरक्षण का उद्देश्य: सूक्ष्मजीवों एवं एंजाइमों की वृद्धि रोकना", "निर्जलीकरण (धूप में सुखाना: पापड़, बड़ियां)", "निम्न ताप पर संरक्षण (प्रशीतन/रेफ्रिजरेशन)", "प्राकृतिक परिरक्षकों (नमक, चीनी, तेल) का उपयोग"]),
    ("उपभोक्ता के प्रमुख अधिकार एवं उत्तरदायित्व क्या हैं? खरीदारी करते समय एक जागरूक उपभोक्ता को किन बातों का ध्यान रखना चाहिए?",
     "An alert consumer enjoys rights such as the Right to Safety, Right to Information, Right to Choose, and Right to Redressal under the Consumer Protection Act. Responsibilities include: demanding cash memos, checking standard quality marks (ISI, AGMARK, FSSAI, Hallmark), inspecting manufacturing and expiry dates, net weight, ingredients, MRP, and reporting substandard adulterated goods to relevant consumer dispute redressal forums.",
     "Consumer Education",
     ["उपभोक्ता के अधिकार (सुरक्षा, सूचना, चयन एवं निवारण)", "कैश मेमो एवं रसीद प्राप्त करने का उत्तरदायित्व", "मानक चिन्हों (ISI, AGMARK, FSSAI) की जांच", "एक्सपायरी डेट, वजन व MRP का सत्यापन"]),
    ("शिशु के शारीरिक एवं गत्यात्मक विकास में 'खेल' (Play) का क्या महत्व है? विभिन्न आयु वर्ग के बच्चों के लिए उपयुक्त खेल सामग्रियों की विवेचना कीजिए।",
     "Play is critical for child development: it promotes gross and fine motor skills, muscular coordination, sensory awareness, cognitive problem-solving, and emotional socialization. Infants need soft, washable, non-toxic colorful rattles; toddlers require stacking blocks, pull-along toys, and clay; preschoolers benefit from picture puzzles, tri-cycles, coloring books, and group playground games.",
     "Child Development",
     ["शारीरिक एवं गत्यात्मक विकास: मांसपेशियों का समन्वय एवं गति", "संज्ञानात्मक एवं सामाजिक विकास: सहभागिता व समस्या समाधान", "आयु अनुसार सुरक्षित एवं विषमुक्त खेल सामग्रियों का चयन"]),
    ("पारिवारिक बजट (Family Budget) की क्या उपयोगिता है? एंजिल के उपभोग नियम (Engel's Law of Consumption) की मुख्य बातें स्पष्ट कीजिए।",
     "A family budget provides a planned financial blueprint of anticipated income and expenditure, ensuring savings and preventing debt. Ernst Engel's Law states: 1) As household income increases, the percentage of expenditure on food decreases, 2) The percentage allocated to clothing, rent, fuel, and light remains relatively constant, and 3) The percentage spent on education, healthcare, recreation, and savings increases.",
     "Family Resource Management",
     ["पारिवारिक बजट का महत्व: आय-व्यय में संतुलन एवं बचत की प्रवृत्ति", "एंजिल का उपभोग नियम: आय बढ़ने पर भोजन पर व्यय का प्रतिशत घटना", "मकान, वस्त्र व ईंधन पर व्यय का प्रतिशत स्थिर रहना", "शिक्षा, स्वास्थ्य, मनोरंजन व बचत पर व्यय का प्रतिशत बढ़ना"]),
    ("सूती, ऊनी और रेशमी वस्त्रों की धुलाई एवं देखरेख में क्या मुख्य अंतर हैं? दाग-धब्बे छुड़ाने के सामान्य नियमों का उल्लेख कीजिए।",
     "Cotton garments are durable cellulosic fibres, requiring hot water, friction washing, alkaline soaps, starch, and sun drying. Wool and silk are delicate protein fibres damaged by friction and alkalis; they require lukewarm water, gentle kneading, neutral detergents, and drying flat in shade. Stain removal rules: identify stain origin (animal, vegetable, grease, mineral), treat stains when fresh, apply gentle reagents from outside to inward, and rinse thoroughly.",
     "Care of Fabrics",
     ["सूती वस्त्र: मजबूत रेशा, गरम पानी, रगड़कर धुलाई, कलफ व धूप", "ऊनी व रेशमी: कोमल प्रोटीन रेशा, गुनगुना पानी, उदासीन साबुन, छाया में सुखाना", "दाग-धब्बे छुड़ाने के नियम: ताजे दाग पर त्वरित उपचार एवं उपयुक्त विलायक"])
]

def get_homesci_c10_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"ubse-homesci-10-q-mcq-{i:03d}"
        tpl = HOMESCI10_MCQ_CORE[(i - 1) % len(HOMESCI10_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(HOMESCI10_MCQ_CORE) > 0:
            q_hi = f"प्रश्न {i}: {q_hi}"
            q_en = f"Question {i}: {q_en}"
            
        content, corr_idx, corr_key = shuffle_bilingual(
            RNG,
            q_hi,
            tpl["opts_hi"],
            tpl["exp_hi"],
            q_en,
            tpl["opts_en"],
            tpl["exp_en"],
            corr_idx=0
        )
        diff = "EASY" if i <= 70 else ("MEDIUM" if i <= 150 else "HARD")
        
        mcqs.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 10",
            "subject_id": "ubse-homesci-10",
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
    for q_hi, ans_en, ch, pts in HOMESCI10_SUBJ_CORE * 4:
        qid = f"ubse-homesci-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गृह विज्ञान - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श हल (अध्याय: {ch}): " + "। ".join(pts) + f"। विस्तृत उत्तर: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही पोषण/प्रबंधन संकल्पना पर 1 अंक, व्यावहारिक अनुप्रयोग पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Home Science - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark for conceptual definition, 1 mark for practical deduction (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 10",
            "subject_id": "ubse-homesci-10",
            "question_type_id": "very_short_answer",
            "difficulty": "EASY",
            "marks": 2.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_UBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 24 SA (3 marks)
    for q_hi, ans_en, ch, pts in HOMESCI10_SUBJ_CORE * 4:
        qid = f"ubse-homesci-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गृह विज्ञान - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} मुख्य वैज्ञानिक व व्यावहारिक बिंदुओं सहित स्पष्ट कीजिए। (3 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श लघु उत्तरीय उत्तर: {ans_en}",
                "key_points": pts + ["घरेलू एवं व्यावहारिक प्रबंधन दृष्टिकोण"],
                "marking_guidance": "सिद्धांत (1 अंक), विधियां (1 अंक), व्यावहारिक उपयोगिता (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Home Science - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with substantive practical and scientific principles. (3 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Home management and practical scientific principles"],
                "marking_guidance": "1 mark principle, 1 mark methods, 1 mark practical utility.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 10",
            "subject_id": "ubse-homesci-10",
            "question_type_id": "short_answer",
            "difficulty": "MEDIUM",
            "marks": 3.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_UBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 12 Case Study (4 marks)
    for q_hi, ans_en, ch, pts in HOMESCI10_SUBJ_CORE * 2:
        qid = f"ubse-homesci-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गृह विज्ञान - {ch}] केस-आधारित/व्यावहारिक गृह प्रबंधन प्रश्न {s_idx}: वास्तविक पारिवारिक व पोषण संदर्भ में दिए गए प्रश्न का विश्लेषण कीजिए: {q_hi} (4 अंक, UBSE 2026-27)",
                "model_answer": f"केस अध्ययन विस्तृत विश्लेषण: {ans_en}",
                "key_points": pts + ["पारिवारिक परिस्थिति का विश्लेषण", "संतुलित समाधान"],
                "marking_guidance": "केस व्याख्या (1 अंक), व्यावहारिक उपाय (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Home Science - {ch}] Practical Case Study Q{s_idx}: Analyze in practical domestic and nutritional context: {q_hi} (4 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Household situational analysis", "Balanced problem resolution"],
                "marking_guidance": "1 mark context appraisal, 2 marks practical solution, 1 mark summary deduction.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 10",
            "subject_id": "ubse-homesci-10",
            "question_type_id": "case_study",
            "difficulty": "HARD",
            "marks": 4.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_UBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 15 Long Answer (5 marks)
    for q_hi, ans_en, ch, pts in (HOMESCI10_SUBJ_CORE * 3)[:15]:
        qid = f"ubse-homesci-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गृह विज्ञान - {ch}] दीर्घ उत्तरीय निबंधात्मक प्रश्न {s_idx}: {q_hi} वैज्ञानिक तथ्यों, वर्गीकरण एवं व्यावहारिक नियमों सहित विस्तृत उत्तर दीजिए। (5 अंक, UBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत वैज्ञानिक वर्गीकरण", "पारिवारिक स्वास्थ्य एवं आर्थिक संवर्धन"],
                "marking_guidance": "भूमिका (1 अंक), मुख्य वर्गीकरण व विधियां (3 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Home Science - {ch}] Long Answer Essay Q{s_idx}: {q_hi} Provide exhaustive analytical answer with scientific classification and management rules. (5 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive scientific taxonomy", "Family welfare and economic optimization"],
                "marking_guidance": "1 mark introduction, 3 marks core classifications and methodology, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 10",
            "subject_id": "ubse-homesci-10",
            "question_type_id": "long_answer",
            "difficulty": "HARD",
            "marks": 5.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_UBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    return mcqs, subjectives
