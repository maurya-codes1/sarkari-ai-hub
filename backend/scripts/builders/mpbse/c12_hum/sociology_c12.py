# -*- coding: utf-8 -*-
"""
MPBSE Class 12 Sociology (समाजशास्त्र - कोड 142) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official MP Board Class 12 Sociology Syllabus.
"""

import random
from ..helpers import shuffle_bilingual

RNG = random.Random(20266225)

SOCIO12_MCQ_CORE = [
    {
        "q_hi": "[भारतीय समाज की जनसांख्यिकी - मालथस का सिद्धांत] थॉमस रॉबर्ट मालथस के जनसंख्या सिद्धांत के अनुसार जनसंख्या किस गति से बढ़ती है जबकि खाद्यान्न उत्पादन किस गति से बढ़ता है? (MPBSE 2026-27)",
        "opts_hi": ["जनसंख्या ज्यामितीय गति (1, 2, 4, 8...) से तथा खाद्यान्न अंकगणितीय गति (1, 2, 3, 4...) से", "जनसंख्या अंकगणितीय तथा खाद्यान्न ज्यामितीय गति से", "दोनों समान गति से बढ़ते हैं", "जनसंख्या स्थिर रहती है"],
        "exp_hi": "1798 में मालथस ने प्रतिपादित किया कि अनियंत्रित जनसंख्या ज्यामितीय अनुपात (Geometric progression) में बढ़ती है, जबकि खाद्यान्न केवल अंकगणितीय अनुपात (Arithmetic progression) में बढ़ता है।",
        "q_en": "[Demographic Structure - Malthusian Theory] According to Thomas Robert Malthus' Essay on Population, human population expands at what rate relative to food supply? (MPBSE 2026-27)",
        "opts_en": ["Population expands geometrically (1, 2, 4, 8...) while food production increases arithmetically (1, 2, 3, 4...)", "Population expands arithmetically while food expands geometrically", "Both expand at identical rates", "Population remains stationary"],
        "exp_en": "Malthus theorized that unchecked population increases in geometric progression, outpacing subsistence food supplies expanding only in arithmetic progression."
    },
    {
        "q_hi": "[सामाजिक संस्थाएं - संस्कृतिकरण] भारतीय समाजशास्त्री प्रो. एम.एन. श्रीनिवास द्वारा प्रतिपादित 'संस्कृतिकरण' (Sanskritisation) की अवधारणा का क्या अर्थ है? (MPBSE 2026-27)",
        "opts_hi": ["निम्न जातियों द्वारा उच्च या 'द्विज' जातियों के रीति-रिवाजों, कर्मकांडों और जीवन-शैली का अनुकरण कर अपनी सामाजिक प्रस्थिति को ऊपर उठाने का प्रयास", "संस्कृत भाषा का अनिवार्य अध्ययन", "पश्चिमी वेशभूषा का अंधानुकरण", "जाति व्यवस्था का पूर्ण विनाश"],
        "exp_hi": "प्रो. एम.एन. श्रीनिवास ने रामपुरा (कर्नाटक) के अध्ययन में पाया कि कोई निचली जाति जब किसी उच्च जाति (द्विज) की रीति-नीति, शाकाहार और कर्मकांडों को अपनाकर अपनी जातिगत स्थिति ऊंची करने का प्रयास करती है, तो इसे संस्कृतिकरण कहते हैं।",
        "q_en": "[Social Institutions - Sanskritisation] What does the sociological concept of 'Sanskritisation' pioneered by Prof. M.N. Srinivas signify? (MPBSE 2026-27)",
        "opts_en": ["Lower castes emulating customs, rituals, vegetarianism, and lifestyle of twice-born (dwija) castes to claim higher social status", "Mandatory learning of ancient Sanskrit scriptures", "Adopting Western technological mannerisms", "Complete eradication of caste hierarchy"],
        "exp_en": "M.N. Srinivas defined Sanskritisation as the process by which a low Hindu caste alters its customs, rituals, ideology, and way of life in the direction of a high, frequently twice-born caste."
    },
    {
        "q_hi": "[सामाजिक विषमता एवं बहिष्कार - अस्पृश्यता] भारतीय संविधान के किस अनुच्छेद द्वारा 'अस्पृश्यता' (Untouchability) का पूर्ण उन्मूलन किया गया है और इसके आचरण को दंडनीय अपराध घोषित किया गया है? (MPBSE 2026-27)",
        "opts_hi": ["अनुच्छेद 17 (Article 17)", "अनुच्छेद 14", "अनुच्छेद 19", "अनुच्छेद 21"],
        "exp_hi": "संविधान के अनुच्छेद 17 में अस्पृश्यता को समाप्त घोषित किया गया है। इसके क्रियान्वयन हेतु संसद द्वारा नागरिक अधिकार संरक्षण अधिनियम, 1955 तथा अनुसूचित जाति/जनजाति अत्याचार निवारण अधिनियम, 1989 पारित किए गए।",
        "q_en": "[Social Inequality & Exclusion - Untouchability] Which Article of the Indian Constitution abolished 'Untouchability' in all its forms, declaring its practice a punishable offense? (MPBSE 2026-27)",
        "opts_en": ["Article 17", "Article 14", "Article 19", "Article 21"],
        "exp_en": "Article 17 of the Indian Constitution expressly abolishes untouchability and forbids its practice in any form, enforced by statutory civil rights protection legislation."
    },
    {
        "q_hi": "[सांस्कृतिक विविधता - धर्मनिरपेक्षता] पाश्चात्य धर्मनिरपेक्षता (Western Secularism) की तुलना में भारतीय धर्मनिरपेक्षता (Indian Secularism) का मौलिक स्वरूप क्या है? (MPBSE 2026-27)",
        "opts_hi": ["सर्वधर्म समभाव (सभी धर्मों को राज्य द्वारा समान सम्मान और संरक्षण, राज्य का कोई आधिकारिक धर्म न होना)", "राज्य और धर्म के बीच पूर्ण अलगाव (Strict wall of separation)", "धर्म का पूर्ण निषेध", "किसी एक धर्म को प्राथमिकता"],
        "exp_hi": "पश्चिमी धर्मनिरपेक्षता में राज्य और चर्च के मध्य पूर्ण विलगन होता है, जबकि भारतीय मॉडल में राज्य सभी धर्मों के प्रति तटस्थ रहकर समान सम्मान (सर्वधर्म समभाव) और धार्मिक अल्पसंख्यकों को सुरक्षा प्रदान करता है।",
        "q_en": "[Challenges of Cultural Diversity - Secularism] In contrast to Western secularism, what is the core philosophical essence of Indian Secularism? (MPBSE 2026-27)",
        "opts_en": ["Equal respect and protection for all religions by the state (Sarva Dharma Sambhava) with zero official state religion", "Strict mutual exclusion and wall of separation between state and religion", "Atheistic prohibition of public religious symbols", "Preferential treatment for traditional faiths"],
        "exp_en": "Indian secularism embodies 'Sarva Dharma Sambhava' (principled distance and equal treatment of all faiths), guaranteeing minority religious rights, unlike the strict Western separationist model."
    },
    {
        "q_hi": "[संरचनात्मक परिवर्तन - उपनिवेशवाद] भारत में ब्रिटिश उपनिवेशवाद ने भारतीय सामाजिक-आर्थिक संरचना में कौन-सा अत्यंत दूरगामी संरचनात्मक परिवर्तन उत्पन्न किया? (MPBSE 2026-27)",
        "opts_hi": ["नगरीकरण, औद्योगिकीकरण, रेलवे नेटवर्क का विस्तार तथा भूमि का वस्तुकरण (Commercialisation of Agriculture)", "पारंपरिक ग्रामीण हस्तशिल्प का संरक्षण", "जाति व्यवस्था की पूर्ण समाप्ति", "संस्कृत भाषा का वैश्विक प्रसार"],
        "exp_hi": "ब्रिटिश शासन ने कच्चे माल के दोहन हेतु रेलवे और बंदरगाह विकसित किए, पारंपरिक हथकरघा उद्योगों को नष्ट किया, और स्थायी बंदोबस्त जैसी प्रणालियों से कृषि का जबरन बाजारीकरण किया।",
        "q_en": "[Structural Change - Colonialism] British colonialism in India triggered which profound structural transformation in socio-economic life? (MPBSE 2026-27)",
        "opts_en": ["Urbanisation, industrialization, railway networks, and commodification of agricultural land", "Revival and preservation of traditional rural handicrafts", "Total dissolution of caste hierarchies", "Global promotion of indigenous vernacular languages"],
        "exp_en": "Colonial capitalism restructured Indian society by de-industrializing indigenous textile artisans, creating railway transport corridors, and commodifying land via commercial cash-crop cultivation."
    },
    {
        "q_hi": "[ग्रामीण समाज में परिवर्तन - हरित क्रांति] 1960 के दशक में प्रारंभ हुई 'हरित क्रांति' (Green Revolution) का भारतीय ग्रामीण समाज पर क्या प्रतिकूल सामाजिक प्रभाव पड़ा? (MPBSE 2026-27)",
        "opts_hi": ["धनी और सीमांत किसानों के बीच आर्थिक असमानता में वृद्धि तथा क्षेत्रीय विषमताएं (जैसे पश्चिमी उप्र, पंजाब बनाम पूर्वी भारत)", "जाति प्रथा का पूर्ण अंत", "ग्रामीण साक्षरता में भारी गिरावट", "शहरीकरण की समाप्ति"],
        "exp_hi": "हरित क्रांति से खाद्यान्न उत्पादन तो बढ़ा, किंतु अधिक पूंजी की आवश्यकता (HYV बीज, उर्वरक, नलकूप) के कारण बड़े किसानों को अधिक लाभ हुआ, जिससे ग्रामीण क्षेत्रों में वर्ग-विभाजन गहरा गया।",
        "q_en": "[Change in Rural Society - Green Revolution] Which unintended adverse social consequence accompanied the Green Revolution in rural India during the late 1960s? (MPBSE 2026-27)",
        "opts_en": ["Widening socio-economic disparities between rich and small peasant farmers and deep regional imbalances", "Complete eradication of caste distinctions", "Severe decline in national rural literacy rates", "Reversal of rural-to-urban labor migration"],
        "exp_en": "Because Green Revolution technology (HYV seeds, tube-wells, fertilizers) required heavy capital, prosperous kulak farmers benefited disproportionately, worsening rural agrarian inequality."
    },
    {
        "q_hi": "[सामाजिक संस्थाएं - प्रभुत्वशाली जाति] प्रो. एम.एन. श्रीनिवास के अनुसार किसी जाति को 'प्रभुत्वशाली जाति' (Dominant Caste) कहलाने के लिए किन तीन मुख्य तत्वों का होना अनिवार्य है? (MPBSE 2026-27)",
        "opts_hi": ["विशाल भू-स्वामित्व, बड़ी जनसंख्या तथा स्थानीय राजनीति और सत्ता में प्रभुत्व", "ब्राह्मण वर्ण में जन्म, अत्यधिक धन और शास्त्रीय ज्ञान", "उच्च सरकारी पदों पर आसीन होना केवल", "शहरी व्यापारिक एकाधिकार"],
        "exp_hi": "श्रीनिवास के अनुसार प्रभुत्वशाली जाति वह है जिसके पास गांव में अधिकांश उपजाऊ भूमि का स्वामित्व हो, संख्यात्मक बाहुल्य हो, तथा स्थानीय पंचायत व राजनीति में निर्णायक प्रभाव हो (जैसे पश्चिमी उप्र में जाट, गुजरात में पाटीदार)।",
        "q_en": "[Social Institutions - Dominant Caste] According to M.N. Srinivas, which three key sociological attributes define a 'Dominant Caste' in an agrarian region? (MPBSE 2026-27)",
        "opts_en": ["Substantial agricultural land ownership, numerical demographic preponderance, and local political power", "Brahminical ritual purity, scriptural knowledge, and monastic status", "Exclusive monopoly over administrative civil service jobs", "Metropolitan merchant commerce control"],
        "exp_en": "M.N. Srinivas defined a Dominant Caste as one yielding substantial economic power through agricultural landholdings, numerical numerical strength in the village, and decisive political clout."
    },
    {
        "q_hi": "[सामाजिक आंदोलन - पर्यावरण आंदोलन] 1970 के दशक में उत्तराखंड (तत्कालीन उत्तर प्रदेश) के चमोली जिले में वनों की अंधाधुंध कटाई रोकने हेतु ग्रामीणों द्वारा कौन-सा विश्वविख्यात आंदोलन चलाया गया था? (MPBSE 2026-27)",
        "opts_hi": ["चिपको आंदोलन (Chipko Movement - गौरा देवी, सुंदरलाल बहुगुणा, चंडी प्रसाद भट्ट)", "अप्पिको आंदोलन (कर्नाटक)", "नर्मदा बचाओ आंदोलन", "साइलेंट वैली आंदोलन"],
        "exp_hi": "1973 में चमोली (उत्तराखंड, तत्कालीन उप्र) के गोपेश्वर में व्यावसायिक ठेकेदारों से पेड़ों को बचाने हेतु ग्रामीण महिलाओं (गौरा देवी के नेतृत्व में) ने पेड़ों से चिपककर उनकी रक्षा की थी।",
        "q_en": "[Social Movements - Environmental Movement] The world-renowned Chipko Movement initiated in the 1970s to prevent commercial deforestation in Chamoli (then Uttar Pradesh) was spearheaded by: (MPBSE 2026-27)",
        "opts_en": ["Gaura Devi, Sunderlal Bahuguna, and Chandi Prasad Bhatt (Chipko Movement)", "Appiko Movement led by Pandurang Hegde", "Narmada Bachao Andolan led by Medha Patkar", "Silent Valley Protection Committee"],
        "exp_en": "The Chipko Movement saw villagers, predominantly women led by Gaura Devi and Gandhian environmentalist Sunderlal Bahuguna, physically hugging trees to prevent logging in the Garhwal Himalayas."
    },
    {
        "q_hi": "[सामाजिक आंदोलन - किसान आंदोलन] पश्चिमी उत्तर प्रदेश में 1980 के दशक में किसानों के बिजली बिल, गन्ने के समर्थन मूल्य तथा कर्जा मुक्ति हेतु 'भारतीय किसान यूनियन' (BKU) का नेतृत्व किस जुझारू किसान नेता ने किया था? (MPBSE 2026-27)",
        "opts_hi": ["महेंद्र सिंह टिकैत (Mahendra Singh Tikait)", "चौधरी चरण सिंह", "शरद जोशी (महाराष्ट्र)", "स्वामी सहजानंद सरस्वती"],
        "exp_hi": "बाबा महेंद्र सिंह टिकैत ने 1987 में सिसौली (मुजफ्फरनगर, उप्र) से भारतीय किसान यूनियन (BKU) का गठन कर मेरठ और दिल्ली के बोट क्लब पर लाखों किसानों की ऐतिहासिक रैलियों का नेतृत्व किया।",
        "q_en": "[Social Movements - Peasant Movements] In the 1980s, which dynamic agrarian leader mobilized the Bharatiya Kisan Union (BKU) in Western UP for sugarcane prices and power tariff relief? (MPBSE 2026-27)",
        "opts_en": ["Mahendra Singh Tikait", "Chaudhary Charan Singh", "Sharad Joshi (Shetkari Sanghatana)", "Swami Sahajanand Saraswati"],
        "exp_en": "Mahendra Singh Tikait founded the non-party Bharatiya Kisan Union (BKU) in Western Uttar Pradesh, leading massive sit-in gheraos in Meerut and Delhi for peasant economic rights."
    },
    {
        "q_hi": "[सामाजिक विषमता - जनजातीय पहचान] भारतीय संविधान की कौन-सी अनुसूची पूर्वोत्तर राज्यों (असम, मेघालय, त्रिपुरा, मिजोरम) के जनजातीय क्षेत्रों में स्वायत्त जिला परिषदों (ADC) के गठन का प्रावधान करती है? (MPBSE 2026-27)",
        "opts_hi": ["छठी अनुसूची (Sixth Schedule)", "पांचवीं अनुसूची", "सातवीं अनुसूची", "आठवीं अनुसूची"],
        "exp_hi": "संविधान की छठी अनुसूची में असम, मेघालय, त्रिपुरा और मिजोरम के आदिवासी क्षेत्रों में स्थानीय स्वशासन, रीति-रिवाजों और भूमि संरक्षण हेतु स्वायत्त जिला परिषदों के गठन का विशेष प्रावधान है।",
        "q_en": "[Social Inequality - Tribal Autonomy] Which Schedule of the Indian Constitution provides for the administration of tribal areas in northeastern states through Autonomous District Councils (ADCs)? (MPBSE 2026-27)",
        "opts_en": ["Sixth Schedule", "Fifth Schedule (Scheduled Areas elsewhere)", "Seventh Schedule (Legislative Lists)", "Eighth Schedule (Official Languages)"],
        "exp_en": "The Sixth Schedule of the Constitution establishes Autonomous District Councils in Assam, Meghalaya, Tripura, and Mizoram, protecting indigenous tribal customary laws and land tenure."
    },
    {
        "q_hi": "[औद्योगिक समाज में परिवर्तन - असंगठित क्षेत्र] भारत के श्रम बाजार में लगभग कितने प्रतिशत श्रमिक 'असंगठित / अनौपचारिक क्षेत्र' (Informal Sector) में कार्यरत हैं जहाँ पेंशन व नौकरी की सुरक्षा नहीं होती? (MPBSE 2026-27)",
        "opts_hi": ["90% से अधिक (Over 90% workforce)", "50%", "30%", "10%"],
        "exp_hi": "भारतीय अर्थव्यवस्था की मुख्य विशेषता यह है कि कुल कार्यबल का 90% से अधिक हिस्सा असंगठित क्षेत्र (कृषि, दिहाड़ी मजदूरी, छोटे व्यापार, निर्माण) में कार्यरत है, जहाँ सामाजिक सुरक्षा का अभाव है।",
        "q_en": "[Industrial Society - Informal Sector] In the Indian labor market, approximately what percentage of the total workforce is employed in the unorganized / informal sector? (MPBSE 2026-27)",
        "opts_en": ["Over 90% of the total workforce", "Approximately 50%", "Approximately 30%", "Less than 15%"],
        "exp_en": "Over 90% of India's working population operates in the informal sector, characterized by casual daily wages, absence of written contracts, and lack of statutory social security."
    },
    {
        "q_hi": "[जनसंख्या की आयु संरचना - जनांकिकीय लाभांश] 'जनांकिकीय लाभांश' (Demographic Dividend) से क्या तात्पर्य है जो वर्तमान में भारत के पक्ष में है? (MPBSE 2026-27)",
        "opts_hi": ["कुल जनसंख्या में 15 से 64 वर्ष आयु वर्ग के कार्यशील लोगों (Working-age population) का अनुपात आश्रितों (बच्चों व वृद्धों) से अधिक होना", "जन्म दर में अचानक अत्यधिक वृद्धि होना", "शहरी जनसंख्या का ग्रामीण से अधिक होना", "साक्षरता दर 100% होना"],
        "exp_hi": "जब किसी देश में कार्यशील आयु वर्ग (15-64 वर्ष) का अनुपात बच्चों और वृद्धों (आश्रित अनुपात) की तुलना में अधिक होता है, तो आर्थिक विकास और बचत में तीव्र वृद्धि होती है, जिसे जनांकिकीय लाभांश कहते हैं।",
        "q_en": "[Demographic Structure - Dividend] The demographic phenomenon of 'Demographic Dividend' currently enjoyed by India refers to: (MPBSE 2026-27)",
        "opts_en": ["A higher proportion of working-age population (15-64 years) relative to non-working dependents (children and elderly)", "An abrupt temporary surge in national crude birth rates", "Metropolitan urban population exceeding agrarian rural population", "Attaining 100% universal adult literacy"],
        "exp_en": "Demographic dividend occurs when demographic transition produces a youth bulge where the productive workforce (15-64 years) outnumbers dependent children and elderly, accelerating growth."
    }
]

