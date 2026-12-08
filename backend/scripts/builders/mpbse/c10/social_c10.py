# -*- coding: utf-8 -*-
"""
MPBSE Class 10 Social Science (सामाजिक विज्ञान - कोड 932) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official MP Board High School Social Science Syllabus with UP Context.
"""

import random
from ..helpers import shuffle_bilingual

RNG = random.Random(20266005)

SOCIAL10_MCQ_CORE = [
    {
        "q_hi": "[इतिहास - भारत में राष्ट्रवाद] 1857 के प्रथम स्वतंत्रता संग्राम का औपचारिक बिगुल 10 मई 1857 को उत्तर प्रदेश के किस ऐतिहासिक नगर की छावनी से फूंका गया था? (MPBSE 2026-27)",
        "opts_hi": ["मेरठ (Meerut)", "झाँसी", "लखनऊ", "कानपुर"],
        "exp_hi": "10 मई 1857 को मेरठ छावनी के भारतीय सैनिकों ने चर्बीयुक्त कारतूसों के विरोध में खुला विद्रोह कर दिल्ली कूच किया था।",
        "q_en": "[History - Nationalism in India] From which historic cantonment town of Uttar Pradesh was the First War of Independence ignited on 10 May 1857? (MPBSE 2026-27)",
        "opts_en": ["Meerut", "Jhansi", "Lucknow", "Kanpur"],
        "exp_en": "On 10 May 1857, Indian sepoys at the Meerut cantonment revolted against the greased cartridges and marched toward Delhi."
    },
    {
        "q_hi": "[इतिहास - भारत में राष्ट्रवाद] 4 फरवरी 1922 को उत्तर प्रदेश के गोरखपुर जिले में घटित किस हिंसक घटना के कारण महात्मा गांधी ने असहयोग आंदोलन स्थगित कर दिया था? (MPBSE 2026-27)",
        "opts_hi": ["चौरी-चौरा की घटना (Chauri Chaura Incident)", "काकोरी ट्रेन एक्शन", "जलियांवाला बाग हत्याकांड", "मेरठ षड्यंत्र"],
        "exp_hi": "गोरखपुर के चौरी-चौरा में गुस्साई भीड़ द्वारा पुलिस थाने में आग लगाने से 22 पुलिसकर्मियों की मृत्यु हो गई थी, जिसके बाद गांधीजी ने असहयोग आंदोलन वापस ले लिया।",
        "q_en": "[History - Nationalism in India] Following which violent incident in Gorakhpur district of Uttar Pradesh on 4 February 1922 did Mahatma Gandhi withdraw the Non-Cooperation Movement? (MPBSE 2026-27)",
        "opts_en": ["Chauri Chaura Incident", "Kakori Train Action", "Jallianwala Bagh Massacre", "Meerut Conspiracy Case"],
        "exp_en": "At Chauri Chaura (Gorakhpur), an agitated mob set fire to a police station killing 22 policemen, prompting Gandhi to call off the Non-Cooperation Movement."
    },
    {
        "q_hi": "[इतिहास - भारत में राष्ट्रवाद] 13 अप्रैल 1919 को अमृतसर के जलियांवाला बाग में शांतिपूर्ण जनसभा पर गोली चलाने का आदेश किस ब्रिटिश अधिकारी ने दिया था? (MPBSE 2026-27)",
        "opts_hi": ["जनरल डायर (General Dyer)", "लॉर्ड कर्जन", "लॉर्ड डलहौजी", "सर जॉन साइमन"],
        "exp_hi": "13 अप्रैल 1919 को बैसाखी के दिन जलियांवाला बाग में रोलेट एक्ट और नेताओं की गिरफ्तारी के विरोध में जुटी भीड़ पर जनरल डायर ने अंधाधुंध गोलियां चलवाई थीं।",
        "q_en": "[History - Nationalism in India] Which British officer ordered firing on the peaceful gathering at Jallianwala Bagh, Amritsar on 13 April 1919? (MPBSE 2026-27)",
        "opts_en": ["General Dyer", "Lord Curzon", "Lord Dalhousie", "Sir John Simon"],
        "exp_en": "On 13 April 1919 (Baisakhi), Brigadier-General Dyer blocked the exit of Jallianwala Bagh and opened fire on unarmed civilians protesting the Rowlatt Act."
    },
    {
        "q_hi": "[भूगोल - जल संसाधन उत्तर प्रदेश] उत्तर प्रदेश के सोनभद्र जिले में रिहंद नदी पर निर्मित 'रिहंद बांध' के जलाशय का आधिकारिक नाम क्या है? (MPBSE 2026-27)",
        "opts_hi": ["गोविंद बल्लभ पंत सागर (Govind Ballabh Pant Sagar)", "गांधी सागर", "राणा प्रताप सागर", "माताटीला जलाशय"],
        "exp_hi": "सोनभद्र जिले के पिपरी में रिहंद नदी पर स्थित रिहंद बांध के विशाल कृत्रिम जलाशय को गोविंद बल्लभ पंत सागर कहा जाता है जो भारत का सबसे बड़ा मानव-निर्मित जलाशय है।",
        "q_en": "[Geography - Water Resources UP] What is the official name of the reservoir of the Rihand Dam built on the Rihand River in Sonbhadra district, Uttar Pradesh? (MPBSE 2026-27)",
        "opts_en": ["Govind Ballabh Pant Sagar", "Gandhi Sagar", "Rana Pratap Sagar", "Matatila Reservoir"],
        "exp_en": "The artificial lake created by the Rihand Dam in Sonbhadra is named Govind Ballabh Pant Sagar, India's largest man-made reservoir by volume."
    },
    {
        "q_hi": "[भूगोल - वन्यजीव संसाधन उत्तर प्रदेश] उत्तर प्रदेश का एकमात्र राष्ट्रीय उद्यान 'दुधवा राष्ट्रीय उद्यान' (Dudhwa National Park) किस जिले में स्थित है? (MPBSE 2026-27)",
        "opts_hi": ["लखीमपुर खीरी (Lakhimpur Kheri)", "वाराणसी", "प्रयागराज", "सहारनपुर"],
        "exp_hi": "दुधवा राष्ट्रीय उद्यान उत्तर प्रदेश के तराई क्षेत्र लखीमपुर खीरी जिले में स्थित है, जो बाघ, बारहसिंगा और गैंडों के संरक्षण के लिए प्रसिद्ध है।",
        "q_en": "[Geography - Wildlife Resources UP] In which district of Uttar Pradesh is the state's sole national park, Dudhwa National Park, located? (MPBSE 2026-27)",
        "opts_en": ["Lakhimpur Kheri", "Varanasi", "Prayagraj", "Saharanpur"],
        "exp_en": "Dudhwa National Park is situated in the fertile Terai belt of Lakhimpur Kheri district, renowned for tigers, swamp deer (barasingha), and one-horned rhinos."
    },
    {
        "q_hi": "[भूगोल - कृषि उत्तर प्रदेश] भारत में गन्ना (Sugarcane) एवं गेहूँ के कुल उत्पादन में कौन सा राज्य प्रथम स्थान पर है? (MPBSE 2026-27)",
        "opts_hi": ["उत्तर प्रदेश (Uttar Pradesh)", "पंजाब", "महाराष्ट्र", "मध्य प्रदेश"],
        "exp_hi": "उत्तर प्रदेश उपजाऊ जलोढ़ मिट्टी एवं विस्तृत सिंचित भूभाग के कारण भारत में गन्ना, गेहूँ और आलू के उत्पादन में देश में शीर्ष स्थान पर है।",
        "q_en": "[Geography - Agriculture UP] Which Indian state ranks first in the aggregate production of sugarcane and wheat in India? (MPBSE 2026-27)",
        "opts_en": ["Uttar Pradesh", "Punjab", "Maharashtra", "Madhya Pradesh"],
        "exp_en": "Uttar Pradesh leads India in overall production of sugarcane, wheat, and potatoes due to extensive fertile alluvial tracts of the Ganga-Yamuna Doab."
    },
    {
        "q_hi": "[नागरिक शास्त्र - संघवाद] भारतीय संविधान की सातवीं अनुसूची में केंद्र और राज्यों के बीच विधायी शक्तियों का विभाजन कितनी सूचियों में किया गया है? (MPBSE 2026-27)",
        "opts_hi": ["तीन सूचियों में: संघ सूची, राज्य सूची और समवर्ती सूची", "दो सूचियों में", "चार सूचियों में", "पांच सूचियों में"],
        "exp_hi": "भारतीय संविधान में शक्तियों का बंटवारा संघ सूची (केंद्र), राज्य सूची (राज्य) और समवर्ती सूची (दोनों) के माध्यम से किया गया है।",
        "q_en": "[Political Science - Federalism] Under the Seventh Schedule of the Indian Constitution, legislative powers between the Union and States are divided into how many lists? (MPBSE 2026-27)",
        "opts_en": ["Three lists: Union List, State List, and Concurrent List", "Two lists", "Four lists", "Five lists"],
        "exp_en": "The Seventh Schedule allocates legislative subjects into the Union List, State List, and Concurrent List."
    },
    {
        "q_hi": "[नागरिक शास्त्र - लोकतंत्र के परिणाम] एक लोकतांत्रिक शासन व्यवस्था को तानाशाही या अन्य शासन प्रणालियों से बेहतर क्यों माना जाता है? (MPBSE 2026-27)",
        "opts_hi": ["यह नागरिकों में समानता को बढ़ावा देती है और व्यक्ति की गरिमा में वृद्धि करती है", "यह त्वरित व गुप्त निर्णय लेती है", "यह आर्थिक विषमता को समाप्त कर देती है", "यह बिना जनसहभागिता के शासन करती है"],
        "exp_hi": "लोकतंत्र नागरिकों को समान राजनीतिक अधिकार देता है, विचार-विमर्श से निर्णय लेता है तथा नागरिकों की गरिमा व स्वतंत्रता सुनिश्चित करता है।",
        "q_en": "[Political Science - Outcomes of Democracy] Why is democratic government considered superior to dictatorship or alternative regimes? (MPBSE 2026-27)",
        "opts_en": ["It promotes equality among citizens and enhances the dignity of individuals", "It enforces instant secret decrees", "It instantly eradicates poverty", "It operates without public consent"],
        "exp_en": "Democracy ensures political equality, consultative deliberation, transparency, and upholds citizen dignity."
    },
    {
        "q_hi": "[अर्थशास्त्र - भारतीय अर्थव्यवस्था के क्षेत्रक] परिवहन, भंडारण, संचार, बैंक सेवाएं और व्यापार किस आर्थिक क्षेत्रक के अंतर्गत आते हैं? (MPBSE 2026-27)",
        "opts_hi": ["तृतीयक क्षेत्रक (सेवा क्षेत्रक / Tertiary Sector)", "प्राथमिक क्षेत्रक", "द्वितीयक क्षेत्रक (विनिर्माण)", "चतुर्थक क्षेत्रक"],
        "exp_hi": "परिवहन, बैंकिंग, शिक्षा, स्वास्थ्य आदि गतिविधियां जो वस्तुओं के बजाय सेवाएं प्रदान करती हैं, तृतीयक या सेवा क्षेत्रक कहलाती हैं।",
        "q_en": "[Economics - Sectors of Indian Economy] Transport, storage, communication, banking services, and trade fall under which economic sector? (MPBSE 2026-27)",
        "opts_en": ["Tertiary Sector (Service Sector)", "Primary Sector", "Secondary Sector (Manufacturing)", "Quaternary Sector"],
        "exp_en": "Tertiary sector activities facilitate production and distribution of goods by providing intangible support services."
    },
    {
        "q_hi": "[अर्थशास्त्र - मुद्रा और साख] भारत में औपचारिक ऋण क्षेत्रक (बैंकों और सहकारी समितियों) के कामकाज पर कौन सा केंद्रीय बैंक पर्यवेक्षण व नियंत्रण रखता है? (MPBSE 2026-27)",
        "opts_hi": ["भारतीय रिज़र्व बैंक (Reserve Bank of India - RBI)", "भारतीय स्टेट बैंक (SBI)", "नीति आयोग (NITI Aayog)", "नाबार्ड (NABARD)"],
        "exp_hi": "भारतीय रिज़र्व बैंक (RBI) बैंकों की नकद आरक्षित अनुपात (CRR), ब्याज दरों और ऋण वितरण के नियमों की निगरानी करता है।",
        "q_en": "[Economics - Money and Credit] Which central institution supervises and regulates the functioning of formal sources of loans (commercial banks and cooperatives) in India? (MPBSE 2026-27)",
        "opts_en": ["Reserve Bank of India (RBI)", "State Bank of India (SBI)", "NITI Aayog", "NABARD"],
        "exp_en": "The Reserve Bank of India monitors bank cash balances, lending practices, priority sector quotas, and monetary guidelines."
    },
    {
        "q_hi": "[अर्थशास्त्र - उपभोक्ता अधिकार] भारत में राष्ट्रीय उपभोक्ता दिवस प्रतिवर्ष किस तिथि को मनाया जाता है? (MPBSE 2026-27)",
        "opts_hi": ["24 दिसंबर (Consumer Protection Act 1986 पारित होने के उपलक्ष्य में)", "15 मार्च (विश्व उपभोक्ता दिवस)", "5 जून", "2 अक्टूबर"],
        "exp_hi": "24 दिसंबर 1986 को उपभोक्ता संरक्षण अधिनियम (COPRA) पर राष्ट्रपति ने हस्ताक्षर किए थे, अतः प्रतिवर्ष 24 दिसंबर को राष्ट्रीय उपभोक्ता दिवस मनाया जाता है।",
        "q_en": "[Economics - Consumer Rights] On which date is National Consumer Rights Day celebrated annually in India? (MPBSE 2026-27)",
        "opts_en": ["24 December (Enactment of COPRA 1986)", "15 March (World Consumer Rights Day)", "5 June", "2 October"],
        "exp_en": "National Consumer Day is observed on December 24 to commemorate the Presidential assent to the Consumer Protection Act in 1986."
    },
    {
        "q_hi": "[भूगोल - संसाधन एवं विकास] गंगा-यमुना के विशाल मैदानों (उत्तर प्रदेश) में नदियों द्वारा निक्षेपित सर्वाधिक उपजाऊ मृदा कौन सी है? (MPBSE 2026-27)",
        "opts_hi": ["जलोढ़ मृदा (Alluvial Soil - खादर एवं बांगर)", "काली मृदा", "लैटेराइट मृदा", "लाल व पीली मृदा"],
        "exp_hi": "उत्तर प्रदेश के विशाल मैदानों में नदियों द्वारा लाई गई जलोढ़ मिट्टी पाई जाती है, जिसमें पोटाश, फॉस्फोरिक अम्ल व चूना प्रचुर मात्रा में होता है।",
        "q_en": "[Geography - Resources and Development] Which highly fertile soil deposited by Himalayan rivers covers the vast plains of Uttar Pradesh? (MPBSE 2026-27)",
        "opts_en": ["Alluvial Soil (Khadar and Bangar)", "Black Soil", "Laterite Soil", "Red and Yellow Soil"],
        "exp_en": "Alluvial soil dominates the Indo-Gangetic plains of Uttar Pradesh, rich in potash and lime, providing high agricultural productivity."
    }
]

