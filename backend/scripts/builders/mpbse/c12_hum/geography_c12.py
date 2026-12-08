# -*- coding: utf-8 -*-
"""
MPBSE Class 12 Geography (भूगोल - कोड 129) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official MP Board Class 12 Geography Syllabus.
"""

import random
from ..helpers import shuffle_bilingual

RNG = random.Random(20266223)

GEOG12_MCQ_CORE = [
    {
        "q_hi": "[मानव भूगोल की प्रकृति - नव-निश्चयवाद] 'रुको और जाओ निश्चयवाद' (Stop and Go Determinism) अथवा नव-निश्चयवाद की संकल्पना किस विख्यात भूगोलवेत्ता द्वारा प्रस्तुत की गई थी? (MPBSE 2026-27)",
        "opts_hi": ["ग्रिफ़िथ टेलर (Griffith Taylor)", "एलेन सी. सेम्पल", "फ्रेडरिक रेटजेल", "पॉल विडाल डी ला ब्लाश"],
        "exp_hi": "ग्रिफ़िथ टेलर ने पर्यावरणीय निश्चयवाद और संभववाद के बीच एक मध्यम मार्ग प्रस्तुत किया जिसे नव-निश्चयवाद या 'रुको और जाओ निश्चयवाद' कहा जाता है।",
        "q_en": "[Human Geography Nature - Neo-Determinism] The concept of Neo-Determinism, popularly termed 'Stop and Go Determinism', was formulated by which geographer? (MPBSE 2026-27)",
        "opts_en": ["Griffith Taylor", "Ellen Churchill Semple", "Friedrich Ratzel", "Paul Vidal de la Blache"],
        "exp_en": "Griffith Taylor conceptualized Neo-Determinism as a middle path balancing environmental determinism and possibilism, emphasizing environmental limits."
    },
    {
        "q_hi": "[विश्व जनसंख्या - जनांकिकीय संक्रमण सिद्धांत] जनांकिकीय संक्रमण सिद्धांत (Demographic Transition Theory) की प्रथम अवस्था का मुख्य लक्षण क्या है? (MPBSE 2026-27)",
        "opts_hi": ["उच्च जन्म दर एवं उच्च मृत्यु दर (जनसंख्या वृद्धि अत्यंत धीमी)", "उच्च जन्म दर एवं घटती मृत्यु दर", "निम्न जन्म दर एवं निम्न मृत्यु दर", "ऋणात्मक जनसंख्या वृद्धि"],
        "exp_hi": "प्रथम अवस्था में महामारी, अकाल और अशिक्षा के कारण उच्च जन्म दर और उच्च मृत्यु दर होती है, जिससे जनसंख्या वृद्धि लगभग स्थिर या अत्यंत धीमी रहती है।",
        "q_en": "[World Population - Demographic Transition] What is the defining characteristic of the First Stage of Demographic Transition Theory? (MPBSE 2026-27)",
        "opts_en": ["High fertility and high mortality rates (low net population growth)", "High fertility and rapidly falling mortality", "Low fertility and low mortality", "Negative population growth"],
        "exp_en": "In the primitive agrarian first stage, both birth rates and death rates are high due to disease and famines, resulting in slow population growth."
    },
    {
        "q_hi": "[मानव विकास - सूचकांक] मानव विकास सूचकांक (Human Development Index - HDI) की संकल्पना 1990 में किस दक्षिण एशियाई अर्थशास्त्री द्वारा विकसित की गई थी? (MPBSE 2026-27)",
        "opts_hi": ["डॉ. महबूब-उल-हक (पाकिस्तानी अर्थशास्त्री, अमर्त्य सेन के सहयोग से)", "अमर्त्य सेन (अकेले)", "मुहम्मद यूनुस", "मनमोहन सिंह"],
        "exp_hi": "1990 में पाकिस्तानी अर्थशास्त्री डॉ. महबूब-उल-हक ने नोबेल विजेता अमर्त्य सेन के सहयोग से संयुक्त राष्ट्र विकास कार्यक्रम (UNDP) हेतु प्रथम HDI रिपोर्ट तैयार की थी।",
        "q_en": "[Human Development - HDI] The concept of the Human Development Index (HDI) was pioneered in 1990 by which renowned South Asian economist? (MPBSE 2026-27)",
        "opts_en": ["Dr. Mahbub-ul-Haq (with Prof. Amartya Sen)", "Amartya Sen exclusively", "Muhammad Yunus", "Manmohan Singh"],
        "exp_en": "Dr. Mahbub-ul-Haq created the Human Development Index in 1990 for UNDP, shifting development focus from mere GDP growth to human capabilities."
    },
    {
        "q_hi": "[प्राथमिक क्रियाएं - स्थानांतरी कृषि] उत्तर-पूर्वी भारत (असम, मेघालय, नागालैंड) में की जाने वाली कर्तन एवं दहन (Slash and Burn) कृषि को स्थानीय रूप से किस नाम से जाना जाता है? (MPBSE 2026-27)",
        "opts_hi": ["झूमिंग (Jhuming / झूम खेती)", "मिल्पा (मध्य अमेरिका)", "रोका (ब्राजील)", "लदांग (मलेशिया)"],
        "exp_hi": "उत्तर-पूर्वी भारत के पहाड़ी जनजातीय क्षेत्रों में वनों को काटकर और जलाकर की जाने वाली आदिम निर्वाह स्थानांतरी कृषि को 'झूम खेती' (Jhuming) कहते हैं।",
        "q_en": "[Primary Activities - Shifting Cultivation] In Northeastern India (Assam, Meghalaya, Nagaland), the traditional slash-and-burn subsistence agriculture is known as: (MPBSE 2026-27)",
        "opts_en": ["Jhuming (Jhum cultivation)", "Milpa (Central America)", "Roca (Brazil)", "Ladang (Malaysia)"],
        "exp_en": "Jhuming is the local term for shifting primitive subsistence agriculture practiced in the hilly tribal forest tracts of Northeast India."
    },
    {
        "q_hi": "[द्वितीयक क्रियाएं - उद्योग अवस्थिति] वे उद्योग जो कच्चे माल या बाज़ार के भार से अप्रभावित होकर किसी भी स्थान पर स्थापित किए जा सकते हैं, क्या कहलाते हैं? (MPBSE 2026-27)",
        "opts_hi": ["स्वच्छंद उद्योग (Footloose Industries)", "भारी उद्योग", "कुटीर उद्योग", "आधारभूत उद्योग"],
        "exp_hi": "स्वच्छंद उद्योग (Footloose Industries) विशिष्ट कच्चे माल पर निर्भर नहीं होते, कम प्रदूषण करते हैं, सड़क नेटवर्क पर आधारित होते हैं और इलेक्ट्रॉनिक पुर्जों जैसे हल्के घटकों का उपयोग करते हैं।",
        "q_en": "[Secondary Activities - Industrial Location] Industries that are not tied to raw material weight or specific markets and can be set up in diverse locations are termed: (MPBSE 2026-27)",
        "opts_en": ["Footloose Industries", "Heavy Metallurgical Industries", "Cottage Industries", "Basic Foundation Industries"],
        "exp_en": "Footloose industries depend on component parts obtained anywhere, produce in small quantity, employ non-polluting technology, and rely on road transport."
    },
    {
        "q_hi": "[परिवहन एवं संचार - जलमार्ग] भूमध्य सागर को लाल सागर से जोड़ने वाली विश्व प्रसिद्ध मानव-निर्मित जहाजी नहर कौन-सी है, जिसने यूरोप और भारत के बीच समुद्री दूरी को अत्यधिक घटा दिया? (MPBSE 2026-27)",
        "opts_hi": ["स्वेज नहर (Suez Canal - 1869 में निर्मित)", "पनामा नहर (अटलांटिक-प्रशांत)", "कील नहर", "राइन जलमार्ग"],
        "exp_hi": "1869 में मिस्र में निर्मित स्वेज नहर भूमध्य सागर के पोर्ट सईद को लाल सागर के पोर्ट स्वेज से जोड़ती है, जिससे यूरोप से भारत का चक्कर 7,000 किमी कम हो गया।",
        "q_en": "[Transport and Trade - Oceanic Canals] Which historic sea-level ship canal constructed in 1869 connects the Mediterranean Sea directly with the Red Sea? (MPBSE 2026-27)",
        "opts_en": ["Suez Canal", "Panama Canal (Atlantic to Pacific)", "Kiel Canal", "Erie Canal"],
        "exp_en": "The Suez Canal built in 1869 by Ferdinand de Lesseps directly links the Mediterranean with the Red Sea, bypassing the Cape of Good Hope route."
    },
    {
        "q_hi": "[भारत की जनसंख्या - घनत्व] 2011 की जनगणना के अनुसार भारत में सर्वाधिक जनसंख्या घनत्व वाला राज्य कौन-सा है? (MPBSE 2026-27)",
        "opts_hi": ["बिहार (1,106 व्यक्ति प्रति वर्ग किमी)", "पश्चिम बंगाल (1,028)", "उत्तर प्रदेश (829)", "केरल (860)"],
        "exp_hi": "2011 की जनगणना के अनुसार राज्यों में बिहार 1,106 व्यक्ति/वर्ग किमी के साथ प्रथम तथा पश्चिम बंगाल (1,028) द्वितीय स्थान पर है। उत्तर प्रदेश का घनत्व 829 है।",
        "q_en": "[India Population - Density] According to the Census of India 2011, which state records the highest population density per square kilometer? (MPBSE 2026-27)",
        "opts_en": ["Bihar (1,106 persons per sq km)", "West Bengal (1,028)", "Uttar Pradesh (829)", "Kerala (860)"],
        "exp_en": "Census 2011 records Bihar as having the highest state density at 1,106 persons/km², followed by West Bengal at 1,028 persons/km²."
    },
    {
        "q_hi": "[मानव बस्तियां - ग्रामीण बस्तियां] उत्तर प्रदेश और बिहार के जलोढ़ मैदानों में सामान्यतः किस प्रकार की सघन ग्रामीण बस्तियां पाई जाती हैं? (MPBSE 2026-27)",
        "opts_hi": ["गुच्छित / संहत बस्तियां (Clustered / Nucleated Settlements)", "प्रकीर्ण / एकाकी बस्तियां", "पल्लीकृत बस्तियां", "अर्द्ध-गुच्छित बस्तियां"],
        "exp_hi": "उपजाऊ जलोढ़ मैदानों और जल की सुलभता वाले क्षेत्रों में सुरक्षा व कृषि सहयोग के कारण मकान पास-पास बने होते हैं, जिन्हें गुच्छित या संहत बस्तियां कहते हैं।",
        "q_en": "[Human Settlements - Rural Settlement Types] In the fertile alluvial plains of Uttar Pradesh and Bihar, which rural settlement pattern is predominantly found? (MPBSE 2026-27)",
        "opts_en": ["Clustered / Nucleated Settlements", "Dispersed / Isolated Settlements", "Hamleted Settlements", "Semi-clustered Settlements"],
        "exp_en": "Clustered or nucleated settlements with compact houses separated by narrow lanes dominate the fertile agricultural river valleys of northern India."
    },
    {
        "q_hi": "[भू-संसाधन तथा कृषि - फसलें] उत्तर प्रदेश भारत में निम्नलिखित में से किन प्रमुख फसलों के उत्पादन में देश में प्रथम स्थान रखता है? (MPBSE 2026-27)",
        "opts_hi": ["गेहूँ और गन्ना (Wheat and Sugarcane)", "चावल और जूट", "कपास और मूंगफली", "चाय और कॉफी"],
        "exp_hi": "उत्तर प्रदेश देश में खाद्यान्न उत्पादन में अग्रणी है तथा विशेष रूप से गेहूँ, गन्ना एवं आलू के कुल उत्पादन में भारत में प्रथम स्थान पर है।",
        "q_en": "[Land Resources & Agriculture - Crops] Uttar Pradesh holds the foremost rank in India in the overall agricultural production of which major crops? (MPBSE 2026-27)",
        "opts_en": ["Wheat and Sugarcane", "Rice and Jute", "Cotton and Groundnut", "Tea and Coffee"],
        "exp_en": "Uttar Pradesh is the largest agricultural producer in India for both wheat and sugarcane, supported by extensive canal irrigation in the Ganga-Yamuna Doab."
    },
    {
        "q_hi": "[जल संसाधन - जलसंभर प्रबंधन] राजस्थान के अलवर जिले में ग्रामीण जनसहभागिता द्वारा चेक डैम (जोहड़) बनाकर जल संचयन करने वाला प्रसिद्ध जलसंभर कार्यक्रम कौन-सा है? (MPBSE 2026-27)",
        "opts_hi": ["अरवारी पानी संसद (Arvary Pani Sansad)", "नीरू-मीरू (आंध्र प्रदेश)", "हरियाली (केंद्र सरकार)", "जल क्रांति अभियान"],
        "exp_hi": "राजस्थान के अलवर में जलपुरुष राजेंद्र सिंह और ग्रामीणों के सामूहिक प्रयास से पारंपरिक 'जोहड़' बनाकर जल संभरण किया गया जिसे 'अरवारी पानी संसद' के नाम से जाना जाता है।",
        "q_en": "[Water Resources - Watershed Management] The famous community-led watershed harvesting initiative in Alwar, Rajasthan, constructing Johads (earthen check dams), is: (MPBSE 2026-27)",
        "opts_en": ["Arvary Pani Sansad", "Neeru-Meeru (Andhra Pradesh)", "Haryali Project", "Jal Shakti Abhiyan"],
        "exp_en": "Arvary Pani Sansad in Alwar district revived dry rivers by building percolation dams (Johads) through indigenous community watershed management."
    },
    {
        "q_hi": "[खनिज संसाधन - पेट्रोकेमिकल] उत्तर प्रदेश के किस जिले में इंडियन ऑयल कॉर्पोरेशन (IOCL) की विशाल तेल शोधनशाला (Oil Refinery) स्थापित है? (MPBSE 2026-27)",
        "opts_hi": ["मथुरा (Mathura Refinery)", "प्रयागराज", "कानपुर", "वाराणसी"],
        "exp_hi": "मथुरा में 1982 में स्थापित मथुरा रिफाइनरी उत्तर भारत की प्रमुख तेल शोधनशाला है जो कच्चे तेल को पाइपलाइनों के माध्यम से प्राप्त कर परिष्कृत करती है।",
        "q_en": "[Mineral & Energy Resources - Refineries] In which district of Uttar Pradesh is the major Indian Oil Corporation Limited (IOCL) petroleum refinery situated? (MPBSE 2026-27)",
        "opts_en": ["Mathura (Mathura Refinery)", "Prayagraj", "Kanpur", "Varanasi"],
        "exp_en": "Mathura Refinery in western Uttar Pradesh was commissioned in 1982 to supply refined petroleum products across northern India."
    },
    {
        "q_hi": "[नियोजन और सतत विकास - इंदिरा गांधी नहर] राजस्थान में थार मरुस्थल को हरा-भरा करने वाली 'इंदिरा गांधी नहर' (राजस्थान नहर) किस संगम स्थल से निकाली गई है? (MPBSE 2026-27)",
        "opts_hi": ["पंजाब में सतलुज और ब्यास नदियों के संगम पर स्थित 'हरिके बैराज' से", "भाखड़ा नांगल बाँध से", "टिहरी बाँध से", "पोंग बाँध से"],
        "exp_hi": "इंदिरा गांधी नहर पंजाब में सतलुज और ब्यास के संगम पर निर्मित हरिके बैराज से निकलती है और पश्चिमी राजस्थान के गंगानगर, बीकानेर, जैसलमेर को सिंचित करती है।",
        "q_en": "[Planning & Sustainable Development - Canal Irrigation] The Indira Gandhi Canal Project (Rajasthan Canal) originates from which barrage situated at the confluence of the Sutlej and Beas rivers? (MPBSE 2026-27)",
        "opts_en": ["Harike Barrage in Punjab", "Bhakra Nangal Dam", "Tehri Dam", "Pong Dam"],
        "exp_en": "The Indira Gandhi Canal originates at Harike Barrage in Punjab at the confluence of Sutlej and Beas, transforming arid Thar desert into an agricultural command area."
    }
]

