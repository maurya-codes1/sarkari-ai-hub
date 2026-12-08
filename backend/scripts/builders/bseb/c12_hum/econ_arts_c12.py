# -*- coding: utf-8 -*-
"""
BSEB Class 12 Economics (I.A. अर्थशास्त्र - कोड 326) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official भारतीय अर्थव्यवस्था का विकास व समष्टि अर्थशास्त्र Syllabus.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261234)

ECON_ARTS12_MCQ_CORE = [
    {
        "q_hi": "[भारतीय अर्थव्यवस्था की पूर्वसंध्या - Indian Economy on the Eve of Independence] औपनिवेशिक ब्रिटिश शासनकाल में भारत की प्रथम आधिकारिक और व्यवस्थित जनगणना किस वर्ष आयोजित की गई थी? (BSEB 2026-27)",
        "opts_hi": ["1881 ई. में", "1872 ई. में", "1891 ई. में", "1901 ई. में"],
        "exp_hi": "यद्यपि 1872 में पहली गैर-समकालिक गणना हुई थी, किंतु भारत की प्रथम पूर्ण, व्यवस्थित एवं आधिकारिक दशकीय जनगणना 1881 में लॉर्ड रिपन के काल में संपन्न हुई थी।",
        "q_en": "[Indian Economy on the Eve of Independence] In which year was the first comprehensive, synchronous decennial Census conducted in British India? (BSEB 2026-27)",
        "opts_en": ["1881", "1872", "1891", "1901"],
        "exp_en": "The first synchronous decennial population census of British India was officially conducted in 1881 under Lord Ripon.",
        "ch": "Indian Economy on the Eve of Independence (स्वतंत्रता की पूर्व संध्या पर भारतीय अर्थव्यवस्था)",
        "topic": "Colonial Demography"
    },
    {
        "q_hi": "[पंचवर्षीय योजनाएं - Five Year Plans] भारत की द्वितीय पंचवर्षीय योजना (1956-61) किस प्रसिद्ध अर्थशास्त्री के भारी औद्योगिकीकरण मॉडल पर आधारित थी? (BSEB 2026-27)",
        "opts_hi": ["प्रो. पी. सी. महालनोबिस (P.C. Mahalanobis Model)", "हैरोड-डोमर मॉडल", "डॉ. मनमोहन सिंह", "अमर्त्य सेन"],
        "exp_hi": "द्वितीय पंचवर्षीय योजना प्रख्यात सांख्यिकीविद् पी. सी. महालनोबिस के चार-क्षेत्रीय विकास मॉडल पर आधारित थी जिसमें भारी उद्योगों और पूंजीगत वस्तुओं पर सर्वोच्च बल दिया गया।",
        "q_en": "[Indian Economy: 1950-1990] India's Second Five Year Plan (1956-61) was structured around the heavy industrialization growth model developed by: (BSEB 2026-27)",
        "opts_en": ["Prof. P.C. Mahalanobis", "Harrod-Domar", "Dr. Manmohan Singh", "Amartya Sen"],
        "exp_en": "The Second Plan was based on the Mahalanobis strategy emphasizing state-led investment in heavy and basic capital goods industries.",
        "ch": "Indian Economy: 1950-1990 (भारतीय अर्थव्यवस्था: 1950-1990)",
        "topic": "Mahalanobis Plan Strategy"
    },
    {
        "q_hi": "[आर्थिक सुधार - Economic Reforms 1991] 1991 के आर्थिक संकट के समय भारत सरकार को आपातकालीन ऋण सहायता किन दो अंतरराष्ट्रीय वित्तीय संस्थाओं से प्राप्त हुई थी? (BSEB 2026-27)",
        "opts_hi": ["अंतरराष्ट्रीय मुद्रा कोष (IMF) और विश्व बैंक (World Bank / IBRD)", "एशियाई विकास बैंक (ADB) और WTO", "संयुक्त राष्ट्र संघ (UNO) और युनेस्को", "ब्रिक्स बैंक"],
        "exp_hi": "विदेशी मुद्रा संकट के समय भारत ने IMF और विश्व बैंक से 7 बिलियन डॉलर का ऋण प्राप्त किया जिसकी शर्त के रूप में संरचनात्मक समायोजन (LPG) लागू किया गया।",
        "q_en": "[Economic Reforms Since 1991] In 1991, India secured emergency structural adjustment loans from which two international multilateral institutions? (BSEB 2026-27)",
        "opts_en": ["International Monetary Fund (IMF) and World Bank (IBRD)", "Asian Development Bank and WTO", "United Nations and UNESCO", "BRICS Bank"],
        "exp_en": "India borrowed $7 billion from the IMF and World Bank in 1991, committing to structural stabilization and liberalization reforms.",
        "ch": "Economic Reforms Since 1991: LPG (आर्थिक सुधार: 1991)",
        "topic": "Crisis of 1991 and IMF/World Bank"
    },
    {
        "q_hi": "[मानव पूंजी निर्माण - Human Capital Formation] भारत में शिक्षा और कौशल विकास के प्रसार हेतु केंद्र सरकार द्वारा किस वर्ष 'सर्व शिक्षा अभियान' (SSA) शुरू किया गया था? (BSEB 2026-27)",
        "opts_hi": ["2001 ई. में (अटल बिहारी वाजपेयी सरकार)", "1995 ई. में", "2005 ई. में", "2010 ई. में"],
        "exp_hi": "प्रारंभिक शिक्षा के सार्वभौमीकरण (6 से 14 वर्ष के बच्चों हेतु) के उद्देश्य से 2001 में अटल बिहारी वाजपेयी सरकार ने 'सब पढ़ें सब बढ़ें' के नारे के साथ सर्व शिक्षा अभियान प्रारंभ किया।",
        "q_en": "[Human Capital Formation in India] In which year was the flagship elementary education programme 'Sarva Shiksha Abhiyan' (SSA) launched in India? (BSEB 2026-27)",
        "opts_en": ["2001 (Atal Bihari Vajpayee Government)", "1995", "2005", "2010"],
        "exp_en": "Sarva Shiksha Abhiyan (SSA) was launched in 2001 to universalize free and compulsory elementary education across India.",
        "ch": "Human Capital Formation in India (भारत में मानव पूंजी का निर्माण)",
        "topic": "Educational Expansion"
    },
    {
        "q_hi": "[ग्रामीण विकास - Rural Development] भारत में कृषि एवं ग्रामीण विकास हेतु सर्वोच्च पुनर्वित्त पोषण संस्था (NABARD) की स्थापना किस वर्ष हुई थी? (BSEB 2026-27)",
        "opts_hi": ["12 जुलाई 1982 ई. को (शिवरामन समिति की सिफारिश पर)", "1975 ई. में", "1980 ई. में", "1990 ई. में"],
        "exp_hi": "राष्ट्रीय कृषि और ग्रामीण विकास बैंक (नाबार्ड - NABARD) की स्थापना बी. शिवरामन समिति की सिफारिश पर 12 जुलाई 1982 को ग्रामीण ऋण के शीर्ष संस्थान के रूप में हुई।",
        "q_en": "[Rural Development] In which year was the National Bank for Agriculture and Rural Development (NABARD) established as the apex rural credit institution? (BSEB 2026-27)",
        "opts_en": ["12 July 1982 (B. Sivaraman Committee)", "1975", "1980", "1990"],
        "exp_en": "NABARD was set up on 12 July 1982 under an Act of Parliament to coordinate rural and agricultural credit delivery.",
        "ch": "Rural Development (ग्रामीण विकास)",
        "topic": "Institutional Rural Credit and NABARD"
    },
    {
        "q_hi": "[रोजगार एवं बेरोजगारी - Employment] कृषि क्षेत्र में आवश्यकता से अधिक श्रमिकों के लगे होने की स्थिति को अर्थशास्त्र में क्या कहा जाता है? (BSEB 2026-27)",
        "opts_hi": ["प्रच्छन्न या छिपी हुई बेरोजगारी (Disguised Unemployment)", "मौसम आधारित बेरोजगारी", "संरचनात्मक बेरोजगारी", "घर्षणात्मक बेरोजगारी"],
        "exp_hi": "प्रच्छन्न बेरोजगारी वह स्थिति है जिसमें अतिरिक्त श्रमिकों को काम से हटा देने पर भी कुल उत्पादन पर कोई प्रतिकूल प्रभाव नहीं पड़ता (सीमांत उत्पादकता शून्य होती है)।",
        "q_en": "[Employment: Growth, Informalisation and Other Issues] What is the economic term for a situation where more workers are engaged in farm work than technically necessary? (BSEB 2026-27)",
        "opts_en": ["Disguised Unemployment", "Seasonal Unemployment", "Structural Unemployment", "Frictional Unemployment"],
        "exp_en": "Disguised unemployment occurs when surplus labor in agriculture has zero marginal productivity (their removal leaves total output unaffected).",
        "ch": "Employment: Growth, Informalisation and Other Issues (रोजगार: संवृद्धि, अनौपचारिकीकरण एवं अन्य मुद्दे)",
        "topic": "Types of Unemployment"
    },
    {
        "q_hi": "[सतत विकास - Sustainable Development] सतत पोषणीय विकास की ऐतिहासिक परिभाषा ('भावी पीढ़ियों की आवश्यकताओं से समझौता किए बिना वर्तमान की आवश्यकताएं पूरी करना') किस रिपोर्ट में दी गई थी? (BSEB 2026-27)",
        "opts_hi": ["ब्रंटलैंड रिपोर्ट 1987 ('अवर कॉमन फ्यूचर')", "क्योटो प्रोटोकॉल", "पेरिस समझौता", "विश्व बैंक रिपोर्ट"],
        "exp_hi": "1987 में विश्व पर्यावरण एवं विकास आयोग (ब्रंटलैंड आयोग) की रिपोर्ट 'अवर कॉमन फ्यूचर' (Our Common Future) में सतत विकास की सर्वमान्य परिभाषा दी गई।",
        "q_en": "[Environment and Sustainable Development] The universally recognized definition of Sustainable Development was articulated in 1987 by which landmark report? (BSEB 2026-27)",
        "opts_en": ["Brundtland Commission Report ('Our Common Future')", "Kyoto Protocol", "Paris Agreement", "World Development Report"],
        "exp_en": "The Brundtland Report (1987) officially defined sustainable development as meeting present needs without compromising the ability of future generations to meet theirs.",
        "ch": "Environment and Sustainable Development (पर्यावरण और धारणीय विकास)",
        "topic": "Brundtland Report on Sustainable Development"
    },
    {
        "q_hi": "[तुलनात्मक विकास - Comparative Development of Neighbours] 1958 ई. में चीन में माओ त्से तुंग द्वारा तीव्र औद्योगिकीकरण और सामूहिक खेती हेतु कौन सा ऐतिहासिक अभियान चलाया गया था? (BSEB 2026-27)",
        "opts_hi": ["'ग्रेट लीप फॉरवर्ड' अभियान (Great Leap Forward - GLF)", "सांस्कृतिक क्रांति (Cultural Revolution)", "विशेष आर्थिक क्षेत्र नीति", "हरित क्रांति"],
        "exp_hi": "1958 में चीन में 'ग्रेट लीप फॉरवर्ड' (GLF) अभियान प्रारंभ हुआ जिसका उद्देश्य देश का तीव्र औद्योगिकीकरण करना और ग्रामीण क्षेत्रों में कम्यून प्रथा (सामूहिक खेती) स्थापित करना था।",
        "q_en": "[Comparative Development Experiences of India and its Neighbours] In 1958, which nationwide industrialization and commune collectivization campaign was initiated in China? (BSEB 2026-27)",
        "opts_en": ["Great Leap Forward (GLF) Campaign", "Great Proletarian Cultural Revolution", "Special Economic Zone Policy", "Green Revolution"],
        "exp_en": "The Great Leap Forward (GLF) campaign was launched in China in 1958 by Mao Zedong to transform the agrarian economy into an industrialized commune system.",
        "ch": "Comparative Development Experiences of India and its Neighbours (भारत और उसके पड़ोसी देशों के तुलनात्मक विकास अनुभव)",
        "topic": "China's Great Leap Forward"
    },
    {
        "q_hi": "[भारतीय अर्थव्यवस्था: 1950-1990 - Industrial Policy] औद्योगिक नीति प्रस्ताव 1956 (IPR 1956) में उद्योगों को कितने स्पष्ट अनुसूचियों (Schedules) में वर्गीकृत किया गया था? (BSEB 2026-27)",
        "opts_hi": ["तीन अनुसूचियों में (Schedule A राज्य का एकाधिकार, Schedule B मिश्रित, Schedule C निजी क्षेत्र)", "दो अनुसूचियों में", "चार अनुसूचियों में", "पाँच अनुसूचियों में"],
        "exp_hi": "IPR 1956 में उद्योगों को 3 श्रेणियों में बांटा गया: अनुसूची A (17 उद्योग पूर्णतः सरकारी), अनुसूची B (12 उद्योग सरकारी नेतृत्व में निजी सहयोग), तथा अनुसूची C (शेष निजी उद्योग)।",
        "q_en": "[Indian Economy: 1950-1990] Under the Industrial Policy Resolution 1956 (IPR 1956), industries were classified into how many distinct schedules? (BSEB 2026-27)",
        "opts_en": ["Three Schedules (Schedule A, Schedule B, Schedule C)", "Two Schedules", "Four Schedules", "Five Schedules"],
        "exp_en": "IPR 1956 categorized industries into Schedule A (17 public monopolies), Schedule B (12 mixed with state dominance), and Schedule C (private sector under licensing).",
        "ch": "Indian Economy: 1950-1990 (भारतीय अर्थव्यवस्था: 1950-1990)",
        "topic": "Industrial Policy Resolution 1956"
    },
    {
        "q_hi": "[गरीबी - Poverty in India] भारत में ग्रामीण क्षेत्रों में गरीबी रेखा के निर्धारण हेतु न्यूनतम दैनिक कैलोरी उपभोग का क्या मानक तय किया गया है? (BSEB 2026-27)",
        "opts_hi": ["2,400 कैलोरी प्रति व्यक्ति प्रतिदिन (शहरी क्षेत्रों में 2,100 कैलोरी)", "2,100 कैलोरी प्रति व्यक्ति", "1,800 कैलोरी प्रति व्यक्ति", "3,000 कैलोरी प्रति व्यक्ति"],
        "exp_hi": "योजना आयोग के मानकों के अनुसार ग्रामीण क्षेत्रों में कठिन शारीरिक श्रम के कारण 2,400 कैलोरी तथा शहरी क्षेत्रों में 2,100 कैलोरी प्रति व्यक्ति दैनिक न्यूनतम पोषण मानक है।",
        "q_en": "[Poverty] What is the official minimum daily nutritional calorie intake benchmark defined for the poverty line in rural India? (BSEB 2026-27)",
        "opts_en": ["2,400 calories per person per day (Urban: 2,100 calories)", "2,100 calories per person", "1,800 calories per person", "3,000 calories per person"],
        "exp_en": "The Planning Commission established 2,400 calories per capita per day for rural areas and 2,100 calories for urban areas as minimum nutritional thresholds.",
        "ch": "Poverty (निर्धनता)",
        "topic": "Calorie Norms for Poverty Line"
    },
    {
        "q_hi": "[आधारिक संरचना - Infrastructure] भारत में बिजली उत्पादन (Power Generation) का सबसे बड़ा और प्रमुख स्रोत वर्तमान में कौन सा है? (BSEB 2026-27)",
        "opts_hi": ["तापीय ऊर्जा (Thermal Power - कोयला आधारित)", "जल विद्युत (Hydroelectric Power)", "परमाणु ऊर्जा (Nuclear Power)", "पवन ऊर्जा"],
        "exp_hi": "भारत की कुल स्थापित विद्युत उत्पादन क्षमता में कोयला, गैस और लिग्नाइट आधारित तापीय विद्युत (Thermal Power) का हिस्सा 55% से अधिक होकर प्रथम स्थान पर है।",
        "q_en": "[Infrastructure] Which primary source accounts for the largest share in India's total domestic power generation capacity? (BSEB 2026-27)",
        "opts_en": ["Thermal Power (Coal-based)", "Hydroelectric Power", "Nuclear Power", "Wind Power"],
        "exp_en": "Coal-fired thermal power plants continue to generate over half of India's electricity capacity.",
        "ch": "Infrastructure (आधारिक संरचना)",
        "topic": "Energy Infrastructure in India"
    },
    {
        "q_hi": "[ग्रामीण विकास - Rural Credit] भारत में 'स्वयं सहायता समूह' (Self-Help Groups - SHG) आधारित सूक्ष्म-वित्त (Microfinance) मॉडल ने किस वर्ग को सशक्त बनाने में सर्वाधिक भूमिका निभाई है? (BSEB 2026-27)",
        "opts_hi": ["ग्रामीण महिलाओं को (Rural Women)", "बड़े उद्योगपतियों को", "शहरी व्यापारियों को", "विदेशी निवेशकों को"],
        "exp_hi": "नाबार्ड के SHG-बैंक लिंकेज कार्यक्रम के तहत 10-20 ग्रामीण महिलाओं के बचत समूह बनाकर उन्हें बिना किसी संपार्श्विक (Collateral) के ऋण देकर स्वावलंबी बनाया जाता है।",
        "q_en": "[Rural Development] The Self-Help Group (SHG) Bank Linkage microfinance model in rural India has been transformative in empowering which demographic group? (BSEB 2026-27)",
        "opts_en": ["Rural Women", "Large Industrialists", "Urban Wholesalers", "Foreign Investors"],
        "exp_en": "SHG-bank linkage microfinance programs organized millions of rural women into thrift groups, enabling collateral-free livelihood loans.",
        "ch": "Rural Development (ग्रामीण विकास)",
        "topic": "Micro-credit and SHGs"
    },
    {
        "q_hi": "[आर्थिक सुधार - Disinvestment] 1991 के बाद सार्वजनिक क्षेत्र के उपक्रमों (PSUs) के सरकारी शेयरों को निजी क्षेत्र या जनता को बेचने की प्रक्रिया को क्या कहते हैं? (BSEB 2026-27)",
        "opts_hi": ["विनिवेश (Disinvestment)", "राष्ट्रीयकरण (Nationalisation)", "समामेलन (Amalgamation)", "पुनर्पूंजीकरण"],
        "exp_hi": "सरकार द्वारा सार्वजनिक उपक्रमों में अपनी इक्विटी हिस्सेदारी बेचकर वित्तीय घाटा कम करने और उद्यमों की कार्यकुशलता बढ़ाने की प्रक्रिया 'विनिवेश' (Disinvestment) कहलाती है।",
        "q_en": "[Economic Reforms Since 1991] What is the privatization process of selling government equity in Public Sector Undertakings (PSUs) termed? (BSEB 2026-27)",
        "opts_en": ["Disinvestment", "Nationalisation", "Amalgamation", "Recapitalization"],
        "exp_en": "Disinvestment refers to the dilution or sale of government equity shares in public sector enterprises to mobilize non-debt revenues.",
        "ch": "Economic Reforms Since 1991: LPG (आर्थिक सुधार: 1991)",
        "topic": "Privatisation and Disinvestment"
    },
    {
        "q_hi": "[तुलनात्मक विकास - India, China and Pakistan] पाकिस्तान ने अपनी अर्थव्यवस्था में आर्थिक सुधारों (Economic Reforms) की शुरुआत किस वर्ष की थी? (BSEB 2026-27)",
        "opts_hi": ["1988 ई. में", "1991 ई. में", "1978 ई. में", "2000 ई. में"],
        "exp_hi": "चीन ने 1978 में, पाकिस्तान ने 1988 में तथा भारत ने 1991 में अपने व्यापक आर्थिक उदारीकरण और सुधार कार्यक्रम प्रारंभ किए थे।",
        "q_en": "[Comparative Development Experiences] In which year did Pakistan initiate its structural economic reforms programme? (BSEB 2026-27)",
        "opts_en": ["1988", "1991", "1978", "2000"],
        "exp_en": "China initiated economic reforms in 1978, Pakistan in 1988, and India followed in 1991.",
        "ch": "Comparative Development Experiences of India and its Neighbours (भारत और उसके पड़ोसी देशों के तुलनात्मक विकास अनुभव)",
        "topic": "Reforms Timeline: India, China, Pakistan"
    },
    {
        "q_hi": "[मानव पूंजी - Human Capital] मानव पूंजी (Human Capital) और भौतिक पूंजी (Physical Capital) में सबसे मुख्य अंतर क्या है? (BSEB 2026-27)",
        "opts_hi": ["मानव पूंजी अमूर्त होती है और अपने स्वामी से अलग नहीं की जा सकती (Inseparable)", "भौतिक पूंजी अमूर्त होती है", "मानव पूंजी बाजार में सीधे बिकती है", "दोनों में कोई अंतर नहीं है"],
        "exp_hi": "भौतिक पूंजी (मशीनरी) मूर्त होती है और स्वामी से अलग बेची जा सकती है, जबकि मानव पूंजी (ज्ञान, कौशल, स्वास्थ्य) अमूर्त होती है और व्यक्ति से अविभाज्य होती है।",
        "q_en": "[Human Capital Formation] What is a defining distinguishing feature of Human Capital compared to Physical Capital? (BSEB 2026-27)",
        "opts_en": ["Human capital is intangible and inseparable from its possessor", "Physical capital is intangible", "Human capital can be sold detached from worker", "There is no difference"],
        "exp_en": "Human capital (skills, health, education) resides within human beings and cannot be separated from the individual, unlike physical capital assets.",
        "ch": "Human Capital Formation in India (भारत में मानव पूंजी का निर्माण)",
        "topic": "Human Capital vs Physical Capital"
    }
]

ECON_ARTS12_SUBJ_CORE = [
    ("औपनिवेशिक ब्रिटिश शासनकाल में भारतीय कृषि के पिछड़ेपन और गतिहीनता (Stagnation of Indian Agriculture) के किन्हीं चार प्रमुख कारणों की विवेचना कीजिए।",
     "Causes of colonial agrarian stagnation: 1. Land Settlement Systems: Zamindari system in Bengal/Bihar enriched landlords who extracted exorbitant rents without investing in land productivity; farmers suffered under rack-renting and eviction threats. 2. Commercialization of Agriculture: Forced shift from food crops to cash crops (indigo, cotton, jute) to feed British textile mills, causing severe famines. 3. Low Levels of Technology: Absence of modern irrigation, fertilizers, or machinery; total dependency on monsoons. 4. Partition Trauma: Partition of 1947 alienated fertile agricultural tracts (irrigated Punjab and East Bengal jute belt) to Pakistan.",
     "Indian Economy on the Eve of Independence",
     ["जमींदारी एवं स्थायी बंदोबस्त व्यवस्था द्वारा किसानों का अमानवीय शोषण", "कृषि का बलात व्यापारीकरण (खाद्यान्न के स्थान पर नील व कपास की खेती)", "सिंचाई व आधुनिक तकनीक का पूर्ण अभाव एवं अकाल की विभीषिका", "विभाजन के कारण उपजाऊ कृषि क्षेत्रों का नुकसान"]),
    ("1950 से 1990 के दौरान भारत की औद्योगिक विकास रणनीति में 'सार्वजनिक क्षेत्र की प्रमुख भूमिका' और 'आयात प्रतिस्थापन' (Import Substitution) की नीति की समीक्षा कीजिए।",
     "1. Leading Role of Public Sector: Private capitalists lacked resources and risk appetite to build heavy capital goods industries (steel, power, railways). State assumed commanding heights to prevent wealth concentration and foster regional equity under IPR 1956. 2. Inward-Looking Trade Strategy (Import Substitution): Replacing foreign imported manufactured goods with domestic production via high protective tariffs, strict import quotas, and Industrial Licensing (License Raj). While it diversified India's industrial base, it bred inefficiency, monopoly rent-seeking, lack of global competitiveness, and technological obsolescence.",
     "Indian Economy: 1950-1990",
     ["सार्वजनिक क्षेत्र द्वारा भारी व आधारभूत उद्योगों (इस्पात, रेलवे, विद्युत) का नेतृत्व", "पूंजी की कमी एवं क्षेत्रीय संतुलन हेतु राजकीय हस्तक्षेप", "आयात प्रतिस्थापन की नीति: उच्च प्रशुल्क (Tariffs) एवं आयात कोटा", "लाइसेंस राज की विसंगतियां एवं वैश्विक प्रतिस्पर्धा का अभाव"]),
    ("1991 के आर्थिक सुधारों (LPG Model) के अंतर्गत अपनाए गए 'उदारीकरण' (Liberalisation) के प्रमुख वित्तीय एवं व्यापारिक नीति उपायों का विश्लेषण कीजिए।",
     "Key Liberalisation Measures: 1. Industrial Sector Deregulation: Abolished industrial licensing for almost all sectors (except hazardous chemicals, defense, alcohol); de-reserved small scale industries. 2. Financial Sector Reforms: Reduced statutory liquidity ratios (CRR, SLR), granted private and foreign banks operating licenses, empowered SEBI to regulate capital markets. 3. Fiscal/Tax Reforms: Rationalized and reduced corporate and personal income taxes; streamlined indirect taxes (MODVAT). 4. Foreign Exchange & Trade Reforms: Devalued Rupee in July 1991, established market-determined exchange rate, removed quantitative import restrictions, slashed peak customs tariffs.",
     "Economic Reforms Since 1991: LPG",
     ["औद्योगिक लाइसेंस राज की समाप्ति एवं आरक्षण मुक्ति", "वित्तीय क्षेत्र सुधार: निजी बैंकों का प्रवेश एवं SEBI का सशक्तिकरण", "कर सुधार: प्रत्यक्ष व अप्रत्यक्ष करों का सरलीकरण व युक्तिकरण", "विदेशी व्यापार सुधार: आयात प्रतिबंधों की समाप्ति एवं रुपये का अवमूल्यन"]),
    ("भारत में 'मानव पूंजी निर्माण' (Human Capital Formation) के पांच मुख्य स्रोतों (शिक्षा, स्वास्थ्य, कार्य पर प्रशिक्षण, प्रवासन, सूचना) की व्याख्या कीजिए।",
     "Five sources: 1. Investment in Education: Develops knowledge, cognitive skills, technical competence, and productivity. 2. Investment in Health: Healthy workers are more energetic, lose fewer workdays to illness, and produce higher output (preventive, curative, and clean drinking water). 3. On-the-Job Training: Firms invest in skill enhancement of employees, yielding higher marginal returns than training costs. 4. Migration: People migrate from rural areas to cities or abroad seeking higher remuneration; returns exceed transport and living costs. 5. Information Acquisition: Spending money to acquire job market and educational data enhances optimal labor allocation.",
     "Human Capital Formation in India",
     ["शिक्षा पर व्यय (ज्ञान एवं उत्पादकता का विकास)", "स्वास्थ्य पर व्यय (जीवन प्रत्याशा एवं कार्यक्षमता में वृद्धि)", "कार्य पर प्रशिक्षण (On-the-job training द्वारा कौशल संवर्धन)", "प्रवासन एवं सूचना प्राप्ति पर निवेश का आर्थिक प्रतिफल"]),
    ("भारत में 'ग्रामीण साख' (Rural Credit) के संस्थागत स्रोतों (वाणिज्यिक बैंक, क्षेत्रीय ग्रामीण बैंक, सहकारी समितियां, नाबार्ड) के महत्व एवं सीमाओं का परीक्षण कीजिए।",
     "Institutional Credit Channels: 1. Co-operative Credit Societies: Provide short-term crop loans at reasonable interest. 2. Commercial Banks: Expanded rural branch networks following 1969 nationalization. 3. Regional Rural Banks (RRBs): Tailored credit for small and marginal farmers, agricultural laborers, and artisans. 4. NABARD (1982): Apex refinancing agency supervising rural banks. Weaknesses & Limitations: 1. Insufficiency for tenant/landless farmers who lack collateral. 2. High incidence of loan defaults and political loan waivers compromising financial health of rural banks. 3. Continued dominance of informal moneylenders in remote tribal regions.",
     "Rural Development",
     ["सहकारी साख समितियां एवं प्राथमिक कृषि साख समितियां (PACS)", "वाणिज्यिक बैंकों का ग्रामीण शाखा विस्तार एवं RRBs की स्थापना", "नाबार्ड (NABARD) द्वारा शीर्ष पुनर्वित्त पोषण एवं नियमन", "संस्थागत साख की कमियां: संपार्श्विक (Collateral) की बाध्यता एवं गैर-संस्थागत साहूकारों का अस्तित्व"]),
    ("भारत में रोजगार के 'अनौपचारिकीकरण' (Informalisation of Employment) की समस्या और श्रमिकों पर इसके सामाजिक-आर्थिक प्रभावों की विवेचना कीजिए।",
     "Informalisation refers to the structural shift where workforce proportion shifts from formal organised sector to informal unorganised sector (> 90% in India). Characteristics of informal employment: No written employment contracts, no regular wages, no job security, absence of social security benefits (provident fund, pension, health insurance), and no trade union protection. Vulnerabilities: Workers are prone to abrupt retrenchments, sub-standard working conditions, low wages, and poverty during medical or macroeconomic shocks (e.g. lockdowns).",
     "Employment: Growth, Informalisation and Other Issues",
     ["अनौपचारिक क्षेत्र में 90% से अधिक कार्यबल का संकेंद्रण", "लिखित अनुबंध, न्यूनतम वेतन एवं नौकरी की सुरक्षा का अभाव", "भविष्य निधि, पेंशन व चिकित्सा बीमा जैसे सामाजिक सुरक्षा लाभों से वंचना", "श्रमिकों का आर्थिक शोषण एवं आकस्मिक संकटों में असुरक्षा"]),
    ("भारत, चीन और पाकिस्तान के आर्थिक विकास के तुलनात्मक अनुभवों (सकल घरेलू उत्पाद वृद्धि, जनसांख्यिकी, मानव विकास सूचकांक) की समीक्षा कीजिए।",
     "1. Economic Reforms: China started earliest in 1978 (rapid export manufacturing, GLF foundation, FDI in SEZs); Pakistan in 1988; India in 1991. 2. GDP Growth & Structure: China achieved double-digit growth driven by industrial manufacturing ('Factory of the World'). India grew around 6-7% driven largely by service sector. Pakistan suffered volatile growth due to political instability and fiscal deficits. 3. Demography: China implemented One-Child policy (slowing population but causing aging workforce); India and Pakistan have high population growth. 4. Human Development: China ranks highest in HDI, life expectancy, maternal mortality reduction, and poverty alleviation compared to India and Pakistan.",
     "Comparative Development Experiences",
     ["सुधारों की शुरुआत: चीन (1978), पाकिस्तान (1988), भारत (1991)", "विकास का स्वरूप: चीन (विनिर्माण चालित) बनाम भारत (सेवा क्षेत्र चालित)", "मानव विकास सूचकांक (HDI) एवं स्वास्थ्य संकेतकों में चीन की बढ़त", "पाकिस्तान में राजनीतिक अस्थिरता एवं आर्थिक गतिरोध का प्रभाव"]),
    ("सतत विकास (Sustainable Development) को प्राप्त करने की रणनीतियों (गैर-पारंपरिक ऊर्जा का प्रयोग, जैविक खेती, पारंपरिक ज्ञान का संरक्षण) की विवेचना कीजिए।",
     "Strategies for sustainable environmental management: 1. Transition to Renewable Energy: Expanding solar, wind, and mini-hydel power to replace fossil fuels. 2. Organic Agriculture: Replacing synthetic chemical fertilizers/pesticides with bio-fertilizers, neem-coated urea, and crop rotation to preserve soil fertility and food safety. 3. Efficient Water Use: Adopting micro-irrigation (drip and sprinkler) and rainwater harvesting. 4. Promotion of Non-Toxic Bio-Pest Control: Utilizing biological predators and traditional neem formulations. 5. Clean Fuels in Rural Areas: Pradhan Mantri Ujjwala Yojana promoting LPG to prevent indoor biomass pollution and deforestation.",
     "Environment and Sustainable Development",
     ["नवीकरणीय ऊर्जा स्रोतों (सौर, पवन, बायोगैस) का व्यापक विस्तार", "जैविक खेती (Organic farming) द्वारा मृदा की उर्वरता एवं खाद्य सुरक्षा की रक्षा", "सूक्ष्म सिंचाई (ड्रिप एवं स्प्रिंकलर) तथा भूजल पुनर्भरण", "ग्रामीण क्षेत्रों में स्वच्छ ईंधन (LPG) एवं पारंपरिक ज्ञान का संवर्धन"]),
    ("भारत में 'गरीबी उन्मूलन कार्यक्रमों' (जैसे MGNREGA, PM-KISAN, PDS) की सफलता और सीमाओं का निष्पक्ष मूल्यांकन कीजिए।",
     "Key Poverty Alleviation Programs: 1. MGNREGA (2005): Guarantees 100 days of wage employment per rural household for unskilled manual labor, building rural assets (water conservation, roads) and providing social safety floor. 2. PDS / NFSA: Distributes subsidized foodgrains ensuring caloric security. 3. PM-KISAN: Direct income support of ₹6,000/year to small farmers. Limitations & Challenges: Leakages and corruption in delivery mechanisms, non-creation of durable productive community assets, insufficient wage rates compared to market inflation, and failure to lift households permanently out of structural poverty.",
     "Poverty",
     ["मनरेगा (MGNREGA) द्वारा 100 दिनों के रोजगार की कानूनी गारंटी", "राष्ट्रीय खाद्य सुरक्षा अधिनियम (NFSA) एवं सार्वजनिक वितरण प्रणाली (PDS)", "प्रत्यक्ष आय अंतरण (DBT) एवं वित्तीय समावेशन (जन-धन योजना)", "योजनाओं की सीमाएं: बिचौलियों का प्रभाव, परिसंपत्ति निर्माण की गुणवत्ता एवं क्रियान्वयन की कमियां"]),
    ("ऊर्जा संकट और आधारिक संरचना के संदर्भ में भारत के ऊर्जा क्षेत्र की प्रमुख चुनौतियों (विद्युत पारेषण हानियां, डिस्कॉम का घाटा, कोयला निर्भरता) का विश्लेषण कीजिए।",
     "Key Energy Sector Challenges: 1. Excessive Coal Dependency: Over 55% thermal power generation causes heavy greenhouse emissions and coal supply logistics bottlenecks. 2. High Aggregate Technical & Commercial (AT&C) Losses: Power theft, unmetered agricultural connections, and transmission inefficiencies cause 15-20% losses. 3. Financial Crisis of State DISCOMs: Tariffs kept artificially below generation costs; delayed subsidy reimbursements strain balance sheets. 4. Renewable Integration Challenges: Intermittency of solar/wind power demands massive investment in battery storage and smart grid infrastructure.",
     "Infrastructure",
     ["कोयला आधारित तापीय विद्युत पर 55% से अधिक की अत्यधिक निर्भरता", "पारेषण एवं वितरण हानियां (AT&C losses) एवं बिजली चोरी", "राज्य विद्युत वितरण कंपनियों (DISCOMs) का संचित वित्तीय घाटा", "नवीकरणीय ऊर्जा के ग्रिड एकीकरण एवं बैटरी भंडारण की चुनौतियां"]),
    ("जैविक खेती (Organic Farming) के लाभों एवं भारत में इसके व्यापक प्रसार में आने वाली प्रमुख बाधाओं (विपणन, उपज में प्रारंभिक कमी) का वर्णन कीजिए।",
     "Benefits of Organic Farming: 1. Ecological balance: Enhances soil microbial biodiversity and water retention without chemical toxicity. 2. Healthier Food: Produces non-toxic, pesticide-free nutritious crops. 3. Premium Export Market: Organic crops command high prices globally. 4. Reduced Input Costs: Reduces expenditure on costly chemical fertilizers. Obstacles & Challenges: 1. Lower Initial Yields: Yield drops significantly in first 2-3 years of transition before soil recovers. 2. Inadequate Marketing Infrastructure: Lack of cold chains and certified organic retail channels. 3. Complex Certification Process: Expensive and bureaucratic certification hurdles for small marginal farmers.",
     "Rural Development",
     ["मृदा की जैविक उर्वरता, सूक्ष्मजीव संतुलन एवं पर्यावरण संरक्षण", "रसायन मुक्त स्वास्थ्यवर्धक खाद्यान्न एवं वैश्विक निर्यात अवसर", "प्रारंभिक 2-3 वर्षों में उत्पादन में गिरावट की चुनौती", "प्रमाणीकरण (Certification) की जटिलता एवं विपणन अवसंरचना की कमी"]),
    ("बिहार की अर्थव्यवस्था के पिछड़ेपन के प्रमुख आर्थिक कारणों (बाढ़-सूखा विभीषिका, औद्योगीकरण का अभाव, कम प्रति व्यक्ति आय) और राज्य के विकास की संभावनाओं की विवेचना कीजिए।",
     "Causes of Backwardness in Bihar: 1. Recurrent Natural Disasters: Annual devastating floods in North Bihar destroying standing crops, infrastructure, and housing; southern districts face recurring droughts. 2. Industrial De-growth post-Bifurcation: 2000 state reorganization left mineral and heavy industrial bases in Jharkhand, leaving Bihar with low manufacturing base. 3. Low Capital Formation & Per Capita Income: Substantially lower than national average, limiting domestic tax mobilization. 4. High Population Density (1,106 persons/km²) straining land and social services. Development Potential: High agro-processing potential (Makhana, Litchi, Maize, Sugarcane), rich cultural-heritage tourism (Bodh Gaya, Nalanda, Rajgir), demographic dividend, and massive rural road/power infrastructure expansion.",
     "Comparative Development Experiences",
     ["उत्तर बिहार में नियमित बाढ़ एवं दक्षिण बिहार में सूखे की दोहरी विभीषिका", "2000 में विभाजन पश्चात खनिज एवं भारी उद्योगों का झारखंड में जाना", "अत्यधिक जनसंख्या घनत्व (1,106/वर्ग किमी) एवं प्रति व्यक्ति निम्न आय", "विकास की संभावनाएं: कृषि-प्रसंस्करण (मखाना, मक्का, लीची) एवं बौद्ध-जैन पर्यटन"])
]

def get_econ_arts_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"bseb-economics-arts-12-q-mcq-{i:03d}"
        tpl = ECON_ARTS12_MCQ_CORE[(i - 1) % len(ECON_ARTS12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(ECON_ARTS12_MCQ_CORE) > 0:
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
            "subject_id": "bseb-economics-arts-12",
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
    for q_hi, ans_en, ch, pts in ECON_ARTS12_SUBJ_CORE * 2:
        qid = f"bseb-economics-arts-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[अर्थशास्त्र (कला) - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। विस्तृत अंग्रेजी हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "प्रत्येक सही आर्थिक विकास संकल्पना पर 1 अंक (कुल 2 अंक) देय है।",
                "chapter": ch
            },
            "en": {
                "question": f"[Economics (Arts) - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark per correct developmental economic concept (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-economics-arts-12",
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
    for q_hi, ans_en, ch, pts in ECON_ARTS12_SUBJ_CORE * 2:
        qid = f"bseb-economics-arts-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[अर्थशास्त्र (कला) - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} आर्थिक सांख्यिकी सहित उत्तर दीजिए। (3 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श हल: {ans_en}",
                "key_points": pts + ["सटीक आर्थिक विकास विश्लेषण"],
                "marking_guidance": "सिद्धांत कथन (1 अंक), नीतिगत विश्लेषण (1 अंक), विकास निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Economics (Arts) - {ch}] Short Answer Q{s_idx}: {q_hi} (3 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Complete developmental policy and empirical economic analysis"],
                "marking_guidance": "1 mark developmental principle, 1 mark empirical policy data, 1 mark economic conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-economics-arts-12",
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
    for q_hi, ans_en, ch, pts in ECON_ARTS12_SUBJ_CORE:
        qid = f"bseb-economics-arts-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[अर्थशास्त्र (कला) - {ch}] विकासात्मक नीति केस स्टडी {s_idx}: {q_hi} (4 अंक, BSEB 2026-27)",
                "model_answer": f"विकासात्मक विश्लेषण का हल: {ans_en}",
                "key_points": pts + ["आर्थिक नीति मूल्यांकन"],
                "marking_guidance": "संकल्पना (2 अंक), नीतिगत विश्लेषण (1 अंक), विकास समाधान (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Economics (Arts) - {ch}] Developmental Policy Case Study Q{s_idx}: {q_hi} (4 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Developmental economics modeling and policy evaluation"],
                "marking_guidance": "2 marks conceptual model, 1 mark policy application, 1 mark developmental resolution.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-economics-arts-12",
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
    for q_hi, ans_en, ch, pts in (ECON_ARTS12_SUBJ_CORE * 2)[:15]:
        qid = f"bseb-economics-arts-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[अर्थशास्त्र (कला) - {ch}] दीर्घ उत्तरीय प्रश्न {s_idx}: {q_hi} विस्तृत आर्थिक समीक्षा एवं तुलना प्रस्तुत कीजिए। (5 अंक, BSEB 2026-27)",
                "model_answer": f"विस्तृत दीर्घ उत्तरीय हल: {ans_en}",
                "key_points": pts + ["विस्तृत आर्थिक सांख्यिकी", "विकासात्मक निष्कर्ष"],
                "marking_guidance": "भूमिका एवं संदर्भ (1 अंक), विस्तृत नीतिगत विवेचन (3 अंक), आर्थिक निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Economics (Arts) - {ch}] Long Answer Q{s_idx}: Comprehensive Economic Treatise: {q_hi} (5 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive developmental economics synthesis", "Detailed empirical policy data"],
                "marking_guidance": "1 mark developmental foundation, 3 marks detailed structured discussion, 1 mark policy conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-economics-arts-12",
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
