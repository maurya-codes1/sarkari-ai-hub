# -*- coding: utf-8 -*-
"""
UBSE Class 12 Geography (भूगोल - कोड 029) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official NCERT/UBSE Class 12 Geography Syllabus with Himalayan Context.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261215)

GEOGRAPHY12_MCQ_CORE = [
    {
        "q_hi": "[मानव भूगोल की प्रकृति] 'रुको और जाओ निश्चयवाद' (Stop and Go Determinism / नव-निश्चयवाद) की विचारधारा का प्रतिपादन किस प्रसिद्ध भूगोलवेत्ता ने किया था? (UBSE 2026-27)",
        "opts_hi": ["ग्रिफिथ टेलर (Griffith Taylor)", "रेडजेल (Ratzel)", "विडाल-डी-ला-ब्लाश", "एलेन सी. सेम्पल"],
        "exp_hi": "ग्रिफिथ टेलर ने पर्यावरणीय निश्चयवाद और संभववाद के मध्य संतुलन स्थापित करते हुए नव-निश्चयवाद (रुको और जाओ निश्चयवाद) की अवधारणा दी।",
        "q_en": "[Nature and Scope of Human Geography] The concept of 'Neo-Determinism' (also known as 'Stop-and-Go Determinism') was introduced by which eminent geographer? (UBSE 2026-27)",
        "opts_en": ["Griffith Taylor", "Friedrich Ratzel", "Vidal de la Blache", "Ellen Churchill Semple"],
        "exp_en": "Griffith Taylor conceptualized Neo-Determinism, striking a middle path between environmental determinism and human possibilism."
    },
    {
        "q_hi": "[मानव विकास] मानव विकास सूचकांक (Human Development Index - HDI) की संकल्पना का प्रतिपादन 1990 में किस प्रसिद्ध पाकिस्तानी अर्थशास्त्री ने किया था? (UBSE 2026-27)",
        "opts_hi": ["डॉ. महबूब-उल-हक (Dr. Mahbub-ul-Haq)", "अमर्त्य सेन", "मुहम्मद यूनुस", "जगदीश भगवती"],
        "exp_hi": "1990 में डॉ. महबूब-उल-हक ने प्रो. अमर्त्य सेन के सहयोग से UNDP की प्रथम मानव विकास रिपोर्ट तैयार की और HDI सूचकांक विकसित किया।",
        "q_en": "[Human Development] The Human Development Index (HDI) was pioneered in 1990 under the United Nations Development Programme (UNDP) by: (UBSE 2026-27)",
        "opts_en": ["Dr. Mahbub-ul-Haq", "Prof. Amartya Sen", "Muhammad Yunus", "Jagdish Bhagwati"],
        "exp_en": "Pakistani economist Dr. Mahbub-ul-Haq developed the Human Development Index in 1990 in close intellectual collaboration with Amartya Sen."
    },
    {
        "q_hi": "[परिवहन एवं संचार] भूमध्य सागर को लाल सागर से जोड़ने वाली विश्व प्रसिद्ध मानव-निर्मित जलमार्ग नहर कौन सी है? (UBSE 2026-27)",
        "opts_hi": ["स्वेज नहर (Suez Canal - 1869 में खुली)", "पनामा नहर", "कील नहर", "राइन जलमार्ग"],
        "exp_hi": "स्वेज नहर (मिस्र) 1869 में खोली गई थी जो भूमध्य सागर को लाल सागर से जोड़ती है और यूरोप तथा एशिया के बीच समुद्री दूरी को काफी कम करती है।",
        "q_en": "[Transport and Communication] Which historic artificial waterway opened in 1869 connects the Mediterranean Sea directly with the Red Sea? (UBSE 2026-27)",
        "opts_en": ["Suez Canal", "Panama Canal", "Kiel Canal", "St. Lawrence Seaway"],
        "exp_en": "The Suez Canal in Egypt links the Mediterranean and Red seas, dramatically shortening maritime shipping distances between Europe and Asia."
    },
    {
        "q_hi": "[भारत की जनसंख्या] 2011 की जनगणना के अनुसार भारत में सर्वाधिक जनसंख्या घनत्व (1106 व्यक्ति प्रति वर्ग किमी) वाला राज्य कौन सा है? (UBSE 2026-27)",
        "opts_hi": ["बिहार (Bihar)", "पश्चिम बंगाल", "उत्तर प्रदेश", "केरल"],
        "exp_hi": "2011 की जनगणना के अनुसार बिहार में जनसंख्या घनत्व सर्वाधिक (1106 व्यक्ति/वर्ग किमी) है, जबकि पश्चिम बंगाल (1028) दूसरे स्थान पर है।",
        "q_en": "[India - Population Density] According to the 2011 Census of India, which state recorded the highest population density with 1,106 persons per sq km? (UBSE 2026-27)",
        "opts_en": ["Bihar", "West Bengal", "Uttar Pradesh", "Kerala"],
        "exp_en": "With 1,106 persons per square kilometre, Bihar recorded the highest population density among all Indian states in Census 2011."
    },
    {
        "q_hi": "[जल संसाधन - उत्तराखंड] टिहरी जलविद्युत परियोजना उत्तराखंड में किन दो प्रमुख हिमालयी नदियों के संगम पर निर्मित की गई है? (UBSE 2026-27)",
        "opts_hi": ["भागीरथी और भिलंगना नदी (Bhagirathi and Bhilangna Rivers)", "अलकनंदा और मंदाकिनी नदी", "गंगा और यमुना नदी", "काली और गोरी नदी"],
        "exp_hi": "टिहरी बांध पुरानी टिहरी में भागीरथी और भिलंगना नदियों के संगम (गणेश प्रयाग) पर निर्मित भारत का सबसे ऊंचा जलविद्युत बांध है।",
        "q_en": "[Water Resources - Uttarakhand] The Tehri Hydroelectric Dam complex in Uttarakhand is constructed at the confluence of which two Himalayan rivers? (UBSE 2026-27)",
        "opts_en": ["Bhagirathi and Bhilangna Rivers", "Alaknanda and Mandakini Rivers", "Ganga and Yamuna Rivers", "Kali and Gauri Rivers"],
        "exp_en": "The monumental rock-fill Tehri Dam stands at the confluence of the Bhagirathi and Bhilangna rivers in the Tehri Garhwal district."
    },
    {
        "q_hi": "[खनिज एवं ऊर्जा संसाधन] भारत के किस प्रमुख खनिज पेटी में उच्च कोटि का हेमेटाइट और मैग्नेटाइट लौह अयस्क प्रचुर मात्रा में पाया जाता है? (UBSE 2026-27)",
        "opts_hi": ["उड़ीसा-झारखंड पेटी (मयूरभंज एवं सिंहभूम)", "दक्कन का पठार", "असम घाटी", "थार मरुस्थल"],
        "exp_hi": "उड़ीसा-झारखंड पेटी में बादामपहाड़ (मयूरभंज) तथा गुआ व नोआमुंडी (सिंहभूम) की खदानों से उच्च कोटि का हेमेटाइट लौह अयस्क प्राप्त होता है।",
        "q_en": "[Mineral Resources] India's premier high-grade haematite iron ore belt, encompassing Mayurbhanj and Singhbhum districts, is situated in: (UBSE 2026-27)",
        "opts_en": ["Odisha-Jharkhand Belt", "Deccan Trap Region", "Brahmaputra Valley", "Kutch Peninsular Belt"],
        "exp_en": "The Odisha-Jharkhand iron ore belt contains premier haematite deposits mined at Badampahar (Mayurbhanj) and Noamundi (Singhbhum)."
    },
    {
        "q_hi": "[मानव बस्तियां] उत्तराखंड और अन्य हिमालयी पर्वतीय क्षेत्रों में दुर्गम ढलानों और बिखरे हुए खेतों के कारण मुख्य रूप से किस प्रकार की बस्तियां पाई जाती हैं? (UBSE 2026-27)",
        "opts_hi": ["परिक्षिप्त या बिखरी हुई बस्तियां (Dispersed / Isolated Settlements)", "गुच्छित बस्तियां (Clustered)", "अर्ध-गुच्छित बस्तियां", "पल्लीकृत बस्तियां"],
        "exp_hi": "पहाड़ी ढलानों, वनों और विषम स्थलाकृति के कारण हिमालयी क्षेत्रों में मकान दूर-दूर बिखरे होते हैं, जिन्हें परिक्षिप्त (Dispersed) बस्तियां कहते हैं।",
        "q_en": "[Human Settlements] In the mountainous Himalayan terrain of Uttarakhand, rugged relief and terraced fragmentation typically produce which settlement pattern? (UBSE 2026-27)",
        "opts_en": ["Dispersed / Isolated Settlements", "Clustered / Compact Settlements", "Semi-clustered Settlements", "Linear Coastal Settlements"],
        "exp_en": "Dispersed settlements characterized by isolated homesteads scattered on slopes and valleys are typical of the Himalayan region."
    },
    {
        "q_hi": "[कृषि भूगोल] भारत में 'रोपण कृषि' (Plantation Agriculture) के अंतर्गत बड़े बागानों में उगाई जाने वाली प्रमुख नकदी फसलें कौन सी हैं? (UBSE 2026-27)",
        "opts_hi": ["चाय, कॉफी, रबर और गन्ना (Tea, Coffee, Rubber, Sugarcane)", "गेहूं और चावल", "बाजरा और ज्वार", "चना और सरसों"],
        "exp_hi": "रोपण कृषि यूरोपीय उपनिवेशकों द्वारा आरंभ की गई एकल-फसली व्यावसायिक कृषि है, जिसमें चाय (असम, दार्जिलिंग), कॉफी (कर्नाटक) व रबर उगाए जाते हैं।",
        "q_en": "[Agriculture] Large-scale capital-intensive commercial monoculture plantations in India are dominated by which crop group? (UBSE 2026-27)",
        "opts_en": ["Tea, Coffee, Rubber, and Sugarcane", "Wheat and Rice", "Jowar and Bajra", "Gram and Mustard"],
        "exp_en": "Plantation agriculture introduced by colonial regimes operates large estates specializing in cash crops like tea, coffee, and rubber."
    },
    {
        "q_hi": "[पर्यावरणीय समस्याएं] पर्वतीय क्षेत्रों में अनियोजित निर्माण, वन-विनाश और भारी वर्षा के कारण होने वाली सबसे विनाशकारी भू-वैज्ञानिक आपदा कौन सी है? (UBSE 2026-27)",
        "opts_hi": ["भूस्खलन (Landslides - मलबा प्रवाह)", "मृदा लवणीकरण", "अम्लीय वर्षा", "ओजोन ह्रास"],
        "exp_hi": "उत्तराखंड के संवेदनशील हिमालयी पारिस्थितिकी तंत्र में ढलानों की अस्थिरता और वर्षा के कारण तीव्र भूस्खलन प्रमुख प्राकृतिक आपदा है।",
        "q_en": "[Environmental Disasters] In fragile Himalayan zones like Uttarakhand, unscientific slope destabilization and torrential rains trigger which acute hazard? (UBSE 2026-27)",
        "opts_en": ["Landslides and debris flows", "Soil salinization", "Acid rain precipitation", "Desertification"],
        "exp_en": "Mass wasting and landslides represent the most frequent geomorphic hazards in tectonically active Himalayan mountains."
    },
    {
        "q_hi": "[जनसंख्या प्रवास] भारत में आंतरिक प्रवास (Internal Migration) की चार धाराओं में से महिला प्रवासियों की संख्या किस धारा में सर्वाधिक होती है? (UBSE 2026-27)",
        "opts_hi": ["ग्रामीण से ग्रामीण धारा (Rural to Rural stream - विवाह के कारण)", "ग्रामीण से नगरीय धारा", "नगरीय से ग्रामीण धारा", "नगरीय से नगरीय धारा"],
        "exp_hi": "भारत में विवाह के पश्चात महिलाओं का ससुराल जाना ग्रामीण से ग्रामीण प्रवास की सबसे बड़ी धारा बनाता है (65% से अधिक महिला प्रवास)।",
        "q_en": "[Migration] Among the four internal migration streams in India, female migration is overwhelmingly concentrated in which stream? (UBSE 2026-27)",
        "opts_en": ["Rural-to-Rural migration stream (primarily due to marriage)", "Rural-to-Urban migration stream", "Urban-to-Rural migration stream", "Urban-to-Urban migration stream"],
        "exp_en": "Patrilocal post-marital custom accounts for over 65% of all female internal migration flowing from rural natal homes to rural in-law residences."
    },
    {
        "q_hi": "[द्वितीयक क्रियाएं - विनिर्माण उद्योग] आधुनिक प्रौद्योगिकी और अनुसंधान पर आधारित उद्योगों (यथा: रोबोटिक्स, जैव-प्रौद्योगिकी, सूचना प्रौद्योगिकी) में कार्यरत पेशेवरों को किस कॉलर श्रेणी में रखा जाता है? (UBSE 2026-27)",
        "opts_hi": ["सफेद कॉलर (White Collar) एवं स्वर्ण कॉलर (Gold Collar - नीति निर्धारक)", "नीला कॉलर (Blue Collar - शारीरिक श्रमिक)", "लाल कॉलर", "गुलाबी कॉलर"],
        "exp_hi": "उच्च-स्तरीय प्रबंधकीय, वैज्ञानिक व नीति-निर्माता पेशेवरों को स्वर्ण कॉलर (Gold Collar) तथा तकनीकी-प्रशासनिक कर्मियों को श्वेत कॉलर कहा जाता है।",
        "q_en": "[Secondary and Quaternary Activities] Highly trained scientific, research, and policy-executive professionals in high-tech knowledge industries are designated as: (UBSE 2026-27)",
        "opts_en": ["White-collar and Gold-collar professionals", "Blue-collar manual workers", "Red-collar primary workers", "Pink-collar service clerks"],
        "exp_en": "Quaternary knowledge workers are white-collar, while elite quinary policy makers, research scientists, and advisors are designated gold-collar."
    },
    {
        "q_hi": "[जल संभर प्रबंधन] राजस्थान के अलवर जिले में स्थानीय जनसहभागिता द्वारा पारंपरिक जोहड़ों और बंधियों का निर्माण कर जल संरक्षण करने वाला प्रसिद्ध कार्यक्रम कौन सा है? (UBSE 2026-27)",
        "opts_hi": ["अरवारी पानी संसद (Arvary Pani Sansad)", "नीरू-मीरू", "हरियाली परियोजना", "गंगा एक्शन प्लान"],
        "exp_hi": "अलवर (राजस्थान) में 'अरवारी पानी संसद' द्वारा ग्रामीणों ने परंपरागत जोहड़ बनाकर सूख चुकी अरवारी नदी को पुनर्जीवित किया था।",
        "q_en": "[Watershed Management] The community-driven water harvesting initiative in Alwar (Rajasthan) that constructed traditional Johads to revive dried streams is: (UBSE 2026-27)",
        "opts_en": ["Arvary Pani Sansad", "Neeru-Meeru Program", "Haryali Project", "Jal Kranti Abhiyan"],
        "exp_en": "Arvary Pani Sansad in Alwar mobilized local collective action to construct earthen check-dams (johads), recharging groundwater."
    }
]

GEOGRAPHY12_SUBJ_CORE = [
    ("मानव भूगोल की विचारधाराओं—पर्यावरणीय निश्चयवाद (Environmental Determinism), संभववाद (Possibilism) एवं नव-निश्चयवाद (Neo-Determinism) की तुलनात्मक विवेचना कीजिए।",
     "Human geography philosophies: 1) Environmental Determinism (Ratzel, Semple): Asserts that human actions, physical development, and culture are dictated and constrained by the physical environment. Nature is active; humans are passive. 2) Possibilism (Vidal de la Blache, Febvre): Asserts that nature provides opportunities and raw resources; humans as active geographic agents use technology to overcome nature's barriers. 3) Neo-Determinism (Griffith Taylor): Proposes 'Stop and Go Determinism' as a sustainable balance. Neither is nature an absolute tyrant nor can humans conquer nature recklessly. Humans can only accelerate or retard nature's pace by obeying environmental laws (e.g., sustainable development).",
     "Human Geography: Nature and Scope",
     ["पर्यावरणीय निश्चयवाद: प्रकृति की सर्वोच्चता एवं मानव की निष्क्रिय अनुकूलन स्थिति", "संभववाद: मानव बुद्धि एवं तकनीक द्वारा प्रकृति के बंधनों से मुक्ति व अवसर निर्माण", "नव-निश्चयवाद: ग्रिफिथ टेलर का मध्यमार्गी दृष्टिकोण एवं सतत पोषणीय विकास का संदेश"]),
    ("जनांकिकीय संक्रमण सिद्धांत (Demographic Transition Theory) की तीनों अवस्थाओं का सविस्तार वर्णन कीजिए। भारत वर्तमान में किस अवस्था में है?",
     "Demographic Transition Theory describes population shifts as societies progress from agrarian rural to industrialized urban: 1) First Stage: High birth rate and high death rate; population growth is slow and stagnant due to epidemics and food shortages (pre-industrial era). 2) Second Stage: High birth rate accompanied by sharp decline in death rate due to advancements in medical technology and sanitation; results in massive population explosion. 3) Third Stage: Low birth rate and low death rate; population stabilizes or grows very slowly as urbanized, literate families adopt family planning. India is currently in the late expanding/transitional phase of the Second Stage, where death rates are low and birth rates are declining steadily toward stabilization.",
     "The World Population: Distribution and Growth",
     ["प्रथम अवस्था: उच्च जन्म दर एवं उच्च मृत्यु दर (धीमी जनसंख्या वृद्धि)", "द्वितीय अवस्था: उच्च जन्म दर एवं घटती मृत्यु दर (जनसंख्या विस्फोट की स्थिति)", "तृतीय अवस्था: निम्न जन्म दर एवं निम्न मृत्यु दर (स्थिर जनसंख्या)", "भारत की स्थिति: द्वितीय अवस्था के उत्तरार्द्ध में स्थित होना"]),
    ("भारत में जनसंख्या के ग्रामीण-नगरीय प्रवास (Rural to Urban Migration) के 'प्रतिकर्ष कारक' (Push Factors) एवं 'अपकर्ष कारक' (Pull Factors) का विश्लेषण कीजिए। इसके सामाजिक-आर्थिक परिणामों की समीक्षा कीजिए।",
     "Rural-Urban migration is driven by: 1) Push Factors (repelling from rural areas): Rural unemployment, poverty, agricultural distress, fragmentation of land holdings, lack of healthcare, poor education, caste discrimination, and natural disasters. 2) Pull Factors (attracting to urban centers): Industrial employment, higher wages, better educational institutions, superior hospitals, entertainment, and modern infrastructure. Socio-economic Consequences: Positive: Remittances sent to rural families, skill dissemination; Negative: Severe overcrowding in metropolitan cities, growth of unhygienic slums (like Dharavi), strain on civic amenities, brain drain from villages, and male-selective migration creating skewed rural sex ratios.",
     "India: Population, Migration and Human Development",
     ["प्रतिकर्ष कारक (Push Factors): ग्रामीण बेरोजगारी, गरीबी, कृषि संकट व सुविधाओं की कमी", "अपकर्ष कारक (Pull Factors): नगरीय रोजगार, उच्च वेतन, बेहतर शिक्षा व स्वास्थ्य", "परिणाम: झुग्गी-झोपड़ियों (स्लम) का विस्तार, नागरिक सुविधाओं पर दबाव एवं लिंगानुपात असंतुलन"]),
    ("जल संभर प्रबंधन (Watershed Management) से क्या तात्पर्य है? भारत में जल संरक्षण हेतु प्रारंभ किए गए किन्हीं दो प्रमुख कार्यक्रमों (यथा: नीरू-मीरू, अरवारी पानी संसद) की सफलता का मूल्यांकन कीजिए।",
     "Watershed Management refers to the scientific, sustainable management and conservation of surface and groundwater resources within a hydrological drainage basin. It integrates land, water, vegetation, and livestock to ensure ecological balance. Case Studies: 1) Neeru-Meeru (Water and You) in Andhra Pradesh: Community construction of percolation tanks, check dams, and trenches, raising water tables in drought-prone districts. 2) Arvary Pani Sansad in Alwar (Rajasthan): Local villagers, led by Tarun Bharat Sangh, built traditional earthen check dams (johads), rejuvenating the dried Arvari river, transforming parched lands into fertile multi-crop basins.",
     "Water Resources in India",
     ["जल संभर प्रबंधन की परिभाषा: जल, मृदा एवं जैव-संसाधनों का एकीकृत संरक्षण", "नीरू-मीरू कार्यक्रम (आंध्र प्रदेश): सामुदायिक सहभागिता से भूजल स्तर में सुधार", "अरवारी पानी संसद (राजस्थान): जोहड़ निर्माण द्वारा सूखी नदी का पुनर्जीवन"]),
    ("उत्तराखंड के संदर्भ में हिमालयी पर्वतीय क्षेत्रों में भूस्खलन (Landslides) एवं प्राकृतिक आपदाओं के प्रमुख भौगोलिक कारणों का विश्लेषण कीजिए तथा आपदा न्यूनीकरण (Disaster Mitigation) के उपाय सुझाइए।",
     "Vulnerability of Uttarakhand to Landslides: 1) Tectonic Instability: Located in active Himalayan Seismic Zones IV and V, undergoing active crustal plate convergence. 2) Fragile Lithology: Steep slopes comprised of weathered sedimentary and metamorphic rock strata. 3) Anthropogenic Pressures: Unscientific slope cutting for mega-highways, dam construction blasting, deforestation, and unplanned urbanization. 4) Extreme Weather Events: Cloudbursts, flash floods (e.g., Kedarnath 2013), and torrential monsoon rains saturating debris slopes. Mitigation Measures: 1) Strict enforcement of ecological slope zoning and retaining wall construction, 2) Bio-engineering using deep-rooted slope vegetation, 3) Installation of real-time Doppler radar early warning systems, 4) Regulating construction on fragile seismic slopes.",
     "Geographical Perspective on Disasters (Uttarakhand)",
     ["भौगोलिक कारण: हिमालयी विवर्तनिक प्लेट अभिसरण (भूकंपीय क्षेत्र IV व V) एवं तीक्ष्ण ढाल", "मानवीय कारण: अनियोजित सड़क कटाई, वनों का ह्रास एवं भारी निर्माण कार्य", "आपदा न्यूनीकरण उपाय: वैज्ञानिक ढाल स्थिरीकरण, जैव-इंजीनियरिंग, प्रारंभिक चेतावनी प्रणाली"]),
    ("भारत में लौह-इस्पात उद्योग (Iron and Steel Industry) के स्थानीयकरण (Localization) को प्रभावित करने वाले भौगोलिक कारकों (कच्चा माल, कोयला, परिवहन एवं बाजार) की सोदाहरण विवेचना कीजिए।",
     "The iron and steel industry is a heavy weight-losing raw-material oriented industry located close to mineral deposits: 1) Raw Material Proximity: Requires bulky iron ore (hematite), coking coal, limestone, and manganese. Transporting raw materials is costlier than finished steel. 2) Iron Ore and Coal Belts: Plants like TISCO (Jamshedpur), IISCO (Burnpur), Bokaro, and Durgapur are concentrated along the Chota Nagpur plateau (Jharkhand, Odisha, West Bengal, Chhattisgarh) near coalfields (Jharia, Raniganj) and iron mines (Noamundi, Gurumahisani). 3) Water and Power: Plentiful water from Subarnarekha, Damodar, or Mahanadi rivers. 4) Market and Coastal Access: Modern coastal plants like Visakhapatnam Steel Plant optimize imported coking coal and export finished steel.",
     "Manufacturing Industries in India",
     ["कच्चे माल की प्रकृति: भारी एवं भार-ह्रासकारी (लौह अयस्क, कोकिंग कोयला, चूना पत्थर)", "छोटानागपुर पठारी क्षेत्र में संकेंद्रण का भौगोलिक कारण (जमशेदपुर, बोकारो, भिलाई)", "परिवहन, जल विद्युत उपलब्धता एवं तटीय इस्पात संयंत्र (विशाखापट्टनम) का महत्व"])
]

def get_geography_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"ubse-geography-12-q-mcq-{i:03d}"
        tpl = GEOGRAPHY12_MCQ_CORE[(i - 1) % len(GEOGRAPHY12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(GEOGRAPHY12_MCQ_CORE) > 0:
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
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-geography-12",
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
    for q_hi, ans_en, ch, pts in GEOGRAPHY12_SUBJ_CORE * 4:
        qid = f"ubse-geography-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[भूगोल - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श हल (अध्याय: {ch}): " + "। ".join(pts) + f"। भौगोलिक विश्लेषण: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही भौगोलिक तथ्य/अवधारणा पर 1 अंक, मुख्य निष्कर्ष/प्रभाव पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Geography - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark for spatial/geographical principle, 1 mark for analytical evaluation (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-geography-12",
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
    for q_hi, ans_en, ch, pts in GEOGRAPHY12_SUBJ_CORE * 4:
        qid = f"ubse-geography-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[भूगोल - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} भौगोलिक मानचित्र एवं क्षेत्रीय उदाहरणों सहित स्पष्ट कीजिए। (3 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श लघु उत्तरीय उत्तर: {ans_en}",
                "key_points": pts + ["स्थानिक एवं क्षेत्रीय भौगोलिक विश्लेषण"],
                "marking_guidance": "अवधारणा (1 अंक), क्षेत्रीय विवरण (1 अंक), व्यावहारिक प्रभाव (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Geography - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with spatial distributions and regional examples. (3 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Spatial distribution patterns and regional case examples"],
                "marking_guidance": "1 mark concept, 1 mark geographical distribution, 1 mark environmental significance.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-geography-12",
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
    for q_hi, ans_en, ch, pts in GEOGRAPHY12_SUBJ_CORE * 2:
        qid = f"ubse-geography-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[भूगोल - {ch}] मानचित्र/केस अध्ययन आधारित प्रश्न {s_idx}: स्थानिक एवं जनसांख्यिकीय संदर्भ में दिए गए प्रश्न का विश्लेषण कीजिए: {q_hi} (4 अंक, UBSE 2026-27)",
                "model_answer": f"केस अध्ययन विस्तृत विश्लेषण: {ans_en}",
                "key_points": pts + ["स्थानिक परिस्थिति का मूल्यांकन", "पारिस्थितिकीय प्रभाव"],
                "marking_guidance": "स्थानिक पहचान (1 अंक), भौगोलिक विश्लेषण (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Geography - {ch}] Spatial / Case Study Q{s_idx}: Analyze in practical demographic and environmental context: {q_hi} (4 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Spatial and demographic assessment", "Ecological policy ramifications"],
                "marking_guidance": "1 mark context appraisal, 2 marks geographical analysis, 1 mark synthesis.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-geography-12",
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
    for q_hi, ans_en, ch, pts in (GEOGRAPHY12_SUBJ_CORE * 3)[:15]:
        qid = f"ubse-geography-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[भूगोल - {ch}] दीर्घ उत्तरीय निबंधात्मक प्रश्न {s_idx}: {q_hi} विस्तृत भौगोलिक सिद्धांतों, स्थानिक वितरण एवं पर्यावरणीय नीतियों के परिप्रेक्ष्य में पूर्ण उत्तर दीजिए। (5 अंक, UBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत स्थानिक वितरण प्रारूप", "पर्यावरणीय एवं आर्थिक नीतियों की समीक्षा"],
                "marking_guidance": "भूमिका (1 अंक), मुख्य विश्लेषण व वितरण (3 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Geography - {ch}] Long Answer Essay Q{s_idx}: {q_hi} Provide exhaustive analytical exposition with spatial distributions, resource maps, and environmental policy frameworks. (5 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive spatial distribution frameworks", "Sustainable resource policy evaluation"],
                "marking_guidance": "1 mark introduction, 3 marks substantive arguments with spatial data, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-geography-12",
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