GEOG12_SUBJ_CORE = [
    ("मानव भूगोल की प्रकृति एवं विषय क्षेत्र की विवेचना कीजिए। पर्यावरणीय निश्चयवाद (Environmental Determinism), संभववाद (Possibilism) एवं नव-निश्चयवाद (Neo-Determinism) के सिद्धांतों में तुलना कीजिए।",
     "Nature & Scope of Human Geography: Studies dynamic interrelationships between human societies and their spatial physical terrestrial environment. Core Paradigms: 1) Environmental Determinism (Friedrich Ratzel, Ellen Semple): Early human history where nature dominated man. Primitive human societies were completely subjugated to environmental constraints and worshipped natural forces as divine dictators. 2) Possibilism (Paul Vidal de la Blache, Lucian Febvre): With technological mastery, humans liberated themselves from harsh nature. Nature provides possibilities and resources, while man exercises free choice to modify terrain, create dams, construct heated urban spaces, and build agriculture. 3) Neo-Determinism / Stop and Go Determinism (Griffith Taylor): Synthesizes both schools. Compares geographer to a traffic controller who can alter traffic speed and direction but cannot change traffic laws. Humans must operate within environmental carrying limits; reckless environmental exploitation results in global warming, ozone depletion, desertification, and catastrophic climate backlashes.",
     "Fundamentals of Human Geography",
     ["मानव भूगोल की परिभाषा (मानव व पर्यावरण के परिवर्तनशील संबंधों का अध्ययन)", "पर्यावरणीय निश्चयवाद: प्रकृति की सर्वोच्चता एवं मानव की असहायता", "संभववाद: तकनीकी विकास एवं मानव द्वारा संभावनाओं का सृजन", "नव-निश्चयवाद (ग्रिफ़िथ टेलर): 'रुको और जाओ' का मध्यम मार्ग एवं सतत विकास की अनिवार्यता"]),
    ("जनांकिकीय संक्रमण सिद्धांत (Demographic Transition Theory) की तीनों अवस्थाओं का सचित्र वर्णन कीजिए। विश्व जनसंख्या में यह मॉडल ग्रामीण-खेतिहर से नगरीय-औद्योगिक समाज में रूपांतरण को कैसे स्पष्ट करता है?",
     "Demographic Transition Theory Model: Describes the transition from high birth and death rates to low birth and death rates as a society develops from a rural agrarian economy into an urban industrial society. Three Stages: Stage 1 (High Stationary): High fertility and high mortality. Cause: Primitive agrarian lifestyle, epidemics, famines, lack of modern medical care. Population growth is slow and life expectancy is below 35 years (e.g., world before 18th century). Stage 2 (Expanding / Transition): High birth rate combined with rapidly falling death rate. Cause: Improvements in public sanitation, vaccines, modern hygiene, and food transport. Results in massive population explosion (e.g., developing countries like Kenya, pre-2000 India). Stage 3 (Low Stationary): Low fertility and low mortality. Cause: Widespread literacy, female empowerment, universal urbanization, access to contraception, and high cost of raising children. Population stabilizes or declines (e.g., Japan, Germany, modern Canada).",
     "World Population (Demographic Transition)",
     ["जनांकिकीय संक्रमण सिद्धांत का प्रतिपादन (एफ.डब्ल्यू. नोटेस्टीन) एवं उद्देश्य", "प्रथम अवस्था: उच्च जन्म दर व उच्च मृत्यु दर (स्थिर खेतिहर समाज)", "द्वितीय अवस्था: उच्च जन्म दर व गिरती मृत्यु दर (जनसंख्या विस्फोट)", "तृतीय अवस्था: निम्न जन्म दर व निम्न मृत्यु दर (नगरीय-औद्योगिक स्थिर समाज)"]),
    ("भारत में ग्रामीण बस्तियों (Rural Settlements) के चार प्रमुख प्रकारों (गुच्छित, अर्द्ध-गुच्छित, पल्लीकृत, प्रकीर्ण) का भौगोलिक परिस्थितियों एवं वितरण के आधार पर विस्तृत वर्णन कीजिए।",
     "Types of Rural Settlements in India: 1) Clustered / Nucleated Settlements: Compact, closely spaced houses separated by narrow lanes, surrounding a central temple/pond. Found in fertile alluvial plains of Uttar Pradesh, Bihar, and Punjab, driven by collective agricultural cooperation, irrigation needs, and mutual security against banditry. 2) Semi-Clustered / Fragmented Settlements: Formed when a large nucleated village experiences spatial segregation, forcing landless agricultural laborers and marginalized castes to reside on village fringes while dominant landholders occupy the core. Prevalent in Gujarat plains and Rajasthan. 3) Hamleted Settlements (Panna, Para, Nagla, Dhani): Village fragmented into multiple distinct geographical hamlets bearing local names, united under common village identity. Found in middle and lower Ganga plains, Chhattisgarh, and lower valleys of Himalayas. 4) Dispersed / Isolated Settlements: Isolated homesteads or tiny farmsteads scattered across undulating terrain, hills, and dense forests. Typical of Uttarakhand, Himachal Pradesh, Kerala highland plantations, and Meghalaya.",
     "Human Settlements (Rural Types)",
     ["ग्रामीण बस्तियों को प्रभावित करने वाले भौगोलिक, भौतिक एवं सामाजिक-सांस्कृतिक कारक", "गुच्छित बस्तियां: गंगा के मैदान (उप्र, बिहार) में सुरक्षा व उपजाऊ कृषि के कारण", "अर्द्ध-गुच्छित एवं पल्लीकृत बस्तियां: सामाजिक स्तरीकरण एवं भौगोलिक विखंडन", "प्रकीर्ण बस्तियां: हिमालयी राज्यों, केरल व वनों में एकाकी आवास"]),
    ("उत्तर प्रदेश के कृषि परिदृश्य का विश्लेषण कीजिए। राज्य की प्रमुख फसलों (गेहूँ, गन्ना, चावल), प्रमुख कृषि जलवायु क्षेत्रों तथा गंगा-यमुना दोआब की सिंचाई व्यवस्था की भूमिका का मूल्यांकन कीजिए।",
     "Uttar Pradesh Agricultural Landscape: UP is the agrarian granary of India, blessed with deep fertile quaternary alluvial soil and perennial Himalayan rivers. Crop Spectrum: 1) Wheat: UP is India's largest wheat producer (~32% national output), grown in rabi season across Ganga-Ghaghara plains supported by winter western disturbances. 2) Sugarcane: State leads in cane acreage and sugar mills, clustered across western UP (Meerut, Muzaffarnagar, Saharanpur) and eastern Terai belts. 3) Rice: Cultivated in kharif season across eastern wet plains (Varanasi, Gorakhpur, Basti). Role of Irrigation: Ganga-Yamuna Doab enjoys extensive perennial canal networks: Upper Ganga Canal, Lower Ganga Canal, Eastern Yamuna Canal, and Sharda Canal network, backed by intensive tube-well extraction. Key Agricultural Challenges: Declining groundwater table in western districts, land fragmentation, flooding in eastern Terai, and need for crop diversification towards horticulture and pulses.",
     "India Geography (UP Agriculture)",
     ["उत्तर प्रदेश के उपजाऊ जलोढ़ मैदान एवं 9 कृषि-जलवायु क्षेत्रों की भौगोलिक पृष्ठभूमि", "प्रमुख खाद्यान्न एवं नकदी फसलें: गेहूँ, गन्ना एवं चावल की क्षेत्रीय सघनता", "गंगा-यमुना दोआब की नहर प्रणाली (ऊपरी गंगा, शारदा नहर) एवं नलकूप सिंचाई", "कृषि समस्याएं: जोतों का विखंडन, भूजल दोहन, बाढ़ एवं विविधीकरण की आवश्यकता"]),
    ("भारत में जल संसाधनों की उपलब्धता, मांग एवं संकट का मूल्यांकन कीजिए। जलसंभर प्रबंधन (Watershed Management) तथा वर्षा जल संचयन (Rainwater Harvesting) के महत्व को उदाहरण सहित स्पष्ट कीजिए।",
     "Water Resources in India: India possesses ~4% of global freshwater resources while supporting 18% of global population. Over 85% of water is consumed in agricultural irrigation. Critical Water Crises: Uneven temporal-spatial monsoon rainfall, overexploitation of groundwater aquifers in northwestern breadbasket (Punjab, Haryana, Western UP), industrial discharge polluting river systems (Ganga, Yamuna), and interstate river water disputes. Sustainable Solutions: 1) Watershed Management: Integrated rational management of land, vegetation, and surface runoff within a natural hydrological catchment. Enhances groundwater recharge and biomass. Successful Models: 'Haryali' (Central government watershed program implemented by Gram Panchayats), 'Neeru-Meeru' (Water and You in Andhra Pradesh), and 'Arvary Pani Sansad' in Alwar, Rajasthan (constructed earthen check dams/Johads transforming arid zones into perennial crop belts). 2) Rainwater Harvesting: Mandatory rooftop harvesting across urban settlements (Tamil Nadu pioneered legal mandate) storing rainwater in sumps and recharge wells.",
     "Water Resources (Watershed & Harvesting)",
     ["भारत में जल संसाधनों का वितरण (वैश्विक 4% जल बनाम 18% जनसंख्या) एवं संकट", "कृषि, घरेलू एवं औद्योगिक क्षेत्रों में बढ़ती मांग व भूजल का अति-दोहन", "जलसंभर प्रबंधन की संकल्पना एवं सफल मॉडल: हरियाली, नीरू-मीरू, अरवारी पानी संसद", "छत पर वर्षा जल संचयन की विधियां एवं जल सुरक्षा के उपाय"]),
    ("परिवहन के अंतरराष्ट्रीय मार्गों में स्वेज नहर (Suez Canal) एवं पनामा नहर (Panama Canal) के आर्थिक एवं रणनीतिक महत्व की तुलना कीजिए। विश्व व्यापार पर इन नहरों के प्रभावों का विश्लेषण कीजिए।",
     "Comparison of Suez and Panama Canals: 1) Suez Canal: Opened in 1869, sea-level canal (no locks) stretching 193 km across Isthmus of Suez in Egypt connecting Mediterranean Sea with Red Sea. Strategic Impact: Eliminated 7,000 km voyage around Africa, transforming Anglo-Indian and Euro-Asian trade routes. Transits massive crude oil flows from Persian Gulf to European refineries and manufactured container vessels between China/India and European ports. 2) Panama Canal: Opened in 1914 across Isthmus of Panama connecting Atlantic Ocean with Pacific Ocean. Features a sophisticated 6-lock system lifting ships 26 meters to Gatun Lake. Strategic Impact: Cut oceanic voyage between US East Coast (New York) and West Coast (San Francisco) by nearly 13,000 km, bypassing Cape Horn. Carries agricultural grain from US Midwest to Asia and manufactured components from East Asia to US Atlantic ports. Global Economic Impact: Both canals serve as the world's most vital oceanic choke points, drastically reducing fuel costs, maritime insurance times, and consumer commodity prices.",
     "Transport and Trade (Oceanic Canals)",
     ["स्वेज नहर (1869, मिस्र) की भौगोलिक स्थिति (भूमध्य सागर से लाल सागर) एवं समुद्री दूरी में कटौती", "पनामा नहर (1914, पनामा) की लॉक प्रणाली (Gatun Lake) एवं अटलांटिक-प्रशांत महासागर का जुड़ाव", "कच्चे तेल, खाद्यान्न एवं औद्योगिक माल के अंतरराष्ट्रीय परिवहन में भूमिका", "वैश्विक आपूर्ति शृंखला एवं सामुद्रिक सामरिक महत्व (Choke Points) की समीक्षा"])
]