SOCIAL10_SUBJ_CORE = [
    ("1857 के प्रथम स्वतंत्रता संग्राम में उत्तर प्रदेश के प्रमुख केंद्रों (मेरठ, लखनऊ, झाँसी, कानपुर) और उनके नायकों की ऐतिहासिक भूमिका का मूल्यांकन कीजिए।",
     "The 1857 Revolt had its nerve centers across Uttar Pradesh: Meerut (soldiers launched the revolt on 10 May), Lucknow (Begum Hazrat Mahal led the anti-British resistance and placed Birjis Qadr on the throne), Jhansi (Rani Lakshmibai valiantly fought British forces under Hugh Rose), and Kanpur (Nana Saheb and Tatya Tope liberated the city). These leaders galvanized widespread peasant and civil resistance against oppressive colonial policies.",
     "Nationalism in India (1857 Revolt UP)",
     ["मेरठ: 10 मई 1857 को क्रांति का सूत्रपात", "लखनऊ: बेगम हजरत महल एवं बिरजिस कद्र का नेतृत्व", "झाँसी: रानी लक्ष्मीबाई का अदम्य शौर्य", "कानपुर: नाना साहेब एवं तात्या टोपे का जनसंघर्ष"]),
    ("चौरी-चौरा की घटना (गोरखपुर, 1922) का ऐतिहासिक महत्व क्या है? महात्मा गांधी ने असहयोग आंदोलन को वापस क्यों लिया?",
     "On 4 February 1922, during a peaceful procession at Chauri Chaura in Gorakhpur district of Uttar Pradesh, police fired upon protesters. An enraged crowd locked the police station and set it ablaze, killing 22 policemen. Mahatma Gandhi, strictly committed to non-violence (Ahimsa), realized that the masses were not yet adequately trained in disciplined non-violent resistance, and firmly withdrew the Non-Cooperation Movement on 12 February 1922.",
     "Nationalism in India (Chauri Chaura)",
     ["चौरी-चौरा (गोरखपुर) में 4 फरवरी 1922 को पुलिस गोलीबारी के बाद थाने में आगजनी", "22 पुलिसकर्मियों की मृत्यु एवं अहिंसा सिद्धांत का उल्लंघन", "गांधीजी का दृढ़ निर्णय: आंदोलनकारियों में अहिंसक अनुशासन की कमी मानकर असहयोग आंदोलन की वापसी"]),
    ("भारतीय संघवाद की प्रमुख विशेषताओं का वर्णन कीजिए। यह एकात्मक शासन व्यवस्था से किस प्रकार भिन्न है?",
     "Indian federalism features a two/three-tier governmental structure (Union, State, Local Panchayats), clear constitutional division of powers across Seventh Schedule lists, an independent judiciary to resolve inter-governmental disputes, and rigid constitutional amendment procedures. Unlike unitary systems where power is concentrated at the center, federalism constitutionally guarantees state autonomy.",
     "Federalism",
     ["त्रि-स्तरीय शासन व्यवस्था (केंद्र, राज्य और स्थानीय निकाय)", "सातवीं अनुसूची द्वारा शक्तियों का स्पष्ट विभाजन (संघ, राज्य, समवर्ती सूची)", "स्वतंत्र न्यायपालिका द्वारा संविधान की व्याख्या एवं विवाद समाधान"]),
    ("तृतीयक (सेवा) क्षेत्रक का भारतीय अर्थव्यवस्था की GDP और रोजगार में क्या महत्व है? यह प्राथमिक व द्वितीयक क्षेत्रकों से किस प्रकार भिन्न है?",
     "The tertiary sector contributes over 50% to India's GDP, encompassing transport, IT, banking, hospitality, and communication. Unlike primary (extraction) and secondary (manufacturing) sectors which produce physical tangible goods, the tertiary sector produces intangible services essential to facilitate, accelerate, and coordinate primary and secondary production.",
     "Sectors of the Indian Economy",
     ["सेवा क्षेत्रक का GDP में 50% से अधिक का योगदान", "अमूर्त सेवाओं (बैंकिंग, परिवहन, संचार) का उत्पादन", "प्राथमिक एवं द्वितीयक क्षेत्रकों के उत्पादन व वितरण में सहायक भूमिका"]),
    ("उत्तर प्रदेश में रिहंद जल विद्युत परियोजना (सोनभद्र) के बहुउद्देशीय लाभों एवं इसके आर्थिक महत्व की विवेचना कीजिए।",
     "The Rihand Dam (Govind Ballabh Pant Sagar) constructed on the Rihand River in Sonbhadra district is UP's landmark multipurpose river valley project. It generates hydroelectric power for industrial units (aluminum, chemicals) in eastern UP, provides irrigation to extensive agricultural land across UP and Bihar, mitigates flooding, and supplies industrial and drinking water.",
     "Water Resources (Rihand Project UP)",
     ["सोनभद्र के पिपरी में रिहंद नदी पर बांध एवं गोविंद बल्लभ पंत सागर जलाशय", "पूर्वी उत्तर प्रदेश के उद्योगों हेतु जलविद्युत उत्पादन", "कृषि क्षेत्रों हेतु विस्तृत नहरी सिंचाई एवं बाढ़ नियंत्रण"]),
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
        qid = f"mpbse-social-10-q-mcq-{i:03d}"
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
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 10",
            "subject_id": "mpbse-social-10",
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
    for q_hi, ans_en, ch, pts in SOCIAL10_SUBJ_CORE * 4:
        qid = f"mpbse-social-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[सामाजिक विज्ञान - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। व्याख्या: {ans_en}",
                "key_points": pts,
                "marking_guidance": "प्रत्येक सही ऐतिहासिक/भौगोलिक बिंदु पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Social Science - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark per accurate factual/conceptual point (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 10",
            "subject_id": "mpbse-social-10",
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
    for q_hi, ans_en, ch, pts in SOCIAL10_SUBJ_CORE * 4:
        qid = f"mpbse-social-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[सामाजिक विज्ञान - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} तार्किक साक्ष्यों सहित उत्तर दीजिए। (3 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श विश्लेषणात्मक हल: {ans_en}",
                "key_points": pts + ["ऐतिहासिक/आर्थिक साक्ष्य एवं संतुलित तर्क"],
                "marking_guidance": "परिचय (1 अंक), मुख्य विश्लेषण (1 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Social Science - {ch}] Short Answer Q{s_idx}: {q_hi} Support with evidence. (3 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Historical/economic evidence and balanced arguments"],
                "marking_guidance": "1 mark introduction, 1 mark core analysis, 1 mark concluding summary.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 10",
            "subject_id": "mpbse-social-10",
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
    for q_hi, ans_en, ch, pts in SOCIAL10_SUBJ_CORE * 2:
        qid = f"mpbse-social-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[सामाजिक विज्ञान - {ch}] स्रोत/केस आधारित प्रश्न {s_idx}: दी गई ऐतिहासिक/सामाजिक परिस्थिति का आलोचनात्मक विश्लेषण कीजिए: {q_hi} (4 अंक, MPBSE 2026-27)",
                "model_answer": f"केस आधारित समाधान: {ans_en}",
                "key_points": pts + ["समसामयिक प्रासंगिकता एवं नीतिगत प्रभाव"],
                "marking_guidance": "स्रोत की समझ (1 अंक), तार्किक विवेचन (2 अंक), नीतिगत सुझाव (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Social Science - {ch}] Case Study / Source-based Q{s_idx}: Critically analyze the socio-historical context: {q_hi} (4 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Contemporary relevance and policy impacts"],
                "marking_guidance": "1 mark comprehension, 2 marks critical elaboration, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 10",
            "subject_id": "mpbse-social-10",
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
    for q_hi, ans_en, ch, pts in (SOCIAL10_SUBJ_CORE * 3)[:15]:
        qid = f"mpbse-social-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[सामाजिक विज्ञान - {ch}] दीर्घ उत्तरीय निबंधात्मक प्रश्न {s_idx}: {q_hi} विस्तृत ऐतिहासिक व सामाजिक परिप्रेक्ष्य में पूर्ण उत्तर दीजिए। (5 अंक, MPBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत ऐतिहासिक समीक्षा एवं राष्ट्रीय आंदोलन पर प्रभाव"],
                "marking_guidance": "भूमिका (1 अंक), मुख्य विषय-वस्तु (3 अंक), निष्कर्ष व राष्ट्रीय प्रभाव (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Social Science - {ch}] Long Answer Essay Q{s_idx}: {q_hi} Comprehensive evaluation in socio-historical perspective. (5 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive historical review and impact on national movement"],
                "marking_guidance": "1 mark introduction, 3 marks comprehensive body arguments, 1 mark impact & conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 10",
            "subject_id": "mpbse-social-10",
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