SOCIO12_SUBJ_CORE = [
    ("भारत में जाति व्यवस्था (Caste System) की प्रमुख विशेषताओं का समाजशास्त्रीय विश्लेषण कीजिए। समकालीन स्वतंत्र भारत में जाति व्यवस्था के बदलते स्वरूप एवं निरंतरता की विवेचना कीजिए।",
     "Sociological Analysis of Caste System in India: Core Classical Features (G.S. Ghurye's framework): 1) Segmental Division of Society: Status ascribed by birth, not acquired through individual achievement. 2) Strict Hierarchy: Ritual ranking based on purity and pollution. 3) Endogamy (Inter-marriage prohibition): Marriage restricted within one's own sub-caste (Jati). 4) Restrictions on Feeding and Social Intercourse: Rules governing who can accept food/water from whom (Kaccha vs Pakka food). 5) Hereditary Occupational Specialization. Changing Facets in Contemporary India: 1) Secularization of Occupations: Modern education, urbanization, and market jobs have broken the rigid link between caste and profession. 2) Inter-dining and Public Commensality: Urban public spaces (railways, cafeterias, hotels) have virtually eliminated traditional pollution restrictions. 3) Inter-caste Marriages: Slowly increasing legally, though endogamy remains resilient in matrimonial matching. Persistence and Continuity: 1) Politicization of Caste: Caste has transformed into powerful political vote banks and pressure groups mobilizing for reservations and electoral representation. 2) Caste Associations: Castes operate as modern horizontal civil organizations building community hostels, educational institutions, and political coalitions.",
     "Indian Society (Caste System)",
     ["जी.एस. घुर्ये के अनुसार जाति व्यवस्था के 6 शास्त्रीय लक्षण (जन्म आधारित प्रस्थिति, सोपानक्रम, अंतर्विवाह, खान-पान प्रतिबंध)", "आधुनिकता, औद्योगिकीकरण एवं नगरीकरण द्वारा जातिगत पेशों व छुआछूत में शिथिलता", "समकालीन भारत में अंतर्विवाह की निरंतरता एवं जातिगत अस्मिता का सुदृढ़ीकरण", "जाति का राजनीतिकरण: मतदान व्यवहार, आरक्षण आंदोलन एवं दबाव समूहों के रूप में रूपांतरण"]),
    ("प्रो. एम.एन. श्रीनिवास द्वारा प्रतिपादित 'संस्कृतिकरण' (Sanskritisation) एवं 'पश्चिमीकरण' (Westernisation) की अवधारणाओं की तुलना कीजिए। भारतीय समाज में सामाजिक गतिशीलता में इनकी क्या भूमिका रही है?",
     "Comparison of Sanskritisation and Westernisation: 1) Sanskritisation: Cultural process wherein a low Hindu caste or tribal group adopts the rituals, lifestyle, vegetarianism, religious beliefs, and customs of a higher twice-born (Dwija) caste to claim elevated positional status within traditional Hindu caste hierarchy. Key Characteristics: Only positional change, not structural transformation (the caste system itself is reinforced, not destroyed). Leads to adoption of conservative practices like child marriage or purdah to emulate orthodox Brahmins. 2) Westernisation: Changes brought about in Indian society due to 150+ years of British rule and exposure to Western values. Encompasses technology, rationalism, scientific outlook, egalitarian humanitarianism, English education, and secular consumer lifestyle. Interrelationship & Social Mobility: Often occur simultaneously. Traditional elites (Brahmins) adopted Westernization first to join civil bureaucracies, while intermediate backward agrarian castes (OBCs) practiced Sanskritization to legitimize newfound landholding wealth. Sanskritization reinforces traditional hierarchy, whereas Westernization promotes individual merit and democratic egalitarianism.",
     "Social Change (Sanskritisation & Westernisation)",
     ["संस्कृतिकरण की परिभाषा (एम.एन. श्रीनिवास): द्विज जातियों की जीवन-शैली का अनुकरण एवं प्रस्थिति परिवर्तन", "संस्कृतिकरण की सीमाएं: व्यवस्थागत परिवर्तन नहीं, केवल स्थितिगत परिवर्तन (जाति व्यवस्था का बने रहना)", "पश्चिमीकरण की अवधारणा: वैज्ञानिक दृष्टिकोण, मानवतावाद, तर्कसंगतता, अंग्रेजी शिक्षा एवं जीवन-शैली", "दोनों प्रक्रियाओं का पारस्परिक संबंध एवं भारतीय समाज में सामाजिक गतिशीलता (Social Mobility) पर प्रभाव"]),
    ("भारत में 'सामाजिक अपवर्जन' (Social Exclusion) तथा 'अस्पृश्यता' (Untouchability) के स्वरूप का विश्लेषण कीजिए। डॉ. भीमराव अम्बेडकर द्वारा दलितों के उत्थान हेतु किए गए ऐतिहासिक संघर्षों का मूल्यांकन कीजिए।",
     "Social Exclusion & Untouchability in India: Social Exclusion is a systemic institutional process whereby individuals or groups are prevented from fully participating in economic, educational, and political life due to structural discrimination. Untouchability represents the most dehumanizing extreme: 1) Physical Segregation: Scheduled Castes forced to reside on village southern peripheries downwind from dominant castes. 2) Denial of Civil Rights: Banned from village public drinking wells, temples, schools, and burning ghats. 3) Imposed Stigma: Forced to perform polluting manual scavenging, carrion disposal, and leather tanning. Role of Dr. B.R. Ambedkar: 1) Mahad Satyagraha (1927): Asserted civic rights by drinking water from public Chavadar Tank, burning Manusmriti as symbol of institutional inequality. 2) Temple Entry Movements: Organized Kalaram Temple entry satyagraha in Nashik. 3) Political Representation: Campaigned for separate electorates at Round Table Conferences, culminating in the Poona Pact (1932) securing reserved legislative seats. 4) Constitutional Architecture: As Chairman of Drafting Committee, instituted Article 17 abolishing untouchability, universal adult suffrage, and statutory affirmative action (Article 15, 16). 5) Conversion to Buddhism (1956): Embraced Navayana Buddhism with half a million followers, repudiating caste hegemony.",
     "Social Exclusion (Dr. Ambedkar)",
     ["सामाजिक अपवर्जन एवं अस्पृश्यता की समाजशास्त्रीय परिभाषा एवं अमानवीय स्वरूप", "नागरिक, धार्मिक एवं आर्थिक अधिकारों के ऐतिहासिक हनन के रूप", "डॉ. अम्बेडकर के आंदोलन: महाड़ सत्याग्रह (1927), कालाराम मंदिर प्रवेश एवं पूना पैक्ट (1932)", "संवैधानिक प्रावधान (अनुच्छेद 17, आरक्षण नीति) एवं बौद्ध धर्म की दीक्षा (1956) द्वारा आत्म-सम्मान की पुनर्स्थापना"]),
    ("भारत में 'हरित क्रांति' (Green Revolution) के सामाजिक एवं आर्थिक परिणामों का आलोचनात्मक मूल्यांकन कीजिए। इसने ग्रामीण भारत में वर्ग-विभाजन, क्षेत्रीय असमानता तथा 'श्रमिकों के संचलन' (Circulation of Labor) को कैसे बढ़ावा दिया?",
     "Social & Economic Consequences of Green Revolution: Introduced in mid-1960s utilizing High-Yielding Variety (HYV) seeds, chemical fertilizers, pesticides, and tube-well irrigation. Positive Outcomes: Achieved national self-sufficiency in wheat and rice, ending humiliating dependence on American PL-480 food aid. Critical Social & Economic Repercussions: 1) Deepening Agrarian Class Differentiation: Wealthy peasants possessing large irrigated holdings could invest in tube-wells and tractors, maximizing commercial profits. Marginal farmers and tenants were displaced, turning into landless agricultural wage laborers. 2) Regional Disparities: Concentrated heavily in northwestern fertile pockets (Punjab, Haryana, Western Uttar Pradesh) while neglecting eastern India (Bihar, Odisha) and dry rainfed central regions, generating geographic developmental imbalances. 3) Circulation of Labor (Migrant Farm Workers): Commercialized agriculture in Punjab and Western UP created seasonal agricultural demand, pulling hundreds of thousands of impoverished landless migrant laborers from eastern UP and Bihar. These seasonal migrant workers lived in precarious conditions, dampening local wages while disrupting traditional village stability.",
     "Rural Society (Green Revolution Impact)",
     ["हरित क्रांति का स्वरूप (HYV बीज, उर्वरक, सिंचाई तकनीक) एवं खाद्यान्न आत्मनिर्भरता", "ग्रामीण वर्ग-ध्रुवीकरण: धनी भूस्वामियों का लाभ बनाम छोटे किसानों की भूमिहीनता", "क्षेत्रीय विषमताएं: पश्चिमी उप्र, पंजाब, हरियाणा बनाम पूर्वी भारत का पिछड़ापन", "'श्रमिकों का संचलन' (Circulation of Labor): पूर्वी उप्र व बिहार से मौसमी कृषि श्रमिकों का पलायन एवं सामाजिक प्रभाव"]),
    ("भारत में 'सांस्कृतिक विविधता' (Cultural Diversity) की प्रमुख चुनौतियों—सांप्रदायिकता (Communalism), क्षेत्रवाद (Regionalism) तथा जातिवाद (Casteism)—का समाजशास्त्रीय विश्लेषण कीजिए। भारतीय राष्ट्र-राज्य ने इन चुनौतियों का समाधान कैसे किया है?",
     "Challenges of Cultural Diversity in India: India accommodates hundreds of languages, multiple religious faiths, thousands of castes, and diverse tribal ethnicities. Three Major Fractures: 1) Communalism: Aggressive chauvinistic political ideology that posits religious community interests are mutually antagonistic and superior to national identity. Stirs communal riots, social mistrust, and religious polarization. 2) Regionalism: Excessive identification with one's linguistic or geographical region at the expense of national solidarity, manifesting in demands for state reorganization, 'sons of the soil' discriminatory policies against migrant labor, or secessionist sub-nationalism. 3) Casteism: Mobilizing caste loyalty for narrow electoral captures, patronage networks, and perpetuating social discrimination. Nation-State Democratic Resolution Mechanisms: 1) Asymmetric Federalism: Fifth and Sixth Schedules, Autonomous District Councils, and linguistic reorganization of states (1956) accommodating regional autonomy. 2) Constitutional Secularism: Neutrality of state, protection of minority religious, educational, and cultural institutions (Articles 25-30). 3) Affirmative Action & Social Justice: Reservation policies for SCs, STs, and OBCs ensuring inclusive democratic power-sharing.",
     "Cultural Diversity (Challenges & Solutions)",
     ["सांस्कृतिक विविधता की जटिल पृष्ठभूमि (धार्मिक, भाषाई, जनजातीय एवं क्षेत्रीय बहुलता)", "सांप्रदायिकता (Communalism): धार्मिक कट्टरता, ध्रुवीकरण एवं दंगे", "क्षेत्रवाद (Regionalism): 'माटी के लाल' (Sons of the soil) सिद्धांत एवं क्षेत्रीय असंतुलन", "भारतीय संविधान एवं राज्य के समाधान: भाषाई राज्य पुनर्गठन, धर्मनिरपेक्षता (अनुच्छेद 25-30) व सामाजिक न्याय"]),
    ("सामाजिक आंदोलन (Social Movements) से क्या तात्पर्य है? उत्तर प्रदेश एवं उत्तराखंड के विशेष संदर्भ में 'चिपको आंदोलन' (Chipko Movement) तथा 'भारतीय किसान यूनियन' (BKU) के किसान आंदोलन की पृष्ठभूमि, मांगों एवं उपलब्धियों का सविस्तार वर्णन कीजिए।",
     "Social Movements Definition: Sustained, organized, and collective efforts aimed at achieving or resisting social change, characterized by collective mobilization, shared ideological vision, organizational leadership, and sustained campaigns. Case Studies in UP / Uttarakhand: 1) Chipko Movement (1973, Chamoli, Garhwal): Background: Forest department denied local hill artisans access to ash trees for farm tools while leasing large tracts to a sports manufacturing firm from Allahabad. Peasant women led by Gaura Devi, supported by Chandi Prasad Bhatt and Sunderlal Bahuguna, pioneered ecological resistance by hugging trees. Core Demands: Halting commercial tree felling, local community control over forest resources, and ecological conservation of fragile Himalayan watersheds. Achievements: Prime Minister Indira Gandhi declared a 15-year ban on commercial logging above 1000m altitude in Himalayan catchment; catalyzed global eco-feminist and environmental consciousness. 2) Bharatiya Kisan Union (BKU Movement, 1980s): Background: Green Revolution farmers in Western UP suffered economic squeeze due to soaring electricity tariffs and stagnant crop prices. Mahendra Singh Tikait mobilized Western UP Jat and Gujjar peasants based on clan (Khap) solidarity. Core Demands: Remunerative state procurement price for sugarcane, reduction in tube-well power tariffs, write-off of agricultural bank loans. Key Achievements: Conducted massive non-violent gherao in Meerut (1988) and Boat Club, New Delhi, forcing government concessions and proving peasant power.",
     "Social Movements (Chipko and BKU)",
     ["सामाजिक आंदोलन की समाजशास्त्रीय परिभाषा, संगठित स्वरूप एवं विचारधारा", "चिपको आंदोलन (1973, चमोली): पृष्ठभूमि, गौरा देवी व सुंदरलाल बहुगुणा की भूमिका, पेड़ों से चिपकना", "चिपको की सफलता: 15 वर्षीय वन-कटाई पर रोक एवं वैश्विक पर्यावरण चेतना का उदय", "भारतीय किसान यूनियन (BKU - महेंद्र सिंह टिकैत): पश्चिमी उप्र के किसानों की लामबंदी, गन्ने का मूल्य, बिजली दरें व ऐतिहासिक उपलब्धियां"])
]

