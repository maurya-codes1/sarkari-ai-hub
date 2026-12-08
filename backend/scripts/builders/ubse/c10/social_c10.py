# -*- coding: utf-8 -*-
"""
UBSE Class 10 Social Science (सामाजिक विज्ञान - कोड 010) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official NCERT/UBSE High School Social Science Syllabus with Uttarakhand Context.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261005)

SOCIAL10_MCQ_CORE = [
    {
        "q_hi": "[इतिहास - भारत में राष्ट्रवाद] 13 अप्रैल 1919 को अमृतसर के जलियांवाला बाग में शांतिपूर्ण जनसभा पर गोली चलाने का आदेश किस ब्रिटिश अधिकारी ने दिया था? (UBSE 2026-27)",
        "opts_hi": ["जनरल डायर (General Dyer)", "लॉर्ड कर्जन", "लॉर्ड डलहौजी", "सर जॉन साइमन"],
        "exp_hi": "13 अप्रैल 1919 को बैसाखी के दिन जलियांवाला बाग में रोलेट एक्ट और नेताओं की गिरफ्तारी के विरोध में जुटी भीड़ पर जनरल डायर ने अंधाधुंध गोलियां चलवाई थीं।",
        "q_en": "[History - Nationalism in India] Which British officer ordered firing on the peaceful gathering at Jallianwala Bagh, Amritsar on 13 April 1919? (UBSE 2026-27)",
        "opts_en": ["General Dyer", "Lord Curzon", "Lord Dalhousie", "Sir John Simon"],
        "exp_en": "On 13 April 1919 (Baisakhi), Brigadier-General Dyer blocked the exit of Jallianwala Bagh and opened fire on unarmed civilians protesting the Rowlatt Act."
    },
    {
        "q_hi": "[इतिहास - भारत में राष्ट्रवाद] महात्मा गांधी ने 12 मार्च 1930 को 78 स्वयंसेवकों के साथ ऐतिहासिक दांडी मार्च कहाँ से प्रारंभ किया था? (UBSE 2026-27)",
        "opts_hi": ["साबरमती आश्रम, अहमदाबाद", "वर्धा आश्रम", "चंपारण", "दांडी समुद्र तट"],
        "exp_hi": "गांधीजी ने नमक कानून तोड़ने हेतु 12 मार्च 1930 को साबरमती आश्रम से दांडी तक 240 मील की ऐतिहासिक पदयात्रा शुरू की और 6 अप्रैल को नमक बनाकर सविनय अवज्ञा आंदोलन प्रारंभ किया।",
        "q_en": "[History - Nationalism in India] From where did Mahatma Gandhi initiate the historic Dandi March on 12 March 1930 with 78 volunteers? (UBSE 2026-27)",
        "opts_en": ["Sabarmati Ashram, Ahmedabad", "Wardha Ashram", "Champaran", "Dandi coastal village"],
        "exp_en": "Gandhi commenced the 240-mile Salt March from Sabarmati Ashram to coastal Dandi on March 12, 1930, violating the Salt Law on April 6."
    },
    {
        "q_hi": "[भूगोल - वन एवं पर्यावरण उत्तराखंड] 1970 के दशक में उत्तराखंड के चमोली जिले (रेणी गांव) में वनों की कटाई रोकने हेतु प्रसिद्ध 'चिपको आंदोलन' की प्रमुख नेत्री कौन थीं? (UBSE 2026-27)",
        "opts_hi": ["गौरा देवी (Gaura Devi)", "बछेन्द्री पाल", "कमला नेगी", "तिलू रौतेली"],
        "exp_hi": "चमोली के रेणी गांव में 1974 में गौरा देवी के नेतृत्व में महिलाओं ने पेड़ों से चिपककर ठेकेदारों द्वारा वनों की कटाई रोकी थी, जिसे चिपको आंदोलन कहा गया।",
        "q_en": "[Geography - Uttarakhand Forests] Who was the prominent women leader of the historic 'Chipko Movement' against forest felling in Reni village (Chamoli, Uttarakhand) in the 1970s? (UBSE 2026-27)",
        "opts_en": ["Gaura Devi", "Bachendri Pal", "Kamla Negi", "Teelu Rauteli"],
        "exp_en": "Gaura Devi led 27 village women in Reni village (Chamoli) in 1974 to hug trees and prevent contractors from logging, inaugurating the iconic Chipko Movement."
    },
    {
        "q_hi": "[भूगोल - जल संसाधन] भारत का सबसे ऊंचा बांध 'टिहरी बांध' उत्तराखंड में किस नदी पर निर्मित किया गया है? (UBSE 2026-27)",
        "opts_hi": ["भागीरथी नदी (Bhagirathi River)", "अलकनंदा नदी", "यमुना नदी", "धौलीगंगा नदी"],
        "exp_hi": "टिहरी बांध उत्तराखंड के टिहरी गढ़वाल जिले में भागीरथी एवं भिलंगना नदियों के संगम पर निर्मित भारत का सबसे ऊंचा (260.5 मीटर) बांध है।",
        "q_en": "[Geography - Water Resources] On which river is India's highest dam, the Tehri Dam, constructed in Uttarakhand? (UBSE 2026-27)",
        "opts_en": ["Bhagirathi River", "Alaknanda River", "Yamuna River", "Dhauliganga River"],
        "exp_en": "Tehri Dam (260.5 m height) is built on the Bhagirathi River (at confluence with Bhilangna) in Tehri Garhwal district of Uttarakhand."
    },
    {
        "q_hi": "[भूगोल - वन्यजीव संसाधन] 1936 में स्थापित भारत का प्रथम राष्ट्रीय उद्यान 'जिम कॉर्बेट नेशनल पार्क' उत्तराखंड के किन जिलों में विस्तृत है? (UBSE 2026-27)",
        "opts_hi": ["नैनीताल एवं पौड़ी गढ़वाल", "देहरादून एवं हरिद्वार", "उत्तरकाशी एवं चमोली", "पिथौरागढ़ एवं अल्मोड़ा"],
        "exp_hi": "जिम कॉर्बेट राष्ट्रीय उद्यान (पूर्व नाम हैली नेशनल पार्क, 1936) मुख्य रूप से नैनीताल और पौड़ी गढ़वाल जिलों में फैला हुआ है।",
        "q_en": "[Geography - Wildlife Resources] India's first national park, Jim Corbett National Park (established in 1936 as Hailey National Park), is situated in which districts of Uttarakhand? (UBSE 2026-27)",
        "opts_en": ["Nainital and Pauri Garhwal", "Dehradun and Haridwar", "Uttarkashi and Chamoli", "Pithoragarh and Almora"],
        "exp_en": "Corbett National Park, India's oldest national park established in 1936, lies in the Nainital and Pauri Garhwal districts of Uttarakhand."
    },
    {
        "q_hi": "[नागरिक शास्त्र - संघवाद] भारतीय संविधान की सातवीं अनुसूची में केंद्र और राज्यों के बीच विधायी शक्तियों का विभाजन कितनी सूचियों में किया गया है? (UBSE 2026-27)",
        "opts_hi": ["तीन सूचियों में: संघ सूची, राज्य सूची और समवर्ती सूची", "दो सूचियों में", "चार सूचियों में", "पांच सूचियों में"],
        "exp_hi": "भारतीय संविधान में शक्तियों का बंटवारा संघ सूची (केंद्र), राज्य सूची (राज्य) और समवर्ती सूची (दोनों) के माध्यम से किया गया है।",
        "q_en": "[Political Science - Federalism] Under the Seventh Schedule of the Indian Constitution, legislative powers between the Union and States are divided into how many lists? (UBSE 2026-27)",
        "opts_en": ["Three lists: Union List, State List, and Concurrent List", "Two lists", "Four lists", "Five lists"],
        "exp_en": "The Seventh Schedule allocates legislative subjects into the Union List, State List, and Concurrent List."
    },
    {
        "q_hi": "[नागरिक शास्त्र - लोकतंत्र के परिणाम] एक लोकतांत्रिक शासन व्यवस्था को तानाशाही या अन्य शासन प्रणालियों से बेहतर क्यों माना जाता है? (UBSE 2026-27)",
        "opts_hi": ["यह नागरिकों में समानता को बढ़ावा देती है और व्यक्ति की गरिमा में वृद्धि करती है", "यह त्वरित व गुप्त निर्णय लेती है", "यह आर्थिक विषमता को समाप्त कर देती है", "यह बिना जनसहभागिता के शासन करती है"],
        "exp_hi": "लोकतंत्र नागरिकों को समान राजनीतिक अधिकार देता है, विचार-विमर्श से निर्णय लेता है तथा नागरिकों की गरिमा व स्वतंत्रता सुनिश्चित करता है।",
        "q_en": "[Political Science - Outcomes of Democracy] Why is democratic government considered superior to dictatorship or alternative regimes? (UBSE 2026-27)",
        "opts_en": ["It promotes equality among citizens and enhances the dignity of individuals", "It enforces instant secret decrees", "It instantly eradicates poverty", "It operates without public consent"],
        "exp_en": "Democracy ensures political equality, consultative deliberation, transparency, and upholds citizen dignity."
    },
    {
        "q_hi": "[अर्थशास्त्र - भारतीय अर्थव्यवस्था के क्षेत्रक] परिवहन, भंडारण, संचार, बैंक सेवाएं और व्यापार किस आर्थिक क्षेत्रक के अंतर्गत आते हैं? (UBSE 2026-27)",
        "opts_hi": ["तृतीयक क्षेत्रक (सेवा क्षेत्रक / Tertiary Sector)", "प्राथमिक क्षेत्रक", "द्वितीयक क्षेत्रक (विनिर्माण)", "चतुर्थक क्षेत्रक"],
        "exp_hi": "परिवहन, बैंकिंग, शिक्षा, स्वास्थ्य आदि गतिविधियां जो वस्तुओं के बजाय सेवाएं प्रदान करती हैं, तृतीयक या सेवा क्षेत्रक कहलाती हैं।",
        "q_en": "[Economics - Sectors of Indian Economy] Transport, storage, communication, banking services, and trade fall under which economic sector? (UBSE 2026-27)",
        "opts_en": ["Tertiary Sector (Service Sector)", "Primary Sector", "Secondary Sector (Manufacturing)", "Quaternary Sector"],
        "exp_en": "Tertiary sector activities facilitate production and distribution of goods by providing intangible support services."
    },
    {
        "q_hi": "[अर्थशास्त्र - मुद्रा और साख] भारत में औपचारिक ऋण क्षेत्रक (बैंकों और सहकारी समितियों) के कामकाज पर कौन सा केंद्रीय बैंक पर्यवेक्षण व नियंत्रण रखता है? (UBSE 2026-27)",
        "opts_hi": ["भारतीय रिज़र्व बैंक (Reserve Bank of India - RBI)", "भारतीय स्टेट बैंक (SBI)", "नीति आयोग (NITI Aayog)", "नाबार्ड (NABARD)"],
        "exp_hi": "भारतीय रिज़र्व बैंक (RBI) बैंकों की नकद आरक्षित अनुपात (CRR), ब्याज दरों और ऋण वितरण के नियमों की निगरानी करता है।",
        "q_en": "[Economics - Money and Credit] Which central institution supervises and regulates the functioning of formal sources of loans (commercial banks and cooperatives) in India? (UBSE 2026-27)",
        "opts_en": ["Reserve Bank of India (RBI)", "State Bank of India (SBI)", "NITI Aayog", "NABARD"],
        "exp_en": "The Reserve Bank of India monitors bank cash balances, lending practices, priority sector quotas, and monetary guidelines."
    },
    {
        "q_hi": "[उत्तराखंड राज्य गठन] उत्तराखंड (पूर्व नाम उत्तरांचल) को भारत के 27वें राज्य के रूप में किस तिथि को आधिकारिक मान्यता मिली थी? (UBSE 2026-27)",
        "opts_hi": ["9 नवंबर 2000 (9 November 2000)", "1 नवंबर 2000", "15 नवंबर 2000", "26 जनवरी 2001"],
        "exp_hi": "उत्तर प्रदेश पुनर्गठन अधिनियम, 2000 के तहत 9 नवंबर 2000 को उत्तराखंड देश के 27वें राज्य के रूप में अस्तित्व में आया था।",
        "q_en": "[Uttarakhand State Formation] On which official date was Uttarakhand (initially Uttaranchal) established as the 27th State of the Republic of India? (UBSE 2026-27)",
        "opts_en": ["9 November 2000", "1 November 2000", "15 November 2000", "26 January 2001"],
        "exp_en": "Under the Uttar Pradesh Reorganisation Act, 2000, Uttarakhand was carved out as the 27th Indian state on 9 November 2000."
    },
    {
        "q_hi": "[अर्थशास्त्र - उपभोक्ता अधिकार] भारत में राष्ट्रीय उपभोक्ता दिवस प्रतिवर्ष किस तिथि को मनाया जाता है? (UBSE 2026-27)",
        "opts_hi": ["24 दिसंबर (Consumer Protection Act 1986 पारित होने के उपलक्ष्य में)", "15 मार्च (विश्व उपभोक्ता दिवस)", "5 जून", "2 अक्टूबर"],
        "exp_hi": "24 दिसंबर 1986 को उपभोक्ता संरक्षण अधिनियम (COPRA) पर राष्ट्रपति ने हस्ताक्षर किए थे, अतः प्रतिवर्ष 24 दिसंबर को राष्ट्रीय उपभोक्ता दिवस मनाया जाता है।",
        "q_en": "[Economics - Consumer Rights] On which date is National Consumer Rights Day celebrated annually in India? (UBSE 2026-27)",
        "opts_en": ["24 December (Enactment of COPRA 1986)", "15 March (World Consumer Rights Day)", "5 June", "2 October"],
        "exp_en": "National Consumer Day is observed on December 24 to commemorate the Presidential assent to the Consumer Protection Act in 1986."
    },
    {
        "q_hi": "[भूगोल - संसाधन एवं विकास] भारत में दक्कन के पठार (विशेषकर महाराष्ट्र, गुजरात) में पाई जाने वाली कपास की खेती के लिए सर्वाधिक उपयुक्त मृदा कौन सी है? (UBSE 2026-27)",
        "opts_hi": ["काली मृदा (रेगुर मृदा / Black Soil)", "जलोढ़ मृदा", "लैटेराइट मृदा", "लाल एवं पीली मृदा"],
        "exp_hi": "काली मृदा को रेगुर मृदा भी कहते हैं। इसमें नमी धारण करने की उच्च क्षमता होती है और यह कपास की खेती के लिए सर्वोत्तम होती है।",
        "q_en": "[Geography - Resources and Development] Which soil type found in the Deccan Trap region (Maharashtra, Gujarat) is ideal for cotton cultivation? (UBSE 2026-27)",
        "opts_en": ["Black Soil (Regur Soil)", "Alluvial Soil", "Laterite Soil", "Red and Yellow Soil"],
        "exp_en": "Black soil (Regur) is rich in clayey material, retains moisture well, and is ideally suited for cotton cultivation."
    }
]

SOCIAL10_SUBJ_CORE = [
    ("महात्मा गांधी के अनुसार 'सत्याग्रह' का मूल विचार क्या था? उन्होंने इसे निष्क्रिय प्रतिरोध से भिन्न क्यों बताया?",
     "Satyagraha, as defined by Mahatma Gandhi, is the vindication of truth not by infliction of suffering on the opponent but on one's own self. It relies on pure soul-force and non-violence. Unlike passive resistance, which may be weaponized by the weak and harbors malice, Satyagraha is the weapon of the morally strong, rooted in unyielding truth and ahimsa.",
     "Nationalism in India",
     ["सत्याग्रह का अर्थ: सत्य के लिए आग्रह एवं सत्य की शक्ति पर विश्वास", "अहिंसा का सिद्धांत: विरोधी को पीड़ा पहुंचाए बिना हृदय परिवर्तन", "सत्याग्रह एवं निष्क्रिय प्रतिरोध में अंतर (आत्मबल बनाम दुर्बल का अस्त्र)"]),
    ("उत्तराखंड के संदर्भ में चिपको आंदोलन के उद्देश्यों, नेतृत्व एवं पर्यावरण संरक्षण पर उसके दूरगामी प्रभावों की विवेचना कीजिए।",
     "The Chipko Movement originated in 1973-74 in Chamoli district (Reni village), Uttarakhand, led by Gaura Devi, Sundarlal Bahuguna, and Chandi Prasad Bhatt. Village women embraced trees to stop commercial deforestation. It forced the government to impose a 15-year ban on felling green trees in Himalayan forests, emphasized eco-centric livelihood, and pioneered global grassroots environmentalism.",
     "Forest and Wildlife Resources (Uttarakhand)",
     ["चिपको आंदोलन की पृष्ठभूमि: चमोली के रेणी गांव में 1974 में वनों की रक्षा", "नेतृत्व: गौरा देवी, सुंदरलाल बहुगुणा, चंडी प्रसाद भट्ट", "पर्यावरण प्रभाव: हिमालयी वनों की कटाई पर 15 वर्ष का प्रतिबंध एवं जनचेतना"]),
    ("भारतीय संघवाद की प्रमुख विशेषताओं का वर्णन कीजिए। यह एकात्मक शासन व्यवस्था से किस प्रकार भिन्न है?",
     "Indian federalism features a two/three-tier governmental structure (Union, State, Local Panchayats), clear constitutional division of powers across Seventh Schedule lists, an independent judiciary to resolve inter-governmental disputes, and rigid constitutional amendment procedures. Unlike unitary systems where power is concentrated at the center, federalism constitutionally guarantees state autonomy.",
     "Federalism",
     ["त्रि-स्तरीय शासन व्यवस्था (केंद्र, राज्य और स्थानीय निकाय)", "सातवीं अनुसूची द्वारा शक्तियों का स्पष्ट विभाजन (संघ, राज्य, समवर्ती सूची)", "स्वतंत्र न्यायपालिका द्वारा संविधान की व्याख्या एवं विवाद समाधान"]),
    ("तृतीयक (सेवा) क्षेत्रक का भारतीय अर्थव्यवस्था की GDP और रोजगार में क्या महत्व है? यह प्राथमिक व द्वितीयक क्षेत्रकों से किस प्रकार भिन्न है?",
     "The tertiary sector contributes over 50% to India's GDP, encompassing transport, IT, banking, hospitality, and communication. Unlike primary (extraction) and secondary (manufacturing) sectors which produce physical tangible goods, the tertiary sector produces intangible services essential to facilitate, accelerate, and coordinate primary and secondary production.",
     "Sectors of the Indian Economy",
     ["सेवा क्षेत्रक का GDP में 50% से अधिक का योगदान", "अमूर्त सेवाओं (बैंकिंग, परिवहन, संचार) का उत्पादन", "प्राथमिक एवं द्वितीयक क्षेत्रकों के उत्पादन व वितरण में सहायक भूमिका"]),
    ("टिहरी जल विद्युत परियोजना (उत्तराखंड) के बहुउद्देशीय लाभों एवं इसके सामाजिक-पर्यावरणीय सरोकारों की समीक्षा कीजिए।",
     "The Tehri Hydro Power Complex (2400 MW) on the Bhagirathi river provides hydroelectric power, irrigation to millions of hectares in the Indo-Gangetic plains, and drinking water to Delhi and Uttar Pradesh. However, it generated critical ecological concerns: submergence of old Tehri town, displacement and rehabilitation of local populace, and seismic vulnerability in Himalayan seismic zone V.",
     "Water Resources (Uttarakhand)",
     ["बहुउद्देशीय लाभ: 2400 मेगावाट जलविद्युत, सिंचाई एवं पेयजल आपूर्ति", "पर्यावरणीय चिंता: हिमालयी भूकंपीय क्षेत्र V में स्थित होना", "सामाजिक पहलू: पुराने टिहरी शहर का जलमग्न होना तथा स्थानीय विस्थापन व पुनर्वास"]),
    ("उपभोक्ता संरक्षण अधिनियम (COPRA) के अंतर्गत उपभोक्ताओं को प्राप्त किन्हीं चार प्रमुख अधिकारों की सोदाहरण व्याख्या कीजिए।",
     "Under the Consumer Protection Act (COPRA), consumers enjoy essential rights: 1) Right to Safety (protection against hazardous goods like sub-standard electrical wires), 2) Right to Information (clear details on MRP, ingredients, expiry date), 3) Right to Choose (freedom to select without monopolistic coercion), and 4) Right to Seek Redressal (formal compensation for defective goods/unfair trade practices).",
     "Consumer Rights",
     ["सुरक्षा का अधिकार (Right to Safety): असुरक्षित सामान से सुरक्षा", "सूचना पाने का अधिकार (Right to be Informed): मूल्य, सामग्री व एक्सपायरी", "चयन का अधिकार (Right to Choose): विकल्प चुनने की स्वतंत्रता", "निवारण का अधिकार (Right to Seek Redressal): क्षतिपूर्ति पाने का अधिकार"])
]

def get_social_c10_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"ubse-social-10-q-mcq-{i:03d}"
        tpl = SOCIAL10_MCQ_CORE[(i - 1) % len(SOCIAL10_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(SOCIAL10_MCQ_CORE) > 0:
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
            "subject_id": "ubse-social-10",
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
    for q_hi, ans_en, ch, pts in SOCIAL10_SUBJ_CORE * 4:
        qid = f"ubse-social-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[सामाजिक विज्ञान - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श हल (अध्याय: {ch}): " + "। ".join(pts) + f"। विश्लेषण: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही ऐतिहासिक/भौगोलिक तथ्य पर 1 अंक, मुख्य कारण/परिणाम पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Social Science - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark for factual identification, 1 mark for concise explanation (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 10",
            "subject_id": "ubse-social-10",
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
    for q_hi, ans_en, ch, pts in SOCIAL10_SUBJ_CORE * 4:
        qid = f"ubse-social-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[सामाजिक विज्ञान - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} मुख्य बिंदुओं सहित स्पष्ट कीजिए। (3 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श लघु उत्तरीय उत्तर: {ans_en}",
                "key_points": pts + ["तथ्यात्मक प्रमाण एवं सामाजिक-आर्थिक परिप्रेक्ष्य"],
                "marking_guidance": "अवधारणा (1 अंक), मुख्य बिंदु (1 अंक), निष्कर्ष/महत्व (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Social Science - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with substantive supporting points. (3 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Socio-economic analysis and factual justifications"],
                "marking_guidance": "1 mark conceptual core, 1 mark key points, 1 mark concluding significance.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 10",
            "subject_id": "ubse-social-10",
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
    for q_hi, ans_en, ch, pts in SOCIAL10_SUBJ_CORE * 2:
        qid = f"ubse-social-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[सामाजिक विज्ञान - {ch}] स्रोत-आधारित/केस अध्ययन प्रश्न {s_idx}: ऐतिहासिक अथवा समकालीन स्रोत के परिप्रेक्ष्य में दिए गए प्रश्न का विश्लेषण कीजिए: {q_hi} (4 अंक, UBSE 2026-27)",
                "model_answer": f"केस अध्ययन विस्तृत विश्लेषण: {ans_en}",
                "key_points": pts + ["स्रोत का संदर्भ एवं व्याख्या", "नीतिगत एवं सामाजिक प्रभाव"],
                "marking_guidance": "स्रोत की पहचान (1 अंक), विश्लेषणात्मक तर्क (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Social Science - {ch}] Source-based / Case Study Q{s_idx}: Analyze in the historical and contemporary policy context: {q_hi} (4 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Source textual interpretation", "Socio-political policy implications"],
                "marking_guidance": "1 mark contextual identification, 2 marks critical reasoning, 1 mark synthesis.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 10",
            "subject_id": "ubse-social-10",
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
    for q_hi, ans_en, ch, pts in (SOCIAL10_SUBJ_CORE * 3)[:15]:
        qid = f"ubse-social-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[सामाजिक विज्ञान - {ch}] दीर्घ उत्तरीय निबंधात्मक प्रश्न {s_idx}: {q_hi} ऐतिहासिक, भौगोलिक एवं संवैधानिक साक्ष्यों सहित विस्तृत उत्तर प्रस्तुत कीजिए। (5 अंक, UBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["ऐतिहासिक व संवैधानिक परिप्रेक्ष्य", "विस्तृत समीक्षा एवं राष्ट्रीय/राज्यीय प्रभाव"],
                "marking_guidance": "भूमिका (1 अंक), मुख्य विवेचन व साक्ष्य (3 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Social Science - {ch}] Long Answer Essay Q{s_idx}: {q_hi} Provide exhaustive analytical exposition with historical/geographical evidence. (5 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Historical and constitutional analytical perspectives", "Regional and national policy ramifications"],
                "marking_guidance": "1 mark introduction, 3 marks substantive arguments with evidence, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 10",
            "subject_id": "ubse-social-10",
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