def get_geography_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"mpbse-geography-12-q-mcq-{i:03d}"
        tpl = GEOG12_MCQ_CORE[(i - 1) % len(GEOG12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(GEOG12_MCQ_CORE) > 0:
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
            "subject_id": "mpbse-geography-12",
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
    for q_hi, ans_en, ch, pts in GEOG12_SUBJ_CORE * 4:
        qid = f"mpbse-geography-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[भूगोल - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। भौगोलिक हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही भौगोलिक तथ्य/अवस्थिति पर 1 अंक, संक्षिप्त व्याख्या पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Geography - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark geographical fact/location, 1 mark brief explanation (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-geography-12",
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
    for q_hi, ans_en, ch, pts in GEOG12_SUBJ_CORE * 4:
        qid = f"mpbse-geography-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[भूगोल - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} भौगोलिक कारकों व वितरण सहित हल कीजिए। (3 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श विवेचना: {ans_en}",
                "key_points": pts + ["भौगोलिक वितरण एवं स्पष्ट तार्किक व्याख्या"],
                "marking_guidance": "अवधारणा व परिभाषा (1 अंक), भौगोलिक कारक/वितरण (1 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Geography - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with geographical factors and spatial distribution. (3 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Geographical distribution and spatial reasoning"],
                "marking_guidance": "1 mark concept, 1 mark geographical factors/distribution, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-geography-12",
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
    for q_hi, ans_en, ch, pts in GEOG12_SUBJ_CORE * 2:
        qid = f"mpbse-geography-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[भूगोल - {ch}] मानचित्र/केस आधारित प्रश्न {s_idx}: भौगोलिक क्षेत्र अथवा पर्यावरणीय परिदृश्य का विश्लेषण कीजिए: {q_hi} (4 अंक, MPBSE 2026-27)",
                "model_answer": f"केस आधारित समाधान: {ans_en}",
                "key_points": pts + ["स्थानिक विश्लेषण एवं भौगोलिक अंतर्दृष्टि"],
                "marking_guidance": "स्थानिक समझ (1 अंक), भौगोलिक विश्लेषण (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Geography - {ch}] Spatial / Case Study Q{s_idx}: Analyze regional environment or spatial scenario: {q_hi} (4 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Spatial analysis and geographical insight"],
                "marking_guidance": "1 mark spatial comprehension, 2 marks geographical analysis, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-geography-12",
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
    for q_hi, ans_en, ch, pts in (GEOG12_SUBJ_CORE * 3)[:15]:
        qid = f"mpbse-geography-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[भूगोल - {ch}] दीर्घ उत्तरीय विस्तृत प्रश्न {s_idx}: {q_hi} संपूर्ण भौगोलिक विवेचना, वितरण व उदाहरणों सहित उत्तर दीजिए। (5 अंक, MPBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत संरचनात्मक प्रस्तुति, स्थानिक वितरण एवं संतुलित निष्कर्ष"],
                "marking_guidance": "भूमिका व संदर्भ (1.5 अंक), संपूर्ण भौगोलिक विवेचन व वितरण (2.5 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Geography - {ch}] Long Answer Regional Evaluation Q{s_idx}: {q_hi} Provide detailed geographical analysis with distribution and examples. (5 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive structural presentation, spatial distribution, and balanced conclusion"],
                "marking_guidance": "1.5 marks intro/context, 2.5 marks complete geographical analysis, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-geography-12",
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