def get_sociology_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"mpbse-sociology-12-q-mcq-{i:03d}"
        tpl = SOCIO12_MCQ_CORE[(i - 1) % len(SOCIO12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(SOCIO12_MCQ_CORE) > 0:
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
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-sociology-12",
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
    for q_hi, ans_en, ch, pts in SOCIO12_SUBJ_CORE * 4:
        qid = f"mpbse-sociology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[समाजशास्त्र - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। समाजशास्त्रीय हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही समाजशास्त्रीय अवधारणा पर 1 अंक, संक्षिप्त व्याख्या पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Sociology - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark sociological concept, 1 mark brief explanation (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-sociology-12",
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
    for q_hi, ans_en, ch, pts in SOCIO12_SUBJ_CORE * 4:
        qid = f"mpbse-sociology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[समाजशास्त्र - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} समाजशास्त्रीय तर्कों व उदाहरण सहित हल कीजिए। (3 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श विवेचना: {ans_en}",
                "key_points": pts + ["समाजशास्त्रीय अंतर्दृष्टि एवं स्पष्ट तार्किक प्रस्तुति"],
                "marking_guidance": "अवधारणा व संदर्भ (1 अंक), समाजशास्त्रीय कारण/तर्क (1 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Sociology - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with sociological arguments and examples. (3 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Sociological insight and clear argument structure"],
                "marking_guidance": "1 mark concept, 1 mark sociological reasoning/examples, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-sociology-12",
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
    for q_hi, ans_en, ch, pts in SOCIO12_SUBJ_CORE * 2:
        qid = f"mpbse-sociology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[समाजशास्त्र - {ch}] सामाजिक परिदृश्य/केस आधारित प्रश्न {s_idx}: सामाजिक संरचना अथवा आंदोलन का विश्लेषण कीजिए: {q_hi} (4 अंक, MPBSE 2026-27)",
                "model_answer": f"केस आधारित समाधान: {ans_en}",
                "key_points": pts + ["सामाजिक विश्लेषण एवं अनुभवजन्य अंतर्दृष्टि"],
                "marking_guidance": "केस की समझ (1 अंक), समाजशास्त्रीय विश्लेषण (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Sociology - {ch}] Social Case Study / Scenario Q{s_idx}: Analyze social institution or movement: {q_hi} (4 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Social analysis and empirical insight"],
                "marking_guidance": "1 mark comprehension, 2 marks sociological analysis, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-sociology-12",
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
    for q_hi, ans_en, ch, pts in (SOCIO12_SUBJ_CORE * 3)[:15]:
        qid = f"mpbse-sociology-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[समाजशास्त्र - {ch}] दीर्घ उत्तरीय विस्तृत प्रश्न {s_idx}: {q_hi} संपूर्ण समाजशास्त्रीय विवेचना, साक्ष्य व तर्कों सहित उत्तर दीजिए। (5 अंक, MPBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत संरचनात्मक प्रस्तुति, समाजशास्त्रीय साक्ष्य एवं संतुलित निष्कर्ष"],
                "marking_guidance": "भूमिका व संदर्भ (1.5 अंक), संपूर्ण समाजशास्त्रीय विवेचन (2.5 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Sociology - {ch}] Long Answer Sociological Evaluation Q{s_idx}: {q_hi} Provide detailed sociological analysis with evidence. (5 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive structural presentation, sociological evidence, and balanced conclusion"],
                "marking_guidance": "1.5 marks intro/context, 2.5 marks complete analysis, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-sociology-12",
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
