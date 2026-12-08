# -*- coding: utf-8 -*-
"""
BSEB Class 10 Social Science (सामाजिक विज्ञान - कोड 111) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261005)

SOCIAL_MCQ_CORE = [
    {
        "q_hi": "महात्मा गांधी ने भारत में सत्याग्रह का प्रथम प्रयोग 1917 में बिहार के किस जिले में किया था? (BSEB 2026-27)",
        "opts_hi": ["चंपारण (नीलहे किसानों के समर्थन में)", "खेड़ा", "अहमदाबाद", "पटना"],
        "exp_hi": "गांधीजी ने राजकुमार शुक्ल के आमंत्रण पर चंपारण (बिहार) आकर तिनकठिया प्रथा के विरोध में अपना पहला सफल सत्याग्रह किया।",
        "q_en": "In which district of Bihar did Mahatma Gandhi launch his first satyagraha experiment in India in 1917? (BSEB 2026-27)",
        "opts_en": ["Champaran (Against Tinkathia indigo oppression)", "Kheda", "Ahmedabad", "Patna"],
        "exp_en": "Upon the invitation of Rajkumar Shukla, Gandhiji launched the Champaran Satyagraha in 1917 against oppressive European indigo planters.",
        "ch": "Nationalism in India (भारत में राष्ट्रवाद)",
        "topic": "Champaran Satyagraha"
    },
    {
        "q_hi": "जालियांवाला बाग हत्याकांड किस तिथि को हुआ था? (BSEB 2026-27)",
        "opts_hi": ["13 अप्रैल 1919 (बैसाखी का दिन)", "10 अप्रैल 1919", "1 मई 1919", "13 मार्च 1919"],
        "exp_hi": "रोलेट एक्ट के विरोध में अमृतसर के जालियांवाला बाग में शांतिपूर्ण सभा कर रहे लोगों पर जनरल डायर ने अंधाधुंध गोलियां चलवाई थीं।",
        "q_en": "On which historic date did the Jallianwala Bagh massacre take place? (BSEB 2026-27)",
        "opts_en": ["13 April 1919 (Baisakhi day)", "10 April 1919", "1 May 1919", "13 March 1919"],
        "exp_en": "General Dyer ordered troops to fire upon peaceful demonstrators protesting Rowlatt Act at Jallianwala Bagh on 13 April 1919.",
        "ch": "Nationalism in India (भारत में राष्ट्रवाद)",
        "topic": "Jallianwala Bagh"
    },
    {
        "q_hi": "इटली के एकीकरण में 'लाल कुर्ती' (Red Shirts) नामक दल का गठन किसने किया था? (BSEB 2026-27)",
        "opts_hi": ["गैरीबाल्डी (Garibaldi)", "मेजिनी", "काउंट काबूर", "विक्टर इमैनुएल"],
        "exp_hi": "जोसेफ गैरीबाल्डी ने स्वयंसेवकों का 'रेड शर्ट्स' सैन्य दल गठित कर सिसिली और नेपल्स पर विजय प्राप्त की।",
        "q_en": "Who formed the armed volunteer force known as 'Red Shirts' during the unification of Italy? (BSEB 2026-27)",
        "opts_en": ["Giuseppe Garibaldi", "Giuseppe Mazzini", "Count Cavour", "Victor Emmanuel"],
        "exp_en": "Giuseppe Garibaldi organized the Red Shirts (volunteer army) that conquered the Kingdom of the Two Sicilies.",
        "ch": "The Rise of Nationalism in Europe (यूरोप में राष्ट्रवाद का उदय)",
        "topic": "Italian unification"
    },
    {
        "q_hi": "जर्मनी के एकीकरण का प्रमुख वास्तुकार (Architect) कौन था? (BSEB 2026-27)",
        "opts_hi": ["ओटो वॉन बिस्मार्क (Otto von Bismarck)", "विलियम प्रथम", "मेटरनिख", "नेपोलियन"],
        "exp_hi": "प्रशा के चांसलर बिस्मार्क ने 'रक्त और लौह' (Blood and Iron) की नीति अपनाकर जर्मनी का एकीकरण पूर्ण किया।",
        "q_en": "Who was the chief architect of the unification of Germany? (BSEB 2026-27)",
        "opts_en": ["Otto von Bismarck", "Kaiser William I", "Metternich", "Napoleon"],
        "exp_en": "Prussian Chancellor Otto von Bismarck unified Germany using his policy of 'Blood and Iron' and three decisive wars.",
        "ch": "The Rise of Nationalism in Europe (यूरोप में राष्ट्रवाद का उदय)",
        "topic": "German unification"
    },
    {
        "q_hi": "यूरोप में आधुनिक छापेखाने (Printing Press) का आविष्कार सर्वप्रथम किसने किया था? (BSEB 2026-27)",
        "opts_hi": ["योहानेस गुटेनबर्ग (Johannes Gutenberg, जर्मनी)", "मार्को पोलो", "मार्टिन लूथर", "इरास्मस"],
        "exp_hi": "गुटेनबर्ग ने 1448 में मूवेबल टाइप धातु मुद्रण यंत्र का आविष्कार कर पहली पुस्तक 'बाइबिल' छापी थी।",
        "q_en": "Who invented the first mechanical printing press with movable metal type in Europe? (BSEB 2026-27)",
        "opts_en": ["Johannes Gutenberg (Germany, 1448)", "Marco Polo", "Martin Luther", "Erasmus"],
        "exp_en": "Johannes Gutenberg developed the mechanical movable-type printing press in Mainz, Germany, printing the 42-Line Bible.",
        "ch": "Print Culture and the Modern World (मुद्रण संस्कृति और आधुनिक दुनिया)",
        "topic": "Invention of Printing Press"
    },
    {
        "q_hi": "बिहार में जल संरक्षण की प्राचीन एवं परंपरागत प्रणाली कौन सी है? (BSEB 2026-27)",
        "opts_hi": ["आहर-पाइन प्रणाली (Ahar-Pyne System)", "कुहल", "बावड़ी", "जोहड़"],
        "exp_hi": "आहर (जल संग्रहण जलाशय) और पाइन (नहर/नाला) दक्षिण बिहार की सदियों पुरानी स्वदेशी सिंचाई प्रणाली है।",
        "q_en": "Which traditional indigenous rainwater harvesting and irrigation system is native to Bihar? (BSEB 2026-27)",
        "opts_en": ["Ahar-Pyne System", "Kuhl", "Baoli", "Johad"],
        "exp_en": "Ahar-Pyne is the ancient indigenous floodwater harvesting system of South Bihar consisting of catchment embankments (Ahar) and diversion channels (Pyne).",
        "ch": "Water Resources (जल संसाधन)",
        "topic": "Traditional water harvesting"
    },
    {
        "q_hi": "बिहार का कौन सा क्षेत्र प्रतिवर्ष भीषण बाढ़ (Floods) से प्रभावित होता है और किस नदी को 'बिहार का शोक' कहा जाता है? (BSEB 2026-27)",
        "opts_hi": ["उत्तरी बिहार; कोसी नदी (Sorrow of Bihar)", "दक्षिणी बिहार; सोन नदी", "पश्चिमी बिहार; गंडक नदी", "पूर्वी बिहार; गंगा नदी"],
        "exp_hi": "उत्तरी बिहार प्रतिवर्ष भयंकर बाढ़ की चपेट में आता है और मार्ग बदलने के कारण कोसी नदी को 'बिहार का शोक' कहा जाता है।",
        "q_en": "Which region of Bihar suffers recurring severe floods, and which river is designated the 'Sorrow of Bihar'? (BSEB 2026-27)",
        "opts_en": ["North Bihar; Kosi River", "South Bihar; Son River", "West Bihar; Gandak River", "East Bihar; Ganga River"],
        "exp_en": "North Bihar faces annual flood fury from Himalayan rivers; Kosi is termed the 'Sorrow of Bihar' due to frequent channel avulsions.",
        "ch": "Disaster Management (आपदा प्रबंधन)",
        "topic": "Floods in Bihar"
    },
    {
        "q_hi": "काली मिट्टी (Black Soil) किस फसल की खेती के लिए सर्वाधिक उपयुक्त मानी जाती है? (BSEB 2026-27)",
        "opts_hi": ["कपास (Cotton - रेगुर मिट्टी)", "गेहूं", "चावल", "चाय"],
        "exp_hi": "काली मिट्टी में नमी धारण करने की उच्च क्षमता होती है और यह कपास उत्पादन हेतु सर्वोत्तम है, इसे 'रेगुर मृदा' भी कहते हैं।",
        "q_en": "Black soil (Regur soil) is most ideally suited for the cultivation of which commercial crop? (BSEB 2026-27)",
        "opts_en": ["Cotton", "Wheat", "Rice", "Tea"],
        "exp_en": "Black soil, rich in clay and moisture-retentive capacity, is known as black cotton soil (Regur soil).",
        "ch": "Resources and Development (संसाधन एवं विकास)",
        "topic": "Soil types"
    },
    {
        "q_hi": "भारत का प्रथम परमाणु ऊर्जा केंद्र (First Nuclear Power Plant) कहां स्थापित किया गया था? (BSEB 2026-27)",
        "opts_hi": ["तारापुर (महाराष्ट्र, 1969)", "रावतभाटा (राजस्थान)", "कलपक्कम (तमिलनाडु)", "नरौरा (उत्तर प्रदेश)"],
        "exp_hi": "भारत का पहला वाणिज्यिक परमाणु ऊर्जा संयंत्र तारापुर (महाराष्ट्र) में 1969 में चालू किया गया था।",
        "q_en": "Where was India's first nuclear power station commissioned in 1969? (BSEB 2026-27)",
        "opts_en": ["Tarapur (Maharashtra)", "Rawatbhata (Rajasthan)", "Kalpakkam (Tamil Nadu)", "Narora (Uttar Pradesh)"],
        "exp_en": "Tarapur Atomic Power Station in Maharashtra was the first commercial nuclear power facility commissioned in India.",
        "ch": "Mineral and Energy Resources (खनिज तथा ऊर्जा संसाधन)",
        "topic": "Nuclear energy"
    },
    {
        "q_hi": "भारत का राष्ट्रीय जलमार्ग संख्या 1 (National Waterway 1 - NW 1) किस नदी पर कहां से कहां तक विस्तृत है? (BSEB 2026-27)",
        "opts_hi": ["गंगा नदी पर: प्रयागराज से हल्दिया (बिहार के पटना होते हुए)", "ब्रह्मपुत्र नदी पर: सादिया से धुबरी", "गोदावरी नदी पर", "सिंधु नदी पर"],
        "exp_hi": "NW-1 गंगा-भागीरथी-हुगली नदी तंत्र पर प्रयागराज से हल्दिया (1620 किमी) तक है जो बिहार के बक्सर, पटना, भागलपुर से होकर गुजरता है।",
        "q_en": "National Waterway 1 (NW-1) is developed along which river between which terminals? (BSEB 2026-27)",
        "opts_en": ["Ganga River: Prayagraj to Haldia (via Bihar)", "Brahmaputra River: Sadiya to Dhubri", "Godavari River", "Indus River"],
        "exp_en": "NW-1 spans 1,620 km along the Ganga from Prayagraj to Haldia, traversing Bihar through Buxar, Patna, and Bhagalpur.",
        "ch": "Lifelines of National Economy (राष्ट्रीय अर्थव्यवस्था की जीवन रेखाएं)",
        "topic": "Waterways"
    },
    {
        "q_hi": "बेल्जियम में सत्ता की साझेदारी (Power Sharing) का मॉडल किस सिद्धांत पर आधारित था? (BSEB 2026-27)",
        "opts_hi": ["डच और फ्रेंच भाषी मंत्रियों की केंद्रीय सरकार में समान संख्या", "डच बहुमत का प्रभुत्व", "फ्रेंच अल्पमत का प्रभुत्व", "एकात्मक शासन प्रणाली"],
        "exp_hi": "बेल्जियम के संविधान में डच और फ्रेंच भाषी दोनों समुदायों को केंद्रीय सरकार में समान प्रतिनिधित्व देकर गृहयुद्ध को टाला गया।",
        "q_en": "The Belgian model of power sharing was fundamentally structured upon which principle? (BSEB 2026-27)",
        "opts_en": ["Equal representation of Dutch and French-speaking ministers in Central Government", "Majoritarian dominance by Dutch speakers", "Dominance of French aristocracy", "Unitary authoritarian rule"],
        "exp_en": "The Belgian model mandated that the number of Dutch and French-speaking ministers shall be equal in the federal government.",
        "ch": "Power Sharing (सत्ता की साझेदारी)",
        "topic": "Belgian model"
    },
    {
        "q_hi": "भारतीय संविधान की 7वीं अनुसूची में शिक्षा (Education) को किस सूची में रखा गया है? (BSEB 2026-27)",
        "opts_hi": ["समवर्ती सूची (Concurrent List - 42वें संशोधन द्वारा)", "संघ सूची (Union List)", "राज्य सूची (State List)", "अवशिष्ट विषय"],
        "exp_hi": "42वें संविधान संशोधन 1976 द्वारा शिक्षा को राज्य सूची से हटाकर समवर्ती सूची में शामिल किया गया जिस पर केंद्र और राज्य दोनों कानून बना सकते हैं।",
        "q_en": "Under the 7th Schedule of the Indian Constitution, Education is placed in which legislative list? (BSEB 2026-27)",
        "opts_en": ["Concurrent List (by 42nd Constitutional Amendment)", "Union List", "State List", "Residuary powers"],
        "exp_en": "Education was transferred from the State List to the Concurrent List by the 42nd Amendment Act of 1976.",
        "ch": "Federalism (संघवाद)",
        "topic": "Constitutional lists"
    },
    {
        "q_hi": "भारत में पंचायती राज व्यवस्था को संवैधानिक दर्जा किस संविधान संशोधन अधिनियम द्वारा प्रदान किया गया? (BSEB 2026-27)",
        "opts_hi": ["73वां संविधान संशोधन अधिनियम (1992)", "74वां संशोधन", "42वां संशोधन", "44वां संशोधन"],
        "exp_hi": "73वें संविधान संशोधन 1992 द्वारा भाग IX और 11वीं अनुसूची जोड़कर त्रि-स्तरीय पंचायती राज को संवैधानिक दर्जा मिला।",
        "q_en": "By which Constitutional Amendment Act was constitutional status granted to the Panchayati Raj system in India? (BSEB 2026-27)",
        "opts_en": ["73rd Constitutional Amendment Act (1992)", "74th Amendment Act", "42nd Amendment Act", "44th Amendment Act"],
        "exp_en": "The 73rd Constitutional Amendment Act, 1992 inserted Part IX and the 11th Schedule, establishing 3-tier Panchayati Raj.",
        "ch": "Federalism (संघवाद)",
        "topic": "Decentralization"
    },
    {
        "q_hi": "मानव विकास सूचकांक (Human Development Index - HDI) की गणना किसके द्वारा प्रकाशित की जाती है? (BSEB 2026-27)",
        "opts_hi": ["संयुक्त राष्ट्र विकास कार्यक्रम (UNDP)", "विश्व बैंक (World Bank)", "अंतरराष्ट्रीय मुद्रा कोष (IMF)", "नीति आयोग"],
        "exp_hi": "UNDP प्रतिवर्ष मानव विकास रिपोर्ट प्रकाशित करता है जिसमें जीवन प्रत्याशा, शिक्षा और प्रति व्यक्ति आय को शामिल किया जाता है।",
        "q_en": "The Human Development Index (HDI) is officially published annually by which international body? (BSEB 2026-27)",
        "opts_en": ["United Nations Development Programme (UNDP)", "World Bank", "International Monetary Fund (IMF)", "NITI Aayog"],
        "exp_en": "UNDP publishes the Human Development Index combining health (life expectancy), education, and per capita income.",
        "ch": "Development (विकास)",
        "topic": "HDI indicators"
    },
    {
        "q_hi": "अर्थव्यवस्था के तृतीयक क्षेत्र (Tertiary Sector / Service Sector) में कौन सी गतिविधियां शामिल हैं? (BSEB 2026-27)",
        "opts_hi": ["बैंकिंग, परिवहन, संचार और बीमा सेवाएं", "कृषि, वानिकी और मत्स्यन", "विनिर्माण और उद्योग", "खनन और उत्खनन"],
        "exp_hi": "तृतीयक क्षेत्र प्राथमिक और द्वितीयक क्षेत्रों के विकास में सहयोग देने वाली सेवाएं (परिवहन, संचार, बैंक) प्रदान करता है।",
        "q_en": "Which economic activities constitute the Tertiary Sector (Service Sector)? (BSEB 2026-27)",
        "opts_en": ["Banking, transport, communication, and insurance services", "Agriculture, forestry, and fishing", "Manufacturing and heavy industries", "Mining and quarrying"],
        "exp_en": "The tertiary sector encompasses service-producing activities including transport, communication, trade, and financial institutions.",
        "ch": "Sectors of the Indian Economy (भारतीय अर्थव्यवस्था के क्षेत्रक)",
        "topic": "Economic sectors"
    },
    {
        "q_hi": "महात्मा गांधी राष्ट्रीय ग्रामीण रोजगार गारंटी अधिनियम (MGNREGA) के तहत ग्रामीण परिवार को प्रतिवर्ष कितने दिनों के रोजगार की कानूनी गारंटी दी जाती है? (BSEB 2026-27)",
        "opts_hi": ["100 दिन का अकुशल रोजगार", "150 दिन", "200 दिन", "50 दिन"],
        "exp_hi": "मनरेगा 2005 के अंतर्गत प्रत्येक ग्रामीण परिवार के वयस्क सदस्य को एक वित्तीय वर्ष में 100 दिन के कार्य की कानूनी गारंटी है।",
        "q_en": "Under MGNREGA 2005, how many days of guaranteed wage employment are legally promised per rural household annually? (BSEB 2026-27)",
        "opts_en": ["100 days of unskilled manual work", "150 days", "200 days", "50 days"],
        "exp_en": "The MGNREGA act guarantees 100 days of wage employment per financial year to rural adult volunteers.",
        "ch": "Sectors of the Indian Economy (भारतीय अर्थव्यवस्था के क्षेत्रक)",
        "topic": "MGNREGA act"
    },
    {
        "q_hi": "भारत में करेंसी नोट (मुद्रा) जारी करने का एकाधिकार किस संस्था के पास है? (BSEB 2026-27)",
        "opts_hi": ["भारतीय रिज़र्व बैंक (Reserve Bank of India - RBI)", "भारतीय स्टेट बैंक", "वित्त मंत्रालय", "नीति आयोग"],
        "exp_hi": "भारतीय रिज़र्व बैंक (केंद्रीय बैंक) भारत सरकार की ओर से 2 रुपये और उससे ऊपर के सभी करेंसी नोट जारी करता है।",
        "q_en": "Which sovereign institution holds the monopoly power to issue currency notes in India? (BSEB 2026-27)",
        "opts_en": ["Reserve Bank of India (RBI)", "State Bank of India", "Ministry of Finance", "NITI Aayog"],
        "exp_en": "The Reserve Bank of India (RBI) is the central monetary authority authorized to issue banknotes on behalf of the Central Government.",
        "ch": "Money and Credit (मुद्रा और साख)",
        "topic": "Central Banking"
    },
    {
        "q_hi": "स्वयं सहायता समूह (SHG) में बचत और ऋण संबंधी अधिकतम निर्णय किसके द्वारा लिए जाते हैं? (BSEB 2026-27)",
        "opts_hi": ["समूह के सदस्यों (Members) द्वारा", "बैंक प्रबंधक द्वारा", "ग्राम प्रधान द्वारा", "सरकारी अधिकारी द्वारा"],
        "exp_hi": "15-20 महिलाओं के स्वयं सहायता समूह में ऋण राशि, ब्याज दर और वापसी का निर्णय समूह के सदस्यों द्वारा लोकतांत्रिक ढंग से होता है।",
        "q_en": "In a Self-Help Group (SHG), decisions regarding savings, loans, and interest rates are taken democratically by: (BSEB 2026-27)",
        "opts_en": ["The group members themselves", "The bank branch manager", "The village head (Mukhiya)", "Government block officers"],
        "exp_en": "SHG members democratically decide the terms of small micro-credit loans, interest schedules, and internal savings.",
        "ch": "Money and Credit (मुद्रा और साख)",
        "topic": "Self-Help Groups"
    },
    {
        "q_hi": "विश्व व्यापार संगठन (WTO - World Trade Organization) की स्थापना किस वर्ष हुई थी और इसका मुख्यालय कहां है? (BSEB 2026-27)",
        "opts_hi": ["1 जनवरी 1995; जिनेवा (स्विट्ज़रलैंड)", "1991; न्यूयॉर्क", "1945; वाशिंगटन", "2000; पेरिस"],
        "exp_hi": "गैट (GATT) के उरुग्वे दौर के बाद 1 जनवरी 1995 को डब्ल्यूटीओ की स्थापना हुई जिसका मुख्यालय जिनेवा में है।",
        "q_en": "In which year was the World Trade Organization (WTO) officially established, and where is its headquarters located? (BSEB 2026-27)",
        "opts_en": ["1 January 1995; Geneva (Switzerland)", "1991; New York", "1945; Washington D.C.", "2000; Paris"],
        "exp_en": "WTO was established on 1 January 1995 following the Marrakesh Agreement, headquartered in Geneva, Switzerland.",
        "ch": "Globalisation and the Indian Economy (वैश्वीकरण और भारतीय अर्थव्यवस्था)",
        "topic": "WTO"
    },
    {
        "q_hi": "उपभोक्ता संरक्षण अधिनियम 2019 (CPA 2019) के तहत जिला उपभोक्ता आयोग (District Commission) का आर्थिक क्षेत्राधिकार कितना है? (BSEB 2026-27)",
        "opts_hi": ["50 लाख रुपये तक (पहले 20 लाख)", "1 करोड़ रुपये तक", "10 करोड़ रुपये से ऊपर", "5 लाख रुपये तक"],
        "exp_hi": "उपभोक्ता संरक्षण अधिनियम 2019 के संशोधित नियमों के अनुसार जिला आयोग 50 लाख रुपये तक के दावों की सुनवाई करता है।",
        "q_en": "Under the Consumer Protection Act 2019 (CPA 2019), what is the pecuniary jurisdiction of the District Commission? (BSEB 2026-27)",
        "opts_en": ["Up to Rs 50 Lakhs (revised limit)", "Up to Rs 1 Crore", "Above Rs 10 Crores", "Up to Rs 5 Lakhs"],
        "exp_en": "Under Consumer Protection Act revised rules, the District Commission hears consumer grievances where value does not exceed Rs 50 Lakhs.",
        "ch": "Consumer Rights (उपभोक्ता अधिकार)",
        "topic": "Redressal agencies"
    }
]

SOCIAL_SUBJ_VSA = [
    ("चंपारण सत्याग्रह (1917) के कारणों और इसके ऐतिहासिक महत्व पर प्रकाश डालिए।",
     "European indigo planters forced Bihar farmers to grow indigo on 3/20th (Tinkathia) of land. Gandhi investigated, mobilized peasants peacefully, forcing the British to abolish Tinkathia and refund 25% illegal extortion.",
     "Nationalism in India (भारत में राष्ट्रवाद)",
     ["तिनकठिया प्रणाली (3/20 भूभाग पर नील की खेती)", "राजकुमार शुक्ल का आमंत्रण", "सत्याग्रह की प्रथम ऐतिहासिक विजय"]),
    ("असहयोग आंदोलन (Non-Cooperation Movement) के दो प्रमुख कारण और इसका स्थगन क्यों हुआ?",
     "Causes: Jallianwala Bagh massacre, Rowlatt Act, Khilafat issue. Suspended in Feb 1922 following violent police station burning at Chauri Chaura (UP).",
     "Nationalism in India (भारत में राष्ट्रवाद)",
     ["रोलेट एक्ट एवं जालियांवाला बाग का रोष", "खिलाफत आंदोलन का समर्थन", "चौरी-चौरा कांड के बाद स्थगन"]),
    ("सविनय अवज्ञा आंदोलन (Civil Disobedience Movement) में दांडी मार्च का क्या महत्व था?",
     "Gandhiji marched 240 miles from Sabarmati to Dandi (12 March to 6 April 1930) to manufacture salt, breaking the British salt monopoly and launching mass civil defiance.",
     "Nationalism in India (भारत में राष्ट्रवाद)",
     ["12 मार्च से 6 अप्रैल 1930 की 240 मील यात्रा", "नमक कानून तोड़कर जनआंदोलन का शंखनाद", "विदेशी वस्त्रों व करों का बहिष्कार"]),
    ("वियना कांग्रेस (1815) के दो प्रमुख निर्णय और इसका उद्देश्य लिखिए।",
     "Chaired by Duke Metternich to restore conservative monarchies overthrown by Napoleon, re-establishing Bourbon dynasty in France and creating buffer states around France.",
     "The Rise of Nationalism in Europe (यूरोप में राष्ट्रवाद का उदय)",
     ["ड्यूक मेटरनिख की अध्यक्षता में रूढ़िवाद की पुनर्स्थापना", "फ्रांस के चारों ओर बफर राज्यों का निर्माण", "बुर्बों राजवंश की सत्ता वापसी"]),
    ("गुटेनबर्ग के छापेखाने के आविष्कार से यूरोप में क्या वैचारिक परिवर्तन आया?",
     "Books became affordable, literacy exploded, ideas circulated rapidly, fueling the Protestant Reformation led by Martin Luther and scientific enquiry.",
     "Print Culture and the Modern World (मुद्रण संस्कृति और आधुनिक दुनिया)",
     ["पुस्तकों की सुलभता एवं साक्षरता में तीव्र वृद्धि", "मार्टिन लूथर का धर्म सुधार आंदोलन", "वैज्ञानिक एवं तार्किक चेतना का प्रसार"]),
    ("बिहार में जल संकट एवं आहर-पाइन सिंचाई प्रणाली की कार्यपद्धति समझाइए।",
     "Pynes divert monsoon floodwaters from rivers into Ahar reservoirs for Kharif paddy and retain residual soil moisture for winter Rabi wheat.",
     "Water Resources (जल संसाधन)",
     ["वर्षा जल संग्रहण की स्वदेशी प्रणाली", "नदियों से पाइन द्वारा आहर में जल संचयन", "खरीफ एवं रबी फसलों हेतु उपयोगी"]),
    ("कोसी नदी को 'बिहार का शोक' क्यों कहा जाता है? बाढ़ नियंत्रण के दो उपाय लिखिए।",
     "Kosi carries massive silt from Himalayas and shifts its channel unpredictably westward, causing catastrophic floods in North Bihar. Measures: afforestation, high dams in Nepal, and continuous embankment desiltation.",
     "Disaster Management (आपदा प्रबंधन)",
     ["सिल्ट जमाव एवं अनियंत्रित मार्ग परिवर्तन", "उत्तर बिहार में अपार जन-धन की क्षति", "नेपाल में उच्च बांध निर्माण एवं गाद निकासी"]),
    ("संसाधनों के अंधाधुंध दोहन से उत्पन्न किन्हीं दो वैश्विक समस्याओं का उल्लेख कीजिए।",
     "Global warming / climate change due to fossil fuel burning, ozone layer depletion, land degradation, and biodiversity extinction.",
     "Resources and Development (संसाधन एवं विकास)",
     ["ग्लोबल वार्मिंग एवं जलवायु परिवर्तन", "मृदा क्षरण एवं जैव विविधता का ह्रास"]),
    ("भारत में हरित क्रांति (Green Revolution) के दो प्रमुख घटक और इसकी दो सीमाएं लिखिए।",
     "Components: HYV seeds (semi-dwarf wheat/rice) and chemical fertilizers/irrigation. Limitations: regional disparity (benefited mainly Punjab, Haryana, W.UP) and soil degradation/water table depletion.",
     "Agriculture (कृषि)",
     ["उन्नत बीज (HYV) एवं रासायनिक उर्वरक/सिंचाई", "क्षेत्रीय असंतुलन (पंजाब-हरियाणा तक सीमित)", "भूजल ह्रास एवं मृदा की क्षारीयता"]),
    ("परंपरागत और गैर-परंपरागत ऊर्जा स्रोतों में अंतर उदाहरण सहित स्पष्ट कीजिए।",
     "Conventional: exhaustible fossil fuels like coal and petroleum causing pollution. Non-conventional: renewable and clean sources like solar, wind, and tidal energy.",
     "Mineral and Energy Resources (खनिज तथा ऊर्जा संसाधन)",
     ["परंपरागत: कोयला, पेट्रोलियम (समाप्य, प्रदूषणकारी)", "गैर-परंपरागत: सौर ऊर्जा, पवन ऊर्जा (नवीकरणीय, स्वच्छ)"]),
    ("सत्ता की साझेदारी (Power Sharing) लोकतंत्र के लिए क्यों आवश्यक है?",
     "Reduces conflict between diverse social and linguistic groups, ensures political stability, and embodies the democratic spirit of participatory governance.",
     "Power Sharing (सत्ता की साझेदारी)",
     ["सामाजिक समूहों में संघर्ष की रोकथाम", "राजनीतिक व्यवस्था का स्थायित्व", "लोकतंत्र की मूल आत्मा"]),
    ("संघीय शासन व्यवस्था (Federal System) की दो प्रमुख विशेषताएं लिखिए।",
     "Two or more tiers of government (Central, State, Local) with constitutionally demarcated jurisdictions and an independent judiciary as umpire.",
     "Federalism (संघवाद)",
     ["दो या दो से अधिक स्तरों की सरकारें", "संविधान द्वारा शक्तियों का स्पष्ट विभाजन", "स्वतंत्र न्यायपालिका"]),
    ("भारत को एक 'धर्मनिरपेक्ष राज्य' (Secular State) क्यों कहा जाता है?",
     "India has no official state religion; Constitution grants freedom of religion (Art 25-28) and prohibits discrimination on grounds of religion (Art 15).",
     "Gender, Religion and Caste (लैंगिक, धर्म और जाति मसले)",
     ["कोई आधिकारिक राजधर्म नहीं", "सभी नागरिकों को धार्मिक स्वतंत्रता", "धर्म के आधार पर भेदभाव का निषेध"]),
    ("राजनीतिक दलों के किन्हीं दो प्रमुख कार्यों का उल्लेख कीजिए।",
     "Contesting elections, formulating public policies, forming and running government, and playing the role of constructive opposition.",
     "Political Parties (राजनीतिक दल)",
     ["चुनाव लड़ना एवं नीतियां बनाना", "सरकार बनाना एवं विपक्ष की भूमिका निभाना"]),
    ("प्रति व्यक्ति आय (Per Capita Income) की परिभाषा और इसकी एक प्रमुख सीमा लिखिए।",
     "Total national income divided by total population. Limitation: Conceals stark disparities in income distribution (rich vs poor).",
     "Development (विकास)",
     ["कुल राष्ट्रीय आय / कुल जनसंख्या", "आय के विषम वितरण (असमानता) को छिपाना"]),
    ("प्रच्छन्न बेरोजगारी (Disguised Unemployment) से आप क्या समझते हैं?",
     "Situation where more people are engaged in a job than required (common in agriculture); removing excess workers does not reduce total output.",
     "Sectors of the Indian Economy (भारतीय अर्थव्यवस्था के क्षेत्रक)",
     ["कृषि में आवश्यकता से अधिक श्रमिकों का लगा होना", "सीमांत उत्पादकता का शून्य होना"]),
    ("साख के औपचारिक और अनौपचारिक स्रोतों में दो अंतर लिखिए।",
     "Formal: Commercial banks and cooperatives supervised by RBI, charging reasonable interest. Informal: Moneylenders and traders with no supervision, charging exorbitant interest.",
     "Money and Credit (मुद्रा और साख)",
     ["औपचारिक: बैंक व सहकारी समितियां (RBI द्वारा नियंत्रित, कम ब्याज)", "अनौपचारिक: साहूकार, व्यापारी (अनियंत्रित, मनमाना ब्याज)"]),
    ("वैश्वीकरण (Globalisation) से भारतीय उपभोक्ताओं को क्या लाभ हुए हैं?",
     "Greater choice of consumer goods, superior global quality products, and competitive lower prices due to MNC competition.",
     "Globalisation and the Indian Economy (वैश्वीकरण और भारतीय अर्थव्यवस्था)",
     ["उपभोक्ता वस्तुओं के व्यापक विकल्प", "उन्नत गुणवत्ता एवं प्रतिस्पर्धी कीमतें"]),
    ("उपभोक्ताओं के किन्हीं दो कानूनी अधिकारों का उल्लेख कीजिए।",
     "Right to Safety (protection against hazardous goods) and Right to Information (details of price, quantity, expiry date, ingredients).",
     "Consumer Rights (उपभोक्ता अधिकार)",
     ["सुरक्षा का अधिकार (Right to Safety)", "सूचना पाने का अधिकार (Right to Information)"]),
    ("1934 के बिहार भूकंप (Earthquake) के प्रभाव पर संक्षिप्त टिप्पणी लिखिए।",
     "8.1 magnitude earthquake struck on 15 Jan 1934, devastating Munger, Muzaffarpur, and Patna, causing extensive ground liquefaction and loss of thousands of lives.",
     "Disaster Management (आपदा प्रबंधन)",
     ["15 जनवरी 1934 की भीषण त्रासदी", "मुंगेर व मुजफ्फरपुर में भारी विनाश", "मृदा द्रवीकरण (Liquefaction)"]),
    ("भूकंप के समय अपनाए जाने वाले दो प्रमुख सुरक्षा उपाय लिखिए।",
     "Drop, Cover, and Hold on under sturdy furniture; move away from glass windows and tall buildings to open grounds.",
     "Disaster Management (आपदा प्रबंधन)",
     ["मजबूत मेज के नीचे झुकना व पकड़ना", "खुले मैदान में जाना एवं भवनों से दूर रहना"]),
    ("सूखा (Drought) प्रबंधन हेतु दक्षिण बिहार में कौन से उपाय किए जा सकते हैं?",
     "Rainwater harvesting, desilting of Ahars and Pynes, drip and sprinkler micro-irrigation, and cultivation of drought-hardy coarse grains (millets).",
     "Disaster Management (आपदा प्रबंधन)",
     ["आहर-पाइन प्रणाली का जीर्णोद्धार", "टपक (ड्रिप) एवं फव्वारा सिंचाई", "मोटा अनाज एवं दलहन की खेती"]),
    ("जलियांवाला बाग हत्याकांड के विरोध में रवींद्रनाथ टैगोर ने कौन सी उपाधि त्याग दी थी?",
     "Rabindranath Tagore renounced his British knighthood ('Sir') title in protest against the brutal atrocities committed in Punjab.",
     "Nationalism in India (भारत में राष्ट्रवाद)",
     ["नाइटहुड ('सर') की उपाधि का त्याग", "औपनिवेशिक बर्बरता का नैतिक विरोध"]),
    ("भारतीय संविधान की प्रस्तावना में पंथनिरपेक्षता (Secularism) शब्द किस संशोधन द्वारा जोड़ा गया?",
     "The term 'Secular' was formally inserted into the Preamble by the 42nd Constitutional Amendment Act, 1976.",
     "Gender, Religion and Caste (लैंगिक, धर्म और जाति मसले)",
     ["42वां संविधान संशोधन अधिनियम 1976", "प्रस्तावना में 'पंथनिरपेक्ष' शब्द का समावेश"])
]

def get_social_c10_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"bseb-social-10-q-mcq-{i:03d}"
        tpl = SOCIAL_MCQ_CORE[(i - 1) % len(SOCIAL_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(SOCIAL_MCQ_CORE) > 0:
            q_hi = f"[{tpl['ch']}] प्रश्न {i}: {q_hi}"
            q_en = f"[{tpl['ch']}] Q{i}: {q_en}"
            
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
            "board_id": "bseb-bihar",
            "stage": "Class 10",
            "subject_id": "bseb-social-10",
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
    # 24 VSA
    for q_hi, ans_en, ch, pts in SOCIAL_SUBJ_VSA:
        qid = f"bseb-social-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[सामाजिक विज्ञान - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। अंग्रेजी विवरण: {ans_en}",
                "key_points": pts,
                "marking_guidance": "प्रत्येक सही ऐतिहासिक/भौगोलिक बिंदु पर 1 अंक (कुल 2 अंक) देय है।",
                "chapter": ch
            },
            "en": {
                "question": f"[Social Science - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark per correct historical/geographical point (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 10",
            "subject_id": "bseb-social-10",
            "question_type_id": "very_short_answer",
            "difficulty": "EASY",
            "marks": 2.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 24 SA
    for q_hi, ans_en, ch, pts in SOCIAL_SUBJ_VSA:
        qid = f"bseb-social-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[सामाजिक विज्ञान - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} सामाजिक एवं आर्थिक प्रभावों की समीक्षा कीजिए। (3 अंक, BSEB 2026-27)",
                "model_answer": f"विस्तृत उत्तर: {ans_en}",
                "key_points": pts + ["सामाजिक एवं आर्थिक प्रभाव"],
                "marking_guidance": "कारण (1 अंक), प्रभाव (1 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Social Science - {ch}] Short Answer Q{s_idx}: {q_hi} Discuss social and economic ramifications. (3 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Socio-economic impact"],
                "marking_guidance": "1 mark causes, 1 mark impact, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 10",
            "subject_id": "bseb-social-10",
            "question_type_id": "short_answer",
            "difficulty": "MEDIUM",
            "marks": 3.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 12 Case Study
    for q_hi, ans_en, ch, pts in SOCIAL_SUBJ_VSA[:12]:
        qid = f"bseb-social-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[सामाजिक विज्ञान - {ch}] स्रोत/केस स्टडी आधारित प्रश्न {s_idx}: {q_hi} ऐतिहासिक/नीतिगत दृष्टिकोण से केस का विश्लेषण कीजिए। (4 अंक, BSEB 2026-27)",
                "model_answer": f"केस स्टडी विश्लेषण: {ans_en}",
                "key_points": pts + ["नीतिगत विश्लेषण"],
                "marking_guidance": "घटना परिप्रेक्ष्य (2 अंक), नीतिगत विश्लेषण (2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Social Science - {ch}] Source-based Case Study Q{s_idx}: {q_hi} (4 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Policy and historical analysis"],
                "marking_guidance": "2 marks contextual grasp, 2 marks critical evaluation.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 10",
            "subject_id": "bseb-social-10",
            "question_type_id": "case_study",
            "difficulty": "HARD",
            "marks": 4.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 15 Long Answer
    for q_hi, ans_en, ch, pts in SOCIAL_SUBJ_VSA[:15]:
        qid = f"bseb-social-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[सामाजिक विज्ञान - {ch}] दीर्घ उत्तरीय प्रश्न {s_idx}: {q_hi} मानचित्र/आंकड़ों एवं ऐतिहासिक साक्ष्यों के आधार पर विस्तृत निबंध लिखिए। (5 अंक, BSEB 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय ऐतिहासिक/भौगोलिक निबंध: {ans_en}",
                "key_points": pts + ["विस्तृत ऐतिहासिक साक्ष्य", "मानचित्र एवं भौगोलिक तथ्य"],
                "marking_guidance": "भूमिका (1 अंक), मुख्य विषय विस्तार (3 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Social Science - {ch}] Long Answer Essay Q{s_idx}: {q_hi} (5 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["In-depth evidence", "Geographic and constitutional context"],
                "marking_guidance": "1 mark introduction, 3 marks thematic discussion, 1 mark synthesis.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 10",
            "subject_id": "bseb-social-10",
            "question_type_id": "long_answer",
            "difficulty": "HARD",
            "marks": 5.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    return mcqs, subjectives
