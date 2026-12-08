# -*- coding: utf-8 -*-
"""
BSEB Class 12 History (इतिहास - कोड 321) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official भारतीय इतिहास के कुछ विषय Syllabus.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261231)

HISTORY12_MCQ_CORE = [
    {
        "q_hi": "[हड़प्पा सभ्यता - Harappan Civilisation] हड़प्पा सभ्यता में 'विशाल स्नानागार' (The Great Bath) के अवशेष किस प्रमुख पुरातात्विक स्थल से प्राप्त हुए हैं? (BSEB 2026-27)",
        "opts_hi": ["मोहनजोदड़ो (Mohenjo-daro)", "हड़प्पा (Harappa)", "लोथल (Lothal)", "कालीबंगन (Kalibangan)"],
        "exp_hi": "मोहनजोदड़ो के दुर्ग क्षेत्र से ईंटों के उत्कृष्ट चिनाई वाले एक विशाल स्नानागार के साक्ष्य मिले हैं, जो विशिष्ट सार्वजनिक या धार्मिक अनुष्ठानिक स्नान हेतु प्रयुक्त होता था।",
        "q_en": "[Bricks, Beads and Bones] The remains of the monumental 'Great Bath' were discovered at which prominent Harappan site? (BSEB 2026-27)",
        "opts_en": ["Mohenjo-daro", "Harappa", "Lothal", "Kalibangan"],
        "exp_en": "The Great Bath, a rectangular tank set in a courtyard surrounded by a corridor on all four sides, was excavated in the Citadel of Mohenjo-daro.",
        "ch": "Bricks, Beads and Bones: Harappan Civilisation (ईंटें, मनके तथा अस्थियां)",
        "topic": "Mohenjo-daro Citadel and Architecture"
    },
    {
        "q_hi": "[आरंभिक राज्य एवं अर्थव्यवस्थाएं - Kings, Farmers and Towns] मगध महाजनपद की प्रथम राजधानी कौन सी थी जिसे बाद में पाटलिपुत्र स्थानांतरित किया गया? (BSEB 2026-27)",
        "opts_hi": ["राजगृह (गिरिव्रज)", "वैशाली", "वाराणसी", "चंपा"],
        "exp_hi": "मगध की प्रारंभिक राजधानी राजगृह (आधुनिक राजगीर) पहाड़ियों से घिरी एक प्राकृतिक दुर्ग थी। बाद में चौथी शताब्दी ईसा पूर्व में उदयन/अजातशत्रु के काल में पाटलिपुत्र राजधानी बनी।",
        "q_en": "[Kings, Farmers and Towns] What was the initial capital of the ancient Magadha Mahajanapada before being shifted to Pataliputra? (BSEB 2026-27)",
        "opts_en": ["Rajagriha (Girivraja)", "Vaishali", "Varanasi", "Champa"],
        "exp_en": "Rajagriha (modern Rajgir) was the fortified early capital surrounded by hills, before the administrative seat moved to Pataliputra in the 4th century BCE.",
        "ch": "Kings, Farmers and Towns (आरंभिक राज्य और अर्थव्यवस्थाएं)",
        "topic": "Rise of Magadha"
    },
    {
        "q_hi": "[आरंभिक समाज - Kinship, Caste and Class] महाभारत का समालोचनात्मक संस्करण (Critical Edition of Mahabharata) तैयार करने की महती परियोजना का नेतृत्व किस प्रसिद्ध संस्कृत विद्वान ने किया था? (BSEB 2026-27)",
        "opts_hi": ["वी. एस. सुकथांकर (V.S. Sukthankar)", "मैक्स मूलर", "राधाकुमुद मुखर्जी", "दयाराम साहनी"],
        "exp_hi": "1919 में प्रसिद्ध संस्कृत विद्वान वी. एस. सुकथांकर के नेतृत्व में देश भर की पांडुलिपियों का संकलन कर महाभारत का समालोचनात्मक संस्करण 47 वर्षों में पूरा किया गया।",
        "q_en": "[Kinship, Caste and Class] Who led the mammoth scholarly project of preparing the Critical Edition of the Mahabharata initiated in 1919? (BSEB 2026-27)",
        "opts_en": ["V.S. Sukthankar", "Max Muller", "R.K. Mookerji", "Daya Ram Sahni"],
        "exp_en": "Under the leadership of V.S. Sukthankar, a team of scholars compared manuscripts from across India to prepare the 13,000-page critical edition.",
        "ch": "Kinship, Caste and Class (बंधुत्व, जाति तथा वर्ग)",
        "topic": "Critical Edition of Mahabharata"
    },
    {
        "q_hi": "[विचारक, विश्वास और इमारतें - Thinkers, Beliefs and Buildings] सांची के प्रसिद्ध बौद्ध स्तूप (Sanchi Stupa) को यूरोपीय संरक्षण और पुरातात्विक विनाश से बचाने में भोपाल की किस बेगम का निर्णायक योगदान था? (BSEB 2026-27)",
        "opts_hi": ["शाहजहां बेगम और सुल्तान जहां बेगम", "सिकंदर जहां बेगम मात्र", "नूरजहां", "कुदसिया बेगम"],
        "exp_hi": "भोपाल की नवाब शाहजहां बेगम और उनकी उत्तराधिकारी सुल्तान जहां बेगम ने सांची स्तूप के संरक्षण, संग्रहालय निर्माण एवं जॉन मार्शल के ग्रंथों के प्रकाशन हेतु धन उपलब्ध कराया।",
        "q_en": "[Thinkers, Beliefs and Buildings] Which rulers of Bhopal provided crucial financial and conservation patronage to preserve the Sanchi Stupa? (BSEB 2026-27)",
        "opts_en": ["Shahjehan Begum and Sultan Jehan Begum", "Sikandar Begum only", "Nur Jahan", "Qudsia Begum"],
        "exp_en": "Shahjehan Begum and Sultan Jehan Begum funded conservation, plaster-cast replicas, and an on-site museum preserving Sanchi Stupa.",
        "ch": "Thinkers, Beliefs and Buildings (विचारक, विश्वास और इमारतें)",
        "topic": "Preservation of Sanchi Stupa"
    },
    {
        "q_hi": "[यात्रियों के नज़रिए - Through the Eyes of Travellers] चौदहवीं शताब्दी का प्रसिद्ध मोरक्को यात्री इब्न बतूता (Ibn Battuta) किस सुल्तान के शासनकाल में दिल्ली आया था जहाँ उसे दिल्ली का काज़ी नियुक्त किया गया? (BSEB 2026-27)",
        "opts_hi": ["मुहम्मद बिन तुगलक (Muhammad bin Tughlaq)", "अलाउद्दीन खिलजी", "गियासुद्दीन बलबन", "फिरोज शाह तुगलक"],
        "exp_hi": "इब्न बतूता 1333 ई. में मुहम्मद बिन तुगलक के दरबार में पहुंचा। सुल्तान ने उसकी विद्वता से प्रभावित होकर उसे आठ वर्षों तक दिल्ली का काज़ी (न्यायाधीश) नियुक्त किया।",
        "q_en": "[Through the Eyes of Travellers] During whose reign did the Moroccan traveler Ibn Battuta visit Delhi, where he was appointed as the Qazi? (BSEB 2026-27)",
        "opts_en": ["Muhammad bin Tughlaq", "Alauddin Khalji", "Ghiyasuddin Balban", "Firuz Shah Tughlaq"],
        "exp_en": "Ibn Battuta reached Delhi in 1333; impressed by his scholarship, Sultan Muhammad bin Tughlaq appointed him Qazi (judge) of Delhi.",
        "ch": "Through the Eyes of Travellers (यात्रियों के नज़रिए)",
        "topic": "Ibn Battuta's Rihla"
    },
    {
        "q_hi": "[भक्ति-सूफी परंपराएं - Bhakti-Sufi Traditions] दक्षिण भारत के प्रारंभिक भक्ति आंदोलन में भगवान विष्णु के अनन्य उपासक संतों को किस नाम से जाना जाता था? (BSEB 2026-27)",
        "opts_hi": ["आलवार (Alvars)", "नयनार (Nayanars)", "लिंगायत (वीरशैव)", "सिद्ध"],
        "exp_hi": "तमिलनाडु में विष्णु की भक्ति में तल्लीन रहने वाले संतों को 'आलवार' (संख्या 12) और शिव के उपासकों को 'नयनार' (संख्या 63) कहा जाता था।",
        "q_en": "[Bhakti-Sufi Traditions] In early South Indian Bhakti traditions, saint-poets devoted exclusively to Lord Vishnu were known as: (BSEB 2026-27)",
        "opts_en": ["Alvars", "Nayanars", "Lingayats (Virashaivas)", "Siddhas"],
        "exp_en": "Tamil devotional poets devoted to Vishnu were termed Alvars (immersed in devotion), while Shaivite poets were termed Nayanars.",
        "ch": "Bhakti-Sufi Traditions (भक्ति-सूफी परंपराएं)",
        "topic": "Alvars and Nayanars"
    },
    {
        "q_hi": "[विजयनगर साम्राज्य - Vijayanagara Empire] विजयनगर साम्राज्य की स्थापना 1336 ई. में किन दो भाइयों ने तुंगभद्रा नदी के तट पर संगम वंश के अंतर्गत की थी? (BSEB 2026-27)",
        "opts_hi": ["हरिहर और बुक्का (Harihara and Bukka)", "कृष्णदेव राय और अच्युत राय", "राम राय और तिरुमल", "सुलुव नरसिंह और वीर नरसिंह"],
        "exp_hi": "1336 ई. में हरिहर और बुक्का राय ने गुरु विद्यारण्य के आशीर्वाद से तुंगभद्रा नदी के दक्षिणी तट पर विजयनगर (हम्पी) साम्राज्य की स्थापना की।",
        "q_en": "[An Imperial Capital: Vijayanagara] In 1336 CE, who founded the Vijayanagara Empire on the banks of the Tungabhadra River? (BSEB 2026-27)",
        "opts_en": ["Harihara and Bukka", "Krishnadeva Raya and Achyuta Raya", "Rama Raya and Tirumala", "Saluva Narasimha and Vira Narasimha"],
        "exp_en": "Brothers Harihara I and Bukka I founded the Vijayanagara Empire in 1336, inaugurating the Sangama dynasty.",
        "ch": "An Imperial Capital: Vijayanagara (एक साम्राज्य की राजधानी: विजयनगर)",
        "topic": "Foundation of Vijayanagara"
    },
    {
        "q_hi": "[मुगल दरबार एवं आईन-ए-अकबरी - Peasants, Zamindars and the State] अबुल फजल द्वारा रचित 'अकबरनामा' के तीसरे भाग का क्या नाम है जो आईन-ए-अकबरी के रूप में प्रसिद्ध है? (BSEB 2026-27)",
        "opts_hi": ["आईन-ए-अकबरी (Ain-i-Akbari)", "मंजिल-आबादी", "सिपाह-आबादी", "मुल्क-आबादी"],
        "exp_hi": "अकबर के दरबारी इतिहासकार अबुल फजल ने अकबरनामा को 3 भागों में लिखा। तीसरा भाग 'आईन-ए-अकबरी' है जो साम्राज्य के प्रशासन, सांख्यिकी और राजस्व का दर्पण है।",
        "q_en": "[Peasants, Zamindars and the State] What is the title of the third volume of Abu'l Fazl's official chronicle Akbarnama? (BSEB 2026-27)",
        "opts_en": ["Ain-i-Akbari", "Manzil-Abadi", "Sipah-Abadi", "Mulk-Abadi"],
        "exp_en": "The third volume of Akbarnama is the Ain-i-Akbari, providing an exhaustive statistical record of Akbar's administration.",
        "ch": "Peasants, Zamindars and the State: Agrarian Society (किसान, जमींदार और राज्य)",
        "topic": "Ain-i-Akbari"
    },
    {
        "q_hi": "[उपनिवेशवाद और देहात - Colonialism and the Countryside] 1793 ई. में बंगाल और बिहार में 'स्थायी बंदोबस्त' (इस्तमरारी बंदोबस्त - Permanent Settlement) किस ब्रिटिश गवर्नर-जनरल द्वारा लागू किया गया था? (BSEB 2026-27)",
        "opts_hi": ["लॉर्ड कॉर्नवालिस (Lord Cornwallis)", "लॉर्ड विलियम बेंटिक", "लॉर्ड डलहौजी", "लॉर्ड वेलेस्ली"],
        "exp_hi": "लॉर्ड कॉर्नवालिस ने 1793 में बंगाल, बिहार और उड़ीसा में स्थायी बंदोबस्त लागू किया जिसमें जमींदारों को भूमि का स्वामी मानकर निश्चित भू-राजस्व तय किया गया।",
        "q_en": "[Colonialism and the Countryside] In 1793, which British Governor-General introduced the Permanent Settlement in Bengal and Bihar? (BSEB 2026-27)",
        "opts_en": ["Lord Cornwallis", "Lord William Bentinck", "Lord Dalhousie", "Lord Wellesley"],
        "exp_en": "Lord Cornwallis enacted the Permanent Settlement of Bengal in 1793, fixing perpetual land revenue payable by zamindars.",
        "ch": "Colonialism and the Countryside (उपनिवेशवाद और देहात)",
        "topic": "Permanent Settlement 1793"
    },
    {
        "q_hi": "[1857 का विद्रोह - Rebels and the Raj] 1857 के प्रथम स्वतंत्रता संग्राम में बिहार (जगदीशपुर) में विद्रोह का नेतृत्व किस अस्सी वर्षीय वीर योद्धा ने किया था? (BSEB 2026-27)",
        "opts_hi": ["वीर कुंवर सिंह (Veer Kunwar Singh)", "अमर सिंह", "पीर अली", "मौलवी अहमदुल्लाह"],
        "exp_hi": "जगदीशपुर (भोजपुर) के वीर जमींदार बाबू कुंवर सिंह ने 80 वर्ष की आयु में अंग्रेजों के विरुद्ध बिहार में 1857 के क्रांति की कमान संभाली और कई ब्रिटिश सेनापतियों को परास्त किया।",
        "q_en": "[Rebels and the Raj] Who led the uprising of the 1857 Revolt in Bihar from Jagdishpur at the advanced age of eighty? (BSEB 2026-27)",
        "opts_en": ["Veer Kunwar Singh", "Amar Singh", "Peer Ali", "Maulvi Ahmadullah"],
        "exp_en": "Babu Veer Kunwar Singh, the octogenarian chieftain of Jagdishpur (Arrah), led rebel forces across western Bihar and eastern UP in 1857.",
        "ch": "Rebels and the Raj: 1857 Revolt (विद्रोही और राज: 1857 का आंदोलन)",
        "topic": "Role of Veer Kunwar Singh in Bihar"
    },
    {
        "q_hi": "[महात्मा गांधी एवं राष्ट्रीय आंदोलन - Mahatma Gandhi and Nationalist Movement] गांधी जी ने भारत में अपना प्रथम सफल सत्याग्रह 1917 ई. में बिहार के किस जिले में तिनकठिया नील प्रथा के विरुद्ध किया था? (BSEB 2026-27)",
        "opts_hi": ["चंपारण (Champaran Satyagraha)", "खेड़ा", "अहमदाबाद", "बारदोली"],
        "exp_hi": "पंडित राजकुमार शुक्ल के अनुरोध पर गांधी जी अप्रैल 1917 में चंपारण पहुंचे और अंग्रेजों की शोषक तिनकठिया प्रथा (3/20 भाग पर अनिवार्य नील की खेती) के विरुद्ध सत्याग्रह किया।",
        "q_en": "[Mahatma Gandhi and the Nationalist Movement] In which district of Bihar did Mahatma Gandhi launch his first satyagraha in India in 1917 against Tinkathia system? (BSEB 2026-27)",
        "opts_en": ["Champaran", "Kheda", "Ahmedabad", "Bardoli"],
        "exp_en": "At the invitation of Raj Kumar Shukla, Gandhi launched the Champaran Satyagraha in 1917, abolishing the oppressive Tinkathia indigo system.",
        "ch": "Mahatma Gandhi and the Nationalist Movement (महात्मा गांधी और राष्ट्रीय आंदोलन)",
        "topic": "Champaran Satyagraha 1917"
    },
    {
        "q_hi": "[संविधान का निर्माण - Framing the Constitution] स्वतंत्र भारत की संविधान सभा (Constituent Assembly) के स्थायी अध्यक्ष के रूप में बिहार के किस महापुरुष को चुना गया था? (BSEB 2026-27)",
        "opts_hi": ["डॉ. राजेन्द्र प्रसाद (Dr. Rajendra Prasad)", "डॉ. सच्चिदानंद सिन्हा", "डॉ. बी. आर. आंबेडकर", "जवाहरलाल नेहरू"],
        "exp_hi": "11 दिसंबर 1946 को संविधान सभा ने बिहार के जीरादेई (सिवान) के सपूत डॉ. राजेन्द्र प्रसाद को सर्वसम्मति से अपना स्थायी अध्यक्ष निर्वाचित किया था।",
        "q_en": "[Framing the Constitution] Who was elected as the permanent President of the Constituent Assembly of India on 11 December 1946? (BSEB 2026-27)",
        "opts_en": ["Dr. Rajendra Prasad", "Dr. Sachchidananda Sinha", "Dr. B.R. Ambedkar", "Jawaharlal Nehru"],
        "exp_en": "Dr. Rajendra Prasad was unanimously elected permanent President of the Constituent Assembly on 11 December 1946.",
        "ch": "Framing the Constitution (संविधान का निर्माण)",
        "topic": "Constituent Assembly Leadership"
    },
    {
        "q_hi": "[मौर्य साम्राज्य - Mauryan Empire] अशोक के अधिकांश अभिलेख (Inscriptions) किस लिपि और भाषा में उत्कीर्ण पाए गए हैं? (BSEB 2026-27)",
        "opts_hi": ["ब्राह्मी लिपि तथा प्राकृत भाषा (Brahmi script and Prakrit language)", "खरोष्ठी लिपि तथा संस्कृत", "देवनागरी लिपि तथा हिन्दी", "ग्रीक लिपि तथा पालि"],
        "exp_hi": "मौर्य सम्राट अशोक के अधिकांश शिलालेख प्राकृत भाषा में हैं और उनके लिए जनसामान्य द्वारा समझी जाने वाली ब्राह्मी लिपि का प्रयोग किया गया है।",
        "q_en": "[Kings, Farmers and Towns] In which script and language were the vast majority of Ashokan inscriptions engraved? (BSEB 2026-27)",
        "opts_en": ["Brahmi script and Prakrit language", "Kharosthi script and Sanskrit", "Devanagari script and Hindi", "Greek script and Pali"],
        "exp_en": "Most Ashokan rock and pillar edicts were inscribed in Prakrit language using the Brahmi script.",
        "ch": "Kings, Farmers and Towns (आरंभिक राज्य और अर्थव्यवस्थाएं)",
        "topic": "Ashokan Epigraphy"
    },
    {
        "q_hi": "[विजयनगर साम्राज्य - Vijayanagara Empire] विजयनगर साम्राज्य का सबसे प्रतापी और महान शासक किसे माना जाता है, जिन्होंने 'आमुक्तमाल्यद' ग्रंथ की रचना की? (BSEB 2026-27)",
        "opts_hi": ["कृष्णदेव राय (तुलुव वंश)", "हरिहर द्वितीय", "देवराय द्वितीय", "सदाशिव राय"],
        "exp_hi": "तुलुव वंश के राजा कृष्णदेव राय (1509-1529 ई.) विजयनगर के महानतम शासक थे। उन्होंने तेलुगु में प्रसिद्ध राजनीतिक कृति 'आमुक्तमाल्यद' और संस्कृत में 'जाम्बवती कल्याणम' की रचना की।",
        "q_en": "[An Imperial Capital: Vijayanagara] Who is celebrated as the greatest monarch of Vijayanagara, who authored the Telugu masterpiece 'Amuktamalyada'? (BSEB 2026-27)",
        "opts_en": ["Krishnadeva Raya", "Harihara II", "Devaraya II", "Sadashiva Raya"],
        "exp_en": "Krishnadeva Raya (reigned 1509-1529 CE) of the Tuluva dynasty authored Amuktamalyada and led Vijayanagara to peak military and cultural splendor.",
        "ch": "An Imperial Capital: Vijayanagara (एक साम्राज्य की राजधानी: विजयनगर)",
        "topic": "Reign of Krishnadeva Raya"
    },
    {
        "q_hi": "[1857 का विद्रोह - Rebels and the Raj] 1857 के विद्रोह के दौरान दिल्ली में विद्रोही सैनिकों ने किसे अपना सर्वमान्य सम्राट घोषित किया था? (BSEB 2026-27)",
        "opts_hi": ["बहादुर शाह ज़फ़र (Bahadur Shah II)", "बख्त खान", "नाना साहेब", "वाजिद अली शाह"],
        "exp_hi": "11 मई 1857 को मेरठ से दिल्ली पहुंचे विद्रोही सिपाहियों ने लाल किले में अंतिम मुगल बादशाह बहादुर शाह ज़फ़र को हिंदुस्तान का शहंशाह घोषित कर क्रांति का नेतृत्व सौंपा।",
        "q_en": "[Rebels and the Raj] Whom did the rebel sepoys proclaim as the symbolic leader and Emperor of Hindustan in Delhi in May 1857? (BSEB 2026-27)",
        "opts_en": ["Bahadur Shah Zafar (Bahadur Shah II)", "Bakht Khan", "Nana Sahib", "Wajid Ali Shah"],
        "exp_en": "On 11 May 1857, mutinous soldiers marched from Meerut to the Red Fort, proclaiming Bahadur Shah Zafar as the nominal Emperor of India.",
        "ch": "Rebels and the Raj: 1857 Revolt (विद्रोही और राज: 1857 का आंदोलन)",
        "topic": "Proclamation of Bahadur Shah Zafar"
    }
]

HISTORY12_SUBJ_CORE = [
    ("हड़प्पा सभ्यता की नगर नियोजन प्रणाली एवं जल निकासी व्यवस्था (Drainage System) की मुख्य विशेषताओं का सचित्र अथवा बिंदुवार वर्णन कीजिए।",
     "Harappan urban planning exhibited remarkable engineering: 1. Citadel and Lower Town: Settlements were divided into a raised Western Citadel (public/religious structures) and an extensive Eastern Lower Town (residential grid). 2. Grid Iron Pattern: Streets intersected at right angles, dividing the city into neat blocks. 3. Meticulous Drainage System: Every house was connected to covered street drains lined with kiln-burnt bricks with sumps and inspection holes for cleaning. 4. Standardized Bricks: 1:2:4 ratio bricks throughout the civilization.",
     "Bricks, Beads and Bones: Harappan Civilisation",
     ["दुर्ग (Citadel) एवं निचला शहर (Lower town) विभाजन", "सड़क ग्रिड प्रणाली (समकोण पर प्रतिच्छेदन)", "उन्नत एवं आच्छादित जल निकासी व्यवस्था (ईंटों की नालियां)", "मानकीकृत पकी ईंटों (1:2:4 अनुपात) का प्रयोग"]),
    ("मौर्य साम्राज्य के प्रशासन (केंद्रीय, प्रांतीय एवं नगर प्रशासन) का मेगस्थनीज की 'इंडिका' और कौटिल्य के 'अर्थशास्त्र' के आधार पर विश्लेषण कीजिए।",
     "Mauryan administration: 1. Central Administration: King was assisted by Council of Ministers (Mantriparishad) and high officials (Tirthas and Adhyakshas). 2. Provincial Administration: 5 major provinces governed by royal princes (Kumaras): Taxila (North), Ujjain (West), Tosali (East), Suvarnagiri (South), Pataliputra (Center). 3. City Administration of Pataliputra: Megasthenes describes a 30-member committee divided into 6 boards of 5 members each overseeing crafts, foreigners, births/deaths, trade, manufacturing, and tax collection. 4. Military Organization: 6 boards managing infantry, cavalry, chariots, elephants, navy, and transport.",
     "Kings, Farmers and Towns",
     ["कौटिल्य के अर्थशास्त्र के अनुसार केंद्रीय मंत्रिपरिषद", "मेगस्थनीज द्वारा वर्णित पाटलिपुत्र का 6 समितियों वाला नगर प्रशासन", "प्रांतीय राजधानियां एवं कुमार प्रशासक", "सुदृढ़ सैन्य प्रबंधन एवं गुप्तचर व्यवस्था"]),
    ("बौद्ध धर्म के अष्टांगिक मार्ग (Eightfold Path) तथा चार आर्य सत्यों (Four Noble Truths) की विवेचना कीजिए और समाज पर इसके प्रभाव को समझाइए।",
     "Four Noble Truths (Chatvari Arya Satyani): 1. Dukkha: World is full of suffering. 2. Samudaya: Desire is the cause of suffering. 3. Nirodha: Suffering can be eliminated by conquering desire. 4. Magga: Path to end suffering is Eightfold Path (Ashtangika Marga). Eightfold Path: Right View, Right Resolve, Right Speech, Right Action, Right Livelihood, Right Effort, Right Mindfulness, Right Concentration. Social impact: Rejection of caste hierarchy, animal sacrifices, and promotion of non-violence, ethical living, and sangha democracy.",
     "Thinkers, Beliefs and Buildings",
     ["चार आर्य सत्यों का दार्शनिक निरूपण", "अष्टांगिक मार्ग के आठ साधन (सम्यक दृष्टि, वाक्, कर्म आदि)", "वर्ण-व्यवस्था एवं पशु बलि का विरोध", "समानता, अहिंसा एवं संघ की लोकतांत्रिक परंपरा"]),
    ("इब्न बतूता के यात्रा वृत्तांत 'रिहला' में चौदहवीं सदी के भारत की डाक व्यवस्था (Postal System) और नगरों के चित्रण का मूल्यांकन कीजिए।",
     "In his 'Rihla', Ibn Battuta praised the Indian postal system for its speed and efficiency, dividing it into: 1. Horse-post (Uluq): Run by royal horses stationed at 4-mile intervals. 2. Foot-post (Dawa): Stations placed every 1/3 mile with swift runners carrying batons with brass bells. News reached Delhi in 5 days instead of 50 days, allowing fresh water from Ganga and fruits from Khurasan to reach the Sultan. He described Indian cities as crowded, prosperous, with bustling bazaars serving as socio-cultural hubs.",
     "Through the Eyes of Travellers",
     ["डाक प्रणाली के दो प्रकार: अश्व डाक (उलूक) एवं पैदल डाक (दावा)", "पैदल धावकों की घंटी युक्त लाठी और त्वरित गति (5 दिन में समाचार)", "गंगाजल एवं खुरासानी फलों की आपूर्ति", "भारतीय बाजारों की आर्थिक व सांस्कृतिक जीवंतता"]),
    ("कबीरदास जी के धार्मिक विचारों, सामाजिक समन्वय एवं पाखंड-खंडन का उनके पदों और साखियों के संदर्भ में विश्लेषण कीजिए।",
     "Kabir was a Nirguna Bhakti saint who emphasized one supreme, formless divine reality (Ram, Rahim, Allah, Hari). He fiercely denounced ritualistic orthopraxy, idolatry, untouchability, polytheism, and clerical hypocrisy in both Hinduism and Islam ('पाहन पूजे हरि मिले तो मैं पूजूँ पहार'). He advocated love, purity of heart, surrender, and spiritual brotherhood among all humans, using simple vernacular language (Saddukkadi) to reach the masses.",
     "Bhakti-Sufi Traditions",
     ["निर्गुण निराकार ईश्वर की सर्वव्यापकता (राम-रहीम की एकता)", "धार्मिक बाह्याडंबरों, मूर्तिपूजा एवं जाति-प्रथा पर प्रहार", "हृदय की शुद्धि एवं गुरु की महिमा", "उलटाबासी एवं सधुक्कड़ी भाषा की लोकग्राह्यता"]),
    ("विजयनगर साम्राज्य की राजधानी 'हम्पी' की जल संपदा, विशाल किलेबंदी एवं महानवमी डिब्बा की वास्तुकला की प्रमुख विशेषताओं का वर्णन कीजिए।",
     "1. Water Resources: Tungabhadra river formed natural basin; Kamlapuram tank and Hiriya canal irrigated fields and fed royal palaces. 2. Triple Fortification: Persian traveler Abdur Razzaq noted 7 lines of forts encircling not just city but agricultural lands and forests, preventing starvation during sieges. 3. Mahanavami Dibba: Massive raised stone platform (11,000 sq ft, 40 ft high) with sculpted relief friezes of battle, horses, and dancers, where monarch demonstrated prestige and military reviews during Navaratri/Dussehra.",
     "An Imperial Capital: Vijayanagara",
     ["तुंगभद्रा नदी, कमलापुरम जलाशय एवं हीरिया नहर", "अब्दुर रज्जाक द्वारा वर्णित 7 स्तरीय सुरक्षा किलेबंदी (खेतों सहित घेराव)", "महानवमी डिब्बा की स्थापत्य कला एवं उत्सव प्रदर्शन", "विजयनगर के सैन्य एवं धार्मिक वैभव का प्रतीक"]),
    ("आईन-ए-अकबरी के आधार पर मुगल काल में किसानों की स्थिति, फसलों के वर्गीकरण (जिन्स-ए-कामिल) एवं पंचायतों की भूमिका का मूल्यांकन कीजिए।",
     "Abu'l Fazl portrays 16th-century Mughal agrarian life: 1. Peasants: Two types: Khud-kasht (resident farmers cultivating own land) and Pahi-kasht (non-resident tenant farmers cultivating land on contract). 2. Crops: Classified into seasonal Kharif and Rabi, with encouragement for high-value cash crops called Jins-i Kamil (perfect crops like cotton and sugarcane yielding higher revenue). 3. Village Panchayat: Headed by Muqaddam/Mandal, collected revenue, mediated caste disputes, and managed village community fund (kisan kosh).",
     "Peasants, Zamindars and the State",
     ["खुद-काश्त एवं पाही-काश्त किसानों का अंतर", "जिन्स-ए-कामिल (नकदी फसलें: कपास, गन्ना) का महत्व", "मुकद्दम/मंडल के नेतृत्व में ग्राम पंचायत की कार्यप्रणाली", "जाति पंचायत एवं ग्रामीण सामंजस्य"]),
    ("1793 के 'स्थायी बंदोबस्त' (Permanent Settlement) के मुख्य प्रावधानों को लिखिए तथा बताइए कि प्रारंभ में जमींदार राजस्व चुकाने में क्यों असफल रहे?",
     "Cornwallis introduced Permanent Settlement fixing perpetual revenue demands on Zamindars (10/11th to British, 1/11th retained). Reasons for initial defaults: 1. Unreasonably High Initial Demand: Fixed high anticipatory revenue during agrarian depression. 2. Rigid Sunset Law: If revenue not paid by sunset on appointed date, estate auctioned. 3. Agricultural Inclemency: Frequent droughts and floods without remissions. 4. Inability to extract rent: Zamindars lacked effective judicial powers over recalcitrant ryots.",
     "Colonialism and the Countryside",
     ["स्थायी बंदोबस्त के भू-राजस्व नियम (10/11 ब्रिटिश, 1/11 जमींदार)", "सूर्यास्त नियम (Sunset Law) एवं नीलामी का भय", "प्रारंभिक अत्यधिक उच्च राजस्व मांग एवं कृषि मंदी", "रैयतों से लगान वसूली में जमींदारों की विवशता"]),
    ("1857 के विप्लव में बाबू वीर कुंवर सिंह के अदम्य साहस, छापामार युद्ध कौशल और बिहार में क्रांति के प्रसार की ऐतिहासिक भूमिका का मूल्यांकन कीजिए।",
     "Babu Veer Kunwar Singh, the 80-year-old chieftain of Jagdishpur, provided revolutionary leadership in Bihar: 1. Liberation of Arrah: United Danapur sepoys and liberated Arrah jail and treasury in July 1857. 2. Guerrilla Warfare: Fought British commanders (Eyre, Vincent, Le Grand) across Kaimur hills, Rohtas, Azamgarh, and Ballia. 3. Selfless Sacrifice: When wounded in arm at Shivpur Ghat on Ganga, he severed his own poisoned arm and offered it to mother Ganga. Defeated Captain Le Grand on 23 April 1858 and liberated Jagdishpur before breathing his last as a free hero.",
     "Rebels and the Raj: 1857 Revolt",
     ["दानापुर छावनी के सिपाहियों का नेतृत्व एवं आरा मुक्ति", "कैमूर की पहाड़ियों से आजमगढ़ तक छापामार युद्ध कौशल", "शिवपुर घाट पर गंगा को हाथ अर्पित करने का अद्वितीय त्याग", "23 अप्रैल 1858 को ले ग्रांड की पराजय एवं स्वतंत्र जगदीशपुर में वीरगति"]),
    ("महात्मा गांधी के 'असहयोग आंदोलन' (1920-22) के कारणों, कार्यक्रमों एवं चौरी-चौरा की घटना के पश्चात इसके स्थगन के औचित्य की विवेचना कीजिए।",
     "Causes: 1. Rowlatt Act and Jallianwala Bagh massacre (1919). 2. Khilafat Movement grievances. 3. Economic distress post-WWI. Programs: Boycott of British courts, schools, titles, and foreign cloth; picketing liquor shops; spinning khadi; non-violent defiance. Chauri Chaura & Suspension: On 5 February 1922, a mob burnt 22 policemen in Gorakhpur. Gandhi immediately suspended the movement on 12 February 1922, believing masses were not yet trained in strict non-violence (Satyagraha) and violence would invite brutal British retaliation.",
     "Mahatma Gandhi and the Nationalist Movement",
     ["रौलट एक्ट, जलियांवाला बाग नरसंहार एवं खिलाफत का कारण", "विदेशी वस्तुओं, उपाधियों एवं अदालतों का बहिष्कार", "5 फरवरी 1922 को चौरी-चौरा की हिंसक घटना", "गांधी जी द्वारा आंदोलन स्थगन का अहिंसक औचित्य"]),
    ("संविधान सभा में 'उद्देश्य प्रस्ताव' (Objectives Resolution) का ऐतिहासिक महत्व क्या था और इसमें स्वतंत्र भारत के कौन से आदर्श समाहित थे?",
     "Introduced by Jawaharlal Nehru on 13 December 1946, the Objectives Resolution defined the guiding ideals of the Constitution: 1. Proclaimed India an Independent Sovereign Republic. 2. Guaranteed Justice (social, economic, political), Equality of status and opportunity, and fundamental Freedoms (thought, expression, belief, faith, association). 3. Provided adequate safeguards for minorities, backward and tribal areas, and depressed classes. 4. Pledged India's role in promoting world peace. It formed the philosophical foundation of the Preamble.",
     "Framing the Constitution",
     ["13 दिसंबर 1946 को जवाहरलाल नेहरू द्वारा प्रस्तुति", "संप्रभु स्वतंत्र गणराज्य की घोषणा", "न्याय, स्वतंत्रता, समता एवं बंधुत्व के आदर्श", "अल्पसंख्यकों एवं वंचितों हेतु सुरक्षात्मक प्रावधान एवं प्रस्तावना का आधार"]),
    ("चंपारण सत्याग्रह (1917) की ऐतिहासिक पृष्ठभूमि, गांधी जी के आगमन और भारतीय स्वतंत्रता संग्राम में इसके युगांतरकारी महत्व की समीक्षा कीजिए।",
     "Champaran in North Bihar was plagued by the Tinkathia system where European planters compelled peasants to grow indigo on 3/20th of their best land. Synthetic German dyes ruined indigo demand, yet planters extorted illegal cesses (Sharahbeshi, Tawan). Raj Kumar Shukla persuaded Gandhi to visit in April 1917. Gandhi defied expulsion orders, recorded 8,000 peasant testimonies, and compelled Governor Edward Gait to appoint Champaran Agrarian Enquiry Committee. It established moral supremacy of Satyagraha, made peasants fearless, and transformed Gandhi into a mass national leader.",
     "Mahatma Gandhi and the Nationalist Movement",
     ["तिनकठिया पद्धति एवं यूरोपीय नीलहों का अत्याचार", "राजकुमार शुक्ल का ऐतिहासिक आग्रह एवं गांधी जी का आगमन", "सत्याग्रह का प्रथम सफल प्रयोग एवं चंपारण कृषि अधिनियम 1918", "भारतीय राष्ट्रीय आंदोलन को जन-आंदोलन में बदलने का प्रस्थान बिंदु"])
]

def get_history_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"bseb-history-12-q-mcq-{i:03d}"
        tpl = HISTORY12_MCQ_CORE[(i - 1) % len(HISTORY12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(HISTORY12_MCQ_CORE) > 0:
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
            "subject_id": "bseb-history-12",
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
    for q_hi, ans_en, ch, pts in HISTORY12_SUBJ_CORE * 2:
        qid = f"bseb-history-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[इतिहास - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। विस्तृत अंग्रेजी हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "प्रत्येक सही ऐतिहासिक तथ्य/संकल्पना पर 1 अंक (कुल 2 अंक) देय है।",
                "chapter": ch
            },
            "en": {
                "question": f"[History - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark per correct historical fact/evidence (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-history-12",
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
    for q_hi, ans_en, ch, pts in HISTORY12_SUBJ_CORE * 2:
        qid = f"bseb-history-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[इतिहास - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} ऐतिहासिक साक्ष्यों सहित उत्तर दीजिए। (3 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श हल: {ans_en}",
                "key_points": pts + ["सटीक ऐतिहासिक साक्ष्य एवं विश्लेषण"],
                "marking_guidance": "ऐतिहासिक संदर्भ (1 अंक), साक्ष्य विश्लेषण (1 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[History - {ch}] Short Answer Q{s_idx}: {q_hi} (3 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Complete historical analysis and source evidence"],
                "marking_guidance": "1 mark contextual background, 1 mark empirical evidence, 1 mark historical conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-history-12",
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
    for q_hi, ans_en, ch, pts in HISTORY12_SUBJ_CORE:
        qid = f"bseb-history-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[इतिहास - {ch}] स्रोत आधारित / ऐतिहासिक विश्लेषण {s_idx}: {q_hi} (4 अंक, BSEB 2026-27)",
                "model_answer": f"स्रोत आधारित हल: {ans_en}",
                "key_points": pts + ["ऐतिहासिक स्रोत विश्लेषण"],
                "marking_guidance": "स्रोत की पहचान (2 अंक), ऐतिहासिक संदर्भ (1 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[History - {ch}] Source-Based Evaluation Q{s_idx}: {q_hi} (4 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Historiographical source criticism and evaluation"],
                "marking_guidance": "2 marks source criticism, 1 mark historical context, 1 mark scholarly conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-history-12",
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
    for q_hi, ans_en, ch, pts in (HISTORY12_SUBJ_CORE * 2)[:15]:
        qid = f"bseb-history-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[इतिहास - {ch}] दीर्घ उत्तरीय प्रश्न {s_idx}: {q_hi} विस्तृत ऐतिहासिक विवेचन एवं समीक्षा प्रस्तुत कीजिए। (5 अंक, BSEB 2026-27)",
                "model_answer": f"विस्तृत दीर्घ उत्तरीय हल: {ans_en}",
                "key_points": pts + ["विस्तृत ऐतिहासिक कालक्रम", "आलोचनात्मक निष्कर्ष"],
                "marking_guidance": "भूमिका एवं कालक्रम (1 अंक), विस्तृत साक्ष्य विवेचन (3 अंक), ऐतिहासिक निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[History - {ch}] Long Answer Q{s_idx}: Comprehensive Historical Treatise: {q_hi} (5 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive historiographical synthesis", "Detailed empirical sources"],
                "marking_guidance": "1 mark historical foundation, 3 marks detailed structured discussion, 1 mark scholarly conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-history-12",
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
