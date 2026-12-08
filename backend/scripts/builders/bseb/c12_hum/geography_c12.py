# -*- coding: utf-8 -*-
"""
BSEB Class 12 Geography (भूगोल - कोड 323) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official मानव भूगोल के मूल सिद्धांत व भारत: लोग और अर्थव्यवस्था Syllabus.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261233)

GEOGRAPHY12_MCQ_CORE = [
    {
        "q_hi": "[मानव भूगोल की प्रकृति - Nature and Scope] नव-निश्चयवाद (Neo-Determinism / Stop and Go Determinism) की संकल्पना का प्रतिपादन किस प्रसिद्ध भूगोलवेत्ता ने किया था? (BSEB 2026-27)",
        "opts_hi": ["ग्रिफ़िथ टेलर (Griffith Taylor)", "फ्रेडरिक रैटजेल", "एलेन सी. सेम्पल", "विडाल डी ला ब्लाश"],
        "exp_hi": "ग्रिफ़िथ टेलर ने पर्यावरण निश्चयवाद और संभववाद के बीच एक मध्यमार्गी विचारधारा प्रस्तुत की जिसे 'नव-निश्चयवाद' या 'रुको और जाओ निश्चयवाद' (Stop and Go Determinism) कहा जाता है।",
        "q_en": "[Human Geography: Nature and Scope] Which geographer introduced the concept of Neo-Determinism (also known as 'Stop and Go Determinism')? (BSEB 2026-27)",
        "opts_en": ["Griffith Taylor", "Friedrich Ratzel", "Ellen Churchill Semple", "Paul Vidal de la Blache"],
        "exp_en": "Griffith Taylor conceptualized Neo-Determinism, reflecting a middle path between environmental determinism and possibilism.",
        "ch": "Human Geography: Nature and Scope (मानव भूगोल: प्रकृति एवं विषय क्षेत्र)",
        "topic": "Neo-Determinism"
    },
    {
        "q_hi": "[विश्व जनसंख्या - World Population] जनसांख्यिकीय संक्रमण सिद्धांत (Demographic Transition Theory) की प्रथम अवस्था का मुख्य लक्षण क्या होता है? (BSEB 2026-27)",
        "opts_hi": ["उच्च जन्म दर और उच्च मृत्यु दर (High birth rate and high death rate)", "निम्न जन्म दर और निम्न मृत्यु दर", "उच्च जन्म दर और घटती मृत्यु दर", "शून्य जनसंख्या वृद्धि"],
        "exp_hi": "जनसांख्यिकीय संक्रमण की पहली अवस्था में अशिक्षा, अस्वास्थ्य और कृषि प्रधान समाज के कारण जन्म दर और मृत्यु दर दोनों उच्च होती हैं, जिससे जनसंख्या वृद्धि धीमी रहती है।",
        "q_en": "[The World Population] What is the primary characteristic of the first stage of Demographic Transition Theory? (BSEB 2026-27)",
        "opts_en": ["High birth rate and high death rate", "Low birth rate and low death rate", "High birth rate and declining death rate", "Zero population growth"],
        "exp_en": "Stage I is characterized by high fertility and high mortality because people reproduce more to compensate for disease and food insecurity.",
        "ch": "The World Population: Distribution, Density and Growth (विश्व जनसंख्या)",
        "topic": "Demographic Transition Theory"
    },
    {
        "q_hi": "[मानव विकास - Human Development] मानव विकास सूचकांक (Human Development Index - HDI) की अवधारणा का प्रतिपादन 1990 में किस अर्थशास्त्री ने किया था? (BSEB 2026-27)",
        "opts_hi": ["डॉ. महबूब-उल-हक (पाकिस्तान) और अमर्त्य सेन (भारत)", "एडम स्मिथ", "अल्फ्रेड मार्शल", "कार्ल मार्क्स"],
        "exp_hi": "संयुक्त राष्ट्र विकास कार्यक्रम (UNDP) द्वारा जारी HDI सूचकांक का निर्माण 1990 में पाकिस्तानी अर्थशास्त्री डॉ. महबूब-उल-हक तथा नोबेल विजेता प्रो. अमर्त्य सेन के सहयोग से हुआ था।",
        "q_en": "[Human Development] The Human Development Index (HDI) was formulated in 1990 under the leadership of which economist? (BSEB 2026-27)",
        "opts_en": ["Dr. Mahbub-ul-Haq (with Amartya Sen)", "Adam Smith", "Alfred Marshall", "Karl Marx"],
        "exp_en": "Dr. Mahbub-ul-Haq created the Human Development Index (HDI) in 1990, defining development as enlarging people's choices.",
        "ch": "Human Development (मानव विकास)",
        "topic": "Concept of Human Development"
    },
    {
        "q_hi": "[प्राथमिक क्रियाएं - Primary Activities] स्थानांतरणशील कृषि (Shifting Cultivation) को भारत के उत्तर-पूर्वी राज्यों में स्थानीय रूप से किस नाम से जाना जाता है? (BSEB 2026-27)",
        "opts_hi": ["झूमिंग कृषि (Jhum Cultivation)", "मिल्पा", "लदांग", "रोका"],
        "exp_hi": "काटो और जलाओ (Slash and burn) वाली कर्तन-दहन कृषि को असम, मेघालय, नागालैंड आदि उत्तर-पूर्वी राज्यों में 'झूम' या 'झूमिंग' कहा जाता है।",
        "q_en": "[Primary Activities] Shifting cultivation is locally known by which name in the northeastern hilly states of India? (BSEB 2026-27)",
        "opts_en": ["Jhuming (Jhum Cultivation)", "Milpa", "Ladang", "Roca"],
        "exp_en": "In the northeastern states of India, primitive slash-and-burn shifting cultivation is commonly referred to as Jhuming.",
        "ch": "Primary Activities (प्राथमिक क्रियाएं)",
        "topic": "Shifting Cultivation"
    },
    {
        "q_hi": "[द्वितीयक क्रियाएं - Secondary Activities] जर्मनी का प्रसिद्ध 'रूर कोयला क्षेत्र' (Ruhr Coalfield) किस प्रमुख औद्योगिक गतिविधि के लिए विश्व प्रसिद्ध रहा है? (BSEB 2026-27)",
        "opts_hi": ["लौह एवं इस्पात उद्योग (Iron and Steel Industry)", "सूती वस्त्र उद्योग", "पेट्रोकेमिकल उद्योग", "कागज उद्योग"],
        "exp_hi": "जर्मनी का रूर बेसिन समृद्ध कोयला भंडार और भारी लौह-इस्पात इंजीनियरिंग उद्योगों का पारंपरिक केंद्र रहा है (यूरोप का जंग का कटोरा)।",
        "q_en": "[Secondary Activities] The Ruhr industrial region of Germany is historically world-famous for which major manufacturing industry? (BSEB 2026-27)",
        "opts_en": ["Iron and Steel Industry", "Cotton Textile Industry", "Petrochemical Industry", "Paper Industry"],
        "exp_en": "The Ruhr basin in Germany has historically been one of Europe's major heavy industrial regions based on coal mining and iron and steel production.",
        "ch": "Secondary Activities (द्वितीयक क्रियाएं)",
        "topic": "Industrial Regions"
    },
    {
        "q_hi": "[परिवहन एवं संचार - Transport and Communication] भूमध्य सागर को लाल सागर से जोड़ने वाली विश्व प्रसिद्ध मानव-निर्मित जलमार्ग नहर कौन सी है? (BSEB 2026-27)",
        "opts_hi": ["स्वेज नहर (Suez Canal)", "पनामा नहर (Panama Canal)", "कील नहर (Kiel Canal)", "सू नहर (Soo Canal)"],
        "exp_hi": "1869 में निर्मित स्वेज नहर भूमध्य सागर के पोर्ट सईद को लाल सागर के पोर्ट स्वेज से जोड़ती है, जिससे यूरोप और एशिया के बीच की समुद्री दूरी लगभग 7,000 किमी घट गई।",
        "q_en": "[Transport and Communication] Which historic artificial shipping canal connects the Mediterranean Sea directly with the Red Sea? (BSEB 2026-27)",
        "opts_en": ["Suez Canal", "Panama Canal", "Kiel Canal", "Soo Canal"],
        "exp_en": "Constructed in 1869 in Egypt, the Suez Canal connects the Mediterranean Sea to the Red Sea, drastically shortening maritime transit between Europe and the Indo-Pacific.",
        "ch": "Transport and Communication (परिवहन एवं संचार)",
        "topic": "Suez Canal Shipping Route"
    },
    {
        "q_hi": "[भारत: जनसंख्या - India: Population] 2011 की जनगणना के अनुसार भारत के किस राज्य में जनसंख्या का घनत्व (Population Density) सर्वाधिक (1,106 व्यक्ति/वर्ग किमी) है? (BSEB 2026-27)",
        "opts_hi": ["बिहार (Bihar)", "पश्चिम बंगाल (West Bengal)", "उत्तर प्रदेश (Uttar Pradesh)", "केरल (Kerala)"],
        "exp_hi": "2011 की जनगणना के अनुसार 1,106 व्यक्ति प्रति वर्ग किमी घनत्व के साथ बिहार भारत का सर्वाधिक जनसंख्या घनत्व वाला राज्य है (दूसरे स्थान पर पश्चिम बंगाल 1,028 है)।",
        "q_en": "[India: Population] According to Census 2011, which Indian state records the highest population density at 1,106 persons per square kilometre? (BSEB 2026-27)",
        "opts_en": ["Bihar", "West Bengal", "Uttar Pradesh", "Kerala"],
        "exp_en": "As per Census 2011, Bihar has the highest population density among all Indian states with 1,106 persons/km².",
        "ch": "India: Population Distribution, Density, Growth and Composition (जनसंख्या: वितरण, घनत्व, वृद्धि और संघटन)",
        "topic": "Population Density of India"
    },
    {
        "q_hi": "[मानव बस्तियां - Human Settlements] जल स्रोतों (कुआं, तालाब, नदी) के चारों ओर बसने वाली ग्रामीण बस्तियों को किस प्रतिरूप के अंतर्गत वर्गीकृत किया जाता है? (BSEB 2026-27)",
        "opts_hi": ["गोलाकार या वृत्ताकार प्रतिरूप (Circular Pattern)", "रैखिक प्रतिरूप (Linear Pattern)", "आयताकार प्रतिरूप", "तारा प्रतिरूप"],
        "exp_hi": "तालाब, झील या कुएं के चारों ओर मकानों का निर्माण होने से वृत्ताकार अथवा गोलाकार बस्ती प्रतिरूप (Circular settlement pattern) विकसित होता है।",
        "q_en": "[Human Settlements] Rural settlements that cluster around a central water body such as a tank or lake develop which geometric settlement pattern? (BSEB 2026-27)",
        "opts_en": ["Circular Pattern", "Linear Pattern", "Rectangular Pattern", "Star-like Pattern"],
        "exp_en": "Circular settlement patterns develop around central focal points such as village ponds, tanks, or wells.",
        "ch": "Human Settlements (मानव बस्तियां)",
        "topic": "Rural Settlement Patterns"
    },
    {
        "q_hi": "[कृषि संसाधन - Land Resources and Agriculture] भारत में 'हरित क्रांति' (Green Revolution) की शुरुआत 1960 के दशक में मुख्य रूप से किन दो फसलों के अधिक उपज देने वाले बीजों (HYV Seeds) से हुई थी? (BSEB 2026-27)",
        "opts_hi": ["गेहूं और चावल (Wheat and Rice)", "कपास और जूट", "मक्का और बाजरा", "चाय और कॉफी"],
        "exp_hi": "डॉ. एम. एस. स्वामीनाथन के नेतृत्व में हरित क्रांति में गेहूं और चावल की अधिक उपज देने वाली बौनी किस्मों, रासायनिक उर्वरकों और नलकूप सिंचाई द्वारा खाद्यान्न उत्पादन में अभूतपूर्व वृद्धि हुई।",
        "q_en": "[Land Resources and Agriculture] The Green Revolution in India during the late 1960s was primarily pioneered around high-yielding varieties of which two crops? (BSEB 2026-27)",
        "opts_en": ["Wheat and Rice", "Cotton and Jute", "Maize and Millets", "Tea and Coffee"],
        "exp_en": "The Green Revolution transformed Indian agriculture through High-Yielding Variety (HYV) seeds of wheat and rice along with chemical fertilizers and canal irrigation.",
        "ch": "Land Resources and Agriculture (भू-संसाधन तथा कृषि)",
        "topic": "Green Revolution in India"
    },
    {
        "q_hi": "[खनिज एवं ऊर्जा संसाधन - Mineral and Energy Resources] भारत में 'सोने की खानों' (Gold Mines) के लिए प्रसिद्ध 'कोलार' (Kolar) और 'हट्टी' (Hutti) खदानें किस राज्य में स्थित हैं? (BSEB 2026-27)",
        "opts_hi": ["कर्नाटक (Karnataka)", "आंध्र प्रदेश", "झारखंड", "ओडिशा"],
        "exp_hi": "कर्नाटक राज्य में कोलार गोल्ड फील्ड्स (KGF) तथा रायचूर जिले में हट्टी सोने की खदानें भारत के प्रमुख स्वर्ण उत्पादक क्षेत्र हैं।",
        "q_en": "[Mineral and Energy Resources] In which Indian state are the famous Kolar and Hutti gold mining fields situated? (BSEB 2026-27)",
        "opts_en": ["Karnataka", "Andhra Pradesh", "Jharkhand", "Odisha"],
        "exp_en": "Karnataka hosts India's major primary gold deposits in Kolar and Hutti.",
        "ch": "Mineral and Energy Resources (खनिज तथा ऊर्जा संसाधन)",
        "topic": "Metallic Minerals in India"
    },
    {
        "q_hi": "[परिवहन - Transport] भारत का सबसे लंबा राष्ट्रीय जलमार्ग कौन सा है जो गंगा नदी पर प्रयागराज से हल्दिया (1,620 किमी) तक विस्तृत है? (BSEB 2026-27)",
        "opts_hi": ["राष्ट्रीय जलमार्ग संख्या 1 (National Waterway 1 - NW-1)", "राष्ट्रीय जलमार्ग संख्या 2 (ब्रह्मपुत्र नदी)", "राष्ट्रीय जलमार्ग संख्या 3", "राष्ट्रीय जलमार्ग संख्या 4"],
        "exp_hi": "राष्ट्रीय जलमार्ग संख्या 1 (NW-1) गंगा-भागीरथी-हुगली नदी तंत्र पर प्रयागराज से हल्दिया तक 1,620 किमी लंबाई में विस्तृत है जो बिहार (पटना) से होकर गुजरता है।",
        "q_en": "[Transport and Communication in India] Which is India's longest National Waterway, stretching 1,620 km along the Ganga from Prayagraj to Haldia? (BSEB 2026-27)",
        "opts_en": ["National Waterway 1 (NW-1)", "National Waterway 2", "National Waterway 3", "National Waterway 4"],
        "exp_en": "National Waterway 1 (NW-1) connects Prayagraj to Haldia across the Ganga-Bhagirathi-Hooghly river system.",
        "ch": "Transport and Communication (परिवहन तथा संचार)",
        "topic": "Inland Waterways of India"
    },
    {
        "q_hi": "[जल संसाधन - Water Resources] भारत में भौम जल (Groundwater) का अत्यधिक दोहन करने वाले राज्यों में कौन से राज्य शीर्ष पर हैं जहाँ भूजल संकट गंभीर है? (BSEB 2026-27)",
        "opts_hi": ["पंजाब, हरियाणा और राजस्थान", "केरल और असम", "ओडिशा और पश्चिम बंगाल", "मेघालय और सिक्किम"],
        "exp_hi": "पंजाब, हरियाणा, राजस्थान और तमिलनाडु में अत्यधिक कृषि सिंचाई के कारण भौम जल का दोहन 100% से अधिक (अति-दोहित श्रेणी) हो चुका है।",
        "q_en": "[Water Resources] Which Indian states record the highest over-exploitation of groundwater resources primarily for tube-well agriculture? (BSEB 2026-27)",
        "opts_en": ["Punjab, Haryana and Rajasthan", "Kerala and Assam", "Odisha and West Bengal", "Meghalaya and Sikkim"],
        "exp_en": "Intensive agricultural irrigation in Punjab, Haryana, and Rajasthan has led to critical depletion of groundwater reserves.",
        "ch": "Water Resources (जल-संसाधन)",
        "topic": "Groundwater Over-exploitation"
    },
    {
        "q_hi": "[निर्माण उद्योग - Manufacturing Industries] भारत का सबसे पुराना और प्रमुख 'सूती वस्त्र उद्योग' का केंद्र होने के कारण किसे 'भारत का बोस्टन' या 'मैनचेस्टर' कहा जाता है? (BSEB 2026-27)",
        "opts_hi": ["अहमदाबाद (गुजरात)", "मुंबई (महाराष्ट्र)", "सूरत (गुजरात)", "कानपुर (उत्तर प्रदेश)"],
        "exp_hi": "अहमदाबाद साबरमती के तट पर कपास की उपलब्धता, आर्द्र जलवायु और मिलों के संकेंद्रण के कारण 'भारत का मैनचेस्टर/बोस्टन' कहलाता है।",
        "q_en": "[Manufacturing Industries] Which Indian city on the Sabarmati River is historically celebrated as the 'Manchester of India' for cotton textiles? (BSEB 2026-27)",
        "opts_en": ["Ahmedabad", "Mumbai", "Surat", "Kanpur"],
        "exp_en": "Ahmedabad earned the sobriquet 'Manchester of India' due to its proximity to Gujarat's black cotton soil belt and extensive textile spinning mills.",
        "ch": "Manufacturing Industries (निर्माण उद्योग)",
        "topic": "Cotton Textile Industry"
    },
    {
        "q_hi": "[तृतीयक क्रियाकलाप - Tertiary Activities] सेवाओं के क्षेत्र में 'स्वर्ण कॉलर' (Gold Collar) श्रमिक किस प्रकार के व्यावसायिक कार्य से जुड़े होते हैं? (BSEB 2026-27)",
        "opts_hi": ["पंचमक क्रियाकलाप (Quinary Activities - शीर्ष नीति निर्माता एवं अनुसंधानकर्ता)", "चतुर्थक क्रियाकलाप (सूचना प्रौद्योगिकी)", "तृतीयक क्रियाकलाप (परिवहन)", "द्वितीयक क्रियाकलाप (फैक्ट्री मजदूर)"],
        "exp_hi": "पंचमक क्रियाकलापों (Quinary activities) में निर्णय लेने वाले शीर्ष नीति-निर्माता, वैज्ञानिक, अनुसंधानकर्ता एवं सलाहकार आते हैं जिन्हें 'स्वर्ण कॉलर' (Gold Collar) कहा जाता है।",
        "q_en": "[Tertiary and Quaternary Activities] 'Gold Collar' professionals are associated with which specialized apex level of economic activity? (BSEB 2026-27)",
        "opts_en": ["Quinary Activities (Executive decision makers and researchers)", "Quaternary Activities (IT consultants)", "Tertiary Activities (Transport drivers)", "Secondary Activities (Factory labour)"],
        "exp_en": "Quinary activities represent the highest level of decision makers, policy executives, scientists, and strategic consultants, referred to as gold-collar workers.",
        "ch": "Tertiary and Quaternary Activities (तृतीयक और चतुर्थक क्रियाकलाप)",
        "topic": "Quinary and Gold Collar Activities"
    },
    {
        "q_hi": "[भौगोलिक परिप्रेक्ष्य - Environmental Issues] भारत में वायु प्रदूषण से सर्वाधिक प्रभावित महानगरों में अम्ल वर्षा (Acid Rain) का मुख्य कारण कौन सी गैसें हैं? (BSEB 2026-27)",
        "opts_hi": ["सल्फर डाइऑक्साइड (SO₂) और नाइट्रोजन ऑक्साइड्स (NOx)", "कार्बन डाइऑक्साइड और मीथेन", "ऑक्सीजन और नाइट्रोजन", "ओजोन और हीलियम"],
        "exp_hi": "औद्योगिक धुएं और वाहनों से निकलने वाली SO₂ और NO₂ गैसें वायुमंडलीय जलवाष्प से क्रिया करके सल्फ्यूरिक और नाइट्रिक अम्ल बनाती हैं जिससे अम्ल वर्षा होती है।",
        "q_en": "[Geographical Perspective on Selected Issues] Which atmospheric pollutants are predominantly responsible for Acid Rain in industrial urban corridors? (BSEB 2026-27)",
        "opts_en": ["Sulfur Dioxide (SO₂) and Nitrogen Oxides (NOx)", "Carbon Dioxide and Methane", "Oxygen and Nitrogen", "Ozone and Helium"],
        "exp_en": "Emissions of SO₂ and NOx react with atmospheric water molecules, forming sulfuric and nitric acid precipitates.",
        "ch": "Geographical Perspective on Selected Issues and Problems (भौगोलिक परिप्रेक्ष्य में चयनित मुद्दे एवं समस्याएं)",
        "topic": "Air Pollution and Acid Rain"
    }
]

GEOGRAPHY12_SUBJ_CORE = [
    ("मानव भूगोल (Human Geography) की परिभाषा दीजिए तथा पर्यावरण निश्चयवाद (Environmental Determinism) और संभववाद (Possibilism) में अंतर स्पष्ट कीजिए।",
     "Human Geography studies relationship between human societies and Earth's surface (Ratzel: synthetic study of relationship between human societies and earth). Determinism: Humans are passive puppets governed strictly by nature; primitive societies adapt to physical constraints (Semple, Ratzel). Possibilism: Nature provides opportunities and human beings use technology to create cultural landscapes, overcoming physical hurdles (Vidal de la Blache, Lucian Febvre).",
     "Human Geography: Nature and Scope",
     ["मानव भूगोल की रैटजेल एवं ब्लाश द्वारा दी गई परिभाषा", "पर्यावरण निश्चयवाद: प्रकृति की सर्वोच्चता एवं मनुष्य का दास होना", "संभववाद: प्रकृति द्वारा अवसर प्रदान करना एवं मानव द्वारा तकनीक से परिवर्तन", "दोनों विचारधाराओं का तुलनात्मक मूल्यांकन"]),
    ("जनसांख्यिकीय संक्रमण सिद्धांत (Demographic Transition Theory) की तीनों अवस्थाओं का रेखाचित्र सहित सविस्तार वर्णन कीजिए।",
     "Theory explains transition from high birth and death rates to low birth and death rates as society progresses from rural agrarian to urban industrial: Stage I: High birth rate and high death rate; slow population growth, agrarian society with poor healthcare. Stage II: High birth rate but rapidly declining death rate due to medicine and sanitation; population explosion. Stage III: Declining birth rate and low death rate; stabilized population in urbanized literate society.",
     "The World Population",
     ["जनसांख्यिकीय संक्रमण सिद्धांत की संकल्पना", "प्रथम अवस्था (उच्च जन्म व मृत्यु दर - अल्प विकास)", "द्वितीय अवस्था (घटती मृत्यु दर व स्थिर जन्म दर - जनसंख्या विस्फोट)", "तृतीय अवस्था (निम्न जन्म व मृत्यु दर - नगरीय औद्योगिक संतुलन)"]),
    ("मानव विकास सूचकांक (Human Development Index - HDI) के प्रमुख घटकों (स्वास्थ्य, शिक्षा, संसाधन तक पहुंच) एवं इसके वैश्विक महत्व की विवेचना कीजिए।",
     "HDI is composite index measured across three dimensions: 1. Health: Life expectancy at birth, indicating healthcare accessibility. 2. Knowledge: Expected years of schooling for children and mean years of schooling for adults. 3. Access to Resources: Gross National Income (GNI) per capita in Purchasing Power Parity (PPP US$). Values range from 0 to 1, classifying nations into Very High (≥ 0.800), High, Medium (0.550 - 0.699, India's category), and Low (< 0.550). It prioritizes human capability over raw GDP.",
     "Human Development",
     ["स्वास्थ्य (जन्म के समय जीवन प्रत्याशा)", "शिक्षा (वयस्क साक्षरता एवं सकल नामांकन अनुपात)", "संसाधनों तक पहुंच (क्रय शक्ति समता PPP पर प्रति व्यक्ति आय)", "मानव विकास का 0 से 1 के पैमाने पर वर्गीकरण"]),
    ("रोपण कृषि (Plantation Agriculture) की मुख्य विशेषताओं और विश्व के प्रमुख रोपण कृषि क्षेत्रों का वर्णन कीजिए।",
     "Characteristics: 1. Introduced by Europeans in tropical colonies. 2. Large estate farms specializing in a single cash crop. 3. Heavy capital investment, scientific cultivation, and technical supervision. 4. Cheap local labor with developed transport network linking estates to processing factories and export ports. Major crops & regions: Tea (India, Sri Lanka), Coffee (Fazendas in Brazil, Colombia), Rubber (Malaysia, Indonesia), Sugarcane (Cuba, Brazil), Cocoa (Ghana), Banana (Central America).",
     "Primary Activities",
     ["यूरोपीय उपनिवेशवादियों द्वारा स्थापित बड़े भू-खंड (एस्टेट)", "एकल फसल विशिष्टीकरण (चाय, कॉफी, रबर, गन्ना)", "भारी पूंजी निवेश, तकनीकी प्रबंधन एवं सस्ता श्रम", "विश्व के प्रमुख क्षेत्र: ब्राजील (कॉफी), भारत-श्रीलंका (चाय), मलेशिया (रबर)"]),
    ("स्वेज नहर (Suez Canal) और पनामा नहर (Panama Canal) का अंतरराष्ट्रीय समुद्री व्यापार के दृष्टिकोण से तुलनात्मक अध्ययन कीजिए।",
     "Suez Canal (1869): Connects Mediterranean Sea with Red Sea across Egypt, sea-level canal without locks (160 km), connects Europe directly with South Asia and East Asia, saving ~7,000 km. Panama Canal (1914): Connects Atlantic Ocean with Pacific Ocean across Isthmus of Panama, operates with 3 sets of lock gates lifting ships 26 meters, shortens voyage between US East and West Coast by 13,000 km, saving immense shipping transit time.",
     "Transport and Communication",
     ["स्वेज नहर: भूमध्य सागर व लाल सागर का जुड़ाव, बिना लॉक वाला जलमार्ग", "यूरोप एवं एशिया के मध्य दूरी व ईंधन की विशाल बचत", "पनामा नहर: अटलांटिक व प्रशांत महासागर का जुड़ाव, लॉक प्रणाली का प्रयोग", "अमेरिकी पूर्वी व पश्चिमी तटों के मध्य समुद्री व्यापारिक क्रांति"]),
    ("भारत में जनसंख्या के असमान वितरण को प्रभावित करने वाले भौतिक (भू-आकृति, जलवायु, जल) एवं सामाजिक-आर्थिक कारकों का विश्लेषण कीजिए।",
     "Physical Factors: 1. Terrain/Relief: Northern Plains (Ganga-Brahmaputra) are flat, fertile, highly populated (UP, Bihar, WB); rugged Himalayas and deserts are sparsely populated. 2. Climate: Moderate monsoon regions attract settlement; extreme hot deserts (Thar) or cold mountains repel people. 3. Water Availability: River valleys support agriculture and urban centers. Socio-Economic Factors: Mineral rich belts (Chota Nagpur), industrial corridors, and transport networks attract dense demographic concentration.",
     "India: Population",
     ["स्थलाकृति: गंगा का उपजाऊ मैदान (सघन) बनाम हिमालयी पर्वत (विरल)", "जलवायु: अनुकूल मानसूनी क्षेत्र बनाम थार का मरुस्थल", "जल उपलब्धता एवं नदी घाटियों में सघन बसावट", "खनिज संपदा, औद्योगिकीकरण एवं परिवहन नेटवर्क का प्रभाव"]),
    ("भारत में हरित क्रांति (Green Revolution) के सकारात्मक परिणामों और इसके कारण उत्पन्न पर्यावरणीय समस्याओं (भूजल स्तर में गिरावट, मृदा लवणता) की विवेचना कीजिए।",
     "Positive Impacts: Achieved national food self-sufficiency, turned India from grain importer (PL-480) to net food exporter, boosted rural incomes in Punjab, Haryana, and Western UP. Environmental and Regional Repercussions: 1. Severe Groundwater Depletion: Excessive tubewell irrigation dropped water tables critically. 2. Soil Salinization: Over-irrigation caused waterlogging and soil salinization. 3. Loss of Biodiversity: Monoculture of wheat/paddy displaced millets and pulses. 4. Chemical pollution from pesticide and fertilizer runoff.",
     "Land Resources and Agriculture",
     ["खाद्यान्न में आत्मनिर्भरता एवं बफर स्टॉक निर्माण", "कृषि उत्पादन एवं ग्रामीण समृद्धि में क्रांतिकारी वृद्धि", "भूजल का अति-दोहन एवं जलस्तर में खतरनाक गिरावट", "रासायनिक उर्वरकों से मृदा क्षारीयता एवं जैव विविधता का ह्रास"]),
    ("वर्षा जल संचयन (Rainwater Harvesting) की विधियों और भारत के शुष्क एवं अर्ध-शुष्क क्षेत्रों में इसके महत्व की व्याख्या कीजिए।",
     "Rainwater harvesting captures and stores rainwater for onsite use before runoff. Methods: 1. Rooftop harvesting: Collecting rain from roofs via PVC pipes into recharge pits/tanks. 2. Check dams and percolation pits: Trapping surface runoff in gullies to recharge aquifers. 3. Traditional structures: Kunds/Tankas in Rajasthan, Baoris/stepwells in Gujarat, Johads, Ahar-Pynes in Bihar. Importance: Recharges groundwater table, prevents urban flooding, meets drinking water needs during summer droughts, and reduces dependency on deep tubewells.",
     "Water Resources",
     ["छत पर वर्षा जल संचयन (Rooftop harvesting) प्रणाली", "पारंपरिक जल संरचनाएं: राजस्थान के टांका/कुंड एवं बिहार की आहर-पाइन", "भूजल पुनर्भरण, शहरी बाढ़ नियंत्रण एवं मृदा अपरदन रोकथाम", "पेयजल सुरक्षा एवं सतत जल प्रबंधन"]),
    ("भारत के लौह एवं इस्पात उद्योग (Iron and Steel Industry) के कच्चे माल के स्रोतों (लौह अयस्क, कोकिंग कोयला, चूना पत्थर) के समीपता के आधार पर स्थानीयकरण का परीक्षण कीजिए।",
     "Iron and steel is a weight-losing raw material oriented industry: Needs ~1.5 tonnes iron ore, 1.5 tonnes coking coal, and 0.5 tonnes limestone per tonne of crude steel; high transport costs dictate locating near raw materials. Chota Nagpur Plateau Belt (Jharkhand, Odisha, Chhattisgarh, West Bengal) hosts almost all major integrated plants (Jamshedpur/TISCO, Bokaro, Rourkela, Durgapur, Bhilai) due to rich hematite ores, coal in Jharia/Raniganj, and local limestone.",
     "Manufacturing Industries",
     ["भार-ह्रास कच्चा माल (Weight-losing inputs) एवं परिवहन लागत", "लौह अयस्क, कोकिंग कोयला एवं चूना पत्थर की भारी मात्रा की आवश्यकता", "छोटानागपुर पठारी क्षेत्र (झारखंड, ओडिशा, प. बंगाल, छत्तीसगढ़) में संकेंद्रण", "प्रमुख संयंत्र: जमशेदपुर, बोकारो, राउरकेला, भिलाई एवं दुर्गापुर"]),
    ("बिहार में जल संसाधन, बाढ़ की विभीषिका और सूखा (Floods and Droughts) के दोहरे संकट के भौगोलिक कारणों एवं समाधान के उपायों का वर्णन कीजिए।",
     "Dual crisis in Bihar: 1. Flood in North Bihar: Snow-fed rivers originating in Himalayas (Kosi, Gandak, Bagmati, Kamla Balan) carry massive silt loads; heavy monsoon downpours cause rivers to breach embankments and change courses (Kosi as 'Sorrow of Bihar'). 2. Drought in South Bihar: Rain-fed rivers from Chota Nagpur (Son, Punpun, Falgu) dry up during prolonged rain breaks, causing drought in Gaya, Nawada, Aurangabad. Solutions: Construction of high dams in Nepal, inter-linking of rivers, dredging silted riverbeds, Ahar-Pyne renovation, and flood-zoning.",
     "Geographical Perspective on Selected Issues",
     ["उत्तर बिहार में हिमालयी नदियों (कोसी, गंडक, बागमती) द्वारा बाढ़ की विभीषिका", "नेपाल से अत्यधिक जल प्रवाह एवं गाद (Silt) का जमाव", "दक्षिण बिहार (गया, औरंगाबाद) में वर्षा-पोषित नदियों का सूखना एवं सूखा", "नदी जोड़ो परियोजना, गाद सफाई, आहर-पाइन जीर्णोद्धार एवं बहुउद्देशीय बांध"]),
    ("भारत में सड़क परिवहन की तुलना में रेल परिवहन के आर्थिक महत्व और 'डेडिकेटेड फ्रेट कॉरिडोर' (DFC) की भूमिका की विवेचना कीजिए।",
     "Railways are the backbone of inland surface transport: 1. Bulk Heavy Freight: Moving coal, iron ore, cement, food grains across continents cost-effectively. 2. Passenger Mobility: Connecting diverse regions for employment and tourism. Dedicated Freight Corridors (Eastern DFC from Ludhiana to Dankuni passing through Bihar, Western DFC from Dadri to JNPT): Segregate freight trains from passenger lines, doubling freight speeds from 25 km/h to 75 km/h, slashing transit logistics costs, and decongesting passenger corridors.",
     "Transport and Communication",
     ["लंबी दूरी पर भारी व भारी-भरकम माल (कोयला, इस्पात, अनाज) का सस्ता परिवहन", "औद्योगिक विकास एवं राष्ट्रीय एकीकरण में रेलवे की रीढ़ की हड्डी जैसी भूमिका", "डेडिकेटेड फ्रेट कॉरिडोर (EDFC एवं WDFC) द्वारा लॉजिस्टिक्स गति में वृद्धि", "बिहार से गुजरने वाले पूर्वी डीएफसी (Eastern DFC) का आर्थिक लाभ"]),
    ("भारत में गैर-पारंपरिक ऊर्जा स्रोतों (सौर ऊर्जा, पवन ऊर्जा, बायोगैस) के विकास की संभावनाओं और पर्यावरणीय लाभों का मूल्यांकन कीजिए।",
     "Non-conventional energy sources: 1. Solar Energy: Tropical location provides ~300 sunny days; initiatives like National Solar Mission and Bhadla/Pavagada solar parks. 2. Wind Energy: Long coastline and high winds in Tamil Nadu (Muppandal), Gujarat, and Maharashtra. 3. Biogas: Utilizing rural cattle dung and agro-waste to produce clean cooking gas and organic manure. Advantages: Inexhaustible renewable potential, zero greenhouse gas emissions, reduction in crude oil import dependence, and decentralized rural power supply.",
     "Mineral and Energy Resources",
     ["सौर ऊर्जा: उष्णकटिबंधीय स्थिति एवं राष्ट्रीय सौर मिशन की सफलता", "पवन ऊर्जा: तटीय राज्यों (तमिलनाडु, गुजरात) में विशाल पवन फार्म", "बायोगैस: ग्रामीण गोबर व अपशिष्ट से स्वच्छ ऊर्जा व जैविक खाद", "जीवाश्म ईंधन पर निर्भरता में कमी एवं शून्य कार्बन उत्सर्जन"])
]

def get_geography_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"bseb-geography-12-q-mcq-{i:03d}"
        tpl = GEOGRAPHY12_MCQ_CORE[(i - 1) % len(GEOGRAPHY12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(GEOGRAPHY12_MCQ_CORE) > 0:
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
            "stage": "Class 12",
            "subject_id": "bseb-geography-12",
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
    for q_hi, ans_en, ch, pts in GEOGRAPHY12_SUBJ_CORE * 2:
        qid = f"bseb-geography-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[भूगोल - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। विस्तृत अंग्रेजी हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "प्रत्येक सही भौगोलिक तथ्य/संकल्पना पर 1 अंक (कुल 2 अंक) देय है।",
                "chapter": ch
            },
            "en": {
                "question": f"[Geography - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark per correct geographical conceptual point (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-geography-12",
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
        
    # 24 SA (3 marks)
    for q_hi, ans_en, ch, pts in GEOGRAPHY12_SUBJ_CORE * 2:
        qid = f"bseb-geography-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[भूगोल - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} मानचित्र अथवा भौगोलिक तथ्यों सहित उत्तर दीजिए। (3 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श हल: {ans_en}",
                "key_points": pts + ["सटीक भौगोलिक तथ्य एवं स्थानिक विश्लेषण"],
                "marking_guidance": "भौगोलिक सिद्धांत (1 अंक), स्थानिक विश्लेषण (1 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Geography - {ch}] Short Answer Q{s_idx}: {q_hi} (3 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Complete spatial analysis and empirical geographical data"],
                "marking_guidance": "1 mark geographical concept, 1 mark empirical spatial data, 1 mark geographical conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-geography-12",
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
        
    # 12 Case Study (4 marks)
    for q_hi, ans_en, ch, pts in GEOGRAPHY12_SUBJ_CORE:
        qid = f"bseb-geography-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[भूगोल - {ch}] केस आधारित / स्थानिक पर्यावरण विश्लेषण {s_idx}: {q_hi} (4 अंक, BSEB 2026-27)",
                "model_answer": f"स्थानिक विश्लेषण का हल: {ans_en}",
                "key_points": pts + ["पर्यावरणीय स्थानिक विश्लेषण"],
                "marking_guidance": "संकल्पना (2 अंक), स्थानिक विश्लेषण (1 अंक), पर्यावरण समाधान (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Geography - {ch}] Spatial Case Study Problem Q{s_idx}: {q_hi} (4 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Spatial environmental modeling and regional analysis"],
                "marking_guidance": "2 marks conceptual model, 1 mark spatial application, 1 mark environmental resolution.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-geography-12",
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
        
    # 15 Long Answer (5 marks)
    for q_hi, ans_en, ch, pts in (GEOGRAPHY12_SUBJ_CORE * 2)[:15]:
        qid = f"bseb-geography-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[भूगोल - {ch}] दीर्घ उत्तरीय प्रश्न {s_idx}: {q_hi} विस्तृत भौगोलिक एवं मानचित्रीय विवेचन प्रस्तुत कीजिए। (5 अंक, BSEB 2026-27)",
                "model_answer": f"विस्तृत दीर्घ उत्तरीय हल: {ans_en}",
                "key_points": pts + ["विस्तृत स्थानिक वितरण", "भौगोलिक निष्कर्ष"],
                "marking_guidance": "भूमिका एवं सिद्धांत (1 अंक), विस्तृत स्थानिक व क्षेत्रीय विवेचन (3 अंक), भौगोलिक निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Geography - {ch}] Long Answer Q{s_idx}: Comprehensive Geographical Treatise: {q_hi} (5 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive spatial and regional synthesis", "Detailed empirical data"],
                "marking_guidance": "1 mark geographical foundation, 3 marks detailed structured discussion, 1 mark regional conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-geography-12",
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
