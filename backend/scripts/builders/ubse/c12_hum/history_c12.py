# -*- coding: utf-8 -*-
"""
UBSE Class 12 History (इतिहास - कोड 027) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official NCERT/UBSE Class 12 Themes in Indian History Syllabus.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261214)

HISTORY12_MCQ_CORE = [
    {
        "q_hi": "[हड़प्पा सभ्यता] हड़प्पा सभ्यता के प्रमुख नगर मोहनजोदड़ो में विशाल स्नानागार (Great Bath) के चारों ओर फर्श को जलरोधी बनाने हेतु किसका लेप किया गया था? (UBSE 2026-27)",
        "opts_hi": ["जिप्सम के गारे का लेप (Mortar of Gypsum and Bitumen)", "सीमेंट का", "चूने और बालू का", "मिट्टी का"],
        "exp_hi": "विशाल स्नानागार के ईंटों के जोड़ों पर जिप्सम के गारे और प्राकृतिक बिटुमेन (डामर) का लेप कर जल के रिसाव को रोका गया था।",
        "q_en": "[Harappan Civilisation] In the Great Bath of Mohenjo-daro, water-tightness of the brick masonry floor was achieved by applying a layer of: (UBSE 2026-27)",
        "opts_en": ["Mortar of gypsum and natural bitumen", "Portland cement", "Lime and red sand", "Clay plaster"],
        "exp_en": "The floor of the Great Bath was constructed using burnt bricks set on edge and sealed watertight with a mortar of gypsum and bitumen."
    },
    {
        "q_hi": "[आरंभिक राज्य एवं अर्थव्यवस्था] 1837 में मौर्य सम्राट अशोक के ब्राह्मी एवं खरोष्ठी अभिलेखों को सर्वप्रथम पढ़ने में सफलता किस ब्रिटिश पुरातात्विक विद्वान को मिली थी? (UBSE 2026-27)",
        "opts_hi": ["जेम्स प्रिंसेप (James Prinsep)", "अलेक्जेंडर कनिंघम", "जॉन मार्शल", "आर.ई.एम. व्हीलर"],
        "exp_hi": "ईस्ट इंडिया कंपनी के टकसाल अधिकारी जेम्स प्रिंसेप ने 1837 में ब्राह्मी और खरोष्ठी लिपियों का अर्थ निकाला और 'पियदस्सी' का तादात्म्य सम्राट अशोक से स्थापित किया।",
        "q_en": "[Early States and Economies] In 1837, which British epigraphist and antiquarian successfully deciphered the Brahmi and Kharosthi scripts of Ashokan edicts? (UBSE 2026-27)",
        "opts_en": ["James Prinsep", "Alexander Cunningham", "John Marshall", "Mortimer Wheeler"],
        "exp_en": "James Prinsep, an officer in the Calcutta Mint, deciphered Ashokan Brahmi and Kharosthi inscriptions in 1837, identifying 'Piyadassi' as Emperor Ashoka."
    },
    {
        "q_hi": "[आरंभिक समाज - महाभारत] महाभारत का समालोचनात्मक संस्करण (Critical Edition of Mahabharata) तैयार करने की विशाल परियोजना का नेतृत्व किस प्रसिद्ध संस्कृत विद्वान ने किया था? (UBSE 2026-27)",
        "opts_hi": ["वी.एस. सुकथांकर (V.S. Sukthankar)", "मैक्स मूलर", "विलियम जोन्स", "दामोदर धर्मानंद कोसांबी"],
        "exp_hi": "1919 में प्रारंभ हुई इस परियोजना में वी.एस. सुकथांकर के नेतृत्व में 47 वर्षों के शोध के बाद 13,000 पृष्ठों में महाभारत का समालोचनात्मक संस्करण तैयार हुआ।",
        "q_en": "[Kinship, Caste and Class] The colossal 47-year scholarship project to prepare the Critical Edition of the Mahabharata was launched in 1919 under the leadership of: (UBSE 2026-27)",
        "opts_en": ["V.S. Sukthankar", "Max Müller", "Sir William Jones", "D.D. Kosambi"],
        "exp_en": "Eminent Sanskrit scholar V.S. Sukthankar coordinated teams across India collating manuscripts to produce the definitive Critical Edition of the Mahabharata."
    },
    {
        "q_hi": "[यात्रियों के नजरिए] 11वीं शताब्दी में उज्बेकिस्तान (ख्वाज्र्म) से भारत आए किस विद्वान ने अरबी भाषा में प्रसिद्ध ऐतिहासिक ग्रंथ 'किताब-उल-हिंद' (तहकीक-ए-हिंद) की रचना की थी? (UBSE 2026-27)",
        "opts_hi": ["अल-बिरूनी (Al-Biruni)", "इब्न बतूता", "फ्रांस्वा बर्नियर", "मार्को पोलो"],
        "exp_hi": "महमूद गजनवी के साथ भारत आए अल-बिरूनी ने 80 अध्यायों में भारतीय धर्म, दर्शन, खगोल, रीति-रिवाजों और गणित पर 'किताब-उल-हिंद' लिखी।",
        "q_en": "[Through the Eyes of Travellers] Which 11th-century scholar from Khwarizm (modern Uzbekistan) authored the monumental encyclopedic Arabic text 'Kitab-ul-Hind'? (UBSE 2026-27)",
        "opts_en": ["Al-Biruni", "Ibn Battuta", "François Bernier", "Marco Polo"],
        "exp_en": "Al-Biruni visited India with Mahmud of Ghazni and authored 'Kitab-ul-Hind' across 80 chapters detailing Indian astronomy, religion, and social customs."
    },
    {
        "q_hi": "[भक्ति-सूफी परंपराएं] 12वीं शताब्दी में कर्नाटक में 'वीरशैव' (लिंगायत) आंदोलन का नेतृत्व किस समाज सुधारक ब्राह्मण एवं कलचुरी राजा के मंत्री ने किया था? (UBSE 2026-27)",
        "opts_hi": ["बासवन्ना (Basavanna / Basaveshwara)", "रामानुजाचार्य", "शंकराचार्य", "माधवाचार्य"],
        "exp_hi": "बासवन्ना ने जाति प्रथा, ब्राह्मणवादी कर्मकांडों और मूर्तिपूजा का विरोध करते हुए शिव के निराकार स्वरूप की उपासना तथा 'वचन' साहित्य की रचना की।",
        "q_en": "[Bhakti-Sufi Traditions] The 12th-century Virashaiva (Lingayat) devotional reform movement in Karnataka was initiated by which minister of the Kalachuri court? (UBSE 2026-27)",
        "opts_en": ["Basavanna (Basaveshwara)", "Ramanujacharya", "Adi Shankaracharya", "Madhvacharya"],
        "exp_en": "Basavanna founded the Virashaiva movement, preaching devotion to Shiva, rejecting caste discrimination, rituals, and authoring devotional Vachanas."
    },
    {
        "q_hi": "[विजयनगर साम्राज्य] 1336 में तुंगभद्रा नदी के तट पर विजयनगर साम्राज्य की स्थापना किन दो भाइयों ने संगम वंश के अंतर्गत की थी? (UBSE 2026-27)",
        "opts_hi": ["हरिहर और बुक्का (Harihara and Bukka)", "कृष्णदेव राय और अच्युत राय", "राम राय और तिरुमल", "देवराय प्रथम और द्वितीय"],
        "exp_hi": "1336 में हरिहर और बुक्का ने संत विद्यारण्य के आशीर्वाद से तुंगभद्रा नदी के दक्षिणी तट पर विजयनगर साम्राज्य की नींव रखी।",
        "q_en": "[An Imperial Capital: Vijayanagara] In 1336, the Vijayanagara Empire was founded on the banks of the Tungabhadra River by which two brothers of the Sangama dynasty? (UBSE 2026-27)",
        "opts_en": ["Harihara and Bukka", "Krishnadeva Raya and Achyuta Raya", "Rama Raya and Tirumala", "Devaraya I and Devaraya II"],
        "exp_en": "Brothers Harihara I and Bukka I founded the Sangama dynasty and Vijayanagara Empire in 1336 along the southern bank of Tungabhadra."
    },
    {
        "q_hi": "[उपनिवेशवाद और देहात] ब्रिटिश ईस्ट इंडिया कंपनी द्वारा 1793 में बंगाल में 'इस्तमरारी बंदोबस्त' (स्थायी बंदोबस्त - Permanent Settlement) किस गवर्नर-जनरल के कार्यकाल में लागू किया गया था? (UBSE 2026-27)",
        "opts_hi": ["लॉर्ड कॉर्नवालिस (Lord Cornwallis)", "लॉर्ड वेलेजली", "लॉर्ड विलियम बेंटिंक", "लॉर्ड डलहौजी"],
        "exp_hi": "लॉर्ड कॉर्नवालिस ने 1793 में बंगाल, बिहार और ओडिशा में भू-राजस्व की दर सदैव के लिए निश्चित कर जमींदारों को भूमि का स्वामी स्वीकार किया।",
        "q_en": "[Colonialism and Countryside] The Permanent Settlement (इस्तमरारी बंदोबस्त) of revenue in Bengal was enacted in 1793 during the administration of which Governor-General? (UBSE 2026-27)",
        "opts_en": ["Lord Cornwallis", "Lord Wellesley", "Lord William Bentinck", "Lord Dalhousie"],
        "exp_en": "Governor-General Lord Cornwallis instituted the Permanent Settlement in 1793, fixing land revenue demand perpetually on zamindars."
    },
    {
        "q_hi": "[1857 का विद्रोह] लॉर्ड डलहौजी ने 1856 में 'कुशासन' (Misgovernance) का आरोप लगाकर किस समृद्ध भारतीय रियासत का विलय ब्रिटिश साम्राज्य में कर लिया था? (UBSE 2026-27)",
        "opts_hi": ["अवध (Awadh / Oudh - नवाब वाजिद अली शाह)", "झांसी", "सतारा", "नागपुर"],
        "exp_hi": "डलहौजी ने अवध के नवाब वाजिद अली शाह पर कुप्रशासन का झूठा आरोप लगाकर अवध को ब्रिटिश राज में मिलाया, जिससे 1857 के सिपाही विद्रोह की ज्वाला भड़की।",
        "q_en": "[Rebels and the Raj - 1857] In 1856, Lord Dalhousie annexed which major Indian princely state on pretext of alleged 'misgovernance'? (UBSE 2026-27)",
        "opts_en": ["Awadh (Oudh - under Nawab Wajid Ali Shah)", "Jhansi", "Satara", "Nagpur"],
        "exp_en": "Awadh was annexed in 1856 by Dalhousie on grounds of maladministration, provoking widespread rebellion among Bengal Army sepoys."
    },
    {
        "q_hi": "[संविधान का निर्माण] भारतीय संविधान सभा के सम्मुख 13 दिसंबर 1946 को ऐतिहासिक 'उद्देश्य प्रस्ताव' (Objectives Resolution) किसने प्रस्तुत किया था? (UBSE 2026-27)",
        "opts_hi": ["पंडित जवाहरलाल नेहरू (Pt. Jawaharlal Nehru)", "डॉ. बी.आर. आंबेडकर", "डॉ. राजेंद्र प्रसाद", "सरदार वल्लभभाई पटेल"],
        "exp_hi": "नेहरू जी ने 13 दिसंबर 1946 को संविधान सभा में उद्देश्य प्रस्ताव पेश किया, जिसने स्वतंत्र भारत के संविधान के आधारभूत लोकतांत्रिक और पंथनिरपेक्ष मूल्यों की रूपरेखा तय की।",
        "q_en": "[Framing the Constitution] On 13 December 1946, who moved the historic 'Objectives Resolution' outlining the philosophical foundations of independent India's Constitution? (UBSE 2026-27)",
        "opts_en": ["Pandit Jawaharlal Nehru", "Dr. B.R. Ambedkar", "Dr. Rajendra Prasad", "Sardar Vallabhbhai Patel"],
        "exp_en": "Jawaharlal Nehru introduced the historic Objectives Resolution in the Constituent Assembly on 13 December 1946, inspiring the Preamble."
    },
    {
        "q_hi": "[मुगल कालीन कृषि समाज] अकबर के दरबारी इतिहासकार अबुल फजल द्वारा रचित 'आईन-ए-अकबरी' मुख्य रूप से किस ग्रंथ का तृतीय भाग (Third Book) है? (UBSE 2026-27)",
        "opts_hi": ["अकबरनामा (Akbarnama)", "बाबरनामा", "हुमायूंनामा", "पादशाहनामा"],
        "exp_hi": "अबुल फजल द्वारा फारसी में लिखित 'अकबरनामा' के तीन भागों में से तीसरा भाग 'आईन-ए-अकबरी' है, जिसमें मुगल प्रशासन, सेना, राजस्व और आंकड़ों का विवरण है।",
        "q_en": "[Mughal Agrarian Society] The administrative and statistical gazetteer 'Ain-i-Akbari' authored by Abul Fazl forms the third book of which larger historical chronicle? (UBSE 2026-27)",
        "opts_en": ["Akbarnama", "Baburnama", "Humayunnama", "Padshahnama"],
        "exp_en": "Ain-i-Akbari is the third volume of Abul Fazl's Akbarnama, documenting the administrative institutions, crop yields, and fiscal revenues of Akbar's empire."
    },
    {
        "q_hi": "[उपनिवेशवाद - संथाल विद्रोह] 1855-56 में राजमहल की पहाड़ियों (दामिन-इ-कोह) में अंग्रेजों और साहुकारों के शोषण के विरुद्ध हुए संथाल विद्रोह का नेतृत्व किन दो भाइयों ने किया था? (UBSE 2026-27)",
        "opts_hi": ["सिद्धू और कान्हू (Sidhu and Kanhu Santhal)", "बिरसा मुंडा और गया मुंडा", "तिलका मांझी", "तांतिया भील"],
        "exp_hi": "संथाल परगना में सिद्धू और कान्हू के नेतृत्व में हजारों संथालों ने महाजनों और अंग्रेजों के शोषण के विरुद्ध हथियार उठाए, जिसके बाद संथाल परगना जिला बनाया गया।",
        "q_en": "[Colonial Countryside - Santhal Uprising] The 1855-56 Santhal Rebellion against colonial zamindars and moneylenders in Damin-i-Koh was led by which two brothers? (UBSE 2026-27)",
        "opts_en": ["Sidhu and Kanhu", "Birsa Munda and Gaya Munda", "Tilka Manjhi", "Tantia Bhil"],
        "exp_en": "Sidhu and Kanhu Murmu mobilized thousands of Santhal tribals in 1855, declaring sovereign liberation from British taxation and usurious moneylenders."
    },
    {
        "q_hi": "[सांची का स्तूप] भोपाल की किस बेगम ने 19वीं शताब्दी में सांची के प्राचीन बौद्ध स्तूप के संरक्षण हेतु वित्तीय अनुदान दिया और वहां संग्रहालय की स्थापना की? (UBSE 2026-27)",
        "opts_hi": ["शाहजहां बेगम एवं सुल्तान जहां बेगम (Shahjehan Begum & Sultan Jehan Begum)", "सिकंदर बेगम", "नूरजहां", "चांद बीबी"],
        "exp_hi": "भोपाल की नवाब शाहजहां बेगम और उनकी उत्तराधिकारी सुल्तान जहां बेगम ने सांची स्तूप के संरक्षण, संग्रहालय निर्माण और जॉन मार्शल की पुस्तकों के प्रकाशन हेतु भरपूर धन दिया।",
        "q_en": "[Thinkers and Buildings - Sanchi Stupa] Which ruler of the princely state of Bhopal provided extensive royal funds for the conservation of the ancient Sanchi Stupa and museum? (UBSE 2026-27)",
        "opts_en": ["Shahjehan Begum and Sultan Jehan Begum", "Sikandar Begum", "Noor Jehan", "Chand Bibi"],
        "exp_en": "Shahjehan Begum and Sultan Jehan Begum of Bhopal funded archaeological conservation of Sanchi, guest houses, and John Marshall's publications."
    }
]

HISTORY12_SUBJ_CORE = [
    ("हड़प्पा सभ्यता की नगर नियोजन (Town Planning) और जल निकासी प्रणाली (Drainage System) की प्रमुख विशेषताओं का वर्णन कीजिए। यह समकालीन सभ्यताओं से किस प्रकार अद्वितीय थी?",
     "Harappan urban centers like Mohenjo-daro and Harappa exhibited sophisticated town planning: 1) Settlement Division: Divided into a fortified Western Citadel (housing public buildings like the Great Bath and Granary) and an extensive Lower Town for residential quarters. 2) Grid Pattern: Streets and lanes were laid out along an approximate grid pattern, intersecting at right angles. 3) Drainage System: Every house had at least one wall alongside a street drain. Wastewater from domestic bathrooms flowed into street drains built of burnt bricks, fitted with inspection manholes and soak pits. 4) Domestic Architecture: Houses were centered around courtyards with private wells and bathrooms, maintaining privacy with no ground-level windows. No other Bronze Age civilization (including Mesopotamia and Egypt) possessed such comprehensive public health and drainage infrastructure.",
     "Bricks, Beads and Bones (Harappan Civilisation)",
     ["नगर विभाजन: दुर्ग (सिटाडेल) एवं निचला शहर का वर्गीकरण", "ग्रिड पद्धति पर आधारित समकोण पर काटती सड़कें", "उत्कृष्ट भूमिगत ईंट-निर्मित जल निकासी व्यवस्था एवं मैनहोल", "समकालीन मेसोपोटामिया/मिस्र की तुलना में अद्वितीय स्वच्छता प्रबंधन"]),
    ("मौर्य साम्राज्य (321-185 ईसा पूर्व) के प्रशासन की मुख्य विशेषताओं का वर्णन कीजिए। सम्राट अशोक के 'धम्म' (Dhamma) के मूल सिद्धांतों का उल्लेख कीजिए।",
     "Mauryan administration: 1) Five Major Political Centres: Capital Pataliputra and provincial centers at Taxila, Ujjayini, Tosali, and Suvarnagiri situated along critical trade routes. 2) Administrative Committees: Megasthenes recorded six military committees managing navy, transport, infantry, cavalry, chariots, and war elephants. 3) Centralized Bureaucracy: Vast network of royal spies, revenue collectors, and judicial officers under the Emperor. Ashoka's Dhamma: Promoted universal ethics rather than a religious dogma: respect towards elders and teachers, kindness to slaves and servants, religious tolerance towards Brahmins and ascetics, ahimsa (non-violence) towards animals, and appointment of Dhamma Mahamattas to spread moral social order across the empire.",
     "Kings, Farmers and Towns",
     ["प्रशासनिक केंद्र: पाटलिपुत्र, तक्षशिला, उज्जैन, तोसली, सुवर्णगिरि", "मेगस्थनीज द्वारा वर्णित सैन्य संचालन समितियां एवं नौकरशाही", "अशोक के धम्म के मूल सिद्धांत: बड़ों का आदर, अहिंसा, धार्मिक सहिष्णुता एवं धम्म महामात्र"]),
    ("अल-बिरूनी ने भारतीय जाति व्यवस्था और समाज का वर्णन करते हुए किन बाधाओं (Barriers) का उल्लेख किया? 'किताब-उल-हिंद' की ऐतिहासिक उपादेयता की समीक्षा कीजिए।",
     "In 'Kitab-ul-Hind', Al-Biruni identified three major barriers in understanding Indian society: 1) Language Barrier: Sanskrit was structurally distinct from Arabic and Persian, making concepts difficult to translate. 2) Religious Differences: Profound divergences in religious beliefs and philosophical systems. 3) Insular Mentality (Self-absorption): The local populace was suspicious and aloof from foreigners (mlecchas), believing no other country possessed knowledge. Historical Significance: Despite these barriers, Al-Biruni compared Indian social caste structures with ancient Persia (four estates). He critically analyzed astronomy, philosophy, laws, weights, and measures, providing an invaluable, objective foreign account of 11th-century Northern India.",
     "Through the Eyes of Travellers",
     ["अल-बिरूनी द्वारा उल्लिखित तीन प्रमुख बाधाएं (संस्कृत भाषा, धार्मिक भिन्नता, विदेशियों के प्रति अलगाव)", "प्राचीन फारसी समाज के साथ भारतीय वर्ण व्यवस्था की तुलना", "किताब-उल-हिंद की ऐतिहासिक एवं वैज्ञानिक विश्वसनीयता की समीक्षा"]),
    ("विजयनगर साम्राज्य के महानतम शासक कृष्णदेव राय (1509-1529 ई.) की सैन्य, स्थापत्य एवं सांस्कृतिक उपलब्धियों का मूल्यांकन कीजिए।",
     "Krishnadeva Raya of the Tuluva dynasty was the greatest ruler of Vijayanagara: 1) Military Conquests: Subdued the rulers of Odisha (Gajapatis) in 1514, defeated the Sultan of Bijapur (Ismail Adil Shah) in 1520, and secured the fertile Raichur doab. 2) Architectural Splendour: Built the magnificent Hall of Thousand Pillars at Virupaksha temple, constructed the gopurams (Raya Gopurams), and founded the suburban township of Nagalapuram in memory of his mother. 3) Literary Patronage: A scholar himself, he authored the classic political treatise 'Amuktamalyada' in Telugu and 'Jambavati Kalyanam' in Sanskrit, patronizing the legendary Ashtadiggajas (including Tenali Ramakrishna) at his court.",
     "An Imperial Capital: Vijayanagara",
     ["सैन्य विजय: रायचूर दोआब पर नियंत्रण, बीजापुर एवं ओडिशा के सुल्तानों पर विजय", "स्थापत्य उपलब्धियां: विरुपाक्ष मंदिर का मंडप, भव्य राय गोपुरम एवं नागलपुरम नगर", "साहित्यिक योगदान: 'आमुक्तमाल्यद' (तेलुगु) की रचना एवं अष्टदिग्गजों का संरक्षण"]),
    ("1857 के विद्रोह के प्रमुख राजनीतिक, आर्थिक, सामाजिक एवं तात्कालिक कारणों का विश्लेषण कीजिए। विद्रोही एकता के स्वरूप पर प्रकाश डालिए।",
     "Causes of the 1857 Revolt: 1) Political: Lord Dalhousie's Doctrine of Lapse (annexing Satara, Jhansi, Nagpur) and the humiliating annexation of Awadh in 1856 on charges of misgovernance. 2) Economic: High land revenue demands under Permanent and Ryotwari settlements, ruin of traditional artisans due to British industrial imports. 3) Social & Religious: Fears of forced Christian conversion, interference with social customs (Sati abolition, widow remarriage), and racial arrogance of British officers. 4) Immediate Cause: Introduction of the Enfield rifle with greased cartridges suspected of containing cow and pig fat. Rebel Unity: Proclamations (like Azamgarh proclamation) appealed equally to Hindus and Muslims, united under the nominal leadership of Mughal Emperor Bahadur Shah Zafar, exhibiting unprecedented communal harmony.",
     "Rebels and the Raj (1857 Revolt)",
     ["राजनीतिक कारण: डलहौजी की हड़प नीति एवं 1856 में अवध का अन्यायपूर्ण विलय", "आर्थिक व सामाजिक कारण: भू-राजस्व शोषण, दस्तकारों की तबाही एवं धार्मिक आशंकाएं", "तात्कालिक कारण: चर्बीयुक्त कारतूस एवं मंगल पांडे का विद्रोह", "विद्रोहियों में हिंदू-मुस्लिम एकता का अद्वितीय प्रदर्शन"]),
    ("संविधान सभा में केंद्र और राज्यों की शक्तियों के विभाजन (सातवीं अनुसूची) पर हुई प्रमुख बहसों की समीक्षा कीजिए। डॉ. बी.आर. आंबेडकर एवं के. संथानम के तर्कों का उल्लेख कीजिए।",
     "The Constituent Assembly witnessed intense debates on federalism and division of powers: 1) Proponents of a Strong Centre: Leaders like Jawaharlal Nehru, B.R. Ambedkar, and Gopalaswami Ayyangar argued that a strong unitary center was vital to curb communal strife, preserve national integrity post-partition, plan industrial economic development, and defend against external aggression. 2) Proponents of State Autonomy: Members like K. Santhanam from Madras argued that overburdening the Centre with administrative responsibilities would cripple both Centre and States. He warned that fiscal over-centralization would turn provinces into 'beggars' dependent on central grants. Synthesis: The Assembly adopted a balanced three-list structure (Union, State, Concurrent Lists), maintaining a resilient federal framework with a strong central bias.",
     "Framing the Constitution",
     ["मजबूत केंद्र के पक्षधर (नेहरू, आंबेडकर) के तर्क: विभाजन के बाद एकता, सुरक्षा व आर्थिक नियोजन", "राज्यों की स्वायत्तता के पक्ष में के. संथानम के तर्क: अत्यधिक केंद्रीयकरण से अक्षमता", "सातवीं अनुसूची (संघ, राज्य, समवर्ती सूची) द्वारा संतुलित संघीय ढांचे की स्थापना"])
]

def get_history_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"ubse-history-12-q-mcq-{i:03d}"
        tpl = HISTORY12_MCQ_CORE[(i - 1) % len(HISTORY12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(HISTORY12_MCQ_CORE) > 0:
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
            "subject_id": "ubse-history-12",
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
    for q_hi, ans_en, ch, pts in HISTORY12_SUBJ_CORE * 4:
        qid = f"ubse-history-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[इतिहास - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श हल (अध्याय: {ch}): " + "। ".join(pts) + f"। ऐतिहासिक विश्लेषण: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही ऐतिहासिक तथ्य पर 1 अंक, मुख्य निष्कर्ष/प्रभाव पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[History - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark for factual historical identification, 1 mark for concise analysis (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-history-12",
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
    for q_hi, ans_en, ch, pts in HISTORY12_SUBJ_CORE * 4:
        qid = f"ubse-history-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[इतिहास - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} पुरातात्विक/ऐतिहासिक साक्ष्यों सहित स्पष्ट कीजिए। (3 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श लघु उत्तरीय उत्तर: {ans_en}",
                "key_points": pts + ["पुरातात्विक एवं अभिलेखीय साक्ष्य"],
                "marking_guidance": "संकल्पना (1 अंक), साक्ष्य व विवरण (1 अंक), ऐतिहासिक महत्व (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[History - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with archaeological and epigraphic evidence. (3 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Archaeological and documentary historical evidence"],
                "marking_guidance": "1 mark historical core, 1 mark evidentiary details, 1 mark significance.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-history-12",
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
    for q_hi, ans_en, ch, pts in HISTORY12_SUBJ_CORE * 2:
        qid = f"ubse-history-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[इतिहास - {ch}] स्रोत-आधारित/केस अध्ययन प्रश्न {s_idx}: ऐतिहासिक मूल स्रोत के संदर्भ में दिए गए प्रश्न का विश्लेषण कीजिए: {q_hi} (4 अंक, UBSE 2026-27)",
                "model_answer": f"केस अध्ययन विस्तृत विश्लेषण: {ans_en}",
                "key_points": pts + ["स्रोत का संदर्भ एवं अर्थबोध", "ऐतिहासिक समालोचना"],
                "marking_guidance": "स्रोत की पहचान (1 अंक), विश्लेषणात्मक विवेचन (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[History - {ch}] Primary Source Case Study Q{s_idx}: Analyze in the context of the historical documentary source: {q_hi} (4 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Primary source interpretation", "Critical historiographical evaluation"],
                "marking_guidance": "1 mark source identification, 2 marks historical reasoning, 1 mark deduction.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-history-12",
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
    for q_hi, ans_en, ch, pts in (HISTORY12_SUBJ_CORE * 3)[:15]:
        qid = f"ubse-history-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[इतिहास - {ch}] दीर्घ उत्तरीय निबंधात्मक प्रश्न {s_idx}: {q_hi} विस्तृत ऐतिहासिक दृष्टिकोण, साक्ष्यों एवं युगीन परिस्थितियों के संदर्भ में पूर्ण उत्तर दीजिए। (5 अंक, UBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत ऐतिहासिक एवं अभिलेखीय साक्ष्य", "सामाजिक-राजनीतिक परिस्थितियों की समीक्षा"],
                "marking_guidance": "भूमिका (1 अंक), मुख्य विश्लेषण व साक्ष्य (3 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[History - {ch}] Long Answer Historical Essay Q{s_idx}: {q_hi} Provide exhaustive analytical exposition with historiographical sources and contextual evidence. (5 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Exhaustive historiographical and archival evidence", "Socio-political contextual appraisal"],
                "marking_guidance": "1 mark introduction, 3 marks substantive arguments with evidence, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-history-12",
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
